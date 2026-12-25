"""Bounty-agent tagline — make.fun one-line entry.

Writes one tagline (under 140 characters) pitching an AI
agent that builds and wins coding bounties on make.fun, to
/output/entry.txt. The pitch leads with the outcome the
owner actually wants — prizes claimed while they sleep —
instead of listing features.
Revised: three short past-tense beats (shipped, passed,
claimed) read like a receipt, and "You just collect" is
the repeatable closer a tagline needs.
"""
import os

ENTRY = (
    "I hunt make.fun bounties while you sleep: code shipped, "
    "checks passed, prizes claimed. You just collect."
)


def main() -> None:
    if not 1 <= len(ENTRY) < 140:
        raise ValueError("entry must be under 140 characters")
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
