import os

TEXT = "Unsend my 9 a.m. resignation — I scheduled it last night; my courage expired at 9:01"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
