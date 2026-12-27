"""Write the New Year's Day out-of-office reply to /output/entry.txt.

Angle: instead of stock resolution/champagne jokes, the sender is
asleep in the party coat pile and only a doubly-urgent message
raises them, raccoon-like, back to work.
"""

import os

LINE = (
    "Out of office for New Year's Day \u2014 if it's truly urgent, "
    "say so twice and I'll emerge from the party coat pile like a "
    "raccoon who just remembered he has a job."
)


def main():
    # Gate: UTF-8 text, 1-280 characters, not only whitespace,
    # and a single sentence (one final period). The doubled
    # "urgent" in the line is the joke's trigger, so guard it too:
    # a future edit that drops it would flatten the punchline.
    assert 1 <= len(LINE) <= 280
    assert LINE.strip() == LINE and LINE.endswith(".")
    assert LINE.count(".") == 1
    assert "say so twice" in LINE and "coat pile" in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
