# Profile README maintenance

The profile is the `safaltasaxena/safaltasaxena` repository. These files are local changes only until you choose to commit and push them.

## First-time setup

1. Enable GitHub Actions for the profile repository.
2. Open **Actions → Profile activity → Run workflow** and run it on the default branch.
3. The workflow replaces the contribution placeholders and refreshes `assets/github-stats.svg`. It runs again weekly.
4. No personal access token or repository secret is required. The workflow has only `contents: write` permission so it can commit generated assets.

The statistics image uses GitHub's unauthenticated public REST API. It reports the public repository count, stars on non-fork repositories, and a count of non-fork repositories by GitHub's primary-language classification. It does not expose private repository names or private contribution data.

## Updating profile details

- Keep project claims tied to public repository code and documentation. Do not link private/client repositories or describe client implementation details.
- LeetCode and CodeChef URLs are taken from the GitHub profile's public social links. Update ratings and solved counts only after checking those live profiles.
- Add a resume link only after uploading an approved public copy; do not commit a private or confidential resume.
- Recheck academic period and CGPA whenever the figure changes.
- Keep “Exploring” technologies separate from skills demonstrated in public projects.
- If changing colors, update both light and dark variants under `assets/`.

## Widget choices

- The hero and terminal are local SVGs so their layout and theme variants do not depend on a hosted banner or typing service. Their simple SVG animations degrade to readable static text.
- Platane/snk is used for the contribution animation because it generates theme-specific SVGs from the actual contribution calendar. Its action is pinned to a verified commit; GitHub Actions checks out a verified `actions/checkout` commit.
- The local stats SVG is generated from GitHub's public REST API instead of relying on an external stats-card server.
- Capsule Render and readme-typing-svg were not added because custom local graphics cover the same role without a runtime service dependency. Pac-Man was not chosen because the game treatment is less aligned with a restrained engineering portfolio. Metrics and profile-3D-contrib add more visual surface and token/workflow configuration than this profile needs. Shields are reserved for a few cases where a badge communicates information better than text; a badge wall is intentionally avoided. Technology categories use small local SVG glyphs and text instead of remote icon endpoints.

## Manual link review

The current README links LinkedIn, email, GitHub, LeetCode, CodeChef, and each featured public project. A resume link is omitted until an approved public copy is available.
