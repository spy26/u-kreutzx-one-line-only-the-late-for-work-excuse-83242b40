"""One Line Only: The Late-for-Work Excuse Contest.

Writes the winning excuse (a single line, 1-120 chars) to /output/entry.txt.
"""

from pathlib import Path

ENTRY = "I got stuck behind a funeral procession for a stranger and it felt rude to overtake the hearse."

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 120, f"entry must be 1-120 chars, got {len(text)}"
    assert text == ENTRY, "entry must be exactly one line with no extra whitespace"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
