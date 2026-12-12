import os

ENTRY = "Tip: When the fitted sheet defeats you twice, roll it into a ball and call the result minimalist linen storage."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
