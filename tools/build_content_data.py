#!/usr/bin/env python3
"""Emit the canonical ingredient and request JSON files from content_spec.py."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DATA = os.path.join(ROOT, ".docs", "gameplan", "data")
REQ_DIR = os.path.join(DATA, "requests")
sys.path.insert(0, HERE)
import content_spec  # noqa: E402


def write_json(path, obj):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(obj, f, indent=2, ensure_ascii=False)
        f.write("\n")


def main():
    write_json(os.path.join(DATA, "ingredients.json"), {
        "schema_version": "ingredients/1",
        "essences": content_spec.ESSENCES,
        "tempers": content_spec.TEMPER_VALUES,
        "ingredients": content_spec.INGREDIENTS,
    })
    write_json(os.path.join(DATA, "sites.json"), {"schema_version": "sites/1", "sites": content_spec.SITES, "chapters": content_spec.CHAPTERS})
    for req in content_spec.REQUESTS:
        rid = req["id"]
        chapter = req["chapter"]
        site = req["site"]
        payload = {
            "schema_version": "potion-request/1",
            "id": rid,
            "chapter": chapter,
            "site": site,
            "tier": req["tier"],
            "type": req["type"],
            "sample": req["sample"],
            "title": req["title"],
            "client": req["client"],
            "unlock_after": req["unlock_after"],
            "request_text": req["request_text"],
            "surface_problem": req["surface_problem"],
            "deeper_need": req["deeper_need"],
            "rule": {
                "required_essences": req["required_essences"],
                "forbidden_essences": req["forbidden_essences"],
                "temper": req["temper"],
                "slots": req["slots"],
                "exact_keepsakes": req["exact_keepsakes"],
            },
            "canonical_solution": req["canonical_solution"],
            "alternate_solutions": req["alternate_solutions"],
            "teaches": req["teaches"],
            "expected_minutes": req["expected_minutes"],
            "first_brew_3drop_target": req["first_brew_3drop_target"],
            "hints": req["hints"],
            "story_beats": {"intro": req["intro_beat"], "outro": req["outro_beat"]},
            "music": req["music"],
            "outcome": req["outcome"],
            "reward_text": req["reward_text"],
        }
        write_json(os.path.join(REQ_DIR, f"{rid}.json"), payload)
    print(f"wrote {len(content_spec.INGREDIENTS)} ingredients, {len(content_spec.SITES)} sites and {len(content_spec.REQUESTS)} requests")


if __name__ == "__main__":
    main()
