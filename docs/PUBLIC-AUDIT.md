# Public portfolio audit

**Account:** [Pyrexus](https://github.com/Pyrexus) · **Audit date:** December 5, 2026

## Scope and evidence

Reviewed all **20 public repositories** visible before this profile repository was created, using GitHub CLI and the REST API: public repository metadata, topics, language breakdowns, default-branch file trees, READMEs, dependency manifests, recent commits, and releases. Selected implementations and tests were checked directly. No project was executed as part of this portfolio audit, and the presence of tests is not a claim that those projects' tests were run.

The audit also checked public organization membership, publicly visible organization repositories, authored public pull requests, public events, release metadata, and public contribution records. Only information from public repositories informs this profile. Account contact fields did not provide an independently verified professional website or social profile, so none was added.

Initial account-wide observations: **3 stars and 1 fork** across the 20 owned public repositories; **130 authored public PRs, 118 merged**, across eight repositories. These are dated snapshots, not popularity or expertise claims. Automatically refreshed totals live in [the public statistics](../output/statistics.md).

## Repository review

| Public repository | Purpose, implementation evidence, and maturity | Decision |
| :--- | :--- | :--- |
| [financial-ledger](https://github.com/Pyrexus/financial-ledger) | TypeScript/React offline-first ledger; Dexie, an explicit synchronization engine, Worker routes, D1/R2, and offline verification scripts. 1 star. | Featured: practical state and data-recovery engineering. |
| [Chess-machine](https://github.com/Pyrexus/Chess-machine) | Python/FastAPI, OpenCV, Stockfish; verified checkerboard detection and legal-move tracking after calibration. Backend, frontend, and Playwright test files; CI and deployment documentation. No trained arbitrary-piece classifier is claimed. | Featured: substantial cross-domain implementation with explicit limits. |
| [gitpulse](https://github.com/Pyrexus/gitpulse) | Python/aiogram GitHub-to-Telegram integration; event processing, webhook synchronization, Markdown formatting, artifact delivery, PostgreSQL, and focused tests. | Featured: useful integration with more than a command-handler surface. |
| [hot-wheels-3d-universe](https://github.com/Pyrexus/hot-wheels-3d-universe) | React, Three.js and React Three Fiber; ten source-linked car releases, customization, exploded views, circuit physics, unit and browser tests, and a public Pages deployment. | Featured: original interaction, graphics, and verification depth. |
| [Sentinal](https://github.com/Pyrexus/Sentinal) | Sentinel digital-safety app; Hono, React, validated Gemini responses, Firebase authentication, Drizzle/PostgreSQL through Hyperdrive, a threat model, and API/domain tests. README records a remaining full sign-in journey check. | Featured: credible full-stack breadth, with assessment limitations preserved. |
| [tg-ai-userbot](https://github.com/Pyrexus/tg-ai-userbot) | TypeScript/mtcute on Workers and Durable Objects, encrypted Telegram sessions, AI/search integration. Current manifest, environment interface and SQL code use D1; older repository text also references Turso. | Featured: source-backed serverless design; stale Turso branding is not repeated. |
| [aether-art-studio](https://github.com/Pyrexus/aether-art-studio) | Browser-only React/TypeScript art studio, procedural forms, ambient audio, local collection, PNG export, shareable settings and storage tests. | Supporting link: complements the graphics work without crowding the feature list. |
| [Android-Cloud-Cluster](https://github.com/Pyrexus/Android-Cloud-Cluster) | Static research/architecture portal for repurposing Android hardware. Discusses orchestration, storage and feasibility limits. | Supporting link, explicitly framed as architecture research rather than a deployed cluster. |
| [Quanta-Cloud-Docs](https://github.com/Pyrexus/Quanta-Cloud-Docs) | Public static API documentation and schema, published through GitHub Pages. | Supporting public documentation link; only this repository's visible material is considered. |
| [Quanta-Share-Releases](https://github.com/Pyrexus/Quanta-Share-Releases) | Public distribution repository with one published Android release, v1.4.0, and a signed APK. Source implementation is not present in this repository. | Not a featured source project; release/distribution maturity noted only. |
| [LastWave-Native](https://github.com/Pyrexus/LastWave-Native) | Personal copy of the large Kotlin music-client codebase; GitHub's fork flag is false, but repository content clearly identifies the upstream LastWave project. | Showcase contributions at the canonical organization upstream, not as an original personal product. |
| [X-Whisper-Bot](https://github.com/Pyrexus/X-Whisper-Bot) | TypeScript/grammY inline Telegram messaging bot with Workers-oriented implementation and tests. | Relevant secondary automation; omitted to avoid repetitive bot showcases. |
| [tg-navigator](https://github.com/Pyrexus/tg-navigator) | Focused TypeScript/grammY bot using Telegram native pickers, no database, DM-only scope. | Useful small tool; narrower than the selected systems. |
| [Citadel-Bot](https://github.com/Pyrexus/Citadel-Bot) | Multi-module Python community bot with economy, games, AI chat and group features. | Broader bot surface; stronger evidence density in GitPulse and the serverless assistant. |
| [telegram-bridge-bot](https://github.com/Pyrexus/telegram-bridge-bot) | Python media and reply bridge with persistence and two-way routing; compact deployment footprint. | Useful integration, but overlaps the selected Telegram work. |
| [X-QNA-BOT](https://github.com/Pyrexus/X-QNA-BOT) | Single-file Python polling bot maintaining a channel Q&A count with local JSON persistence. | Deliberately small utility, not a portfolio centerpiece. |
| [jiosavan](https://github.com/Pyrexus/jiosavan) | TypeScript unofficial music API, dependency manifest and endpoint/docs structure. README contains references to an earlier account identity. | Not featured: provenance and outdated links deserve clarification before emphasizing originality. |
| [Session-Gen-Bot](https://github.com/Pyrexus/Session-Gen-Bot) | Python Telegram session-generation utility; 1 star and 1 fork. | Not featured: authentication-sensitive scope and weaker portfolio fit. |
| [X-Media-Player](https://github.com/Pyrexus/X-Media-Player) | JavaScript media interface with HLS configuration, player, persistent library and themes; 1 star; no current README. | Not featured: less discoverable documentation than selected browser projects. |
| [Hand-Pixel](https://github.com/Pyrexus/Hand-Pixel) | Single HTML application, no current README or explanatory repository description. | Not featured: insufficient documented implementation context. |

Most owned public repositories have no public release. The profile therefore describes them as implementations and projects, not universally production-proven products. Low star counts were not treated as a quality defect, and upstream community metrics were not attributed to Pyrexus.

## Organizations and public contributions

### Clash Projects — public membership verified

GitHub's public organizations endpoint lists [Clash-Projects](https://github.com/Clash-Projects); its public-membership endpoint confirms Pyrexus. At audit time, public PR searches showed **115 authored PRs in LastWave Native**, **2 in Desktop**, and **1 in CLI**. The profile says “contributor,” not founder, lead, or sole author.

- [LastWave Native](https://github.com/Clash-Projects/LastWave-Native): Kotlin/Android. Evidence includes merged [Android Auto](https://github.com/Clash-Projects/LastWave-Native/pull/822), [ListenBrainz/Libre.fm](https://github.com/Clash-Projects/LastWave-Native/pull/711), [additional lyrics providers](https://github.com/Clash-Projects/LastWave-Native/pull/849), and [Last.fm-to-ListenBrainz transfer](https://github.com/Clash-Projects/LastWave-Native/pull/894). The upstream had 3,615 stars and 219 forks at audit time, with public release 5.3.0 published November 24, 2026. These are upstream metrics, not personal repository metrics.
- [LastWave Desktop](https://github.com/Clash-Projects/LastWave-Desktop): Rust/Tauri. Merged [scrobbler queue/race handling](https://github.com/Clash-Projects/LastWave-Desktop/pull/167) and [end-of-song lyrics behavior](https://github.com/Clash-Projects/LastWave-Desktop/pull/186).
- [LastWave CLI](https://github.com/Clash-Projects/LastWave-CLI): Rust workspace. Merged [cover-art and wordmark changes](https://github.com/Clash-Projects/LastWave-CLI/pull/3); public commit attribution is also visible. Contribution scope is not exaggerated into sole ownership of the application.

### nub-coders — contribution, not membership

[nub-coders/zipper](https://github.com/nub-coders/zipper) has a public, merged [button-styling PR by Pyrexus](https://github.com/nub-coders/zipper/pull/4). This supports an organizational contribution mention, not a claim of membership.

The remaining public PRs were in owned repositories. Recent public activity is concentrated on LastWave Native, with earlier owned-repository work spanning browser applications, Telegram automation, documentation and architecture research. The automated public calendar provides dated counts without using restricted contribution aggregates.

## Technology evidence

- Languages: repository language endpoints plus visible source; Rust is backed by public LastWave Desktop/CLI changes rather than an owned Rust repository.
- Backend: [Chess requirements](https://github.com/Pyrexus/Chess-machine/blob/main/backend/requirements.txt), [GitPulse manifest](https://github.com/Pyrexus/gitpulse/blob/main/pyproject.toml), [Sentinel manifest](https://github.com/Pyrexus/Sentinal/blob/main/package.json), [TG AI Userbot source](https://github.com/Pyrexus/tg-ai-userbot/blob/main/src/index.ts), and [TG Navigator manifest](https://github.com/Pyrexus/tg-navigator/blob/main/package.json).
- Frontend/graphics: [Hot Wheels manifest](https://github.com/Pyrexus/hot-wheels-3d-universe/blob/main/package.json), [Financial Ledger manifest](https://github.com/Pyrexus/financial-ledger/blob/main/package.json), and LastWave Native's public Android/Compose source and authored PRs.
- Storage, deployment and verification: the public projects' manifests, Worker bindings/routes, Dockerfiles, Actions, offline scripts and test trees. Technologies appearing only in the Android cloud research document were not promoted into hands-on stack claims.

## Design and verification policy

The profile uses a quiet ink/sage/violet palette, locally hosted SVG mastheads and technology badges, single-column project descriptions, and evidence-linked contribution highlights. Statistics have local Markdown/JSON fallbacks. The animated snake is opt-in via a disclosure panel; a static public contribution graph is always visible.

No private repository information, account email, phone number, credential, or inferred social profile is part of the deliverable. Published activity must pass the explicit public-record filters before the statistics, graph, or snake is generated.

[Return to the profile](../README.md) · [Automation and permissions](MAINTENANCE.md)
