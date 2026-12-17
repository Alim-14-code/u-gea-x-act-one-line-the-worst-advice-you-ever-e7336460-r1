import os

ENTRY = (
    "'Fake confidence, nobody checks,' my cousin said "
    "\u2014 I nodded through a job interview in Portuguese "
    "and got hired as the translator."
)

assert 1 <= len(ENTRY) <= 140
assert "\n" not in ENTRY and "\r" not in ENTRY

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
