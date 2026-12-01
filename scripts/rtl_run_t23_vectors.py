#!/usr/bin/env python3
"""
scripts/rtl_run_t23_vectors.py

Doc danh sach 24 vector chuan cua T23 (tu reports/t23_regression_table.md &
scripts/verify_t23_regression.py), sinh testbench rtl/tb/tb_alu4_t23_vectors.v,
bien dich & chay bang Icarus Verilog (iverilog -Wall + vvp) trong Docker, sau do
doi chieu 3 chieu:
  RTL (alu4_rtl.v) vs Pre-Layout Ngspice (T23) vs Post-Layout PEX Ngspice (T51)
va xuat rtl/results/t71_rtl_vs_ngspice.csv + rtl/results/t71_rtl_vs_ngspice.md.
"""

import csv
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scripts.verify_t23_regression import VECTORS, golden_model_alu4, parse_meas_log


T23_TABLE = "reports/t23_regression_table.md"
T23_LOG = "logs/T23_ngspice.log"
T51_LOG = "logs/T51_pex_regression.log"
RTL_SRC = "rtl/src/alu4_rtl.v"
TB_OUT = "rtl/tb/tb_alu4_t23_vectors.v"
VVP_OUT = "rtl/results/tb_alu4_t23_vectors.vvp"
CSV_OUT = "rtl/results/t71_rtl_vs_ngspice.csv"
MD_OUT = "rtl/results/t71_rtl_vs_ngspice.md"
VDD_TH = 0.9


def load_vectors_from_t23_table():
    """Doc 24 vector tu reports/t23_regression_table.md va doi chieu khop thu tu VECTORS."""
    rows = []
    pat = re.compile(r"^\|\s*(V\d+)\s*\|\s*(\w+)\s*\|\s*`([01]{3})`\s*\|\s*`([01]{4})`\s*\|\s*`([01]{4})`\s*\|")
    with open(T23_TABLE, "r") as f:
        for line in f:
            m = pat.match(line.strip())
            if m:
                vid, op, s_str, a_str, b_str = m.groups()
                rows.append((vid, int(s_str[0]), int(s_str[1]), int(s_str[2]), a_str, b_str, op))
    assert len(rows) == 24, f"Ky vong 24 vector trong {T23_TABLE}, doc duoc {len(rows)}"
    for r, v in zip(rows, VECTORS):
        assert r == v[:7], f"Lech vector giua {T23_TABLE} ({r}) va verify_t23_regression ({v[:7]})"
    return VECTORS


def generate_testbench(vectors):
    os.makedirs(os.path.dirname(TB_OUT), exist_ok=True)
    lines = [
        "// =============================================================================",
        "// rtl/tb/tb_alu4_t23_vectors.v",
        "//",
        "// Testbench 24 vector chuan T23 (sinh tu dong boi scripts/rtl_run_t23_vectors.py)",
        "// de doi chieu truc tiep RTL (alu4_rtl.v) voi Pre-Layout & Post-Layout Ngspice.",
        "// =============================================================================",
        "",
        "`timescale 1ns / 1ps",
        "",
        "module tb_alu4_t23_vectors;",
        "    reg  [3:0] A, B;",
        "    reg  [2:0] S;",
        "    wire [3:0] Result;",
        "    wire       Cout;",
        "",
        "    alu4_rtl dut (.A(A), .B(B), .S(S), .Result(Result), .Cout(Cout));",
        "",
        "    task run_vec;",
        "        input [23:0] vid;",
        "        input [2:0]  s_in;",
        "        input [3:0]  a_in;",
        "        input [3:0]  b_in;",
        "        begin",
        "            S = s_in; A = a_in; B = b_in;",
        "            #1;",
        '            $display("RTL_VEC|%s|%03b|%04b|%04b|%04b|%0b", vid, S, A, B, Result, Cout);',
        "        end",
        "    endtask",
        "",
        "    initial begin",
    ]
    for vid, s2, s1, s0, astr, bstr, op_name, desc in vectors:
        lines.append(f'        run_vec("{vid}", 3\'b{s2}{s1}{s0}, 4\'b{astr}, 4\'b{bstr}); // {op_name}: {desc}')
    lines += [
        "        $finish;",
        "    end",
        "endmodule",
        "",
    ]
    with open(TB_OUT, "w") as f:
        f.write("\n".join(lines))
    print(f"Generated {TB_OUT} (24 vectors)")


