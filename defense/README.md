# BỘ TÀI LIỆU TRÌNH BÀY & BẢO VỆ ĐỒ ÁN — ALU 4-BIT FULL-CUSTOM (`sky130A`)

Toàn bộ các file trong thư mục `defense/` đều là **bản sao thật (đọc trực tiếp trên GitHub Web)** được đồng bộ từ các file gốc đã nghiệm thu (`pass-T61`).

## Mục lục mở nhanh
| STT | Tài liệu | Nội dung chính |
|---|---|---|
| **00** | **[00_KICH_BAN_BAO_VE_7_BUOC.md](00_KICH_BAN_BAO_VE_7_BUOC.md)** | **BẮT ĐẦU TỪ ĐÂY:** Bản đồ 7 yêu cầu đề bài, kịch bản nói 4 phút, giải thích từng dòng 3 file TB cốt lõi & 5 lệnh demo nhanh |
| 01 | [01_BAO_CAO_CUOI_KY.md](01_BAO_CAO_CUOI_KY.md) | Báo cáo kỹ thuật cuối kỳ đầy đủ 7 chương + 13 hình ảnh minh họa |
| 02 | [02_HOI_DAP_BO_PHAP_MA_TRANG.md](02_HOI_DAP_BO_PHAP_MA_TRANG.md) | Hỏi-đáp tủ: bảng chân trị, testbench, layer, DRC, `2T→488T`, Datapath, Euler `A-C-D-B`, `TT/SS/FF`, Logical Effort |
| 03 | [03_GOI_SO_LIEU_T60.md](03_GOI_SO_LIEU_T60.md) | Gói dữ liệu báo cáo chuẩn hóa (đối chiếu 100% từ log gốc T00–T73) |
| 04 | [04_LENH_KIEM_TRA.md](04_LENH_KIEM_TRA.md) | Toàn bộ lệnh kiểm tra mô phỏng, DRC/LVS, layout GUI và bảng số liệu chốt |
| 05 | [05_BANG_CORNERS_T53.csv](05_BANG_CORNERS_T53.csv) | Bảng 6 trường hợp `Pre/Post × ff/tt/ss` (`tpd`, `fmax`, `p_stat`, `p_avg`, `pdp`) |
| 06 | [06_DRC_TOP.rpt](06_DRC_TOP.rpt) | Báo cáo Sign-off DRC toàn chip `top_alu4` (`0 errors`, `drc(full)`) |
| 07 | [07_LVS_TOP.rpt](07_LVS_TOP.rpt) | Báo cáo Sign-off Netgen LVS 5 cấp phân cấp (`Circuits match uniquely.`, 18 pins) |
| 08 | [08_ANH_TRINH_CHIEU/](08_ANH_TRINH_CHIEU) | Đủ 13 hình ảnh layout cell/slice/top, waveform & biểu đồ phân tích đánh số `01..13` |
| 09 | [09_TESTBENCHES/](09_TESTBENCHES) | Toàn bộ 26 file testbench SPICE (Pre/Post/Corners) & RTL/GLS Verilog |
| 10 | [10_LOGS_DRC_LVS/](10_LOGS_DRC_LVS/README.md) | Tổng hợp đủ 8 báo cáo DRC, 8 báo cáo LVS & 10 file log chạy thật (`T31–T38`, `T40`, `T41`) |
| 11 | [11_LY_THUYET_CO_SO_CMOS.md](11_LY_THUYET_CO_SO_CMOS.md) | Sổ tay lý thuyết cơ sở CMOS: BJT vs CMOS, van nước ON/OFF, điện áp `1.8V/0V`, nạp/xả tụ trên wave, dòng rò `µV` & `PWL/PULSE` |
