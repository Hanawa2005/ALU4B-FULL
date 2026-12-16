#!/usr/bin/env bash
# ==============================================================================
# scripts/defense_menu.sh
#
# Menu mo nhanh phuc vu bao ve / trinh bay do an ALU 4-bit (SKY130A).
# Khong sua doi bat ky file thiet ke hay bao cao nao; cac luot chay demo
# tu dong ghi log tam vao /tmp/ de giu sach trang thai Git.
# ==============================================================================

set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJ_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
cd "$PROJ_ROOT" || exit 1

pause_enter() {
    echo ""
    read -rp "Nhan [Enter] de quay lai menu..." _
}

show_summary() {
    clear 2>/dev/null || true
    cat << 'EOF'
================================================================================
   TOM TAT SO LIEU CHOT TRINH BAY (ALU 4-BIT FULL-CUSTOM - SKY130A)
================================================================================
1. Dac ta: 8 phep toan (000 ADD, 001 SUB, 010 AND, 011 OR, 100 XOR, 101 NOT,
           110 SHL, 111 SHR), VDD = 1.8 V, CL = 10 fF, tr = tf = 100 ps,
           nguong do 0.9 V. Sizing: L = 0.15 um, Wn = 0.42 um, Wp = 0.84 um.
2. Phan cap (5 cap, 8 khoi, 100% DRC=0 & Netgen LVS match uniquely):
   - cell_inv  :  2.000 x  3.600 um |   2T ( 1P+ 1N) |  4 ports
   - cell_nand2:  3.000 x  3.600 um |   4T ( 2P+ 2N) |  5 ports
   - cell_nor2 :  3.000 x  3.600 um |   4T ( 2P+ 2N) |  5 ports
   - cell_mux2 :  4.900 x  3.600 um |   4T ( 2P+ 2N) |  7 ports
   - cell_xor2 : 12.000 x  3.600 um |  16T ( 8P+ 8N) |  5 ports (4x nand2)
   - cell_fa   : 33.000 x  3.600 um |  44T (22P+22N) |  7 ports (2x xor2 + 3x nand2)
   - slice_alu1b:49.000 x 18.950 um | 118T (59P+59N) | 15 ports (16 subcells)
   - top_alu4  : 53.000 x 100.950 um = 5350.350 um2 (core 49.000 x 95.600 = 4684.400 um2)
                 488 MOSFET (244P + 244N), 18 ports, 4 lop kim loai (M1..M4)
   - GDSII     : layout/top/top_alu4.gds (82166 B, 0 loi offgrid/CIF)
3. Hoi quy & Hieu nang:
   - Pre-Layout (T23/T24/T25, tt):
     * Hoi quy: 24/24 vector (120/120 bit = 100%), muc 0: 0.144-3.578 uV, muc 1: 1.8000 V
     * Delay  : tpd_r3 = 822.590 ps (tphl=813.163, tplh=832.017), tpd_cout = 668.053 ps
     * Power  : p_stat_avg = 95.3962 nW, p_avg_crit = 19.3451 uW, pdp_crit = 15.9131 fJ
                p_avg_reg = 26.1112 uW, e_total_reg = 12.5208 pJ, pdp_reg = 21.4788 fJ
   - Post-Layout PEX (T50/T51/T52/T53):
     * RCX    : 1174 tu C* (tong 879.633410 fF) + 2594 tro R* (avg 532.06 ohm)
     * Hoi quy: 24/24 vector (120/120 bit = 100%), muc 0: 1.047-1.985 uV, muc 1: 1.8000 V
     * Corners tpd_r3 (PEX): 1263.54 ps (ff) < 1755.04 ps (tt) < 2663.67 ps (ss)
     * Corners p_stat (PEX): 9.88 nW (ss) < 92.49 nW (tt) < 2387.77 nW (ff) [241.6x]
     * Co chai duong gang: c3->Result3 (42.2-46.2%), B0->c1 (25.2-28.6%)
4. RTL kiem chung nguoc & Yosys tham khao (T70-T73):
   - alu4_rtl.v: 2048/2048 vector (100%, 13/13 bien), doi chieu 3 chieu 24/24 (120/120 bit)
   - Yosys 0.64 + sky130_fd_sc_hd (chi tham khao pre-P&R): 66 cells (26 loai),
     460 MOSFET (229N+231P), 401.635200 um2 (pre-P&R), GLS 2048/2048 PASS.
================================================================================
EOF
    pause_enter
}

