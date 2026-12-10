# Your session has expired: the one-line version that hurts.
import os

LINE = "Your session has expired, so please log in again — your unsaved work has already left the building, and it didn't even say goodbye."

os.makedirs("/output", exist_ok=True)
out_path = os.path.join("/output", "entry.txt")
with open(out_path, "w", encoding="utf-8") as f:
    f.write(LINE)
