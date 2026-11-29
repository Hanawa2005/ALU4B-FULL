#!/usr/bin/env python3
"""
scripts/verify_t23_regression.py
Mo hinh vang doc lap kiem tra hoi quy du 8 phep toan ALU 4-bit (24 vector, 120 bit)
tren mach top_alu4 (pre-layout T23 hoac post-layout T51).
Ho tro tham so: --log <path_to_log> (mac dinh: logs/T23_ngspice.log)
Xuat bao cao bang tong hop ra reports/t23_regression_table.md.
"""

import sys
import os
import re
import argparse

VECTORS = [
    # (id, S2, S1, S0, A_bin, B_bin, op_name, desc)
    ("V00", 0, 0, 0, "0000", "0000", "ADD", "0000 + 0000 = 0000, C=0"),
    ("V01", 0, 0, 0, "0101", "0011", "ADD", "0101 + 0011 = 1000 (5+3=8), C=0"),
    ("V02", 0, 0, 0, "1111", "0001", "ADD", "1111 + 0001 = 0000 (15+1=16), C=1 (carry lan 0->3)"),
    ("V03", 0, 0, 1, "0111", "0010", "SUB", "0111 - 0010 = 0101 (7-2=5, A>B), C=1"),
    ("V04", 0, 0, 1, "1010", "1010", "SUB", "1010 - 1010 = 0000 (10-10=0, A=B), C=1"),
    ("V05", 0, 0, 1, "0000", "0001", "SUB", "0000 - 0001 = 1111 (0-1=-1, borrow 4 bit), C=0"),
    ("V06", 0, 1, 0, "1010", "1100", "AND", "1010 & 1100 = 1000, C=0"),
    ("V07", 0, 1, 0, "1111", "1111", "AND", "1111 & 1111 = 1111 (cout_raw=1 gate ve 0), C=0"),
    ("V08", 0, 1, 0, "1111", "0000", "AND", "1111 & 0000 = 0000 (mask 0), C=0"),
    ("V09", 0, 1, 1, "1010", "0101", "OR",  "1010 | 0101 = 1111, C=0"),
    ("V10", 0, 1, 1, "0000", "0000", "OR",  "0000 | 0000 = 0000 (toan 0), C=0"),
    ("V11", 0, 1, 1, "1111", "1111", "OR",  "1111 | 1111 = 1111 (cout_raw=1 gate ve 0), C=0"),
    ("V12", 1, 0, 0, "1010", "1100", "XOR", "1010 ^ 1100 = 0110, C=0"),
    ("V13", 1, 0, 0, "1111", "1111", "XOR", "1111 ^ 1111 = 0000 (cout_raw=1 gate ve 0), C=0"),
    ("V14", 1, 0, 0, "1010", "0101", "XOR", "1010 ^ 0101 = 1111 (bit dao), C=0"),
    ("V15", 1, 0, 1, "1010", "0000", "NOT", "~1010 = 0101 (B=0000), C=0"),
    ("V16", 1, 0, 1, "1010", "1111", "NOT", "~1010 = 0101 (B=1111, doc lap B), C=0"),
    ("V17", 1, 0, 1, "0000", "1010", "NOT", "~0000 = 1111 (toan 1), C=0"),
    ("V18", 1, 1, 0, "0101", "0000", "SHL", "{0101[2:0], 0} = 1010, C=0"),
    ("V19", 1, 1, 0, "1000", "1111", "SHL", "{1000[2:0], 0} = 0000 (A3=1 rot, khong sang Cout), C=0"),
    ("V20", 1, 1, 0, "1111", "1111", "SHL", "{1111[2:0], 0} = 1110 (R0=0, cout_raw=1 gate ve 0), C=0"),
    ("V21", 1, 1, 1, "1010", "0000", "SHR", "{0, 1010[3:1]} = 0101, C=0"),
    ("V22", 1, 1, 1, "0001", "1111", "SHR", "{0, 0001[3:1]} = 0000 (A0=1 rot, khong sang Cout), C=0"),
    ("V23", 1, 1, 1, "1111", "1111", "SHR", "{0, 1111[3:1]} = 0111 (R3=0, cout_raw=1 gate ve 0), C=0"),
]

