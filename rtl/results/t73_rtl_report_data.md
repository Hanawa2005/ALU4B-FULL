# PHỤ LỤC / MỤC RTL — KIỂM CHỨNG NGƯỢC & SO SÁNH THAM KHẢO YOSYS (T70–T72)

## 1. Tuyên bố phương pháp luận (Bắt buộc)
- **Vai trò kiểm chứng ngược của RTL:** Mô hình Verilog hành vi `rtl/src/alu4_rtl.v` (`75` dòng, ánh xạ 1:1 cổng logic `A[3:0]`, `B[3:0]`, `S[2:0]`, `Result[3:0]`, `Cout` theo `.subckt top_alu4` trong `verification/lvs/top_alu4_sch.spice`) được xây dựng **sau khi hoàn tất thiết kế & xác minh vật lý full-custom `top_alu4` (Pha P0–P5)** nhằm làm chuẩn tham chiếu hành vi ngược (*reverse behavioral reference verification*), **không phải** điểm xuất phát của luồng thiết kế đồ án.
- **Tính chất tham khảo của kết quả tổng hợp Yosys (T72):** Netlist chuẩn cell `rtl/synth/alu4_synth_sky130.v` (`sky130_fd_sc_hd`, góc `tt`, `25 °C`, `1.80 V`) chỉ dùng để **so sánh tham khảo (benchmark)** về độ phức tạp logic/số MOSFET với mạch full-custom `top_alu4` (`488` MOSFET, `5350.350` µm² chip / `4684.400` µm² core đã qua DRC=0, LVS match 5 cấp, RCX PEX `tt/ss/ff`), tuyệt đối **không thay thế** kết quả thiết kế full-custom.

## 2. Môi trường công cụ RTL thực tế trong container (`./scripts/run_eda.sh`)
| Thành phần | Phiên bản / Đường dẫn đo trực tiếp | Vai trò | File bằng chứng |
|---|---|---|---|
| Trình biên dịch Verilog | `Icarus Verilog version 14.0 (devel) (s20251012-145-g9b0d46b4-dirty)` | Biên dịch RTL & Gate-Level (`-Wall`) | `logs/T70_rtl_exhaustive.log`, `logs/T72_yosys_gls.log` |
| Runtime mô phỏng | `Icarus Verilog runtime version 14.0 (devel) (s20251012-145-g9b0d46b4-dirty)` | Thực thi mô phỏng 2048 vector & 24 vector | `logs/T70_rtl_exhaustive.log`, `logs/T71_rtl_vs_ngspice.log` |
| Bộ kiểm tra tĩnh (có sẵn) | `Verilator 5.046 2026-02-28 rev v5.046` | Công cụ kiểm chứng có sẵn trong container 2026.04 | `logs/T70_rtl_exhaustive.log` |
| Công cụ tổng hợp logic | `Yosys 0.64 (git sha1 6d2c445ae, g++ 13.3.0-6ubuntu2~24.04.1 -fPIC -O3)` | Tổng hợp tham khảo `alu4_rtl` sang `sky130_fd_sc_hd` | `logs/T72_yosys_gls.log` |
| Thư viện Liberty (`tt`) | `/foss/pdks/sky130A/libs.ref/sky130_fd_sc_hd/lib/sky130_fd_sc_hd__tt_025C_1v80.lib` | Góc `tt`, `25 °C`, `1.80 V` dùng cho `abc -liberty` & `stat -liberty` | `logs/T72_yosys_gls.log` |
| Mô hình Verilog & Netlist PDK | `/foss/pdks/sky130A/libs.ref/sky130_fd_sc_hd/verilog/primitives.v`, `/foss/pdks/sky130A/libs.ref/sky130_fd_sc_hd/verilog/sky130_fd_sc_hd.v`, `/foss/pdks/sky130A/libs.ref/sky130_fd_sc_hd/spice/sky130_fd_sc_hd.spice`, `/foss/pdks/sky130A/libs.ref/sky130_fd_sc_hd/cdl/sky130_fd_sc_hd.cdl` | Mô phỏng GLS (`-DFUNCTIONAL -DUNIT_DELAY=#1`) & đếm MOSFET từng standard cell | `logs/T72_yosys_gls.log` |

