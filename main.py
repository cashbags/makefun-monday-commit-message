"""The Monday Morning Commit Message — entry program.

Writes exactly one fixed line to /output/entry.txt.
Deterministic: no randomness, no clock, no network, no input.
The line is a constant in this file; the program only copies it out.
"""

import os

LINE = "fix: Monday's 9am job ran at 9am in every timezone at once, so prod had twenty-four Mondays before lunch"

# The gate allows 1-200 characters; refuse to write anything outside it
# rather than hand the judge an invalid entry.
assert 1 <= len(LINE) <= 200, "entry line outside the 1-200 character gate"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
