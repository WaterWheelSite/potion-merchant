# Potion Merchant — The Apothecary of Impossible Things

> *"Every ingredient has a story. Every potion has a purpose. And sometimes, the smallest bottle can change an entire world."*

A story-driven **2.5D cozy adventure / narrative puzzle** in which **Milo**, a young potion merchant, inherits a crooked apothecary between the human town of Hollowmere and the realm called **The Between**. Customers arrive with impossible problems — a grovekeeper whose forest has forgotten how to grow, a clockmaker who cannot remember the boy who dreamed a paper boat, a frozen village, a lonely giant who wants to know what laughter is for. Ingredients are physical fragments of extraordinary experiences: the first rain before it touched ground, dust from a sleeping moon's shadow, a dragon's last sigh, laughter left in theatre rafters.

- **Genre:** adventure / narrative puzzle (crafting-driven mystery)
- **Audience:** family-friendly, 10+ (ESRB E10+ / PEGI 7 target); reading age 10+
- **Platform:** Windows 10/11 PC via Steam; Steam Deck Verified target; keyboard/mouse + gamepad
- **Business model:** premium one-off; no ads, no IAP, no currency, no live ops, no daily loop; optional opt-in anonymous analytics (default Off)
- **Preset:** **Standard** — complete design and implementation-plan package (Gameplay Skill v3)

## Signature mechanic: Resonance Crafting

Every ingredient carries one **Essence** (Rain, Dream, Root, Warmth, Mirth, Spark, Voice, Hush) and one **Temper** (Cool, Warm, Bright). An Impossible Request lists required Essences, a required Temper and optionally forbidden Essences.

- Choose **2–3 ingredients** (or the four Keepsakes in the finale) for the Base / Heart / (Finish) slots.
- Potion Temper = the majority Temper; a tie is decided by the **Base** slot.
- Any valid brew helps the customer. Invalid brews are a kind **Soft Fizzle** — selection kept, nothing lost.
- **Dewdrops** express mastery: 1 = valid (Answered), 2 = valid with no extra Essence (Clean), 3 = valid + clean + fewest ingredients (Resonant). All stories advance at 1 Dewdrop; there is no fail state, no timer, no currency and no consumable.
- Hints are free and unlimited (Nudge / Point / Plan); all 25 ingredients are non-consumable living samples.

## Design and implementation package

The complete package lives in [`.docs/gameplan/`](.docs/gameplan/). Start with the master document:

- **[GAME-DESIGN.md](.docs/gameplan/GAME-DESIGN.md)** — complete master design and implementation plan (sections 0–20 + self-check)
- [PROGRESS.md](.docs/gameplan/PROGRESS.md) — gate status, open counts, validation evidence and next actions
- [profile.md](.docs/gameplan/profile.md) — Game Profile, classification axes, Experience Hypothesis, needs and smallest prototype
- [module-activation.md](.docs/gameplan/module-activation.md) — 19 active / 4 N/A / 0 blocked modules
- [mechanics.md](.docs/gameplan/mechanics.md) — Resonance Crafting rules, evaluator, controls, objects, states, tutorial, hints, recovery
- [reward-map.md](.docs/gameplan/reward-map.md) — 6-step colour combo and 18 `DM` reward rows
- [narrative.md](.docs/gameplan/narrative.md) — 11 cast entries, 40 two-line beats, 4 mystery boxes, 2 equal endings
- [levels.md](.docs/gameplan/levels.md) — 16 request units, 8 fully specified samples, 25 ingredients, 8 Echo Shards, content pipeline
- [economy.md](.docs/gameplan/economy.md) — progression-only no-currency model, 15 unlocks, shop restorations, free-completion proof
- [screens-and-ui.md](.docs/gameplan/screens-and-ui.md) — 27 screens/popups/overlays, tokens, components and Unity UI plan
- [art-assets.md](.docs/gameplan/art-assets.md) — art direction, layered 2.5D look system, budgets, 231 visual contracts
- [animation-audio.md](.docs/gameplan/animation-audio.md) — 157 animations, 60 SFX bases (101 variants), 15 music cues, haptics, sound-off map
- [analytics-privacy.md](.docs/gameplan/analytics-privacy.md) — 24 consent-gated events, 15 KPIs, opt-in/privacy model
- [technical-plan.md](.docs/gameplan/technical-plan.md) — Unity 6.3 LTS / URP 2D architecture, save system, budgets, CI and debug strip
- [accessibility-localization.md](.docs/gameplan/accessibility-localization.md) — `A11Y-01`–`20` and English keyed localization plan
- [test-notes.md](.docs/gameplan/test-notes.md) — 141 test cases, regression smoke list, Gate 4 and Round 2 playtest protocols
- [release-legal.md](.docs/gameplan/release-legal.md) — production plan, store/launch assets, playtest gates, legal/privacy/licence/IP, 90-day plan
- [ethics-audit.md](.docs/gameplan/ethics-audit.md) — 56-row audit covering `EQ-01`–`EQ-21` (all PASS at design, zero open FIX)
- [asset-engine.md](.docs/gameplan/asset-engine.md) — mandatory prompt pack: **360 generated prompt rows + 157 source-only rows**, zero missing prompts
- [registers/](.docs/gameplan/registers/) — requirements, IDs, assumptions, decisions, open questions, risks, policies, traceability (304 rows)
- [data/](.docs/gameplan/data/) — canonical ingredient/site/request JSON (16 request files, 8 samples), asset register, spec manifest

