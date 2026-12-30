# Art and Asset Pipeline — Potion Merchant

Owner: `modules/art-and-asset-pipeline.md` · Version 1.0.0 · Register: `data/asset-register.csv` (231 visual assets) · Prompts: `asset-engine.md`.
All visual assets are **2.5D** in the sense defined below: layered 2D painted side-view art with a soft 3D look; no runtime 3D meshes.

## 1. Art direction

**Visual pillars:** *a home between worlds* (shop as warm lantern against two skies), *experiences made tangible* (each ingredient is a small visible memory in glass), *soft depth you can almost touch* (rounded bevels, painted contact shadows, layered dioramas), *restoration you can see* (every chapter visibly wakes a room and a landscape), *kindness in the lines* (round shapes, open gestures, no harsh menace).

**Five reference adjectives:** handcrafted, luminous, wistful, cozy, storybook.

**Six reference images in words (mood board):**
1. A crooked glass apothecary on a cobbled quay at dusk, warm amber windows against ink-blue roofs, a crescent moon asleep above the chimney.
2. A copper alembic on an oak counter, violet-gold liquid bubbling with tiny suspended stars, corked bottles in soft rows behind it.
3. A pocket of silver rain falling from a tiny cloud onto rosemary in a copper planter, water beads catching top-left light.
4. A sleeping moon's crescent face in a brass telescope dome, one eye opening to a lavender dawn, star freckles across its cheek.
5. A velvet theatre seat filled with warm dust and a paper moon, a single spotlight holding a shy understudy mid-bow.
6. Four small hand-blown bottles on a linen table, each holding a different light — silver rain, violet dust, amber ember, golden laugh — with a child's hands reaching in.

**Palette mood:** ink-blue night and parchment daylight; teal as the shop's trust colour; amber as welcome and warmth; rose for theatre, friendship and clean-brew reward; plum for mystery and the Between; moss and moon-blue for growth and dreaming. Base gameplay screens use low-to-mid saturation so the reward-hit palette in `reward-map.md` reads as brighter.

**Shape language:** arches, round-bellied bottles, scalloped labels, kettle curves, leaf and bell silhouettes, soft asymmetric roofs; sharp points only on brambles, thorns and ink strokes. Characters have oversized readable heads/hands and rounded silhouettes; Morrow is built from soft river stones, not jagged rock. Forbidden states use a diagonal slash pattern + X notch, not red alone.

**Material language:** glass (transparent, glossy, top-left specular), copper/brass (warm, soft-edged highlights), oak and paper (matte, grainy), wool (soft diffuse), stone/moss (cool matte with warm bounce), light (painted glow, no blown-out white).

**Lighting:** one fixed top-left key light at **45 degrees** in every sprite, card, prop and UI element; cool teal/violet ambient rim on the right/bottom in night scenes; warm amber bounce near the shop hearth and alembic. Baked painted lighting plus optional URP 2D Light2D accents (never changing the direction). Soft drop shadows: offset **+4/+6 px**, blur **10 px**, ink `#1E2433` at **30%** for E1; **+6/+8 px**, blur **16 px**, 35% for E2; **+8/+10 px**, blur **20 px**, 40% for E3.

**Scale and camera relationship:** orthographic side-view stage at 1920x1080; play band sits between 28% and 72% of screen height; characters occupy 42–58% of screen height for humans (Milo, Willa, Toby, Lark, Orrin), 22–30% for Brindle/Bram, 60–80% for Ember/Morrow, 55% width for the Moon. Environment layers are 16:9 masters cropped/clamped to 16:10 and extended by parallax at 21:9. No perspective camera, no rotation, no free camera.

**Silhouette and readability:** every interactable has a distinct shape at 1280x720; Memory Traces glow with a soft halo and float 0.4–0.9 m above ground; Echo Shards are smaller but sparkle with a unique diamond-cut silhouette (not coin-like); ingredients on the shelf are recognisable by bottle silhouette + embossed Essence charm + Temper charm. No gameplay-critical element relies on colour alone.

