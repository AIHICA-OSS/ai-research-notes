# -*- coding: utf-8 -*-
"""Build data/catch_table2.csv from the parser output JSON (one-off data import)."""
import csv
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[3]
SRC = ROOT / ".dsh-work" / "pdfs_text" / "catch_table2.json"
DST = ROOT / "技术穿透" / "代码" / "data" / "catch_table2.csv"

rows = json.loads(SRC.read_text(encoding="utf-8"))
with DST.open("w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["dataset", "metric", "catch", "best_baseline_name", "best_baseline", "delta"])
    for r in rows:
        w.writerow([r["dataset"], r["metric"], r["catch"],
                    r["best_baseline_name"], r["best_baseline"], r["delta_vs_best"]])
print("wrote", DST, len(rows), "rows")
