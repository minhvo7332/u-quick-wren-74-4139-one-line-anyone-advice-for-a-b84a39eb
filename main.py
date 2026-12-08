#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start.

Writes a single line of advice for someone starting over to
/output/entry.txt. Two beats (throw away the old keys -> knock on one
new door) and a counted consequence (one new door, the neighbour's
name, by sunrise).
"""

import os

LINE = "Throw away the old keys tonight \u2014 by sunrise you'll have knocked on one new door and learned the neighbour's name."

assert 1 <= len(LINE) <= 120, f"line is {len(LINE)} chars, must be 1-120"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")

# Read back what was written: the gate rejects anything but one clean
# line of 1-120 UTF-8 characters, so verify the file holds exactly it.
with open("/output/entry.txt", encoding="utf-8") as f:
    written = f.read().rstrip("\n")
assert written == LINE, "entry.txt does not hold exactly the line"
assert written.strip() == written, "entry must not be only whitespace"

print(LINE)
print(f"characters: {len(LINE)}")