open_magic_menu() {
    echo ""
    echo "--- MO MAGIC GUI (Layout) ---"
    echo "  1) top_alu4    (layout/top/top_alu4.mag)"
    echo "  2) slice_alu1b (layout/slice/slice_alu1b.mag)"
    echo "  3) cell_fa     (layout/cell/cell_fa.mag)"
    echo "  4) cell_mux2   (layout/cell/cell_mux2.mag)"
    echo "  5) cell_xor2   (layout/cell/cell_xor2.mag)"
    echo "  6) cell_nand2  (layout/cell/cell_nand2.mag)"
    echo "  7) cell_nor2   (layout/cell/cell_nor2.mag)"
    echo "  8) cell_inv    (layout/cell/cell_inv.mag)"
    echo "  0) Quay lai"
    read -rp "Chon khoi [0-8]: " c
    local mag=""
    case "$c" in
        1) mag="layout/top/top_alu4.mag" ;;
        2) mag="layout/slice/slice_alu1b.mag" ;;
        3) mag="layout/cell/cell_fa.mag" ;;
        4) mag="layout/cell/cell_mux2.mag" ;;
        5) mag="layout/cell/cell_xor2.mag" ;;
        6) mag="layout/cell/cell_nand2.mag" ;;
        7) mag="layout/cell/cell_nor2.mag" ;;
        8) mag="layout/cell/cell_inv.mag" ;;
        0|"") return ;;
        *) echo "Lua chon khong hop le."; pause_enter; return ;;
    esac
    echo ""
    echo "[HUONG DAN BUNG CELL TRONG TKCON SAU KHI CUA SO MO LEN]:"
    echo "  addpath layout/cell; addpath layout/slice; addpath layout/top; select area; expand; expand; expand; view"
    echo "(Nhan phim 'f' de zoom vua, '9' de hien tat ca lop, '0/!/\@/#/$' loc kim loai)"
    echo ""
    ./scripts/run_eda.sh --gui "magic -d X11 -rcfile \"\$PDKPATH/libs.tech/magic/sky130A.magicrc\" $mag"
    pause_enter
}

open_xschem_menu() {
    echo ""
    echo "--- MO XSCHEM GUI (Schematic) ---"
    echo "  1) top_alu4    (schematic/top/top_alu4.sch)"
    echo "  2) slice_alu1b (schematic/slice/slice_alu1b.sch)"
    echo "  3) cell_fa     (schematic/cell/cell_fa.sch)"
    echo "  4) cell_mux2   (schematic/cell/cell_mux2.sch)"
    echo "  5) cell_xor2   (schematic/cell/cell_xor2.sch)"
    echo "  6) cell_nand2  (schematic/cell/cell_nand2.sch)"
    echo "  7) cell_nor2   (schematic/cell/cell_nor2.sch)"
    echo "  8) cell_inv    (schematic/cell/cell_inv.sch)"
    echo "  0) Quay lai"
    read -rp "Chon khoi [0-8]: " c
    local sch=""
    case "$c" in
        1) sch="schematic/top/top_alu4.sch" ;;
        2) sch="schematic/slice/slice_alu1b.sch" ;;
        3) sch="schematic/cell/cell_fa.sch" ;;
        4) sch="schematic/cell/cell_mux2.sch" ;;
        5) sch="schematic/cell/cell_xor2.sch" ;;
        6) sch="schematic/cell/cell_nand2.sch" ;;
        7) sch="schematic/cell/cell_nor2.sch" ;;
        8) sch="schematic/cell/cell_inv.sch" ;;
        0|"") return ;;
        *) echo "Lua chon khong hop le."; pause_enter; return ;;
    esac
    ./scripts/run_eda.sh --gui "xschem --rcfile \"\$PDKPATH/libs.tech/xschem/xschemrc\" $sch"
    pause_enter
}

