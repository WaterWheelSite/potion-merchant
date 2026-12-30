# GAME-DESIGN — Potion Merchant: The Apothecary of Impossible Things

## 0. Document control

| Item | Value |
|---|---|
| Game title | **Potion Merchant — The Apothecary of Impossible Things** |
| Slug | `potion-merchant` |
| Repository | `https://github.com/WaterWheelSite/potion-merchant` (public, branch `main`) |
| Output root | `C:\Work\Game-dev\potion-merchant\.docs\gameplan\` |
| Preset | **Standard** (`ASM-001`; selected by the Skill default rule because the user requested a complete design and implementation plan in one go without naming a preset) |
| Package version | 1.0.0 — Gate 1 (Profile), Gate 2 (Reuse), Gate 3 (Design, Batches A–D), Gate 5 (Production plan/traceability), mandatory `asset-engine.md`, Gate 4/6 honest assessments complete |
| Date | 2026-12-30 |
| Mode | One-go mode (user asked to proceed without approvals until the design and implementation plan is complete) |
| Source material | User brief "Potion Merchant — The Apothecary of Impossible Things" (`FACT-USER`) |
| Evidence labels | `FACT-USER`, `FACT-PROJECT`, `MEASURED`, `ASM`, `PROPOSAL`, `DEC`, `OQ`, `RSK` (+ psychology strength Research / Limited / Heuristic) |
| Owning files | Each section file owns its rules; this file is the complete master snapshot rebuilt after the final batch. |
| Status line | **Design and implementation-plan package complete. Prototype result: `HOLD — awaiting prototype test results`. Release readiness: `HOLD — verification pending`. No Unity build, runtime test, playtest, trademark clearance or legal sign-off is claimed.** |

**What exists in this repository:** the complete Standard design and implementation-plan package under `.docs/gameplan/`, canonical content JSON for 25 ingredients and 16 request units, 231 visual asset contracts, a 360-row generated asset prompt pack with 157 source-only rows, registers, traceability, and Python validators/generators (`tools/`). **What does not exist yet:** a Unity project/build, executed runtime tests, playtests, generated/final art/audio files, an analytics endpoint, legal review, age rating, or a cleared trademark. All runtime and legal items are marked `HOLD` with open questions `OQ-001`–`OQ-008`.

---

## 1. Executive summary

**Potion Merchant — The Apothecary of Impossible Things** is a story-driven **2.5D adventure / narrative puzzle** for PC (Windows via Steam) and Steam Deck (Verified target), family-friendly 10+, premium one-off, with no ads, no purchases, no currency, no timers and no fail states.

Milo inherits **The Wayward Bottle**, a crooked apothecary on **Lantern Quay** between the human town of Hollowmere and **The Between**, a realm made of shared experiences. Customers arrive with impossible problems: a grovekeeper whose forest has forgotten how to grow, a retired clockmaker who cannot remember the boy who dreamed a paper boat, a frozen village, a lonely giant who wants to know what laughter is for. Ingredients are physical fragments of extraordinary experiences — **Bottle of First Rain**, **Moonlight Dust**, **Dragon's Last Sigh**, **Echo of Laughter** — each carrying one **Essence** (Rain, Dream, Root, Warmth, Mirth, Spark, Voice, Hush) and one **Temper** (Cool, Warm, Bright).

Milo brews using **Resonance Crafting**: read the request's required Essences, Temper and forbidden notes; place 2–3 ingredients into Base/Heart/(Finish) slots (4 Keepsakes in the finale); watch the **Resonance Ring** preview coverage and Temper (majority, tie decided by the Base slot); Decant. Any valid brew helps the customer; 1–3 **Dewdrop seals** reward valid, clean and minimal brews. Hints are free and unlimited. Invalid brews produce a kind **Soft Fizzle** and nothing is lost.

The mystery: the shop's previous keeper, **Orrin Vale, the First Merchant**, created the **Original Essence** and disappeared. He is in fact the **Curator of the Quiet Archive**, preserving the Between's fragments in glass because he fears losing what he loves — and his hoarding is starving the realm. After 4 chapters and the four Keepsakes, Milo brews the Original Essence and chooses, with Orrin and the people who helped, between two equal warm endings: **The Open Spring** (return every stored experience to the world) or **The Many Hands** (entrust it to four people so no single hand owns it). Either ending is complete and the other is replayable from the Journal.

- **One thing that must be fun:** the "aha" of reading a human story as Essence + Temper and finding the clean minimal pair.
- **Largest design risks:** crafting becomes a trivial checklist or opaque guessing game (`RSK-001`); tutorial/icon confusion (`RSK-003`).
- **Largest technical risks:** rule-engine/UI/hint consistency (`RSK-002`); 2.5D layered scenes and UI within Steam Deck budgets (`RSK-006`).
- **Smallest prototype:** 2-build-day greybox with Hub + SITE-01 + `LVL-01-01` (Tutorial) + `LVL-01-02` (Easy), 12 `TEMP-ASSET` placeholders, 5-player Gate 4 test (`DEC-016`).
- **Scope:** 4 chapters × 3 main requests + 4 optional Echo Requests = **16 content units**; **25 ingredients**; 5 sites + shop hub; **8 fully specified samples**; **40 story beats**; **11 cast entries**; **27 screens/popups/overlays**; **231 visual asset rows**; **157 animations**; **60 SFX bases / 101 variants**; **15 music tracks/stems**.
- **Business model:** premium one-off; optional opt-in anonymous analytics (default Off); no ads/IAP/live ops/daily loop.

---

## 2. Game Profile (owner: `profile.md`)

| Field | Value |
|---|---|
| Player fantasy | Keeper of a strange apothecary who listens to impossible problems and brews small bottles that change how people carry their lives. |
| Player promise | *"Every ingredient has a story. Every potion has a purpose. And sometimes, the smallest bottle can change an entire world."* (`FACT-USER`) |
| Core action | Read an Impossible Request, choose 2–3 experience ingredients (4 Keepsakes in the finale), preview Essence/Temper, Decant; walk short 2.5D sites and hold Listen at Memory Traces to gather ingredients. |
| Core rule | Valid brew = allowed slot count + no duplicate + all required Essences covered + no forbidden Essence + potion Temper (majority; tie by Base) matches (or Any in finale). Dewdrops: 1 valid, 2 clean, 3 clean+minimal; finale always 3. No fail, no timer, no currency, non-consumable ingredients. |
| Core loop | Read Request → choose ingredients → preview Ring → Decant → reaction vignette → Journal/world change → next request or stop. |
| Win / fail | No fail. Each valid brew completes the request at 1–3 Dewdrops; story ends with the Original Essence brew and one of two equal endings. |
| Session / length | 15–25 min = 2–3 requests + hub (`ASM-006`); full game 4–6 h target (structured main path ≈3.5–4.5 h + optional Echoes/revisits, validate in playtest). |
| Natural stopping points | Request Summary, Hub, Chapter Card, Journal, Pause/Quit (everything auto-saves). |
| Audience | Family-friendly **10+** (ESRB E10+ / PEGI 7 target), reading age 10+, English launch. |
| Needs served | Top 3: **Curiosity** (mystery, ingredients), **Relatedness** (listening to customers), **Competence** (clean minimal brew, 3 Dewdrops). Secondary: autonomy, calm, completion. Not targeted: competition, urgency/FOMO, gambling-style reward, grinding, spending, social pressure. |
| Thank You Test | *"The player will be glad tomorrow that they played because they were listened to by a story that treated its characters kindly, they solved each impossible request with a fair idea of their own, and they could stop at any moment without losing anything or feeling pressured."* |
| Experience Hypothesis | "For cozy-adventure players aged 10+ who enjoy storybook worlds and gentle deduction, Potion Merchant delivers the feeling of being a potion merchant who listens to impossible problems and solves them through carefully chosen fragments of experience, through Resonance Crafting and short 2.5D excursions, and succeeds if, in a prototype playtest with 5 target players, at least 4 of 5 understand the first two requests' goals unaided, at least 4 of 5 explain why a brew is valid/invalid, at least 4 of 5 want the next request, median enjoyment ≥4/5, median fairness ≥4/5, with zero crashes/P0 blockers." |

**Classification (axes separate):** adventure / narrative puzzle (crafting-driven mystery) · level-session model grouped into chapter sittings · 4 chapters + Echo Requests · **2.5D** layered 2D painted side-view diorama with soft 3D look (no runtime 3D meshes) · side-view parallax camera · handcrafted storybook painterly 2D + soft-depth UI · hybrid keyboard/mouse + gamepad · character-led linear story with 4 mystery boxes and one equal two-ending choice · layered complexity · Windows/Steam + Steam Deck target · premium one-off, no ads/IAP/live ops · small team, **Standard** preset.

**Prototype:** 2-build-day greybox/placeholder prototype: shop hub, SITE-01 (two traces), `LVL-01-01`, `LVL-01-02`, fizzle, hint panel, pause/save, text outcome; 5 target players; Gate 4 thresholds. **Status: HOLD — awaiting prototype test results (`OQ-006`).**

---

## 3. Module Activation Report (owner: `module-activation.md`)

Preset Standard · **19 ACTIVE · 4 NOT APPLICABLE · 0 BLOCKED** (23 catalog modules).

| Module | Status | Reason (short) |
|---|---|---|
| Game understanding and profile | ACTIVE | Core Gate 1 profile, hypothesis, classification |
| Mechanics and interaction | ACTIVE | Resonance Crafting, controls, hints, tutorial, recovery |
| UI and screens | ACTIVE | 27 screens, tokens, components, Unity UI plan |
| Player experience | ACTIVE | Always loaded; needs, rationale |
| Prototype and validation | ACTIVE | Always loaded; Gate 4 protocol (HOLD) |
| Reuse audit | ACTIVE | Always loaded; 22 rows, Gate 2 PASS |
| Technical architecture | ACTIVE | Unity 6.3 LTS, URP 2D, pure domain, save, budgets |
| Art and asset pipeline | ACTIVE | 2.5D look, 231 asset contracts, budgets, review gates |
| QA and playtesting | ACTIVE | 141 tests, smoke list, device matrix, playtests (HOLD) |
| Accessibility and localization | ACTIVE | `A11Y-01`–`20`, English keyed launch |
| Ethics | ACTIVE | 56-row full audit, all PASS at design |
| Game feel and reward | ACTIVE | 6-step colour combo, 18 `DM` rows |
| Level and content design | ACTIVE | 16 requests, 8 samples, 25 ingredients, validator PASS |
| Narrative and world | ACTIVE | 11 cast, 40 beats, 4 mysteries, 2 endings |
| Progression and economy | ACTIVE | Unlocks/collection/Dewdrops; **no currency by design** |
| Simulation and systems | NOT APPLICABLE | Deterministic crafting rules + handcrafted traces fully specified in mechanics; no agents/ticks/physics/production chains |
| AI and procedural systems | NOT APPLICABLE | All content handcrafted; hints from validated data; no runtime generation |
| Animation and audio | ACTIVE | 157 ANM, 60 SFX bases/101 variants, 15 music, 4 haptics |
| Monetization and live ops | NOT APPLICABLE | Premium one-off; no ads/IAP/live ops/events (`ASM-003`) |
| Retention | NOT APPLICABLE | Complete single-player story; no daily loop/streaks/notifications/return-visit mechanics |
| Analytics and privacy | ACTIVE | Optional opt-in analytics, default Off, 24 events |
| Release and legal | ACTIVE | Standard checklist, production plan, 90-day plan (sign-off HOLD) |
| Asset prompts | ACTIVE | Mandatory `asset-engine.md`, 360 prompts, zero missing |

Multiplayer/network/social: not requested, no module exists, not designed (would be `BLOCKED` if requested).

---

## 4. Narrative and World (owner: `narrative.md`)

**Premise:** Milo inherits The Wayward Bottle on Lantern Quay, between Hollowmere and The Between. Ingredients are fragments of extraordinary experiences. The First Merchant, **Orrin Vale**, created the Original Essence, discovered it could erase memory/emotion/identity, and vanished. In truth he is the **Curator of the Quiet Archive**, hoarding the Between's fragments in glass to keep them safe — and starving the realm of the sharing that sustains it. Milo serves 4 chapters of customers, gathers the four Keepsakes (First Rain, Moonlight Dust, Dragon's Last Sigh, Echo of Laughter), brews the Original Essence and chooses how to share it.

**Cast (11):**

| ID | Name | Role | Want → flaw → change | Signature sound |
|---|---|---|---|---|
| `CH-01` | Milo | Protagonist, young potion merchant/listener | Wants to be useful → believes every problem has one right potion he must find alone → learns to help people share and to share the final choice | `SFX-CH-001` |
| `CH-02` | Brindle | Lantern-fox shop spirit, guide/companion | Wants to keep Milo/shop safe → hides grief behind jokes → says his thank-you and chooses to stay | `SFX-CH-002` |
| `CH-03` | Willa | Last grovekeeper of the Withering Wood; Ch.1 + Relax Echo client | Wants her forest to grow → clings to the old forest → plants a new seed and welcomes new shoots | `SFX-CH-003` |
| `CH-04` | Toby Ash | Retired clockmaker; Ch.2 client twice | Wants to remember the boy who dreamed a paper boat → thinks wonder belongs to children → folds boats with neighbourhood children and finishes his sketchbook | `SFX-CH-004` |
| `CH-05` | Nico | Young lamplighter of Frostmere; Ch.3 client | Wants his frozen village warm → thinks warmth is a bigger fire → learns warmth is people coming out to share soup | `SFX-CH-005` |
| `CH-06` | Ember | Ancient dragon of Dragon's Rest; Ch.3 client | Wants rest with purpose → gives everything away until empty → keeps a pilot light and teaches Nico to tend it | `SFX-CH-006` |
| `CH-07` | Morrow | Lonely stone-and-moss giant of Floating Isles; Ch.3–4 + Bonus client | Wants to know what laughter is for → hides because he thinks his size frightens people → laughs with the town and becomes bridge-keeper | `SFX-CH-007` |
| `CH-08` | The Sleeping Moon | Keeper of the Archive door | Wants to open the door without fear → held still so long it forgot morning → wakes and opens the door | `SFX-CH-008` |
| `CH-09` | Lark | Last understudy of the Gaiety Theatre; Ch.4 client | Wants the bow she never took → believes she must disappear after being seen → bows, stays to teach | `SFX-CH-009` |
| `CH-10` | Orrin Vale | First Merchant / Curator of the Quiet Archive; final client | Wants to keep every precious thing safe → equates preserving with living and bottled his goodbye → trusts living people to carry what he loves | `SFX-CH-010` |
| `CH-11` | Bram | Roof gargoyle; Ch.1 client, comic relief | Wants one good sleep → thinks resting means being useless → sleeps, wakes for festivals, becomes welcome committee | `SFX-CH-011` |

**Story arc:** ARC-01 The shop that chose Milo (`STB-001`); ARC-02 Chapter 1 The Rain That Never Landed (R1 Rain Garden wakes, Bram sleeps, first letter); ARC-03 Chapter 2 The Moon's Quiet Shadow (R2 Moon Loft Library, midpoint reveal at `STB-014`); ARC-04 Chapter 3 The Ember Beneath the Mountain (R3 Ember Hearth Laboratory, Morrow's first smile); ARC-05 Chapter 4 The Theatre of Small Laughs (R4 Long Table & Map Room, Floating Isles bloom, Quiet Archive opens); ARC-06 The Keeper of the Quiet Archive (Orrin revealed, Original Essence brewed, choice offered); ARC-07 Two ways to share a world (ending A/B + epilogue, R5 Between Window).

**Beats:** 40 beats (`STB-001`–`STB-040`), each exactly **2 lines ≤78 characters**, skippable first frame, replayable from Journal; 32 main + 8 Echo beats. Exact text and screen mapping live in `narrative.md` §4.

**Mystery boxes (plant → recall → answer):**
1. **CHP-01** Who sends the letters / why does the shop feel waiting? `STB-007` → `STB-001`/`STB-004` → `STB-014`, completed `STB-027`.
2. **CHP-02** Why does the Moon hide its face over a locked door? `STB-008` → `STB-011` → `STB-012`/`STB-014` (Moon held the Archive shut at Orrin's request; morning call opens it).
3. **CHP-03** Why did the dragon give away her last sigh? `STB-015` → `STB-018` → `STB-019` (to melt the pass and keep Frostmere alive; she wants rest with a pilot light).
4. **CHP-04** What happened to the Gaiety Theatre's final act? `STB-022` → `STB-025` → `STB-026`/`STB-027` (last play interrupted when Orrin sealed the Archive; Lark's bow reopens the stage).

**Endings:** `SCR-STORY-05` presents Two equal cards (no default/recommended/timer): **The Open Spring** (`STB-030`: pour the Essence into the Heartspring, every kept memory goes home; the Between opens) and **The Many Hands** (`STB-031`: break the seal into four cups so no one carries it alone; the Between learns from many). Both are warm, complete and replayable via Journal without losing progress. Epilogue (`STB-032`) adapts to Echo completion. Tone: warm, wistful, gently funny, hopeful; Orrin treated with empathy; no guilt, shame, panic, urgency or scary content.

---

## 5. Mechanics and Interaction (owner: `mechanics.md`)

**Core rule (authoritative):**
```text
selected = ordered ingredients in [Base, Heart, Finish, Crown]
valid = slot_count_allowed AND no_duplicates
        AND (finale -> set(selected) == set(exact_keepsakes))
        AND required_essences ⊆ selected_essences
        AND forbidden_essences ∩ selected_essences == ∅
        AND (temper == Any OR potion_temper == temper)
