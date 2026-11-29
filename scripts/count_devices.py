#!/usr/bin/env python3
"""
scripts/count_devices.py
Kiem dem thiet bi va phan cap subcircuit tu cac file netlist SPICE (top_alu4).
Duyet de quy tu top-level .subckt top_alu4.
"""

import sys
import os
import re
from collections import Counter

def parse_spice_file(filepath):
    if not os.path.exists(filepath):
        print(f"ERROR: File not found: {filepath}", file=sys.stderr)
        sys.exit(1)

    # 1. Read and merge continuation lines
    with open(filepath, 'r') as f:
        raw_lines = f.readlines()

    lines = []
    for line in raw_lines:
        line_clean = line.strip()
        if not line_clean:
            continue
        if line_clean.startswith('+'):
            if lines:
                lines[-1] = lines[-1] + ' ' + line_clean[1:].strip()
        else:
            lines.append(line_clean)

    # 2. Extract subcircuits
    subckts = {}
    current_subckt = None
    subckt_content = []

    for line in lines:
        parts = line.split()
        first_token = parts[0].lower()

        if first_token == '.subckt':
            current_subckt = parts[1]
            subckt_content = []
        elif first_token == '.ends':
            if current_subckt:
                subckts[current_subckt] = subckt_content
                current_subckt = None
        elif current_subckt:
            subckt_content.append(line)

    return subckts

def analyze_subckt_primitives(subckts):
    # Categorize elements inside each subckt
    # primitives: mosfets (sky130_fd_pr__pfet_01v8, sky130_fd_pr__nfet_01v8)
    # sub_instances: calls to other subcircuits
    parsed_subckts = {}
    for name, content in subckts.items():
        pmos = 0
        nmos = 0
        instances = [] # list of (inst_name, cell_name)

        for line in content:
            if line.startswith('*') or line.startswith('.'):
                continue
            parts = line.split()
            inst_name = parts[0]

            # Check if this line is a primitive MOSFET
            line_str = line
            if 'sky130_fd_pr__pfet_01v8' in line_str:
                pmos += 1
            elif 'sky130_fd_pr__nfet_01v8' in line_str:
                nmos += 1
            elif inst_name.startswith('X') or inst_name.startswith('x'):
                # Subcircuit call: find the model/subckt name
                # Usually last token or before parameters
                # In xschem netlist: Xname pin1 pin2 ... subckt_name
                cell_name = parts[-1]
                # If there are params like mult=1, search backwards for known subckts
                if '=' in cell_name:
                    for token in reversed(parts[:-1]):
                        if '=' not in token:
                            cell_name = token
                            break
                instances.append((inst_name, cell_name))

        parsed_subckts[name] = {
            'pmos': pmos,
            'nmos': nmos,
            'instances': instances
        }
    return parsed_subckts

def count_hierarchical(parsed_subckts, top_cell='top_alu4'):
    if top_cell not in parsed_subckts:
        print(f"ERROR: Top cell '{top_cell}' not found in netlist!", file=sys.stderr)
        sys.exit(1)

    subckt_instance_counts = Counter()
    total_pmos = 0
    total_nmos = 0

    def recurse(cell_name, multiplier=1):
        nonlocal total_pmos, total_nmos
        if cell_name not in parsed_subckts:
            print(f"WARNING: Unknown subcircuit '{cell_name}'", file=sys.stderr)
            return

        data = parsed_subckts[cell_name]
        total_pmos += data['pmos'] * multiplier
        total_nmos += data['nmos'] * multiplier

        for inst_name, child_cell in data['instances']:
            subckt_instance_counts[child_cell] += multiplier
            recurse(child_cell, multiplier)

    recurse(top_cell, 1)

    return {
        'subckts': subckt_instance_counts,
        'pmos': total_pmos,
        'nmos': total_nmos,
        'total_mos': total_pmos + total_nmos
    }

def print_report(filepath, label):
    print("=" * 70)
    print(f"NETLIST: {filepath} ({label})")
    print("=" * 70)
    subckts = parse_spice_file(filepath)
    parsed = analyze_subckt_primitives(subckts)
    res = count_hierarchical(parsed, 'top_alu4')

    print(f"Top-level cell: top_alu4")
    print(f"Truc tiep trong top_alu4:")
    top_insts = parsed['top_alu4']['instances']
    for inst, cell in top_insts:
        print(f"  - {inst:12s}: {cell}")

    print(f"\nTong so instance tung loai subcircuit (sau trai phang phan cap):")
    for cell, count in sorted(res['subckts'].items()):
        print(f"  - {cell:16s}: {count:4d} instances")

    print(f"\nTong so linh kien MOSFET (trai phang):")
    print(f"  - sky130_fd_pr__pfet_01v8 (PMOS): {res['pmos']:4d}")
    print(f"  - sky130_fd_pr__nfet_01v8 (NMOS): {res['nmos']:4d}")
    print(f"  - TONG SO MOSFET               : {res['total_mos']:4d}")
    print("=" * 70)
    return res

def main():
    pre_layout_path = "sim/pre_layout/top_alu4.spice"
    lvs_path = "verification/lvs/top_alu4_sch.spice"

    if len(sys.argv) > 1:
        pre_layout_path = sys.argv[1]
    if len(sys.argv) > 2:
        lvs_path = sys.argv[2]

    res_pre = print_report(pre_layout_path, "Pre-layout (top_is_subckt 1)")
    print()
    res_lvs = print_report(lvs_path, "LVS (lvs_netlist 1)")

    # Assertions
    expected_pmos = 244
    expected_nmos = 244
    expected_total = 488

    print("\n" + "#" * 70)
    print("XAC MINH DOI CHIEU SO LIEU:")
    print(f"1. Pre-layout PMOS = {res_pre['pmos']} (ky vong {expected_pmos}): "
          f"{'PASS' if res_pre['pmos'] == expected_pmos else 'FAIL'}")
    print(f"2. Pre-layout NMOS = {res_pre['nmos']} (ky vong {expected_nmos}): "
          f"{'PASS' if res_pre['nmos'] == expected_nmos else 'FAIL'}")
    print(f"3. Pre-layout TONG = {res_pre['total_mos']} (ky vong {expected_total}): "
          f"{'PASS' if res_pre['total_mos'] == expected_total else 'FAIL'}")

    print(f"4. LVS PMOS        = {res_lvs['pmos']} (ky vong {expected_pmos}): "
          f"{'PASS' if res_lvs['pmos'] == expected_pmos else 'FAIL'}")
    print(f"5. LVS NMOS        = {res_lvs['nmos']} (ky vong {expected_nmos}): "
          f"{'PASS' if res_lvs['nmos'] == expected_nmos else 'FAIL'}")
    print(f"6. LVS TONG        = {res_lvs['total_mos']} (ky vong {expected_total}): "
          f"{'PASS' if res_lvs['total_mos'] == expected_total else 'FAIL'}")

    match_ok = (res_pre == res_lvs)
    print(f"7. Khop 100% giua Pre-layout va LVS: {'PASS' if match_ok else 'FAIL'}")
    print("#" * 70)

    if (res_pre['pmos'] == expected_pmos and
        res_pre['nmos'] == expected_nmos and
        res_pre['total_mos'] == expected_total and
        match_ok):
        print("KET QUA: TAT CA DIEU KIEN KIEM DEM DEU DAT (EXIT_CODE: 0)")
        sys.exit(0)
    else:
        print("KET QUA: CO SAI LECH SO LIEU (EXIT_CODE: 1)", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
