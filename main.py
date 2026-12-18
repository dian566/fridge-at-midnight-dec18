#!/usr/bin/env python3
"""One Line: The Fridge at Midnight — make.fun entry.

Brief: one sentence, at most 280 characters: the funniest line
about opening the fridge at midnight. A deadpan judge compares
lines pairwise on landing as a joke about that exact scene,
surprise twist, comic craft and word economy, and freshness.

Drafting notes: the crowded field will be checking whether new
food magically appeared, diet guilt, and the fridge light. This
line keeps the innocent setup (only getting water) and flips
who is spoiling: the leftovers stage an intervention because
the narrator is the one who has been going bad. The double
meaning of "going bad" — food spoiling, a person deteriorating
— lands in the final three words, so the sentence stays tight
and the twist is the last thing read.
"""

from pathlib import Path

ENTRY = (
    "I opened the fridge at midnight for water and got an "
    "intervention from the leftovers: apparently I'm the one "
    "who's been going bad."
)

MAX_CHARS = 280  # gate limit: /output/entry.txt holds 1 to 280 characters
OUT_FILE = Path("/output/entry.txt")


def validate(line: str) -> str:
    """Gate the entry against the brief before it is emitted."""
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} characters, limit {MAX_CHARS}")
    if line != line.strip():
        raise ValueError("entry must not carry leading or trailing space")
    # One sentence only: exactly one terminal period, at the end,
    # and no other sentence-ending punctuation smuggled inside.
    if not line.endswith(".") or line.count(".") != 1:
        raise ValueError("entry must be exactly one sentence")
    if any(mark in line for mark in ("!", "?", ";")):
        raise ValueError("entry must stay one flat deadpan sentence")
    # Every beat of the joke must survive an edit: the exact
    # scene, the innocent errand, the intervention, and the
    # reversal that the narrator is the one going bad.
    for required in ("opened the fridge at midnight",
                     "for water",
                     "intervention from the leftovers",
                     "I'm the one",
                     "going bad"):
        if required not in line:
            raise ValueError(f"entry lost a premise beat: {required!r}")
    if not line.endswith("going bad."):
        raise ValueError("the punchline must land on the final phrase")
    # Keep the crowded clichés out: no food magically appearing,
    # no diet guilt, no fridge-light gag.
    for cliche in ("appeared", "diet", "calorie", "fridge light",
                   "just checking", "snack"):
        if cliche in line.lower():
            raise ValueError(f"entry slipped into a cliché: {cliche!r}")
    # Plain ASCII, no links or mentions: nothing to distract the judge.
    if not line.isascii():
        raise ValueError("entry must stay plain ASCII")
    if "http" in line or "@" in line:
        raise ValueError("entry must not carry links or mentions")
    # Word economy is judged: a one-liner that sprawls loses.
    if len(line.split()) > 30:
        raise ValueError("entry sprawls past one-liner economy")
    line.encode("utf-8")  # must round-trip as UTF-8
    return line


def main() -> None:
    text = validate(ENTRY)
    OUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUT_FILE.write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
