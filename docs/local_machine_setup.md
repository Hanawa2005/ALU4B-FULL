# Mở Xschem trên máy này bằng image local 2026.02

`scripts/run_eda.sh` của repo dùng image khóa 2026.04 (`sha256:2a37a0e0…`). Image này không có trên máy hiện tại, nên Docker báo `No such image`. Image local 2026.02 (`sha256:4c2b9836…`) đã được người dùng cho phép dùng để kiểm tra bổ sung và hiện có sẵn.

Từ thư mục `/home/minhtri/Bai_tap/VLSI_ck/ALU4_t` chạy:

```bash
./scripts/local_eda.sh --gui 'xschem --rcfile "$PDKPATH/libs.tech/xschem/xschemrc" schematic/top/top_alu4.sch'
```

Từ thư mục `scripts/`, dùng `./local_eda.sh --gui 'xschem --rcfile "$PDKPATH/libs.tech/xschem/xschemrc" schematic/top/top_alu4.sch'`. Cửa sổ Xschem cần `DISPLAY` và WSLg/X11 hoạt động. Đóng cửa sổ Xschem để kết thúc container.

Wrapper riêng `scripts/local_eda.sh` giữ cùng cách mount project và thiết lập SKY130A như wrapper gốc, chỉ đổi ID image. `scripts/run_eda.sh` và `DECISIONS.md` vẫn giữ môi trường 2026.04 đã khóa. Kết quả chạy với 2026.02 cần ghi rõ là kiểm tra trên môi trường khác.

T916 đã xác minh trong image local: `xschem` tại `/foss/tools/bin/xschem`, file PDK `xschemrc` và `schematic/top/top_alu4.sch` tồn tại. Lượt thử GUI khởi chạy tiến trình Xschem trong container; container thử nghiệm đã được đóng sau đó. Xem `reports/RR_T916.md`.
