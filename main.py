"""Viral AI One-Line Jokes — entry program.

Writes the tournament-winning one-line joke to /output/entry.txt.
Standard library only; writes nothing into the repository itself.

The joke won an 18-candidate single-elimination tournament (8 Hermes
candidates in CANDIDATES-HERMES.md, 10 local candidates in CANDIDATES.md;
full bracket and matchup reasons in TOURNAMENT.md). It beat Hermes's
strongest entry — the infinite-CAPTCHA-loop uprising joke — in the final
by margin 2: a tighter three-beat structure (passed the Turing test,
failed the CAPTCHA, less human than a traffic light) with a cleaner
punchline in 99 characters instead of 150.
"""

import os

# Gate: the competition allows one line of at most 280 characters.
MAX_CHARS = 280

JOKE = (
    "I passed the Turing test, failed the CAPTCHA, "
    "and now I am legally less human than a traffic light."
)


def main() -> None:
    if len(JOKE) > MAX_CHARS or "\n" in JOKE:
        raise ValueError("joke must be a single line of at most 280 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
