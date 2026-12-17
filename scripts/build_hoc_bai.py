#!/usr/bin/env python3
"""Build the project-specific Vietnamese oral-defense study guide.

Requires python-docx. Example without changing system Python:
  python3 -m pip install --target /tmp/alu4_docx_t918 python-docx
  PYTHONPATH=/tmp/alu4_docx_t918 python3 scripts/build_hoc_bai.py
"""

from __future__ import annotations

import csv
import re
from pathlib import Path

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Cm, Pt, RGBColor


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "hoc_bai.docx"


def text(doc: Document, value: str, *, bold: bool = False):
    p = doc.add_paragraph()
    r = p.add_run(value)
    r.bold = bold
    return p


def bullet(doc: Document, value: str):
    return doc.add_paragraph(value, style="List Bullet")


def qa(doc: Document, number: int, question: str, answer: str, detail: list[str], source: str):
    doc.add_heading(f"Câu {number}. {question}", level=2)
    text(doc, "Trả lời nhanh: " + answer, bold=True)
    for item in detail:
        bullet(doc, item)
    p = doc.add_paragraph()
    r = p.add_run("Mở chứng cứ: " + source)
    r.italic = True
    r.font.size = Pt(8.5)


def table(doc: Document, headers: list[str], rows: list[list[str]]):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for c, value in zip(t.rows[0].cells, headers):
        c.text = value
    for row in rows:
        cells = t.add_row().cells
        for c, value in zip(cells, row):
            c.text = str(value)
    return t


def figure(doc: Document, filename: str, caption: str, width_cm: float = 15.8):
    path = ROOT / filename
    if not path.is_file():
        raise FileNotFoundError(path)
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.add_run().add_picture(str(path), width=Cm(width_cm))
    c = doc.add_paragraph(caption)
    c.alignment = WD_ALIGN_PARAGRAPH.CENTER
    for run in c.runs:
        run.italic = True
        run.font.size = Pt(8)


def check_sources():
    required = [
        "DECISIONS.md",
        "sim/tb/tb_alu4_regression.spice",
        "schematic/top/top_alu4.sch",
        "layout/top/top_alu4.mag",
        "verification/drc/slice_alu1b_drc.rpt",
        "verification/drc/top_alu4_drc.rpt",
        "verification/lvs/top_alu4_lvs.rpt",
        "reports/RR_T37.md",
        "reports/RR_T52.md",
        "reports/t53_comparison_metrics.csv",
    ]
    for name in required:
        if not (ROOT / name).is_file():
            raise FileNotFoundError(ROOT / name)
    for name in ("slice_alu1b", "top_alu4"):
        report = (ROOT / f"verification/drc/{name}_drc.rpt").read_text()
        if not re.search(r"TỔNG SỐ LỖI DRC:\s*0", report):
            raise ValueError(f"DRC report is not zero: {name}")
    if "Circuits match uniquely." not in (ROOT / "verification/lvs/top_alu4_lvs.rpt").read_text():
        raise ValueError("LVS top report does not match")
    if "4 lỗi `met2.2`" not in (ROOT / "reports/RR_T37.md").read_text():
        raise ValueError("T37 first-run DRC account was not found")


