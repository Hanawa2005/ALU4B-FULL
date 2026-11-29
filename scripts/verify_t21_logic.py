#!/usr/bin/env python3
"""
scripts/verify_t21_logic.py
Kiem tra doc lap ket qua mo phong 12 vector phep logic (AND, OR, XOR, NOT)
tu logs/T21_ngspice.log cho mach top_alu4.
Xac minh Result khop logic 100%, Cout = 0 tren toan bo 12 vector,
va chung minh NOT doc lap voi B (V09 == V10).
"""

import sys
import os
import re

VECTORS = [
    # (name, desc, S2, S1, S0, A_bin, B_bin)
    ("V00", "AND 1010 & 1100", 0, 1, 0, "1010", "1100"),
    ("V01", "AND 1111 & 1111 (cout_raw=1)", 0, 1, 0, "1111", "1111"),
    ("V02", "AND 1111 & 0000 (mask 0)", 0, 1, 0, "1111", "0000"),
    ("V03", "OR  1010 | 0101 (xen ke)", 0, 1, 1, "1010", "0101"),
    ("V04", "OR  0000 | 0000 (toan 0)", 0, 1, 1, "0000", "0000"),
    ("V05", "OR  1111 | 1111 (cout_raw=1)", 0, 1, 1, "1111", "1111"),
    ("V06", "XOR 1010 ^ 1100 (thuong)", 1, 0, 0, "1010", "1100"),
    ("V07", "XOR 1111 ^ 1111 (cout_raw=1)", 1, 0, 0, "1111", "1111"),
    ("V08", "XOR 1010 ^ 0101 (doi nhau)", 1, 0, 0, "1010", "0101"),
    ("V09", "NOT ~1010 (B=0000)", 1, 0, 1, "1010", "0000"),
    ("V10", "NOT ~1010 (B=1111)", 1, 0, 1, "1010", "1111"),
    ("V11", "NOT ~0000 (B=1010)", 1, 0, 1, "0000", "1010"),
]

def calc_expected_logic(s2, s1, s0, a_str, b_str):
    a = int(a_str, 2)
    b = int(b_str, 2)
    
    if s2 == 0 and s1 == 1 and s0 == 0:
        # AND
        res_int = a & b
    elif s2 == 0 and s1 == 1 and s0 == 1:
        # OR
        res_int = a | b
    elif s2 == 1 and s1 == 0 and s0 == 0:
        # XOR
        res_int = a ^ b
    elif s2 == 1 and s1 == 0 and s0 == 1:
        # NOT (~A, independent of B)
        res_int = (~a) & 0xF
    else:
        raise ValueError(f"Khong phai phep logic: {s2}{s1}{s0}")
        
    cout = 0 # Moi phep logic bat buoc Cout = 0 do gating
    res_bin = f"{res_int:04b}" # R3 R2 R1 R0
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
        print(f"ERROR: Log file not found: {logfile}", file=sys.stderr)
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
    logfile = "logs/T21_ngspice.log"
    if len(sys.argv) > 1:
        logfile = sys.argv[1]
        
    meas = parse_meas_log(logfile)
    
    print("=" * 95)
    print("KIEM TRA KET QUA MO PHONG PRE-LAYOUT: top_alu4 (AND, OR, XOR, NOT - 12 VECTORS)")
    print(f"Log file: {logfile}")
    print("=" * 95)
    print(f"{'Vec':4s} | {'Mo ta':30s} | {'Ky vong (C R3..0)':18s} | {'Thuc do (V)':30s} | {'KQ':4s}")
    print("-" * 95)
    
    all_pass = True
    total_bits = 0
    matched_bits = 0
    
    vector_results = {}
    
    for vname, desc, s2, s1, s0, astr, bstr in VECTORS:
        exp = calc_expected_logic(s2, s1, s0, astr, bstr)
        vn = vname.lower()
        
        k_r0 = f"r0_{vn}"
        k_r1 = f"r1_{vn}"
        k_r2 = f"r2_{vn}"
        k_r3 = f"r3_{vn}"
        k_cout = f"cout_{vn}"
        
        missing = [k for k in [k_r0, k_r1, k_r2, k_r3, k_cout] if k not in meas]
        if missing:
            print(f"ERROR: Thieu phep do cho {vname}: {missing}", file=sys.stderr)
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
        
        vector_results[vname] = (l_r3, l_r2, l_r1, l_r0, l_cout)
        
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
            
        exp_str = f"C={exp['cout']} R={exp['res_bin']}"
        act_logic_str = f"C={l_cout} R={l_r3}{l_r2}{l_r1}{l_r0}"
        
        status = "PASS" if vec_ok else "FAIL"
        print(f"{vname:4s} | {desc:30s} | {exp_str:18s} | {act_logic_str} ({status}) | {status}")
        print(f"     | dien ap do duoc: Cout={v_cout:11.4e} V, R3={v_r3:11.4e} V, R2={v_r2:11.4e} V, R1={v_r1:11.4e} V, R0={v_r0:11.4e} V")
        print("-" * 95)
        
    print(f"\nTONG KET:")
    print(f"- So vector kiem tra: 12")
    print(f"- So bit kiem tra:    {matched_bits} / {total_bits} bit dat nguong logic (<0.1V hoac >1.7V) va dung ky vong")
    print(f"- Ti le khop:         {matched_bits/total_bits*100:.2f}%")
    
    # Kiem tra rieng:
    # 1. NOT doc lap voi B: V09 == V10
    v09_res = vector_results.get("V09")
    v10_res = vector_results.get("V10")
    not_independent = (v09_res is not None and v09_res == v10_res)
    print(f"- Kiem chung NOT doc lap B (V09 == V10): {'PASS' if not_independent else 'FAIL'}")
    if not_independent:
        print(f"  V09 (~1010, B=0000) -> R={v09_res[0]}{v09_res[1]}{v09_res[2]}{v09_res[3]}, C={v09_res[4]}")
        print(f"  V10 (~1010, B=1111) -> R={v10_res[0]}{v10_res[1]}{v10_res[2]}{v10_res[3]}, C={v10_res[4]}")
        
    # 2. Cout = 0 tren ca 12 vector
    all_cout_zero = all(vector_results[v][4] == 0 for v in vector_results)
    print(f"- Kiem chung Cout = 0 tren ca 12 vector: {'PASS' if all_cout_zero else 'FAIL'}")
    
    if all_pass and matched_bits == total_bits and not_independent and all_cout_zero:
        print("\nKET LUAN: TAT CA 12 VECTOR (60/60 BIT) KHOP 100% KY VONG TOAN HOC (EXIT_CODE: 0)")
        sys.exit(0)
    else:
        print("\nKET LUAN: CO SAI LECH BIT HOAC DIEU KIEN LOGIC (EXIT_CODE: 1)", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
