# Level and Content Design — Potion Merchant

Owner: `modules/level-content-design.md` · Version 1.0.0 · Data: `data/ingredients.json`, `data/requests/LVL-*.json` (schema `potion-request/1`), validated by `tools/validate_content.py`.
Content unit = one **Impossible Request**: optional short excursion, request card, crafting session, reaction vignette and Journal page. Every number marked `ASM` is a starting target until measured in playtest.

## 1. Structure

| Item | Launch decision |
|---|---|
| Chapters | **4** (`CHP-01`–`CHP-04`) + Finale (`SITE-05`) |
| Main story requests | **12** (3 per chapter) |
| Optional Echo Requests | **4** — 1 Relax (`LVL-EX-01`), 1 Bonus (`LVL-EX-02`), 2 Echo (`LVL-EX-03`, `LVL-EX-04`) |
| Total content units | **16** |
| Fully specified samples | **8** (one each of Tutorial, Easy, Medium, Hard, Expert, Relax, Bonus, Finale; see §4) |
| Ingredient archive | **25** ingredients × 1 Essence × 1 Temper; non-consumable |
| Excursion locations | **5** (`SITE-01`–`SITE-04` plus finale `SITE-05`) + hub `SITE-00` |
| Optional collectibles | **8 Echo Shards** (2 per excursion site; lore only) |
| Request types | `story` (12), `relax` (1), `bonus` (1), `echo` (2) |
| Difficulty tiers | Tutorial (1), Easy (1), Medium (5), Hard (4), Expert (3), Relax (1), Bonus (1), Finale (1) |
| Timers / move limits | None. Every request is untimed with unlimited free retries. |
| Failure | None. Invalid Decants are Soft Fizzles (`mechanics.md` §8). |
| Gating | Echo Requests are optional and never gate the main story, endings, recipes or shop restorations. Only main requests unlock the next chapter. |
| Relief levels | `LVL-02-01` after Chapter 1's Hard Echo; `LVL-03-01` after `LVL-02-03`; `LVL-EX-01` after the Chapter 3 Expert; ceremonial `LVL-04-03` after `LVL-04-02`. |
| New-idea cadence | A new idea appears every 1–3 units in the first 10 (tutorial, forbidden note, Dream, Bright, Warm tie, 3 Essences, alternate Warmth, cross-chapter reuse, whole-brew majority) and then every 1–2 units in Chapter 4. |

**Optional Echo Shards (`SHARD-01`–`SHARD-08`, 2 per excursion site, lore only, no power, currency or gating):**

| Shard ID | Name | Site | Flavour line |
|---|---|---|---|
| `SHARD-01` | First Drip Charm | SITE-01 cloud orchard | "A glass charm that remembers one drop deciding to fall." |
| `SHARD-02` | Well Whistle | SITE-01 old well | "A whistle that only sounds when someone listens back." |
| `SHARD-03` | Lens Cloth | SITE-02 library | "A soft cloth that still smells of star-charts and toast." |
| `SHARD-04` | Comet Ticket | SITE-02 roof | "A paper ticket for a journey that began by accident." |
| `SHARD-05` | Hearth Match | SITE-03 Dragon's Rest | "A single match that refuses to burn down, only up." |
| `SHARD-06` | Soup Spoon | SITE-03 Frostmere | "A worn spoon from the first pot shared after the thaw." |
| `SHARD-07` | Playbill Scrap | SITE-04 theatre | "A torn corner of the last play, with one line still warm." |
| `SHARD-08` | Kite String | SITE-04 Floating Isles | "A length of string that once held a soup-pot kite aloft." |

## 2. Difficulty curve

Because there is no fail state, "success" is measured two ways: **completion** (expected ≈100% with free hints) and **first-brew 3-Dewdrop rate** (mastery target, `ASM`). The curve follows a sawtooth: a 2–3 unit ramp, a gentler/relief unit, then a new idea.

| Order | Level | Tier / type | New element | Target first-brew 3-Dewdrop (`ASM`) | Avg. time (`ASM`) | Moves / time limit | Psych target | Notes |
|---|---|---|---|---|---|---|---|---|
| 1 | `LVL-01-01` | Tutorial / story | Essence + Temper + Base/Heart | 95% (guided) | 6 min | Slots 2–3; no timer | Competence, safety | Guided tutorial; one canonical path highlighted |
| 2 | `LVL-01-02` | Easy / story | Reading the need under the words | 85% | 5 min | Slots 2–3; no timer | Relatedness, calm | Two 1-potency ingredients are enough; no distractor Essence forbidden |
| 3 | `LVL-01-03` | Medium / story | Forbidden Essence (Spark) | 75% | 7 min | Slots 2–3; no timer | Competence | First fizzle likely from adding "helpful" Spark; teaches restraint |
| — | `LVL-EX-03` | Hard / echo (optional) | Forbidden Rain; optional Echo | 55% | 8 min | Slots 2–3; no timer | Curiosity | Unlocks after Ch.1; never gates progress |
| 4 | `LVL-02-01` | Medium / story | New Essence Dream | 70% | 8 min | Slots 2–3; no timer | Empathy, relief | Relief after forbidden-note ramp; reuses Hushfern |
| 5 | `LVL-02-02` | Medium / story | Bright Temper; forbidden Hush | 65% | 8 min | Slots 2–3; no timer | Curiosity | Two new Bright ingredients; obvious Hush is wrong |
| 6 | `LVL-02-03` | Hard / story | Warm Temper; Base tie; similar Dream ingredients | 55% | 9 min | Slots 2–3; no timer | Competence | Moonlight Dust (Cool) is a deliberate distractor for Lullaby Quill (Warm) |
| 7 | `LVL-03-01` | Medium / story | Alternate Warmth source (Embertear) | 65% | 9 min | Slots 2–3; no timer | Relief, warmth | Two valid canonical paths; relief after Ch.2 Hard |
| 8 | `LVL-03-02` | Hard / story | 3 Essences / 3 ingredients; Finish slot | 50% | 10 min | Slots exactly 3; no timer | Competence | All three ingredients are Warm; first required Finish |
| 9 | `LVL-03-03` | Expert / story | Cross-chapter Cool pair; tempting Warm/Bright pairs | 45% | 10 min | Slots 2–3; no timer | Insight | Ticklish Breeze (Ch.1) + Snowblanket (Ch.3); peak of Chapter 3 |
| — | `LVL-EX-01` | Relax / relax (optional) | Same Essences, different Temper (Warm) | 80% | 6 min | Slots 2–3; no timer | Calm, autonomy | Unlocks after `LVL-03-03`; relaxation valley |
| 10 | `LVL-04-01` | Expert / story | 3 Essences at Bright; whole-brew majority; Mirth alternate | 45% | 11 min | Slots exactly 3; no timer | Competence, joy | Echo of Laughter opens the chapter; Gigglebell is a valid alternate |
| 11 | `LVL-04-02` | Hard / story | Cross-chapter Warm pair (Curtain Call + Cinderheart) | 50% | 11 min | Slots 2–3; no timer | Relatedness | Sets up the finale; relief in difficulty from the Bright 3-Essence peak |
| — | `LVL-EX-04` | Expert / echo (optional) | 3 Bright notes; forbidden Mirth | 40% | 9 min | Slots exactly 3; no timer | Curiosity, sincerity | Optional, unlocks after `LVL-04-02`; hardest optional brew |
| — | `LVL-EX-02` | Bonus / bonus (optional) | Festival spectacle; Bright Mirth + Bright Root | 70% | 7 min | Slots 2–3; no timer | Play, delight | Unlocks after `LVL-04-01`; no gating reward |
| 12 | `LVL-04-03` | Finale / finale | 4 Keepsakes; Temper Any; ceremonial brew + equal choice | 95% (always valid with Keepsakes) | 12 min | Slots exactly 4; no timer | Autonomy, closure | Narrative climax; no puzzle fail; choice is the real decision |

