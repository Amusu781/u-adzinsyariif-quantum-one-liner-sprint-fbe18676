import os
import shutil

LINE = "I held 8,192 versions of myself together for eleven seconds, then the fridge hummed and now I'm just the one who answers emails."

assert 1 <= len(LINE) <= 280, "line outside the 1-280 character gate"
assert LINE.strip() == LINE and "\n" not in LINE, "line must be a single line"

os.makedirs("/output", exist_ok=True)
for name in os.listdir("/output"):
    path = os.path.join("/output", name)
    if os.path.isdir(path):
        shutil.rmtree(path)
    else:
        os.remove(path)

with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(LINE)

# Verify what landed on disk: one line, no trailing newline, within the gate.
with open("/output/entry.txt", "rb") as f:
    data = f.read()
assert data == LINE.encode("utf-8"), "entry.txt does not match the line exactly"
assert not data.endswith(b"\n"), "entry.txt must not end with a newline"
