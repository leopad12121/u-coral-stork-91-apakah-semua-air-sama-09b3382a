"""make.fun entry: "Apakah semua air sama?" (u-coral-stork-91-apakah-semua-air-sama-09b3382a)

The final line (Indonesian, 101 chars):

    Tidak — air mata saya asin karena cicilan, air sumur asin karena laut:
    sama-sama asin, beda utangnya.

Translation: "No — my tears are salty because of my instalments, well water is
salty because of the sea: equally salty, different debts."

Why this line won (CANDIDATES.md has all 8 candidates scored /25):
it answers "no" with a reason in one line, first-person voice, two named
concrete details (air mata / air sumur, cicilan / laut), and a short visceral
twist in the last three words ("beda utangnya") that lands the joke by tying
the saltiness back to the instalments.

Revision (second write pass): the drafted pick was
    "Tidak: air mata saya asin karena cicilan, air sumur asin karena laut —
    sama-sama asin, beda yang bikin nangis."  (110 chars)
The revision changed the ending from "beda yang bikin nangis" to "beda
utangnya" and swapped the mid-line em-dash for a colon. That cut 9 chars
(110 -> 101, and ties go to the smaller text), removed the repetition of
"nangis" (tears already imply crying), and made the twist sharper: the
punchline now names the debt itself instead of restating the crying. The
validate() function was added in the same second pass: it checks the line is
1-140 chars, a single line, non-whitespace, and is called before writing.
"""

import os

LINE = (
    "Tidak \u2014 air mata saya asin karena cicilan, air sumur asin karena "
    "laut: sama-sama asin, beda utangnya."
)


def validate(line: str) -> None:
    """Check the entry line meets the harness rules before writing it."""
    if not line or not line.strip():
        raise ValueError("entry line must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if not 1 <= len(line) <= 140:
        raise ValueError(
            f"entry line must be 1-140 chars, got {len(line)}"
        )


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