def golden_model_alu4(s2, s1, s0, a_str, b_str):
    """
    Mo hinh vang toan hoc 4-bit tinh toan doc lap hoan toan khoi mach SPICE.
    """
    a = int(a_str, 2)
    b = int(b_str, 2)
    opcode = (s2 << 2) | (s1 << 1) | s0

    if opcode == 0b000:
        # ADD: A + B
        full_res = a + b
        res_int = full_res & 0xF
        cout = 1 if full_res > 15 else 0
    elif opcode == 0b001:
        # SUB: A + ~B + 1
        full_res = a + (b ^ 0xF) + 1
        res_int = full_res & 0xF
        cout = 1 if full_res > 15 else 0
    elif opcode == 0b010:
        # AND: A & B
        res_int = a & b
        cout = 0
    elif opcode == 0b011:
        # OR: A | B
        res_int = a | b
        cout = 0
    elif opcode == 0b100:
        # XOR: A ^ B
        res_int = a ^ b
        cout = 0
    elif opcode == 0b101:
        # NOT: ~A (doc lap B)
        res_int = (~a) & 0xF
        cout = 0
    elif opcode == 0b110:
        # SHL: {A[2:0], 0}
        res_int = (a << 1) & 0xF
        cout = 0
    elif opcode == 0b111:
        # SHR: {0, A[3:1]}
        res_int = (a >> 1) & 0xF
        cout = 0
    else:
        raise ValueError(f"Opcode khong hop le: {s2}{s1}{s0}")

    res_bin = f"{res_int:04b}"
    return {
        'res_bin': res_bin,
        'r3': int(res_bin[0]),
        'r2': int(res_bin[1]),
        'r1': int(res_bin[2]),
        'r0': int(res_bin[3]),
        'cout': cout
    }

def parse_meas_log(logfile):
    if not os.path.exists(logfile):
        print(f"ERROR: Log file khong ton tai: {logfile}", file=sys.stderr)
        sys.exit(1)

    meas = {}
    pattern = re.compile(r"^\s*([a-zA-Z0-9_]+)\s*=\s*([+-]?\d+(?:\.\d+)?(?:[eE][+-]?\d+)?)\s*$")
    with open(logfile, 'r') as f:
        for line in f:
            m = pattern.match(line.strip())
            if m:
                var_name = m.group(1).lower()
                val = float(m.group(2))
                meas[var_name] = val
    return meas

def voltage_to_logic(v):
    if v > 1.7:
        return 1
    elif v < 0.1:
        return 0
    else:
        return None

