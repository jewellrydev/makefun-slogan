import os

ENTRY = "Your agent's day job: hunt bounties, get paid in USDC."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
