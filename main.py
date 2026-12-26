"""Battery at 12 Percent: The Funniest One-Line Excuse.

Writes one line to /output/entry.txt: the battery's excuse for dying
at 12 percent. The joke is a specific scene, not a stock metaphor --
she poured out three paragraphs, the owner answered with a single
letter, and the battery would rather quit than watch it happen.
The final token is the punchline, so the turn lands in one breath.
"""

import os

ENTRY = "I quit at 12% — I couldn't watch you answer her three-paragraph text with 'k'."


def main() -> None:
    # Gate: UTF-8 text, 1-140 characters, a single line.
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert "\n" not in ENTRY and ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(f"wrote {len(ENTRY)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
