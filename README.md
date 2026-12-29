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
  <a href="#about">About</a> &nbsp;·&nbsp;
  <a href="#experience">Experience</a> &nbsp;·&nbsp;
  <a href="#selected-projects">Projects</a> &nbsp;·&nbsp;
  <a href="#achievements">Achievements</a> &nbsp;·&nbsp;
  <a href="#toolkit">Toolkit</a> &nbsp;·&nbsp;
  <a href="#github-activity">Activity</a>
</p>

<p align="center">
  <picture>
    <source media="(max-width: 600px) and (prefers-color-scheme: light)" srcset="assets/terminal-mobile-light.svg">
    <source media="(max-width: 600px)" srcset="assets/terminal-mobile.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/terminal-light.svg">
    <img src="assets/terminal.svg" alt="Safalta Saxena, a KIIT CSE student focused on backend systems, applied AI, and agentic workflows">
  </picture>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/KIIT_CSE-2024–2028-6C63FF?style=for-the-badge" alt="KIIT Computer Science, 2024 to 2028">
  <img src="https://img.shields.io/badge/CGPA-9.55%2F10-22A699?style=for-the-badge" alt="CGPA 9.55 out of 10">
  <img src="https://img.shields.io/badge/Building-AI%20%2B%20Backend-F29E4C?style=for-the-badge" alt="Building AI and backend systems">
</p>

## About

I'm a Computer Science undergraduate at **KIIT University** (B.Tech, expected 2028), building at the intersection of backend engineering and applied AI. I like turning ambitious ideas into systems that are useful, measurable, and safe to act—not just convincing demos.

**Currently:** Freelance AI Engineer at **Socivo** (UK, remote) · building Trace, a marketing analytics and attribution platform.

<table>
  <tr>
    <td align="center"><strong>9.55 / 10</strong><br>CGPA through semester 4</td>
    <td align="center"><strong>350+</strong><br>LeetCode problems</td>
    <td align="center"><strong>1st / 100+</strong><br>ICDCIT Hackathon</td>
    <td align="center"><strong>19.3%</strong><br>fewer browser-agent input tokens</td>
  </tr>
</table>

## Experience

### Freelance AI Engineer · [Socivo](https://socivo.com/) · United Kingdom (Remote)
**October 2026 – Present** · *Trace — Marketing Analytics & Attribution Platform*

Building backend and data infrastructure for a multi-source marketing analytics platform. Engineered **16 data-source adapters** and **14 HTTP routes** for OAuth, cross-channel ingestion, sync, and visitor tracking. Designed PostgreSQL infrastructure with **39 tables, 40 indexes, and 56 row-level security policies**, plus batch processing, incremental reconciliation, and event deduplication. Added CI workflows for validation and scheduled maintenance.

`Python` `FastAPI` `PostgreSQL` `Supabase` `React` `Cloudflare Workers` `Docker` `GCP` `Vercel` `n8n`

## Selected projects

<details>
  <summary><strong>🎙️ Voice Browser Agent</strong> · Talk to your browser, keep the human in control</summary>

  <br>

  A voice-driven Chrome agent that understands the current page, navigates websites, and carries out multi-step tasks—with approval gates for consequential actions.

  **Highlights:** WebSocket-based orchestration, LLM tool calling, working memory, deterministic guardrails, and human-in-the-loop approvals. Dynamic tool selection, DOM diffing, and context compaction reduced input tokens by **up to 19.3%**; validated with **200+ automated tests**.

  `Python` `FastAPI` `React` `Chrome MV3` `WebSockets` `Groq` `Playwright` `Pytest`

  **[Open repository →](https://github.com/safaltasaxena/extension)**

</details>

<details>
  <summary><strong>🧠 Smart Assistant</strong> · A practical assistant for tasks, events, and notes</summary>

  <br>

  A Google ADK-powered assistant that turns natural language into organized tasks, scheduled events, saved notes, and daily plans. It checks scheduling conflicts, supports calendar sync, and persists user data safely in Firestore.

  **Highlights:** FastAPI backend with validated REST endpoints, tool-driven task and calendar workflows, merge-safe Firestore persistence, and structured error handling.

  `Python` `Google ADK` `Vertex AI` `FastAPI` `Firestore` `Docker`

  **[Open repository →](https://github.com/safaltasaxena/smart_assistant)** · [CI status](https://github.com/safaltasaxena/smart_assistant/actions/workflows/ci.yml)

</details>

<details>
  <summary><strong>🩺 AgentDoctor</strong> · RAG that checks its own answers</summary>

  <br>

  A technical-support assistant for agentic AI systems, grounded in a curated knowledge base. Its verification workflow checks whether answers are supported by retrieved context, retries once with feedback, and safely abstains when it still cannot verify a response.

  **Highlights:** LangGraph conditional routing, bounded retries, out-of-scope detection, prompt-injection handling, Langfuse observability, and a comparative evaluation across **7 scenarios**.

  `Python` `Langflow` `LangGraph` `LangChain` `Ollama` `Langfuse` `RAG`

  **[Open repository →](https://github.com/safaltasaxena/AgentDoctor)**

</details>

## Achievements

- 🏆 **Winner — ICDCIT National Conference Hackathon 2026:** 1st place among 100+ teams for an ML- and IoT-based Braille system.
- 🚀 **Finalist — Meta × PyTorch × Hugging Face OpenEnv Hackathon:** Top 1,800 of 72,000+.
- 🌱 **Rank 7 — Thinkers Quest, NSUT:** among 750+ teams with an AI-powered AgriTech solution.
- ✨ **Top 350 — PromptWars, Google for Developers:** among 20,000+ submissions.
- 🇮🇳 **Top 40 — Smart India Hackathon 2025 (internal):** among 520+ teams.
- 🎨 **Adobe India Hackathon 2025:** qualified for Round 1.
- 💻 **Competitive programming:** 350+ LeetCode problems (rating 1608); CodeChef rating 1361 (1 Star).

## Toolkit

<details>
  <summary>Explore the technologies I work with</summary>

| Area | Technologies |
|---|---|
| **Languages** | C++, Python, Java, JavaScript, SQL |
| **CS fundamentals** | Data structures & algorithms, OOP, operating systems, DBMS, complexity analysis |
| **Backend & data** | FastAPI, REST APIs, WebSockets, OAuth, PostgreSQL, Supabase, Firestore |
| **Cloud & delivery** | AWS, GCP, Docker, Cloudflare Workers, Vercel, Git, GitHub Actions, n8n |
| **Frontend & testing** | React, Vite, Chrome MV3, Pytest, Playwright, unit, integration & E2E testing |
| **AI / ML** | PyTorch, TensorFlow, scikit-learn, OpenCV, NLP, LLMs, RAG, multi-agent systems, tool calling, evaluation |

</details>

**Also:** B.Tech in Computer Science at KIIT · Japanese Language Certification **N5** (Zenken).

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
    <img src="assets/contribution-snake.svg" alt="Animated snake traversing my GitHub contribution calendar, generated by the profile activity workflow">
  </picture>
</p>

---

<p align="center">
  <strong>Build useful things. Measure what matters. Keep humans in control.</strong><br>
  <a href="mailto:safaltasaxena7@gmail.com">Say hello</a> ·
  <a href="https://www.linkedin.com/in/safalta-saxena-08892a302/">Connect on LinkedIn</a> ·
  <a href="https://github.com/safaltasaxena">Explore my repositories</a>
</p>

<p align="center"><sub>Engineering evidence first. Client details stay private.</sub></p>