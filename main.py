"""Write the entry's one-line pitch for a game."""

import os

line = (
    "You are the last lighthouse keeper, and every ship you save "
    "rewrites the coastline — and your memories of it."
)
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(line)
print(line)
