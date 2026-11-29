#!/usr/bin/env python3
"""
scripts/verify_t22_shift.py
Kiem tra doc lap ket qua mo phong 10 vector phep dich (SHL, SHR)
tu logs/T22_ngspice.log cho mach top_alu4.
Xac minh Result khop logic 100%, Cout = 0 tren toan bo 10 vector,
va kiem chung bit moi duoc dien 0 (R0=0 moi SHL, R3=0 moi SHR).
"""

import sys
import os
import re

VECTORS = [
    # (name, desc, S2, S1, S0, A_bin, B_bin)
    ("V00", "SHL 0001 (B=0000, thuong)", 1, 1, 0, "0001", "0000"),
    ("V01", "SHL 0101 (B=1111, xen ke)", 1, 1, 0, "0101", "1111"),
    ("V02", "SHL 1000 (B=1111, A3 rot)", 1, 1, 0, "1000", "1111"),
    ("V03", "SHL 1111 (B=1111, A3 rot, R0=0)", 1, 1, 0, "1111", "1111"),
    ("V04", "SHL 0000 (B=1010, toan 0)", 1, 1, 0, "0000", "1010"),
    ("V05", "SHR 1000 (B=0000, thuong)", 1, 1, 1, "1000", "0000"),
    ("V06", "SHR 1010 (B=1111, xen ke)", 1, 1, 1, "1010", "1111"),
    ("V07", "SHR 0001 (B=1111, A0 rot)", 1, 1, 1, "0001", "1111"),
    ("V08", "SHR 1111 (B=1111, A0 rot, R3=0)", 1, 1, 1, "1111", "1111"),
    ("V09", "SHR 0000 (B=0101, toan 0)", 1, 1, 1, "0000", "0101"),
]

def calc_expected_shift(s2, s1, s0, a_str, b_str):
    a = int(a_str, 2)
    b = int(b_str, 2)
    
    if s2 == 1 and s1 == 1 and s0 == 0:
        # SHL: {A[2:0], 0}
        res_int = (a << 1) & 0xF
    elif s2 == 1 and s1 == 1 and s0 == 1:
        # SHR: {0, A[3:1]}
        res_int = (a >> 1) & 0xF
    else:
        raise ValueError(f"Khong phai phep dich: {s2}{s1}{s0}")
        
    cout = 0  # Moi phep dich bat buoc Cout = 0 do gating
    res_bin = f"{res_int:04b}"  # R3 R2 R1 R0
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
    logfile = "logs/T22_ngspice.log"
    if len(sys.argv) > 1:
        logfile = sys.argv[1]
        
    meas = parse_meas_log(logfile)
    
    print("=" * 95)
    print("KIEM TRA KET QUA MO PHONG PRE-LAYOUT: top_alu4 (SHL, SHR - 10 VECTORS)")
    print(f"Log file: {logfile}")
    print("=" * 95)
    print(f"{'Vec':4s} | {'Mo ta':34s} | {'Ky vong (C R3..0)':18s} | {'Thuc do (V)':30s} | {'KQ':4s}")
    print("-" * 95)
    
    all_pass = True
    total_bits = 0
    matched_bits = 0
    
    vector_results = {}
    
    for vname, desc, s2, s1, s0, astr, bstr in VECTORS:
        exp = calc_expected_shift(s2, s1, s0, astr, bstr)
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
        
        vector_results[vname] = (l_r3, l_r2, l_r1, l_r0, l_cout, v_r3, v_r2, v_r1, v_r0, v_cout)
        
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
        print(f"{vname:4s} | {desc:34s} | {exp_str:18s} | {act_logic_str} ({status}) | {status}")
        print(f"     | dien ap do duoc: Cout={v_cout:11.4e} V, R3={v_r3:11.4e} V, R2={v_r2:11.4e} V, R1={v_r1:11.4e} V, R0={v_r0:11.4e} V")
        print("-" * 95)
        
    print(f"\nTONG KET:")
    print(f"- So vector kiem tra: 10")
    print(f"- So bit kiem tra:    {matched_bits} / {total_bits} bit dat nguong logic (<0.1V hoac >1.7V) va dung ky vong")
    print(f"- Ti le khop:         {matched_bits/total_bits*100:.2f}%")
    
    # Kiem tra rieng:
    # 1. Bit moi duoc dien 0: R0 = 0 o moi SHL (V00..V04)
    shl_r0_zero = all(vector_results[f"V0{i}"][3] == 0 for i in range(5) if f"V0{i}" in vector_results)
    max_shl_r0_v = max(vector_results[f"V0{i}"][8] for i in range(5) if f"V0{i}" in vector_results)
    print(f"- Kiem chung R0 = 0 tren moi phep SHL (V00..V04): {'PASS' if shl_r0_zero else 'FAIL'} (max R0 = {max_shl_r0_v:.4e} V < 0.1 V)")
    
    # 2. Bit moi duoc dien 0: R3 = 0 o moi SHR (V05..V09)
    shr_r3_zero = all(vector_results[f"V0{i}"][0] == 0 for i in range(5, 10) if f"V0{i}" in vector_results)
    max_shr_r3_v = max(vector_results[f"V0{i}"][5] for i in range(5, 10) if f"V0{i}" in vector_results)
    print(f"- Kiem chung R3 = 0 tren moi phep SHR (V05..V09): {'PASS' if shr_r3_zero else 'FAIL'} (max R3 = {max_shr_r3_v:.4e} V < 0.1 V)")
    
    # 3. Cout = 0 tren ca 10 vector (bao gom khi bit 1 bi rot ra ngoai hoac cout_raw = 1)
    all_cout_zero = all(vector_results[v][4] == 0 for v in vector_results)
    max_cout_v = max(vector_results[v][9] for v in vector_results)
    print(f"- Kiem chung Cout = 0 tren ca 10 vector: {'PASS' if all_cout_zero else 'FAIL'} (max Cout = {max_cout_v:.4e} V < 0.1 V)")
    
    # 4. Doc lap voi B: so sanh cac cap vector co A giong nhau nhung B khac nhau
    # SHL: V02 (A=1000, B=1111) vs SHL A=1000, B=0000; hoac V03 (A=1111, B=1111)
    # SHR: V05 (A=1000, B=0000) vs V06 (A=1010, B=1111)
    # Ta kiem tra ca 10 vector khop ky vong toan hoc (vốn chi phu thuoc A)
    
    if all_pass and matched_bits == total_bits and shl_r0_zero and shr_r3_zero and all_cout_zero:
        print("\nKET LUAN: TAT CA 10 VECTOR (50/50 BIT) KHOP 100% KY VONG TOAN HOC (EXIT_CODE: 0)")
        sys.exit(0)
    else:
        print("\nKET LUAN: CO SAI LECH BIT HOAC DIEU KIEN LOGIC (EXIT_CODE: 1)", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
