#!/usr/bin/env python3
"""Generate dependency-free SVG summaries of public GitHub activity in dark and light themes."""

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

THEMES = {
    "dark": {
        "bg": ("#080c18", "#120f2a"),
        "border": "#2a2f4a",
        "label": "#a5b0d0",
        "value": "#f0f3ff",
        "caption": "#5a6382",
        "metric": "#f0f3ff",
        "bars": ("#00d4ff", "#8b5cf6", "#10b981", "#f59e0b", "#f97316"),
        "card_bg": "#141828",
        "accent_bar": "#00d4ff",
    },
    "light": {
        "bg": ("#f6f7fc", "#eeedf6"),
        "border": "#c8cce0",
        "label": "#4a5578",
        "value": "#1a1f36",
        "caption": "#7c829e",
        "metric": "#1a1f36",
        "bars": ("#0891b2", "#7c3aed", "#059669", "#d97706", "#ea580c"),
        "card_bg": "#ffffff",
        "accent_bar": "#0891b2",
    },
}


def get_json(url: str) -> dict | list:
    request = urllib.request.Request(
        url,
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": "profile-stats",
            "X-GitHub-Api-Version": "2022-11-28",
        },
    )
    with urllib.request.urlopen(request, timeout=20) as response:
        return json.load(response)


def render(theme: str) -> str:
    t = THEMES[theme]
    profile = get_json(f"{API}/users/{USERNAME}")
    repos = get_json(
        f"{API}/users/{USERNAME}/repos?per_page=100&type=owner&sort=updated"
    )
    if not isinstance(profile, dict) or not isinstance(repos, list):
        raise TypeError("GitHub API returned an unexpected response shape")

    original = [r for r in repos if not r.get("fork", False)]
    stars = sum(int(r.get("stargazers_count", 0)) for r in original)
    languages = Counter(r["language"] for r in original if r.get("language"))
    top_langs = languages.most_common(5)
    max_count = max((c for _, c in top_langs), default=1)
    updated = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    repo_count = int(profile.get("public_repos", 0))

    bars_svg = []
    for i, (lang, count) in enumerate(top_langs):
        y = 130 + i * 28
        w = round(240 * count / max_count)
        safe = html.escape(lang)
        bars_svg.append(
            f'<text x="380" y="{y + 13}" fill="{t["label"]}" class="label">{safe}</text>'
            f'<rect x="500" y="{y}" width="{w}" height="16" rx="8" fill="{t["bars"][i]}"/>'
            f'<text x="755" y="{y + 13}" fill="{t["value"]}" class="val">{count}</text>'
        )
    if not bars_svg:
        bars_svg.append(
            f'<text x="380" y="143" fill="{t["label"]}" class="label">No public language data</text>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="900" height="300" viewBox="0 0 900 300" role="img" aria-labelledby="stats-t stats-d">
  <title id="stats-t">GitHub public activity for {USERNAME}</title>
  <desc id="stats-d">{repo_count} public repos, {stars} stars, top languages by repo count. Updated {updated}.</desc>
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{t['bg'][0]}"/><stop offset="1" stop-color="{t['bg'][1]}"/></linearGradient>
    <pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M32 0H0V32" fill="none" stroke="{t['border']}" stroke-opacity=".06"/></pattern>
    <style>
      .label {{ font: 13px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace; }}
      .val {{ font: 13px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace; }}
      .metric {{ fill: {t['metric']}; font: 700 36px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace; }}
      .unit {{ fill: {t['caption']}; font: 700 10px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace; letter-spacing: 1.5px; }}
      .caption {{ fill: {t['caption']}; font: 10px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace; letter-spacing: 1px; }}
    </style>
  </defs>
  <rect width="900" height="300" rx="16" fill="url(#bg)"/>
  <rect width="900" height="300" rx="16" fill="url(#grid)"/>

  <!-- Title -->
  <text x="32" y="30" class="caption">PUBLIC REPOSITORY SNAPSHOT</text>

  <!-- Metric cards -->
  <rect x="24" y="50" width="160" height="68" rx="10" fill="{t['card_bg']}" stroke="{t['bars'][0]}" stroke-opacity=".3"/>
  <text x="104" y="86" class="metric" text-anchor="middle">{repo_count}</text>
  <text x="104" y="108" class="unit" text-anchor="middle">PUBLIC REPOS</text>

  <rect x="200" y="50" width="160" height="68" rx="10" fill="{t['card_bg']}" stroke="{t['bars'][1]}" stroke-opacity=".3"/>
  <text x="280" y="86" class="metric" text-anchor="middle">{stars}</text>
  <text x="280" y="108" class="unit" text-anchor="middle">STARS</text>

  <!-- Language section -->
  <text x="380" y="108" class="caption">PRIMARY LANGUAGE (REPO COUNT)</text>
  {''.join(bars_svg)}

  <text x="32" y="285" class="caption">SOURCE: GITHUB PUBLIC REST API · UPDATED {updated}</text>
</svg>
"""


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    for theme in ("dark", "light"):
        suffix = "-light" if theme == "light" else ""
        output = ASSETS / f"github-stats{suffix}.svg"
        output.write_text(render(theme), encoding="utf-8")
        print(f"Wrote {output.relative_to(ASSETS.parent)}")


if __name__ == "__main__":
    main()
