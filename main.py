#!/usr/bin/env python3
"""The 3-Ingredient Home Recipe That Tastes Expensive — make.fun entry.

Writes one cookable line to /output/entry.txt: exactly three cheap
ingredients (eggs, butter, parmesan) and the one small trick that makes
them taste like fine dining — low, slow, constantly stirred, pulled
while still glossy. Technique is the luxury ingredient nobody charges
for; the parmesan shower at the end sells the illusion. Salt is a
pantry assumption, not a fourth ingredient — every kitchen has it.
"""

import os

ENTRY = (
    "Eggs, butter, parmesan: scramble low and slow, stirring nonstop, "
    "pull glossy and just-set, shower with parmesan — Paris-hotel "
    "breakfast for pennies."
)

MIN_CHARS = 1
MAX_CHARS = 160
INGREDIENTS = ("eggs", "butter", "parmesan")


def validate(text: str) -> None:
    """Enforce the kit gate: UTF-8 text, 1-160 chars, not only
    whitespace, a single line — plus the brief: all three named
    ingredients must appear in the line."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be blank or only whitespace")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} chars, got {len(text)}"
        )
    lowered = text.lower()
    for ingredient in INGREDIENTS:
        if ingredient not in lowered:
            raise ValueError(f"recipe must name {ingredient!r}")
    text.encode("utf-8")  # raises if not valid UTF-8-encodable


def main() -> None:
    validate(ENTRY)
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to {out_path}")
    print(ENTRY)


if __name__ == "__main__":
    main()
