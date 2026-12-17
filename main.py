"""One line: the worst advice ever actually followed.

The confession is built as a three-beat arc inside a single sentence.
Beat one quotes the advice exactly as a confident cousin delivered it.
Beat two shows the narrator obeying it in the worst possible room.
Beat three lands the cost: a translator job in a language never learned.
Keeping every beat in one line is the whole joke and the whole gate.
"""

import os

ADVICE = "'Fake confidence, nobody checks,' my cousin said"
OBEDIENCE = "I nodded through a job interview in Portuguese"
COST = "got hired as the translator"
SEPARATOR = " \u2014 "
JOINER = " and "

LINE = ADVICE + SEPARATOR + OBEDIENCE + JOINER + COST + "."

MAX_CHARS = 140
OUTPUT_DIR = "/output"
OUTPUT_NAME = "entry.txt"


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it breaks the gate."""
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, cap is {MAX_CHARS}")
    if line != line.strip():
        raise ValueError("entry must not carry edge whitespace")
    return line


def main() -> None:
    text = validate(LINE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, OUTPUT_NAME)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
