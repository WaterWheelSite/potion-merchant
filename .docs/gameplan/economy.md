# Progression and No-Currency Economy — Potion Merchant

Owner: `modules/progression-and-economy.md` · Version 1.0.0 · Decision: `DEC-003` (no currency; fixed story unlocks; non-consumable ingredients).
This file owns progression goals, resources, unlock schedule, collection, whole-game pacing, completion proof and integrity rules. It is intentionally a **progression-only** design: there is no money, coin, gem, energy, shop, gacha, booster or purchasable convenience in Potion Merchant.

## 1. Progression goals and player choices

**Long-term goals:** finish the 12 main requests (4 chapters), reach the Original Essence and choose an ending, complete the Journal (25 ingredients, 16 recipes, 8 Echo Shards, 40 story beats, 2 endings), and improve completed requests to 3-Dewdrop "Resonant" seals at the player's own pace.

**Short-term goals:** finish the current request, gather the next ingredient, see the customer's reaction, restore the next shop room, fill a Keepsake Cabinet slot, unlock an optional Echo Request.

**Meaningful player choices:**
- Which valid brew to make: 2 or 3 ingredients (4 in the finale), which Essence source, which slot order (Base decides ties), and whether to aim for 1, 2 or 3 Dewdrops.
- Whether to attempt the optional Echo Requests (Relax, Bonus, 2 Echo) and optional Echo Shards; none gates main progress.
- Which hints to open (Nudge, Point or Plan) and whether to re-brew for a better seal.
- The final ending: **The Open Spring** or **The Many Hands** — equal, unhurried, both replayable. No default, timer or recommendation.

**What is not a choice:** spending money, buying hints, paying to skip, choosing between "save the story" and a grind, or risking loss of ingredients. No such systems exist.

## 2. Resources and currencies

**Currencies: none.** There is no `CUR-*` entity, no wallet and no purchasable item. The only progression resources are non-consumable collections and mastery seals, listed below so their sources and caps are explicit.

| Resource ID | Name | Type | Purpose | Sources | Sinks / consumption | Starting state | Cap | Psych rationale |
|---|---|---|---|---|---|---|---|---|
| `RES-01` | Ingredient samples | Non-consumable collection | Enable brewing; each sample is a reusable living pinch kept by the Essence Press | Listening at a Memory Trace in `SITE-01`–`SITE-04`; 25 traces total | None — never consumed, sold, spent or lost | 0 of 25 | 25 ingredients | Ownership and collection (Heuristic); no scarcity or loss avoids anxiety and soft locks |
| `RES-02` | Dewdrop seals | Mastery rating (not currency) | Show brew quality per request: 1 Answered, 2 Clean, 3 Resonant; displayed in Journal and Request Summary | A valid Decant; best seal per request is stored | None — re-brewing can only raise the best seal; never spent | 0 per request | 3 per request × 16 = 48 | Competence and visible mastery (Limited); all stories unlock at 1, so seals are optional excellence |
| `RES-03` | Echo Shards | Optional collectible | Lore fragments; show a complete Journal; no power, currency or gating | 2 per excursion site (8 total), collected by interacting once | None | 0 of 8 | 8 | Curiosity and completion (Heuristic); optional discovery |
| `RES-04` | Keepsakes | Key story items | Four headline ingredients (`ING-001`, `ING-003`, `ING-009`, `ING-013`); light the hub Cabinet and are the finale ingredients | Gather each at its site/Chapter (1, 2, 3, 4 respectively) | Not consumed; `ING-*` samples remain reusable; finale uses the same four | 0 of 4 | 4 | Narrative ownership and visible long-term progress (Heuristic) |
| `RES-05` | Story beats / Echo pages | Collection log | Record the 40 beats and optional Echo completion for replay; adapt epilogue lines | Watching or skipping a beat; completing a request or Echo Request | None | 0 | 40 beats + 16 request pages | Reflection and completion (Heuristic); skipping still records the beat |

**Non-resources deliberately absent:** premium currency, soft currency, energy/lives, timers, keys, chests, loot boxes, boosts, consumables, trades, gifts, battle pass, subscriptions, ads and IAP. No source or sink exists to test because none is designed.

## 3. Whole-game balance and pacing

There are no costs, prices, earn rates or sinks. The balance table therefore tracks **time and unlock pacing** and proves that no unit can block, bankrupt or soft-lock the player. Per-request minutes are `ASM`; chapter excursions add 15–20 minutes each (60–80 minutes total) and are not included in per-request minutes.