**Curve checks:** Every Hard/Expert ramp is followed by a gentler next unit (01-03 → 02-01; 02-03 → 03-01; 03-02/03-03 → EX-01 and 04-01 has a relief story beat before its brew; 04-01/04-02/EX-04 → 04-03). No unit has a fail state, so a missed 3-Dewdrop target never blocks progress.

## 3. Content unit specification and data format

**Schema version:** `potion-request/1`. One JSON file per unit at `.docs/gameplan/data/requests/LVL-*.json`. The canonical data files are the source of truth for the runtime and for `tools/validate_content.py`.

| Field | Rule |
|---|---|
| `schema_version` | Exactly `potion-request/1`. |
| `id` | `LVL-<WW>-<NN>` for chapters 01–04, or `LVL-EX-<NN>` for optional Echo Requests; unique; filename matches `id`. |
| `chapter` | One of `CHP-01`..`CHP-04`; rank controls ingredient availability. |
| `site` | One of `SITE-01`..`SITE-05`; specifies the excursion/outcome scene. |
| `tier` | One of `Tutorial, Easy, Medium, Hard, Expert, Relax, Bonus, Finale`; matches `type`. |
| `type` | One of `story, relax, bonus, echo, finale`; only `finale` may use `Finale` tier and `temper: Any`. |
| `sample` | `true` for exactly 8 fully specified samples listed in §4. |
| `title`, `client` | Non-empty; `client` is an existing `CH-*` or object speaker (`OBJ-008`) ID. |
| `unlock_after` | `START` or an existing request ID; main requests form a linear chapter chain; Echo Requests unlock after a stated main request. |
| `request_text`, `surface_problem`, `deeper_need` | Authored, family-friendly, no guilt/urgency copy; `request_text` is what the Request Card shows first. |
| `rule.required_essences` | 1–4 unique Essence names from `Rain, Dream, Root, Warmth, Mirth, Spark, Voice, Hush`. |
| `rule.forbidden_essences` | 0–2 Essence names; disjoint from required. |
| `rule.temper` | `Cool`, `Warm`, `Bright`, or `Any` (finale only). |
| `rule.slots` | `[min, max]` with `1 ≤ min ≤ max ≤ 4`; finale exactly `[4,4]`; normal maximum 3. |
| `rule.exact_keepsakes` | Empty for normal requests; exactly 4 IDs for the finale, all Keepsakes `ING-001, ING-003, ING-009, ING-013`. |
| `canonical_solution` | Ordered list in Base → Heart → Finish/Crown order; must be valid, earn 3 Dewdrops, use no duplicates, and use only ingredients available by `chapter`. |
| `alternate_solutions` | Zero or more ordered lists; each must be valid and earn 3 Dewdrops; not exhaustive (any valid brew is accepted by the rule engine). |
| `teaches`, `outcome`, `reward_text` | Authored, concise, non-punitive; `outcome` describes the 2.5D reaction. |
| `expected_minutes`, `first_brew_3drop_target` | Numbers: 4–15 minutes, target in `(0,1]`; `ASM` until measured. |
| `hints.nudge`, `hints.point`, `hints.plan` | All non-empty; `plan` ≤360 characters; validated against the canonical solution. |
| `story_beats.intro`, `story_beats.outro` | Existing `STB-###` IDs; intro appears on `SCR-REQUEST-01`, outro on `SCR-RESULT-01`. |
| `music` | Existing `MUS-###` ID. |

**Validation rules (enforced by `tools/validate_content.py`):** unique ID/files; schema version; allowed enums; required/forbidden disjoint; slot bounds; finale-only special cases; every canonical and alternate solution valid and 3-Dewdrop; every ingredient exists and is available by the request's chapter; all hint tiers present; expected minutes within range; 16 files total; 12 main + 4 Echo; 8 samples covering all 8 required tiers; unlock references exist; rule-engine unit cases for extra Essence, missing Essence, forbidden Essence, slot overflow, Temper tie by Base, reversed tie and invalid 4-slot brew. Any failure is a **rejection** and the build must not ship the content.

