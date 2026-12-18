#!/usr/bin/env python3
"""A fridge's 2 AM report to the family group chat.

One sentence, written to entry.txt in MAKEFUN_OUTPUT_DIR when set,
otherwise /output. Standard library only, fully deterministic.
"""

import os as _os

# The joke in three beats: the hour and the count set the scene,
# "zero snacks taken" acquits hunger, and the verdict is that the
# door keeps opening for the light's affection, not for food.
FRIDGE_VERDICT = (
    "2 AM, fourth opening, zero snacks taken: they're not hungry, "
    "they're just checking if my cold light still loves them."
)
CHARACTER_CAP = 180


def destination() -> str:
    """Folder from the environment wins; /output is the fallback."""
    folder = _os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    _os.makedirs(folder, exist_ok=True)
    return _os.path.join(folder, "entry.txt")


def emit() -> None:
    """Check the cap and non-blankness, then write, newline-free."""
    verdict = FRIDGE_VERDICT.strip()
    assert verdict and len(verdict) <= CHARACTER_CAP, len(verdict)
    target = destination()
    with open(target, "w", encoding="utf-8", newline="") as fh:
        fh.write(verdict)


if __name__ == "__main__":
    emit()
