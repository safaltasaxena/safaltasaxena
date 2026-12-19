<p align="center">
  <picture>
    <source media="(max-width: 600px) and (prefers-color-scheme: light)" srcset="assets/hero-mobile-light.svg">
    <source media="(max-width: 600px)" srcset="assets/hero-mobile.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/hero-light.svg">
    <img src="assets/hero.svg" alt="Safalta Saxena — Software Engineering × Applied AI">
  </picture>
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/safalta-saxena-08892a302/">LinkedIn</a>
  &nbsp;·&nbsp;
  <a href="mailto:safaltasaxena7@gmail.com">Email</a>
  &nbsp;·&nbsp;
  <a href="https://leetcode.com/u/lively_fish_62/">LeetCode</a>
  &nbsp;·&nbsp;
  <a href="https://www.codechef.com/users/lively_fish_62">CodeChef</a>
  &nbsp;·&nbsp;
  <a href="https://github.com/safaltasaxena">GitHub</a>
</p>

<p align="center">
  <picture>
    <source media="(max-width: 600px) and (prefers-color-scheme: light)" srcset="assets/terminal-mobile-light.svg">
    <source media="(max-width: 600px)" srcset="assets/terminal-mobile.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/terminal-light.svg">
    <img src="assets/terminal.svg" alt="Terminal introduction: Safalta Saxena, a KIIT CSE student focused on backend systems, applied AI, and agentic workflows">
  </picture>
</p>

> **Freelance AI Engineer · Socivo, UK** — working on Trace, a marketing intelligence and measurement platform. Public details are intentionally limited to protect client and product information.

**Third-year B.Tech Computer Science student at KIIT University** building software at the intersection of backend engineering and applied AI. I care about systems that are testable, observable, and safe to act—not just convincing demos.

**Selected milestones** · ICDCIT Hackathon winner · NSUT Thinkers Quest **#7 / 757** · Smart India Hackathon internal shortlist **Top 40 / 520** · Adobe India Hackathon **Round 1**

---

## Selected work

### [Voice Browser Agent](https://github.com/safaltasaxena/extension)
Voice-first Chrome extension for inspecting pages, navigating sites, and completing browser tasks with explicit human approval for consequential actions.

`Chrome MV3` `React` `FastAPI` `Groq tool calling` `Supabase` `PostgreSQL RLS`

<details>
  <summary>Architecture & engineering notes</summary>

- A Manifest V3 side panel communicates through a service worker and content scripts with a bounded FastAPI agent loop.
- Browser actions target observed element references; stale observations are rejected and actions are checked against the resulting DOM or URL.
- Approval, pause, resume, cancellation, and clarification are first-class task states. User-scoped persistence uses Supabase Auth and PostgreSQL row-level security.
- The repository documents offline backend, frontend/accessibility, and browser-regression suites. It also documents adapted open-source primitives in its third-party notices.

</details>

### [Zerofy](https://github.com/safaltasaxena/Zerofy)
Multi-agent travel planner that combines session-aware conversations with search- and weather-backed itinerary recommendations.

`Python` `Google ADK` `FastAPI` `Gemini` `Google Search` `Docker`

<details>
  <summary>Architecture & engineering notes</summary>

- A router agent delegates to focused travel agents and tools rather than putting every task in one prompt.
- FastAPI exposes planning and refinement flows; session memory keeps itinerary context across turns.
- Backend and frontend test suites are present, alongside container and deployment configuration.

</details>

### [Votai](https://github.com/safaltasaxena/Votai)
Civic information navigator designed to explain voting steps clearly and neutrally, with a deterministic fallback when the AI path is unavailable.

`React` `Vite` `FastAPI` `Gemini / Vertex AI` `Firestore` `Google Cloud Run`

<details>
  <summary>Architecture & engineering notes</summary>

- Separates the AI explanation path from a keyword-and-weighted-match fallback for core guidance.
- Uses a React frontend, FastAPI service, and Firestore-backed data; the repository includes API and AI-service tests.
- Links users to official voter services rather than making political recommendations.

</details>

