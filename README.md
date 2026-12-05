<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/hero-light.svg">
  <img alt="Pyrexus — software for the browser, the edge, and Android" src="assets/hero-light.svg" width="100%">
</picture>

<h3 align="center">Software for the browser, the edge, and Android.</h3>

<p align="center">
  I build offline-capable web applications, serverless automation, and interactive browser experiences.<br>
  I contribute to LastWave, working on playback, scrobbling, synchronized lyrics, and interface details.
</p>

<p align="center">
  <a href="#selected-work">Selected work</a> &nbsp; / &nbsp;
  <a href="#open-source--organizations">Open source</a> &nbsp; / &nbsp;
  <a href="#technical-toolkit">Toolkit</a> &nbsp; / &nbsp;
  <a href="#public-activity">Activity</a> &nbsp; / &nbsp;
  <a href="#connect">Connect</a>
</p>

---

## About

My work connects practical systems with carefully considered interfaces: a ledger that keeps working without a connection, a camera-based chess coach, a Telegram integration for GitHub, and a miniature 3D collector experience.

I work primarily with **TypeScript, Python, and Kotlin**, with public contributions to **Rust** projects. My interests include local persistence and synchronization, event-driven services, computer vision, browser graphics, and music software. Across these projects, I pay attention to recovery paths, explicit limitations, and tests for the behavior that matters.

## Selected work

### [Financial Ledger](https://github.com/Pyrexus/financial-ledger)

**An offline-first transaction ledger.** A React PWA with instant local saves, IndexedDB persistence, and synchronization when connectivity returns. Its public implementation includes a Cloudflare Worker backend, D1 and R2 integration, and dedicated offline verification tooling.

`TypeScript` · `React` · `Dexie / IndexedDB` · `Cloudflare Workers` · `D1` · `R2`

### [Chess Vision Coach](https://github.com/Pyrexus/Chess-machine)

**From a physical board to a useful move suggestion.** OpenCV locates a checkerboard and measures occupancy; legal-move tracking preserves piece identities after starting-position or FEN calibration. FastAPI connects the camera interface to Stockfish, with a bounded fallback engine and backend, frontend, and browser tests.

`Python` · `FastAPI` · `OpenCV` · `Stockfish` · `python-chess` · `Playwright`

### [GitPulse](https://github.com/Pyrexus/gitpulse)

**GitHub events, delivered to Telegram.** A webhook-driven integration for issues, pull requests, CI runs, releases, and APK artifacts. Includes replies that become GitHub comments, debounced push notifications, message updates as PR state changes, and a Markdown-to-Telegram formatter.

`Python` · `aiogram` · `PostgreSQL` · `GitHub API` · `Webhooks`

### [Hot Wheels 3D Universe](https://github.com/Pyrexus/hot-wheels-3d-universe)

**A collector experience built around real-time 3D.** Ten source-researched releases, configurable cars, exploded engineering views, and a three-lap circuit with touch and keyboard controls. Includes driving-physics tests, browser checks, and reduced-motion support.

`JavaScript` · `React` · `Three.js` · `React Three Fiber` · `Vite` · `WebGL`