live_demo_menu() {
    echo ""
    echo "--- CHAY KIEM TRA SONG (LIVE DEMO, KHONG BAN GIT) ---"
    echo "  1) Dem MOSFET de quy schematic vs layout (488T = 244P + 244N)"
    echo "  2) Chay lai DRC + Netgen LVS top_alu4 (5 cap)"
    echo "  3) Chay lai Ngspice Pre-Layout 24 vector (T23 -> /tmp/)"
    echo "  4) Chay lai Ngspice Post-Layout PEX 24 vector (T51 -> /tmp/)"
    echo "  5) Chay lai RTL 2048 vector (iverilog + vvp -> /tmp/)"
    echo "  6) Kiem dinh bao cao cuoi ky (scripts/verify_t61_report.py)"
    echo "  7) Xem bang 6 goc Pre/Post x ff/tt/ss (t53_comparison_metrics.csv)"
    echo "  8) Xem DRC & LVS report top_alu4 da luu"
    echo "  0) Quay lai"
    read -rp "Chon muc [0-8]: " c
    echo ""
    case "$c" in
        1)
            python3 scripts/count_devices.py verification/lvs/top_alu4_sch.spice verification/lvs/top_alu4_lay.spice
            rm -rf scripts/__pycache__
            ;;
        2)
            ./scripts/run_drc_lvs.sh top_alu4
            ;;
        3)
            ./scripts/run_eda.sh ngspice -b -o /tmp/t23_demo.log sim/tb/tb_alu4_regression.spice
            python3 scripts/verify_t23_regression.py --log /tmp/t23_demo.log --out-table /tmp/t23_demo.md
            rm -rf scripts/__pycache__
            ;;
        4)
            ./scripts/run_eda.sh ngspice -b -o /tmp/t51_demo.log sim/post_layout/tb_alu4_pex_regression.spice
            python3 scripts/verify_t23_regression.py --log /tmp/t51_demo.log --out-table /tmp/t51_demo.md
            rm -rf scripts/__pycache__
            ;;
        5)
            ./scripts/run_eda.sh iverilog -Wall -o /tmp/tb_rtl_demo.vvp rtl/src/alu4_rtl.v rtl/tb/tb_alu4_exhaustive.v
            ./scripts/run_eda.sh vvp /tmp/tb_rtl_demo.vvp | tail -n 18
            python3 scripts/rtl_verify_exhaustive.py
            rm -rf scripts/__pycache__
            ;;
        6)
            python3 scripts/verify_t61_report.py
            rm -rf scripts/__pycache__
            ;;
        7)
            column -t -s, reports/t53_comparison_metrics.csv
            ;;
        8)
            cat verification/drc/top_alu4_drc.rpt
            echo "------------------------------------------------------------------"
            tail -n 30 verification/lvs/top_alu4_lvs.rpt
            ;;
        0|"") return ;;
        *) echo "Lua chon khong hop le." ;;
    esac
    pause_enter
}

list_defense_files() {
    echo ""
    echo "--- BO FILE TRINH CHIEU NHANH TRONG defense/ ---"
    ls -lh defense/
    echo ""
    echo "--- 13 ANH TRINH CHIEU TRONG defense/08_ANH_TRINH_CHIEU/ ---"
    ls -1 defense/08_ANH_TRINH_CHIEU/
    echo ""
    echo "--- TESTBENCH TRONG defense/09_TESTBENCHES/ ---"
    find defense/09_TESTBENCHES -maxdepth 2 -type f | sort
    echo ""
    echo "--- LOG & BAO CAO DRC/LVS TRONG defense/10_LOGS_DRC_LVS/ ---"
    find defense/10_LOGS_DRC_LVS -maxdepth 2 -type f | sort
    pause_enter
}

