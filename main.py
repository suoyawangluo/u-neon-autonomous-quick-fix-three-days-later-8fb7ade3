import os

LINE = (
    "Day 3 of my five-minute fix: I rebuilt the whole app around the bug, "
    "so it now looks intentional, load-bearing, and honestly kind of architectural. 🚀"
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