potion_temper = unique majority Temper; on a tie -> Temper of selected[0] (Base)
dewdrops = 3 if finale
         = 1 + clean + (clean AND minimal)   # valid only
  clean   = every selected Essence is required
  minimal = len(selected) == len(required_essences)
invalid -> Soft Fizzle (no fail, selection kept)
```

**Request anatomy:** required Essences (2–4), forbidden Essences (0–2), required Temper (Cool/Warm/Bright/Any), allowed slots (2–3; exactly 3 for 3-Essence; exactly 4 for finale), canonical solution + optional alternates. **Ingredient anatomy:** one Essence, one Temper, potency 1–3 (flavour only), non-consumable.

**Controls (`CTRL-01`–`CTRL-15`):** full keyboard/mouse and gamepad parity through an input-intent layer — focus/navigate, walk, hold Listen (1.2 s; release pauses 4 s then decays 50%/s; leaving cancels), open shelf, pick/place (click-to-place and drag; keyboard/gamepad focus+confirm), select slot, remove/swap, Decant (600 ms input lock + 1.6 s state lock), hints, pause/back, dialogue advance, skip, Journal, map, sliders/toggles. Hold-free Listen option in Settings. No touch/motion/multiplayer input.

**Objects (`OBJ-001`–`OBJ-012`):** Request Card, Ingredient Bottle, Alembic Slots, Resonance Ring, Alembic, Bram the Gargoyle, Memory Trace, Old Well, Echo Shard, Keepsake Cabinet, Recipe Journal, Listening Lens. Physics: **N/A — deterministic state rules; no physics outcomes**; pure C# evaluator; cosmetic RNG only.

**Tutorial:** one idea per unit across the first 10 main requests, prompts ≤14 words, safe practice, skip/replay, accessibility variants, no timers/ads/purchases. **Hints:** free/unlimited Nudge (authored + live status), Point (safe canonical ingredient), Plan (ordered canonical + rationale; says so if current brew already works); Gentle Assist non-modal after 3 fizzles, once per request/session, never penalized. **Recovery:** Soft Fizzle 1.4 s names every violated rule, selection preserved, Adjust ≤0.2 s; drafts auto-save; Base removal promotes Heart; app background resolves deterministically; Pause/Quit safe.

**Mechanics list:** MECH-001 Read Request; MECH-002 Resonance Crafting; MECH-003 Dewdrop Mastery; MECH-004 Hints/Assist; MECH-005 Listen/Gather; MECH-006 Reaction Vignette; MECH-007 Shop Restoration/Journal; MECH-008 Finale Keepsake Brew/Choice. **Flow states:** `SYS-01` BOOT through `SYS-18` ERROR_RECOVERY. **Prototype gate:** HOLD — awaiting prototype results.

---

## 6. Level and Content Design (owner: `levels.md`; data `data/requests/LVL-*.json`)

**Scope:** 4 chapters × 3 main + 4 Echo (1 Relax, 1 Bonus, 2 Echo) = **16**. **25 ingredients**. **5 sites + hub**. **8 Echo Shards** (`SHARD-01`–`SHARD-08`). **8 fully specified samples**: `LVL-01-01` (Tutorial), `LVL-01-02` (Easy), `LVL-02-01` (Medium), `LVL-02-03` (Hard), `LVL-03-03` (Expert), `LVL-EX-01` (Relax), `LVL-EX-02` (Bonus), `LVL-04-03` (Finale). JSON schema `potion-request/1`; validator `tools/validate_content.py` **PASS** (16/16; 8 samples; all canonical/alternate solutions valid 3 Dewdrops; no future-chapter ingredient; rule-engine self-tests pass).

| ID | Title | Tier / type | Required → Forbidden → Temper | Canonical solution | 3-drop target / min (`ASM`) |
|---|---|---|---|---|---|
| `LVL-01-01` | The Withering Wood | Tutorial / story | Rain, Root → none → Cool | ING-001 First Rain + ING-006 Hearthseed | 0.95 / 6 |
| `LVL-01-02` | The Thank-You That Wouldn't Leave | Easy / story | Voice, Spark → none → Cool | ING-019 Wellwish + ING-018 Kindling Word | 0.85 / 5 |
| `LVL-01-03` | A Lullaby for the Gargoyle | Medium / story | Hush, Mirth → Spark → Cool | ING-022 Hushfern + ING-014 Ticklish Breeze | 0.75 / 7 |
| `LVL-EX-03` | The Well That Forgot Its Echo | Hard / echo | Voice, Root → Rain → Cool | ING-019 Wellwish + ING-006 Hearthseed | 0.55 / 8 |
| `LVL-02-01` | Toby's Paper Boat | Medium / story | Dream, Hush → Spark → Cool | ING-003 Moonlight Dust + ING-022 Hushfern | 0.70 / 8 |
| `LVL-02-02` | A Morning Call for the Moon | Medium / story | Voice, Spark → Hush → Bright | ING-021 Dawnbell + ING-016 Comet's First Step | 0.65 / 8 |
| `LVL-02-03` | The Last Page of Toby's Sketchbook | Hard / story | Dream, Root → Spark → Warm | ING-004 Lullaby Quill + ING-007 Threshold Stone | 0.55 / 9 |
| `LVL-03-01` | Frostmere's Cold Hearth | Medium / story | Warmth, Rain → Hush → Warm | ING-009 Dragon's Last Sigh + ING-002 Thawdrop (alt ING-010 Embertear + ING-002) | 0.65 / 9 |
| `LVL-03-02` | A Rest with a Pilot Light | Hard / story | Warmth, Spark, Hush → Rain → Warm | ING-010 Embertear + ING-017 Cinderheart + ING-024 Emberquiet | 0.50 / 10 |
| `LVL-03-03` | Morrow's First Smile | Expert / story | Mirth, Warmth → Hush → Cool | ING-014 Ticklish Breeze + ING-012 Snowblanket | 0.45 / 10 |
| `LVL-EX-01` | A Rain That Knows Home | Relax / relax | Rain, Root → Spark → Warm | ING-002 Thawdrop + ING-007 Threshold Stone | 0.80 / 6 |
| `LVL-04-01` | The Whole Laugh | Expert / story | Mirth, Warmth, Voice → Hush → Bright | ING-013 Echo of Laughter + ING-011 First Candle + ING-021 Dawnbell (alt ING-015 Gigglebell + ING-011 + ING-021) | 0.45 / 11 |
| `LVL-04-02` | The Bow That Never Came | Hard / story | Voice, Spark → Hush → Warm | ING-020 Curtain Call + ING-017 Cinderheart | 0.50 / 11 |
| `LVL-EX-02` | The Festival of Small Things | Bonus / bonus | Mirth, Root → Hush → Bright | ING-013 Echo of Laughter + ING-008 Bramblecrown | 0.70 / 7 |
| `LVL-EX-04` | The Keeper's Last Page | Expert / echo | Dream, Voice, Hush → Mirth → Bright | ING-005 Paper Moon + ING-021 Dawnbell + ING-025 Stage Hush | 0.40 / 9 |
| `LVL-04-03` | The Original Essence | Finale / finale | Rain, Dream, Warmth, Mirth → none → Any; exact 4 Keepsakes | ING-001 + ING-003 + ING-009 + ING-013 (any order) | 0.95 / 12 |

**Ingredient archive (`ING-001`–`ING-025`)** spans 8 Essences × 3 Tempers (Rain has Cool/Warm; other Essences cover all three): Chapter 1 SITE-01 has 8 (`ING-001, 006, 007, 011, 014, 018, 019, 022`), Chapter 2 SITE-02 adds 4 (`ING-003, 004, 016, 021`), Chapter 3 SITE-03 adds 7 (`ING-002, 009, 010, 012, 017, 023, 024`), Chapter 4 SITE-04 adds 6 (`ING-005, 008, 013, 015, 020, 025`). Each has a bottle asset (`AST-ING-###`), story line and site trace. Full table with stories and usage in `levels.md` §6.

