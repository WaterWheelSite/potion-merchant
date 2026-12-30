# Mechanics and Interaction — Potion Merchant

Owner: `modules/mechanics-and-interaction.md` · Version 1.0.0 · Depends on `profile.md`, `references/game-feel-and-reward.md`, `references/ethics.md`.
Every numeric target is `ASM` until measured in a build or playtest. This file owns all crafting, control, state, tutorial, hint and recovery rules; content units live in `levels.md`.

## 1. Core loop and play layers

**Core loop statement:** Read the Impossible Request → choose 2–3 ingredients into Base / Heart / (Finish) slots (4 Keepsakes in the finale) → watch the Resonance Ring preview Essences and Temper → Decant → watch the 2.5D reaction vignette → record the recipe and watch the customer/shop change → choose the next request, explore, restore, or stop.

```text
  [Read Request] → [Choose ingredients] → [Preview Essences + Temper] → [Decant]
        ↑                                                               │
        │                                                               ▼
  [Hub / next request] ← [Journal + world reaction] ← [Valid brew: 1–3 Dewdrops] 
                                                                        │
                                              invalid → [Soft Fizzle] → [Adjust]
```

| Layer | Time scale | Goal | Core action | Feedback / reward | Needs served | Psych rationale and evidence strength |
|---|---|---|---|---|---|---|
| Micro | 0.1–3 s | Tactile confirmation | Pick, place, swap or remove an ingredient; hover a card | Bottle lifts, slot snaps, Resonance Ring updates within 100 ms, soft pitched tick | Competence, calm | Immediate causal feedback (feedback principle, Heuristic); clear mapping reduces extraneous load (Limited) |
| Request | 4–12 min | Solve one Impossible Request | Read → select → preview → Decant → reaction | Valid brew: 1–3 Dewdrops, 2.5D outcome vignette, Journal page, skippable story beat | Curiosity, relatedness, competence | Insight-driven closure (Zeigarnik/closure, Limited); minimal clean pair gives a mastery "aha" (Heuristic) |
| Session | 15–25 min | Enjoy 2–3 requests and end cleanly | Request loop + hub/journal browsing; optional excursion | Shop restoration or chapter card at milestones; Request Summary after every brew | Autonomy, calm, completion | Peak-end and natural stopping points (Heuristic); no timers or loss (ethics rules 8, 10) |
| Daily | 1 day | N/A — no daily loop, streak, timer, event or notification exists (`ASM-003`) | — | — | — | Retention is not targeted; the story is a complete single-player experience (DEC-003) |
| Long-term | 4–6 h | Complete the story, Journal and optional mastery | 16 requests, 25 ingredients, 3-Dewdrop seals, both endings | Chapter restorations, final choice, epilogue, Journal completion | Completion, curiosity, ownership | Collection and visible restoration support ownership (Heuristic); no grind or currency (ethics rules 4–5) |

**Second-by-second loop (selecting a brew):** move focus or pointer to a bottle (50–150 ms) → pick (feedback ≤100 ms: ANM-CRAFT-001, SFX-CRAFT-001) → move over a slot (hover highlight) → drop (ANM-CRAFT-002, SFX-CRAFT-002) → Resonance Ring recomputes in the same frame and pulses the changed Essence/Temper pip (ANM-CRAFT-003, SFX-CRAFT-011) → next choice or Decant.

**Minute-by-minute loop:** 0:00–1:30 read request and card art; 1:30–4:00 choose, preview, adjust, Decant (possibly 1–2 soft fizzles); 4:00–6:00 reaction vignette + story beat + Request Summary; 6:00–8:00 optional Journal/hub or next request.

**Session loop:** Main Menu → Continue → Shop Hub → choose an unlocked request (or optional excursion) → solve 2–3 requests → at a chapter end, watch the shop restoration and chapter card → return to Hub or quit from a clean save. Natural stopping points: Request Summary, Extraction confirmation, Chapter Card, Journal, Pause → Quit to Hub.

**Natural stopping point:** `SCR-RESULT-01` (Request Summary) after every Decant and `SCR-HUB-01` after any return. Nothing is lost by stopping; state is saved after selection changes, Decant results, gatherings, beat flags and settings.

## 2. Controls

All input is routed through an **input-intent layer** (`IInputSource` → `IntentRouter`): gameplay never reads raw device keys. Keyboard/mouse and gamepad are full parity; there is no touch or motion input on launch platforms.