## 3. T70 — Kiểm chứng vét cạn 2048 tổ hợp mô hình RTL
- **Kết quả vét cạn:** Khớp **2048 / 2048** (`100.00%`, `10240/10240` bit) giữa `rtl/results/t70_rtl_exhaustive.csv` và mô hình vàng Python độc lập `scripts/verify_t23_regression.py::golden_model_alu4` (`IVERILOG_EXIT=0`, `VVP_EXIT=0`, `VERIFY_PY_EXIT=0`).
- **Trường hợp biên:** **`13/13` PASS** (`ADD 0+0`, `15+1`, `15+15`; `SUB 0-0`, `0-1`, `5-5`, `15-0`; `NOT 10` với `B=0` và `B=15`; `SHL 8/15`; `SHR 1/15`).

### 3.1. Thống kê 8 phép toán (`t70_summary.md`)
| S[2:0] | Phép toán | Khớp / Tổng | Số vector `Cout=1` |
|---|---|---|---|
| `000` | `ADD` | `256/256` | `120` |
| `001` | `SUB` | `256/256` | `136` |
| `010` | `AND` | `256/256` | `0` |
| `011` | `OR` | `256/256` | `0` |
| `100` | `XOR` | `256/256` | `0` |
| `101` | `NOT` | `256/256` | `0` |
| `110` | `SHL` | `256/256` | `0` |
| `111` | `SHR` | `256/256` | `0` |

### 3.2. Kiểm tra 13 trường hợp biên (`t70_summary.md`)
| Trường hợp biên | S | A | B | RTL (`Cout`, `Result`) | Golden (`Cout`, `Result`) | Kết quả |
|---|---|---|---|---|---|---|
| ADD 0+0 | `000` (`ADD`) | `0000` (`0`) | `0000` (`0`) | `C=0`, `R=0000` (`0`) | `C=0`, `R=0000` (`0`) | **PASS** |
| ADD 15+1 | `000` (`ADD`) | `1111` (`15`) | `0001` (`1`) | `C=1`, `R=0000` (`0`) | `C=1`, `R=0000` (`0`) | **PASS** |
| ADD 15+15 | `000` (`ADD`) | `1111` (`15`) | `1111` (`15`) | `C=1`, `R=1110` (`14`) | `C=1`, `R=1110` (`14`) | **PASS** |
| SUB 0-0 | `001` (`SUB`) | `0000` (`0`) | `0000` (`0`) | `C=1`, `R=0000` (`0`) | `C=1`, `R=0000` (`0`) | **PASS** |
| SUB 0-1 | `001` (`SUB`) | `0000` (`0`) | `0001` (`1`) | `C=0`, `R=1111` (`15`) | `C=0`, `R=1111` (`15`) | **PASS** |
| SUB 5-5 | `001` (`SUB`) | `0101` (`5`) | `0101` (`5`) | `C=1`, `R=0000` (`0`) | `C=1`, `R=0000` (`0`) | **PASS** |
| SUB 15-0 | `001` (`SUB`) | `1111` (`15`) | `0000` (`0`) | `C=1`, `R=1111` (`15`) | `C=1`, `R=1111` (`15`) | **PASS** |
| NOT 10 (B=0) | `101` (`NOT`) | `1010` (`10`) | `0000` (`0`) | `C=0`, `R=0101` (`5`) | `C=0`, `R=0101` (`5`) | **PASS** |
| NOT 10 (B=15) | `101` (`NOT`) | `1010` (`10`) | `1111` (`15`) | `C=0`, `R=0101` (`5`) | `C=0`, `R=0101` (`5`) | **PASS** |
| SHL 8 | `110` (`SHL`) | `1000` (`8`) | `1111` (`15`) | `C=0`, `R=0000` (`0`) | `C=0`, `R=0000` (`0`) | **PASS** |
| SHL 15 | `110` (`SHL`) | `1111` (`15`) | `1111` (`15`) | `C=0`, `R=1110` (`14`) | `C=0`, `R=1110` (`14`) | **PASS** |
| SHR 1 | `111` (`SHR`) | `0001` (`1`) | `1111` (`15`) | `C=0`, `R=0000` (`0`) | `C=0`, `R=0000` (`0`) | **PASS** |
| SHR 15 | `111` (`SHR`) | `1111` (`15`) | `1111` (`15`) | `C=0`, `R=0111` (`7`) | `C=0`, `R=0111` (`7`) | **PASS** |

