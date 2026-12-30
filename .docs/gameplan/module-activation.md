# Module Activation Report — Potion Merchant

- **Preset:** Standard (ASM-001; default rule; user requested a complete design and implementation plan in one go)
- **Classification summary:** adventure / narrative puzzle · 2.5D layered painted side-view diorama · PC (Steam) + Steam Deck target · keyboard/mouse + gamepad · premium one-off, no ads/IAP/live ops · family-friendly 10+ · 4 chapters × 3 main requests + 4 optional Echo Requests = 16 content units.
- **Experience Hypothesis:** see `profile.md` (falsifiable; prototype `HOLD`).
- **Active module count / N/A count / blocked count:** **19 ACTIVE / 4 NOT APPLICABLE / 0 BLOCKED** (23 catalog entries).

Status definitions: `ACTIVE`, `OPTIONAL`, `NOT APPLICABLE`, `BLOCKED`.

| Module | Status | Reason | Inputs / dependencies | Deliverables | Validation |
|---|---|---|---|---|---|
| Game understanding and profile | ACTIVE | Core | User brief | `profile.md` | Gate 1 review; complete |
| Mechanics and interaction | ACTIVE | Core Resonance Crafting, excursion controls, hints, tutorial, recovery | Profile; game-feel reference | `mechanics.md` | Acceptance checklist; tests |
| UI and screens | ACTIVE | Full screen set, Resonance Ring, Journal, hub, accessibility states | Mechanics; art; animation/audio | `screens-and-ui.md` | UI acceptance checklist |
| Player experience | ACTIVE | Always-loaded lens; needs and rationale | Profile | `profile.md`, rationale rows | Review |
| Prototype and validation | ACTIVE | Always-loaded; Gate 4 protocol | QA module | `test-notes.md` §5 | Honest `HOLD` status |
| Reuse audit | ACTIVE | Always-loaded; new repo has no game code/assets | Org repos/pipeline inspected | `reuse-register.csv` | Gate 2 pass |
| Technical architecture | ACTIVE | Unity 6 LTS implementation plan for 2.5D, data and save | Production standards | `technical-plan.md` | Technical acceptance checklist |
| Art and asset pipeline | ACTIVE | 2.5D soft-3D storybook look, assets, contracts and budgets | Dimension guide | `art-assets.md`, `data/asset-register.csv` | Art acceptance checklist |
| QA and playtesting | ACTIVE | Tests for every requirement; prototype and content playtests | All modules | `test-notes.md` | Coverage + smoke list |
| Accessibility and localization | ACTIVE | Measurable a11y rules; English launch with keyed strings | UI, mechanics, audio | `accessibility-localization.md` | A11y acceptance checklist |
| Ethics | ACTIVE | Full `EQ-01`–`EQ-21` audit across feature families | `references/ethics.md` | `ethics-audit.md` | Zero open FIX at design |
| Game feel and reward | ACTIVE | Feedback ladder, colour combo, reward map for crafting/outcomes | Game-feel reference | `reward-map.md` | Reward-map checklist |
| Level and content design | ACTIVE | 16 request units, 4 chapters, 5 locations, 8 full samples, JSON format | Mechanics; narrative | `levels.md`, `data/requests/*.json` | Content validator `PASS` |
| Narrative and world | ACTIVE | Storybook cast, four mysteries, 40 beats, two endings | User brief | `narrative.md` | Narrative acceptance checklist |
| Progression and economy | ACTIVE | Unlock schedule, Journal/collection, Dewdrop mastery, shop restoration; **no currency by design** | Level and narrative | `economy.md` | No-currency proof; unlock tests |
| Simulation and systems | NOT APPLICABLE | Deterministic crafting rules and handcrafted traces are fully specified in `mechanics.md`; no agents, schedules, real-time ticks, physics outcomes or production chains are simulated. | — | — | Re-check if a dynamic shop-day system is added |
| AI and procedural systems | NOT APPLICABLE | All 25 ingredients, 16 requests, dialogue, hints and locations are handcrafted; hints come from validated solution data, not generation. | — | — | Re-check if procedural requests are proposed |
| Animation and audio | ACTIVE | Motion, sound, music, haptics and sound-off substitutes | Art, mechanics, a11y | `animation-audio.md` | Animation/audio acceptance checklist |
| Monetization and live ops | NOT APPLICABLE | Premium one-off; no ads, IAP, subscription, events or live operations (`ASM-003`). | — | — | Re-check only if business model changes |
| Retention | NOT APPLICABLE | Complete single-player story with no daily loop, streaks, timed events, notifications or return-visit mechanics; sessions end at natural stops. | — | — | Re-check only if post-launch live content is added |
| Analytics and privacy | ACTIVE | Minimal, opt-in, consent-gated analytics (default off) to validate difficulty and accessibility; no PII. | Tech, ethics, release | `analytics-privacy.md` | Event-schema + consent tests |
| Release and legal | ACTIVE | Standard release checklist: policy, store, legal, production plan, risk register, 90-day plan. | All modules | `release-legal.md` | Release acceptance checklist |
| Asset prompts | ACTIVE | Mandatory final asset prompt pack for every generated output | All asset/audio/store specs | `asset-engine.md` | Coverage `PASS`, zero missing |

Notes:
- Every catalog module has a status and reason; inactive modules are not created as empty files and are listed as `N/A — reason` in `deliverable-manifest.md` and `GAME-DESIGN.md`.
- **Multiplayer / networking / social:** not requested and no module exists; it is not designed in this package. It would be `BLOCKED` if requested, because no network module exists.
- **Conditional decisions:**
  - Progression/economy is ACTIVE for unlocks, collection and mastery progression, with **no currency, no shop, no consumables**. This is a valid simpler progression plan under `modules/progression-and-economy.md`.
  - Analytics is ACTIVE as **opt-in, default-off**; rejecting leaves the game fully playable. No ads or personalisation SDK is used.
  - Simulation and AI are N/A because the crafting rule is a finite deterministic evaluator on authored data; every ingredient and request is authored.
