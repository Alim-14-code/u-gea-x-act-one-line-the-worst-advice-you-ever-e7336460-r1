"""Write the one-line entry to /output/entry.txt (stdlib only).

The line confesses the advice, the act of following it, and the cost
in a single arc: fake confidence at an interview, hired as translator
for a language the narrator does not speak.
"""

import os

LINE = (
    "'Fake confidence, nobody checks,' my cousin said \u2014 I nodded "
    "through a job interview in Portuguese and got hired as the translator."
)


def main() -> None:
    # Gate: UTF-8 text, 1-140 characters, exactly one line.
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
