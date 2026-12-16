# TỔNG HỢP BÁO CÁO & LOG XÁC MINH DRC / LVS (8 KHỐI PHÂN CẤP 5 CẤP)

Thư mục này gom toàn bộ **8 báo cáo DRC (`Magic 8.3.636`)**, **8 báo cáo LVS (`Netgen 1.5.318`)** và **10 file log chạy thật** thành bản sao trực tiếp trong `defense/` để mở trình bày nhanh (đọc trực tiếp trên VS Code hoặc GitHub Web).

---

## 1. Bảng tổng hợp mở nhanh (đọc tự động qua `scripts/plot_common.py` từ `.mag`, `_lay.spice`, `_drc.rpt`, `_lvs.rpt` gốc)

| Khối | Cấp | Kích thước (`W × H`) | MOSFET | Pins | DRC | Kết quả Netgen LVS | Mở nhanh |
|---|---|---:|---:|---:|---|---|---|
| `cell_inv` | Cấp 1 (Leaf) | `2.000 × 3.600 µm` | `2T (1P+1N)` | `4` | `0` (`drc(full)`) | `Circuits match uniquely.` | [DRC](01_drc_reports/cell_inv_drc.rpt) · [LVS](02_lvs_reports/cell_inv_lvs.rpt) · [T31_cell_inv.log](03_logs_thuc_thi/T31_cell_inv.log) |
| `cell_nand2` | Cấp 1 (Leaf) | `3.000 × 3.600 µm` | `4T (2P+2N)` | `5` | `0` (`drc(full)`) | `Circuits match uniquely.` | [DRC](01_drc_reports/cell_nand2_drc.rpt) · [LVS](02_lvs_reports/cell_nand2_lvs.rpt) · [T32_cell_nand2.log](03_logs_thuc_thi/T32_cell_nand2.log) |
| `cell_nor2` | Cấp 1 (Leaf) | `3.000 × 3.600 µm` | `4T (2P+2N)` | `5` | `0` (`drc(full)`) | `Circuits match uniquely.` | [DRC](01_drc_reports/cell_nor2_drc.rpt) · [LVS](02_lvs_reports/cell_nor2_lvs.rpt) · [T33_cell_nor2.log](03_logs_thuc_thi/T33_cell_nor2.log) |
| `cell_mux2` | Cấp 1 (Leaf) | `4.900 × 3.600 µm` | `4T (2P+2N)` | `7` | `0` (`drc(full)`) | `Circuits match uniquely.` | [DRC](01_drc_reports/cell_mux2_drc.rpt) · [LVS](02_lvs_reports/cell_mux2_lvs.rpt) · [T35_cell_mux2.log](03_logs_thuc_thi/T35_cell_mux2.log) |
| `cell_xor2` | Cấp 2 | `12.000 × 3.600 µm` | `16T (8P+8N)` | `5` | `0` (`drc(full)`) | `Circuits match uniquely.` | [DRC](01_drc_reports/cell_xor2_drc.rpt) · [LVS](02_lvs_reports/cell_xor2_lvs.rpt) · [T34_cell_xor2.log](03_logs_thuc_thi/T34_cell_xor2.log) |
| `cell_fa` | Cấp 3 | `33.000 × 3.600 µm` | `44T (22P+22N)` | `7` | `0` (`drc(full)`) | `Circuits match uniquely.` | [DRC](01_drc_reports/cell_fa_drc.rpt) · [LVS](02_lvs_reports/cell_fa_lvs.rpt) · [T36_cell_fa.log](03_logs_thuc_thi/T36_cell_fa.log) |
| `slice_alu1b` | Cấp 4 (Slice) | `49.000 × 18.950 µm` | `118T (59P+59N)` | `15` | `0` (`drc(full)`) | `Circuits match uniquely.` | [DRC](01_drc_reports/slice_alu1b_drc.rpt) · [LVS](02_lvs_reports/slice_alu1b_lvs.rpt) · [T37_slice_alu1b.log](03_logs_thuc_thi/T37_slice_alu1b.log) |
| `top_alu4` | Cấp 5 (Top) | `53.000 × 100.950 µm` | `488T (244P+244N)` | `18` | `0` (`drc(full)`) | `Circuits match uniquely.` | [DRC](01_drc_reports/top_alu4_drc.rpt) · [LVS](02_lvs_reports/top_alu4_lvs.rpt) · [T38_top_alu4.log](03_logs_thuc_thi/T38_top_alu4.log) |

---

## 2. Log Sign-off chính thức toàn chip `top_alu4` (mở trình bày trước tiên)

| Mốc | Nội dung xác minh | Kết quả đo thực tế | File mở nhanh |
|---|---|---|---|
| **T40 (DRC Top + GDSII)** | `Magic 8.3 rev 636`, `drc(full)` + `drc euclidean on` + xuất GDSII 8 cell | `Total DRC errors found: 0`, `RUN_DRC_EXIT: 0`, `MAGIC_BATCH_EXIT: 0`, `top_alu4.gds` = `82166` B (`0` lỗi offgrid/CIF), `EXT_FILES_REMAINING: 0` | [T40_drc_top.log](03_logs_thuc_thi/T40_drc_top.log) · [top_alu4_drc.rpt](01_drc_reports/top_alu4_drc.rpt) |
| **T41 (LVS Top 5 cấp)** | `Netgen 1.5.318` đối chiếu `top_alu4_lay.spice` vs `top_alu4_sch.spice` + đếm MOSFET phẳng | `Final result: Circuits match uniquely.` trên đủ 5 cấp (8 cell), đủ 18 pins, khớp `488 MOSFET` (`244P + 244N`), `LVS_EXIT: 0`, `COUNT_EXIT: 0` | [T41_lvs_top.log](03_logs_thuc_thi/T41_lvs_top.log) · [top_alu4_lvs.rpt](02_lvs_reports/top_alu4_lvs.rpt) |

### Mã kiểm chứng toàn vẹn (SHA-256 từ log T40/T41)
- `layout/top/top_alu4.mag`: `cc425d4af614d1dcc00ec43eb9d18de24e8cc67695ad1e6ee19b3e21e02a2362`
- `layout/top/top_alu4.gds`: `922315f1d07669ee1a061d9aff324af7cf8e1b700d6bbca97d4d1d9dfc795ba1` (`82166` bytes)
- `verification/lvs/top_alu4_lvs.rpt`: `7ce36106bb7cc427d8538fab73ba4e443e690d0e52a43066725fa0a7c735d2f4`

---

## 3. Cấu trúc thư mục này
- `01_drc_reports/` — 8 báo cáo kết quả Magic DRC (`cell_inv` → `top_alu4`)
- `02_lvs_reports/` — 8 báo cáo chi tiết Netgen LVS (`cell_inv` → `top_alu4`)
- `03_logs_thuc_thi/` — 10 file log terminal đầy đủ (`T31..T38`, `T40_drc_top.log`, `T41_lvs_top.log`)

## 4. Lệnh chạy lại trực tiếp (Live Demo khi giảng viên yêu cầu)
```bash
# Chạy lại DRC + LVS toàn chip top_alu4
./scripts/run_drc_lvs.sh top_alu4

# Chỉ chạy DRC hoặc chỉ chạy LVS cho từng khối bất kỳ
./scripts/run_drc_lvs.sh top_alu4 --drc-only
./scripts/run_drc_lvs.sh top_alu4 --lvs-only
./scripts/run_drc_lvs.sh slice_alu1b
```