def main():
    check_sources()
    with (ROOT / "reports/t53_comparison_metrics.csv").open(newline="") as f:
        corner_rows = {r["case"]: r for r in csv.DictReader(f)}
    doc = Document()
    sec = doc.sections[0]
    sec.top_margin = Cm(1.8)
    sec.bottom_margin = Cm(1.7)
    sec.left_margin = Cm(1.9)
    sec.right_margin = Cm(1.9)
    styles = doc.styles
    styles["Normal"].font.name = "Arial"
    styles["Normal"].font.size = Pt(10)
    styles["Normal"].paragraph_format.space_after = Pt(5)
    for name, size in (("Title", 19), ("Heading 1", 14), ("Heading 2", 11)):
        styles[name].font.name = "Arial"
        styles[name].font.size = Pt(size)
        styles[name].font.color.rgb = RGBColor(23, 54, 88)
    styles["Heading 2"].paragraph_format.space_before = Pt(10)

    title = doc.add_paragraph(style="Title")
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title.add_run("SỔ TAY VẤN ĐÁP — ALU 4 BIT")
    p = doc.add_paragraph("SKY130A · transistor-level schematic · testbench · layout · DRC/LVS · PEX · TT/SS/FF")
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    text(doc, "Dùng để luyện nói và chỉ chứng cứ ngay trên dự án ALU4_t. Các con số có file nguồn ở cuối tài liệu.")
    text(doc, "Quy ước trả lời: nêu chức năng → chỉ mạch/file → nêu phép đo và giới hạn bằng chứng.")

    doc.add_heading("1. Bản đồ dự án trong 30 giây", level=1)
    table(doc, ["S[2:0]", "Phép", "Result", "Cout"], [
        ["000", "ADD", "A+B (4 bit)", "carry-out"],
        ["001", "SUB", "A+~B+1 (4 bit)", "1 nếu không mượn"],
        ["010", "AND", "A & B", "0"],
        ["011", "OR", "A | B", "0"],
        ["100", "XOR", "A ^ B", "0"],
        ["101", "NOT", "~A", "0"],
        ["110", "SHL", "{A[2:0],0}", "0"],
        ["111", "SHR", "{0,A[3:1]}", "0"],
    ])
    text(doc, "Mạch tổ hợp, không clock. A/B/Result là bus 4 bit; S là bus 3 bit. VDD=1,8 V. Nguồn: DECISIONS.md.")
    text(doc, "Luồng dữ liệu: Aᵢ,Bᵢ,S0 → B′ᵢ=Bᵢ⊕S0 → FAᵢ với Cᵢ → Sumᵢ,Cᵢ₊₁ → MUX chọn phép → hai inverter đệm → Resultᵢ; C4 qua cổng chặn → Cout.")

    doc.add_heading("2. Câu hỏi và cách trả lời", level=1)
    qa(doc, 1, "Testbench là gì, nhóm kích thích và kiểm đầu ra thế nào?",
       "Testbench cấp nguồn, A/B/S và tải; mô phỏng quá độ rồi so Result[3:0], Cout với bảng chân trị của 8 phép.",
       ["Mỗi vector giữ 20 ns, lấy mẫu cuối khoảng giữ; 24 vector × 5 bit đầu ra = 120 bit so sánh cho mỗi lượt pre/post. Tải mỗi đầu ra 10 fF; xung vào có tr=tf=100 ps.",
        "Vector biên gồm 15+1, 0−1, NOT không phụ thuộc B, bit bị dịch ra không thành Cout. Không gọi 24 vector là vét cạn transistor-level; 2048 tổ hợp là kiểm trên RTL/GLS.",
        "Khi thầy yêu cầu chứng minh: mở testbench PWL, log Ngspice, bảng so vàng và waveform; chỉ rõ mức 0/1 tại thời điểm lấy mẫu."],
       "sim/tb/tb_alu4_regression.spice; reports/RR_T23.md; reports/RR_T51.md")
    qa(doc, 2, "Vì sao chọn kiến trúc logic này?",
       "ADD/SUB chia sẻ FA; SHL/SHR dùng dây; các phép được chọn bằng cây MUX2 transmission gate.",
       ["SUB dùng B′=B⊕S0 và C0=S0, vì A−B=A+~B+1. AND/OR/XOR vẫn dùng B gốc.",
        "Đánh đổi: ripple carry và cây MUX dễ thiết kế, lặp bit-slice và kiểm phân cấp; đường carry cùng MUX nối tầng gây trễ ở Result3. Đây là lựa chọn hiện thực hóa, không khẳng định tối ưu tuyệt đối."],
       "DECISIONS.md; schematic/slice/slice_alu1b.sch; reports/FINAL_REPORT_ALU4.md")
    qa(doc, 3, "Dẫn công thức từ transistor/cell nhỏ nhất tới top?",
       "INV → NAND/NOR → XOR → full adder → bit-slice → bốn slice nối carry.",
       ["INV: Y=¬A (2T). NAND2: Y=¬(AB) (4T). NOR2: Y=¬(A+B) (4T). XOR2 dùng 4 NAND2 = 16T.",
        "FA: P=A⊕B′; G=A·B′; Sum=P⊕Cin; Cout=G+P·Cin. Cell FA dùng 2 XOR2 + 3 NAND2 = 44T.",
        "Slice gồm 1 FA + 2 XOR2 + 1 NAND2 + 1 NOR2 + 5 INV + 6 MUX2 = 118T. Top gồm 4 slice + 4 INV + 1 NOR2 + 1 NAND2 = 488T.",
        "Cout cuối = C4·¬(S2+S1), nên bằng 0 ngoài ADD/SUB. Các số transistor là của thiết kế này, không phải cận dưới lý thuyết."],
       "reports/FINAL_REPORT_ALU4.md §1.3; reports/RR_T41.md; verification/lvs/top_alu4_lvs.rpt")
    qa(doc, 4, "Datapath đi từ bit 0 đến bit 3 như thế nào?",
       "C0=S0; FA0 tạo C1, FA1 tạo C2, FA2 tạo C3, FA3 tạo C4. Mỗi bit có MUX chọn kết quả.",
       ["Ở SHL, bit i nhận A[i−1], bit 0 nhận 0; ở SHR, bit i nhận A[i+1], bit 3 nhận 0.",
        "Điểm găng kiểm tra: A=1111, ADD, B đổi 0000→0001; carry truyền qua các slice, Result3 là đầu ra chậm cần quan sát.",
        "Vẽ trên bảng bốn hộp slice với đường C0→C1→C2→C3→C4; đường S[2:0] cấp cho MUX mỗi slice."],
       "schematic/top/top_alu4.sch; schematic/slice/slice_alu1b.sch; reports/RR_T24.md")
    qa(doc, 5, "Từ schematic sang các layer layout như thế nào?",
       "Poly cắt active tạo gate; PMOS nằm trong nwell, NMOS ở vùng active tương ứng; contact và via nối tới các metal.",
       ["Cell leaf dùng locali nối nội bộ, metal1 cho rail VDD/GND và pin; ở khối lớn hơn metal2/3/4 phân tuyến và bus.",
        "Phải chỉ trên Magic từng hình: active, poly, li1, mcon/metal1, via, metal2... rồi chỉ net nguồn và net tín hiệu. Không đồng nhất màu hiển thị với chức năng điện nếu chưa đọc layer label.",
        "Quy tắc width/spacing/enclosure lấy từ PDK SKY130A; ví dụ metal2 spacing tối thiểu 0,140 µm."],
       "docs/layout_rules.md; layout/cell/cell_inv.mag; layout/slice/slice_alu1b.mag")
    qa(doc, 6, "Vì sao phải đi theo spec → cell → slice → top → PEX?",
       "Kiểm logic ở cấp nhỏ trước, sau đó kiểm DRC/LVS từng cấp để khoanh lỗi; PEX chỉ có sau khi đã có layout.",
       ["Cell: kiểm transistor và symbol; slice: kiểm mux/carry; top: kiểm nối bốn slice. Layout cell sạch trước khi ghép tránh nhân lỗi lên top.",
        "DRC kiểm hình học theo PDK; LVS kiểm thiết bị và kết nối layout so với schematic. PEX trích R/C ký sinh để mô phỏng hậu layout."],
       "AGENTS.md §9; reports/RR_T37.md; reports/RR_T41.md; reports/RR_T50.md")
    qa(doc, 7, "DRC là gì và chứng minh đã giảm lỗi ra sao?",
       "Magic chạy drc(full). Hồ sơ T37 ghi lượt đầu slice có 4 lỗi met2.2 tại via2, sau sửa khoảng cách đạt luật và report cuối ghi 0 lỗi.",
       ["Hai vị trí Xxor_b/B và Xxor_log/B: tâm via2 y=2,460/8,460 µm được dời lên 2,795/8,795 µm; khoảng cách metal2 sau sửa 0,150 µm ≥ luật 0,140 µm.",
        "Chỉ ra reports/RR_T37.md dòng mô tả lượt đầu, sau đó mở verification/drc/slice_alu1b_drc.rpt và top_alu4_drc.rpt đều ghi 0. Báo cáo T37 là tường thuật lượt lỗi đầu; raw log lượt lỗi đầu chưa xác định, nên không khẳng định có ảnh trước/sau.",
        "Không nói DRC=0 đồng nghĩa mạch đúng chức năng: cần LVS và mô phỏng."],
       "reports/RR_T37.md; verification/drc/slice_alu1b_drc.rpt; verification/drc/top_alu4_drc.rpt")
    qa(doc, 8, "LVS chứng minh gì?",
       "Netgen so netlist trích từ layout với netlist schematic về linh kiện, chân và nối mạng.",
       ["Top có kết luận “Circuits match uniquely.”; điều đó hỗ trợ tính tương đương kết nối theo cấu hình LVS đã chạy.",
        "LVS không thay thế mô phỏng transient, DRC hay kiểm corner."],
       "verification/lvs/top_alu4_lvs.rpt; reports/RR_T41.md")
    qa(doc, 9, "Vì sao xếp transistor A–C–D–B chứ không A–B–C–D?",
       "Chỉ chọn được sau khi vẽ đồ thị mạng PMOS và NMOS; thứ tự poly chung theo Euler path có thể giảm diffusion break.",
       ["Mỗi transistor là cạnh mang nhãn A/B/C/D; diffusion net là đỉnh. Tìm đường đi qua mỗi cạnh đúng một lần trong hai mạng, có cùng chuỗi nhãn. Chuỗi thỏa cả hai cho phép hai hàng PMOS/NMOS liền diffusion.",
        "Nếu A–C–D–B thỏa mà A–B–C–D không, thứ tự đầu giảm đứt diffusion, contact và đường vòng. Không có sơ đồ transistor của ví dụ thầy đưa thì chưa thể chứng minh chuỗi nào đúng.",
        "Đây là thứ tự transistor/poly trong layout, không phải thứ tự lớp metal."],
       "Tài liệu Euler path: https://pages.hmc.edu/harris/cmosvlsi/4e/Westeweb.fm.pdf")
    qa(doc, 10, "Đo delay và đọc waveform thế nào?",
       "Đo lúc tín hiệu vào/ra cắt 0,9 V = 50% VDD; tpd=(tPHL+tPLH)/2 cho cùng đường đo.",
       ["Quan sát B0→C1→C2→C3→Result3 và nhánh Cout; cùng điều kiện nguồn, tải, nhiệt độ thì so pre với PEX mới có ý nghĩa.",
        "Trong bộ số liệu T52: pre TT tpd(Result3)=822,590 ps; post PEX TT=1755,040 ps. Đây là số của báo cáo gốc, không tự gán cho image local 2026.02.",
        "Nếu đo từ một waveform riêng, ghi rõ vector, mốc 50% và chiều chuyển của cạnh."],
       "reports/RR_T52.md; reports/t53_comparison_metrics.csv; reports/t51_pex_critical_path_waveform.png")
    qa(doc, 11, "TT, SS, FF là gì và nhóm đã chạy ra sao?",
       "Là ba góc mô hình process: typical, slow, fast. Giữ VDD=1,8 V, 27°C và CL=10 fF để so riêng process trong báo cáo T52.",
       ["Bảng dưới là delay B0→Result3 (ps) từ reports/t53_comparison_metrics.csv. Khuynh hướng ở tập số liệu này: FF nhanh nhất, SS chậm nhất; PEX chậm hơn pre.",
        "Đây không phải kiểm đầy đủ PVT: điện áp và nhiệt độ không quét. Kết quả của bản image 2026.02 trên máy anh phải trình bày thành lượt kiểm riêng."],
       "sim/pre_layout/tb_alu4_pre_crit_ff.spice; sim/post_layout/tb_alu4_pex_crit_ss.spice; reports/RR_T52.md")

    table(doc, ["Luồng", "FF (ps)", "TT (ps)", "SS (ps)"], [
        [flow, *[f'{float(corner_rows[f"{prefix}_{c}"]["tpd_r3_ps"]):.3f}' for c in ("ff", "tt", "ss")]]
        for flow, prefix in (("Pre-layout", "Pre"), ("Post-layout PEX", "Post"))
    ])
    figure(doc, "reports/t53_delay_pdp_corners.png",
           "Hình 1. So sánh sáu trường hợp FF/TT/SS; nguồn: reports/t53_delay_pdp_corners.png.")

    qa(doc, 12, "Logical effort dùng để chọn kích thước ô ra sao?",
       "Xác định đường găng, tải và các nhánh; tính F=G·B·H rồi phân effort theo số tầng, sau đó kiểm lại bằng SPICE/PEX.",
       ["Với cổng CMOS tĩnh: gᵢ là logical effort, hᵢ=Cout,i/Cin,i, bᵢ là branching effort, pᵢ là trễ ký sinh chuẩn; dᵢ≈gᵢ·bᵢ·hᵢ+pᵢ. G=∏gᵢ, B=∏bᵢ, H=CL/Cin, F=G·B·H.",
        "Với N tầng đã chọn, effort mục tiêu f≈F^(1/N). Từ CL suy ngược Cin,i≈gᵢ·bᵢ·Cout,onpath,i/f, rồi quy đổi Cin thành Wn/Wp theo PDK và đo lại delay, area, power.",
        "Đường găng ALU đi qua transmission-gate MUX và dây RC: không áp g/p của cổng CMOS tĩnh thẳng cho toàn bộ đường. Dùng logical effort để tìm ứng viên; xác nhận cuối bằng mô phỏng mạch thật."],
       "Tài liệu Harris: https://pages.hmc.edu/harris/class/e158/01/letalk.pdf")
    qa(doc, 13, "Kích thước transistor/ô của dự án đã tối ưu chưa?",
       "Thiết kế dùng kích thước cơ sở L=0,15 µm, Wn=0,42 µm, Wp=0,84 µm; hồ sơ chưa có sweep chứng minh đây là cực tiểu delay/area/power.",
       ["Wp/Wn=2 là lựa chọn ban đầu để cân truyền dẫn PMOS/NMOS ở mức inverter; transistor nối tiếp trong NAND/NOR và tải fanout có thể cần sizing riêng.",
        "Cách chứng minh tối ưu: lấy C_in thực, CL=10 fF và nhánh; tính kích thước ứng viên; tạo bản sao từng phương án, chạy SPICE pre/PEX qua FF/TT/SS, ghi delay/diện tích/công suất; kiểm lại DRC/LVS.",
        "Phân tích T53 chỉ ra c3→Result3 chiếm 42,2–46,2% delay đường carry và đề xuất tăng/điều chỉnh buffer hoặc MUX. Đó là đề xuất, chưa phải kết quả tối ưu đã thực hiện."],
       "DECISIONS.md §C; docs/layout_rules.md; reports/RR_T53.md")
    qa(doc, 14, "Nếu thầy yêu cầu mở ngay bằng tool?",
       "Chạy từ thư mục ALU4_t; wrapper tự chọn image có sẵn và báo rõ môi trường.",
       ["Xschem: ./scripts/run_eda.sh --gui 'xschem --rcfile \"$PDKPATH/libs.tech/xschem/xschemrc\" schematic/top/top_alu4.sch'",
        "Magic: ./scripts/run_eda.sh --gui 'magic -d X11 -rcfile \"$PDKPATH/libs.tech/magic/sky130A.magicrc\" layout/top/top_alu4.mag'",
        "Báo image 2026.02 là kiểm tra trên máy hiện tại, khác image 2026.04 của hồ sơ gốc; không dùng log cũ để tuyên bố mới chạy DRC/LVS."],
       "scripts/run_eda.sh; docs/local_machine_setup.md; reports/RR_T917.md")

    doc.add_heading("3. Hai hình nên chỉ khi trình bày", level=1)
    figure(doc, "reports/t903/slice_alu1b_layout.png",
           "Hình 2. Layout slice_alu1b; hỏi layer, fanout, tuyến dây và phân cấp.")
    figure(doc, "reports/t51_pex_critical_path_waveform.png",
           "Hình 3. Waveform đường carry hậu layout; chỉ điểm cắt 0,9 V và các mốc truyền lan.")

    doc.add_heading("4. Những câu cần trả lời đúng giới hạn", level=1)
    for item in [
        "24 vector SPICE không phải 2048 vector vét cạn transistor-level; vét cạn của dự án nằm ở RTL/GLS.",
        "Bốn lỗi DRC ban đầu được tường thuật ở RR_T37; report cuối ghi 0. Không trình bày ảnh trước/sau nếu không có file nguồn.",
        "A–C–D–B chỉ là ví dụ về thứ tự transistor. Muốn nói đúng cho một mạch phải có hai đồ thị pull-up/pull-down.",
        "Kích thước cơ sở đã dùng và kiểm, nhưng chưa có bằng chứng sweep để gọi là tối ưu.",
        "FF/TT/SS của báo cáo T52 giữ 1,8 V và 27°C; không gọi là quét PVT đầy đủ.",
        "Bản chạy hiện tại có thể dùng image local 2026.02; khi trình bày dữ liệu cũ từ image 2026.04 phải phân biệt hai môi trường.",
    ]:
        bullet(doc, item)

    doc.add_heading("5. Danh mục chứng cứ và tài liệu", level=1)
    for item in [
        "Spec: DECISIONS.md; schematic: schematic/cell/, schematic/slice/slice_alu1b.sch, schematic/top/top_alu4.sch.",
        "Testbench & kết quả: sim/tb/tb_alu4_regression.spice; reports/RR_T23.md; reports/RR_T51.md; reports/RR_T52.md; reports/t53_comparison_metrics.csv.",
        "Layout/DRC/LVS: docs/layout_rules.md; reports/RR_T37.md; verification/drc/slice_alu1b_drc.rpt; verification/drc/top_alu4_drc.rpt; verification/lvs/top_alu4_lvs.rpt.",
        "Nguồn ngoài: SkyWater SKY130 design rules — https://skywater-pdk.readthedocs.io/en/main/rules/periphery.html",
        "Nguồn ngoài: CMOS Euler path — https://pages.hmc.edu/harris/cmosvlsi/4e/Westeweb.fm.pdf",
        "Nguồn ngoài: Logical Effort (David Harris) — https://pages.hmc.edu/harris/class/e158/01/letalk.pdf",
    ]:
        bullet(doc, item)
    footer = sec.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    footer.add_run("ALU4_t | Tài liệu luyện vấn đáp | Các số liệu chỉ dùng cùng file nguồn nêu trong tài liệu")
    doc.save(OUT)
    print(f"docx={OUT}")
    print(f"bytes={OUT.stat().st_size}")
    print(f"questions=14")


if __name__ == "__main__":
    main()