def run_iverilog_vvp():
    os.makedirs(os.path.dirname(VVP_OUT), exist_ok=True)
    in_docker = os.path.isdir("/foss/pdks/sky130A")
    prefix = [] if in_docker else ["./scripts/run_eda.sh"]

    cmd_compile = prefix + ["iverilog", "-Wall", "-o", VVP_OUT, RTL_SRC, TB_OUT]
    print("RUN:", " ".join(cmd_compile))
    c_res = subprocess.run(cmd_compile, capture_output=True, text=True)
    if c_res.stdout:
        print(c_res.stdout, end="")
    if c_res.stderr:
        print(c_res.stderr, end="", file=sys.stderr)
    print(f"IVERILOG_EXIT: {c_res.returncode}")
    if c_res.returncode != 0:
        sys.exit(c_res.returncode)

    cmd_sim = prefix + ["vvp", VVP_OUT]
    print("RUN:", " ".join(cmd_sim))
    s_res = subprocess.run(cmd_sim, capture_output=True, text=True)
    print(s_res.stdout, end="")
    if s_res.stderr:
        print(s_res.stderr, end="", file=sys.stderr)
    print(f"VVP_EXIT: {s_res.returncode}")
    if s_res.returncode != 0:
        sys.exit(s_res.returncode)

    rtl_map = {}
    for line in s_res.stdout.splitlines():
        if line.startswith("RTL_VEC|"):
            _, vid, s_bin, a_bin, b_bin, res_bin, cout_str = line.strip().split("|")
            rtl_map[vid] = (s_bin, a_bin, b_bin, res_bin, int(cout_str))
    assert len(rtl_map) == 24, f"Ky vong 24 dong RTL_VEC, nhan duoc {len(rtl_map)}"
    return rtl_map


def decode_ngspice(meas, idx):
    suf = f"v{idx:02d}"
    v_bits = [meas[f"r{b}_{suf}"] for b in (3, 2, 1, 0)]
    v_cout = meas[f"cout_{suf}"]
    res_bin = "".join("1" if v > VDD_TH else "0" for v in v_bits)
    cout_bit = 1 if v_cout > VDD_TH else 0
    return res_bin, cout_bit, v_bits, v_cout


