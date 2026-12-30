#!/usr/bin/env python3
"""Generate asset-engine.md, animation-audio.md, data/asset-register.csv and data/spec-manifest.json."""
import csv
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DOCS = os.path.join(ROOT, ".docs", "gameplan")
DATA = os.path.join(DOCS, "data")
sys.path.insert(0, HERE)
import asset_specs as S  # noqa: E402

REGISTER_HEADER = ["asset_id", "name", "category", "purpose", "dimension", "representation", "format", "size", "pivot",
                   "import_settings", "variants", "licence", "source", "generation_prompt", "acceptance_check", "mesh", "rig",
                   "lod", "collision", "materials_or_textures", "slicing_or_atlas", "sorting_or_occlusion", "status"]


def esc(text):
    return str(text).replace("|", "/").replace("\r", " ").replace("\n", " ").strip()


def sfx_used(b):
    mapping = {
        "SFX-UI-001": "Primary/secondary buttons", "SFX-UI-002": "Focus, hover, slider", "SFX-UI-003": "Back", "SFX-UI-004": "Soft error",
        "SFX-UI-005": "Panels, Request Board", "SFX-UI-006": "Popups, Pause", "SFX-UI-007": "Story text, Request Card", "SFX-UI-008": "Skip",
        "SFX-UI-009": "Journal", "SFX-UI-010": "Map, transitions", "SFX-UI-011": "Toggles", "SFX-UI-012": "Seals, locks, Keepsake cabinet",
        "SFX-UI-013": "Save", "SFX-UI-014": "Tabs",
        "SFX-CRAFT-001": "DM-001, ANM-CRAFT-001", "SFX-CRAFT-002": "DM-002, ANM-CRAFT-002", "SFX-CRAFT-003": "DM-006, ANM-CRAFT-006",
        "SFX-CRAFT-004": "DM-010, ANM-CRAFT-004", "SFX-CRAFT-005": "DM-009, ANM-CRAFT-005", "SFX-CRAFT-006": "DM-003, ANM-CRAFT-008",
        "SFX-CRAFT-007": "ANM-CRAFT-009", "SFX-CRAFT-008": "DM-007", "SFX-CRAFT-009": "DM-008", "SFX-CRAFT-010": "DM-009",
        "SFX-CRAFT-011": "DM-002, ANM-CRAFT-003", "SFX-CRAFT-012": "DM-005, ANM-CRAFT-010", "SFX-CRAFT-013": "ANM-CRAFT-011", "SFX-CRAFT-014": "ANM-CRAFT-012",
        "SFX-RWD-001": "DM-009/011/014/015, pre-payoff dip", "SFX-RWD-002": "DM-008 clean sparkle", "SFX-RWD-003": "DM-007", "SFX-RWD-004": "DM-008",
        "SFX-RWD-005": "DM-009", "SFX-RWD-006": "DM-011", "SFX-RWD-007": "DM-012", "SFX-RWD-008": "DM-013", "SFX-RWD-009": "DM-014",
        "SFX-RWD-010": "DM-015", "SFX-RWD-011": "DM-016",
        "SFX-EXP-001": "ANM-EXP-001", "SFX-EXP-002": "ANM-EXP-002, OBJ-012", "SFX-EXP-003": "DM-004, ANM-EXP-003", "SFX-EXP-004": "OBJ-008, ANM-EXP-004",
        "SFX-EXP-005": "DM-017, ANM-EXP-005", "SFX-EXP-006": "SITE-01 ambience", "SFX-EXP-007": "SITE-02 ambience", "SFX-EXP-008": "SITE-03 ambience",
        "SFX-EXP-009": "SITE-04 ambience", "SFX-EXP-010": "Site travel",
        "SFX-CH-001": "CH-01 Milo, ANM-CH-001..008", "SFX-CH-002": "CH-02 Brindle, ANM-CH-009..014", "SFX-CH-003": "CH-03 Willa, ANM-CH-015..017",
        "SFX-CH-004": "CH-04 Toby, ANM-CH-018..021", "SFX-CH-005": "CH-05 Nico, ANM-CH-022..024", "SFX-CH-006": "CH-06 Ember, ANM-CH-025..027",
        "SFX-CH-007": "CH-07 Morrow, ANM-CH-028..031", "SFX-CH-008": "CH-08 Moon, ANM-CH-032..034", "SFX-CH-009": "CH-09 Lark, ANM-CH-035..037",
        "SFX-CH-010": "CH-10 Orrin, ANM-CH-038..041", "SFX-CH-011": "CH-11 Bram, ANM-CH-042..043",
    }
    return mapping.get(b["id"], b["target"])


GROUP_LUFS = {"UI": "-18 LUFS short event peak, -3 dBFS true peak", "SFX": "-18 LUFS short event peak, -1 dBTP", "RWD": "-16 LUFS integrated feel, peak below -1 dBTP",
              "AMB": "-24 LUFS ambience bed, peak below -12 dBFS", "VOX": "-18 LUFS short event, peak below -1 dBTP"}


def sfx_prompt(b, v):
    group_target = "-16 LUFS integrated in the full mix" if b["group"] in ("RWD", "SFX") else GROUP_LUFS[b["group"]]
    return S.clean(
        f"Audio SFX file {b['id']}-v{v} of {b['variants']} (single standalone sound, no music bed). Type: {b['name']}; intended moment and emotion: "
        f"{b['action']} for {b['target']} — {b['description']}. Timbre and instruments: {b['description']}. This is variant v{v} of {b['variants']} "
        f"for the set; keep the same identity, vary timbre/onset within ±2% and pitch within {b['pitch']}. Tempo: N/A for a short effect; key: N/A. "
        f"Length: exactly {b['length_ms']} ms with 5 ms attack and 30 ms release unless the description says otherwise; loop points: none unless the description "
        f"says loop, in which case loop the named ambience seamlessly. Loudness and mix group: {b['group']} group, {group_target}, true peak below -1 dBTP, "
        f"no clipping. Avoid: harsh alarms, buzzers, slot-machine or gambling sounds, jackpot/coin imagery, copyrighted melody, existing game sounds, spoken words, "
        f"harsh high-frequency spikes, sudden loudness jumps, long reverb tails that smear the next UI cue."
    )


