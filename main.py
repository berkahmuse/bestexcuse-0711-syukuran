"""Fourteen finals excuse, syukuran.

Done on Monday; the three lost days went to working out which
of the fourteen final_FINAL files was the one lying.
"""

import os

# Fourteen finals, one honest file, three days of archaeology.
WORDS = (
    "The work was done Monday; I just needed three days to find "
    "which of my fourteen final_FINAL files was lying."
).split()

ENTRY = " ".join(WORDS)


def gate(text):
    return (
        1 <= len(text) <= 140
        and text == text.strip()
        and "\n" not in text
        and text.endswith(".")
        and text.count(".") == 1
    )


def write_entry(text):
    target_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(target_dir, exist_ok=True)
    with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    assert gate(ENTRY), len(ENTRY)
    write_entry(ENTRY)