**Sites/chapters:** `CHP-01` The Rain That Never Landed (SITE-01 Lantern Quay & Whispering Verge; Keepsake First Rain; R1 Rain Garden); `CHP-02` The Moon's Quiet Shadow (SITE-02 Silverdream Observatory; Keepsake Moonlight Dust; R2 Moon Loft Library); `CHP-03` The Ember Beneath the Mountain (SITE-03 Dragon's Rest & Frostmere; Keepsake Dragon's Last Sigh; R3 Ember Hearth Laboratory); `CHP-04` The Theatre of Small Laughs (SITE-04 Gaiety Theatre & Floating Isles; Keepsake Echo of Laughter; R4 Long Table & Map Room; finale at SITE-05 Quiet Archive & Heartspring; R5 Between Window).

**Difficulty curve:** tutorial 95% → easy 85% → medium 75/70/65/65% → hard 55/55/50/50% → expert 45/45/40% with relief units `LVL-02-01`, `LVL-03-01`, `LVL-EX-01`, ceremonial `LVL-04-03`; no timers/fail; 4–12 min per unit (`ASM`). **Pipeline:** author JSON → `validate_content.py` → solution audit → human play → in-engine check → release quality bar; invalid data is rejected; rollback via JSON revision + `request_enabled` flags. **Post-launch live content:** N/A — complete launch story; optional free Echo Tales backlog only in `release-legal.md`.