| Order | Unit | Est. min (`ASM`) | Cumulative main min | Sessions @ 20 min | Unlocks on completion | Collection added | Cost | Notes |
|---|---|---|---|---|---|---|---|---|
| 0 | New Game / Hub | 2 | 2 | 0.1 | Hub; SITE-01; `LVL-01-01` | 0 ingredients; Keepsake Cabinet visible | 0 | Prologue `STB-001`; skippable |
| 1 | `LVL-01-01` | 6 | 8 | 0.4 | `LVL-01-02` | ING-001 Keepsake + ING-006 (plus any Ch.1 traces gathered) | 0 | Tutorial; 95% 3-drop target |
| 2 | `LVL-01-02` | 5 | 13 | 0.65 | `LVL-01-03` | Journal page; Brindle note | 0 | Easy |
| 3 | `LVL-01-03` | 7 | 20 | 1.0 | Ch.1 card; R1 Rain Garden; SITE-02; `LVL-02-01`; `LVL-EX-03`; 4 Ch.2 traces | Journal page; R1 overlay | 0 | First natural chapter sitting; Keepsake 1 lit |
| — | Chapter 1 excursion (SITE-01) | 15–20 | 35–40 | 1.75–2.0 | 8 Ch.1 traces available from New Game | Up to 8 ingredients | 0 | Included once; no required backtracking |
| — | `LVL-EX-03` (optional Echo) | 8 | (optional) | — | Echo page; no gate | Echo page; well restoration | 0 | May be done any time after Ch.1 |
| 4 | `LVL-02-01` | 8 | 43–48 | 2.15–2.4 | `LVL-02-02` | ING-003 Keepsake 2 (after SITE-02 gathering); Journal page | 0 | Relief after Ch.1 ramp |
| 5 | `LVL-02-02` | 8 | 51–56 | 2.55–2.8 | `LVL-02-03` | Journal page; Archive stair | 0 | First Bright request |
| 6 | `LVL-02-03` | 9 | 60–65 | 3.0–3.25 | Ch.2 card; R2 Moon Loft Library; SITE-03; `LVL-03-01`; 7 Ch.3 traces | Journal page; R2 overlay; second letter | 0 | Keepsake 2 lit; midpoint reveal |
| — | Chapter 2 excursion (SITE-02) | 15–20 | 75–85 | 3.75–4.25 | 4 Ch.2 traces | Up to 4 new ingredients | 0 | No fail |
| 7 | `LVL-03-01` | 9 | 84–94 | 4.2–4.7 | `LVL-03-02` | Journal page; Frostmere vignette | 0 | Relief after Ch.2 Hard |
| 8 | `LVL-03-02` | 10 | 94–104 | 4.7–5.2 | `LVL-03-03` | Journal page; Dragon's Rest hearth | 0 | First 3-Essence request |
| 9 | `LVL-03-03` | 10 | 104–114 | 5.2–5.7 | Ch.3 card; R3 Ember Hearth Lab; SITE-04; `LVL-04-01`; `LVL-EX-01`; 6 Ch.4 traces | Journal page; R3 overlay; Keepsake 3 (after SITE-03 gathering) | 0 | Peak of Chapter 3; Keepsake 3 lit |
| — | `LVL-EX-01` (optional Relax) | 6 | (optional) | — | Echo page; garden cloud | Echo page | 0 | Relax valley; gates nothing |
| 10 | `LVL-04-01` | 11 | 115–125 | 5.75–6.25 | `LVL-04-02`; `LVL-EX-02` | Journal page; isles bloom; Keepsake 4 (after SITE-04 gathering) | 0 | Echo of Laughter; alternate Gigglebell path |
| 11 | `LVL-04-02` | 11 | 126–136 | 6.3–6.8 | `LVL-04-03`; `LVL-EX-04`; SITE-05 | Journal page; Quiet Archive opens | 0 | Sets up finale |
| — | `LVL-EX-04` (optional Echo) | 9 | (optional) | — | Echo page; extra epilogue letter | Echo page | 0 | Hardest optional brew; gates nothing |
| — | `LVL-EX-02` (optional Bonus) | 7 | (optional) | — | Echo page; festival overlay; epilogue line | Echo page | 0 | Available after `LVL-04-01`; gates nothing |
| 12 | `LVL-04-03` | 12 | 138–148 | 6.9–7.4 | Ending A/B; R5 Between Window; post-game; Replay Final Choice | Final Journal page; ending flag | 0 | Always valid with the four Keepsakes; equal choice |
| — | Chapter 3 + Chapter 4 excursions (SITE-03, SITE-04) | 30–40 | 168–188 | 8.4–9.4 | 13 traces (7 + 6) | Up to 13 new ingredients | 0 | Structured main-path total ≈ 2.8–3.1 h + hub/reading |
| — | SITE-05 finale scene | 8–12 | 176–200 | 8.8–10.0 | Ending + epilogue | Closing pages | 0 | Included in the finale session |

