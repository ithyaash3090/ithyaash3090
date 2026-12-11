"""Update live Currently Working On, Contribution Breakdown, and Language bars in README.md."""

from __future__ import annotations

import json
import os
import re
import subprocess
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

from generate_pixel_sky import draw_pixel_text, text_pixel_width, write_sky

USERNAME = os.environ.get("GITHUB_USERNAME", "ithyaash3090")
ROOT = Path(__file__).resolve().parent.parent
README_PATH = ROOT / "README.md"
LANG_BAR_PATH = ROOT / "assets" / "lang-bar.svg"
SKYLINE_PATH = ROOT / "assets" / "contrib-skyline.svg"

PROJECTS_PATH = ROOT / "projects.json"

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
        months {
          name
          totalWeeks
        }
        weeks {
          contributionDays {
            contributionCount
          }
        }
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
    "ithyaash3090/Voice-Authentication": "Windows 11 offline voice logon (v3.0.0 release & docs)",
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
    for repo in repos:
        if repo["isPrivate"] or repo["name"].lower() == username.lower():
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
        "calendar_months": contrib["contributionCalendar"]["months"],
        "calendar_weeks": contrib["contributionCalendar"]["weeks"],
        "commits": contrib["totalCommitContributions"],
        "prs": contrib["totalPullRequestContributions"],
        "reviews": contrib["totalPullRequestReviewContributions"],
        "issues": contrib["totalIssueContributions"],
        "stars": total_stars,
        "active_repos": active_repos[:3],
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
    """Render an animated 8-bit pixel language footprint bar SVG (240x36 scaled 4x)."""
    gw, gh = 240, 36
    scale = 4
    parts: list[str] = [
        f'<rect x="0" y="0" width="{gw}" height="{gh}" fill="#0b0f19"/>',
        f'<rect x="0" y="0" width="{gw}" height="1" fill="#1e293b"/>',
        f'<rect x="0" y="{gh - 1}" width="{gw}" height="1" fill="#1e293b"/>',
        # Corner pixel accents
        '<rect x="2" y="2" width="1" height="1" fill="#34d399"/>',
        '<rect x="237" y="2" width="1" height="1" fill="#38bdf8"/>',
        '<rect x="2" y="33" width="1" height="1" fill="#38bdf8"/>',
        '<rect x="237" y="33" width="1" height="1" fill="#34d399"/>',
    ]

    # Top-left & top-right pixel labels
    parts.extend(draw_pixel_text("CODE FOOTPRINT", 8, 4, "#f8fafc", "#020617", scale=1))
    top_lang = languages[0] if languages else {"name": "PYTHON", "pct": 100.0}
    badge_txt = f"{top_lang['name']} {top_lang['pct']:.1f}%"
    bx = gw - text_pixel_width(badge_txt, 1) - 8
    parts.extend(draw_pixel_text(badge_txt, bx, 4, "#34d399", "#020617", scale=1))

    # Segmented pixel bar (x=8..232 -> width=224, y=13..16 -> height=4)
    bar_x0, bar_y, bar_w, bar_h = 8, 13, 224, 4
    parts.append(f'<rect x="{bar_x0}" y="{bar_y}" width="{bar_w}" height="{bar_h}" fill="#172033"/>')

    cursor = bar_x0
    for idx, lang in enumerate(languages):
        col = LANG_COLORS.get(lang["name"], "#94a3b8")
        seg_w = max(2, round((lang["pct"] / 100.0) * bar_w))
        if idx == len(languages) - 1:
            seg_w = max(1, (bar_x0 + bar_w) - cursor)
        else:
            seg_w = min(seg_w, (bar_x0 + bar_w) - cursor)
        if seg_w <= 0:
            continue
        parts.append(f'<rect x="{cursor}" y="{bar_y}" width="{seg_w}" height="{bar_h}" fill="{col}"/>')
        parts.append(f'<rect x="{cursor}" y="{bar_y}" width="{seg_w}" height="1" fill="#ffffff" opacity="0.25"/>')
        cursor += seg_w

    # Animated subtle pixel glint sweeping across the bar
    parts.append(
        f'<g opacity="0">'
        f'<rect x="{bar_x0}" y="{bar_y}" width="6" height="{bar_h}" fill="#ffffff"/>'
        f'<animateTransform attributeName="transform" type="translate" values="0,0;{bar_w - 6},0;{bar_w - 6},0" keyTimes="0;0.35;1" dur="5.5s" repeatCount="indefinite"/>'
        f'<animate attributeName="opacity" values="0;0.35;0.35;0;0" keyTimes="0;0.05;0.3;0.36;1" dur="5.5s" repeatCount="indefinite"/>'
        f"</g>"
    )

    # 2x3 pixel legend grid
    short_names = {"JavaScript": "JS", "TypeScript": "TS"}
    for idx, lang in enumerate(languages[:6]):
        col = LANG_COLORS.get(lang["name"], "#94a3b8")
        col_idx = idx % 3
        row_idx = idx // 3
        lx = 8 + col_idx * 78
        ly = 20 + row_idx * 8
        label = f"{short_names.get(lang['name'], lang['name'])} {lang['pct']:.1f}%"
        parts.append(f'<rect x="{lx}" y="{ly + 1}" width="3" height="3" fill="{col}"/>')
        parts.extend(draw_pixel_text(label, lx + 5, ly, "#cbd5e1", None, scale=1))

    LANG_BAR_PATH.parent.mkdir(parents=True, exist_ok=True)
    svg = (
        f'<svg width="{gw * scale}" height="{gh * scale}" viewBox="0 0 {gw} {gh}" '
        f'shape-rendering="crispEdges" xmlns="http://www.w3.org/2000/svg" '
        f'role="img" aria-label="Code Footprint Language Breakdown">\n'
        + "\n".join(parts)
        + "\n</svg>\n"
    )
    LANG_BAR_PATH.write_text(svg, encoding="utf-8")
    print(f"Wrote {LANG_BAR_PATH}")


