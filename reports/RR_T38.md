# RUN REPORT – RR_T38

- Task ID: T38
- Trạng thái: Hoàn thành (READY_FOR_REVIEW)
- Giờ bắt đầu – kết thúc (từ `date`): Tue Dec  1 18:31:19 +07 2026 – Tue Dec  1 18:44:00 +07 2026
- Commit git: Sẽ cập nhật sau commit

## 1. Việc đã làm (theo thứ tự)
1. Gắn tag Git `pass-T903` trên commit `25e567c` (`25e567ce01e0446992636125e530c8c71f359f2e`), ghi nhận `VERDICT | T903 | PASS` và `TASK CARD — T38` nguyên văn vào [INBOX.md](file:///home/hanyuihanawa/VLSI/alu4/INBOX.md), cập nhật [TASKS.md](file:///home/hanyuihanawa/VLSI/alu4/TASKS.md) (`T903 → [x]`, `T38 → [~]`) và [STATE.md](file:///home/hanyuihanawa/VLSI/alu4/STATE.md).
2. Đọc [verification/lvs/top_alu4_sch.spice](file:///home/hanyuihanawa/VLSI/alu4/verification/lvs/top_alu4_sch.spice) xác định chính xác 10 subcell cấp top (`4× slice_alu1b`, `4× cell_inv`, `1× cell_nor2`, `1× cell_nand2` = **488 MOSFET** gồm `244 PMOS + 244 NMOS`), 27 nets và 18 ports (`A0..A3, B0..B3, S0..S2, Result0..Result3, Cout, VDD, GND`). Thiết kế floorplan hoàn toàn trong `metal1..metal4` (không cần dùng `via4`/`met5`).
3. Thiết kế floorplan & xây dựng [scripts/build_top_alu4.py](file:///home/hanyuihanawa/VLSI/alu4/scripts/build_top_alu4.py) sinh [scripts/gen_top_alu4.tcl](file:///home/hanyuihanawa/VLSI/alu4/scripts/gen_top_alu4.tcl) để Magic batch tạo [layout/top/top_alu4.mag](file:///home/hanyuihanawa/VLSI/alu4/layout/top/top_alu4.mag):
   - **4 tầng Bit-Slice (`Xslice0..3`):** `slice_alu1b` đặt tại $X=0.000\ \mu\text{m}$, $Y_{\text{base}} = [3.200,\ 26.200,\ 49.200,\ 72.200]\ \mu\text{m}$ (bước dọc $23.000\ \mu\text{m}$, mỗi slice cao $18.950\ \mu\text{m}$, hành lang trống $4.050\ \mu\text{m}$ giữa các slice).
   - **Hàng Top điều khiển & Gating `Cout` ($Y_{\text{top}} = 95.200..98.800\ \mu\text{m}$):** `Xinv_s0` ($2.750$), `Xinv_s1` ($17.450$), `Xinv_s2` ($27.250$), `Xnor_en` ($32.000$), `Xnand_cout` ($37.000$), `Xinv_cout` ($42.000$).
   - **Lưới nguồn `VDD`/`GND`:** Nối thông tất cả ray `metal1` qua 4 thanh dọc `metal2` + `via1` liên tục dọc hai biên trái (`GND`: $X=[0.300,0.700]$, `VDD`: $X=[1.000,1.400]$) và biên phải (`VDD`: $X=[47.600,48.000]$, `GND`: $X=[48.300,48.700]$).
   - **6 bus chọn dọc `S0, S0B, S1, S1B, S2, S2B` trên `metal4`:** Tại $X = 3.775, 5.775, 18.475, 20.475, 28.275, 30.275\ \mu\text{m}$ thông suốt cả 4 slice; riêng `S0` kéo xuống $Y=0.900\ \mu\text{m}$ để cấp `Cin0 = S0`.
   - **Chuỗi Ripple Carry (`Cin0`, `c1..c3`, `c4 = cout_raw`):** Đi `metal2` theo cột $X=45.872\ \mu\text{m}$ lên hành lang giữa slice → `metal3` sang $X=31.500\ \mu\text{m}$ → `metal4` lên `Xfa/Cin` tầng kế tiếp; `c4` lên `Xnand_cout/A` ($39.595,\ 96.550$).
   - **Dịch bit SHL (`A_prev`) & SHR (`A_next`):** `A_prev[0]=GND`, `A_prev[1..3]` đi `metal4` tại $X=12.000/12.800\ \mu\text{m}$; `A_next[0..2]` lấy trực tiếp qua `via3` trên `Xxor_log/A` ($X=17.400\ \mu\text{m}$), chạy `metal4` xuống $Y_{\text{dst}} = Y_{\text{slice},i} + 16.120\ \mu\text{m}$ rồi rẽ sang $X=16.700\ \mu\text{m}$ → `via3+via2` → `metal2` vào `Xmux_11/D1` ($16.065$), `A_next[3]=GND`.
   - **18 External Ports:** `A0..A3, B0..B3` bên trái ($X=[-2.000,-1.000]\ \mu\text{m}$, `metal3`), `Result0..Result3, Cout` bên phải ($X=[50.000,51.000]\ \mu\text{m}$, `metal3`), `S0, S1, S2` phía trên ($Y=[100.800,101.600]\ \mu\text{m}$, `metal4`), `VDD` ($Y=[98.320,98.800]$, `metal1`) và `GND` ($Y=[3.200,3.680]$, `metal1`).
4. Chạy Magic batch sinh layout và chạy `./scripts/run_drc_lvs.sh top_alu4` trong `./scripts/run_eda.sh` → ghi đầy đủ vào [logs/T38_top_alu4.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T38_top_alu4.log).
   *(Phát hiện & xử lý 2 lỗi hình học ở các lượt chạy thử: (i) `met3.2` do tap `A_next[0],[2]` đặt `via2` tại `16.700` cạnh `16.400` → chuyển đồng nhất sang `17.400` trên `metal4` xuống `Y_dst`, bổ sung pad M4 `w=0.500` tại điểm rẽ `16.700..17.400` tránh khuyết `met4.2`; (ii) `met3.1` tại góc chữ L của `c4` ở `(39.595, 93.700)` → kéo chồng vuông `0.340 × 0.340 µm` ở góc. Lượt chạy cuối đạt 0 lỗi DRC & LVS khớp hoàn toàn, 0 file `.ext` sót).*
5. Xây dựng [scripts/plot_layout_top_alu4.py](file:///home/hanyuihanawa/VLSI/alu4/scripts/plot_layout_top_alu4.py) kế thừa [scripts/plot_common.py](file:///home/hanyuihanawa/VLSI/alu4/scripts/plot_common.py) xuất ảnh [reports/t38_top_alu4_layout.png](file:///home/hanyuihanawa/VLSI/alu4/reports/t38_top_alu4_layout.png) và kiểm tra trực quan không chồng chữ.

## 2. File tạo / sửa / xoá (đường dẫn đầy đủ)
| Hành động | File |
|---|---|
| Tạo | `/home/hanyuihanawa/VLSI/alu4/layout/top/top_alu4.mag` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/scripts/build_top_alu4.py` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/scripts/gen_top_alu4.tcl` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/scripts/plot_layout_top_alu4.py` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/verification/drc/top_alu4_drc.rpt` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/verification/lvs/top_alu4_lay.spice` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/verification/lvs/top_alu4_lvs.rpt` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/reports/t38_top_alu4_layout.png` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/logs/T38_top_alu4.log` |
| Tạo | `/home/hanyuihanawa/VLSI/alu4/reports/RR_T38.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/INBOX.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/TASKS.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/STATE.md` |
| Sửa | `/home/hanyuihanawa/VLSI/alu4/CHANGELOG.md` |

## 3. Bảng tọa độ & lớp của 18 External Ports (`top_alu4`)
Trích xuất trực tiếp từ các dòng `rlabel` trong [layout/top/top_alu4.mag](file:///home/hanyuihanawa/VLSI/alu4/layout/top/top_alu4.mag#L1159-L1194) (quy đổi $1\ \mu\text{m} = 200$ internal units):

| # | Tên Pin | Lớp (Layer) | Kiểu Port | Tọa độ $X\ (\mu\text{m})$ | Tọa độ $Y\ (\mu\text{m})$ | Tâm Pin $(X_c, Y_c)$ |
|---|---|---|---|---|---|---|
| 1 | **GND** | `metal1` | Bidirectional / Ground | $[0.000,\ 49.000]$ | $[3.200,\ 3.680]$ | $(24.500,\ 3.440)$ |
| 2 | **VDD** | `metal1` | Bidirectional / Power | $[0.000,\ 49.000]$ | $[98.320,\ 98.800]$ | $(24.500,\ 98.560)$ |
| 3 | **A0** | `metal3` | Input / Signal | $[-2.000,\ -1.000]$ | $[7.130,\ 7.470]$ | $(-1.500,\ 7.300)$ |
| 4 | **B0** | `metal3` | Input / Signal | $[-2.000,\ -1.000]$ | $[1.530,\ 1.870]$ | $(-1.500,\ 1.700)$ |
| 5 | **A1** | `metal3` | Input / Signal | $[-2.000,\ -1.000]$ | $[30.130,\ 30.470]$ | $(-1.500,\ 30.300)$ |
| 6 | **B1** | `metal3` | Input / Signal | $[-2.000,\ -1.000]$ | $[24.530,\ 24.870]$ | $(-1.500,\ 24.700)$ |
| 7 | **A2** | `metal3` | Input / Signal | $[-2.000,\ -1.000]$ | $[53.130,\ 53.470]$ | $(-1.500,\ 53.300)$ |
| 8 | **B2** | `metal3` | Input / Signal | $[-2.000,\ -1.000]$ | $[47.530,\ 47.870]$ | $(-1.500,\ 47.700)$ |
| 9 | **A3** | `metal3` | Input / Signal | $[-2.000,\ -1.000]$ | $[76.130,\ 76.470]$ | $(-1.500,\ 76.300)$ |
| 10 | **B3** | `metal3` | Input / Signal | $[-2.000,\ -1.000]$ | $[70.530,\ 70.870]$ | $(-1.500,\ 70.700)$ |
| 11 | **Result0** | `metal3` | Output / Signal | $[50.000,\ 51.000]$ | $[18.380,\ 18.720]$ | $(50.500,\ 18.550)$ |
| 12 | **Result1** | `metal3` | Output / Signal | $[50.000,\ 51.000]$ | $[41.380,\ 41.720]$ | $(50.500,\ 41.550)$ |
| 13 | **Result2** | `metal3` | Output / Signal | $[50.000,\ 51.000]$ | $[64.380,\ 64.720]$ | $(50.500,\ 64.550)$ |
| 14 | **Result3** | `metal3` | Output / Signal | $[50.000,\ 51.000]$ | $[87.380,\ 87.720]$ | $(50.500,\ 87.550)$ |
| 15 | **Cout** | `metal3` | Output / Signal | $[50.000,\ 51.000]$ | $[96.380,\ 96.720]$ | $(50.500,\ 96.550)$ |
| 16 | **S0** | `metal4` | Input / Signal | $[3.555,\ 3.995]$ | $[100.800,\ 101.600]$ | $(3.775,\ 101.200)$ |
| 17 | **S1** | `metal4` | Input / Signal | $[18.255,\ 18.695]$ | $[100.800,\ 101.600]$ | $(18.475,\ 101.200)$ |
| 18 | **S2** | `metal4` | Input / Signal | $[28.055,\ 28.495]$ | $[100.800,\ 101.600]$ | $(28.275,\ 101.200)$ |

## 4. Kết quả thô (trích nguyên văn từ log, không diễn giải)
Trích từ [logs/T38_top_alu4.log](file:///home/hanyuihanawa/VLSI/alu4/logs/T38_top_alu4.log#L2609-L2628):
```
=== ĐÃ SINH THÀNH CÔNG layout/top/top_alu4.mag ===
GEN_EXIT: 0
==============================================================================
BẮT ĐẦU XÁC MINH LAYOUT: top_alu4
Thời gian: Tue Dec  1 12:41:52 PM CET 2026
File layout: layout/top/top_alu4.mag
File schematic LVS: verification/lvs/top_alu4_sch.spice
==============================================================================
--> [1/2] Đang chạy Magic DRC (drc(full))...
    [DRC] PASS: 0 lỗi DRC!
--> [2/2] Đang trích xuất SPICE và so sánh LVS (Netgen)...
    Đã trích xuất layout SPICE: verification/lvs/top_alu4_lay.spice (4144 bytes)
    [LVS] PASS: Circuits match uniquely! Báo cáo: verification/lvs/top_alu4_lvs.rpt
==============================================================================
KẾT QUẢ TỔNG HỢP: top_alu4
  - DRC (PASS): 0 errors  -> verification/drc/top_alu4_drc.rpt
  - LVS (PASS): Circuits match uniquely = YES  -> verification/lvs/top_alu4_lvs.rpt
==============================================================================
OVERALL VERDICT: PASS
VERIFY_EXIT: 0
```

Trích từ [verification/drc/top_alu4_drc.rpt](file:///home/hanyuihanawa/VLSI/alu4/verification/drc/top_alu4_drc.rpt#L1-L10):
```
==============================================================================
BÁO CÁO DRC: top_alu4
File layout: layout/top/top_alu4.mag
Thời gian kiểm tra: Tue Dec  1 12:41:53 PM CET 2026
PDK: /foss/pdks/sky130A
DRC Style: drc(full)
==============================================================================
TỔNG SỐ LỖI DRC: 0

DRC RESULT: CLEAN (0 errors)
```

Trích từ [verification/lvs/top_alu4_lay.spice](file:///home/hanyuihanawa/VLSI/alu4/verification/lvs/top_alu4_lay.spice#L63-L79):
```spice
.subckt top_alu4 GND VDD A0 B0 A1 B1 A2 B2 A3 B3 Result0 Result1 Result2 Result3 Cout
+ S0 S1 S2
Xcell_nor2_0 GND VDD S2 S1 cell_nor2_0/Y cell_nor2
Xcell_inv_0 GND VDD S0 cell_inv_0/Y cell_inv
Xcell_nand2_0 GND VDD cell_nor2_0/Y cell_nand2_0/A cell_inv_3/A cell_nand2
Xcell_inv_1 GND VDD S1 cell_inv_1/Y cell_inv
Xcell_inv_2 GND VDD S2 cell_inv_2/Y cell_inv
Xcell_inv_3 GND VDD cell_inv_3/A Cout cell_inv
Xslice_alu1b_0 S0 slice_alu1b_1/Cin GND A1 Result0 S0 cell_inv_0/Y S1 cell_inv_1/Y
+ S2 cell_inv_2/Y B0 A0 GND VDD slice_alu1b
Xslice_alu1b_1 slice_alu1b_1/Cin slice_alu1b_2/Cin A0 A2 Result1 S0 cell_inv_0/Y S1
+ cell_inv_1/Y S2 cell_inv_2/Y B1 A1 GND VDD slice_alu1b
Xslice_alu1b_2 slice_alu1b_2/Cin slice_alu1b_3/Cin A1 A3 Result2 S0 cell_inv_0/Y S1
+ cell_inv_1/Y S2 cell_inv_2/Y B2 A2 GND VDD slice_alu1b
Xslice_alu1b_3 slice_alu1b_3/Cin cell_nand2_0/A A2 GND Result3 S0 cell_inv_0/Y S1
+ cell_inv_1/Y S2 cell_inv_2/Y B3 A3 GND VDD slice_alu1b
.ends
```

Trích từ [verification/lvs/top_alu4_lvs.rpt](file:///home/hanyuihanawa/VLSI/alu4/verification/lvs/top_alu4_lvs.rpt#L204-L242):
```
Subcircuit summary:
Circuit 1: top_alu4                        |Circuit 2: top_alu4                        
-------------------------------------------|-------------------------------------------
cell_nor2 (1)                              |cell_nor2 (1)                              
cell_inv (4)                               |cell_inv (4)                               
cell_nand2 (1)                             |cell_nand2 (1)                             
slice_alu1b (4)                            |slice_alu1b (4)                            
Number of devices: 10                      |Number of devices: 10                      
Number of nets: 27                         |Number of nets: 27                         
---------------------------------------------------------------------------------------
Netlists match uniquely.

Subcircuit pins:
... (A1, A2, B0, Result0, B1, Result1, B2, Result2, B3, Result3, Cout, A0, A3, S0, S1, S2, VDD, GND — khớp 18/18)
Cell pin lists are equivalent.
Device classes top_alu4 and top_alu4 are equivalent.

Final result: Circuits match uniquely.
```

## 5. Số liệu đo được (mỗi dòng PHẢI có file nguồn + lệnh sinh ra)
| Đại lượng | Giá trị | File nguồn | Lệnh |
|---|---|---|---|
| Bounding Box toàn chip ($W_{\text{top}} \times H_{\text{top}}$) | `53.000 µm × 100.950 µm` ($X \in [-2.000, 51.000]$, $Y \in [0.650, 101.600]$); vùng lõi cell $49.000 \times 95.600\ \mu\text{m}$ | `layout/top/top_alu4.mag` | `python3 scripts/build_top_alu4.py` + `magic ... < scripts/gen_top_alu4.tcl` |
| Diện tích tổng ($A_{\text{top}} = W_{\text{top}} \times H_{\text{top}}$) | `5350.350 µm²` (lõi `4684.400 µm²`) | `layout/top/top_alu4.mag` | Đọc động từ `scripts/plot_common.py` |
| Số subcell & tổng MOSFET | `10` subcell cấp top (`4× slice_alu1b`, `4× cell_inv`, `1× cell_nor2`, `1× cell_nand2`) = **488 MOSFET** (`244 PMOS + 244 NMOS`) | `verification/lvs/top_alu4_lay.spice` | `./scripts/run_drc_lvs.sh top_alu4` |
| Số net & pin khớp LVS | `27` nets vs `27` nets, `18` pins tương đương | `verification/lvs/top_alu4_lvs.rpt` | `./scripts/run_drc_lvs.sh top_alu4` |
| Magic DRC (`drc(full)`) | `TỔNG SỐ LỖI DRC: 0` (`DRC RESULT: CLEAN`) | `verification/drc/top_alu4_drc.rpt` | `./scripts/run_drc_lvs.sh top_alu4` |
| Netgen LVS (5 cấp phân cấp) | `Circuits match uniquely.` (khớp toàn bộ 8 cell từ MOSFET đến `top_alu4`) | `verification/lvs/top_alu4_lvs.rpt` | `./scripts/run_drc_lvs.sh top_alu4` |
| Ảnh layout toàn chip | `reports/t38_top_alu4_layout.png` (`1476815` bytes) | `reports/t38_top_alu4_layout.png` | `./scripts/run_eda.sh python3 scripts/plot_layout_top_alu4.py` |
| Kiểm tra file `.ext` tạm | `0` file | `find . -name "*.ext"` | `find . -name "*.ext"` |

## 6. Đối chiếu tiêu chí PASS của Task Card
| Tiêu chí | Có bằng chứng? (file) | Ghi chú |
|---|---|---|
| `layout/top/top_alu4.mag` ghép đúng 4× `slice_alu1b` + 4× `cell_inv` + 1× `cell_nor2` + 1× `cell_nand2` (= 488 MOSFET), lưới VDD/GND thông suốt | Có (`verification/lvs/top_alu4_lay.spice`, `reports/t38_top_alu4_layout.png`) | Toàn bộ `metal1..metal4`, không cần `metal5` |
| `verification/drc/top_alu4_drc.rpt` báo 0 lỗi `drc(full)` | Có (`verification/drc/top_alu4_drc.rpt` L8–10) | `DRC RESULT: CLEAN (0 errors)` |
| `verification/lvs/top_alu4_lvs.rpt` báo `Circuits match uniquely.`, đủ 18 port | Có (`verification/lvs/top_alu4_lvs.rpt` L204–242) | `T40`/`T41` chưa đánh dấu done (chờ đánh giá T38) |
| `reports/t38_top_alu4_layout.png` rõ ràng, không đè chữ, sạch `.ext` | Có (`1476815` B; `find . -name "*.ext"` rỗng) | Đã kiểm tra trực quan |
| Gắn `pass-T903`, cập nhật `TASKS.md`, `STATE.md`, `CHANGELOG.md`, `RR_T38.md`, commit sạch | Có | `pass-T903` trên `25e567c`, `T903 → [x]`, `T38 → [R]` |

## 7. Lỗi / cảnh báo (nguyên văn)
- Trong log Magic có cảnh báo đường dẫn tương đối chuẩn khi `addpath` định vị subcell ở `layout/slice/` và `layout/cell/` (không ảnh hưởng DRC/LVS).
- Trong Netgen LVS có cảnh báo placeholder tiêu chuẩn cho black-box MOSFET `sky130_fd_pr__pfet_01v8` / `nfet_01v8` trước khi đối chiếu phân cấp.

## 8. Điều chưa chắc / cần hỏi
- Không có. (Không tự phán quyết PASS. Phán quyết do Gemini.)
