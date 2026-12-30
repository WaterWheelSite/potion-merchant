# Narrative and World — Potion Merchant

Owner: `modules/narrative-and-world.md` · Version 1.0.0 · Source: user brief (`FACT-USER`) + DEC-005.
All story text is source-language English stored as localization keys; no line is more than 78 characters, no beat exceeds two lines, and every beat is skippable and replayable from the Journal.

## 1. Premise, role, tone and world rules

**Premise.** Milo, a young potion merchant, inherits **The Wayward Bottle**, a narrow apothecary on **Lantern Quay** — the seam where the human town of Hollowmere touches **The Between**, a realm made of shared experiences. Ordinary potions cannot help the people who knock: a forest that has forgotten how to grow, a man who cannot remember the boy who dreamed a paper boat, a frozen village, a giant who never laughed. Milo learns that ingredients are not herbs and minerals but **physical pieces of extraordinary experiences** — the first rain before it touched ground, dust from a sleeping moon's shadow, a dragon's last sigh, laughter left in theatre rafters.

**The mystery.** The shop belonged to **Orrin Vale, the First Merchant**, who created **The Original Essence** — a potion able to change the fundamental nature of reality and also erase memory, emotion and identity. He disappeared. In truth, Orrin is alive as the **Curator of the Quiet Archive**, preserving the Between's fragments in glass because he is afraid of losing what he loves. His protection is starving the realm: The Between fades whenever its inhabitants stop sharing experiences with one another. The very ingredients Milo gathers are pieces of that remaining life.

**The final challenge.** Milo recreates the Original Essence from the four Keepsakes — Bottle of First Rain, Moonlight Dust, Dragon's Last Sigh and Echo of Laughter — and chooses what kind of world deserves to exist. Both choices reject control: **The Open Spring** returns the stored experiences to the Heartspring for everyone; **The Many Hands** divides the Essence among four people who helped fill it so no single hand owns it. Orrin is not defeated; he is trusted with a smaller, living role at last.

**Player role.** Milo is a listener and maker, not a chosen one or a fighter. He has no combat, no weapon, no royal destiny. His authority comes from paying attention, and the final decision is shared with the people whose stories made the bottle full.

**Tone.** Warm, wistful, gently funny, hopeful; family-friendly 10+. Grief and loss are named kindly and never used for shock or guilt. No villain is humiliated; Orrin's fear is understood. No character begs, scolds, shames the player or threatens to disappear if the player stops playing.

**World rules (canon):**
1. The Between exists where people share experiences. It thins when experiences are hoarded or never shared.
2. An ingredient is a *fragment* of an extraordinary experience; it carries one **Essence** (what kind of experience it is) and one **Temper** (Cool, Warm or Bright — how it moves when shared).
3. Ingredients are non-consumable: the Essence Press keeps a living pinch, so fragments are not ripped out of the world. Gathering is listening and asking, never extraction by force.
4. The shop chooses a keeper who will help whoever knocks; the keeper does not own The Between.
5. The Original Essence can change reality but cannot make a person whole by force. It can erase as easily as it reveals; how it is shared is the final question.
6. Two endings are equally canonical. Neither is "true", "best", "secret" or default.

## 2. Cast