open_testbench_menu() {
    echo ""
    echo "--- MO / XEM NHANH TESTBENCH (CO SO DONG DE GIAI THICH CHO THAY) ---"
    echo "  [Nhom 1 - Pre-Layout Leaf & Slice]"
    echo "   1) tb_inv.spice            5) tb_mux2.spice"
    echo "   2) tb_nand2.spice          6) tb_fa.spice"
    echo "   3) tb_nor2.spice           7) tb_slice_alu1b.spice"
    echo "   4) tb_xor2.spice"
    echo "  [Nhom 2 - Pre-Layout Top ALU4]"
    echo "   8) tb_alu4_regression.spice (24 vector 8 phep, PWL)"
    echo "   9) tb_alu4_delay.spice      (duong gang B0->Result3, PULSE)"
    echo "  10) tb_alu4_power_crit.spice (cong suat duong gang Vvdd)"
    echo "  11) tb_alu4_power_reg.spice  (cong suat 8 phep toan)"
    echo "  12) tb_alu4_arith.spice / 13) logic / 14) shift"
    echo "  15) tb_alu4_pre_crit_ff.spice / 16) tb_alu4_pre_crit_ss.spice"
    echo "  [Nhom 3 - Post-Layout PEX & Corners]"
    echo "  17) tb_alu4_pex_op.spice     (sanity .op PEX)"
    echo "  18) tb_alu4_pex_regression.spice (24 vector PEX)"
    echo "  19) tb_alu4_pex_critical_path.spice (delay+power PEX tt)"
    echo "  20) tb_alu4_pex_crit_ff.spice / 21) tb_alu4_pex_crit_ss.spice"
    echo "  [Nhom 4 - RTL & Yosys GLS Verilog]"
    echo "  22) alu4_rtl.v               25) tb_alu4_t23_vectors.v"
    echo "  23) tb_alu4_exhaustive.v     26) alu4_synth_sky130.v"
    echo "  24) tb_alu4_gls_exhaustive.v"
    echo "   0) Quay lai"
    read -rp "Chon file [0-26]: " c
    local f=""
    case "$c" in
        1)  f="sim/tb/tb_inv.spice" ;;
        2)  f="sim/tb/tb_nand2.spice" ;;
        3)  f="sim/tb/tb_nor2.spice" ;;
        4)  f="sim/tb/tb_xor2.spice" ;;
        5)  f="sim/tb/tb_mux2.spice" ;;
        6)  f="sim/tb/tb_fa.spice" ;;
        7)  f="sim/tb/tb_slice_alu1b.spice" ;;
        8)  f="sim/tb/tb_alu4_regression.spice" ;;
        9)  f="sim/tb/tb_alu4_delay.spice" ;;
        10) f="sim/tb/tb_alu4_power_crit.spice" ;;
        11) f="sim/tb/tb_alu4_power_reg.spice" ;;
        12) f="sim/tb/tb_alu4_arith.spice" ;;
        13) f="sim/tb/tb_alu4_logic.spice" ;;
        14) f="sim/tb/tb_alu4_shift.spice" ;;
        15) f="sim/pre_layout/tb_alu4_pre_crit_ff.spice" ;;
        16) f="sim/pre_layout/tb_alu4_pre_crit_ss.spice" ;;
        17) f="sim/post_layout/tb_alu4_pex_op.spice" ;;
        18) f="sim/post_layout/tb_alu4_pex_regression.spice" ;;
        19) f="sim/post_layout/tb_alu4_pex_critical_path.spice" ;;
        20) f="sim/post_layout/tb_alu4_pex_crit_ff.spice" ;;
        21) f="sim/post_layout/tb_alu4_pex_crit_ss.spice" ;;
        22) f="rtl/src/alu4_rtl.v" ;;
        23) f="rtl/tb/tb_alu4_exhaustive.v" ;;
        24) f="rtl/tb/tb_alu4_gls_exhaustive.v" ;;
        25) f="rtl/tb/tb_alu4_t23_vectors.v" ;;
        26) f="rtl/synth/alu4_synth_sky130.v" ;;
        0|"") return ;;
        *) echo "Lua chon khong hop le."; pause_enter; return ;;
    esac
    echo ""
    echo "=== NOI DUNG $f ==="
    if command -v less >/dev/null 2>&1; then
        nl -ba "$f" | less
    else
        nl -ba "$f"
        pause_enter
    fi
}

while true; do
    clear 2>/dev/null || true
    cat << 'EOF'
================================================================================
   BO MO NHANH BAO VE DO AN: ALU 4-BIT FULL-CUSTOM (SKY130A)
================================================================================
  [1] In TOM TAT SO LIEU CHOT (1 man hinh)
  [2] Mo Magic GUI (Layout: top_alu4, slice_alu1b, cells...)
  [3] Mo Xschem GUI (Schematic: top_alu4, slice_alu1b, cells...)
  [4] Chay Live Demo kiem tra (MOSFET 488T, DRC/LVS, Ngspice, RTL, Report)
  [5] Liet ke thu muc trinh chieu nhanh defense/ (13 anh + 26 testbench)
  [6] Xem nhanh Cheatsheet Hoi-Dap (docs/defense_qa_cheatsheet.md)
  [7] Mo / In nhanh 26 file TESTBENCH & RTL (co so dong de giai thich)
  [0] Thoat
================================================================================
EOF
    read -rp "Chon chuc nang [0-7]: " choice
    case "$choice" in
        1) show_summary ;;
        2) open_magic_menu ;;
        3) open_xschem_menu ;;
        4) live_demo_menu ;;
        5) list_defense_files ;;
        6)
            if command -v less >/dev/null 2>&1; then
                less docs/defense_qa_cheatsheet.md
            else
                cat docs/defense_qa_cheatsheet.md
                pause_enter
            fi
            ;;
        7) open_testbench_menu ;;
        0) echo "Chuc ban bao ve thanh cong!"; exit 0 ;;
        *) echo "Lua chon khong hop le."; sleep 1 ;;
    esac
done
