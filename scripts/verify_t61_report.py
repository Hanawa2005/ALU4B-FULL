#!/usr/bin/env python3
"""
scripts/verify_t61_report.py

Kiem dinh tu dong bao cao cuoi ky reports/FINAL_REPORT_ALU4.md doi chieu voi
goi du lieu reports/t60_report_data.md:
  1. Kiem tra du 7 chuong theo Task Card T61.
  2. Kiem tra toan bo 13/13 anh minh hoa su dung duong dan tuong doi hop le tinh tu
     reports/ va ton tai file that (> 0 B, PNG IHDR hop le).
  3. Kiem tra cac so lieu chot chinh (488, 5350.350, 822.590, 1755.04, 2663.67,
     24/24, 2048/2048, 460, 401.635, v.v.) va tuyen bo trung thuc ve RTL/Yosys.
"""

import os
import re
import struct
import sys


REPORT_PATH = "reports/FINAL_REPORT_ALU4.md"
DATA_PKG_PATH = "reports/t60_report_data.md"

EXPECTED_IMAGES = {
    "t903/cell_inv_layout.png",
    "t903/cell_nand2_layout.png",
    "t903/cell_nor2_layout.png",
    "t903/cell_xor2_layout.png",
    "t903/cell_mux2_layout.png",
    "t903/cell_fa_layout.png",
    "t903/slice_alu1b_layout.png",
    "t38_top_alu4_layout.png",
    "t24_critical_path_waveform.png",
    "t25_power_waveform.png",
    "t51_pex_critical_path_waveform.png",
    "t53_delay_pdp_corners.png",
    "t53_carry_stage_breakdown.png",
}

REQUIRED_CHAPTERS = [
    "## Chương 1",
    "## Chương 2",
    "## Chương 3",
    "## Chương 4",
    "## Chương 5",
    "## Chương 6",
    "## Chương 7",
]

REQUIRED_METRICS = [
    ("488", ("488",), "Tong MOSFET top_alu4"),
    ("244P + 244N", ("244N + 244P", "| 244 | 244 |"), "Can bang 244P + 244N"),
    ("5350.350", ("5350.350",), "Dien tich tong top_alu4 (um^2)"),
    ("4684.400", ("4684.400",), "Dien tich vung loi core (um^2)"),
    ("822.590", ("822.59",), "Pre-layout tpd_r3 (ps)"),
    ("668.053", ("668.05",), "Pre-layout tpd_cout (ps)"),
    ("19.3451", ("19.3451",), "Pre-layout p_avg_crit (uW)"),
    ("26.1112", ("26.1112",), "Pre-layout p_avg_reg (uW)"),
    ("1174", ("1174",), "So tu ky sinh PEX C*"),
    ("879.633410", ("879.633410",), "Tong tu ky sinh PEX (fF)"),
    ("2594", ("2594",), "So dien tro ky sinh PEX R*"),
    ("1755.04", ("1755.04",), "Post-layout PEX tt tpd_r3 (ps)"),
    ("2663.67", ("2663.67",), "Post-layout PEX ss tpd_r3 (ps)"),
    ("24/24", ("24/24", "24 / 24"), "Hoi quy 24/24 vector"),
    ("2048/2048", ("2048/2048", "2048 / 2048"), "Vet can 2048/2048 vector"),
    ("460", ("460",), "Tong MOSFET Yosys tham khao"),
    ("401.635", ("401.635",), "Dien tich cell pre-P&R Yosys (um^2)"),
    ("https://github.com/iic-jku/iic-osic-tools", ("https://github.com/iic-jku/iic-osic-tools",), "URL chuan IIC-OSIC-TOOLS"),
]


