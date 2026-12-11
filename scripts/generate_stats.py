"""Generate theme-aware dark and light GitHub stats SVGs for ithyaash3090."""

from __future__ import annotations

import html
import json
import os
import subprocess
import urllib.request
from pathlib import Path

USERNAME = os.environ.get("GITHUB_USERNAME", "ithyaash3090")
ROOT = Path(__file__).resolve().parent.parent
ASSETS_DIR = ROOT / "assets"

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
    }
    repositories(first: 50, ownerAffiliations: OWNER, isFork: false) {
      totalCount
      nodes {
        stargazerCount
        languages(first: 8, orderBy: {field: SIZE, direction: DESC}) {
          edges {
            size
            node {
              name
              color
            }
          }
        }
      }
    }
  }
}
"""

THEMES = {
    "dark": {
        "bg": "#10161e",
        "card_bg": "#161e29",
        "border": "#232c38",
        "crosshair": "#475569",
        "title": "#f8fafc",
        "text": "#cbd5e1",
        "muted": "#7c8b9e",
        "accent": "#10b981",
        "accent_alt": "#38bdf8",
        "bar_bg": "#1a2330",
    },
    "light": {
        "bg": "#ffffff",
        "card_bg": "#f1f5f9",
        "border": "#dbe2ea",
        "crosshair": "#94a3b8",
        "title": "#0f172a",
        "text": "#334155",
        "muted": "#64748b",
        "accent": "#059669",
        "accent_alt": "#0284c7",
        "bar_bg": "#e2e8f0",
    },
}

IGNORED_LANGUAGES = {"Batchfile", "Inno Setup", "Makefile", "Shell"}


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


def fetch_github_stats(username: str, token: str) -> dict:
    """Fetch contribution counts, stars, and language bytes via GraphQL."""
    payload = json.dumps({"query": GRAPHQL_QUERY, "variables": {"login": username}}).encode("utf-8")
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=payload,
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "profile-stats-generator",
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

    total_stars = sum(repo["stargazerCount"] for repo in repos)
    lang_totals: dict[str, dict[str, int | str]] = {}
    for repo in repos:
        for edge in repo["languages"]["edges"]:
            name = edge["node"]["name"]
            if name in IGNORED_LANGUAGES:
                continue
            color = edge["node"]["color"] or "#8b949e"
            if name not in lang_totals:
                lang_totals[name] = {"size": 0, "color": color}
            lang_totals[name]["size"] = int(lang_totals[name]["size"]) + int(edge["size"])

    sorted_langs = sorted(lang_totals.items(), key=lambda kv: int(kv[1]["size"]), reverse=True)
    top_langs = sorted_langs[:5]
    other_bytes = sum(int(item[1]["size"]) for item in sorted_langs[5:])
    if other_bytes > 0:
        top_langs.append(("Other", {"size": other_bytes, "color": "#8b949e"}))

    total_bytes = sum(int(item[1]["size"]) for item in top_langs) or 1
    languages = [
        {
            "name": name,
            "color": str(info["color"]),
            "pct": (int(info["size"]) / total_bytes) * 100.0,
        }
        for name, info in top_langs
    ]

    return {
        "total_contributions": contrib["contributionCalendar"]["totalContributions"],
        "commits": contrib["totalCommitContributions"],
        "prs": contrib["totalPullRequestContributions"],
        "reviews": contrib["totalPullRequestReviewContributions"],
        "issues": contrib["totalIssueContributions"],
        "stars": total_stars,
        "repos": user["repositories"]["totalCount"],
        "languages": languages,
    }


def render_svg(stats: dict, theme_name: str) -> str:
    """Render a clean 900x195 SVG stats + top languages card."""
    t = THEMES[theme_name]

    metric_items = [
        ("Commits", f"{stats['commits']:,}"),
        ("Pull Requests", f"{stats['prs']:,}"),
        ("PR Reviews", f"{stats['reviews']:,}"),
        ("Issues", f"{stats['issues']:,}"),
        ("Repo Stars", f"{stats['stars']:,}"),
        ("Owned Repos", f"{stats['repos']:,}"),
    ]

    metric_svg_parts = []
    for idx, (label, value) in enumerate(metric_items):
        col = idx % 2
        row = idx // 2
        x = 32 + col * 195
        y = 108 + row * 28
        metric_svg_parts.append(
            f'<text x="{x}" y="{y}" fill="{t["muted"]}" font-size="12.5" font-weight="500">{html.escape(label)}</text>'
            f'<text x="{x + 172}" y="{y}" fill="{t["text"]}" font-size="13" font-weight="700" text-anchor="end">{html.escape(value)}</text>'
        )

    bar_x = 482
    bar_y = 74
    bar_w = 384
    bar_h = 10
    bar_segments = []
    cursor = float(bar_x)
    for idx, lang in enumerate(stats["languages"]):
        seg_w = (lang["pct"] / 100.0) * bar_w
        if idx == len(stats["languages"]) - 1:
            seg_w = max(0.0, (bar_x + bar_w) - cursor)
        bar_segments.append(
            f'<rect x="{cursor:.2f}" y="{bar_y}" width="{seg_w:.2f}" height="{bar_h}" fill="{lang["color"]}"/>'
        )
        cursor += seg_w

    legend_parts = []
    for idx, lang in enumerate(stats["languages"]):
        col = idx % 2
        row = idx // 2
        lx = 482 + col * 196
        ly = 110 + row * 28
        legend_parts.append(
            f'<circle cx="{lx + 5}" cy="{ly - 4}" r="4.5" fill="{lang["color"]}"/>'
            f'<text x="{lx + 16}" y="{ly}" fill="{t["text"]}" font-size="12.5" font-weight="600">{html.escape(lang["name"])}</text>'
            f'<text x="{lx + 178}" y="{ly}" fill="{t["muted"]}" font-size="12" font-weight="500" text-anchor="end">{lang["pct"]:.1f}%</text>'
        )

    return f"""<svg width="900" height="196" viewBox="0 0 900 196" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="GitHub Activity &amp; Language Breakdown">
  <defs>
    <clipPath id="langBarClip">
      <rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="5"/>
    </clipPath>
  </defs>

  <g font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif">
    <!-- Left Card: GitHub Activity -->
    <rect x="0.75" y="0.75" width="438.5" height="194.5" rx="10" fill="{t["bg"]}" stroke="{t["border"]}" stroke-width="1.5"/>
    <text x="32" y="36" fill="{t["accent"]}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="11" font-weight="700" letter-spacing="1.2">01 // GITHUB ACTIVITY (12M)</text>
    <text x="32" y="72" fill="{t["title"]}" font-size="28" font-weight="800">{stats["total_contributions"]:,}</text>
    <text x="406" y="70" fill="{t["muted"]}" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-weight="500" text-anchor="end">TOTAL CONTRIBUTIONS</text>
    <line x1="32" y1="84" x2="406" y2="84" stroke="{t["border"]}" stroke-width="1"/>
    {''.join(metric_svg_parts)}

    <!-- Right Card: Language Breakdown -->
    <rect x="452.75" y="0.75" width="446.5" height="194.5" rx="10" fill="{t["bg"]}" stroke="{t["border"]}" stroke-width="1.5"/>
    <text x="482" y="36" fill="{t["accent_alt"]}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="11" font-weight="700" letter-spacing="1.2">02 // REPOSITORY FOOTPRINT</text>
    <text x="482" y="60" fill="{t["muted"]}" font-size="12.5" font-weight="500">Code distribution across primary repositories</text>
    <rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="5" fill="{t["bar_bg"]}"/>
    <g clip-path="url(#langBarClip)">
      {''.join(bar_segments)}
    </g>
    {''.join(legend_parts)}
  </g>
</svg>
"""


def main() -> None:
    """Entry point to generate dark and light stats SVGs."""
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    token = resolve_token()
    stats = fetch_github_stats(USERNAME, token)
    for theme in ("dark", "light"):
        out_path = ASSETS_DIR / f"stats-{theme}.svg"
        out_path.write_text(render_svg(stats, theme), encoding="utf-8")
        print(f"Wrote {out_path}")


if __name__ == "__main__":
    main()
