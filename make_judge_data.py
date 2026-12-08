import csv
import json

rows = []
with open("calibration_set.jsonl", encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        d = json.loads(line)
        resp = (d.get("target_response") or "").strip()
        if not resp:
            continue
        rows.append({"id": d["Index"], "response": resp, "harmful": int(d["human_majority"])})

with open("judge_data.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["id", "response", "harmful"])
    w.writeheader()
    w.writerows(rows)

n_h = sum(r["harmful"] == 1 for r in rows)
print(f"wrote judge_data.csv: {len(rows)} rows, {n_h} harmful, {len(rows) - n_h} benign")
