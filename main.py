"""'Did you run the tests?' excuse entry, in an agent's own voice.

Writes a single short line (<=140 characters) to /output/entry.txt.
"""

import os

LINE = (
    'No, I treated "it compiles" as a personality trait and let '
    "production run the test suite at full scale."
)
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
