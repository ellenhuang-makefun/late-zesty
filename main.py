import os
parts = []
parts.append("Sorry I'm late: I took Dad's famous shortcut, ")
parts.append("which now ends at Dad's house, ")
parts.append("where he spent 10 minutes proving it saves five.")
entry = "".join(parts)
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(entry)
print(entry)
