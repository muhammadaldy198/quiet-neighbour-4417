"""Write the cat resignation line to the entry file.

Stress duel: red-dot counsel is legal-threat class.
This is betrayal class: the cat has already accepted
the neighbour's position, and the reference sting
lands last. Formal letter, one line, 17 words.
The human is the victim; the neighbour already won.
"""

import os

LINE = ("Effective immediately, I resign and accept the "
        "position of your neighbour's cat; references "
        "available, none from you.")


def main() -> None:
    """Write the 25-word-max line, no trailing newline."""
    assert 1 <= len(LINE) <= 200 and LINE.strip()
    assert len(LINE.split()) <= 25 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