**World visual progression:**
- **SITE-01 Lantern Quay & Whispering Verge:** grey cloud ceiling, drooping willows and dry well → parted clouds, silver rain, new shoots and wildflowers after Chapter 1; Rain Garden overlay in shop.
- **SITE-02 Silverdream Observatory:** indigo night, sleeping moon with shadow blanket, closed dome → lavender dawn, moon awake, open dome, moonflowers after Chapter 2; Moon Loft Library overlay.
- **SITE-03 Dragon's Rest & Frostmere:** frozen village, cold springs, dark cave hearth → warm rain, steaming springs, open shutters, shared soup pot after Chapter 3; Ember Hearth Laboratory overlay.
- **SITE-04 Gaiety Theatre & Floating Isles:** dusty marquee, empty chairs, grey isles → lit bulbs, blooming isles, warm ghost-light audience, paper moons, festival lanterns (if `LVL-EX-02`) after Chapter 4; Long Table & Map Room overlay.
- **SITE-05 Quiet Archive:** solemn violet-teal archive and still Heartspring → Ending A open spring light streams or Ending B four shared cups; shop gains the Between Window (`R5`).

**Content to avoid:** photorealism, grimdark horror, gore, weapons, scary teeth/claws, modern electronics, branded products, existing IP characters, sexualised characters, gambling/slot/coin imagery, urgency timers, realistic alcohol/drug imagery, text baked into art (except the approved logo), harsh flashing and pure black backgrounds.

## 2. Dimension and representation

- **Dimension:** 2.5D.
- **Representation:** 2D painted sprites/cards on layered 2D planes; characters and props are 2D art rendered with a soft 3D-like look (3-4 painted depth layers, not 3D meshes); UI is 2D soft-depth (bevel/extrusion layers) on UGUI Canvas. No runtime GLB/FBX, no skeletal rigs, no LOD meshes.
- **Camera:** orthographic side-view with four parallax layers (far 0.15, mid 0.4, near 0.8, foreground 1.2). No rotation or free camera. Occlusion is handled by sorting layers (`EnvFar` -100, `EnvMid` -50, `EnvMidOverlay` 20, `EnvNear` 0, `Props` 5, `Characters` 10, `VFX` 30, `EnvFg` 40, `EnvOverlay` 60); foreground layers are alpha-only along edges/bottom 12% so the play band is never covered.
- **2.5D look applies to:** every environment layer/overlay, character pose and animation sheet, ingredient bottle, prop, VFX atlas, store key art and all UI components.

## 3. 2.5D look system (reproducible values)

| Rule | Required specification (used by artists and repeated in every prompt) |
|---|---|
| Faux lighting | Fixed top-left **45°** key. Every object, card, bottle, prop and UI control draws a lit top-left edge highlight (cream/warm yellow at 55–75% opacity) and a shaded bottom-right edge (ink at 25–40%); no object is lit from the right unless it is an emissive light source. |
| Bevels and extrusion | UI: **8 px** bevel on cards/secondary controls/icon buttons, **10 px** on primary buttons, **12 px** on popups/modals; panels draw a 2 px top highlight `#FFF4DC` at 70%, side/edge shadow `#1E2433` at 30%, and a bottom lip 2 px darker than body. World props: 6–12 px painted bevel/rounding at master scale. |
| Layered depth | Every asset has **4 painted layers**: (1) soft drop-shadow/contact shadow, (2) body base gradient, (3) highlight/inner detail, (4) optional rim light. UI combines separate 9-slice frame + inner surface + shadow layer in the prefab. |
| Soft drop shadows | E1 +4/+6 px, blur 10 px, ink 30%; E2 +6/+8 px, blur 16 px, ink 35%; E3 +8/+10 px, blur 20 px, ink 40%. Shadows always fall down-right. No hard flat outline as the only depth cue. |
| Gradients and gloss | 2–3 stop vertical or diagonal gradients on every body; glass adds a soft top-left specular streak and a subtle inner glow; metal adds a narrow warm highlight band. Flat solid fill is allowed only on tiny particles (≤24 px) and 1–2 px icons. |
| Ink and outline | **4 px** ink `#1E2433` outline with rounded joins at 1080p; **2 px** darker inner contour for depth; High Contrast mode increases to 6 px (runtime override). No pure black. |
| Perspective cues | Cards/popups sit front-on with a slight top-face lift (top edge highlight 8–12% lighter) and 3–6° implied tilt on pressable buttons; no true 3D rotation. World props use 3/4 view and squash-perspective base ellipses. |
| Texture and material | Subtle paper grain (3–4% opacity) on backgrounds/paper; wood grain direction follows the plank; wool/felt gets soft diffuse edge fuzz; glass gets crisp speculars; stone gets mottled cool-warm patches. |
| Parallax and atmosphere | Every site: 4 layers (far/mid/near/foreground), factors **0.15 / 0.4 / 0.8 / 1.2**, Dormant and Restored states. Shop: 4 base layers + 5 restoration overlays. S05: 4 layers + 2 ending overlays. Each layer has an `ANM-AMB-*` loop. |
| Pressed / raised feel | Buttons appear raised by their bevel (8/10 px); on press the face translates down by the exact bevel height, shadow shrinks by 50%, highlight dims 20%; release springs back over 160–200 ms with 1.08 overshoot. |
| UI depth stack | E0 world (no shadow); E1 panels/cards/Journal (bevel 8, shadow +4/+6/10/30%); E2 popups/modals (bevel 12, shadow +6/+8/16/35%); E3 toasts (bevel 8, shadow +8/+10/20/40%). Screen-specific components never redefine these values. |
| Consistency guard | Every visual prompt in `asset-engine.md` repeats the five adjectives, fixed top-left light, 4 px ink outline, 3-4 layers, 2-3 stop gradient, soft shadow and the palette hex values; no prompt says "same style as previous" as its only style instruction. |
| Accessibility guard | Depth never carries meaning alone: state is repeated by shape, icon and text; shadows/glows never reduce text contrast below 4.5:1; reduced-motion removes parallax/ambient motion; no full-screen white flash and ≤3 flashes/s; High Contrast flattens gloss and strengthens outlines. |

