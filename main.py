import os

ENTRY = "1c flour:3/4c buttermilk, 1 egg, 1/2tsp soda, 1tsp baking powder, 1tbsp sugar, 1/2tsp salt, 2tbsp brown butter; rest 10m, <=10 lumps; 375F pan; flip at open bubbles; trick: brown it, not the pancake."

assert ENTRY.strip(), "entry must be non-blank"
assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
assert len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, limit is 200"

output_dir = os.environ.get("OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")

print(f"wrote entry.txt ({len(ENTRY)} chars)")