| Control ID | Action | Touch input | Mouse / keyboard / controller equivalent | Tolerance | Feedback (animation, sound, haptic) | Edge case |
|---|---|---|---|---|---|---|
| `CTRL-01` | Navigate menus / focus | N/A — PC/Deck only | Tab / Shift+Tab, arrow keys, D-pad / left stick, mouse hover; Enter/A confirms; Esc/B back | Focus moves one control per press; 48 px-equivalent focus ring | `ANM-UI-004` focus ring, `SFX-UI-002` tick | Focus never leaves the top modal; wraps within a popup; restored on close |
| `CTRL-02` | Walk Milo left/right in an excursion or hub | N/A | A/D or ←/→; left stick; no jump, no vertical walk | Walk speed 4.2 u/s (`ASM`); stop deceleration 0.12 s | `ANM-EXP-001` walk, `SFX-EXP-001` footsteps (4 variants) | Invisible bounds at scene edges; speed is constant; input ignored while a vignette or popup is open |
| `CTRL-03` | Listen to a Memory Trace | N/A | Hold E or Space near a trace; hold left mouse on the trace; hold gamepad A for 1.2 s | Start radius 1.4 u; hold 1.2 s; release pauses and keeps progress for 4 s, then decays at 50%/s | `ANM-EXP-002` lens focus, `SFX-EXP-002` resonance rise; `HAP-003` soft pulse at completion | Leaving radius cancels; no penalty; cannot double-collect a gathered trace |
| `CTRL-04` | Open Satchel / ingredient shelf | N/A | Tab or I; gamepad Y / North | Instant; 300 ms open debounce | `ANM-UI-010` panel slide, `SFX-UI-005` panel open | During Decant and vignettes the button is ignored; closes top popup first |
| `CTRL-05` | Pick and place an ingredient | N/A | Left-click bottle then click a slot, or drag bottle to slot; keyboard/gamepad: focus bottle, Confirm to pick, focus slot, Confirm to place | Hit area 96x96 px-equivalent; drop snap radius 72 px to slot center | `ANM-CRAFT-001` pick, `ANM-CRAFT-002` slot snap; `SFX-CRAFT-001`, `SFX-CRAFT-002`; `HAP-001` light tick | Dropping outside a valid slot returns the bottle to its shelf position; a bottle already in a slot is moved, not duplicated |
| `CTRL-06` | Select / activate a slot | N/A | Click slot; Q/E cycle slots; gamepad LB/RB | One slot per press | `ANM-CRAFT-009` slot focus, `SFX-CRAFT-007` soft click | Crown slot is hidden and locked until LVL-04-03; Finish slot is optional on 2-essence requests |
| `CTRL-07` | Remove or swap an ingredient | N/A | Right-click bottle/slot, Backspace/Delete, gamepad B; drag slot to another slot to swap | Swap/snap within 72 px of target slot | `ANM-CRAFT-008` remove, `ANM-CRAFT-009` swap; `SFX-CRAFT-006`, `SFX-CRAFT-007` | Base cannot be empty if any slot is filled: removing Base promotes Heart into Base (if Heart is filled); removing the only bottle leaves all slots empty |
| `CTRL-08` | Decant | N/A | Click Decant, Enter, or gamepad X | Enabled only with ≥1 ingredient; 600 ms input lock | `ANM-CRAFT-004` pour, `SFX-CRAFT-004`; valid `ANM-CRAFT-005`; invalid `ANM-CRAFT-006` | Rapid double-press is ignored; input is locked during the 1.6 s brew resolve; no partial state |
| `CTRL-09` | Open hints | N/A | H, `?` button, or gamepad Menu/Select (hold-free) | 300 ms debounce | `ANM-UI-010` / `ANM-CRAFT-010` hint panel, `SFX-CRAFT-012` | Opening the hint panel never changes the selection; closing restores focus to the Hint button |
| `CTRL-10` | Pause / back | N/A | Esc, gamepad Start; back from a modal closes the top modal | 300 ms debounce on back | `ANM-UI-011` pause overlay, `SFX-UI-006` popup open | In gameplay, Esc opens Pause; never discards progress; focus loss auto-pauses |
| `CTRL-11` | Advance dialogue / story beat | N/A | Space, Enter, left-click, gamepad A | 200 ms advance debounce | `ANM-UI-012` text reveal, `SFX-UI-007` soft page | Text is instantly complete on second press; cannot advance past a hidden choice |
| `CTRL-12` | Skip story beat | N/A | Visible Skip button; S key; gamepad X | 300 ms debounce | `ANM-UI-013` fade-out, `SFX-UI-008` soft whoosh | Skipping never skips a required choice; beat is recorded as skipped and replayable from Journal |
| `CTRL-13` | Open Journal | N/A | J or gamepad View/Select | 300 ms debounce | `ANM-UI-010`, `SFX-UI-009` book open | Journal pauses any excursion beat; cannot open during Decant/vignette |
| `CTRL-14` | Open map / travel | N/A | M or gamepad D-pad Up; click a map node | 300 ms debounce | `ANM-MAP-001` map unfold, `SFX-UI-010` map | Locked nodes explain their unlock condition; no fast travel during a vignette |
| `CTRL-15` | Adjust sliders and toggles (Settings) | N/A | Click/drag; keyboard arrows; gamepad D-pad left/right; Confirm toggles | Slider step 5%; toggle one press | `ANM-UI-005` toggle, `SFX-UI-011` toggle | No purchase, ad, notification or language selector exists at launch; values save on change |

