#!/usr/bin/env python3
"""Validate Potion Merchant content data and exercise the Resonance Crafting rule engine."""
import glob
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DATA = os.path.join(ROOT, ".docs", "gameplan", "data")
REQ_DIR = os.path.join(DATA, "requests")
ESSENCES = ["Rain", "Dream", "Root", "Warmth", "Mirth", "Spark", "Voice", "Hush"]
TEMPER_VALUES = ["Cool", "Warm", "Bright"]
CHAPTER_RANK = {"CHP-01": 1, "CHP-02": 2, "CHP-03": 3, "CHP-04": 4}
TIERS = {"Tutorial", "Easy", "Medium", "Hard", "Expert", "Relax", "Bonus", "Finale"}
TYPES = {"story", "relax", "bonus", "echo", "finale"}


def load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def potion_temper(selected, by_id):
    """Majority Temper; a tie is broken by the Base slot (selected[0])."""
    counts = {t: 0 for t in TEMPER_VALUES}
    for iid in selected:
        counts[by_id[iid]["temper"]] += 1
    top = max(counts.values())
    leaders = [t for t in TEMPER_VALUES if counts[t] == top]
    if len(leaders) == 1:
        return leaders[0]
    return by_id[selected[0]]["temper"]


def evaluate(selected, rule, by_id):
    """Return a result dict for a selected list of ingredient IDs in slot order."""
    errors = []
    if len(set(selected)) != len(selected):
        errors.append("duplicate ingredient in a single brew")
    unknown = [i for i in selected if i not in by_id]
    if unknown:
        errors.append(f"unknown ingredient IDs: {unknown}")
    lo, hi = rule["slots"]
    if not (lo <= len(selected) <= hi):
        errors.append(f"slot count {len(selected)} outside {lo}-{hi}")
    if errors:
        return {"valid": False, "dewdrops": 0, "temper": None, "reasons": errors, "clean": False, "minimal": False}

    essences = [by_id[i]["essence"] for i in selected]
    required = set(rule["required_essences"])
    forbidden = set(rule["forbidden_essences"])
    missing = sorted(required - set(essences))
    hit_forbidden = sorted(forbidden & set(essences))
    extra = sorted(set(essences) - required)
    exact = rule.get("exact_keepsakes") or []
    if exact and set(selected) != set(exact):
        errors.append("finale must use exactly the four Keepsakes")
    temper = potion_temper(selected, by_id) if not exact or rule["temper"] != "Any" else "Any"
    if rule["temper"] != "Any" and temper != rule["temper"]:
        errors.append(f"temper {temper} does not match required {rule['temper']}")
    if missing:
        errors.append(f"missing required essences: {missing}")
    if hit_forbidden:
        errors.append(f"contains forbidden essences: {hit_forbidden}")
    valid = not errors
    if not valid:
        return {"valid": False, "dewdrops": 0, "temper": temper, "reasons": errors, "clean": False, "minimal": False}
    if rule["type"] == "finale":
        return {"valid": True, "dewdrops": 3, "temper": temper, "reasons": [], "clean": True, "minimal": True}
    clean = len(extra) == 0
    minimal = len(selected) == len(required)
    drops = 1 + (1 if clean else 0) + (1 if clean and minimal else 0)
    return {"valid": True, "dewdrops": drops, "temper": temper, "reasons": [], "clean": clean,
            "minimal": minimal, "extra": extra, "missing": [], "forbidden": []}


