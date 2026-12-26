import os

TEXT = "Thanks for the two drops—not a serving, just evidence you took the last cup and outsourced the refill to me. :)"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