def write_skyline_svg(data: dict) -> None:
    """Render an 8-bit pixel-city skyline contribution graph SVG from 52-week GraphQL data."""
    gw, gh = 240, 86
    scale = 4
    weeks = data.get("calendar_weeks", [])
    months = data.get("calendar_months", [])
    total = data["total_contributions"]

    parts: list[str] = [
        f'<rect x="0" y="0" width="{gw}" height="{gh}" fill="#0d081d"/>',
        f'<rect x="0" y="0" width="{gw}" height="1" fill="#231942"/>',
        f'<rect x="0" y="{gh - 1}" width="{gw}" height="1" fill="#231942"/>',
    ]

    # Top header text
    handle_txt = f"@{USERNAME}"
    parts.extend(draw_pixel_text(handle_txt, 10, 5, "#f472b6", "#05030d", scale=1))
    count_txt = f"{total:,} CONTRIBUTIONS (12M)"
    cx = gw - text_pixel_width(count_txt, 1) - 10
    parts.extend(draw_pixel_text(count_txt, cx, 5, "#94a3b8", "#05030d", scale=1))

    # Twinkling stars and 4-point pixel sparkles in upper sky
    sparkles = [
        (16, 18, "#e2e8f0", True), (46, 22, "#94a3b8", False), (88, 16, "#f472b6", True),
        (124, 24, "#cbd5e1", False), (156, 19, "#38bdf8", True), (192, 16, "#fde047", True),
        (220, 22, "#e2e8f0", False),
    ]
    for sx, sy, col, blink in sparkles:
        dur = f"{2.6 + (sx % 3) * 0.7:.1f}s"
        anim = f'<animate attributeName="opacity" values="1;0.25;1" dur="{dur}" repeatCount="indefinite"/>' if blink else ""
        parts.append(
            f'<g opacity="0.85">'
            f'<rect x="{sx}" y="{sy - 1}" width="1" height="3" fill="{col}"/>'
            f'<rect x="{sx - 1}" y="{sy}" width="3" height="1" fill="{col}"/>'
            f"{anim}</g>"
        )

    tiny_stars = [
        (28, 28), (34, 17), (62, 31), (74, 21), (104, 29), (112, 18),
        (138, 32), (144, 15), (170, 28), (182, 23), (206, 27), (228, 31),
    ]
    for tx, ty in tiny_stars:
        parts.append(f'<rect x="{tx}" y="{ty}" width="1" height="1" fill="#64748b" opacity="0.7"/>')

    # Weekly skyline towers (x starts at 14, 4px pitch -> 53*4 = 212px)
    base_y = 71
    week_totals = [sum(d["contributionCount"] for d in w["contributionDays"]) for w in weeks]
    max_week = max(week_totals) if week_totals and max(week_totals) > 0 else 1

    start_x = 14
    for w_idx, w in enumerate(weeks[:53]):
        days = w["contributionDays"]
        w_sum = sum(d["contributionCount"] for d in days)
        bx = start_x + w_idx * 4

        if w_sum == 0:
            # Low ground pedestal
            parts.append(f'<rect x="{bx}" y="{base_y - 3}" width="3" height="3" fill="#1b1433"/>')
            parts.append(f'<rect x="{bx}" y="{base_y - 3}" width="3" height="1" fill="#4c1d95" opacity="0.75"/>')
            parts.append(f'<rect x="{bx + 1}" y="{base_y - 1}" width="1" height="1" fill="#475569" opacity="0.5"/>')
            continue

        height = 6 + round(((w_sum / max_week) ** 0.72) * 44)
        by = base_y - height
        parts.append(f'<rect x="{bx}" y="{by}" width="3" height="{height}" fill="#231942"/>')

        # Roof cap color by intensity
        roof_col = "#34d399" if w_sum >= max_week * 0.65 else ("#38bdf8" if w_sum >= max_week * 0.3 else "#f472b6")
        parts.append(f'<rect x="{bx}" y="{by}" width="3" height="1" fill="{roof_col}"/>')

        # Lit pixel windows inside tower
        win_colors = ("#fde047", "#f472b6", "#38bdf8", "#a78bfa")
        for wy in range(by + 2, base_y - 1, 2):
            for col_off in (0, 2):
                seed = (w_idx * 13 + wy * 7 + col_off * 5) % 11
                day_val = days[(wy + col_off) % len(days)]["contributionCount"] if days else 0
                if day_val > 0 or seed < 4:
                    wcol = win_colors[(w_idx + wy + col_off) % len(win_colors)]
                    if seed == 0:
                        parts.append(
                            f'<rect x="{bx + col_off}" y="{wy}" width="1" height="1" fill="{wcol}">'
                            f'<animate attributeName="opacity" values="1;0.2;1" dur="3.8s" begin="{(w_idx % 5)*0.4:.1f}s" repeatCount="indefinite"/>'
                            f"</rect>"
                        )
                    else:
                        parts.append(f'<rect x="{bx + col_off}" y="{wy}" width="1" height="1" fill="{wcol}" opacity="0.9"/>')

    # Dashed baseline under skyline
    for gx in range(12, 228, 4):
        parts.append(f'<rect x="{gx}" y="73" width="3" height="1" fill="#fb7185" opacity="0.75"/>')

    # Month labels along bottom (skip first if partial < 2 weeks so labels don't collide)
    w_cursor = 0
    for m_idx, m in enumerate(months):
        tw = m["totalWeeks"]
        if not (m_idx == 0 and tw < 2) and w_cursor < 51:
            mx = start_x + w_cursor * 4
            if mx <= 216:
                parts.extend(draw_pixel_text(m["name"][:3].upper(), mx, 77, "#94a3b8", None, scale=1))
        w_cursor += tw

    SKYLINE_PATH.parent.mkdir(parents=True, exist_ok=True)
    svg = (
        f'<svg width="{gw * scale}" height="{gh * scale}" viewBox="0 0 {gw} {gh}" '
        f'shape-rendering="crispEdges" xmlns="http://www.w3.org/2000/svg" '
        f'role="img" aria-label="GitHub Skyline Contribution Graph — {total} contributions">\n'
        + "\n".join(parts)
        + "\n</svg>\n"
    )
    SKYLINE_PATH.write_text(svg, encoding="utf-8")
    print(f"Wrote {SKYLINE_PATH}")