## Status

**Design and implementation-plan package complete and host-validated. Not a playable build; not a release approval.**

- **Gate 4 — Prototype:** `HOLD — awaiting prototype test results` (`OQ-006`). No prototype build or playtest exists yet.
- **Gate 6 — Release readiness:** `HOLD — verification pending` (`OQ-007`). No Unity build, runtime test, performance/soak run, legal/policy sign-off, age rating or trademark clearance exists yet.
- No generated art/audio files are included; the 360 asset rows are reviewable prompts/candidates requiring human review, provenance and AI-disclosure checks (`OQ-004`).

Host-side checks actually run and passing:

```powershell
python tools/validate_content.py
```

```powershell
python tools/validate_package.py
```

- Content validator: **PASS — 0 errors** (16 requests, 25 ingredients, 8 samples; all canonical/alternate solutions validated as 3 Dewdrops; rule-engine self-tests pass).
- Package validator: **PASS — 0 errors, 0 warnings** (`tools/validation_result.txt`).
- Asset prompt coverage: **360 generated prompts / 157 source-only rows / 0 missing / 0 prompt-check failures**.
- Traceability: **304 rows**; 28 requirements (15 P0, 13 P1); 141 tests; 56 ethics rows; 24 events; 11 policies; 16 risks; 24 assumptions; 18 decisions; 8 open questions.

**Scope of validation:** design data, registers, ID links, narrative line limits and prompt coverage only. Unity compilation, PlayMode/EditMode tests, UI layout, accessibility device passes, audio loudness, performance/soak, playtests, legal/policy/trademark review and asset review are **not** executed and remain `HOLD`.

## Repository layout

```text
.docs/gameplan/              Design and implementation package (master doc, sections, registers, data, asset-engine)
  data/requests/             16 canonical request JSON files (8 flagged as fully specified samples)
  registers/                 requirements, IDs, assumptions, decisions, open questions, risks, policies, traceability
tools/                       Reproducible generators and host-side validators
  validation_result.txt      Recorded validation output (host-side only)
README.md                    This file
.gitignore                   Unity/Python/OS ignores
```

## Regenerate and validate

All tools use the Python 3.11+ standard library only.

```powershell
python tools/build_content_data.py
```

```powershell
python tools/validate_content.py
```

```powershell
python tools/build_assets.py
```

```powershell
python tools/build_reuse.py
```

```powershell
python tools/build_ethics.py
```

```powershell
python tools/build_registry.py
```

```powershell
python tools/validate_package.py
```

## Next step

1. Owner reviews and signs off the design baseline (`GAME-DESIGN.md`, decisions, scope, business model).
2. Build the 2-day Unity 6.3 LTS greybox prototype (`Hub + SITE-01 + LVL-01-01 + LVL-01-02` with `TEMP-ASSET-001`–`012`) and run the 5-player Gate 4 playtest described in `test-notes.md` §5.
3. Resolve `OQ-001` (title/trademark clearance), `OQ-002` (Unity patch/package lock) and `OQ-004` (AI-content disclosure), then proceed through M2–M6 with the gates in `release-legal.md` §2.

**Repository:** `https://github.com/WaterWheelSite/potion-merchant`
