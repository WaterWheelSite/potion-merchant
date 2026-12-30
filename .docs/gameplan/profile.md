# Game Profile — Potion Merchant: The Apothecary of Impossible Things

Schema: `schemas/game-profile.schema.json` (Gameplay Skill v3)
Version 1.0.0 · Gate 1 · 2026-12-30 · Status: **profile complete; Standard preset assumed (ASM-001)**

## Identity
- **Working title:** Potion Merchant — The Apothecary of Impossible Things
- **Slug:** `potion-merchant`
- **One-line concept:** A young potion merchant inherits a shop between worlds and brews impossible remedies from physical fragments of extraordinary experiences, uncovering why the realm of The Between is fading.
- **Source material / reference:** User brief "Potion Merchant — The Apothecary of Impossible Things" (`FACT-USER`, 2026-12-30). All names, systems, numbers and content beyond that brief are design proposals recorded as `DEC`/`ASM`.
- **Repository:** `https://github.com/WaterWheelSite/potion-merchant` (public, branch `main`).
- **Profile version:** 1.0.0

## Experience
- **Player fantasy:** You are Milo, the keeper of a strange little apothecary at the seam between the human world and The Between. You listen to people with impossible problems, gather living fragments of extraordinary experiences, and brew a small bottle that changes how someone can carry their life.
- **Player promise:** *"Every ingredient has a story. Every potion has a purpose. And sometimes, the smallest bottle can change an entire world."* (`FACT-USER`)
- **Core action:** In the shop, read a customer's Impossible Request, select 2–3 experience ingredients (or 4 Keepsakes in the finale), preview their Essence and Temper, and Decant a potion. In the 2.5D world, walk a short side-view location, Listen to ingredient traces, and carry their stories home.
- **Core rule (Resonance Crafting):** Every ingredient carries exactly one **Essence** (Rain, Dream, Root, Warmth, Mirth, Spark, Voice, Hush) and one **Temper** (Cool, Warm, Bright). A request lists required Essences, a required Temper, and optionally forbidden Essences. A brew is valid when the selected ingredients cover every required Essence, contain no forbidden Essence, and the potion's Temper — the majority Temper, with a tie decided by the Base slot — matches. Valid brews earn 1–3 Dewdrop seals: 1 = valid; 2 = valid with no extra Essence; 3 = valid, clean and using the fewest possible ingredients (2, 3 or 4). There is no fail state, no timer, no currency and no consumable loss.
- **Core loop:** Read the Request → choose ingredients into Base/Heart/(Finish) slots → watch the Resonance Ring preview Essences and Temper → Decant → watch the 2.5D reaction vignette → see the customer and shop change → record the recipe in the Journal → choose the next request, restore, or stop.
- **Win / fail / stopping conditions:** No fail state (`DEC-003`). Each request ends in a valid brew of 1–3 Dewdrops and a warm, skippable reaction vignette. Chapters unlock in order; the game ends with the ceremonial Original Essence brew and an equal two-ending choice (`DEC-011`). A session ends at any request summary, shop restoration, chapter card or Journal screen.
- **Session length (target):** 15–25 minutes = 2–3 requests plus shop time (`ASM-006`).
- **Full-game length (target):** 4–6 hours for the 12 main requests and 4 optional Echo Requests, including reading, excursions and optional revisits (`ASM-006`; structured main-path estimate is ≈3.5–4.5 hours plus optional Echoes and revisits — validate in playtest).
- **Intended emotional / cognitive experience:** Curiosity, quiet competence, empathy, aesthetic pleasure (bubbling glass, warm lamplight, tactile UI), and the "aha" of finding the minimal resonant pair behind a human story. Not targeted: urgency, competition, gambling-style reward, grinding, spending pressure.
- **Natural stopping point:** The Request Summary overlay after every Decant; the shop hub after any return; the Chapter Card after 3 main requests; the Journal at any time.

