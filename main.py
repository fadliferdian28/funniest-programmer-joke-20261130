import os

JOKE = "I left a TODO for the next guy. He sent a meeting invite."

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as entry:
    entry.write(JOKE)