| Character ID | Name | Role / function | Want / flaw / change | Personality | Visual description | Signature behaviour | Signature sound |
|---|---|---|---|---|---|---|---|
| `CH-01` | Milo | Protagonist; young potion merchant and listener | Wants to be useful and prove he can run the shop; flaw: believes every problem has one correct potion he must find alone; change: learns the best remedy helps people share what they carry, and the final choice belongs with them | Earnest, observant, quietly funny, asks good questions | Early 20s, warm brown skin, dark wavy hair under a bottle-green cap, rolled cream sleeves, leather apron with too many pockets, amber eyes; carries the Listening Lens on a cord | Rolls a cork between his fingers while thinking; holds the lens up when listening | Soft cork pop + warm hum (`SFX-CH-001`) |
| `CH-02` | Brindle | Lantern-fox shop spirit; guide and companion | Wants to keep Milo and the shop safe; flaw: hides grief for Orrin behind jokes; change: speaks his thank-you and chooses to stay because he wants to | Dry, loyal, mischievous, secretly sentimental | Small fox made of cream moonlight and cinnamon-gold swirls, translucent tail tip, bottle-cap collar, ink-dark paws, star-shaped pupils | Tail curls around the nearest bottle; pretends not to be moved | Chiming purr + cork-click (`SFX-CH-002`) |
| `CH-03` | Willa | Last grovekeeper of the Withering Wood; Chapter 1 client and Echo client | Wants her forest to grow again; flaw: clings to the forest exactly as it was; change: plants a new seed and welcomes new shoots | Steady, plain-spoken, kind, dry humour | Tall woman in a bark-weave shawl over moss-green dress, silver-streaked braid, soil-dark gloves, a living twig crown with one green leaf | Touches bark before she speaks; smiles only after a shoot appears | Soft wood creak + leaf rustle (`SFX-CH-003`) |
| `CH-04` | Toby Ash | Retired clockmaker; Chapter 2 client (two requests) | Wants to remember the boy who had a paper-boat dream; flaw: thinks wonder belongs to children; change: folds paper boats with the neighbourhood children and finishes his sketchbook | Gentle, precise, playful once comfortable | 70s, round brass spectacles, grey moustache, knitted plum cardigan, ink-stained fingers, a pocket watch pinned to his lapel | Winds his watch when nervous; folds paper without looking | Watch tick + paper crease (`SFX-CH-004`) |
| `CH-05` | Nico | Young lamplighter of Frostmere; Chapter 3 client | Wants his frozen village to feel warm; flaw: thinks warmth is a bigger fire; change: learns warmth is people coming out to share soup | Bright, impatient, brave, talks in questions | 12 years old, round face, oversized ember-orange scarf, patched blue coat, lamp-lighter pole with a tiny pilot flame, snow boots | Hops from foot to foot when excited; cups his hands around small flames | Boots on snow + small bell (`SFX-CH-005`) |
| `CH-06` | Ember | Ancient dragon of Dragon's Rest; Chapter 3 client | Wants rest that still has a purpose; flaw: gives everything away until empty; change: learns to keep a pilot light and teach Nico to tend it | Slow, courteous, rumbling, fond of small things | Huge mossy-stone dragon curled in a cave, ember-lit cracks along her back, one golden eye, a chipped horn, warm orange glow beneath the chest | Sighs warm air that makes nearby cups steam | Deep warm hum + stone rumble (`SFX-CH-006`) |
| `CH-07` | Morrow | Lonely stone-and-moss giant of the Floating Isles; Chapter 3–4 client | Wants to know what laughter is for; flaw: hides because he thinks his size frightens people; change: laughs with the town at the festival and becomes bridge-keeper | Shy, literal, tender, unexpectedly funny | 4 metres tall, body of grey-blue river stone and moss, tiny wildflowers on one shoulder, large kind eyes, a rope ladder around one wrist like a bracelet | Covers his mouth when he smiles; pebbles bounce when he laughs | Low pebble-giggle + wind chime (`SFX-CH-007`) |
| `CH-08` | The Sleeping Moon | Celestial keeper of the Silverdream Observatory's Archive door | Wants to open the Archive door without fearing what Orrin hid; flaw: has held still for so long it forgot morning; change: wakes, greets morning and opens the door | Calm, ancient, gently wry | A huge soft crescent face in the observatory dome, moon-blue skin, silver lashes, one eye opening at a time, star-freckles across the cheek | Blinks slowly; shadow slides off like a blanket when waking | Low celestial hum + single bell (`SFX-CH-008`) |
| `CH-09` | Lark | Last understudy of the Gaiety Theatre; Chapter 4 client | Wants to take the bow she never got; flaw: believes she must disappear after being seen; change: takes her bow, then chooses to stay and teach theatre to the floating-isle children | Theatrical, shy offstage, luminous when seen | Young woman made of warm stage-light and dust motes, faded rose costume with gold trim, half-curtain veil, a single spotlight following her | Curtsies before speaking; covers her mouth when applauded | Curtain swish + soft applause (`SFX-CH-009`) |
| `CH-10` | Orrin Vale / The First Merchant | Legendary alchemist; founder of the shop and the Quiet Archive; final client | Wants to keep every precious experience safe forever; flaw: equates preserving with living and bottled his own goodbye; change: trusts living people to carry what he loves | Formal, weary, courteous, quietly grieving; never cruel | Older man in a long ink-blue archivist coat with brass bottle-vials along the collar, silver hair, tired amber eyes, one hand wrapped in glass-like bandages | Straightens a bottle label when he is afraid; signs letters with a tiny bottle mark | Glass clink + dry quill scratch (`SFX-CH-010`) |
| `CH-11` | Bram | Roof gargoyle of The Wayward Bottle; Chapter 1 client, comic relief | Wants one good sleep after a century on guard; flaw: thinks resting means being useless; change: sleeps, wakes for festivals and becomes the shop's self-appointed welcome committee | Grumpy, deadpan, soft-hearted | Squat stone gargoyle with a kettle-shaped head, mossy eyebrows, wings folded like an umbrella, tiny blanket tucked under one arm while asleep | Yawns like a creaky door; wags stone tail when pleased | Stone yawn + pebble scratch (`SFX-CH-011`) |