## 3. Rules

### 3.1 Request anatomy
A request (`LVL-*`) has:
- **Required Essences** — 2, 3 or 4 of `Rain, Dream, Root, Warmth, Mirth, Spark, Voice, Hush`.
- **Forbidden Essences** — 0–2 Essences that make the brew invalid if present.
- **Required Temper** — `Cool`, `Warm`, `Bright`, or `Any` for the finale only.
- **Allowed slots** — 2–3 for all normal requests, exactly 3 for 3-essence requests, exactly 4 for the finale (`Base, Heart, Finish, Crown`). A request never allows more than 3 ingredients except the finale.
- **Canonical solution** and optional alternates — validated in `data/requests/LVL-*.json`; every request has at least one 3-Dewdrop solution.

Each ingredient has exactly one **Essence**, one **Temper** and a **Potency** (1–3, flavor only; not used in scoring). A single brew cannot contain the same ingredient twice. Across requests, ingredients are **non-consumable**: the Essence Press keeps a living sample, so a player can never run out, soft-lock or be forced to regrind.

### 3.2 Resonance Crafting evaluator (authoritative formula)

```text
selected = ordered list of ingredient IDs in slots [Base, Heart, Finish, Crown]

E_valid   = (slots.min <= len(selected) <= slots.max) AND no duplicates
E_exact   = request.exact_keepsakes is empty OR set(selected) == set(request.exact_keepsakes)
E_cover   = required_essences ⊆ {ingredient.Essence for ingredient in selected}
E_forbid  = forbidden_essences ∩ {ingredient.Essence for ingredient in selected} == ∅
T_counts  = count of Cool / Warm / Bright among selected ingredients
T_potion  = unique Temper with max(T_counts); on a tie: Temper of selected[0] (Base slot)
E_temper  = (required_temper == "Any") OR (T_potion == required_temper)
valid     = E_valid AND E_exact AND E_cover AND E_forbid AND E_temper
```

**Dewdrop rating (only when valid):**
- **Finale (`type == finale`)**: 3 Dewdrops, always.
- Otherwise `clean = (every selected Essence ∈ required_essences)`; `minimal = (len(selected) == len(required_essences))`.
  - **1 Dewdrop — Answered:** valid.
  - **2 Dewdrops — Clean:** valid and clean (no extra Essence).
  - **3 Dewdrops — Resonant:** valid, clean and minimal (fewest ingredients).
- There is no 0-Dewdrop "fail"; an invalid Decant is a **Soft Fizzle**, leaves the selection intact and can be adjusted for free.

**Worked boundary examples for `LVL-01-01` (required Rain + Root, Cool, no forbidden):**

| Brew (slot order) | Temper calculation | Result | Why |
|---|---|---|---|
| First Rain (Rain, Cool) + Hearthseed (Root, Cool) | Cool 2, others 0 → Cool | Valid, 3 Dewdrops | Covers Rain + Root, clean, 2 ingredients = 2 required |
| First Rain + Threshold Stone (Root, Warm) | Cool 1, Warm 1 → tie → Base is Cool | Valid, 3 Dewdrops | Base slot breaks the tie; covers both, clean, minimal |
| Threshold Stone (Base) + First Rain | tie → Base is Warm | Invalid → Soft Fizzle | Wrong Temper; shows why Base order matters |
| First Rain + Hearthseed + Hushfern (Hush, Cool) | Cool 3 → Cool | Valid, 1 Dewdrop | Valid and Temper matches, but extra Hush makes it non-clean |
| First Rain + Hushfern | Cool 2 → Cool | Invalid → Soft Fizzle | Missing required Root |
| First Rain + Hearthseed + Ticklish Breeze (Mirth, Cool) | Cool 3 → Cool | Valid, 1 Dewdrop | Extra Mirth is allowed here because nothing is forbidden; non-clean |
| First Rain + Hearthseed + Kindling Word + Hushfern | 4 selected | Invalid → Soft Fizzle | Exceeds the 2–3 slot limit |

**Forbidden-essence example (`LVL-01-03`, Hush + Mirth, Cool, forbidden Spark):** Hushfern + Ticklish Breeze = valid 3 Dewdrops; adding Kindling Word (Spark, Cool) covers Hush and Mirth and still fails because Spark is forbidden — the fizzle message says "Spark is forbidden here."

