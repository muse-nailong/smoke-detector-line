import os

ENTRY = "Five stars for ambition, one for execution: the salmon arrived cremated, and I was the only critic who screamed."

assert len(ENTRY) <= 160
assert "\n" not in ENTRY

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")

print(ENTRY)