## 3. Story arc

| Arc ID | Beat(s) | Working title | What changes in the game world | Emotional purpose |
|---|---|---|---|---|
| `ARC-01` | `STB-001` | The shop that chose Milo | Hub base: dusty counter, one working alembic, dormant garden, empty Keepsake Cabinet | Wonder, invitation; the shop feels like a home with a secret |
| `ARC-02` | `STB-002`–`STB-007` | Chapter 1: The Rain That Never Landed | R1 Rain Garden wakes; Bram sleeps; first letter falls | Competence with a first impossible remedy; gentle humour; curiosity planted |
| `ARC-03` | `STB-008`–`STB-014` | Chapter 2: The Moon's Quiet Shadow | R2 Moon Loft Library opens; Archive stair revealed; second letter | Midpoint reframe: the missing First Merchant is not dead — he is "keeping" something |
| `ARC-04` | `STB-015`–`STB-021` | Chapter 3: The Ember Beneath the Mountain | R3 Ember Hearth Laboratory opens; Frostmere square and Dragon's Rest hearth become visitor vignettes; third letter points to the Gaiety | Warmth, rest and shared purpose; Morrow's first smile sets up the laughter arc |
| `ARC-05` | `STB-022`–`STB-026` | Chapter 4: The Theatre of Small Laughs | R4 Long Table & Map Room opens; Floating Isles bloom; Theatre festival; Quiet Archive opens | Joy shared aloud; Lark's bow; all four Keepsakes now in the cabinet |
| `ARC-06` | `STB-027`–`STB-029` | The Keeper of the Quiet Archive | Archive/Heartspring chamber; Orrin revealed; Original Essence brewed; two vessels set out | Climax: the mystery is answered, and the choice is handed to Milo and the people who helped |
| `ARC-07` | `STB-030`–`STB-032` | Two ways to share a world | Ending A (Open Spring) or Ending B (Many Hands); post-game shop with Between Window open | Closure, warmth, autonomy; no ending is "wrong" |

**Midpoint twist (≈50%, STB-014):** the second letter's handwriting matches the shop ledger, and the phrase "I am keeping what is precious" reframes every helpful letter as a confession. **Climax (STB-027–029):** Orrin is the Curator; the final brew uses all four mastered Essences and Keepsakes, and the last act is a relationship decision rather than a combat or puzzle check.

## 4. Story delivery table

Every row is exact final English source text. `Skippable?` = **Yes** for all rows. Beats are shown on `SCR-STORY-01` (generic dialogue overlay) unless another screen is named. Lines are separated by `<br>` and stored as `story.stb_###.line1` / `.line2` with speaker keys `story.speaker.<char>`.