**Pacing checks:**
- **No forced grind:** every main request unlocks the next; there is no repeat requirement, currency threshold or daily gate. Ingredients needed by a request are always available from its own or earlier chapters (validator-enforced).
- **No soft lock:** ingredients are non-consumable, hints are free and unlimited, every request accepts any valid brew and the canonical 3-Dewdrop solution is validated; a player cannot reach a state without a valid action.
- **No negative balance / dead end:** no currency exists; unlocks are booleans set by completing request IDs; the next main request is always unlocked after the previous main request.
- **Free-player completion:** every player is a "free player" — there is nothing to buy. The whole game, both endings, all Echo Requests, all 25 ingredients, all 16 recipes, all 48 possible seals and both endings are reachable with zero purchases (none exist).
- **Day 1 / Day 7 / Day 30 journey (no real-time gates):**
  - **Day 1 (first 20–45 minutes):** New Game → Chapter 1 (3 requests, first restoration, Bram asleep, first letter) → start Chapter 2; player sees 1 of 4 Keepsakes, 4–9 of 25 ingredients, 2–4 Journal pages, 1–2 of 8 Echo Shards.
  - **Day 7 (after 3–6 sessions):** Chapters 2–3 complete; 3 restorations; 3 Keepsakes; most of the archive; optional `LVL-EX-03` and `LVL-EX-01`; Morrow's first smile; 3rd letter.
  - **Day 30 (after finishing or replaying):** Chapter 4, both endings replayable, all 16 recipes, 25/25 ingredients, 8/8 Echo Shards, 40/40 beats, 48/48 seals if mastered. No streak, login reward, notification or daily timer is involved; returning after any absence loses nothing.
- **Session estimate:** structured main path is **≈3.5–4.5 hours** including excursions, hub reading and Journal browsing; optional Echoes add ≈30–40 minutes; `profile.md`'s 4–6-hour target is `ASM` and must be checked in playtest rather than promised.
- **Endowed progress and visible progress:** the Journal shows all 25 ingredient silhouettes and 16 recipe slots from the start (locked entries show a hint of shape, never a deceptive reward preview); the Keepsake Cabinet shows 4 empty slots; every chapter restores a visible room; the first request can be finished in ≈6 minutes.
- **Mid-point reward:** Chapter 2 completion (`LVL-02-03`) opens the Moon Loft Library and delivers the midpoint reveal; this is the 6th of 12 main requests (50%).

## 4. Unlock schedule

Unlocks are boolean flags set by completing a specific request; they are idempotent and saved immediately. "What the player sees before unlock" is always honest: a locked card or map node names the request that opens it; no countdown, price, mystery box or fake preview is used.

| Unlock ID | Feature / site / request / restoration | Unlock condition | Cost | What the player sees before unlock | Psych purpose |
|---|---|---|---|---|---|
| `UNL-001` | Hub `SITE-00`; `SITE-01` Lantern Quay & Whispering Verge; `LVL-01-01`; 8 Ch.1 traces | New Game | 0 | Menu "New Game"; prologue | Invitation, ownership |
| `UNL-002` | `LVL-01-02` | Complete `LVL-01-01` | 0 | Request Board card "Next: The Thank-You That Won't Leave" | Progress clarity |
| `UNL-003` | `LVL-01-03` | Complete `LVL-01-02` | 0 | Request Board card "Next: A Lullaby for the Gargoyle" | Progress clarity |
| `UNL-004` | Chapter 1 card; R1 Rain Garden overlay; `SITE-02` + 4 Ch.2 traces; `LVL-02-01`; `LVL-EX-03` | Complete `LVL-01-03` | 0 | Locked map node "Silverdream Observatory — after A Lullaby for the Gargoyle"; garden silhouette | Ownership, milestone |
| `UNL-005` | `LVL-02-02` | Complete `LVL-02-01` | 0 | Next card | Progress |
| `UNL-006` | `LVL-02-03` | Complete `LVL-02-02` | 0 | Next card | Progress |
| `UNL-007` | Chapter 2 card; R2 Moon Loft Library; `SITE-03` + 7 Ch.3 traces; `LVL-03-01` | Complete `LVL-02-03` | 0 | Locked map node "Dragon's Rest & Frostmere"; loft silhouette | Milestone, midpoint reward |
| `UNL-008` | `LVL-03-02` | Complete `LVL-03-01` | 0 | Next card | Progress |
| `UNL-009` | `LVL-03-03` | Complete `LVL-03-02` | 0 | Next card | Progress |
| `UNL-010` | Chapter 3 card; R3 Ember Hearth Laboratory; `SITE-04` + 6 Ch.4 traces; `LVL-04-01`; `LVL-EX-01` | Complete `LVL-03-03` | 0 | Locked map node "Gaiety Theatre & Floating Isles"; hearth silhouette | Owned shop, relief |
| `UNL-011` | `LVL-04-02`; `LVL-EX-02` | Complete `LVL-04-01` | 0 | Next card; Echo card "Festival of Small Things" (optional badge) | Progress, play |
| `UNL-012` | `LVL-04-03` Finale; `LVL-EX-04`; `SITE-05` Quiet Archive | Complete `LVL-04-02` | 0 | Sealed Archive door "Opens after The Bow That Never Came" | Climax anticipation |
| `UNL-013` | `LVL-04-03` four-Keepsake tray | Unlocked with `LVL-04-03` | 0 | Four empty pedestals with Keepsake icons in Request Card | Ceremony |
| `UNL-014` | Ending A / Ending B; epilogue; R5 Between Window; post-game replay | Complete `LVL-04-03` and confirm one ending choice | 0 | Final choice screen explains both options equally; no default | Autonomy, closure |
| `UNL-015` | Keepsake Cabinet final glow (4 of 4 Keepsakes) | Gather `ING-001`, `ING-003`, `ING-009`, `ING-013` (each at its site) | 0 | Empty glass pedestals labelled "Keepsake 1–4" | Long-term visible progress |