---

## 7. Progression and Economy (owner: `economy.md`)

**No currency exists.** There is no `CUR-*`, wallet, shop, IAP, ads, energy, lives or consumable. The simpler progression-only model is used: fixed story unlocks, non-consumable collection, mastery seals and automatic restorations.

**Resources (`RES-01`–`RES-05`):** Ingredient samples (25, non-consumable living pinch), Dewdrop seals (mastery 0–3 per request, 48 possible; best = max, never spent), Echo Shards (8, lore only), Keepsakes (4 key ingredients), Story beats/Echo pages (40 + 16 recipe pages). **Currencies: N/A — none.**

**Unlock schedule (`UNL-001`–`UNL-015`):**
- `UNL-001` New Game: Hub, SITE-01, `LVL-01-01`, 8 Ch.1 traces.
- `UNL-002` after 01-01 → 01-02; `UNL-003` after 01-02 → 01-03.
- `UNL-004` after 01-03: Ch.1 card, R1 Rain Garden, SITE-02 + 4 Ch.2 traces, `LVL-02-01`, `LVL-EX-03` (Echo, optional).
- `UNL-005`/`UNL-006` → 02-02 / 02-03.
- `UNL-007` after 02-03: Ch.2 card, R2 Moon Loft Library, SITE-03 + 7 Ch.3 traces, `LVL-03-01`.
- `UNL-008`/`UNL-009` → 03-02 / 03-03.
- `UNL-010` after 03-03: Ch.3 card, R3 Ember Hearth Laboratory, SITE-04 + 6 Ch.4 traces, `LVL-04-01`, `LVL-EX-01` (Relax, optional).
- `UNL-011` after 04-01 → `LVL-04-02` + `LVL-EX-02` (Bonus, optional).
- `UNL-012` after 04-02 → `LVL-04-03` Finale, `LVL-EX-04` (Echo, optional), SITE-05.
- `UNL-013` four-Keepsake finale tray with Finale; `UNL-014` endings A/B, epilogue, R5 Between Window, post-game replay; `UNL-015` Keepsake Cabinet 4-of-4 when all four Keepsakes gathered.

**Pacing:** main-path structured estimate ≈3.5–4.5 h including excursions/hub + optional Echoes 30–40 min; sessions 15–25 min (2–3 requests); Day 1 reaches Ch.1 complete + Ch.2 start; Day 7 reaches Ch.3 + Echoes; Day 30 completes/replays both endings + Journal. **Free completion:** every player is a free player — nothing to buy; all 16 requests, 25 ingredients, 8 Shards, 48 seals, both endings reachable (no currency, no consumables, free hints, non-consumable ingredients). **Integrity:** no timers/clock effects; idempotent gathers/completions; best seal = max; repeat completion no duplicate; no negative balance/overflow; no cloud/account. **Economy simulator:** N/A — no currency/timed/stochastic economy; deterministic validators substitute.

---

## 8. Screens and UI (owner: `screens-and-ui.md`)

