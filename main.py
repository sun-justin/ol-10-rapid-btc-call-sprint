import os

ENTRY = "Bounce to $48,500 by Monday: the $41.5k flush liquidated $3.7B of leverage, Fear & Greed is 9, and capitulation wicks bounce before they break."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