## 4. T71 — Đối chiếu 3 chiều: RTL ↔ Pre-Layout Ngspice (T23) ↔ Post-Layout PEX (T51)
- **RTL (`alu4_rtl.v`) vs Pre-Layout Ngspice (`logs/T23_ngspice.log`):** **120 / 120 bit (`24 / 24` vector = 100.00%)** (ngưỡng chuyển đổi logic `0.9 V`).
- **RTL (`alu4_rtl.v`) vs Post-Layout PEX (`logs/T51_pex_regression.log`):** **120 / 120 bit (`24 / 24` vector = 100.00%)** (`IVERILOG_EXIT=0`, `VVP_EXIT=0`, `SCRIPT_EXIT=0`).

| Vec | Phép | S | A | B | RTL (`C, R`) | Pre-Ngspice T23 (`C, R`) | Điện áp T23 `Cout, R3..R0` (V) | PEX-Ngspice T51 (`C, R`) | Điện áp T51 `Cout, R3..R0` (V) | Khớp |
|---|---|---|---|---|---|---|---|---|---|---|
| V00 | ADD | `000` | `0000` | `0000` | `C=0 R=0000` | `C=0 R=0000` | `1.216e-06`, `1.216e-06`, `1.216e-06`, `1.216e-06`, `1.216e-06` | `C=0 R=0000` | `1.400e-06`, `1.400e-06`, `1.400e-06`, `1.400e-06`, `1.400e-06` | **PASS** |
| V01 | ADD | `000` | `0101` | `0011` | `C=0 R=1000` | `C=0 R=1000` | `1.220e-06`, `1.800e+00`, `1.443e-07`, `1.207e-06`, `3.722e-07` | `C=0 R=1000` | `1.400e-06`, `1.800e+00`, `1.878e-06`, `1.401e-06`, `1.592e-06` | **PASS** |
| V02 | ADD | `000` | `1111` | `0001` | `C=1 R=0000` | `C=1 R=0000` | `1.800e+00`, `1.573e-06`, `1.218e-06`, `1.218e-06`, `1.218e-06` | `C=1 R=0000` | `1.800e+00`, `1.609e-06`, `1.401e-06`, `1.401e-06`, `1.400e-06` | **PASS** |
| V03 | SUB | `001` | `0111` | `0010` | `C=1 R=0101` | `C=1 R=0101` | `1.800e+00`, `6.396e-07`, `1.800e+00`, `1.218e-06`, `1.800e+00` | `C=1 R=0101` | `1.800e+00`, `1.401e-06`, `1.800e+00`, `1.402e-06`, `1.800e+00` | **PASS** |
| V04 | SUB | `001` | `1010` | `1010` | `C=1 R=0000` | `C=1 R=0000` | `1.800e+00`, `1.573e-06`, `1.997e-06`, `3.578e-06`, `1.582e-06` | `C=1 R=0000` | `1.800e+00`, `1.427e-06`, `1.699e-06`, `1.401e-06`, `1.656e-06` | **PASS** |
| V05 | SUB | `001` | `0000` | `0001` | `C=0 R=1111` | `C=0 R=1111` | `1.071e-06`, `1.800e+00`, `1.800e+00`, `1.800e+00`, `1.800e+00` | `C=0 R=1111` | `1.398e-06`, `1.800e+00`, `1.800e+00`, `1.800e+00`, `1.800e+00` | **PASS** |
| V06 | AND | `010` | `1010` | `1100` | `C=0 R=1000` | `C=0 R=1000` | `1.589e-06`, `1.800e+00`, `1.891e-06`, `1.804e-06`, `2.797e-06` | `C=0 R=1000` | `1.344e-06`, `1.800e+00`, `1.070e-06`, `1.602e-06`, `1.708e-06` | **PASS** |
| V07 | AND | `010` | `1111` | `1111` | `C=0 R=1111` | `C=0 R=1111` | `1.216e-06`, `1.800e+00`, `1.800e+00`, `1.800e+00`, `1.800e+00` | `C=0 R=1111` | `1.401e-06`, `1.800e+00`, `1.800e+00`, `1.800e+00`, `1.800e+00` | **PASS** |
| V08 | AND | `010` | `1111` | `0000` | `C=0 R=0000` | `C=0 R=0000` | `1.216e-06`, `1.218e-06`, `1.218e-06`, `1.218e-06`, `1.218e-06` | `C=0 R=0000` | `1.430e-06`, `1.663e-06`, `1.661e-06`, `1.661e-06`, `1.596e-06` | **PASS** |
| V09 | OR | `011` | `1010` | `0101` | `C=0 R=1111` | `C=0 R=1111` | `1.217e-06`, `1.800e+00`, `1.800e+00`, `1.800e+00`, `1.800e+00` | `C=0 R=1111` | `1.372e-06`, `1.800e+00`, `1.800e+00`, `1.800e+00`, `1.800e+00` | **PASS** |
| V10 | OR | `011` | `0000` | `0000` | `C=0 R=0000` | `C=0 R=0000` | `1.425e-06`, `2.680e-06`, `5.950e-07`, `2.688e-06`, `5.921e-07` | `C=0 R=0000` | `1.400e-06`, `1.401e-06`, `1.401e-06`, `1.401e-06`, `1.401e-06` | **PASS** |
| V11 | OR | `011` | `1111` | `1111` | `C=0 R=1111` | `C=0 R=1111` | `1.155e-06`, `1.800e+00`, `1.800e+00`, `1.800e+00`, `1.800e+00` | `C=0 R=1111` | `1.484e-06`, `1.800e+00`, `1.800e+00`, `1.800e+00`, `1.800e+00` | **PASS** |
| V12 | XOR | `100` | `1010` | `1100` | `C=0 R=0110` | `C=0 R=0110` | `1.275e-06`, `1.963e-06`, `1.800e+00`, `1.800e+00`, `1.930e-06` | `C=0 R=0110` | `1.419e-06`, `1.406e-06`, `1.800e+00`, `1.800e+00`, `1.641e-06` | **PASS** |
| V13 | XOR | `100` | `1111` | `1111` | `C=0 R=0000` | `C=0 R=0000` | `1.215e-06`, `1.217e-06`, `6.778e-07`, `3.655e-07`, `1.213e-06` | `C=0 R=0000` | `1.400e-06`, `1.400e-06`, `1.401e-06`, `1.401e-06`, `1.400e-06` | **PASS** |
| V14 | XOR | `100` | `1010` | `0101` | `C=0 R=1111` | `C=0 R=1111` | `1.216e-06`, `1.800e+00`, `1.800e+00`, `1.800e+00`, `1.800e+00` | `C=0 R=1111` | `1.401e-06`, `1.800e+00`, `1.800e+00`, `1.800e+00`, `1.800e+00` | **PASS** |
| V15 | NOT | `101` | `1010` | `0000` | `C=0 R=0101` | `C=0 R=0101` | `1.106e-06`, `1.407e-06`, `1.800e+00`, `1.405e-06`, `1.800e+00` | `C=0 R=0101` | `1.472e-06`, `1.698e-06`, `1.800e+00`, `1.703e-06`, `1.800e+00` | **PASS** |
| V16 | NOT | `101` | `1010` | `1111` | `C=0 R=0101` | `C=0 R=0101` | `1.208e-06`, `1.216e-06`, `1.800e+00`, `1.216e-06`, `1.800e+00` | `C=0 R=0101` | `1.414e-06`, `1.400e-06`, `1.800e+00`, `1.400e-06`, `1.800e+00` | **PASS** |
| V17 | NOT | `101` | `0000` | `1010` | `C=0 R=1111` | `C=0 R=1111` | `1.216e-06`, `1.800e+00`, `1.800e+00`, `1.800e+00`, `1.800e+00` | `C=0 R=1111` | `1.400e-06`, `1.800e+00`, `1.800e+00`, `1.800e+00`, `1.800e+00` | **PASS** |
| V18 | SHL | `110` | `0101` | `0000` | `C=0 R=1010` | `C=0 R=1010` | `1.214e-06`, `1.800e+00`, `2.835e-07`, `1.800e+00`, `2.822e-07` | `C=0 R=1010` | `1.399e-06`, `1.800e+00`, `1.272e-06`, `1.800e+00`, `1.047e-06` | **PASS** |
| V19 | SHL | `110` | `1000` | `1111` | `C=0 R=0000` | `C=0 R=0000` | `1.015e-06`, `1.041e-06`, `1.226e-06`, `1.042e-06`, `1.227e-06` | `C=0 R=0000` | `1.429e-06`, `1.611e-06`, `1.400e-06`, `1.509e-06`, `1.401e-06` | **PASS** |
| V20 | SHL | `110` | `1111` | `1111` | `C=0 R=1110` | `C=0 R=1110` | `1.216e-06`, `1.800e+00`, `1.800e+00`, `1.800e+00`, `1.221e-06` | `C=0 R=1110` | `1.400e-06`, `1.800e+00`, `1.800e+00`, `1.800e+00`, `1.400e-06` | **PASS** |
| V21 | SHR | `111` | `1010` | `0000` | `C=0 R=0101` | `C=0 R=0101` | `1.220e-06`, `1.963e-06`, `1.800e+00`, `1.005e-06`, `1.800e+00` | `C=0 R=0101` | `1.400e-06`, `1.985e-06`, `1.800e+00`, `1.975e-06`, `1.800e+00` | **PASS** |
| V22 | SHR | `111` | `0001` | `1111` | `C=0 R=0000` | `C=0 R=0000` | `1.216e-06`, `1.225e-06`, `1.128e-06`, `1.224e-06`, `1.124e-06` | `C=0 R=0000` | `1.543e-06`, `1.400e-06`, `1.544e-06`, `1.400e-06`, `1.817e-06` | **PASS** |
| V23 | SHR | `111` | `1111` | `1111` | `C=0 R=0111` | `C=0 R=0111` | `1.239e-06`, `1.220e-06`, `1.800e+00`, `1.800e+00`, `1.800e+00` | `C=0 R=0111` | `1.495e-06`, `1.401e-06`, `1.800e+00`, `1.800e+00`, `1.800e+00` | **PASS** |