def validate():
    errors = []
    ing_doc = load(os.path.join(DATA, "ingredients.json"))
    ingredients = ing_doc["ingredients"]
    by_id = {i["id"]: i for i in ingredients}
    if len(by_id) != 25:
        errors.append(f"expected 25 ingredients, found {len(by_id)}")
    if ing_doc.get("essences") != ESSENCES or ing_doc.get("tempers") != TEMPER_VALUES:
        errors.append("ingredients.json essences/tempers do not match the canonical enums")
    for ing in ingredients:
        if ing["essence"] not in ESSENCES:
            errors.append(f"{ing['id']}: invalid essence {ing['essence']}")
        if ing["temper"] not in TEMPER_VALUES:
            errors.append(f"{ing['id']}: invalid temper {ing['temper']}")
        if ing["potency"] not in (1, 2, 3):
            errors.append(f"{ing['id']}: potency must be 1-3")
        if ing["chapter"] not in CHAPTER_RANK:
            errors.append(f"{ing['id']}: unknown chapter")
        if len(ing["story"]) > 110:
            errors.append(f"{ing['id']}: story line longer than 110 characters")
    # every essence x temper combination that has an ingredient must be represented only where intended;
    # no structural requirement that all 24 cells exist (Rain has no Bright ingredient by design).

    paths = sorted(glob.glob(os.path.join(REQ_DIR, "LVL-*.json")))
    requests = []
    ids = set()
    for path in paths:
        req = load(path)
        rid = req.get("id")
        if rid in ids:
            errors.append(f"duplicate request id {rid}")
        ids.add(rid)
        requests.append(req)
        if req.get("schema_version") != "potion-request/1":
            errors.append(f"{rid}: wrong schema_version")
        if os.path.basename(path) != f"{rid}.json":
            errors.append(f"{rid}: filename mismatch")
        if req["chapter"] not in CHAPTER_RANK:
            errors.append(f"{rid}: unknown chapter")
        if req["tier"] not in TIERS:
            errors.append(f"{rid}: invalid tier {req['tier']}")
        if req["type"] not in TYPES:
            errors.append(f"{rid}: invalid type {req['type']}")
        rule = dict(req["rule"], type=req["type"])
        if not rule["required_essences"]:
            errors.append(f"{rid}: no required essences")
        if len(set(rule["required_essences"])) != len(rule["required_essences"]):
            errors.append(f"{rid}: duplicate required essences")
        for e in rule["required_essences"] + rule["forbidden_essences"]:
            if e not in ESSENCES:
                errors.append(f"{rid}: unknown essence {e}")
        if set(rule["required_essences"]) & set(rule["forbidden_essences"]):
            errors.append(f"{rid}: required and forbidden essences overlap")
        if rule["temper"] not in TEMPER_VALUES + ["Any"]:
            errors.append(f"{rid}: invalid temper {rule['temper']}")
        if rule["temper"] == "Any" and req["type"] != "finale":
            errors.append(f"{rid}: temper Any is only allowed for the finale")
        lo, hi = rule["slots"]
        if not (lo <= hi <= 4) or lo < 1:
            errors.append(f"{rid}: invalid slots {rule['slots']}")
        if req["type"] == "finale":
            if rule["slots"] != [4, 4] or len(rule["exact_keepsakes"]) != 4:
                errors.append(f"{rid}: finale must use 4 slots and exactly 4 Keepsakes")
        if len(req["canonical_solution"]) != len(set(req["canonical_solution"])):
            errors.append(f"{rid}: canonical solution has duplicates")
        for iid in req["canonical_solution"] + [x for alt in req["alternate_solutions"] for x in alt]:
            if iid not in by_id:
                errors.append(f"{rid}: unknown ingredient {iid}")
                continue
            if CHAPTER_RANK[by_id[iid]["chapter"]] > CHAPTER_RANK[req["chapter"]]:
                errors.append(f"{rid}: ingredient {iid} not available by {req['chapter']}")
        if not errors or all(rid not in e for e in errors):
            canon = evaluate(req["canonical_solution"], rule, by_id)
            if not canon["valid"]:
                errors.append(f"{rid}: canonical solution invalid: {canon['reasons']}")
            elif canon["dewdrops"] != 3:
                errors.append(f"{rid}: canonical solution must earn 3 Dewdrops, got {canon['dewdrops']}")
            for alt in req["alternate_solutions"]:
                res = evaluate(alt, rule, by_id)
                if not res["valid"] or res["dewdrops"] != 3:
                    errors.append(f"{rid}: alternate solution {alt} must be valid 3-Dewdrop, got {res}")
        for key in ("nudge", "point", "plan"):
            if not req["hints"].get(key):
                errors.append(f"{rid}: missing hint tier {key}")
        if len(req["hints"]["plan"]) > 360:
            errors.append(f"{rid}: plan hint too long")
        if not (0 < req["first_brew_3drop_target"] <= 1):
            errors.append(f"{rid}: invalid first_brew_3drop_target")
        if req["expected_minutes"] < 4 or req["expected_minutes"] > 15:
            errors.append(f"{rid}: expected_minutes outside 4-15")
        if req["type"] == "finale" and req["tier"] != "Finale":
            errors.append(f"{rid}: finale must have Finale tier")
        if req["type"] != "finale" and req["tier"] == "Finale":
            errors.append(f"{rid}: non-finale cannot have Finale tier")

    # Expected scope counts
    if len(requests) != 16:
        errors.append(f"expected 16 request JSON files, found {len(requests)}")
    samples = [r["id"] for r in requests if r["sample"]]
    if len(samples) != 8:
        errors.append(f"expected 8 fully specified sample requests, found {len(samples)}: {samples}")
    main = [r for r in requests if r["type"] not in ("relax", "bonus", "echo")]
    echo = [r for r in requests if r["type"] in ("relax", "bonus", "echo")]
    if len(main) != 12 or len(echo) != 4:
        errors.append(f"expected 12 main + 4 echo, found {len(main)} + {len(echo)}")
    for req in requests:
        if req["unlock_after"] != "START" and req["unlock_after"] not in ids:
            errors.append(f"{req['id']}: unlock_after unknown request {req['unlock_after']}")
        # unlock_after must be reachable and must not be self or later in the same main chain
    # expected 8 sample types
    sample_tiers = sorted(r["tier"] for r in requests if r["sample"])
    for required_tier in ("Tutorial", "Easy", "Medium", "Hard", "Expert", "Relax", "Bonus", "Finale"):
        if required_tier not in sample_tiers:
            errors.append(f"no fully specified sample of tier {required_tier}")

    # Rule engine unit checks
    r1_rule = {"required_essences": ["Rain", "Root"], "forbidden_essences": [], "temper": "Cool",
               "slots": [2, 3], "exact_keepsakes": [], "type": "story"}
    cases = [
        (["ING-001", "ING-006"], True, 3),
        (["ING-001", "ING-006", "ING-022"], True, 1),   # extra Hush -> not clean -> 1
        (["ING-001", "ING-022"], False, 0),             # missing Root
        (["ING-001", "ING-006", "ING-014"], True, 1),   # extra Mirth -> 1
        (["ING-001", "ING-006", "ING-014", "ING-022"], False, 0),  # 4 slots
    ]
    for sel, want_valid, want_drops in cases:
        res = evaluate(sel, r1_rule, by_id)
        if res["valid"] != want_valid or res["dewdrops"] != want_drops:
            errors.append(f"rule selftest {sel}: expected valid={want_valid} drops={want_drops}, got {res}")
    # Temper tie goes to Base
    r_tie = {"required_essences": ["Rain", "Root"], "forbidden_essences": [], "temper": "Cool",
             "slots": [2, 3], "exact_keepsakes": [], "type": "story"}
    tie = evaluate(["ING-001", "ING-007"], r_tie, by_id)  # Rain Cool + Root Warm
    if not tie["valid"] or tie["temper"] != "Cool":
        errors.append(f"tie-break selftest failed: {tie}")
    tie2 = evaluate(["ING-007", "ING-001"], r_tie, by_id)
    if tie2["valid"]:
        errors.append(f"reversed tie should be Warm and invalid for Cool: {tie2}")
    # Forbidden check
    r_forbid = {"required_essences": ["Hush", "Mirth"], "forbidden_essences": ["Spark"], "temper": "Cool",
                "slots": [2, 3], "exact_keepsakes": [], "type": "story"}
    forb = evaluate(["ING-022", "ING-014", "ING-018"], r_forbid, by_id)
    if forb["valid"]:
        errors.append("forbidden Essence should invalidate the brew")

    return errors, requests, ingredients, samples


def main():
    errors, requests, ingredients, samples = validate()
    print("Potion Merchant content validation")
    print("=" * 36)
    print(f"ingredients: {len(ingredients)} | requests: {len(requests)} | full samples: {len(samples)}")
    print(f"samples: {', '.join(samples)}")
    if errors:
        print(f"\nFAIL - {len(errors)} error(s):")
        for e in errors:
            print("  -", e)
        sys.exit(1)
    print("\nPASS - 0 errors. Resonance Crafting rule checks, canonical solutions, unlocks and scope counts pass.")


if __name__ == "__main__":
    main()