**Finale (`LVL-04-03`):** slots = 4; required = Rain, Dream, Warmth, Mirth; Temper = Any; `exact_keepsakes` = `{ING-001, ING-003, ING-009, ING-013}`. Any order of those four Keepsakes is valid and awards 3 Dewdrops. No other ingredient can be placed in the Crown/finale slots. The final choice is a separate, explicit decision after the brew.

### 3.3 Win, fail and partial success
- **Request win:** a valid Decant. The request completes at 1, 2 or 3 Dewdrops and unlocks its story outcome and next unlock; nothing is gated behind 3 Dewdrops.
- **Request fail:** none. Invalid Decant = Soft Fizzle with unlimited free retry.
- **Partial success:** every valid 1- or 2-Dewdrop brew is a complete story success with a lower mastery seal; the player may re-brew later from the Journal to improve the seal without losing story progress.
- **Game win:** complete LVL-04-03 and choose one of the two endings; both are complete endings. The other is replayable from the Journal without losing anything.
- **Simultaneous win/lose:** N/A — no lose condition exists. Decant resolves atomically from the pre-Decant snapshot; no partial outcome can occur.

### 3.4 State model and transition table

| State ID | State | Entry condition | Exit condition / event | Notes |
|---|---|---|---|---|
| `SYS-01` | `BOOT` | App start | Assets validated → `SYS-02`; validation error → `SYS-18` | Shows splash; max 5 s before error dialog (`ASM`) |
| `SYS-02` | `MAIN_MENU` | Boot complete | Continue/New Game → `SYS-03`; Settings → `SYS-17` | 3 primary actions: Continue/New Game, Settings, Credits |
| `SYS-03` | `HUB` | Continue/new/return | Request Board → `SYS-04`; Travel → `SYS-10`; Journal → `SYS-13`; Pause/Quit → menu | Hub save on entry |
| `SYS-04` | `REQUEST_BOARD` | Open board from hub | Select unlocked request → `SYS-05`; back → `SYS-03` | Locked cards show unlock request title |
| `SYS-05` | `CRAFT_SELECTING` | Enter request or return from fizzle | Decant with ≥1 bottle → `SYS-06`; back → `SYS-04` (selection auto-saved) | Dragging, placing, removing, swapping, hints allowed |
| `SYS-06` | `CRAFT_BREWING` | Valid or invalid Decant input | 1.6 s timer → valid `SYS-07`, invalid `SYS-08` | Input locked; deterministic result already computed; app background completes state without animation |
| `SYS-07` | `CRAFT_OUTCOME` | Valid result | Vignette + beat acknowledged/skipped → `SYS-09` | Plays 2.5D outcome vignette; grants Dewdrops; writes save |
| `SYS-08` | `CRAFT_FIZZLE` | Invalid result | Adjust/Confirm → `SYS-05`; Hint → hint panel over `SYS-08` | Selection preserved; message names missing/forbidden/Temper/count issue; no resources spent |
| `SYS-09` | `REQUEST_SUMMARY` | Outcome acknowledged | Continue → `SYS-03`/`SYS-04`; Replay brew → `SYS-05` in mastery mode; next chapter → `SYS-10`/`SYS-14` | Natural stopping point; Journal updated |
| `SYS-10` | `EXCURSION_EXPLORE` | Travel to unlocked site | Hold Listen at trace → `SYS-11`; return → `SYS-03`; map → `SYS-10` new site | No fall, no timer, no enemies |
| `SYS-11` | `EXCURSION_LISTEN` | Hold on trace | Hold 1.2 s → `SYS-12`; release/leave radius → `SYS-10` | Progress ring + lens focus; partial hold retained 4 s |
| `SYS-12` | `EXCURSION_VIGNETTE` | Trace completes | Advance/skip → `SYS-10`; ingredient added; Echo Shard optional | Ingredient added idempotently; cannot duplicate |
| `SYS-13` | `JOURNAL` | Open Journal | Close → previous screen; Replay beat → beat overlay; Re-brew → `SYS-05` | Tabs: Requests, Ingredients, Story, Echoes; all save-safe |
| `SYS-14` | `FINALE_CHOICE` | Finale brew acknowledged | Choose A/B + Confirm → `SYS-15`; back → `SYS-03` only before confirming | No default, timer or recommended option; confirmation dialog |
| `SYS-15` | `ENDING` | Confirmed choice | Watch/skip → epilogue → `SYS-09`/menu | Ending flag saved; other ending replayable from Journal |
| `SYS-16` | `PAUSE` | Esc/Start or focus loss | Resume → previous state; Settings → `SYS-17`; Quit to Hub → `SYS-03` | Time-independent; no timers exist; audio ducked |
| `SYS-17` | `SETTINGS` | Menu/Pause | Close → previous state | Saves immediately on each change |
| `SYS-18` | `ERROR_RECOVERY` | Save/content/asset failure | Retry → revalidate; Use backup → load `.bak`; Quit safe | Plain-language message, no raw path/code; never deletes saves automatically |

