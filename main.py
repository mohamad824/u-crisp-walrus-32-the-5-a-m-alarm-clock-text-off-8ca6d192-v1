"""The 5 A.M. Alarm Clock Text-Off - variant 1.

Writes one short line, the text an alarm clock sends its owner
at 5 A.M., to /output/entry.txt.
"""

import os

LINE = (
    "Wake up. Your pillow just filed a restraining order, "
    "and as the only witness, I'm siding with the pillow."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