**9-slice / composite UI build note:** a primary button = shadow layer (9-slice, +4/+6 blur 10, ink 30%) + body `AST-UI-001-default` (9-slice 32 px, bevel 10 px, top highlight 2 px `#FFF4DC` 70%, bottom lip `#16473F`) + content label/hint. Popup = E2 shadow 9-slice + `AST-UI-007-default` frame (48 px border) + inner surface; text is always runtime TMP. Motion uses `ANM-UI-*` (press travels 10/8 px).

## 4. Asset contract and inventory summary

Every row in `data/asset-register.csv` has: `asset_id, name, category, purpose, dimension, representation, format, size, pivot, import_settings, variants, licence, source, generation_prompt, acceptance_check, mesh, rig, lod, collision, materials_or_textures, slicing_or_atlas, sorting_or_occlusion, status`. 2D fields are populated; mesh/rig/lod/collision are `N/A — 2D art`. The full inventory:

| Family | Count | IDs / details | Contract notes |
|---|---|---|---|
| Environment layers & overlays | 47 | Shop 4 base (`AST-ENV-SHOP-FAR/MID/NEAR/FG`) + 5 overlays (`-R1`–`-R5`); SITE-01..04 each 4 layers × Dormant/Restored (`AST-ENV-S01..S04-{FAR,MID,NEAR,FG}-{D,R}`, 32); SITE-05 4 layers + `-HEART-A/B` (6) | 3840x2160 master, runtime 2560x1440, 16:9; far opaque; mid/near/fg alpha; pivots bottom-centre; PPU 100; BC7; sort layers + parallax in register |
| Characters | 43 | CH-01 Milo 8 poses; CH-02 Brindle 6; CH-03 Willa 3; CH-04 Toby 4; CH-05 Nico 3; CH-06 Ember 3; CH-07 Morrow 4; CH-08 Moon 3; CH-09 Lark 3; CH-10 Orrin 4; CH-11 Bram 2 | Transparent PNG, soft contact shadow, bottom-centre pivot, 1024x1280 humans, 768x768 Brindle/Bram, 1536x1024 Ember, 1280x1280 Morrow, 1536x768 Moon; readable at 256 px tall |
| Ingredients | 25 | `AST-ING-001`–`AST-ING-025` matching `ING-001`–`ING-025` | 512x512 PNG alpha; 3/4 bottle; Essence charm and Temper charm embossed; no text; 256 px runtime in shelf, 96 px min |
| Objects | 20 | `AST-OBJ-001` Alembic (idle/brewing/success/fizzle); `-002` Resonance Ring (base/active); `-003` Memory Trace (dormant/focusing/gathered); `-004` Echo Shard (glint/collected); `-005` Listening Lens (idle/raised); `-006` Keepsake Cabinet (0–4 filled); `-007` Old Well (quiet/answered) | State suffixes map 1:1 to `OBJ-*` in `mechanics.md`; pivot bottom-centre; PPU 100 |
| VFX atlases | 7 | `AST-VFX-001`–`AST-VFX-007` (mint, amber, rose, violet-gold, golden payoff, warm bloom, fizzle mist) | 512x512 4x4 particle atlases; 128 px cells; transparent; additive/alpha |
| UI and branding | 86 | `AST-UI-001` primary (5 states), `-002` secondary (5), `-003` icon (4), `-004` tab (4), `-005` slot (5), `-006` panel (2), `-007` popup (1), `-008` toggle (3), `-009` progress fill (1), `-010` request card (3), `-011` Dewdrop (3), `-012` Essence icons (8), `-013` Temper icons (3), `-014` nav icons (12), `-015` icon/logo/splash/menu (4), `-016` map nodes (6), `-017` tutorial hands (2), `-018` paper textures (2), `-019` slider (3), `-020` shelf card (4), `-021` chapter emblems (4), `-022` ending emblems (2) | 9-slice borders 32/40/48 px as specified; no baked labels except approved `AST-UI-015-logo` wordmark; 2.5D depth per elevation; state distinguishable by shape + value |
| Store/launch generated art | 3 | `AST-STORE-001` cover 1920x1080; `-002` capsule master 1232x706; `-003` trailer thumbnail 1280x720 | No baked text/logo; no misleading gameplay; real features shown |
| Fonts (source-only) | 2 | `AST-FONT-001` Fraunces; `AST-FONT-002` Nunito Sans | SIL OFL 1.1; licence proof recorded at download; no generated font |
| Real captures (source-only) | 7 | `AST-SHOT-001`–`006`, `AST-VIDEO-001` | Captured from final build at beta; not generated |
| **Total visual asset register rows** | **231** | 228 non-store + 3 store | **Generated prompt coverage PASS; zero missing** |

