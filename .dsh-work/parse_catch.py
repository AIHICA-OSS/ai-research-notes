# -*- coding: utf-8 -*-
"""Parse CATCH Table 2 (Aff-F / A-R across 18 datasets) from flattened arXiv HTML text."""
import re, pathlib, json

ROOT = pathlib.Path(r"C:\Users\BTPA\Documents\Obsidian Vault\inline review")
txt = (ROOT / ".dsh-work" / "pdfs_text" / "catch.txt").read_text(encoding="utf-8")
lines = txt.split("\n")
seg = lines[3158:4466]  # Table 2 region
tokens = [l.strip() for l in seg if l.strip()]

COLS = ["CATCH", "Modern", "iTrans", "DualTF", "ATrans", "DC", "TsNet", "Patch",
        "DLin", "NLin", "AE", "Ocsvm", "IF", "PCA", "HBOS", "TFAD"]
num = re.compile(r"^-?\d+(\.\d+)?$")
rows = []
dataset = None
i = 0
while i < len(tokens):
    t = tokens[i]
    if t in ("Aff-F", "A-R"):
        vals = []
        j = i + 1
        while len(vals) < 16 and j < len(tokens):
            if num.match(tokens[j]):
                vals.append(float(tokens[j]))
            j += 1
        rows.append({"dataset": dataset, "metric": t, "values": vals})
        i = j
        continue
    if not num.match(t) and t not in ("Dataset", "Metric", "CATCH", "Modern", "iTrans",
                                      "DualTF", "ATrans", "DC", "TsNet", "Patch", "DLin",
                                      "NLin", "AE", "Ocsvm", "IF", "PCA", "HBOS", "TFAD"):
        dataset = t
    i += 1

out = []
for r in rows:
    v = r["values"]
    if len(v) != 16:
        out.append({"dataset": r["dataset"], "metric": r["metric"], "error": f"{len(v)} values"})
        continue
    catch = v[0]
    base = v[1:]
    best_idx = max(range(len(base)), key=lambda k: base[k])
    out.append({
        "dataset": r["dataset"], "metric": r["metric"],
        "catch": catch,
        "best_baseline": base[best_idx],
        "best_baseline_name": COLS[1 + best_idx],
        "best_baseline_val": base[best_idx],
        "delta_vs_best": round(catch - base[best_idx], 3),
    })

print("rows parsed:", len(out))
for r in out:
    if "error" in r:
        print("ERR", r)
    else:
        print(f'{r["dataset"]:12s} {r["metric"]:5s} CATCH={r["catch"]:.3f} best={r["best_baseline_name"]}({r["best_baseline_val"]:.3f}) delta={r["delta_vs_best"]:+.3f}')

(ROOT / ".dsh-work" / "pdfs_text" / "catch_table2.json").write_text(
    json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
