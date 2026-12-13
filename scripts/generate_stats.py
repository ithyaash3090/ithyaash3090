"""Update live Currently Working On, Contribution Breakdown, and Language bars in README.md."""

from __future__ import annotations

import html
import json
import os
import re
import subprocess
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
from pathlib import Path

from generate_pixel_sky import draw_pixel_text, text_pixel_width, write_sky

USERNAME = os.environ.get("GITHUB_USERNAME", "ithyaash3090")
ROOT = Path(__file__).resolve().parent.parent
README_PATH = ROOT / "README.md"
LANG_BAR_PATH = ROOT / "assets" / "lang-bar.svg"

PROJECTS_PATH = ROOT / "projects.json"

SKY_START = "<!-- SKY:START -->"
SKY_END = "<!-- SKY:END -->"
SPOTLIGHT_START = "<!-- SPOTLIGHT:START -->"
SPOTLIGHT_END = "<!-- SPOTLIGHT:END -->"
PROJECTS_START = "<!-- PROJECTS:START -->"
PROJECTS_END = "<!-- PROJECTS:END -->"
WORKING_START = "<!-- WORKING:START -->"
WORKING_END = "<!-- WORKING:END -->"
STATS_START = "<!-- STATS:START -->"
STATS_END = "<!-- STATS:END -->"

IST = timezone(timedelta(hours=5, minutes=30))