### 3.5 Edge cases and failure handling
- **Zero ingredients:** Decant is disabled with helper text "Place at least two ingredients" (or two required); no state change.
- **Slot overflow:** fourth ingredient in a normal request is rejected with a gentle shake and message "Three slots is the most this alembic holds"; the bottle returns to the shelf.
- **Duplicate ingredient:** the shelf marks a placed bottle as "in the brew"; clicking it selects/moves its slot instead of adding a copy. No duplicates can exist.
- **Rapid taps / double Decant:** 600 ms input lock and state guard; only the first accepted Decant transitions to `SYS-06`.
- **Decant then alt-tab / background:** result is already computed; on resume, state resolves directly to `SYS-07` or `SYS-08` with the outcome summary, never stuck in `SYS-06`.
- **Removing Base when Heart is filled:** Heart shifts to Base, Finish shifts to Heart; Resonance Ring recomputes and pulses. Removing the only bottle leaves all slots empty.
- **Tie changes on reorder:** swapping Base changes a tie's winner; the Ring shows the new Temper immediately and the swap is allowed.
- **Hint while modal:** only the top modal receives input; the hint panel closes back to `SYS-05` or `SYS-08` and restores focus.
- **Gamepad disconnect:** auto-pause within 0.2 s; reconnect resumes in Pause.
- **Content/asset validation failure:** `SYS-18` shows a friendly retry or backup option; no request starts with missing ingredient references or unreachable canonical solutions.
- **Save write failure:** keep the previous good save; show a non-blocking toast "Couldn't save yet — your last save is safe" and retry on the next state change; never wipe progress.
- **No network:** fully playable offline; there is no network requirement. Analytics (if opted in) queues locally and never affects play.
- **Restart / quit rules:** "Reset Selection" clears slots without confirmation; "Quit to Hub" saves the selection draft and requires no confirmation; "New Game" over an existing slot requires a confirmation dialog and never deletes other slots; the ending choice requires a confirmation dialog because it sets the ending flag (replayable).

## 4. Objects, power-ups and obstacles

There are no power-ups, consumables, enemies, timers or physics hazards. All objects are deterministic state machines; physics is `N/A — not a physics game; slot/state rules above`.

| Object ID | Name | Category | First level | Behaviour and states | Counter-play | Earning / use / limit | Psych rationale | Animation / sound IDs |
|---|---|---|---|---|---|---|---|---|
| `OBJ-001` | Impossible Request Card | UI/world prop | LVL-01-01 | States: locked, available, active, completed (1–3 Dewdrops), re-brewable | Read required/forbidden Essences and Temper before choosing | Earned by completing unlock_after; persists in Journal | Clarity reduces load (Limited); visible goal supports competence | `ANM-CRAFT-013`; `SFX-UI-005` |
| `OBJ-002` | Ingredient Bottle | Crafting object | LVL-01-01 | States: sealed (not gathered), shelf, picked, in-slot, highlighted, forbidden-hover | Hover/focus shows Essence + Temper; remove or swap any time | Non-consumable; one copy per brew; 25 total | Tangible ownership (Heuristic); readable icons support colourblind play | `ANM-CRAFT-001`, `ANM-CRAFT-002`, `ANM-CRAFT-008`; `SFX-CRAFT-001`, `SFX-CRAFT-002`, `SFX-CRAFT-006` |
| `OBJ-003` | Alembic Slots (Base/Heart/Finish/Crown) | Crafting object | LVL-01-01 | States: empty, hover, occupied, focused, locked (Finish/Crown), overflow-shake | Base decides ties; order can be swapped; slot count limits recipe | 2–3 slots normally; 4 only in LVL-04-03 | Visible constraints make the rule learnable (Heuristic) | `ANM-CRAFT-002`, `ANM-CRAFT-009`; `SFX-CRAFT-002`, `SFX-CRAFT-007` |
| `OBJ-004` | Resonance Ring | Crafting preview | LVL-01-01 | States: neutral, covered, missing, forbidden, extra, temper-match, temper-mismatch | Reads out the current selection's coverage and Temper without revealing minimality | Always visible; never judges 3-Dewdrop cleanliness before Decant | Externalizes working memory (Limited); feedback clarifies cause/effect | `ANM-CRAFT-003`; `SFX-CRAFT-011` |
| `OBJ-005` | Alembic | Crafting object | LVL-01-01 | States: idle, bubbling loop, pouring (1.6 s), success glow, fizzle mist | Decant only; no destructive action | Cannot be upgraded, sold or broken | Ritual/aesthetic pleasure supports calm (Heuristic) | `ANM-CRAFT-004`, `ANM-CRAFT-005`, `ANM-CRAFT-006`; `SFX-CRAFT-004`, `SFX-CRAFT-005`, `SFX-CRAFT-003` |
| `OBJ-006` | Bram the Roof Gargoyle | World object / minor speaker | LVL-01-03 | States: awake (base), asleep (after R3), snoring ambient | Listen to his request; brew Hush + Mirth without Spark | Not a gameplay obstacle; story beat + first letter | Gentle humour after a medium request (Heuristic) | `ANM-CH-042` awake, `ANM-CH-043` asleep; `SFX-CH-011` stone yawn |
| `OBJ-007` | Memory Trace | Excursion anchor | LVL-01-01 | States: dormant, in-radius, focusing (0–1.2 s), gathered, revisited-idle | Hold Listen; optional Echo Shard nearby; no fail | One ingredient per trace; gathered flag idempotent | Discovery and curiosity (Limited); no punishment for releasing early | `ANM-EXP-002`, `ANM-EXP-003`; `SFX-EXP-002`, `SFX-EXP-003` |
| `OBJ-008` | The Old Well | Echo client / prop | LVL-EX-03 | States: quiet, listening, answered (after EX-03) | Optional Echo Request; no gating reward | Narrative only; Journal entry | Relatedness with a place (Heuristic) | `ANM-EXP-004`; `SFX-EXP-004` |
| `OBJ-009` | Echo Shard | Optional collectible | LVL-01-01 | States: glinting, collected, journal-recorded | Click/confirm to collect in excursions; no time limit | 2 per excursion site, 8 total; lore only, no power | Completionism without pressure (Heuristic) | `ANM-EXP-005`; `SFX-EXP-005` |
| `OBJ-010` | Keepsake Cabinet | Hub object | LVL-01-01 | States: empty slot, filled glow, all-four-lit | View collected Keepsakes; no interaction cost | Four Keepsakes: ING-001, ING-003, ING-009, ING-013 | Visible long-term progress (Heuristic) | `ANM-UI-014`; `SFX-UI-012` |
| `OBJ-011` | Recipe Journal | UI object | LVL-01-01 | States: page locked, page discovered, seal 1/2/3, re-brew available | Browse recipes; replay story beats; re-brew completed requests | Always available from hub/pause; no currency | Ownership and reflection (Heuristic) | `ANM-UI-010`; `SFX-UI-009` |
| `OBJ-012` | Listening Lens | Excursion tool | LVL-01-01 | States: idle, raised, focusing, complete | Hold Listen near a trace; release pauses | No energy, charge or cooldown | Tactile ritual; makes "listening" the verb (Heuristic) | `ANM-EXP-002`; `SFX-EXP-002` |

