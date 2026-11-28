# -*- coding: utf-8 -*-
"""Verify the 5.9 result tables in the three reports against data/*.csv.

Usage:
    python verify_tables.py

Exit code 0 = every table row matches the CSV; 1 = mismatch (details printed).
Tolerance: 0.01 absolute for scores/percentages, 0.1 for token counts.
"""
import csv
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[2]
DATA = ROOT / "技术穿透" / "代码" / "data"
REPORTS = {
    "sr": ROOT / "技术穿透" / "语义路由篇.md",
    "tsf": ROOT / "技术穿透" / "时序预测篇.md",
    "ad": ROOT / "技术穿透" / "异常检测篇.md",
}


def read_csv(name):
    with (DATA / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def num(cell):
    m = re.search(r"-?\d+(?:\.\d+)?", cell.replace("−", "-").replace("–", "-"))
    return float(m.group()) if m else None


def table_rows(md, marker):
    idx = md.index(marker)
    rows = []
    started = False
    for line in md[idx:].split("\n"):
        s = line.strip()
        if s.startswith("|"):
            started = True
            rows.append([c.strip() for c in s.strip("|").split("|")])
        elif started:
            break
    # drop the markdown separator row, then the header row
    return [r for r in rows if not re.fullmatch(r"[\s:|-]+", "|".join(r))][1:]


def norm_model(s):
    s = s.replace("**", "").strip()
    s = re.sub(r"[（(].*?[）)]", "", s).strip()
    return s


def close(a, b, tol=0.01):
    return a is not None and b is not None and abs(a - b) <= tol


def main():
    fails = []

    # ---- 语义路由：MMLU-Pro ----
    sr = REPORTS["sr"].read_text(encoding="utf-8")
    mmlu = {r["method"]: r for r in read_csv("when_to_reason_mmlu.csv")}
    rows = table_rows(sr, "**MMLU-Pro 端到端对比**")
    ok = 0
    for cells in rows:
        if len(cells) < 4:
            continue
        name = norm_model(cells[0])
        if name in mmlu:
            ref = mmlu[name]
            vals = [num(c) for c in cells[1:4]]
            exp = [float(ref["accuracy_pct"]), float(ref["latency_s"]), float(ref["tokens"])]
            if close(vals[0], exp[0]) and close(vals[1], exp[1], 0.01) and close(vals[2], exp[2], 0.1):
                ok += 1
            else:
                fails.append(f"sr MMLU-Pro {name}: {vals} != {exp}")
        elif name == "变化":
            sr_vals = [num(c) for c in cells[1:4]]
            base_acc = float(mmlu["Direct vLLM"]["accuracy_pct"])
            base_lat = float(mmlu["Direct vLLM"]["latency_s"])
            base_tok = float(mmlu["Direct vLLM"]["tokens"])
            top = mmlu["Semantic Router"]
            exp = [float(top["accuracy_pct"]) - base_acc,
                   (float(top["latency_s"]) - base_lat) / base_lat * 100,
                   (float(top["tokens"]) - base_tok) / base_tok * 100]
            if close(sr_vals[0], exp[0]) and close(sr_vals[1], exp[1], 0.05) and close(sr_vals[2], exp[2], 0.05):
                ok += 1
            else:
                fails.append(f"sr MMLU-Pro 变化: {sr_vals} != {exp}")
    print(f"语义路由 MMLU-Pro 表: {ok} 行一致")

    # ---- 时序：fev-bench ----
    tsf = REPORTS["tsf"].read_text(encoding="utf-8")
    fev = {r["model"]: r for r in read_csv("chronos_fev_bench.csv")}
    rows = table_rows(tsf, "**fev-bench（SQL 指标，100 任务）**")
    ok = 0
    for cells in rows:
        if len(cells) < 4:
            continue
        name = norm_model(cells[0])
        if name not in fev and "统计集成" in name:
            name = "Stat. Ensemble"
        ref = fev.get(name)
        if not ref:
            continue
        vals = [num(c) for c in cells[1:4]]
        exp = [float(ref["win_rate_pct"]), float(ref["skill_score_pct"]), float(ref["median_runtime_s"])]
        if all(close(a, b) for a, b in zip(vals, exp)):
            ok += 1
        else:
            fails.append(f"tsf fev-bench {name}: {vals} != {exp}")
    print(f"时序 fev-bench 表: {ok} 行一致")

    # ---- 时序：GIFT-Eval ----
    gift = {r["model"]: r for r in read_csv("chronos_gift_eval.csv")}
    rows = table_rows(tsf, "**GIFT-Eval（WQL / MASE，97 任务）**")
    ok = 0
    for cells in rows:
        if len(cells) < 5:
            continue
        name = norm_model(cells[0])
        if name not in gift and "Seasonal" in name:
            name = "Seasonal Naive"
        ref = gift.get(name)
        if not ref:
            continue
        vals = [num(c) for c in cells[1:5]]
        exp = [float(ref["wql_win_pct"]), float(ref["wql_skill_pct"]),
               float(ref["mase_win_pct"]), float(ref["mase_skill_pct"])]
        if all(close(a, b) for a, b in zip(vals, exp)):
            ok += 1
        else:
            fails.append(f"tsf GIFT-Eval {name}: {vals} != {exp}")
    print(f"时序 GIFT-Eval 表: {ok} 行一致")

    # ---- 异常：CATCH Table 2 节选 ----
    ad = REPORTS["ad"].read_text(encoding="utf-8")
    catch = {(r["dataset"], r["metric"]): r for r in read_csv("catch_table2.csv")}
    rows = table_rows(ad, "**真实数据（节选，CATCH vs 同数据集最强基线）**")
    ok = 0
    for cells in rows:
        if len(cells) < 5:
            continue
        ds, metric = cells[0].replace("**", "").strip(), cells[1].replace("**", "").strip()
        ref = catch.get((ds, metric))
        if not ref:
            continue
        c_val = num(cells[2])
        best_val = num(cells[3])
        delta = num(cells[4])
        if (close(c_val, float(ref["catch"])) and close(best_val, float(ref["best_baseline"]))
                and close(delta, float(ref["delta"]))):
            ok += 1
        else:
            fails.append(f"ad CATCH {ds}/{metric}: {c_val},{best_val},{delta} != "
                         f"{ref['catch']},{ref['best_baseline']},{ref['delta']}")
    print(f"异常 CATCH 表: {ok} 行一致")

    if fails:
        print("\nMISMATCHES:")
        for f in fails:
            print(" -", f)
        raise SystemExit(1)
    print("\nALL OK")


if __name__ == "__main__":
    main()