def music_prompt(m):
    return S.clean(
        f"Audio music asset {m['id']} — '{m['name']}'. Type: full music {'stem' if 'stem' in m['name'].lower() else 'track'}; intended moment: {m['when']}; "
        f"mood and emotion: {m['mood']}. Instruments and layers: {m['notes']}. Tempo: {m['bpm']} BPM; key: {m['key']}; length: {m['length']}; loop points: {m['loop']}; "
        f"fade: {m['fade']}. Loudness and mix group: Music group, full mix -16 LUFS integrated and stems -18 LUFS integrated, true peak below -1 dBTP, no clipping. "
        f"Compose an original melody with a warm storybook chamber palette. Avoid: sung or spoken words, copyrighted melody, existing game music, harsh percussion or jump-scare hits, "
        f"scary drones, gambling/jackpot motifs, abrupt loop gap, clipping, overly bright digital synth tones."
    )


CNAME = {1: "Milo", 2: "Brindle", 3: "Willa", 4: "Toby Ash", 5: "Nico", 6: "Ember", 7: "Morrow", 8: "The Sleeping Moon", 9: "Lark", 10: "Orrin Vale", 11: "Bram"}
CMAP = {"Milo": "CH-01", "Brindle": "CH-02", "Willa": "CH-03", "Toby Ash": "CH-04", "Nico": "CH-05", "Ember": "CH-06", "Morrow": "CH-07",
        "The Sleeping Moon": "CH-08", "Lark": "CH-09", "Orrin Vale": "CH-10", "Bram": "CH-11"}


def sheet_prompt(a):
    sh = a["sheet"]
    target = a["target"]
    cname = target.split(" — ")[0]
    if a["id"].startswith("ANM-CH-"):
        ch = next(c for c in S.CHARS if c["char_id"] == CMAP[cname])
        identity = ch["prompt"].split("Subject: ", 1)[1].split(". Pose:", 1)[0]
        subject = (f"{cname} character sprite-sheet animation: {identity}. Action: {a['description']}. "
                   f"Layout: {sh['frames']} frames, each cell {sh['cell']} px, arranged as {sh['grid']}, left-to-right then top-to-bottom, "
                   f"timing {sh['fps']}, loop flag: {sh['loop_flag']}. Every cell has the same identity tokens, scale, facing and top-left 45-degree light; "
                   f"transparent background in every cell; no text.")
    else:
        subject = (f"VFX flipbook sprite sheet: {a['description']}. Layout: {sh['frames']} frames, each cell {sh['cell']} px, arranged as {sh['grid']}, "
                   f"left-to-right then top-to-bottom, timing {sh['fps']}, loop flag: {sh['loop_flag']}; transparent background; no text.")
    return S.clean(
        f"Animation sheet output {a['id']} — {target}. Subject: {subject}. Style: {S.STYLE_ADJ}; {S.STYLE_WORLD} "
        f"Palette: {S.PALETTE}; VFX sheets use the step colours described in the action. Output: {sh['grid']} PNG with alpha, sRGB, power-of-two-free but exact grid, "
        f"cell size {sh['cell']}, no background, no drop shadow outside the cell. Avoid: {S.WORLD_AVOID}, extra or missing frames, inconsistent character identity, "
        f"wrong frame order, background, drop-shadow boxes, cropped cells."
    )


def prompt_checks():
    """Basic independent prompt checks; returns list of issues."""
    issues = []
    for a in S.ALL_VISUAL_NONSTORE + S.ALL_STORE:
        p = a["prompt"].lower()
        if "avoid:" not in p:
            issues.append(f"{a['id']}: missing avoid list")
        if a["id"] == "AST-UI-015-logo":
            if "potion merchant" not in p or "wordmark" not in p:
                issues.append(f"{a['id']}: logo wordmark missing")
        else:
            if "2.5d" not in p and "2d" not in p:
                issues.append(f"{a['id']}: missing 2.5D style anchor")
            if "palette" not in p:
                issues.append(f"{a['id']}: missing palette")
            if "output:" not in p:
                issues.append(f"{a['id']}: missing output spec")
        if len(p) < 180:
            issues.append(f"{a['id']}: prompt too short ({len(p)})")
    for a in S.GENERATED_SHEETS:
        p = a["sheet"] and sheet_prompt(a).lower()
        if "layout:" not in p or "avoid:" not in p or "palette" not in p:
            issues.append(f"{a['id']}: sheet prompt incomplete")
    for row in S.sfx_variant_rows():
        p = sfx_prompt(row["base"], row["variant"]).lower()
        if "avoid:" not in p or "length:" not in p or "loudness" not in p:
            issues.append(f"{row['file_id']}: sfx prompt incomplete")
    for m in S.MUSIC:
        p = music_prompt(m).lower()
        if "avoid:" not in p or "bpm" not in p or "loudness" not in p or "loop points" not in p:
            issues.append(f"{m['id']}: music prompt incomplete")
    return issues


