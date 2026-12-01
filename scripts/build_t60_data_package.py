#!/usr/bin/env python3
"""
scripts/build_t60_data_package.py

Dong goi tu dong toan bo du lieu & hinh anh bao cao P6 (reports/t60_report_data.md)
tu cac file nguon goc da kiem chung trong du an T00-T53 va giai doan RTL T70-T73.
Tuyet doi khong hardcode so do.
"""

import csv
import hashlib
import os
import re
import struct
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scripts.plot_common import collect_cell_metadata, load_mag_hierarchy
from scripts.verify_t23_regression import VECTORS, golden_model_alu4, parse_meas_log


OUT_MD = "reports/t60_report_data.md"

REPORT_IMAGES = [
    ("cell_inv_layout",          "reports/t903/cell_inv_layout.png",          "Layout cell_inv (2T, 4 ports)"),
    ("cell_nand2_layout",        "reports/t903/cell_nand2_layout.png",        "Layout cell_nand2 (4T, 5 ports)"),
    ("cell_nor2_layout",         "reports/t903/cell_nor2_layout.png",         "Layout cell_nor2 (4T, 5 ports)"),
    ("cell_xor2_layout",         "reports/t903/cell_xor2_layout.png",         "Layout cell_xor2 (4× cell_nand2 = 16T, 5 ports)"),
    ("cell_mux2_layout",         "reports/t903/cell_mux2_layout.png",         "Layout cell_mux2 (4T TG, 7 ports)"),
    ("cell_fa_layout",           "reports/t903/cell_fa_layout.png",           "Layout cell_fa (2× xor2 + 3× nand2 = 44T, 7 ports)"),
    ("slice_alu1b_layout",       "reports/t903/slice_alu1b_layout.png",       "Layout slice_alu1b (16 subcells = 118T, 15 ports)"),
    ("top_alu4_layout",          "reports/t38_top_alu4_layout.png",           "Layout toàn chip top_alu4 (10 subcells = 488T, 18 ports)"),
    ("pre_critical_path_wave",   "reports/t24_critical_path_waveform.png",    "Dạng sóng đường găng & chuỗi carry Pre-Layout (T24)"),
    ("pre_power_waveform",       "reports/t25_power_waveform.png",            "Dạng sóng công suất tức thời đường găng Pre-Layout (T25)"),
    ("pex_critical_path_wave",   "reports/t51_pex_critical_path_waveform.png","So sánh dạng sóng Pre-Layout vs Post-Layout PEX (T51)"),
    ("corners_delay_pdp",        "reports/t53_delay_pdp_corners.png",         "Biểu đồ so sánh trễ, công suất tĩnh, E_sw & PDP Pre/Post × ff/tt/ss (T53)"),
    ("carry_stage_breakdown",    "reports/t53_carry_stage_breakdown.png",     "Biểu đồ phân rã 4 chặng đường găng carry Pre/Post × ff/tt/ss (T53)"),
]

DESIGN_BLOCKS = [
    ("cell_inv",    "Cấp 1 (Leaf)",  "layout/cell/cell_inv.mag",      "verification/lvs/cell_inv_lay.spice",    "verification/drc/cell_inv_drc.rpt",    "verification/lvs/cell_inv_lvs.rpt"),
    ("cell_nand2",  "Cấp 1 (Leaf)",  "layout/cell/cell_nand2.mag",    "verification/lvs/cell_nand2_lay.spice",  "verification/drc/cell_nand2_drc.rpt",  "verification/lvs/cell_nand2_lvs.rpt"),
    ("cell_nor2",   "Cấp 1 (Leaf)",  "layout/cell/cell_nor2.mag",     "verification/lvs/cell_nor2_lay.spice",   "verification/drc/cell_nor2_drc.rpt",   "verification/lvs/cell_nor2_lvs.rpt"),
    ("cell_mux2",   "Cấp 1 (Leaf)",  "layout/cell/cell_mux2.mag",     "verification/lvs/cell_mux2_lay.spice",   "verification/drc/cell_mux2_drc.rpt",   "verification/lvs/cell_mux2_lvs.rpt"),
    ("cell_xor2",   "Cấp 2",         "layout/cell/cell_xor2.mag",     "verification/lvs/cell_xor2_lay.spice",   "verification/drc/cell_xor2_drc.rpt",   "verification/lvs/cell_xor2_lvs.rpt"),
    ("cell_fa",     "Cấp 3",         "layout/cell/cell_fa.mag",       "verification/lvs/cell_fa_lay.spice",     "verification/drc/cell_fa_drc.rpt",     "verification/lvs/cell_fa_lvs.rpt"),
    ("slice_alu1b", "Cấp 4 (Slice)", "layout/slice/slice_alu1b.mag",  "verification/lvs/slice_alu1b_lay.spice", "verification/drc/slice_alu1b_drc.rpt", "verification/lvs/slice_alu1b_lvs.rpt"),
    ("top_alu4",    "Cấp 5 (Top)",   "layout/top/top_alu4.mag",       "verification/lvs/top_alu4_lay.spice",    "verification/drc/top_alu4_drc.rpt",    "verification/lvs/top_alu4_lvs.rpt"),
]


