<p align="center">
  <picture>
    <source media="(prefers-color-scheme: light)" srcset="assets/hero-light.svg">
    <img src="assets/hero.svg" alt="Safalta Saxena — AI Engineer × Backend Systems" width="100%">
  </picture>
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/safalta-saxena-08892a302/"><img src="https://img.shields.io/badge/LinkedIn-0A0E1A?style=for-the-badge&logo=linkedin&logoColor=00d4ff" alt="LinkedIn"></a>&nbsp;
  <a href="mailto:safaltasaxena7@gmail.com"><img src="https://img.shields.io/badge/Email-0A0E1A?style=for-the-badge&logo=gmail&logoColor=8b5cf6" alt="Email"></a>&nbsp;
  <a href="https://leetcode.com/u/lively_fish_62/"><img src="https://img.shields.io/badge/LeetCode-0A0E1A?style=for-the-badge&logo=leetcode&logoColor=10b981" alt="LeetCode"></a>&nbsp;
  <a href="https://www.codechef.com/users/lively_fish_62"><img src="https://img.shields.io/badge/CodeChef-0A0E1A?style=for-the-badge&logo=codechef&logoColor=f59e0b" alt="CodeChef"></a>&nbsp;
  <a href="https://github.com/safaltasaxena"><img src="https://img.shields.io/badge/GitHub-0A0E1A?style=for-the-badge&logo=github&logoColor=c4b5fd" alt="GitHub"></a>
</p>

<p align="center">
  <a href="#-about">About</a> · <a href="#-experience">Experience</a> · <a href="#-system-architecture">Architecture</a> · <a href="#-featured-projects">Projects</a> · <a href="#-engineering-telemetry">Telemetry</a> · <a href="#-tech-stack">Stack</a> · <a href="#-achievements">Achievements</a> · <a href="#-github-activity">Activity</a>
</p>

---

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: light)" srcset="assets/terminal-light.svg">
    <img src="assets/terminal.svg" alt="Engineering command terminal with boot sequence" width="100%">
  </picture>
</p>

---

## ⚡ About

Computer Science undergraduate at **KIIT University** (B.Tech, expected 2028) building at the intersection of **backend engineering** and **applied AI**. I turn ambitious ideas into systems that are useful, measurable, and safe to act — not just convincing demos.

**Currently:** Freelance AI Engineer at **Socivo** (UK, remote) · building Trace, a marketing analytics and attribution platform.

<table>
  <tr>
    <td align="center"><strong>9.55 / 10</strong><br><sub>CGPA through semester 4</sub></td>
    <td align="center"><strong>350+</strong><br><sub>LeetCode problems</sub></td>
    <td align="center"><strong>1st / 100+</strong><br><sub>ICDCIT Hackathon</sub></td>
    <td align="center"><strong>19.3%</strong><br><sub>fewer browser-agent tokens</sub></td>
    <td align="center"><strong>200+</strong><br><sub>automated tests</sub></td>
  </tr>
</table>

---

## 💼 Experience

### Freelance AI Engineer · [Socivo](https://socivo.com/) · United Kingdom (Remote)
**October 2026 – Present** · *Trace — Marketing Analytics & Attribution Platform*

Building backend and data infrastructure for a multi-source marketing analytics platform. Engineered **16 data-source adapters** and **14 HTTP routes** for OAuth, cross-channel ingestion, sync, and visitor tracking. Designed PostgreSQL infrastructure with **39 tables, 40 indexes, and 56 row-level security policies**, plus batch processing, incremental reconciliation, and event deduplication. Added CI workflows for validation and scheduled maintenance.

`Python` `FastAPI` `PostgreSQL` `Supabase` `React` `Cloudflare Workers` `Docker` `GCP` `Vercel` `n8n`

---

## 🧠 System Architecture

### Agentic AI Pipeline

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: light)" srcset="assets/ai-architecture-light.svg">
    <img src="assets/ai-architecture.svg" alt="Agentic AI system architecture: orchestration, memory, RAG, tool calling, guardrails, verification" width="100%">
  </picture>
</p>

### Backend Infrastructure

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: light)" srcset="assets/backend-infra-light.svg">
    <img src="assets/backend-infra.svg" alt="Backend infrastructure: API gateway, app servers, PostgreSQL, cache, queues, workers, data adapters" width="100%">
  </picture>
</p>

---

## 🚀 Featured Projects

### 🎙️ Voice Browser Agent
> Talk to your browser, keep the human in control

A voice-driven Chrome agent that understands the current page, navigates websites, and carries out multi-step tasks — with approval gates for consequential actions.

<p align="center">
  <img src="assets/projects/voice-agent.svg" alt="Voice Browser Agent architecture diagram" width="480">
