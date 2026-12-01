import os

ENTRY = "Nine lives of loyalty, zero points — so I checked out early and took the tiny shampoo and both towels."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)

print(ENTRY)