**27 active screens/popups/overlays:** `SCR-BOOT-01` Splash/Loading; `SCR-MENU-01/02/03` Main Menu, Save Select (3 slots), Credits; `SCR-HUB-01` Shop Hub; `SCR-BOARD-01` Request Board; `SCR-REQUEST-01` Request Card; `SCR-CRAFT-01` Crafting Lab; `SCR-CRAFT-02` Hint Panel; `SCR-RESULT-01` Request Summary; `SCR-RESULT-02` Chapter Card & Restoration; `SCR-EXP-01` Excursion Explore HUD; `SCR-EXP-02` Listen & Vignette; `SCR-MAP-01` Site Travel Map; `SCR-JOURNAL-01/02/03` Journal tabs; `SCR-STORY-01` Story Beat Overlay; `SCR-STORY-05` Final Choice; `SCR-STORY-06` Ending & Epilogue; `SCR-POPUP-01` Pause; `SCR-POPUP-02` Settings; `SCR-POPUP-03` How to Play; `SCR-POPUP-04` Confirm Dialog; `SCR-POPUP-05` Consent & Privacy; `SCR-POPUP-06` Error Recovery; `SCR-POPUP-07` Toast Layer. **N/A categories (7):** Shop/Purchase/Restore, Ads, Daily/Streak, Rate Prompt, Parent Gate, Language/Notification Settings, Leaderboard/Social — each with a reason.

**Layout/tokens:** 1920x1080 reference; CanvasScaler match 0.5; 48 px safe margin; 8 px spacing; supported 16:9, 16:10 (Deck 1280x800), 21:9; test matrix 6 sizes. Palette tokens: ink `#1E2433`, parchment `#F6E7C9`, parchment-deep `#E8D3A8`, surface `#FFF4DC`, teal primary `#2F8F83`, primary-deep `#246E65`, accent amber `#E3A43B`, rose `#D97A86`, plum `#6D4E8C`, moss `#6F8E55`, moon `#8FB8DE`, text primary `#222638`, secondary `#555266`, success `#2F6F5A`, warning `#7A4E0C`, error `#A53F3F`, focus `#1F78A8`/`#4FC3F7`. Essence hues/shapes and Temper colours/shapes are paired with labels. Contrast measured: 12.26:1 primary text on parchment, 5.14:1 secondary on deep parchment, 5.50:1 cream on primary-deep, 12.68:1 on ink, errors/warnings ≥4.85:1; primary 26 px button label passes 3:1 at lightest gradient (3.58:1). **Typography:** Fraunces (Title 64/72, Heading 40/48, Subheading 28/36) + Nunito Sans (Body 24/34, Button 26/32, Caption 18/26, Number 36/44), both SIL OFL 1.1 (verify at download); text scale 100/125/150%.

**2.5D UI depth:** E0 world; E1 panels/cards (bevel 8 px, shadow +4/+6 blur 10 30%); E2 popups (bevel 12, +6/+8 blur 16 35%); E3 toasts (bevel 8, +8/+10 blur 20 40%); primary button bevel 10 px, press travel 10 px, secondary/icon 8 px; focus 4 px two-tone ring; no flat unshaded final rectangles. **Components:** primary/secondary/icon buttons, toggle, slider, tab, card, popup, toast, progress, Dewdrop, badge, tooltip, list item, map node, spinner, scroll, confirm, consent toggle, Request Card, Ingredient Shelf Card, Resonance Ring — all with states, tokens, `ANM-UI-*` and `SFX-UI-*`. **Unity UI plan:** scenes Boot/MainMenu/Hub/Excursion; prefab list; Canvas Screen Space Overlay sorting (World 0, HUD 100, Panels 200, Popups 300, Toasts 400); layer sorting (EnvFar -100 … EnvOverlay 60); Addressables groups; 27 screen specs with layout/elements/states/actions/anim/sound/back/edge/a11y/analytics.

---

## 9. Art and Asset Pipeline (owner: `art-assets.md`; register `data/asset-register.csv`; prompts `asset-engine.md`)

**Direction:** handcrafted, luminous, wistful, cozy, storybook. Six mood references in words (crooked glowing apothecary at dusk; sleeping moon in brass lens; copper alembic with violet-gold liquid; pocket cloud raining on rosemary; velvet theatre seat with paper moon; four glowing bottles on linen). Shape language: rounded vessels, arches, scalloped labels, leaf/bell curves; sharp points only brambles/ink. Materials: glass, copper, oak/paper, wool, stone/moss, painted light. No gore, horror, weapons, modern tech, existing IP, gambling/urgency imagery, photoreal, baked text (except approved logo).

**2.5D representation:** layered 2D painted side-view diorama (far/mid/near/foreground, parallax 0.15/0.4/0.8/1.2) with soft 3D look; no runtime 3D meshes. Sites S01–S04: 4 layers × Dormant/Restored = 32; Shop: 4 base + 5 restoration overlays (R1–R5); S05 Archive: 4 layers + 2 ending overlays; total env 47. **2.5D look rules:** fixed top-left 45° light, lit top-left highlight/shaded bottom-right; 4 layered depth; soft shadows per E1/E2/E3; 2–3 stop gradients; 4 px ink outline + 2 px inner contour; subtle top-face lift; 3/4 props; 32-px 9-slice frames (48 px popups); press travel = bevel height; consistency repeated in prompts; accessibility guard (no colour-only, no contrast loss, reduced motion, ≤3 flashes/s).

**Inventory (231 visual rows):** environment 47, characters 43 pose sprites (11 characters), ingredients 25, objects 20 state files (Alembic, Ring, Trace, Echo Shard, Lens, Keepsake Cabinet 0–4, Old Well), VFX atlases 7, UI/branding 86, generated store art 3. Plus source-only fonts 2, real captures 6 screenshots + 1 video capture. **Budgets (`ASM`):** runtime texture memory ≤320 MB (≤280 MB Deck), env ≤220 MB, character/ingredient/object/VFX ≤60 MB, UI ≤40 MB; source masters kept separately; BC7 high quality; atlases 2048 (UI/ING/OBJ) or 4096 (ENV/CH) with 4 px padding; naming `ast_<area>_<id>_<state>`; `TEMP-ASSET-001`–`012` placeholders only in prototype and mapped to final IDs; zero in beta/release. **Workflow:** generate batches per family from prompts → human review against acceptance checks → import/inspect in real scene → approve/reject/regenerate → provenance + AI-disclosure records → integrate → remove placeholders. **Status:** all 231 are candidates; review is HOLD.

---

## 10. Animation and Audio (owner: `animation-audio.md`; generated from `tools/asset_specs.py`)

**Animation:** **157 `ANM` IDs** — 20 UI (full button state set; primary 10 px/secondary/icon 8 px bevel travel; press 80 ms; release 160–200 ms), 12 screen transitions, 6 map, 14 crafting, 8 excursion, 43 character animations for 11 characters, 7 VFX flipbooks, 47 ambient layer loops (one per environment layer/overlay). **13 generated sheets**: 6 character sheets (Milo idle/walk, Brindle idle/walk, Morrow laugh, Moon waking) + 7 VFX sheets (Listening ring, amber catch, rose clean ring, violet-gold halo, golden payoff, warm restoration bloom, fizzle mist); the remaining 144 are procedural/sprite-swap using static pose sprites and are source-only in `asset-engine.md` §6. Every row has target, trigger, description, duration, easing, loop, layers, interrupt, reduced-motion alternative, sound ID, haptic and priority. 2.5D rules: parallax per layer, bevel travel, soft contact shadows, no 3D rotation; max 80 active particles (`ASM`), pooling, ambient pauses offscreen/popup/Pause/focus loss; reduced motion removes all listed motion, particles, typewriter, zoom, shake; photosensitivity ≤3 flashes/s, no full-screen white flash.

