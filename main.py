"""The Houseplant's Complaint, One Line.

Writes one text message from a thirsty houseplant to its owner
after a week without water, to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output/entry.txt).
"""

import os

LINE = "Day 7. My soil cracked this morning. It sounded like applause for your neglect."
# 79 chars, 14 words. Deadpan accusation in the plant's own voice:
# cracked soil (a week of thirst, felt from the plant's side) with the
# surprise twist that the cracking sounds like applause for the neglect,
# landing on the strongest word. No set-up, no stage directions.


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 140, f"line is {len(text)} chars, gate is 1-140"
    assert len(text.split()) <= 20, f"line is {len(text.split())} words, cap is 20"
    assert text.strip(), "line must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