[Explore the live experience ↗](https://hotwheels3.pages.dev)

### [Sentinel](https://github.com/Pyrexus/Sentinal)

**A digital-safety learning application.** Message-risk assistance, a phishing practice lab, privacy reviews, and learning progress. A Hono API serves a React interface, with validated Gemini responses, deterministic fallbacks, Firebase authentication, and Drizzle/PostgreSQL persistence. The project documents its threat model and the limits of its assessments.

`TypeScript` · `React` · `Hono` · `Cloudflare Workers` · `PostgreSQL` · `Vitest`

### [TG AI Userbot](https://github.com/Pyrexus/tg-ai-userbot)

**A Cloudflare-native Telegram assistant.** Uses mtcute and Durable Objects for Telegram connectivity, a D1 persistence layer, encrypted sessions, AI responses, and web-search integration. The current source is the reference for its architecture.

`TypeScript` · `Cloudflare Workers` · `Durable Objects` · `D1` · `mtcute`

Also exploring **[generative art in the browser](https://github.com/Pyrexus/aether-art-studio)**, **[Android-based cloud architecture](https://github.com/Pyrexus/Android-Cloud-Cluster)**, and **[public API documentation](https://github.com/Pyrexus/Quanta-Cloud-Docs)**.

## Open source & organizations

> ### [Clash Projects](https://github.com/Clash-Projects)
>
> **Public member · LastWave contributor**
>
> I contribute to **[LastWave Native](https://github.com/Clash-Projects/LastWave-Native)**, **[LastWave Desktop](https://github.com/Clash-Projects/LastWave-Desktop)**, and **[LastWave CLI](https://github.com/Clash-Projects/LastWave-CLI)**.
>
> Selected merged work: [Android Auto browsing and playback](https://github.com/Clash-Projects/LastWave-Native/pull/822), [ListenBrainz and Libre.fm scrobblers](https://github.com/Clash-Projects/LastWave-Native/pull/711), [additional synchronized-lyrics providers](https://github.com/Clash-Projects/LastWave-Native/pull/849), and [desktop scrobbler queue fixes](https://github.com/Clash-Projects/LastWave-Desktop/pull/167).
>
> [Browse my public pull requests ↗](https://github.com/pulls?q=is%3Apr+author%3APyrexus+org%3AClash-Projects+is%3Apublic)

**[nub-coders](https://github.com/nub-coders)** — contributed a [merged UI button-styling improvement](https://github.com/nub-coders/zipper/pull/4) to [zipper](https://github.com/nub-coders/zipper), a Telegram file-management bot.

## Technical toolkit

<p>
  <img alt="TypeScript" src="assets/badges/typescript.svg" height="28">
  <img alt="Python" src="assets/badges/python.svg" height="28">
  <img alt="Kotlin" src="assets/badges/kotlin.svg" height="28">
  <img alt="React" src="assets/badges/react.svg" height="28">
  <img alt="Cloudflare" src="assets/badges/cloudflare.svg" height="28">
  <img alt="PostgreSQL" src="assets/badges/postgresql.svg" height="28">
</p>

| Area | Technologies used in public work |
| :--- | :--- |
| Languages | TypeScript, Python, Kotlin, JavaScript; Rust contributions |
| Backend | FastAPI, Hono, aiogram, grammY, Cloudflare Durable Objects |
| Frontend | React, Jetpack Compose, Three.js, React Three Fiber, Tailwind CSS, WebGL |
| Databases & local data | PostgreSQL, Cloudflare D1, IndexedDB, Dexie |
| Infrastructure & DevOps | Cloudflare Workers, Pages and R2; Docker; GitHub Actions; Railway |
| Developer tools | Git, GitHub API, Vite, Wrangler, pytest, Vitest, Playwright |

The toolkit reflects [public source and contribution evidence](docs/PUBLIC-AUDIT.md), rather than a list of everything I have tried.

## GitHub at a glance

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="output/overview-dark.svg">
  <img alt="Public GitHub statistics for Pyrexus. Text and data links follow the cards." src="output/overview-light.svg" width="420">
</picture>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="output/languages-dark.svg">
  <img alt="Primary languages across public repositories: TypeScript, Python, JavaScript, HTML, and Kotlin." src="output/languages-light.svg" width="420">
</picture>

The cards refresh daily from GitHub's API. Language shares count each public repository once by its primary language; the language card excludes this profile repository. Stars and forks refer to my own public repositories. Pull-request totals include my contributions across public GitHub.

**Text fallback:** [current statistics and methodology](output/statistics.md) · [machine-readable public data](output/profile.json) · [native GitHub repositories](https://github.com/Pyrexus?tab=repositories&type=public) · [public merged pull requests](https://github.com/pulls?q=is%3Apr+is%3Amerged+author%3APyrexus+is%3Apublic)

## Public activity

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="output/activity-dark.svg">
  <img alt="Trailing-year contribution graph, reconstructed exclusively from verified public contributions." src="output/activity-light.svg" width="100%">
</picture>

The calendar and snake use actual, dated public commits, pull requests, reviews, issues, and repository contributions. Private and restricted entries are excluded before any data is saved. This public-only view can differ from GitHub's combined profile calendar.

<details>
  <summary><strong>Watch the contribution snake</strong></summary>
  <br>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="output/github-contribution-grid-snake-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="output/github-contribution-grid-snake.svg">
    <img alt="An animated snake travels through Pyrexus's actual public contribution grid." src="output/github-contribution-grid-snake.svg" width="100%">
  </picture>
  <p>Generated with Platane's contribution-snake engine. Open this panel to play; the static graph above provides a motion-free view.</p>
</details>

[GitHub contribution history](https://github.com/Pyrexus?tab=overview) · [Public-only activity details](output/statistics.md#public-contribution-activity) · [Automation status](https://github.com/Pyrexus/Pyrexus/actions/workflows/profile-assets.yml)

## Connect

For project questions or collaboration, use the relevant repository's issues or discussions.

**[GitHub / Pyrexus](https://github.com/Pyrexus)** &nbsp; · &nbsp; **[Public projects](https://github.com/Pyrexus?tab=repositories&type=public)** &nbsp; · &nbsp; **[Hot Wheels 3D](https://hotwheels3.pages.dev)** &nbsp; · &nbsp; **[Quanta Cloud API docs](https://pyrexus.github.io/Quanta-Cloud-Docs/)**

---

<sub>Public work, with sources. [Profile audit](docs/PUBLIC-AUDIT.md) · [How this profile stays current](docs/MAINTENANCE.md)</sub>