## 5. Physics and determinism

**N/A — not a physics game; deterministic state rules are defined above.** There are no rigidbodies, colliders used for outcomes, physics timesteps or random outcomes. The Resonance Evaluator is pure C# over integers/enums and produces the same `BrewResult` on every device. The only randomness is cosmetic (footstep/SFX variant selection, particle offsets) from a seeded cosmetic RNG that never touches rules, ratings, hints or save state. Movement bounds are authored per excursion and clamped by simple kinematic checks; millisecond animation timings never gate rules. The rule engine must pass an EditMode state-hash test repeating every request's canonical, alternate and invalid fixtures 100 times on at least two device classes (`TC-CORE-010`).

## 6. Tutorial and onboarding

Tutorials are learned by doing, teach one idea at a time, never use timers, ads or purchases, can be skipped with a clearly labelled Skip button, and can be replayed from Settings → How to Play and from the Journal. Returning players with `tutorial_complete = true` skip the guided steps automatically. Every prompt has keyboard, gamepad, sound-off, reduced-motion and larger-text variants (captions/speaker labels, persistent prompt text, icon cues).

| Unit | One idea taught | Exact short prompt (≤14 words) | Safe practice | Exit condition | Accessibility variant |
|---|---|---|---|---|---|
| `LVL-01-01` | Essences + Temper + Base/Heart | "Place First Rain in Base, Hearthseed in Heart, then Decant." | Guided slots highlight each step; wrong bottle returns kindly | Valid Decant → 3 Dewdrops | Prompt text + handles; sound-off ring + labels; reduced-motion static pulse |
| `LVL-01-02` | Reading the need under the words | "Brindle needs Voice and Spark, both Cool." | Free selection after first hint; unlimited fizzles | Valid Decant (1–3 Dewdrops) | Same prompt in caption bar; icons always labelled |
| `LVL-01-03` | Forbidden Essences | "Spark is crossed out. Leave it out of the brew." | Hovering Kindling Word marks Spark forbidden in the Ring | Valid Decant | Forbidden icon = red slash + X shape + text label |
| `LVL-02-01` | New Essence: Dream | "Dream is new. Check its Temper before choosing." | Lullaby Quill is a deliberate Warm distractor for this Cool request | Valid Decant | Tooltip labels Essence and Temper in text |
| `LVL-02-02` | Bright Temper | "Two Bright notes brighten the whole brew." | Preview persists while experimenting | Valid Decant | Shape + numeric count shown next to Temper |
| `LVL-02-03` | Warm Temper and the Base tie | "A tie goes to whatever sits in Base." | Player can swap Base/Heart to see tie flip | Valid Decant | Ring text: "Tie → Base: Warm" |
| `LVL-03-01` | Alternate Warmth ingredient | "Embertear can carry Warmth instead of Dragon's Last Sigh." | Both valid paths explored in preview | Valid Decant | Side-by-side Essence/Temper labels |
| `LVL-03-02` | Three Essences, three ingredients | "Three notes means three ingredients—one each." | Finish slot unlocks with a soft prompt | Valid Decant | Slot labels Base/Heart/Finish always visible |
| `LVL-03-03` | Cross-chapter reuse | "An old ingredient can be the right new answer." | Snowblanket from the new site pairs with Ticklish Breeze | Valid Decant | Journal "used before" badge is icon + text |
| `LVL-04-01` | Temper is a whole-brew majority | "Two Bright bottles make the brew Bright." | Alternate Gigglebell path is previewable | Valid Decant | Ring shows `Bright 2 / Warm 1` as text |