**Audio:** **60 SFX bases → 101 variant files** (UI 14 bases/16 files; Craft 14/26; Reward 11/16; Excursion 10/17; Characters 11/26), **15 music cues/stems** (`MUS-001`–`MUS-015`), **4 haptic patterns** (`HAP-001`–`004`). Direction: warm storybook chamber ensemble (clarinet, celesta, glass marimba, harp, nylon guitar, piano, cello, soft strings, upright bass, brushed percussion, non-verbal pads), 58–92 BPM, no voice-over. Mixer: Master 0 dB, Music -6, SFX -3, UI -4, Ambience -12; loudness -16 LUFS full mix, -18 LUFS stems, -24 LUFS ambience, true peak <-1 dBTP; 24-voice cap with priority stealing; 200 ms quiet dip before Steps 4–6; ducking: payoff 6 dB (80 ms attack/500 ms release), fizzle 3 dB 1.4 s, Pause 6 dB; focus loss mutes and restores. Adaptive: `MUS-003` hub layers enter by restoration count (1–4); `MUS-010` crafting Bloom stem 400 ms in when preview valid, 600 ms out when invalid. Sound-off substitutes exist for every SFX base; sound-off completion is mandatory. Haptics gamepad-only, default Off, never sole feedback. Colour-combo pairing table maps Steps 1–6 to ANM/SFX/HAP/reduced-motion replacements.

---

## 11. Analytics and Privacy (owner: `analytics-privacy.md`)

**Model:** optional, opt-in, **default Off**, consent-gated (`SCR-POPUP-05`) before any event, queue or network call; rejecting is primary and blocks nothing; withdrawal stops transmission and clears queued data; random resettable `install_id` + ephemeral `session_id`; no ads, purchases, accounts, PII, location, contacts, camera, microphone, free text; no vendor/SDK named; endpoint optional (no-op sink acceptable). Queue cap 500, 30-day expiry, dedupe key `session_id + event_name + seq`, retry backoff 1/5/30 min, never blocks play.

**24 events (`ANL-001`–`ANL-024`):** `app_open`, `first_open`, `session_start`, `consent_changed`, `tutorial_step`, `tutorial_complete`, `tutorial_skipped`, `request_start`, `ingredient_placed`, `request_fizzle`, `request_brew_valid`, `request_complete`, `hint_opened`, `assist_offered`, `ingredient_gathered`, `echo_shard_collected`, `story_beat_shown`, `story_beat_skipped`, `shop_restored`, `ending_chosen`, `journal_opened`, `setting_changed`, `session_end`, `error_logged`. Each has version, trigger, parameters (categorical/enums/buckets), consent category, offline rule, dedupe key and purpose.

**KPIs (`KPI-01`–`KPI-15`, targets `ASM`):** tutorial completion ≥85%, first request completion ≥90%, main request completion ≥95%, first-brew 3-Drop within ±10 points of per-request target, fizzle rate ≤35% (tutorial ≤15%), hint usage 15–40%, assist offer <5% of requests, median session `15-25m`, 2–3 requests/session, story skip <25% (investigate beats >40%), D1 20–35% / D7 8–15% / D30 2–6% (no promise), accessibility adoption tracked, crash-free ≥99.5%, handled error rate <1%, Thank You Test ≥80% Yes. **Decision rule:** warning signals get a design fix — never pressure, notifications, grind, ads or purchases. **Experiments:** no A/B tests at launch; future tests only on presentation/tutorial/copy with guardrails (never manipulation), pre-registered metrics and rollback. Feature flags/kill switches: `analytics_enabled`, `request_enabled[LVL-*]`, `story_beat_enabled`, `reduce_particles`, `safe_mode`.

---

## 12. Technical Plan (owner: `technical-plan.md`)

**Baseline:** Unity **6.3 LTS (6000.3.x)** — prefer 6000.3.30f1 if current; pin patch and package lock at project start (`OQ-002`). URP **2D Renderer** (17.x), IL2CPP 64-bit Windows, .NET Standard 2.1, Windows 10 64-bit (19041+), SteamOS 3.x Deck target, Input System 1.11.x, TextMeshPro 3.x, Unity Localization 1.5.x, Addressables 2.x, Test Framework 1.4.x (versions verify lock; no Cinemachine dependency — custom `CameraRig`). Offline single-player; no runtime network required.