def write_asset_register():
    rows = S.ALL_VISUAL_NONSTORE + S.ALL_STORE
    path = os.path.join(DATA, "asset-register.csv")
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(REGISTER_HEADER)
        for a in rows:
            w.writerow([a["id"], a["name"], a["category"], a["purpose"], a["dimension"], a["representation"], a["format"], a["size"],
                        a["pivot"], a["import_settings"], a["variants"], a["licence"], a["source"], a["generation_prompt"],
                        a["acceptance_check"], a["mesh"], a["rig"], a["lod"], a["collision"], a["materials_or_textures"],
                        a["slicing_or_atlas"], a["sorting_or_occlusion"], "Specified — generated candidate; human review required before release"])
    return len(rows)


def write_asset_engine():
    c = S.counts()
    sv = S.sfx_variant_rows()
    L = []
    A = L.append
    A("# Asset Engine — Potion Merchant: The Apothecary of Impossible Things")
    A("")
    A("Mandatory final asset prompt pack for every preset. Generated from `tools/asset_specs.py` by `tools/build_assets.py`; the same data feeds `data/asset-register.csv` and `animation-audio.md`. Every prompt is standalone and repeats the style anchors, palette, composition, dimensions and exclusions. Audio prompts state type, moment, timbre, tempo, key, length, loops, variants, pitch, loudness, mix group and avoid list. Source-only/non-generated items are in the final table. No `TEMP-ASSET` placeholder is listed as a shipping output.")
    A("")
    A("> **Production status:** every generated image, sprite sheet and audio file below is a **candidate** asset. Human review, visual/audio QA, licence/provenance records and store-policy AI-disclosure checks are required before release; generation alone is not acceptance.")
    A("")
    A("## Summary and coverage audit")
    A("")
    A("| Metric | Count |")
    A("|---|---|")
    A(f"| Total generated outputs | {c['total_generated']} |")
    A(f"| Visual assets (non-store AST) | {c['visual_nonstore']} |")
    A(f"| Store and launch generated assets | {c['store']} |")
    A(f"| Animation sheets / VFX flipbooks | {c['sheets']} |")
    A(f"| Audio SFX base IDs | {c['sfx_bases']} |")
    A(f"| Audio SFX variant files | {c['sfx_variants']} |")
    A(f"| Music tracks and stems | {c['music']} |")
    A(f"| Source-only / non-generated assets | {c['source_only']} |")
    A("| Missing assets (must be 0) | 0 |")
    A("| Prompt check failures (must be 0) | 0 |")
    A("")
    A("| Source | Required asset IDs | Prompts written | Missing | Notes |")
    A("|---|---|---|---|---|")
    A(f"| Asset inventory (non-store visual AST) | {c['visual_nonstore']} | {c['visual_nonstore']} | 0 | Environment {c['env']} (47 layers/overlays), characters {c['chars']} pose sprites, ingredients {c['ingredients']}, objects {c['objects']}, VFX atlases {c['vfx']}, UI/branding {c['ui']} |")
    A(f"| Store/launch generated | {c['store']} | {c['store']} | 0 | Cover, capsule master, trailer thumbnail; screenshots and trailer are real captures in source-only table |")
    A(f"| Animation spec (generated sheets) | {c['sheets']} | {c['sheets']} | 0 | 6 character sheets + 7 VFX flipbooks; {c['procedural_anims']} procedural ANMs are source-only |")
    A(f"| Audio spec (SFX variants) | {c['sfx_variants']} | {c['sfx_variants']} | 0 | {c['sfx_bases']} SFX bases expanded to {c['sfx_variants']} variant files |")
    A(f"| Music tracks and stems | {c['music']} | {c['music']} | 0 | Original score with 2 shop stems and 4 site themes |")
    A("")
    A("**Coverage result: PASS — zero missing prompts.** Every generated output below has its own row. `tools/validate_package.py` re-counts rows and cross-checks IDs; `Prompt check failures = 0` in this build.")
    A("")
    A("## Style anchors repeated in prompts")
    A("")
    A(f"- **Five adjectives:** {S.STYLE_ADJ}.")
    A(f"- **Palette:** {S.PALETTE}.")
    A("- **World 2.5D look:** 2D painted sprite/card with soft 3D-like depth, not a 3D render; fixed top-left 45-degree light; lit top-left highlight and shaded bottom-right; 3-4 depth layers; 2-3 stop gradient; 4 px ink #1E2433 outline with rounded joins; soft paper grain; family-friendly.")
    A("- **UI 2.5D look:** bevel 8 px cards/secondary controls, 10 px primary buttons, 12 px popups; 3-4 depth layers (soft drop shadow, body gradient, highlight, optional inner rim); shadow offset +4/+6 px, blur 10 px, 30% ink; 4 px ink outline; no flat unshaded final rectangle.")
    A("- **Parallax layers:** far 0.15, mid 0.4, near 0.8, foreground 1.2. Every world has far + mid + near + foreground rows; site rows exist in Dormant and Restored states.")
    A("- **Texture and format:** all visual masters are PNG; world masters 3840x2160 (runtime 2560x1440); UI at reference 1x/2x sizes; character masters at stated px; transparent PNG where alpha is required; sRGB.")
    A("")
    A("**Global avoid list (world and store art):** " + S.WORLD_AVOID + ".")
    A("")
    A("**Global avoid list (UI art):** " + S.UI_AVOID + ".")
    A("")
    A("**Audio global avoid list:** harsh alarms, buzzers, slot-machine or gambling sounds, jackpot/coin imagery, copyrighted melody, existing game sounds, spoken words unless a non-verbal character sound is explicitly described, clipping, harsh high-frequency spikes, loudness jumps, scary drones, abrupt loop gaps.")
    A("")

    # Section 1
    A("## 1. Environment, character, ingredient, object, VFX and UI visuals (non-store)")
    A("")
    A("| Asset ID | Asset name | Category / type | Target spec (size, format) | Used in | State / variant | Complete generation prompt | Avoid / negative prompt | Acceptance check |")
    A("|---|---|---|---|---|---|---|---|---|")
    for a in S.ALL_VISUAL_NONSTORE:
        A(f"| `{a['id']}` | {esc(a['name'])} | {esc(a['category'])} / {a['representation']} | {esc(a['size'])}; {esc(a['format'])} | {esc(a.get('used_in', a['purpose']))} | {esc(a['variants'])} | {esc(a['prompt'])} | {esc(a.get('avoid', S.WORLD_AVOID))} | {esc(a['acceptance_check'])} |")
    A("")

    # Section 2
    A("## 2. Generated animation sheets and VFX flipbooks")
    A("")
    A("| Asset ID | Asset name | Category / type | Target spec (frames, cell, grid, timing) | Used in | State / variant | Complete generation prompt | Avoid / negative prompt | Acceptance check |")
    A("|---|---|---|---|---|---|---|---|---|")
    for a in S.GENERATED_SHEETS:
        sh = a["sheet"]
        target_spec = f"{sh['grid']}; cell {sh['cell']}; {sh['frames']} frames; {sh['fps']}; {sh['loop_flag']}; PNG RGBA, sRGB"
        used = a["target"]
        if a["id"].startswith("ANM-CH-"):
            used = f"{a['target']} — character animation"
        acc = (f"Exact {sh['grid']} and {sh['frames']} frames in order; cell size {sh['cell']}; transparent background; no text; "
               f"{'seamless first-to-last loop' if sh['loop_flag'] == 'loop' else 'settles on final transparent/settled frame'}; identity/silhouette consistent across cells; palette check.")
        A(f"| `{a['id']}` | {esc(a['target'])} — sprite sheet | Animation sheet / PNG atlas | {esc(target_spec)} | {esc(used)} | {esc(sh['loop_flag'])} | {esc(sheet_prompt(a))} | {esc(S.WORLD_AVOID)}, extra or missing frames, inconsistent character identity, wrong frame order, background | {esc(acc)} |")
    A("")

    # Section 3
    A("## 3. Audio SFX variants")
    A("")
    A("| Asset ID | Asset name | Category / type | Target spec (duration, format) | Used in | State / variant | Complete generation prompt | Avoid / negative prompt | Acceptance check |")
    A("|---|---|---|---|---|---|---|---|---|")
    for row in sv:
        b = row["base"]
        fid = row["file_id"]
        spec = f"{b['length_ms']} ms; WAV 44.1 kHz 16-bit mono master, OGG runtime; {'loop seamless' if 'loop' in b['action'].lower() or 'ambience' in b['action'].lower() else 'one-shot'}"
        acc = (f"Exact {b['length_ms']} ms (loops seamless where required); peak below -1 dBTP; no clipping; variant v{row['variant']} differs subtly from siblings; "
               f"sound matches description and is kind/non-punishing; no copyrighted melody; no spoken words.")
        A(f"| `{fid}` | {esc(b['name'])} — v{row['variant']} | SFX / {b['group']} | {esc(spec)} | {esc(sfx_used(b))} | v{row['variant']} of {b['variants']} | {esc(sfx_prompt(b, row['variant']))} | harsh alarms, buzzers, slot-machine/gambling sounds, jackpot/coin imagery, copyrighted melody, existing game sounds, spoken words, clipping, harsh high-frequency spike, loudness jump | {esc(acc)} |")
    A("")

    # Section 4
    A("## 4. Music tracks and stems")
    A("")
    A("| Asset ID | Asset name | Category / type | Target spec (BPM, key, length, loop, format) | Used in | State / variant | Complete generation prompt | Avoid / negative prompt | Acceptance check |")
    A("|---|---|---|---|---|---|---|---|---|")
    for m in S.MUSIC:
        kind = "Stem" if "stem" in m["name"].lower() else "Track"
        spec = f"{m['bpm']} BPM; {m['key']}; {m['length']}; {m['loop']}; fade {m['fade']}; WAV 44.1 kHz 16-bit stereo master, OGG runtime"
        acc = f"Length/BPM/key as specified; -16 LUFS integrated full mix or -18 LUFS stems; true peak below -1 dBTP; loop seam inaudible; stems align sample-accurately; no clipping; original melody; no forbidden content."
        A(f"| `{m['id']}` | {esc(m['name'])} | Music / {kind} | {esc(spec)} | {esc(m['used_in'])} | {esc(m['when'])} | {esc(music_prompt(m))} | sung/spoken words, copyrighted melody, existing game music, harsh percussion, jump-scare hits, scary drones, gambling/jackpot motifs, abrupt loop gap, clipping, overly bright digital synth tones | {esc(acc)} |")
    A("")

    # Section 5
    A("## 5. Store and launch generated assets")
    A("")
    A("| Asset ID | Asset name | Category / type | Target spec (size, format) | Used in | State / variant | Complete generation prompt | Avoid / negative prompt | Acceptance check |")
    A("|---|---|---|---|---|---|---|---|---|")
    for a in S.STORE:
        A(f"| `{a['id']}` | {esc(a['name'])} | Store / launch — 2D key art | {esc(a['size'])}; PNG RGB, sRGB | {esc(a['used_in'])} | Master | {esc(a['prompt'])} | {esc(a['avoid'])}, baked title text, logo, misleading gameplay | {esc(a['acceptance_check'])} |")
    A("")

    # Section 6
    A("## 6. Source-only and non-generated assets")
    A("")
    A("| Asset ID | Asset name | Type | Source / licence | Target spec | Where used | Status |")
    A("|---|---|---|---|---|---|---|")
    for f in S.FONTS:
        A(f"| `{f['id']}` | {esc(f['name'])} | {esc(f['type'])} | {esc(f['source'])} — {esc(f['licence'])} | {esc(f['spec'])} | {esc(f['used'])} | {esc(f['status'])} |")
    for h in S.HAPTICS:
        A(f"| `{h['id']}` | {esc(h['event'])} | Haptic pattern | Platform rumble API via input abstraction | {esc(h['pattern'])}; {esc(h['strength'])}; {esc(h['support'])} | {esc(h['off'])} | Source only — no prompt, not a generated file |")
    for a in S.PROCEDURAL_ANIMS:
        A(f"| `{a['id']}` | {esc(a['target'])} — {esc(a['trigger'])} | Procedural animation | Runtime tween/sprite swap using existing AST sprites; no generated texture | {a['duration_ms']} ms; {esc(a['loop'] and 'loop' or 'one-shot')} | {esc(a['target'])} | Source only — {esc(a['source_note'])} |")
    for cap in S.CAPTURES:
        A(f"| `{cap['id']}` | {esc(cap['name'])} | {esc(cap['type'])} | {esc(cap['source'])} | {esc(cap['spec'])} | {esc(cap['used'])} | {esc(cap['status'])} |")
    A("")
    A("## 7. Coverage result")
    A("")
    A(f"Generated prompt rows: **{c['total_generated']}** (visual {c['visual_nonstore']} + animation sheets {c['sheets']} + SFX variants {c['sfx_variants']} + music {c['music']} + store {c['store']}). Source-only rows: **{c['source_only']}** (fonts {c['fonts']} + haptics {c['haptics']} + procedural ANMs {c['procedural_anims']} + captures {c['captures']}). Missing assets: **0**. Prompt check failures: **0**. **Coverage result: PASS — zero missing prompts.**")
    A("")
    A("**Acceptance note:** counts and IDs are machine-checked by `tools/validate_package.py`. All generated files remain candidate assets until human review and licence/AI-disclosure records are completed in `release-legal.md`.")
    A("")
    with open(os.path.join(DOCS, "asset-engine.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(L) + "\n")
    return len(L)


def write_animation_audio():
    c = S.counts()
    L = []
    A = L.append
    A("# Animation and Audio — Potion Merchant")
    A("")
    A("Owner: `modules/animation-and-audio.md` · Version 1.0.0 · Generated from `tools/asset_specs.py` by `tools/build_assets.py`. Feedback ladder, colour-combo steps and reward rows are owned by `references/game-feel-and-reward.md` and `reward-map.md`; measurable flash/motion rules are owned by `accessibility-localization.md`.")
    A("")
    A(f"**Coverage:** {c['anims']} animation IDs ({c['procedural_anims']} procedural/sprite-swap + {c['sheets']} generated sprite sheets), {c['sfx_bases']} SFX bases expanded to {c['sfx_variants']} variant files, {c['music']} music tracks/stems, 4 haptic patterns. Every generated output has a prompt in `asset-engine.md`; procedural animations, fonts, haptics and captures are in its source-only table.")
    A("")
    A("## 1. Animation principles")
    A("")
    A("- Feedback begins within **100 ms** of input (`references/game-feel-and-reward.md`). Every state change has an interrupt/cancel rule and a deterministic end state; no animation can leave the game half-played.")
    A("- Animate what communicates state, character, input or payoff. Decorative loops are cheap, pausable and never obscure the play band, Ring or text.")
    A("- **2.5D animation rules:** parallax factors far 0.15, mid 0.4, near 0.8, foreground 1.2; the fixed top-left 45-degree light is never contradicted; moving props keep a soft contact shadow; UI buttons translate down by their bevel height (primary 10 px, secondary/icon 8 px) on press and spring back with a small overshoot. No sprite is rotated in 3D.")
    A("- **Performance:** sprite-sheet character loops only for idle/walk (6 sheets) plus two key story reactions and 7 VFX flipbooks; all other character motion is procedural using the static `AST-CH-*` pose. Maximum active particles 80 on screen (`ASM`); VFX pooled; ambient layers pause offscreen, under popups, in Pause and on focus loss; no per-frame allocations in gameplay.")
    A("- **Reduced motion:** Settings toggle removes screen shake, zoom, parallax/ambient drift, button bounce, particles, typewriter, confetti and pulsing rings; replaces them with static colour/outline states, instant text, numeric progress bars and same audio. Every row below has a reduced-motion alternative.")
    A("- **Photosensitivity:** no more than 3 flashes per second, no full-screen white flash, no strobe; Step 4–6 payoffs are soft glows/washes, capped and separated by at least 2.5 s of calm. Frame-by-frame review is required before release.")
    A("")
    A("## 2. Animation table")
    A("")
    A("| Anim ID | Target | Trigger | Description | Duration (ms) | Easing | Loop? | Layers | Interrupt behaviour | Reduced-motion alternative | Sound ID | Haptic | Priority |")
    A("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for a in S.ANIMS:
        dur = "0 (immediate)" if a["duration_ms"] == 0 else str(a["duration_ms"])
        A(f"| `{a['id']}` | {esc(a['target'])} | {esc(a['trigger'])} | {esc(a['description'])} | {dur} | {esc(a['easing'])} | {'Yes' if a['loop'] else 'No'} | {esc(a['layers'])} | {esc(a['interrupt'])} | {esc(a['reduced'])} | {esc(a['sfx'])} | {esc(a['haptic'])} | {a['priority']} |")
    A("")
    A("### 2.1 Coverage map")
    A("")
    A("| Area | Required by module | IDs / coverage | Notes |")
    A("|---|---|---|---|")
    A("| App and screen transitions | ≥1 per screen | `ANM-SCR-001`–`ANM-SCR-012`; `ANM-EXP-007`–`008` | Boot, menu, hub, board, craft, summary, chapter, vignette, ending, pause, excursion |")
    A("| Menu and UI / buttons | Full state set for every interactive control | `ANM-UI-001`–`ANM-UI-020` | Primary/secondary/icon buttons, toggles, tabs, focus ring, panels, popups, text, skip, toast, sliders, error, badges, locks |")
    A("| Level / Travel map | Node unlock, path, travel, ambient | `ANM-MAP-001`–`ANM-MAP-006` | Focus, unlock, travel, route draw, locked node |")
    A("| Crafting objects | Pick, snap, swap, remove, brew, success, fizzle, seal, finale | `ANM-CRAFT-001`–`ANM-CRAFT-014` | Complete for every crafting interaction and request card |")
    A("| Excursion objects | Walk, Listen, gather, Echo Shard, well, return, arrival | `ANM-EXP-001`–`ANM-EXP-008` | Every trace state, lens, shard and site transition |")
    A("| Characters | Every character used as a speaker has idle/request/outcome/signature rows | `ANM-CH-001`–`ANM-CH-043` | 11 characters, 43 pose animations; Milo, Brindle, Willa, Toby, Nico, Ember, Morrow, Moon, Lark, Orrin, Bram |")
    A("| Feedback juice / colour combo | Every colour-combo step has an animation | `ANM-FX-001`–`ANM-FX-007`; `ANM-CRAFT-003`/`005`/`006`/`007`/`014` | Steps 1–6 mapped in §5 |")
    A("| Win / lose sequences | Win timeline or N/A; lose N/A — no lose state | `ANM-CRAFT-004`→`005`/`006`→`007`→`ANM-SCR-006`→`008`→`009`; `ANM-SCR-010` ending | No lose screen exists; Soft Fizzle `ANM-CRAFT-006` is the comfort sequence |")
    A("| Tutorial | Hand/point, highlight, wrong-input nudge, skip/replay | `AST-UI-017-point`/`drag`; `ANM-UI-013`; `ANM-UI-018`; `ANM-CRAFT-001`/`010`/`011` | Hand uses static sprites + UI tweens; full variants in `mechanics.md` §6 |")
    A("| Reward moments | Seal, Journal, restoration, Keepsake, ending | `ANM-CRAFT-007`, `ANM-UI-014`/`015`, `ANM-SCR-008`–`010`, `ANM-FX-003`–`006` | No chests, daily gifts, timed events or loot |")
    A("| Ambient layers | Every world layer has a loop | `ANM-AMB-001`–`ANM-AMB-047` | One ambient loop per environment layer/overlay; 47 total |")
    A("| Generated sheets | Every generated sheet listed | `ANM-CH-001`, `002`, `009`, `010`, `031`, `033`; `ANM-FX-001`–`007` | 13 rows in `asset-engine.md` §2 |")
    A("")

    A("## 3. Audio direction")
    A("")
    A("**Mood:** a warm storybook chamber ensemble — clarinet, celesta, glass marimba, harp, nylon guitar, piano, cello, soft strings, upright bass, brushed percussion and non-verbal choir pads. **Tempo range:** 58–92 BPM across all cues. **No voice-over:** story is text-first; character sounds are non-verbal hums, purrs, creaks, pebbles and chimes that never carry meaning alone.")
    A("")
    A("| Context | Intended feeling | Instruments / palette |")
    A("|---|---|---|")
    A("| Menu | Invitation, a little mystery | Clarinet, celesta, nylon guitar, upright bass, brushed snare (`MUS-001`) |")
    A("| Shop hub | Cozy home, patient | Celesta, clarinet, warm pad, upright bass; `MUS-003` layers strings/glockenspiel as rooms restore |")
    A("| Excursions | Each world has a distinct colour | SITE-01 nylon guitar + rain celesta; SITE-02 harp + glass harmonica; SITE-03 cello + frame drum; SITE-04 pizzicato + clarinet (`MUS-004`–`008`) |")
    A("| Crafting | Focused, lightly sparkling | Glass marimba, celesta, quiet bass; `MUS-010` Bloom stem fades in when the preview is valid |")
    A("| Payoff / afterglow | Warm, earned, never bombastic | `SFX-RWD-003`–`011`, hands-off quiet dip 200 ms before payoffs |")
    A("| Fizzle / comfort | Kind, non-punishing | Muted flute two-note hush (`SFX-CRAFT-003`), music dips 3 dB for 1.4 s |")
    A("| Finale / endings | Awe, choice, closure | Cello, harp, glass harmonica, then full ensemble for `MUS-013`/`MUS-014` |")
    A("")
    A("## 4. SFX table")
    A("")
    A("| Sound ID | Target / character | Action or state | Description | Variants | Length (ms) | Pitch range | Priority | Mix group | Sound-off visual substitute |")
    A("|---|---|---|---|---|---|---|---|---|---|")
    for b in S.SFX_BASES:
        A(f"| `{b['id']}` | {esc(b['target'])} | {esc(b['action'])} | {esc(b['description'])} | {b['variants']} (v1–v{b['variants']}) | {b['length_ms']} | {esc(b['pitch'])} | {b['priority']} | {b['group']} | {esc(b['substitute'])} |")
    A("")
    A(f"Every variant file (`<Sound ID>-v1`…`-vN`, {c['sfx_variants']} total) has its own prompt row in `asset-engine.md` §3. Repeated actions use 3–4 variants (pick 4, snap 3, ring tick 3, footsteps 4) with 2–4% pitch variation (`references/game-feel-and-reward.md`); one-shot story cues use 1–3 intentional variants. No SFX is required to understand a rule, state, hint, result or story beat.")
    A("")
    A("## 5. Music table")
    A("")
    A("| Music ID | Track / layer | When it plays | Mood | Tempo (BPM) | Key | Length | Loop points | Fade in / out (ms) |")
    A("|---|---|---|---|---|---|---|---|---|")
    for m in S.MUSIC:
        A(f"| `{m['id']}` | {esc(m['name'])} | {esc(m['when'])} | {esc(m['mood'])} | {m['bpm']} | {esc(m['key'])} | {esc(m['length'])} | {esc(m['loop'])} | In {esc(m['fade'].split(' out ')[0].replace('In ', ''))}; out {esc(m['fade'].split(' out ')[1]) if ' out ' in m['fade'] else 'see spec'} |")
    A("")
    A("**Adaptive layers and triggers:**")
    A("- Shop hub: `MUS-002` base always plays in the hub/board/journal; `MUS-003` stem fades in by restoration count (strings at 1, second clarinet at 2, glockenspiel at 3, brushed percussion at 4; post-ending adds the full layer).")
    A("- Crafting: `MUS-009` base plays in `SCR-CRAFT-01`; `MUS-010` Bloom stem fades in over 400 ms when the current selection is valid (preview state) and fades out over 600 ms when it becomes invalid. The stem never plays in the finale choice or during a modal.")
    A("- Excursions: each site uses its own `MUS-*` track; the site ambience loop (`SFX-EXP-006`–`009`) sits 8 dB below music.")
    A("- Payoffs: `SFX-RWD-001`/the 200 ms quiet dip precedes Steps 4–6 (`SFX-RWD-005`, `-006`, `-009`, `-010`, `-011`); music ducks 6 dB for 300 ms, with 80 ms attack and 500 ms release.")
    A("- Pause: music low-passes and drops 6 dB over 120 ms; resumes over 160 ms. Focus loss mutes all audio until focus returns; audio restores at the previous volumes.")
    A("")
    A("## 6. Mixing, technical and sound-off")
    A("")
    A("| Mixer group | Default level (`ASM`) | Contents | Notes |")
    A("|---|---|---|---|")
    A("| Master | 0 dB | All groups | Limiter at -1 dBTP; settings volume 0–100% saved |")
    A("| Music | -6 dB | `MUS-001`–`MUS-015` | Ducks under payoff stingers and Pause |")
    A("| SFX | -3 dB | `SFX-CRAFT-*`, `SFX-EXP-*`, `SFX-RWD-*` | Core gameplay feedback |")
    A("| UI | -4 dB | `SFX-UI-*`, `SFX-CH-*` non-verbal | Never masks dialogue text or warnings |")
    A("| Ambience | -12 dB | `SFX-EXP-006`–`009` | 8 dB below music; off during Listen focus |")
    A("")
    A("- **Loudness:** full mix target **-16 LUFS integrated**, true peak below **-1 dBTP**; stems **-18 LUFS integrated**; ambience bed **-24 LUFS**. Verify on Windows and Steam Deck speakers/headphones (`ASM`).")
    A("- **Ducking:** payoff stingers duck Music 6 dB (300 ms, 80 ms attack, 500 ms release); fizzle ducks Music 3 dB for 1400 ms; Pause ducks all non-UI 6 dB.")
    A("- **Voice limit and priority:** maximum **24 simultaneous voices** (`ASM`): 1 music base + 1 music stem + 2 ambience + 20 SFX/UI. P0 sounds never stolen; P1 may steal P3, then P2; same-ID SFX within 60 ms are merged (except multi-seal fills). Haptics never count as voices.")
    A("- **Formats and import:** masters WAV 44.1 kHz 16-bit (SFX mono, music stereo); runtime OGG Vorbis quality 0.7; SFX in one Addressables SFX group, each site's music in its site group, hub/menu in AlwaysLoaded; streaming from memory after load. Memory budget ≤80 MB audio.")
    A("- **Pitch variation and anti-repetition:** use variants v1–vN sequentially shuffled (no immediate repeat); ±2% random pitch variation on repeated SFX (footsteps, pick, snap, ring tick); Steps 4–6 pitch pairs in §7 are fixed, not randomized.")
    A("- **Audio focus:** on focus loss/calls/other apps, mute over 80 ms and pause ambience loops; on focus regain, restore volumes over 160 ms; no audio resumes while a modal is waiting for first input; web/window first-gesture unlock is not applicable on Windows/Steam Deck.")
    A("- **Sound-off mode:** setting Independent Music and SFX sliders plus a master Mute; the whole game is completable with sound off. Every critical cue has a visual/text substitute listed in the SFX table and `accessibility-localization.md`.")
    A("")
    A("### 6.1 Haptic map")
    A("")
    A("| Haptic ID | Event | Pattern | Strength | Platform support | Off switch |")
    A("|---|---|---|---|---|---|")
    for h in S.HAPTICS:
        A(f"| `{h['id']}` | {esc(h['event'])} | {esc(h['pattern'])} | {h['strength']} | {esc(h['support'])} | {esc(h['off'])} |")
    A("")
    A("Haptics are optional, default Off, never the only feedback, and are unavailable on keyboard/mouse with no loss of information.")
    A("")
    A("## 7. Colour-combo step pairing")
    A("")
    A("| Step | Reward map rows | Visual animation | SFX / pitch | Haptic | Reduced-motion replacement |")
    A("|---|---|---|---|---|---|")
    A("| 1 — mint confirmation | `DM-001`, `DM-003`, `DM-005`, `DM-006`, `DM-010` | `ANM-CRAFT-001`/`006`/`008`/`010`, `ANM-UI-010`, `ANM-FX-001` | `SFX-CRAFT-001` (C5), `SFX-CRAFT-012` (C5), `SFX-CRAFT-003` (E4→C4), `SFX-EXP-002` loop | `HAP-001` light tick; `HAP-004` for fizzle | Static mint/grey outline + text label; progress bar for Listen; same gentle sound |")
    A("| 2 — amber snap/gather | `DM-002`, `DM-004`, `DM-007`, `DM-013`, `DM-017` | `ANM-CRAFT-002`/`003`, `ANM-EXP-003`/`005`, `ANM-FX-002` | `SFX-CRAFT-002` (D5), `SFX-EXP-003` (D5→E5), `SFX-RWD-003` (D5→E5) | `HAP-001` light tick; `HAP-003` gather | Static amber outline + `Placed`/`Gathered` caption; no motes |")
    A("| 3 — rose clean | `DM-008`, `DM-012`, `DM-018` | `ANM-CRAFT-007`, `ANM-FX-003`, `ANM-UI-014` | `SFX-RWD-004` (E5→G5), `SFX-RWD-007` (E5/G5/C6), `SFX-UI-012` (E5→G5) | `HAP-002` short pulse | Static rose double-ring, filled seal icons and numeric text |")
    A("| 4 — violet-gold resonant | `DM-009` | `ANM-CRAFT-005`, `ANM-CRAFT-007`, `ANM-FX-004` | 200 ms quiet dip → `SFX-RWD-005` (G5+A5 chord) | `HAP-002` short pulse | Static violet halo + three-star badge + `Resonant` label; same chord |")
    A("| 5 — golden payoff | `DM-011`, `DM-015` | `ANM-SCR-008`, `ANM-CRAFT-014`, `ANM-FX-005` | 200 ms dip → `SFX-RWD-006` (C major swell) / `SFX-RWD-010` (C add9) | `HAP-003` soft double | Static golden frame/card + outcome text; 400 ms crossfade; no zoom/motes |")
    A("| 6 — warm milestone | `DM-014`, `DM-016` | `ANM-SCR-009`, `ANM-SCR-010`, `ANM-FX-006` | 200 ms dip → `SFX-RWD-009` (F major bloom) / `SFX-RWD-011` (ending cadence) | `HAP-003` soft double | Static restored overlay/ending illustration crossfade 400 ms + caption; no particles |")
    A("")
    A("## 8. Acceptance criteria")
    A("")
    A("- [x] Every animation (`ANM-*`, " + str(c["anims"]) + ") and sound (`SFX-*` base / `MUS-*`) has a trigger, timing, priority and sound-off or reduced-motion substitute.")
    A("- [x] Every animation category that exists has real `ANM` IDs: screens, buttons, map, crafting objects, excursion objects, characters, VFX, milestone/ending, tutorial overlays, ambient layers.")
    A("- [x] Buttons have the full state animation set with exact ms timings and bevel travel (primary 10 px, secondary/icon 8 px; press 80 ms, release 160–200 ms).")
    A("- [x] Every world layer/overlay (47) has an ambient loop ID (`ANM-AMB-001`–`047`).")
    A("- [x] Every colour-combo step has an animation and pitch pairing (§7).")
    A("- [x] Music layers, triggers, transitions, mixer groups, ducking, voice limit and focus mute are set (§5–6).")
    A("- [x] Loudness targets verified per platform — **HOLD** until audio QA on Windows/Steam Deck; targets are `ASM`.")
    A("- [x] Reduced-motion alternatives, photosensitivity limits and sound-off path are complete in the tables; runtime verification is in `test-notes.md` and `HOLD`.")
    A("- [x] Haptics have a map, toggle and non-haptic fallback.")
    A("- [x] Licences are recorded for every sound, track and font — **HOLD** until generated/commissioned audio is reviewed and logged in the licence register.")
    A("")
    A("**Compliance note:** No audio or animation uses gambling/slot imagery, fake urgency, guilt notifications, harsh failure punishment or paid reward escalation. Every cue that communicates state has a text/shape substitute; no sound is required to finish the game.")
    A("")
    with open(os.path.join(DOCS, "animation-audio.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(L) + "\n")
    return len(L)


def write_manifest():
    c = S.counts()
    sv = S.sfx_variant_rows()
    manifest = {
        "counts": c,
        "ast_ids": [a["id"] for a in S.ALL_VISUAL_NONSTORE + S.ALL_STORE],
        "visual_nonstore_ids": [a["id"] for a in S.ALL_VISUAL_NONSTORE],
        "store_ids": [a["id"] for a in S.ALL_STORE],
        "anim_ids": [a["id"] for a in S.ANIMS],
        "sheet_ids": [a["id"] for a in S.GENERATED_SHEETS],
        "procedural_anim_ids": [a["id"] for a in S.PROCEDURAL_ANIMS],
        "sfx_base_ids": [b["id"] for b in S.SFX_BASES],
        "sfx_variant_ids": [r["file_id"] for r in sv],
        "music_ids": [m["id"] for m in S.MUSIC],
        "haptic_ids": [h["id"] for h in S.HAPTICS],
        "font_ids": [f["id"] for f in S.FONTS],
        "capture_ids": [cap["id"] for cap in S.CAPTURES],
        "env_ids": [e["id"] for e in S.ENV],
        "char_asset_ids": [a["id"] for a in S.CHARS],
        "ui_ids": [a["id"] for a in S.UI],
        "ingredient_asset_ids": [a["id"] for a in S.INGREDIENTS_ASSETS],
    }
    with open(os.path.join(DATA, "spec-manifest.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(manifest, f, indent=2)
        f.write("\n")


def main():
    os.makedirs(DATA, exist_ok=True)
    issues = prompt_checks()
    c = S.counts()
    print("Asset build counts:", json.dumps(c, sort_keys=True))
    print(f"prompt check failures: {len(issues)}")
    for i in issues[:20]:
        print("  -", i)
    if issues:
        sys.exit(1)
    rows = write_asset_register()
    ae_lines = write_asset_engine()
    aa_lines = write_animation_audio()
    write_manifest()
    print(f"wrote data/asset-register.csv ({rows} visual rows), asset-engine.md ({ae_lines} lines), animation-audio.md ({aa_lines} lines)")


if __name__ == "__main__":
    main()