def render_stats_block(data: dict) -> str:
    """Render highlighted contributions summary, skyline, per-repo table, and pixel language bar."""
    summary = (
        f"> $\\color{{#34d399}}\\textsf{{\\textbf{{★ 12-MONTH HIGHLIGHTS}}}}$ — "
        f"**`{data['total_contributions']:,}` contributions** · "
        f"**`{data['commits']:,}` commits** · **`{data['prs']:,}` pull requests** · "
        f"**`{data['reviews']:,}` PR reviews** · **`{data['issues']:,}` issues** · "
        f"**`{data['stars']:,}` stars**\n"
    )

    skyline_img = (
        '<div align="center">\n'
        '  <img alt="Pixel Skyline Contribution Graph" src="./assets/contrib-skyline.svg" width="100%" />\n'
        "</div>"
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
        repo_table.append(
            f"| [`{short}`]({r['url']}) | `{r['commits']}` | `{r['prs']}` | `{r['reviews']}` | {note} |"
        )
    repo_table.extend(["", "</details>"])

    lang_img = (
        '<div align="center">\n'
        '  <img alt="Code Footprint — Language Breakdown" src="./assets/lang-bar.svg" width="100%" />\n'
        "</div>"
    )

    return "\n".join([summary, skyline_img, "", *repo_table, "", lang_img])


def replace_section(content: str, start: str, end: str, body: str) -> str:
    """Replace text between HTML comment markers."""
    pattern = re.compile(rf"{re.escape(start)}.*?{re.escape(end)}", re.DOTALL)
    if not pattern.search(content):
        raise ValueError(f"Missing markers {start} / {end} in README.md")
    return pattern.sub(lambda _: f"{start}\n{body}\n{end}", content, count=1)


def render_projects_block() -> str:
    """Render glossy, image-free interactive project tiles from projects.json."""
    projects = json.loads(PROJECTS_PATH.read_text(encoding="utf-8"))
    if not projects:
        return "_No featured repositories configured in `projects.json`._"

    lines = ["<table>"]
    for idx in range(0, len(projects), 2):
        lines.append("  <tr>")
        pair = projects[idx : idx + 2]
        colspan = ' colspan="2"' if len(pair) == 1 else ""
        width_attr = ' width="50%"' if len(pair) == 2 else ""
        for p in pair:
            repo_url = f"https://github.com/{p['repo']}"
            badge = p["badge"].replace("&", r"\&")
            status = p["status"].replace("&", r"\&")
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
    content = README_PATH.read_text(encoding="utf-8")
    if PROJECTS_START in content and PROJECTS_END in content:
        content = replace_section(content, PROJECTS_START, PROJECTS_END, render_projects_block())
    content = replace_section(content, WORKING_START, WORKING_END, render_working_block(data))
    content = replace_section(content, STATS_START, STATS_END, render_stats_block(data))
    README_PATH.write_text(content, encoding="utf-8")
    write_lang_bar_svg(data["languages"])
    write_skyline_svg(data)
    write_sky(xp=data["total_contributions"])
    print("Updated PROJECTS, WORKING, STATS, lang-bar, skyline, and pixel-sky XP.")


if __name__ == "__main__":
    main()