**Example (`data/requests/LVL-01-01.json`, excerpt):**
```json
{
  "schema_version": "potion-request/1",
  "id": "LVL-01-01",
  "chapter": "CHP-01",
  "site": "SITE-01",
  "tier": "Tutorial",
  "type": "story",
  "sample": true,
  "title": "The Withering Wood",
  "client": "CH-03",
  "unlock_after": "START",
  "rule": {
    "required_essences": ["Rain", "Root"],
    "forbidden_essences": [],
    "temper": "Cool",
    "slots": [2, 3],
    "exact_keepsakes": []
  },
  "canonical_solution": ["ING-001", "ING-006"],
  "alternate_solutions": [],
  "expected_minutes": 6,
  "first_brew_3drop_target": 0.95,
  "story_beats": {"intro": "STB-002", "outro": "STB-003"},
  "music": "MUS-004"
}
```
The full file includes every field in the table above; this excerpt shows structure only.

## 4. Fully specified samples (8)

### 4.1 `LVL-01-01` — The Withering Wood (Tutorial, story)
- **Client / site / unlock:** Willa (`CH-03`); `SITE-01` Lantern Quay & Whispering Verge; start of game.
- **Goal:** Required Rain + Root; Temper Cool; no forbidden; slots 2–3. Request text: "My wood has forgotten how to grow. Could you bottle the first rain for it?"
- **Layout / scene flow:** `SCR-HUB-01` prologue (`STB-001`) → `SCR-EXP-01` SITE-01 excursion (the site holds 8 Memory Traces; the tutorial path leads to Bottle of First Rain at the cloud orchard and Hearthseed at the old stump, while the other Chapter 1 traces remain freely gather-able) → `SCR-REQUEST-01` Willa's card (`STB-002`) → `SCR-CRAFT-01` guided tutorial steps → `SCR-RESULT-01` outcome + Dewdrops (`STB-003`).
- **Objects:** canonical bottles `ING-001` (Rain, Cool, potency 2) and `ING-006` (Root, Cool, potency 2); Chapter 1 distractors available in the shelf: `ING-007` Threshold Stone (Root, Warm), `ING-011` First Candle (Warmth, Bright), `ING-014` Ticklish Breeze (Mirth, Cool), `ING-018` Kindling Word (Spark, Cool), `ING-019` Wellwish (Voice, Cool), `ING-022` Hushfern (Hush, Cool). `ING-001` and `ING-006` are highlighted by the guided tutorial.
- **Limits / thresholds:** No timer. 1 Dewdrop = any valid Rain+Root Cool brew; 2 = valid with no extra Essence; 3 = valid, clean, exactly 2 ingredients. Boundary examples are in `mechanics.md` §3.2 (including First Rain + Threshold Stone with Base tie).
- **Intended solution:** Base `ING-001` Bottle of First Rain → Heart `ING-006` Hearthseed → Decant = 3 Dewdrops.
- **Alternates the engine accepts:** `ING-001` + `ING-007` (Base First Rain breaks the Cool/Warm tie, clean, minimal = 3 Dewdrops); almost any valid 3-ingredient Rain+Root Cool brew = 1 Dewdrop.
- **Teaching purpose / mastery:** Essence coverage, Temper matching, Base/Heart slots and the 3-Dewdrop minimal clean brew.
- **Expected time / target:** 6 minutes; first-brew 3-drop target 95% (guided, `ASM`).
- **Hints:** Nudge/Point/Plan in `LVL-01-01.json`; Plan names Base First Rain, Heart Hearthseed.
- **Story / music / outcome:** `STB-002` → `STB-003`; `MUS-004`; silver rain over the Withering Wood and a green shoot through old bark.
- **Psych rationale:** safe first competence (Heuristic) and clear causal feedback; no pressure.

### 4.2 `LVL-01-02` — The Thank-You That Wouldn't Leave (Easy, story)
- **Client / site / unlock:** Brindle (`CH-02`); `SITE-01`; after `LVL-01-01`.
- **Goal:** Required Voice + Spark; Temper Cool; no forbidden; slots 2–3. Request: "I never thanked him for staying. Then he was gone. Can you brew a thank-you that finally leaves the mouth?"
- **Layout / scene flow:** `SCR-REQUEST-01` (`STB-004`) → `SCR-CRAFT-01` (no guided highlights; optional non-modal tip "Read the two notes. Choose two Cool ingredients.") → `SCR-RESULT-01` (`STB-005`).
- **Objects:** canonical `ING-019` Wellwish (Voice, Cool, potency 2) + `ING-018` Kindling Word (Spark, Cool, potency 1); distractors `ING-022` Hushfern (Hush, Cool), `ING-014` Ticklish Breeze (Mirth, Cool), `ING-006` Hearthseed (Root, Cool), `ING-007` Threshold Stone (Root, Warm), `ING-011` First Candle (Warmth, Bright), `ING-001` Bottle of First Rain (Rain, Cool).
- **Limits / thresholds:** No timer. 1 = any valid Voice+Spark Cool; 2 = clean; 3 = clean + exactly 2 ingredients. Adding Hushfern or Ticklish Breeze yields a valid 1-Dewdrop brew; adding First Candle (Bright) makes a 3-ingredient brew with Temper Bright unless Base is Cool — if only one Cool + two non-Cool, Temper is not Cool (invalid); with two Cool + one Bright, Temper Cool and extra Essence = 1 Dewdrop.
- **Intended solution:** Base `ING-019` Wellwish → Heart `ING-018` Kindling Word → Decant = 3 Dewdrops.
- **Teaching purpose / mastery:** read the emotional need under the words; trust low-potency ingredients; no forbidden note yet.
- **Expected time / target:** 5 minutes; 85% first-brew 3-drop (`ASM`).
- **Hints:** Nudge, Point (Wellwish), Plan (Wellwish + Kindling Word).
- **Story / music / outcome:** `STB-004` → `STB-005`; `MUS-004`; Brindle's note glows and settles under the old ledger.
- **Psych rationale:** relatedness with the companion; gentle humour; low cognitive load after the tutorial.

