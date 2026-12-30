"""Asset, animation, audio and store specification data for Potion Merchant.

Everything in asset-engine.md, animation-audio.md and data/asset-register.csv is
emitted from this module by build_assets.py so IDs, counts and prompts stay in sync.
All generated visual/audio outputs are candidate assets requiring human review.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import content_spec  # noqa: E402

STYLE_ADJ = "handcrafted, luminous, wistful, cozy, storybook"
PALETTE = ("ink #1E2433, parchment #F6E7C9, parchment-deep #E8D3A8, teal #2F8F83, amber #E3A43B, "
           "rose #D97A86, plum #6D4E8C, moss #6F8E55, moon-blue #8FB8DE, peach #F2B78F, warm glow #FFD27A")
WORLD_AVOID = ("text, lettering, numerals, UI labels, gibberish glyphs, watermark, signature, existing IP characters, "
               "photorealism, 3D render look, gore, weapons, horror, gambling imagery, urgency or countdown imagery, "
               "cropped subject, extra limbs, duplicate objects, off-palette neon, jpeg artifacts, blur")
UI_AVOID = ("text, lettering, numerals, labels, glyphs, watermark, signature, existing IP characters, photorealism, "
            "gambling imagery, coin or slot-machine imagery, urgency or countdown imagery, flat unshaded rectangle, "
            "harsh black outline, off-palette neon, jpeg artifacts, blur, cropped corners")
LOGO_AVOID = ("misspelled wordmark, extra words, taglines, second logo, watermark, signature, existing IP characters, "
              "photorealism, 3D render look, busy background, cropped letters, off-palette neon, jpeg artifacts, blur")

STYLE_WORLD = ("2.5D soft-depth 2D game art (a 2D painted sprite card, not a 3D render); fixed top-left 45-degree light "
               "with a lit top-left highlight and shaded bottom-right; layered depth (soft drop shadow, gradient body, "
               "inner detail, optional rim light); 2-3 stop gradient; 4 px ink #1E2433 outline with rounded joins; "
               "subtle paper grain; family-friendly.")
STYLE_UI = ("2.5D soft-depth UI art (2D art, not a 3D render); fixed top-left 45-degree light; lit top-left highlight "
            "and shaded bottom-right; bevel/extrude height 8 px for cards and secondary controls, 10 px for primary "
            "buttons, 12 px for popups; 3-4 depth layers (soft drop shadow, gradient body, highlight, optional inner rim); "
            "soft drop shadow offset +4/+6 px, blur 10 px, 30% ink; 4 px ink #1E2433 outline; rounded joins; no flat "
            "unshaded final rectangle.")

ESSENCE_COLORS = {
    "Rain": "#4F9FD8", "Dream": "#8B7BD8", "Root": "#6F8E55", "Warmth": "#E08A3C",
    "Mirth": "#E86A9A", "Spark": "#F2C84B", "Voice": "#2FA7A0", "Hush": "#7C93A8",
}
ESSENCE_SHAPES = {
    "Rain": "teardrop", "Dream": "crescent moon", "Root": "spiral leaf", "Warmth": "rounded cup",
    "Mirth": "bell", "Spark": "four-point diamond", "Voice": "three sound rings", "Hush": "closed eye with feather",
}
TEMPER_COLORS = {"Cool": "#58A7C9", "Warm": "#E08A45", "Bright": "#F2C84B"}
TEMPER_SHAPES = {"Cool": "six-point snowflake", "Warm": "three wavy steam lines in a circle", "Bright": "eight-point sunburst"}


def clean(text):
    return " ".join(text.split())


def p_world(subject, purpose, composition, output, palette, state_look="", extra=""):
    return clean(
        f"{purpose}. Subject: {subject}. State look: {state_look}. Style: {STYLE_ADJ}; {STYLE_WORLD} "
        f"Palette: {palette}. Composition: {composition} Output: {output} Avoid: {WORLD_AVOID}. {extra}")


def p_ui(subject, purpose, composition, output, palette=None, extra=""):
    pal = palette or PALETTE
    return clean(
        f"{purpose}. Subject: {subject}. Style: {STYLE_ADJ}; {STYLE_UI} Palette: {pal}. "
        f"Composition: {composition} Output: {output} Avoid: {UI_AVOID}. {extra}")


# ---------------------------------------------------------------------------
# ENVIRONMENT (47 generated layers/overlays)
# ---------------------------------------------------------------------------
ENV = []


def env_add(aid, name, purpose, subject, state_look, palette, comp, output, used_in, acceptance, state, pivot, imp,
            slice_note, sorting, anim_id, category="Environment"):
    prompt = p_world(subject, purpose, comp, output, palette, state_look)
    ENV.append({
        "id": aid, "name": name, "category": category, "purpose": purpose, "dimension": "2.5D",
        "representation": "sprite", "format": "PNG (RGBA)" if "alpha" in output else "PNG (RGB)",
        "size": output, "pivot": pivot, "import_settings": imp, "variants": state, "licence": "Owned by project; AI-generated candidate, human review required",
        "source": "Generated via asset-engine prompt", "generation_prompt": prompt, "acceptance_check": acceptance,
        "mesh": "N/A — 2D art", "rig": "N/A", "lod": "N/A", "collision": "N/A", "materials_or_textures": "Painted 2D layers; URP 2D lights optional",
        "slicing_or_atlas": slice_note, "sorting_or_occlusion": sorting, "used_in": used_in, "anim_id": anim_id,
        "prompt": prompt, "avoid": WORLD_AVOID,
    })


SHOP_PAL = "ink #1E2433, parchment #F6E7C9, teal #2F8F83, amber #E3A43B, rose #D97A86, plum #6D4E8C, warm glow #FFD27A"
env_add("AST-ENV-SHOP-FAR", "Wayward Bottle — far back wall", "Hub/menu far background card", "the back wall of a narrow magical apothecary: round mullioned window with a dusk sky, tall dusty shelves of corked bottles, faded framed herb sketches, hanging copper pots near the ceiling", "Base state: dusty, quiet, one warm lamp pool; the round window shows Hollowmere's roofs and the faint shimmer of The Between beyond.", SHOP_PAL,
        "16:9 side-view interior, horizon-free, clear central wall area for ring window and shelves; keep edges seamless for slight camera drift; opaque.", "3840x2160 master PNG, runtime 2560x1440, 16:9, sRGB; opaque.", "SCR-HUB-01, SCR-MENU-01, SCR-MENU-02, SCR-JOURNAL-01..03",
        "Exact dimensions; palette check; no text; overlay areas align with SHOP-MID/NEAR/FG; readable at 1280x720; no baked UI.", "Base", "bottom-center", "PPU 100; Sprite (2D and UI); sRGB; Max Size 2048; no mipmaps; BC7 high quality", "Single full-card sprite; no 9-slice", "Sorting layer EnvFar, order -100; parallax factor 0.15", "ANM-AMB-001")
env_add("AST-ENV-SHOP-MID", "Wayward Bottle — alembic bench", "Hub/menu mid layer", "the central oak workbench with one copper alembic, a mortar and pestle, a small brass till, a dormant planter box, and a glass-fronted Keepsake Cabinet with four empty pedestals", "Base state: single bubbling alembic, clean but sparse bench, dry planter soil, empty cabinet.", SHOP_PAL,
        "16:9 side-view interior, bench and cabinet on the lower-middle band, alpha cut-out above; clear hotspot silhouettes at bench, cabinet and garden frame.", "3840x2160 master PNG, runtime 2560x1440, 16:9, transparent upper cut-out alpha.", "SCR-HUB-01, SCR-MENU-01",
        "Exact dimensions; alpha cut-out clean; bench/cabinet/garden align with SHOP-FAR and SHOP-NEAR; no text; readable at 1280x720.", "Base", "bottom-center", "PPU 100; Sprite (2D and UI); sRGB; Max Size 2048; no mipmaps; BC7 high quality", "Single cut-out sprite; no 9-slice", "Sorting layer EnvMid, order -50; parallax factor 0.4", "ANM-AMB-002")
env_add("AST-ENV-SHOP-NEAR", "Wayward Bottle — floor and counter", "Hub/menu near layer", "worn herringbone floorboards, the customer-side edge of the counter, three mismatched stools, a threadbare teal rug, and two hanging brass lamps", "Base state: warm lamp pools, dust in the air, quiet and inviting.", SHOP_PAL,
        "16:9 side-view interior, floor band along lower 38 percent, lamps near top corners, alpha cut-out for upper edges; keep centre walk area clear.", "3840x2160 master PNG, runtime 2560x1440, 16:9, transparent upper cut-out alpha.", "SCR-HUB-01, SCR-MENU-01",
        "Exact dimensions; clean alpha; lamps align with SHOP-FAR; no text; no hotspot obscured; readable at 1280x720.", "Base", "bottom-center", "PPU 100; Sprite (2D and UI); sRGB; Max Size 2048; no mipmaps; BC7 high quality", "Single cut-out sprite; no 9-slice", "Sorting layer EnvNear, order 0; parallax factor 0.8", "ANM-AMB-003")
env_add("AST-ENV-SHOP-FG", "Wayward Bottle — foreground herbs", "Hub/menu foreground overlay", "hanging dried herb bundles, a dusty bottle-mobile and soft floating dust motes only along the top and bottom 12 percent edges", "Base state: subdued parchment and teal silhouettes; never covers the central bench or Request Board area.", SHOP_PAL,
        "16:9 foreground frame, alpha everywhere except herb bundles at top corners and a low sill strip at the bottom 12 percent; central 70 percent fully transparent.", "3840x2160 master PNG, runtime 2560x1440, 16:9, transparent PNG.", "SCR-HUB-01, SCR-MENU-01",
        "Exact dimensions; centre 70 percent alpha; no text; does not cover hotspots; readable at 1280x720.", "Base", "bottom-center", "PPU 100; Sprite (2D and UI); sRGB; Max Size 2048; no mipmaps; BC7 high quality", "Single foreground sprite; no 9-slice", "Sorting layer EnvFg, order 40; parallax factor 1.2", "ANM-AMB-004")

REST_COLORS = ["teal #2F8F83, moss #6F8E55, amber #E3A43B, parchment #F6E7C9", "plum #6D4E8C, moon-blue #8FB8DE, amber #E3A43B, parchment #F6E7C9",
               "amber #E3A43B, rose #D97A86, ink #1E2433, warm glow #FFD27A", "rose #D97A86, teal #2F8F83, amber #E3A43B, peach #F2B78F", "moon-blue #8FB8DE, teal #2F8F83, amber #E3A43B, warm glow #FFD27A"]
rest_specs = [
    ("R1", "Rain Garden overlay", "a restored indoor rain garden: three timber planters of herbs and one bright new shoot, a copper rain barrel, a small resident cloud raining only over the rosemary, and dew-bright window light", "SCR-HUB-01 after Chapter 1", "ANM-AMB-005"),
    ("R2", "Moon Loft Library overlay", "a restored loft library: tall curved shelves of recipe books, a brass telescope pointing at the round window, a soft moonbeam, four floating recipe cards and a low reading rail", "SCR-HUB-01 after Chapter 2", "ANM-AMB-006"),
    ("R3", "Ember Hearth Laboratory overlay", "a restored alchemy laboratory: a small brick hearth with a steady amber fire, a second glassware bench with three bubbling alembics, copper piping, dried herb strings and chalk diagrams on slate", "SCR-HUB-01 after Chapter 3", "ANM-AMB-007"),
    ("R4", "Long Table and Map Room overlay", "a restored communal room: a long oak table with eight mismatched chairs, bowls and cups, a map table with tiny floating islands, lantern strings and pinned visitor notes", "SCR-HUB-01 after Chapter 4", "ANM-AMB-008"),
    ("R5", "Between Window overlay", "a tall arched window showing Hollowmere and The Between side by side, with a small cabinet of four shared brass cups and a warm spring-light glow beneath the sill", "SCR-HUB-01 after either ending", "ANM-AMB-009"),
]
for (rn, nm, subj, used, anim), pal in zip(rest_specs, REST_COLORS):
    env_add(f"AST-ENV-SHOP-{rn}", f"Wayward Bottle — {nm}", f"Shop restoration overlay {rn}", subj,
            "Restored state: warm, inhabited, gently glowing; overlays the base shop without hiding bench, cabinet, garden frame or UI hotspot silhouettes.", pal,
            "16:9 overlay aligned to the base hub framing; alpha background except the named restored elements; no central foreground overlap with hotspots.",
            "3840x2160 master PNG, runtime 2560x1440, 16:9, transparent PNG.", used,
            f"Exact dimensions; alpha cut-out; aligns with SHOP base layers; palette hex check; no text; readable at 1280x720; keeps hotspots clear.", "Restored overlay", "bottom-center",
            "PPU 100; Sprite (2D and UI); sRGB; Max Size 2048; no mipmaps; BC7 high quality", "Single overlay sprite; no 9-slice", "Sorting layer EnvMidOverlay, order 20; parallax factor 0.4", anim, category="Environment / restoration overlay")

SITE_DEFS = [
    {
        "key": "S01", "name": "Lantern Quay & Whispering Verge", "used": "SCR-EXP-01 SITE-01; SCR-MAP-01", "ch": "CHP-01",
        "palette": "ink #1E2433, teal #2F8F83, moss #6F8E55, parchment #F6E7C9, amber #E3A43B",
        "far": ("rolling cloud-orchard hills under a heavy grey cloud ceiling, a small lantern-lit quay far below, distant willow line",
                "clouds part into soft silver-blue, gentle rain threads, the lantern quay glows warm below, a pale rainbow arc"),
        "mid": ("the Withering Wood: drooping willows, grey drooping boughs, a tired old stump, no flowers, one dim lantern post",
                "the Withering Wood waking: fresh green shoots along branches, small white and amber blossoms, moss returning, two tiny birds, brighter lantern post"),
        "near": ("a stone path with the old well, a cloud-gathering platform with glass jars, a low wooden fence and puddles",
                 "the stone path with the old well full of clean water, wildflowers around the well, a Hearthseed sprout, puddles reflecting lantern light, jars on the platform holding pale rain"),
        "fg": ("foreground willow fronds and drifting grey mist along the top and bottom 12 percent edges",
               "foreground willow fronds with new small leaves and bright rain sparkles along the top and bottom 12 percent edges"),
    },
    {
        "key": "S02", "name": "Silverdream Observatory", "used": "SCR-EXP-01 SITE-02; SCR-MAP-01", "ch": "CHP-02",
        "palette": "ink #1E2433, plum #6D4E8C, moon-blue #8FB8DE, rose #D97A86, parchment #F6E7C9, amber #E3A43B",
        "far": ("deep indigo night sky, a soft cloud sea, a sleeping crescent moon with closed lashes and a shadow drawn across its face, scattered stars",
                "soft lavender dawn glow along the horizon, the crescent moon awake and gently smiling, fading stars, pink-gold cloud sea"),
        "mid": ("a spiral observatory tower with brass rings, dark library windows, a domed roof with a closed telescope slit and a hanging bell arch",
                "the observatory tower with warm lit windows, the dome open to the dawn, a bright brass telescope, a ringing bell arch, ribbons of morning light"),
        "near": ("a circular stone balcony with book pedestals, jars of captured comets, a brass bell stand, dry moonflowers and the closed Archive stair door",
                 "the circular balcony with open books, blooming silver-white moonflowers, glowing stair door, jars of comets catching dawn, scattered star charts"),
        "fg": ("balcony railing, drifting star dust and a thin veil of violet mist along the top and bottom 12 percent edges",
               "balcony railing, drifting pale petals and soft golden star motes along the top and bottom 12 percent edges"),
    },
    {
        "key": "S03", "name": "Dragon's Rest & Frostmere", "used": "SCR-EXP-01 SITE-03; SCR-MAP-01", "ch": "CHP-03",
        "palette": "ink #1E2433, plum #6D4E8C, amber #E3A43B, rose #D97A86, moss #6F8E55, warm glow #FFD27A",
        "far": ("a snowy mountain peak with a warm cave glow, a frozen village of Frostmere with dark windows below, grey-blue storm clouds",
                "the mountain peak with two warm hearth glows, Frostmere windows lit amber, soft warm-rain clouds releasing gentle silver rain, hearth smoke"),
        "mid": ("the Dragon's Rest cave mouth with icicles, hot-spring terraces gone cold, Frostmere's snow-buried roofs and a blocked mountain pass",
                "the cave mouth with steam curls, hot springs steaming, Frostmere's roofs clear of heavy snow, open shutters and a thin path through the pass"),
        "near": ("a cave path with an old forge wall, a frozen village well, snowdrifts, a cold empty square and a single unlit soup pot",
                 "the cave path with a glowing forge wall, the village well thawed, wet cobbles, a large soup pot steaming in the square and neighbours' footprints"),
        "fg": ("icicles and cold blue mist along the top and bottom 12 percent edges",
               "soft steam curls and warm raindrops along the top and bottom 12 percent edges"),
    },
    {
        "key": "S04", "name": "Gaiety Theatre & Floating Isles", "used": "SCR-EXP-01 SITE-04; SCR-MAP-01", "ch": "CHP-04",
        "palette": "ink #1E2433, rose #D97A86, plum #6D4E8C, amber #E3A43B, teal #2F8F83, peach #F2B78F",
        "far": ("floating islands with tumbling rocks and sleeping cloud banks, a distant tilted theatre roof, a grey-violet sky with no lanterns",
                "floating islands in bloom with hanging vines, a lifted theatre roof, strings of lanterns between isles, golden cloud banks and kites shaped like soup pots"),
        "mid": ("the abandoned Gaiety Theatre facade: dusty marquee with blank bulbs, faded rose curtains in broken windows, closed doors, a leaning sign frame",
                "the Gaiety Theatre facade: marquee bulbs glowing warm, doors open, blooming rose vines on the columns, paper moons in the windows, bunting between balconies"),
        "near": ("the theatre forecourt and open stage apron: dusty floorboards, a prop loft ladder, a bramble-covered chair, empty chairs and a torn playbill with no readable text",
                 "the theatre forecourt and stage apron: clean floorboards in a warm spotlight, the prop ladder garlanded, a bramble throne in bloom, seats filled with soft warm ghost-lights, paper moons and ribbons"),
        "fg": ("foreground velvet curtains and drifting dust along the top and bottom 12 percent edges",
               "foreground velvet curtains with gold trim and drifting confetti and laughter ribbons along the top and bottom 12 percent edges"),
    },
]

for sd in SITE_DEFS:
    for li, layer in enumerate(("far", "mid", "near", "fg")):
        for state_code, state_name, state_idx in (("D", "Dormant", 0), ("R", "Restored", 1)):
            subj = sd[layer][state_idx]
            layer_name = {"far": "far layer", "mid": "mid layer", "near": "near layer", "fg": "foreground layer"}[layer]
            alpha = layer in ("mid", "near", "fg")
            if layer == "far":
                output = "3840x2160 master PNG, runtime 2560x1440, 16:9, opaque, sRGB."
                comp = "16:9 side-view exterior, horizon in the upper third, a clear readable play band across the lower-middle with no characters; keep edges seamless for panning and ultrawide."
            elif layer == "fg":
                output = "3840x2160 master PNG, runtime 2560x1440, 16:9, transparent PNG (alpha edges and bottom 12 percent only)."
                comp = "16:9 foreground frame, alpha everywhere except the named elements along the top and bottom 12 percent; central 76 percent fully transparent so the play band is never covered."
            else:
                output = "3840x2160 master PNG, runtime 2560x1440, 16:9, transparent PNG (alpha cut-out)."
                comp = "16:9 side-view exterior; named layer occupies the lower or side band with clean alpha cut-out above; keep the central horizontal play band readable and free of characters."
            if state_name == "Dormant":
                look = "Dormant: quiet and diminished but never frightening; desaturated cool light, missing growth, unlit lamps, no people posing."
            else:
                look = "Restored: warm luminous growth and activity after the chapter's potion; no people posing, no UI, no text."
            aid = f"AST-ENV-{sd['key']}-{layer.upper()}-{state_code}"
            anim_idx = 10 + (int(sd["key"][1:]) - 1) * 8 + li * 2 + state_idx  # 10..41
            env_add(aid, f"{sd['name']} — {layer_name} — {state_name}", f"{sd['name']} {layer_name} ({state_name})", subj, look,
                    sd["palette"], comp, output, f"{sd['used']} {sd['ch']}",
                    f"Exact dimensions; {'alpha at edges/cut-outs' if alpha else 'no alpha holes'}; horizon/play band aligns with the site's other layers; palette hex check; no text; readable at 1280x720; {state_name} silhouette matches the other state layer-for-layer.",
                    state_name, "bottom-center", "PPU 100; Sprite (2D and UI); sRGB; Max Size 2048; no mipmaps; BC7 high quality", "Single full-width layer; no 9-slice",
                    f"Sorting layer Env{'Fg' if layer == 'fg' else layer.capitalize()}, order {40 if layer == 'fg' else {'far': -100, 'mid': -50, 'near': 0}[layer]}; parallax factor { {'far': 0.15, 'mid': 0.4, 'near': 0.8, 'fg': 1.2}[layer] }", f"ANM-AMB-{anim_idx:03d}")

S05_PAL = "ink #1E2433, plum #6D4E8C, teal #2F8F83, moon-blue #8FB8DE, amber #E3A43B, warm glow #FFD27A"
s05_layers = [
    ("FAR", "far layer", "a vast quiet archive cavern with towering shelves of glass bottles fading into blue-violet mist, floating labels with no readable text, and a distant ceiling of roots and stars", "full opaque", -100, 0.15, "far layer, horizon-free, shelves receding to a central vanishing area above the Heartspring; clear centre space for the pool glow; opaque."),
    ("MID", "mid layer", "the Heartspring pool at the centre of the archive: a still circular spring with four stone pedestals, glass alembic arches and a ring of softly glowing shelves", "alpha cut-out above the pool", -50, 0.4, "pool and four pedestals centred on the lower-middle band, clean alpha above; no characters."),
    ("NEAR", "near layer", "the archive floor with a ledger desk, an empty inkpot, two waiting vessels and a curved stone rail", "alpha cut-out along upper edges", 0, 0.8, "floor band along lower 38 percent with the ledger desk left of centre and vessels right; keep the centre path clear."),
    ("FG", "foreground layer", "drifting glass dust, two tall archway edges and a soft curtain of light along the top and bottom 12 percent edges", "alpha edges only", 40, 1.2, "foreground frame; central 76 percent fully transparent; never covers the pool or pedestals."),
]
for i, (key, lname, subj, alpha_text, order, par, comp) in enumerate(s05_layers):
    env_add(f"AST-ENV-S05-{key}", f"Quiet Archive — {lname}", f"Quiet Archive {lname}", subj,
            "Timeless, solemn but gentle; the Heartspring glows faintly; no people posing; no readable text.",
            S05_PAL, comp, f"3840x2160 master PNG, runtime 2560x1440, 16:9, {'opaque' if key == 'FAR' else 'transparent PNG (alpha cut-out)'}.", "SITE-05 finale; SCR-STORY-05, SCR-STORY-06",
            "Exact dimensions; alpha cut-out clean; aligns with the other Archive layers; palette hex check; no text; readable at 1280x720; pool/pedestals centred.",
            "Single state", "bottom-center", "PPU 100; Sprite (2D and UI); sRGB; Max Size 2048; no mipmaps; BC7 high quality", "Single full-width layer; no 9-slice",
            f"Sorting layer Env{'Fg' if key == 'FG' else key.capitalize()}, order {order}; parallax factor {par}", f"ANM-AMB-{42 + i:03d}")

env_add("AST-ENV-S05-HEART-A", "Quiet Archive — Open Spring overlay", "Ending A Heartspring overlay", "the Heartspring overflowing with branching streams of warm light that flow out through the archive arches toward many tiny distant doorways, golden-teal water, floating release motes", "Ending A 'The Open Spring': open, generous, warm; no people posing.",
        S05_PAL, "16:9 overlay aligned to the Heartspring pool and arches; alpha background except the light streams and pool glow; no text.", "3840x2160 master PNG, runtime 2560x1440, 16:9, transparent PNG.", "SCR-STORY-06 ending A, post-game hub variant text",
        "Exact dimensions; alpha cut-out; aligns with S05 pool; palette hex check; no text; readable at 1280x720.", "Ending A overlay", "bottom-center", "PPU 100; Sprite (2D and UI); sRGB; Max Size 2048; no mipmaps; BC7 high quality", "Single overlay; no 9-slice", "Sorting layer EnvOverlay, order 60; parallax factor 0.4", "ANM-AMB-046", category="Environment / ending overlay")
env_add("AST-ENV-S05-HEART-B", "Quiet Archive — Many Hands overlay", "Ending B Heartspring overlay", "four brass cups on the four pedestals, each connected by a golden thread of light to a distant doorway, the Heartspring still and bright between them, small hand-shaped light motes rising", "Ending B 'The Many Hands': shared, steady, warm; no people posing.",
        S05_PAL, "16:9 overlay aligned to the four pedestals; alpha background except cups, threads and pool glow; no text.", "3840x2160 master PNG, runtime 2560x1440, 16:9, transparent PNG.", "SCR-STORY-06 ending B, post-game hub variant text",
        "Exact dimensions; alpha cut-out; aligns with S05 pedestals; palette hex check; no text; readable at 1280x720.", "Ending B overlay", "bottom-center", "PPU 100; Sprite (2D and UI); sRGB; Max Size 2048; no mipmaps; BC7 high quality", "Single overlay; no 9-slice", "Sorting layer EnvOverlay, order 60; parallax factor 0.4", "ANM-AMB-047", category="Environment / ending overlay")

# ---------------------------------------------------------------------------
# CHARACTERS (43 generated pose sprites)
# ---------------------------------------------------------------------------
CHARS = []


def char_add(cid, cname, identity, poses, target_spec, sfx_id, used_in):
    for i, (pose, desc, extra_used) in enumerate(poses):
        aid = f"AST-CH-{int(cid.split('-')[1]):03d}-{pose}"
        purpose = f"{cname} character sprite — {pose.replace('_', ' ')} pose"
        comp = ("Single full-body character on transparent background, 3/4 side view facing slightly right, centred with 8 percent margin, "
                f"grounded with a soft contact shadow. Pose: {desc}. Keep the silhouette readable at 1280x720 and in a 512 px dialogue portrait crop.")
        prompt = p_world(f"{cname}: {identity}. Pose: {desc}", purpose, comp,
                         f"{target_spec}, transparent PNG, sRGB, pivot bottom-center.", PALETTE, "", "This is a 2D sprite with a soft 3D-like rendered look, not a 3D mesh render.")
        CHARS.append({
            "id": aid, "char_id": cid, "name": f"{cname} — {pose.replace('_', ' ').title()}", "category": "Character", "purpose": purpose,
            "dimension": "2.5D", "representation": "rendered_sprite", "format": "PNG (RGBA)", "size": target_spec, "pivot": "bottom-center",
            "import_settings": "PPU 100; Sprite (2D and UI); sRGB; Max Size 2048; no mipmaps; BC7 high quality", "variants": pose,
            "licence": "Owned by project; AI-generated candidate, human review required", "source": "Generated via asset-engine prompt",
            "generation_prompt": prompt, "acceptance_check": f"Exact dimensions; transparent corners; silhouette readable at 256 px tall; identity tokens match {cname}; contact shadow soft; no text; no extra limbs; eyes and hands correct.",
            "mesh": "N/A — 2D art", "rig": "N/A", "lod": "N/A", "collision": "N/A", "materials_or_textures": "Painted sprite",
            "slicing_or_atlas": "Single sprite; atlas CH_<id> max 4096 with 4 px padding when packed", "sorting_or_occlusion": "Sorting layer Characters, order 10; portrait crop uses the head-and-shoulders region",
            "used_in": f"{used_in}; {extra_used}", "anim_id": "", "prompt": prompt, "avoid": WORLD_AVOID, "sfx_id": sfx_id,
        })


char_add("CH-01", "Milo",
         "early 20s warm brown skin, dark wavy hair under a bottle-green cap, rolled cream sleeves, leather apron with too many pockets, amber eyes, Listening Lens on a cord, warm and earnest, a small cork in one hand when thinking",
         [("idle", "relaxed standing idle, hands near apron pockets, small friendly smile", "hub, dialogue"),
          ("walk", "mid-step walking pose, arms swinging naturally, apron pocket bouncing", "excursion walk sheet"),
          ("listen", "holding the brass Listening Lens up at eye level, head tilted, attentive", "excursion listen"),
          ("carry", "cradling a corked glowing bottle carefully in both hands", "gather ingredient"),
          ("mix", "stirring a small alembic with a glass rod, focused and pleased", "crafting"),
          ("cheer", "bright open-mouthed cheer, one fist raised, cap bouncing", "request outcome"),
          ("think", "chin resting on one hand, eyes looking up and to the side, thinking", "hint panel, request card"),
          ("soft_sad", "gentle empathetic expression, eyebrows tilted, hands loose, not distressed", "tender story beats")],
         "1024x1280 master PNG, runtime 512x640", "SFX-CH-001", "SCR-HUB-01, SCR-CRAFT-01, SCR-EXP-01, SCR-STORY-01")
char_add("CH-02", "Brindle",
         "small lantern-fox made of cream moonlight and cinnamon-gold swirls, translucent glowing tail tip, bottle-cap collar, ink-dark paws, star-shaped pupils, dry loyal expression",
         [("idle", "sitting upright with tail curled around a small bottle, half-lidded knowing look", "hub, dialogue"),
          ("walk", "light trotting pose with tail streaming, paws barely touching the ground", "excursion walk sheet"),
          ("point", "one front paw raised, pointing to the side with an instructive smirk", "hints"),
          ("cheer", "playful hop, tail flared, mouth open in a small proud grin", "request outcome"),
          ("sleep", "curled into a glowing crescent, nose under tail, content", "hub idle, chapter cards"),
          ("surprised", "ears up, tail rigid, eyes wide and round, slightly lifted off the ground", "surprise beats")],
         "768x768 master PNG, runtime 384x384", "SFX-CH-002", "SCR-HUB-01, SCR-CRAFT-01, SCR-EXP-01, SCR-STORY-01")
char_add("CH-03", "Willa",
         "tall woman in a bark-weave shawl over a moss-green dress, silver-streaked braid, soil-dark gloves, living twig crown with one green leaf, steady kind face, mid-40s",
         [("idle", "standing calm with gloved hands folded, a patient half-smile", "request card, outcome"),
          ("request", "one hand resting on a hanging branch, asking earnestly, eyes warm", "request intro"),
          ("thank_you", "hands cupped around a tiny green shoot, eyes bright with happy tears", "request outcome")],
         "1024x1280 master PNG, runtime 512x640", "SFX-CH-003", "SCR-REQUEST-01, SCR-RESULT-01, SCR-HUB-01 postgame")
char_add("CH-04", "Toby Ash",
         "man in his 70s, round brass spectacles, grey moustache, knitted plum cardigan, ink-stained fingers, pocket watch pinned to a lapel, gentle and precise",
         [("idle", "standing politely with hands clasped, mild expectant smile", "request card"),
          ("request", "holding up a small blank sketchbook, hopeful and a little shy", "request intro"),
          ("thank_you", "holding a folded paper boat in both palms, delighted, glasses glinting", "request outcome"),
          ("dreamy", "gazing up and away with a soft wondering smile, one hand on his watch", "dreamy beats")],
         "1024x1280 master PNG, runtime 512x640", "SFX-CH-004", "SCR-REQUEST-01, SCR-RESULT-01, SCR-HUB-01 postgame")
char_add("CH-05", "Nico",
         "12-year-old lamplighter with a round face, oversized ember-orange scarf, patched blue coat, snow boots and a short lamplighter pole with a tiny pilot flame",
         [("idle", "standing with the lamp pole upright, bouncing slightly on his toes", "request card"),
          ("request", "holding both hands toward the viewer as if asking for warmth, scarf trailing", "request intro"),
          ("thank_you", "jumping with one arm up, scarf flying, huge grin", "request outcome")],
         "1024x1280 master PNG, runtime 512x640", "SFX-CH-005", "SCR-REQUEST-01, SCR-RESULT-01, SCR-HUB-01 postgame")
char_add("CH-06", "Ember",
         "huge gentle dragon with mossy-stone scales, ember-lit cracks along her back, one golden eye, a chipped horn, warm orange glow beneath the chest, curled low and courteous",
         [("idle", "curled comfortably in her cave, head resting on foreclaws, one eye open", "request card, hub vignette"),
          ("request", "head lifted, speaking politely, small steam curls at the nostrils", "request intro"),
          ("restful", "coiled around a small glowing hearth, eyes closed, peaceful", "request outcome")],
         "1536x1024 master PNG, runtime 768x512", "SFX-CH-006", "SCR-REQUEST-01, SCR-RESULT-01, SCR-HUB-01 postgame")
char_add("CH-07", "Morrow",
         "four-metre gentle giant of grey-blue river stone and moss, tiny wildflowers on one shoulder, large kind eyes, rope ladder looped around one wrist like a bracelet",
         [("idle", "standing shyly with shoulders hunched, hands behind his back, flowers trembling", "request card"),
          ("request", "kneeling to be closer to the viewer, one hand open, asking softly", "request intro"),
          ("smile", "a shy first smile, one corner of his mouth lifting, eyes bright, shoulders relaxing", "request outcome"),
          ("laugh", "head thrown back in a huge joyful laugh, pebbles bouncing off his shoulders, wildflowers shaking, mouth open in delight", "request outcome, festival")],
         "1280x1280 master PNG, runtime 640x640", "SFX-CH-007", "SCR-REQUEST-01, SCR-RESULT-01, SCR-HUB-01 postgame")
char_add("CH-08", "The Sleeping Moon",
         "huge soft crescent moon face in the observatory dome, moon-blue skin, silver lashes, star freckles, serene and gently wry",
         [("sleeping", "eyes closed, a soft shadow drawn across the lower face like a blanket, slow serene breathing", "request setup"),
          ("waking", "one silver eye opening, then the other, shadow slipping away, a small surprised smile", "request outcome"),
          ("morning", "fully awake, warm dawn light on the crescent, relaxed wry smile", "post-chapter observatory")],
         "1536x768 master PNG, runtime 768x384", "SFX-CH-008", "SCR-REQUEST-01, SCR-RESULT-01, SCR-EXP-01 SITE-02")
char_add("CH-09", "Lark",
         "young woman made of warm stage-light and dust motes, faded rose costume with gold trim, half-curtain veil, single spotlight following her, theatrical and shy",
         [("idle", "standing in a soft spotlight with hands folded, a little nervous, luminous", "request card"),
          ("request", "one hand over her heart, the other lifted as if about to speak a line", "request intro"),
          ("bow", "deep graceful stage bow, arms sweeping, spotlight bright on her, dust motes swirling", "request outcome")],
         "1024x1280 master PNG, runtime 512x640", "SFX-CH-009", "SCR-REQUEST-01, SCR-RESULT-01, SCR-EXP-01 SITE-04")
char_add("CH-10", "Orrin Vale",
         "older man in a long ink-blue archivist coat with brass bottle-vials along the collar, silver hair, tired amber eyes, one hand wrapped in glass-like bandages, formal and weary",
         [("archive_idle", "standing straight in the Quiet Archive, hands clasped, guarded and formal", "finale request"),
          ("letter_echo", "semi-transparent memory echo standing beside a floating letter, quill in hand, gentle", "letters, echo request"),
          ("regret", "looking down at an open palm, shoulders heavy, sorrowful but not frightening", "finale reveal"),
          ("peaceful", "small relieved smile, shoulders lowered, bottle-vials no longer glowing", "ending, epilogue")],
         "1024x1280 master PNG, runtime 512x640", "SFX-CH-010", "SCR-REQUEST-01, SCR-RESULT-01, SCR-STORY-05, SCR-STORY-06")
char_add("CH-11", "Bram",
         "squat stone gargoyle with a kettle-shaped head, mossy eyebrows, folded umbrella-like wings, tiny blanket under one arm when asleep, deadpan and soft-hearted",
         [("awake", "perched on the roof edge, chin on stone fists, heavy-lidded grumpy stare", "request card"),
          ("asleep", "curled up with the tiny blanket, mouth slightly open in a stone yawn, wings folded like an umbrella, content", "post-request hub")],
         "768x768 master PNG, runtime 384x384", "SFX-CH-011", "SCR-REQUEST-01, SCR-HUB-01 roof")

# ---------------------------------------------------------------------------
# INGREDIENTS (25 generated bottle illustrations)
# ---------------------------------------------------------------------------
INGREDIENTS_ASSETS = []
for ing in content_spec.INGREDIENTS:
    ess_col = ESSENCE_COLORS[ing["essence"]]
    ess_shape = ESSENCE_SHAPES[ing["essence"]]
    tmp_col = TEMPER_COLORS[ing["temper"]]
    tmp_shape = TEMPER_SHAPES[ing["temper"]]
    aid = f"AST-ING-{ing['id'].split('-')[1]}"
    subject = (f"one magical apothecary ingredient bottle floating upright: {ing['bottle_form']}. It carries the {ing['essence']} Essence "
               f"({ess_shape}, {ess_col}) and {ing['temper']} Temper ({tmp_shape}, {tmp_col}); include a small embossed bottle charm with that Essence "
               f"shape and a second tiny charm with that Temper shape, no lettering.")
    purpose = f"Ingredient bottle illustration for {ing['id']} {ing['name']}"
    comp = "Single centred bottle on transparent background, 3/4 front view, 8 percent margin, soft contact shadow, readable at 96 px and 512 px; no shelf, no label text."
    prompt = p_world(subject, purpose, comp, "512x512 PNG with alpha, sRGB, pivot centre.", f"{ess_col}, {tmp_col}, {PALETTE}", "", f"Story mood: {ing['story']}")
    INGREDIENTS_ASSETS.append({
        "id": aid, "name": ing["name"], "category": "Ingredient", "purpose": purpose, "dimension": "2.5D", "representation": "rendered_sprite",
        "format": "PNG (RGBA)", "size": "512x512 px, runtime 256x256", "pivot": "centre", "import_settings": "PPU 100; Sprite (2D and UI); sRGB; Max Size 512; no mipmaps; BC7 high quality",
        "variants": f"{ing['essence']} / {ing['temper']} / potency {ing['potency']}", "licence": "Owned by project; AI-generated candidate, human review required",
        "source": "Generated via asset-engine prompt", "generation_prompt": prompt,
        "acceptance_check": f"Exact 512x512 alpha; bottle reads at 96 px; Essence charm = {ess_shape} in {ess_col}; Temper charm = {tmp_shape} in {tmp_col}; no text; no extra bottles.",
        "mesh": "N/A — 2D art", "rig": "N/A", "lod": "N/A", "collision": "N/A", "materials_or_textures": "Painted sprite with glass highlights",
        "slicing_or_atlas": "Atlas ING_ATLAS max 2048, 4 px padding, 25 cells", "sorting_or_occlusion": "UI/shelf layer; world gathering uses the same illustration as a floating pickup",
        "used_in": f"SCR-CRAFT-01 shelf, SCR-JOURNAL-02, {ing['id']} trace at {ing['site']}", "anim_id": "", "prompt": prompt, "avoid": WORLD_AVOID,
    })

# ---------------------------------------------------------------------------
# OBJECTS (20 generated world prop/VFX-free object files)
# ---------------------------------------------------------------------------
OBJECTS = []


def obj_add(aid, oid, name, purpose, subject, comp, output, used_in, acceptance, state):
    prompt = p_world(subject, purpose, comp, output, PALETTE, "", "")
    OBJECTS.append({"id": aid, "obj_id": oid, "name": name, "category": "Gameplay object", "purpose": purpose, "dimension": "2.5D",
                    "representation": "rendered_sprite", "format": "PNG (RGBA)", "size": output, "pivot": "bottom-center", "import_settings": "PPU 100; Sprite (2D and UI); sRGB; Max Size 1024; no mipmaps; BC7 high quality",
                    "variants": state, "licence": "Owned by project; AI-generated candidate, human review required", "source": "Generated via asset-engine prompt",
                    "generation_prompt": prompt, "acceptance_check": acceptance, "mesh": "N/A — 2D art", "rig": "N/A", "lod": "N/A", "collision": "N/A",
                    "materials_or_textures": "Painted sprite with glass, brass, stone or paper highlights", "slicing_or_atlas": "Single sprite; atlas OBJ_ATLAS max 2048 with 4 px padding",
                    "sorting_or_occlusion": "Sorting layer Props, order 5; foreground VFX order 30", "used_in": used_in, "anim_id": "", "prompt": prompt, "avoid": WORLD_AVOID})

obj_add("AST-OBJ-001-idle", "OBJ-005", "Alembic — idle", "Crafting alembic idle sprite", "the shop's copper-and-glass alembic on a three-legged stand, two looping glass necks, round belly with pale teal liquid, small brass pressure dial with no numerals, soft bubble highlights", "centred object, 3/4 side view, transparent background, 8 percent margin.", "1024x1024 PNG", "SCR-CRAFT-01", "Exact 1024x1024 alpha; glass highlights top-left; no text/numerals; readable at 256 px.", "Idle")
obj_add("AST-OBJ-001-brewing", "OBJ-005", "Alembic — brewing", "Crafting alembic brewing loop sprite", "the same copper-and-glass alembic with brighter bubbling teal-amber liquid, rising glass bubbles, warm glow inside the belly and a soft steam curl from the spout", "same framing and silhouette as idle; brighter inner glow; transparent background.", "1024x1024 PNG", "SCR-CRAFT-01, ANM-CRAFT-004", "Silhouette matches idle; glow not blown out; no text; readable at 256 px.", "Brewing")
obj_add("AST-OBJ-001-success", "OBJ-005", "Alembic — success", "Crafting alembic success sprite", "the same alembic glowing warm gold and violet from within, a neat ribbon of light rising from the spout, small star glints, joyful but not explosive", "same framing; gold-violet inner light; transparent background.", "1024x1024 PNG", "SCR-CRAFT-01, ANM-CRAFT-005", "Silhouette matches idle; palette uses warm glow #FFD27A and violet #6D4E8C; no text.", "Success")
obj_add("AST-OBJ-001-fizzle", "OBJ-005", "Alembic — fizzle", "Crafting alembic soft fizzle sprite", "the same alembic releasing a soft mint-grey puff of harmless mist from the spout, tiny drooping bubbles, no smoke-black or red alarm colours, gentle and apologetic", "same framing; mint-grey mist curling upward; transparent background.", "1024x1024 PNG", "SCR-CRAFT-01, ANM-CRAFT-006", "Silhouette matches idle; no harsh red/black; no text; mist light enough to read as harmless.", "Fizzle")
obj_add("AST-OBJ-002-ring_base", "OBJ-004", "Resonance Ring — base", "Crafting Resonance Ring frame", "an ornate circular brass-and-glass resonance ring seen face-on, eight evenly spaced empty Essence sockets around the rim, three small Temper medallions at top-left, top-right and bottom, parchment inner disc with faint concentric grooves and no glyphs", "perfect circle centred on transparent 1024x1024 canvas, 6 percent margin, front view.", "1024x1024 PNG", "SCR-CRAFT-01", "Perfect circle; 8 sockets and 3 medallions readable; no text; works under colourblind filters.", "Base")
obj_add("AST-OBJ-002-ring_active", "OBJ-004", "Resonance Ring — active", "Crafting Resonance Ring active glow overlay", "the same resonance ring with a soft inner teal-gold glow and thin light trails linking the medallions, empty sockets still readable, no filled icons", "same circle and framing as ring_base; glow overlaps seamlessly.", "1024x1024 PNG", "SCR-CRAFT-01", "Aligns pixel-for-pixel with ring_base; unlit sockets remain visible; no text.", "Active")
obj_add("AST-OBJ-003-trace_dormant", "OBJ-007", "Memory Trace — dormant", "Excursion Memory Trace idle object", "a small floating cluster of pale glass-like motes around a half-hidden remembered object (a raindrop, a feather or a bell shape only suggested), soft teal light, resting among grass or stone", "small centred object on transparent background, 3/4 view, readable at 96 px.", "512x512 PNG", "SCR-EXP-01, SITE-01..SITE-04", "Exact 512x512 alpha; glow soft not blown out; shape readable at 96 px; no text.", "Dormant")
obj_add("AST-OBJ-003-trace_focusing", "OBJ-007", "Memory Trace — focusing", "Excursion Memory Trace focusing sprite", "the same floating cluster with bright concentric listening rings forming around it, mint and amber light, small upward motes, the remembered object clearer", "same framing as dormant, rings contained within canvas, transparent background.", "512x512 PNG", "SCR-EXP-01, ANM-EXP-002", "Rings match listen ring FX palette; no text; readable at 96 px.", "Focusing")
obj_add("AST-OBJ-003-trace_gathered", "OBJ-007", "Memory Trace — gathered", "Excursion Memory Trace gathered object", "the same cluster settled and open, a soft empty ring of light where the memory was, a tiny check-shaped leaf mote, calm and complete", "same framing, dimmer than dormant, transparent background.", "512x512 PNG", "SCR-EXP-01", "Clearly different from dormant by shape (empty ring + check leaf), not colour alone; no text.", "Gathered")
obj_add("AST-OBJ-004-shard_glint", "OBJ-009", "Echo Shard — glinting", "Optional Echo Shard collectible", "a small faceted teal-and-amber crystal shard floating above a tiny open book shadow, one bright star glint, soft halo", "centred small object on transparent background, 3/4 view, readable at 64 px.", "256x256 PNG", "SCR-EXP-01 all sites", "Exact 256x256 alpha; readable at 64 px; no text; not a coin or gem-currency look.", "Glinting")
obj_add("AST-OBJ-004-shard_collected", "OBJ-009", "Echo Shard — collected", "Optional Echo Shard collected icon", "the same shard resting flat inside a small open book outline, dimmer, with a simple check leaf beside it", "same framing, transparent background.", "256x256 PNG", "SCR-JOURNAL-03 Echo tab", "Distinct by shape/icon, not colour alone; no text.", "Collected")
obj_add("AST-OBJ-005-lens_idle", "OBJ-012", "Listening Lens — idle", "Excursion Listening Lens item", "a round brass magnifying lens with a smoked violet-blue glass centre, a short wooden handle wrapped in cream cord, a tiny rain-drop charm on the rim", "centred prop on transparent background, 3/4 view.", "512x512 PNG", "SCR-EXP-01, SCR-CRAFT-01 icon", "Exact 512x512 alpha; glass reflection top-left; no text; readable at 96 px.", "Idle")
obj_add("AST-OBJ-005-lens_raised", "OBJ-012", "Listening Lens — raised", "Excursion Listening Lens focusing pose", "the same lens raised at an angle with a bright mint ring of light inside the glass and three small sound-wave arcs around the rim", "same framing, angled 15 degrees upward, transparent background.", "512x512 PNG", "SCR-EXP-01, ANM-EXP-002", "Same identity tokens as idle; ring readable at 96 px; no text.", "Raised")
obj_add("AST-OBJ-006-cabinet_0", "OBJ-010", "Keepsake Cabinet — empty", "Hub Keepsake Cabinet with 0 Keepsakes", "a small arched glass-fronted cabinet on carved feet with four empty brass pedestals inside, soft parchment interior, aged wood and teal inlay, no labels", "centred furniture prop on transparent background, 3/4 front view.", "1024x1024 PNG", "SCR-HUB-01, SCR-EXP-01", "Four pedestals clearly visible as empty; no text; readable at 256 px.", "0 filled")
obj_add("AST-OBJ-006-cabinet_1", "OBJ-010", "Keepsake Cabinet — 1 filled", "Hub Keepsake Cabinet with 1 Keepsake", "the same cabinet with the first pedestal holding a small glowing silver-blue rain vial (First Rain), other three pedestals empty", "same framing as cabinet_0; one vial lit.", "1024x1024 PNG", "SCR-HUB-01", "Same silhouette; one filled pedestal unmistakable; no text.", "1 filled")
obj_add("AST-OBJ-006-cabinet_2", "OBJ-010", "Keepsake Cabinet — 2 filled", "Hub Keepsake Cabinet with 2 Keepsakes", "the same cabinet with the rain vial and a wide violet Moonlight Dust jar on the second pedestal, third and fourth empty", "same framing; two lit vials.", "1024x1024 PNG", "SCR-HUB-01", "Same silhouette; two distinct vials; no text.", "2 filled")
obj_add("AST-OBJ-006-cabinet_3", "OBJ-010", "Keepsake Cabinet — 3 filled", "Hub Keepsake Cabinet with 3 Keepsakes", "the same cabinet with the rain vial, Moonlight Dust jar and a large ember-orange Dragon's Last Sigh bottle on the third pedestal, fourth empty", "same framing; three lit vials.", "1024x1024 PNG", "SCR-HUB-01", "Same silhouette; three distinct vials; no text.", "3 filled")
obj_add("AST-OBJ-006-cabinet_4", "OBJ-010", "Keepsake Cabinet — 4 filled", "Hub Keepsake Cabinet with 4 Keepsakes", "the same cabinet with all four Keepsakes lit: rain vial, Moonlight Dust jar, Dragon's Last Sigh bottle and a tall sparkling Echo of Laughter bottle, warm celebratory glow", "same framing; all four pedestals filled.", "1024x1024 PNG", "SCR-HUB-01", "Same silhouette; four distinct vials; no text.", "4 filled")
obj_add("AST-OBJ-007-well_quiet", "OBJ-008", "Old Well — quiet", "Lantern Quay Old Well quiet state", "a round mossy stone well with a wooden roof, a hanging bucket, dry leaves and a still dark surface inside, quiet and slightly lonely", "centred prop on transparent background, 3/4 view, readable at 256 px.", "1024x1024 PNG", "SITE-01 excursion, LVL-EX-03", "Exact 1024x1024 alpha; well opening readable; no text; not scary.", "Quiet")
obj_add("AST-OBJ-007-well_answered", "OBJ-008", "Old Well — answered", "Lantern Quay Old Well answered state", "the same well with bright teal rings rippling on clear water, a small fern of light curling up the inner stone wall and a warm spark rising from the bucket", "same framing as quiet; bright rippling water.", "1024x1024 PNG", "SITE-01 excursion, LVL-EX-03", "Same silhouette; ripple rings + light fern make the state readable without colour; no text.", "Answered")

# ---------------------------------------------------------------------------
# VFX STATIC ATLASES (7)
# ---------------------------------------------------------------------------
VFX = [
    ("AST-VFX-001", "Mint confirmation motes", "Step 1 mint ring and 4 motes for pick/remove/hint/comfort", "a 4x4 particle atlas of soft mint #9EE6D5 ring pulses, tiny check-leaf motes and gentle dots on transparent background", "4x4 grid of 128x128 cells in a 512x512 PNG; cells read left-to-right, top-to-bottom; ring in row 1, motes in rows 2-3, fade dots in row 4.", "SCR-CRAFT-01, SCR-POPUP-07, DM-001/003/005/006"),
    ("AST-VFX-002", "Amber snap and gather motes", "Step 2 amber motes and slot lock glints", "a 4x4 particle atlas of amber #FFD27A diamond sparkles, slot lock glints, tiny paper flecks and gather bursts on transparent background", "4x4 grid of 128x128 cells in a 512x512 PNG; star/diamond in row 1, lock glints row 2, motes rows 3-4.", "SCR-CRAFT-01, SCR-EXP-01, DM-002/004/007/013/017"),
    ("AST-VFX-003", "Rose clean-brew petals", "Step 3 rose ring and petal motes for a clean 2-Dewdrop brew", "a 4x4 particle atlas of rose #FFC2CB petal motes, a thin double ring, small ribbon curls and soft dots on transparent background", "4x4 grid of 128x128 cells in a 512x512 PNG; double ring row 1, petals rows 2-3, ribbon row 4.", "SCR-CRAFT-01, DM-008/012"),
    ("AST-VFX-004", "Violet-gold resonant halo", "Step 4 halo and star motes for a 3-Dewdrop Resonant brew", "a 4x4 particle atlas of violet #6D4E8C and gold #FFD27A halo arcs, three-point star sparkles, tiny suns and drifting dust on transparent background", "4x4 grid of 128x128 cells in a 512x512 PNG; halo arcs row 1, star sprites row 2, gold motes rows 3-4.", "SCR-CRAFT-01, DM-009"),
    ("AST-VFX-005", "Golden payoff motes and wash", "Step 5 warm golden motes and soft light wash for request/finale payoff", "a 4x4 particle atlas of golden #F2C84B motes, soft sunburst outlines, light streaks and star confetti on transparent background; gentle, no harsh glare or white flash", "4x4 grid of 128x128 cells in a 512x512 PNG; sunburst row 1, motes rows 2-3, streaks row 4.", "SCR-RESULT-01, SCR-CRAFT-01 finale, DM-011/015"),
    ("AST-VFX-006", "Warm restoration bloom", "Step 6 warm bloom for chapter restoration and endings", "a 4x4 particle atlas of warm #FFB45C and #FFF6D6 motes, slow bloom petals, house-key sparkles and gentle floating orbs on transparent background; no white flash", "4x4 grid of 128x128 cells in a 512x512 PNG; bloom row 1, orbs rows 2-3, key sparkles row 4.", "SCR-RESULT-02, SCR-STORY-06, DM-014/016"),
    ("AST-VFX-007", "Soft fizzle mist", "Soft fizzle comfort mist for invalid brews", "a 4x4 particle atlas of mint-grey #BFD8D2 harmless mist puffs, three tiny drooping bubbles and soft dots on transparent background; no red, no black smoke, no harsh explosion", "4x4 grid of 128x128 cells in a 512x512 PNG; puffs rows 1-2, bubbles row 3, dots row 4.", "SCR-CRAFT-01, DM-006"),
]
VFX_ASSETS = []
for vid, vname, vpurp, vsubj, vcomp, vused in VFX:
    vprompt = p_world(vsubj, vpurp, vcomp, "512x512 PNG particle atlas, transparent background, sRGB.", PALETTE, "", "All sprites are flat painted particles meant for runtime VFX; no full-screen flash.")
    VFX_ASSETS.append({"id": vid, "name": vname, "category": "VFX", "purpose": vpurp, "dimension": "2.5D", "representation": "vfx", "format": "PNG (RGBA)",
                       "size": "512x512 px (4x4 cells of 128x128)", "pivot": "centre of each cell", "import_settings": "Sprite Mode Multiple; PPU 100; sRGB; no mipmaps; BC7 high quality",
                       "variants": "Particle atlas", "licence": "Owned by project; AI-generated candidate, human review required", "source": "Generated via asset-engine prompt",
                       "generation_prompt": vprompt, "acceptance_check": "Exact 512x512; 16 cells align to 128 px grid; alpha clean; no white flash frames; palette hex check; no text.",
                       "mesh": "N/A", "rig": "N/A", "lod": "N/A", "collision": "N/A", "materials_or_textures": "Additive/alpha particle sprites", "slicing_or_atlas": "4x4 grid, 128 px cells, 2 px inner padding",
                       "sorting_or_occlusion": "Sorting layer VFX, order 30; reduced-motion hides particle systems", "used_in": vused, "anim_id": "", "prompt": vprompt, "avoid": WORLD_AVOID})

# ---------------------------------------------------------------------------
# UI ASSETS (86 generated files)
# ---------------------------------------------------------------------------
UI = []


def ui_add(aid, name, purpose, subject, comp, output, state, used_in, extra="", palette=None, avoid=UI_AVOID, text_allowed=False):
    pr = clean(f"{purpose}. Subject: {subject}. State: {state}. Style: {STYLE_ADJ}; {STYLE_UI} Palette: {palette or PALETTE}. Composition: {comp} Output: {output} Avoid: {avoid}. {extra}")
    UI.append({"id": aid, "name": name, "category": "UI", "purpose": purpose, "dimension": "2.5D", "representation": "ui", "format": "PNG (RGBA)", "size": output,
               "pivot": "centre (9-slice: left/top 32 px border where noted)", "import_settings": "Sprite (2D and UI); PPU 100; sRGB; no mipmaps; BC7 high quality; Filter Bilinear; 9-slice border 32 px where noted",
               "variants": state, "licence": "Owned by project; AI-generated candidate, human review required", "source": "Generated via asset-engine prompt",
               "generation_prompt": pr, "acceptance_check": f"Exact {output.split(' px')[0]}; alpha clean; 2.5D bevel/highlight/shadow consistent with elevation; state distinguishable by shape and value, not colour alone; no baked UI label text." + (" Wordmark matches approved logo." if text_allowed else ""),
               "mesh": "N/A", "rig": "N/A", "lod": "N/A", "collision": "N/A", "materials_or_textures": "Painted 2.5D soft-depth UI", "slicing_or_atlas": "Per-state sprite; 9-slice border 32 px where noted; atlas UI_ATLAS max 2048, 4 px padding",
               "sorting_or_occlusion": "UGUI Canvas (Screen Space - Camera); raycast per component; never covers popups", "used_in": used_in, "anim_id": "", "prompt": pr, "avoid": avoid, "text_allowed": text_allowed})

btn_states = [
    ("default", "raised and calm, teal body with lit top-left bevel, soft shadow, no label", "SCR-MENU-01, SCR-REQUEST-01, SCR-CRAFT-01, SCR-RESULT-01, SCR-POPUP-01..06"),
    ("pressed", "pressed down by the full 10 px bevel: body shifted down, shadow shrunk, inner highlight dimmed, no label", "SCR-MENU-01, SCR-REQUEST-01, SCR-CRAFT-01, SCR-RESULT-01"),
    ("disabled", "same silhouette, desaturated grey-violet body, lower contrast, flattened highlight, no label", "Request Board locked cards, Decant with no bottle"),
    ("focused", "same body as default with a clear 4 px focus ring in #4FC3F7: two-tone light/dark ring that reads on parchment and dark backgrounds, no label", "all screens — keyboard/gamepad focus"),
    ("hover", "default body with a gentle +4 percent brightness lift and soft amber rim, no label", "desktop mouse hover"),
]
for i, (st, desc, used) in enumerate(btn_states):
    ui_add(f"AST-UI-001-{st}", f"Primary button — {st}", "Primary button skin (labels rendered by TextMeshPro)", "wide rounded-rectangle primary button, bevel 10 px, warm parchment top edge, teal body gradient #2F8F83 to #246E65, amber inner rim, soft drop shadow +4/+6 blur 10, 32 px 9-slice border",
           "one button centred on transparent canvas, 10 percent margin, no text or icon.", "512x256 PNG, 9-slice 32 px", st, used, "This is an interactive button skin; label/hint text is added at runtime so it can localize.")
    ui_add(f"AST-UI-002-{st}", f"Secondary button — {st}", "Secondary button skin (labels rendered by TextMeshPro)", "wide rounded-rectangle secondary button, bevel 8 px, parchment body gradient #F6E7C9 to #E8D3A8, teal rim, ink outline, soft drop shadow +4/+6 blur 10, 32 px 9-slice border",
           "one button centred on transparent canvas, 10 percent margin, no text or icon.", "512x256 PNG, 9-slice 32 px", st, used, "Secondary style must read as lighter than the primary, with the same outline and light direction.")
for st, desc, used in [
    ("default", "raised 8 px round icon button, parchment face, teal rim, soft shadow, empty centre for a runtime icon", "Crafting header, hub hotspots, popups"),
    ("pressed", "pressed down 6 px: body shifted, shadow shrunk, highlight dimmed, empty centre", "same"),
    ("disabled", "desaturated grey-violet face, flattened bevel, empty centre", "unavailable actions"),
    ("focused", "default face with 4 px two-tone #4FC3F7 focus ring, empty centre", "all screens"),
]:
    ui_add(f"AST-UI-003-{st}", f"Icon button — {st}", "Round icon button skin (icon overlaid at runtime)", "circular icon button with 8 px bevel, parchment face, teal inner rim and soft drop shadow, 44 px visual diameter with 48 px-equivalent hit area, empty centre",
           "one circular button centred on transparent 256x256 canvas, no glyph.", "256x256 PNG", st, used, "Icons from AST-UI-014 are layered at runtime; keep the centre clear and high-contrast.")
for st, desc, used in [
    ("default", "untucked parchment tab with 8 px bevel and a low teal underline, no text", "Journal tabs, Request Board filters"),
    ("selected", "raised selected tab: body lifted 4 px, amber underline and teal inner glow, no text", "active Journal tab"),
    ("focused", "default tab with 4 px #4FC3F7 focus ring, no text", "keyboard/gamepad tab focus"),
    ("disabled", "flat desaturated tab with no lift, no text", "locked Journal tab"),
]:
    ui_add(f"AST-UI-004-{st}", f"Tab — {st}", "Tab skin (labels rendered at runtime)", "rounded-top tab panel with 8 px bevel, parchment face, teal underline strip, soft shadow, 32 px horizontal 9-slice border",
           "one tab centred on transparent 384x192 canvas, 8 percent margin, no text.", "384x192 PNG, 9-slice horizontal 32 px", st, used, "Selected state uses lift + underline + glow so it is not colour-only.")
for st, desc, used in [
    ("empty", "empty circular alembic slot: recessed dark teal shallow bowl with a thin amber rim, inner shadow top-left, no bottle", "SCR-CRAFT-01 Base/Heart/Finish/Crown"),
    ("filled", "same slot with a soft inner glow ready to receive a bottle, no bottle (bottle sprite is layered on top)", "SCR-CRAFT-01"),
    ("valid", "same slot with a mint check-leaf outline and gentle inner glow, no bottle", "coverage/valid preview"),
    ("warning", "same slot with an amber-and-red slash pattern ring and X-shaped notch, no bottle; forbidden/missing warning never relies on red alone", "forbidden/missing preview"),
    ("focused", "same slot with 4 px #4FC3F7 focus ring and raised rim, no bottle", "keyboard/gamepad slot focus"),
]:
    ui_add(f"AST-UI-005-{st}", f"Ingredient slot — {st}", "Alembic slot skin", "circular recessed alembic slot with 4 px ink outline, amber rim, inner shadow, transparent centre, 8 px bevel depth on the rim",
           "one slot centred on transparent 256x256 canvas, 8 percent margin, no bottle or text.", "256x256 PNG", st, used, "Slot skins sit under ingredient bottle sprites; keep centre transparent above 70 percent.")
for st, desc, used in [
    ("default", "raised parchment panel, 8 px bevel, 32 px 9-slice border, subtle paper grain, teal corner inlays, soft shadow +4/+6 blur 10, empty centre", "panels, cards, Journal pages"),
    ("elevated", "elevated popup panel, 12 px bevel, 40 px 9-slice border, richer shadow +6/+8 blur 16, parchment body gradient #F6E7C9 to #E8D3A8, teal and amber inlays, empty centre", "popups and modals"),
]:
    ui_add(f"AST-UI-006-{st}", f"Panel frame — {st}", "9-slice panel/popup frame", "ornate apothecary panel frame with rounded corners, layered bevel, teal corner leaves and small bottle-cap ornaments, no text", "one empty panel centred on transparent 512x512 canvas, 32-40 px 9-slice border, centre fully transparent for runtime content.", "512x512 PNG, 9-slice", st, used, "Panels must never be flat unshaded rectangles.")
ui_add("AST-UI-007-default", "Popup frame", "Modal popup frame", "ornate modal popup frame: parchment panel with 12 px raised bevel, teal outer border, amber top inlay shaped like a bottle label, two tiny corner leaves, generous empty centre for text and buttons",
       "one empty popup frame centred on transparent 1024x768 canvas, 48 px 9-slice border, no text.", "1024x768 PNG, 9-slice 48 px", "default", "SCR-POPUP-01..06, SCR-STORY-05, SCR-CRAFT-02", "Popups are elevation E2; keep title and button zones clear.")
for st, desc, used in [
    ("on", "pill toggle with amber-gold knob on the right, teal filled track, gentle inner glow, a small check-shape mark on the knob", "Settings toggles, consent"),
    ("off", "pill toggle with parchment-grey knob on the left, muted teal-grey track, a small open-circle mark on the knob", "Settings toggles, consent"),
    ("focused", "same as off with 4 px #4FC3F7 focus ring around the pill", "keyboard/gamepad focus"),
]:
    ui_add(f"AST-UI-008-{st}", f"Toggle — {st}", "Toggle switch skin", "rounded pill toggle switch, 8 px bevel, teal and parchment palette, knob with state shape mark, no label text", "one toggle centred on transparent 256x128 canvas, 10 percent margin.", "256x128 PNG", st, used, "On/off must differ by knob position and mark, not colour alone.")
ui_add("AST-UI-009-fill", "Progress bar fill", "Progress bar / hold-to-Listen fill strip", "horizontal rounded progress fill strip with teal-to-amber gradient, bright top-left highlight, soft inner glow, 8 px end caps, no text",
       "one strip centred on transparent 512x64 canvas, 8 px margin, 9-slice horizontal 16 px.", "512x64 PNG, 9-slice 16 px", "fill", "SCR-CRAFT-01 listen ring, SCR-EXP-01 hold progress, SCR-BOOT-01 loading", "Track is drawn by runtime with AST-UI-006 panel; fill clips horizontally.")
for st, desc, used in [
    ("default", "blank request card: cream parchment card with deckled edge, teal rule lines, a pressed bottle-cap wax seal at top-left, three empty requirement rows and no text", "SCR-BOARD-01, SCR-REQUEST-01"),
    ("locked", "same card in muted lavender-grey with a bottle-shaped clasp closed and a soft ink-wash overlay, no text", "locked Request Board cards"),
    ("completed", "same card with a rose-gold corner ribbon and three small empty Dewdrop sockets at the bottom right, no text", "completed Request Board cards"),
]:
    ui_add(f"AST-UI-010-{st}", f"Request card — {st}", "Impossible Request card frame", "portrait parchment card with deckled edge, 8 px bevel, teal rule lines, wax bottle-cap seal, empty content zones, no lettering",
           "one card centred on transparent 640x896 canvas, 32 px margin, 9-slice 40 px.", "640x896 PNG, 9-slice 40 px", st, used, "Request text, icons and Dewdrops are layered at runtime; card must read as paper with soft depth.")
for st, desc in [
    ("dew1", "one filled Dewdrop seal: a single plump amber-gold teardrop gem on a small brass ring base, soft inner glow, no text"),
    ("dew2", "two filled Dewdrop seals side by side on one brass ring base: rose-gold teardrops with a thin rose double-ring glow, no text"),
    ("dew3", "three filled Dewdrop seals on a brass ring base: violet-gold teardrops with a small three-point star halo, no text"),
]:
    ui_add(f"AST-UI-011-{st}", f"Dewdrop seal — {st}", "Dewdrop mastery seal icon", "Dewdrop mastery seal, 2.5D soft-depth gem icon, 6 px bevel, clear silhouette, brass ring base, no lettering",
           "one seal group centred on transparent 256x256 canvas, 10 percent margin, readable at 48 px.", "256x256 PNG", st, "SCR-RESULT-01, SCR-JOURNAL-01, SCR-BOARD-01, DM-007..009/012", "Seal count is also shown as text and number so colour is never the only cue.")
ess_used = {"Rain": "ING-001, ING-002", "Dream": "ING-003, ING-004, ING-005", "Root": "ING-006, ING-007, ING-008", "Warmth": "ING-009..ING-012",
            "Mirth": "ING-013..ING-015", "Spark": "ING-016..ING-018", "Voice": "ING-019..ING-021", "Hush": "ING-022..ING-025"}
for e in content_spec.ESSENCES:
    col = ESSENCE_COLORS[e]
    shp = ESSENCE_SHAPES[e]
    ui_add(f"AST-UI-012-{e.lower()}", f"Essence icon — {e}", "Essence glyph icon", f"rounded parchment medallion with a 6 px bevel and a centred {shp} glyph in {col}, double ink outline, small highlight top-left, no letters",
           f"one medallion centred on transparent 128x128 canvas, 8 percent margin, readable at 24 px.", "128x128 PNG", e, f"SCR-REQUEST-01, SCR-CRAFT-01, OBJ-004, {ess_used[e]}", f"Essence {e}: shape = {shp}, colour token {col}. The shape must remain identifiable with colour removed.")
for t in content_spec.TEMPER_VALUES:
    col = TEMPER_COLORS[t]
    shp = TEMPER_SHAPES[t]
    ui_add(f"AST-UI-013-{t.lower()}", f"Temper icon — {t}", "Temper glyph icon", f"rounded shield medallion with a 6 px bevel and a centred {shp} glyph in {col} on parchment, double ink outline, no letters",
           "one medallion centred on transparent 128x128 canvas, 8 percent margin, readable at 24 px.", "128x128 PNG", t, "SCR-REQUEST-01, SCR-CRAFT-01, OBJ-004", f"Temper {t}: shape = {shp}, colour token {col}; never colour-only.")
nav_icons = [("map", "folded map with a tiny route dot"), ("journal", "open book with a ribbon bookmark"), ("satchel", "rounded ingredient satchel with cork"), ("hint", "small glowing lightbulb shaped like a bottle"), ("settings", "brass gear with a bottle-cap centre"),
             ("back", "curved left-pointing arrow with rounded ends"), ("skip", "two soft right-pointing triangles and a short bar"), ("pause", "two rounded vertical bars in a circle"), ("close", "rounded X mark"), ("lock", "small brass padlock with keyhole"),
             ("check", "rounded check mark with leaf tip"), ("key", "ornate brass shop key with bottle-shaped bow")]
for key, desc in nav_icons:
    ui_add(f"AST-UI-014-{key}", f"Navigation icon — {key}", "Runtime UI icon", f"single 2.5D ink-and-brass icon: {desc}; thick rounded strokes, top-left highlight, soft shadow, no text",
           "one icon centred on transparent 128x128 canvas, 10 percent margin, readable at 24 px and 48 px.", "128x128 PNG", key, "hud buttons, popups, Journal, Request Board", "Icons are vector-like and high contrast on parchment and dark ink; focus is shown by the surrounding control.")
ui_add("AST-UI-015-icon", "App icon", "Application icon", "square app icon: the Wayward Bottle shopfront as a tiny crooked apothecary under a sleeping crescent moon, one glowing amber alembic in the window, a starry ink-blue sky, no lettering, strong silhouette",
       "centred composition on opaque rounded-square canvas, 8 percent margin, readable at 64 px.", "512x512 PNG, opaque sRGB", "icon", "Steam library, OS window, store listing", "Must read at 64 px; no text; no frame that disappears on dark backgrounds; palette uses ink #1E2433, teal #2F8F83, amber #E3A43B, warm glow #FFD27A.", avoid=WORLD_AVOID)
ui_add("AST-UI-015-logo", "Title wordmark", "Approved title logo with wordmark", "hand-lettered storybook wordmark reading exactly 'POTION MERCHANT' in warm cream display serif letters with a small amber alembic-and-moon emblem above the 'O', ink outline, teal drop shadow, transparent background",
       "single centred wordmark, horizontal, 10 percent margin, two lines not permitted; exact text 'POTION MERCHANT' only.", "1600x600 PNG, transparent background", "wordmark", "SCR-MENU-01, SCR-BOOT-01, SCR-MENU-03, AST-STORE-001 layout", "Text is permitted only on this approved logo asset; the wordmark must read exactly 'POTION MERCHANT' with correct spelling; no tagline.", avoid=LOGO_AVOID, text_allowed=True)
ui_add("AST-UI-015-splash", "Splash illustration", "Boot/splash key art", "dusk view of The Wayward Bottle: a crooked apothecary glowing between a human town street and a floating dreamlike realm, Milo and Brindle silhouetted in the doorway, a crescent moon sleeping above the chimney, bottles glowing in the window",
       "16:9 cinematic composition, shop centre-left, door light leading right toward The Between, clear dark area at lower centre for a loading bar, no text.", "3840x2160 master PNG, runtime 1920x1080, no text.", "splash", "SCR-BOOT-01, SCR-MENU-03", "No baked text; no logo; loading bar overlays lower centre.", avoid=WORLD_AVOID)
ui_add("AST-UI-015-menu_bg", "Main menu illustration", "Main menu background key art", "interior of The Wayward Bottle at opening time: round window showing two worlds, oak counter with one bubbling alembic, shelves of glowing bottles, four empty Keepsake pedestals, warm lamp glow, Brindle curled on the counter, a door waiting at right",
       "16:9 interior, left 40 percent calm for menu buttons, right side rich detail, no characters in the menu zone, no text.", "3840x2160 master PNG, runtime 1920x1080, no text.", "menu background", "SCR-MENU-01, SCR-MENU-02", "No text; left 40 percent low-detail for menu buttons; warm and inviting.", avoid=WORLD_AVOID)
map_nodes = [("lanternquay", "Lantern Quay & Whispering Verge", "a round medallion of a crooked lantern-lit quay under a willow tree, teal and amber, 2.5D bevel, no text"),
             ("silverdream", "Silverdream Observatory", "a round medallion of a spiral observatory tower under a sleeping crescent moon, plum and moon-blue, 2.5D bevel, no text"),
             ("dragonsrest", "Dragon's Rest & Frostmere", "a round medallion of a snowy mountain with a glowing cave hearth and a tiny lit village, plum and amber, 2.5D bevel, no text"),
             ("gaiety", "Gaiety Theatre & Floating Isles", "a round medallion of a rose-and-gold theatre facade on a floating island with lanterns, 2.5D bevel, no text"),
             ("archive", "The Quiet Archive", "a round medallion of tall archive shelves around a glowing pool seen through an open door, plum and teal, 2.5D bevel, no text"),
             ("locked", "Locked node overlay", "a brass padlock clasp over a muted parchment seal, teal-grey, 2.5D bevel, no text")]
for key, nm, desc in map_nodes:
    ui_add(f"AST-UI-016-{key}", f"Map node — {nm}", "Site Travel Map node medallion", "2.5D circular map node medallion, 8 px bevel, parchment rim, soft drop shadow, strong silhouette", f"subject: {desc}. One medallion centred on transparent 256x256 canvas, 8 percent margin, readable at 64 px.", "256x256 PNG", key, "SCR-MAP-01, SCR-HUB-01 travel", "Node label is rendered by TMP next to the medallion; no text in art.")
for key, desc in [("point", "an illustrated cream-gloved hand pointing with the index finger, soft amber cuff, 2.5D soft shading, no text"), ("drag", "an illustrated cream-gloved hand with thumb and finger pinched as if dragging a small bottle, soft amber cuff, 2.5D soft shading, no text")]:
    ui_add(f"AST-UI-017-{key}", f"Tutorial hand — {key}", "Tutorial gesture overlay", "friendly tutorial hand icon, rounded cartoon proportions, ink outline, transparent background", f"subject: {desc}. One hand centred on transparent 256x256 canvas, 10 percent margin.", "256x256 PNG", key, "SCR-CRAFT-01 tutorial, SCR-EXP-01 first Listen", "Hand never blocks the highlighted target; motion in ANM-UI; static in reduced motion.")
ui_add("AST-UI-018-parchment", "Parchment texture", "Tiling parchment paper texture", "seamless tileable warm parchment paper texture, subtle fibres, faint tea stains, no text or drawings, soft 2-3 stop warm variation",
       "flat top-down texture, seamless on all four edges, no focal object.", "1024x1024 PNG, opaque, tileable", "tile", "Journal, Request Card, popup backing", "Tiles seamlessly; luminance stays light enough for body text contrast 4.5:1; no text.", avoid="text, lettering, watermark, dark stains, harsh contrast, seams, tiling grid lines, jpeg artifacts")
ui_add("AST-UI-018-ink_wash", "Ink wash overlay", "Soft ink-wash overlay for locked/disabled panels", "soft indigo ink-wash cloud texture with feathered edges and visible paper grain, low contrast, no text",
       "one soft wash centred on transparent 1024x1024 canvas, edges fade to full alpha 0 by the border.", "1024x1024 PNG, transparent edges", "overlay", "locked cards, disabled panels, modal dimmer", "Alpha fades to 0 at all edges; never used as a harsh black scrim.")
ui_add("AST-UI-019-track", "Slider track", "Settings slider track", "horizontal rounded slider track with recessed parchment-deep groove, teal inner shadow, 9-slice horizontal 24 px end caps, no text",
       "one track centred on transparent 512x64 canvas, 8 percent margin.", "512x64 PNG, 9-slice 24 px horizontal", "track", "SCR-POPUP-02 Settings, SCR-POPUP-05 Consent", "Track contrast meets 3:1 against panel; fill layer is AST-UI-009.")
ui_add("AST-UI-019-handle_default", "Slider handle — default", "Settings slider knob", "round brass-and-teal slider knob with 8 px bevel, top-left highlight, small grooves, soft shadow, no text",
       "one knob centred on transparent 96x96 canvas, 8 percent margin.", "96x96 PNG", "default", "SCR-POPUP-02 Settings", "Knob is at least 48 px visually and remains visible in high contrast; no text.")
ui_add("AST-UI-019-handle_focus", "Slider handle — focused", "Settings slider knob focused state", "same round brass-and-teal knob with a 4 px #4FC3F7 two-tone focus ring, no text",
       "one knob centred on transparent 96x96 canvas, 12 percent margin to fit the ring.", "96x96 PNG", "focused", "SCR-POPUP-02 Settings", "Focus ring visible on parchment and dark panels; no text.")
for st, desc in [("default", "shelf ingredient card: small parchment tile with a recessed bottle platform, 6 px bevel, soft shadow, empty platform, no text"),
                 ("selected", "same card with a raised teal outline, amber inner glow and a tiny upward tab, empty platform, no text"),
                 ("forbidden", "same card with an amber-red diagonal slash pattern and an X notch in the upper-right corner, empty platform; clearly patterned, not just red, no text"),
                 ("in_brew", "same card with a soft mint corner ribbon and recessed dimmed platform indicating the bottle is already placed, no text")]:
    ui_add(f"AST-UI-020-{st}", f"Ingredient shelf card — {st}", "Ingredient shelf tile", "rounded shelf tile with 6 px bevel and soft drop shadow, 2.5D soft depth, transparent centre area for the 512 px bottle sprite and runtime labels",
           "one tile centred on transparent 256x256 canvas, 8 percent margin, 9-slice 24 px.", "256x256 PNG, 9-slice 24 px", st, "SCR-CRAFT-01 shelf", "Bottle art, Essence/Temper icons and name labels are layered at runtime; state uses shape/pattern + colour.")
for i, (chp, nm, subj) in enumerate([("CHP-01", "Chapter 1 emblem", "a round brass emblem with a silver raindrop over a willow leaf"),
                                      ("CHP-02", "Chapter 2 emblem", "a round brass emblem with a sleeping crescent moon over an open book"),
                                      ("CHP-03", "Chapter 3 emblem", "a round brass emblem with an ember-orange dragon scale and a tiny snowflake"),
                                      ("CHP-04", "Chapter 4 emblem", "a round brass emblem with a rose-gold theatre mask and a floating island sprout")]):
    ui_add(f"AST-UI-021-chp0{i+1}", nm, "Chapter emblem", "2.5D round brass chapter emblem, 8 px bevel, parchment inlay, soft shadow, no text", f"subject: {subj}; one medallion centred on transparent 256x256 canvas, 8 percent margin.", "256x256 PNG", chp, "SCR-RESULT-02 chapter card, SCR-BOARD-01 filter, SCR-JOURNAL-01", "No text; chapter title is rendered by TMP; emblem has a unique silhouette per chapter.")
for key, nm, subj in [("open_spring", "Ending emblem — Open Spring", "a round brass-and-teal emblem with a bright spring overflowing into branching light streams"),
                       ("many_hands", "Ending emblem — Many Hands", "a round brass-and-amber emblem with four small cups linked by a circle of golden light")]:
    ui_add(f"AST-UI-022-{key}", nm, "Ending emblem", "2.5D round brass ending emblem, 8 px bevel, parchment inlay, soft shadow, no text", f"subject: {subj}; one medallion centred on transparent 256x256 canvas, 8 percent margin.", "256x256 PNG", key, "SCR-STORY-05, SCR-STORY-06, SCR-JOURNAL-03", "Emblem matches its ending overlay; no text; equal visual weight for both endings.")

# ---------------------------------------------------------------------------
# STORE / LAUNCH GENERATED ART (3)
# ---------------------------------------------------------------------------
STORE = []
store_defs = [
    ("AST-STORE-001", "Store cover art", "Steam library/cover key art master", "Milo and Brindle at the glowing door of The Wayward Bottle between the human town and the floating dream-realm, four tiny iconic Keepsake bottles floating in a gentle arc, a sleeping crescent moon above, warm lamplight, inviting storybook composition",
     "16:9 key art, main subject centre-right, clean negative space in upper-left for the logo overlay later; no baked text.", "1920x1080 PNG, sRGB, opaque", "Steam library cover, press kit"),
    ("AST-STORE-002", "Store capsule art", "Steam small/header capsule master", "close-up of the Wayward Bottle shopfront door with Milo silhouetted in warm light and Brindle on the step, glowing alembic in the window, sleeping moon, dream-realm shimmer on one side and town roofs on the other, bold readable shapes at small size",
     "1232x706 16:9-ish capsule, single clear focal point, high contrast, safe for crop to 460x215 and 616x353; no baked text.", "1232x706 PNG, sRGB, opaque", "Steam capsule family source master"),
    ("AST-STORE-003", "Trailer thumbnail", "Preview video thumbnail", "Milo's hands pouring a glowing violet-gold brew from the alembic while four Keepsake bottle silhouettes and a swirl of warm motes arc across a split background of shop interior and floating isles, clear action, no text",
     "16:9 thumbnail, strong central action, readable at 320 px wide, no baked text.", "1280x720 PNG, sRGB, opaque", "Preview video thumbnail"),
]
for sid, nm, purp, subj, comp, out, used in store_defs:
    sp = p_world(subj, purp, comp, out, PALETTE, "", "No text, no logo, no UI; store title/logo is composited separately in the store layout.")
    STORE.append({"id": sid, "name": nm, "category": "Store / launch", "purpose": purp, "dimension": "2.5D", "representation": "sprite", "format": "PNG (RGB)", "size": out,
                  "pivot": "centre", "import_settings": "sRGB; store upload; no runtime import", "variants": "Master", "licence": "Owned by project; AI-generated candidate, human review required",
                  "source": "Generated via asset-engine prompt", "generation_prompt": sp, "acceptance_check": "Exact dimensions; no text/logo/UI; real game features shown (shop, alembic, Keepsakes, Milo, Brindle) are truthful; no misleading reward or gameplay; readable at smallest crop.",
                  "mesh": "N/A", "rig": "N/A", "lod": "N/A", "collision": "N/A", "materials_or_textures": "Painted key art", "slicing_or_atlas": "Single image",
                  "sorting_or_occlusion": "N/A", "used_in": used, "anim_id": "", "prompt": sp, "avoid": WORLD_AVOID})

FONTS = [
    {"id": "AST-FONT-001", "name": "Fraunces (display serif, variable; weights 600/700)", "type": "Font", "source": "Google Fonts — https://fonts.google.com/specimen/Fraunces (verify at download)", "licence": "SIL Open Font License 1.1", "spec": "Display: Title 64/72, Heading 40/48, Subheading 28/36, chapter titles, logo-adjacent headings; Latin + Latin Extended", "used": "All display headings, chapter/ending titles", "status": "Source only — no prompt"},
    {"id": "AST-FONT-002", "name": "Nunito Sans (body sans, variable; weights 400/600/700)", "type": "Font", "source": "Google Fonts — https://fonts.google.com/specimen/Nunito+Sans (verify at download)", "licence": "SIL Open Font License 1.1", "spec": "Body 24/34, Button 26/32, Caption 18/26, Number 36/44; fallback system sans; Latin + Latin Extended", "used": "Body, UI labels, dialogue, buttons, captions", "status": "Source only — no prompt"},
]

# ---------------------------------------------------------------------------
# ANIMATION SPEC (157 ANM rows; 13 generated sheets + 144 procedural)
# ---------------------------------------------------------------------------
ANIMS = []


def anim_add(aid, target, trigger, desc, duration_ms, easing, loop, layers, interrupt, reduced, sfx, haptic, priority, sheet=None, source_note="Procedural / runtime tween"):
    ANIMS.append({"id": aid, "target": target, "trigger": trigger, "description": desc, "duration_ms": duration_ms, "easing": easing,
                  "loop": loop, "layers": layers, "interrupt": interrupt, "reduced": reduced, "sfx": sfx, "haptic": haptic,
                  "priority": priority, "sheet": sheet, "source_note": source_note})


for i, row in enumerate([
    ("Primary button", "Always, when idle and enabled", "Subtle breathing highlight on the top-left bevel; 1.5% brightness drift", 2400, "Sine in-out", True, "UI", "Pauses on press, hover, popup or reduced motion", "Static highlight; no breathing", "N/A", "N/A", "P2"),
    ("Primary button", "Pointer hover (desktop)", "Brightness +4% and amber rim glow", 120, "Ease-out", False, "UI", "Reverse on pointer exit", "Static amber outline", "SFX-UI-002", "N/A", "P1"),
    ("Primary button", "Confirm press", "Translate down 10 px (bevel travel), shadow shrinks, highlight dims", 80, "Ease-out", False, "UI", "Snaps to pressed; release follows", "Static darker fill and inset border", "SFX-UI-001", "HAP-001", "P0"),
    ("Primary button", "Release / accepted", "Spring back up 10 px with 1.08 overshoot, shadow restores", 160, "OutBack 1.4", False, "UI", "New press cancels and restarts from pressed", "Instant default state; outline flash 1 frame", "SFX-UI-001", "N/A", "P1"),
    ("Secondary button", "Confirm press and release", "Translate down 8 px on press, spring back with 1.06 overshoot on release", 200, "Ease-out then OutBack 1.2", False, "UI", "New press restarts", "Static darker fill; no travel", "SFX-UI-001", "HAP-001", "P1"),
    ("Toggle", "On/off change", "Knob slides 28 px with 1.06 overshoot; track fill crossfades", 140, "Ease-in-out", False, "UI", "Reverses from current knob position", "Knob jumps to new position; mark swaps", "SFX-UI-011", "N/A", "P1"),
    ("Tab", "Selection change", "Selected tab lifts 4 px, amber underline slides; old tab lowers", 140, "Ease-out", False, "UI", "Reverses on rapid change", "Underline jumps; no lift", "SFX-UI-014", "N/A", "P1"),
    ("Focus ring", "Keyboard/gamepad focus", "4 px two-tone focus ring pulses brightness 100-115%", 1200, "Sine in-out", True, "UI", "Stops when focus moves", "Static 4 px focus ring", "N/A", "N/A", "P1"),
    ("Disabled control", "Disable/enable", "Desaturate and lower shadow opacity", 120, "Ease-out", False, "UI", "Immediate on state change", "Instant disabled visual", "N/A", "N/A", "P2"),
    ("Panel / Journal", "Open/close", "Slide in 24 px from nearest edge with fade; 9-slice shadow deepens", 180, "Ease-out", False, "UI", "Close reverses from current offset", "Crossfade 100 ms; no slide", "SFX-UI-005", "N/A", "P1"),
    ("Popup / modal", "Open/close", "Scale 0.98 to 1.0 with fade and elevation shadow; scrim fades to 45%", 180, "Ease-out", False, "UI", "Close interrupts from current scale", "Crossfade 100 ms; static shadow", "SFX-UI-006", "N/A", "P0"),
    ("Story text / labels", "Text reveal", "Typewriter 28 chars/s; reduced motion shows instantly", 120, "Linear", False, "UI", "Second advance completes text instantly", "Text shown complete; no typewriter", "SFX-UI-007", "N/A", "P1"),
    ("Story Skip", "Skip clicked", "Beat overlay fades out 30 px to the side", 120, "Ease-in", False, "UI", "Immediate close; beat recorded skipped", "Instant close; no fade", "SFX-UI-008", "N/A", "P1"),
    ("Keepsake Cabinet", "Keepsake gathered or opened", "One cabinet slot glow rises and settles; 2 px ring travel", 400, "Ease-out", False, "UI", "Settles immediately on screen change", "Static slot glow + count text", "SFX-UI-012", "N/A", "P2"),
    ("Journal", "New recipe / page turn", "Page curls 24 px and settles; bookmark ribbon swings once", 280, "Ease-in-out", False, "UI", "Snaps to final page", "Instant page change; 'New recipe' label", "SFX-UI-009", "N/A", "P2"),
    ("Toast", "Non-blocking message", "Slide in 18 px from bottom with fade; auto-dismiss after 2.5 s", 160, "Ease-out", False, "UI", "New toast replaces after current exits", "Crossfade 100 ms; no slide", "SFX-UI-007", "N/A", "P2"),
    ("Slider", "Value change", "Handle follows input immediately; fill clips; no tween", 0, "Linear", False, "UI", "Always follows input", "Same; immediate", "SFX-UI-002", "N/A", "P1"),
    ("Error / invalid control", "Soft input error", "Horizontal 3 px shake, 2 cycles, 200 ms; gentle, no flash", 200, "Sine in-out", False, "UI", "Stops on next valid input", "Static error outline + message; no shake", "SFX-UI-004", "N/A", "P2"),
    ("Reward badge / seal", "New best seal", "Badge scale 1.0 to 1.06 to 1.0 with rose-gold glow", 400, "Ease-out", False, "UI", "Settles on new seal", "Static badge + numeric count-up text", "SFX-UI-012", "N/A", "P2"),
    ("Locked node / card", "Lock opens", "Clasp lifts 6 px and fades into an open shape", 300, "Ease-out", False, "UI", "Snaps open", "Instant open-state icon + 'Unlocked' text", "SFX-UI-012", "N/A", "P2"),
], start=1):
    anim_add(f"ANM-UI-{i:03d}", *row)

screen_anims = [
    ("Boot / splash", "Splash visible", "Fade in from ink; warm glow rises 12 px", 400, "Ease-out", False, "UI/camera", "Skip on any confirm after 300 ms", "Static splash; opacity snap", "N/A", "N/A", "P2"),
    ("Boot / splash", "Ready / exit", "Fade to ink, loading bar completes", 300, "Ease-in", False, "UI", "Complete immediately on load", "Instant transition", "N/A", "N/A", "P2"),
    ("Main menu", "Continue/New Game", "Menu dims and shop doors open into hub", 300, "Ease-in-out", False, "UI/camera", "Cut to hub on confirm", "Crossfade 120 ms", "SFX-UI-010", "N/A", "P1"),
    ("Hub", "Open Request Board", "Board swings down from top with 6 px overshoot", 250, "OutBack 1.2", False, "UI", "Close reverses", "Crossfade 100 ms", "SFX-UI-005", "N/A", "P1"),
    ("Request Board", "Begin brew", "Card lifts toward camera (scale 1.0 to 1.06) and scene crossfades to Crafting Lab", 300, "Ease-in-out", False, "UI/camera", "Cut to craft", "Crossfade 120 ms", "SFX-UI-010", "N/A", "P1"),
    ("Crafting Lab", "Request resolved", "Craft scene crossfades to vignette/summary; alembic glow settles", 250, "Ease-out", False, "UI/camera", "Skip to summary", "Crossfade 120 ms", "SFX-UI-010", "N/A", "P1"),
    ("Request Summary", "Continue to chapter card", "Summary slides down, chapter card rises with emblem", 300, "Ease-out", False, "UI", "Skip card", "Crossfade 120 ms", "SFX-UI-005", "N/A", "P1"),
    ("Outcome vignette", "Climax reaction beat", "Focal zoom 1.0 to 1.04 and back; golden motes drift; customer reacts", 1200, "Sine in-out", False, "Sprite/particle/camera", "Skip beat; settle to final sprite", "Static golden frame + outcome text; no zoom or motes", "SFX-RWD-006", "HAP-003", "P0"),
    ("Chapter restoration", "Chapter card accepted", "Slow push-in 1.0 to 1.03 on restored room; warm overlay blooms; 40 motes", 4000, "Sine in-out", False, "Env/particle/camera/UI", "Confirm skips to final restored hub", "Restored overlay crossfade 400 ms; caption 2000 ms; no motes/zoom", "SFX-RWD-009", "HAP-003", "P1"),
    ("Ending", "Ending confirmed", "Ending illustration crossfades in, holds, text reveals line by line", 1200, "Ease-in-out", False, "UI/env", "Advance completes text; Skip jumps to epilogue", "Crossfade 120 ms; text complete", "SFX-RWD-011", "HAP-003", "P0"),
    ("Pause", "Esc/Start or focus loss", "Scrim fades to 45%, pause panel scales 0.98 to 1.0; audio ducks", 160, "Ease-out", False, "UI/audio", "Resume reverses", "Crossfade 80 ms; no scale", "SFX-UI-006", "N/A", "P0"),
    ("Excursion", "Enter/leave site", "Site layers fade in staggered 80 ms apart; Milo steps in 16 px; title card fades", 300, "Ease-out", False, "Env/camera/UI", "Cut to explore on confirm", "All layers crossfade together 120 ms", "SFX-UI-010", "N/A", "P1"),
]
for i, row in enumerate(screen_anims, start=1):
    anim_add(f"ANM-SCR-{i:03d}", *row)

map_anims = [
    ("Travel map", "Map opens", "Unfold vertically with 6 px overshoot; pins pop in staggered 30 ms", 300, "OutBack 1.2", False, "UI", "Close folds immediately", "Crossfade 100 ms; pins static", "SFX-UI-010", "N/A", "P1"),
    ("Map node", "Focus/hover", "Medallion lifts 4 px and brightens; label underline draws 80 ms", 120, "Ease-out", False, "UI", "Stops on focus change", "Static focus ring", "SFX-UI-002", "N/A", "P1"),
    ("Map node", "Unlock", "Lock clasp opens; node medallion glows and bounces 6 px once", 500, "OutBack 1.2", False, "UI", "Snaps to unlocked", "Static glow + 'Unlocked' label", "SFX-UI-012", "N/A", "P2"),
    ("Travel", "Select unlocked site", "Map fades to ink and site fades in; 16 px forward travel cue", 600, "Ease-in-out", False, "UI/camera", "Cut to site", "Crossfade 150 ms", "SFX-UI-010", "N/A", "P1"),
    ("Map route", "Map opened with progress", "Dotted route draws along unlocked nodes; 8 px dash travel", 350, "Ease-out", False, "UI", "Snaps to full route", "Route shown complete; no dash motion", "SFX-UI-002", "N/A", "P2"),
    ("Locked map node", "Locked node activated", "Medallion shakes 3 px twice and shows requirement toast", 200, "Sine in-out", False, "UI", "Stops on next input", "Static lock outline + toast text", "SFX-UI-004", "N/A", "P2"),
]
for i, row in enumerate(map_anims, start=1):
    anim_add(f"ANM-MAP-{i:03d}", *row)

craft_anims = [
    ("Ingredient bottle", "Picked from shelf", "Bottle lifts 10 px, scales 1.04, mint outline; follows focus", 120, "Ease-out", False, "UI/particle", "Drop or cancel snaps to slot/shelf", "Static outline + 'Picked' label; no lift", "SFX-CRAFT-001", "HAP-001", "P0"),
    ("Ingredient slot", "Bottle dropped in range", "Bottle snaps to slot center, slot bounces 4 px and amber ring pulses", 120, "OutBack 1.3", False, "UI/particle", "Re-drop restarts from new target", "Instant placement; static amber outline + 'Placed' label", "SFX-CRAFT-002", "HAP-001", "P0"),
    ("Resonance Ring", "Selection changes", "Changed Essence/Temper pips pulse once; ring arc brightens 180 ms", 180, "Ease-out", False, "UI", "New change restarts pulse from current state", "Pips update instantly with static outline; no pulse", "SFX-CRAFT-011", "N/A", "P1"),
    ("Alembic", "Decant accepted", "Bubbles rise, liquid glows, glass rod swirls, spout drips for 1.6 s resolve", 1600, "Ease-in-out", True, "Sprite/particle", "State locks until resolve; app background completes directly", "Static 'Brewing...' progress bar 1600 ms; no bubbles", "SFX-CRAFT-004", "N/A", "P0"),
    ("Alembic", "Valid brew burst", "Gold-violet bloom from spout, 20 motes, Step 4 halo on 3-Dewdrop or Step 2 amber on 1-2", 480, "Ease-out", False, "Sprite/particle", "Fade to summary", "Static halo/amber outline + seal label; no particles", "SFX-CRAFT-005", "HAP-002", "P0"),
    ("Alembic", "Invalid brew fizzle", "Mint-grey mist puff, 3 drooping bubbles, bottle settles; 1.4 s fizzle state", 1400, "Ease-out", False, "Sprite/particle/UI", "Adjust closes immediately", "Static mist card + issue list; no motion", "SFX-CRAFT-003", "HAP-004", "P0"),
    ("Dewdrop seal", "Seal awarded in Summary", "Each earned seal fills 260 ms with a count-up; third seal uses rose-gold halo", 260, "OutBack 1.2", False, "UI/particle", "Summary closed skips to final count", "Seals appear instantly with numeric count", "SFX-RWD-007", "HAP-002", "P1"),
    ("Ingredient bottle", "Removed from brew", "Bottle lifts and glides back to shelf cell, 140 ms; ring updates", 140, "Ease-in-out", False, "UI/particle", "New placement cancels return", "Instant return; static outline", "SFX-CRAFT-006", "HAP-001", "P1"),
    ("Ingredient slot", "Slot focus or Base/Heart swap", "Focused slot lifts 3 px; swapped bottles arc 8 px high to new slots", 140, "Ease-in-out", False, "UI", "Swap restarts from current position", "Instant swap; static focus ring", "SFX-CRAFT-007", "N/A", "P1"),
    ("Hint panel", "Hint opened/closed", "Panel slides in 24 px from right; the pointed bottle gets an amber outline pulse", 180, "Ease-out", False, "UI", "Close reverses", "Crossfade 100 ms; static highlight", "SFX-CRAFT-012", "N/A", "P1"),
    ("Resonance Ring", "Forbidden or missing warning", "Warning pip pulses with diagonal pattern and X notch; no red flash", 160, "Ease-out", False, "UI", "Stops when selection changes", "Static warning outline + text label", "SFX-CRAFT-013", "N/A", "P1"),
    ("Crafting shelf", "Reset selection", "Slots empty with a 6 px downward bounce; ring returns to neutral", 160, "Ease-out", False, "UI/particle", "New placement cancels reset", "Instant clear; no bounce", "SFX-CRAFT-014", "N/A", "P2"),
    ("Impossible Request Card", "Card accepted / flipped", "Card flips 90 degrees edge-on to face and settles 0.96 to 1.0", 240, "Ease-out", False, "UI", "Next request replaces card", "Card appears fully open; no flip", "SFX-UI-007", "N/A", "P1"),
    ("Finale alembic", "Original Essence forms", "Four Keepsakes orbit once and settle into one golden sun; alembic glow rises; 4 s ceremonial beat", 4000, "Sine in-out", False, "Sprite/particle/UI", "Confirm skips to final glow and choice", "Static golden card 'The Original Essence' 2500 ms; no orbit", "SFX-RWD-010", "HAP-003", "P0"),
]
for i, row in enumerate(craft_anims, start=1):
    anim_add(f"ANM-CRAFT-{i:03d}", *row)

exp_anims = [
    ("Milo", "Walking in an excursion", "Walk-cycle sprite swap at 4.2 u/s with slight 2 px bob; dust puffs every 0.35 s", 600, "Linear loop", True, "Sprite/particle", "Stop resets to idle frame", "Static walk pose sliding; no bob/dust", "SFX-EXP-001", "N/A", "P1"),
    ("Listening Lens / Memory Trace", "Hold-to-Listen", "Lens raises; concentric mint rings contract into trace over 1.2 s; progress ring fills", 1200, "Ease-in-out", False, "Sprite/particle/UI", "Release pauses ring; leaving radius fades to idle", "Static lens_raised sprite + numeric progress bar; no contracting rings", "SFX-EXP-002", "HAP-003", "P0"),
    ("Memory Trace", "Gather completes", "Trace opens into a small amber burst, ingredient bottle rises 16 px and fades into satchel", 260, "Ease-out", False, "Sprite/particle/UI", "Cut to vignette", "Static amber ring + 'Gathered: [name]' caption", "SFX-EXP-003", "HAP-003", "P1"),
    ("Old Well", "Echo Request outcome", "Teal ripple rings spread from the well; a small fern of light curls and settles", 600, "Ease-out", False, "Sprite/particle", "Settles to well_answered", "Static well_answered sprite; no ripples", "SFX-EXP-004", "N/A", "P2"),
    ("Echo Shard", "Collected", "Shard lifts 12 px into the Journal icon, leaves a check-leaf afterimage", 250, "Ease-out", False, "Sprite/particle/UI", "Settles collected", "Instant shard_collected + 'Echo Shard n of 8' label", "SFX-EXP-005", "HAP-001", "P2"),
    ("Memory Trace", "Idle ambient", "Soft glow breathes 85-110% and 3 motes drift upward each 2 s", 2000, "Sine in-out loop", True, "Particle", "Pauses when offscreen, in Listen vignette or popup", "Static glow at 100%; no motes", "N/A", "N/A", "P2"),
    ("Excursion", "Return to hub", "Screen fades to ink and hub fades in; satchel count ticks", 300, "Ease-in-out", False, "UI/camera", "Cut to hub", "Crossfade 120 ms", "SFX-UI-010", "N/A", "P1"),
    ("Excursion", "Site arrival", "Staggered layer fade-in over 300 ms; title caption fades after 1.5 s", 600, "Ease-out", False, "Env/UI", "Confirm skips to explore", "All layers and caption appear together; no stagger", "SFX-UI-010", "N/A", "P1"),
]
for i, row in enumerate(exp_anims, start=1):
    anim_add(f"ANM-EXP-{i:03d}", *row)

# Character ANM rows (43); generated sheets on specific ones.
CHAR_ANIM_SPECS = [
    # (char_index_in_asset_order 1..11, pose, duration, loop, easing, desc, priority, sheet?)
    (1, "idle", 1800, True, "Sine in-out loop", "Gentle breathing, cap and apron settle, one blink; Milo idles with a small smile", "P1", True),
    (1, "walk", 600, True, "Linear loop", "8-frame walk cycle with apron bounce and a small dust mote at footfall", "P1", True),
    (1, "listen", 1200, False, "Ease-in-out", "Raises the Listening Lens, tilts head, holds attentive pose; loopable hold on last frame", "P1", False),
    (1, "carry", 900, True, "Sine in-out loop", "Cradles a glowing bottle carefully, small proud bounce", "P2", False),
    (1, "mix", 1200, False, "Ease-in-out", "Stirs the alembic three times, leans in to inspect, nods", "P1", False),
    (1, "cheer", 900, False, "OutBack 1.2", "Open-mouthed cheer with one fist raised and cap bouncing", "P1", False),
    (1, "think", 1500, True, "Sine in-out loop", "Chin on hand, eyes drift upward, one slow blink", "P2", False),
    (1, "soft_sad", 1000, False, "Ease-out", "Empathetic tilt of the head, loose hands, soft eyes; settles into a gentle half-smile", "P2", False),
    (2, "idle", 1600, True, "Sine in-out loop", "Brindle sits with tail curled around a bottle; tail tip glows and flicks once", "P1", True),
    (2, "walk", 600, True, "Linear loop", "8-frame light trot; tail streams, paws barely touch ground, tiny star motes", "P1", True),
    (2, "point", 700, False, "Ease-out", "Raises one paw toward the hinted bottle with a knowing smirk; settles on point", "P1", False),
    (2, "cheer", 800, False, "OutBack 1.2", "Playful hop with tail flared and proud grin", "P1", False),
    (2, "sleep", 2400, True, "Sine in-out loop", "Curled crescent sleep; slow glow breathing", "P2", False),
    (2, "surprised", 500, False, "OutBack 1.3", "Ears up, tail rigid, eyes round, tiny hop; settles wide-eyed", "P2", False),
    (3, "idle", 1800, True, "Sine in-out loop", "Calm breathing; twig crown leaf sways once", "P2", False),
    (3, "request", 900, False, "Ease-out", "Touches the branch, leans slightly forward, asks earnestly", "P1", False),
    (3, "thank_you", 1000, False, "Ease-out", "Cups hands around a small green shoot; eyes brighten", "P1", False),
    (4, "idle", 1800, True, "Sine in-out loop", "Polite breathing, adjusts spectacles, watch ticks", "P2", False),
    (4, "request", 900, False, "Ease-out", "Holds up the blank sketchbook, hopeful and shy", "P1", False),
    (4, "thank_you", 900, False, "OutBack 1.1", "Holds a folded paper boat in both palms, delighted", "P1", False),
    (4, "dreamy", 1200, True, "Sine in-out loop", "Gazes up and away with a soft wondering smile, hand on watch", "P2", False),
    (5, "idle", 1400, True, "Sine in-out loop", "Bounces on toes, scarf tip flicks, pilot flame flickers safely", "P2", False),
    (5, "request", 800, False, "Ease-out", "Opens both hands toward the viewer, scarf trailing", "P1", False),
    (5, "thank_you", 900, False, "OutBack 1.3", "Jumps with one arm up, scarf flying, huge grin", "P1", False),
    (6, "idle", 2400, True, "Sine in-out loop", "Slow breathing; ember cracks brighten and dim; one eye blinks", "P2", False),
    (6, "request", 1100, False, "Ease-out", "Lifts head courteously, small steam curls from nostrils", "P1", False),
    (6, "restful", 2600, True, "Sine in-out loop", "Curled around a small steady hearth, eyes closed, peaceful breathing", "P2", False),
    (7, "idle", 2000, True, "Sine in-out loop", "Shy hunch of stone shoulders; wildflowers tremble; one careful blink", "P2", False),
    (7, "request", 1000, False, "Ease-out", "Kneels closer, opens one large hand, asks softly", "P1", False),
    (7, "smile", 900, False, "OutBack 1.1", "One corner of the mouth lifts, eyes brighten, shoulders relax", "P1", False),
    (7, "laugh", 1400, False, "OutBack 1.25", "Head back, huge joyful laugh, pebbles bounce, wildflowers shake", "P0", True),
    (8, "sleeping", 2600, True, "Sine in-out loop", "Slow breathing, shadow blanket rises and falls, star freckles twinkle", "P2", False),
    (8, "waking", 1800, False, "Ease-in-out", "One silver eye opens, then the other; shadow slips away; small surprised smile", "P1", True),
    (8, "morning", 2400, True, "Sine in-out loop", "Warm dawn glow, relaxed wry smile, gentle blink", "P2", False),
    (9, "idle", 1800, True, "Sine in-out loop", "Soft breathing, dust motes orbit, half-curtain veil drifts", "P2", False),
    (9, "request", 900, False, "Ease-out", "One hand over heart, the other lifted as if about to speak a line", "P1", False),
    (9, "bow", 1400, False, "Ease-in-out", "Deep graceful stage bow, spotlight brightens, dust motes swirl", "P1", False),
    (10, "archive_idle", 2200, True, "Sine in-out loop", "Formal still breathing; bottle-vials clink softly; one slow blink", "P2", False),
    (10, "letter_echo", 1000, False, "Ease-in-out", "Semi-transparent echo lifts a quill and writes a floating letter", "P1", False),
    (10, "regret", 1100, False, "Ease-out", "Looks down at an open palm, shoulders heavy; settles soft, not frightening", "P1", False),
    (10, "peaceful", 1200, False, "Ease-out", "Small relieved smile, shoulders lower, vials dim to warm brass", "P1", False),
    (11, "awake", 2200, True, "Sine in-out loop", "Grumpy heavy-lidded blinking; stone tail gives one slow wag", "P2", False),
    (11, "asleep", 2800, True, "Sine in-out loop", "Curled with blanket, mouth slightly open, gentle stone yawn breathing", "P2", False),
]
_char_assets = [c for c in CHARS]
for ci, (chi, pose, dur, loop, easing, desc, prio, sheet) in enumerate(CHAR_ANIM_SPECS, start=1):
    aid = f"ANM-CH-{ci:03d}"
    target = next(c for c in _char_assets if c["char_id"] == f"CH-{chi:02d}")
    cname = {1: "Milo", 2: "Brindle", 3: "Willa", 4: "Toby", 5: "Nico", 6: "Ember", 7: "Morrow", 8: "The Sleeping Moon", 9: "Lark", 10: "Orrin Vale", 11: "Bram"}[chi]
    sfx = target["sfx_id"] if pose not in ("idle", "sleeping", "morning", "archive_idle", "awake", "asleep", "dreamy", "think") else "N/A"
    hap = "N/A"
    sheet_spec = None
    if sheet:
        if aid == "ANM-CH-001":
            sheet_spec = {"frames": 6, "cell": "512x640", "grid": "6 cols x 1 row (3072x640)", "fps": "6 frames / 1800 ms (3.33 fps loop)", "loop_flag": "loop"}
        elif aid == "ANM-CH-002":
            sheet_spec = {"frames": 8, "cell": "512x640", "grid": "8 cols x 1 row (4096x640)", "fps": "8 frames / 600 ms loop (13.33 fps)", "loop_flag": "loop"}
        elif aid == "ANM-CH-009":
            sheet_spec = {"frames": 6, "cell": "256x256", "grid": "6 cols x 1 row (1536x256)", "fps": "6 frames / 1600 ms (3.75 fps loop)", "loop_flag": "loop"}
        elif aid == "ANM-CH-010":
            sheet_spec = {"frames": 8, "cell": "256x256", "grid": "8 cols x 1 row (2048x256)", "fps": "8 frames / 600 ms loop (13.33 fps)", "loop_flag": "loop"}
        elif aid == "ANM-CH-031":
            sheet_spec = {"frames": 6, "cell": "768x768", "grid": "6 cols x 1 row (4608x768)", "fps": "6 frames / 1400 ms (4.29 fps, one-shot)", "loop_flag": "once"}
        elif aid == "ANM-CH-033":
            sheet_spec = {"frames": 6, "cell": "1024x512", "grid": "6 cols x 1 row (6144x512)", "fps": "6 frames / 1800 ms (3.33 fps, one-shot)", "loop_flag": "once"}
    anim_add(aid, f"{cname} — {pose.replace('_', ' ')}", f"{cname} enters {pose.replace('_', ' ')} pose ({'loop' if loop else 'one-shot'})", desc, dur, easing, loop,
             "Sprite/particle", "Interrupt to idle/hold pose; never leaves a half-frame state", "Static matching AST-CH pose sprite; no frame motion or particles", sfx, hap, prio, sheet=sheet_spec,
             source_note="Generated sprite sheet (see asset-engine.md §2)" if sheet_spec else "Runtime sprite swap / procedural tween using AST-CH pose")

fx_sheets = [
    ("ANM-FX-001", "Listening ring loop", "Hold-to-Listen progress", "Concentric mint #9EE6D5 rings contract from outer edge to trace centre, tiny amber motes drift inward, alpha fades at edges", "8 frames, 256x256 cells, 4 cols x 2 rows (1024x512)", "Loop while holding Listen; 8 frames / 1200 ms; 6.67 fps", "loop", "SFX-EXP-002"),
    ("ANM-FX-002", "Amber catch burst", "Memory Trace gathered / slot snap", "Amber #FFD27A diamond sparkles and 8 paper flecks burst outward gently and fade", "8 frames, 256x256 cells, 4 cols x 2 rows (1024x512)", "One-shot; 8 frames / 260 ms; 30.77 fps", "once", "SFX-EXP-003"),
    ("ANM-FX-003", "Rose clean ring", "Clean 2-Dewdrop brew", "Rose #FFC2CB double ring expands from centre with 12 petal motes and tiny ribbon curls", "8 frames, 256x256 cells, 4 cols x 2 rows (1024x512)", "One-shot; 8 frames / 260 ms; 30.77 fps", "once", "SFX-RWD-004"),
    ("ANM-FX-004", "Violet-gold resonant halo", "Resonant 3-Dewdrop brew", "Violet #6D4E8C and gold #FFD27A halo arcs bloom outward, 20 three-point star motes spiral up, three small suns pulse", "10 frames, 384x384 cells, 5 cols x 2 rows (1920x768)", "One-shot; 10 frames / 480 ms; 20.83 fps", "once", "SFX-RWD-005"),
    ("ANM-FX-005", "Golden payoff motes", "Request outcome / finale essence", "Golden #F2C84B sunburst outline opens once, soft light wash, 28 warm motes drift upward and fade; no white flash", "12 frames, 512x512 cells, 4 cols x 3 rows (2048x1536)", "One-shot; 12 frames / 1200 ms; 10 fps", "once", "SFX-RWD-006"),
    ("ANM-FX-006", "Warm restoration bloom", "Chapter restoration / ending", "Warm #FFB45C and cream #FFF6D6 motes and slow petals bloom from lower centre, soft house-key glints rise, gentle 40-mote drift", "12 frames, 512x512 cells, 4 cols x 3 rows (2048x1536)", "One-shot; 12 frames / 4000 ms; 3 fps", "once", "SFX-RWD-009"),
    ("ANM-FX-007", "Soft fizzle mist", "Invalid brew Soft Fizzle", "Mint-grey #BFD8D2 harmless mist puffs expand and settle, 3 drooping bubbles pop softly; no red, black or explosion", "8 frames, 256x256 cells, 4 cols x 2 rows (1024x512)", "One-shot; 8 frames / 1400 ms; 5.71 fps", "once", "SFX-CRAFT-003"),
]
for fxid, fxname, fxtrigger, fxdesc, fxgrid, fxspec, fxloop, fxsfx in fx_sheets:
    frames = int(fxgrid.split()[0])
    anim_add(fxid, fxname, fxtrigger, fxdesc, 1200 if fxid == "ANM-FX-001" else (260 if fxid in ("ANM-FX-002", "ANM-FX-003") else 480 if fxid == "ANM-FX-004" else 4000 if fxid == "ANM-FX-006" else 1400 if fxid == "ANM-FX-007" else 1200),
             "Ease-out" if fxid != "ANM-FX-006" else "Sine in-out", fxid == "ANM-FX-001", "Particle/sprite",
             "Ends on transparent final frame; reduced motion hides particles and shows the static seal/outline", "Hidden, replaced by static colour card/outline + text + sound",
             fxsfx, "HAP-002" if fxid in ("ANM-FX-004", "ANM-FX-005") else "N/A", "P1",
             sheet={"frames": frames, "cell": fxgrid.split(",")[1].strip().split()[0], "grid": fxgrid, "fps": fxspec, "loop_flag": fxloop, "palette_hint": fxdesc},
             source_note="Generated VFX flipbook sheet (see asset-engine.md §2)")

# Ambient loops one per ENV layer (47)
for i, e in enumerate(ENV, start=1):
    layer_kind = "far" if "FAR" in e["id"] else ("foreground" if "FG" in e["id"] or "-FG" in e["id"] else ("overlay" if e["category"].endswith("overlay") else "mid/near"))
    if layer_kind == "far":
        desc = "Slow parallax drift + cloud / light movement across the far card; 0.15 parallax; seamless 24 s loop"
        dur = 24000
        red = "Static far card; no drift, clouds or light movement"
    elif layer_kind == "foreground":
        desc = "Gentle foreground sway / drifting motes / light shafts limited to edges; 1.2 parallax; seamless 12 s loop; never covers play band"
        dur = 12000
        red = "Static foreground overlay; no sway, motes or shafts"
    elif layer_kind == "overlay":
        desc = "Soft glow breathing on the restored overlay elements; 0.4 parallax; seamless 16 s loop; opacity stays below 85 percent"
        dur = 16000
        red = "Static restored overlay; no glow pulse"
    else:
        desc = "Subtle parallax drift and small ambient life on the mid/near layer (steam, dust, lantern sway); 0.4-0.8 parallax; seamless 18 s loop"
        dur = 18000
        red = "Static mid/near layer; no drift or ambient life"
    anim_add(f"ANM-AMB-{i:03d}", f"Ambient loop — {e['name']}", "Layer visible in its screen / state", desc, dur, "Sine in-out / linear loop", True,
             "Env/camera (parallax)", "Pauses on Pause, popup, vignette, tab focus loss or reduced motion", red, "N/A", "N/A", "P2", source_note="Procedural parallax / layer motion (source-only, no generated texture)")

# ---------------------------------------------------------------------------
# AUDIO: SFX bases with variants (each variant = one generated file)
# ---------------------------------------------------------------------------
SFX_BASES = []


def sfx_add(sid, name, target, action, desc, variants, length_ms, pitch, priority, group, substitute, bpm=None, key=None):
    SFX_BASES.append({"id": sid, "name": name, "target": target, "action": action, "description": desc, "variants": variants,
                      "length_ms": length_ms, "pitch": pitch, "priority": priority, "group": group, "substitute": substitute,
                      "bpm": bpm, "key": key})


# UI
sfx_add("SFX-UI-001", "Button tap", "UI button", "Confirm a button", "Soft cork-and-glass tap: a tiny wooden knock with a warm glass ping, friendly and dry, not clicky-harsh", 2, 120, "C5-E5, ±2%", "P1", "UI", "Pressed button visual state + action completes")
sfx_add("SFX-UI-002", "Focus tick", "UI focus / slider", "Move focus or adjust a slider step", "Tiny parchment tick with a muted wooden tone, almost felted, no beep", 1, 60, "A4, ±2%", "P2", "UI", "Focus ring moves; slider value text updates")
sfx_add("SFX-UI-003", "Back", "UI navigation", "Back / close / Esc from a non-pause screen", "Soft page-close whiff with a low wooden knuckle tap", 1, 150, "G4, ±2%", "P1", "UI", "Screen changes back; top popup closes")
sfx_add("SFX-UI-004", "Soft error", "UI error", "Locked node or invalid control focus", "Two-note muted marimba descending third, kind and quiet, never buzzer-like", 1, 220, "E4-C4, ±0%", "P2", "UI", "Gentle shake + plain-language message")
sfx_add("SFX-UI-005", "Panel open", "Panels", "Open a panel / drawer / request board", "Parchment sheet slide with a small brass hinge creak, airy and short", 1, 180, "D4-G4, ±2%", "P1", "UI", "Panel slides in; title announces")
sfx_add("SFX-UI-006", "Popup open", "Popups", "Open pause or modal popup", "Soft, rounded wooden box-lid thump with glass chime on top", 1, 180, "C4-G4, ±2%", "P0", "UI", "Popup scales in; focus moves to first control")
sfx_add("SFX-UI-007", "Page tick", "Story / cards", "Advance text or flip a Request Card", "Dry quill tick on parchment with a tiny paper flutter", 1, 90, "A4-D5, ±2%", "P1", "UI", "Text completes or card flips")
sfx_add("SFX-UI-008", "Skip whoosh", "Story skip", "Skip a story beat", "Soft upward cloth whoosh with a single muted bell, no harsh cut", 1, 200, "G4-C5, ±2%", "P1", "UI", "Overlay fades; beat recorded skipped")
sfx_add("SFX-UI-009", "Book open", "Journal", "Open Journal or turn page", "Leather cover opening with a papery fan of pages and a small book-spine creak", 1, 260, "D4-A4, ±2%", "P1", "UI", "Journal panel opens on the selected tab")
sfx_add("SFX-UI-010", "Map travel", "Map / transition", "Open map or travel between scenes", "Folded-map rustle followed by a warm four-note marimba rise, gentle transition", 1, 420, "C4-E4-G4-C5, ±0%", "P1", "UI", "Screen/map transition visual")
sfx_add("SFX-UI-011", "Toggle", "Toggles", "Flip a toggle on/off", "Small brass switch click with a glass bead ping; same timbre for on/off, confirmed by visual state", 2, 110, "E5/G5, ±2%", "P1", "UI", "Toggle knob moves; state text updates")
sfx_add("SFX-UI-012", "Seal and unlock", "Reward UI", "Badge pulse, lock open, Keepsake cabinet slot", "Warm rose-gold stamp chime with a tiny page-settle, soft and celebratory", 1, 320, "E5-G5, ±0%", "P2", "UI", "Badge/lock/cabinet visual state changes; label text")
sfx_add("SFX-UI-013", "Save complete", "System", "Save write succeeds silently in background", "Almost inaudible soft cork settle; not played during gameplay unless a toast is shown", 1, 80, "A4, ±0%", "P3", "UI", "No toast for routine saves; toast text on failure")
sfx_add("SFX-UI-014", "Tab switch", "Tabs", "Switch Journal/Request Board tab", "Soft paper tab flick with a muted wooden tick", 1, 100, "D5, ±2%", "P2", "UI", "Tab selected state moves; tab name announced")
# CRAFT
sfx_add("SFX-CRAFT-001", "Ingredient pick", "Ingredient bottle", "Pick up a bottle from the shelf", "Small glass bottle lift with a cork pop and a warm hollow 'tok', tactile and soft", 4, 130, "C5, ±2%", "P0", "SFX", "Bottle lifts with mint outline; 'Picked' label")
sfx_add("SFX-CRAFT-002", "Slot snap", "Ingredient slot", "Bottle placed in a slot", "Satisfying wooden-and-glass snap: bottle base meets brass ring with a short amber ping", 3, 140, "D5, ±2%", "P0", "SFX", "Slot bounce + amber ring; 'Placed' label")
sfx_add("SFX-CRAFT-003", "Soft fizzle", "Alembic", "Invalid Decant", "Gentle two-note descending hush on a muted flute and soft mist puff; kind, never buzzer or alarm", 2, 1400, "E4-C4, ±0%", "P0", "SFX", "Fizzle mist card + exact issue list; music dips 3 dB")
sfx_add("SFX-CRAFT-004", "Decant pour", "Alembic", "Decant begins (valid or invalid)", "1.6 s glassy pour loop: bubbling liquid, soft copper clink, rising air, no voice", 1, 1600, "G3-D4, ±0%", "P0", "SFX", "Alembic brewing animation / 'Brewing...' progress bar")
sfx_add("SFX-CRAFT-005", "Valid brew burst", "Alembic", "Valid brew resolves", "Warm chime burst: glass bell arpeggio over a soft cork pop, bright but rounded", 1, 700, "C5-E5-G5, ±0%", "P0", "SFX", "Valid burst + Dewdrop seals; summary text")
sfx_add("SFX-CRAFT-006", "Ingredient remove", "Ingredient bottle", "Remove a bottle from a slot", "Soft bottle lift and cork 'thup', lighter than pick, descending two pixels in pitch", 2, 110, "A4, ±2%", "P1", "SFX", "Bottle returns; ring updates; 'Removed' label")
sfx_add("SFX-CRAFT-007", "Slot swap", "Ingredient slot", "Focus or swap slots", "Two small glass clicks a quarter-second apart with a wooden pivot creak", 2, 150, "D5-F5, ±2%", "P1", "SFX", "Slot focus ring / bottles swap; ring updates")
sfx_add("SFX-CRAFT-008", "Dewdrop 1", "Dewdrop seal", "Award 1 Dewdrop", "Single warm **Dewdrop** motif: one plucked glass-bottle note with a soft amber shimmer tail", 1, 600, "D5-E5, ±0%", "P1", "RWD", "1 filled Dewdrop + count-up; 'Answered' label")
sfx_add("SFX-CRAFT-009", "Dewdrop 2", "Dewdrop seal", "Award 2 Dewdrops", "Two-note rising motif on glass marimba and plucked harp, rose-warm shimmer", 1, 750, "E5-G5, ±0%", "P1", "RWD", "2 filled Dewdrops + count-up; 'Clean' label")
sfx_add("SFX-CRAFT-010", "Dewdrop 3", "Dewdrop seal", "Award 3 Dewdrops", "Three-note rising motif with glass bell, plucked harp and a soft violet-gold swell", 1, 900, "G5-A5-C6, ±0%", "P1", "RWD", "3 filled Dewdrops + halo; 'Resonant' label")
sfx_add("SFX-CRAFT-011", "Ring update tick", "Resonance Ring", "Selection changes and ring recomputes", "Tiny glass bead rolling one step, pitched by the changed Essence family; no harsh blip", 3, 70, "E5-G5-A5, ±2%", "P1", "SFX", "Changed pip pulses; ring text updates")
sfx_add("SFX-CRAFT-012", "Hint open", "Hint panel", "Open the hint panel", "Soft page unfold with a single clear glass ping, reassuring and clear", 1, 220, "C5-G5, ±2%", "P1", "SFX", "Hint panel slides in; hint text focus")
sfx_add("SFX-CRAFT-013", "Ring warning", "Resonance Ring", "Forbidden or missing Essence appears", "Muted wooden double-tap with a low glass 'tock'; attention-getting but not alarming", 2, 180, "E4-A4, ±0%", "P1", "SFX", "Patterned warning pip + X notch + text label")
sfx_add("SFX-CRAFT-014", "Reset selection", "Crafting shelf", "Reset Selection", "Bottles sliding back into a wooden rack with a soft settling chord", 2, 220, "C4-G4, ±2%", "P2", "SFX", "Slots clear with a small bounce; ring neutral")
# REWARD
sfx_add("SFX-RWD-001", "Quiet dip breath", "Reward pre-roll", "200 ms quiet dip before Steps 4-6", "Near-silent warm air swell used as the payoff pre-roll; almost felted, no melody, no transient", 1, 200, "N/A, ±0%", "P1", "RWD", "Brief music duck + static highlight; reduced-motion payoff still shows caption")
sfx_add("SFX-RWD-002", "Clean sparkle layer", "Clean brew", "Layer under a clean 2-Dewdrop brew", "Light rose-petal shimmer: three tiny harp harmonics and a soft glass sparkle, no melody of its own", 2, 420, "E5-A5, ±2%", "P2", "RWD", "Rose double-ring + 2 Dewdrops")
sfx_add("SFX-RWD-003", "One-Dewdrop motif", "Request Summary", "1 Dewdrop brew", "Warm single-phrase motif: glass marimba note with a gentle shirt-tail, ends on a comfortable open fifth", 1, 700, "D5-E5, ±0%", "P2", "RWD", "1 Dewdrop stamp + 'Answered' text")
sfx_add("SFX-RWD-004", "Two-Dewdrop motif", "Request Summary", "2 Dewdrop brew", "Two rising phrases on glass marimba and plucked harp, rose-warm lift", 1, 850, "E5-G5, ±0%", "P2", "RWD", "2 Dewdrop stamp + 'Clean' text")
sfx_add("SFX-RWD-005", "Three-Dewdrop motif", "Request Summary", "3 Dewdrop brew", "Three rising phrases culminating in a consonant G5+A5 chord with a violet-gold shimmer; the richest craft motif", 1, 1100, "G5-A5-C6, ±0%", "P1", "RWD", "3 Dewdrop stamp + violet halo + 'Resonant' text")
sfx_add("SFX-RWD-006", "Vignette swell", "Outcome vignette", "Request outcome climax", "Warm orchestral storybook swell: celesta, soft strings and clarinet, 2.5 s bloom without percussion hit", 1, 2500, "C major, ±0%", "P1", "RWD", "Golden frame + outcome text; reduced-motion uses shorter swell")
sfx_add("SFX-RWD-007", "Seal fill", "Request Summary", "Each Dewdrop seal fills", "Short glass stamp note rising by seal index (1/2/3), with a tiny parchment settle", 3, 180, "E5-G5-C6, ±0%", "P2", "RWD", "Each seal fills + numeric count; reduced motion shows instantly")
sfx_add("SFX-RWD-008", "Journal page chime", "Journal", "New recipe page saved", "Two-note bookmark chime on celesta with a small page-turn tail", 2, 420, "D5-A5, ±2%", "P2", "RWD", "Journal page + 'New recipe' label")
sfx_add("SFX-RWD-009", "Restoration chord", "Chapter restoration", "Chapter restoration reveal", "Four-second warm chord bloom: strings, celesta, soft choir 'ooh' pad (no words), gentle harp upward roll", 1, 4000, "F major, ±0%", "P1", "RWD", "Static restored overlay + 'Room restored' caption")
sfx_add("SFX-RWD-010", "Finale essence chord", "Finale", "Original Essence forms", "Ceremonial 4 s chord: low strings, celesta arpeggio, clarinet line and a single deep bell at the midpoint; awe without bombast", 1, 4000, "C major add9, ±0%", "P0", "RWD", "Static golden card + choice screen; no orbit")
sfx_add("SFX-RWD-011", "Ending cadence", "Endings", "Ending card / epilogue begins", "Warm 5 s cadence with two variants: A open rising glass-harmony, B grounded four-note homecoming; both hopeful", 2, 5000, "F/G major, ±0%", "P1", "RWD", "Static ending illustration + epilogue text")
# EXCURSION
sfx_add("SFX-EXP-001", "Footsteps", "Milo", "Walking in an excursion", "Four soft footsteps on varied surfaces (grass, stone, wood, snow), each a muffled boot and tiny cloth swish, quiet", 4, 260, "C3-G3, ±2%", "P2", "SFX", "Walk animation + dust puff; no sound needed for navigation")
sfx_add("SFX-EXP-002", "Listen resonance loop", "Listening Lens", "Holding Listen on a Memory Trace", "Rising glass-harmonic hum over 1.2 s, like a finger circling a crystal rim, gentle and focused", 1, 1200, "A3-E5, ±0%", "P0", "SFX", "Listen progress bar + contracting rings; numeric/percent fill")
sfx_add("SFX-EXP-003", "Gather chime", "Memory Trace", "Memory Trace gather completes", "Amber glass chime with a soft pop and short shimmer tail; two variants for 'normal' and 'clear hold'", 2, 520, "D5-E5, ±2%", "P1", "RWD", "Ingredient rises into satchel; 'Gathered: [name]' caption")
sfx_add("SFX-EXP-004", "Old Well echo", "Old Well", "Old Well answers in LVL-EX-03", "Two-note watery echo with a warm glass vowel, playful and kind, no words", 2, 900, "E4-A4, ±0%", "P2", "SFX", "Well_answered sprite + ripple animation; story text")
sfx_add("SFX-EXP-005", "Echo Shard collect", "Echo Shard", "Collect an Echo Shard", "Tiny crystal pluck with a short upward sparkle, lighter than a Dewdrop seal", 2, 240, "D5-A5, ±2%", "P2", "RWD", "Shard lifts; 'Echo Shard n of 8' label")
sfx_add("SFX-EXP-006", "Cloud orchard ambience", "SITE-01", "SITE-01 explore loop", "Seamless 24 s ambience loop: soft highland breeze, distant wind chimes, occasional leaf rustle and one far-off drop of water; no melody", 1, 24000, "N/A, ±0%", "P2", "AMB", "Music + on-screen site title convey location; ambience is never puzzle-relevant")
sfx_add("SFX-EXP-007", "Observatory night hum", "SITE-02", "SITE-02 explore loop", "Seamless 24 s ambience loop: low glass-harmonic hum, slow clockwork ticking, faint page rustle and distant star shimmer; no melody", 1, 24000, "N/A, ±0%", "P2", "AMB", "Music + site title convey location")
sfx_add("SFX-EXP-008", "Cave hearth and wind", "SITE-03", "SITE-03 explore loop", "Seamless 24 s ambience loop: soft cave wind, gentle fire crackle, occasional snow hiss; no melody, never rumbling or scary", 1, 24000, "N/A, ±0%", "P2", "AMB", "Music + site title convey location")
sfx_add("SFX-EXP-009", "Theatre dust ambience", "SITE-04", "SITE-04 explore loop", "Seamless 24 s ambience loop: quiet theatre room tone, faint curtain sway, a single distant warm audience murmur (no words), soft wooden creak", 1, 24000, "N/A, ±0%", "P2", "AMB", "Music + site title convey location")
sfx_add("SFX-EXP-010", "Travel whoosh", "Travel", "Enter an excursion from map/hub", "Soft airy whoosh with a single warm marimba note, 500 ms, no harsh noise", 2, 500, "G4-C5, ±2%", "P2", "SFX", "Site arrival fade + title caption")
# CHARACTERS
sfx_add("SFX-CH-001", "Milo signature", "CH-01 Milo", "Milo appears / reacts / works", "Soft cork pop and warm hummed vowel (no words), three variants: idle hum, thinking 'hmm', happy 'ah'", 3, 420, "C4-E4, ±2%", "P2", "VOX", "Name label + portrait + text; never carries meaning alone")
sfx_add("SFX-CH-002", "Brindle signature", "CH-02 Brindle", "Brindle appears / reacts", "Chiming fox purr with a tiny cork-click at the start, three variants: purr, teasing chirp, sleepy sigh", 3, 500, "E4-A4, ±2%", "P2", "VOX", "Name label + portrait + text")
sfx_add("SFX-CH-003", "Willa signature", "CH-03 Willa", "Willa appears / reacts", "Soft wood creak and leaf rustle with a warm low hum, two variants", 2, 480, "D3-A3, ±2%", "P2", "VOX", "Name label + portrait + text")
sfx_add("SFX-CH-004", "Toby signature", "CH-04 Toby", "Toby appears / reacts", "Small pocket-watch tick and paper crease with a gentle hum, three variants: thoughtful, pleased, dreamy", 3, 450, "C4-G4, ±2%", "P2", "VOX", "Name label + portrait + text")
sfx_add("SFX-CH-005", "Nico signature", "CH-05 Nico", "Nico appears / reacts", "Quick boot scuff on snow and a tiny lamp bell, two variants", 2, 380, "E4-B4, ±2%", "P2", "VOX", "Name label + portrait + text")
sfx_add("SFX-CH-006", "Ember signature", "CH-06 Ember", "Ember appears / reacts", "Deep warm dragon hum with a gentle stone rumble and small steam exhale, two variants", 2, 900, "A2-E3, ±2%", "P2", "VOX", "Name label + portrait + text; never sub-bass only")
sfx_add("SFX-CH-007", "Morrow signature", "CH-07 Morrow", "Morrow appears / reacts", "Low pebble-giggle and soft wind-chime flutter, three variants: shy, smiling, full laugh", 3, 750, "G3-D4, ±2%", "P2", "VOX", "Name label + portrait + text")
sfx_add("SFX-CH-008", "Moon signature", "CH-08 The Sleeping Moon", "Moon appears / reacts", "Low celestial hum with a single clear high bell, two variants: sleeping, waking", 2, 1000, "C3-G3, ±0%", "P2", "VOX", "Name label + portrait + text")
sfx_add("SFX-CH-009", "Lark signature", "CH-09 Lark", "Lark appears / reacts", "Soft curtain swish and gentle muffled applause with a warm breathy hum, two variants", 2, 800, "E4-B4, ±2%", "P2", "VOX", "Name label + portrait + text")
sfx_add("SFX-CH-010", "Orrin signature", "CH-10 Orrin Vale", "Orrin appears / reacts", "Glass vial clink and dry quill scratch with a quiet low hum, two variants", 2, 600, "D3-A3, ±2%", "P2", "VOX", "Name label + portrait + text")
sfx_add("SFX-CH-011", "Bram signature", "CH-11 Bram", "Bram appears / reacts", "Stone yawn like a creaky door and a pebble scratch, two variants: grumpy awake, content asleep", 2, 700, "C3-F3, ±2%", "P2", "VOX", "Name label + portrait + text")

# ---------------------------------------------------------------------------
# MUSIC (15 tracks/stems)
# ---------------------------------------------------------------------------
MUSIC = []


def mus_add(mid, name, when, mood, bpm, key, length, loop, fade, notes, used_in):
    MUSIC.append({"id": mid, "name": name, "when": when, "mood": mood, "bpm": bpm, "key": key, "length": length, "loop": loop,
                  "fade": fade, "notes": notes, "used_in": used_in})


mus_add("MUS-001", "Closing Time at the Wayward Bottle", "Main Menu loop", "Wistful, inviting, a little mischievous", 76, "D major / B minor colours", "90 s loop", "Loop 0:00-1:30, seamless", "In 1200 ms out 800 ms", "Clarinet, celesta, soft nylon guitar, upright bass, brushed snare; Brindle's theme as a tiny bell motif", "SCR-MENU-01, SCR-MENU-02, SCR-MENU-03")
mus_add("MUS-002", "Dust and Lamplight", "Shop Hub base loop", "Cozy, patient, home-like", 72, "F major", "80 s loop", "Loop 0:00-1:20, seamless", "In 1000 ms out 800 ms", "Celesta, clarinet, warm pad, soft upright bass, occasional page turn; no percussion in the first 16 bars", "SCR-HUB-01, SCR-BOARD-01, SCR-JOURNAL-01..03")
mus_add("MUS-003", "Home Restored", "Shop Hub stem over MUS-002", "Warmer, fuller, quietly proud", 72, "F major", "80 s loop", "Loop 0:00-1:20, aligned to MUS-002", "In 1500 ms out 1000 ms", "Stem layer: string pad, second clarinet harmony, soft glockenspiel, brushed percussion; enters by restoration count (0-4 instruments)", "SCR-HUB-01 after R1-R5")
mus_add("MUS-004", "The Rain That Never Landed", "SITE-01 / Chapter 1 loop", "Open, hopeful after rain, a little wondering", 80, "G major", "80 s loop", "Loop 0:00-1:20, seamless", "In 1200 ms out 800 ms", "Nylon guitar, clarinet, celesta droplets, light shaker, bass; never urgent", "SCR-EXP-01 SITE-01, LVL-01-01..01-03, LVL-EX-01, LVL-EX-03")
mus_add("MUS-005", "The Moon's Quiet Shadow", "SITE-02 / Chapter 2 loop", "Nocturnal, tender, gently mysterious", 68, "E-flat major / C minor colours", "88 s loop", "Loop 0:00-1:28, seamless", "In 1200 ms out 900 ms", "Celesta, harp, muted clarinet, glass harmonica pad, soft bowed bass; sparse ticking", "SCR-EXP-01 SITE-02, LVL-02-01..02-03")
mus_add("MUS-006", "The Ember Beneath the Mountain", "SITE-03 Dragon's Rest loop", "Warm, vast, slowing-down breath", 70, "C major", "84 s loop", "Loop 0:00-1:24, seamless", "In 1400 ms out 900 ms", "Cello, low clarinet, soft frame drum, celesta sparks, warm pad; no aggressive drums", "SCR-EXP-01 SITE-03, LVL-03-01, LVL-03-02")
mus_add("MUS-007", "Cold Hearths, Warm Hands", "SITE-03 Frostmere / Morrow variation", "Bittersweet, friendly, defrosting", 74, "G major", "80 s loop", "Loop 0:00-1:20, seamless", "In 1000 ms out 800 ms", "Nylon guitar, celesta, clarinet, glockenspiel, soft strings; snow-melt arpeggios", "SCR-EXP-01 SITE-03 Frostmere, LVL-03-03")
mus_add("MUS-008", "The Theatre of Small Laughs", "SITE-04 / Chapter 4 loop", "Playful, theatrical, warm", 92, "A major", "76 s loop", "Loop 0:00-1:16, seamless", "In 1000 ms out 800 ms", "Pizzicato strings, clarinet, celesta, upright bass, brushed snare, tiny cymbal; waltz-like but not circus-cheesy", "SCR-EXP-01 SITE-04, LVL-04-01, LVL-04-02, LVL-EX-02")
mus_add("MUS-009", "Resonance", "Crafting base loop", "Focused, calm, lightly sparkling", 78, "D major", "64 s loop", "Loop 0:00-1:04, seamless", "In 800 ms out 600 ms", "Glass marimba, celesta, soft pad, quiet upright bass; no strong melody so SFX stay clear", "SCR-CRAFT-01, SCR-CRAFT-02")
mus_add("MUS-010", "Resonance — Bloom stem", "Crafting higher-intensity stem", "Hopeful lift, quiet awe", 78, "D major", "64 s loop", "Loop 0:00-1:04, aligned to MUS-009", "In 400 ms out 600 ms", "Stem: warm strings, glass harmonics, light glockenspiel; fades in 400 ms when the preview is valid, out when invalid", "SCR-CRAFT-01 valid preview and brew")
mus_add("MUS-011", "What Kind of World", "Final choice loop", "Still, spacious, honest, not ominous", 60, "F major", "72 s loop", "Loop 0:00-1:12, seamless", "In 1200 ms out 1000 ms", "Solo piano, warm strings, distant celesta, soft clarinet; no percussion, no choir words, no tension stingers", "SCR-STORY-05")
mus_add("MUS-012", "The First Merchant's Letter", "Quiet Archive / finale scene loop", "Solemn, kind, ancient but not scary", 58, "D minor moving to F major", "80 s loop", "Loop 0:00-1:20, seamless", "In 1400 ms out 1000 ms", "Solo cello, harp, glass harmonica, low strings, a single distant bell; resolves gently at 60 s", "SITE-05, LVL-04-03, LVL-EX-04")
mus_add("MUS-013", "The Open Spring", "Ending A theme", "Release, brightness, shared hope", 78, "F major", "96 s cue with loopable 0:36-1:36 tail", "Loop tail 0:36-1:36 if ending stays open", "In 800 ms, out 1800 ms at crawl", "Piano, strings, clarinet melody, celesta, soft choir 'ooh' pad (no words), warm brass swell at 0:24", "SCR-STORY-06 ending A")
mus_add("MUS-014", "The Many Hands", "Ending B theme", "Steady, communal, homecoming warmth", 74, "G major", "96 s cue with loopable 0:36-1:36 tail", "Loop tail 0:36-1:36 if ending stays open", "In 800 ms, out 1800 ms at crawl", "Nylon guitar, piano, clarinet, cello, glockenspiel, hand percussion, soft choir 'ooh' pad (no words)", "SCR-STORY-06 ending B")
mus_add("MUS-015", "Every Ingredient Has a Story", "Credits loop", "Grateful, gentle, closing-time warmth", 72, "C major", "100 s loop", "Loop 0:00-1:40, seamless", "In 1000 ms out 1500 ms", "Full storybook ensemble: piano, strings, clarinet, celesta, guitar, upright bass, soft brushed kit; quotes all four site themes gently", "SCR-MENU-03 credits, post-ending credits")

HAPTICS = [
    {"id": "HAP-001", "event": "Ingredient pick, slot snap, focus-tick reward, Echo Shard", "pattern": "Single 8 ms light tap", "strength": "Light", "support": "Gamepad rumble (Steam Deck / controller); never keyboard/mouse", "off": "Settings > Haptics toggle (default Off)"},
    {"id": "HAP-002", "event": "Valid/clean/resonant brew, Dewdrop seal fill", "pattern": "Two 12 ms taps, 80 ms apart", "strength": "Medium", "support": "Gamepad rumble; never keyboard/mouse", "off": "Settings > Haptics toggle (default Off)"},
    {"id": "HAP-003", "event": "Listen completion, request vignette climax, chapter restoration, finale, ending", "pattern": "Soft 20 ms pulse, 100 ms gap, soft 30 ms pulse", "strength": "Medium-soft", "support": "Gamepad rumble; never keyboard/mouse", "off": "Settings > Haptics toggle (default Off)"},
    {"id": "HAP-004", "event": "Soft Fizzle comfort", "pattern": "Single 25 ms very low pulse", "strength": "Very soft", "support": "Gamepad rumble; never keyboard/mouse", "off": "Settings > Haptics toggle (default Off)"},
]

CAPTURES = [
    {"id": "AST-SHOT-001", "name": "Store screenshot 1 — Shop hub restored", "type": "Screenshot capture", "source": "Real in-engine capture planned from final build; not generated", "spec": "1920x1080 PNG, 16:9, no text added", "used": "Steam store screenshot 1", "status": "Source only — capture at beta"},
    {"id": "AST-SHOT-002", "name": "Store screenshot 2 — Resonance Ring crafting", "type": "Screenshot capture", "source": "Real in-engine capture planned from final build; not generated", "spec": "1920x1080 PNG, 16:9, no text added", "used": "Steam store screenshot 2", "status": "Source only — capture at beta"},
    {"id": "AST-SHOT-003", "name": "Store screenshot 3 — Whispering Verge Listen moment", "type": "Screenshot capture", "source": "Real in-engine capture planned from final build; not generated", "spec": "1920x1080 PNG, 16:9, no text added", "used": "Steam store screenshot 3", "status": "Source only — capture at beta"},
    {"id": "AST-SHOT-004", "name": "Store screenshot 4 — Request outcome / Morrow's laugh", "type": "Screenshot capture", "source": "Real in-engine capture planned from final build; not generated", "spec": "1920x1080 PNG, 16:9, no text added", "used": "Steam store screenshot 4", "status": "Source only — capture at beta"},
    {"id": "AST-SHOT-005", "name": "Store screenshot 5 — Recipe Journal", "type": "Screenshot capture", "source": "Real in-engine capture planned from final build; not generated", "spec": "1920x1080 PNG, 16:9, no text added", "used": "Steam store screenshot 5", "status": "Source only — capture at beta"},
    {"id": "AST-SHOT-006", "name": "Store screenshot 6 — Final choice", "type": "Screenshot capture", "source": "Real in-engine capture planned from final build; not generated", "spec": "1920x1080 PNG, 16:9, no text added", "used": "Steam store screenshot 6", "status": "Source only — capture at beta"},
    {"id": "AST-VIDEO-001", "name": "Preview video capture", "type": "Video capture plan", "source": "Real in-engine capture planned from final build; storyboard in release-legal.md", "spec": "25 s, 1920x1080, 30 fps H.264 MP4; captured gameplay only", "used": "Steam preview video", "status": "Source only — capture at beta"},
]

# ---------------------------------------------------------------------------
# COUNTS AND COVERAGE HELPERS
# ---------------------------------------------------------------------------
ALL_VISUAL_NONSTORE = ENV + CHARS + INGREDIENTS_ASSETS + OBJECTS + VFX_ASSETS + UI
ALL_STORE = STORE
GENERATED_SHEETS = [a for a in ANIMS if a["sheet"]]
PROCEDURAL_ANIMS = [a for a in ANIMS if not a["sheet"]]
SFX_VARIANTS = []  # filled by build_assets; this list is derived in helper below


def sfx_variant_rows():
    rows = []
    for b in SFX_BASES:
        for v in range(1, b["variants"] + 1):
            rows.append({"base": b, "variant": v, "file_id": f"{b['id']}-v{v}"})
    return rows


def counts():
    sv = sfx_variant_rows()
    nonstore = len(ALL_VISUAL_NONSTORE)
    sheets = len(GENERATED_SHEETS)
    store = len(ALL_STORE)
    total_gen = nonstore + sheets + len(sv) + len(MUSIC) + store
    source_only = len(FONTS) + len(HAPTICS) + len(PROCEDURAL_ANIMS) + len(CAPTURES)
    return {
        "visual_nonstore": nonstore, "env": len(ENV), "chars": len(CHARS), "ingredients": len(INGREDIENTS_ASSETS),
        "objects": len(OBJECTS), "vfx": len(VFX_ASSETS), "ui": len(UI), "store": store, "sheets": sheets,
        "sfx_bases": len(SFX_BASES), "sfx_variants": len(sv), "music": len(MUSIC), "anims": len(ANIMS),
        "procedural_anims": len(PROCEDURAL_ANIMS), "source_only": source_only, "fonts": len(FONTS),
        "haptics": len(HAPTICS), "captures": len(CAPTURES), "total_generated": total_gen,
    }


if __name__ == "__main__":
    import json
    print(json.dumps(counts(), indent=2))
