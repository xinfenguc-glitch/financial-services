import json, re
from report_part3 import B
n = 0
for b in B:
    if b["t"] == "chart":
        n += 1
        b["caption"] = re.sub(r"^Figure \d+:", f"Figure {n}:", b["caption"])
json.dump(B, open("report_blocks.json", "w"), indent=0)
print("blocks", len(B), "figures", n, "tables", sum(1 for b in B if b["t"] == "table"))