**Character pose reference:** Milo: idle, walk, listen, carry, mix, cheer, think, soft_sad. Brindle: idle, walk, point, cheer, sleep, surprised. Willa: idle, request, thank_you. Toby: idle, request, thank_you, dreamy. Nico: idle, request, thank_you. Ember: idle, request, restful. Morrow: idle, request, smile, laugh. Moon: sleeping, waking, morning. Lark: idle, request, bow. Orrin: archive_idle, letter_echo, regret, peaceful. Bram: awake, asleep. Animation sheets exist for Milo idle/walk, Brindle idle/walk, Morrow laugh, Moon waking; all other character motion is procedural over these pose sprites.

## 5. Asset production workflow

1. **Reuse search:** no shared art library was found in the accessible org (Gate 2); every visual asset is `NEW` and listed in `reuse-register.csv`. Generated candidates are not accepted until reviewed.
2. **Generate in batches from `asset-engine.md`:** run batches by family (environments; character poses; ingredients; objects/VFX; UI; sheets; store) using the exact prompts and style anchors. Keep a seed/version log per asset ID.
3. **Human review against acceptance check:** exact dimensions, alpha, palette hex, silhouette at minimum size, no baked text, character identity consistency, 2.5D light/bevel consistency, no off-model props or extra limbs. Reject/regenerate with a note; never ship an unreviewed candidate.
4. **Import and inspect in the real scene/camera:** check 16:9, 16:10 and 21:9 framing, layer alignment, parallax, contrast over text panels, URP 2D lights and mip shows. Approve only in-engine, never from generator output alone.
5. **Animate:** generate only the 13 sheets in `asset-engine.md` §2; map generated sheet frames to `ANM` IDs; procedural `ANM` rows use the static pose sprites. Verify loop seams and frame order.
6. **Record provenance and licence:** each asset row moves from "Specified — generated candidate" to "Approved"; record tool/provider/date/reviewer and AI-disclosure data in the licence register (`release-legal.md`). Generated content must follow the store's current AI-content disclosure policy (`POL` entry, verify current platform policy).
7. **Integrate and test:** add to the correct atlas/group, verify memory and draw calls, run visual QA in `test-notes.md` (`TC-ASSET-001`–`004`), then remove the corresponding `TEMP-ASSET` placeholder.
8. **Release strip:** zero `TEMP-ASSET` rows in a release candidate; the asset validator and manual spot check confirm it.

## 6. Budgets, atlases, compression and import standards

