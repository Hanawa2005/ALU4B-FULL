#!/usr/bin/env python3
"""
scripts/verify_t20_arith.py
Kiem tra doc lap ket qua mo phong 12 vector phep so hoc (ADD & SUB)
tu logs/T20_ngspice.log cho mach top_alu4.
"""

import sys
import os
import re

VECTORS = [
    # (name, desc, S2, S1, S0, A_bin, B_bin)
    ("V00", "ADD 0000+0000 (bien 0)", 0, 0, 0, "0000", "0000"),
    ("V01", "ADD 0101+0011 (thuong 5+3=8)", 0, 0, 0, "0101", "0011"),
    ("V02", "ADD 1010+0101 (bien 1111)", 0, 0, 0, "1010", "0101"),
    ("V03", "ADD 1111+0001 (carry lan 0->3)", 0, 0, 0, "1111", "0001"),
    ("V04", "ADD 1111+1111 (bien toan 1)", 0, 0, 0, "1111", "1111"),
    ("V05", "ADD 1001+0111 (thuong 9+7=16)", 0, 0, 0, "1001", "0111"),
    ("V06", "SUB 0000-0000 (bien 0-0)", 0, 0, 1, "0000", "0000"),
    ("V07", "SUB 0111-0010 (A>B 7-2=5)", 0, 0, 1, "0111", "0010"),
    ("V08", "SUB 1010-1010 (A=B 10-10=0)", 0, 0, 1, "1010", "1010"),
    ("V09", "SUB 1111-0001 (bien 15-1=14)", 0, 0, 1, "1111", "0001"),
    ("V10", "SUB 0000-0001 (borrow 0-1)", 0, 0, 1, "0000", "0001"),
    ("V11", "SUB 0011-1010 (borrow 3-10)", 0, 0, 1, "0011", "1010"),
]

def calc_expected_arith(s2, s1, s0, a_str, b_str):
    a = int(a_str, 2)
    b = int(b_str, 2)
    
    if s2 == 0 and s1 == 0 and s0 == 0:
        # ADD: A + B
        full_sum = a + b
        res_int = full_sum & 0xF
        cout = 1 if full_sum >= 16 else 0
    elif s2 == 0 and s1 == 0 and s0 == 1:
        # SUB: A + ~B + 1
        b_inv = (~b) & 0xF
        full_sub = a + b_inv + 1
        res_int = full_sub & 0xF
        cout = 1 if full_sub >= 16 else 0
    else:
        raise ValueError(f"Khong phai phep arith: {s2}{s1}{s0}")
        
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
        return None # Giua 0.1 va 1.7 la khong hop le

def main():
    logfile = "logs/T20_ngspice.log"
    if len(sys.argv) > 1:
        logfile = sys.argv[1]
        
    meas = parse_meas_log(logfile)
    
    print("=" * 95)
    print("KIEM TRA KET QUA MO PHONG PRE-LAYOUT: top_alu4 (ADD & SUB - 12 VECTORS)")
    print(f"Log file: {logfile}")
    print("=" * 95)
    print(f"{'Vec':4s} | {'Mo ta':30s} | {'Ky vong (C R3..0)':18s} | {'Thuc do (V)':30s} | {'KQ':4s}")
    print("-" * 95)
    
    all_pass = True
    total_bits = 0
    matched_bits = 0
    
    for vname, desc, s2, s1, s0, astr, bstr in VECTORS:
        exp = calc_expected_arith(s2, s1, s0, astr, bstr)
        vn = vname.lower()
        
        # Keys in meas log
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
        meas_vals_str = f"C={v_cout:.2e} R={v_r3:.2e},{v_r2:.2e},{v_r1:.2e},{v_r0:.2e}"
        
        status = "PASS" if vec_ok else "FAIL"
        print(f"{vname:4s} | {desc:30s} | {exp_str:18s} | {act_logic_str} ({status}) | {status}")
        print(f"     | dien ap do duoc: Cout={v_cout:11.4e} V, R3={v_r3:11.4e} V, R2={v_r2:11.4e} V, R1={v_r1:11.4e} V, R0={v_r0:11.4e} V")
        print("-" * 95)
        
    print(f"\nTONG KET:")
    print(f"- So vector kiem tra: 12")
    print(f"- So bit kiem tra:    {matched_bits} / {total_bits} bit dat nguong logic (<0.1V hoac >1.7V) va dung ky vong")
    print(f"- Ti le khop:         {matched_bits/total_bits*100:.2f}%")
    
    if all_pass and matched_bits == total_bits:
        print("KET LUAN: TAT CA 12 VECTOR (60/60 BIT) KHOP 100% KY VONG TOAN HOC (EXIT_CODE: 0)")
        sys.exit(0)
    else:
        print("KET LUAN: CO SAI LECH BIT HOAC KHONG DAT NGUONG DIEN AP (EXIT_CODE: 1)", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
