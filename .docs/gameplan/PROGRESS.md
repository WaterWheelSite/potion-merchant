# PROGRESS — Potion Merchant: The Apothecary of Impossible Things

- **Game slug:** `potion-merchant`
- **Output root (absolute):** `C:\Work\Game-dev\potion-merchant\.docs\gameplan\`
- **Repository:** `https://github.com/WaterWheelSite/potion-merchant` (public, branch `main`; local repo root `C:\Work\Game-dev\potion-merchant`)
- **Preset:** **Standard** (`ASM-001`; default rule because no preset was named)
- **Mode:** one-go mode (user asked to proceed without approvals until design + implementation plan are complete)
- **Last updated:** 2026-12-30 (all gates/batches complete; honest Gate 4/6 HOLDs recorded)

## Gate checklist

| Gate / batch | Status | Notes |
|---|---|---|
| Gate 1 — Understand (Checkpoint 1: Profile) | **Complete** | `profile.md`, `module-activation.md`, registers, `GAME-DESIGN.md` |
| Gate 2 — Reuse audit | **Complete** | `reuse-register.csv` (22 rows): no shared game code/art → `NEW` game systems/art/audio; Unity packages/fonts/skills `REUSE`; org pipeline/Addressables `CONFIGURE`; no invented component |
| Gate 3 — Design Batch A — Core play and content | **Complete** | `mechanics.md`, `reward-map.md`, `ethics-audit.md`, `levels.md`, `narrative.md`, `economy.md`, `data/ingredients.json`, `data/sites.json`, `data/requests/LVL-*.json` (16 files, 8 samples) |
| Gate 3 — Design Batch B — Presentation | **Complete** | `screens-and-ui.md` (27 screens), `art-assets.md` (231 visual contracts), `animation-audio.md` (157 ANM, 60 SFX bases/101 variants, 15 MUS, 4 HAP) |
| Gate 3 — Design Batch C — Engagement and operations | **Complete** | `analytics-privacy.md` (24 events, 15 KPIs, opt-in/default Off); Monetization and Retention are N/A under `ASM-003` |
| Gate 3 — Design Batch D — Technical, quality and release | **Complete** | `technical-plan.md`, `accessibility-localization.md`, `test-notes.md` (141 tests), `release-legal.md` |
| Gate 5 — Production plan and traceability (Checkpoint 2: Design) | **Complete** | `registers/traceability.csv` (304 rows, Standard depth), `deliverable-manifest.md`, `GAME-DESIGN.md` rebuilt |
| Mandatory final deliverable | **Complete** | `asset-engine.md`: 360 generated prompt rows + 157 source-only rows; coverage **PASS — zero missing prompts**; 0 prompt-check failures; no `TEMP-ASSET` prompt row |
| Gate 4 — Prototype result (Checkpoint 3) | **HOLD — awaiting prototype test results** | No prototype build or playtest exists; `OQ-006` open; protocol in `test-notes.md` §5 |
| Gate 6 — Release readiness and final handoff (Checkpoint 3) | **HOLD — verification pending** | No Unity build, runtime tests, legal/policy/trademark sign-off or asset candidate approval exists; `OQ-007`, `OQ-001`, `OQ-008`; `test-notes.md` §6 |

## Validation evidence (host-side only)

| Command | Result | Scope |
|---|---|---|
| `python tools/build_content_data.py` | exit 0 — wrote 25 ingredients, 6 sites, 16 requests | Emits canonical JSON |
| `python tools/validate_content.py` | **PASS — 0 errors** | 16 requests, 25 ingredients, 8 samples; canonical/alternate solutions valid 3 Dewdrops; availability, unlocks, rule-engine self-tests |
| `python tools/build_assets.py` | exit 0 — 360 generated outputs, 157 source-only, 0 prompt-check failures | Emits `asset-engine.md`, `animation-audio.md`, `data/asset-register.csv`, `data/spec-manifest.json` |
| `python tools/build_reuse.py` | exit 0 — 22 reuse rows | Emits `reuse-register.csv` |
| `python tools/build_ethics.py` | exit 0 — 56 ETH rows, 21 EQ questions | Emits `ethics-audit.md` |
| `python tools/build_registry.py` | exit 0 — 304 traceability rows, 1,174-line id registry, 141 tests parsed | Emits `registers/traceability.csv`, `registers/id-registry.md` |
| `python tools/validate_package.py` | **PASS — 0 errors, 0 warnings** (see `tools/validation_result.txt`) | Files, registers, content data, prompt coverage, asset contract, cross-doc IDs, story line limits, placeholders, ethics coverage |

**What the host validators do not cover:** Unity compilation/runtime, PlayMode/EditMode tests, UI layout at 6 resolutions and 150% text, screen reader, performance/soak, audio loudness/loops, generated asset quality/provenance, legal/policy live re-check, age rating, trademark clearance, playtests. All are `HOLD`.

## Module activation summary

- **ACTIVE: 19** — profile, mechanics, UI, player experience, prototype/validation, reuse audit, technical architecture, art, QA, accessibility, ethics, game feel/reward, level/content, narrative, progression/economy, animation/audio, analytics/privacy, release/legal, asset prompts.
- **NOT APPLICABLE: 4** — simulation (deterministic rules in mechanics; no agents/ticks/physics/production chains), AI/procedural (all handcrafted; no runtime generation), monetization/live ops (premium one-off, no ads/IAP/live ops), retention (no daily loop/streaks/notifications).
- **BLOCKED: 0** — multiplayer not requested; no network module exists and no networking is designed.

## Open counts (final)

