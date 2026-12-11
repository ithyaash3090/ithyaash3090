"""Update live CLI-style GitHub activity and language bars inside README.md."""

from __future__ import annotations

import json
import os
import re
import subprocess
import urllib.request
from pathlib import Path

USERNAME = os.environ.get("GITHUB_USERNAME", "ithyaash3090")
ROOT = Path(__file__).resolve().parent.parent
README_PATH = ROOT / "README.md"

START_MARKER = "<!-- STATS:START -->"
END_MARKER = "<!-- STATS:END -->"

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
            }
          }
        }
      }
    }
  }
}
"""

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

    total_stars = sum(repo["stargazerCount"] for repo in repos)
    lang_totals: dict[str, int] = {}
    for repo in repos:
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
    languages = [
        {"name": name, "pct": (size / total_bytes) * 100.0}
        for name, size in top_langs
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


def make_bar(pct: float, width: int = 24) -> str:
    """Build a crisp Unicode block progress bar."""
    filled = round((pct / 100.0) * width)
    filled = max(0, min(width, filled))
    return ("█" * filled) + ("░" * (width - filled))


def render_markdown_block(stats: dict) -> str:
    """Render a clean CLI-style text telemetry block for README.md."""
    lang_lines = []
    for lang in stats["languages"]:
        bar = make_bar(lang["pct"], width=24)
        lang_lines.append(f"{lang['name']:<12} {bar}  {lang['pct']:5.1f}%")

    lines = [
        "```text",
        f"contributions (12m) : {stats['total_contributions']:,}   "
        f"commits : {stats['commits']:,}   "
        f"PRs : {stats['prs']:,}   "
        f"reviews : {stats['reviews']:,}   "
        f"issues : {stats['issues']:,}   "
        f"stars : {stats['stars']:,}",
        "",
        *lang_lines,
        "```",
    ]
    return "\n".join(lines)


def update_readme(block: str) -> None:
    """Replace content between STATS markers in README.md."""
    content = README_PATH.read_text(encoding="utf-8")
    pattern = re.compile(
        rf"{re.escape(START_MARKER)}.*?{re.escape(END_MARKER)}",
        re.DOTALL,
    )
    replacement = f"{START_MARKER}\n{block}\n{END_MARKER}"
    if not pattern.search(content):
        raise ValueError("Missing STATS markers in README.md")
    updated = pattern.sub(replacement, content, count=1)
    README_PATH.write_text(updated, encoding="utf-8")


def main() -> None:
    """Fetch live stats and update README.md."""
    token = resolve_token()
    stats = fetch_github_stats(USERNAME, token)
    block = render_markdown_block(stats)
    update_readme(block)
    print("Updated README.md stats block.")


if __name__ == "__main__":
    main()