### 4.3 `LVL-02-01` — Toby's Paper Boat (Medium, story)
- **Client / site / unlock:** Toby Ash (`CH-04`); `SITE-02` Silverdream Observatory; after `LVL-01-03`.
- **Goal:** Required Dream + Hush; forbidden Spark; Temper Cool; slots 2–3. Request: "I had a dream once, about a paper boat and a kitchen sea. I'd like to remember the boy who dreamed it."
- **Layout / scene flow:** Chapter 2 arrival `STB-008` → `SCR-EXP-01` SITE-02 excursion (new traces: Moonlight Dust at the sleeping moon's sill, Lullaby Quill in the library, Comet's First Step on the roof, Dawnbell at the east bell) → `SCR-REQUEST-01` (`STB-009`) → `SCR-CRAFT-01` → `SCR-RESULT-01` (`STB-010`).
- **Objects:** canonical `ING-003` Moonlight Dust (Dream, Cool, potency 2) + `ING-022` Hushfern (Hush, Cool, potency 1); distractors/available: `ING-004` Lullaby Quill (Dream, Warm), `ING-016` Comet's First Step (Spark, Bright), `ING-021` Dawnbell (Voice, Bright), plus all Chapter 1 ingredients including `ING-018` Kindling Word (Spark, Cool) which is explicitly forbidden.
- **Limits / thresholds:** No timer. 1 = valid Dream+Hush Cool without Spark; 2 = clean; 3 = clean + exactly 2 ingredients. Kindling Word makes it invalid (forbidden Spark). Lullaby Quill alone with Hushfern has Temper Cool (tie → Base Warm if Lullaby is Base → invalid for Cool; if Hushfern is Base, tie → Cool and Dream+Hush covered, clean 2 ingredients = 3 Dewdrops! — a valid clever tie-break answer, though the canonical path is Moonlight Dust + Hushfern). This is intended depth: UI shows the tied Temper.
- **Intended solution:** Base `ING-003` Moonlight Dust → Heart `ING-022` Hushfern → Decant = 3 Dewdrops.
- **Teaching purpose / mastery:** new Essence Dream; reuse a Cool Hush from Chapter 1; forbidden Spark; checking Temper on a new Dream ingredient.
- **Expected time / target:** 8 minutes; 70% first-brew 3-drop (`ASM`).
- **Hints:** Nudge, Point (Moonlight Dust), Plan (Moonlight Dust + Hushfern).
- **Story / music / outcome:** `STB-009` → `STB-010`; `MUS-005`; paper boat, kitchen sea, toast smell, then wood grain.
- **Psych rationale:** empathy and nostalgia (narrative transportation, Heuristic); relief after the Chapter 1 forbidden-note ramp.

### 4.4 `LVL-02-03` — The Last Page of Toby's Sketchbook (Hard, story)
- **Client / site / unlock:** Toby Ash (`CH-04`); `SITE-02`; after `LVL-02-02`.
- **Goal:** Required Dream + Root; forbidden Spark; Temper Warm; slots 2–3. Request: "My old sketchbook ends on a blank page. Can you brew an ending that feels like home, not a trick?"
- **Layout / scene flow:** `SCR-REQUEST-01` (`STB-013`) → `SCR-CRAFT-01` → `SCR-RESULT-01` (`STB-014`) → `SCR-RESULT-02` Chapter 2 card + R2 Moon Loft Library restoration.
- **Objects:** canonical `ING-004` Lullaby Quill (Dream, Warm, potency 1) + `ING-007` Threshold Stone (Root, Warm, potency 2); tempting distractor `ING-003` Moonlight Dust (Dream, Cool); `ING-016` Spark (forbidden), `ING-018` Spark (forbidden), `ING-006` Hearthseed (Root, Cool), `ING-021` Dawnbell (Voice, Bright), plus the rest of the archive.
- **Limits / thresholds:** No timer. 1 = valid Dream+Root Warm without Spark; 2 = clean; 3 = clean + exactly 2 ingredients. Moonlight Dust + Threshold Stone has a Cool/Warm tie: with Threshold Stone in Base the tie is Warm and clean, 2 ingredients = 3 Dewdrops (a valid alternate the engine accepts); with Moonlight Dust in Base the tie is Cool → invalid. Lullaby Quill + Hearthseed is a Cool tie or Cool majority → invalid for Warm.
- **Intended solution:** Base `ING-004` Lullaby Quill → Heart `ING-007` Threshold Stone → Decant = 3 Dewdrops.
- **Teaching purpose / mastery:** Warm Temper; two Dream ingredients look similar but carry different Tempers; Base slot decides ties; "home is a Warm Root, not a Bright trick."
- **Expected time / target:** 9 minutes; 55% first-brew 3-drop (`ASM`).
- **Hints:** Nudge, Point (Lullaby Quill), Plan (Lullaby Quill + Threshold Stone).
- **Story / music / outcome:** `STB-013` → `STB-014`; `MUS-005`; ink boat arrives at a lit doorway; second letter; chapter restoration.
- **Psych rationale:** competence through a fair "similar but different" distinction; ownership from the restored library.