**Assemblies:** `PotionMerchant.Domain` (pure C#, no UnityEngine: `ResonanceEvaluator`, rules, value types), `.Application` (Crafting/Quest/Hint/Progression/Ending/Story/Journal/Flow services), `.Infrastructure` (Save, ContentRepository, Settings, Analytics, Platform, Logs), `.Presentation` (MonoBehaviours, UGUI, ScreenStack/PopupStack/FocusRouter, ResonanceRingView, ParallaxStage, SpriteAnimator, AudioDirector, CameraRig, dev-only DevCheatMenu), `.Content` (DTOs/schema), `.Editor`, `.Tests`. Scenes: Boot (persistent services/overlay canvas) → MainMenu → Hub (all shop overlays) → Excursion (per-site Addressables group). **18 systems (`SYS-001`–`SYS-018`):** Input, Content repository, Resonance evaluator, Crafting service, Hint service, Progression/quest, Excursion/gather, Story, Save, Settings, Audio director, UI manager, Analytics wrapper, Consent/privacy, Localization, Accessibility, Platform/lifecycle, Diagnostics/recovery — each with responsibilities, interface/events, failure/offline behaviour and test hooks.

**Save:** 3 slots (`slot1..3.json`) + `settings.json` + `meta.json`; `potion-save/1` fields (chapter, completed_requests with best_dewdrops/hint_tier_max/fizzle_count/attempts, ingredients_gathered, traces_gathered, echo_shards, keepsake_flags, unlocks, restorations, beats_seen/skipped, letters, ending_flag/endings_seen, tutorial, draft, finale_ready, CRC32); `potion-settings/1` (volumes, display, accessibility, tips, consent, install_id, journal tab). Atomic temp→backup→replace, CRC32, ≤512 KB slot / 64 KB settings, debounce 500 ms with immediate saves at key events; load primary → `.bak` → Unreadable (never auto-delete); newer schema refused; migration chain `ISaveMigration` (v0→v1 fixture); clock has no effect on progression. **Determinism:** no physics; pure C# evaluator; invariant formatting/ordinal IDs; 100-run hash across two device classes; cosmetic RNG isolated. **Budgets (`ASM`):** 60 FPS target/30 floor; draw calls ≤250 Min Win/≤300 Rec/≤200 Deck; working memory ≤1.5/2.0/1.5 GB; texture ≤300/320/280 MB; audio ≤80 MB; build ≤1.8–2.0 GB; cold start ≤6/5/8 s; hub load ≤2/1.5/2.5 s; site load ≤3/2/3 s; GC ≤1 KB/frame; 30-min soak drift ≤50 MB; Fizzle Adjust ≤0.2 s. **Build/CI:** SemVer + build number, content/package validators, EditMode, Addressables, Windows build, PlayMode smoke, artifact audit/debug-strip/size, Steam depot; org `unity-publishing-pipeline` configured for CI; rollback via Steam depot + feature flags. **DevCheatMenu:** F9 in editor/dev only (unlock/grant/jump/force/fault injection/trace/FPS overlay), stripped from release via `#if` + CI scan. **Status:** Unity project/build/measurements HOLD (`OQ-007`).

---

## 13. Accessibility and Localization (owner: `accessibility-localization.md`)

**`A11Y-01`–`A11Y-20`:** contrast 4.5:1 normal / 3:1 large & UI (measured tokens in §8); colourblind palette + unique shapes/labels for all 8 Essences, 3 Tempers, forbidden, Dewdrops, states; sound-off full completion; reduced motion toggle (removes shake, zoom, parallax/ambient drift, bounce, particles, typewriter, pulsing rings; replaces with static/text/same audio); photosensitivity ≤3 flashes/s, no full-screen white flash; text 100/125/150% with reflow/scroll; screen-reader labels + live regions; full keyboard-only and gamepad-only play with visible focus; ≥48 px hit areas; High Contrast mode (6 px outlines, cream-on-ink); independent haptics default Off; captions/text-first story; accessible tutorial with variants; hold-free Listen option; pause/quit/focus-loss safe; independent Master/Music/SFX sliders; no timed pressure UI; plain-language reading age 10+.

**Localization:** **English (`en`) only** launch (`ASM-011`, `DEC-010`); every user-facing string keyed (no baked text except approved `AST-UI-015-logo` wordmark); Fraunces + Nunito Sans (SIL OFL 1.1, verify at download), Latin + Latin Extended coverage, fallbacks; 40% expansion allowance, 140% pseudo-localization pass; ICU plural/number hooks; no RTL claim (N/A for launch, dedicated future pass if added); workflow key extraction → coverage check → pseudo-loc → (future translation) → in-context QA → store metadata; content 10+ review. Settings (`SCR-POPUP-02`) includes all accessibility/audio/display/controls/data controls; apply live + persist. **Runtime verification: HOLD (`OQ-005`).**

---

## 14. QA and Playtesting (owner: `test-notes.md`)

**141 specified test cases** across UI/navigation (20), core rules/crafting/excursion/hints (24), content/tutorial/data (12), save/continuity (10), narrative/endings (7), animation (6), audio/haptics (8), accessibility/localization (20), performance/platform (6), assets (5), release (5), ethics (5), analytics (5), economy invariants (4), playtests (4). Every requirement (`REQ-001`–`REQ-028`) has ≥1 linked test; coverage map and traceability agree. **Smoke list:** 14 P0/P1 checks per build. **Device matrix:** Min Windows (integrated GPU, 8 GB), Recommended Windows (16 GB, 21:9), Steam Deck 1280x800; controller + keyboard/mouse; Win10 22H2/Win11. **Automation:** EditMode domain/content/save/hint/analytics tests; PlayMode flows; Python validators; future replay bot. **Manual:** feel, visuals, audio, tutorial, colourblind/screen-reader, device, store assets. **Playtests:** Round 1 prototype 5 target players (Gate 4 thresholds: ≥4/5 understand, ≥4/5 explain validity, ≥4/5 want more, median enjoyment ≥4/5, median fairness ≥4/5, zero crashes/P0); Round 2 5–8 players incl. 2 accessibility/low-skill testers on 3–4 requests; consent/guardian consent, no personal data, iteration rule (fix + re-test with ≥3 testers); Thank You Test ≥80% Yes (`ASM`). **Status:** Gate 4 **HOLD — awaiting prototype test results (`OQ-006`)**; Gate 6 **HOLD — verification pending (`OQ-007`)**. Only host validators have run (`tools/validation_result.txt`).

---

## 15. Release, Legal and Production (owner: `release-legal.md`; policy register)

**Business:** premium one-off, Windows/Steam + Deck Verified target, English launch, no ads/IAP/live ops. **MVP scope:** all 16 requests, 25 ingredients, 5 sites + hub, 40 beats, both endings, 27 screens, all accessibility, 231 reviewed visual assets, 60 SFX bases/101 variants, 15 music cues, 3 save slots, opt-in analytics (or no-op sink). **Cut list:** extra Echo Requests, VO, extra languages/RTL, achievements/trading cards/leaderboards, cloud saves/accounts, photo mode/cosmetics shop, extra animated portraits, Cinemachine, other platforms, rate/notification prompts, extra festival cosmetics. **RACI:** product owner/designer/writer; Unity dev/tech lead; 2D artist/UI designer; contract audio; QA lead; legal/privacy reviewer; accessibility reviewer. **Milestones (`ASM`, 26 weeks from 2026-12-30):** M0 design baseline 2026-12-30; M0.5 prototype/Gate 4 2027-01-13; M2 vertical slice 2027-02-10; M3 content complete 2027-05-05; M4 beta + Round 2 2027-06-02; M5 RC + closed Steam Playtest 2027-06-23; M6 launch 2027-06-30; M7 90-day post-launch 2027-09-28. **Budget (`ASM`):** ≈410 person-days (130 design/writing, 130 dev, 90 art, 25 audio, 30 QA/a11y, 3–5 legal) + external cash ≈$1,500–$7,000 excluding salaries (Steam Direct fee, QA devices, audio, contingency; verify vendor quotes). **Build-start gate:** owner design sign-off + Gate 4 prototype PASS + P0/P1 gaps closed + Unity/CI baseline + analytics endpoint/no-op decision.

**Store/launch:** 6 real screenshots (`AST-SHOT-001`–`006`), 25 s real-capture trailer storyboard (`AST-VIDEO-001`), 3 generated store art masters without baked text (`AST-STORE-001`–`003`), truthful English short/long description + 6 feature bullets + What's New template; no guaranteed retention/revenue/addiction claims; no misleading captures. **Closed Steam Playtest (2–3 weeks, 30–50 players)** as soft-launch substitute; Proceed/Tune/Fix/Stop gates (`ASM`: tutorial ≥85%, first request ≥90%, request completion ≥90%, crash-free ≥99.5%, Thank You ≥80%, fairness ≥4/5, no P0/P1). **90-day plan:** weeks 1–2 stabilise/hotfix; 3–4 tune from evidence; 5–8 optional free Echo Tale 1; 9–12 optional second update + satisfaction review; each with rollback/feature flags, no seasonal FOMO. **Legal:** E10+/PEGI 7 target (questionnaires pending), GDPR/COPPA/CCPA privacy checklist, data inventory (random install_id, session_id, anonymous events, local saves/settings/logs, optional platform crash data), no ads/IAP disclosures, privacy policy outline, licence register (Unity packages, OFL fonts, generated/commissioned assets HOLD provenance, Python, org pipeline, skill), IP clearance **HOLD** (formal trademark/similarity search pending `OQ-001`), support/incident plan (`OQ-008`). **Policies `POL-001`–`POL-011`** recorded with official URLs, date 2026-12-30, conservative values, owner, next review 2027-03-30; **live re-check HOLD**. **Risk register:** 16 active risks (`RSK-001`–`RSK-016`) with early warnings and mitigations. **Sign-off:** all role sign-offs pending; nothing here is legal advice or release approval.

---

## 16. Ethics Audit (owner: `ethics-audit.md`)

**56 audit rows (`ETH-001`–`ETH-056`) cover all 21 questions `EQ-01`–`EQ-21`** across mechanics, screens, rewards, story/endings, tutorial, hub/Journal, saves/errors, analytics/consent, store copy, plus explicit N/A rows for ads, IAP, energy/timers, notifications, streaks. **All rows PASS at design; zero open FIX.** N/A confirmations: ads (none), IAP/purchases/subscriptions/DLC/currencies (none), daily rewards/streaks/notifications/events (none), rate prompt/parent gate/external links (none), multiplayer/chat/UGC/leaderboards (none).

**Thank You Test answer (design): yes** — no in-game spend, timer, streak, ad, notification, guilt copy or fake urgency; clean stopping points; fair insight; kind customer stories; both endings warm/replayable. **Runtime/release-candidate re-audit: HOLD**; confirmed only by Round 1/2 playtests (`TC-ETH-003`, `TC-PT-004`) and RC re-run.

---

## 17. Asset Engine (owner: `asset-engine.md`)

**Coverage result: PASS — zero missing prompts. 360 generated prompt rows + 157 source-only rows.**
- Visual assets (non-store): **228** (env 47, characters 43, ingredients 25, objects 20, VFX atlases 7, UI/branding 86).
- Generated animation sheets / VFX flipbooks: **13**.
- SFX variant files: **101** (60 bases).
- Music tracks/stems: **15**.
- Store/launch generated assets: **3**.
- Source-only: **157** (2 fonts, 4 haptics, 144 procedural ANMs, 7 real captures).
- Missing: **0**; prompt-check failures: **0**; no `TEMP-ASSET` prompt row.

Every image prompt repeats subject/purpose, style adjectives, 2.5D light/bevel/outline/gradient/shadow rules, exact palette hexes, composition, output dimensions/format, negatives and acceptance checks. Every animation-sheet prompt states frames/cell/grid/order/timing/loop flag. Every SFX prompt states type, moment/emotion, timbre, length, variants, pitch, loudness/mix group and avoid list. Every music prompt states BPM/key/length/loops/fades/loudness and avoid list. **Production status:** all generated outputs are candidates requiring human review, provenance and AI-disclosure records before release (`OQ-004`).

---

## 18. Register snapshots

| Register | Count | Highlights |
|---|---|---|
| `registers/requirements.md` | **28 REQ** (15 P0, 13 P1) | All Specified; tests linked; runtime HOLD |
| `registers/assumptions.md` | **24 ASM** | Standard preset, PC/Deck, premium no-ads/IAP, 10+, 16 units, 2.5D look, English, opt-in analytics, 26-week plan, budgets |
| `registers/decision-log.md` | **18 DEC** | Resonance rule; no fail/currency; 16 units; Orrin=Curator/2 endings; PC premium; 2.5D 2D look; free hints; opt-in analytics; English; finale; Unity/save; QA/a11y; reuse; prototype; honest HOLD; store approach |
| `registers/open-questions.md` | **8 OQ** | Trademark clearance, Unity patch, Deck delivery, AI disclosure, a11y testers, prototype results, legal/release sign-off, support/privacy URLs |
| `registers/risk-register.md` | **16 RSK** | Crafting clarity, engine consistency, tutorial, tone, final choice, performance, generated asset quality, scope, save, a11y, policy, repetition, audio, Deck, trademark, analytics |
| `registers/policy-register.md` | **11 POL** | Steam assets/Deck/AI/review, ESRB, PEGI, IARC, GDPR, COPPA, CCPA/CPRA, WCAG 2.2 AA; live re-check HOLD |
| `registers/id-registry.md` | 1,174 lines | Every REQ/ASM/DEC/OQ/RSK/POL/ETH/DM/TC/STB/CH/LVL/ING/AST/ANM/SFX/MUS/HAP/SCR/UNL/RES and other entity ID, owner and status |
| `registers/traceability.csv` | **304 rows** | 28 requirement anchors + 141 test rows + 16 content + 27 screens + 18 rewards + 56 ethics + 15 unlocks + 3 family anchors; header matches template |

**Process/safety notes:** Every number marked `ASM` is a starting value, not measured. No fabricated component, build, test pass, playtest, policy live-check or licence proof is claimed. GATE 4 and GATE 6 are honestly `HOLD`.

---

## 19. Traceability summary

- **Requirements → tests:** all 28 requirements have linked tests in `registers/requirements.md` and `test-notes.md`; all 141 tests link to existing requirements; all tests appear in `registers/traceability.csv`.
- **Requirement anchors → design/system/component:** each requirement row in `traceability.csv` names its owning design file, primary system(s) (`SYS-001`–`SYS-018`) and component (e.g., ResonanceEvaluator, CraftingService, SaveService, ScreenStack, AudioDirector, AccessibilitySettings, AnalyticsService, ProgressionService, ContentRepository, StoryService, BuildPipeline).
- **Entity families → tests:** 16 content units, 27 screens, 18 rewards, 15 unlocks, 56 ethics rows and 3 asset/animation/audio families have trace rows; every ID token referenced across docs resolves to the manifest/registers (validated).
- **Standard depth check:** core requirements + entity families are fully linked; full per-ID traceability for all 1,000+ individual asset/audio/procedural IDs is by family anchor in CSV and by exact list in `id-registry.md` + `asset-engine.md`; this meets the Standard preset (Full would require per-ID rows).
- **Re-run rule:** run `python tools/validate_package.py` after any ID/content/prompt change; it fails on missing anchors, unknown IDs, line-limit violations, prompt coverage gaps and placeholder text.

---

## 20. Final self-check

- [x] Output root defaulted to `.docs/gameplan/` and recorded in `PROGRESS.md`; no save-location question asked (folder did not exist with another game's package).
- [x] One-go mode respected: no `"continue"` waits; all Checkpoints 1–3 completed in one response.
- [x] Gate 1 profile complete, Experience Hypothesis falsifiable, classification axes separate, preset Standard recorded (`ASM-001`).
- [x] Gate 2 reuse audit complete: 22 rows, real workspace/org inspection, allowed decisions, NEW reuse-failure reasons.
- [x] Gate 3 all active modules delivered; 4 N/A modules justified and not created as empty files; every active-module checklist is complete at design with runtime HOLDs where applicable.
- [x] Gate 5 production plan, RACI, milestones, budget, risk register, 90-day plan and 304-row traceability complete at Standard depth.
- [x] Gate 4 prototype result: **HOLD — awaiting prototype test results** (`OQ-006`); scope/protocol defined; no result invented.
- [x] Gate 6 release readiness: **HOLD — verification pending** (`OQ-007`); no build/legal/policy/trademark pass claimed.
- [x] Every Deliverable Manifest item is `Written` or `N/A — reason`; no blank statuses.
- [x] `asset-engine.md` exists with 360 generated prompts + 157 source-only rows, coverage **PASS — zero missing prompts**, 0 prompt-check failures, no `TEMP-ASSET` prompt rows.
- [x] Ethics audit covers `EQ-01`–`EQ-21` in 56 rows, all PASS at design, zero open FIX, Thank You Test answered with runtime verification HOLD.
- [x] Registers current: 28 REQ, 24 ASM, 18 DEC, 8 OQ, 16 RSK, 11 POL, 56 ETH, 18 DM, 141 TC, 16 LVL, 25 ING, 231 AST, 157 ANM, 60 SFX bases/101 variants, 15 MUS, 4 HAP, 304 traceability rows.
- [x] Content data: 16 request JSON, 8 full samples, 25 ingredients; `validate_content.py` PASS; rule-engine self-tests pass.
- [x] Host package validator: see `tools/validation_result.txt` — expected `PASS - 0 errors` after final rebuild.
- [x] No guaranteed retention, revenue or addiction claims; no ads/IAP/live ops/daily loop; no PII collection by default; no fabricated evidence.
- [ ] Unity project/build, runtime tests, performance/soak, playtests, generated-asset production/review, legal/policy/age-rating review and trademark clearance — **HOLD** (next actions in `PROGRESS.md`).

**Package conclusion:** the Standard design and implementation-plan package for **Potion Merchant — The Apothecary of Impossible Things** is complete and internally validated at the design-data level. It is **not** a playable build or a release approval. The exact next actions are: (1) owner design sign-off, (2) build and test the 2-day greybox prototype and run the 5-player Gate 4 session (`OQ-006`), (3) resolve trademark/title clearance (`OQ-001`) and lock the Unity patch (`OQ-002`), then proceed through the M2–M6 milestones with the gates in `release-legal.md`.