## Classification (keep axes separate)
- **Primary experience / genre:** adventure / narrative puzzle (crafting-driven mystery).
- **Secondary genre influences:** cozy crafting, point-and-click storybook exploration, collection.
- **Session model:** level session (request) grouped into chapter sittings; persistent shop hub.
- **Content structure:** 4 chapters × 3 main requests + 4 optional Echo Requests = 16 request units; 1 shop hub; 5 excursion locations.
- **Dimension:** **2.5D** — layered 2D painted side-view diorama (far/mid/near/foreground parallax) with soft 3D look and faux depth; no runtime 3D meshes (`ASM-007`, `DEC-007`).
- **Camera:** side-view perspective staging with layered parallax; fixed framing per location; no free camera, no camera rotation.
- **Art style and asset representation:** handcrafted storybook painterly 2D sprites and painted cards; hybrid "soft-3D" 2D look for props, characters and UI; ink outlines, warm top-left light, paper grain.
- **Interaction model:** hybrid — keyboard/mouse and gamepad; walk left/right, hold to Listen, pointer/keyboard ingredient selection, drag or click-to-place, buttons, hints, journal.
- **Narrative model:** character-led linear story with four chapter mystery boxes, an optional Echo-request vignette layer, and one final equal two-ending choice; text-first, no voice-over, every beat skippable.
- **Complexity:** layered — Essence coverage, Temper majority/tie by Base slot, forbidden notes, minimal clean recipes, Dewdrop mastery, optional Echo Requests.
- **Platform and input:** Windows 10/11 PC via Steam; Steam Deck Verified target; keyboard + mouse and gamepad; no mobile or web launch target (`ASM-002`).
- **Business model:** premium one-off; no ads, no IAP, no subscription, no live ops, no daily loop; optional opt-in analytics only (`ASM-003`, `ASM-013`).
- **Production scale / preset:** small team, small scale; **Standard** preset (`ASM-001`, default rule of the Skill).
- **Audience:** family-friendly, 10+ (ESRB E10+ / PEGI 7 target); reading age 10+; players who enjoy cozy storybook adventures, gentle puzzles and collecting (`ASM-004`).

## Audience and constraints
- **Intended audience / age band:** 10+ and general cozy-adventure audience; family-safe; no gore, horror, weapons, romance content beyond warm friendship, or gambling imagery.
- **Age / safety considerations:** grief, loss, loneliness and memory are handled gently and with hope; no guilt, shame, scolding or scary imagery; no ads, purchases, social features, UGC or external links. Children's data not collected; analytics opt-in and off by default.
- **Accessibility needs:** full keyboard-only and gamepad-only play; visible focus; 48 px-equivalent targets; text scale 100/125/150%; colourblind-safe palette and shape backups for Essence, Temper, Dewdrops and states; sound-off playthrough; reduced-motion mode; no more than 3 flashes/s; screen-reader labels and state announcements; independent music/SFX/haptics toggles.
- **Team / skills:** small team — designer/writer, Unity developer, 2D artist/UI designer, contract audio and QA (`ASM-016`).
- **Time / budget constraints:** 26-week target schedule from prototype to launch (`ASM-016`); budget assumptions are in `release-legal.md` and must be verified.
- **Technical constraints:** offline single-player; Unity 6 LTS URP 2D; deterministic pure C# crafting rules; local versioned saves; no runtime networking; no generative AI at runtime; generated assets require human review and licence/AI-disclosure checks.
- **Reuse opportunities:** no existing game code or art in the new repository (`FACT-PROJECT`, inspected 2026-12-30). The org's reusable Unity pipeline and Gameplay Skill are reused as process/tooling reference only; see `reuse-register.csv`.

## Player Needs Profile
- **Primary player types:** relaxed explorer, story collector, light puzzle solver.
- **Top three needs served:** **Curiosity** (what does this fragment remember, what is The Between, what was the Original Essence?), **Relatedness** (listening to customers and helping them feel understood), **Competence** (finding the clean minimal brew and earning 3 Dewdrops).
- **Secondary needs:** autonomy (many valid recipes, optional Echo Requests, no timers), aesthetic calm (bubbles, light, music), completion (Journal/collection).
- **Needs intentionally not targeted:** competitive status, urgency/FOMO, gambling-style variable reward, grinding, spending, social pressure.
- **Why this player chooses this game:** it offers a low-pressure, beautiful ritual — listen to a person, understand what they carry, make something small that helps — wrapped in a mystery about a fading world and a shop that remembers its first keeper.
- **Thank You Test sentence:** *"The player will be glad tomorrow that they played because they were listened to by a story that treated its characters kindly, they solved each impossible request with a fair idea of their own, and they could stop at any moment without losing anything or feeling pressured."*