</p>

**Highlights:** WebSocket-based orchestration, LLM tool calling, working memory, deterministic guardrails, and human-in-the-loop approvals. Dynamic tool selection, DOM diffing, and context compaction reduced input tokens by **up to 19.3%**; validated with **200+ automated tests**.

`Python` `FastAPI` `React` `Chrome MV3` `WebSockets` `Groq` `Playwright` `Pytest`

**[Open repository →](https://github.com/safaltasaxena/extension)**

---

### 🧠 Smart Assistant
> A practical assistant for tasks, events, and notes

A Google ADK-powered assistant that turns natural language into organized tasks, scheduled events, saved notes, and daily plans. It checks scheduling conflicts, supports calendar sync, and persists user data safely in Firestore.

<p align="center">
  <img src="assets/projects/smart-assistant.svg" alt="Smart Assistant architecture diagram" width="480">
</p>

**Highlights:** FastAPI backend with validated REST endpoints, tool-driven task and calendar workflows, merge-safe Firestore persistence, and structured error handling.

`Python` `Google ADK` `Vertex AI` `FastAPI` `Firestore` `Docker`

**[Open repository →](https://github.com/safaltasaxena/smart_assistant)** · [CI status](https://github.com/safaltasaxena/smart_assistant/actions/workflows/ci.yml)

---

### 🩺 AgentDoctor
> RAG that checks its own answers

A technical-support assistant for agentic AI systems, grounded in a curated knowledge base. Its verification workflow checks whether answers are supported by retrieved context, retries once with feedback, and safely abstains when it still cannot verify a response.

<p align="center">
  <img src="assets/projects/agent-doctor.svg" alt="AgentDoctor architecture diagram" width="480">
</p>

**Highlights:** LangGraph conditional routing, bounded retries, out-of-scope detection, prompt-injection handling, Langfuse observability, and a comparative evaluation across **7 scenarios**.

`Python` `Langflow` `LangGraph` `LangChain` `Ollama` `Langfuse` `RAG`

**[Open repository →](https://github.com/safaltasaxena/AgentDoctor)**

---

## 📊 Engineering Telemetry

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: light)" srcset="assets/telemetry-light.svg">
    <img src="assets/telemetry.svg" alt="Engineering telemetry dashboard: 16 adapters, 14 routes, 39 tables, 40 indexes, 56 RLS policies, 200+ tests" width="100%">
  </picture>
</p>

---

## 🛠️ Tech Stack

<table>
  <tr>
    <td align="center" width="150"><strong>AI / ML</strong></td>
    <td>
      <img src="https://skillicons.dev/icons?i=pytorch,tensorflow,sklearn&theme=dark" height="36" alt="PyTorch, TensorFlow, scikit-learn">
      <br><sub>PyTorch · TensorFlow · scikit-learn · OpenCV · NLP · LLMs</sub>
    </td>
  </tr>
  <tr>
    <td align="center"><strong>Agentic AI</strong></td>
    <td>
      <sub>LangChain · LangGraph · Google ADK · RAG · tool calling · memory · guardrails · evaluation · Langfuse</sub>
    </td>
  </tr>
  <tr>
    <td align="center"><strong>Backend</strong></td>
    <td>
      <img src="https://skillicons.dev/icons?i=fastapi,python,nodejs&theme=dark" height="36" alt="FastAPI, Python, Node.js">
      <br><sub>FastAPI · REST APIs · WebSockets · OAuth · Supabase</sub>
    </td>
  </tr>
  <tr>
    <td align="center"><strong>Databases</strong></td>
    <td>
      <img src="https://skillicons.dev/icons?i=postgres,redis,firebase&theme=dark" height="36" alt="PostgreSQL, Redis, Firebase">
      <br><sub>PostgreSQL · Firestore · Redis · row-level security · indexing</sub>
    </td>
  </tr>
  <tr>
    <td align="center"><strong>Languages</strong></td>
    <td>
      <img src="https://skillicons.dev/icons?i=python,cpp,java,js,ts&theme=dark" height="36" alt="Python, C++, Java, JavaScript, TypeScript">
      <br><sub>Python · C++ · Java · JavaScript · TypeScript · SQL</sub>
    </td>
  </tr>
  <tr>
    <td align="center"><strong>Cloud & DevOps</strong></td>
    <td>
      <img src="https://skillicons.dev/icons?i=aws,gcp,docker,cloudflare,vercel,githubactions&theme=dark" height="36" alt="AWS, GCP, Docker, Cloudflare, Vercel, GitHub Actions">
      <br><sub>AWS · GCP · Docker · Cloudflare Workers · Vercel · GitHub Actions · n8n</sub>
    </td>
  </tr>
  <tr>
    <td align="center"><strong>Frontend</strong></td>
    <td>
      <img src="https://skillicons.dev/icons?i=react,vite,tailwind&theme=dark" height="36" alt="React, Vite, Tailwind CSS">
      <br><sub>React · Vite · Chrome MV3 · Tailwind CSS</sub>
    </td>
  </tr>
  <tr>
    <td align="center"><strong>Testing</strong></td>
    <td>
      <sub>Pytest · Playwright · unit · integration · E2E · 200+ automated tests</sub>
    </td>
  </tr>
</table>

**Also:** B.Tech in Computer Science at KIIT · Japanese Language Certification **N5** (Zenken).

---

## 🏆 Achievements

<table>
  <tr>
    <td width="60" align="center">🥇</td>
    <td><strong>Winner — ICDCIT National Conference Hackathon 2026</strong><br><sub>1st place among 100+ teams for an ML- and IoT-based Braille system</sub></td>
  </tr>
  <tr>
    <td align="center">🚀</td>
    <td><strong>Finalist — Meta × PyTorch × Hugging Face OpenEnv Hackathon</strong><br><sub>Top 1,800 of 72,000+ participants</sub></td>
  </tr>
  <tr>
    <td align="center">🌱</td>
    <td><strong>Rank 7 — Thinkers Quest, NSUT</strong><br><sub>Among 750+ teams with an AI-powered AgriTech solution</sub></td>
  </tr>
  <tr>
    <td align="center">✨</td>
    <td><strong>Top 350 — PromptWars, Google for Developers</strong><br><sub>Among 20,000+ submissions</sub></td>
  </tr>
  <tr>
    <td align="center">🇮🇳</td>
    <td><strong>Top 40 — Smart India Hackathon 2025 (internal)</strong><br><sub>Among 520+ teams</sub></td>
  </tr>
  <tr>
    <td align="center">🎨</td>
    <td><strong>Adobe India Hackathon 2025</strong><br><sub>Qualified for Round 1</sub></td>
  </tr>
  <tr>
    <td align="center">💻</td>
    <td><strong>Competitive Programming</strong><br><sub>350+ LeetCode problems (rating 1608) · CodeChef rating 1361 (1 Star)</sub></td>
  </tr>
</table>

---

## 📈 GitHub Activity

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: light)" srcset="assets/github-stats-light.svg">
    <img src="assets/github-stats.svg" alt="Automatically refreshed public repository and language statistics" width="100%">
  </picture>
</p>

<p align="center">
  <a href="https://github.com/safaltasaxena"><img src="https://github-readme-streak-stats.herokuapp.com?user=safaltasaxena&theme=midnight-purple&hide_border=true&background=080C18&stroke=2A2F4A&ring=8B5CF6&fire=00D4FF&currStreakLabel=00D4FF&sideLabels=A5B0D0&currStreakNum=F0F3FF&sideNums=F0F3FF&dates=5A6382" alt="GitHub streak stats" width="49%"></a>
  <a href="https://github.com/safaltasaxena"><img src="https://github-readme-stats.vercel.app/api/top-langs/?username=safaltasaxena&layout=compact&theme=midnight-purple&hide_border=true&bg_color=080C18&title_color=8B5CF6&text_color=A5B0D0" alt="Top languages" width="38%"></a>
</p>

<p align="center">
  <a href="https://leetcode.com/u/lively_fish_62/"><img src="https://leetcard.jacoblin.cool/lively_fish_62?theme=dark&font=Source%20Code%20Pro&ext=heatmap&border=0&radius=16" alt="LeetCode statistics" width="49%"></a>
</p>

### Contribution Graph

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/contribution-snake-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/contribution-snake.svg">
    <img src="assets/contribution-snake.svg" alt="Animated contribution graph">
  </picture>
</p>

### 3D Contributions

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: light)" srcset="assets/contrib-3d-light.svg">
    <img src="assets/contrib-3d-dark.svg" alt="3D contribution visualization">
  </picture>
</p>

<sub>3D graph generated by the weekly profile activity workflow. If the image above is missing, run the workflow manually from <strong>Actions → Profile activity → Run workflow</strong>.</sub>

---

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: light)" srcset="assets/footer-light.svg">
    <img src="assets/footer.svg" alt="Build useful things. Measure what matters. Keep humans in control." width="100%">
  </picture>
</p>

<p align="center">
  <a href="mailto:safaltasaxena7@gmail.com">Say hello</a> ·
  <a href="https://www.linkedin.com/in/safalta-saxena-08892a302/">Connect on LinkedIn</a> ·
  <a href="https://github.com/safaltasaxena">Explore my repositories</a>
</p>

<p align="center"><sub>Engineering evidence first. Client details stay private.</sub></p>
