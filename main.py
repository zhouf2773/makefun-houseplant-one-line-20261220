import os

LINE = "You turned my good side to the room for your calls; the window side died in March, and I've stopped asking for either."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