## 5. T72 — Tổng hợp tham khảo Yosys + `sky130_fd_sc_hd`, GLS 2048 vector & đối chiếu Full-Custom
- **Tổng hợp Yosys 0.64 (`rtl/synth/synth_alu4.ys`):** `YOSYS_EXIT=0`; netlist `rtl/synth/alu4_synth_sky130.v` (`7534` bytes) gồm **`66` standard cells** thuộc **`26` loại** (`0` cell chưa map); tổng diện tích cell pre-P&R theo `.lib` = **`401.635200` µm²** (Yosys `stat -liberty`: `401.6352` µm²).
- **Mô phỏng Gate-Level vét cạn (`GLS`):** `GLS_IVERILOG_EXIT=0`, `GLS_VVP_EXIT=0`, `VERIFY_GLS_EXIT=0`; `GLS vs RTL = 2048/2048 (10240/10240 bits = 100.00%)`; `GLS vs Golden = 2048/2048 (10240/10240 bits = 100.00%)`.
- **Đếm MOSFET trực tiếp từ PDK `.spice` & `.cdl`:** **`460` MOSFET** (`229N + 231P`, khớp `26/26` loại cell giữa `.spice` và `.cdl`), đối chiếu tham khảo với **`488` MOSFET** (`244N + 244P`) của thiết kế full-custom `top_alu4` *(chi tiết 26 loại cell xem `rtl/results/t72_synth_vs_custom.md` §3)*.