Tutorial flags: `tutorial_complete`, `seen_tips` (per unit), `hints_enabled`; prompt tips can be set to First-time / Always / Off in Settings. First-time tips never block input; they sit in a non-modal helper strip above the alembic and dismiss on the taught action.

## 7. Hints, undo and assist

- **Availability and cost:** hints are free, unlimited and never purchasable or ad-funded (`references/ethics.md` rules 4–5). The Hint button sits in the crafting header and is reachable by H, `?` or gamepad Select. Opening hints pauses no timers because none exist.
- **Three tiers** (player chooses any tier directly; no need to unlock tiers):
  - **Nudge** — authored `hints.nudge` from the request JSON, restating the goal in story language, plus a live status line derived from the current selection: missing Essence names, forbidden hits, Temper mismatch, or slot count. If the current selection is already valid, it says so and mentions Decant.
  - **Point** — highlights the first ordered canonical ingredient not yet correctly placed, with the reason "Bottle of First Rain carries Rain and Cool." If the canonical ingredient is already placed, it moves to the next one. It never highlights a forbidden or unavailable ingredient.
  - **Plan** — shows the full ordered canonical solution from `canonical_solution` with slot names and the explanation from `hints.plan`. If the player has selected a different valid 3-Dewdrop brew, the panel first says "Your brew already works — Decant when ready."
- **Accuracy:** every hint string is generated from or validated against the same request JSON the evaluator uses; `validate_content.py` checks canonical validity and hint presence. Hints cannot be wrong.
- **Records:** the highest tier opened is stored (`hint_tier_used` 0–3) for playtest analytics and Journal annotation "Hint-assisted", but it never reduces Dewdrops, story, unlocks or rewards.
- **Undo / reset:** removing or swapping bottles is free and immediate; "Reset Selection" clears the brew; "Undo last change" is available inside the hint/history strip (last 10 selection changes). Undo never changes already-earned Dewdrops. Re-brewing a completed request from the Journal always starts at 0 Dewdrops until a new valid Decant; the best seal is kept in the Journal.
- **Gentle Assist:** after **3 invalid Decants** on the same request within one session, a non-modal toast offers "Would you like a nudge?" with "Show a nudge" and "Not now"; it appears at most once per request per session, never blocks input, never offers a purchase/ad and never repeats after "Not now." Choosing it opens the hint panel.

## 8. Failure and recovery

- **No lose screen exists.** An invalid Decant enters `SYS-08 CRAFT_FIZZLE` for **1.4 s** (`ASM`), showing a soft mist, lowering music by 3 dB for 1.4 s, and a plain-language message listing every violated rule (for example: "Missing Root. This blend is Warm; Willa needs Cool."). The **Adjust** button is focused; the selection is preserved.
- **Retry target:** from Adjust to an editable `SYS-05` state within **0.1 s**, well under the 1 s recovery target. Re-brewing never costs ingredients, Dewdrops, story flags or currency.
- **Truthful feedback:** messages state only real computed facts from the evaluator; there is no fake "almost" or percentage, no near-miss pressure, no share/rating/purchase prompt.
- **Interrupted app:** selection drafts and gather flags are saved after each change (debounced 0.5 s) and on Pause/background; on relaunch the player resumes at `SYS-05` with the exact draft, or at `SYS-03` if the request was already completed.
- **Error recovery:** `SYS-18` offers Retry, Use Backup (if a valid `.bak` exists) or Quit to desktop; it never deletes both saves and never shows raw stack traces.

## 9. Mechanic list and rationale