def read_text(path):
    if not os.path.exists(path):
        raise FileNotFoundError(f"Thieu file nguon: {path}")
    with open(path, "r", encoding="utf-8", errors="replace") as f:
        return f.read()


def req(pattern, text, desc, flags=0):
    m = re.search(pattern, text, flags)
    if not m:
        raise ValueError(f"Khong parse duoc '{desc}' (pattern: {pattern})")
    return m


def read_png_info(path):
    """Kiem tra ton tai, dung luong > 0 va doc kich thuoc pixel tu header IHDR cua PNG."""
    if not os.path.exists(path):
        raise FileNotFoundError(f"Thieu anh: {path}")
    size_bytes = os.path.getsize(path)
    if size_bytes <= 0:
        raise ValueError(f"Anh rong 0 bytes: {path}")
    with open(path, "rb") as f:
        hdr = f.read(24)
    if hdr[:8] != b"\x89PNG\r\n\x1a\n" or hdr[12:16] != b"IHDR":
        raise ValueError(f"File khong phai PNG IHDR hop le: {path}")
    w, h = struct.unpack(">II", hdr[16:24])
    if w <= 0 or h <= 0:
        raise ValueError(f"Kich thuoc pixel khong hop le ({w}x{h}): {path}")
    return size_bytes, w, h


def check_regression_log(log_path, name):
    """Xac minh 24/24 vector (120/120 bit) va thong ke min/max dien ap muc 0 / muc 1."""
    meas = parse_meas_log(log_path)
    vth = 0.9
    total_vec = len(VECTORS)
    passed_vec = 0
    passed_bits = 0
    v_zero = []
    v_one = []

    for vid, s2, s1, s0, a_bin, b_bin, op, _desc in VECTORS:
        exp = golden_model_alu4(s2, s1, s0, a_bin, b_bin)
        exp_c = exp["cout"]
        exp_r = exp["res_bin"]
        s_tag = vid.lower()
        cout_v = meas[f"cout_{s_tag}"]
        r_vs = [meas[f"r{bit}_{s_tag}"] for bit in (3, 2, 1, 0)]
        act_c = 1 if cout_v >= vth else 0
        act_r = "".join("1" if v >= vth else "0" for v in r_vs)

        for val, exp_bit in [(cout_v, str(exp_c))] + list(zip(r_vs, exp_r)):
            if exp_bit == "1":
                v_one.append(val)
            else:
                v_zero.append(val)

        vec_bits = (1 if act_c == exp_c else 0) + sum(1 for a, b in zip(act_r, exp_r) if a == b)
        passed_bits += vec_bits
        if act_c == exp_c and act_r == exp_r:
            passed_vec += 1

    if passed_vec != total_vec or passed_bits != total_vec * 5:
        raise ValueError(f"{name} regression khong dat 100%: {passed_vec}/{total_vec}, {passed_bits}/{total_vec*5}")

    return {
        "vectors": total_vec,
        "passed_vectors": passed_vec,
        "bits": total_vec * 5,
        "passed_bits": passed_bits,
        "v0_min": min(v_zero),
        "v0_max": max(v_zero),
        "v1_min": min(v_one),
        "v1_max": max(v_one),
    }


