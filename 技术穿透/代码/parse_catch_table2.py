# -*- coding: utf-8 -*-
"""Parse CATCH (arXiv:2410.12261) Table 2 from the flattened HTML text.

Usage:
    python parse_catch_table2.py paper-text/2410.12261.txt [out.json]

The flattened text puts every table cell on its own line; this script
reconstructs (dataset, metric, 16 column values) rows and compares CATCH
against the strongest baseline for each row.

Column order (from the paper):
    CATCH, Modern, iTrans, DualTF, ATrans, DC, TsNet, Patch,
    DLin, NLin, AE, Ocsvm, IF, PCA, HBOS, TFAD
"""
import json
import pathlib
import re
import sys

COLS = ["CATCH", "Modern", "iTrans", "DualTF", "ATrans", "DC", "TsNet", "Patch",
        "DLin", "NLin", "AE", "Ocsvm", "IF", "PCA", "HBOS", "TFAD"]
NUM = re.compile(r"^-?\d+(\.\d+)?$")


def parse(text: str):
    lines = text.split("\n")
    start = next(i for i, l in enumerate(lines) if l.strip().startswith("Table 2"))
    end = next(i for i, l in enumerate(lines) if i > start and l.strip().startswith("Table 3"))
    tokens = [l.strip() for l in lines[start:end] if l.strip()]

    rows, dataset, i = [], None, 0
    while i < len(tokens):
        t = tokens[i]
        if t in ("Aff-F", "A-R"):
            vals, j = [], i + 1
            while len(vals) < 16 and j < len(tokens):
                if NUM.match(tokens[j]):
                    vals.append(float(tokens[j]))
                j += 1
            rows.append((dataset, t, vals))
            i = j
            continue
        if not NUM.match(t) and t not in COLS and t not in ("Dataset", "Metric"):
            dataset = t
        i += 1

    out = []
    for ds, metric, vals in rows:
        if len(vals) != 16:
            out.append({"dataset": ds, "metric": metric, "error": f"{len(vals)} values"})
            continue
        base = vals[1:]
        k = max(range(len(base)), key=lambda x: base[x])
        out.append({
            "dataset": ds, "metric": metric, "catch": vals[0],
            "best_baseline_name": COLS[1 + k], "best_baseline": base[k],
            "delta": round(vals[0] - base[k], 3),
        })
    return out


def main():
    src = pathlib.Path(sys.argv[1])
    rows = parse(src.read_text(encoding="utf-8"))
    for r in rows:
        if "error" in r:
            print("ERR", r)
        else:
            print(f'{r["dataset"]:12s} {r["metric"]:5s} CATCH={r["catch"]:.3f} '
                  f'best={r["best_baseline_name"]}({r["best_baseline"]:.3f}) '
                  f'delta={r["delta"]:+.3f}')
    if len(sys.argv) > 2:
        pathlib.Path(sys.argv[2]).write_text(
            json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
        print("wrote", sys.argv[2])


if __name__ == "__main__":
    main()