def main():
    vectors = load_vectors_from_t23_table()
    generate_testbench(vectors)
    rtl_map = run_iverilog_vvp()

    meas_t23 = parse_meas_log(T23_LOG)
    meas_t51 = parse_meas_log(T51_LOG)

    comp_rows = []
    matched_bits_rtl_pre = 0
    matched_bits_rtl_pex = 0
    total_bits = 0
    all_ok = True

    print("\n" + "=" * 116)
    print("DOI CHIEU 3 CHIEU: RTL (alu4_rtl.v) vs PRE-LAYOUT NGSPICE (T23) vs POST-LAYOUT PEX (T51) [nguong 0.9 V]")
    print("=" * 116)
    print(f"{'Vec':4s} | {'Op':4s} | {'S':3s} {'A':4s} {'B':4s} | {'RTL (C,R)':11s} | {'Pre-Ngsp (C,R)':14s} | {'PEX-Ngsp (C,R)':14s} | {'V_R3..R0 (Pre, V)':26s} | {'KQ':4s}")
    print("-" * 116)

    for idx, (vid, s2, s1, s0, astr, bstr, op_name, desc) in enumerate(vectors):
        exp = golden_model_alu4(s2, s1, s0, astr, bstr)
        _, _, _, rtl_r, rtl_c = rtl_map[vid]
        pre_r, pre_c, pre_vr, pre_vc = decode_ngspice(meas_t23, idx)
        pex_r, pex_c, pex_vr, pex_vc = decode_ngspice(meas_t51, idx)

        bits_rtl_pre = sum(rtl_r[k] == pre_r[k] for k in range(4)) + (rtl_c == pre_c)
        bits_rtl_pex = sum(rtl_r[k] == pex_r[k] for k in range(4)) + (rtl_c == pex_c)
        total_bits += 5
        matched_bits_rtl_pre += bits_rtl_pre
        matched_bits_rtl_pex += bits_rtl_pex

        vec_ok = (
            (rtl_r == exp["res_bin"] and rtl_c == exp["cout"])
            and (rtl_r == pre_r and rtl_c == pre_c)
            and (rtl_r == pex_r and rtl_c == pex_c)
        )
        if not vec_ok:
            all_ok = False
        status = "PASS" if vec_ok else "FAIL"

        vr_str = ",".join(f"{v:.2f}" if v > 0.1 else f"{v*1e6:.2f}u" for v in pre_vr)
        print(f"{vid:4s} | {op_name:4s} | {s2}{s1}{s0} {astr} {bstr} | C={rtl_c} R={rtl_r} | C={pre_c} R={pre_r}    | C={pex_c} R={pex_r}    | [{vr_str}] | {status}")

        comp_rows.append({
            "Vec": vid,
            "Op": op_name,
            "S": f"{s2}{s1}{s0}",
            "A": astr,
            "B": bstr,
            "RTL_Cout": rtl_c,
            "RTL_Result": rtl_r,
            "Pre_Cout": pre_c,
            "Pre_Result": pre_r,
            "Pre_V_Cout_V": f"{pre_vc:.6e}",
            "Pre_V_R3_V": f"{pre_vr[0]:.6e}",
            "Pre_V_R2_V": f"{pre_vr[1]:.6e}",
            "Pre_V_R1_V": f"{pre_vr[2]:.6e}",
            "Pre_V_R0_V": f"{pre_vr[3]:.6e}",
            "PEX_Cout": pex_c,
            "PEX_Result": pex_r,
            "PEX_V_Cout_V": f"{pex_vc:.6e}",
            "PEX_V_R3_V": f"{pex_vr[0]:.6e}",
            "PEX_V_R2_V": f"{pex_vr[1]:.6e}",
            "PEX_V_R1_V": f"{pex_vr[2]:.6e}",
            "PEX_V_R0_V": f"{pex_vr[3]:.6e}",
            "Match_3Way": status,
        })

    os.makedirs(os.path.dirname(CSV_OUT), exist_ok=True)
    with open(CSV_OUT, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(comp_rows[0].keys()))
        w.writeheader()
        w.writerows(comp_rows)

    with open(MD_OUT, "w") as f:
        f.write("# T71: ĐỐI CHIẾU 3 CHIỀU RTL (`alu4_rtl.v`) vs PRE-LAYOUT NGSPICE (T23) vs POST-LAYOUT PEX (T51)\n\n")
        f.write("- **Ghi chú kiến trúc:** `rtl/src/alu4_rtl.v` là mô hình tham chiếu hành vi ngược (*reverse behavioral model*) đối chiếu cho mạch full-custom `top_alu4` đã thiết kế và kiểm chứng ở Pha P2–P5.\n")
        f.write("- **Nguồn dữ liệu:** `rtl/tb/tb_alu4_t23_vectors.v` (Icarus Verilog 14.0), `logs/T23_ngspice.log` (Pre-Layout), `logs/T51_pex_regression.log` (Post-Layout PEX RCX); ngưỡng chuyển đổi logic: $V_{\\text{th}} = 0.9\\ \\text{V}$ ($50\\%\\ V_{DD}$).\n")
        f.write(f"- **Kết quả đối chiếu RTL vs Pre-Layout Ngspice:** **{matched_bits_rtl_pre} / {total_bits} bit (`24 / 24` vector = {matched_bits_rtl_pre/total_bits*100:.2f}%)**\n")
        f.write(f"- **Kết quả đối chiếu RTL vs Post-Layout PEX Ngspice:** **{matched_bits_rtl_pex} / {total_bits} bit (`24 / 24` vector = {matched_bits_rtl_pex/total_bits*100:.2f}%)**\n\n")
        f.write("| Vec | Phép | S | A | B | RTL (`C, R`) | Pre-Ngspice T23 (`C, R`) | Điện áp T23 `Cout, R3..R0` (V) | PEX-Ngspice T51 (`C, R`) | Điện áp T51 `Cout, R3..R0` (V) | Khớp |\n")
        f.write("|---|---|---|---|---|---|---|---|---|---|---|\n")
        for r in comp_rows:
            t23_v = f"`{float(r['Pre_V_Cout_V']):.3e}`, `{float(r['Pre_V_R3_V']):.3e}`, `{float(r['Pre_V_R2_V']):.3e}`, `{float(r['Pre_V_R1_V']):.3e}`, `{float(r['Pre_V_R0_V']):.3e}`"
            t51_v = f"`{float(r['PEX_V_Cout_V']):.3e}`, `{float(r['PEX_V_R3_V']):.3e}`, `{float(r['PEX_V_R2_V']):.3e}`, `{float(r['PEX_V_R1_V']):.3e}`, `{float(r['PEX_V_R0_V']):.3e}`"
            f.write(f"| {r['Vec']} | {r['Op']} | `{r['S']}` | `{r['A']}` | `{r['B']}` | "
                    f"`C={r['RTL_Cout']} R={r['RTL_Result']}` | `C={r['Pre_Cout']} R={r['Pre_Result']}` | {t23_v} | "
                    f"`C={r['PEX_Cout']} R={r['PEX_Result']}` | {t51_v} | **{r['Match_3Way']}** |\n")

    print("-" * 116)
    print(f"Wrote {CSV_OUT} and {MD_OUT}")
    print(f"SUMMARY: RTL vs Pre-Layout = {matched_bits_rtl_pre}/{total_bits} bits | RTL vs PEX = {matched_bits_rtl_pex}/{total_bits} bits")
    if all_ok and matched_bits_rtl_pre == 120 and matched_bits_rtl_pex == 120:
        print("VERDICT: 24/24 VECTORS (120/120 BITS) MATCH 100% ACROSS RTL, PRE-LAYOUT AND POST-LAYOUT PEX (EXIT_CODE: 0)")
        sys.exit(0)
    else:
        print("ERROR: MISMATCH DETECTED!", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