def check_png(full_path):
    if not os.path.exists(full_path):
        raise FileNotFoundError(f"Anh khong ton tai: {full_path}")
    sz = os.path.getsize(full_path)
    if sz <= 0:
        raise ValueError(f"Anh rong 0 B: {full_path}")
    with open(full_path, "rb") as f:
        hdr = f.read(24)
    if hdr[:8] != b"\x89PNG\r\n\x1a\n" or hdr[12:16] != b"IHDR":
        raise ValueError(f"Khong phai PNG IHDR hop le: {full_path}")
    w, h = struct.unpack(">II", hdr[16:24])
    return sz, w, h


def main():
    if not os.path.exists(REPORT_PATH) or not os.path.exists(DATA_PKG_PATH):
        print("ERROR: Thieu FINAL_REPORT_ALU4.md hoac t60_report_data.md", file=sys.stderr)
        sys.exit(1)

    with open(REPORT_PATH, "r", encoding="utf-8") as f:
        rep = f.read()
    with open(DATA_PKG_PATH, "r", encoding="utf-8") as f:
        pkg = f.read()

    print("=" * 78)
    print("T61 FINAL REPORT VERIFICATION: reports/FINAL_REPORT_ALU4.md")
    print(f"File size: {os.path.getsize(REPORT_PATH)} bytes | Lines: {len(rep.splitlines())}")
    print("=" * 78)

    # 1. Kiem tra 7 chuong
    missing_ch = [ch for ch in REQUIRED_CHAPTERS if ch not in rep]
    if missing_ch:
        print(f"ERROR: Thieu chuong: {missing_ch}", file=sys.stderr)
        sys.exit(1)
    print(f"CHAPTERS_OK: {len(REQUIRED_CHAPTERS)}/7 chuong co mat day du")

    # 2. Kiem tra 13/13 lien ket anh tuong doi tu reports/
    img_links = re.findall(r"!\[([^\]]*)\]\(([^)]+)\)", rep)
    seen = set()
    for alt, link in img_links:
        if link.startswith("/") or link.startswith("http") or link.startswith("reports/"):
            print(f"ERROR: Duong dan anh '{link}' khong phai duong dan tuong doi hop le tinh tu reports/", file=sys.stderr)
            sys.exit(1)
        resolved = os.path.normpath(os.path.join("reports", link))
        sz, w, h = check_png(resolved)
        seen.add(link)
        print(f"IMG_LINK_OK | {link:40s} -> {resolved:46s} | {sz:8d} B | {w}x{h} px")

    missing_imgs = EXPECTED_IMAGES - seen
    extra_imgs = seen - EXPECTED_IMAGES
    if missing_imgs or extra_imgs:
        print(f"ERROR: Anh khong khop! Thieu={missing_imgs}, Thua={extra_imgs}", file=sys.stderr)
        sys.exit(1)
    print(f"IMAGES_ALL_OK: {len(seen)}/13 anh minh hoa ton tai & hop le")

    # 3. Kiem tra toan bo so lieu chot chinh co mat trong ca FINAL_REPORT va t60_report_data
    for val, pkg_alts, desc in REQUIRED_METRICS:
        in_rep = val in rep
        in_pkg = any(alt in pkg for alt in pkg_alts)
        if not in_rep or not in_pkg:
            print(f"ERROR: Thieu/khong khop so lieu '{val}' ({desc}): in_rep={in_rep}, in_pkg={in_pkg}", file=sys.stderr)
            sys.exit(1)
        print(f"METRIC_OK | {val:44s} | {desc}")

    # 4. Kiem tra tuyen bo trung thuc ve RTL nguoc & Yosys tham khao
    if ("kiểm chứng ngược" not in rep) or ("tham khảo" not in rep):
        print("ERROR: Thieu tuyen bo trung thuc ve RTL kiem chung nguoc hoac Yosys tham khao", file=sys.stderr)
        sys.exit(1)
    print("METHODOLOGY_STATEMENT_OK: Ghi ro RTL kiem chung nguoc & Yosys chi mang tinh tham khao")
    print("VERDICT: T61 FINAL REPORT VERIFICATION PASSED (EXIT_CODE: 0)")


if __name__ == "__main__":
    main()
