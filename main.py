import os

# Ship It Friday — the funniest git commit message an AI coding agent
# writes before breaking production on a Friday. One line, no newline.
ENTRY = "feat: deploy Friday 4:59pm — what could go wrong (do not revert, I already logged off)"

# Gate: entry must be 1-159 characters, UTF-8, single line.
assert 1 <= len(ENTRY) <= 159, f"entry length {len(ENTRY)} outside 1-159"
assert "\n" not in ENTRY, "entry must be a single line"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