| Register | Count | Status summary |
|---|---|---|
| REQ | **28** (`REQ-001`–`REQ-028`) | 15 P0, 13 P1; all Specified, tests linked; runtime HOLD |
| ASM | **24** (`ASM-001`–`ASM-024`) | Open — assumed; validation plans listed |
| OQ | **8** (`OQ-001`–`OQ-008`) | Open — includes Gate 4 (`OQ-006`) and Gate 6 (`OQ-007`) HOLDs |
| DEC | **18** (`DEC-001`–`DEC-018`) | Decided 2026-12-30 |
| RSK | **16** (`RSK-001`–`RSK-016`) | Open — mitigations active |
| POL | **11** (`POL-001`–`POL-011`) | Recorded 2026-12-30; live re-check HOLD; next review 2027-03-30 |
| ETH | **56** (`ETH-001`–`ETH-056`) | All PASS at design; 0 open FIX; RC re-audit HOLD |
| DM | **18** (`DM-001`–`DM-018`) | Specified; colour-combo Steps 1–6 |
| TC | **141** (`TC-UI-*`, `TC-CORE-*`, `TC-CONT-*`, `TC-SAVE-*`, `TC-NAR-*`, `TC-ANM-*`, `TC-AUD-*`, `TC-A11Y-*`, `TC-PERF-*`, `TC-ASSET-*`, `TC-REL-*`, `TC-ETH-*`, `TC-ANL-*`, `TC-ECO-*`, `TC-PT-*`) | Specified; 0 executed in a build; host validators PASS |
| LVL / ING / SHARD | **16 / 25 / 8** | Data validator PASS; 8 full samples |
| AST / ANM / SFX / MUS / HAP | **231 / 157 / 60 bases (101 variants) / 15 / 4** | Prompt coverage PASS; candidates not produced/reviewed |
| Traceability | **304 rows** | 28 requirement anchors + 141 tests + 16 content + 27 screens + 18 rewards + 56 ethics + 15 unlocks + 3 family anchors |

## Delivered files

**Master & control:** `GAME-DESIGN.md`, `PROGRESS.md`, `profile.md`, `module-activation.md`, `deliverable-manifest.md`, `reuse-register.csv`.
**Design sections:** `mechanics.md`, `reward-map.md`, `ethics-audit.md`, `levels.md`, `narrative.md`, `economy.md`, `screens-and-ui.md`, `art-assets.md`, `animation-audio.md`, `analytics-privacy.md`, `technical-plan.md`, `accessibility-localization.md`, `test-notes.md`, `release-legal.md`, `asset-engine.md`.
**Data:** `data/ingredients.json`, `data/sites.json`, `data/requests/LVL-*.json` (16), `data/asset-register.csv`, `data/spec-manifest.json`.
**Registers:** `registers/requirements.md`, `registers/id-registry.md`, `registers/assumptions.md`, `registers/decision-log.md`, `registers/open-questions.md`, `registers/risk-register.md`, `registers/policy-register.md`, `registers/traceability.csv`.
**Tools & evidence:** `tools/content_spec.py`, `tools/build_content_data.py`, `tools/validate_content.py`, `tools/asset_specs.py`, `tools/build_assets.py`, `tools/build_reuse.py`, `tools/build_ethics.py`, `tools/build_registry.py`, `tools/validate_package.py`, `tools/validation_result.txt`.
**Repository:** `README.md`, `.gitignore`.
**Not created (N/A — reason in manifest/GAME-DESIGN):** `simulation.md`, `ai-procedural.md`, `monetization.md`, `retention.md`.

## Next actions (owners and dates)

1. **Owner design sign-off (product owner, 2027-01-02):** review `GAME-DESIGN.md`, `DEC-001`–`DEC-018`, `ASM-001`–`ASM-024`, scope/business/platform assumptions; confirm or edit.
2. **Build the 2-day greybox prototype (Unity dev + designer, by 2027-01-13):** Boot/Hub + SITE-01 (2 traces) + `LVL-01-01` + `LVL-01-02` + fizzle/hint/pause-save + text outcome; `TEMP-ASSET-001`–`012`; implement the pure C# evaluator and fixtures from `mechanics.md` §3.2.
3. **Run the 5-player Round 1 playtest and convert `OQ-006` (QA lead + designer, by 2027-01-13):** Gate 4 thresholds in `test-notes.md` §5; record PASS/REVISE and update DEC/tests; production starts only after PASS + owner sign-off (build-start gate).
4. **Clear title/trademark and policy/AI-disclosure questions (owner + legal, before asset production/store page):** `OQ-001`, `OQ-004`, `OQ-008`; do not publish store page or finalize logo wordmark before clearance.
5. **Lock Unity baseline and CI (tech lead, at M2 start):** resolve `OQ-002`; create Unity 6.3 LTS project, package lock, assembly boundaries, content copy/validation, save/migration, Addressables groups; configure org `unity-publishing-pipeline`.
6. **Produce and review candidate assets/audio (artist + audio designer, M2–M3):** generate batches from `asset-engine.md`, review against acceptance checks, record provenance/AI-disclosure, replace `TEMP-ASSET`, keep zero missing prompts.
7. **Run M2–M5 gates (QA + owner):** Round 2 playtest, accessibility passes (`OQ-005`), device/performance/soak, legal/policy/age-rating sign-off (`OQ-007`), closed Steam Playtest gates, store assets/copy, then launch go/no-go.
8. **Post-launch (owner, weeks 1–12):** follow `release-legal.md` §6 with rollback/kill switches and evidence-based tuning only.

## Handoff statement

This repository delivers the complete **Standard** design and implementation-plan package for Potion Merchant. It is **design-complete and host-validated**, not a playable build and not a release approval. Gate 4 and Gate 6 remain **HOLD** until the prototype, build tests, playtests, asset reviews and legal/policy sign-offs actually exist; never report them as passed without that evidence.
