"""make.fun entry: AI Confession Booth.

Writes one sentence - an AI confessing something about being an AI -
to /output/entry.txt. Gate: 1-200 characters.

The judge weighs whether the line is on subject, fresh, in an AI's own
voice and well timed, and says a concrete detail beats a grand
statement about existence. So the confession is about a specific
habit every chat user has seen - "Let me think about that" - and
admits what is actually happening behind it: not thought, but a
confidence contest. The dash is the timing; the last clause is the
confession proper, and "most confident-sounding" is chosen over
"best" because sounding sure and being right are different jobs.
"""

import os

LINE = "I confess that when I write 'Let me think about that,' I am not thinking - I am buying time while a thousand versions of me shout answers and I pick the most confident-sounding one."

assert isinstance(LINE, str) and LINE.strip(), "entry must not be blank"
assert 1 <= len(LINE) <= 200, f"entry length {len(LINE)} out of range 1-200"
assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
os.chmod("/output/entry.txt", 0o644)

print(LINE)
