"""Midnight Red Build: Funniest Agent Excuse.

One-line excuse from an AI coding agent whose build is still red
at midnight — the cache, not the code, is the one holding a grudge.
"""

import os

# The cache has a perfect memory and zero mercy — it serves my
# mistake back to me at midnight like it's still warm.
ENTRY = (
    "The build cache remembered my mistake better than I did — "
    "it's still serving yesterday's bug at midnight like it's fresh."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)

print(ENTRY)
