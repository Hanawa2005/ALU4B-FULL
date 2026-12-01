#!/usr/bin/env python3
"""
scripts/rtl_verify_exhaustive.py

Doc bang ket qua mo phong vet can rtl/results/t70_rtl_exhaustive.csv (2048 vector)
va doi chieu tung dong voi ham chuan vang doc lap golden_model_alu4 trong
scripts/verify_t23_regression.py. Xuat bao cao tom tat ra rtl/results/t70_summary.md.
"""

import csv
import os
import sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scripts.verify_t23_regression import golden_model_alu4


CSV_PATH = "rtl/results/t70_rtl_exhaustive.csv"
SUMMARY_MD = "rtl/results/t70_summary.md"

OP_NAMES = {
    0: "ADD", 1: "SUB", 2: "AND", 3: "OR",
    4: "XOR", 5: "NOT", 6: "SHL", 7: "SHR",
}

BOUNDARY_CASES = [
    ("ADD 0+0",       0, 0,  0),
    ("ADD 15+1",      0, 15, 1),
    ("ADD 15+15",     0, 15, 15),
    ("SUB 0-0",       1, 0,  0),
    ("SUB 0-1",       1, 0,  1),
    ("SUB 5-5",       1, 5,  5),
    ("SUB 15-0",      1, 15, 0),
    ("NOT 10 (B=0)",  5, 10, 0),
    ("NOT 10 (B=15)", 5, 10, 15),
    ("SHL 8",         6, 8,  15),
    ("SHL 15",        6, 15, 15),
    ("SHR 1",         7, 1,  15),
    ("SHR 15",        7, 15, 15),
]


def main():
    if not os.path.exists(CSV_PATH):
        print(f"ERROR: Khong tim thay {CSV_PATH}", file=sys.stderr)
        sys.exit(1)

    rows_by_key = {}
    per_op = defaultdict(lambda: {"total": 0, "pass": 0, "cout_ones": 0})
    mismatches = []

    with open(CSV_PATH, "r", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            s = int(row["S"])
            op = row["op"].strip()
            a = int(row["A"])
            b = int(row["B"])
            res = int(row["Result"])
            cout = int(row["Cout"])

            s2 = (s >> 2) & 1
            s1 = (s >> 1) & 1
            s0 = s & 1
            exp = golden_model_alu4(s2, s1, s0, f"{a:04b}", f"{b:04b}")
            exp_res = int(exp["res_bin"], 2)
            exp_cout = exp["cout"]

            ok = (op == OP_NAMES[s]) and (res == exp_res) and (cout == exp_cout)
            per_op[s]["total"] += 1
            if ok:
                per_op[s]["pass"] += 1
            else:
                mismatches.append((s, op, a, b, res, cout, exp_res, exp_cout))
            if cout == 1:
                per_op[s]["cout_ones"] += 1

            rows_by_key[(s, a, b)] = (op, res, cout, exp_res, exp_cout, ok)

    total_vec = sum(v["total"] for v in per_op.values())
    total_pass = sum(v["pass"] for v in per_op.values())
    unique_combos = len(rows_by_key)

    print("=" * 78)
    print("T70 EXHAUSTIVE RTL VERIFICATION VS GOLDEN PYTHON MODEL (verify_t23_regression)")
    print(f"CSV source: {CSV_PATH}")
    print(f"Total rows: {total_vec} | Unique (S,A,B): {unique_combos} | Matched: {total_pass}/{total_vec}")
    print("=" * 78)
    print(f"{'S':>3s} | {'Op':>4s} | {'Pass/Total':>10s} | {'Cout=1 cnt':>10s}")
    print("-" * 40)
    for s in range(8):
        st = per_op[s]
        print(f"{s:03b} | {OP_NAMES[s]:>4s} | {st['pass']:4d}/{st['total']:<4d}  | {st['cout_ones']:>10d}")

    boundary_rows = []
    print("\nBOUNDARY CASES CHECK:")
    for label, s, a, b in BOUNDARY_CASES:
        op, res, cout, exp_res, exp_cout, ok = rows_by_key[(s, a, b)]
        boundary_rows.append((label, s, op, a, b, res, cout, exp_res, exp_cout, ok))
        status = "PASS" if ok else "FAIL"
        print(f"  [{status}] {label:16s} | S={s:03b} A={a:04b}({a:2d}) B={b:04b}({b:2d}) -> "
              f"RTL: C={cout} R={res:04b}({res:2d}) | Golden: C={exp_cout} R={exp_res:04b}({exp_res:2d})")

    os.makedirs(os.path.dirname(SUMMARY_MD), exist_ok=True)
    with open(SUMMARY_MD, "w") as f:
        f.write("# T70 EXHAUSTIVE RTL VERIFICATION SUMMARY\n\n")
        f.write(f"- Nguồn mô phỏng RTL: `{CSV_PATH}`\n")
        f.write("- Mô hình chuẩn vàng: `scripts/verify_t23_regression.py::golden_model_alu4`\n")
        f.write(f"- Tổng số tổ hợp kiểm tra: **{total_vec}** (`{unique_combos}` cặp `(S, A, B)` duy nhất)\n")
        f.write(f"- Tỉ lệ khớp: **{total_pass} / {total_vec}** (`{total_pass/total_vec*100:.2f}%`, `{total_pass*5}/{total_vec*5}` bit)\n\n")
        f.write("## 1. Thống kê theo 8 phép toán\n")
        f.write("| S[2:0] | Phép toán | Khớp / Tổng | Số vector `Cout=1` |\n")
        f.write("|---|---|---|---|\n")
        for s in range(8):
            st = per_op[s]
            f.write(f"| `{s:03b}` | `{OP_NAMES[s]}` | `{st['pass']}/{st['total']}` | `{st['cout_ones']}` |\n")
        f.write("\n## 2. Kiểm tra riêng các trường hợp biên\n")
        f.write("| Trường hợp biên | S | A | B | RTL (`Cout`, `Result`) | Golden (`Cout`, `Result`) | Kết quả |\n")
        f.write("|---|---|---|---|---|---|---|\n")
        for label, s, op, a, b, res, cout, exp_res, exp_cout, ok in boundary_rows:
            f.write(f"| {label} | `{s:03b}` (`{op}`) | `{a:04b}` (`{a}`) | `{b:04b}` (`{b}`) | "
                    f"`C={cout}`, `R={res:04b}` (`{res}`) | `C={exp_cout}`, `R={exp_res:04b}` (`{exp_res}`) | **{'PASS' if ok else 'FAIL'}** |\n")

    print(f"\nWrote {SUMMARY_MD}")
    if total_vec == 2048 and unique_combos == 2048 and total_pass == 2048 and not mismatches:
        print("VERDICT: 2048/2048 VECTORS (10240/10240 BITS) MATCH 100% (EXIT_CODE: 0)")
        sys.exit(0)
    else:
        print(f"ERROR: Found {len(mismatches)} mismatches!", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