## Experience Hypothesis (falsifiable)
> "For cozy-adventure players aged 10+ who enjoy storybook worlds and gentle deduction, Potion Merchant delivers the feeling of being a potion merchant who listens to impossible problems and solves them through carefully chosen fragments of experience, through Resonance Crafting (selecting 2–3 ingredients by Essence, Temper and forbidden notes) and short 2.5D gathering excursions, and succeeds if, in a prototype playtest with 5 target players, at least 4 of 5 understand the goal of the first two requests unaided, at least 4 of 5 can explain without prompting why a brew is valid or invalid, at least 4 of 5 want to play the next request, median enjoyment is at least 4/5, median perceived fairness is at least 4/5, and there are zero crashes or P0 blockers."

## Risks and unknowns
- **The one thing that must be fun:** the "aha" of translating a human story into an Essence/Temper recipe and finding the clean minimal pair — the crafting must feel like insight, not a lookup or a chore.
- **Largest design risk:** Resonance Crafting becomes a trivial checklist (the preview gives the answer away) or, conversely, an opaque guessing game. Mitigation: live coverage preview without minimality judging, structured hints, clear icon language, and prototype testing of first-brew 3-drop rates (`RSK-001`).
- **Largest technical risk:** keeping the domain deterministic, data-driven and testable across 16 requests, 25 ingredients, 3 Tempering slots, ties, forbiddens and a finale special case, while the 2.5D layered scenes run within PC/Steam Deck budgets (`RSK-002`, `RSK-006`).
- **Assumptions (`ASM-001`–`ASM-024`):** Standard preset, PC/Steam + Deck platform, premium one-off, 10+ audience, 16 request units, 3-ingredient cap with 4-Keepsake finale, layered 2D 2.5D look, English-only launch, opt-in analytics, handcrafted content, 26-week schedule and all numeric targets. Full table in `registers/assumptions.md`.
- **Open questions (`OQ-001`–`OQ-008`):** title/trademark clearance, exact Unity LTS patch and Steam Deck verification at build, font/audio licence confirmations, generated-asset disclosure review, final store copy/price, prototype test results, accessibility test with assistive technology, and release legal sign-off. Full table in `registers/open-questions.md`.

## Smallest prototype
- **Smallest prototype that tests the fun and the two risks:** a Unity 6 LTS greybox/2.5D placeholder prototype (2 build days, `ASM-016`) containing the shop hub, one excursion (`SITE-01` Whispering Verge), **LVL-01-01** (Tutorial: Willa / First Rain + Hearthseed), **LVL-01-02** (Easy: Brindle / Wellwish + Kindling Word) and one invalid-brew fizzle per request, with the full Resonance Ring UI, free 3-tier hints, pause/save and a text-only outcome vignette. All art/audio use `TEMP-ASSET` placeholders (`TEMP-ASSET-001`–`TEMP-ASSET-012`).
- **Success criteria:** Gate 4 pass test in `references/quality-gates-and-validation.md` — 5 target players, at least 4/5 understand the goal unaided, at least 4/5 can explain validity, at least 4/5 want to play more, median enjoyment ≥4/5, median fairness ≥4/5, zero crashes/P0 blockers. No numeric threshold is claimed as measured until the test is run.
- **Test method:** moderated 20–25 minute session per participant, talk-aloud, observation sheet without personal data, written/guardian consent for minors, task list and measures in `test-notes.md` §5.
- **Prototype result status:** **HOLD — awaiting prototype test results** (`OQ-006`). No build or playtest has been run in this repository yet.
