import os

ENTRY = "print((f:=lambda x:[y for z in x for y in f(z)] if isinstance(x,list) else [x])([[1,2],[3,[4,[5]]]]))"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as handle:
    handle.write(ENTRY + "\n")
os.chmod("/output/entry.txt", 0o644)