| Metric / rule | Target (`ASM` until measured on target hardware) |
|---|---|
| Environment atlas memory | ≤220 MB runtime texture memory for env layers (BC7, 2560x1440 runtime, per-site groups loaded one site + hub at a time) |
| Character/ingredient/object/VFX atlases | ≤60 MB combined; character sprites packed into CH_ATLAS 4096 max with 4 px padding; ING_ATLAS/OBJ_ATLAS 2048 max |
| UI atlas | ≤40 MB; UI_ATLAS 2048 max, 4 px padding, per-state sprites, no mipmaps, BC7 |
| Total texture budget | ≤320 MB runtime on Windows and Steam Deck; ≤550 MB peak during scene transitions with old + new site groups briefly loaded |
| Source masters | Kept outside the Unity project (or in a Git LFS/ignored `ArtSource/` folder): 3840x2160 PNG for env, layered PSD/KRA where edited, 2048 px+ for UI states; never overwritten by runtime import settings |
| Naming convention | `ast_<area>_<id>_<state>.png` (e.g., `ast_env_s01_far_d.png`, `ast_ui_001_pressed.png`, `ast_ch_007_laugh.png`, `ast_ing_013.png`, `ast_obj_006_cabinet_3.png`); sheets `anm_ch_001_idle.png`; audio `sfx_craft_001_v1.ogg`, `mus_004.ogg` |
| Import standard | Texture Type Sprite (2D and UI) except env cards (Sprite, Single); sRGB On; Alpha Is Transparency On; Filter Bilinear; PPU 100; Max Size per family; no mipmaps for UI/world sprites at 1080p (generate mipmaps for env cards if shimmer appears); Mesh Type Full Rect; Pivot per register; 9-slice border per register; Android/iOS ASTC not used at launch |
| Compression | BC7 high quality on Windows/Steam Deck (verify build); master PNG lossless; no crunch; no DXT1 for alpha art |
| Atlas policy | Group by screen/site; never atlas across unrelated UI states unless the atlas stays ≤2048; padding 4 px; addressable group unload releases its atlases |
| Store upload limits | Verify current Steam limits for capsule/screenshot sizes in `release-legal.md` (`POL`); source masters 1920x1080 minimum, no upscaled screenshots |
| Placeholder policy | Prototype placeholders `TEMP-ASSET-001`–`TEMP-ASSET-012` are solid-colour/shape greybox stand-ins (one per UI/character/ingredient/environment family) used only in the prototype; each carries a final-ID map; none may appear in beta or release. |
| Review evidence | Approved/rejected log per asset ID with date, reviewer, seed, defects found and fix; stored in the project tools folder, no personal data |

**Atlas plan:** `Group_Always` (hub base, overlays, UI, fonts, menu/splash, Brindle/Milo core poses); `Group_Site01..04` (each site's 8 env layers, trace/object sprites, site character poses); `Group_Archive` (S05 + ending overlays); `Group_Store` (store art, not in runtime). UI atlas separate from world atlases.
**Placeholder map:** `TEMP-ASSET-001` → `AST-UI-001`–`022` family; `TEMP-ASSET-002` → `AST-ENV-SHOP-*`; `TEMP-ASSET-003`–`006` → `AST-ENV-S01`–`S04` layers; `TEMP-ASSET-007` → `AST-ENV-S05-*`; `TEMP-ASSET-008` → `AST-CH-*`; `TEMP-ASSET-009` → `AST-ING-*`; `TEMP-ASSET-010` → `AST-OBJ-*`; `TEMP-ASSET-011` → `AST-VFX-*`; `TEMP-ASSET-012` → `AST-UI-015-*` + `AST-UI-016-*` branding/map. Prototype release notes record these as placeholders, not final assets.

## 7. Acceptance criteria

- [x] Art direction (pillars, 5 adjectives, 6 reference images, shape/material/lighting/silhouette rules, world progression, avoid list) is defined.
- [x] Every visual asset (231 register rows) has full contract fields and an acceptance check in `data/asset-register.csv`; 2D fields populated, 3D fields N/A.
- [x] Every 2.5D look rule (fixed 45° top-left light, bevels 8/10/12 px, 3-4 layers, soft shadows, gradients, 4 px ink outline, parallax 0.15/0.4/0.8/1.2, UI elevation E0–E3, consistency guard, accessibility guard) is numerically specified and used in prompts.
- [x] Every site has 4 layers × 2 states (32), shop has 4 base + 5 overlays, S05 has 4 layers + 2 ending overlays → 47 env outputs.
- [x] Naming, atlas, compression, import and memory standards are specified.
- [x] Every asset was checked against reuse (Gate 2): all visual assets are `NEW` with no project/library art evidence.
- [x] Every `TEMP-ASSET` has a replacement plan and none ships in release (release strip enforced by validator/checklist).
- [x] Reward colours reference `references/game-feel-and-reward.md` and `reward-map.md`; no reward colour is used as a resting background.
- [ ] Generated assets are human-reviewed and approved — **HOLD**; all rows are candidates until reviewed.

**Compliance note:** Art direction excludes gambling/slot/coin imagery, fake urgency, guilt-inducing character poses, sexualised or frightening content and existing IP. AI-generated candidates require review and disclosure per platform policy; no generated asset is claimed as final before human approval.