GRAPHQL_QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      totalCommitContributions
      totalPullRequestContributions
      totalPullRequestReviewContributions
      totalIssueContributions
      contributionCalendar {
        totalContributions
      }
      commitContributionsByRepository(maxRepositories: 6) {
        repository {
          nameWithOwner
          url
          isPrivate
        }
        contributions {
          totalCount
        }
      }
      pullRequestContributionsByRepository(maxRepositories: 6) {
        repository {
          nameWithOwner
          url
          isPrivate
        }
        contributions {
          totalCount
        }
      }
      pullRequestReviewContributionsByRepository(maxRepositories: 6) {
        repository {
          nameWithOwner
          url
          isPrivate
        }
        contributions {
          totalCount
        }
      }
    }
    repositories(first: 15, ownerAffiliations: OWNER, isFork: false, orderBy: {field: PUSHED_AT, direction: DESC}) {
      nodes {
        name
        nameWithOwner
        url
        description
        pushedAt
        isPrivate
        stargazerCount
        latestRelease {
          tagName
        }
        primaryLanguage {
          name
        }
        languages(first: 8, orderBy: {field: SIZE, direction: DESC}) {
          edges {
            size
            node {
              name
            }
          }
        }
      }
    }
  }
}
"""

IGNORED_LANGUAGES = {"Batchfile", "Inno Setup", "Makefile", "Shell"}

LANG_COLORS = {
    "Python": "#38bdf8",
    "C#": "#a78bfa",
    "C++": "#fb7185",
    "JavaScript": "#facc15",
    "TypeScript": "#60a5fa",
    "HTML": "#fb923c",
    "CSS": "#c084fc",
    "Other": "#94a3b8",
}

REPO_NOTES = {
    "ithyaash3090/Voice-Authentication": "Windows 11 offline voice logon (latest release & docs)",
    "ithyaash3090/AI-Predictive-and-Adaptive-Ventilator-System-MIMIC-IV": "MIMIC-IV ICU deterioration ML & adaptive controller",
    "ithyaash3090/AI-Based-Fake-Identity-Detector-System": "Offline passport MRZ OCR, ELA forensics & ArcFace matching",
    "Intel-IoT-Club-2026-2027/intel-iot-club-website": "Next.js 16 club platform, navigation & accessibility QA",
}


def resolve_token() -> str:
    """Resolve a GitHub token from environment or local gh CLI."""
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        return token.strip()
    result = subprocess.run(
        ["gh", "auth", "token"],
        check=True,
        capture_output=True,
        text=True,
    )
    return result.stdout.strip()


def fetch_github_data(username: str, token: str) -> dict:
    """Fetch contribution totals, per-repo breakdowns, recent repos, and languages."""
    payload = json.dumps({"query": GRAPHQL_QUERY, "variables": {"login": username}}).encode("utf-8")
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=payload,
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "profile-stats-updater",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    if "errors" in data:
        raise RuntimeError(f"GraphQL error: {data['errors']}")

    user = data["data"]["user"]
    contrib = user["contributionsCollection"]
    repos = user["repositories"]["nodes"]

    # Active working repos (exclude the profile repo itself and private repos)
    active_repos = []
    repo_meta: dict[str, dict] = {}
    for repo in repos:
        if repo["isPrivate"]:
            continue
        release_tag = (repo.get("latestRelease") or {}).get("tagName")
        repo_meta[repo["nameWithOwner"]] = {
            "stars": repo["stargazerCount"],
            "release": release_tag,
        }
        if repo["name"].lower() == username.lower():
            continue
        pushed_dt = datetime.fromisoformat(repo["pushedAt"].replace("Z", "+00:00")).astimezone(IST)
        active_repos.append(
            {
                "name": repo["name"],
                "full_name": repo["nameWithOwner"],
                "url": repo["url"],
                "lang": (repo["primaryLanguage"] or {}).get("name", "Python"),
                "pushed": pushed_dt.strftime("%d %b %Y"),
                "note": repo["description"] or REPO_NOTES.get(repo["nameWithOwner"], "Active development"),
            }
        )

    # Aggregate per-repo commits, PRs, and reviews
    per_repo: dict[str, dict] = {}
    for key, field in (
        ("commits", "commitContributionsByRepository"),
        ("prs", "pullRequestContributionsByRepository"),
        ("reviews", "pullRequestReviewContributionsByRepository"),
    ):
        for entry in contrib[field]:
            repo_info = entry["repository"]
            if repo_info["isPrivate"]:
                continue
            full = repo_info["nameWithOwner"]
            if full.lower() == f"{username}/{username}".lower():
                continue
            if full not in per_repo:
                per_repo[full] = {
                    "name": full,
                    "url": repo_info["url"],
                    "commits": 0,
                    "prs": 0,
                    "reviews": 0,
                }
            per_repo[full][key] = entry["contributions"]["totalCount"]

    repo_breakdown = sorted(
        per_repo.values(),
        key=lambda r: (r["commits"] + r["prs"] * 3 + r["reviews"] * 2),
        reverse=True,
    )[:5]

    total_stars = sum(repo["stargazerCount"] for repo in repos if not repo["isPrivate"])
    lang_totals: dict[str, int] = {}
    for repo in repos:
        if repo["isPrivate"]:
            continue
        for edge in repo["languages"]["edges"]:
            name = edge["node"]["name"]
            if name in IGNORED_LANGUAGES:
                continue
            lang_totals[name] = lang_totals.get(name, 0) + int(edge["size"])

    sorted_langs = sorted(lang_totals.items(), key=lambda kv: kv[1], reverse=True)
    top_langs = sorted_langs[:5]
    other_bytes = sum(size for _, size in sorted_langs[5:])
    if other_bytes > 0:
        top_langs.append(("Other", other_bytes))

    total_bytes = sum(size for _, size in top_langs) or 1
    languages = [{"name": name, "pct": (size / total_bytes) * 100.0} for name, size in top_langs]

    return {
        "total_contributions": contrib["contributionCalendar"]["totalContributions"],
        "commits": contrib["totalCommitContributions"],
        "prs": contrib["totalPullRequestContributions"],
        "reviews": contrib["totalPullRequestReviewContributions"],
        "issues": contrib["totalIssueContributions"],
        "stars": total_stars,
        "active_repos": active_repos[:3],
        "repo_meta": repo_meta,
        "repo_breakdown": repo_breakdown,
        "languages": languages,
    }


def render_working_block(data: dict) -> str:
    """Render the Currently Working On repositories section."""
    rows = [
        "| Repository | Focus | Stack | Last Active |",
        "| :--- | :--- | :--- | :--- |",
    ]
    for repo in data["active_repos"]:
        rows.append(
            f"| [`{repo['name']}`]({repo['url']}) | {repo['note']} | `{repo['lang']}` | `{repo['pushed']}` |"
        )
    return "\n".join(rows)


def write_lang_bar_svg(languages: list[dict]) -> None:
    """Render an animated 8-bit pixel language footprint bar SVG (480x54 scaled 2x)."""
    gw, gh = 480, 54
    scale = 2
    parts: list[str] = [
        f'<rect x="0" y="0" width="{gw}" height="{gh}" fill="#0b0f19"/>',
        f'<rect x="0" y="0" width="{gw}" height="2" fill="#1e293b"/>',
        f'<rect x="0" y="{gh - 2}" width="{gw}" height="2" fill="#1e293b"/>',
        # Corner pixel accents
        '<rect x="4" y="4" width="2" height="2" fill="#34d399"/>',
        f'<rect x="{gw - 6}" y="4" width="2" height="2" fill="#38bdf8"/>',
        f'<rect x="4" y="{gh - 6}" width="2" height="2" fill="#38bdf8"/>',
        f'<rect x="{gw - 6}" y="{gh - 6}" width="2" height="2" fill="#34d399"/>',
    ]

    # Top-left & top-right pixel labels at scale=2 (twice the size of legend text)
    parts.extend(draw_pixel_text("CODE FOOTPRINT", 16, 7, "#f8fafc", "#020617", scale=2))
    top_lang = languages[0] if languages else {"name": "PYTHON", "pct": 100.0}
    badge_txt = f"{top_lang['name']} {top_lang['pct']:.1f}%"
    bx = gw - text_pixel_width(badge_txt, 2) - 16
    parts.extend(draw_pixel_text(badge_txt, bx, 7, "#34d399", "#020617", scale=2))

    # Segmented pixel bar (x=16..464 -> width=448, y=26..33 -> height=8)
    bar_x0, bar_y, bar_w, bar_h = 16, 26, 448, 8
    parts.append(f'<rect x="{bar_x0}" y="{bar_y}" width="{bar_w}" height="{bar_h}" fill="#172033"/>')

    cursor = bar_x0
    for idx, lang in enumerate(languages):
        col = LANG_COLORS.get(lang["name"], "#94a3b8")
        seg_w = max(4, round((lang["pct"] / 100.0) * bar_w))
        if idx == len(languages) - 1:
            seg_w = max(2, (bar_x0 + bar_w) - cursor)
        else:
            seg_w = min(seg_w, (bar_x0 + bar_w) - cursor)
        if seg_w <= 0:
            continue
        parts.append(f'<rect x="{cursor}" y="{bar_y}" width="{seg_w}" height="{bar_h}" fill="{col}"/>')
        parts.append(f'<rect x="{cursor}" y="{bar_y}" width="{seg_w}" height="2" fill="#ffffff" opacity="0.25"/>')
        cursor += seg_w

    # Animated subtle pixel glint sweeping across the bar
    parts.append(
        f'<g opacity="0">'
        f'<rect x="{bar_x0}" y="{bar_y}" width="12" height="{bar_h}" fill="#ffffff"/>'
        f'<animateTransform attributeName="transform" type="translate" values="0,0;{bar_w - 12},0;{bar_w - 12},0" keyTimes="0;0.35;1" dur="5.5s" repeatCount="indefinite"/>'
        f'<animate attributeName="opacity" values="0;0.35;0.35;0;0" keyTimes="0;0.05;0.3;0.36;1" dur="5.5s" repeatCount="indefinite"/>'
        f"</g>"
    )

    # Compact legend at scale=1 (half the height of title) along a clean single row
    short_names = {"JavaScript": "JS", "TypeScript": "TS"}
    lx = 16
    ly = 40
    for lang in languages[:6]:
        col = LANG_COLORS.get(lang["name"], "#94a3b8")
        label = f"{short_names.get(lang['name'], lang['name'])} {lang['pct']:.1f}%"
        lw = text_pixel_width(label, 1)
        item_w = 8 + lw
        if lx + item_w > gw - 16:
            break
        parts.append(f'<rect x="{lx}" y="{ly + 1}" width="5" height="5" fill="{col}"/>')
        parts.extend(draw_pixel_text(label, lx + 8, ly, "#cbd5e1", None, scale=1))
        lx += item_w + 12

    LANG_BAR_PATH.parent.mkdir(parents=True, exist_ok=True)
    aria_label = html.escape("Code Footprint Language Breakdown", quote=True)
    svg = (
        f'<svg width="{gw * scale}" height="{gh * scale}" viewBox="0 0 {gw} {gh}" '
        f'shape-rendering="crispEdges" xmlns="http://www.w3.org/2000/svg" '
        f'role="img" aria-label="{aria_label}">\n'
        + "\n".join(parts)
        + "\n</svg>\n"
    )
    ET.fromstring(svg)
    LANG_BAR_PATH.write_text(svg, encoding="utf-8")
    print(f"Wrote {LANG_BAR_PATH}")


def render_stats_block(data: dict, cache_ver: int) -> str:
    """Render highlighted contributions summary, per-repo table, and pixel language bar."""
    summary = (
        f"> $\\color{{#34d399}}\\textsf{{\\textbf{{★ 12-MONTH HIGHLIGHTS}}}}$ — "
        f"**`{data['total_contributions']:,}` contributions** · "
        f"**`{data['commits']:,}` commits** · **`{data['prs']:,}` pull requests** · "
        f"**`{data['reviews']:,}` PR reviews** · **`{data['issues']:,}` issues** · "
        f"**`{data['stars']:,}` stars**\n"
    )

    repo_table = [
        "<details open>",
        "<summary><strong>Contribution Details by Repository</strong> — commits, PRs &amp; code reviews</summary>",
        "",
        "| Repository | Commits | Pull Requests | PR Reviews | Role / Area |",
        "| :--- | :---: | :---: | :---: | :--- |",
    ]
    for r in data["repo_breakdown"]:
        short = r["name"] if r["name"].startswith("Intel-") else r["name"].split("/", 1)[1]
        note = REPO_NOTES.get(r["name"], "ML / hackathon collaboration")
        if r["name"] == "ithyaash3090/Voice-Authentication":
            rel = (data.get("repo_meta", {}).get(r["name"]) or {}).get("release")
            if rel:
                note = f"Windows 11 offline voice logon ({rel} release & docs)"
        repo_table.append(
            f"| [`{short}`]({r['url']}) | `{r['commits']}` | `{r['prs']}` | `{r['reviews']}` | {note} |"
        )
    repo_table.extend(["", "</details>"])

    lang_img = (
        '<div align="center">\n'
        f'  <img alt="Code Footprint — Language Breakdown" src="https://raw.githubusercontent.com/{USERNAME}/{USERNAME}/main/assets/lang-bar.svg?v={cache_ver}" width="100%" />\n'
        "</div>"
    )

    return "\n".join([summary, *repo_table, "", lang_img])


def render_sky_block(cache_ver: int) -> str:
    """Render the pixel-sky header with cache-busting version query."""
    return (
        '<div align="center">\n'
        f'  <img alt="8-bit Pixel Sky Timeline — Morning to Night (IST)" src="https://raw.githubusercontent.com/{USERNAME}/{USERNAME}/main/assets/pixel-sky.svg?v={cache_ver}" width="100%" />\n'
        "</div>"
    )


def replace_section(content: str, start: str, end: str, body: str) -> str:
    """Replace text between HTML comment markers."""
    pattern = re.compile(rf"{re.escape(start)}.*?{re.escape(end)}", re.DOTALL)
    if not pattern.search(content):
        raise ValueError(f"Missing markers {start} / {end} in README.md")
    return pattern.sub(lambda _: f"{start}\n{body}\n{end}", content, count=1)


def render_spotlight_block(data: dict) -> str:
    """Render the VoiceAuth live website spotlight synced with latest release tag."""
    rel = (data.get("repo_meta", {}).get("ithyaash3090/Voice-Authentication") or {}).get("release") or "v3.0.1"
    return (
        f"> $\\color{{#38bdf8}}\\textsf{{\\textbf{{★ FEATURED LIVE WEBSITE}}}}$ — "
        f"**[VoiceAuth {rel} Portal ↗](https://ithyaash3090.github.io/Voice-Authentication/)**\n"
        ">\n"
        "> Interactive product site with live lock-screen preview, dark/light toggle, Windows 11 x64 CPU installer (`VoiceAuth-Setup.exe`), and microphone calibration docs:\n"
        '> <a href="https://ithyaash3090.github.io/Voice-Authentication/"><kbd>&nbsp;Open Live Website ↗&nbsp;</kbd></a>&nbsp;\n'
        '> <a href="https://ithyaash3090.github.io/Voice-Authentication/guide.html"><kbd>&nbsp;Mic &amp; Setup Guide ↗&nbsp;</kbd></a>&nbsp;\n'
        f'> <a href="https://github.com/ithyaash3090/Voice-Authentication/releases/latest"><kbd>&nbsp;Download {rel} ↗&nbsp;</kbd></a>'
    )


def render_projects_block(data: dict) -> str:
    """Render glossy, image-free interactive project tiles from projects.json."""
    projects = json.loads(PROJECTS_PATH.read_text(encoding="utf-8"))
    if not projects:
        return "_No featured repositories configured in `projects.json`._"

    repo_meta = data.get("repo_meta", {})
    lines = ["<table>"]
    for idx in range(0, len(projects), 2):
        lines.append("  <tr>")
        pair = projects[idx : idx + 2]
        colspan = ' colspan="2"' if len(pair) == 1 else ""
        width_attr = ' width="50%"' if len(pair) == 2 else ""
        for p in pair:
            repo_url = f"https://github.com/{p['repo']}"
            badge = p["badge"].replace("&", r"\&")
            raw_status = p["status"]
            meta = repo_meta.get(p["repo"], {})
            if p.get("auto_release") and meta.get("release"):
                raw_status = f"● {meta['release']} LIVE"
            elif p.get("auto_stars") and meta.get("stars") is not None:
                raw_status = f"● {meta['stars']} STARS"
            status = raw_status.replace("&", r"\&")
            bullets = "\n".join(f"          <li>{item}</li>" for item in p.get("details", []))
            lines.extend(
                [
                    f'    <td{width_attr}{colspan} valign="top">',
                    f"      $\\color{{{p['accent']}}}\\textsf{{\\textbf{{◆ {badge}}}}}$ &nbsp;·&nbsp; $\\color{{{p['accent']}}}\\textsf{{{status}}}$",
                    "      <br /><br />",
                    f'      <a href="{repo_url}"><strong>{p["title"]}</strong></a>',
                    "      &nbsp;",
                    f'      <a href="{p["action_url"]}"><kbd>{p["action_label"]}</kbd></a>',
                    "      <br />",
                    f'      {p["summary"]}',
                    "      <br /><br />",
                    "      <details>",
                    f'        <summary>{p.get("details_title", "Inspect details")}</summary>',
                    "        <br />",
                    "        <ul>",
                    bullets,
                    "        </ul>",
                    "      </details>",
                    "    </td>",
                ]
            )
        lines.append("  </tr>")
    lines.append("</table>")
    return "\n".join(lines)


def main() -> None:
    """Fetch live GitHub metrics and update README.md."""
    token = resolve_token()
    data = fetch_github_data(USERNAME, token)
    now_ist = datetime.now(IST)
    cache_ver = int(now_ist.timestamp())
    content = README_PATH.read_text(encoding="utf-8")
    if SKY_START in content and SKY_END in content:
        content = replace_section(content, SKY_START, SKY_END, render_sky_block(cache_ver))
    if SPOTLIGHT_START in content and SPOTLIGHT_END in content:
        content = replace_section(content, SPOTLIGHT_START, SPOTLIGHT_END, render_spotlight_block(data))
    if PROJECTS_START in content and PROJECTS_END in content:
        content = replace_section(content, PROJECTS_START, PROJECTS_END, render_projects_block(data))
    content = replace_section(content, WORKING_START, WORKING_END, render_working_block(data))
    content = replace_section(content, STATS_START, STATS_END, render_stats_block(data, cache_ver))
    README_PATH.write_text(content, encoding="utf-8")
    write_lang_bar_svg(data["languages"])
    write_sky(now_ist=now_ist, xp=data["total_contributions"])
    print("Updated SKY, PROJECTS, WORKING, STATS, lang-bar, and pixel-sky XP.")


if __name__ == "__main__":
    main()