| Story beat ID | Level or screen | Character / line | Exact text (max 2 short lines) | Skippable? | Emotional purpose | Difficulty pairing |
|---|---|---|---|---|---|---|
| `STB-001` | `SCR-HUB-01` (New Game prologue) | Brindle / Milo | Brindle: "You inherited a shop, a key, and a fox made of moonlight."<br>Milo: "And a letter that says: 'Help whoever knocks.'" | Yes | Wonder, invitation | Before any request; no mechanics |
| `STB-002` | `SCR-REQUEST-01` — LVL-01-01 | Willa | "My wood has forgotten how to grow."<br>"Could you bottle the first rain for it?" | Yes | First impossible request | Tutorial |
| `STB-003` | `SCR-RESULT-01` — LVL-01-01 | Willa | "Listen. A green shoot, right through the old grave-bark."<br>"It isn't the same forest. It's still ours." | Yes | Hopeful renewal | After Tutorial |
| `STB-004` | `SCR-REQUEST-01` — LVL-01-02 | Brindle | "I never thanked him for staying. Then he was gone."<br>"Can you brew a thank-you that finally leaves the mouth?" | Yes | Companion's hidden grief | Easy |
| `STB-005` | `SCR-RESULT-01` — LVL-01-02 | Brindle | "I wrote it down. Three words and one very smug fox."<br>"He'd have laughed at the spelling." | Yes | Gentle humour, trust | After Easy |
| `STB-006` | `SCR-REQUEST-01` — LVL-01-03 | Bram | "A hundred years on this roof. I would like one good sleep."<br>"Not silence, mind. A lullaby with a smile in it." | Yes | Comic warmth | Medium (forbidden note) |
| `STB-007` | `SCR-RESULT-02` — LVL-01-03 | Brindle | "A letter just fell out of his ear."<br>"Seal's old. It says: 'Find the moon's quiet shadow.'" | Yes | Mystery hook; chapter closure | Chapter 1 complete |
| `STB-008` | `SCR-EXP-01` — Chapter 2 arrival | Brindle | "The moon used to hum when the shop was busy."<br>"Now it keeps its shadow over a locked door." | Yes | Curiosity | Start of Chapter 2 |
| `STB-009` | `SCR-REQUEST-01` — LVL-02-01 | Toby | "I had a dream once, about a paper boat and a kitchen sea."<br>"I'd like to remember the boy who dreamed it." | Yes | Nostalgia, tenderness | Medium |
| `STB-010` | `SCR-RESULT-01` — LVL-02-01 | Toby | "It was yellow, the boat. And the kitchen smelled of toast."<br>"Funny. I don't need the dream back. I just needed him." | Yes | Acceptance, delight | After Medium |
| `STB-011` | `SCR-REQUEST-01` — LVL-02-02 | The Sleeping Moon | "I have kept the night so long, I forgot morning could be kind."<br>"Give me a voice and a spark, something bright to welcome it." | Yes | Ancient loneliness | Medium |
| `STB-012` | `SCR-RESULT-01` — LVL-02-02 | The Sleeping Moon | "Oh. There you are, morning."<br>"Door's open, little merchant. Try not to wake the whole sky." | Yes | Wry relief; progress | After Medium |
| `STB-013` | `SCR-REQUEST-01` — LVL-02-03 | Toby | "My old sketchbook ends on a blank page."<br>"Can you brew an ending that feels like home, not a trick?" | Yes | Creative courage | Hard |
| `STB-014` | `SCR-RESULT-02` — LVL-02-03 | Toby / Brindle | Toby: "The boat comes home. And the door is still open."<br>Brindle: "Another letter! Same hand as the ledger: 'I keep what is precious.'" | Yes | Midpoint reframe; mystery deepens | Chapter 2 complete |
| `STB-015` | `SCR-EXP-01` — Chapter 3 arrival | Nico | "Our village froze when the pass closed. The hearths are cold."<br>"They say a dragon lives up there. Do dragons give warm things?" | Yes | Urgency without panic; curiosity | Start of Chapter 3 |
| `STB-016` | `SCR-REQUEST-01` — LVL-03-01 | Nico | "Everyone is too cold to visit anyone. Even the soup freezes."<br>"Can you make the sky stop being so... shut?" | Yes | Childlike clarity | Medium |
| `STB-017` | `SCR-RESULT-01` — LVL-03-01 | Nico | "It's raining warm. People are opening doors!"<br>"Mum says bring the big pot. Warmth is people, isn't it?" | Yes | Communal joy | After Medium |
| `STB-018` | `SCR-REQUEST-01` — LVL-03-02 | Ember | "I gave my last sigh to melt the pass. Now I am only tired."<br>"Brew me a rest that still has a pilot light." | Yes | Generosity and fatigue | Hard (three Essences) |
| `STB-019` | `SCR-RESULT-01` — LVL-03-02 | Ember | "Ah. Warm enough to sleep. Bright enough to wake."<br>"Keep the hearth, Milo. I will teach the boy to tend it." | Yes | Rest with purpose | After Hard |
| `STB-020` | `SCR-REQUEST-01` — LVL-03-03 | Morrow | "I have heard laughing through the clouds. What is it for?"<br>"I would like to smile once, without frightening anyone." | Yes | Shy hope | Expert |
| `STB-021` | `SCR-RESULT-01` — LVL-03-03 | Morrow | "Oh. My face does that by itself."<br>"I think I would like to hear a real laugh next. A big one." | Yes | Delight; series setup | After Expert |
| `STB-022` | `SCR-EXP-01` — Chapter 4 arrival | Brindle | "The Gaiety Theatre. Orrin loved this place."<br>"Look—footprints in the dust. Small ones. Leading to the rafters." | Yes | Nostalgia, anticipation | Start of Chapter 4 |
| `STB-023` | `SCR-REQUEST-01` — LVL-04-01 | Morrow | "I came down to the old theatre. I want the whole laugh."<br>"The kind that makes other people laugh with you." | Yes | Longing for belonging | Expert (three Essences) |
| `STB-024` | `SCR-RESULT-01` — LVL-04-01 | Morrow | "HA! Did you hear that? The roof clapped!"<br>"The isles are blooming. I think they heard me too." | Yes | Shared joy; spectacle | After Expert |
| `STB-025` | `SCR-REQUEST-01` — LVL-04-02 | Lark | "I was the understudy. Then the lights went out before my bow."<br>"Could you find me a voice that still knows how to say 'here I am'?" | Yes | Unfinished moment | Hard |
| `STB-026` | `SCR-RESULT-01` — LVL-04-02 | Lark | "They're clapping. All those empty chairs."<br>"Thank you, Milo. I think I can leave the stage now—or stay and teach." | Yes | Recognition, choice | After Hard |
| `STB-027` | `SCR-REQUEST-01` — LVL-04-03 | Orrin | "I am Orrin Vale. I kept every precious thing safe in glass."<br>"I did not notice I was keeping it from living." | Yes | Revelation with empathy | Finale intro |
| `STB-028` | `SCR-CRAFT-01` — LVL-04-03 pre-choice | Orrin | "The four Keepsakes. The Original Essence."<br>"Brew it, Milo. And then tell me what kind of world deserves it." | Yes | Ceremony, gravity | Finale brew |
| `STB-029` | `SCR-STORY-05` — Finale choice | Orrin / Milo | Orrin: "One bottle. One choice. I will not make it for you."<br>Milo: "Then I'll ask the people who helped fill it." | Yes | Agency, humility | Before ending choice |
| `STB-030` | `SCR-STORY-06` — Ending A: The Open Spring | Milo | "We pour it into the Heartspring. Every kept memory goes home."<br>"The Between does not vanish. It opens." | Yes | Shared release | Ending A |
| `STB-031` | `SCR-STORY-06` — Ending B: The Many Hands | Milo | "We break the seal into four cups. No one carries it alone."<br>"The Between does not bow to one keeper. It learns from many." | Yes | Shared stewardship | Ending B |
| `STB-032` | `SCR-STORY-06` — Epilogue | Brindle / Milo | Brindle: "The shop's full again. Somebody's knocking."<br>Milo: "Good. Let's see what impossible thing they brought." | Yes | Warm closure; life goes on | Post-ending |
| `STB-033` | `SCR-REQUEST-01` — LVL-EX-01 | Willa | "A little cloud followed me home. It wants to know what a garden feels like."<br>"Can you make it rain somewhere soft?" | Yes | Gentle whimsy | Relax |
| `STB-034` | `SCR-RESULT-01` — LVL-EX-01 | Willa | "Oh, the petals tickle. It's staying a while."<br>"I'll call it the garden cloud. I think it likes that." | Yes | Cozy closure | After Relax |
| `STB-035` | `SCR-REQUEST-01` — LVL-EX-03 | The Old Well (narrator) | "People used to tell me secrets. Now I only hear my own echo."<br>"A voice that remembers being heard, and roots to hold it." | Yes | Loneliness of a place | Echo / Hard |
| `STB-036` | `SCR-RESULT-01` — LVL-EX-03 | Brindle | "It answered me back. Did you hear?"<br>"Go on, then. Tell it another." | Yes | Playful connection | After Echo |
| `STB-037` | `SCR-REQUEST-01` — LVL-EX-02 | Morrow | "The isles want a festival. Small things: kites, soup, bad songs."<br>"Something silly that still feels like home." | Yes | Playful belonging | Bonus |
| `STB-038` | `SCR-RESULT-01` — LVL-EX-02 | Morrow | "The lanterns are up! Even Bram brought a blanket."<br>"This is a very good kind of ordinary." | Yes | Communal warmth | After Bonus |
| `STB-039` | `SCR-REQUEST-01` — LVL-EX-04 | Orrin's Echo | "I wrote letters for years and never signed one."<br>"Help me find the words for a last page that is also a beginning." | Yes | Sincere repair | Echo / Expert |
| `STB-040` | `SCR-RESULT-01` — LVL-EX-04 | Orrin's Echo | "Dream, voice, and a little quiet. Yes. That sounds like a goodbye."<br>"Leave the page open. Someone may want to write beneath it." | Yes | Letting go with dignity | After Echo |