**Day 1 / Day 7 / Day 30 view:** Day 1 unlocks through `UNL-004`–`UNL-005`; Day 7 reaches `UNL-007`–`UNL-010`; Day 30 reaches `UNL-012`–`UNL-015` and post-game. These are session-count expectations, not timed gates; the game never withholds content for real-world time.

## 5. Collection and restoration tree (no upgrades)

There are no stat upgrades, tiers, boosts, power-ups or paid conveniences. The collection/restoration tree is the progression:

| Node | Type | Prerequisite | Effect | Visible world change | Time to earn (free, `ASM`) | Trade-off / choice |
|---|---|---|---|---|---|---|
| `R1` Rain Garden | Shop restoration | Complete `LVL-01-03` | Cosmetic + hub garden overlay; no mechanical power | New herb beds, rain barrel, resident cloud in shop far/near layers | ≈20 min main path | None — automatic milestone; no cost |
| `R2` Moon Loft Library | Shop restoration | Complete `LVL-02-03` | Cosmetic + Journal/library ambience; no mechanical power | Tall shelves, brass telescope, moonbeam, floating recipe cards | ≈60–65 min | None |
| `R3` Ember Hearth Laboratory | Shop restoration | Complete `LVL-03-03` | Cosmetic + second glassware bench ambience; no mechanical power | Warm hearth, extra alembics, herb strings, amber lab light | ≈104–114 min | None |
| `R4` Long Table & Map Room | Shop restoration | Complete `LVL-04-02` (Chapter 4 card) | Cosmetic + visitor vignettes; no mechanical power | Long table, chairs, map table, visitor plates and notes | ≈126–136 min | None |
| `R5` Between Window | Ending overlay | Complete `LVL-04-03` and confirm an ending | Post-game hub variant; epilogue lines adapt to Echoes; other ending replayable | Tall arched window showing both worlds; cabinet shows shared cups or open spring | ≈138–148 min | Ending A/B changes the window/cups epilogue art only; no mechanical lockout |
| `J-ING` Ingredient Archive | Journal collection | Gather each trace | Lore + shelf availability | Journal page + shelf bottle | 0–188 min depending on site | No spending; optional Echo Shards are separate |
| `J-REC` Recipe Book | Journal collection | Complete each request | Recipe page + re-brew/mastery option | Journal page and seal stamp | 0–148 min | Re-brew to improve seal; never lowers best seal |
| `J-STB` Story Replay | Journal collection | See/skip each beat | Replay any of 40 beats | Journal Story tab | Across play | No consequence on replay |
| `J-ECHO` Echoes | Journal collection | Complete Echo Requests / collect Echo Shards | Extra epilogue lines and lore | Echo tab; small world details | Optional, 30–40 min | Pure optional content; never gates story |

**Trade-off statement:** the only real trade-offs are inside each brew (Temper/Base tie, clean vs extra Essence, minimal vs extra ingredient) and at the final choice (two equal endings). No upgrade tree sells power or creates fake choice.

## 6. Anti-exploit and integrity

