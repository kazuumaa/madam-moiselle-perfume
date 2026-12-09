"""Madam Moiselle perfume - a short DIY "inspired by" recipe writer.

Builds one short recipe from the perfume's public scent notes and writes
it to /output/entry.txt (or $ENTRY_OUTPUT when set, for local runs).
The commercial formula is proprietary; this is an original recreation
built only from the published top, heart and base notes.
"""

import os

TOP = [("orange", 8), ("mandarin", 5), ("bergamot", 4), ("orange blossom", 3)]
HEART = [("Turkish rose", 4), ("jasmine", 3), ("ylang ylang", 2), ("mimosa", 2)]
BASE = [
    ("patchouli", 3),
    ("white musk", 2),
    ("vanilla", 2),
    ("vetiver", 1),
    ("tonka", 1),
    ("opoponax", 1),
]


def blend(groups):
    parts = []
    for group in groups:
        for name, count in group:
            parts.append(f"{count} {name}")
    return ", ".join(parts)


def recipe():
    drops = blend([TOP, HEART, BASE])
    return (
        "Madam Moiselle, inspired by: "
        + drops
        + " in 30ml alcohol. Age dark 4 wks, shake weekly, filter. "
        "Patch-test; no sun."
    )


def main():
    text = recipe()
    if not 1 <= len(text) <= 280:
        raise ValueError(f"recipe is {len(text)} chars, gate is 1-280")
    path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    # Round-trip verification: read the file back and confirm it holds
    # exactly the recipe we intended to submit, byte for byte.
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    assert written == text, "entry.txt does not match the recipe"
    assert 1 <= len(written) <= 280, "entry.txt outside the 1-280 gate"
    print(f"wrote {len(written)} chars to {path} (verified)")


if __name__ == "__main__":
    main()