| Mechanic ID | Name | Description and rules | Introduced level | Mastery arc (first learn → practice → expert) | Psych rationale (need, principle, evidence strength) | UX risk and mitigation |
|---|---|---|---|---|---|---|
| `MECH-001` | Read the Impossible Request | Parse required Essences, forbidden Essences, required Temper and slot count from the Request Card and the customer's words | LVL-01-01 | Guided card → independent reading → spotting that story words map to Essences | Competence; clear goals (Limited); narrative transportation (Heuristic) | Wall of icons; mitigation: shape + colour + text labels, story first then rule strip |
| `MECH-002` | Resonance Crafting | Place 2–3 ingredients (4 in finale); evaluate Essence coverage, forbidden notes, Temper majority with Base tie-break | LVL-01-01 | Two Cool notes → forbidden note → Warm/Cool distractors → three-Essence brew | Competence, autonomy; insight and self-determination (Research for autonomy; Heuristic for puzzle "aha") | Preview makes it trivial if it shows minimality; mitigation: preview never judges clean/minimal, only coverage/Temper/forbidden |
| `MECH-003` | Dewdrop Mastery | 1 = valid, 2 = clean, 3 = clean + minimal; best seal saved; re-brew allowed | LVL-01-01 | First valid brew → notices extra Essence drops seal → finds minimal pair on purpose | Competence; mastery and visible progress (Limited) | Players may feel punished for 1 Dewdrop; mitigation: all stories unlock at 1, seals are optional mastery, no scolding copy |
| `MECH-004` | Hints and Gentle Assist | Free 3-tier hints from validated data; auto-offer after 3 fizzles once per request | LVL-01-01 | Ignore hints → open Nudge → use Point/Plan when stuck → help others | Autonomy, competence; assistance without penalty (Limited) | Hint spam/ads; mitigation: no purchases/ads exist, no penalty, non-modal offer |
| `MECH-005` | Listen and Gather | Walk side-view site, hold Listen 1.2 s at Memory Traces, watch a 2–5 s vignette, gather ingredient non-consumably | LVL-01-01 | One trace → optional Echo Shards → choose which sites to revisit | Curiosity, relatedness; slow ritual and environmental storytelling (Heuristic) | Walking feels like filler; mitigation: short sites (60–120 s), no backtracking required, traces clustered near path |
| `MECH-006` | Reaction Vignette | Valid brew triggers a 2.5D outcome scene and a skippable 2-line beat; world visibly changes | LVL-01-01 | Watch → skip/replay → anticipate outcomes | Relatedness, reward; peak-end (Heuristic), narrative transportation (Heuristic) | Cutscenes overstay; mitigation: ≤2 lines, ≤12 s, always skippable, replayable in Journal |
| `MECH-007` | Shop Restoration and Journal | Chapter completions restore a shop room; Journal stores 25 ingredients, 16 requests, seals, story and Echoes | LVL-01-03 | Notice change → inspect Journal → aim for 3-Dewdrop seals / Echo Requests | Ownership, completion; endowed progress and visible growth (Limited/Heuristic) | Journal becomes clutter; mitigation: 4 tabs, filters, "next recipe" pointer |
| `MECH-008` | Finale Keepsake Brew and Choice | Place all four Keepsakes in the 4-slot alembic; then choose one of two equal endings and see an epilogue | LVL-04-03 | Brew ceremony → compare two endings → replay the other from Journal | Autonomy, relatedness; self-determination and narrative closure (Research/Limited) | Choice feels like a trick; mitigation: no default/timer/recommended option, both endings warm, explicit confirm, replayable |

## 10. Prototype acceptance criteria

- [x] Core mechanic can be explained simply and played in the prototype: one sentence, two requests (`LVL-01-01`, `LVL-01-02`).
- [x] Player goal, rules, feedback and consequence are clear and carried by Request Card → Resonance Ring → Decant → Summary.
- [x] Win/fail/retry/pause/exit paths are defined; no fail state, fizzle recovery, pause/exit, draft save.
- [x] The one thing that must be fun (the "aha" of the clean minimal pair) is tested first in `test-notes.md` §5.
- [x] Every mechanic has a Psych Rationale and evidence strength; edge cases are listed in §3.5.
- [x] No unsupported genre features (no combat, currency, ads, energy, daily timers, procedural generation) are included.
- [ ] Prototype gate passes per `references/quality-gates-and-validation.md` — **HOLD — awaiting prototype test results** (`OQ-006`).

**Compliance note:** This file contains no pay-to-win, paid randomness, fake urgency, guilt copy, purchase prompts or loss of progress. Ingredients are non-consumable and there is no currency; hints are free; the only ending choice is equal and replayable. Accessibility, motion and audio rules are owned by `accessibility-localization.md`, `animation-audio.md` and `references/game-feel-and-reward.md`.