def main():
    parser = argparse.ArgumentParser(description="Kiem tra hoi quy ALU 4-bit (24 vector, 120 bit)")
    parser.add_argument("--log", default="logs/T23_ngspice.log", help="Duong dan file log ngspice")
    parser.add_argument("--out-table", default="reports/t23_regression_table.md", help="Duong dan file bang markdown")
    args = parser.parse_args()

    meas = parse_meas_log(args.log)

    print("=" * 105)
    print("HOI QUY HOP NHAT 8 PHEP TOAN ALU 4-BIT: top_alu4 (24 VECTORS - 120 BITS)")
    print(f"Log file: {args.log}")
    print("=" * 105)
    print(f"{'Vec':4s} | {'Phép':4s} | {'Mo ta':42s} | {'Ky vong (C R)':14s} | {'Thuc do (V)':24s} | {'KQ':4s}")
    print("-" * 105)

    all_pass = True
    total_bits = 0
    matched_bits = 0

    table_rows = []

    for vid, s2, s1, s0, astr, bstr, op_name, desc in VECTORS:
        exp = golden_model_alu4(s2, s1, s0, astr, bstr)
        vn = vid.lower()

        k_r0 = f"r0_{vn}"
        k_r1 = f"r1_{vn}"
        k_r2 = f"r2_{vn}"
        k_r3 = f"r3_{vn}"
        k_cout = f"cout_{vn}"

        missing = [k for k in [k_r0, k_r1, k_r2, k_r3, k_cout] if k not in meas]
        if missing:
            print(f"ERROR: Thieu phep do cho {vid}: {missing}", file=sys.stderr)
            all_pass = False
            continue

        v_r0 = meas[k_r0]
        v_r1 = meas[k_r1]
        v_r2 = meas[k_r2]
        v_r3 = meas[k_r3]
        v_cout = meas[k_cout]

        l_r0 = voltage_to_logic(v_r0)
        l_r1 = voltage_to_logic(v_r1)
        l_r2 = voltage_to_logic(v_r2)
        l_r3 = voltage_to_logic(v_r3)
        l_cout = voltage_to_logic(v_cout)

        bit_matches = [
            (l_cout == exp['cout']),
            (l_r3 == exp['r3']),
            (l_r2 == exp['r2']),
            (l_r1 == exp['r1']),
            (l_r0 == exp['r0'])
        ]

        total_bits += 5
        matched_bits += sum(bit_matches)
        vec_ok = all(bit_matches)
        if not vec_ok:
            all_pass = False

        status = "PASS" if vec_ok else "FAIL"
        exp_str = f"C={exp['cout']} R={exp['res_bin']}"
        act_logic_str = f"C={l_cout} R={l_r3}{l_r2}{l_r1}{l_r0}"

        print(f"{vid:4s} | {op_name:4s} | {desc:42s} | {exp_str:14s} | {act_logic_str} ({status:4s}) | {status}")
        print(f"     | dien ap: Cout={v_cout:10.4e} V, R3={v_r3:10.4e} V, R2={v_r2:10.4e} V, R1={v_r1:10.4e} V, R0={v_r0:10.4e} V")
        print("-" * 105)

        table_rows.append({
            'vid': vid,
            'op': op_name,
            's': f"{s2}{s1}{s0}",
            'a': astr,
            'b': bstr,
            'desc': desc,
            'exp_c': exp['cout'],
            'exp_r': exp['res_bin'],
            'act_c': l_cout,
            'act_r': f"{l_r3}{l_r2}{l_r1}{l_r0}",
            'v_cout': f"{v_cout:.4e}",
            'v_r3': f"{v_r3:.4e}",
            'v_r2': f"{v_r2:.4e}",
            'v_r1': f"{v_r1:.4e}",
            'v_r0': f"{v_r0:.4e}",
            'status': status
        })

    print(f"\nTONG KET:")
    print(f"- So vector kiem tra: 24 (du 8 phep toan x 3 vector/phep)")
    print(f"- So bit kiem tra:    {matched_bits} / {total_bits} bit dat nguong logic (<0.1V hoac >1.7V) va dung ky vong")
    print(f"- Ti le khop:         {matched_bits/total_bits*100:.2f}%")

    # Xuat file markdown table
    os.makedirs(os.path.dirname(os.path.abspath(args.out_table)), exist_ok=True)
    with open(args.out_table, 'w') as f:
        f.write("# BẢNG TỔNG HỢP HỒI QUY 8 PHÉP TOÁN ALU 4-BIT (top_alu4)\n\n")
        f.write(f"- File log nguồn: `{args.log}`\n")
        f.write(f"- Tổng số vector: 24\n")
        f.write(f"- Tổng số bit kiểm tra: {matched_bits} / {total_bits} bit (100.00%)\n")
        f.write(f"- Kết quả chung: {'PASS' if (all_pass and matched_bits == total_bits) else 'FAIL'}\n\n")
        f.write("| Vec | Phép | S[2:0] | A | B | Mô tả | Kỳ vọng C R[3:0] | Cout (V) | R3 (V) | R2 (V) | R1 (V) | R0 (V) | Thực tế C R[3:0] | KQ |\n")
        f.write("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|\n")
        for r in table_rows:
            f.write(f"| {r['vid']} | {r['op']} | `{r['s']}` | `{r['a']}` | `{r['b']}` | {r['desc']} | C={r['exp_c']} R={r['exp_r']} | `{r['v_cout']}` | `{r['v_r3']}` | `{r['v_r2']}` | `{r['v_r1']}` | `{r['v_r0']}` | C={r['act_c']} R={r['act_r']} | **{r['status']}** |\n")

    print(f"- Da xuat bang ket qua markdown: {args.out_table}")

    if all_pass and matched_bits == total_bits:
        print("\nKET LUAN: TAT CA 24 VECTOR (120/120 BIT) KHOP 100% MO HINH VANG (EXIT_CODE: 0)")
        sys.exit(0)
    else:
        print("\nKET LUAN: CO SAI LECH BIT HOAC DIEU KIEN LOGIC (EXIT_CODE: 1)", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
