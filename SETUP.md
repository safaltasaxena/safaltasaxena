# Profile README maintenance

The profile is the `safaltasaxena/safaltasaxena` repository. These files are local changes only until you choose to commit and push them.

## First-time setup

1. Enable GitHub Actions for the profile repository.
2. Open **Actions → Profile activity → Run workflow** and run it on the default branch.
3. The workflow generates:
   - Contribution snake animations (`assets/contribution-snake*.svg`)
   - 3D contribution graph (`assets/contrib-3d-dark.svg`, `assets/contrib-3d-light.svg`)
   - Public repository statistics (`assets/github-stats*.svg`)
4. It runs again weekly (Monday 04:17 UTC).
5. No personal access token or repository secret is required beyond the default `GITHUB_TOKEN`. The workflow has only `contents: write` permission.

## External service dependencies

| Service | Used for | Fallback |
|---|---|---|
| [GitHub Readme Streak Stats](https://github.com/DenverCoder1/github-readme-streak-stats) | Streak card in README | Remove the `<img>` tag |
| [GitHub Readme Stats](https://github.com/anuraghazra/github-readme-stats) | Top languages card | Remove the `<img>` tag |
| [LeetCard](https://github.com/JacobLinCool/LeetCode-Stats-Card) | LeetCode heatmap | Remove the `<img>` tag |
| [Skill Icons](https://github.com/tandpfun/skill-icons) | Technology icons | Replace with text |
| [Platane/snk](https://github.com/Platane/snk) | Contribution snake | Workflow-generated; already local |
| [3D Contrib](https://github.com/yoshi389111/github-profile-3d-contrib) | 3D contribution chart | Workflow-generated; already local |
| Local `scripts/update_github_stats.py` | Stats SVG | Workflow-generated; already local |

External badge services (streak, top-langs, leetcard, skill-icons) are loaded at view time and may occasionally be slow or down. All custom SVG assets and the stats card are self-generated and committed to the repo.

## Asset inventory

```
assets/
├── hero.svg / hero-light.svg             — Neural network hero banner
├── terminal.svg / terminal-light.svg     — Boot sequence terminal
├── ai-architecture.svg / -light.svg      — Agentic AI pipeline diagram
├── backend-infra.svg / -light.svg        — Backend infrastructure diagram
├── telemetry.svg / -light.svg            — Engineering metrics dashboard
├── footer.svg / footer-light.svg         — Animated footer
├── github-stats.svg / -light.svg         — Auto-generated stats card
├── contribution-snake.svg / -dark.svg    — Auto-generated snake animation
├── contrib-3d-dark.svg / -light.svg      — Auto-generated 3D contributions
├── projects/
│   ├── voice-agent.svg                   — Mini architecture diagram
│   ├── smart-assistant.svg               — Mini architecture diagram
│   └── agent-doctor.svg                  — Mini architecture diagram
├── icons/                                — Legacy category icons (unused by new README)
└── hero-mobile*.svg, terminal-mobile*.svg — Legacy mobile variants (unused)
```

## Design system

- **Dark:** Midnight navy (`#080c18` → `#120f2a`) with electric cyan (`#00d4ff`), violet (`#8b5cf6`), emerald (`#10b981`)
- **Light:** Soft indigo (`#f6f7fc` → `#eeedf6`) with deeper accent variants
- **Typography:** `ui-monospace, SFMono-Regular, Menlo, Consolas, monospace`
- **Animations:** SVG SMIL (animate, animateMotion) with animated dash patterns, opacity pulses, and staggered fade-ins
- All custom SVGs include dark and light variants using `<picture>` / `<source media="(prefers-color-scheme: light)">`

## Updating profile details

- Keep project claims tied to public repository code and documentation. Do not link private/client repositories or describe client implementation details.
- LeetCode and CodeChef URLs are taken from the GitHub profile's public social links. Update ratings and solved counts only after checking those live profiles.
- Add a resume link only after uploading an approved public copy; do not commit a private or confidential resume.
- Recheck academic period and CGPA whenever the figure changes.
- Update engineering telemetry metrics in `assets/telemetry.svg` and `assets/telemetry-light.svg` when project metrics change.
- If changing colors, update both light and dark variants consistently across all SVG pairs.

## GitHub rendering notes

- SVGs use SMIL animations (`<animate>`, `<animateMotion>`) which GitHub renders correctly.
- No JavaScript or iframes are used. `<foreignObject>` is avoided for compatibility.
- `<picture>` elements with `<source media="(prefers-color-scheme: ...)">` handle light/dark switching.
- `<filter>` elements (Gaussian blur for node glow) render on GitHub desktop; they degrade to sharp edges on some mobile clients.
- External service images are loaded via `<img>` through GitHub's camo proxy and may cache for up to 24 hours.
