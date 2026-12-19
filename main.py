"""Save the Burnt Rice: exactly three short rescue steps.

The idea is a buffer layer: never stir the scorch upward, sacrifice a
finger-thick layer above it, then let steam vent the smoke from a thin,
uncovered spread instead of adding water and turning the grains mushy.
Each step answers one judging point: get the pale rice out without
charred bits, cut the burnt smell, and keep the grains separate.
"""

import os

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARACTERS = 280

STEPS = (
    "1. Off heat, don't stir: lift the pale top sideways with a flat "
    "paddle to a wide bowl, leaving a finger-thick buffer over the scorch.",
    "2. Spread thin, uncovered, 2 min: steam vents the smoke; add no "
    "water, so grains stay separate.",
    "3. Pick out dark grains, fluff once, serve now.",
)


def entry_text():
    """Join the steps, one per line, with no trailing newline."""
    return "\n".join(STEPS)


def check(text):
    """Fail loudly rather than hand the judge a malformed entry."""
    lines = text.splitlines()
    assert len(lines) == 3, f"expected 3 steps, got {len(lines)}"
    for number, line in enumerate(lines, start=1):
        assert line.startswith(f"{number}. "), f"step {number} unnumbered"
        assert len(line) > 10, f"step {number} too short to follow"
    assert 1 <= len(text) <= MAX_CHARACTERS, (
        f"entry is {len(text)} characters, cap is {MAX_CHARACTERS}"
    )
    return text


def main():
    text = check(entry_text())
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(text)
    print(f"[{len(text)} of {MAX_CHARACTERS} characters, 3 steps]")


if __name__ == "__main__":
    main()
