<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/header-light.svg">
    <img src="assets/header-dark.svg" width="100%" alt="Hi, I'm Michael Trosper. Software Engineer · USMC Veteran">
  </picture>
</p>

<p align="center">
  <img src="assets/tech-marquee.svg" width="100%" alt="Technologies I've worked with">
</p>

I build systems that turn hard computational theory into tools people can actually use, and I care about the engineering around the code just as much as the code itself: tests, CI gates, containerized deploys, and secure input handling. I'm a CS and Software Engineering double major at Idaho State University and a United States Marine Corps veteran, and I bring a disciplined, high-ownership approach to every project, from grant-funded research platforms to my own games.

* **Software Engineering Intern, Redux Research Lab:** open-source platform funded by a $300,000 U.S. Department of Education FIPSE grant
* **Lead student researcher, SARE 2026:** NSF Idaho EPSCoR I-CREWS award; presented at the Idaho Conference for Undergraduate Research

My work spans C# web APIs, Python services, React/Next.js frontends, Godot/C# games, C++ audio plugins, Android apps, and Lua/C++ game modding.

## Featured Work

### Redux: Computational Theory Knowledgebase (Idaho State University)
An open-source, grant-funded platform for canonical CS problems, solvers, verifiers, and reductions, built around Karp's 21 NP-Complete problems and extending into P, NP-Hard, and quantum classes. I'm the top contributor across the organization (1,500+ backend commits), have reviewed 120+ and merged 110+ pull requests, and wrote the contributor guides.
* **Backend (C#, ASP.NET Core, .NET 10):** Top committer. Built the compute job system: a pool of pre-started worker processes runs each solve, verify, reduce, and visualize request in isolation with time and memory limits, kills runaway or abandoned jobs, and refills in the background, with a limiter capping concurrent jobs. Designed the step-recording pipeline that lets solvers and reductions replay their work as graph, board, table, search tree, schedule, and packing views. Added DFA/NFA acceptance, Min-Cut (Stoer-Wagner), Min s-t Cut (Edmonds-Karp), and two NP-Hard pump scheduling problems along with NP-Hard support in the catalog. Built the problem/reduction tagging taxonomy, a weighted shortest-path reduction finder, a health endpoint, and structured 400 errors with regex timeouts. Primary author of the 2,700+ test xUnit suite, and added the CI format-check gate.
* **Official Frontend (Next.js, React, MUI, D3):** Top committer. Built faceted browse filters, complexity and solver tags, centralized theming and dark mode, weighted graph edge labels, automata table visualizations, contributor stat popups, keyboard accessibility, and fixes for a ReDoS-prone regex and npm audit findings.
* **Interactive Frontend (Next.js, React, d3-force, dnd-kit, Playwright):** Sole author of a redesigned frontend: a searchable faceted catalog, problem pages with reorderable sections, live solver and verifier runs through an API proxy, step-by-step playback, drag-to-edit visualizations, a reduction network graph, and shareable course playlists.
* **SPADE (C#, ANTLR4):** Extended the discrete math parsing language that Redux uses for problem instances, adding multisets, a one-pass instance scanner, order-independent set hashing, type-check constraints, and a test project.

### SARE 2026: Water Allocation Research Lab
Lead student researcher on an NSF Idaho EPSCoR I-CREWS award (mentor: Dr. Paul Bodily). Presented at the Idaho Conference for Undergraduate Research (July 2026) and featured in the Idaho EPSCoR newsletter.

A research visualization lab that models agricultural water allocation as a chain of reductions: max-flow/min-cut on the pipe network, branch-and-bound farm selection with an FPTAS fallback, and NP-Hard scheduling through graph coloring, bin packing, and job-shop. Linked views re-solve every phase live when a pipe changes. The project also includes animated walkthroughs of automata, SAT, TSP, knapsack, convex hull, and more.
* **Stack:** Python, FastAPI, Pydantic, pytest, an optional C++ solver bound with pybind11, and a React/TypeScript/Vite frontend. The pump scheduling work was ported into mainline Redux.

### Workforce Operations App (In Development)
A secure, multi-company web application for employee scheduling, paired with a security study. I'm the lead developer, and two companies have expressed interest in adopting it once it's further built out. Security is designed in from the start: every feature is specified in writing, backed by a STRIDE threat model, and tied to tests before its code is written. The backend has 2,340 tests.
* **Built:** company, department, and team management with reporting lines and roles; schedules and shifts; time-off requests with manager approval; announcements; a signed, hash-chained audit log with verification; pattern-based attack detection; and nightly maintenance jobs.
* **Security study:** I led the research behind the course report, published as a replication package. OWASP ASVS Level 2 audits from three attacker profiles (outsider, malicious employee, compromised admin) using ZAP, sqlmap, and Burp Suite found six issues, none in authorization or tenant isolation. A detection study measured which attacks regex-based inspection catches reliably on a held-out test set.
* **Security design:** tenant isolation enforced at four independent layers; scoped role-based permissions that are deny-by-default and follow the reporting chain; Argon2id password hashing with server-side sessions, CSRF protection, and lockouts; and a tamper-evident audit log with hash-chained, signed entries.
* **Stack and process:** FastAPI, Python 3.13, SQLAlchemy, Alembic, and MySQL 8.4 in Docker on the backend, with a plain HTML/CSS/JavaScript frontend checked by ESLint, Stylelint, and Vitest. Both repositories run on protected branches, required reviews, 30+ written decision records, Dependabot, and full CI/CD.

### Unbound Stars: 3D Space Sandbox (In Development)
A 3D space sandbox in Godot with C#: modular ship building, research, exploration, and combat, from single fighters up to fleet command. Pre-alpha, with four milestones complete.
* **Built so far:** cockpit flight; combat with per-part damage, damage types, weapon groups, a combat HUD, and AI pilots; a hangar ship builder and weapon designer with stats, saves, and previews; a seeded universe (deterministic generator, galaxy map, sky, and local star systems); and asteroid fields with mining.
* **Architecture:** every object is built from components that hold modules, and modules contribute attributes that add up to the whole ship. All content lives in JSON definitions, not code, and ships never know who controls them: the player, AI, and fleet orders all send the same intents. Distant ships and battles collapse into a cheaper simulation tier.
* **Engineering:** Godot 4.7 (.NET), C#, .NET 10; about 115k lines with 1,535 unit tests and a headless integration suite of 700+ checks. Every pull request builds in Release with analyzers as errors, checks formatting, and runs both suites in CI. 66 written design decisions.
* **Assets:** its 3D ships and parts come from the agent-driven Blender pipeline described below.

### Applied Projects
* **Job Search API (Python, FastAPI, httpx, Docker, AWS):** Team lead of four on an async middleware service on the live Adzuna labor market API that computes salary statistics and extracts trending technical skills from job descriptions. I built the GitHub Actions pipeline: an 80% coverage gate (later raised to 100%) and automated deployment to AWS EC2.
* **Stage (Python, NumPy, SciPy, C++17, JUCE):** A physics-based room acoustics model for film-style scoring: image-source reflections in 9 frequency bands, a Sabine-calibrated reverb tail, and room metrics (T30, EDT, C80) that a constrained solver tunes to targets. A real-time C++ plugin renders it with hand-written SSE convolution. 188 tests.
* **Instrument Modeling (Python, numba, SciPy):** Physically modeled guitar and clarinet using digital waveguide synthesis, rendering faster than real time; the clarinet bore is validated against published impedance measurements.
* **Student Productivity App (Kotlin, Android):** A native Android app for managing coursework, built with a two-person team. I built the CameraX document scanner and PDF system, the ML Kit OCR pipeline that parses due dates and titles from scanned pages into stored assignments, the interactive campus map, the initial video lecture system, and the home page. I also led the full refactor into a feature-based MVVM structure and added due-date notifications and a light/dark theme. The app also uses Room with Flow/LiveData, Coroutines, and Canvas LMS sync through Retrofit.
* **WiFi Device Scanner (C#, .NET):** A network monitor that reads the ARP table every minute and flags and logs devices that are not on a MAC allowlist.

### AI-Assisted Engineering
* **Agent skills and knowledge vaults:** Claude Code skills, each a written procedure plus per-project profiles that override it, backed by Obsidian vaults of standards and decisions that the agents read and follow.
* **3D asset pipeline:** an agent skill that drives Blender through MCP tools, following vault rules for design, export, and review. It has produced 99 source models and 450+ exported game assets across four projects.
* **Local LLMs:** a story game whose model outputs are forced to JSON and checked by deterministic code, and a lecture pipeline that transcribes recordings with faster-whisper into timestamped notes.

## Game Modding (Battlezone: Combat Commander)
Contributor to *United War*, a total overhaul mod for Battlezone: Combat Commander on the Steam Workshop.
* **mtcampaign.dll (C++17, BZCC mission SDK):** A mission DLL that wraps the stock Lua mission runtime to add branching campaigns: per-pilot save tracking, outcomes that persist across missions, generated campaign menus with mission locks, non-destructive campaign resets, and support for several mods side by side.
* **Lua mission scripting:** Wrote a reusable mission module library (ambush waves, cutscene cameras, dropships, escorts, guard groups, objectives) and the multi-phase mission *Operation: Shard*, plus a "War Room" campaign timeline and achievements screen.
* **UI work:** Reworked the in-game HUD layout and added a campaign reset flow to the main menu.

## Technologies I've Worked With

**Languages**<br>
<img src="https://skillicons.dev/icons?i=cs,cpp,c,py,ts,js,kotlin,java,lua,html,css&perline=12" alt="cs, cpp, c, py, ts, js, kotlin, java, lua, html, css">

**Backend, Data & Frontend**<br>
<img src="https://skillicons.dev/icons?i=dotnet,fastapi,mysql,postgres,react,nextjs,materialui,d3,vite&perline=12" alt="dotnet, fastapi, mysql, postgres, react, nextjs, materialui, d3, vite">

**Mobile, Games & 3D**<br>
<img src="https://skillicons.dev/icons?i=androidstudio,cmake,godot,blender&perline=12" alt="androidstudio, cmake, godot, blender">

**DevOps & Tools**<br>
<img src="https://skillicons.dev/icons?i=git,github,githubactions,docker,aws,linux,vscode,visualstudio,obsidian&perline=12" alt="git, github, githubactions, docker, aws, linux, vscode, visualstudio, obsidian">

**Also:** ASP.NET Core · SQL · SQLAlchemy · Alembic · Pydantic · Microsoft Access · Jetpack Compose · Room · Retrofit · JUCE · pybind11 · ANTLR4 · NumPy · SciPy · numba · xUnit · pytest · Playwright · Vitest · CodeQL · clang-tidy · Semgrep · OWASP ZAP · sqlmap · Burp Suite · Wireshark · Claude Code · MCP · Ollama

## Operational Philosophy
Four years as a Marine Corps Operations Chief and Administration Instructor taught me to turn high-level directives into actionable plans under pressure. Coming from military operations and data compliance, I build systems with defense in depth in mind. I treat every codebase like an operation: plan it, gate it, test it, and own it all the way through deployment.

**Connect With Me:** https://www.linkedin.com/in/michael-trosper-634258237/
