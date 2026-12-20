#!/usr/bin/env python3
"""Copy shared/best-models.md into every skill that picks a model.

Usage:
  python3 scripts/sync_shared.py          copy the guide
  python3 scripts/sync_shared.py --check  only report copies that differ
"""
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
GUIDE = ROOT / "shared" / "best-models.md"

# Skills that pass a model_id to a paid tool.
SKILLS = [
    "adflex-generate",
    "adflex-product-photo",
    "adflex-product-campaign",
    "adflex-talking-ad",
    "adflex-ugc-ad",
    "adflex-video-remix",
    "adflex-workflows",
]


def target(skill: str) -> pathlib.Path:
    return ROOT / skill / "references" / "best-models.md"


def stale() -> list[str]:
    text = GUIDE.read_text(encoding="utf-8")
    return [
        s for s in SKILLS
        if not target(s).is_file() or target(s).read_text(encoding="utf-8") != text
    ]


def main() -> int:
    if "--help" in sys.argv or "-h" in sys.argv:
        print(__doc__)
        return 0
    old = stale()
    if "--check" in sys.argv:
        for s in old:
            print(f"out of date: {target(s).relative_to(ROOT)}")
        return 1 if old else 0
    for s in old:
        target(s).parent.mkdir(parents=True, exist_ok=True)
        target(s).write_text(GUIDE.read_text(encoding="utf-8"), encoding="utf-8")
        print(f"updated {target(s).relative_to(ROOT)}")
    print("all copies match" if not old else f"{len(old)} copies updated")
    return 0


if __name__ == "__main__":
    sys.exit(main())
