# Mở Xschem trên máy này bằng image local 2026.02

Image khóa 2026.04 (`sha256:2a37a0e0…`) không có trên máy hiện tại. Theo chấp thuận của người dùng, `scripts/run_eda.sh` nay ưu tiên image gốc nếu có; nếu thiếu thì dùng image local 2026.02 đúng ID (`sha256:4c2b9836…`). Script in image được chọn ra terminal và giữ `--pull=never`.

Từ thư mục `/home/minhtri/Bai_tap/VLSI_ck/ALU4_t` chạy:

```bash
./scripts/run_eda.sh --gui 'xschem --rcfile "$PDKPATH/libs.tech/xschem/xschemrc" schematic/top/top_alu4.sch'
```

Từ thư mục `scripts/`, dùng `./run_eda.sh --gui 'xschem --rcfile "$PDKPATH/libs.tech/xschem/xschemrc" schematic/top/top_alu4.sch'`. Cửa sổ Xschem cần `DISPLAY` và WSLg/X11 hoạt động. Đóng cửa sổ Xschem để kết thúc container. Các lệnh Magic `-d X11` trong `docs/verification_commands.md` dùng cùng wrapper.

`scripts/local_eda.sh` vẫn là lối gọi image local trực tiếp. `scripts/run_eda.sh` giữ image 2026.04 là ưu tiên và dùng 2026.02 nếu image gốc vắng; lịch sử chấp thuận ghi trong `DECISIONS.md`. Kết quả chạy với 2026.02 cần ghi rõ là kiểm tra trên môi trường khác.

T916 đã xác minh trong image local: `xschem` tại `/foss/tools/bin/xschem`, file PDK `xschemrc` và `schematic/top/top_alu4.sch` tồn tại. Lượt thử GUI khởi chạy tiến trình Xschem trong container; container thử nghiệm đã được đóng sau đó. Xem `reports/RR_T916.md`.