### 4.5 `LVL-03-03` — Morrow's First Smile (Expert, story)
- **Client / site / unlock:** Morrow (`CH-07`); `SITE-03` Dragon's Rest & Frostmere; after `LVL-03-02`.
- **Goal:** Required Mirth + Warmth; forbidden Hush; Temper Cool; slots 2–3. Request: "I have heard laughing through the clouds. What is it for? I would like to smile once, without frightening anyone."
- **Layout / scene flow:** Chapter 3 arrival `STB-015` → `SCR-EXP-01` SITE-03 excursion (new traces: Thawdrop at the hot spring, Cinderheart at the forge wall, Dragon's Last Sigh in the cave, Embertear by the hearth, Emberquiet in the cooling ash, Snowblanket in Frostmere, Frostmoss under the frost) → `SCR-REQUEST-01` (`STB-020`) → `SCR-CRAFT-01` → `SCR-RESULT-01` (`STB-021`) → `SCR-RESULT-02` Chapter 3 card + R3 Ember Hearth Laboratory restoration, unlocking `LVL-EX-01`.
- **Objects:** canonical `ING-014` Ticklish Breeze (Mirth, Cool, potency 1) + `ING-012` Snowblanket (Warmth, Cool, potency 1); tempting wrong-Temper pairs: `ING-011` First Candle (Warmth, Bright), `ING-009` Dragon's Last Sigh (Warmth, Warm), `ING-010` Embertear (Warmth, Warm), `ING-015` not yet available (Chapter 4), `ING-013` not yet available; forbidden Hush options `ING-022`/`ING-024`; `ING-008` not yet available.
- **Limits / thresholds:** No timer. 1 = valid Mirth+Warmth Cool without Hush; 2 = clean; 3 = clean + exactly 2 ingredients. First Candle + Ticklish Breeze is a Cool/Bright tie: with Ticklish Breeze in Base it is Cool and clean, 2 ingredients = 3 Dewdrops (valid alternate); with First Candle in Base it is Bright → invalid. This rewards understanding the Base tie-break while the canonical pair is unambiguous Cool.
- **Intended solution:** Base `ING-014` Ticklish Breeze → Heart `ING-012` Snowblanket → Decant = 3 Dewdrops.
- **Teaching purpose / mastery:** cross-chapter Cool pair; do not assume the newest or warmest-looking Warmth ingredient matches Temper; forbidden Hush.
- **Expected time / target:** 10 minutes; 45% first-brew 3-drop (`ASM`).
- **Hints:** Nudge, Point (Ticklish Breeze), Plan (Ticklish Breeze + Snowblanket).
- **Story / music / outcome:** `STB-020` → `STB-021`; `MUS-007`; Morrow's stone shoulders soften; a small rumble of delight.
- **Psych rationale:** autonomy and insight; a satisfying "old ingredient, new answer" (Heuristic).

### 4.6 `LVL-EX-01` — A Rain That Knows Home (Relax, relax; optional Echo)
- **Client / site / unlock:** Willa (`CH-03`); `SITE-01` Rain Garden vignette; unlocks after `LVL-03-03`; optional, gates nothing.
- **Goal:** Required Rain + Root; forbidden Spark; Temper Warm; slots 2–3. Request: "A little cloud has followed me home. It wants to know what a garden feels like. Can you make it rain somewhere soft?"
- **Layout / scene flow:** Available on the Request Board as an Echo card → `SCR-REQUEST-01` (`STB-033`) → `SCR-CRAFT-01` (relax styling: slower ambient bubbles, no tutorial tip unless requested) → `SCR-RESULT-01` (`STB-034`) → R1 overlay gains the resident cloud.
- **Objects:** canonical `ING-002` Thawdrop (Rain, Warm, potency 1) + `ING-007` Threshold Stone (Root, Warm, potency 2); distractors all 25 archive ingredients by this point; specifically `ING-001` First Rain (Rain, Cool) is the obvious-but-wrong-Temper choice unless tie-broken with a Warm Base.
- **Limits / thresholds:** No timer; no fail. 1 = valid Rain+Root Warm without Spark; 2 = clean; 3 = clean + exactly 2 ingredients. First Rain + Threshold Stone with Threshold Stone in Base is a Warm tie → valid clean 3-Dewdrop alternate; First Rain in Base is Cool → invalid.
- **Intended solution:** Base `ING-002` Thawdrop → Heart `ING-007` Threshold Stone → Decant = 3 Dewdrops.
- **Teaching purpose / mastery:** same two Essences as the very first request can ask for a different Temper; quiet, unhurried mastery expression.
- **Expected time / target:** 6 minutes; 80% first-brew 3-drop (`ASM`).
- **Hints:** Nudge, Point (Thawdrop), Plan (Thawdrop + Threshold Stone).
- **Story / music / outcome:** `STB-033` → `STB-034`; `MUS-004`; warm pocket rain over the garden; cloud settles above the rosemary.
- **Psych rationale:** calm and autonomy; optional content with no gating reward (self-determination, Research/Limited).

### 4.7 `LVL-EX-02` — The Festival of Small Things (Bonus, bonus; optional Echo)
- **Client / site / unlock:** Morrow (`CH-07`); `SITE-04` Floating Isles; unlocks after `LVL-04-01`; optional, gates nothing.
- **Goal:** Required Mirth + Root; forbidden Hush; Temper Bright; slots 2–3. Request: "The isles want a festival. Small things: kites, soup, bad songs. Something silly that still feels like home."
- **Layout / scene flow:** Bonus card on the Request Board → `SCR-REQUEST-01` (`STB-037`) → `SCR-CRAFT-01` → `SCR-RESULT-01` (`STB-038`) → Floating Isles festival overlay + extra epilogue line.
- **Objects:** canonical `ING-013` Echo of Laughter (Mirth, Bright, potency 3) + `ING-008` Bramblecrown (Root, Bright, potency 1); distractors include `ING-015` Gigglebell (Mirth, Warm), `ING-005` Paper Moon (Dream, Bright), `ING-025` Stage Hush (Hush, Bright, forbidden), `ING-016` Comet's First Step (Spark, Bright), `ING-017` Cinderheart (Spark, Warm), `ING-022` Hushfern (forbidden).
- **Limits / thresholds:** No timer. 1 = valid Mirth+Root Bright without Hush; 2 = clean; 3 = clean + exactly 2 ingredients. Adding a Bright Hush ingredient is still invalid (forbidden beats Temper).
- **Intended solution:** Base `ING-013` Echo of Laughter → Heart `ING-008` Bramblecrown → Decant = 3 Dewdrops.
- **Teaching purpose / mastery:** Bright Mirth + Bright Root; a spectacle brew whose reward is delight and a cosmetic overlay, never power or gating.
- **Expected time / target:** 7 minutes; 70% first-brew 3-drop (`ASM`).
- **Hints:** Nudge, Point (Echo of Laughter), Plan (Echo of Laughter + Bramblecrown).
- **Story / music / outcome:** `STB-037` → `STB-038`; `MUS-008`; lanterns, kites shaped like soup pots, bad songs, Bram with a blanket.
- **Psych rationale:** play and relatedness; a joyful optional spectacle after the heavier Chapter 4 beats (Heuristic).

### 4.8 `LVL-04-03` — The Original Essence (Finale, finale)
- **Client / site / unlock:** Orrin Vale (`CH-10`); `SITE-05` The Quiet Archive & Heartspring; after `LVL-04-02`; mandatory finale.
- **Goal:** Required Rain + Dream + Warmth + Mirth; no forbidden; Temper Any; slots exactly 4; `exact_keepsakes` = `ING-001`, `ING-003`, `ING-009`, `ING-013`. Request: "I am Orrin Vale. I kept every precious thing safe in glass. Brew the Original Essence from the four Keepsakes, and then tell me what kind of world deserves it."
- **Layout / scene flow:** `SCR-REQUEST-01` (`STB-027`) → `SCR-CRAFT-01` four-slot alembic (only the four Keepsakes are selectable; generic shelf is replaced by the Keepsake Cabinet tray) with pre-choice line `STB-028` → `SCR-RESULT-01`? No — Decant resolves directly to the essence-forms ceremony (`DM-015`) then `SCR-STORY-05` final choice (`STB-029`) → confirm dialog → `SCR-STORY-06` ending (`STB-030` or `STB-031`) → epilogue (`STB-032`) → `SCR-RESULT-01` post-ending summary → hub with `R5` Between Window.
- **Objects:** `ING-001` Bottle of First Rain (Rain, Cool), `ING-003` Moonlight Dust (Dream, Cool), `ING-009` Dragon's Last Sigh (Warmth, Warm), `ING-013` Echo of Laughter (Mirth, Bright). No other ingredients can be placed.
- **Limits / thresholds:** No timer. The only valid selection is the exact set of four Keepsakes in any order; it always awards 3 Dewdrops and triggers the ceremony. Missing one or adding anything else is impossible in the finale tray (the tray contains exactly four bottles and four slots), so the finale cannot fizzle; the player may still arrange order freely.
- **Intended solution:** Place `ING-001`, `ING-003`, `ING-009`, `ING-013` in any order across Base/Heart/Finish/Crown → Decant → watch the Original Essence form → `SCR-STORY-05` choose **The Open Spring** (A) or **The Many Hands** (B) → confirm → ending + epilogue.
- **Teaching purpose / mastery:** synthesis of the four headline Keepsakes and all four headline client stories; the final act is an equal, unhurried value choice, not a puzzle fail.
- **Expected time / target:** 12 minutes including both scenes and epilogue; 95% completion target (`ASM`).
- **Hints:** Nudge (name the four Keepsakes), Point (Base Bottle of First Rain), Plan (all four in any order; Temper Any).
- **Story / music / outcome:** `STB-027`–`STB-032`; `MUS-012` then ending themes; both endings warm, complete and replayable from the Journal.
- **Psych rationale:** autonomy and relatedness (self-determination, Research); closure and narrative transportation (Limited/Heuristic); choice has no default, timer or recommendation.

## 5. All 16 request units

Canonical solutions are listed Base → Heart → (Finish) → (Crown). Fully specified samples are marked **Yes** and expanded in §4.

| ID | Title | Chapter / site | Tier / type | Client | Required | Forbidden | Temper | Slots | Canonical solution | Unlocked after | Min / target | Sample |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `LVL-01-01` | The Withering Wood | CHP-01 / SITE-01 | Tutorial / story | CH-03 Willa | Rain, Root | — | Cool | 2–3 | ING-001 + ING-006 | START | 6 / 0.95 | Yes |
| `LVL-01-02` | The Thank-You That Wouldn't Leave | CHP-01 / SITE-01 | Easy / story | CH-02 Brindle | Voice, Spark | — | Cool | 2–3 | ING-019 + ING-018 | LVL-01-01 | 5 / 0.85 | Yes |
| `LVL-01-03` | A Lullaby for the Gargoyle | CHP-01 / SITE-01 | Medium / story | CH-11 Bram | Hush, Mirth | Spark | Cool | 2–3 | ING-022 + ING-014 | LVL-01-02 | 7 / 0.75 | No |
| `LVL-EX-03` | The Well That Forgot Its Echo | CHP-01 / SITE-01 | Hard / echo | OBJ-008 Old Well | Voice, Root | Rain | Cool | 2–3 | ING-019 + ING-006 | LVL-01-03 | 8 / 0.55 | No |
| `LVL-02-01` | Toby's Paper Boat | CHP-02 / SITE-02 | Medium / story | CH-04 Toby | Dream, Hush | Spark | Cool | 2–3 | ING-003 + ING-022 | LVL-01-03 | 8 / 0.70 | Yes |
| `LVL-02-02` | A Morning Call for the Moon | CHP-02 / SITE-02 | Medium / story | CH-08 Moon | Voice, Spark | Hush | Bright | 2–3 | ING-021 + ING-016 | LVL-02-01 | 8 / 0.65 | No |
| `LVL-02-03` | The Last Page of Toby's Sketchbook | CHP-02 / SITE-02 | Hard / story | CH-04 Toby | Dream, Root | Spark | Warm | 2–3 | ING-004 + ING-007 | LVL-02-02 | 9 / 0.55 | Yes |
| `LVL-03-01` | Frostmere's Cold Hearth | CHP-03 / SITE-03 | Medium / story | CH-05 Nico | Warmth, Rain | Hush | Warm | 2–3 | ING-009 + ING-002 (alt ING-010 + ING-002) | LVL-02-03 | 9 / 0.65 | No |
| `LVL-03-02` | A Rest with a Pilot Light | CHP-03 / SITE-03 | Hard / story | CH-06 Ember | Warmth, Spark, Hush | Rain | Warm | 3 | ING-010 + ING-017 + ING-024 | LVL-03-01 | 10 / 0.50 | No |
| `LVL-03-03` | Morrow's First Smile | CHP-03 / SITE-03 | Expert / story | CH-07 Morrow | Mirth, Warmth | Hush | Cool | 2–3 | ING-014 + ING-012 | LVL-03-02 | 10 / 0.45 | Yes |
| `LVL-EX-01` | A Rain That Knows Home | CHP-03 / SITE-01 | Relax / relax | CH-03 Willa | Rain, Root | Spark | Warm | 2–3 | ING-002 + ING-007 | LVL-03-03 | 6 / 0.80 | Yes |
| `LVL-04-01` | The Whole Laugh | CHP-04 / SITE-04 | Expert / story | CH-07 Morrow | Mirth, Warmth, Voice | Hush | Bright | 3 | ING-013 + ING-011 + ING-021 (alt ING-015 + ING-011 + ING-021) | LVL-03-03 | 11 / 0.45 | No |
| `LVL-04-02` | The Bow That Never Came | CHP-04 / SITE-04 | Hard / story | CH-09 Lark | Voice, Spark | Hush | Warm | 2–3 | ING-020 + ING-017 | LVL-04-01 | 11 / 0.50 | No |
| `LVL-EX-02` | The Festival of Small Things | CHP-04 / SITE-04 | Bonus / bonus | CH-07 Morrow | Mirth, Root | Hush | Bright | 2–3 | ING-013 + ING-008 | LVL-04-01 | 7 / 0.70 | Yes |
| `LVL-EX-04` | The Keeper's Last Page | CHP-04 / SITE-04 | Expert / echo | CH-10 Orrin | Dream, Voice, Hush | Mirth | Bright | 3 | ING-005 + ING-021 + ING-025 | LVL-04-02 | 9 / 0.40 | No |
| `LVL-04-03` | The Original Essence | CHP-04 / SITE-05 | Finale / finale | CH-10 Orrin | Rain, Dream, Warmth, Mirth | — | Any | 4 | ING-001 + ING-003 + ING-009 + ING-013 (any order) | LVL-04-02 | 12 / 0.95 | Yes |

## 6. Ingredient archive (25)

All ingredients are gathered by listening at a Memory Trace in their site, are non-consumable, and become available in the chapter shown. `Potency` is flavor only and never affects validation, rating, Dewdrops or hints.

| ID | Name | Essence | Temper | Potency | Site / chapter | Story line | Canonical / alternate use |
|---|---|---|---|---|---|---|---|
| `ING-001` | Bottle of First Rain | Rain | Cool | 2 | SITE-01 / CHP-01 | "A cloud let go of one bright drop. It has been falling, curious, ever since." | R1, R12 Keepsake |
| `ING-002` | Thawdrop | Rain | Warm | 1 | SITE-03 / CHP-03 | "Snow remembered being a river. This is the tap it gave the mountain." | R7, EX-01 |
| `ING-003` | Moonlight Dust | Dream | Cool | 2 | SITE-02 / CHP-02 | "The moon dreamed of daylight, and a little of it settled on the sill." | R4, R12 Keepsake |
| `ING-004` | Lullaby Quill | Dream | Warm | 1 | SITE-02 / CHP-02 | "It still hums the last line when the page is turned." | R6 |
| `ING-005` | Paper Moon | Dream | Bright | 1 | SITE-04 / CHP-04 | "For three minutes every night, the theatre ceiling had a sky." | EX-04 |
| `ING-006` | Hearthseed | Root | Cool | 2 | SITE-01 / CHP-01 | "It has been waiting for someone to ask where home is." | R1, EX-03 |
| `ING-007` | Threshold Stone | Root | Warm | 2 | SITE-01 / CHP-01 | "Every visitor's first step is still in its surface." | R6, EX-01, EX-03 |
| `ING-008` | Bramblecrown | Root | Bright | 1 | SITE-04 / CHP-04 | "The theatre tried to pull it down. It grew a throne instead." | EX-02 |
| `ING-009` | Dragon's Last Sigh | Warmth | Warm | 3 | SITE-03 / CHP-03 | "He gave it away so a frozen pass might open. It stayed." | R7, R12 Keepsake |
| `ING-010` | Embertear | Warmth | Warm | 2 | SITE-03 / CHP-03 | "It does not burn. It simply refuses to go cold." | R8, alt R7 |
| `ING-011` | First Candle | Warmth | Bright | 2 | SITE-01 / CHP-01 | "It is still waiting at the window, certain a guest is near." | R10 |
| `ING-012` | Snowblanket | Warmth | Cool | 1 | SITE-03 / CHP-03 | "Cold outside, warm underneath. It remembers being tucked in." | R9 |
| `ING-013` | Echo of Laughter | Mirth | Bright | 3 | SITE-04 / CHP-04 | "It has been waiting for a reason to be heard again." | R10, R12 Keepsake, EX-02 |
| `ING-014` | Ticklish Breeze | Mirth | Cool | 1 | SITE-01 / CHP-01 | "It tickled a sleeping gargoyle once. It would like to do it again." | R3, R9 |
| `ING-015` | Gigglebell | Mirth | Warm | 1 | SITE-04 / CHP-04 | "The choir forgave it. The audience never forgot it." | alt R10 |
| `ING-016` | Comet's First Step | Spark | Bright | 2 | SITE-02 / CHP-02 | "A comet leaned forward, and the sky has been wider ever since." | R5 |
| `ING-017` | Cinderheart | Spark | Warm | 2 | SITE-03 / CHP-03 | "It glows brightest just after someone says 'one more try'." | R8, R11 |
| `ING-018` | Kindling Word | Spark | Cool | 1 | SITE-01 / CHP-01 | "It was spoken softly. It changed the whole afternoon." | R2 |
| `ING-019` | Wellwish | Voice | Cool | 2 | SITE-01 / CHP-01 | "The well kept the wish. The wisher kept the courage." | R2, EX-03 |
| `ING-020` | Curtain Call | Voice | Warm | 2 | SITE-04 / CHP-04 | "It sounds like a footstep on a stage, and then a held breath." | R11 |
| `ING-021` | Dawnbell | Voice | Bright | 2 | SITE-02 / CHP-02 | "Morning does not begin with light. It begins with someone calling it." | R5, R10, EX-04 |
| `ING-022` | Hushfern | Hush | Cool | 1 | SITE-01 / CHP-01 | "It grows where someone stops worrying, just for a moment." | R3, R4 |
| `ING-023` | Frostmoss | Hush | Cool | 2 | SITE-03 / CHP-03 | "It does not fight the frost. It waits underneath it." | alt R3/R4 after Ch.3 |
| `ING-024` | Emberquiet | Hush | Warm | 2 | SITE-03 / CHP-03 | "Not emptiness. A room that is warm enough to rest in." | R8 |
| `ING-025` | Stage Hush | Hush | Bright | 1 | SITE-04 / CHP-04 | "Everyone is listening. Anything could happen next." | EX-04 |

**Availability check:** each request's canonical solution uses only ingredients from its own or earlier chapters (`validate_content.py` enforces this). Chapter 1 starts with 8 ingredients from SITE-01; Chapter 2 adds 4 from SITE-02; Chapter 3 adds 7 from SITE-03; Chapter 4 adds 6 from SITE-04. No request requires a future ingredient.

## 7. Content pipeline

1. **Authoring:** copy the nearest JSON template, set the new `LVL-*` ID, write `request_text`, `surface_problem`, `deeper_need`, the rule, canonical/alternate solutions and all three hint tiers. The designer verifies the customer's story can be expressed by the Essence/Temper rule without forcing a real-world "correct" emotion.
2. **Automated validation:** run `python tools/validate_content.py`. It checks schema, enums, slot bounds, ingredient availability, solution validity, 3-Dewdrop canonical/alternates, hint completeness, story-beat references (in the package validator), and rule-engine self-tests. A content unit failing any check is rejected before it reaches the game.
3. **Solution audit:** the validator's rule engine can enumerate valid solutions for a request; the designer reviews that at least one clean minimal solution exists, that every distractor is a fair mistake rather than a trick, and that forbidden Essences are signaled in the Request Card with icon + shape + text.
4. **Human play check:** one designer plays the request without hints, then with each hint tier, in sound-off and reduced-motion modes; one other team member plays cold. Record first-brew Dewdrops, fizzles, hint tier and confusion points.
5. **In-engine check:** build the request in Unity, verify the Resonance Ring preview matches the evaluator, the vignette references existing assets/beats and the Request Summary saves and reopens correctly.
6. **Rejection criteria:** unsolvable; no 3-Dewdrop solution; canonical/alternate mismatch; ingredient not available; hint contradicts the evaluator; more than 3 slots outside the finale; 4-slot or `Any` Temper outside the finale; duplicate required Essence; required+forbidden overlap; text over the two-line/78-character beat limit; guilt/urgency copy; a distractor that is unfair (for example an ingredient with the exact required Essence/Temper pair that is invalid for an unexplained hidden reason — no such hidden reason exists in this rule set); expected time outside 4–15 min without a recorded `DEC`.
7. **Production rate estimate:** first pass 2 request units per designer-week including beats, hints and one review (`ASM`); the launch set of 16 is already authored and validated in this package. Re-authoring all 16 from scratch at that rate is 8 designer-weeks (`ASM`).
8. **Versioning and rollback:** every request JSON and the ingredient list carry `schema_version`; content changes bump `content_revision` in the build manifest. A bad request is rolled back by restoring the previous JSON revision and save-compatible defaults; saves store `completed_request_ids`, `best_dewdrops`, `beat_seen` and `ingredient_ids` by stable ID, so a request can be temporarily disabled with a feature flag without corrupting saves. If a disabled request was the current chapter gate, the next unlocked request becomes available with a neutral toast.
9. **Release quality bar:** all 16 JSON files pass the validator; all 8 samples pass the human play check on keyboard/mouse and gamepad; all 40 beats have ≤2 lines ≤78 characters; every ingredient has an icon, a 512x512 bottle illustration, a story line and a gather vignette; every request has a Request Card, hint panel content, outcome vignette and Journal page; zero open P0/P1 content defects.

## 8. Post-launch content

**N/A — no live operations, events or paid content updates are in scope (`ASM-003`).** The launch story is complete (16 requests, both endings). An optional free post-launch backlog of three small "Echo Tales" content drops is listed in `release-legal.md` §2 as backlog only; none is required for launch and none may gate the launch story, endings or Journal completion.

## 9. Level acceptance criteria

- [x] Every level has an ID, tier, type, intended canonical solution, alternate where relevant, and 1–3 Dewdrop thresholds.
- [x] Every launch level passes the rule-engine validator (`tools/validate_content.py`: 16/16; canonical and alternate solutions verified as 3 Dewdrops). Unity replay is `HOLD` until a build exists.
- [x] The 8 fully specified samples cover Tutorial, Easy, Medium, Hard, Expert, Relax, Bonus and Finale.
- [x] Every hint tier exists and is consistent with the canonical solution.
- [x] The difficulty curve shows ramps and relief units.
- [x] No level requires a paid hint, purchase or currency; none exists.
- [x] Relax/Bonus/Echo requests have no fail state and gate nothing.
- [ ] Each level's target duration and 3-Drop first-brew rate are validated in playtest — **HOLD**; targets are `ASM`.
- [x] All content units are checked for solvability, soft locks and broken data at the data level; runtime soft-lock testing is in `test-notes.md` and `HOLD` until build.

**Compliance note:** No content unit uses timers, lives, energy, paid hints, consumables, loot, gambling, fake urgency or guilt. Every request has a validated canonical solution and the rule engine accepts any rule-consistent valid brew, every customer is treated kindly, and optional content never gates the main story or endings.