### 5.1. Bảng so sánh tham khảo Yosys Standard-Cell vs Full-Custom `top_alu4`
| Tiêu chí | Yosys + `sky130_fd_sc_hd` (Tham khảo, pre-P&R) | Full-Custom `top_alu4` (Thiết kế chính thức T38/T41) | Chênh lệch / Ghi chú nguồn |
|---|---|---|---|
| Phương pháp thiết kế | Tổng hợp logic tự động từ `rtl/src/alu4_rtl.v` (Yosys 0.64 + ABC) | Thủ công từ mức transistor → cell → slice → top (Xschem/Magic/Netgen) | RTL là mô hình kiểm chứng ngược (`T70`) |
| Số cell tiêu chuẩn / khối | `66` standard cells (`26` loại) | `10` subcell top (`4× slice_alu1b`, `4× inv`, `1× nor2`, `1× nand2`; phẳng `64` cell cơ bản) | Nguồn: `alu4_synth_sky130.v` vs `top_alu4_lvs.rpt` |
| Tổng số MOSFET | **`460` MOSFET** (`229N + 231P`) | **`488` MOSFET** (`244N + 244P`) | Bản Yosys ít hơn `5.7%` về số lượng (`460` vs `488`); nguồn: `.spice`/`.cdl` PDK vs `top_alu4_lay.spice` |
| Diện tích (µm²) | **`401.635` µm²** *(chỉ tổng `area` của 66 cell trong `.lib`, **chưa gồm** dây nối, tap/welltap, decap, filler, vòng nguồn & hệ số chiếm chỗ P&R)* | **`5350.350` µm²** tổng chip (`53.000 × 100.950` µm); vùng lõi **`4684.400` µm²** (`49.000 × 95.600` µm) *(layout thực tế đã P&R, 4 lớp kim loại)* | **Không so trực tiếp 1:1** giữa pre-P&R cell area và post-P&R GDSII area; nguồn: `stat -liberty` vs `RR_T38.md` |
| Mức xác minh vật lý | Chỉ xác minh logic Gate-Level 0-delay/unit-delay (`GLS`) | Đã qua **DRC = 0** (Magic `drc(full)`), **LVS match uniquely** (5 cấp), **RCX PEX + góc `tt/ss/ff`** (`T40–T53`) | Chỉ bản full-custom có dữ liệu layout & ký sinh thật |