### [AURA — Crowd-aware navigation assistant](https://github.com/safaltasaxena/AURA_agent)
Conversational route recommendations for crowded venues, balancing user intent with distance, crowd level, and wait time.

`React` `Express` `Gemini structured output` `Firestore` `Jest`

<details>
  <summary>Architecture & engineering notes</summary>

- Converts natural-language intent into structured data, then applies a deterministic scoring step against venue information.
- The project documents a short-lived Firestore cache, request limiting, and fallback handling around the model-backed path.
- Its proposed ranking is based on explicit venue signals rather than model-generated free-form route claims.

</details>

---

## Engineering toolkit

| Area | Demonstrated in public work |
|---|---|
| **Languages** | C, C++, Python, JavaScript |
| **AI / ML** | scikit-learn, TensorFlow/Keras, OpenCV, Gemini, Google ADK |
| **Backend** | FastAPI, Node.js, Express, REST, WebSockets |
| **Data** | PostgreSQL, Supabase, Firestore |
| **Build & delivery** | Docker, GitHub Actions, pytest, Vitest, Jest |

**Exploring:** distributed systems and system design, RAG, agent evaluation, observability, guardrails, and MCP. These are learning areas—not claims of production expertise.

<details>
  <summary>Categorized technology toolkit</summary>

| Category | Technologies |
|---|---|
| <img src="assets/icons/languages.svg" width="24" height="24" alt="Code brackets icon"> **Languages** | C, C++, Python, JavaScript |
| <img src="assets/icons/ai-ml.svg" width="24" height="24" alt="Neural network icon"> **AI / ML** | scikit-learn, TensorFlow/Keras, OpenCV, Gemini, Google ADK |
| <img src="assets/icons/backend.svg" width="24" height="24" alt="API service icon"> **Backend** | FastAPI, Node.js, Express |
| <img src="assets/icons/databases.svg" width="24" height="24" alt="Database icon"> **Databases** | PostgreSQL, Supabase, Firestore |
| <img src="assets/icons/cloud.svg" width="24" height="24" alt="Cloud icon"> **Cloud** | Google Cloud Run, Cloudflare Pages, Render |
| <img src="assets/icons/devops.svg" width="24" height="24" alt="Deployment pipeline icon"> **DevOps** | Docker, GitHub Actions |
| <img src="assets/icons/tooling.svg" width="24" height="24" alt="Developer terminal icon"> **Developer tooling** | Git, Jupyter, pytest, Vitest, Jest |

</details>

## Competitive programming

I practice data structures and algorithms in C++ alongside coursework and project work: [LeetCode](https://leetcode.com/u/lively_fish_62/) · [CodeChef](https://www.codechef.com/users/lively_fish_62). Current solved-count and rating figures are omitted because I could not verify the live profile values in this environment.

## GitHub activity

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: light)" srcset="assets/github-stats-light.svg">
    <img src="assets/github-stats.svg" alt="Automatically refreshed public repository, star, and primary-language statistics">
  </picture>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/contribution-snake-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/contribution-snake.svg">
    <img src="assets/contribution-snake.svg" alt="Animated snake traversing my GitHub contribution calendar; generated by the profile activity workflow">
  </picture>
</p>

## Current focus

Building reliable AI-backed applications: tool-using agents, browser automation, API boundaries, persistence, evaluation, and safe human-in-the-loop workflows.

---

<p align="center">
  <a href="mailto:safaltasaxena7@gmail.com">safaltasaxena7@gmail.com</a>
  &nbsp;·&nbsp;
  <a href="https://leetcode.com/u/lively_fish_62/">LeetCode</a>
  &nbsp;·&nbsp;
  <a href="https://www.codechef.com/users/lively_fish_62">CodeChef</a>
  &nbsp;·&nbsp;
  <a href="https://www.linkedin.com/in/safalta-saxena-08892a302/">LinkedIn</a>
  &nbsp;·&nbsp;
  <a href="https://github.com/safaltasaxena">GitHub</a>
</p>

<p align="center"><sub>Engineering evidence first. Client details stay private.</sub></p>
