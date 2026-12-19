#!/usr/bin/env python3
"""Generate a small, dependency-free SVG summary of public GitHub activity."""

from __future__ import annotations

import html
import json
import urllib.request
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

USERNAME = "safaltasaxena"
ASSETS = Path(__file__).resolve().parents[1] / "assets"
API = "https://api.github.com"


def get_json(url: str) -> dict | list:
    request = urllib.request.Request(
        url,
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": "safaltasaxena-profile-stats",
            "X-GitHub-Api-Version": "2022-11-28",
        },
    )
    with urllib.request.urlopen(request, timeout=20) as response:
        return json.load(response)


def render(theme: str) -> str:
    profile = get_json(f"{API}/users/{USERNAME}")
    repos = get_json(
        f"{API}/users/{USERNAME}/repos?per_page=100&type=owner&sort=updated"
    )
    if not isinstance(profile, dict) or not isinstance(repos, list):
        raise TypeError("GitHub API returned an unexpected response shape")

    original_repos = [repo for repo in repos if not repo.get("fork", False)]
    stars = sum(int(repo.get("stargazers_count", 0)) for repo in original_repos)
    languages = Counter(
        repo["language"] for repo in original_repos if repo.get("language")
    )
    top_languages = languages.most_common(5)
    max_count = max((count for _, count in top_languages), default=1)
    updated = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    if theme == "light":
        background = ("#f8f9ff", "#edf1ff")
        border = "#d6dced"
        label = "#46516d"
        value = "#1c2540"
        caption = "#66708a"
        bars_palette = ("#087eaa", "#6446d8", "#8c48c6", "#26896d", "#aa6b16")
    else:
        background = ("#10172a", "#17152e")
        border = "#343957"
        label = "#aab4d1"
        value = "#f0f3ff"
        caption = "#7783a6"
        bars_palette = ("#54d8ed", "#8570f4", "#c181f2", "#68c5a5", "#f0b765")

    bars = []
    for index, (language, count) in enumerate(top_languages):
        y = 116 + index * 29
        width = round(300 * count / max_count)
        safe_language = html.escape(language)
        bars.append(
            f'<text x="333" y="{y + 14}" fill="{label}" class="label">{safe_language}</text>'
            f'<rect x="455" y="{y}" width="{width}" height="16" rx="8" '
            f'fill="{bars_palette[index]}"/>'
            f'<text x="773" y="{y + 14}" fill="{value}" class="value">{count}</text>'
        )
    if not bars:
        bars.append(
            f'<text x="333" y="130" fill="{label}" class="label">No public language data</text>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="900" height="286" viewBox="0 0 900 286" role="img" aria-labelledby="title desc">
  <title id="title">GitHub public activity summary for {USERNAME}</title>
  <desc id="desc">{int(profile.get("public_repos", 0))} public repositories, {stars} stars on original public repositories, and a count of original repositories by primary language. Updated {updated}.</desc>
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{background[0]}"/><stop offset="1" stop-color="{background[1]}"/></linearGradient>
    <style>
      .label {{ font: 13px ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; }}
      .value {{ font: 13px ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; }}
      .metric {{ fill: {value}; font: 700 24px ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; }}
      .caption {{ fill: {caption}; font: 11px ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; letter-spacing: 1px; }}
    </style>
  </defs>
  <rect width="900" height="286" rx="18" fill="url(#bg)" stroke="{border}"/>
  <text x="32" y="36" fill="{caption}" class="caption">PUBLIC REPOSITORY SNAPSHOT</text>
  <text x="32" y="83" class="metric">{int(profile.get("public_repos", 0))}</text>
  <text x="32" y="103" fill="{caption}" class="caption">PUBLIC REPOS</text>
  <text x="182" y="83" class="metric">{stars}</text>
  <text x="182" y="103" fill="{caption}" class="caption">STARS · ORIGINAL REPOS</text>
  <text x="333" y="83" fill="{caption}" class="caption">PRIMARY LANGUAGE · ORIGINAL PUBLIC REPOS (REPO COUNT)</text>
  {''.join(bars)}
  <text x="32" y="265" fill="{caption}" class="caption">SOURCE: GITHUB PUBLIC REST API · UPDATED {updated}</text>
</svg>
"""


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    for theme in ("dark", "light"):
        output = ASSETS / ("github-stats-light.svg" if theme == "light" else "github-stats.svg")
        output.write_text(render(theme), encoding="utf-8")
        print(f"Wrote {output.relative_to(ASSETS.parent)}")


if __name__ == "__main__":
    main()