| Concern | Rule / handling |
|---|---|
| Device clock forward/backward | No timers, streaks, daily rewards, energy or offline earnings exist; the clock has no effect on progression. |
| Double-reward prevention | Every gather, request completion, Dewdrop best-seal update, Echo Shard, beat and ending flag is keyed by stable ID and idempotent; a repeated completion only updates `best_dewdrops = max(old, new)`. |
| Re-brew exploit | Re-brewing a completed request starts a fresh brew; the best seal is the maximum ever earned by a valid evaluator result. A previously earned seal cannot be lost. |
| Save tamper | There is no currency, purchase, leaderboard or competitive value to exploit. A tampered save can only change the player's own single-player state; content IDs are still validated on load and invalid IDs are ignored with a neutral log (no PII). |
| Negative balance / overflow | No balance exists; sets are bounded (25 ingredients, 8 Echo Shards, 48 seals, 40 beats, 16 pages, 2 endings) and clamped. |
| Interrupted claim / app killed | Outcome is written atomically with the save checkpoint before the Summary opens; on relaunch the completed flag and best seal are either both present or both absent; the request can be re-brewed safely if the write failed. |
| Offline state | Fully offline; no cloud save, no account, no server claim. Store-level cloud backup, if the platform provides it, copies the same atomic files and is not required. |
| Dominant strategy / inflation / grind | No economy to inflate. The canonical solution is never the only valid answer; hints are free; no player is rewarded for repetition or spending. |
| Randomness | No random rewards. Rule outcomes are deterministic; only cosmetic SFX/particle variation uses a seeded cosmetic RNG. |
| Analytics / telemetry | Opt-in only, off by default, no PII; never grants or gates progression; rejecting leaves the game identical. |

**Economy simulator:** **N/A — no currency, timed rewards, ads, IAP or stochastic economy exists.** Standard-preset simulator run counts apply only when an economy or ads exist; there are no spend/earn variables to simulate. Progression is instead validated deterministically: `validate_content.py` proves every request has a reachable 3-Dewdrop canonical solution using available ingredients and no unlock reference is dangling; `validate_package.py` checks every `UNL-*` appears in progression/test tables.

## 7. Psych rationale summary

| Progression element | Need served | Principle | Evidence strength | How it avoids pressure |
|---|---|---|---|---|
| Journal ingredients/recipes/beats | Completion, ownership | Collection and visible progress | Heuristic | Empty slots show only honest silhouettes; no paid fill; no limited-time items |
| Dewdrop 1–3 seals | Competence | Mastery, visible progress | Limited | All stories advance at 1; seals are optional, never framed as failure; no near-miss prompts |
| Chapter shop restorations | Relatedness, ownership | Endowed progress, milestone reward | Heuristic | Automatic, free, cosmetic; every chapter visibly changes home |
| Keepsake Cabinet | Ownership, curiosity | Goal gradient, long-term progress | Limited | Slots visible from start; four Keepsakes from story, no RNG |
| Optional Echo Requests | Autonomy | Self-determination (choice) | Research | Clearly marked optional, gate nothing, no FOMO timers |
| Final equal choice | Autonomy, relatedness | Self-determination, closure | Research / Limited | No default/timer/recommendation; both endings warm; replayable |

## 8. Acceptance criteria

- [x] Every resource (`RES-01`–`RES-05`) has a source, cap and test linkage; **currencies are explicitly N/A — no currency exists**, so no currency source/sink test is applicable (`TC-ECO-001` covers the no-currency invariant).
- [x] Whole-game pacing table covers all 16 units, chapter excursions, sessions, unlock timing and collection.
- [x] Free-player completion is proven by construction: nothing can be bought; all 16 requests, 25 ingredients, 8 Echo Shards, 48 seals and both endings are reachable with zero purchases (`TC-ECO-002`).
- [x] Negative balances, double claims, clock cheating and interrupted claims are handled or N/A with reason (§6).
- [x] Unlock schedule shows Day 1, Day 7 and Day 30 and how the next unlock is shown.
- [x] Simulator is N/A — no currency/time economy; deterministic unlock validation is the substitute and passes (`validate_content.py`).
- [x] Every progression mechanic has a Psych Rationale and evidence strength.
- [x] No progression rule violates `references/ethics.md` hard rules 1–5 (no paid randomness, no gambling, no fake urgency, no pay-to-win, no paywall).

**Compliance note:** Potion Merchant has no purchases, ads, currency, consumables, energy or timed rewards. Completion cannot be bought or blocked; the 3-Dewdrop seal is a skill expression with no story gating, and the final choice is equal and replayable.