### Ghi chú kỹ thuật về so sánh tham khảo
1. **Vì sao số transistor bản Yosys ít hơn (`460` vs `488`):** Kiến trúc full-custom dùng topology cố định theo `slice_alu1b` (dùng 6× `cell_mux2` transmission-gate và 1× `cell_fa` 44T trên mỗi bit) tối ưu tính mô-đun đều đặn và tự động hóa phân cấp; trong khi Yosys/ABC tối ưu trực tiếp bảng chân trị phẳng của 8 opcode thành các cổng phức hợp (AOI/OAI, `maj3`, `xnor2`) nên rút gọn số transistor logic tổ hợp.
2. **Lưu ý về các cell `lpflow_*`:** Script tổng hợp dùng thẳng `read_liberty -lib` theo quy chuẩn lệnh chuẩn không khai báo danh sách `dont_use`, do đó ABC đã chọn 1× `sky130_fd_sc_hd__lpflow_inputiso1p_1` và 4× `sky130_fd_sc_hd__lpflow_isobufsrc_1` để tối ưu hàm mục tiêu. Với luồng ASIC băng tape-out thực thụ (OpenLane/LibreLane), các cell cô lập nguồn `lpflow_*` thường bị đưa vào `dont_use` nếu không thiết kế miền nguồn rời.
3. **Vì sao diện tích không so thẳng:** `401.635 µm²` là tổng diện tích hình học của riêng 66 standard cell trước Place & Route (density thực tế thường chỉ đạt 40–60%, chưa kể welltap/decap/filler và hành lang định tuyến), còn `5350.350 µm²` (`4684.400 µm²` core) của `top_alu4` là toàn bộ diện tích chip hoàn chỉnh sau định tuyến `metal1..metal4`, lưới `VDD`/`GND` và 18 pin ngoại vi.

## 6. Danh mục tài liệu tham chiếu phần RTL
1. **Container & bộ công cụ EDA nguồn mở (`IIC-OSIC-TOOLS` 2026.04):** [hpretl/iic-osic-tools](https://github.com/iic-osic-tools/iic-osic-tools) (cài đặt sẵn `Icarus Verilog 14.0`, `Verilator 5.046`, `Yosys 0.64`, PDK `sky130A`).
2. **Icarus Verilog (`iverilog`, `vvp`):** [iverilog(1) — Ubuntu Manpages](https://manpages.ubuntu.com/manpages/tenacious/man1/iverilog.1.html).
3. **Luồng tổng hợp logic Yosys + Technology Mapping với thư viện `.lib`:** [Yosys Open SYnthesis Suite](https://yosyshq.net/yosys/), [Technology Mapping — ChipVerify](https://chipverify.com/rtl-synthesis/technology-mapping), [Yosys Logic Synthesis](https://blinknbuild.in/courses/asic-vlsi-flow/vol02-yosys-synthesis.html).
4. **Thư viện chuẩn cell SkyWater SKY130 HD (`sky130_fd_sc_hd`):** [SkyWater SKY130 PDK](https://skywater-pdk.readthedocs.io/en/main/) và các file gốc trong container (`/foss/pdks/sky130A/libs.ref/sky130_fd_sc_hd/lib/sky130_fd_sc_hd__tt_025C_1v80.lib`, `/foss/pdks/sky130A/libs.ref/sky130_fd_sc_hd/verilog/sky130_fd_sc_hd.v`, `/foss/pdks/sky130A/libs.ref/sky130_fd_sc_hd/spice/sky130_fd_sc_hd.spice`, `/foss/pdks/sky130A/libs.ref/sky130_fd_sc_hd/cdl/sky130_fd_sc_hd.cdl`).