## 5. Mystery boxes

| Chapter / World | Mystery question | Planted at | Recalled at | Answered at |
|---|---|---|---|---|
| `CHP-01` — Lantern Quay & Whispering Verge | Who is sending the sealed letters, and why does the shop feel like it has been waiting? | `STB-007` (first letter falls from Bram's ear) | `STB-001` (Brindle avoids saying who kept the shop), `STB-004` ("him") | `STB-014` (same hand as the ledger), completed at `STB-027` (Orrin names himself) |
| `CHP-02` — Silverdream Observatory | Why does the Sleeping Moon hide its face behind its shadow? | `STB-008` (shadow over a locked door) | `STB-011` (held the night too long) | `STB-012` + `STB-014`: the Moon was holding the Archive door shut at Orrin's request; its morning call opens the door |
| `CHP-03` — Dragon's Rest & Frostmere | Why did the dragon give away her last sigh? | `STB-015` (Nico asks about the dragon) | `STB-018` (Ember is tired and empty) | `STB-019`: she gave it to melt the pass and keep Frostmere alive; she wants rest with a pilot light, not an ending |
| `CHP-04` — Gaiety Theatre & Floating Isles | What happened to the Gaiety Theatre's final act? | `STB-022` (small footprints in the dust) | `STB-025` (Lark missed her bow when the lights went out) | `STB-026` + `STB-027`: the last play was interrupted when Orrin sealed the Archive; Lark's bow reopens the stage to the Quiet Archive |

## 6. World visibly changes

| Milestone | Shop hub change (`AST-ENV-SHOP-R*`) | World / visitor change | Story beat |
|---|---|---|---|
| New Game | Base dusty counter, single alembic, dormant garden, empty Keepsake Cabinet | Lantern Quay is quiet; only Willa's request waits | `STB-001` |
| Chapter 1 complete | `R1` Rain Garden overlay: herb beds, rain barrel, resident garden cloud, brighter window; Bram asleep on the roof | Rain Garden grows; Brindle's note sits under the ledger | `STB-007`, `STB-034` |
| Chapter 2 complete | `R2` Moon Loft Library: tall shelves, brass telescope, moonbeam, floating recipe cards | Silverdream library visible through loft window; Archive stair glow | `STB-014` |
| Chapter 3 complete | `R3` Ember Hearth Laboratory: second glassware bench, warm hearth, bubbling alembics, dried herb strings | Frostmere soup pot and dragon hearth vignettes join the hub; Morrow's footprints lead to the theatre | `STB-021` |
| Chapter 4 complete | `R4` Long Table & Map Room: long communal table, chairs for visitors, map table with floating isles | Floating Isles bloom; festival lanterns if `LVL-EX-02` done; Quiet Archive doors open | `STB-026`, `STB-038` |
| Either ending | `R5` Between Window: a tall arched window showing both worlds side by side; Keepsake Cabinet now holds four small shared cups or an open spring (ending variant text) | Post-game visitors return; epilogue lines adapt to Echo Requests completed | `STB-030`–`STB-032` |

## 7. Dialogue, localization and state

- **Key format:** `story.stb_###.line1`, `story.stb_###.line2`, `story.speaker.ch_##`, `ui.*`, `request.lvl_xx_xx.title`, `request.lvl_xx_xx.text`, `hint.lvl_xx_xx.nudge|point|plan`, `journal.ing_###.description|story`. All user-facing strings live in localization tables; no story text is baked into images.
- **Display rules:** text-first, no voice-over; dialogue overlay `SCR-STORY-01` shows speaker name, portrait or sprite focus, two lines maximum, a visible **Skip** button from the first frame, an **Auto-advance** toggle default Off, and replay access from `SCR-JOURNAL-03`. Text reveal is instant when reduced motion is on; captions are the text itself. Non-verbal character sounds never carry meaning alone.
- **Narrative state variables (saved):** `beat_seen[STB-001..STB-040]` (bool), `beat_skipped[STB-001..STB-040]` (bool), `ending_flag` (`none | open_spring | many_hands`), `echo_completed[EX-01..EX-04]` (bool), `echo_shards[8]`, `prologue_complete`, `letter_seen[1..4]`, `festival_unlocked`, `epilogue_variant` (derived from ending_flag + echo_completed + festival_unlocked).
- **Choice consequences:** the final choice sets only `ending_flag`, ending illustration/theme, epilogue text variant and the `R5` window/cabinet variant. It never removes ingredients, recipes, seals, Echo pages, save slots or access to the other ending. After either ending, the Journal offers **Replay the Final Choice** from the pre-choice snapshot (`SYS-14`), and the other ending can be watched without replaying the brew. `LVL-EX-04` adds one extra letter to the epilogue and never gates either ending.
- **Continuity checks:** automated validation checks that every `STB` ID in `levels.md`/`data/requests` exists in this file, every beat has exactly two lines ≤78 characters, every `STB` maps to an existing screen/level, and no forbidden tone phrases ("you let them down", "last chance", "hurry", "don't lose", "only you can save") appear in story copy. Character IDs used as speakers are `CH-01`–`CH-11` plus `OBJ-008`/`OBJ-012` object speakers and `Narrator`; every character appears in `animation-audio.md` and the asset register.

## 8. Narrative acceptance criteria

- [x] Every character has a want, a flaw and a change (`CH-01`–`CH-11`).
- [x] Every beat maps to a level/screen, is skippable and has at most two short lines (checked in `validate_package.py`).
- [x] Each chapter's mystery box is planted, recalled and answered (section 5).
- [x] Story text is in localization keys, not baked into art.
- [x] Characters appear in animation and audio tables where used (`animation-audio.md`, `data/asset-register.csv`).
- [x] No guilt, shame, panic or scary content beyond the 10+ rating; Orrin is treated with empathy and both endings are warm.
- [x] The two endings are equal, unhurried and replayable; no default/timer/recommended option.

**Compliance note:** The story contains no purchase prompt, ad, social pressure, guilt notification or manipulative cliffhanger. Loss and grief are handled gently with hopeful closure; every beat can be skipped and replayed.