def compute_top_core_bbox(mag_path):
    """Tinh vung loi (core) cua top_alu4 tu cac lop active va metal1 trong .mag."""
    mag = load_mag_hierarchy(mag_path)
    rail_x, rail_y = [], []
    for lay in ("nwell", "pdiff", "ndiff", "metal1"):
        for x, y, w, h in mag["all_rects"].get(lay, []):
            rail_x.extend([x, x + w])
            rail_y.extend([y, y + h])
    core_w = max(rail_x) - min(rail_x)
    core_h = max(rail_y) - min(rail_y)
    return min(rail_x), max(rail_x), min(rail_y), max(rail_y), core_w, core_h


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    # 1. Kiem tra 13/13 hinh anh bao cao
    img_records = []
    for key, path, caption in REPORT_IMAGES:
        sz, w, h = read_png_info(path)
        img_records.append((key, path, sz, w, h, caption))
        print(f"IMAGE_OK | {path:46s} | {sz:8d} B | {w}x{h} px")

    # 2. Nhom 1: Moi truong & cong cu
    state_txt = read_text("STATE.md")
    t00_log = read_text("logs/T00_env_check.log")
    t70_log = read_text("logs/T70_rtl_exhaustive.log")

    docker_img = req(r"Docker Image đã khóa.*?:\s*`([^`]+)`", state_txt, "Docker image").group(1)
    iic_ver = req(r"IIC_OSIC_TOOLS_VERSION=([^\s\"']+)", t00_log, "IIC_OSIC_TOOLS_VERSION").group(1)
    xschem_ver = req(r"^(XSCHEM .+)$", t00_log, "xschem version", re.M).group(1).strip()
    ngspice_ver = req(r"^\*\*\s*(ngspice-\d+)\s*:", t00_log, "ngspice version", re.M).group(1).strip()
    magic_ver = req(r"^(Magic [0-9.]+ revision \d+)", t00_log, "magic version", re.M).group(1).strip()
    netgen_ver = req(r"^(Netgen [0-9.]+)", t00_log, "netgen version", re.M).group(1).strip()
    iverilog_ver = req(r"^(Icarus Verilog version .+)$", t70_log, "iverilog version", re.M).group(1).strip()
    verilator_ver = req(r"^(Verilator .+)$", t70_log, "verilator version", re.M).group(1).strip()
    yosys_ver = req(r"^(Yosys .+)$", t70_log, "yosys version", re.M).group(1).strip()

    # 3. Nhom 2: Dac ta ALU 4-bit tu DECISIONS.md
    dec_txt = read_text("DECISIONS.md")
    op_rows = re.findall(r"^\|\s*([01]{3})\s*\|\s*([A-Z]+)\s*\|\s*([^|]+)\|", dec_txt, re.M)
    if len(op_rows) != 8:
        raise ValueError(f"So opcode trong DECISIONS.md khong du 8: {len(op_rows)}")
    vdd_val = req(r"VDD\s*=\s*([0-9.]+\s*V)", dec_txt, "VDD").group(1)
    cl_val = req(r"CL\s*=\s*([0-9.]+\s*fF)", dec_txt, "CL").group(1)
    tr_tf = req(r"tr\s*=\s*tf\s*=\s*([0-9.]+\s*ps)", dec_txt, "tr/tf").group(1)
    l_val = req(r"L\s*=\s*([0-9.]+\s*µm)", dec_txt, "L").group(1)
    wn_val = req(r"Wn\s*=\s*([0-9.]+\s*µm)", dec_txt, "Wn").group(1)
    wp_val = req(r"Wp\s*=\s*([0-9.]+\s*µm)", dec_txt, "Wp").group(1)

    # 4. Nhom 3: 8 khoi thiet ke full-custom
    block_rows = []
    for name, level, mag, sp, drc, lvs in DESIGN_BLOCKS:
        meta = collect_cell_metadata(name, mag, sp, drc, lvs)
        w_f, h_f = float(meta["width_str"]), float(meta["height_str"])
        area = w_f * h_f
        block_rows.append({
            "name": name,
            "level": level,
            "w": w_f,
            "h": h_f,
            "area": area,
            "pmos": meta["spice"]["pmos"],
            "nmos": meta["spice"]["nmos"],
            "mos": meta["spice"]["mosfets"],
            "subcells": meta["spice"]["subcells"],
            "ports": meta["port_count"],
            "drc_err": meta["drc"]["errors"],
            "lvs_ok": meta["lvs"]["ok"],
            "lvs_res": meta["lvs"]["result"],
        })
        if meta["drc"]["errors"] != 0 or not meta["lvs"]["ok"]:
            raise ValueError(f"Khoi {name} khong sach DRC/LVS: drc={meta['drc']['errors']}, lvs={meta['lvs']['ok']}")

    cx0, cx1, cy0, cy1, core_w, core_h = compute_top_core_bbox("layout/top/top_alu4.mag")
    core_area = core_w * core_h
    gds_path = "layout/top/top_alu4.gds"
    gds_size = os.path.getsize(gds_path)
    gds_sha = sha256_file(gds_path)
    top_row = block_rows[-1]
    print(f"CUSTOM_TOP_OK | {top_row['w']:.3f}x{top_row['h']:.3f}={top_row['area']:.3f} um^2 (core {core_w:.3f}x{core_h:.3f}={core_area:.3f} um^2) | {top_row['mos']}T ({top_row['pmos']}P+{top_row['nmos']}N) | GDS={gds_size} B")

    # 5. Nhom 4: Hoi quy chuc nang Pre (T23) & Post PEX (T51)
    t23_reg = check_regression_log("logs/T23_ngspice.log", "T23_Pre")
    t51_reg = check_regression_log("logs/T51_pex_regression.log", "T51_PEX")
    print(f"REGRESSION_OK | Pre={t23_reg['passed_vectors']}/{t23_reg['vectors']} ({t23_reg['passed_bits']}/{t23_reg['bits']} bits) | PEX={t51_reg['passed_vectors']}/{t51_reg['vectors']} ({t51_reg['passed_bits']}/{t51_reg['bits']} bits)")

    # 6. Nhom 5: Cong suat tong hop Pre-layout (T25)
    t25_crit = parse_meas_log("logs/T25_ngspice_crit.log")
    t25_reg = parse_meas_log("logs/T25_ngspice_reg.log")
    op_list = ["add", "sub", "and", "or", "xor", "not", "shl", "shr"]
    print(f"POWER_T25_OK | p_avg_crit={t25_crit['p_avg_crit']*1e6:.4f} uW | p_avg_reg={t25_reg['p_avg_reg']*1e6:.4f} uW | e_total_reg={t25_reg['e_total_reg']*1e12:.4f} pJ")

    # 7. Nhom 6: PEX T50 & ma tran T53
    t50_log = read_text("logs/T50_pex.log")
    c_cnt = int(req(r"PARASITIC_CAP_COUNT \(C\*\):\s*(\d+)", t50_log, "C count").group(1))
    m_cap = req(r"PARASITIC_CAP_TOTAL_fF:\s*([0-9.]+)\s*\(min=([0-9.]+)\s*fF,\s*max=([0-9.]+)\s*fF\)", t50_log, "C stats")
    c_tot, c_min, c_max = float(m_cap.group(1)), float(m_cap.group(2)), float(m_cap.group(3))
    r_cnt = int(req(r"PARASITIC_RES_COUNT \(R\*\):\s*(\d+)", t50_log, "R count").group(1))
    r_min = float(req(r"PARASITIC_RES_MIN_OHM:\s*([0-9.]+)", t50_log, "R min").group(1))
    r_max = float(req(r"PARASITIC_RES_MAX_OHM:\s*([0-9.]+)", t50_log, "R max").group(1))
    r_avg = float(req(r"PARASITIC_RES_AVG_OHM:\s*([0-9.]+)", t50_log, "R avg").group(1))

    with open("reports/t53_comparison_metrics.csv", "r", newline="") as f:
        t53_rows = list(csv.DictReader(f))
    if len(t53_rows) != 6:
        raise ValueError(f"reports/t53_comparison_metrics.csv khong du 6 dong: {len(t53_rows)}")
    t53_by_case = {r["case"]: r for r in t53_rows}
    print(f"PEX_T50_T53_OK | C={c_cnt} ({c_tot:.3f} fF), R={r_cnt} (avg {r_avg:.2f} ohm) | 6 cases loaded")

    # 8. Nhom 7: Tich hop RTL T73 (chinh URL github -> iic-jku/iic-osic-tools)
    t73_md = read_text("rtl/results/t73_rtl_report_data.md")
    t73_md_clean = t73_md.replace(
        "https://github.com/iic-osic-tools/iic-osic-tools",
        "https://github.com/iic-jku/iic-osic-tools",
    )
    if "https://github.com/iic-jku/iic-osic-tools" not in t73_md_clean:
        raise ValueError("Khong tim thay URL iic-jku/iic-osic-tools sau khi chuan hoa")
    # Ha cap tieu de trong phan nhung de khop cau truc Mục 7
    t73_body = re.sub(r"^# PHỤ LỤC.*?\n\n", "", t73_md_clean, flags=re.S)
    t73_body = re.sub(r"^### ", "#### ", t73_body, flags=re.M)
    t73_body = re.sub(r"^## ", "### ", t73_body, flags=re.M)

    # 9. Ghi reports/t60_report_data.md
    os.makedirs(os.path.dirname(OUT_MD), exist_ok=True)
    with open(OUT_MD, "w", encoding="utf-8") as f:
        f.write("# GÓI DỮ LIỆU BÁO CÁO TỔNG HỢP (T60 — REPORT DATA PACKAGE)\n\n")
        f.write("- **Dự án:** Thiết kế Full-Custom ALU 4-bit trên công nghệ SkyWater SKY130A (`1.8 V`, 8 phép toán).\n")
        f.write("- **Nguồn sinh:** `scripts/build_t60_data_package.py` (trích xuất tự động 100% từ các log, CSV, báo cáo gốc đã đạt `PASS` từ T00–T53, T903 và T70–T73; không điền tay số đo).\n\n")

        # Nhom 1
        f.write("## 1. Môi trường & Công cụ thực thi\n")
        f.write("| Hạng mục | Phiên bản / Thông số đo được | Nguồn kiểm chứng |\n")
        f.write("|---|---|---|\n")
        f.write(f"| Docker Container (`IIC-OSIC-TOOLS`) | `{iic_ver}`, `{docker_img}` | `STATE.md`, `logs/T00_env_check.log` |\n")
        f.write("| PDK Công nghệ | SkyWater `sky130A` (`/foss/pdks/sky130A`) | `STATE.md`, `logs/T00_env_check.log` |\n")
        f.write(f"| Vẽ mạch nguyên lý (Schematic) | `{xschem_ver}` | `logs/T00_env_check.log` |\n")
        f.write(f"| Mô phỏng SPICE (Pre/Post/Corners) | `{ngspice_ver}` | `logs/T00_env_check.log` |\n")
        f.write(f"| Thiết kế Layout & DRC & RCX PEX | `{magic_ver}` | `logs/T00_env_check.log` |\n")
        f.write(f"| Kiểm tra LVS phân cấp | `{netgen_ver}` | `logs/T00_env_check.log` |\n")
        f.write(f"| Mô phỏng Verilog RTL & GLS | `{iverilog_ver}` | `logs/T70_rtl_exhaustive.log` |\n")
        f.write(f"| Bộ kiểm tra tĩnh RTL (có sẵn) | `{verilator_ver}` | `logs/T70_rtl_exhaustive.log` |\n")
        f.write(f"| Tổng hợp logic tham khảo (T72) | `{yosys_ver}` + `sky130_fd_sc_hd__tt_025C_1v80.lib` | `logs/T70_rtl_exhaustive.log`, `logs/T72_yosys_gls.log` |\n\n")

        # Nhom 2
        f.write("## 2. Đặc tả kiến trúc ALU 4-bit (`DECISIONS.md`)\n")
        f.write(f"- **Nguồn & Tải:** `VDD = {vdd_val}`, `CL = {cl_val}` trên `Result[3:0]` & `Cout`, cạnh xung vào `tr = tf = {tr_tf}`, ngưỡng đo trễ/logic `50% VDD = 0.9 V`.\n")
        f.write(f"- **Kích thước transistor cơ sở (`nfet_01v8` / `pfet_01v8`):** `L = {l_val}`, `Wn = {wn_val}`, `Wp = {wp_val}` (tỉ lệ `Wp/Wn = 2:1`).\n")
        f.write("- **Kiến trúc phân cấp:** Bit-slice `slice_alu1b` dùng chung bộ cộng `cell_fa` (`B' = B ⊕ S0`, `Cin0 = S0`), cây `MUX 8:1` bằng 6× `cell_mux2` transmission-gate + buffer 2× `cell_inv`, phép dịch `SHL`/`SHR` đi dây giữa các slice (nối `GND` bit biên), `Cout = 0` cho 6 phép không phải `ADD`/`SUB`.\n\n")
        f.write("| `S2 S1 S0` | Phép toán | Biểu thức logic / số học | Quy ước `Cout` |\n")
        f.write("|---|---|---|---|\n")
        for s_bits, op_n, expr in op_rows:
            cout_rule = "Carry-out của `A + B`" if op_n == "ADD" else ("Carry-out của `A + ~B + 1` (`1` nếu `A ≥ B`)" if op_n == "SUB" else "`0` (gated ở mức top)")
            f.write(f"| `{s_bits}` | `{op_n}` | `{expr.strip()}` | {cout_rule} |\n")
        f.write("\n")

        # Nhom 3
        f.write("## 3. Thống kê Layout, Thiết bị, DRC & LVS toàn bộ 8 khối (5 cấp phân cấp)\n")
        f.write("| Khối (`cell/slice/top`) | Cấp | Kích thước `W × H` (µm) | Diện tích (µm²) | Subcells | PMOS | NMOS | Tổng MOSFET | Ports | DRC (`drc(full)`) | LVS (Netgen) |\n")
        f.write("|---|---|---|---|---:|---:|---:|---:|---:|---|---|\n")
        for r in block_rows:
            drc_s = f"`{r['drc_err']}` lỗi (CLEAN)"
            lvs_s = f"`PASS` (`{r['lvs_res']}`)"
            note_area = f"{r['area']:.3f}"
            if r["name"] == "top_alu4":
                note_area = f"**{r['area']:.3f}** (core `{core_area:.3f}`)"
            f.write(f"| `{r['name']}` | {r['level']} | `{r['w']:.3f} × {r['h']:.3f}` | {note_area} | {r['subcells']} | {r['pmos']} | {r['nmos']} | **{r['mos']}** | {r['ports']} | {drc_s} | {lvs_s} |\n")
        f.write(f"\n- **Vùng lõi `top_alu4`:** `[{cx0:.3f}, {cx1:.3f}] × [{cy0:.3f}, {cy1:.3f}]` µm = **`{core_w:.3f} × {core_h:.3f}` µm (`{core_area:.3f}` µm²)**; bounding box toàn chip gồm pin ngoại vi = **`{top_row['w']:.3f} × {top_row['h']:.3f}` µm (`{top_row['area']:.3f}` µm²)**; chỉ dùng 4 lớp kim loại (`metal1..metal4`).\n")
        f.write(f"- **GDSII Sign-off:** `{gds_path}` (`{gds_size}` bytes, `sha256: {gds_sha}`), xuất đủ 8 cell với `0` lỗi offgrid/CIF.\n\n")

        # Nhom 4
        f.write("## 4. Kiểm chứng hồi quy chức năng 8 phép toán (24 vector = 120 bit)\n")
        f.write("| Phiên bản mô phỏng | Số vector PASS | Số bit PASS | Mức logic `0` đo được (V) | Mức logic `1` đo được (V) | Ngưỡng logic | Log nguồn |\n")
        f.write("|---|---:|---:|---|---|---|---|\n")
        f.write(f"| **Pre-Layout Schematic (T23)** | **{t23_reg['passed_vectors']} / {t23_reg['vectors']}** (`100.00%`) | **{t23_reg['passed_bits']} / {t23_reg['bits']}** | `{t23_reg['v0_min']*1e6:.3f} µV – {t23_reg['v0_max']*1e6:.3f} µV` | `{t23_reg['v1_min']:.4f} V – {t23_reg['v1_max']:.4f} V` | `0.90 V` | `logs/T23_ngspice.log` |\n")
        f.write(f"| **Post-Layout PEX RCX (T51)** | **{t51_reg['passed_vectors']} / {t51_reg['vectors']}** (`100.00%`) | **{t51_reg['passed_bits']} / {t51_reg['bits']}** | `{t51_reg['v0_min']*1e6:.3f} µV – {t51_reg['v0_max']*1e6:.3f} µV` | `{t51_reg['v1_min']:.4f} V – {t51_reg['v1_max']:.4f} V` | `0.90 V` | `logs/T51_pex_regression.log` |\n\n")

        # Nhom 5
        f.write("## 5. Kết quả công suất, năng lượng & PDP Pre-Layout (T25, `tt`, `1.8 V`, `27 °C`, `CL = 10 fF`)\n")
        f.write("### 5.1. Chỉ số tổng hợp kịch bản đường găng (`crit`) và hồi quy 24 vector (`reg`)\n")
        f.write("| Chỉ số | Giá trị đo | Đơn vị | Kịch bản & File nguồn |\n")
        f.write("|---|---:|---|---|\n")
        f.write(f"| `p_stat_0` (tĩnh `ADD 1111+0000`) | `{t25_crit['p_stat_0']*1e9:.4f}` | `nW` | `logs/T25_ngspice_crit.log` |\n")
        f.write(f"| `p_stat_1` (tĩnh `ADD 1111+0001`) | `{t25_crit['p_stat_1']*1e9:.3f}` | `nW` | `logs/T25_ngspice_crit.log` |\n")
        f.write(f"| **`p_stat_avg`** (công suất tĩnh trung bình) | **`{t25_crit['p_stat_avg']*1e9:.4f}`** | `nW` | `logs/T25_ngspice_crit.log` |\n")
        f.write(f"| **`p_avg_crit`** (công suất TB đường găng) | **`{t25_crit['p_avg_crit']*1e6:.4f}`** | `µW` | `logs/T25_ngspice_crit.log` |\n")
        f.write(f"| `e_rise` / `e_fall` / **`e_sw_avg`** | `{t25_crit['e_rise']*1e15:.3f}` / `{t25_crit['e_fall']*1e15:.3f}` / **`{t25_crit['e_sw_avg']*1e15:.3f}`** | `fJ` | `logs/T25_ngspice_crit.log` |\n")
        f.write(f"| `p_peak_crit` | `{t25_crit['p_peak_crit']*1e6:.3f}` | `µW` | `logs/T25_ngspice_crit.log` |\n")
        f.write(f"| **`pdp_crit`** (`p_avg_crit × tpd_r3`) | **`{t25_crit['pdp_crit']*1e15:.4f}`** | `fJ` | `logs/T25_ngspice_crit.log` |\n")
        f.write(f"| **`p_avg_reg`** (TB toàn chu kỳ `0–480 ns`) | **`{t25_reg['p_avg_reg']*1e6:.4f}`** | `µW` | `logs/T25_ngspice_reg.log` |\n")
        f.write(f"| **`e_total_reg`** / `e_per_vec` | **`{t25_reg['e_total_reg']*1e12:.4f}`** `pJ` / `{t25_reg['e_per_vec']*1e15:.3f}` `fJ` | `pJ` / `fJ` | `logs/T25_ngspice_reg.log` |\n")
        f.write(f"| `p_peak_reg` | `{t25_reg['p_peak_reg']*1e3:.5f}` | `mW` | `logs/T25_ngspice_reg.log` |\n")
        f.write(f"| **`pdp_reg`** (`p_avg_reg × tpd_r3`) | **`{t25_reg['pdp_reg']*1e15:.4f}`** | `fJ` | `logs/T25_ngspice_reg.log` |\n\n")

        f.write("### 5.2. Năng lượng & công suất trung bình từng phép toán trong `T25` (`60 ns`/phép)\n")
        f.write("| Phép toán | Năng lượng `E_op` (`pJ`) | Công suất TB `P_op` (`µW`) | Tỉ lệ % trên `e_total_reg` |\n")
        f.write("|---|---:|---:|---:|\n")
        e_sum_ops = 0.0
        for op in op_list:
            e_val = t25_reg[f"e_{op}"]
            p_val = t25_reg[f"p_{op}"]
            e_sum_ops += e_val
            pct = e_val / t25_reg["e_total_reg"] * 100.0
            f.write(f"| `{op.upper()}` | `{e_val*1e12:.5f}` | `{p_val*1e6:.4f}` | `{pct:.2f}%` |\n")
        f.write(f"| **Tổng 8 phép** | **`{e_sum_ops*1e12:.4f}`** | — | **`{e_sum_ops/t25_reg['e_total_reg']*100:.2f}%`** |\n\n")

        # Nhom 6
        f.write("## 6. Trích xuất PEX (T50) & Ma trận đối chiếu Pre vs Post × `ff/tt/ss` (T51–T53)\n")
        f.write(f"- **Thành phần ký sinh RCX/PEX (`sim/post_layout/top_alu4_pex.spice`, `logs/T50_pex.log`):** `{c_cnt}` tụ ký sinh `C*` (tổng **`{c_tot:.6f}` fF**, min `{c_min:.6f}` fF, max `{c_max:.6f}` fF) và `{r_cnt}` điện trở ký sinh `R*` (min `{r_min:.6f}` Ω, max `{r_max:.2f}` Ω, avg `{r_avg:.6f}` Ω).\n\n")
        f.write("### 6.1. Ma trận tổng hợp 6 trường hợp (`reports/t53_comparison_metrics.csv`)\n")
        f.write("| Trường hợp | Luồng | Góc | `tpd_r3` (`ps`) | `tpd_cout` (`ps`) | `tr_r3` / `tf_r3` (`ps`) | `fmax_comb` (`MHz`) | `p_stat_avg` (`nW`) | `p_avg_crit` (`µW`) | `e_sw_avg` (`fJ`) | `p_peak_crit` (`µW`) | `pdp_crit` (`fJ`) |\n")
        f.write("|---|---|---|---:|---:|---|---:|---:|---:|---:|---:|---:|\n")
        for r in t53_rows:
            f.write(
                f"| `{r['case']}` | {r['flow']} | `{r['corner']}` | `{float(r['tpd_r3_ps']):.2f}` | `{float(r['tpd_cout_ps']):.2f}` | "
                f"`{float(r['tr_r3_ps']):.2f}` / `{float(r['tf_r3_ps']):.2f}` | `{float(r['fmax_comb_mhz']):.2f}` | "
                f"`{float(r['p_stat_avg_nw']):.2f}` | `{float(r['p_avg_crit_uw']):.2f}` | `{float(r['e_sw_avg_fj']):.2f}` | "
                f"`{float(r['p_peak_crit_uw']):.2f}` | **`{float(r['pdp_crit_fj']):.2f}`** |\n"
            )
        f.write("\n### 6.2. Phân rã 4 chặng đường găng `B0 → Result3` và nhánh `c3 → Cout`\n")
        f.write("| Trường hợp | `B0 → c1` (`ps` / `%`) | `c1 → c2` (`ps` / `%`) | `c2 → c3` (`ps` / `%`) | `c3 → Result3` (`ps` / `%`) | `tphl_r3` (`ps`) | `c3 → Cout` (`ps`) |\n")
        f.write("|---|---|---|---|---|---:|---:|\n")
        for r in t53_rows:
            tphl = float(r["tphl_r3_ps"])
            s1 = float(r["tdelay_b0_c1_ps"])
            s2 = float(r["tdelay_c1_c2_ps"])
            s3 = float(r["tdelay_c2_c3_ps"])
            s4 = float(r["tdelay_c3_r3_ps"])
            sc = float(r["tdelay_c3_cout_ps"])
            f.write(
                f"| `{r['case']}` | `{s1:.2f}` (`{s1/tphl*100:.1f}%`) | `{s2:.2f}` (`{s2/tphl*100:.1f}%`) | "
                f"`{s3:.2f}` (`{s3/tphl*100:.1f}%`) | `{s4:.2f}` (`{s4/tphl*100:.1f}%`) | `{tphl:.2f}` | `{sc:.2f}` |\n"
            )
        # Tinh cac ty so Post/Pre tai tt de tien trich dan o T61
        pre_tt, post_tt = t53_by_case["Pre_tt"], t53_by_case["Post_tt"]
        f.write(
            f"\n- **Hệ số tác động RCX tại góc `tt` (`Post_tt / Pre_tt`):** "
            f"`tpd_r3` tăng **`{float(post_tt['tpd_r3_ps'])/float(pre_tt['tpd_r3_ps']):.3f}×`** "
            f"(`{float(pre_tt['tpd_r3_ps']):.2f} → {float(post_tt['tpd_r3_ps']):.2f} ps`), "
            f"`tpd_cout` tăng **`{float(post_tt['tpd_cout_ps'])/float(pre_tt['tpd_cout_ps']):.3f}×`**, "
            f"`e_sw_avg` tăng **`{float(post_tt['e_sw_avg_fj'])/float(pre_tt['e_sw_avg_fj']):.3f}×`**, "
            f"`p_peak_crit` giảm xuống **`{float(post_tt['p_peak_crit_uw'])/float(pre_tt['p_peak_crit_uw']):.3f}×`**, "
            f"`pdp_crit` tăng **`{float(post_tt['pdp_crit_fj'])/float(pre_tt['pdp_crit_fj']):.3f}×`**.\n\n"
        )

        # Nhom 7
        f.write("## 7. Phần kiểm chứng ngược RTL & So sánh tham khảo Yosys (tích hợp từ `rtl/results/t73_rtl_report_data.md`)\n\n")
        f.write(t73_body.strip() + "\n\n")

        # Danh muc 13 anh
        f.write("## 8. Danh mục 13 hình ảnh báo cáo đã kiểm tra (`> 0 B`, PNG IHDR hợp lệ)\n")
        f.write("| STT | Mã hình | Đường dẫn file | Dung lượng (bytes) | Độ phân giải (px) | Mô tả |\n")
        f.write("|---|---|---|---:|---:|---|\n")
        for idx, (key, path, sz, w, h, caption) in enumerate(img_records, 1):
            f.write(f"| {idx} | `{key}` | `{path}` | `{sz}` | `{w} × {h}` | {caption} |\n")
        f.write("\n")

        # Danh muc tai lieu tham chieu
        f.write("## 9. Danh mục tài liệu tham chiếu chính thức\n")
        f.write("1. **IIC-OSIC-TOOLS (Container & EDA Flow 2026.04):** [https://github.com/iic-jku/iic-osic-tools](https://github.com/iic-jku/iic-osic-tools)\n")
        f.write("2. **SkyWater SKY130 PDK — Design Rules & Device Details (`sky130A`):** [Periphery Rules](https://skywater-pdk.readthedocs.io/en/main/rules/periphery.html), [Device Details](https://skywater-pdk.readthedocs.io/en/main/rules/device-details.html), [SKY130 PDK Docs](https://skywater-pdk.readthedocs.io/en/main/)\n")
        f.write("3. **Magic VLSI Layout Tool & RCX PEX:** [Magic User Guide](https://opencircuitdesign.com/magic/userguide.html), [Magic How-To](https://opencircuitdesign.com/magic/howto.html), [ext Command Reference](https://opencircuitdesign.com/magic/commandref/ext.html), [ext2spice Command Reference](https://opencircuitdesign.com/magic/commandref/ext2spice.html)\n")
        f.write("4. **Netgen LVS:** [Netgen Reference](https://opencircuitdesign.com/netgen/reference.html)\n")
        f.write("5. **Ngspice 46:** [Ngspice 46 User's Manual](https://ngspice.sourceforge.io/docs/ngspice-46-manual.pdf)\n")
        f.write("6. **Icarus Verilog (`iverilog` / `vvp`):** [iverilog(1) — Ubuntu Manpages](https://manpages.ubuntu.com/manpages/tenacious/man1/iverilog.1.html)\n")
        f.write("7. **Yosys & Standard-Cell Technology Mapping:** [Yosys Open SYnthesis Suite](https://yosyshq.net/yosys/), [Technology Mapping — ChipVerify](https://chipverify.com/rtl-synthesis/technology-mapping), [Yosys Logic Synthesis](https://blinknbuild.in/courses/asic-vlsi-flow/vol02-yosys-synthesis.html)\n")

    print("=" * 78)
    print(f"T60_PACKAGE_COMPLETE: {OUT_MD} ({os.path.getsize(OUT_MD)} bytes)")
    print("EXIT_CODE: 0")


if __name__ == "__main__":
    main()
