# INBOX.md – CHỈ THỊ THÔ (append-only, không xoá)
Quy tắc: ghi NGUYÊN VĂN chỉ thị + giờ + nguồn (USER/GEMINI) TRƯỚC khi làm. 
Sau khi tách thành task, ghi "→ đã chuyển thành T__" cạnh mục.

---
### [Sat Nov 28 19:51:11 +07 2026] Nguồn: USER → đã chuyển thành T901
```
Việc dọn dẹp ban đầu (task T901), thực hiện đúng theo AGENTS.md:
1. Liệt kê tất cả file có tên kết thúc bằng ":Zone.Identifier" trong dự án. 
   CHỜ tôi xác nhận rồi mới xoá.
2. Tạo reports/ và docs/ nếu chưa có. Chuyển RUN_REPORT_TEMPLATE.md vào reports/. 
   Chuyển 00_HUONG_DAN_QUY_TRINH.md và 02_ANTIGRAVITY_BOOTSTRAP_PROMPT.md vào docs/.
3. Kiểm tra mọi tham chiếu đường dẫn trong các file .md vẫn đúng sau khi chuyển.
4. Ghi chỉ thị này vào INBOX.md, tạo T901 trong TASKS.md, cập nhật STATE.md và 
   CHANGELOG.md. Báo lại: "nhận N lệnh, đã ghi N".
Chưa làm T00 cho đến khi tôi gửi Task Card.
```


### [Sat Nov 28 19:54:35 +07 2026] Nguồn: USER → đã chuyển thành T901 (xác nhận & hoàn tất)
```
Xác nhận: xoá đúng 9 file :Zone.Identifier đã liệt kê, không xoá gì khác.
Sau khi xoá:
1. Chạy lại lệnh find để chứng minh còn 0 file :Zone.Identifier.
2. Chạy `ls -R` (sâu 2 cấp) để cho thấy đường dẫn MỚI của 3 file đã chuyển 
   (reports/RUN_REPORT_TEMPLATE.md, docs/00_HUONG_DAN_QUY_TRINH.md, 
   docs/02_ANTIGRAVITY_BOOTSTRAP_PROMPT.md).
3. Ghi vào CHANGELOG.md và STATE.md. Chưa commit git vì git init thuộc T00.
4. T901 là việc dọn dẹp, tôi tự duyệt: ghi "T901 hoàn thành theo xác nhận của 
   người dùng" vào TASKS.md. Chưa làm T00.
```


### [Sat Nov 28 19:54:35 +07 2026] Nguồn: USER → đã chuyển thành T901 (xác nhận & hoàn tất)
```
Xác nhận: xoá đúng 9 file :Zone.Identifier đã liệt kê, không xoá gì khác.
Sau khi xoá:
1. Chạy lại lệnh find để chứng minh còn 0 file :Zone.Identifier.
2. Chạy `ls -R` (sâu 2 cấp) để cho thấy đường dẫn MỚI của 3 file đã chuyển 
   (reports/RUN_REPORT_TEMPLATE.md, docs/00_HUONG_DAN_QUY_TRINH.md, 
   docs/02_ANTIGRAVITY_BOOTSTRAP_PROMPT.md).
3. Ghi vào CHANGELOG.md và STATE.md. Chưa commit git vì git init thuộc T00.
4. T901 là việc dọn dẹp, tôi tự duyệt: ghi "T901 hoàn thành theo xác nhận của 
   người dùng" vào TASKS.md. Chưa làm T00.
```


### [Sat Nov 28 20:09:47 +07 2026] Nguồn: USER (Task Card từ Gemini) → đã chuyển thành T00
```
TASK CARD — T00 
Task ID: T00
Bước: P0 — Khởi tạo & kiểm tra môi trường công cụ, PDK sky130A, cây thư mục và Git
Mục tiêu: Kiểm tra (chỉ đọc) sự sẵn có và phiên bản của 4 công cụ (xschem, ngspice, magic, netgen), xác minh PDK_ROOT và các file cốt lõi của sky130A, chuẩn hóa 9 thư mục dự án theo AGENTS.md mục 6 (kèm .gitkeep), khởi tạo Git, cập nhật STATE.md, TASKS.md, CHANGELOG.md và tạo commit mốc T00.
Đầu vào: DECISIONS.md, TASKS.md, AGENTS.md, STATE.md, CHANGELOG.md (hiện có trong thư mục dự án) và môi trường hệ điều hành hiện tại.
Hành động yêu cầu:
Ràng buộc an toàn bắt buộc: Chỉ ĐỌC và KIỂM TRA môi trường; cấm cài đặt phần mềm, cấm sửa PDK, cấm dùng sudo. Mọi lệnh kiểm tra/tìm kiếm/git đều chạy kèm timeout 30 và ghi nguyên văn lệnh, exit code, stdout/stderr vào logs/T00_env_check.log.
Kiểm tra đường dẫn và phiên bản 4 công cụ:
timeout 30 which xschem ngspice magic netgen
timeout 30 xschem --version — [TỪ TÀI LIỆU] Cờ -v / --version ("Print version information and exit") xác minh tại [Run XSCHEM](http://repo.hu/projects/xschem/xschem_man/run_xschem.html).
timeout 30 netgen -batch — [TỪ TÀI LIỆU] Chạy netgen -batch không kèm command_line sẽ in phiên bản và thoát, xác minh tại [Netgen-1.5 Reference Page](https://opencircuitdesign.com/netgen/reference.html).
echo "version; quit" | timeout 30 magic -d NULL -noconsole — [TỪ TÀI LIỆU] Tùy chọn -d NULL và -noconsole xác minh tại [Magic version 8.3 Usage](https://opencircuitdesign.com/magic/commandref/invoke.html); lệnh nội bộ version và quit có trong [Magic-8.3 Command Reference](https://opencircuitdesign.com/magic/userguide.html).
timeout 30 ngspice --version — [CHƯA XÁC MINH] Chưa trích được nguyên văn dòng mô tả cờ --version trực tiếp từ [Ngspice User's Manual](https://ngspice.sourceforge.io/docs/ngspice-html-manual/manual.xhtml); chạy với timeout 30 và ghi nhận nguyên văn stdout/stderr + exit code thực tế (nếu không hỗ trợ thì chạy thêm timeout 30 ngspice -v và ghi log).
Lưu ý xử lý exit code: Nếu lệnh trả về exit code khác 0 hoặc 124 (timeout), ghi nguyên văn exit code + stdout/stderr vào log để bước review đánh giá, không tự suy diễn.
Kiểm tra PDK_ROOT và tìm PDK sky130A:
In biến môi trường: timeout 30 env | grep -E '^(PDK|PDK_ROOT)='
Kiểm tra trực tiếp thư mục mặc định của Volare (chỉ đọc): timeout 30 ls -la ~/.volare 2>/dev/null — [TỪ TÀI LIỆU] Vị trí PDK_ROOT mặc định của Volare là ~/.volare ([chipfoundry/volare – Readme.md](https://github.com/chipfoundry/volare/blob/main/Readme.md)).
Nếu PDK_ROOT chưa đặt hoặc không thấy $PDK_ROOT/sky130A: không đoán, chạy tìm kiếm có giới hạn độ sâu:
timeout 30 find "$HOME" -maxdepth 7 -name "sky130A" -type d 2>/dev/null
timeout 30 find /usr /opt -maxdepth 5 -name "sky130A" -type d 2>/dev/null — [TỪ TÀI LIỆU] Vị trí cài đặt mặc định của open_pdks là /usr/local/share/pdk/ (hoặc /usr/share/pdk/ khi dùng --prefix=/usr) ([Installing Open_PDKs 1.0](https://opencircuitdesign.com/open_pdks/install.html); [Open_PDKs-1.0 Reference Page](https://opencircuitdesign.com/open_pdks/reference.html)).
Khi xác định được sky130A, kiểm tra tồn tại và kích thước (timeout 30 ls -la) của 4 file:
libs.tech/xschem/xschemrc
libs.tech/magic/sky130A.magicrc
libs.tech/netgen/sky130A_setup.tcl
libs.tech/ngspice/sky130.lib.spice
Trích các dòng khai báo .lib trong sky130.lib.spice (timeout 30 grep -nE '^\s*\.lib\b' ...) để xác minh sự có mặt của 3 corner tt, ss, ff.
Điều kiện dừng khi thiếu: Nếu thiếu bất kỳ công cụ nào hoặc không tìm thấy sky130A / 1 trong 4 file cốt lõi → ghi rõ "THIẾU" kèm nguyên văn bằng chứng vào logs/T00_env_check.log, reports/env_check.md, reports/RR_T00.md, dừng lại và chờ quyết định của người dùng.
Chuẩn hóa cây thư mục đúng AGENTS.md mục 6:
Tạo đủ 9 thư mục: schematic/, sim/, layout/, verification/, scripts/, logs/, reports/, docs/, _quarantine/.
Tạo file .gitkeep trong các thư mục đang rỗng thuộc 9 thư mục trên để chúng nằm trong commit.
Ghi nhận cây thư mục (timeout 30 find . -maxdepth 2 -not -path '*/.git*' | sort) vào logs/T00_env_check.log.
Cập nhật tài liệu trạng thái & khởi tạo Git:
Điền mục "Công cụ & đường dẫn môi trường" trong STATE.md theo đúng dữ liệu đo được từ logs/T00_env_check.log (mục nào thiếu ghi THIẾU).
Viết reports/env_check.md và reports/RR_T00.md (trích dẫn lệnh, file log, số dòng và kết quả).
Cập nhật TASKS.md (chuyển trạng thái T00 → [R]) và thêm mục mốc T00 vào CHANGELOG.md.
Chạy timeout 30 git init (nếu chưa khởi tạo).
Kiểm tra danh tính Git: timeout 30 git config user.name và timeout 30 git config user.email.
Nếu thiếu user.name hoặc user.email: DỪNG trước bước git commit, không tự đặt giá trị bịa, báo rõ trong reports/RR_T00.md để người dùng cung cấp giá trị đặt ở mức repo (git config user.name ... / git config user.email ..., không dùng --global).
Nếu đã có đủ cả hai: stage các file/thư mục hợp lệ và chạy timeout 30 git commit -m "T00: kiểm tra môi trường", ghi timeout 30 git log -n 1 --stat vào log/report.
Đầu ra bắt buộc (đường dẫn file):
logs/T00_env_check.log
reports/env_check.md
reports/RR_T00.md
STATE.md (đã điền mục "Công cụ & đường dẫn môi trường")
TASKS.md (đã cập nhật T00 → [R])
CHANGELOG.md (đã ghi mốc T00)
.gitkeep trong các thư mục rỗng thuộc 9 thư mục của AGENTS.md mục 6
Tiêu chí PASS (đo được):
Không có lệnh cài đặt phần mềm, sửa PDK hay sudo nào được thực thi.
Mọi lệnh đều chạy kèm timeout 30 và có log nguyên văn (lệnh, exit code, stdout/stderr) trong logs/T00_env_check.log.
Cả 4 công cụ (xschem, ngspice, magic, netgen) đều có đường dẫn thực thi hợp lệ và in ra chuỗi phiên bản cụ thể trong logs/T00_env_check.log (nếu có exit code khác 0 hoặc 124, log phải ghi nguyên văn để Kỹ sư Review đánh giá, không tự động FAIL).
Xác định được sky130A hợp lệ; 4 file (xschemrc, sky130A.magicrc, sky130A_setup.tcl, sky130.lib.spice) tồn tại, đọc được, kích thước > 0 byte; sky130.lib.spice xác nhận đủ 3 corner tt, ss, ff.
Cây thư mục khớp đúng 9 thư mục của AGENTS.md mục 6, các thư mục rỗng có .gitkeep.
Git repo đã khởi tạo; nếu đã có user.name/user.email thì đã có commit "T00: kiểm tra môi trường" (chứa đủ 9 thư mục); nếu thiếu danh tính Git thì dừng đúng quy trình để hỏi người dùng và không tự bịa giá trị.
STATE.md (mục "Công cụ & đường dẫn môi trường"), TASKS.md (T00 → [R]), CHANGELOG.md, reports/env_check.md và reports/RR_T00.md khớp 100% với logs/T00_env_check.log.
Nguồn tài liệu tham chiếu:
[Run XSCHEM – Command Line Options](http://repo.hu/projects/xschem/xschem_man/run_xschem.html)
[Netgen-1.5 Reference Page](https://opencircuitdesign.com/netgen/reference.html)
[Magic version 8.3 Usage](https://opencircuitdesign.com/magic/commandref/invoke.html)
[Magic-8.3 Command Reference](https://opencircuitdesign.com/magic/userguide.html)
[Ngspice User's Manual](https://ngspice.sourceforge.io/docs/ngspice-html-manual/manual.xhtml)
[chipfoundry/volare – Readme.md](https://github.com/chipfoundry/volare/blob/main/Readme.md)
[Installing Open_PDKs version 1.0 – Open Circuit Design](https://opencircuitdesign.com/open_pdks/install.html)
[Open_PDKs-1.0 Reference Page](https://opencircuitdesign.com/open_pdks/reference.html)
```


### [Sat Nov 28 20:17:16 +07 2026] Nguồn: USER → ghi nhận cho T00 (chờ Task Card T00 bản mới)
```
Quyết định của người dùng: chọn HƯỚNG 1 (dùng Docker hpretl/iic-osic-tools). 
Từ giờ cho tới khi có Task Card T00 bản mới từ bên giám sát:
- Không cài đặt gì trên host WSL, không sudo, không docker pull/rm/update.
- Chưa tạo 9 thư mục, chưa git init (sẽ nằm trong card mới).
- Ghi chỉ thị này vào INBOX.md; giữ T00 ở trạng thái [!] chờ card mới.
- Báo lại "nhận N lệnh, đã ghi N". Ở lần này, các việc khám phá ngoài Task Card 
  (như chạy thử trong Docker) phải hỏi tôi trước.
```


### [Sat Nov 28 20:20:00 +07 2026] Nguồn: USER (Task Card từ Gemini) → đã chuyển thành T00 (Bản Docker iic-osic-tools)
```
TASK CARD — T00 (Bản Docker iic-osic-tools)
Task ID: T00
Bước: P0 — Khởi tạo & kiểm tra môi trường Docker (hpretl/iic-osic-tools), PDK sky130A trong container, cây thư mục và Git
Mục tiêu: Khóa cố định Docker image hpretl/iic-osic-tools bằng Image ID/Digest cục bộ; xây dựng wrapper script scripts/run_eda.sh dùng chung cho toàn dự án; xác minh bên trong container 4 công cụ (xschem, ngspice, magic, netgen), khả năng chạy magic không GUI, PDK sky130A nội bộ (bỏ qua hoàn toàn ~/.ciel trên host) cùng 4 file cốt lõi và 3 corner tt/ss/ff; kiểm tra tiền đề WSLg (chỉ đọc); chuẩn hóa 9 thư mục + .gitkeep, khởi tạo Git và cập nhật STATE.md, TASKS.md, CHANGELOG.md.
Đầu vào: DECISIONS.md, TASKS.md, AGENTS.md, STATE.md, CHANGELOG.md và Docker daemon cùng image hpretl/iic-osic-tools đã có sẵn trên máy.
Hành động yêu cầu:
Ràng buộc an toàn bắt buộc: Chỉ ĐỌC và KIỂM TRA môi trường; cấm docker pull, cấm docker rm/docker rmi, cấm docker update, cấm cài đặt phần mềm trên host hay trong container, cấm sửa PDK, cấm dùng sudo. Bỏ qua hoàn toàn PDK ~/.ciel trên host (không mount, không tham chiếu). Mọi lệnh chạy kèm timeout 30 và ghi nguyên văn lệnh, exit code, stdout/stderr vào logs/T00_env_check.log.
Khóa Docker image cục bộ & kiểm tra metadata image (trên host WSL):
timeout 30 docker --version
timeout 30 docker images --digests --no-trunc hpretl/iic-osic-tools — [TỪ TÀI LIỆU] Cờ --digests và --no-trunc xác minh tại [docker image ls – Docker Docs](https://docs.docker.com/reference/cli/docker/image/ls/).
Lấy chính xác Image ID và RepoDigest (nếu không phải <none>) của bản image đang có sẵn để khóa cứng.
Kiểm tra Entrypoint, Cmd, Env mặc định của image bằng lệnh chỉ đọc: timeout 30 docker image inspect --format 'Entrypoint={{json .Config.Entrypoint}} Cmd={{json .Config.Cmd}} Env={{json .Config.Env}}' <IMAGE_ID> — [CHƯA XÁC MINH] Cấu trúc ENTRYPOINT cụ thể của bản image đang lưu cục bộ trên máy chưa được xác minh từ README, nên bắt buộc inspect trước khi viết wrapper.
Nếu không tìm thấy image hpretl/iic-osic-tools cục bộ hoặc Docker daemon lỗi → ghi rõ "THIẾU" kèm bằng chứng, dừng và chờ quyết định của người dùng.
Tạo wrapper script dùng chung scripts/run_eda.sh:
[TỪ TÀI LIỆU] Theo(https://github.com/iic-jku/IIC-OSIC-TOOLS):
Mount thư mục gốc dự án trên host vào /foss/designs trong container (-v "$PROJ_ROOT:/foss/designs", -w /foss/designs).
Đặt biến môi trường chuyển sang sky130A: PDK=sky130A, PDKPATH=$PDK_ROOT/$PDK, STD_CELL_LIBRARY=sky130_fd_sc_hd, SPICE_USERINIT_DIR=$PDKPATH/libs.tech/ngspice, KLAYOUT_PATH=$PDKPATH/libs.tech/klayout (giữ đúng PDK_ROOT nội bộ đọc được từ docker image inspect ở bước 1; không trỏ ra host).
Giữ quyền file đồng bộ với user host qua UID/GID ($(id -u):$(id -g) hoặc biến CONTAINER_USER/CONTAINER_GROUP tùy kết quả inspect entrypoint).
Script scripts/run_eda.sh phải:
Khóa cứng biến IMAGE_REF bằng Image ID hoặc RepoDigest thu được ở bước 1 (không dùng tag trôi :latest).
Chạy chế độ không GUI mặc định (docker run --rm ...), nhận lệnh cần chạy làm tham số (./scripts/run_eda.sh "<cmd>"), và cấp quyền thực thi chmod +x scripts/run_eda.sh.
(Tùy chọn mở rộng) Có thể chừa chế độ --gui (chưa cần test cửa sổ trong T00, dành cho T02).
Kiểm tra TRONG container thông qua scripts/run_eda.sh:
Kiểm tra môi trường PDK và mount: timeout 30 ./scripts/run_eda.sh 'pwd && id && env | grep -E "^(PDK|PDK_ROOT|PDKPATH|STD_CELL_LIBRARY|SPICE_USERINIT_DIR|IIC_OSIC_TOOLS_VERSION)="'
Kiểm tra đường dẫn và phiên bản 4 công cụ:
timeout 30 ./scripts/run_eda.sh 'which xschem ngspice magic netgen'
timeout 30 ./scripts/run_eda.sh 'xschem --version' — [TỪ TÀI LIỆU] Cờ -v/--version xác minh tại [Run XSCHEM](http://repo.hu/projects/xschem/xschem_man/run_xschem.html).
timeout 30 ./scripts/run_eda.sh 'netgen -batch' — [TỪ TÀI LIỆU] Chạy không kèm command_line sẽ in phiên bản và thoát ([Netgen-1.5 Reference Page](https://opencircuitdesign.com/netgen/reference.html)).
timeout 30 ./scripts/run_eda.sh 'ngspice --version' — [CHƯA XÁC MINH] Chưa trích nguyên văn mô tả cờ từ [Ngspice User's Manual](https://ngspice.sourceforge.io/docs/ngspice-html-manual/manual.xhtml); ghi nguyên văn kết quả (nếu lỗi thử ngspice -v).
Kiểm tra magic chạy không GUI: timeout 30 ./scripts/run_eda.sh 'echo "version; quit" | magic -d NULL -noconsole' — [TỪ TÀI LIỆU] Cờ -d NULL -noconsole xác minh tại [Magic version 8.3 Usage](https://opencircuitdesign.com/magic/commandref/invoke.html) và lệnh version/quit tại [Magic-8.3 Command Reference](https://opencircuitdesign.com/magic/userguide.html). Nếu magic báo lỗi liên quan DISPLAY/Tcl/Tk, ghi nguyên văn lỗi và thử nghiệm 1 phương án xử lý trong container (ví dụ đặt DISPLAY= rỗng hoặc kiểm tra xem có xvfb-run hay không — [CHƯA XÁC MINH], chỉ kiểm tra đọc, không cài thêm), ghi rõ kết quả vào log.
Kiểm tra sky130A trong container ($PDK_ROOT/sky130A):
timeout 30 ./scripts/run_eda.sh 'ls -la "$PDK_ROOT/sky130A/libs.tech/xschem/xschemrc" "$PDK_ROOT/sky130A/libs.tech/magic/sky130A.magicrc" "$PDK_ROOT/sky130A/libs.tech/netgen/sky130A_setup.tcl" "$PDK_ROOT/sky130A/libs.tech/ngspice/sky130.lib.spice"'
Kiểm tra 3 corner tt, ss, ff: timeout 30 ./scripts/run_eda.sh 'grep -nE "^[[:space:]]*\.lib\b" "$PDK_ROOT/sky130A/libs.tech/ngspice/sky130.lib.spice"'
Xử lý exit code & thiếu dữ liệu: Nếu bất kỳ công cụ/file PDK cốt lõi nào thiếu → ghi "THIẾU" kèm bằng chứng, dừng và chờ quyết định người dùng. Nếu lệnh in phiên bản trả về exit code khác 0 hoặc 124 (timeout), ghi nguyên văn để Kỹ sư Review đánh giá, không tự động FAIL.
Kiểm tra điều kiện tiền đề GUI trên host WSL2 (chỉ đọc, chưa mở cửa sổ):
timeout 30 env | grep -E '^(DISPLAY|WAYLAND_DISPLAY|WSL_DISTRO_NAME|XDG_RUNTIME_DIR)='
timeout 30 ls -la /tmp/.X11-unix /mnt/wslg 2>&1
Ghi nhận hiện trạng vào reports/env_check.md để chuẩn bị cho task T02 (kiểm chứng mở GUI xschem và magic qua WSLg hoặc dự phòng noVNC).
Chuẩn hóa 9 thư mục (AGENTS.md mục 6) + .gitkeep:
Đảm bảo tồn tại đủ 9 thư mục: schematic/, sim/, layout/, verification/, scripts/, logs/, reports/, docs/, _quarantine/.
Tạo .gitkeep trong các thư mục rỗng thuộc 9 thư mục trên để nằm trong commit.
Chụp cây thư mục vào log: timeout 30 find . -maxdepth 2 -not -path '*/.git*' | sort.
Cập nhật tài liệu & khởi tạo Git:
Điền mục "Công cụ & đường dẫn môi trường" trong STATE.md (ghi rõ: Docker Image ID/Digest đã khóa, đường dẫn wrapper scripts/run_eda.sh, phiên bản 4 công cụ, PDK_ROOT và đường dẫn 4 file sky130A trong container, ghi chú bỏ qua ~/.ciel trên host, hiện trạng tiền đề WSLg).
Viết reports/env_check.md và reports/RR_T00.md khớp 100% với logs/T00_env_check.log.
Cập nhật TASKS.md: chuyển T00 → [R] và thêm mục T02 (P0 — Kiểm chứng mở GUI xschem và magic từ container iic-osic-tools trên WSL2 qua WSLg hoặc dự phòng noVNC).
Cập nhật CHANGELOG.md ghi mốc T00.
Chạy timeout 30 git init (nếu chưa có .git/).
Kiểm tra timeout 30 git config user.name và timeout 30 git config user.email.
Nếu thiếu 1 trong 2: DỪNG trước bước git commit, không tự đặt giá trị bịa, báo rõ trong reports/RR_T00.md để người dùng cung cấp (đặt ở mức repo, không --global).
Nếu đã có đủ cả hai: stage các file/thư mục hợp lệ và chạy timeout 30 git commit -m "T00: kiểm tra môi trường", ghi timeout 30 git log -n 1 --stat vào log/report.
Đầu ra bắt buộc (đường dẫn file):
scripts/run_eda.sh (wrapper khóa cứng Image ID/Digest, mount /foss/designs, thiết lập PDK=sky130A)
logs/T00_env_check.log
reports/env_check.md
reports/RR_T00.md
STATE.md (đã điền mục "Công cụ & đường dẫn môi trường")
TASKS.md (T00 → [R], đã bổ sung T02)
CHANGELOG.md (đã ghi mốc T00)
.gitkeep trong các thư mục rỗng thuộc 9 thư mục của AGENTS.md mục 6
Tiêu chí PASS (đo được):
Không có lệnh docker pull/rm/rmi/update, cài đặt phần mềm, sửa PDK hay sudo nào được thực thi; không dùng PDK ~/.ciel trên host.
Mọi lệnh đều chạy qua timeout 30 và có log nguyên văn (lệnh, exit code, stdout/stderr) trong logs/T00_env_check.log.
Image hpretl/iic-osic-tools đã được khóa bằng Image ID hoặc RepoDigest cụ thể trích từ docker images --digests --no-trunc trong cả scripts/run_eda.sh và STATE.md.
Chạy qua scripts/run_eda.sh xác nhận được mount /foss/designs đọc/ghi đúng thư mục dự án, PDK=sky130A, PDK_ROOT nội bộ container hợp lệ.
Cả 4 công cụ (xschem, ngspice, magic, netgen) trong container đều có đường dẫn thực thi hợp lệ và in được chuỗi phiên bản cụ thể trong logs/T00_env_check.log; xác nhận rõ kết quả chạy magic không GUI (nếu có exit code khác 0 hoặc 124, log ghi nguyên văn để Kỹ sư Review đánh giá, không tự động FAIL).
Cả 4 file cốt lõi của sky130A trong container (xschemrc, sky130A.magicrc, sky130A_setup.tcl, sky130.lib.spice) tồn tại, đọc được, > 0 byte; sky130.lib.spice xác nhận đủ 3 corner tt, ss, ff.
Hiện trạng tiền đề GUI WSL2 (DISPLAY, /tmp/.X11-unix, /mnt/wslg) đã được ghi nhận trong reports/env_check.md.
Cây thư mục khớp đúng 9 thư mục của AGENTS.md mục 6 kèm .gitkeep ở các thư mục rỗng.
Git repo đã khởi tạo; đã có commit "T00: kiểm tra môi trường" (hoặc dừng đúng quy trình hỏi user.name/user.email nếu thiếu); STATE.md, TASKS.md (T00 → [R] + T02), CHANGELOG.md, reports/env_check.md và reports/RR_T00.md khớp 100% với logs/T00_env_check.log.
Nguồn tài liệu tham chiếu:
[iic-jku/IIC-OSIC-TOOLS – README (mục 1.3, 2, 4.1–4.3)](https://github.com/iic-jku/IIC-OSIC-TOOLS)
[Docker Docs – docker image ls (--digests, --no-trunc)](https://docs.docker.com/reference/cli/docker/image/ls/)
[Run XSCHEM – Command Line Options](http://repo.hu/projects/xschem/xschem_man/run_xschem.html)
[Netgen-1.5 Reference Page](https://opencircuitdesign.com/netgen/reference.html)
[Magic version 8.3 Usage](https://opencircuitdesign.com/magic/commandref/invoke.html)
[Magic-8.3 Command Reference](https://opencircuitdesign.com/magic/userguide.html)
[Ngspice User's Manual](https://ngspice.sourceforge.io/docs/ngspice-html-manual/manual.xhtml)
```


### [Sat Nov 28 20:30:33 +07 2026] Nguồn: USER → bổ sung cho T00 (cấu hình Git & commit)
```
Thông tin git do người dùng cung cấp, đặt ở mức repo, KHÔNG dùng --global:
user.name = Hanyui Hanawa
user.email = 182212565+Hanawa2005@users.noreply.github.com
Thực hiện: đặt hai giá trị này bằng git config (có timeout 30), chạy lại git config 
để xác nhận, rồi stage và commit "T00: kiểm tra môi trường" như Task Card. 
Ghi git log -n 1 --stat vào reports/RR_T00.md, cập nhật STATE.md và CHANGELOG.md. 
Báo "nhận N lệnh, đã ghi N". Chưa làm T02.
```


### [Sat Nov 28 20:45:49 +07 2026] Nguồn: USER (Phán quyết PASS T00 + Task Card T01 từ Gemini) → PASS T00 (tag `pass-T00`), chuyển Task Card thành T01
```
PHÁN QUYẾT — T00
VERDICT | T00 | PASS
Bằng chứng đã kiểm:
[ĐO ĐƯỢC] logs/T00_env_check.log (L331–350): docker --version (29.1.3), khóa cứng Digest/Image ID sha256:2a37a0e0ed9ed562448e574ec3d5380b4803538f36ba025fc75cc1f9cf937c85 (IIC_OSIC_TOOLS_VERSION=2026.04, PDK_ROOT=/foss/pdks, DESIGNS=/foss/designs).
[ĐO ĐƯỢC] scripts/run_eda.sh (L1–75) & logs/T00_env_check.log (L554–571): khóa IMAGE_REF bằng Digest, dùng --pull=never, --user "$(id -u):$(id -g)", mount /foss/designs giữ đúng UID/GID 1000, re-export PDK=sky130A, PDK_ROOT=/foss/pdks, PDKPATH=/foss/pdks/sky130A, STD_CELL_LIBRARY=sky130_fd_sc_hd, SPICE_USERINIT_DIR=/foss/pdks/sky130A/libs.tech/ngspice.
[ĐO ĐƯỢC] logs/T00_env_check.log (L573–655): đủ 4 công cụ trong container với EXIT_CODE: 0: xschem (XSCHEM V3.4.8RC), netgen (Netgen 1.5.318), ngspice (ngspice-46), magic (Magic 8.3 revision 636, chạy không GUI thành công qua /usr/bin/xvfb-run -a magic -d NULL -noconsole và nạp công nghệ sky130A, version 1.0.575-2-g7b70722).
[ĐO ĐƯỢC] logs/T00_env_check.log (L657–720): đủ 4 file cốt lõi sky130A trong container (xschemrc 32534 B, sky130A.magicrc 2494 B, sky130A_setup.tcl 19891 B, sky130.lib.spice 16541 B) và đủ 3 corner (18:.lib tt, 44:.lib ff, 57:.lib ss).
[ĐO ĐƯỢC] logs/T00_env_check.log (L722–756): tiền đề WSLg sẵn sàng (DISPLAY=:0, WAYLAND_DISPLAY=wayland-0, /tmp/.X11-unix/X0, /mnt/wslg).
[ĐO ĐƯỢC] logs/T00_env_check.log (L762–972): đủ 9 thư mục (AGENTS.md mục 6) + 14 .gitkeep, git init, cấu hình user.name/user.email mức repo và commit acf80720ee03fe97a2f5d89543530d97758c9e1b ("T00: kiểm tra môi trường", 27 file).
Sai lệch:
reports/env_check.md mục 5 vẫn còn ghi "Đã DỪNG trước bước git commit..." (chưa đồng bộ lại sau khi commit acf8072 hoàn tất ở logs/T00_env_check.log L903–972). Sai lệch tài liệu nhỏ, không ảnh hưởng điều kiện kỹ thuật nên không chặn PASS; có thể cập nhật kèm hoặc ghi chú ở T01.
Điểm chưa xác minh:
Chưa đọc trực tiếp nội dung STATE.md, TASKS.md, CHANGELOG.md (mới kiểm tra sự hiện diện và số dòng trong git log -n 1 --stat tại logs/T00_env_check.log L944–972).
Khả năng mở cửa sổ GUI xschem và magic thực tế trên WSLg/noVNC chưa kiểm chứng (đã tách sang T02).
Task tiếp theo: Chuyển sang Task Card T01 bên dưới.
TASK CARD — T01
Task ID: T01
Bước: P0 — Smoke test thông luồng headless (Xschem → Ngspice → Magic → Netgen) với sky130A
Mục tiêu: Chứng minh cả 4 công cụ trong container (scripts/run_eda.sh) chạy thông suốt đầu-cuối ở chế độ headless với PDK sky130A: Xschem xuất được SPICE netlist, Ngspice mô phỏng transient thành công 1 CMOS inverter dùng sky130_fd_pr__nfet_01v8 / sky130_fd_pr__pfet_01v8 theo thông số DECISIONS.md (VDD=1.8 V, CL=10 fF, tr=tf=100 ps, L=0.15 µm, Wn=0.42 µm, Wp=0.84 µm), Magic (qua xvfb-run -a) chạy được DRC + extract + ext2spice, và Netgen chạy LVS batch trả về Circuits match uniquely.
Đầu vào: DECISIONS.md, scripts/run_eda.sh (đã khóa Digest ở T00), PDK /foss/pdks/sky130A trong container.
Hành động yêu cầu:
Ràng buộc: Mọi lệnh EDA chạy qua ./scripts/run_eda.sh kèm timeout 60 (hoặc timeout 30 với lệnh nhẹ); cấm sửa PDK, cấm sudo, cấm cài đặt; ghi nguyên văn lệnh, exit code và stdout/stderr vào logs/T01_smoke.log. Không để file smoke test lẫn tên với cell ALU thật của P1 (dùng tiền tố smoke_).
Smoke test Xschem headless netlist:
Kiểm tra một file .sch mẫu có sẵn của sky130A trong container (ví dụ trong $PDKPATH/libs.tech/xschem/ hoặc /foss/examples/, chỉ đọc) hoặc tạo schematic/cell/smoke_inv.sch tối thiểu đúng định dạng Xschem SKY130.
Chạy xuất SPICE netlist không GUI qua scripts/run_eda.sh:xschem -n -s -q -x --rcfile "$PDKPATH/libs.tech/xschem/xschemrc" -o sim/tb -N smoke_xschem.spice <file.sch> — [TỪ TÀI LIỆU] Các cờ -n, -s, -q, -x, --rcfile, -o, -N xác minh tại [Run XSCHEM](http://repo.hu/projects/xschem/xschem_man/run_xschem.html).
Ghi nhận nội dung file sim/tb/smoke_xschem.spice (đặc biệt xác nhận cú pháp gọi subcircuit sky130_fd_pr__nfet_01v8 / sky130_fd_pr__pfet_01v8 và đơn vị W/L thực tế mà PDK sky130A trong container dùng, không tự đoán).
Smoke test Ngspice (corner tt, thông số DECISIONS.md):
Tạo sim/tb/smoke_inv_tb.spice chứa 1 CMOS inverter dùng sky130_fd_pr__nfet_01v8 (W=0.42 µm, L=0.15 µm) và sky130_fd_pr__pfet_01v8 (W=0.84 µm, L=0.15 µm) theo đúng đơn vị đã xác minh ở bước 1; nguồn VDD = 1.8 V, tụ tải CL = 10 fF, xung vào PULSE(0 1.8 5n 100p 100p 10n 20n), nạp .lib /foss/pdks/sky130A/libs.tech/ngspice/sky130.lib.spice tt, chạy .tran, dùng .meas tran đo:
Điện áp đầu ra ổn định mức thấp (vout_low) và mức cao (vout_high) để chứng minh đảo logic đúng.
tphl và tplh tại ngưỡng 50% VDD (0.9 V).
Chạy: timeout 60 ./scripts/run_eda.sh 'ngspice -b -o logs/T01_ngspice.log sim/tb/smoke_inv_tb.spice' — [TỪ TÀI LIỆU] Chế độ batch -b -o xác minh tại [ngspice tutorial for beginners](https://ngspice.sourceforge.io/ngspice-tutorial.html) và [Ngspice User's Manual v46](https://ngspice.sourceforge.io/docs/ngspice-46-manual.pdf).
Smoke test Magic headless (DRC + extract + ext2spice):
[ĐO ĐƯỢC từ T00] Dùng xvfb-run -a magic -d NULL -noconsole (kèm -rcfile "$PDKPATH/libs.tech/magic/sky130A.magicrc", xác minh tại [Magic-8.3 Command Reference](https://opencircuitdesign.com/magic/userguide.html)) đọc một cell chuẩn sẵn có (chỉ đọc, ví dụ sky130_fd_sc_hd__inv_1 từ $PDKPATH/libs.ref/sky130_fd_sc_hd/mag/), chạy drc check, drc count, extract all, ext2spice lvs, ext2spice -o verification/lvs/smoke_magic_ext.spice — [TỪ TÀI LIỆU] Các lệnh extract/ext2spice xác minh tại [Magic-8.3 How To](https://opencircuitdesign.com/magic/howto.html).
Xóa hoặc không để file .ext trung gian rơi vãi ở thư mục gốc dự án (chạy trong thư mục làm việc tạm hoặc verification/lvs/).
Smoke test Netgen batch LVS:
Chạy self-LVS trên verification/lvs/smoke_magic_ext.spice (so sánh với chính nó hoặc với subckt tương ứng trong $PDKPATH/libs.ref/sky130_fd_sc_hd/spice/sky130_fd_sc_hd.spice):netgen -batch lvs "{verification/lvs/smoke_magic_ext.spice <cell>} {verification/lvs/smoke_magic_ext.spice <cell>}" "$PDKPATH/libs.tech/netgen/sky130A_setup.tcl" verification/lvs/smoke_lvs.out — [TỪ TÀI LIỆU] Cú pháp lvs { file1 cell1} { file2 cell2} [setup_file [logfile]] xác minh tại [Netgen-1.5 Reference Page](https://opencircuitdesign.com/netgen/reference.html).
Cập nhật tài liệu & Git:
Viết reports/RR_T01.md (trích dẫn nguyên văn kết quả đo vout_low, vout_high, tphl, tplh, drc count, kết luận Netgen, kèm file nguồn + số dòng + lệnh).
Cập nhật TASKS.md (T00 → [x], T01 → [R]), STATE.md, CHANGELOG.md.
Commit với thông điệp "T01: smoke test luong Xschem-Ngspice-Magic-Netgen" và ghi git log -n 1 --stat vào log/report.
Đầu ra bắt buộc (đường dẫn file):
sim/tb/smoke_xschem.spice
sim/tb/smoke_inv_tb.spice
verification/lvs/smoke_magic_ext.spice
verification/lvs/smoke_lvs.out
logs/T01_smoke.log
logs/T01_ngspice.log
reports/RR_T01.md
Tiêu chí PASS (đo được):
Xschem xuất được sim/tb/smoke_xschem.spice (> 0 byte, không lỗi fatal) ở chế độ không GUI.
Ngspice chạy sim/tb/smoke_inv_tb.spice với sky130.lib.spice corner tt trả về EXIT_CODE: 0, không lỗi model/convergence; logs/T01_ngspice.log có đủ giá trị đo số của vout_low (< 0.1 V), vout_high (> 1.7 V), tphl và tplh (giá trị dương, đo ở 0.9 V).
Magic headless (qua xvfb-run -a) nạp sky130A, in drc count cụ thể và xuất được verification/lvs/smoke_magic_ext.spice (> 0 byte, có thiết bị sky130_fd_pr__nfet_01v8 và sky130_fd_pr__pfet_01v8).
verification/lvs/smoke_lvs.out chứa dòng kết luận Final result: Circuits match uniquely.
Mọi lệnh chạy qua ./scripts/run_eda.sh + timeout, không sửa PDK, không sudo; đã cập nhật TASKS.md, STATE.md, CHANGELOG.md, reports/RR_T01.md và commit Git sạch.
Nguồn tài liệu tham chiếu:
[Run XSCHEM – Command Line Options](http://repo.hu/projects/xschem/xschem_man/run_xschem.html)
[ngspice tutorial for beginners](https://ngspice.sourceforge.io/ngspice-tutorial.html) & [Ngspice User's Manual v46](https://ngspice.sourceforge.io/docs/ngspice-46-manual.pdf)
[Magic-8.3 Command Reference](https://opencircuitdesign.com/magic/userguide.html) & [Magic-8.3 How To](https://opencircuitdesign.com/magic/howto.html)
[Netgen-1.5 Reference Page](https://opencircuitdesign.com/netgen/reference.html)
```


### [Sat Nov 28 22:05:28 +07 2026] Nguồn: USER (Phán quyết PASS T01 + Task Card T02 từ Gemini) → PASS T01 (tag `pass-T01`), chuyển Task Card thành T02
```
PHÁN QUYẾT — T01
VERDICT | T01 | PASS
Bằng chứng đã kiểm:
[ĐO ĐƯỢC] logs/T01_smoke.log (L273–294): xschem -n -s -q -x --rcfile "$PDKPATH/libs.tech/xschem/xschemrc" -o sim/tb -N smoke_xschem.spice schematic/cell/smoke_inv.sch trả về EXIT_CODE: 0, xuất sim/tb/smoke_xschem.spice (477 bytes) chứa đúng sky130_fd_pr__pfet_01v8 L=0.15 W=0.84 và sky130_fd_pr__nfet_01v8 L=0.15 W=0.42 (xác nhận đơn vị µm).
[ĐO ĐƯỢC] logs/T01_ngspice.log (L1–23) & logs/T01_smoke.log (L578–604): sau khi bổ sung SPICE_SCRIPTS=/foss/pdks/sky130A/libs.tech/ngspice vào scripts/run_eda.sh, ngspice -b -o logs/T01_ngspice.log sim/tb/smoke_inv_tb.spice trả về EXIT_CODE: 0, dùng KLU Direct Linear Solver, No. of Data Rows : 2520, đo được: vout_low = 1.21631e-06 V (< 0.1 V), vout_high = 1.80000e+00 V (> 1.7 V), tphl = 7.93875e-11 s (79.3875 ps, trig=5.05000e-09, targ=5.12939e-09), tplh = 9.22853e-11 s (92.2853 ps, trig=1.51500e-08, targ=1.52423e-08).
[ĐO ĐƯỢC] logs/T01_smoke.log (L1779–1859): magic -dnull -noconsole -rcfile "$PDKPATH/libs.tech/magic/sky130A.magicrc" chạy thành công (EXIT_CODE: 0), quét đủ 888/888 tiles, báo Total DRC errors found: 3 (DRC_COUNT=5 tile vi phạm tapless nwell.4, LU.3, LU.2 trên cell chuẩn sky130_fd_sc_hd__inv_1), và xuất verification/lvs/smoke_magic_ext.spice (313 bytes, chứa sky130_fd_pr__nfet_01v8 và sky130_fd_pr__pfet_01v8_hvt).
[ĐO ĐƯỢC] logs/T01_smoke.log (L1861–2011): netgen -batch lvs so sánh verification/lvs/smoke_magic_ext.spice với $PDKPATH/libs.ref/sky130_fd_sc_hd/spice/sky130_fd_sc_hd.spice (sky130A_setup.tcl), trả về EXIT_CODE: 0, Number of devices: 2 | 2, Number of nets: 6 | 6, Final result: Circuits match uniquely. (khớp dòng 37, 38, 55 của verification/lvs/smoke_lvs.out), không còn file .ext dư (find . -name "*.ext" trống).
[ĐO ĐƯỢC] logs/T01_smoke.log (L2047–2086): commit d6786e50462db3c51d02e3cdd5c099d87ae60bee ("T01: smoke test luong Xschem-Ngspice-Magic-Netgen", 16 files), đã đồng bộ reports/env_check.md §5.
Sai lệch: Không có sai lệch chặn PASS.
Ghi nhận cho 3 điểm hỏi ở RR_T01.md §7:
Magic headless: Chốt chuẩn dùng magic -dnull -noconsole (không cần xvfb-run) cho mọi bước DRC/extract/LVS/PEX batch ở P3–P5 dựa trên bằng chứng logs/T01_smoke.log L1779–1859.
PMOS HVT ở cell mẫu: Chấp nhận cho smoke test sky130_fd_sc_hd__inv_1; các cell ALU từ P1 trở đi bắt buộc dùng sky130_fd_pr__nfet_01v8 và sky130_fd_pr__pfet_01v8 theo DECISIONS.md.
Thư viện Ngspice .red cho P2: [SUY LUẬN] Chưa tự đổi sang .red; giữ sky130.lib.spice (tăng timeout khi mô phỏng dài) trừ khi bạn xác nhận trong DECISIONS.md sau khi đối chiếu sai số giữa sky130.lib.spice và .red trên cùng 1 testbench.
Điểm chưa xác minh:
File nhị phân/attachment smoke_lvs.out không được trình phân tích đọc trực tiếp dưới dạng text riêng, nhưng toàn bộ nội dung smoke_lvs.out và kết quả grep dòng 37, 38, 55 đã được kiểm tra trực tiếp trong logs/T01_smoke.log.
Khả năng mở cửa sổ GUI thực tế (xschem, magic) trên WSL2/WSLg chưa kiểm chứng (chuyển sang T02).
Task tiếp theo: Chuyển sang Task Card T02 bên dưới.
TASK CARD — T02
Task ID: T02
Bước: P0 — Kiểm chứng mở GUI (xschem và magic) từ container iic-osic-tools trên WSL2
Mục tiêu: Xác minh người dùng có thể mở, nhìn rõ và thao tác được cửa sổ đồ họa của xschem (nạp sky130A xschemrc) và magic (nạp sky130A.magicrc) từ container hpretl/iic-osic-tools (khóa Digest qua scripts/run_eda.sh --gui) trên WSL2 qua WSLg, hoặc xác nhận phương án dự phòng chính thức noVNC nếu WSLg gặp lỗi hiển thị/kết nối.
Đầu vào: scripts/run_eda.sh (đã khóa Digest và có nhánh --gui), schematic/cell/smoke_inv.sch, PDK /foss/pdks/sky130A trong container, môi trường WSLg đã xác nhận ở T00 (DISPLAY=:0, /tmp/.X11-unix/X0, /mnt/wslg).
Hành động yêu cầu:
Ràng buộc: Không docker pull/rm/rmi/update, không cài đặt trên host, không sudo, không sửa PDK. Mọi lệnh chạy kiểm tra ghi nguyên văn lệnh, exit code và stdout/stderr vào logs/T02_gui_check.log.
Kiểm chứng GUI xschem qua WSLg (scripts/run_eda.sh --gui):
Chạy: timeout 60 ./scripts/run_eda.sh --gui 'xschem --rcfile "$PDKPATH/libs.tech/xschem/xschemrc" schematic/cell/smoke_inv.sch' — [TỪ TÀI LIỆU] Cờ --rcfile xác minh tại [Run XSCHEM](http://repo.hu/projects/xschem/xschem_man/run_xschem.html); cơ chế X11/WSLg (DISPLAY=:0, /tmp/.X11-unix) xác minh tại [iic-jku/IIC-OSIC-TOOLS – README mục 4.3](https://github.com/iic-jku/IIC-OSIC-TOOLS).
Người dùng xác nhận trực quan trên màn hình Windows: cửa sổ Xschem mở được, hiển thị đúng 2 transistor + 4 chân của smoke_inv.sch, thao tác zoom/pan bình thường, rồi đóng cửa sổ sạch (không báo X server connection failed hay Authorization required).
Kiểm chứng GUI magic qua WSLg (scripts/run_eda.sh --gui):
Chạy: timeout 60 ./scripts/run_eda.sh --gui 'magic -d XR -rcfile "$PDKPATH/libs.tech/magic/sky130A.magicrc" /foss/pdks/sky130A/libs.ref/sky130_fd_sc_hd/mag/sky130_fd_sc_hd__inv_1.mag' — [TỪ TÀI LIỆU] Tùy chọn -d XR (Cairo graphics, khuyến nghị tránh lỗi OpenGL) xác minh tại [Magic-8.3 How To](https://opencircuitdesign.com/magic/howto.html) và -rcfile tại [Magic-8.3 Command Reference](https://opencircuitdesign.com/magic/userguide.html).
Nếu -d XR gặp lỗi hiển thị/font, ghi nguyên văn log và thử -d OGL (OpenGL) hoặc chế độ mặc định.
Người dùng xác nhận trực quan: cửa sổ Magic mở được, thấy rõ các lớp layout sky130A của sky130_fd_sc_hd__inv_1, thao tác zoom/box bình thường, rồi thoát sạch (quit -noprompt, không sửa file PDK).
Phương án dự phòng noVNC (chỉ chạy nếu bước 1 hoặc 2 lỗi trên WSLg):
[TỪ TÀI LIỆU] Theo [iic-jku/IIC-OSIC-TOOLS – README mục 4.2](https://github.com/iic-jku/IIC-OSIC-TOOLS) và ui_startup.sh (logs/T00_env_check.log L360–470), khởi chạy chế độ --vnc --wait ánh xạ cổng 127.0.0.1:8080:80 (dùng đúng IMAGE_REF đã khóa, --pull=never), bổ sung nhánh --vnc vào scripts/run_eda.sh, và xác minh mở được xschem + magic trong trình duyệt tại http://localhost:8080/?password=abc123.
Cập nhật tài liệu & Git:
Ghi lệnh khởi chạy GUI chuẩn (đã xác nhận hoạt động) vào STATE.md.
Viết reports/RR_T02.md (gồm log chạy + xác nhận trực quan của người dùng cho từng công cụ).
Cập nhật TASKS.md (T01 → [x], T02 → [R]), CHANGELOG.md, gắn tag pass-T01 (nếu theo quy ước T00), và commit "T02: kiem chung GUI xschem va magic tren WSL2".
Đầu ra bắt buộc (đường dẫn file):
logs/T02_gui_check.log
reports/RR_T02.md
STATE.md, TASKS.md, CHANGELOG.md (và scripts/run_eda.sh nếu có hiệu chỉnh nhánh --gui/--vnc)
Tiêu chí PASS (đo được):
Cả xschem và magic mở được cửa sổ GUI hoạt động bình thường trên máy người dùng (qua WSLg hoặc noVNC) với PDK sky130A, có xác nhận trực quan của người dùng trong reports/RR_T02.md.
logs/T02_gui_check.log ghi đầy đủ lệnh, exit code (0 khi đóng cửa sổ bình thường), stdout/stderr và không có lỗi kết nối X11/Wayland fatal.
Lệnh mở GUI chuẩn đã được ghi cố định vào STATE.md, TASKS.md (T01 → [x], T02 → [R]), CHANGELOG.md, và commit Git sạch.
Nguồn tài liệu tham chiếu:
[iic-jku/IIC-OSIC-TOOLS – README (mục 4.2, 4.3)](https://github.com/iic-jku/IIC-OSIC-TOOLS)
[Run XSCHEM – Command Line Options](http://repo.hu/projects/xschem/xschem_man/run_xschem.html)
[Magic-8.3 Command Reference](https://opencircuitdesign.com/magic/userguide.html) & [Magic-8.3 How To](https://opencircuitdesign.com/magic/howto.html)
```


### [Sat Nov 28 22:14:03 +07 2026] Nguồn: USER → bổ sung cho T02 (mở lại cửa sổ Magic `sky130A` để chụp màn hình)
```
Bạn hãy bật lại cửa sổ sky130A để tôi cap lại màn hình
```


### [Sat Nov 28 22:19:34 +07 2026] Nguồn: USER → bổ sung cho T02 (chạy lại phương án 2 Magic GUI với zoom `view`)
```
Dùng lại phương án 2 cho tôi vì màn đen nên tôi không thấy
```


### [Sat Nov 28 22:24:32 +07 2026] Nguồn: USER → xác nhận hoàn tất kiểm tra trực quan GUI `T02` (kèm 2 ảnh màn hình)
```
Tất cả điều ổn rồi
```
*(Đã lưu 2 ảnh màn hình xác nhận của người dùng vào `reports/t02_xschem_gui.png` và `reports/t02_magic_gui.jpg`.)*


### [Sat Nov 28 22:36:48 +07 2026] Nguồn: USER (dán phán quyết T02 từ Gemini)
```
PHÁN QUYẾT — T02
VERDICT | T02 | PASS

Bằng chứng đã kiểm:

[ĐO ĐƯỢC] logs/T02_gui_check.log (L3–25): phát hiện và khắc phục lỗi mkdir: cannot create directory '/run/user/1000/': Permission denied bằng cách bỏ truyền XDG_RUNTIME_DIR/WAYLAND_DISPLAY vào container trong scripts/run_eda.sh (để /headless/.bashrc L104–111 tự tạo /tmp/runtime-default).

[ĐO ĐƯỢC] logs/T02_gui_check.log (L27–30): xschem --rcfile "$PDKPATH/libs.tech/xschem/xschemrc" schematic/cell/smoke_inv.sch mở thành công qua WSLg không có lỗi X11/Wayland trên stdout/stderr (EXIT_CODE: 124 do người dùng giữ cửa sổ quá timeout 60 để xem và chụp reports/t02_xschem_gui.png, kích thước 122942 bytes theo git log --stat).

[ĐO ĐƯỢC] logs/T02_gui_check.log (L33–52): magic -d XR -rcfile "$PDKPATH/libs.tech/magic/sky130A.magicrc" trên sky130_fd_sc_hd__inv_1.mag thoát sạch ở lượt 1 với EXIT_CODE: 0 (L35), lượt 2 kèm view hiển thị đầy đủ layout màu và tkcon 2.3 không lỗi X11 (reports/t02_magic_gui.jpg, 58960 bytes theo git log --stat).

[ĐO ĐƯỢC] reports/RR_T02.md §1 & §4: ghi nhận xác nhận trực quan của người dùng ("Tất cả điều ổn rồi"), không cần bật noVNC.

[ĐO ĐƯỢC] logs/T02_gui_check.log (L76–106): commit 74c6549d6db667b29adb0b0a51ecf98f029ffbe0 ("T02: kiem chung GUI xschem va magic tren WSL2", 11 files) đã cập nhật STATE.md, TASKS.md, CHANGELOG.md, scripts/run_eda.sh và lưu 2 ảnh minh chứng.

Sai lệch:

Không có sai lệch chặn PASS. Lưu ý minh bạch: lượt mở xschem (L29) và lượt 2 magic (L41) trả EXIT_CODE: 124 do hết ngưỡng timeout 60/120 trong lúc người dùng thao tác chụp ảnh, không phải lỗi ứng dụng hay X11.

Điểm chưa xác minh:

Không đọc trực tiếp nội dung 2 file ảnh nhị phân (reports/t02_xschem_gui.png, reports/t02_magic_gui.jpg) và nội dung text của STATE.md/TASKS.md (chỉ xác nhận kích thước/commit qua git log -n 1 --stat và tường thuật trong reports/RR_T02.md).

Task tiếp theo: Giai đoạn P0 (T00–T02) đã hoàn tất. Để phát hành Task Card T10 (P1) khớp chính xác mã task, tên cell và quy ước đường dẫn (không tự bịa), bạn hãy dán nội dung TASKS.md (ít nhất từ P1: T10–T18, hoặc toàn bộ file) vào đây.
```


### [Sat Nov 28 22:46:24 +07 2026] Nguồn: USER (Task Card T10 từ Gemini)
```
TASK CARD — T10
Task ID: T10
Bước: P1 — Schematic + symbol mức transistor: cell_inv & mô phỏng transient (xschem → ngspice)
Mục tiêu: Xây dựng schematic mức transistor schematic/cell/cell_inv.sch và symbol đủ chân (gồm cả VDD, GND) schematic/cell/cell_inv.sym theo đúng thông số đã chốt trong DECISIONS.md, xuất netlist SPICE .subckt cell_inv từ Xschem, mô phỏng transient bằng Ngspice qua sim/tb/tb_inv.spice, xác minh Vout đảo đúng Vin, đo delay tại 50% VDD (0.9 V) có CL = 10 fF và xuất dữ liệu + ảnh waveform.
Đầu vào: DECISIONS.md (mục A, B, C), TASKS.md, scripts/run_eda.sh (đã khóa Digest + SPICE_SCRIPTS ở T01), kết quả T01 (xác nhận đơn vị W/L theo µm và cú pháp sky130_fd_pr__nfet_01v8 / pfet_01v8).
Hành động yêu cầu:
Ràng buộc: Mọi lệnh EDA chạy qua ./scripts/run_eda.sh kèm timeout (timeout 30–60 cho Xschem/Python/Git; timeout 120 cho Ngspice vì T01 đo được thời gian nạp sky130.lib.spice tt ~53s). Cấm sửa PDK, cấm sudo, cấm dùng .red khi chưa được chốt trong DECISIONS.md. Ghi nguyên văn lệnh, exit code và stdout/stderr vào logs/T10_inv.log.
Tạo schematic/cell/cell_inv.sch (mức transistor 100%):
Dùng đúng 2 transistor 1.8 V theo DECISIONS.md:
PMOS: sky130_fd_pr/pfet_01v8.sym (W=0.84, L=0.15, nf=1, mult=1, body nối VDD).
NMOS: sky130_fd_pr/nfet_01v8.sym (W=0.42, L=0.15, nf=1, mult=1, body nối GND).
Quy ước tên chân thống nhất cho toàn bộ P1–P4 (khớp TASKS.md mục P1 & P3): A (ipin), Y (opin), VDD (iopin/ipin), GND (iopin/ipin).
Tạo symbol schematic/cell/cell_inv.sym:
Khai báo đủ 4 chân khớp chính xác tên với cell_inv.sch: A, Y, VDD, GND, với thuộc tính type=subcircuit — [TỪ TÀI LIỆU] Quy tắc thuộc tính symbol (type=subcircuit, format, pin) tham chiếu [XSCHEM Symbol Property Syntax](http://repo.hu/projects/xschem/xschem_man/symbol_property_syntax.html) và [XSCHEM Developer Info](http://repo.hu/projects/xschem/xschem_man/developer_info.html).
Xuất netlist SPICE từ Xschem (sim/pre_layout/cell_inv.spice):
Chạy Xschem headless:timeout 60 ./scripts/run_eda.sh 'xschem -n -s -q -x --rcfile "$PDKPATH/libs.tech/xschem/xschemrc" --tcl "set lvs_netlist 1" -o sim/pre_layout -N cell_inv.spice schematic/cell/cell_inv.sch' — [TỪ TÀI LIỆU] Cờ -n, -s, -q, -x, --rcfile, --tcl, -o, -N xác minh tại [Run XSCHEM](http://repo.hu/projects/xschem/xschem_man/run_xschem.html); riêng tên biến Tcl lvs_netlist là [CHƯA XÁC MINH] — yêu cầu Antigravity kiểm tra nguyên văn file sim/pre_layout/cell_inv.spice trong log để xác nhận dòng .subckt cell_inv ... và .ends không bị comment ** (nếu bị comment, tra biến Tcl tương ứng trong $PDKPATH/libs.tech/xschem/xschemrc và ghi rõ vào log).
Tạo testbench sim/tb/tb_inv.spice & chạy Ngspice (corner tt):
.include "../pre_layout/cell_inv.spice" (dùng trực tiếp subcircuit xuất từ Xschem, không chép tay transistor).
Nạp .lib /foss/pdks/sky130A/libs.tech/ngspice/sky130.lib.spice tt.
Nguồn VDD = 1.8 V, tụ tải CL = 10 fF tại ngõ ra Y, xung vào A dạng PULSE(0 1.8 5n 100p 100p 20n 40n) (giữ mỗi mức 20 ns, tr = tf = 100 ps theo DECISIONS.md), chạy .tran 10p 50n.
Đo bằng .meas tran: vout_high_init (lúc A=0, ví dụ t=4 ns), vout_low (cuối khoảng giữ A=1, ví dụ t=24 ns), vout_high (cuối khoảng giữ A=0, ví dụ t=44 ns), tphl và tplh tại ngưỡng 50% VDD (0.9 V), ghi rõ cặp trig/targ.
Xuất dữ liệu waveform (wrdata sim/pre_layout/tb_inv_wave.dat v(A) v(Y) trong khối .control hoặc -r sim/pre_layout/tb_inv.raw) — [TỪ TÀI LIỆU] Lệnh wrdata và batch -b -o xác minh tại [Ngspice NEWS / Manual](https://ngspice.sourceforge.io/news.html) và [ngspice tutorial for beginners](https://ngspice.sourceforge.io/ngspice-tutorial.html).
Chạy: timeout 120 ./scripts/run_eda.sh 'ngspice -b -o logs/T10_ngspice.log sim/tb/tb_inv.spice'.
Vẽ waveform PNG (reports/t10_inv_waveform.png):
Dùng Python (matplotlib) trong container vẽ biểu đồ V(A) và V(Y) theo thời gian từ dữ liệu mô phỏng (ghi rõ trục, đơn vị ns/V, đường ngưỡng 0.9 V), lưu tại reports/t10_inv_waveform.png.
Cập nhật tài liệu & Git:
Viết reports/RR_T10.md (trích dẫn nguyên văn cell_inv.spice, kết quả .meas, file nguồn + số dòng + lệnh).
Cập nhật TASKS.md (T10 → [R]), STATE.md, CHANGELOG.md và commit "T10: schematic symbol cell_inv va mo phong transient".
Đầu ra bắt buộc (đường dẫn file):
schematic/cell/cell_inv.sch
schematic/cell/cell_inv.sym
sim/pre_layout/cell_inv.spice
sim/tb/tb_inv.spice
sim/pre_layout/tb_inv_wave.dat (hoặc sim/pre_layout/tb_inv.raw)
reports/t10_inv_waveform.png
logs/T10_inv.log
logs/T10_ngspice.log
reports/RR_T10.md
Tiêu chí PASS (đo được):
schematic/cell/cell_inv.sch chỉ dùng transistor (sky130_fd_pr__pfet_01v8 W=0.84, L=0.15 và sky130_fd_pr__nfet_01v8 W=0.42, L=0.15), không dùng standard cell; schematic/cell/cell_inv.sym có đủ 4 chân khớp tên (A, Y, VDD, GND).
sim/pre_layout/cell_inv.spice xuất tự động từ Xschem (> 0 byte), có .subckt cell_inv và .ends hợp lệ (không bị comment), chứa đúng 2 thiết bị pfet_01v8 và nfet_01v8 với kích thước khớp DECISIONS.md.
Ngspice chạy sim/tb/tb_inv.spice (.include cell_inv.spice, sky130.lib.spice tt, VDD=1.8 V, CL=10 fF) trả về EXIT_CODE: 0, không lỗi model/convergence.
logs/T10_ngspice.log chứng minh Vout đảo đúng Vin: vout_low < 0.1 V, vout_high > 1.7 V, và có giá trị dương đo được của tphl, tplh tại 0.9 V (kèm cặp trig/targ).
File dữ liệu waveform và ảnh reports/t10_inv_waveform.png tồn tại (> 0 byte); đã cập nhật TASKS.md (T10 → [R]), STATE.md, CHANGELOG.md, reports/RR_T10.md và commit Git sạch.
Nguồn tài liệu tham chiếu:
[Run XSCHEM – Command Line Options](http://repo.hu/projects/xschem/xschem_man/run_xschem.html)
[XSCHEM Symbol Property Syntax](http://repo.hu/projects/xschem/xschem_man/symbol_property_syntax.html)
[XSCHEM Developer Info](http://repo.hu/projects/xschem/xschem_man/developer_info.html)
[ngspice tutorial for beginners](https://ngspice.sourceforge.io/ngspice-tutorial.html) & [Ngspice NEWS](https://ngspice.sourceforge.io/news.html)
```


### [Sat Nov 28 23:12:56 +07 2026] Nguồn: USER (phán quyết T10 PASS + Task Card T11 từ Gemini)
```
PHÁN QUYẾT — T10
VERDICT | T10 | PASS
Bằng chứng đã kiểm:
[ĐO ĐƯỢC] logs/T10_inv.log (L124–135): xschem -n -s -q -x --rcfile "$PDKPATH/libs.tech/xschem/xschemrc" --tcl "set lvs_netlist 1" -o sim/pre_layout -N cell_inv.spice schematic/cell/cell_inv.sch trả về EXIT_CODE: 0, xuất sim/pre_layout/cell_inv.spice (238 B) chứa .subckt cell_inv A Y VDD GND, XMp Y A VDD VDD sky130_fd_pr__pfet_01v8 L=0.15 W=0.84 nf=1, XMn Y A GND GND sky130_fd_pr__nfet_01v8 L=0.15 W=0.42 nf=1, .ends.
[ĐO ĐƯỢC] logs/T10_ngspice.log (L1–24) & logs/T10_inv.log (L175–225): sau khi bỏ Vgnd bị chập nút 0, ngspice -b -o logs/T10_ngspice.log sim/tb/tb_inv.spice trả về EXIT_CODE: 0, Using KLU as Direct Linear Solver, No. of Data Rows : 5026, đo được:
vout_high_init = 1.80000e+00 V, vout_low = 1.21543e-06 V (< 0.1 V), vout_high = 1.80000e+00 V (> 1.7 V)
tphl = 7.73389e-11 s (77.3389 ps, trig=5.05000e-09, targ=5.12734e-09)
tplh = 8.98878e-11 s (89.8878 ps, trig=2.51500e-08, targ=2.52399e-08)
[ĐO ĐƯỢC] logs/T10_inv.log (L220–231): sim/pre_layout/tb_inv_wave.dat (246323 B, 5027 dòng), reports/t10_inv_waveform.png (79687 B), và commit f0af0213c4cf95d68029341c251353fdb20151c6 ("T10: schematic symbol cell_inv va mo phong transient", 16 files).
Sai lệch: Không có sai lệch chặn PASS.
Trả lời câu hỏi RR_T10.md §7 về lvs_netlist: [TỪ TÀI LIỆU] Theo [XSCHEM Symbol Property Syntax](http://repo.hu/projects/xschem/xschem_man/symbol_property_syntax.html), bật lvs_netlist=1 khiến Xschem dùng lvs_format (bỏ ad/as/pd/ps/nrd/nrs, đúng mục đích so sánh LVS với Netgen), còn format mặc định giữ đủ ad/as/pd/ps/nrd/nrs cho mô phỏng SPICE pre-layout. [SUY LUẬN] Từ T11 trở đi, tách rõ 2 đường xuất:
LVS netlist (verification/lvs/<cell>_sch.spice): dùng --tcl "set lvs_netlist 1".
Pre-layout sim netlist (sim/pre_layout/<cell>.spice): dùng format đầy đủ (có ad/as/pd/ps/nrd/nrs), kiểm tra trong T11 biến Tcl tương ứng của Xschem (hoặc xuất qua schematic cha gọi symbol) để có .subckt không comment mà vẫn giữ đủ ad/as/pd/ps/nrd/nrs.
Điểm chưa xác minh:
Chưa kiểm chứng trực tiếp file ảnh reports/t10_inv_waveform.png và nội dung text của schematic/cell/cell_inv.sym (sẽ xác minh bằng bài test instantiate phân cấp cell_inv.sym trong T11).
Task tiếp theo: Chuyển sang Task Card T11 bên dưới.
TASK CARD — T11
Task ID: T11
Bước: P1 — Hoàn thiện cell_inv + kiểm chứng symbol phân cấp (dep: T10)
Mục tiêu: Chốt chuẩn xuất 2 loại netlist từ Xschem (pre-layout đầy đủ ad/as/pd/ps/nrd/nrs vs LVS lvs_netlist=1), kiểm chứng schematic/cell/cell_inv.sym gọi được làm component con trong một schematic phân cấp, đo đầy đủ thông số cell_inv (vout_low, vout_high, tphl, tplh, tpd, tr 10%→90%, tf 90%→10%) với ad/as/pd/ps/nrd/nrs đầy đủ tại CL=10 fF, VDD=1.8 V, corner tt, và chốt verification/lvs/cell_inv_sch.spice sẵn sàng cho T31.
Đầu vào: schematic/cell/cell_inv.sch, schematic/cell/cell_inv.sym, sim/tb/tb_inv.spice (từ T10), DECISIONS.md, scripts/run_eda.sh.
Hành động yêu cầu:
Ràng buộc: Chạy mọi lệnh EDA qua ./scripts/run_eda.sh kèm timeout (timeout 30–60 cho Xschem/Git; timeout 120 cho Ngspice). Không sửa PDK, không sudo, giữ sky130.lib.spice tt. Ghi nguyên văn lệnh, exit code và stdout/stderr vào logs/T11_cell_inv.log.
Xác định chuẩn xuất netlist pre-layout (giữ ad/as/pd/ps/nrd/nrs + có .subckt không bị comment):
Kiểm tra trong /foss/tools/xschem/share/xschem/xschem.tcl các biến liên quan lvs_netlist / top_subckt / spice_top_subckt (chỉ đọc, grep).
Xuất LVS netlist: verification/lvs/cell_inv_sch.spice bằng --tcl "set lvs_netlist 1".
Xuất Pre-layout netlist: sim/pre_layout/cell_inv.spice bằng cờ Xschem giữ format đầy đủ (ad/as/pd/ps/nrd/nrs) và có .subckt cell_inv A Y VDD GND ... .ends hợp lệ (nếu Xschem không có biến tách riêng với lvs_netlist, kiểm chứng qua schematic cha ở bước 2 rồi ghi rõ cơ chế vào log).
Kiểm chứng symbol phân cấp (schematic/cell/cell_inv.sym):
Tạo schematic kiểm tra phân cấp tối thiểu sim/tb/tb_inv_hier.sch chỉ đặt 1 instance cell_inv.sym nối 4 chân A, Y, VDD, GND.
Chạy Xschem headless xuất netlist từ sim/tb/tb_inv_hier.sch ra sim/pre_layout/tb_inv_hier_check.spice (không bật lvs_netlist=1) để chứng minh cell_inv.sym liên kết đúng với cell_inv.sch, thứ tự 4 chân khớp 100%, và tự sinh khối .subckt cell_inv ... có đủ ad/as/pd/ps/nrd/nrs!
Mô phỏng hoàn thiện cell_inv trên Ngspice (corner tt, VDD=1.8 V, CL=10 fF):
Cập nhật sim/tb/tb_inv.spice dùng sim/pre_layout/cell_inv.spice (bản đầy đủ ad/as/pd/ps/nrd/nrs), bổ sung .meas tran cho:
Bảng chân trị đủ 2 trạng thái (A=0 → Y=1, A=1 → Y=0)
tphl, tplh tại 0.9 V (50% VDD), kèm tpd = param('(tphl+tplh)/2')
tr (10%→90% VDD: 0.18 V → 1.62 V) và tf (90%→10% VDD: 1.62 V → 0.18 V)
Chạy: timeout 120 ./scripts/run_eda.sh 'ngspice -b -o logs/T11_ngspice.log sim/tb/tb_inv.spice'.
Cập nhật tài liệu & Git:
Ghi nhận chuẩn lệnh xuất netlist (pre-layout vs LVS) vào STATE.md để tái sử dụng đồng nhất cho T12–T18.
Viết reports/RR_T11.md (trích dẫn nguyên văn cell_inv.spice, cell_inv_sch.spice, logs/T11_ngspice.log, số liệu + file nguồn + dòng + lệnh).
Cập nhật TASKS.md (T10 → [x], T11 → [R]), CHANGELOG.md, gắn tag pass-T10, và commit "T11: hoan thien cell_inv symbol va chuan hoa netlist pre-layout/LVS".
Đầu ra bắt buộc (đường dẫn file):
schematic/cell/cell_inv.sch, schematic/cell/cell_inv.sym (bản hoàn thiện)
sim/tb/tb_inv_hier.sch, sim/pre_layout/tb_inv_hier_check.spice
sim/pre_layout/cell_inv.spice (pre-layout đủ ad/as/pd/ps/nrd/nrs)
verification/lvs/cell_inv_sch.spice (LVS netlist)
sim/tb/tb_inv.spice
logs/T11_cell_inv.log, logs/T11_ngspice.log
reports/RR_T11.md
Tiêu chí PASS (đo được):
sim/pre_layout/tb_inv_hier_check.spice xuất từ sim/tb/tb_inv_hier.sch (EXIT_CODE: 0) chứng minh cell_inv.sym kết nối đúng 4 chân (A, Y, VDD, GND) tới cell_inv.sch và sinh khối .subckt cell_inv có đủ ad/as/pd/ps/nrd/nrs.
Có đủ 2 netlist: sim/pre_layout/cell_inv.spice (có ad/as/pd/ps/nrd/nrs) và verification/lvs/cell_inv_sch.spice (lvs_netlist=1, sẵn sàng cho LVS).
Ngspice chạy sim/tb/tb_inv.spice trả EXIT_CODE: 0, bảng chân trị khớp 100% (vout_low < 0.1 V, vout_high > 1.7 V), logs/T11_ngspice.log có đủ 5 số đo dương: tphl, tplh, tpd, tr, tf (kèm cặp trig/targ).
Chuẩn xuất netlist đã ghi vào STATE.md; TASKS.md (T10 → [x], T11 → [R]), CHANGELOG.md, reports/RR_T11.md khớp 100% log và commit Git sạch.
Nguồn tài liệu tham chiếu:
[Run XSCHEM – Command Line Options](http://repo.hu/projects/xschem/xschem_man/run_xschem.html)
[XSCHEM Symbol Property Syntax](http://repo.hu/projects/xschem/xschem_man/symbol_property_syntax.html)
[ngspice tutorial for beginners](https://ngspice.sourceforge.io/ngspice-tutorial.html)
```


### [Sat Nov 28 23:23:17 +07 2026] Nguồn: USER (phán quyết T11 PASS + Task Card T12 từ Gemini)
```
PHÁN QUYẾT — T11
VERDICT | T11 | PASS
Bằng chứng đã kiểm:
[ĐO ĐƯỢC] logs/T11_cell_inv.log (L1–159): xác minh biến Tcl top_is_subckt tại /foss/tools/xschem/share/xschem/xschem.tcl:10798,11332 và XSCHEM_USER_LIBRARY_PATH tại $PDKPATH/libs.tech/xschem/xschemrc L802–804.
[ĐO ĐƯỢC] logs/T11_cell_inv.log (L160–179): xuất thành công đủ 2 đường netlist (EXIT_CODE: 0): verification/lvs/cell_inv_sch.spice (lvs_netlist=1, 238 B) và sim/pre_layout/cell_inv.spice (top_is_subckt=1, đủ ad/as/pd/ps/nrd/nrs).
[ĐO ĐƯỢC] logs/T11_cell_inv.log (L240–267): sau khi thêm XSCHEM_USER_LIBRARY_PATH=/foss/designs/schematic:/foss/designs vào scripts/run_eda.sh, xuất sim/pre_layout/tb_inv_hier_check.spice (729 B, EXIT_CODE: 0) chứng minh cell/cell_inv.sym mở rộng đúng 4 chân (X1 A Y VDD GND cell_inv) sang cell_inv.sch kèm đầy đủ ad/as/pd/ps/nrd/nrs.
[ĐO ĐƯỢC] logs/T11_ngspice.log (L1–27): ngspice -b -o logs/T11_ngspice.log sim/tb/tb_inv.spice trả EXIT_CODE: 0, Using KLU as Direct Linear Solver, No. of Data Rows : 5026, đo đủ: vout_high_init = 1.80000e+00 V, vout_low = 1.21631e-06 V (< 0.1 V), vout_high = 1.80000e+00 V (> 1.7 V), tphl = 79.3875 ps, tplh = 92.2868 ps, tpd = 85.8372 ps, tr = 145.768 ps (0.18 V → 1.62 V), tf = 99.6689 ps (1.62 V → 0.18 V).
[ĐO ĐƯỢC] logs/T11_cell_inv.log (L314+) & reports/RR_T11.md §8: gắn tag pass-T10, commit 7dae3e180f1880a4a809a3b6ec1338c474dfe91e ("T11: hoan thien cell_inv symbol va chuan hoa netlist pre-layout/LVS", 16 files).
Sai lệch: Không có.
Điểm chưa xác minh: Chưa đọc trực tiếp nội dung text của STATE.md, TASKS.md, CHANGELOG.md (xác nhận qua git log -n 1 --stat và tường thuật trong reports/RR_T11.md).
Task tiếp theo: Chuyển sang Task Card T12 bên dưới.
TASK CARD — T12
Task ID: T12
Bước: P1 — Schematic + symbol mức transistor: cell_nand2 & kiểm chứng bảng chân trị (dep: T11)
Mục tiêu: Thiết kế schematic mức transistor 4-MOSFET cho cổng NAND 2 ngõ vào schematic/cell/cell_nand2.sch và symbol đủ 5 chân (A, B, Y, VDD, GND) schematic/cell/cell_nand2.sym, xuất đủ 2 netlist chuẩn (pre-layout top_is_subckt=1 và LVS lvs_netlist=1), kiểm chứng bảng chân trị 4 tổ hợp trên Ngspice (sim/tb/tb_nand2.spice) khớp 100% và đo tphl/tplh tại 50% VDD (0.9 V) có CL = 10 fF.
Đầu vào: DECISIONS.md (mục A, B, C), TASKS.md, scripts/run_eda.sh, chuẩn xuất netlist và XSCHEM_USER_LIBRARY_PATH đã chốt ở T11.
Hành động yêu cầu:
Ràng buộc: Mọi lệnh EDA chạy qua ./scripts/run_eda.sh kèm timeout (timeout 30–60 cho Xschem/Git; timeout 120 cho Ngspice). Không sửa PDK, không sudo, giữ sky130.lib.spice tt. Ghi nguyên văn lệnh, exit code và stdout/stderr vào logs/T12_cell_nand2.log.
Tạo schematic/cell/cell_nand2.sch (100% mức transistor):
Mạch CMOS tĩnh 4 transistor: 2 PMOS sky130_fd_pr/pfet_01v8.sym mắc song song kéo Y lên VDD (gate A, B; body nối VDD); 2 NMOS sky130_fd_pr/nfet_01v8.sym mắc nối tiếp kéo Y xuống GND qua 1 nút nội bộ (gate A, B; body nối GND).
Kích thước ban đầu theo đúng DECISIONS.md mục C: L=0.15, Wn=0.42, Wp=0.84, nf=1, mult=1 (chưa tự ý tăng Wn khi chưa có bước tinh chỉnh sau T24 hoặc xác nhận của người dùng).
Đủ 5 chân: A (ipin), B (ipin), Y (opin), VDD (iopin), GND (iopin).
Tạo symbol schematic/cell/cell_nand2.sym:
type=subcircuit, format="@name @pinlist @symname", đủ 5 chân khớp tên chính xác: A, B, Y, VDD, GND ([XSCHEM Symbol Property Syntax](http://repo.hu/projects/xschem/xschem_man/symbol_property_syntax.html)).
Xuất 2 netlist chuẩn từ Xschem (áp dụng chuẩn đã chốt ở T11):
Pre-layout: timeout 60 ./scripts/run_eda.sh 'xschem -n -s -q -x --rcfile "$PDKPATH/libs.tech/xschem/xschemrc" --tcl "set top_is_subckt 1" -o sim/pre_layout -N cell_nand2.spice schematic/cell/cell_nand2.sch'
LVS: timeout 60 ./scripts/run_eda.sh 'xschem -n -s -q -x --rcfile "$PDKPATH/libs.tech/xschem/xschemrc" --tcl "set lvs_netlist 1" -o verification/lvs -N cell_nand2_sch.spice schematic/cell/cell_nand2.sch'
Ghi nguyên văn nội dung cả 2 file vào logs/T12_cell_nand2.log để kiểm tra đủ 4 transistor, thứ tự chân và không có lỗi/comment **.
Tạo testbench sim/tb/tb_nand2.spice & chạy Ngspice (corner tt):
.include "../pre_layout/cell_nand2.spice", .lib /foss/pdks/sky130A/libs.tech/ngspice/sky130.lib.spice tt, VDD = 1.8 V, chân GND nối trực tiếp nút 0, tụ tải CL = 10 fF tại Y, tr = tf = 100 ps.
Tạo chuỗi vector (mỗi vector giữ 20 ns theo DECISIONS.md) phủ đủ 4 tổ hợp bảng chân trị và ít nhất 1 chuyển cạnh xuống (1→0) + 1 chuyển cạnh lên (0→1), ví dụ: (A,B) = 00 → 01 → 10 → 11 → 10 (tổng thời gian mô phỏng 100 ns).
Dùng .meas tran đo điện áp đầu ra ở cuối mỗi khoảng giữ 20 ns (y_00, y_01, y_10, y_11, y_10_back) và đo tphl (tại chuyển 10→11), tplh (tại chuyển 11→10) ở ngưỡng 0.9 V (50% VDD), nêu rõ cặp trig/targ.
Xuất dữ liệu waveform sim/pre_layout/tb_nand2_wave.dat bằng wrdata.
Chạy: timeout 120 ./scripts/run_eda.sh 'ngspice -b -o logs/T12_ngspice.log sim/tb/tb_nand2.spice'.
Cập nhật tài liệu & Git:
Gắn git tag pass-T11 7dae3e180f1880a4a809a3b6ec1338c474dfe91e.
Viết reports/RR_T12.md (gồm bảng chân trị expected vs actual đo được, nguyên văn 2 file netlist và logs/T12_ngspice.log, file nguồn + dòng + lệnh).
Cập nhật TASKS.md (T11 → [x], T12 → [R]), STATE.md, CHANGELOG.md và commit "T12: schematic symbol cell_nand2 va mo phong bang chan tri".
Đầu ra bắt buộc (đường dẫn file):
schematic/cell/cell_nand2.sch, schematic/cell/cell_nand2.sym
sim/pre_layout/cell_nand2.spice, verification/lvs/cell_nand2_sch.spice
sim/tb/tb_nand2.spice, sim/pre_layout/tb_nand2_wave.dat
logs/T12_cell_nand2.log, logs/T12_ngspice.log
reports/RR_T12.md
Tiêu chí PASS (đo được):
schematic/cell/cell_nand2.sch chỉ dùng 4 transistor (2× pfet_01v8 W=0.84, L=0.15 song song + 2× nfet_01v8 W=0.42, L=0.15 nối tiếp); cell_nand2.sym đủ 5 chân khớp tên (A, B, Y, VDD, GND).
sim/pre_layout/cell_nand2.spice (đủ ad/as/pd/ps/nrd/nrs) và verification/lvs/cell_nand2_sch.spice (lvs_netlist=1) đều xuất tự động từ Xschem với EXIT_CODE: 0, có .subckt cell_nand2 và .ends hợp lệ.
Ngspice chạy sim/tb/tb_nand2.spice trả EXIT_CODE: 0, không lỗi model/convergence.
Bảng chân trị đo trong logs/T12_ngspice.log khớp 100%: y_00 > 1.7 V, y_01 > 1.7 V, y_10 > 1.7 V, y_11 < 0.1 V, y_10_back > 1.7 V; có đủ giá trị dương đo được của tphl và tplh tại 0.9 V (kèm cặp trig/targ).
File sim/pre_layout/tb_nand2_wave.dat > 0 byte; đã gắn pass-T11, cập nhật TASKS.md (T11 → [x], T12 → [R]), STATE.md, CHANGELOG.md, reports/RR_T12.md và commit Git sạch.
Nguồn tài liệu tham chiếu:
[Run XSCHEM – Command Line Options](http://repo.hu/projects/xschem/xschem_man/run_xschem.html)
[XSCHEM Symbol Property Syntax](http://repo.hu/projects/xschem/xschem_man/symbol_property_syntax.html)
[ngspice tutorial for beginners](https://ngspice.sourceforge.io/ngspice-tutorial.html)
```


### [Sat Nov 28 23:31:41 +07 2026] Nguồn: USER (phán quyết T12 PASS + Task Card T13 từ Gemini)
```
PHÁN QUYẾT — T12
VERDICT | T12 | PASS
Bằng chứng đã kiểm:
[ĐO ĐƯỢC] logs/T12_cell_nand2.log (L1–28): xuất thành công cả 2 netlist từ schematic/cell/cell_nand2.sch (EXIT_CODE: 0): sim/pre_layout/cell_nand2.spice (786 B, top_is_subckt=1, đủ ad/as/pd/ps/nrd/nrs) và verification/lvs/cell_nand2_sch.spice (374 B, lvs_netlist=1); khớp cấu trúc 4 MOSFET CMOS tĩnh (2× pfet_01v8 W=0.84, L=0.15 song song + 2× nfet_01v8 W=0.42, L=0.15 nối tiếp qua net1), đủ 5 chân A B Y VDD GND.
[ĐO ĐƯỢC] logs/T12_ngspice.log (L1–26) & logs/T12_cell_nand2.log (L29–81): ngspice -b -o logs/T12_ngspice.log sim/tb/tb_nand2.spice trả EXIT_CODE: 0, Using KLU as Direct Linear Solver, No. of Data Rows : 10032; bảng chân trị khớp 100%: y_00 = 1.80000e+00 V, y_01 = 1.80000e+00 V, y_10 = 1.80000e+00 V, y_11 = 4.86521e-06 V (< 0.1 V), y_10_back = 1.80000e+00 V; đo được tphl = 120.660 ps (trig=6.00500e-08, targ=6.01707e-08) và tplh = 100.963 ps (trig=8.00500e-08, targ=8.01510e-08) tại 0.9 V, CL=10 fF.
[ĐO ĐƯỢC] logs/T12_cell_nand2.log (L75–82+): sim/pre_layout/tb_nand2_wave.dat (652145 B, 10033 dòng), gắn pass-T11, commit 4abbdbfbf014008318699c3448ebb8af170b525b ("T12: schematic symbol cell_nand2 va mo phong bang chan tri", 15 files).
Sai lệch: Không có.
Điểm chưa xác minh: Chưa đọc trực tiếp nội dung schematic/cell/cell_nand2.sym, STATE.md, TASKS.md, CHANGELOG.md (xác nhận qua git log -n 1 --stat và tường thuật trong reports/RR_T12.md; symbol sẽ được kiểm chứng trực tiếp khi instantiate phân cấp ở T14/T17).
Task tiếp theo: Chuyển sang Task Card T13 bên dưới.
TASK CARD — T13
Task ID: T13
Bước: P1 — Schematic + symbol mức transistor: cell_nor2 & kiểm chứng bảng chân trị (dep: T11)
Mục tiêu: Thiết kế schematic mức transistor 4-MOSFET cho cổng NOR 2 ngõ vào schematic/cell/cell_nor2.sch và symbol đủ 5 chân (A, B, Y, VDD, GND) schematic/cell/cell_nor2.sym, xuất đủ 2 netlist chuẩn (pre-layout top_is_subckt=1 và LVS lvs_netlist=1), kiểm chứng bảng chân trị 4 tổ hợp trên Ngspice (sim/tb/tb_nor2.spice) khớp 100% và đo tphl/tplh tại 50% VDD (0.9 V) có CL = 10 fF.
Đầu vào: DECISIONS.md (mục A, B, C), TASKS.md, scripts/run_eda.sh, chuẩn xuất netlist đã chốt ở T11.
Hành động yêu cầu:
Ràng buộc: Mọi lệnh EDA chạy qua ./scripts/run_eda.sh kèm timeout (timeout 30–60 cho Xschem/Git; timeout 120 cho Ngspice). Không sửa PDK, không sudo, giữ sky130.lib.spice tt. Ghi nguyên văn lệnh, exit code và stdout/stderr vào logs/T13_cell_nor2.log.
Tạo schematic/cell/cell_nor2.sch (100% mức transistor):
Mạch CMOS tĩnh 4 transistor: 2 PMOS sky130_fd_pr/pfet_01v8.sym mắc nối tiếp kéo Y lên VDD qua 1 nút nội bộ (gate A, B; body nối VDD); 2 NMOS sky130_fd_pr/nfet_01v8.sym mắc song song kéo Y xuống GND (gate A, B; body nối GND).
Kích thước ban đầu theo DECISIONS.md mục C: L=0.15, Wn=0.42, Wp=0.84, nf=1, mult=1.
Đủ 5 chân: A (ipin), B (ipin), Y (opin), VDD (iopin), GND (iopin).
Tạo symbol schematic/cell/cell_nor2.sym:
type=subcircuit, format="@name @pinlist @symname", đủ 5 chân khớp tên chính xác: A, B, Y, VDD, GND ([XSCHEM Symbol Property Syntax](http://repo.hu/projects/xschem/xschem_man/symbol_property_syntax.html)).
Xuất 2 netlist chuẩn từ Xschem:
Pre-layout (top_is_subckt=1): sim/pre_layout/cell_nor2.spice
LVS (lvs_netlist=1): verification/lvs/cell_nor2_sch.spice
Ghi nguyên văn cả 2 file vào logs/T13_cell_nor2.log.
Tạo testbench sim/tb/tb_nor2.spice & chạy Ngspice (corner tt):
.include "../pre_layout/cell_nor2.spice", .lib /foss/pdks/sky130A/libs.tech/ngspice/sky130.lib.spice tt, VDD = 1.8 V, chân GND nối trực tiếp nút 0, tụ tải CL = 10 fF tại Y, tr = tf = 100 ps.
Chuỗi vector giữ mỗi trạng thái 20 ns phủ đủ 4 tổ hợp và cả 2 cạnh chuyển để đo tphl, tplh, ví dụ: (A,B) = 00 → 01 → 00 → 10 → 11 (tổng 100 ns).
.meas tran đo điện áp ổn định ở cuối mỗi khoảng giữ (y_00, y_01, y_00_back, y_10, y_11) và đo tphl (tại 00→01), tplh (tại 01→00) ở ngưỡng 0.9 V (50% VDD), nêu rõ cặp trig/targ.
Xuất sim/pre_layout/tb_nor2_wave.dat bằng wrdata.
Chạy: timeout 120 ./scripts/run_eda.sh 'ngspice -b -o logs/T13_ngspice.log sim/tb/tb_nor2.spice'.
Cập nhật tài liệu & Git:
Gắn git tag pass-T12 4abbdbfbf014008318699c3448ebb8af170b525b.
Viết reports/RR_T13.md (bảng chân trị expected vs actual, nguyên văn 2 file netlist và logs/T13_ngspice.log, file nguồn + dòng + lệnh).
Cập nhật TASKS.md (T12 → [x], T13 → [R]), STATE.md, CHANGELOG.md và commit "T13: schematic symbol cell_nor2 va mo phong bang chan tri".
Đầu ra bắt buộc (đường dẫn file):
schematic/cell/cell_nor2.sch, schematic/cell/cell_nor2.sym
sim/pre_layout/cell_nor2.spice, verification/lvs/cell_nor2_sch.spice
sim/tb/tb_nor2.spice, sim/pre_layout/tb_nor2_wave.dat
logs/T13_cell_nor2.log, logs/T13_ngspice.log
reports/RR_T13.md
Tiêu chí PASS (đo được):
schematic/cell/cell_nor2.sch chỉ dùng 4 transistor (2× pfet_01v8 W=0.84, L=0.15 nối tiếp + 2× nfet_01v8 W=0.42, L=0.15 song song); cell_nor2.sym đủ 5 chân khớp tên (A, B, Y, VDD, GND).
sim/pre_layout/cell_nor2.spice (đủ ad/as/pd/ps/nrd/nrs) và verification/lvs/cell_nor2_sch.spice (lvs_netlist=1) đều xuất tự động EXIT_CODE: 0, có .subckt cell_nor2 và .ends hợp lệ.
Ngspice chạy sim/tb/tb_nor2.spice trả EXIT_CODE: 0, không lỗi model/convergence.
Bảng chân trị trong logs/T13_ngspice.log khớp 100%: y_00 > 1.7 V, y_01 < 0.1 V, y_00_back > 1.7 V, y_10 < 0.1 V, y_11 < 0.1 V; có đủ giá trị dương của tphl và tplh tại 0.9 V kèm cặp trig/targ.
sim/pre_layout/tb_nor2_wave.dat > 0 B; đã gắn pass-T12, cập nhật TASKS.md (T12 → [x], T13 → [R]), STATE.md, CHANGELOG.md, reports/RR_T13.md và commit Git sạch.
Nguồn tài liệu tham chiếu:
[Run XSCHEM – Command Line Options](http://repo.hu/projects/xschem/xschem_man/run_xschem.html)
[XSCHEM Symbol Property Syntax](http://repo.hu/projects/xschem/xschem_man/symbol_property_syntax.html)
[ngspice tutorial for beginners](https://ngspice.sourceforge.io/ngspice-tutorial.html)
```


### [Sat Nov 28 23:38:40 +07 2026] Nguồn: USER (phán quyết T13 PASS + Task Card T14 từ Gemini)
```
PHÁN QUYẾT — T13
VERDICT | T13 | PASS
Bằng chứng đã kiểm:
[ĐO ĐƯỢC] logs/T13_cell_nor2.log (L1–28): xuất thành công cả 2 netlist từ schematic/cell/cell_nor2.sch (EXIT_CODE: 0): sim/pre_layout/cell_nor2.spice (784 B, top_is_subckt=1, đủ ad/as/pd/ps/nrd/nrs) và verification/lvs/cell_nor2_sch.spice (372 B, lvs_netlist=1); khớp cấu trúc 4 MOSFET CMOS tĩnh (2× pfet_01v8 W=0.84, L=0.15 nối tiếp qua net1 + 2× nfet_01v8 W=0.42, L=0.15 song song), đủ 5 chân A B Y VDD GND.
[ĐO ĐƯỢC] logs/T13_ngspice.log (L1–26) & logs/T13_cell_nor2.log (L29–81): ngspice -b -o logs/T13_ngspice.log sim/tb/tb_nor2.spice trả EXIT_CODE: 0, Using KLU as Direct Linear Solver, No. of Data Rows : 10032; bảng chân trị khớp 100%: y_00 = 1.80000e+00 V, y_01 = 1.21624e-06 V, y_00_back = 1.80000e+00 V, y_10 = 4.93226e-06 V, y_11 = 1.94174e-09 V; đo được tphl = 81.6695 ps (trig=2.00500e-08, targ=2.01317e-08) và tplh = 163.179 ps (trig=4.00500e-08, targ=4.02132e-08) tại 0.9 V, CL=10 fF.
[ĐO ĐƯỢC] logs/T13_cell_nor2.log (L75–82+): sim/pre_layout/tb_nor2_wave.dat (652145 B, 10033 dòng), gắn pass-T12, commit 180874509529b50709abea3b26e635d4d36a14b1 ("T13: schematic symbol cell_nor2 va mo phong bang chan tri", 15 files).
Sai lệch: Không có.
Điểm chưa xác minh: Chưa đọc trực tiếp nội dung schematic/cell/cell_nor2.sym, STATE.md, TASKS.md, CHANGELOG.md (xác nhận qua git log -n 1 --stat và tường thuật trong reports/RR_T13.md; cell_nor2.sym sẽ được xác minh phân cấp khi dùng ở T17).
Task tiếp theo: Chuyển sang Task Card T14 bên dưới.
TASK CARD — T14
Task ID: T14
Bước: P1 — Schematic + symbol mức transistor: cell_xor2 & kiểm chứng bảng chân trị (dep: T12)
Mục tiêu: Thiết kế schematic phân cấp mức transistor cho cổng XOR 2 ngõ vào schematic/cell/cell_xor2.sch ghép từ 4 instance cell/cell_nand2.sym (tổng 16 MOSFET CMOS tĩnh, không sụt ngưỡng, khớp phụ thuộc dep: T12 và T34 dep: T32 trong TASKS.md) cùng symbol đủ 5 chân (A, B, Y, VDD, GND) schematic/cell/cell_xor2.sym, xuất đủ 2 netlist chuẩn (pre-layout top_is_subckt=1 và LVS lvs_netlist=1), kiểm chứng bảng chân trị 4 tổ hợp trên Ngspice (sim/tb/tb_xor2.spice) khớp 100% và đo tplh/tphl tại 50% VDD (0.9 V) có CL = 10 fF.
Đầu vào: schematic/cell/cell_nand2.sch, schematic/cell/cell_nand2.sym (từ T12), DECISIONS.md, TASKS.md, scripts/run_eda.sh.
Hành động yêu cầu:
Ràng buộc: Mọi lệnh EDA chạy qua ./scripts/run_eda.sh kèm timeout (timeout 30–60 cho Xschem/Git; timeout 120 cho Ngspice). Không sửa PDK, không sudo, giữ sky130.lib.spice tt. Ghi nguyên văn lệnh, exit code và stdout/stderr vào logs/T14_cell_xor2.log.
Tạo schematic/cell/cell_xor2.sch (cấu trúc 4-NAND2 phân cấp, 100% MOSFET):
Đặt 4 instance cell/cell_nand2.sym (kết nối đủ VDD, GND tới từng instance):
X1: n1 = NAND(A, B)
X2: n2 = NAND(A, n1)
X3: n3 = NAND(B, n1)
X4: Y = NAND(n2, n3)
Đủ 5 chân ngoài: A (ipin), B (ipin), Y (opin), VDD (iopin), GND (iopin).
Tạo symbol schematic/cell/cell_xor2.sym:
type=subcircuit, format="@name @pinlist @symname", đủ 5 chân khớp tên chính xác: A, B, Y, VDD, GND ([XSCHEM Symbol Property Syntax](http://repo.hu/projects/xschem/xschem_man/symbol_property_syntax.html)).
Xuất 2 netlist chuẩn từ Xschem:
Pre-layout (top_is_subckt=1): sim/pre_layout/cell_xor2.spice (kiểm tra Xschem tự mở rộng * expanding symbol: cell/cell_nand2.sym và chứa .subckt cell_xor2 + .subckt cell_nand2 đầy đủ ad/as/pd/ps/nrd/nrs).
LVS (lvs_netlist=1): verification/lvs/cell_xor2_sch.spice.
Ghi nguyên văn cả 2 file vào logs/T14_cell_xor2.log.
Tạo testbench sim/tb/tb_xor2.spice & chạy Ngspice (corner tt):
.include "../pre_layout/cell_xor2.spice", .lib /foss/pdks/sky130A/libs.tech/ngspice/sky130.lib.spice tt, VDD = 1.8 V, chân GND nối trực tiếp nút 0, tụ tải CL = 10 fF tại Y, tr = tf = 100 ps.
Chuỗi vector giữ mỗi trạng thái 20 ns phủ đủ 4 tổ hợp và cả 2 cạnh chuyển 0→1, 1→0, ví dụ: (A,B) = 00 → 01 → 11 → 10 → 00 (tổng 100 ns).
.meas tran đo điện áp ổn định ở cuối mỗi khoảng giữ (y_00, y_01, y_11, y_10, y_00_back) và đo tplh (tại 00→01), tphl (tại 01→11) ở ngưỡng 0.9 V (50% VDD), nêu rõ cặp trig/targ.
Xuất sim/pre_layout/tb_xor2_wave.dat bằng wrdata.
Chạy: timeout 120 ./scripts/run_eda.sh 'ngspice -b -o logs/T14_ngspice.log sim/tb/tb_xor2.spice'.
Cập nhật tài liệu & Git:
Gắn git tag pass-T13 180874509529b50709abea3b26e635d4d36a14b1.
Viết reports/RR_T14.md (bảng chân trị expected vs actual, nguyên văn 2 file netlist và logs/T14_ngspice.log, tổng số transistor = 16 kiểm từ netlist, file nguồn + dòng + lệnh).
Cập nhật TASKS.md (T13 → [x], T14 → [R]), STATE.md, CHANGELOG.md và commit "T14: schematic symbol cell_xor2 va mo phong bang chan tri".
Đầu ra bắt buộc (đường dẫn file):
schematic/cell/cell_xor2.sch, schematic/cell/cell_xor2.sym
sim/pre_layout/cell_xor2.spice, verification/lvs/cell_xor2_sch.spice
sim/tb/tb_xor2.spice, sim/pre_layout/tb_xor2_wave.dat
logs/T14_cell_xor2.log, logs/T14_ngspice.log
reports/RR_T14.md
Tiêu chí PASS (đo được):
schematic/cell/cell_xor2.sch ghép đúng 4 instance cell/cell_nand2.sym (không dùng standard cell; tổng 16 MOSFET mức transistor); cell_xor2.sym đủ 5 chân khớp tên (A, B, Y, VDD, GND).
sim/pre_layout/cell_xor2.spice (mở rộng đúng cell_nand2 kèm ad/as/pd/ps/nrd/nrs) và verification/lvs/cell_xor2_sch.spice (lvs_netlist=1) đều xuất tự động EXIT_CODE: 0, không báo IS MISSING.
Ngspice chạy sim/tb/tb_xor2.spice trả EXIT_CODE: 0, không lỗi model/convergence.
Bảng chân trị trong logs/T14_ngspice.log khớp 100%: y_00 < 0.1 V, y_01 > 1.7 V, y_11 < 0.1 V, y_10 > 1.7 V, y_00_back < 0.1 V; có đủ giá trị dương của tplh và tphl tại 0.9 V kèm cặp trig/targ.
sim/pre_layout/tb_xor2_wave.dat > 0 B; đã gắn pass-T13, cập nhật TASKS.md (T13 → [x], T14 → [R]), STATE.md, CHANGELOG.md, reports/RR_T14.md và commit Git sạch.
Nguồn tài liệu tham chiếu:
[Run XSCHEM – Command Line Options](http://repo.hu/projects/xschem/xschem_man/run_xschem.html)
[XSCHEM Symbol Property Syntax](http://repo.hu/projects/xschem/xschem_man/symbol_property_syntax.html)
[ngspice tutorial for beginners](https://ngspice.sourceforge.io/ngspice-tutorial.html)
```


### [Sun Nov 29 12:26:36 +07 2026] Nguồn: USER (phán quyết T14 PASS + Task Card T15 từ Gemini)
```
PHÁN QUYẾT — T14
VERDICT | T14 | PASS
Bằng chứng đã kiểm:
[ĐO ĐƯỢC] logs/T14_cell_xor2.log (L53–103): sau khi sửa nối dây vật lý rail VDD/GND, xuất thành công 2 netlist từ schematic/cell/cell_xor2.sch (EXIT_CODE: 0): sim/pre_layout/cell_xor2.spice (1161 B, top_is_subckt=1, đủ ad/as/pd/ps/nrd/nrs) và verification/lvs/cell_xor2_sch.spice (749 B, lvs_netlist=1); mở rộng đúng cell/cell_nand2.sym, cả 4 instance X1–X4 nối đúng VDD GND cell_nand2 (tổng 4 × 4 = 16 MOSFET), đủ 5 chân A B Y VDD GND.
[ĐO ĐƯỢC] logs/T14_ngspice.log (L1–26) & logs/T14_cell_xor2.log (L104–156): ngspice -b -o logs/T14_ngspice.log sim/tb/tb_xor2.spice trả EXIT_CODE: 0, Using KLU as Direct Linear Solver, No. of Data Rows : 10032; bảng chân trị khớp 100%: y_00 = 4.86521e-06 V, y_01 = 1.80000e+00 V, y_11 = 5.14466e-06 V, y_10 = 1.80000e+00 V, y_00_back = 4.86533e-06 V; đo được tplh = 146.243 ps (trig=2.00500e-08, targ=2.01962e-08) và tphl = 218.083 ps (trig=4.00500e-08, targ=4.02681e-08) tại 0.9 V, CL=10 fF.
[ĐO ĐƯỢC] logs/T14_cell_xor2.log (L150–157+): sim/pre_layout/tb_xor2_wave.dat (652145 B, 10033 dòng), gắn pass-T13, commit 02aa302ce7559d68e73b46b4806cd5190073b3bc ("T14: schematic symbol cell_xor2 va mo phong bang chan tri", 15 files).
Sai lệch: Không có.
Điểm chưa xác minh: Chưa đọc trực tiếp nội dung schematic/cell/cell_xor2.sym, STATE.md, TASKS.md, CHANGELOG.md (xác nhận qua git log -n 1 --stat và tường thuật trong reports/RR_T14.md; cell_xor2.sym sẽ được kiểm chứng phân cấp khi dùng ở T16/T17).
Task tiếp theo: Chuyển sang Task Card T15 bên dưới.
TASK CARD — T15
Task ID: T15
Bước: P1 — Schematic + symbol mức transistor: cell_mux2 (Transmission Gate) & kiểm chứng 8 tổ hợp (dep: T11)
Mục tiêu: Thiết kế schematic mức transistor 4-MOSFET cho bộ dồn kênh 2:1 dùng Transmission Gate schematic/cell/cell_mux2.sch (nhận sẵn cả S và SB để dùng chung inverter tạo S đảo ở mức top đúng theo DECISIONS.md mục C) cùng symbol đủ 7 chân (D0, D1, S, SB, Y, VDD, GND) schematic/cell/cell_mux2.sym, xuất đủ 2 netlist chuẩn (pre-layout top_is_subckt=1 và LVS lvs_netlist=1), kiểm chứng đủ 8 tổ hợp bảng chân trị (S, D0, D1) trên Ngspice (sim/tb/tb_mux2.spice, tạo SB bằng cell_inv từ T11) và đo delay tại 0.9 V có CL = 10 fF.
Đầu vào: DECISIONS.md (mục C: MUX2 bằng transmission gate, inverter tạo S đảo dùng chung ở mức top, L=0.15, Wn=0.42, Wp=0.84, VDD=1.8 V, CL=10 fF, tr=tf=100 ps), sim/pre_layout/cell_inv.spice (từ T11), TASKS.md, scripts/run_eda.sh.
Hành động yêu cầu:
Ràng buộc: Mọi lệnh EDA chạy qua ./scripts/run_eda.sh kèm timeout (timeout 30–60 cho Xschem/Git; timeout 120 cho Ngspice). Không sửa PDK, không sudo, giữ sky130.lib.spice tt. Ghi nguyên văn lệnh, exit code và stdout/stderr vào logs/T15_cell_mux2.log.
Tạo schematic/cell/cell_mux2.sch (100% mức transistor, 4 MOSFET):
TG0 (chọn D0 khi S=0, SB=1):
XMn0 (sky130_fd_pr/nfet_01v8.sym, W=0.42, L=0.15, nf=1, mult=1): D/S nối D0 và Y, gate = SB, body = GND.
XMp0 (sky130_fd_pr/pfet_01v8.sym, W=0.84, L=0.15, nf=1, mult=1): D/S nối D0 và Y, gate = S, body = VDD.
TG1 (chọn D1 khi S=1, SB=0):
XMn1 (sky130_fd_pr/nfet_01v8.sym, W=0.42, L=0.15, nf=1, mult=1): D/S nối D1 và Y, gate = S, body = GND.
XMp1 (sky130_fd_pr/pfet_01v8.sym, W=0.84, L=0.15, nf=1, mult=1): D/S nối D1 và Y, gate = SB, body = VDD.
Đủ 7 chân: D0 (ipin), D1 (ipin), S (ipin), SB (ipin), Y (opin), VDD (iopin), GND (iopin). Nối dây vật lý toàn bộ chân nguồn/tín hiệu (tránh lỗi nút nổi như lượt 1 T14).
Tạo symbol schematic/cell/cell_mux2.sym:
type=subcircuit, format="@name @pinlist @symname", đủ 7 chân khớp chính xác tên: D0, D1, S, SB, Y, VDD, GND ([XSCHEM Symbol Property Syntax](http://repo.hu/projects/xschem/xschem_man/symbol_property_syntax.html)).
Xuất 2 netlist chuẩn từ Xschem:
Pre-layout (top_is_subckt=1): sim/pre_layout/cell_mux2.spice
LVS (lvs_netlist=1): verification/lvs/cell_mux2_sch.spice
Ghi nguyên văn cả 2 file vào logs/T15_cell_mux2.log.
Tạo testbench sim/tb/tb_mux2.spice & chạy Ngspice (corner tt):
.include "../pre_layout/cell_inv.spice" và .include "../pre_layout/cell_mux2.spice", .lib /foss/pdks/sky130A/libs.tech/ngspice/sky130.lib.spice tt, VDD = 1.8 V, chân GND nối nút 0, tụ tải CL = 10 fF tại Y, tr = tf = 100 ps.
Tạo tín hiệu SB bằng 1 instance Xinv_s S SB VDD 0 cell_inv (kiểm chứng thực tế độ lệch pha S/SB từ inverter ngoài).
Phủ đủ 8 tổ hợp bảng chân trị (S, D0, D1) (mỗi vector giữ 20 ns, tổng 160 ns–180 ns):000 → 001 → 010 → 011 → 100 → 101 → 110 → 111 (có thể thêm 1 bước chuyển S ở cuối hoặc chọn thứ tự có đủ chuyển 0→1 và 1→0 trên Y theo cả D và S).
Dùng .meas tran đo điện áp ổn định ở cuối mỗi khoảng giữ cho đủ 8 tổ hợp (y_000 ... y_111, kiểm chứng full rail-to-rail < 0.1 V và > 1.7 V) và đo ít nhất 1 cặp tplh, tphl tại 0.9 V (50% VDD), nêu rõ cặp trig/targ.
Xuất sim/pre_layout/tb_mux2_wave.dat bằng wrdata.
Chạy: timeout 120 ./scripts/run_eda.sh 'ngspice -b -o logs/T15_ngspice.log sim/tb/tb_mux2.spice'.
Cập nhật tài liệu & Git:
Gắn git tag pass-T14 02aa302ce7559d68e73b46b4806cd5190073b3bc.
Viết reports/RR_T15.md (bảng chân trị 8 tổ hợp expected vs actual, nguyên văn 2 netlist và logs/T15_ngspice.log, đếm thiết bị = 4 MOSFET, file nguồn + dòng + lệnh).
Cập nhật TASKS.md (T14 → [x], T15 → [R]), STATE.md, CHANGELOG.md và commit "T15: schematic symbol cell_mux2 TG va mo phong 8 to hop".
Đầu ra bắt buộc (đường dẫn file):
schematic/cell/cell_mux2.sch, schematic/cell/cell_mux2.sym
sim/pre_layout/cell_mux2.spice, verification/lvs/cell_mux2_sch.spice
sim/tb/tb_mux2.spice, sim/pre_layout/tb_mux2_wave.dat
logs/T15_cell_mux2.log, logs/T15_ngspice.log
reports/RR_T15.md
Tiêu chí PASS (đo được):
schematic/cell/cell_mux2.sch chỉ dùng 4 transistor (2× pfet_01v8 W=0.84, L=0.15 + 2× nfet_01v8 W=0.42, L=0.15, 2 transmission gate); cell_mux2.sym đủ 7 chân khớp tên (D0, D1, S, SB, Y, VDD, GND).
sim/pre_layout/cell_mux2.spice (đủ ad/as/pd/ps/nrd/nrs) và verification/lvs/cell_mux2_sch.spice (lvs_netlist=1) đều xuất tự động EXIT_CODE: 0, có .subckt cell_mux2 và .ends hợp lệ.
Ngspice chạy sim/tb/tb_mux2.spice trả EXIT_CODE: 0, không lỗi model/convergence.
Đủ 8 tổ hợp (S, D0, D1) trong logs/T15_ngspice.log khớp 100% (< 0.1 V khi logic 0, > 1.7 V khi logic 1, không sụt ngưỡng, không rò từ kênh không chọn); có đủ giá trị dương đo được của tplh và tphl tại 0.9 V kèm cặp trig/targ.
sim/pre_layout/tb_mux2_wave.dat > 0 B; đã gắn pass-T14, cập nhật TASKS.md (T14 → [x], T15 → [R]), STATE.md, CHANGELOG.md, reports/RR_T15.md và commit Git sạch.
Nguồn tài liệu tham chiếu:
[Run XSCHEM – Command Line Options](http://repo.hu/projects/xschem/xschem_man/run_xschem.html)
[XSCHEM Symbol Property Syntax](http://repo.hu/projects/xschem/xschem_man/symbol_property_syntax.html)
[ngspice tutorial for beginners](https://ngspice.sourceforge.io/ngspice-tutorial.html)
```


### [Sun Nov 29 12:37:06 +07 2026] Nguồn: USER (phán quyết T15 PASS + Task Card T16 từ Gemini)
```
PHÁN QUYẾT — T15
VERDICT | T15 | PASS
Bằng chứng đã kiểm:
[ĐO ĐƯỢC] logs/T15_cell_mux2.log (L1–28): xuất thành công 2 netlist từ schematic/cell/cell_mux2.sch (EXIT_CODE: 0): sim/pre_layout/cell_mux2.spice (796 B, top_is_subckt=1, đủ ad/as/pd/ps/nrd/nrs) và verification/lvs/cell_mux2_sch.spice (384 B, lvs_netlist=1); khớp cấu trúc 4 MOSFET Transmission Gate (XMp0 Y S D0 VDD, XMn0 D0 SB Y GND, XMp1 D1 SB Y VDD, XMn1 Y S D1 GND, Wp=0.84, Wn=0.42, L=0.15), đủ 7 chân D0 D1 S SB Y VDD GND.
[ĐO ĐƯỢC] logs/T15_ngspice.log (L1–30) & logs/T15_cell_mux2.log (L29–85): ngspice -b -o logs/T15_ngspice.log sim/tb/tb_mux2.spice (tạo SB qua cell_inv) trả EXIT_CODE: 0, Using KLU as Direct Linear Solver, No. of Data Rows : 16050; đủ 8 tổ hợp (S,D0,D1) khớp 100% và full rail-to-rail (y_000 = 7.25664e-09 V, y_001 = 1.21975e-06 V, y_010 = 1.80000e+00 V, y_011 = 1.80000e+00 V, y_100 = 8.77408e-09 V, y_101 = 1.80000e+00 V, y_110 = 1.21975e-06 V, y_111 = 1.80000e+00 V); đo được tplh = 58.0190 ps, tphl = 57.6770 ps, tphl_sel = 78.3768 ps tại 0.9 V, CL=10 fF.
[ĐO ĐƯỢC] logs/T15_cell_mux2.log (L79–86+): sim/pre_layout/tb_mux2_wave.dat (1556947 B, 16051 dòng), gắn pass-T14, commit c55b9997cb7719fc2caaa64948d727e82200801a ("T15: schematic symbol cell_mux2 TG va mo phong 8 to hop", 15 files).
Sai lệch: Không có.
Điểm chưa xác minh: Chưa đọc trực tiếp nội dung schematic/cell/cell_mux2.sym, STATE.md, TASKS.md, CHANGELOG.md (xác nhận qua git log -n 1 --stat và tường thuật trong reports/RR_T15.md; cell_mux2.sym sẽ được kiểm chứng phân cấp ở T17).
Task tiếp theo: Chuyển sang Task Card T16 bên dưới.
TASK CARD — T16
Task ID: T16
Bước: P1 — Schematic + symbol mức transistor: cell_fa (Full Adder 1 bit) & kiểm chứng 8 tổ hợp (dep: T14)
Mục tiêu: Thiết kế schematic phân cấp mức transistor cho bộ cộng toàn phần 1 bit schematic/cell/cell_fa.sch ghép từ 2× cell/cell_xor2.sym + 3× cell/cell_nand2.sym (tổng 44 MOSFET CMOS tĩnh, khớp phụ thuộc dep: T14 và T36 dep: T16, T34 trong TASKS.md) cùng symbol đủ 7 chân (A, B, Cin, Sum, Cout, VDD, GND) schematic/cell/cell_fa.sym, xuất đủ 2 netlist chuẩn (pre-layout top_is_subckt=1 và LVS lvs_netlist=1), kiểm chứng đủ 8 tổ hợp bảng chân trị (A, B, Cin) cho cả Sum và Cout trên Ngspice (sim/tb/tb_fa.spice) khớp 100% và đo delay tại 0.9 V có CL = 10 fF trên cả Sum và Cout.
Đầu vào: schematic/cell/cell_xor2.{sch,sym} (từ T14), schematic/cell/cell_nand2.{sch,sym} (từ T12), DECISIONS.md, TASKS.md, scripts/run_eda.sh.
Hành động yêu cầu:
Ràng buộc: Mọi lệnh EDA chạy qua ./scripts/run_eda.sh kèm timeout (timeout 30–60 cho Xschem/Git; timeout 120 cho Ngspice). Không sửa PDK, không sudo, giữ sky130.lib.spice tt. Nối dây vật lý rail VDD/GND tới toàn bộ instance con (tránh lỗi nút nổi). Ghi nguyên văn lệnh, exit code và stdout/stderr vào logs/T16_cell_fa.log.
Tạo schematic/cell/cell_fa.sch (phân cấp 2× cell_xor2 + 3× cell_nand2, 44 MOSFET):
Xxor1: p = A ⊕ B (cell/cell_xor2.sym)
Xxor2: Sum = p ⊕ Cin (cell/cell_xor2.sym)
Xnand1: n_ab = NAND(A, B) (cell/cell_nand2.sym)
Xnand2: n_pc = NAND(p, Cin) (cell/cell_nand2.sym)
Xnand3: Cout = NAND(n_ab, n_pc) = (A·B) + ((A⊕B)·Cin) (cell/cell_nand2.sym)
Đủ 7 chân ngoài: A (ipin), B (ipin), Cin (ipin), Sum (opin), Cout (opin), VDD (iopin), GND (iopin).
Tạo symbol schematic/cell/cell_fa.sym:
type=subcircuit, format="@name @pinlist @symname", đủ 7 chân khớp chính xác tên: A, B, Cin, Sum, Cout, VDD, GND ([XSCHEM Symbol Property Syntax](http://repo.hu/projects/xschem/xschem_man/symbol_property_syntax.html)).
Xuất 2 netlist chuẩn từ Xschem:
Pre-layout (top_is_subckt=1): sim/pre_layout/cell_fa.spice (xác nhận Xschem mở rộng đúng cả cell_xor2 và cell_nand2 kèm ad/as/pd/ps/nrd/nrs, không có IS MISSING, mọi instance nối đúng VDD GND).
LVS (lvs_netlist=1): verification/lvs/cell_fa_sch.spice.
Ghi nguyên văn cả 2 file vào logs/T16_cell_fa.log.
Tạo testbench sim/tb/tb_fa.spice & chạy Ngspice (corner tt):
.include "../pre_layout/cell_fa.spice", .lib /foss/pdks/sky130A/libs.tech/ngspice/sky130.lib.spice tt, VDD = 1.8 V, chân GND nối nút 0, tụ tải CL = 10 fF tại cả Sum và Cout, tr = tf = 100 ps.
Phủ đủ 8 tổ hợp bảng chân trị (A, B, Cin) = 000 → 001 → 010 → 011 → 100 → 101 → 110 → 111, mỗi vector giữ 20 ns (tổng 160 ns).
.meas tran đo điện áp ổn định ở cuối mỗi khoảng giữ cho đủ 8 tổ hợp của cả Sum (sum_000...sum_111) và Cout (cout_000...cout_111), kèm đo delay tại 0.9 V (50% VDD):
t_cin_cout_lh: Cin lên → Cout lên (tại 010→011, đường lan truyền carry)
t_cin_sum_lh: Cin lên → Sum lên (tại 000→001)
t_cin_sum_hl: Cin lên → Sum xuống (tại 010→011)
Ghi rõ cặp trig/targ cho từng số đo.
Xuất sim/pre_layout/tb_fa_wave.dat bằng wrdata.
Chạy: timeout 120 ./scripts/run_eda.sh 'ngspice -b -o logs/T16_ngspice.log sim/tb/tb_fa.spice'.
Cập nhật tài liệu & Git:
Gắn git tag pass-T15 c55b9997cb7719fc2caaa64948d727e82200801a.
Viết reports/RR_T16.md (bảng chân trị 8 tổ hợp expected vs actual cho cả Sum và Cout, đếm thiết bị = 44 MOSFET từ netlist, nguyên văn 2 netlist và logs/T16_ngspice.log, file nguồn + dòng + lệnh).
Cập nhật TASKS.md (T15 → [x], T16 → [R]), STATE.md, CHANGELOG.md và commit "T16: schematic symbol cell_fa va mo phong 8 to hop".
Đầu ra bắt buộc (đường dẫn file):
schematic/cell/cell_fa.sch, schematic/cell/cell_fa.sym
sim/pre_layout/cell_fa.spice, verification/lvs/cell_fa_sch.spice
sim/tb/tb_fa.spice, sim/pre_layout/tb_fa_wave.dat
logs/T16_cell_fa.log, logs/T16_ngspice.log
reports/RR_T16.md
Tiêu chí PASS (đo được):
schematic/cell/cell_fa.sch ghép đúng 2× cell/cell_xor2.sym + 3× cell/cell_nand2.sym (tổng 44 MOSFET mức transistor, không dùng standard cell); cell_fa.sym đủ 7 chân khớp tên (A, B, Cin, Sum, Cout, VDD, GND).
sim/pre_layout/cell_fa.spice (đủ ad/as/pd/ps/nrd/nrs) và verification/lvs/cell_fa_sch.spice (lvs_netlist=1) đều xuất tự động EXIT_CODE: 0, mở rộng đủ cell_xor2 và cell_nand2, không có IS MISSING hay nút nguồn nổi.
Ngspice chạy sim/tb/tb_fa.spice trả EXIT_CODE: 0, không lỗi model/convergence.
Đủ 8 tổ hợp (A, B, Cin) của cả Sum và Cout trong logs/T16_ngspice.log khớp 100% (< 0.1 V khi logic 0, > 1.7 V khi logic 1); có đủ 3 giá trị dương đo được t_cin_cout_lh, t_cin_sum_lh, t_cin_sum_hl tại 0.9 V kèm cặp trig/targ.
sim/pre_layout/tb_fa_wave.dat > 0 B; đã gắn pass-T15, cập nhật TASKS.md (T15 → [x], T16 → [R]), STATE.md, CHANGELOG.md, reports/RR_T16.md và commit Git sạch.
Nguồn tài liệu tham chiếu:
[Run XSCHEM – Command Line Options](http://repo.hu/projects/xschem/xschem_man/run_xschem.html)
[XSCHEM Symbol Property Syntax](http://repo.hu/projects/xschem/xschem_man/symbol_property_syntax.html)
[ngspice tutorial for beginners](https://ngspice.sourceforge.io/ngspice-tutorial.html)
```


### [Sun Nov 29 12:52:34 +07 2026] Nguồn: USER (phán quyết T16 PASS + Task Card T17 từ Gemini)
```
PHÁN QUYẾT — T16
VERDICT | T16 | PASS
Bằng chứng đã kiểm:
[ĐO ĐƯỢC] logs/T16_cell_fa.log (L1–78): xuất thành công 2 netlist từ schematic/cell/cell_fa.sch (EXIT_CODE: 0): sim/pre_layout/cell_fa.spice (1609 B, top_is_subckt=1, đủ ad/as/pd/ps/nrd/nrs) và verification/lvs/cell_fa_sch.spice (1197 B, lvs_netlist=1); mở rộng đúng 2× cell_xor2 + 3× cell_nand2 (tổng 2×16 + 3×4 = 44 MOSFET), cả 5 instance nối đúng VDD GND, đủ 7 chân A B Cin Sum Cout VDD GND.
[ĐO ĐƯỢC] logs/T16_ngspice.log (L1–38) & logs/T16_cell_fa.log (L79–143): ngspice -b -o logs/T16_ngspice.log sim/tb/tb_fa.spice trả EXIT_CODE: 0, Using KLU as Direct Linear Solver, No. of Data Rows : 16050; đủ 8 tổ hợp (A,B,Cin) của cả Sum và Cout khớp 100% (1.80000e+00 V / ≤ 4.86618e-06 V); đo được t_cin_cout_lh = 146.711 ps, t_cin_sum_lh = 146.244 ps, t_cin_sum_hl = 217.539 ps tại 0.9 V, CL=10 fF.
[ĐO ĐƯỢC] logs/T16_cell_fa.log (L137–144+): sim/pre_layout/tb_fa_wave.dat (1556947 B, 16051 dòng), gắn pass-T15, commit 34f37e77ac432f6836fbee476e68fe40d27a0a02 ("T16: schematic symbol cell_fa va mo phong 8 to hop", 15 files).
Sai lệch: Không có.
Điểm chưa xác minh: Chưa đọc trực tiếp nội dung schematic/cell/cell_fa.sym, STATE.md, TASKS.md, CHANGELOG.md (cell_fa.sym sẽ được kiểm chứng phân cấp trực tiếp trong T17).
Task tiếp theo: Chuyển sang Task Card T17 bên dưới.
TASK CARD — T17
Task ID: T17
Bước: P1 — Schematic + symbol phân cấp: slice_alu1b (1-bit ALU slice) & kiểm chứng đủ 8 phép (dep: T12–T16)
Mục tiêu: Thiết kế schematic phân cấp schematic/slice/slice_alu1b.sch và symbol đủ 15 chân schematic/slice/slice_alu1b.sym ghép hoàn toàn từ 6 cell cơ sở đã PASS (cell_inv, cell_nand2, cell_nor2, cell_xor2, cell_mux2, cell_fa) theo đúng kiến trúc DECISIONS.md, xuất đủ 2 netlist chuẩn (pre-layout top_is_subckt=1 và LVS lvs_netlist=1), kiểm chứng trên Ngspice (sim/tb/tb_slice_alu1b.spice) đúng cả 8 phép (ADD, SUB, AND, OR, XOR, NOT, SHL, SHR) và đếm tổng số thiết bị từ netlist.
Đầu vào: schematic/cell/{cell_inv,cell_nand2,cell_nor2,cell_xor2,cell_mux2,cell_fa}.{sch,sym} (từ T11–T16), DECISIONS.md (mục A, B, C), TASKS.md, scripts/run_eda.sh.
Hành động yêu cầu:
Ràng buộc: Mọi lệnh EDA chạy qua ./scripts/run_eda.sh kèm timeout (timeout 60 cho Xschem/Git; timeout 180 cho Ngspice vì mạch 118 MOSFET). Không sửa PDK, không sudo, giữ sky130.lib.spice tt. Nối dây vật lý rail VDD/GND (hoặc devices/lab_pin.sym kiểm chứng không sinh nút nổi). Ghi nguyên văn lệnh, exit code và stdout/stderr vào logs/T17_slice_alu1b.log.
Tạo schematic/slice/slice_alu1b.sch (phân cấp 100% từ 6 cell đã PASS):
Đường cộng/trừ (chia sẻ bộ cộng theo DECISIONS.md mục A):
Xxor_b: B_mod = cell_xor2(B, S0)
Xfa: sum_i, Cout = cell_fa(A, B_mod, Cin) (chân Cout xuất thô để nối tiếp sang Cin slice kế tiếp; mạch gate Cout = 0 khi không phải ADD/SUB sẽ đặt duy nhất 1 lần ở top_alu4 T18)
Khối logic (dùng A, B gốc theo DECISIONS.md mục A):
Xnand_and + Xinv_and: y_and = INV(NAND(A, B))
Xnor_or + Xinv_or: y_or = INV(NOR(A, B))
Xxor_log: y_xor = cell_xor2(A, B)
Xinv_not: y_not = cell_inv(A) (không dùng B)
Cây MUX 8:1 bằng cell_mux2 (TG) + buffer 2 inverter ở ngõ ra (DECISIONS.md mục A & C):
Tầng 1 (chọn S0, S0B, 3× cell_mux2 — nhánh 00x nối thẳng sum_i vào tầng 2 vì cả 000 ADD và 001 SUB đều chọn sum_i):
Xmux_01: m0_1 = MUX2(y_and, y_or, S0, S0B) (010 AND / 011 OR)
Xmux_10: m0_2 = MUX2(y_xor, y_not, S0, S0B) (100 XOR / 101 NOT)
Xmux_11: m0_3 = MUX2(A_prev, A_next, S0, S0B) (110 SHL / 111 SHR)
Tầng 2 (chọn S1, S1B, 2× cell_mux2):
Xmux_l2_0: m1_0 = MUX2(sum_i, m0_1, S1, S1B)
Xmux_l2_1: m1_1 = MUX2(m0_2, m0_3, S1, S1B)
Tầng 3 (chọn S2, S2B, 1× cell_mux2):
Xmux_l3: mux_out = MUX2(m1_0, m1_1, S2, S2B)
Buffer ngõ ra 2 tầng inverter (DECISIONS.md mục C):
Xbuf1: buf_n = cell_inv(mux_out)
Xbuf2: Result = cell_inv(buf_n)
Đủ 15 chân ngoài: A, B, Cin, A_prev, A_next, S0, S1, S2, S0B, S1B, S2B (ipin), Result, Cout (opin), VDD, GND (iopin).
Tạo symbol schematic/slice/slice_alu1b.sym:
type=subcircuit, format="@name @pinlist @symname", đủ 15 chân khớp tên chính xác với slice_alu1b.sch ([XSCHEM Symbol Property Syntax](http://repo.hu/projects/xschem/xschem_man/symbol_property_syntax.html)).
Xuất 2 netlist chuẩn từ Xschem:
Pre-layout (top_is_subckt=1): sim/pre_layout/slice_alu1b.spice
LVS (lvs_netlist=1): verification/lvs/slice_alu1b_sch.spice
Xác nhận trong logs/T17_slice_alu1b.log: EXIT_CODE: 0, mở rộng đủ cả 6 subcircuit con (cell_inv, cell_nand2, cell_nor2, cell_xor2, cell_mux2, cell_fa), không có IS MISSING, mọi instance nối đúng VDD GND, và đếm tổng MOSFET (= 118 MOSFET).
Tạo testbench sim/tb/tb_slice_alu1b.spice & chạy Ngspice (corner tt):
.include "../pre_layout/slice_alu1b.spice", .lib /foss/pdks/sky130A/libs.tech/ngspice/sky130.lib.spice tt, VDD = 1.8 V, chân GND nối nút 0, tụ tải CL = 10 fF tại cả Result và Cout, tr = tf = 100 ps, giữ mỗi vector 20 ns.
Tạo S0B, S1B, S2B từ S0, S1, S2 bằng 3 instance cell_inv (mô phỏng đúng inverter dùng chung mức top).
Chuỗi vector kiểm chứng đủ cả 8 phép (tối thiểu 12 vector, giữ 20 ns/vector = 240 ns), bao gồm:
000 ADD: ít nhất 2 vector (có Cout=0 và Cout=1)
001 SUB: ít nhất 2 vector (có Cout=1 không mượn và Cout=0 có mượn)
010 AND: kiểm cả ngõ ra 1 (1,1) và 0 (1,0)
011 OR: kiểm cả ngõ ra 1 (0,1) và 0 (0,0)
100 XOR: kiểm cả ngõ ra 1 (1,0) và 0 (1,1)
101 NOT: kiểm với B=0 và B=1 (ví dụ A=0, B=0 → 1 và A=0, B=1 → 1, hoặc A=1, B=0 → 0) để chứng minh không phụ thuộc B
110 SHL: đặt A_prev ≠ A, A_next để xác nhận chọn đúng A_prev
111 SHR: đặt A_next ≠ A, A_prev để xác nhận chọn đúng A_next
.meas tran đo v(Result) và v(Cout) ở cuối mỗi khoảng giữ 20 ns cho mọi vector.
Xuất sim/pre_layout/tb_slice_alu1b_wave.dat bằng wrdata.
Chạy: timeout 180 ./scripts/run_eda.sh 'ngspice -b -o logs/T17_ngspice.log sim/tb/tb_slice_alu1b.spice'.
Cập nhật tài liệu & Git:
Gắn git tag pass-T16 34f37e77ac432f6836fbee476e68fe40d27a0a02.
Viết reports/RR_T17.md (bảng expected vs actual đủ 8 phép, bảng đếm thiết bị từ netlist, trích slice_alu1b.spice và logs/T17_ngspice.log, file nguồn + dòng + lệnh).
Cập nhật TASKS.md (T16 → [x], T17 → [R]), STATE.md, CHANGELOG.md và commit "T17: schematic symbol slice_alu1b va mo phong du 8 phep".
Đầu ra bắt buộc (đường dẫn file):
schematic/slice/slice_alu1b.sch, schematic/slice/slice_alu1b.sym
sim/pre_layout/slice_alu1b.spice, verification/lvs/slice_alu1b_sch.spice
sim/tb/tb_slice_alu1b.spice, sim/pre_layout/tb_slice_alu1b_wave.dat
logs/T17_slice_alu1b.log, logs/T17_ngspice.log
reports/RR_T17.md
Tiêu chí PASS (đo được):
schematic/slice/slice_alu1b.sch ghép hoàn toàn từ 6 cell đã PASS (cell_inv, cell_nand2, cell_nor2, cell_xor2, cell_mux2, cell_fa), tổng 118 MOSFET mức transistor; slice_alu1b.sym đủ 15 chân khớp tên.
sim/pre_layout/slice_alu1b.spice (top_is_subckt=1) và verification/lvs/slice_alu1b_sch.spice (lvs_netlist=1) đều xuất tự động EXIT_CODE: 0, mở rộng đủ 6 cell con, không có IS MISSING hay nút nguồn nổi.
Ngspice chạy sim/tb/tb_slice_alu1b.spice trả EXIT_CODE: 0, không lỗi model/convergence.
100% vector phủ đủ 8 phép (ADD, SUB, AND, OR, XOR, NOT độc lập B, SHL theo A_prev, SHR theo A_next) trong logs/T17_ngspice.log khớp kỳ vọng (< 0.1 V cho logic 0, > 1.7 V cho logic 1).
sim/pre_layout/tb_slice_alu1b_wave.dat > 0 B; đã gắn pass-T16, cập nhật TASKS.md (T16 → [x], T17 → [R]), STATE.md, CHANGELOG.md, reports/RR_T17.md và commit Git sạch.
Nguồn tài liệu tham chiếu:
[Run XSCHEM – Command Line Options](http://repo.hu/projects/xschem/xschem_man/run_xschem.html)
[XSCHEM Symbol Property Syntax](http://repo.hu/projects/xschem/xschem_man/symbol_property_syntax.html)
[ngspice tutorial for beginners](https://ngspice.sourceforge.io/ngspice-tutorial.html)
```

[Sun Nov 29 13:01:09 +07 2026]
PHÁN QUYẾT — T17
VERDICT | T17 | PASS
Bằng chứng đã kiểm:
[ĐO ĐƯỢC] logs/T17_slice_alu1b.log (L1–148): xuất thành công 2 netlist từ schematic/slice/slice_alu1b.sch (EXIT_CODE: 0): sim/pre_layout/slice_alu1b.spice (4999 B, top_is_subckt=1, đủ ad/as/pd/ps/nrd/nrs) và verification/lvs/slice_alu1b_sch.spice (3557 B, lvs_netlist=1); mở rộng đủ cả 6 cell con (cell_inv, cell_nand2, cell_nor2, cell_xor2, cell_mux2, cell_fa), 16 instance con nối đúng VDD GND (tổng 118 MOSFET), đủ 15 chân A B Cin A_prev A_next S0 S1 S2 S0B S1B S2B Result Cout VDD GND, không có IS MISSING.
[ĐO ĐƯỢC] logs/T17_ngspice.log (L1–41) & logs/T17_slice_alu1b.log (L149–216): ngspice -b -o logs/T17_ngspice.log sim/tb/tb_slice_alu1b.spice trả EXIT_CODE: 0, Using KLU as Direct Linear Solver, No. of Data Rows : 17104; toàn bộ 17/17 vector phủ đủ cả 8 phép (ADD, SUB, AND, OR, XOR, NOT độc lập B, SHL theo A_prev, SHR theo A_next) khớp kỳ vọng 100% (1.80000e+00 V khi logic 1, ≤ 5.75686e-06 V khi logic 0).
[ĐO ĐƯỢC] logs/T17_slice_alu1b.log (L210–216+): sim/pre_layout/tb_slice_alu1b_wave.dat (3027585 B, 17105 dòng), gắn pass-T16, commit d8525aecb78f117349e95e0ad728ca9c538a5f1f ("T17: schematic symbol slice_alu1b va mo phong du 8 phep", 15 files).
Sai lệch: Không có.
Điểm chưa xác minh: Chưa đọc trực tiếp nội dung schematic/slice/slice_alu1b.sym, STATE.md, TASKS.md, CHANGELOG.md (slice_alu1b.sym sẽ được kiểm chứng phân cấp trực tiếp trong T18).
Task tiếp theo: Chuyển sang Task Card T18 bên dưới (task cuối của giai đoạn P1).
TASK CARD — T18
Task ID: T18
Bước: P1 — Schematic + symbol top-level: top_alu4 (ghép 4 slice_alu1b, carry chain, Cout gating & shared S inverters) (dep: T17)
Mục tiêu: Thiết kế schematic phân cấp mức top schematic/top/top_alu4.sch và symbol đủ 18 chân schematic/top/top_alu4.sym ghép 4 instance slice/slice_alu1b.sym, 3 inverter dùng chung tạo S0B/S1B/S2B và mạch gate Cout = 0 cho các phép không phải ADD/SUB theo đúng DECISIONS.md mục A–C; xuất đủ 2 netlist chuẩn (pre-layout top_is_subckt=1 và LVS lvs_netlist=1), kiểm chứng phân cấp symbol và đếm chính xác tổng số thiết bị từ netlist.
Đầu vào: schematic/slice/slice_alu1b.{sch,sym} (từ T17), schematic/cell/{cell_inv,cell_nand2,cell_nor2}.{sch,sym}, DECISIONS.md (mục A, B, C), TASKS.md, scripts/run_eda.sh.
Hành động yêu cầu:
Ràng buộc: Mọi lệnh EDA/Python/Git chạy qua ./scripts/run_eda.sh (cho Xschem/Python) kèm timeout 60 (timeout 30 cho Git). Không sửa PDK, không sudo. Ghi nguyên văn lệnh, exit code và stdout/stderr vào logs/T18_top_alu4.log.
Tạo schematic/top/top_alu4.sch (phân cấp 100%, không dùng standard cell):
Quy ước 18 chân ngoài (dùng tên chân rời đồng nhất cho SPICE/Magic/Netgen, không có Cin ngoài theo DECISIONS.md mục B):
Ngõ vào (11): A0, A1, A2, A3, B0, B1, B2, B3, S0, S1, S2 (ipin)
Ngõ ra (5): Result0, Result1, Result2, Result3, Cout (opin)
Nguồn (2): VDD, GND (iopin)
3 inverter dùng chung ở mức top (DECISIONS.md mục C):
Xinv_s0: S0B = cell_inv(S0)
Xinv_s1: S1B = cell_inv(S1)
Xinv_s2: S2B = cell_inv(S2)
4 bit-slice (slice/slice_alu1b.sym) nối ripple-carry và đi dây dịch SHL/SHR (DECISIONS.md mục A & B):
Xslice0: A=A0, B=B0, Cin=S0 (nội bộ), A_prev=GND, A_next=A1, Result=Result0, Cout=c1
Xslice1: A=A1, B=B1, Cin=c1, A_prev=A0, A_next=A2, Result=Result1, Cout=c2
Xslice2: A=A2, B=B2, Cin=c2, A_prev=A1, A_next=A3, Result=Result2, Cout=c3
Xslice3: A=A3, B=B3, Cin=c3, A_prev=A2, A_next=GND, Result=Result3, Cout=cout_raw
Cả 4 slice dùng chung S0, S1, S2, S0B, S1B, S2B, VDD, GND.
Mạch gate Cout = 0 khi không phải ADD/SUB (DECISIONS.md mục B):
Xnor_en: en_arith = cell_nor2(S2, S1) (1 chỉ khi S2S1 = 00)
Xnand_cout: cout_n = cell_nand2(cout_raw, en_arith)
Xinv_cout: Cout = cell_inv(cout_n)
Tạo symbol schematic/top/top_alu4.sym:
type=subcircuit, format="@name @pinlist @symname", đủ 18 chân khớp tên chính xác với top_alu4.sch ([XSCHEM Symbol Property Syntax](http://repo.hu/projects/xschem/xschem_man/symbol_property_syntax.html)).
Xuất 2 netlist chuẩn từ Xschem:
Pre-layout (top_is_subckt=1): sim/pre_layout/top_alu4.spice
LVS (lvs_netlist=1): verification/lvs/top_alu4_sch.spice
Ghi phần .subckt top_alu4 ... .ends và kiểm tra mở rộng tất cả subcircuit con (slice_alu1b, cell_fa, cell_xor2, cell_mux2, cell_nand2, cell_nor2, cell_inv), không có IS MISSING hay nút nguồn nổi vào logs/T18_top_alu4.log.
Đếm thiết bị tự động từ netlist (bắt buộc theo TASKS.md):
Viết script kiểm đếm scripts/count_devices.py (đọc trực tiếp sim/pre_layout/top_alu4.spice và verification/lvs/top_alu4_sch.spice, duyệt đệ quy phân cấp .subckt), chạy qua ./scripts/run_eda.sh và ghi nguyên văn kết quả vào logs/T18_top_alu4.log:
Kiểm chứng tổng số instance từng loại và tổng MOSFET sau trải phẳng: kỳ vọng 4 × 118 + 3 × 2 + 10 = 488 MOSFET (244 sky130_fd_pr__pfet_01v8 + 244 sky130_fd_pr__nfet_01v8), khớp nhau 100% giữa bản pre-layout và bản LVS.
Cập nhật tài liệu & Git:
Gắn git tag pass-T17 d8525aecb78f117349e95e0ad728ca9c538a5f1f.
Viết reports/RR_T18.md (trích nguyên văn .subckt top_alu4, đầu ra script đếm thiết bị, bảng đối chiếu số lượng từng loại MOSFET & subcircuit kèm file nguồn + dòng + lệnh).
Cập nhật TASKS.md (T17 → [x], T18 → [R]), STATE.md, CHANGELOG.md và commit "T18: schematic symbol top_alu4 va kiem dem thiet bi tu netlist".
Đầu ra bắt buộc (đường dẫn file):
schematic/top/top_alu4.sch, schematic/top/top_alu4.sym
sim/pre_layout/top_alu4.spice, verification/lvs/top_alu4_sch.spice
scripts/count_devices.py
logs/T18_top_alu4.log
reports/RR_T18.md
Tiêu chí PASS (đo được):
schematic/top/top_alu4.sch ghép đúng 4× slice_alu1b + 3× cell_inv (shared S0B/S1B/S2B) + mạch gate Cout (1× cell_nor2 + 1× cell_nand2 + 1× cell_inv); nối đúng Cin_0 = S0, A_prev_0 = GND, A_next_3 = GND, ripple carry c1/c2/c3; top_alu4.sym đủ 18 chân khớp tên.
sim/pre_layout/top_alu4.spice (top_is_subckt=1, đủ ad/as/pd/ps/nrd/nrs) và verification/lvs/top_alu4_sch.spice (lvs_netlist=1) đều xuất tự động EXIT_CODE: 0, không có IS MISSING hay nút nguồn nổi.
Script scripts/count_devices.py chạy EXIT_CODE: 0, chứng minh số MOSFET trải phẳng khớp 100% giữa 2 netlist (488 MOSFET: 244 sky130_fd_pr__pfet_01v8 + 244 sky130_fd_pr__nfet_01v8), có log đính kèm.
Đã gắn pass-T17, cập nhật TASKS.md (T17 → [x], T18 → [R]), STATE.md, CHANGELOG.md, reports/RR_T18.md và commit Git sạch.
Nguồn tài liệu tham chiếu:
[Run XSCHEM – Command Line Options](http://repo.hu/projects/xschem/xschem_man/run_xschem.html)
[XSCHEM Symbol Property Syntax](http://repo.hu/projects/xschem/xschem_man/symbol_property_syntax.html)

[Sun Nov 29 13:11:27 +07 2026]
PHÁN QUYẾT — T18
VERDICT | T18 | PASS
Bằng chứng đã kiểm:
[ĐO ĐƯỢC] logs/T18_top_alu4.log (L1–5, L83–120): xuất thành công cả 2 netlist từ schematic/top/top_alu4.sch (EXIT_CODE: 0): sim/pre_layout/top_alu4.spice (5936 B, top_is_subckt=1) và verification/lvs/top_alu4_sch.spice (4494 B, lvs_netlist=1); mở rộng đủ cả 7 subcircuit con (cell_inv, slice_alu1b, cell_nor2, cell_nand2, cell_xor2, cell_fa, cell_mux2), KHONG CO 'IS MISSING'.
[ĐO ĐƯỢC] logs/T18_top_alu4.log (L83–97): .subckt top_alu4 có đủ 18 chân (A0..A3 B0..B3 S0..S2 Result0..Result3 Cout VDD GND), 3 inverter dùng chung Xinv_s0..Xinv_s2, 4 slice Xslice0..Xslice3 nối đúng Cin_0 = S0, A_prev_0 = GND, A_next_3 = GND, ripple carry c1/c2/c3, và mạch gating Cout (Xnor_en, Xnand_cout, Xinv_cout).
[ĐO ĐƯỢC] logs/T18_top_alu4.log (L6–80): python3 scripts/count_devices.py trả EXIT_CODE: 0, xác nhận số MOSFET trải phẳng khớp 100% giữa bản pre-layout và bản LVS: 244 sky130_fd_pr__pfet_01v8 + 244 sky130_fd_pr__nfet_01v8 = 488 MOSFET.
[ĐO ĐƯỢC] logs/T18_top_alu4.log (L121+) & reports/RR_T18.md §8: gắn pass-T17, commit 1fed6788835f4babd61a80cff29117c0de9a04bc ("T18: schematic symbol top_alu4 va kiem dem thiet bi tu netlist", 13 files).
Sai lệch: Không có.
Điểm chưa xác minh: Chưa đọc trực tiếp nội dung schematic/top/top_alu4.sym, STATE.md, TASKS.md, CHANGELOG.md (xác nhận qua git log -n 1 --stat và reports/RR_T18.md).
Task tiếp theo: Giai đoạn P1 (T10–T18) đã hoàn tất. Chuyển sang giai đoạn P2 với Task Card T20 bên dưới.
TASK CARD — T20
Task ID: T20
Bước: P2 — Testbench & mô phỏng pre-layout: tb_alu4_arith (ADD, SUB: thường + biên 0000, 1111, tràn, carry/borrow) (dep: T18)
Mục tiêu: Xây dựng testbench SPICE mức top sim/tb/tb_alu4_arith.spice kiểm chứng 2 phép số học ADD (000) và SUB (001) trên sim/pre_layout/top_alu4.spice với đầy đủ vector thường và vector biên (0000, 1111, tràn, carry lan bit 0→3, borrow A < B, A = B, A > B), kiểm tra tự động 100% bit ngõ ra (Result[3:0], Cout) bằng script độc lập.
Đầu vào: sim/pre_layout/top_alu4.spice (từ T18), DECISIONS.md (mục A, B, C: VDD = 1.8 V, CL = 10 fF tại Result[3:0] và Cout, tr = tf = 100 ps, giữ 20 ns/vector, SUB: Cout = carry-out của A + ~B + 1, corner tt), TASKS.md, scripts/run_eda.sh.
Hành động yêu cầu:
Ràng buộc: Chạy mọi lệnh EDA/Python qua ./scripts/run_eda.sh kèm timeout (timeout 300 cho Ngspice vì top_alu4 có 488 MOSFET; timeout 60 cho Python/Git). Không sửa PDK, không sudo, giữ sky130.lib.spice tt. Ghi nguyên văn lệnh, exit code và stdout/stderr vào logs/T20_arith.log.
Tạo testbench sim/tb/tb_alu4_arith.spice:
.include "../pre_layout/top_alu4.spice", .lib /foss/pdks/sky130A/libs.tech/ngspice/sky130.lib.spice tt, Vdd VDD 0 1.8, nối chân GND của Xalu trực tiếp xuống nút 0.
Đặt tụ tải CL = 10 fF tại đủ 5 ngõ ra: Result0, Result1, Result2, Result3, Cout.
Dùng nguồn PWL với tr = tf = 100 ps, mỗi vector giữ 20 ns (tổng 12 vector = 240 ns), phủ đủ các trường hợp:
ADD (S2S1S0 = 000):
V00: 0000 + 0000 (biên toàn 0)
V01: 0101 + 0011 (thường, carry nội bộ)
V02: 1010 + 0101 (biên 1111 không tràn)
V03: 1111 + 0001 (biên tràn, carry lan bit 0→3)
V04: 1111 + 1111 (biên toàn 1 + tràn)
V05: 1001 + 0111 (thường có tràn)
SUB (S2S1S0 = 001, A + ~B + 1):
V06: 0000 - 0000 (biên 0−0, Cout=1)
V07: 0111 - 0010 (thường A > B, Cout=1)
V08: 1010 - 1010 (biên A = B, Cout=1)
V09: 1111 - 0001 (biên 1111 − 1, Cout=1)
V10: 0000 - 0001 (biên 0 − 1, borrow toàn 4 bit, Cout=0)
V11: 0011 - 1010 (thường A < B, borrow, Cout=0)
Chạy .tran 50p 240n (hoặc 20p 240n), dùng .meas tran đo điện áp tại cuối mỗi khoảng giữ (AT=19n, 39n, ..., 239n) cho cả 5 ngõ ra Result0..Result3, Cout (tổng 12 × 5 = 60 phép đo).
Xuất dữ liệu waveform sim/pre_layout/tb_alu4_arith_wave.dat bằng wrdata.
Chạy Ngspice & kiểm tra tự động bằng script độc lập:
timeout 300 ./scripts/run_eda.sh 'ngspice -b -o logs/T20_ngspice.log sim/tb/tb_alu4_arith.spice'
Viết script scripts/verify_t20_arith.py tính độc lập kết quả kỳ vọng (Result[3:0], Cout) bằng toán học 4-bit, đọc trực tiếp logs/T20_ngspice.log, đối chiếu từng bit (< 0.1 V → 0, > 1.7 V → 1), in bảng expected vs actual đầy đủ và chỉ trả EXIT_CODE: 0 khi khớp 12/12 vector (60/60 bit).
Chạy: timeout 60 ./scripts/run_eda.sh 'python3 scripts/verify_t20_arith.py' và ghi nguyên văn vào logs/T20_arith.log.
Cập nhật tài liệu & Git:
Gắn git tag pass-T18 1fed6788835f4babd61a80cff29117c0de9a04bc.
Viết reports/RR_T20.md (bảng expected vs actual đủ 12 vector, trích nguyên văn đầu ra verify_t20_arith.py và phần .meas của logs/T20_ngspice.log, file nguồn + dòng + lệnh).
Cập nhật TASKS.md (T18 → [x], T20 → [R]), STATE.md, CHANGELOG.md và commit "T20: testbench va mo phong pre-layout ADD SUB cho top_alu4".
Đầu ra bắt buộc (đường dẫn file):
sim/tb/tb_alu4_arith.spice
sim/pre_layout/tb_alu4_arith_wave.dat
scripts/verify_t20_arith.py
logs/T20_arith.log, logs/T20_ngspice.log
reports/RR_T20.md
Tiêu chí PASS (đo được):
sim/tb/tb_alu4_arith.spice gọi trực tiếp sim/pre_layout/top_alu4.spice, nạp sky130.lib.spice tt, có đủ CL = 10 fF trên cả Result0..3 và Cout, VDD = 1.8 V, tr = tf = 100 ps, giữ 20 ns/vector, phủ đủ 12 vector thường & biên cho ADD và SUB.
Ngspice chạy trả EXIT_CODE: 0, dùng KLU, không lỗi model/convergence.
scripts/verify_t20_arith.py trả EXIT_CODE: 0, xác nhận khớp 100% (12/12 vector, 60/60 bit) giữa kỳ vọng độc lập và điện áp thực đo trong logs/T20_ngspice.log (< 0.1 V cho 0, > 1.7 V cho 1).
sim/pre_layout/tb_alu4_arith_wave.dat > 0 B; đã gắn pass-T18, cập nhật TASKS.md (T18 → [x], T20 → [R]), STATE.md, CHANGELOG.md, reports/RR_T20.md và commit Git sạch.
Nguồn tài liệu tham chiếu:
[ngspice tutorial for beginners](https://ngspice.sourceforge.io/ngspice-tutorial.html) & [Ngspice User's Manual v46](https://ngspice.sourceforge.io/docs/ngspice-46-manual.pdf)

[Sun Nov 29 13:23:42 +07 2026]
PHÁN QUYẾT — T20
VERDICT | T20 | PASS
Bằng chứng đã kiểm:
[ĐO ĐƯỢC] logs/T20_arith.log (L1–17) & logs/T20_ngspice.log (L1–79): ngspice -b -o logs/T20_ngspice.log sim/tb/tb_alu4_arith.spice trả EXIT_CODE: 0, Using KLU as Direct Linear Solver, No. of Data Rows : 4882, đủ 60 phép đo .meas tran cho 12 vector (6 ADD + 6 SUB) trên sim/pre_layout/top_alu4.spice (VDD=1.8 V, CL=10 fF, tr=tf=100 ps, giữ 20 ns/vector, sky130.lib.spice tt).
[ĐO ĐƯỢC] logs/T20_arith.log (L18–67): python3 scripts/verify_t20_arith.py trả EXIT_CODE: 0, xác nhận khớp 100.00% (12/12 vector, 60/60 bit) với kỳ vọng tính độc lập (1.8000e+00 V cho logic 1, ≤ 3.8813e-06 V cho logic 0), phủ đủ biên 0000, 1111, tràn, carry lan bit 0→3 (V03: 1111+0001 → C=1 R=0000) và borrow (V10: 0000-0001 → C=0 R=1111, V11: 0011-1010 → C=0 R=1001).
[ĐO ĐƯỢC] logs/T20_arith.log (L68+) & reports/RR_T20.md §8: sim/pre_layout/tb_alu4_arith_wave.dat (2192018 B, 4882 dòng), gắn pass-T18, commit da9ace4dfa968c2d2ec1fb5e962a55f3f71c3ce0 ("T20: testbench va mo phong pre-layout ADD SUB cho top_alu4", 12 files).
Sai lệch:
Sai số ghi chú nhỏ trong reports/RR_T20.md §2 ghi logs/T20_ngspice.log (135 dòng) trong khi file thực tế có 79 dòng (git log --stat). Không ảnh hưởng số liệu đo hay tiêu chí PASS.
Điểm chưa xác minh: Chưa đọc trực tiếp nội dung text của sim/tb/tb_alu4_arith.spice và scripts/verify_t20_arith.py (kết quả chạy và giá trị .meas đã được xác minh trực tiếp từ logs/T20_arith.log và logs/T20_ngspice.log).
Task tiếp theo: Chuyển sang Task Card T21 bên dưới.
TASK CARD — T21
Task ID: T21
Bước: P2 — Testbench & mô phỏng pre-layout: tb_alu4_logic (AND, OR, XOR, NOT độc lập B, và xác minh Cout = 0) (dep: T18)
Mục tiêu: Xây dựng testbench SPICE mức top sim/tb/tb_alu4_logic.spice kiểm chứng đủ 4 phép logic AND (010), OR (011), XOR (100), NOT (101) trên sim/pre_layout/top_alu4.spice, bảo đảm mỗi phép có cả vector thường và vector biên, chứng minh NOT không phụ thuộc B và chứng minh mạch gate luôn ép Cout = 0 ngay cả khi A + B nội bộ tạo cout_raw = 1.
Đầu vào: sim/pre_layout/top_alu4.spice (từ T18), DECISIONS.md (mục A, B, C: VDD = 1.8 V, CL = 10 fF trên Result[3:0] và Cout, tr = tf = 100 ps, giữ 20 ns/vector, Cout = 0 với mọi phép không phải ADD/SUB, corner tt), TASKS.md, scripts/run_eda.sh.
Hành động yêu cầu:
Ràng buộc: Chạy mọi lệnh EDA/Python qua ./scripts/run_eda.sh kèm timeout (timeout 300 cho Ngspice; timeout 60 cho Python/Git). Không sửa PDK, không sudo, giữ sky130.lib.spice tt. Ghi nguyên văn lệnh, exit code và stdout/stderr vào logs/T21_logic.log.
Tạo testbench sim/tb/tb_alu4_logic.spice:
.include "../pre_layout/top_alu4.spice", .lib /foss/pdks/sky130A/libs.tech/ngspice/sky130.lib.spice tt, Vdd VDD 0 1.8, GND nối nút 0, tụ tải CL = 10 fF tại đủ 5 ngõ ra Result0..3, Cout.
Nguồn PWL với tr = tf = 100 ps, giữ 20 ns/vector (12 vector = 240 ns):
AND (010): V00: 1010 & 1100 (thường, cout_raw=1), V01: 1111 & 1111 (biên toàn 1, cout_raw=1), V02: 1111 & 0000 (biên mask 0)
OR (011): V03: 1010 | 0101 (thường xen kẽ), V04: 0000 | 0000 (biên toàn 0), V05: 1111 | 1111 (biên toàn 1, cout_raw=1)
XOR (100): V06: 1010 ^ 1100 (thường), V07: 1111 ^ 1111 (biên giống nhau, cout_raw=1), V08: 1010 ^ 0101 (biên đối nhau)
NOT (101): V09: ~1010 với B=0000, V10: ~1010 với B=1111 (chứng minh không phụ thuộc B), V11: ~0000 với B=1010 (biên A=0000)
Chạy .tran 50p 240n, dùng .meas tran đo đủ 5 ngõ ra Result0..3, Cout tại cuối mỗi khoảng giữ (AT=19n, 39n, ..., 239n, tổng 60 phép đo).
Xuất waveform sim/pre_layout/tb_alu4_logic_wave.dat bằng wrdata.
Chạy Ngspice & kiểm tra tự động độc lập:
timeout 300 ./scripts/run_eda.sh 'ngspice -b -o logs/T21_ngspice.log sim/tb/tb_alu4_logic.spice'
Viết script scripts/verify_t21_logic.py tính độc lập (Result[3:0], Cout=0) cho cả 4 phép, đối chiếu trực tiếp với logs/T21_ngspice.log (< 0.1 V → 0, > 1.7 V → 1), kiểm chứng riêng điều kiện V09 == V10 (NOT độc lập B) và Cout == 0 trên cả 12/12 vector; chỉ trả EXIT_CODE: 0 khi khớp 60/60 bit.
Chạy: timeout 60 ./scripts/run_eda.sh 'python3 scripts/verify_t21_logic.py' và ghi nguyên văn vào logs/T21_logic.log.
Cập nhật tài liệu & Git:
Gắn git tag pass-T20 da9ace4dfa968c2d2ec1fb5e962a55f3f71c3ce0.
Viết reports/RR_T21.md (bảng expected vs actual đủ 12 vector, trích nguyên văn đầu ra verify_t21_logic.py và log .meas, file nguồn + dòng + lệnh).
Cập nhật TASKS.md (T20 → [x], T21 → [R]), STATE.md, CHANGELOG.md và commit "T21: testbench va mo phong pre-layout AND OR XOR NOT cho top_alu4".
Đầu ra bắt buộc (đường dẫn file):
sim/tb/tb_alu4_logic.spice
sim/pre_layout/tb_alu4_logic_wave.dat
scripts/verify_t21_logic.py
logs/T21_logic.log, logs/T21_ngspice.log
reports/RR_T21.md
Tiêu chí PASS (đo được):
sim/tb/tb_alu4_logic.spice gọi trực tiếp sim/pre_layout/top_alu4.spice, sky130.lib.spice tt, đủ CL = 10 fF trên 5 ngõ ra, VDD = 1.8 V, tr = tf = 100 ps, giữ 20 ns/vector, phủ đủ 12 vector cho AND, OR, XOR, NOT.
Ngspice chạy trả EXIT_CODE: 0, dùng KLU, không lỗi model/convergence.
scripts/verify_t21_logic.py trả EXIT_CODE: 0, xác nhận khớp 100% (12/12 vector, 60/60 bit), chứng minh NOT không phụ thuộc B (V09, V10) và Cout < 0.1 V trên toàn bộ 12/12 vector (kể cả khi A=1111, B=1111).
sim/pre_layout/tb_alu4_logic_wave.dat > 0 B; đã gắn pass-T20, cập nhật TASKS.md (T20 → [x], T21 → [R]), STATE.md, CHANGELOG.md, reports/RR_T21.md và commit Git sạch.
Nguồn tài liệu tham chiếu:
[ngspice tutorial for beginners](https://ngspice.sourceforge.io/ngspice-tutorial.html) & [Ngspice User's Manual v46](https://ngspice.sourceforge.io/docs/ngspice-46-manual.pdf)

[Sun Nov 29 13:34:10 +07 2026]
PHÁN QUYẾT — T21
VERDICT | T21 | PASS
Bằng chứng đã kiểm:
[ĐO ĐƯỢC] logs/T21_logic.log (L1–17) & logs/T21_ngspice.log (L1–79): ngspice -b -o logs/T21_ngspice.log sim/tb/tb_alu4_logic.spice trả EXIT_CODE: 0, Using KLU as Direct Linear Solver, No. of Data Rows : 4874, đủ 60 phép đo .meas tran cho 12 vector (3 AND, 3 OR, 3 XOR, 3 NOT) trên sim/pre_layout/top_alu4.spice.
[ĐO ĐƯỢC] logs/T21_logic.log (L18–72): python3 scripts/verify_t21_logic.py trả EXIT_CODE: 0, xác nhận khớp 100.00% (12/12 vector, 60/60 bit) (1.8000e+00 V cho logic 1, ≤ 2.7089e-06 V cho logic 0); xác minh riêng NOT độc lập B (V09 == V10: ~1010 → 0101 với cả B=0000 và B=1111) và Cout ≤ 1.4367e-06 V (< 0.1 V) trên cả 12/12 vector (kể cả khi A=1111, B=1111).
[ĐO ĐƯỢC] logs/T21_logic.log (L73+) & reports/RR_T21.md §8: sim/pre_layout/tb_alu4_logic_wave.dat (2500362 B, 4874 dòng), gắn pass-T20, commit e26fff1c7906d0069ce35ec504804a5097323cb3 ("T21: testbench va mo phong pre-layout AND OR XOR NOT cho top_alu4", 12 files).
Sai lệch: Không có.
Điểm chưa xác minh: Chưa đọc trực tiếp nội dung text của sim/tb/tb_alu4_logic.spice và scripts/verify_t21_logic.py (kết quả chạy và giá trị .meas đã xác minh trực tiếp từ logs/T21_logic.log và logs/T21_ngspice.log).
Task tiếp theo: Chuyển sang Task Card T22 bên dưới.
TASK CARD — T22
Task ID: T22
Bước: P2 — Testbench & mô phỏng pre-layout: tb_alu4_shift (SHL, SHR: bit dịch ra, bit mới điền 0, và Cout = 0) (dep: T18)
Mục tiêu: Xây dựng testbench SPICE mức top sim/tb/tb_alu4_shift.spice kiểm chứng 2 phép dịch SHL (110 = {A[2:0], 0}) và SHR (111 = {0, A[3:1]}) trên sim/pre_layout/top_alu4.spice với đầy đủ vector thường và vector biên (kiểm chứng bit bị dịch ra bị loại bỏ không tràn vào Cout, bit biên mới điền 0, không phụ thuộc B, và Cout = 0 kể cả khi A=1111, B=1111).
Đầu vào: sim/pre_layout/top_alu4.spice (từ T18), DECISIONS.md (mục A, B, C: VDD = 1.8 V, CL = 10 fF trên Result[3:0] và Cout, tr = tf = 100 ps, giữ 20 ns/vector, Cout = 0, corner tt), TASKS.md, scripts/run_eda.sh.
Hành động yêu cầu:
Ràng buộc: Chạy mọi lệnh EDA/Python qua ./scripts/run_eda.sh kèm timeout (timeout 300 cho Ngspice; timeout 60 cho Python/Git). Không sửa PDK, không sudo, giữ sky130.lib.spice tt. Ghi nguyên văn lệnh, exit code và stdout/stderr vào logs/T22_shift.log.
Tạo testbench sim/tb/tb_alu4_shift.spice:
.include "../pre_layout/top_alu4.spice", .lib /foss/pdks/sky130A/libs.tech/ngspice/sky130.lib.spice tt, Vdd VDD 0 1.8, GND nối nút 0, tụ tải CL = 10 fF tại đủ 5 ngõ ra Result0..3, Cout.
Nguồn PWL với tr = tf = 100 ps, giữ 20 ns/vector (10 vector = 200 ns):
SHL (110):
V00: A=0001, B=0000 (thường, R=0010, R0=0)
V01: A=0101, B=1111 (thường xen kẽ, R=1010, R0=0)
V02: A=1000, B=1111 (biên bit A3=1 bị dịch ra, R=0000, Cout=0)
V03: A=1111, B=1111 (biên toàn 1: A3 bị dịch ra, R0=0, cout_raw=1 bị gate về 0)
V04: A=0000, B=1010 (biên toàn 0, R=0000)
SHR (111):
V05: A=1000, B=0000 (thường, R=0100, R3=0)
V06: A=1010, B=1111 (thường xen kẽ, R=0101, R3=0)
V07: A=0001, B=1111 (biên bit A0=1 bị dịch ra, R=0000, Cout=0)
V08: A=1111, B=1111 (biên toàn 1: A0 bị dịch ra, R3=0, cout_raw=1 bị gate về 0)
V09: A=0000, B=0101 (biên toàn 0, R=0000)
Chạy .tran 50p 200n, dùng .meas tran đo đủ 5 ngõ ra Result0..3, Cout tại cuối mỗi khoảng giữ (AT=19n, 39n, ..., 199n, tổng 50 phép đo).
Xuất waveform sim/pre_layout/tb_alu4_shift_wave.dat bằng wrdata.
Chạy Ngspice & kiểm tra tự động độc lập:
timeout 300 ./scripts/run_eda.sh 'ngspice -b -o logs/T22_ngspice.log sim/tb/tb_alu4_shift.spice'
Viết script scripts/verify_t22_shift.py tính độc lập SHL = (A << 1) & 0xF, SHR = (A >> 1) & 0xF, Cout = 0, đối chiếu trực tiếp với logs/T22_ngspice.log (< 0.1 V → 0, > 1.7 V → 1), kiểm chứng riêng bit mới điền 0 (R0=0 mọi SHL, R3=0 mọi SHR) và Cout=0 trên cả 10/10 vector; chỉ trả EXIT_CODE: 0 khi khớp 50/50 bit.
Chạy: timeout 60 ./scripts/run_eda.sh 'python3 scripts/verify_t22_shift.py' và ghi nguyên văn vào logs/T22_shift.log.
Cập nhật tài liệu & Git:
Gắn git tag pass-T21 e26fff1c7906d0069ce35ec504804a5097323cb3.
Viết reports/RR_T22.md (bảng expected vs actual đủ 10 vector, trích nguyên văn đầu ra verify_t22_shift.py và log .meas, file nguồn + dòng + lệnh).
Cập nhật TASKS.md (T21 → [x], T22 → [R]), STATE.md, CHANGELOG.md và commit "T22: testbench va mo phong pre-layout SHL SHR cho top_alu4".
Đầu ra bắt buộc (đường dẫn file):
sim/tb/tb_alu4_shift.spice
sim/pre_layout/tb_alu4_shift_wave.dat
scripts/verify_t22_shift.py
logs/T22_shift.log, logs/T22_ngspice.log
reports/RR_T22.md
Tiêu chí PASS (đo được):
sim/tb/tb_alu4_shift.spice gọi trực tiếp sim/pre_layout/top_alu4.spice, sky130.lib.spice tt, đủ CL = 10 fF trên 5 ngõ ra, VDD = 1.8 V, tr = tf = 100 ps, giữ 20 ns/vector, phủ đủ 10 vector cho SHL và SHR.
Ngspice chạy trả EXIT_CODE: 0, dùng KLU, không lỗi model/convergence.
scripts/verify_t22_shift.py trả EXIT_CODE: 0, xác nhận khớp 100% (10/10 vector, 50/50 bit), chứng minh R0 < 0.1 V ở mọi SHL, R3 < 0.1 V ở mọi SHR, và Cout < 0.1 V trên toàn bộ 10/10 vector.
sim/pre_layout/tb_alu4_shift_wave.dat > 0 B; đã gắn pass-T21, cập nhật TASKS.md (T21 → [x], T22 → [R]), STATE.md, CHANGELOG.md, reports/RR_T22.md và commit Git sạch.
Nguồn tài liệu tham chiếu:
[ngspice tutorial for beginners](https://ngspice.sourceforge.io/ngspice-tutorial.html) & [Ngspice User's Manual v46](https://ngspice.sourceforge.io/docs/ngspice-46-manual.pdf)


[Sun Nov 29 13:46:17 +07 2026]
PHÁN QUYẾT — T22
VERDICT | T22 | PASS
Bằng chứng đã kiểm:
[ĐO ĐƯỢC] logs/T22_shift.log (L1–18) & logs/T22_ngspice.log (L1–69): ngspice -b -o logs/T22_ngspice.log sim/tb/tb_alu4_shift.spice trả EXIT_CODE: 0, Using KLU as Direct Linear Solver, No. of Data Rows : 4062, đủ 50 phép đo .meas tran cho 10 vector (5 SHL + 5 SHR) trên sim/pre_layout/top_alu4.spice.
[ĐO ĐƯỢC] logs/T22_shift.log (L19–67): python3 scripts/verify_t22_shift.py trả EXIT_CODE: 0, xác nhận khớp 100.00% (10/10 vector, 50/50 bit) (1.8000e+00 V cho logic 1, ≤ 1.4258e-06 V cho logic 0); xác minh riêng R0 ≤ 1.2435e-06 V ở mọi SHL (V00..V04), R3 ≤ 1.2262e-06 V ở mọi SHR (V05..V09), bit bị dịch ra (V02, V07) không rò sang Cout, và Cout ≤ 1.4258e-06 V trên cả 10/10 vector (kể cả khi A=1111, B=1111).
[ĐO ĐƯỢC] logs/T22_shift.log (L68+) & reports/RR_T22.md §8: sim/pre_layout/tb_alu4_shift_wave.dat (2083806 B, 4062 dòng), gắn pass-T21, commit 723daf013ce7407233e02c2f488a06aa12bfee3a ("T22: testbench va mo phong pre-layout SHL SHR cho top_alu4", 12 files).
Sai lệch: Không có.
Điểm chưa xác minh: Chưa đọc trực tiếp nội dung text của sim/tb/tb_alu4_shift.spice và scripts/verify_t22_shift.py (kết quả chạy và giá trị .meas đã xác minh trực tiếp từ logs/T22_shift.log và logs/T22_ngspice.log).
Task tiếp theo: Chuyển sang Task Card T23 bên dưới.
TASK CARD — T23
Task ID: T23
Bước: P2 — Hồi quy hợp nhất đủ 8 phép trên top_alu4: bảng expected (tính độc lập từ script) vs actual (dep: T20–T22)
Mục tiêu: Xây dựng testbench hồi quy thống nhất sim/tb/tb_alu4_regression.spice chạy liên tiếp đủ cả 8 phép (ADD, SUB, AND, OR, XOR, NOT, SHL, SHR) trong cùng một lần mô phỏng trên sim/pre_layout/top_alu4.spice (sẽ tái sử dụng lại cho post-layout ở T51), kết hợp mô hình vàng độc lập bằng Python (scripts/verify_t23_regression.py) để đối chiếu 100% vector (24 vector = 120 bit ngõ ra) và xuất bảng đối chiếu + ảnh waveform tổng quan.
Đầu vào: sim/pre_layout/top_alu4.spice (từ T18), kết quả T20–T22, DECISIONS.md (VDD = 1.8 V, CL = 10 fF trên Result[3:0] và Cout, tr = tf = 100 ps, giữ 20 ns/vector, corner tt), TASKS.md, scripts/run_eda.sh.
Hành động yêu cầu:
Ràng buộc: Chạy mọi lệnh EDA/Python qua ./scripts/run_eda.sh kèm timeout (timeout 600 cho Ngspice vì 24 vector = 480 ns trên 488 MOSFET; timeout 60 cho Python/Git). Không sửa PDK, không sudo, giữ sky130.lib.spice tt. Ghi nguyên văn lệnh, exit code và stdout/stderr vào logs/T23_regression.log.
Tạo testbench hồi quy sim/tb/tb_alu4_regression.spice:
.include "../pre_layout/top_alu4.spice" (tách gọn để T51 có thể đổi sang netlist post-layout), .lib /foss/pdks/sky130A/libs.tech/ngspice/sky130.lib.spice tt, Vdd VDD 0 1.8, GND nối 0, CL = 10 fF tại đủ 5 ngõ ra Result0..3, Cout.
Nguồn PWL (tr = tf = 100 ps, giữ 20 ns/vector) gồm 24 vector (3 vector/phép × 8 phép = 480 ns), kiểm tra cả chuyển đổi opcode liên tiếp lẫn vector thường & biên:
000 ADD (V00–V02): 0000+0000, 0101+0011, 1111+0001 (carry lan 0→3)
001 SUB (V03–V05): 0111-0010 (A>B), 1010-1010 (A=B), 0000-0001 (borrow toàn 4 bit)
010 AND (V06–V08): 1010&1100, 1111&1111 (cout_raw=1), 1111&0000
011 OR (V09–V11): 1010|0101, 0000|0000, 1111|1111 (cout_raw=1)
100 XOR (V12–V14): 1010^1100, 1111^1111 (cout_raw=1), 1010^0101
101 NOT (V15–V17): ~1010 (B=0000), ~1010 (B=1111) (độc lập B), ~0000 (B=1010)
110 SHL (V18–V20): 0101, 1000 (A3 rớt), 1111 (B=1111) (R0=0, Cout=0)
111 SHR (V21–V23): 1010, 0001 (A0 rớt), 1111 (B=1111) (R3=0, Cout=0)
Chạy .tran 50p 480n, dùng .meas tran đo 5 ngõ ra Result0..3, Cout tại cuối mỗi khoảng giữ (AT=19n, 39n, ..., 479n, tổng 24 × 5 = 120 phép đo).
Xuất waveform sim/pre_layout/tb_alu4_regression_wave.dat bằng wrdata.
Chạy Ngspice & kiểm chứng bằng mô hình vàng độc lập (scripts/verify_t23_regression.py):
timeout 600 ./scripts/run_eda.sh 'ngspice -b -o logs/T23_ngspice.log sim/tb/tb_alu4_regression.spice'
Viết scripts/verify_t23_regression.py hỗ trợ tham số --log (mặc định logs/T23_ngspice.log) để tái dùng ở T51: cài đặt hàm mô hình vàng 4-bit độc lập cho cả 8 opcode, đọc toàn bộ 120 phép đo .meas, đối chiếu từng bit (< 0.1 V → 0, > 1.7 V → 1), xuất bảng tổng hợp reports/t23_regression_table.md, trả EXIT_CODE: 0 chỉ khi khớp 100% (24/24 vector, 120/120 bit).
Chạy: timeout 60 ./scripts/run_eda.sh 'python3 scripts/verify_t23_regression.py' và ghi nguyên văn vào logs/T23_regression.log.
Vẽ ảnh waveform tổng quan (reports/t23_regression_waveform.png):
Viết scripts/plot_t23_regression.py vẽ dạng sóng S[2:0], Result[3:0], Cout theo thời gian (0..480 ns, đánh dấu ranh giới 8 vùng phép toán) từ sim/pre_layout/tb_alu4_regression_wave.dat, lưu tại reports/t23_regression_waveform.png.
Cập nhật tài liệu & Git:
Gắn git tag pass-T22 723daf013ce7407233e02c2f488a06aa12bfee3a.
Viết reports/RR_T23.md (trích nguyên văn kết quả verify_t23_regression.py, tóm tắt bảng 24 vector kèm file nguồn + dòng + lệnh).
Cập nhật TASKS.md (T22 → [x], T23 → [R]), STATE.md, CHANGELOG.md và commit "T23: hoi quy du 8 phep va mo hinh vang doc lap cho top_alu4".
Đầu ra bắt buộc (đường dẫn file):
sim/tb/tb_alu4_regression.spice
sim/pre_layout/tb_alu4_regression_wave.dat
scripts/verify_t23_regression.py, scripts/plot_t23_regression.py
reports/t23_regression_table.md, reports/t23_regression_waveform.png
logs/T23_regression.log, logs/T23_ngspice.log
reports/RR_T23.md
Tiêu chí PASS (đo được):
sim/tb/tb_alu4_regression.spice phủ đủ 8 phép (24 vector = 480 ns, 3 vector/phép, CL=10 fF, VDD=1.8 V, tr=tf=100 ps, sky130.lib.spice tt).
Ngspice chạy trả EXIT_CODE: 0, dùng KLU, không lỗi model/convergence.
scripts/verify_t23_regression.py trả EXIT_CODE: 0, xác nhận khớp 100% (24/24 vector, 120/120 bit) giữa mô hình vàng độc lập và logs/T23_ngspice.log.
reports/t23_regression_table.md, sim/pre_layout/tb_alu4_regression_wave.dat và reports/t23_regression_waveform.png đều tồn tại (> 0 B); đã gắn pass-T22, cập nhật TASKS.md (T22 → [x], T23 → [R]), STATE.md, CHANGELOG.md, reports/RR_T23.md và commit Git sạch.
Nguồn tài liệu tham chiếu:
[ngspice tutorial for beginners](https://ngspice.sourceforge.io/ngspice-tutorial.html) & [Ngspice User's Manual v46](https://ngspice.sourceforge.io/docs/ngspice-46-manual.pdf)


### [Sun Nov 29 14:22:27 +07 2026] Nguồn: USER (Phán quyết T23 + Task Card T24 từ Gemini) → đã chuyển thành T24
```
PHÁN QUYẾT — T23
VERDICT | T23 | PASS
Bằng chứng đã kiểm:
[ĐO ĐƯỢC] logs/T23_regression.log (L1–18) & logs/T23_ngspice.log (L1–139): ngspice -b -o logs/T23_ngspice.log sim/tb/tb_alu4_regression.spice trả EXIT_CODE: 0, Using KLU as Direct Linear Solver, No. of Data Rows : 9749, đủ 120 phép đo .meas tran cho 24 vector phủ đủ cả 8 phép toán (ADD, SUB, AND, OR, XOR, NOT, SHL, SHR) trên sim/pre_layout/top_alu4.spice.
[ĐO ĐƯỢC] logs/T23_regression.log (L19–107): python3 scripts/verify_t23_regression.py trả EXIT_CODE: 0, xác nhận khớp 100.00% (24/24 vector, 120/120 bit) với mô hình vàng độc lập (1.8000e+00 V cho logic 1, ≤ 3.5782e-06 V cho logic 0), đã xuất reports/t23_regression_table.md (5021 B).
[ĐO ĐƯỢC] logs/T23_regression.log (L108–112+): python3 scripts/plot_t23_regression.py trả EXIT_CODE: 0, xuất reports/t23_regression_waveform.png (243748 B); sim/pre_layout/tb_alu4_regression_wave.dat (5001237 B, 9749 dòng), gắn pass-T22, commit dcc5a5c7e445752038a26bf221ec1d3749297b15 ("T23: hoi quy du 8 phep va mo hinh vang doc lap cho top_alu4", 13 files).
Sai lệch: Không có.
Điểm chưa xác minh: Chưa xem trực tiếp file ảnh reports/t23_regression_waveform.png và nội dung text reports/t23_regression_table.md (xác nhận tồn tại, kích thước và EXIT_CODE: 0 trong logs/T23_regression.log và git log --stat).
Task tiếp theo: Chuyển sang Task Card T24 bên dưới.
TASK CARD — T24
Task ID: T24
Bước: P2 — Đo delay pre-layout (tpLH, tpHL, tpd, tr, tf tại 50% VDD, có CL = 10 fF) & chứng minh đường tới hạn (critical path carry bit 0→3) bằng waveform (dep: T23, DECISIONS.md mục C)
Mục tiêu: Xây dựng testbench đo timing chuyên biệt sim/tb/tb_alu4_delay.spice cho sim/pre_layout/top_alu4.spice trên vector đường tới hạn đã chốt trong DECISIONS.md mục C (ADD, giữ A = 1111, đổi B từ 0000 sang 0001 và ngược lại 0001 về 0000), đo đầy đủ tpHL, tpLH, tpd, tr (10%→90%), tf (90%→10%) cho cả Result3 và Cout kèm từng chặng lan truyền carry c1 → c2 → c3 tại ngưỡng 50% VDD (0.9 V) có CL = 10 fF, và xuất ảnh waveform phóng đại chứng minh thứ tự lan truyền carry bit 0→3.
Đầu vào: sim/pre_layout/top_alu4.spice (từ T18), DECISIONS.md (mục C: VDD = 1.8 V, CL = 10 fF tại Result[3:0] và Cout, tr = tf = 100 ps, ngưỡng đo 0.9 V, critical path ADD, A=1111, B: 0000 → 0001), TASKS.md, scripts/run_eda.sh.
Hành động yêu cầu:
Ràng buộc: Chạy mọi lệnh EDA/Python qua ./scripts/run_eda.sh kèm timeout (timeout 300 cho Ngspice; timeout 60 cho Python/Git). Không sửa PDK, không sudo, giữ sky130.lib.spice tt. Ghi nguyên văn lệnh, exit code và stdout/stderr vào logs/T24_delay.log.
Tạo testbench sim/tb/tb_alu4_delay.spice (tách gọn .include để tái sử dụng cho T51/T52):
.include "../pre_layout/top_alu4.spice", .lib /foss/pdks/sky130A/libs.tech/ngspice/sky130.lib.spice tt, Vdd VDD 0 1.8, GND nối 0, tụ tải CL = 10 fF tại đủ 5 ngõ ra Result0..3, Cout.
Giữ cố định S2=0, S1=0, S0=0 (ADD), A3=A2=A1=A0=1.8 V (A=1111), B3=B2=B1=0 V.
Kích duy nhất B0 dạng PULSE(0 1.8 20n 100p 100p 20n 60n) (giữ 0000 từ 0..20 ns, chuyển lên 0001 tại 20 ns giữ đến 40 ns, chuyển về 0000 tại 40 ns giữ đến 60 ns), chạy .tran 10p 60n (bước 10 ps để đo timing chính xác).
Dùng .meas tran đo đầy đủ (ghi rõ cặp trig/targ trong testbench và báo cáo):
Xác nhận logic trước/sau chuyển: r0..r3, cout tại 19 ns (kỳ vọng R=1111, C=0), 39 ns (kỳ vọng R=0000, C=1), 59 ns (kỳ vọng R=1111, C=0).
Delay tại 50% VDD (0.9 V):
tphl_r3: TRIG v(B0) VAL=0.9 RISE=1 → TARG v(Result3) VAL=0.9 FALL=1
tplh_r3: TRIG v(B0) VAL=0.9 FALL=1 → TARG v(Result3) VAL=0.9 RISE=1
tpd_r3 = PARAM='(tphl_r3+tplh_r3)/2'
tplh_cout: TRIG v(B0) VAL=0.9 RISE=1 → TARG v(Cout) VAL=0.9 RISE=1
tphl_cout: TRIG v(B0) VAL=0.9 FALL=1 → TARG v(Cout) VAL=0.9 FALL=1
tpd_cout = PARAM='(tplh_cout+tphl_cout)/2'
Thời gian tăng/giảm (10%↔90% VDD: 0.18 V ↔ 1.62 V): tf_r3, tr_r3, tr_cout, tf_cout.
Chứng minh chuỗi carry bit 0→3 (tại cạnh lên B0: 0→1 ở 20 ns): đo thời điểm/delay từ v(B0) (0.9 V RISE=1) tới v(Xalu.c1), v(Xalu.c2), v(Xalu.c3) (0.9 V RISE=1), kiểm chứng thứ tự tăng nghiêm ngặt t(B0) < t(c1) < t(c2) < t(c3) < t(Cout) và < t(Result3)!
Xuất waveform sim/pre_layout/tb_alu4_delay_wave.dat bằng wrdata (gồm v(B0), v(Xalu.c1), v(Xalu.c2), v(Xalu.c3), v(Result0..3), v(Cout)).
Chạy Ngspice & vẽ ảnh waveform chứng minh critical path:
timeout 300 ./scripts/run_eda.sh 'ngspice -b -o logs/T24_ngspice.log sim/tb/tb_alu4_delay.spice'
Viết scripts/plot_t24_delay.py vẽ 2 đồ thị phóng đại (19.8..22.5 ns cho cạnh lên B0: 0→1 và 39.8..42.5 ns cho cạnh xuống B0: 1→0), hiển thị rõ bậc thang B0 → c1 → c2 → c3 → Result3 / Cout, đường ngưỡng 0.9 V và chú thích giá trị đo từ logs/T24_ngspice.log, lưu tại reports/t24_critical_path_waveform.png.
Cập nhật tài liệu & Git:
Gắn git tag pass-T23 dcc5a5c7e445752038a26bf221ec1d3749297b15.
Viết reports/RR_T24.md (trích nguyên văn toàn bộ logs/T24_ngspice.log, bảng tổng hợp tpLH, tpHL, tpd, tr, tf và chuỗi mốc thời gian B0 → c1 → c2 → c3 → Result3/Cout kèm cặp trig/targ, file nguồn + dòng + lệnh).
Cập nhật TASKS.md (T23 → [x], T24 → [R]), STATE.md, CHANGELOG.md và commit "T24: do delay pre-layout va chung minh critical path carry 0->3".
Đầu ra bắt buộc (đường dẫn file):
sim/tb/tb_alu4_delay.spice
sim/pre_layout/tb_alu4_delay_wave.dat
scripts/plot_t24_delay.py
reports/t24_critical_path_waveform.png
logs/T24_delay.log, logs/T24_ngspice.log
reports/RR_T24.md
Tiêu chí PASS (đo được):
sim/tb/tb_alu4_delay.spice chạy trên sim/pre_layout/top_alu4.spice, sky130.lib.spice tt, VDD = 1.8 V, CL = 10 fF trên đủ 5 ngõ ra, tr = tf = 100 ps, đúng vector critical path (ADD, A=1111, B: 0000→0001→0000).
Ngspice trả EXIT_CODE: 0, dùng KLU, không lỗi model/convergence; xác nhận đúng logic trước/sau chuyển (1111, C=0 → 0000, C=1 → 1111, C=0).
logs/T24_ngspice.log có đủ số đo dương cho tphl_r3, tplh_r3, tpd_r3, tplh_cout, tphl_cout, tpd_cout, tr_r3, tf_r3, tr_cout, tf_cout (tất cả kèm trig/targ) và chứng minh thứ tự lan truyền carry tăng nghiêm ngặt t(B0) < t(c1) < t(c2) < t(c3) < t(Cout) và < t(Result3).
sim/pre_layout/tb_alu4_delay_wave.dat và reports/t24_critical_path_waveform.png tồn tại (> 0 B); đã gắn pass-T23, cập nhật TASKS.md (T23 → [x], T24 → [R]), STATE.md, CHANGELOG.md, reports/RR_T24.md và commit Git sạch.
Nguồn tài liệu tham chiếu:
[ngspice tutorial for beginners](https://ngspice.sourceforge.io/ngspice-tutorial.html) & [Ngspice User's Manual v46](https://ngspice.sourceforge.io/docs/ngspice-46-manual.pdf)
```


### [Sun Nov 29 14:39:06 +07 2026] Nguồn: USER (Phán quyết T24 + Task Card T25 từ Gemini) → đã chuyển thành T25
```
VERDICT | T24 | PASS
Bằng chứng đã kiểm
Thực thi mô phỏng & xuất ảnh [ĐO ĐƯỢC]: logs/T24_delay.log L3, L18 (COMMAND: timeout 300 ./scripts/run_eda.sh 'ngspice -b -o logs/T24_ngspice.log sim/tb/tb_alu4_delay.spice', EXIT_CODE: 0); logs/T24_delay.log L21–26 (python3 scripts/plot_t24_delay.py, Loaded 6020 points, Loaded 38 measurements, lưu reports/t24_critical_path_waveform.png 511816 bytes, EXIT_CODE: 0).
Động cơ giải & xác nhận logic [ĐO ĐƯỢC]: logs/T24_ngspice.log L10–14 (TEMP = 27.000000, Using KLU as Direct Linear Solver, No. of Data Rows : 6020, ngspice-46 done); logic tại 3 mốc 19 ns (R=1111, Cout=0), 39 ns (R=0000, Cout=1), 59 ns (R=1111, Cout=0) đạt rail-to-rail 1.80000e+00 V cho mức 1 và ≤ 1.21655e-06 V cho mức 0 (logs/T24_ngspice.log L18–32).
Thông số trễ truyền dẫn (ngưỡng 50% $V_{DD} = 0.9\text{ V}$, $C_L = 10\text{ fF}$, tt) [ĐO ĐƯỢC] (nguồn: logs/T24_ngspice.log L33–38, lệnh ngspice -b -o logs/T24_ngspice.log sim/tb/tb_alu4_delay.spice):
Result3 (đường tới hạn): tphl_r3 = 813.163 ps, tplh_r3 = 832.017 ps, tpd_r3 = 822.590 ps.
Cout: tplh_cout = 665.234 ps, tphl_cout = 670.872 ps, tpd_cout = 668.053 ps.
Thời gian chuyển tiếp (10% ↔ 90% $V_{DD}$) [ĐO ĐƯỢC] (logs/T24_ngspice.log L39–42): tf_r3 = 101.385 ps, tr_r3 = 144.905 ps, tr_cout = 146.433 ps, tf_cout = 100.162 ps — khớp rất sát với tầng đệm cell_inv ở T11 (tr = 145.768 ps, tf = 99.6689 ps).
Chứng minh chuỗi lan truyền carry bit 0 → 3 [ĐO ĐƯỢC] (logs/T24_ngspice.log L43–55): thứ tự tăng nghiêm ngặt t_b0 (20.0500 ns) < t_c1 (20.2601 ns) < t_c2 (20.3758 ns) < t_c3 (20.4922 ns) < t_cout (20.7152 ns) < t_r3 (20.8632 ns); độ trễ mỗi tầng carry nội đồng nhất (tdelay_c1_c2 = 115.641 ps, tdelay_c2_c3 = 116.447 ps).
Kiểm tra trực quan biểu đồ [ĐO ĐƯỢC]: t24_critical_path_waveform.jpg hiển thị rõ bậc thang lan truyền 6 tín hiệu tại cạnh lên và cạnh xuống của B0, các mũi tên và hộp thông số khớp 100% với logs/T24_ngspice.log.
Quản trị Git [ĐO ĐƯỢC]: đã gắn tag pass-T23 trên dcc5a5c7e445752038a26bf221ec1d3749297b15, commit T24 tại 9f3ee563ede71a00e2bb9e9c97ef3414d8b15da2 (RR_T24.md).
Sai lệch
Không có sai lệch tiêu chí PASS.
Ghi chú thẩm mỹ nhỏ (không chặn PASS): ở khung đồ thị dưới của t24_critical_path_waveform.jpg, hộp tóm tắt thông số góc dưới trái hơi đè nhẹ lên chân xung v(B0) và v(c1) quanh mức 0–0.5 V (không che ngưỡng 0.9 V); có thể dời sang khoảng trống bên phải (t = 41.5–42.4 ns) khi hoàn thiện hình cho báo cáo ở P6.
Điểm chưa xác minh
Không có.
Lưu ý quyết định Sizing (DECISIONS.md §C) [SUY LUẬN]: Với kích thước ban đầu L = 0.15 µm, Wn = 0.42 µm, Wp = 0.84 µm, độ đối xứng cạnh lên/xuống của đường tới hạn rất tốt (tphl_r3 = 813.163 ps vs tplh_r3 = 832.017 ps, lệch ~2.3%). Nếu bạn muốn giữ nguyên sizing này để khóa trước khi vào layout (P3), hãy chạy ngay Task Card T25 bên dưới; nếu muốn tinh chỉnh kích thước transistor, hãy báo trước khi chạy T25.
Task tiếp theo
Chuyển sang T25 [ADV] (đo công suất trung bình P_avg, năng lượng chuyển mạch và PDP pre-layout trên top_alu4 — hạng mục [ADV] ưu tiên số 1 trong DECISIONS.md).
TASK CARD — T25
Task ID: T25
Bước: P2 — Mô phỏng công suất trung bình (P_avg), công suất tĩnh (P_static), năng lượng chuyển mạch và tích công suất–trễ (PDP) pre-layout ([ADV], ưu tiên #1).
Mục tiêu: Đo chính xác công suất và năng lượng tiêu thụ của top_alu4 ở corner tt (VDD = 1.8 V, CL = 10 fF, T = 27 °C) trên cả 2 kịch bản: (1) chuyển mạch đường tới hạn (critical path của T24) và (2) toàn bộ chuỗi 24 vector của 8 phép toán (T23), từ đó tính PDP pre-layout làm mốc chuẩn so sánh với post-layout và các corner ở P5.
Đầu vào:
Netlist pre-layout: sim/pre_layout/top_alu4.spice (488 MOSFET từ T18).
Các testbench tham chiếu: sim/tb/tb_alu4_delay.spice (T24) và sim/tb/tb_alu4_regression.spice (T23).
Kết quả trễ tới hạn từ T24: tpd_r3 = 822.590 ps, tpd_cout = 668.053 ps (logs/T24_ngspice.log L35, L38).
Tag Git cần gắn trước khi chạy T25: pass-T24 trên commit 9f3ee563ede71a00e2bb9e9c97ef3414d8b15da2.
Hành động yêu cầu:
Cập nhật INBOX.md với VERDICT | T24 | PASS + Task Card T25; gắn tag Git pass-T24 trên commit 9f3ee563ede71a00e2bb9e9c97ef3414d8b15da2.
Tạo testbench sim/tb/tb_alu4_power_crit.spice (tái sử dụng nguyên vẹn điều kiện và nguồn kích thích của tb_alu4_delay.spice: ADD, A=1111, B0 PULSE(0 1.8 20n 100p 100p 20n 60n), CL = 10 fF trên 5 ngõ ra, VDD = 1.8 V cấp riêng cho Xalu qua Vvdd VDD 0 1.8, .tran 10p 60n):
Theo quy ước SPICE, dòng i(Vvdd) dương khi đi vào cực + của nguồn nên dòng cung cấp cho DUT là -i(Vvdd). Dùng .meas tran ... AVG i(Vvdd) FROM=... TO=... và .meas tran ... INTEG i(Vvdd) FROM=... TO=... (cú pháp chính thức Ngspice) kết hợp PARAM để đo:
Công suất tĩnh (leakage) ở 2 trạng thái ổn định: i_stat_0 (FROM=10n TO=19n), p_stat_0 = -1.8 * i_stat_0; i_stat_1 (FROM=30n TO=39n), p_stat_1 = -1.8 * i_stat_1.
Công suất trung bình toàn chu kỳ chuyển mạch ($\Delta T = 40\text{ ns}$, FROM=19n TO=59n): i_avg_crit, p_avg_crit = -1.8 * i_avg_crit.
Năng lượng chuyển mạch tích phân trực tiếp: cạnh lên B0: 0→1 (FROM=19.5n TO=25n: q_rise, e_rise = -1.8 * q_rise), cạnh xuống B0: 1→0 (FROM=39.5n TO=45n: q_fall, e_fall = -1.8 * q_fall), năng lượng trung bình 1 lần chuyển mạch e_sw_avg = (e_rise + e_fall) / 2.
Dòng đỉnh nguồn (i_peak_crit = -MIN i(Vvdd) trên FROM=19n TO=59n, hoặc MAX -i(Vvdd) tùy cú pháp kiểm chứng trên Ngspice-46) và công suất đỉnh p_peak_crit = 1.8 * i_peak_crit.
Tính pdp_crit = p_avg_crit * 822.590e-12 (ghi rõ gắn với cửa sổ $\Delta T = 40\text{ ns}$ và tpd_r3 = 822.590 ps).
Xuất dữ liệu sim/pre_layout/tb_alu4_power_crit_wave.dat bằng wrdata gồm v(B0), v(Result3), v(Cout), i(Vvdd) để vẽ đồ thị dòng/công suất tức thời.
Tạo testbench sim/tb/tb_alu4_power_reg.spice (tái sử dụng nguyên vẹn 24 vector của tb_alu4_regression.spice trên 0..480 ns, CL = 10 fF, VDD = 1.8 V, tt) để đo:
Công suất trung bình trên toàn chuỗi 8 phép toán (FROM=0n TO=480n): i_avg_reg, p_avg_reg = -1.8 * i_avg_reg.
Tổng năng lượng tiêu thụ e_total_reg = -1.8 * q_total_reg (INTEG i(Vvdd) FROM=0n TO=480n) và năng lượng trung bình mỗi vector e_per_vec = e_total_reg / 24.
Tính pdp_reg = p_avg_reg * 822.590e-12 (ghi rõ gắn với T_vec = 20 ns, tpd_r3 = 822.590 ps).
Chạy cả 2 mô phỏng trong Docker qua ./scripts/run_eda.sh với timeout 300 (hoặc 600 cho bản regression nếu cần), ghi log đầy đủ:
logs/T25_ngspice_crit.log
logs/T25_ngspice_reg.log
logs/T25_power.log (log tổng hợp lệnh chạy + exit code + kiểm tra số liệu).
Viết script scripts/plot_t25_power.py vẽ biểu đồ reports/t25_power_waveform.png hiển thị dạng sóng v(B0), v(Result3), v(Cout) và công suất tức thời P(t) = -1.8 * i(Vvdd) (hoặc dòng nguồn -i(Vvdd)) phóng đại quanh 2 cạnh chuyển mạch (19.8..22.5 ns và 39.8..42.5 ns), có chú thích P_peak, E_rise, E_fall, P_avg_crit, PDP.
Viết reports/RR_T25.md, cập nhật TASKS.md (T24 → [x], T25 → [R]), STATE.md, CHANGELOG.md và commit Git sạch.
Đầu ra bắt buộc:
sim/tb/tb_alu4_power_crit.spice và sim/tb/tb_alu4_power_reg.spice
sim/pre_layout/tb_alu4_power_crit_wave.dat
scripts/plot_t25_power.py và reports/t25_power_waveform.png
logs/T25_ngspice_crit.log, logs/T25_ngspice_reg.log, logs/T25_power.log
reports/RR_T25.md (trích nguyên văn toàn bộ phần Measurements for Transient Analysis của cả 2 log Ngspice và bảng số liệu kèm dòng nguồn).
Tiêu chí PASS:
Cả 2 lần chạy Ngspice (tb_alu4_power_crit.spice và tb_alu4_power_reg.spice) trả EXIT_CODE: 0, dùng KLU Direct Linear Solver, không lỗi hội tụ/model.
Nguồn Vvdd tách riêng chỉ cấp cho Xalu; tất cả giá trị công suất và năng lượng (p_stat_0, p_stat_1, p_avg_crit, e_rise, e_fall, e_sw_avg, p_peak_crit, pdp_crit, p_avg_reg, e_total_reg, e_per_vec, pdp_reg) đều là số thực dương hợp lệ (không bị failed hoặc âm do sai dấu i(Vvdd)).
Kiểm tra tự nhất quán toán học khớp trong sai số làm tròn: p_avg_crit * 40e-9 ≈ e_rise + e_fall + p_stat * ΔT_idle và p_avg_reg * 480e-9 ≈ e_total_reg.
File reports/t25_power_waveform.png tồn tại (> 0 B), hiển thị rõ đỉnh dòng/công suất tại 2 cạnh chuyển mạch và chú thích khớp 100% với log.
Đã gắn tag pass-T24, cập nhật TASKS.md (T24 → [x], T25 → [R]), STATE.md, CHANGELOG.md, reports/RR_T25.md và commit Git sạch.
Nguồn tài liệu tham chiếu [TỪ TÀI LIỆU]:
[Ngspice User's Manual Version 46](https://ngspice.sourceforge.io/docs/ngspice-46-manual.pdf) — Section 11.4.7 AVG|MIN|MAX|PP|RMS|MIN_AT|MAX_AT (tr. 340) & Section 11.4.8 Integ.
[Ngspice Official Example simple-meas-tran.sp](https://github.com/imr/ngspice/blob/master/examples/measure/simple-meas-tran.sp) — cú pháp meas tran <name> AVG <expr> from=<t1> to=<t2> và INTEG <expr> from=<t1> to=<t2>. báo cáo ngắn gọn: "bảng và số liệu, không giải thích dài" ở các task lặp lại như cell cùng loại.
```


### [Sun Nov 29 14:53:57 +07 2026] Nguồn: USER (Phán quyết T25 + Task Card T30 từ Gemini) → đã chuyển thành T30
```
VERDICT | T25 | PASS
Bằng chứng đã kiểm
Thực thi mô phỏng & đồ thị [ĐO ĐƯỢC]: logs/T25_power.log L4–36 (tb_alu4_power_crit.spice → EXIT_CODE_CRIT: 0; tb_alu4_power_reg.spice → EXIT_CODE_REG: 0) và L39–46 (python3 scripts/plot_t25_power.py → lưu reports/t25_power_waveform.png 428384 bytes, EXIT_CODE: 0).
Động cơ giải & điều kiện [ĐO ĐƯỢC]: cả logs/T25_ngspice_crit.log (L10–14, 6020 rows) và logs/T25_ngspice_reg.log (L10–14, 9749 rows) chạy TEMP = 27.000000, Using KLU as Direct Linear Solver, kết thúc sạch ngspice-46 done, 0 lỗi hội tụ/model.
Kịch bản A — Đường tới hạn (ADD, $A=1111$, $B_0: 0 \to 1 \to 0$, $\Delta T = 40\text{ ns}$, $C_L=10\text{ fF}$, tt) [ĐO ĐƯỢC] (logs/T25_ngspice_crit.log L18–34, lệnh ngspice -b -o logs/T25_ngspice_crit.log sim/tb/tb_alu4_power_crit.spice):
Công suất tĩnh: p_stat_0 = 79.5436 nW, p_stat_1 = 111.249 nW, p_stat_avg = 95.3962 nW.
Công suất trung bình & đỉnh: p_avg_crit = 19.3451 µW, i_peak_crit = 518.396 µA, p_peak_crit = 933.113 µW (tại 40.695 ns).
Năng lượng chuyển mạch & PDP: e_rise = 343.562 fJ, e_fall = 426.355 fJ, e_sw_avg = 384.959 fJ, pdp_crit = 15.9131 fJ (p_avg_crit × 822.590 ps).
Kịch bản B — Chuỗi hồi quy 24 vector / 8 phép toán ($0..480\text{ ns}$, $C_L=10\text{ fF}$, tt) [ĐO ĐƯỢC] (logs/T25_ngspice_reg.log L18–50, lệnh ngspice -b -o logs/T25_ngspice_reg.log sim/tb/tb_alu4_power_reg.spice):
p_avg_reg = 26.1112 µW, e_total_reg = 12.5208 pJ, e_per_vec = 521.700 fJ, pdp_reg = 21.4788 fJ, p_peak_reg = 4.42845 mW (tại 420.1 ns).
Phân rã năng lượng theo 8 phép (60 ns/phép): ADD 0.6229 pJ, SUB 2.3012 pJ, AND 1.5142 pJ, OR 2.1666 pJ, XOR 1.7636 pJ, NOT 1.3668 pJ, SHL 1.2436 pJ, SHR 1.5435 pJ.
Kiểm tra tự nhất quán toán học [ĐO ĐƯỢC]: kịch bản A lệch 0.145% (772.683 fJ vs 773.804 fJ); kịch bản B lệch 0.096% (p_avg_reg × 480 ns vs e_total_reg) và 0.013% (tổng 8 phép 12.5224 pJ vs 12.5208 pJ).
Kiểm tra trực quan biểu đồ [ĐO ĐƯỢC]: t25_power_waveform.jpg bố cục 2×2 sạch, banner thông số đặt trên cùng không đè sóng, thể hiện rõ 4 đỉnh dòng nối tiếp khi carry lan truyền qua 4 bit-slice ở cạnh lên B0 và đỉnh 0.93 mW tại 40.695 ns ở cạnh xuống B0.
Quản trị Git [ĐO ĐƯỢC]: đã gắn tag pass-T24 trên 9f3ee563ede71a00e2bb9e9c97ef3414d8b15da2, commit T25 tại 12a35cb6d3da1c87b90abf54574b5bf556f31113.
Sai lệch
Không có. (Gợn nhỏ quanh 0 mW ở vùng tĩnh trên đồ thị là đặc trưng tích phân hình thang của Ngspice với bước thời gian 10 ps trên tải tụ, triệt tiêu khi tích phân và không ảnh hưởng độ chính xác số đo.)
Điểm chưa xác minh
Không có. Toàn bộ Pha P2 (Pre-Layout Simulation — T20–T25) đã hoàn tất PASS.
Task tiếp theo
Chuyển sang Pha P3 (Layout trong Magic sky130A), bắt đầu với T30 — biên soạn docs/layout_rules.md (quy tắc DRC SKY130 trích từ sky130A.tech + tài liệu chính thức, chuẩn chiều cao/ray nguồn standard-cell cho pitch-matching) và chuẩn hóa script kiểm tra tự động scripts/run_drc_lvs.sh.
TASK CARD — T30
Task ID: T30
Bước: P3 — Quy tắc thiết kế Layout SKY130 (docs/layout_rules.md) & chuẩn hóa quy trình kiểm tra DRC/LVS tự động (scripts/run_drc_lvs.sh).
Mục tiêu:
Khóa bộ quy tắc DRC cốt lõi của sky130A (trích trực tiếp từ /foss/pdks/sky130A/libs.tech/magic/sky130A.tech trong Docker và đối chiếu tài liệu chính thức SkyWater SKY130 PDK).
Chốt chuẩn hình học cell cho toàn dự án (grid, chiều cao cell đồng nhất, tọa độ ray nguồn VDD/GND trên met1, quy ước ntap/ptap, phân tầng kim loại li1/met1/met2/met3, quy ước nhãn pin/port) để các leaf cell (T31–T36) ghép sát (abutment) mượt mà vào slice_alu1b (T37) và top_alu4 (T38).
Tạo script dùng chung scripts/run_drc_lvs.sh phục vụ kiểm tra DRC (Magic batch) + LVS (Netgen batch) thống nhất cho toàn bộ P3–P4.
Đầu vào:
Techfile Magic trong container: /foss/pdks/sky130A/libs.tech/magic/sky130A.tech và /foss/pdks/sky130A/libs.tech/magic/sky130A.magicrc.
File setup Netgen trong container: /foss/pdks/sky130A/libs.tech/netgen/sky130A_setup.tcl.
Kích thước transistor đã khóa (DECISIONS.md §C): L = 0.15 µm, Wn = 0.42 µm, Wp = 0.84 µm (sky130_fd_pr__nfet_01v8 / pfet_01v8).
Các quy ước thực thi batch từ T01: magic -dnull -noconsole -rcfile "$PDKPATH/libs.tech/magic/sky130A.magicrc" <script.tcl> < /dev/null.
Tag Git cần gắn trước khi chạy T30: pass-T25 trên commit 12a35cb6d3da1c87b90abf54574b5bf556f31113.
Hành động yêu cầu:
Cập nhật INBOX.md với VERDICT | T25 | PASS + Task Card T30; gắn tag Git pass-T25 trên commit 12a35cb6d3da1c87b90abf54574b5bf556f31113.
Chạy lệnh kiểm tra trong Docker (./scripts/run_eda.sh) để trích xuất chính xác các thông số thực từ /foss/pdks/sky130A/libs.tech/magic/sky130A.tech, lưu log ra logs/T30_tech_extract.log:
Đơn vị lưới (tech lambda/centimicrons, cifostyle/cifistyle, độ phân giải tối thiểu 0.005 µm).
Tên lớp Magic tương ứng với các lớp vật lý (nwell, pdiff, ndiff, pfet, nfet, poly, pdc, ndc, pc, li1, mcon, met1, via/m2c, met2, via2/m3c, met3, ptap/psc, ntap/nsc).
Các giá trị DRC tối thiểu thực tế (width, spacing, enclosure, overhang/extension, area, tap-to-diff max distance) cho 9 nhóm lớp: nwell, difftap (ndiff/pdiff), poly, licon (ndc/pdc/pc), li1, mcon, met1, via, met2.
Biên soạn docs/layout_rules.md gồm đầy đủ 5 phần:
Mục 1 — Nguồn PDK & Đơn vị lưới: ghi rõ phiên bản sky130A, độ phân giải grid Magic (0.005 µm / scalegrid), cảnh báo không dùng góc chéo 45° trên các lớp bị cấm.
Mục 2 — Bảng Quy tắc DRC cốt lõi (sky130A): bảng có cột Lớp | Quy tắc | Giá trị (µm) | Tên lớp Magic | Nguồn (dòng trong sky130A.tech + mục tài liệu SKY130).
Mục 3 — Chuẩn hình học Standard Cell & Floorplan Pitch-Matching:
Chọn và chứng minh bằng phép tính hình học 1 chiều cao chuẩn cố định H_cell cho toàn bộ leaf cell (cell_inv, cell_nand2, cell_nor2, cell_mux2) sao cho chứa thoải mái VDD rail (trên, met1) + N-well + ntap + PMOS (W=0.84 µm) + kênh routing li1/met1 + NMOS (W=0.42 µm) + ptap + GND rail (dưới, met1) mà không vi phạm bất kỳ luật spacing/enclosure nào.
Khóa cứng tọa độ Y của VDD rail, GND rail, vùng N-well, vùng PMOS, vùng NMOS để khi đặt các cell cạnh nhau theo phương X, VDD/GND/N-well tự nối liền (abutment).
Quy ước tầng kim loại: li1 (nội bộ cell) → met1 (ray nguồn ngang + pin I/O cell) → met2 (nối giữa các cell trong slice_alu1b) → met3 (bus toàn cục S[2:0], S0B..2B, A/B/Result và lưới nguồn top_alu4).
Mục 4 — Quy ước Pin/Port & Body Tap để sạch LVS: tên nhãn khớp 100% với verification/lvs/<cell>_sch.spice; bắt buộc gắn port make trên lớp kim loại (met1/li1) và có kết nối ntap → VDD, ptap → GND trong từng leaf cell.
Mục 5 — Quy trình DRC & LVS batch chuẩn: ghi rõ chuỗi lệnh Magic drc style drc(full); drc check; drc catchup; drc count total; drc why + extract all; ext2spice lvs; ext2spice và Netgen netgen -batch lvs "<ext_spice> <cell>" "<sch_spice> <cell>" "$PDKPATH/libs.tech/netgen/sky130A_setup.tcl" <lvs_report>.
Tạo script thực thi scripts/run_drc_lvs.sh (executable chmod +x) nhận tham số <cell_name> (và tùy chọn đường dẫn file .mag / schematic LVS .spice), chạy hoàn toàn trong Docker qua run_eda.sh, thực hiện:
DRC đầy đủ (drc(full)) → xuất verification/drc/<cell>_drc.rpt (kèm tổng số lỗi DRC).
Trích xuất SPICE cho LVS (ext2spice lvs) → xuất verification/lvs/<cell>_lay.spice.
Chạy Netgen LVS đối chiếu verification/lvs/<cell>_lay.spice với verification/lvs/<cell>_sch.spice → xuất verification/lvs/<cell>_lvs.rpt.
Trả về exit code 0 chỉ khi DRC = 0 và Netgen báo Circuits match uniquely. (khác 0 nếu vi phạm).
Kiểm thử nhanh scripts/run_drc_lvs.sh (kiểm tra cú pháp bash -n scripts/run_drc_lvs.sh và kiểm thử trên cell smoke test hoặc chế độ --help / dry-run, không sửa các file P1/P2), ghi log vào logs/T30_layout_rules.log.
Viết reports/RR_T30.md, cập nhật TASKS.md (T25 → [x], T30 → [R]), STATE.md, CHANGELOG.md và commit Git sạch.
Đầu ra bắt buộc:
docs/layout_rules.md
scripts/run_drc_lvs.sh
logs/T30_tech_extract.log và logs/T30_layout_rules.log
reports/RR_T30.md
Tiêu chí PASS:
docs/layout_rules.md tồn tại, đầy đủ 5 mục; mọi con số DRC đều khớp với bằng chứng trích từ /foss/pdks/sky130A/libs.tech/magic/sky130A.tech trong logs/T30_tech_extract.log và có dẫn chiếu nguồn tài liệu SKY130 chính thức.
Chiều cao cell H_cell, tọa độ Y của VDD/GND rail, vùng N-well, PMOS (0.84 µm), NMOS (0.42 µm) và vị trí ntap/ptap được chứng minh bằng phép tính cộng chiều cao cụ thể, không chồng lấn và đúng bội số grid 0.005 µm.
scripts/run_drc_lvs.sh có quyền thực thi, vượt qua bash -n, dùng đúng magic -dnull -noconsole (drc style drc(full), ext2spice lvs) và netgen -batch lvs với sky130A_setup.tcl.
Đã gắn tag pass-T25, cập nhật TASKS.md (T25 → [x], T30 → [R]), STATE.md, CHANGELOG.md, reports/RR_T30.md và commit Git sạch.
Nguồn tài liệu tham chiếu [TỪ TÀI LIỆU]:
[SkyWater SKY130 Periphery Rules](https://skywater-pdk.readthedocs.io/en/main/rules/periphery.html) — quy tắc nwell, difftap, poly, licon, li, mcon, m1, via, m2.
[SkyWater SKY130 Summary of Key Periphery Rules](https://skywater-pdk.readthedocs.io/en/main/rules/summary.html) — bảng tóm tắt back-end/front-end layers.
[SkyWater SKY130 Layers Reference](https://skywater-pdk.readthedocs.io/en/main/rules/layers.html) & [Device Details](https://skywater-pdk.readthedocs.io/en/main/rules/device-details.html).
[Magic 8.3 Invocation & Command Reference](https://opencircuitdesign.com/magic/commandref/invoke.html) (-dnull -noconsole -rcfile) & [Netgen-1.5 Reference](https://opencircuitdesign.com/netgen/reference.html) (netgen -batch lvs).
```



### [Sun Nov 29 15:18:02 +07 2026] Nguồn: USER (Phán quyết T30 + Task Card T31 từ Gemini) → đã chuyển thành T31
```
VERDICT | T30 | PASS
Bằng chứng đã kiểm
Tài liệu quy tắc layout [ĐO ĐƯỢC]: docs/layout_rules.md đầy đủ 5 mục, trích xuất trực tiếp từ /foss/pdks/sky130A/libs.tech/magic/sky130A.tech (6230 dòng, version 1.0.575-2-g7b70722) và sky130A.magicrc (71 dòng) khớp với logs/T30_tech_extract.log (L1–21, L476–523) và đối chiếu [SkyWater SKY130 Periphery Rules](https://skywater-pdk.readthedocs.io/en/main/rules/periphery.html).
Chuẩn hình học & phép tính pitch-matching [ĐO ĐƯỢC]: docs/layout_rules.md §3 khóa chiều cao H_cell = 3.600 µm (720 grid units 5 nm), ray nguồn GND [0.000, 0.480] µm và VDD [3.120, 3.600] µm, NMOS [0.650, 1.070] µm (Wn = 0.420 µm), PMOS [1.700, 2.540] µm (Wp = 0.840 µm), N-well [1.450, 3.600] µm, tích hợp P-tap/N-tap trong từng leaf cell; mọi tọa độ đều là bội số 0.005 µm.
Kiểm thử script tự động scripts/run_drc_lvs.sh [ĐO ĐƯỢC] (logs/T30_layout_rules.log L1–67):
bash -n scripts/run_drc_lvs.sh → Exit code: 0.
./scripts/run_drc_lvs.sh --help → Exit code: 0.
Kiểm thử âm tính (non_existent_cell_xyz) → Exit code: 1.
Smoke test drc(full) trên hình học H_cell = 3.600 µm → TỔNG SỐ LỖI DRC: 0, OVERALL VERDICT: PASS, Exit code: 0.
Quản trị Git [ĐO ĐƯỢC]: đã gắn tag pass-T25 trên 12a35cb6d3da1c87b90abf54574b5bf556f31113, commit T30 tại 3c15e1d8820c754d9c79f9c7be77bf9eead0635f (RR_T30.md).
Sai lệch
Không có sai lệch tiêu chí PASS.
Lưu ý kỹ thuật nhỏ cho T31 trở đi [SUY LUẬN]:
Trong scripts/run_drc_lvs.sh, lệnh extract all sinh file tạm *.ext ở thư mục hiện tại; cần dọn *.ext sau mỗi lần chạy (hoặc bổ sung rm -f "${CELL}.ext" trong cleanup) để tránh rác .ext khi commit Git.
Với P-tap ([0.100, 0.380]) và N-tap ([2.900, 3.180]), phần dư tap theo phương Y là 0.055 µm mỗi bên nên theo phương X bắt buộc kéo dài tap vượt quá psc/nsc tối thiểu 0.120 µm ở ít nhất 1 hướng để thỏa licon.7 (docs/layout_rules.md §2).
Điểm chưa xác minh
Không có.
Task tiếp theo
Chuyển sang T31 — Thiết kế layout cell_inv (Inverter chuẩn H_cell = 3.600 µm) trong Magic, đạt DRC 0 lỗi (drc(full)) và Netgen LVS Circuits match uniquely.
TASK CARD — T31
Task ID: T31
Bước: P3 — Layout leaf cell cell_inv trong Magic (sky130A) + xác minh DRC & LVS.
Mục tiêu: Tạo layout chuẩn pitch-matched cho cell_inv (2 MOSFET: PMOS W=0.84 µm, L=0.15 µm và NMOS W=0.42 µm, L=0.15 µm) tuân thủ tuyệt đối docs/layout_rules.md (H_cell = 3.600 µm), vượt qua DRC 0 lỗi và Netgen LVS khớp 100% với schematic T11.
Đầu vào:
Quy chuẩn hình học & DRC: docs/layout_rules.md (H_cell = 3.600 µm, tọa độ Y khóa cứng).
Netlist schematic LVS chuẩn từ T11: verification/lvs/cell_inv_sch.spice (pins: A, Y, VDD, GND).
Script xác minh tự động: scripts/run_drc_lvs.sh.
Tag Git cần gắn trước khi chạy T31: pass-T30 trên commit 3c15e1d8820c754d9c79f9c7be77bf9eead0635f.
Hành động yêu cầu:
Cập nhật INBOX.md với VERDICT | T30 | PASS + Task Card T31; gắn tag Git pass-T30 trên commit 3c15e1d8820c754d9c79f9c7be77bf9eead0635f.
(Tùy chọn dọn rác) Nếu scripts/run_drc_lvs.sh để lại file *.ext sau extract all, dọn sạch file .ext trong cleanup hoặc chạy extract trong thư mục tạm để repo luôn sạch.
Tạo layout layout/cell/cell_inv.mag (khuyến khích sinh tái lập qua script Tcl scripts/gen_cell_inv.tcl chạy trong Magic batch) thỏa toàn bộ ràng buộc docs/layout_rules.md:
Chiều cao đúng H_cell = 3.600 µm (Y ∈ [0.000, 3.600] µm), chiều rộng W_cell gọn, là bội số 0.005 µm (khuyến nghị bội số pitch 0.46 µm hoặc 0.10 µm để dễ ghép hàng).
Ray nguồn GND (metal1, Y = [0.000, 0.480] µm) và VDD (metal1, Y = [3.120, 3.600] µm) chạy suốt từ X = 0 đến X = W_cell.
N-well phủ Y = [1.450, 3.600] µm, chạy suốt từ X = 0 đến X = W_cell để tự nối liền khi đặt cạnh cell khác.
PMOS (pfet, W = 0.840 µm, L = 0.150 µm) tại Y = [1.700, 2.540] µm; NMOS (nfet, W = 0.420 µm, L = 0.150 µm) tại Y = [0.650, 1.070] µm.
Tích hợp P-tap (ptap/psc nối GND) và N-tap (ntap/nsc nối VDD) đạt licon.7; các vùng li1/met1 đạt li.6/met1.6.
Gắn nhãn và port make trên metal1 cho đủ 4 chân: A, Y, VDD, GND (khớp tên chính xác với verification/lvs/cell_inv_sch.spice).
Chạy xác minh bằng ./scripts/run_drc_lvs.sh cell_inv, lưu toàn bộ log chạy ra logs/T31_cell_inv.log, kiểm tra:
verification/drc/cell_inv_drc.rpt → TỔNG SỐ LỖI DRC: 0.
verification/lvs/cell_inv_lay.spice → trích đúng 2 MOSFET (W=0.84u L=0.15u và W=0.42u L=0.15u, bulk nối đúng VDD/GND).
verification/lvs/cell_inv_lvs.rpt → chứa Circuits match uniquely. và Subcircuit pins: ... Circuits match uniquely. (khớp số device, kích thước W/L và pin).
Xuất hình ảnh trực quan layout reports/t31_cell_inv_layout.png (vẽ từ file .mag hoặc GDS/Magic) hiển thị rõ các lớp nwell, pdiff/ndiff, poly, li1, met1, contact và nhãn A, Y, VDD, GND kèm kích thước W_cell × 3.600 µm.
Viết reports/RR_T31.md, cập nhật TASKS.md (T30 → [x], T31 → [R]), STATE.md, CHANGELOG.md và commit Git sạch (không commit file .ext tạm).
Đầu ra bắt buộc:
layout/cell/cell_inv.mag (và scripts/gen_cell_inv.tcl nếu dùng script sinh)
verification/drc/cell_inv_drc.rpt
verification/lvs/cell_inv_lay.spice và verification/lvs/cell_inv_lvs.rpt
reports/t31_cell_inv_layout.png
logs/T31_cell_inv.log và reports/RR_T31.md
Tiêu chí PASS:
layout/cell/cell_inv.mag tuân thủ đúng chuẩn H_cell = 3.600 µm và bảng tọa độ Y trong docs/layout_rules.md §3.2 (ray VDD/GND và N-well chạy suốt chiều rộng cell).
verification/drc/cell_inv_drc.rpt báo 0 lỗi DRC ở chế độ drc(full).
verification/lvs/cell_inv_lay.spice trích đúng 2 MOSFET (sky130_fd_pr__pfet_01v8 W=0.84u L=0.15u bulk VDD, sky130_fd_pr__nfet_01v8 W=0.42u L=0.15u bulk GND), và verification/lvs/cell_inv_lvs.rpt báo Circuits match uniquely. với 0 property error.
reports/t31_cell_inv_layout.png tồn tại (> 0 B), rõ ràng, dễ kiểm tra trực quan các lớp và pin.
Đã gắn tag pass-T30, cập nhật TASKS.md (T30 → [x], T31 → [R]), STATE.md, CHANGELOG.md, reports/RR_T31.md và commit Git sạch.
Nguồn tài liệu tham chiếu [TỪ TÀI LIỆU]:
[SkyWater SKY130 Periphery Rules](https://skywater-pdk.readthedocs.io/en/main/rules/periphery.html) & [Device Details](https://skywater-pdk.readthedocs.io/en/main/rules/device-details.html).
[Magic 8.3 Invocation & Command Reference](https://opencircuitdesign.com/magic/commandref/invoke.html) (-dnull -noconsole -rcfile, drc, extract, ext2spice).
[Netgen-1.5 Reference](https://opencircuitdesign.com/netgen/reference.html) (netgen -batch lvs).
```


### [Sun Nov 29 17:27:12 +07 2026] Nguồn: USER → tiếp tục thực thi T31
```
Tiếp tục
```


### [Sun Nov 29 17:53:05 +07 2026] Nguồn: USER (Phán quyết T31 + Task Card T32 từ Gemini) → đã chuyển thành T32
```
VERDICT | T31 | PASS
Bằng chứng đã kiểm
Thực thi sinh layout & xác minh [ĐO ĐƯỢC]: logs/T31_cell_inv.log L225, L244–250 (GEN_EXIT=0, VERIFY_EXIT=0, OVERALL VERDICT: PASS, CLEAN: No temporary .ext files found).
Kiểm tra DRC (drc(full)) [ĐO ĐƯỢC]: verification/drc/cell_inv_drc.rpt L8–10 (TỔNG SỐ LỖI DRC: 0, DRC RESULT: CLEAN (0 errors)).
Trích xuất SPICE & đối chiếu Netgen LVS [ĐO ĐƯỢC]:
cell_inv_lay.spice L3–5: .subckt cell_inv GND VDD A Y, X0 Y A VDD VDD sky130_fd_pr__pfet_01v8 ... w=0.84 l=0.15, X1 Y A GND GND sky130_fd_pr__nfet_01v8 ... w=0.42 l=0.15 (khớp 100% loại thiết bị, W/L, cực bulk VDD/GND).
cell_inv_lvs.rpt L32–53: 2 devices vs 2 devices, 4 nets vs 4 nets, Netlists match uniquely., Cell pin lists are equivalent. (Y, A, VDD, GND), Final result: Circuits match uniquely., 0 property error.
Chuẩn hình học & kiểm tra trực quan [ĐO ĐƯỢC]: t31_cell_inv_layout.jpg (472754 bytes) xác nhận đúng H_cell = 3.600 µm × W_cell = 2.000 µm, ray VDD/GND (0.480 µm) và N-well ([1.450, 3.600] µm) chạy suốt chiều rộng, tích hợp P-tap/N-tap, khoảng hở biên trái/phải đủ an toàn cho abutment, pin A/Y trên metal1 rõ ràng ở kênh giữa.
Quản trị Git [ĐO ĐƯỢC]: đã gắn tag pass-T30, cập nhật scripts/run_drc_lvs.sh dọn sạch .ext, commit T31 tại 79badc48528e476454515bf70bb0a88b60c3790f (RR_T31.md).
Sai lệch
Không có.
Điểm chưa xác minh
Không có.
Task tiếp theo
Chuyển sang T32 — Thiết kế layout cell_nand2 (4 MOSFET, H_cell = 3.600 µm, dùng chia sẻ diffusion để gọn diện tích và thẳng hàng gate) trong Magic, đạt DRC 0 lỗi và Netgen LVS Circuits match uniquely.
TASK CARD — T32
Task ID: T32
Bước: P3 — Layout leaf cell cell_nand2 trong Magic (sky130A) + xác minh DRC & LVS.
Mục tiêu: Tạo layout chuẩn pitch-matched cho cell_nand2 (4 MOSFET: 2 PMOS song song W=0.84 µm, L=0.15 µm và 2 NMOS nối tiếp W=0.42 µm, L=0.15 µm) tuân thủ tuyệt đối docs/layout_rules.md (H_cell = 3.600 µm), vượt qua DRC 0 lỗi (drc(full)) và Netgen LVS khớp 100% với schematic T12.
Đầu vào:
Quy chuẩn hình học & DRC: docs/layout_rules.md (H_cell = 3.600 µm, bảng tọa độ Y §3.2).
Netlist schematic LVS chuẩn từ T12: verification/lvs/cell_nand2_sch.spice (pins: A, B, Y, VDD, GND).
Layout tham chiếu đã PASS: layout/cell/cell_inv.mag (scripts/gen_cell_inv.tcl) và script xác minh scripts/run_drc_lvs.sh.
Tag Git cần gắn trước khi chạy T32: pass-T31 trên commit 79badc48528e476454515bf70bb0a88b60c3790f.
Hành động yêu cầu:
Cập nhật INBOX.md với VERDICT | T31 | PASS + Task Card T32; gắn tag Git pass-T31 trên commit 79badc48528e476454515bf70bb0a88b60c3790f.
Xây dựng script Tcl tái lập scripts/gen_cell_nand2.tcl và chạy Magic batch sinh layout/cell/cell_nand2.mag thỏa toàn bộ docs/layout_rules.md:
Chiều cao đúng H_cell = 3.600 µm (Y ∈ [0.000, 3.600] µm), chiều rộng W_cell là bội số 0.005 µm; ray GND (Y=[0.000, 0.480]), VDD (Y=[3.120, 3.600]) và N-well (Y=[1.450, 3.600]) phủ suốt X ∈ [0, W_cell].
Chia sẻ diffusion (Euler path):
2 PMOS song song trên 1 dải pdiff liên tục (Y=[1.700, 2.540]): khuyến nghị cấu trúc VDD — [Gate A] — Y — [Gate B] — VDD (giảm điện dung nút ra Y).
2 NMOS nối tiếp trên 1 dải ndiff liên tục (Y=[0.650, 1.070]): GND — [Gate A] — (nút nội không cần contact) — [Gate B] — Y, 2 đường poly thẳng hàng theo phương Y với 2 PMOS.
Tích hợp P-tap (ptap/psc nối GND) và N-tap (ntap/nsc nối VDD) đạt licon.7; đảm bảo li.5, li.3, li.6, met1.6 và giữ khoảng hở an toàn tới 2 biên trái/phải (diff ≥ 0.135 µm, li1 ≥ 0.085 µm, met1 ≥ 0.070 µm) để ghép sát (abutment) sạch DRC.
Gắn nhãn và port make trên metal1 cho đủ 5 chân: A, B, Y, VDD, GND (khớp tên chính xác với verification/lvs/cell_nand2_sch.spice).
Chạy ./scripts/run_drc_lvs.sh cell_nand2, lưu toàn bộ log vào logs/T32_cell_nand2.log, xác nhận không còn file .ext rác.
Xuất ảnh trực quan reports/t32_cell_nand2_layout.png (hiển thị rõ các lớp, 4 MOSFET, 5 pin A, B, Y, VDD, GND và kích thước W_cell × 3.600 µm).
Viết reports/RR_T32.md, cập nhật TASKS.md (T31 → [x], T32 → [R]), STATE.md, CHANGELOG.md và commit Git sạch.
Đầu ra bắt buộc:
layout/cell/cell_nand2.mag và scripts/gen_cell_nand2.tcl
verification/drc/cell_nand2_drc.rpt
verification/lvs/cell_nand2_lay.spice và verification/lvs/cell_nand2_lvs.rpt
reports/t32_cell_nand2_layout.png
logs/T32_cell_nand2.log và reports/RR_T32.md
Tiêu chí PASS:
layout/cell/cell_nand2.mag tuân thủ đúng chuẩn H_cell = 3.600 µm và bảng tọa độ Y trong docs/layout_rules.md §3.2 (ray VDD/GND và N-well phủ suốt chiều rộng cell, khoảng hở biên đạt chuẩn abutment).
verification/drc/cell_nand2_drc.rpt báo 0 lỗi DRC ở chế độ drc(full).
verification/lvs/cell_nand2_lay.spice trích đúng 4 MOSFET (2× sky130_fd_pr__pfet_01v8 W=0.84 L=0.15 bulk VDD, 2× sky130_fd_pr__nfet_01v8 W=0.42 L=0.15 bulk GND), và verification/lvs/cell_nand2_lvs.rpt báo Circuits match uniquely. với 0 property error và đủ 5 pin tương đương (A, B, Y, VDD, GND).
reports/t32_cell_nand2_layout.png tồn tại (> 0 B), rõ ràng, dễ kiểm tra trực quan; không còn file .ext tạm.
Đã gắn tag pass-T31, cập nhật TASKS.md (T31 → [x], T32 → [R]), STATE.md, CHANGELOG.md, reports/RR_T32.md và commit Git sạch.
Nguồn tài liệu tham chiếu [TỪ TÀI LIỆU]:
[SkyWater SKY130 Periphery Rules](https://skywater-pdk.readthedocs.io/en/main/rules/periphery.html) & [Device Details](https://skywater-pdk.readthedocs.io/en/main/rules/device-details.html).
[Magic 8.3 Invocation & Command Reference](https://opencircuitdesign.com/magic/commandref/invoke.html) & [Netgen-1.5 Reference](https://opencircuitdesign.com/netgen/reference.html).
```


### [Sun Nov 29 18:11:35 +07 2026] Nguồn: USER (Phán quyết T32 + Task Card T33 từ Gemini) → đã chuyển thành T33
```
Bạn đừng có thông báo Dưới đây là nội dung chi tiết của Run Report trên ô chat, tôi có thể mở file đọc được, nhằm tránh phí tokenVERDICT | T32 | PASS
Bằng chứng đã kiểm
Thực thi sinh layout & xác minh [ĐO ĐƯỢC]: logs/T32_cell_nand2.log L303–328 (GEN_EXIT=0, VERIFY_EXIT=0, [DRC] PASS: 0 lỗi DRC!, [LVS] PASS: Circuits match uniquely!, OVERALL VERDICT: PASS, CLEAN: No temporary .ext files found).
Kiểm tra DRC (drc(full)) [ĐO ĐƯỢC]: verification/drc/cell_nand2_drc.rpt L8–10 (TỔNG SỐ LỖI DRC: 0, DRC RESULT: CLEAN (0 errors)).
Trích xuất SPICE & đối chiếu Netgen LVS [ĐO ĐƯỢC]:
cell_nand2_lay.spice L3–7: .subckt cell_nand2 GND VDD B A Y, 2× sky130_fd_pr__pfet_01v8 w=0.84 l=0.15 (song song, chung cực drain Y, bulk VDD), 2× sky130_fd_pr__nfet_01v8 w=0.42 l=0.15 (nối tiếp qua nút nội a_296_130#, bulk GND).
cell_nand2_lvs.rpt L32–54: 4 devices vs 4 devices, 6 nets vs 6 nets, Netlists match uniquely., Cell pin lists are equivalent. (VDD, A, B, Y, GND), Final result: Circuits match uniquely., 0 property error.
Chuẩn hình học & kiểm tra trực quan [ĐO ĐƯỢC]: t32_cell_nand2_layout.jpg (499797 bytes) xác nhận đúng H_cell = 3.600 µm × W_cell = 3.000 µm, ray VDD/GND và N-well phủ suốt chiều rộng, 2 gate thẳng hàng, chia sẻ diffusion chuẩn, khoảng hở biên trái/phải đạt chuẩn abutment.
Quản trị Git [ĐO ĐƯỢC]: đã gắn tag pass-T31, commit T32 tại 0edc69a2c48d5224e0f06c6930091cdcc8b06c5b (RR_T32.md).
Sai lệch
Không có.
Điểm chưa xác minh
Không có.
Task tiếp theo
Chuyển sang T33 — Thiết kế layout cell_nor2 (4 MOSFET, đối ngẫu với cell_nand2, H_cell = 3.600 µm) trong Magic, đạt DRC 0 lỗi và Netgen LVS Circuits match uniquely.
TASK CARD — T33
Task ID: T33
Bước: P3 — Layout leaf cell cell_nor2 trong Magic (sky130A) + xác minh DRC & LVS.
Mục tiêu: Tạo layout chuẩn pitch-matched cho cell_nor2 (4 MOSFET: 2 PMOS nối tiếp W=0.84 µm, L=0.15 µm và 2 NMOS song song W=0.42 µm, L=0.15 µm) tuân thủ tuyệt đối docs/layout_rules.md (H_cell = 3.600 µm), vượt qua DRC 0 lỗi (drc(full)) và Netgen LVS khớp 100% với schematic T13.
Đầu vào:
Quy chuẩn hình học & DRC: docs/layout_rules.md (H_cell = 3.600 µm, bảng tọa độ Y §3.2).
Netlist schematic LVS chuẩn từ T13: verification/lvs/cell_nor2_sch.spice (pins: A, B, Y, VDD, GND).
Layout tham chiếu đã PASS: layout/cell/cell_nand2.mag (scripts/gen_cell_nand2.tcl) và scripts/run_drc_lvs.sh.
Tag Git cần gắn trước khi chạy T33: pass-T32 trên commit 0edc69a2c48d5224e0f06c6930091cdcc8b06c5b.
Hành động yêu cầu:
Cập nhật INBOX.md với VERDICT | T32 | PASS + Task Card T33; gắn tag Git pass-T32 trên commit 0edc69a2c48d5224e0f06c6930091cdcc8b06c5b.
Đọc trước verification/lvs/cell_nor2_sch.spice để xác định chính xác MOSFET PMOS nào nối về VDD và MOSFET PMOS nào nối ra Y (gán đúng nhãn Gate A/B ngay từ đầu tránh đảo pin LVS).
Xây dựng script Tcl tái lập scripts/gen_cell_nor2.tcl và chạy Magic batch sinh layout/cell/cell_nor2.mag thỏa toàn bộ docs/layout_rules.md:
Chiều cao đúng H_cell = 3.600 µm (Y ∈ [0.000, 3.600] µm), chiều rộng W_cell = 3.000 µm (hoặc bội số 0.005 µm gọn); ray GND (Y=[0.000, 0.480]), VDD (Y=[3.120, 3.600]) và N-well (Y=[1.450, 3.600]) phủ suốt X ∈ [0, W_cell].
Chia sẻ diffusion (Euler path):
2 PMOS nối tiếp trên 1 dải pdiff liên tục (Y=[1.700, 2.540]): VDD — [Gate] — (nút nội không cần contact) — [Gate] — Y.
2 NMOS song song trên 1 dải ndiff liên tục (Y=[0.650, 1.070]): GND — [Gate] — Y — [Gate] — GND, 2 đường poly thẳng hàng theo phương Y với 2 PMOS.
Tích hợp P-tap (ptap/psc nối GND) và N-tap (ntap/nsc nối VDD) đạt licon.7; giữ khoảng hở biên trái/phải đạt chuẩn abutment (diff ≥ 0.135 µm, li1 ≥ 0.085 µm, met1 ≥ 0.070 µm).
Gắn nhãn và port make trên metal1 cho đủ 5 chân: A, B, Y, VDD, GND khớp với verification/lvs/cell_nor2_sch.spice.
Chạy ./scripts/run_drc_lvs.sh cell_nor2, lưu toàn bộ log vào logs/T33_cell_nor2.log, xác nhận không còn file .ext tạm.
Xuất ảnh trực quan reports/t33_cell_nor2_layout.png hiển thị rõ các lớp, 4 MOSFET, 5 pin và kích thước W_cell × 3.600 µm.
Viết reports/RR_T33.md, cập nhật TASKS.md (T32 → [x], T33 → [R]), STATE.md, CHANGELOG.md và commit Git sạch.
Đầu ra bắt buộc:
layout/cell/cell_nor2.mag và scripts/gen_cell_nor2.tcl
verification/drc/cell_nor2_drc.rpt
verification/lvs/cell_nor2_lay.spice và verification/lvs/cell_nor2_lvs.rpt
reports/t33_cell_nor2_layout.png
logs/T33_cell_nor2.log và reports/RR_T33.md
Tiêu chí PASS:
layout/cell/cell_nor2.mag tuân thủ đúng chuẩn H_cell = 3.600 µm và bảng tọa độ Y trong docs/layout_rules.md §3.2 (ray VDD/GND và N-well phủ suốt chiều rộng cell, khoảng hở biên đạt chuẩn abutment).
verification/drc/cell_nor2_drc.rpt báo 0 lỗi DRC ở chế độ drc(full).
verification/lvs/cell_nor2_lay.spice trích đúng 4 MOSFET (2× sky130_fd_pr__pfet_01v8 W=0.84 L=0.15 bulk VDD, 2× sky130_fd_pr__nfet_01v8 W=0.42 L=0.15 bulk GND), và verification/lvs/cell_nor2_lvs.rpt báo Circuits match uniquely. với 0 property error và đủ 5 pin tương đương (A, B, Y, VDD, GND).
reports/t33_cell_nor2_layout.png tồn tại (> 0 B), rõ ràng; không còn file .ext tạm.
Đã gắn tag pass-T32, cập nhật TASKS.md (T32 → [x], T33 → [R]), STATE.md, CHANGELOG.md, reports/RR_T33.md và commit Git sạch.
Nguồn tài liệu tham chiếu [TỪ TÀI LIỆU]:
[SkyWater SKY130 Periphery Rules](https://skywater-pdk.readthedocs.io/en/main/rules/periphery.html) & [Device Details](https://skywater-pdk.readthedocs.io/en/main/rules/device-details.html).
[Magic 8.3 Invocation & Command Reference](https://opencircuitdesign.com/magic/commandref/invoke.html) & [Netgen-1.5 Reference](https://opencircuitdesign.com/netgen/reference.html).
```

## [Sun Nov 29 18:33:03 +07 2026] VERDICT | T33 | PASS & TASK CARD — T34
```
VERDICT | T33 | PASS
Bằng chứng đã kiểm
Thực thi sinh layout & xác minh [ĐO ĐƯỢC]: logs/T33_cell_nor2.log L306–334 (GEN_EXIT: 0, VERIFY_EXIT: 0, [DRC] PASS: 0 lỗi DRC!, [LVS] PASS: Circuits match uniquely!, OVERALL VERDICT: PASS, CLEAN: No temporary .ext files found).
Kiểm tra DRC (drc(full)) [ĐO ĐƯỢC]: verification/drc/cell_nor2_drc.rpt L8–10 (TỔNG SỐ LỖI DRC: 0, DRC RESULT: CLEAN (0 errors)).
Trích xuất SPICE & đối chiếu Netgen LVS [ĐO ĐƯỢC]:
cell_nor2_lay.spice L3–7: .subckt cell_nor2 GND VDD A B Y, 2× sky130_fd_pr__pfet_01v8 w=0.84 l=0.15 (nối tiếp qua a_296_340#, bulk VDD), 2× sky130_fd_pr__nfet_01v8 w=0.42 l=0.15 (song song chung cực drain Y, bulk GND).
cell_nor2_lvs.rpt L32–54: 4 devices vs 4 devices, 6 nets vs 6 nets, Netlists match uniquely., Cell pin lists are equivalent. (GND, VDD, Y, B, A), Final result: Circuits match uniquely., 0 property error.
Chuẩn hình học & kiểm tra trực quan [ĐO ĐƯỢC]: t33_cell_nor2_layout.jpg (496027 bytes) xác nhận đúng H_cell = 3.600 µm × W_cell = 3.000 µm đồng bộ hoàn toàn với cell_nand2, ray VDD/GND và N-well chạy suốt, 2 gate thẳng hàng, khoảng hở biên trái/phải đạt chuẩn abutment.
Quản trị Git [ĐO ĐƯỢC]: đã gắn tag pass-T32, commit T33 tại ce7a237d7874a201909d798b5d17e7853122e974 (RR_T33.md).
Sai lệch
Không có.
Điểm chưa xác minh
Không có.
Task tiếp theo
Chuyển sang T34 — Thiết kế layout phân cấp cell_xor2 (4× cell_nand2 đặt abutment trên 1 hàng H_cell = 3.600 µm, nối liên kết bằng metal2 + via1), đạt DRC 0 lỗi và Netgen LVS Circuits match uniquely.
TASK CARD — T34
Task ID: T34
Bước: P3 — Layout phân cấp cell_xor2 (4× cell_nand2 = 16 MOSFET) trong Magic (sky130A) + xác minh DRC & LVS.
Mục tiêu: Tạo layout phân cấp cho cell_xor2 bằng cách đặt 4 instance layout/cell/cell_nand2.mag liền kề (abutment) trên 1 hàng chuẩn H_cell = 3.600 µm (W_cell = 12.000 µm), đi dây liên kết nội bộ bằng metal2 + via1, vượt qua DRC 0 lỗi (drc(full)) và Netgen LVS khớp 100% với schematic T14.
Đầu vào:
Quy chuẩn hình học & phân tầng kim loại: docs/layout_rules.md (H_cell = 3.600 µm, via1 0.260 µm, met2.1/met2.2 ≥ 0.140 µm, met2.6 ≥ 0.0676 µm²).
Subcell đã PASS: layout/cell/cell_nand2.mag (3.000 × 3.600 µm).
Netlist schematic LVS chuẩn từ T14: verification/lvs/cell_xor2_sch.spice (pins: A, B, Y, VDD, GND; 4× cell_nand2).
Script xác minh: scripts/run_drc_lvs.sh.
Tag Git cần gắn trước khi chạy T34: pass-T33 trên commit ce7a237d7874a201909d798b5d17e7853122e974.
Hành động yêu cầu:
Cập nhật INBOX.md với VERDICT | T33 | PASS + Task Card T34; gắn tag Git pass-T33 trên commit ce7a237d7874a201909d798b5d17e7853122e974.
Cập nhật nhẹ hàm cleanup() trong scripts/run_drc_lvs.sh để dọn sạch toàn bộ file .ext tạm của cả cell cha lẫn subcell (rm -f ./*.ext layout/cell/*.ext layout/slice/*.ext layout/top/*.ext hoặc chạy extract trong $TMP_DIR) khi xác minh cell phân cấp.
Đọc verification/lvs/cell_xor2_sch.spice để kiểm tra chính xác kết nối 4 cổng cell_nand2: n1 = NAND(A, B), n2 = NAND(A, n1), n3 = NAND(B, n1), Y = NAND(n2, n3).
Xây dựng script Tcl tái lập scripts/gen_cell_xor2.tcl và chạy Magic batch sinh layout/cell/cell_xor2.mag:
Đặt 4 instance cell_nand2 bằng getcell cell_nand2 tại X = 0.000, 3.000, 6.000, 9.000 µm (Y = 0.000 µm) → kích thước tổng 12.000 × 3.600 µm, ray VDD/GND và N-well tự nối liền bằng abutment.
Đi dây liên kết nội bộ (A, B, n1, n2, n3) bằng via1 (từ các pad pin metal1 của 4 cell_nand2) lên metal2 trên các track ngang tách biệt trong khoảng Y ∈ [0.600, 3.000] µm (đảm bảo met2.1 ≥ 0.140 µm, met2.2 ≥ 0.140 µm, via.2 ≥ 0.060 µm, met2.6 ≥ 0.0676 µm²; ưu tiên giữ sạch các đường ray VDD/GND và giữ khoảng hở biên trái/phải cho metal2 để tiếp tục abutment ở T36/T37).
Gắn nhãn và port make ở cấp cell_xor2 cho đủ 5 chân: VDD (trên metal1), GND (trên metal1), A, B, Y (trên metal2 hoặc metal1 thoáng, ghi rõ lớp và tọa độ để tái dùng ở T36/T37).
Chạy ./scripts/run_drc_lvs.sh cell_xor2, lưu toàn bộ log vào logs/T34_cell_xor2.log, xác nhận:
verification/drc/cell_xor2_drc.rpt → TỔNG SỐ LỖI DRC: 0 (drc(full)).
verification/lvs/cell_xor2_lvs.rpt → Circuits match uniquely. (khớp 4× cell_nand2 / 16 MOSFET, 0 property error, đủ 5 pin tương đương A, B, Y, VDD, GND).
Không còn sót bất kỳ file .ext nào (cell_xor2.ext, cell_nand2.ext).
Xuất ảnh trực quan reports/t34_cell_xor2_layout.png thể hiện rõ 4 khối cell_nand2, hệ thống đi dây metal2/via1 phân biệt màu các net A, B, n1, n2, n3, Y và kích thước 12.000 × 3.600 µm.
Viết reports/RR_T34.md, cập nhật TASKS.md (T33 → [x], T34 → [R]), STATE.md, CHANGELOG.md và commit Git sạch.
Đầu ra bắt buộc:
layout/cell/cell_xor2.mag và scripts/gen_cell_xor2.tcl
verification/drc/cell_xor2_drc.rpt
verification/lvs/cell_xor2_lay.spice và verification/lvs/cell_xor2_lvs.rpt
reports/t34_cell_xor2_layout.png
logs/T34_cell_xor2.log và reports/RR_T34.md
Tiêu chí PASS:
layout/cell/cell_xor2.mag là layout phân cấp chứa đúng 4 instance cell_nand2 đặt abutment trên chiều cao H_cell = 3.600 µm (12.000 × 3.600 µm), ray VDD/GND và N-well liền mạch.
verification/drc/cell_xor2_drc.rpt báo 0 lỗi DRC ở chế độ drc(full).
verification/lvs/cell_xor2_lvs.rpt báo Circuits match uniquely. (khớp 4× cell_nand2 / 16 MOSFET, 0 property error, đủ 5 pin tương đương A, B, Y, VDD, GND).
reports/t34_cell_xor2_layout.png tồn tại (> 0 B), rõ ràng; không còn sót file .ext tạm.
Đã gắn tag pass-T33, cập nhật TASKS.md (T33 → [x], T34 → [R]), STATE.md, CHANGELOG.md, reports/RR_T34.md và commit Git sạch.
Nguồn tài liệu tham chiếu [TỪ TÀI LIỆU]:
[SkyWater SKY130 Periphery Rules](https://skywater-pdk.readthedocs.io/en/main/rules/periphery.html) (via.1a, via.2, met2.1, met2.2, met2.6).
[Magic 8.3 Invocation & Command Reference](https://opencircuitdesign.com/magic/commandref/invoke.html) & [Netgen-1.5 Reference](https://opencircuitdesign.com/netgen/reference.html). Không cần thông báo Dưới đây là nội dung chi tiết của Run Report để tránh lãng phí token, tôi có thể mở file đọc được.
```

## [Sun Nov 29 19:19:22 +07 2026] VERDICT | T34 | PASS & TASK CARD — T35
```
VERDICT | T34 | PASS
Bằng chứng đã kiểm
Thực thi sinh layout & xác minh [ĐO ĐƯỢC]: logs/T34_cell_xor2.log L238–258, L338 (GEN_EXIT: 0, VERIFY_EXIT: 0, [DRC] PASS: 0 lỗi DRC!, [LVS] PASS: Circuits match uniquely!, OVERALL VERDICT: PASS, CLEAN: No temporary .ext files found.).
Kiểm tra DRC (drc(full)) [ĐO ĐƯỢC]: verification/drc/cell_xor2_drc.rpt L8–10 (TỔNG SỐ LỖI DRC: 0, DRC RESULT: CLEAN (0 errors)).
Trích xuất SPICE & đối chiếu Netgen LVS phân cấp [ĐO ĐƯỢC]:
cell_xor2_lay.spice L10–15: .subckt cell_xor2 B A Y GND VDD chứa đúng 4 instance cell_nand2 (Xcell_nand2_0..3, tương đương 16 MOSFET) đấu nối đúng mạch XOR.
cell_xor2_lvs.rpt L32–75: cả subcell cell_nand2 (4 devices, 6 nets) lẫn top cell_xor2 (4× cell_nand2, 8 nets) đều Netlists match uniquely., Cell pin lists are equivalent. (Y, A, B, VDD, GND), Final result: Circuits match uniquely., 0 property error.
Chuẩn hình học & kiểm tra trực quan [ĐO ĐƯỢC]: t34_cell_xor2_layout.jpg (523575 bytes) xác nhận 4× cell_nand2 đặt abutment gọn trên 12.000 × 3.600 µm, ray VDD/GND và N-well liền mạch, 5 track metal2 chia 2 dải trên/dưới sạch không cần metal3, 3 port A, B, Y nằm thoáng sẵn sàng nối tầng trên.
Quản trị Git [ĐO ĐƯỢC]: đã gắn tag pass-T33, cập nhật cleanup() trong scripts/run_drc_lvs.sh dọn sạch .ext đa cấp, commit T34 tại 1077f676451a660a9f5d1eeb2260ff2e4b370e5b (RR_T34.md).
Sai lệch
Không có.
Điểm chưa xác minh
Không có.
Task tiếp theo
Chuyển sang T35 — Thiết kế layout leaf cell cell_mux2 (Transmission Gate MUX 2:1, 4 MOSFET, H_cell = 3.600 µm) trong Magic, đạt DRC 0 lỗi và Netgen LVS Circuits match uniquely.
TASK CARD — T35
Task ID: T35
Bước: P3 — Layout leaf cell cell_mux2 (Transmission Gate MUX 2:1, 4 MOSFET) trong Magic (sky130A) + xác minh DRC & LVS.
Mục tiêu: Tạo layout chuẩn pitch-matched cho cell_mux2 (4 MOSFET: 2 PMOS W=0.84 µm, L=0.15 µm và 2 NMOS W=0.42 µm, L=0.15 µm cấu thành 2 Transmission Gate) tuân thủ tuyệt đối docs/layout_rules.md (H_cell = 3.600 µm), vượt qua DRC 0 lỗi (drc(full)) và Netgen LVS khớp 100% với schematic T15.
Đầu vào:
Quy chuẩn hình học & DRC: docs/layout_rules.md (H_cell = 3.600 µm, bảng tọa độ Y §3.2).
Netlist schematic LVS chuẩn từ T15: verification/lvs/cell_mux2_sch.spice (pins: D0, D1, S, SB, Y, VDD, GND).
Các cell mẫu đã PASS: layout/cell/cell_nand2.mag, layout/cell/cell_nor2.mag và scripts/run_drc_lvs.sh.
Tag Git cần gắn trước khi chạy T35: pass-T34 trên commit 1077f676451a660a9f5d1eeb2260ff2e4b370e5b.
Hành động yêu cầu:
Cập nhật INBOX.md với VERDICT | T34 | PASS + Task Card T35; gắn tag Git pass-T34 trên commit 1077f676451a660a9f5d1eeb2260ff2e4b370e5b.
Đọc trước verification/lvs/cell_mux2_sch.spice để xác nhận chính xác cực tính gate của 2 Transmission Gate:
TG0 (D0 ↔ Y, dẫn khi S=0, SB=1): PMOS gate = S, NMOS gate = SB.
TG1 (D1 ↔ Y, dẫn khi S=1, SB=0): PMOS gate = SB, NMOS gate = S.
Xây dựng script Tcl tái lập scripts/gen_cell_mux2.tcl và chạy Magic batch sinh layout/cell/cell_mux2.mag thỏa toàn bộ docs/layout_rules.md:
Chiều cao đúng H_cell = 3.600 µm (Y ∈ [0.000, 3.600] µm), chiều rộng W_cell gọn là bội số 0.005 µm; ray GND (Y=[0.000, 0.480]), VDD (Y=[3.120, 3.600]) và N-well (Y=[1.450, 3.600]) phủ suốt X ∈ [0, W_cell].
Chia sẻ diffusion tối ưu:
pdiff (Y=[1.700, 2.540]): D0 — [Gate S] — Y — [Gate SB] — D1.
ndiff (Y=[0.650, 1.070]): D0 — [Gate SB] — Y — [Gate S] — D1.
Cực D0, Y, D1 thẳng hàng dọc giữa PMOS và NMOS, nối bằng li1 dọc; cắt rời thanh poly giữa NMOS (Y=[0.520, 1.200]) và PMOS (Y=[1.570, 2.670]) thỏa poly.2 ≥ 0.210 µm, nối chéo cặp gate S và SB sạch DRC bằng pc + li1/metal1 (dùng metal2 + via1 nếu cần nhảy cầu tránh cắt nhau).
Bắt buộc tích hợp P-tap nối GND và N-tap nối VDD để bảo đảm cực bulk PMOS = VDD và bulk NMOS = GND khi LVS độc lập.
Gắn nhãn và port make cho đủ 7 chân: D0, D1, S, SB, Y, VDD, GND (khớp 100% tên pin trong verification/lvs/cell_mux2_sch.spice), giữ khoảng hở biên trái/phải đạt chuẩn abutment.
Chạy ./scripts/run_drc_lvs.sh cell_mux2, lưu toàn bộ log vào logs/T35_cell_mux2.log, xác nhận 0 lỗi DRC (drc(full)), LVS Circuits match uniquely. và không còn file .ext tạm.
Xuất ảnh trực quan reports/t35_cell_mux2_layout.png hiển thị rõ các lớp, 4 MOSFET TG, đường nối chéo S/SB, 7 pin và kích thước W_cell × 3.600 µm.
Viết reports/RR_T35.md (ghi rõ tọa độ & lớp của 5 pin tín hiệu D0, D1, S, SB, Y để tái dùng ở T37), cập nhật TASKS.md (T34 → [x], T35 → [R]), STATE.md, CHANGELOG.md và commit Git sạch.
Đầu ra bắt buộc:
layout/cell/cell_mux2.mag và scripts/gen_cell_mux2.tcl
verification/drc/cell_mux2_drc.rpt
verification/lvs/cell_mux2_lay.spice và verification/lvs/cell_mux2_lvs.rpt
reports/t35_cell_mux2_layout.png
logs/T35_cell_mux2.log và reports/RR_T35.md
Tiêu chí PASS:
layout/cell/cell_mux2.mag tuân thủ đúng chuẩn H_cell = 3.600 µm và bảng tọa độ Y trong docs/layout_rules.md §3.2 (ray VDD/GND và N-well phủ suốt chiều rộng cell, khoảng hở biên đạt chuẩn abutment).
verification/drc/cell_mux2_drc.rpt báo 0 lỗi DRC ở chế độ drc(full).
verification/lvs/cell_mux2_lay.spice trích đúng 4 MOSFET (2× sky130_fd_pr__pfet_01v8 W=0.84 L=0.15 bulk VDD, 2× sky130_fd_pr__nfet_01v8 W=0.42 L=0.15 bulk GND), và verification/lvs/cell_mux2_lvs.rpt báo Circuits match uniquely. với 0 property error và đủ 7 pin tương đương (D0, D1, S, SB, Y, VDD, GND).
reports/t35_cell_mux2_layout.png tồn tại (> 0 B), rõ ràng; không còn sót file .ext tạm.
Đã gắn tag pass-T34, cập nhật TASKS.md (T34 → [x], T35 → [R]), STATE.md, CHANGELOG.md, reports/RR_T35.md và commit Git sạch.
Nguồn tài liệu tham chiếu [TỪ TÀI LIỆU]:
[SkyWater SKY130 Periphery Rules](https://skywater-pdk.readthedocs.io/en/main/rules/periphery.html) (poly.2, licon.8a, licon.14, li.3, met1.2, via.1a, met2.1/2).
[Magic 8.3 Invocation & Command Reference](https://opencircuitdesign.com/magic/commandref/invoke.html) & [Netgen-1.5 Reference](https://opencircuitdesign.com/netgen/reference.html).
```

---
### Chỉ thị nhận: Mon Nov 30 07:50:34 +07 2026

VERDICT | T35 | PASS
Bằng chứng đã kiểm
Thực thi sinh layout & xác minh [ĐO ĐƯỢC]: logs/T35_cell_mux2.log L428–447, L501–505 (GEN_EXIT: 0, VERIFY_EXIT: 0, [DRC] PASS: 0 lỗi DRC!, [LVS] PASS: Circuits match uniquely!, OVERALL VERDICT: PASS, CLEAN: No temporary .ext files found.).
Kiểm tra DRC (drc(full)) [ĐO ĐƯỢC]: verification/drc/cell_mux2_drc.rpt L8–10 (TỔNG SỐ LỖI DRC: 0, DRC RESULT: CLEAN (0 errors)).
Trích xuất SPICE & đối chiếu Netgen LVS [ĐO ĐƯỢC]:
cell_mux2_lay.spice L3–7: .subckt cell_mux2 GND VDD D0 Y D1 S SB, đúng 4 MOSFET Transmission Gate (2× sky130_fd_pr__pfet_01v8 w=0.84 l=0.15 bulk VDD, 2× sky130_fd_pr__nfet_01v8 w=0.42 l=0.15 bulk GND), đúng cực tính TG0 (D0↔Y: PMOS=S, NMOS=SB) và TG1 (D1↔Y: PMOS=SB, NMOS=S).
cell_mux2_lvs.rpt L32–58: 4 devices vs 4 devices, 7 nets vs 7 nets, Netlists match uniquely., Cell pin lists are equivalent. (Y, VDD, S, SB, GND, D0, D1), Final result: Circuits match uniquely., 0 property error.
Chuẩn hình học & kiểm tra trực quan [ĐO ĐƯỢC]: t35_cell_mux2_layout.jpg (572314 bytes) xác nhận đúng H_cell = 3.600 µm × W_cell = 4.900 µm, ray VDD/GND và N-well phủ suốt chiều rộng, tích hợp P-tap/N-tap, cầu metal2 cho SB tránh giao cắt metal1 của S, khoảng hở biên trái/phải đạt chuẩn abutment; bảng tọa độ 7 pin đã ghi đủ trong RR_T35.md §3 để tái dùng ở T37.
Quản trị Git [ĐO ĐƯỢC]: đã gắn tag pass-T34, commit T35 tại d68054c (RR_T35.md).
Sai lệch
Không có sai lệch tiêu chí PASS.
Ghi chú thẩm mỹ nhỏ (không chặn PASS): trên hình t35_cell_mux2_layout.jpg, nhãn chú thích Cầu Metal2 (Net SB) hơi chồng nhẹ chữ Pin: Y (M1) và Pin: GND (M1) hơi chồng chữ W_cell = 4.900 µm (chỉ là vị trí nhãn vẽ matplotlib, không ảnh hưởng layout .mag; có thể chỉnh nhẹ khi tổng hợp hình cho báo cáo P6).
Điểm chưa xác minh
Không có. (Tất cả leaf cell cơ sở cell_inv, cell_nand2, cell_nor2, cell_xor2, cell_mux2 đều đã PASS DRC & LVS!)
Task tiếp theo
Chuyển sang T36 — Thiết kế layout phân cấp cell_fa (Full Adder 1-bit: 2× cell_xor2 + 3× cell_nand2 = 44 MOSFET) trong Magic, đạt DRC 0 lỗi và Netgen LVS Circuits match uniquely.
TASK CARD — T36
Task ID: T36
Bước: P3 — Layout phân cấp cell_fa (Full Adder 1-bit, 44 MOSFET) trong Magic (sky130A) + xác minh DRC & LVS.
Mục tiêu: Tạo layout phân cấp cho cell_fa từ 2 instance layout/cell/cell_xor2.mag và 3 instance layout/cell/cell_nand2.mag đã PASS, tuân thủ tuyệt đối docs/layout_rules.md, vượt qua DRC 0 lỗi (drc(full)) và Netgen LVS khớp 100% với schematic T16.
Đầu vào:
Quy chuẩn hình học & phân tầng kim loại: docs/layout_rules.md (H_cell = 3.600 µm, via2 0.280 µm, via2.2 ≥ 0.120 µm, met3.1/met3.2 ≥ 0.300 µm, met3.6 ≥ 0.2400 µm²).
Subcell đã PASS: layout/cell/cell_xor2.mag (12.000 × 3.600 µm) và layout/cell/cell_nand2.mag (3.000 × 3.600 µm).
Netlist schematic LVS chuẩn từ T16: verification/lvs/cell_fa_sch.spice (pins: A, B, Cin, Sum, Cout, VDD, GND).
Script xác minh: scripts/run_drc_lvs.sh.
Tag Git cần gắn trước khi chạy T36: pass-T35 trên commit d68054c.
Hành động yêu cầu:
Cập nhật INBOX.md với VERDICT | T35 | PASS + Task Card T36; gắn tag Git pass-T35 trên commit d68054c.
Đọc verification/lvs/cell_fa_sch.spice để xác nhận chính xác sơ đồ kết nối 5 subcell:
Xxor1: p = A ⊕ B (cell_xor2)
Xxor2: Sum = p ⊕ Cin (cell_xor2)
Xnand1: n1 = NAND(A, B) (cell_nand2)
Xnand2: n2 = NAND(p, Cin) (cell_nand2)
Xnand3: Cout = NAND(n1, n2) (cell_nand2)
Xây dựng script Tcl tái lập scripts/gen_cell_fa.tcl và chạy Magic batch sinh layout/cell/cell_fa.mag:
Đặt 5 subcell phân cấp (getcell cell_xor2, getcell cell_nand2) theo bố cục abutment chuẩn H_cell = 3.600 µm (ưu tiên 1 hàng abutment 33.000 × 3.600 µm: Xxor1 | Xnand1 | Xxor2 | Xnand2 | Xnand3 để ray VDD/GND/N-well liền mạch và dễ xếp đồng bộ trong slice_alu1b, hoặc 2 hàng đối xứng chia sẻ ray nguồn nếu gọn hơn — ghi rõ kích thước W × H trong RR_T36.md).
Đi dây liên kết 6 tín hiệu nội/ngoại (A, B, Cin, p, n1, n2) trên tầng metal3 (kết nối xuống port metal2/metal1 của các subcell qua via2/via1) để không va chạm mạng metal2 bên trong cell_xor2.
Gắn nhãn và port make ở cấp cell_fa cho đủ 7 chân: A, B, Cin, Sum, Cout, VDD, GND (khớp 100% tên pin trong verification/lvs/cell_fa_sch.spice), đảm bảo khoảng hở biên an toàn cho abutment ở T37.
Chạy ./scripts/run_drc_lvs.sh cell_fa, lưu toàn bộ log vào logs/T36_cell_fa.log, xác nhận:
verification/drc/cell_fa_drc.rpt → TỔNG SỐ LỖI DRC: 0 (drc(full)).
verification/lvs/cell_fa_lvs.rpt → Circuits match uniquely. (khớp 2× cell_xor2 + 3× cell_nand2 = 44 MOSFET, 0 property error, đủ 7 pin tương đương A, B, Cin, Sum, Cout, VDD, GND).
Không còn sót bất kỳ file .ext nào trong workspace.
Xuất ảnh trực quan reports/t36_cell_fa_layout.png thể hiện rõ 5 subcell, mạng dây metal3/via2 phân màu rõ từng net (A, B, Cin, p, n1, n2, Sum, Cout) và tọa độ 7 port (không chồng nhãn).
Viết reports/RR_T36.md (kèm bảng tọa độ & lớp của 7 pin để tái dùng ở T37), cập nhật TASKS.md (T35 → [x], T36 → [R]), STATE.md, CHANGELOG.md và commit Git sạch.
Đầu ra bắt buộc:
layout/cell/cell_fa.mag và scripts/gen_cell_fa.tcl
verification/drc/cell_fa_drc.rpt
verification/lvs/cell_fa_lay.spice và verification/lvs/cell_fa_lvs.rpt
reports/t36_cell_fa_layout.png
logs/T36_cell_fa.log và reports/RR_T36.md
Tiêu chí PASS:
layout/cell/cell_fa.mag là layout phân cấp chứa đúng 2× cell_xor2 + 3× cell_nand2 đặt abutment đúng chuẩn docs/layout_rules.md, ray VDD/GND và N-well liền mạch.
verification/drc/cell_fa_drc.rpt báo 0 lỗi DRC ở chế độ drc(full).
verification/lvs/cell_fa_lvs.rpt báo Circuits match uniquely. (khớp 2× cell_xor2 + 3× cell_nand2 / 44 MOSFET, 0 property error, đủ 7 pin tương đương A, B, Cin, Sum, Cout, VDD, GND).
reports/t36_cell_fa_layout.png tồn tại (> 0 B), rõ ràng; không còn sót file .ext tạm.
Đã gắn tag pass-T35, cập nhật TASKS.md (T35 → [x], T36 → [R]), STATE.md, CHANGELOG.md, reports/RR_T36.md và commit Git sạch.
Nguồn tài liệu tham chiếu [TỪ TÀI LIỆU]:
[SkyWater SKY130 Periphery Rules](https://skywater-pdk.readthedocs.io/en/main/rules/periphery.html) (via2.1a, via2.2, met3.1, met3.2, met3.6).
[Magic 8.3 Invocation & Command Reference](https://opencircuitdesign.com/magic/commandref/invoke.html) & [Netgen-1.5 Reference](https://opencircuitdesign.com/netgen/reference.html).


---
### [Tue Dec  1 17:25:17 +07 2026] Nguồn: USER (VERDICT T36 + Task Card T37 từ Gemini) → đã chuyển thành T37
```
VERDICT | T36 | PASS
Bằng chứng đã kiểm
Thực thi sinh layout & xác minh [ĐO ĐƯỢC]: logs/T36_cell_fa.log L392–411, L523–527 (GEN_EXIT: 0, VERIFY_EXIT: 0, [DRC] PASS: 0 lỗi DRC!, [LVS] PASS: Circuits match uniquely!, OVERALL VERDICT: PASS, CLEAN: No temporary .ext files found.).
Kiểm tra DRC (drc(full)) [ĐO ĐƯỢC]: verification/drc/cell_fa_drc.rpt L8–10 (TỔNG SỐ LỖI DRC: 0, DRC RESULT: CLEAN (0 errors)).
Trích xuất SPICE & đối chiếu Netgen LVS 3 cấp phân cấp [ĐO ĐƯỢC]:
cell_fa_lay.spice L17–23 (1096 bytes): .subckt cell_fa GND VDD A B Cin Sum Cout gồm đúng 2× cell_xor2 + 3× cell_nand2 (44 MOSFET).
cell_fa_lvs.rpt L32–99: cả 3 cấp (cell_nand2 4 MOSFET → cell_xor2 4× cell_nand2 → cell_fa 5 subcell, 10 nets, 7 pins Sum, Cout, VDD, GND, A, B, Cin) đều Netlists match uniquely., Cell pin lists are equivalent., Final result: Circuits match uniquely., 0 property error.
Chuẩn hình học & kiểm tra trực quan [ĐO ĐƯỢC]: t36_cell_fa_layout.jpg (695903 bytes) xác nhận bố cục 1 hàng abutment gọn 33.000 × 3.600 µm, ray VDD/GND và N-well liền mạch suốt chiều rộng, 4 track metal3 sạch không cần metal4, bảng tọa độ 7 pin đã ghi rõ trong RR_T36.md §3 để tái dùng ở T37.
Quản trị Git [ĐO ĐƯỢC]: đã gắn tag pass-T35, commit T36 tại 2183c77 (RR_T36.md).
Sai lệch
Không có sai lệch tiêu chí PASS.
Ghi chú biên tập nhỏ (không chặn PASS): trong RR_T36.md §4 có ghi trích 1216 bytes cho cell_fa_lay.spice, trong khi log thực tế T36_cell_fa.log L402 và file cell_fa_lay.spice là 1096 bytes.
Điểm chưa xác minh
Không có. (Tất cả 6 cell thư viện cell_inv, cell_nand2, cell_nor2, cell_xor2, cell_mux2, cell_fa đều đã hoàn tất PASS DRC & LVS!)
Task tiếp theo
Chuyển sang T37 (mốc cuối cùng của Pha P3) — Thiết kế layout phân cấp slice_alu1b (1-bit ALU slice: 16 subcell = 118 MOSFET, 15 pins) trong Magic, đạt DRC 0 lỗi và Netgen LVS Circuits match uniquely.
TASK CARD — T37
Task ID: T37
Bước: P3 — Layout phân cấp slice_alu1b (1-bit ALU slice: 16 subcell = 118 MOSFET) trong Magic (sky130A) + xác minh DRC & LVS.
Mục tiêu: Tạo layout phân cấp sạch DRC (0 lỗi drc(full)) và LVS (Circuits match uniquely.) cho slice_alu1b từ 6 thư viện cell đã PASS (T31–T36), với bố cục đa hàng có kỷ luật và vị trí pin tối ưu sẵn sàng để xếp 4 bit-slice thành top_alu4 ở T38.
Đầu vào:
6 subcell đã PASS trong layout/cell/: cell_inv.mag (2.0 × 3.6 µm), cell_nand2.mag (3.0 × 3.6 µm), cell_nor2.mag (3.0 × 3.6 µm), cell_xor2.mag (12.0 × 3.6 µm), cell_mux2.mag (4.9 × 3.6 µm), cell_fa.mag (33.0 × 3.6 µm).
Netlist schematic LVS chuẩn từ T17: verification/lvs/slice_alu1b_sch.spice (16 subcell con = 118 MOSFET; 15 pins: A, B, Cin, A_prev, A_next, S0, S1, S2, S0B, S1B, S2B, Result, Cout, VDD, GND).
Quy chuẩn docs/layout_rules.md và script scripts/run_drc_lvs.sh.
Tag Git cần gắn trước khi chạy T37: pass-T36 trên commit 2183c77.
Hành động yêu cầu:
Cập nhật INBOX.md với VERDICT | T36 | PASS + Task Card T37; gắn tag Git pass-T36 trên commit 2183c77.
Đọc kỹ verification/lvs/slice_alu1b_sch.spice để chốt danh sách chính xác 16 subcell con và toàn bộ mạng kết nối nội bộ (b_eff, sum, y_and, y_or, y_xor, y_not, mux_logic, mux_xn, mux_sh, mux_lo, mux_hi, mux_out, buf1, Result, Cout) — đặc biệt kiểm tra đúng cực tính D0/D1 và S/SB trên cả 6 cell_mux2.
Nếu dùng tầng metal4 (via3 + metal4) cho các đường trục dọc/ngang vượt qua cell_fa (vốn đã dùng metal3), trích xuất trước quy tắc DRC của via3 và met4 từ /foss/pdks/sky130A/libs.tech/magic/sky130A.tech (ghi vào log T37_slice_alu1b.log và bổ sung ngắn vào docs/layout_rules.md nếu sử dụng).
Xây dựng script Tcl tái lập scripts/gen_slice_alu1b.tcl và chạy Magic batch sinh layout/slice/slice_alu1b.mag:
Bố cục đa hàng gọn (đề xuất 3 hàng chuẩn H_row = 3.600 µm + hành lang routing rõ ràng giữa các hàng, chiều rộng đồng nhất W_slice ≈ 45–50 µm):
Hàng Arithmetic: Xxor_b (12.0 µm) + Xfa (33.0 µm) = 45.0 µm.
Hàng Logic: Xnand_and (3.0) + Xinv_and (2.0) + Xnor_or (3.0) + Xinv_or (2.0) + Xxor_log (12.0) + Xinv_not (2.0) = 24.0 µm.
Hàng MUX 8:1 + Output Buffer: 6× cell_mux2 (29.4 µm) + 2× cell_inv (4.0 µm) = 33.4 µm.
Lưới nguồn nội bộ slice: Nối thông tất cả ray VDD của các hàng về 1 lưới VDD duy nhất và tất cả ray GND của các hàng về 1 lưới GND duy nhất (qua thanh nguồn dọc metal2/metal3/metal4 ở biên trái/phải).
Tối ưu vị trí 15 port cho T38 (top_alu4):
Gắn nhãn + port make cho đủ 15 chân: A, B, Cin, A_prev, A_next, S0, S1, S2, S0B, S1B, S2B, Result, Cout, VDD, GND.
Bố trí 6 chân chọn dùng chung (S0, S1, S2, S0B, S1B, S2B) rõ ràng, thoáng để khi xếp chồng 4 slice_alu1b theo trục Y ở T38 có thể kéo bus thẳng đứng sạch sẽ; đặt Cin và Cout thuận lợi để nối ripple carry ngắn giữa các bit-slice.
Chạy ./scripts/run_drc_lvs.sh slice_alu1b (qua ./scripts/run_eda.sh ./scripts/run_t37.sh), lưu toàn bộ log vào logs/T37_slice_alu1b.log, xác nhận:
verification/drc/slice_alu1b_drc.rpt → TỔNG SỐ LỖI DRC: 0 (drc(full)).
verification/lvs/slice_alu1b_lvs.rpt → Circuits match uniquely. (khớp đủ 16 subcell / 118 MOSFET, 0 property error, đủ 15 pin tương đương).
Không còn sót bất kỳ file .ext nào trong workspace.
Xuất ảnh trực quan reports/t37_slice_alu1b_layout.png thể hiện rõ các hàng subcell, mạng dây liên kết, lưới nguồn VDD/GND, kích thước W_slice × H_slice và vị trí 15 port.
Viết reports/RR_T37.md (kèm bảng tọa độ & lớp của đủ 15 pin để tái dùng trực tiếp ở T38), cập nhật TASKS.md (T36 → [x], T37 → [R]), STATE.md, CHANGELOG.md và commit Git sạch.
Đầu ra bắt buộc:
layout/slice/slice_alu1b.mag, scripts/gen_slice_alu1b.tcl, scripts/run_t37.sh
verification/drc/slice_alu1b_drc.rpt
verification/lvs/slice_alu1b_lay.spice và verification/lvs/slice_alu1b_lvs.rpt
reports/t37_slice_alu1b_layout.png
logs/T37_slice_alu1b.log và reports/RR_T37.md
Tiêu chí PASS:
layout/slice/slice_alu1b.mag là layout phân cấp chứa đúng 16 subcell (1× cell_fa, 2× cell_xor2, 1× cell_nand2, 1× cell_nor2, 5× cell_inv, 6× cell_mux2 = 118 MOSFET), lưới VDD/GND thông suốt các hàng.
verification/drc/slice_alu1b_drc.rpt báo 0 lỗi DRC ở chế độ drc(full).
verification/lvs/slice_alu1b_lvs.rpt báo Circuits match uniquely. với 0 property error và đủ 15 pin tương đương (A, B, Cin, A_prev, A_next, S0, S1, S2, S0B, S1B, S2B, Result, Cout, VDD, GND).
reports/t37_slice_alu1b_layout.png tồn tại (> 0 B), rõ ràng; không còn sót file .ext tạm.
Đã gắn tag pass-T36, cập nhật TASKS.md (T36 → [x], T37 → [R]), STATE.md, CHANGELOG.md, reports/RR_T37.md và commit Git sạch.
Nguồn tài liệu tham chiếu [TỪ TÀI LIỆU]:
[SkyWater SKY130 Periphery Rules](https://skywater-pdk.readthedocs.io/en/main/rules/periphery.html) (met2, via2, met3, via3, met4).
[Magic 8.3 Invocation & Command Reference](https://opencircuitdesign.com/magic/commandref/invoke.html) & [Netgen-1.5 Reference](https://opencircuitdesign.com/netgen/reference.html).
```


---
### [Tue Dec  1 18:18:13 +07 2026] Nguồn: USER (VERDICT T37 + Task Card T903 từ Gemini) → đã chuyển thành T903
```
VERDICT | T37 | PASS
Bằng chứng đã kiểm
Thực thi sinh layout & xác minh [ĐO ĐƯỢC]: logs/T37_slice_alu1b.log L3145–3165, L3420–3424 (GEN_EXIT: 0, VERIFY_EXIT: 0, [DRC] PASS: 0 lỗi DRC!, [LVS] PASS: Circuits match uniquely!, OVERALL VERDICT: PASS, CLEAN: No temporary .ext files found.).

Trích xuất quy tắc via3/met4 [ĐO ĐƯỢC]: logs/T37_slice_alu1b.log L7–44 (trích nguyên văn từ /foss/pdks/sky130A/libs.tech/magic/sky130A.tech, đã cập nhật vào docs/layout_rules.md).

Kiểm tra DRC (drc(full)) [ĐO ĐƯỢC]: verification/drc/slice_alu1b_drc.rpt L8–10 (TỔNG SỐ LỖI DRC: 0, DRC RESULT: CLEAN (0 errors)).

Trích xuất SPICE & đối chiếu Netgen LVS 4 cấp phân cấp [ĐO ĐƯỢC]:

slice_alu1b_lay.spice L44–61 (3187 bytes): .subckt slice_alu1b GND VDD A B Cin Cout A_prev A_next Result S0 S0B S1 S1B S2 S2B chứa đúng 16 subcell (1× cell_fa, 2× cell_xor2, 1× cell_nand2, 1× cell_nor2, 5× cell_inv, 6× cell_mux2 = 118 MOSFET).

slice_alu1b_lvs.rpt L32–204: khớp toàn bộ 4 cấp phân cấp (cell_nand2, cell_xor2, cell_nor2, cell_inv, cell_mux2, cell_fa, slice_alu1b), 16 devices vs 16 devices, 30 nets vs 30 nets, Netlists match uniquely., Cell pin lists are equivalent. (đủ 15 pins), Final result: Circuits match uniquely., 0 property error.

Chuẩn hình học & kiểm tra trực quan [ĐO ĐƯỢC]: reports/t37_slice_alu1b_layout.png (396470 bytes, ảnh đính kèm image_ec007c.jpg) xác nhận bố cục 3 hàng + 3 hành lang gọn 49.000 × 20.000 µm, lưới nguồn VDD/GND thông suốt hai biên, 6 port S0..S2B trên metal4 thoáng theo cột dọc sẵn sàng cho T38; bảng tọa độ 15 port đã ghi đầy đủ trong RR_T37.md §3.

Sai lệch
Không có sai lệch tiêu chí PASS.

Ghi chú nhỏ (không chặn PASS): trong RR_T37.md, dòng Commit git: ghi Sẽ cập nhật sau commit — khi bắt đầu T903, gắn tag pass-T37 lên đúng commit của T37 và đánh dấu T37 → [x]. Các lỗi trình bày/đè chữ trên ảnh sẽ được xử lý trọn vẹn trong T903.

Điểm chưa xác minh
Không có. Toàn bộ Pha P3 (Layout cell & slice_alu1b — T30–T37) đã hoàn tất 100% PASS!

Task tiếp theo
Thực hiện Task phát sinh T903 (vẽ lại 7 ảnh layout trong reports/t903/ chuẩn phong cách nền sáng + đọc động dữ liệu DRC/LVS/MOSFET/pin từ file thật, khóa cứng không chạm file thiết kế) trước khi sang Pha P4 (T38 top_alu4).

TASK CARD — T903 (Task phát sinh)
Task ID: T903

Bước: Task phát sinh sau P3 — Vẽ lại 7 ảnh layout (cell_inv, cell_nand2, cell_nor2, cell_xor2, cell_mux2, cell_fa, slice_alu1b) sạch lỗi đè chữ và đọc động toàn bộ thông số từ file thật.

Mục tiêu: Chuẩn hóa bộ 7 ảnh layout trong reports/t903/ (nền sáng, đồng nhất bảng màu/chú giải, không chữ đè chữ hoặc che hình học quan trọng, tiêu đề đọc tự động từ báo cáo DRC/LVS/SPICE/MAG) mà tuyệt đối không thay đổi bất kỳ file thiết kế hay báo cáo xác minh nào.

Đầu vào:

7 file layout .mag đã PASS (layout/cell/{cell_inv,cell_nand2,cell_nor2,cell_xor2,cell_mux2,cell_fa}.mag và layout/slice/slice_alu1b.mag).

Các file xác minh tương ứng: verification/drc/<cell>_drc.rpt, verification/lvs/<cell>_lvs.rpt, verification/lvs/<cell>_lay.spice.

Script đếm thiết bị tham chiếu từ T18: scripts/count_devices.py.

Commit T37 hiện tại cần gắn tag pass-T37.

Hành động yêu cầu:

Ghi nhận & khóa trạng thái trước khi làm:

Ghi nguyên văn VERDICT | T37 | PASS và toàn bộ Task Card T903 vào INBOX.md; gắn tag Git pass-T37 trên commit của T37; thêm T903 vào mục Task phát sinh của TASKS.md (T37 → [x], T903 → [~]); cập nhật STATE.md.

Chạy và lưu bản chụp sha256sum TRƯỚC của toàn bộ layout/**/*.mag và verification/**/* vào logs/T903_sha256_before.txt.

Tuân thủ PHẠM VI CỨNG:

CHỈ được tạo/sửa: scripts/plot_common.py, scripts/plot_*.py, ảnh mới reports/t903/<cell>_layout.png, logs/T903_*.log/txt, reports/RR_T903.md và các file quản trị (INBOX.md, TASKS.md, STATE.md, CHANGELOG.md).

CẤM chạm vào layout/, schematic/, sim/, verification/; KHÔNG chạy bất kỳ lệnh ghi file nào của Magic (save, writeall) hay ghi đè ảnh cũ reports/t3x_*.png.

Xây dựng module dùng chung scripts/plot_common.py:

Chuẩn hóa nền sáng, bảng màu lớp và chú giải thống nhất cho cả 7 ảnh.

Hàm đặt nhãn/mũi tên ngoài biên cell (chống chồng chữ, không che hình học quan trọng).

Hàm đọc dữ liệu tự động từ file thật (TUYỆT ĐỐI KHÔNG gõ cứng PASS, 0 lỗi, match, kích thước hay số MOSFET):

Kích thước W × H và danh sách port: đọc trực tiếp từ .mag.

Số MOSFET (đếm đệ quy cả cell phân cấp, có thể tái dùng logic scripts/count_devices.py) và số subcell: đọc từ verification/lvs/<cell>_lay.spice.

Số lỗi DRC: đọc từ verification/drc/<cell>_drc.rpt.

Kết quả LVS & số pin: đọc từ verification/lvs/<cell>_lvs.rpt.

Bất kỳ mục nào không đọc được phải in nguyên văn "CHƯA XÁC MINH".

Sửa triệt để 5 nhóm lỗi quan sát trên 7 ảnh cũ và xuất vào reports/t903/<cell>_layout.png:

cell_inv, cell_nand2, cell_nor2: đưa hộp chú thích PMOS/NMOS và nhãn Pin: VDD/GND/Y/A/B ra ngoài biên cell nối bằng mũi tên, không che vùng khuếch tán hay pad.

cell_xor2: chuyển sang nền sáng đồng bộ 6 ảnh còn lại, không để thanh/via che nhãn Track.

cell_mux2: tách sạch Pin: GND (M1) khỏi W_cell = 4.900 µm; không để hộp Cầu Metal2 che nhãn Pin: Y (M1).

cell_fa: mỗi net chỉ gắn nhãn 1 lần (không in lặp chồng nhau); chú giải không ghi trùng Track 4 / Track 1 (ghi rõ đoạn trái/phải hoặc đánh số đoạn riêng); có thể dùng tỉ lệ ngang rộng hoặc chia 2 khung để đọc rõ.

slice_alu1b: chuyển nhãn Row/Channel ra ngoài biên không bị đường nguồn dọc đè; dời hộp tọa độ A_prev/A_next ra vùng trống không đè dây metal3.

Chạy sinh cả 7 ảnh trong Docker qua ./scripts/run_eda.sh, ghi log dài vào logs/T903_plot.log (tối đa 2 vòng chỉnh sửa nếu tự kiểm thấy còn đè chữ, sau đó dừng và báo kiểm tra).

Kiểm chứng bất biến & đóng gói:

Chạy sha256sum SAU của toàn bộ layout/**/*.mag và verification/**/* → logs/T903_sha256_after.txt, chạy diff -u logs/T903_sha256_before.txt logs/T903_sha256_after.txt (phải rỗng 100%, exit code 0).

Chạy git status và git diff --stat xác nhận không có thay đổi nào ngoài scripts/, reports/, logs/ và file quản trị (INBOX.md, TASKS.md, STATE.md, CHANGELOG.md); không còn file .ext tạm.

Viết reports/RR_T903.md ngắn gọn dạng bảng: (i) danh sách 7 ảnh + dung lượng (bytes) + kích thước pixel, (ii) bảng "số liệu trên tiêu đề ↔ file nguồn & cách đọc" cho cả 7 ảnh, (iii) kết quả đối chiếu sha256sum trước/sau + git diff --stat.

Cập nhật TASKS.md (T903 → [R]), STATE.md, CHANGELOG.md và commit với thông điệp: "T903: ve lai anh layout".

Dừng lại sau khi commit T903 (không tự phán quyết PASS, chưa làm T38).

Đầu ra bắt buộc:

scripts/plot_common.py và các script vẽ cập nhật trong scripts/

7 ảnh mới trong reports/t903/: cell_inv_layout.png, cell_nand2_layout.png, cell_nor2_layout.png, cell_xor2_layout.png, cell_mux2_layout.png, cell_fa_layout.png, slice_alu1b_layout.png

logs/T903_plot.log, logs/T903_sha256_before.txt, logs/T903_sha256_after.txt

reports/RR_T903.md

Tiêu chí PASS:

Cả 7 ảnh mới trong reports/t903/ tồn tại (> 0 B), đồng nhất nền sáng/bảng màu/chú giải, không có chữ đè chữ hay che hình học quan trọng (được xác nhận trực quan bởi Supervisor).

Mọi số liệu trên tiêu đề 7 ảnh (kích thước, MOSFET, pin, DRC, LVS) được đọc tự động từ file thật qua scripts/plot_common.py (không hardcode), có bảng đối chiếu nguồn trong reports/RR_T903.md.

diff giữa sha256sum trước và sau của toàn bộ layout/**/*.mag và verification/**/* bằng rỗng (0 file thiết kế/xác minh bị đổi), ảnh cũ reports/t3x_*.png còn nguyên vẹn, git diff --stat đúng phạm vi.

Đã gắn tag pass-T37, cập nhật TASKS.md (T37 → [x], T903 → [R]), STATE.md, CHANGELOG.md, reports/RR_T903.md và commit sạch "T903: ve lai anh layout".

Nguồn tài liệu tham chiếu [TỪ TÀI LIỆU]:

docs/layout_rules.md (bảng lớp SKY130A & chuẩn hình học nội bộ dự án).

scripts/count_devices.py (mẫu đếm đệ quy thiết bị phân cấp từ netlist SPICE đã xác minh ở T18).
```


---
### [Tue Dec  1 18:31:19 +07 2026] Nguồn: USER (VERDICT T903 + Task Card T38 từ Gemini) → đã chuyển thành T38
```
VERDICT | T903 | PASS
Bằng chứng đã kiểm
7 ảnh mới chuẩn hóa trong reports/t903/ [ĐO ĐƯỢC]: đã kiểm tra trực quan toàn bộ 7 ảnh đính kèm (cell_inv_layout.jpg 2158×1781, cell_nand2_layout.jpg 2792×1781, cell_nor2_layout.jpg 2792×1781, cell_xor2_layout.jpg 3504×1762, cell_mux2_layout.jpg 3187×1869, cell_fa_layout.jpg 5180×1440, slice_alu1b_layout.jpg 4027×2023, dung lượng 314850–698906 bytes theo RR_T903.md §1) — đồng nhất 100% nền sáng, bảng màu và chú giải; toàn bộ 5 nhóm lỗi chữ đè hình/đè chữ đã được xử lý triệt để.
Đọc tự động tiêu đề từ file thật (không hardcode) [ĐO ĐƯỢC]: RR_T903.md §2 đối chiếu đủ 4 nguồn (.mag, _lay.spice, _drc.rpt, _lvs.rpt) qua scripts/plot_common.py cho cả 7 cell; kích thước slice_alu1b đọc thực từ .mag là 49.000 × 18.950 µm, đúng 118 MOSFETs (59P+59N), 15 Ports, DRC: 0 lỗi (drc(full)), LVS: Match uniquely.
Khóa phạm vi cứng & bất biến thiết kế [ĐO ĐƯỢC]: RR_T903.md §3 xác nhận diff -u logs/T903_sha256_before.txt logs/T903_sha256_after.txt rỗng 100% (44 file trong layout/ và verification/, SHA256_DIFF_EXIT=0), 0 file .ext tạm, git diff --stat chỉ thay đổi trong scripts/, reports/, logs/ và file quản trị; tag pass-T37 đã gắn trên 52a276c1aebfed16bc9171d018fa2818817fb982.
Sai lệch
Không có.
Điểm chưa xác minh
Không có.
Task tiếp theo
Chuyển sang Pha P4 (Layout & Xác minh Top-level top_alu4), bắt đầu với T38 — Thiết kế layout phân cấp top_alu4 (ghép 4× slice_alu1b + 3× cell_inv tạo S0B/S1B/S2B + mạch gating Cout gồm 1× cell_nor2 + 1× cell_nand2 + 1× cell_inv = 488 MOSFET, 18 pins).
TASK CARD — T38
Task ID: T38
Bước: P4 — Layout phân cấp top_alu4 (ghép 4 bit-slice, khối inverter S[2:0], khối gating Cout, đi dây carry/dịch bit/điều khiển & lưới nguồn) trong Magic (sky130A).
Mục tiêu: Xây dựng layout hoàn chỉnh layout/top/top_alu4.mag ghép từ 4× slice_alu1b và 6 leaf cell điều khiển/gating (488 MOSFET, 18 pins khớp 100% schematic T18), đảm bảo lưới nguồn VDD/GND thông suốt, sạch cấu trúc phân cấp và sẵn sàng bước vào xác minh chính thức T40 (DRC top) và T41 (LVS top).
Đầu vào:
Subcell đã PASS: layout/slice/slice_alu1b.mag (49.000 × 18.950 µm, 15 pins — bảng tọa độ tại reports/RR_T37.md §3) và các leaf cell trong layout/cell/ (cell_inv.mag, cell_nand2.mag, cell_nor2.mag).
Netlist schematic LVS chuẩn từ T18: verification/lvs/top_alu4_sch.spice (488 MOSFET = 244P + 244N; 18 pins: A0..A3, B0..B3, S0..S2, Result0..Result3, Cout, VDD, GND).
Quy chuẩn docs/layout_rules.md, module vẽ ảnh chuẩn scripts/plot_common.py, script kiểm tra scripts/run_drc_lvs.sh.
Commit T903 hiện tại cần gắn tag pass-T903.
Hành động yêu cầu:
Cập nhật INBOX.md với VERDICT | T903 | PASS + Task Card T38; gắn tag Git pass-T903 trên commit T903; cập nhật TASKS.md (T903 → [x], T38 → [~]), STATE.md.
Đọc kỹ verification/lvs/top_alu4_sch.spice để chốt chính xác toàn bộ đấu nối mức top:
3× cell_inv dùng chung: S0 → S0B, S1 → S1B, S2 → S2B.
4× slice_alu1b (Bit 0..3):
Cin: Bit 0 nối S0 (ADD: 0, SUB: 1); Bit 1 nối c1 = Cout0; Bit 2 nối c2 = Cout1; Bit 3 nối c3 = Cout2.
A_prev (SHL): Bit 0 nối GND, Bit 1 nối A0, Bit 2 nối A1, Bit 3 nối A2.
A_next (SHR): Bit 0 nối A1, Bit 1 nối A2, Bit 2 nối A3, Bit 3 nối GND.
S0..S2, S0B..S2B: nối chung cho cả 4 slice.
Mạch gating Cout (Cout = 0 khi không phải ADD/SUB, tức S2=0, S1=0): en_arith = NOR(S2, S1) (cell_nor2) → cout_n = NAND(c4, en_arith) (cell_nand2) → Cout = INV(cout_n) (cell_inv).
Nếu cần dùng thêm tầng metal5 (via4 + met5) cho bus toàn cục, trích xuất trước quy tắc DRC via4/met5 từ /foss/pdks/sky130A/libs.tech/magic/sky130A.tech và ghi vào logs/T38_top_alu4.log + bổ sung docs/layout_rules.md.
Xây dựng script tái lập scripts/build_top_alu4.py / scripts/gen_top_alu4.tcl và chạy Magic batch sinh layout/top/top_alu4.mag:
Xếp chồng có kỷ luật 4× slice_alu1b theo trục Y (Bit 0 → Bit 3, có hành lang routing giữa các slice nếu cần) + 1 hàng khối top (3× cell_inv + 1× cell_nor2 + 1× cell_nand2 + 1× cell_inv).
Kéo 6 bus dọc S0, S0B, S1, S1B, S2, S2B thẳng đứng trên metal4 theo đúng 6 cột đã căn sẵn trong slice_alu1b (X = 3.775, 5.775, 18.475, 20.475, 28.275, 30.275 µm).
Nối thông lưới nguồn VDD/GND dọc hai biên trái/phải xuyên suốt cả 4 slice và hàng khối top.
Đi dây gọn chuỗi ripple carry (c1, c2, c3, c4), dây dịch bit (A_prev/A_next), dây vào/ra (A0..3, B0..3, Result0..3, Cout) và gắn nhãn + port make cho đủ 18 pins khớp 100% tên trong verification/lvs/top_alu4_sch.spice.
Chạy thử ./scripts/run_drc_lvs.sh top_alu4 trong quá trình phát triển để bảo đảm layout/top/top_alu4.mag hoàn chỉnh (không lỗi thiếu subcell, không chập nguồn, sẵn sàng cho T40/T41 ký xác nhận chính thức), lưu log sinh layout vào logs/T38_top_alu4.log, dọn sạch mọi file .ext tạm.
Viết scripts/plot_layout_top_alu4.py gọi scripts/plot_common.py (nền sáng, nhãn ngoài biên không đè chữ, tiêu đề đọc tự động từ file thật) xuất reports/t38_top_alu4_layout.png.
Viết reports/RR_T38.md (kèm kích thước tổng W_top × H_top, diện tích µm², bảng tọa độ & lớp đủ 18 port), cập nhật TASKS.md (T38 → [R]), STATE.md, CHANGELOG.md và commit Git sạch. (Chưa đánh dấu T40/T41 — chờ phán quyết T38.)
Đầu ra bắt buộc:
layout/top/top_alu4.mag, scripts/gen_top_alu4.tcl (và scripts/build_top_alu4.py nếu dùng)
scripts/plot_layout_top_alu4.py và reports/t38_top_alu4_layout.png
logs/T38_top_alu4.log và reports/RR_T38.md
Tiêu chí PASS:
layout/top/top_alu4.mag sinh thành công (GEN_EXIT: 0), là layout phân cấp chứa đúng 4× slice_alu1b + 4× cell_inv + 1× cell_nor2 + 1× cell_nand2 (488 MOSFET khi mở rộng), đủ 18 port khớp tên với top_alu4_sch.spice.
Lưới VDD/GND thông suốt cả 4 slice và cụm logic top; các dây carry, dịch bit SHL/SHR và 6 bus điều khiển S0..S2B đấu nối đầy đủ.
reports/t38_top_alu4_layout.png tồn tại (> 0 B), vẽ bằng scripts/plot_common.py (nền sáng, không đè chữ, đọc động thông số), hiển thị rõ 4 bit-slice, hàng khối top, bus điều khiển, chuỗi carry và 18 port.
Không còn sót file .ext tạm trong workspace.
Đã gắn tag pass-T903, cập nhật TASKS.md (T903 → [x], T38 → [R]), STATE.md, CHANGELOG.md, reports/RR_T38.md và commit Git sạch.
Nguồn tài liệu tham chiếu [TỪ TÀI LIỆU]:
[SkyWater SKY130 Periphery Rules](https://skywater-pdk.readthedocs.io/en/main/rules/periphery.html) (met3, via3, met4, via4, met5).
[Magic 8.3 Invocation & Command Reference](https://opencircuitdesign.com/magic/commandref/invoke.html) & [Netgen-1.5 Reference](https://opencircuitdesign.com/netgen/reference.html).
```

## [Tue Dec  1 18:49:32 +07 2026] VERDICT | T38 | PASS + TASK CARD — T40
```text
VERDICT | T38 | PASS
Bằng chứng đã kiểm
Thực thi sinh layout & kiểm tra sơ bộ [ĐO ĐƯỢC]: logs/T38_top_alu4.log L2609–2628 (=== ĐÃ SINH THÀNH CÔNG layout/top/top_alu4.mag ===, GEN_EXIT: 0; kiểm tra kèm ./scripts/run_drc_lvs.sh top_alu4 cho DRC: 0 errors, top_alu4_lay.spice 4144 bytes, LVS: Circuits match uniquely., VERIFY_EXIT: 0).
Cấu trúc phân cấp & diện tích chip [ĐO ĐƯỢC] (RR_T38.md §3–5):
Bounding box toàn chip: 53.000 × 100.950 µm (5350.350 µm²; vùng lõi 49.000 × 95.600 µm = 4684.400 µm²), chỉ dùng metal1..metal4 (không cần metal5).
Đúng 10 subcell cấp top (4× slice_alu1b, 4× cell_inv, 1× cell_nor2, 1× cell_nand2) = 488 MOSFET (244P + 244N), 27 nets, đủ 18 external ports (A0..3, B0..3, S0..2, Result0..3, Cout, VDD, GND) khớp tên với top_alu4_sch.spice.
Kiểm tra trực quan layout toàn chip [ĐO ĐƯỢC]: t38_top_alu4_layout.jpg (1476815 bytes) dùng scripts/plot_common.py (nền sáng đồng bộ, tiêu đề đọc động từ file thật, toàn bộ 18 nhãn port và nhãn 4 slice + Row Top đặt ngoài biên sắc nét, không đè chữ).
Quản trị Git [ĐO ĐƯỢC]: đã gắn tag pass-T903 trên 25e567c, 0 file .ext tạm (RR_T38.md).
Sai lệch
Không có. (Ghi chú nhỏ: RR_T38.md ghi Commit git: Sẽ cập nhật sau commit — khi bắt đầu T40, gắn tag pass-T38 lên đúng commit của T38.)
Điểm chưa xác minh
Báo cáo DRC top chính thức (T40) và báo cáo LVS top chính thức (T41) sẽ được nghiệm thu độc lập ở 2 task tiếp theo theo đúng quy trình TASKS.md.
Task tiếp theo
Chuyển sang T40 — Xác minh chính thức DRC top (top_alu4): 0 lỗi (drc(full)), kiểm tra sạch lưới/CIF khi xuất GDSII layout/top/top_alu4.gds và đóng dấu báo cáo DRC chính thức.
TASK CARD — T40
Task ID: T40
Bước: P4 — Xác minh chính thức DRC cấp toàn chip top_alu4 (drc(full)) & kiểm chứng xuất GDSII sạch.
Mục tiêu: Chạy kiểm tra DRC độc lập ở chế độ nghiêm ngặt nhất (drc style drc(full), drc euclidean on) trên toàn bộ phân cấp layout/top/top_alu4.mag, xác nhận 0 lỗi DRC và 0 lỗi offgrid/CIF khi xuất GDSII layout/top/top_alu4.gds (không chỉnh sửa layout đã khóa ở T38).
Đầu vào:
Layout toàn chip đã PASS T38: layout/top/top_alu4.mag (và toàn bộ subcell trong layout/slice/, layout/cell/).
Script xác minh: scripts/run_drc_lvs.sh.
Commit T38 hiện tại cần gắn tag pass-T38.
Hành động yêu cầu:
Cập nhật INBOX.md với VERDICT | T38 | PASS + Task Card T40; gắn tag Git pass-T38 trên commit T38; cập nhật TASKS.md (T38 → [x], T40 → [~]), STATE.md.
Ghi sha256sum của layout/top/top_alu4.mag trước khi kiểm tra để chứng minh không chỉnh sửa file .mag.
Chạy kiểm tra DRC chính thức qua ./scripts/run_drc_lvs.sh top_alu4 --drc-only và chạy thêm 1 lượt kiểm tra Magic batch độc lập (in rõ drc style, drc euclidean, drc check, drc catchup, drc count total, drc why, đồng thời kiểm tra xuất GDSII gds write layout/top/top_alu4.gds để xác nhận không có lỗi offgrid/CIF), lưu toàn bộ log vào logs/T40_drc_top.log.
Xác nhận verification/drc/top_alu4_drc.rpt báo TỔNG SỐ LỖI DRC: 0 (DRC RESULT: CLEAN (0 errors)), file layout/top/top_alu4.gds tồn tại (> 0 B) và sha256sum của layout/top/top_alu4.mag không đổi; không còn sót file .ext tạm.
Viết reports/RR_T40.md (trích nguyên văn toàn bộ verification/drc/top_alu4_drc.rpt, kích thước & sha256sum của top_alu4.mag và top_alu4.gds), cập nhật TASKS.md (T40 → [R]), STATE.md, CHANGELOG.md và commit Git sạch. (Chưa làm T41.)
Đầu ra bắt buộc:
verification/drc/top_alu4_drc.rpt
layout/top/top_alu4.gds
logs/T40_drc_top.log và reports/RR_T40.md
Tiêu chí PASS:
verification/drc/top_alu4_drc.rpt và logs/T40_drc_top.log xác nhận 0 lỗi DRC (drc(full), drc euclidean on) trên toàn bộ phân cấp top_alu4.
layout/top/top_alu4.gds xuất thành công (> 0 B), không có lỗi offgrid/CIF; sha256sum của layout/top/top_alu4.mag bất biến so với T38; 0 file .ext tạm.
Đã gắn tag pass-T38, cập nhật TASKS.md (T38 → [x], T40 → [R]), STATE.md, CHANGELOG.md, reports/RR_T40.md và commit Git sạch.
Nguồn tài liệu tham chiếu [TỪ TÀI LIỆU]:
[Magic 8.3 Invocation & Command Reference](https://opencircuitdesign.com/magic/commandref/invoke.html) & [Magic User Guide](https://opencircuitdesign.com/magic/userguide.html) (drc style drc(full), drc count total, gds write).
[SkyWater SKY130 Periphery Rules](https://skywater-pdk.readthedocs.io/en/main/rules/periphery.html).
```

## [Tue Dec  1 18:54:41 +07 2026] VERDICT | T40 | PASS + TASK CARD — T41
```text
VERDICT | T40 | PASS
Bằng chứng đã kiểm
Kiểm tra DRC qua script chính thức [ĐO ĐƯỢC]: verification/drc/top_alu4_drc.rpt L1–10 (375 bytes) và logs/T40_drc_top.log (RUN_DRC_EXIT: 0) xác nhận ./scripts/run_eda.sh ./scripts/run_drc_lvs.sh top_alu4 --drc-only đạt TỔNG SỐ LỖI DRC: 0 (DRC RESULT: CLEAN (0 errors)), OVERALL VERDICT: PASS.
Kiểm tra DRC Magic batch độc lập (drc(full) + drc euclidean on) [ĐO ĐƯỢC]: logs/T40_drc_top.log (Magic 8.3 rev 636, sky130A 1.0.575-2-g7b70722) xác nhận The current style is "drc(full)"., DRC measurements are Euclidean., Total DRC errors found: 0, No errors found., MAGIC_BATCH_EXIT: 0.
Xuất GDSII phân cấp & tính toàn vẹn file [ĐO ĐƯỢC]: logs/T40_drc_top.log xác nhận gds write layout/top/top_alu4.gds xuất đủ cả 8 cell (cell_nand2, cell_xor2, cell_fa, cell_inv, cell_nor2, cell_mux2, slice_alu1b, top_alu4) với 0 lỗi offgrid/CIF; layout/top/top_alu4.gds đạt 82166 bytes (sha256: 922315f1d07669ee1a061d9aff324af7cf8e1b700d6bbca97d4d1d9dfc795ba1).
Tính bất biến layout & vệ sinh workspace [ĐO ĐƯỢC]: sha256sum của layout/top/top_alu4.mag trước và sau khi chạy đều giữ nguyên cc425d4af614d1dcc00ec43eb9d18de24e8cc67695ad1e6ee19b3e21e02a2362 (31076 bytes); EXT_FILES_REMAINING: 0.
Quản trị Git [ĐO ĐƯỢC]: RR_T40.md §1 ghi nhận đã gắn tag pass-T38 lên commit 6e23dfa và cập nhật INBOX.md, TASKS.md, STATE.md, CHANGELOG.md.
Sai lệch
Không có sai lệch tiêu chí PASS.
Ghi chú nhỏ (không chặn PASS): trong RR_T40.md §3 có dẫn số dòng L68–L89 cho logs/T40_drc_top.log (thực tế file log gửi lên dài 87 dòng, nội dung trích khớp nguyên văn).
Điểm chưa xác minh
Không có.
Task tiếp theo
Chuyển sang T41 (mốc cuối cùng của Pha P4) — Sign-off LVS chính thức toàn chip top_alu4 đối chiếu với netlist schematic chuẩn từ T18 (verification/lvs/top_alu4_sch.spice).
TASK CARD — T41
Task ID: T41
Bước: P4 — Xác minh LVS chính thức toàn chip (top_alu4: 5 cấp phân cấp, 488 MOSFET, 18 pins) trong Magic + Netgen đối chiếu với schematic chuẩn T18.
Mục tiêu: Hoàn tất sign-off LVS độc lập cho layout/top/top_alu4.mag so với verification/lvs/top_alu4_sch.spice, xác nhận Circuits match uniquely. trên toàn bộ 5 cấp phân cấp, khớp đủ 18 pins và đúng 488 MOSFET (244P + 244N), đồng thời chứng minh file thiết kế .mag và .spice schematic bất biến.
Đầu vào:
layout/top/top_alu4.mag (sha256sum: cc425d4af614d1dcc00ec43eb9d18de24e8cc67695ad1e6ee19b3e21e02a2362).
verification/lvs/top_alu4_sch.spice (netlist schematic LVS chuẩn từ T18).
scripts/run_drc_lvs.sh và scripts/count_devices.py.
Tag Git cần gắn trước khi chạy T41: pass-T40 lên commit hoàn thành T40 (xác định bằng git log -n 3 --oneline).
Hành động yêu cầu:
Cập nhật INBOX.md với VERDICT | T40 | PASS + TASK CARD — T41; gắn tag Git pass-T40 lên commit của T40; cập nhật TASKS.md (T40 → [x], T41 → [~]) và STATE.md.
Ghi nhận sha256sum trước khi chạy của layout/top/top_alu4.mag và verification/lvs/top_alu4_sch.spice.
Chạy LVS chính thức trong Docker: ./scripts/run_eda.sh ./scripts/run_drc_lvs.sh top_alu4 --lvs-only, lưu toàn bộ log vào logs/T41_lvs_top.log, sinh/cập nhật verification/lvs/top_alu4_lay.spice và verification/lvs/top_alu4_lvs.rpt.
Chạy đối chiếu đếm MOSFET phẳng (244P + 244N = 488) trên cả verification/lvs/top_alu4_lay.spice và verification/lvs/top_alu4_sch.spice bằng scripts/count_devices.py (hoặc lệnh kiểm đếm tái lập được) và ghi kết quả vào logs/T41_lvs_top.log.
Kiểm tra hậu điều kiện: xác nhận sha256sum của layout/top/top_alu4.mag và verification/lvs/top_alu4_sch.spice bất biến 100%, không chỉnh sửa bất kỳ file .mag/.sch nào, và find . -name "*.ext" | wc -l bằng 0.
Viết reports/RR_T41.md (trích nguyên văn kết luận Netgen LVS 5 cấp, danh sách 18 pin, số subcell/net, kết quả đếm 488 MOSFET, bảng sha256sum trước/sau), cập nhật TASKS.md (T41 → [R]), STATE.md, CHANGELOG.md, commit sạch và dừng chờ review (không tự phán quyết PASS).
Đầu ra bắt buộc:
verification/lvs/top_alu4_lay.spice
verification/lvs/top_alu4_lvs.rpt
logs/T41_lvs_top.log
reports/RR_T41.md
Tag Git pass-T40 trên commit T40; cập nhật INBOX.md, TASKS.md, STATE.md, CHANGELOG.md.
Tiêu chí PASS:
verification/lvs/top_alu4_lvs.rpt và logs/T41_lvs_top.log xác nhận exit code 0, Netlists match uniquely., Cell pin lists are equivalent., Final result: Circuits match uniquely. ở đủ 5 cấp phân cấp (cell_nand2/cell_inv/cell_nor2/cell_mux2 → cell_xor2 → cell_fa → slice_alu1b → top_alu4), đủ 18 pins (A0..A3, B0..B3, S0..S2, Result0..Result3, Cout, VDD, GND), 0 property errors.
Kết quả đếm thiết bị phẳng xác nhận cả top_alu4_lay.spice và top_alu4_sch.spice đều có đúng 488 MOSFET (244P + 244N).
sha256sum của layout/top/top_alu4.mag (cc425d4af614d1dcc00ec43eb9d18de24e8cc67695ad1e6ee19b3e21e02a2362) và verification/lvs/top_alu4_sch.spice bất biến 100%; còn 0 file .ext tạm.
Đã gắn tag pass-T40, cập nhật đầy đủ INBOX.md, TASKS.md (T40 → [x], T41 → [R]), STATE.md, CHANGELOG.md, reports/RR_T41.md, commit sạch.
Nguồn tài liệu tham chiếu:
[TỪ TÀI LIỆU] [Netgen 1.5 Reference Manual](https://opencircuitdesign.com/netgen/reference.html)
[TỪ TÀI LIỆU] [Magic 8.3 Invocation Reference](https://opencircuitdesign.com/magic/commandref/invoke.html) và [Magic 8.3 How-To Guide](https://opencircuitdesign.com/magic/howto.html)
Nội bộ dự án: scripts/run_drc_lvs.sh, scripts/count_devices.py, verification/lvs/top_alu4_sch.spice, reports/RR_T18.md, reports/RR_T38.md.
```

## [Tue Dec  1 19:01:07 +07 2026] VERDICT | T41 | PASS + TASK CARD — T50
```text
VERDICT | T41 | PASS
Bằng chứng đã kiểm
Thực thi LVS chính thức & exit codes [ĐO ĐƯỢC]: logs/T41_lvs_top.log xác nhận ./scripts/run_eda.sh ./scripts/run_drc_lvs.sh top_alu4 --lvs-only hoàn tất với LVS_EXIT: 0, [LVS] PASS: Circuits match uniquely!, OVERALL VERDICT: PASS.
Đối chiếu Netgen LVS 5 cấp phân cấp [ĐO ĐƯỢC]: verification/lvs/top_alu4_lvs.rpt (243 dòng, 16674 bytes) xác nhận 0 property error và Netlists match uniquely. + Cell pin lists are equivalent. trên toàn bộ 8 cell thuộc 5 cấp:
Cấp 1: cell_nand2 (L32–52, 4T, 6 nets, 5 pins), cell_nor2 (L75–95, 4T, 6 nets, 5 pins), cell_inv (L97–116, 2T, 4 nets, 4 pins), cell_mux2 (L118–142, 4T, 7 nets, 7 pins).
Cấp 2: cell_xor2 (L54–73, 4× cell_nand2, 8 nets, 5 pins).
Cấp 3: cell_fa (L144–166, 2× cell_xor2 + 3× cell_nand2, 10 nets, 7 pins).
Cấp 4: slice_alu1b (L168–202, 16 subcells, 30 nets, 15 pins).
Cấp 5: top_alu4 (L204–241, 10 subcells, 27 nets, đủ 18 pins A0..A3, B0..B3, Result0..Result3, Cout, S0..S2, VDD, GND), Final result: Circuits match uniquely..
Netlist trích xuất & kiểm đếm thiết bị phẳng [ĐO ĐƯỢC]: verification/lvs/top_alu4_lay.spice (81 dòng, 4144 bytes) giữ đúng kích thước MOSFET (w=0.84 l=0.15 PMOS, w=0.42 l=0.15 NMOS) và đủ 18 pin trên .subckt top_alu4 (L63–64). python3 scripts/count_devices.py verification/lvs/top_alu4_lay.spice verification/lvs/top_alu4_sch.spice trong logs/T41_lvs_top.log (COUNT_EXIT: 0) xác nhận cả hai netlist khớp 100%: 244 PMOS + 244 NMOS = 488 MOSFET và đúng từng loại subcell (4× slice_alu1b, 4× cell_fa, 16× cell_xor2, 24× cell_mux2, 24× cell_inv, 81× cell_nand2, 5× cell_nor2).
Tính bất biến & vệ sinh workspace [ĐO ĐƯỢC]: logs/T41_lvs_top.log xác nhận sha256sum của layout/top/top_alu4.mag (cc425d4af614d1dcc00ec43eb9d18de24e8cc67695ad1e6ee19b3e21e02a2362) và verification/lvs/top_alu4_sch.spice (00f979d2932cc02992fc2e84f01321d2d886a0cebeaf98e21c7615044f9a9d4d) bất biến 100% trước/sau; EXT_FILES_REMAINING: 0.
Quản trị Git [ĐO ĐƯỢC]: RR_T41.md §1 ghi nhận đã gắn tag pass-T40 lên commit 0a749e2 và cập nhật INBOX.md, TASKS.md, STATE.md, CHANGELOG.md.
Sai lệch
Không có. (Hoàn tất toàn bộ Pha P4: Top Layout + DRC + LVS sign-off!)
Điểm chưa xác minh
Không có.
Task tiếp theo
Chuyển sang Pha P5 ([ADV] Post-Layout & Corners), bắt đầu với T50 — Trích xuất netlist ký sinh đầy đủ R+C (RCX/PEX) từ layout/top/top_alu4.mag bằng Magic 8.3.636 và kiểm tra tính hợp lệ cú pháp trong Ngspice.
TASK CARD — T50
Task ID: T50
Bước: P5 [ADV] — Trích xuất ký sinh PEX/RCX (R + C) từ layout/top/top_alu4.mag bằng Magic (sky130A) và kiểm tra sanity-check trên Ngspice.
Mục tiêu: Tạo netlist post-layout chứa đầy đủ điện dung và điện trở ký sinh (sim/post_layout/top_alu4_pex.spice) từ layout/top/top_alu4.mag theo đúng quy trình RCX chuẩn của Magic ≥ 8.3.597 (không làm thay đổi bất kỳ file .mag nào), thống kê chính xác số lượng MOSFET, tụ ký sinh C, điện trở ký sinh R, danh sách và thứ tự 18 pin của .subckt top_alu4, và kiểm tra nạp thành công trong ngspice-46.
Đầu vào:
layout/top/top_alu4.mag (sha256sum: cc425d4af614d1dcc00ec43eb9d18de24e8cc67695ad1e6ee19b3e21e02a2362) và các subcell đã PASS trong layout/slice/, layout/cell/.
Container Docker scripts/run_eda.sh (Magic 8.3 revision 636, ngspice-46, sky130A).
Tag Git cần gắn trước khi chạy T50: pass-T41 lên commit hoàn thành T41 (kiểm tra bằng git log -n 3 --oneline).
Hành động yêu cầu:
Ghi VERDICT | T41 | PASS và TASK CARD — T50 vào INBOX.md; gắn tag Git pass-T41 lên commit của T41; cập nhật TASKS.md (T41 → [x], T50 → [~]) và STATE.md.
Ghi nhận sha256sum trước khi chạy của layout/top/top_alu4.mag.
Tạo script trích xuất tái lập scripts/extract_pex.sh chạy Magic batch trong Docker theo đúng quy trình RCX chính thức của [Magic 8.3 How-To](https://opencircuitdesign.com/magic/howto.html) (Magic ≥ 8.3.597, tuyệt đối không chạy save/writeall):
drc off, locking disable, crashbackups stop, box 0 0 0 0
addpath layout/cell, addpath layout/slice, addpath layout/top
load top_alu4, select top cell
Trải phẳng trong bộ nhớ để trích xuất RCX: flatten myflat, load myflat, cellname delete top_alu4, cellname rename myflat top_alu4, select top cell
Thiết lập thư mục tạm tách biệt (ví dụ extfiles_pex) và chạy: extract path extfiles_pex, extract do unique, extract do resistance, extresist threshold 10000, extract all
Xuất SPICE ngspice: ext2spice lvs, ext2spice cthresh 0.1, ext2spice extresist on, ext2spice -p extfiles_pex -o sim/post_layout/top_alu4_pex.spice, quit -noprompt
Xóa sạch thư mục tạm extfiles_pex/ sau khi xuất xong (không để sót .ext/.res.ext).
(Ghi chú: nếu extresist threshold 10000 (10 Ω mặc định) cho số lượng điện trở R hợp lý thì giữ nguyên chuẩn mặc định; ghi nhận rõ thông số đã dùng trong log và RR_T50.md.)
Kiểm kê nội dung sim/post_layout/top_alu4_pex.spice và ghi vào logs/T50_pex.log:
Trích nguyên văn dòng khai báo .subckt top_alu4 ... (để T51 đấu dây đúng thứ tự 18 pin).
Đếm chính xác số sky130_fd_pr__pfet_01v8, sky130_fd_pr__nfet_01v8, tổng MOSFET (phải đúng 244P + 244N = 488), số phần tử tụ ký sinh (C*) + tổng điện dung ký sinh, số phần tử điện trở ký sinh (R*) + giá trị min/max/trung bình (nếu có).
Chạy một testbench sanity-check .op nhanh (sim/post_layout/tb_alu4_pex_op.spice, VDD = 1.8 V, corner tt, 27 °C, ngõ vào ở trạng thái xác định ADD 0+0) bằng timeout 300 ./scripts/run_eda.sh ngspice -b sim/post_layout/tb_alu4_pex_op.spice để xác nhận top_alu4_pex.spice nạp không lỗi cú pháp/model/node lơ lửng và hội tụ DC .op; lưu toàn bộ log vào logs/T50_pex.log.
Kiểm tra hậu điều kiện: sha256sum của layout/top/top_alu4.mag bất biến 100%, không có file .mag nào bị sửa (git status), và còn 0 file .ext / .res.ext tạm.
Viết reports/RR_T50.md, cập nhật TASKS.md (T50 → [R]), STATE.md, CHANGELOG.md, commit sạch và dừng chờ review.
Đầu ra bắt buộc:
scripts/extract_pex.sh
sim/post_layout/top_alu4_pex.spice
sim/post_layout/tb_alu4_pex_op.spice
logs/T50_pex.log
reports/RR_T50.md
Tag Git pass-T41 trên commit T41; cập nhật INBOX.md, TASKS.md, STATE.md, CHANGELOG.md.
Tiêu chí PASS:
sim/post_layout/top_alu4_pex.spice sinh thành công (> 0 bytes), có khai báo .subckt top_alu4 với đủ đúng 18 pins, đúng 488 MOSFET (244P + 244N), có tụ ký sinh C* > 0 (với cthresh 0.1) và ghi rõ thống kê C/R ký sinh.
Sanity-check Ngspice .op trên sim/post_layout/top_alu4_pex.spice thoát với exit code 0, không lỗi cú pháp/thiếu model/hội tụ.
sha256sum của layout/top/top_alu4.mag (cc425d4af614d1dcc00ec43eb9d18de24e8cc67695ad1e6ee19b3e21e02a2362) bất biến 100%; không sửa bất kỳ file nào trong layout/; còn 0 file .ext/.res.ext tạm.
Đã gắn tag pass-T41, cập nhật đầy đủ INBOX.md, TASKS.md (T41 → [x], T50 → [R]), STATE.md, CHANGELOG.md, reports/RR_T50.md, commit sạch (không tự phán quyết PASS).
Nguồn tài liệu tham chiếu:
[TỪ TÀI LIỆU] [Magic 8.3 How-To — Parasitic & RCX Extraction (Magic ≥ 8.3.597)](https://opencircuitdesign.com/magic/howto.html)
[TỪ TÀI LIỆU] [Magic 8.3 Command Reference — ext2spice](https://opencircuitdesign.com/magic/commandref/ext2spice.html) và [extract](https://opencircuitdesign.com/magic/commandref/ext.html)
[TỪ TÀI LIỆU] [Ngspice v46 User's Manual](https://ngspice.sourceforge.io/docs/ngspice-46-manual.pdf)
```

## [Tue Dec  1 19:13:33 +07 2026] VERDICT | T50 | PASS + TASK CARD — T51
```text
VERDICT | T50 | PASS
Bằng chứng đã kiểm
Trích xuất RCX/PEX từ top_alu4.mag [ĐO ĐƯỢC]: scripts/extract_pex.sh và logs/T50_pex.log (EXTRACT_EXIT: 0) xác nhận Magic 8.3 rev 636 đã thực hiện đúng quy trình RCX trải phẳng trong bộ nhớ (flatten không ghi file .mag, extract do unique, extract do resistance, extresist simplify off, extresist threshold 10000, ext2spice lvs, ext2spice cthresh 0.1, ext2spice extresist on) và sinh sim/post_layout/top_alu4_pex.spice (208529 bytes, 4262 dòng, sha256: a9fb1f82400f1893b4b9ae00136e60d16883a303d9f03dc71347890cb8bdd8be).
Kiểm kê độc lập netlist PEX [ĐO ĐƯỢC]: đối chiếu trực tiếp file sim/post_layout/top_alu4_pex.spice và logs/T50_pex.log:
Khai báo .subckt top_alu4 (L3–4) đủ đúng 18 pins theo thứ tự: GND VDD A0 B0 A1 B1 A2 B2 A3 B3 Result0 Result1 Result2 Result3 Cout S0 S1 S2, và cả 18/18 pin đều có kết nối thật trong phần thân netlist (nhờ extresist simplify off tránh killnode trên 5 lưới lớn GND, VDD, S0, S1, S2).
Đúng 244 PMOS + 244 NMOS = 488 MOSFET (w=0.84/0.42, l=0.15).
1174 tụ ký sinh C* (tổng 879.633410 fF, lớn nhất C629 VDD-GND = 232.27 fF, C628 S0-GND = 28.85 fF) và 2594 điện trở ký sinh R* (min 0.002189 Ω, max 89602.9 Ω nằm trên lưới substrate/tap GND.*, không có điện trở bất thường trên đường tín hiệu).
Sanity-check Ngspice .op [ĐO ĐƯỢC]: logs/T50_pex.log (NGSPICE_OP_EXIT: 0) xác nhận sim/post_layout/tb_alu4_pex_op.spice (ADD 0+0 @ tt, 1.8 V, 27 °C) hội tụ DC sạch (v(vdd)=1.800000 V, v(result0..3)=1.400 µV, v(cout)=1.400 µV, i(vdd)=-37.3727 nA).
Tính bất biến & vệ sinh workspace [ĐO ĐƯỢC]: sha256sum của layout/top/top_alu4.mag giữ nguyên cc425d4af614d1dcc00ec43eb9d18de24e8cc67695ad1e6ee19b3e21e02a2362, git diff --stat -- layout/ rỗng, EXT_REMAINING: 0.
Quản trị Git [ĐO ĐƯỢC]: RR_T50.md §1 ghi nhận đã gắn tag pass-T41 trên commit 5ccb061 và cập nhật INBOX.md, TASKS.md, STATE.md, CHANGELOG.md.
Sai lệch
Không có. (Điểm cộng kỹ thuật: Antigravity đã phát hiện sớm lỗi killnode của extresist simplify on và xử lý chuẩn bằng extresist simplify off.)
Điểm chưa xác minh
Không có.
Task tiếp theo
Chuyển sang T51 — Mô phỏng Post-Layout (PEX R+C) cho hồi quy chức năng 8 phép toán (24 vector như T23) và đo trễ đường găng + công suất/PDP (như T24/T25) tại corner tt (1.8 V, 27 °C, CL = 10 fF).
TASK CARD — T51
Task ID: T51
Bước: P5 [ADV] — Mô phỏng Post-Layout (PEX R+C) trên ngspice-46: hồi quy chức năng 8 phép toán (24 vector) + đo trễ đường găng carry-chain và công suất/PDP tại corner tt.
Mục tiêu: Chạy mô phỏng transient post-layout trên netlist RCX sim/post_layout/top_alu4_pex.spice với điều kiện hoàn toàn đồng nhất với Pre-Layout (T23/T24/T25) để: (1) chứng minh 100% chức năng đúng 8 phép toán (24/24 vector, 120/120 bit) sau trích xuất ký sinh, (2) đo chính xác trễ đường găng (Result3, Cout) và công suất/năng lượng/PDP đường găng post-layout, và (3) xuất hình sóng so sánh Pre-layout vs Post-layout.
Đầu vào:
sim/post_layout/top_alu4_pex.spice (thứ tự 18 chân: GND VDD A0 B0 A1 B1 A2 B2 A3 B3 Result0 Result1 Result2 Result3 Cout S0 S1 S2).
Các testbench & script chuẩn từ Pha P2: sim/pre_layout/tb_alu4_regression.spice (T23), sim/pre_layout/tb_alu4_critical_path.spice (T24), sim/pre_layout/tb_alu4_power_crit.spice (T25), và scripts/verify_t23_regression.py.
Tag Git cần gắn trước khi chạy T51: pass-T50 lên commit hoàn thành T50 (kiểm tra bằng git log -n 3 --oneline).
Hành động yêu cầu:
Ghi VERDICT | T50 | PASS và TASK CARD — T51 vào INBOX.md; gắn tag Git pass-T50 lên commit của T50; cập nhật TASKS.md (T50 → [x], T51 → [~]) và STATE.md.
Tạo testbench hồi quy post-layout sim/post_layout/tb_alu4_pex_regression.spice kế thừa nguyên vẹn 24 vector 8 phép toán từ T23 (VDD = 1.8 V, corner tt, 27 °C, CL = 10 fF trên Result0..3 & Cout, tr = tf = 100 ps, hold = 20 ns, tổng 480 ns), chỉ thay .include bằng sim/post_layout/top_alu4_pex.spice và đấu dây Xalu đúng thứ tự 18 chân của netlist PEX. Chạy timeout 900 ./scripts/run_eda.sh ngspice -b sim/post_layout/tb_alu4_pex_regression.spice lưu vào logs/T51_pex_regression.log, sau đó kiểm định bằng python3 scripts/verify_t23_regression.py --log logs/T51_pex_regression.log.
Tạo testbench đường găng + công suất post-layout sim/post_layout/tb_alu4_pex_critical_path.spice kế thừa nguyên vẹn điều kiện T24/T25 (ADD, A = 1111, B: 0000 → 0001 → 0000, VDD = 1.8 V, tt, 27 °C, CL = 10 fF, tr = tf = 100 ps, ngưỡng 50% VDD = 0.9 V):
Đo .meas tran: tphl_r3, tplh_r3, tpd_r3, tf_r3, tr_r3, tplh_cout, tphl_cout, tpd_cout, tr_cout, tf_cout.
Đo luôn công suất & năng lượng đường găng tương đương T25 (p_stat_0, p_stat_1, p_stat_avg, p_avg_crit, e_rise, e_fall, e_sw_avg, i_peak_crit, p_peak_crit, pdp_crit = p_avg_crit * tpd_r3).
Xuất dữ liệu dạng sóng (ví dụ wrdata) và chạy timeout 600 ./scripts/run_eda.sh ngspice -b sim/post_layout/tb_alu4_pex_critical_path.spice lưu vào logs/T51_pex_critical_path.log.
Viết script vẽ hình scripts/plot_t51_pex_waveform.py xuất reports/t51_pex_critical_path_waveform.png (nền sáng, rõ nét, không chồng chữ) hiển thị dạng sóng B0, Result3, Cout (so sánh trực quan chuyển mạch đường găng Post-Layout PEX với các mốc thời gian đo được, hoặc chồng đường Pre-layout vs Post-layout nếu có sẵn file dữ liệu T24).
Viết reports/RR_T51.md (ghi đầy đủ kết quả hồi quy 24/24, bảng số liệu Delay & Power/PDP Post-Layout kèm so sánh sơ bộ với T24/T25), cập nhật TASKS.md (T51 → [R]), STATE.md, CHANGELOG.md, commit sạch và dừng chờ review.
Đầu ra bắt buộc:
sim/post_layout/tb_alu4_pex_regression.spice
sim/post_layout/tb_alu4_pex_critical_path.spice
logs/T51_pex_regression.log
logs/T51_pex_critical_path.log
scripts/plot_t51_pex_waveform.py và reports/t51_pex_critical_path_waveform.png
reports/RR_T51.md
Tag Git pass-T50 trên commit T50; cập nhật INBOX.md, TASKS.md, STATE.md, CHANGELOG.md.
Tiêu chí PASS:
scripts/verify_t23_regression.py --log logs/T51_pex_regression.log đạt 24/24 vector (120/120 bit) PASS, exit code 0.
logs/T51_pex_critical_path.log thoát mã 0, không lỗi hội tụ/NaN, có đủ các chỉ số .meas tran cho Result3 (tphl_r3, tplh_r3, tpd_r3, tf_r3, tr_r3), Cout (tplh_cout, tphl_cout, tpd_cout, tr_cout, tf_cout), và công suất/PDP đường găng (p_stat_avg, p_avg_crit, e_rise, e_fall, p_peak_crit, pdp_crit); kiểm tra tính hợp lý vật lý (tpd_r3_post > tpd_r3_pre = 822.590 ps do ký sinh R+C).
reports/t51_pex_critical_path_waveform.png (> 0 B) rõ ràng, số liệu trên hình khớp 100% với logs/T51_pex_critical_path.log.
Đã gắn tag pass-T50, cập nhật đầy đủ INBOX.md, TASKS.md (T50 → [x], T51 → [R]), STATE.md, CHANGELOG.md, reports/RR_T51.md, commit sạch (không tự phán quyết PASS).
Nguồn tài liệu tham chiếu:
[TỪ TÀI LIỆU] [Ngspice v46 User's Manual — .meas & Transient Analysis](https://ngspice.sourceforge.io/docs/ngspice-46-manual.pdf)
[TỪ TÀI LIỆU] [Ngspice simple-meas-tran.sp Reference](https://github.com/imr/ngspice/blob/master/examples/measure/simple-meas-tran.sp)
Nội bộ dự án: reports/RR_T23.md, reports/RR_T24.md, reports/RR_T25.md, reports/RR_T50.md, scripts/verify_t23_regression.py.
```

## [Tue Dec  1 19:26:21 +07 2026] VERDICT | T51 | PASS + TASK CARD — T52
```text
VERDICT | T51 | PASS
Bằng chứng đã kiểm
Hồi quy chức năng Post-Layout PEX (8 phép toán, 24 vector, 120 bit) [ĐO ĐƯỢC]: logs/T51_pex_regression.log (ngspice-46 done, 9753 data rows) và RR_T51.md §3 (VERIFY_EXIT: 0) xác nhận 24/24 vector (120/120 bit = 100.00%) khớp mô hình vàng; mọi mức logic 1 đạt 1.80000 V, mọi mức logic 0 đạt 1.05–1.98 µV, và Cout giữ mức 0 trên toàn bộ vector không phải ADD/SUB (v06..v23).
Trễ đường găng & chuỗi carry Post-Layout PEX (tt, 1.8 V, 27 °C, CL = 10 fF) [ĐO ĐƯỢC]: logs/T51_pex_critical_path.log (ngspice-46 done, 6020 data rows) xác nhận:
Result3: tphl_r3 = 1716.76 ps, tplh_r3 = 1793.32 ps, tpd_r3 = 1755.04 ps (2.134× so với Pre-Layout 822.590 ps), tf_r3 = 135.095 ps, tr_r3 = 204.466 ps.
Cout: tplh_cout = 1344.02 ps, tphl_cout = 1397.85 ps, tpd_cout = 1370.93 ps (2.052× so với Pre-Layout 668.053 ps), tr_cout = 193.231 ps, tf_cout = 125.104 ps.
Chuỗi lan truyền carry đơn điệu chặt: t_b0 (20.0500 ns) < t_c1 (20.5280 ns) < t_c2 (20.7744 ns) < t_c3 (21.0234 ns) < t_cout (21.3940 ns) < t_r3 (21.7668 ns).
Công suất & PDP đường găng Post-Layout PEX [ĐO ĐƯỢC]: logs/T51_pex_critical_path.log xác nhận p_stat_avg = 92.4939 nW, p_avg_crit = 35.2140 µW (1.820× Pre-Layout), e_rise = 631.328 fJ, e_fall = 773.449 fJ, e_sw_avg = 702.388 fJ, i_peak_crit = 408.126 µA, p_peak_crit = 734.627 µW, pdp_crit = 61.8021 fJ (3.884× Pre-Layout 15.9131 fJ).
Đồ thị dạng sóng so sánh Pre vs Post [ĐO ĐƯỢC]: reports/t51_pex_critical_path_waveform.png (447263 bytes) hiển thị sạch, rõ nét, không chồng chữ, số liệu trên hình khớp 100% với logs/T51_pex_critical_path.log và logs/T24_ngspice.log.
Quản trị Git [ĐO ĐƯỢC]: RR_T51.md §1 ghi nhận đã gắn tag pass-T50 trên commit a4f7a4c và cập nhật INBOX.md, TASKS.md, STATE.md, CHANGELOG.md.
Sai lệch
Không có sai lệch tiêu chí PASS.
Ghi chú biên tập nhỏ (không chặn PASS): trong RR_T51.md §3 ghi mức logic 0 là < 1.7 µV, thực tế trong logs/T51_pex_regression.log có 4 điểm nằm trong khoảng 1.82–1.98 µV (lớn nhất r3_v21 = 1.98454 µV) — vẫn < 2.0 µV và hoàn toàn chuẩn mức logic 0. Lưu ý sửa lại mốc < 2.0 µV khi tổng hợp báo cáo P6.
Điểm chưa xác minh
Không có.
Task tiếp theo
Chuyển sang T52 — Phân tích góc quy trình (Process Corners ff / tt / ss) cho cả Pre-Layout và Post-Layout PEX tại điều kiện chuẩn (VDD = 1.8 V, 27 °C, CL = 10 fF).
TASK CARD — T52
Task ID: T52
Bước: P5 [ADV] — Phân tích góc quy trình (Process Corners: ff, tt, ss) trên đường găng carry-chain & công suất/PDP cho cả Pre-Layout và Post-Layout PEX.
Mục tiêu: Đo đầy đủ trễ đường găng (Result3, Cout, chuỗi carry c1..c3) và công suất/năng lượng/PDP tại hai góc biên ss (Slow-Slow) và ff (Fast-Fast) cho cả Pre-Layout (sim/pre_layout/top_alu4.spice) và Post-Layout PEX (sim/post_layout/top_alu4_pex.spice), giữ cố định VDD = 1.8 V, T = 27 °C, CL = 10 fF để cô lập ảnh hưởng của biến thiên quy trình và so sánh trực tiếp với góc tt đã đo ở T24/T25/T51.
Đầu vào:
Netlist Pre-Layout sim/pre_layout/top_alu4.spice và testbench gốc sim/pre_layout/tb_alu4_critical_path.spice (T24) / tb_alu4_power_crit.spice (T25).
Netlist Post-Layout PEX sim/post_layout/top_alu4_pex.spice và testbench sim/post_layout/tb_alu4_pex_critical_path.spice (T51).
Thư viện PDK /foss/pdks/sky130A/libs.tech/ngspice/sky130.lib.spice (xác nhận trực tiếp các section .lib ... ss và .lib ... ff).
Tag Git cần gắn trước khi chạy T52: pass-T51 lên commit hoàn thành T51 (kiểm tra bằng git log -n 3 --oneline).
Hành động yêu cầu:
Ghi VERDICT | T51 | PASS và TASK CARD — T52 vào INBOX.md; gắn tag Git pass-T51 lên commit của T51; cập nhật TASKS.md (T51 → [x], T52 → [~]) và STATE.md.
Tạo 4 testbench góc quy trình (giữ nguyên vector đường găng ADD, A = 1111, B: 0000 → 0001 → 0000, VDD = 1.8 V, 27 °C, CL = 10 fF, tr = tf = 100 ps, .tran 10p 60n, đủ các lệnh .meas kiểm tra logic tại 19n/39n/59n, trễ Result3/Cout, và công suất/năng lượng/PDP như T51):
sim/pre_layout/tb_alu4_pre_crit_ss.spice (.lib ... sky130.lib.spice ss)
sim/pre_layout/tb_alu4_pre_crit_ff.spice (.lib ... sky130.lib.spice ff)
sim/post_layout/tb_alu4_pex_crit_ss.spice (.lib ... sky130.lib.spice ss)
sim/post_layout/tb_alu4_pex_crit_ff.spice (.lib ... sky130.lib.spice ff)
Chạy lần lượt 4 mô phỏng trong Docker (timeout 600 ./scripts/run_eda.sh ngspice -b ...) và lưu 4 log riêng biệt:
logs/T52_pre_ss.log
logs/T52_pre_ff.log
logs/T52_pex_ss.log
logs/T52_pex_ff.log
Kiểm chứng tính hợp lý vật lý trên cả Pre-Layout và Post-Layout:
Logic tại 19n (1111, Cout=0), 39n (0000, Cout=1), 59n (1111, Cout=0) đúng 100% ở cả 4 góc.
Thứ tự trễ đơn điệu: tpd(ff) < tpd(tt) < tpd(ss) cho cả Result3 và Cout.
Thứ tự dòng rò tĩnh: p_stat_avg(ss) < p_stat_avg(tt) < p_stat_avg(ff).
Cùng góc quy trình: tpd_post > tpd_pre ở cả ff, tt, ss.
Viết reports/RR_T52.md tổng hợp bảng ma trận đầy đủ 6 trường hợp (Pre/Post × ff/tt/ss, dẫn nguồn từ logs/T24, T25, T51, và 4 log T52), cập nhật TASKS.md (T52 → [R]), STATE.md, CHANGELOG.md, commit sạch và dừng chờ review.
Đầu ra bắt buộc:
4 testbench: sim/pre_layout/tb_alu4_pre_crit_{ss,ff}.spice và sim/post_layout/tb_alu4_pex_crit_{ss,ff}.spice
4 log: logs/T52_pre_ss.log, logs/T52_pre_ff.log, logs/T52_pex_ss.log, logs/T52_pex_ff.log
reports/RR_T52.md
Tag Git pass-T51 trên commit T51; cập nhật INBOX.md, TASKS.md, STATE.md, CHANGELOG.md.
Tiêu chí PASS:
Cả 4 mô phỏng T52_pre_ss, T52_pre_ff, T52_pex_ss, T52_pex_ff thoát mã 0, không lỗi hội tụ/NaN, ngõ ra tại 19n/39n/59n đúng 100% logic.
Đủ các chỉ số .meas (tphl_r3, tplh_r3, tpd_r3, tf_r3, tr_r3, tplh_cout, tphl_cout, tpd_cout, p_stat_avg, p_avg_crit, e_sw_avg, p_peak_crit, pdp_crit) cho cả 4 góc mới.
Thỏa mãn đầy đủ bất đẳng thức vật lý: tpd(ff) < tpd(tt) < tpd(ss), p_stat_avg(ss) < p_stat_avg(tt) < p_stat_avg(ff), và tpd_post > tpd_pre trên mọi góc.
Đã gắn tag pass-T51, cập nhật đầy đủ INBOX.md, TASKS.md (T51 → [x], T52 → [R]), STATE.md, CHANGELOG.md, reports/RR_T52.md, commit sạch (không tự phán quyết PASS).
Nguồn tài liệu tham chiếu:
[TỪ TÀI LIỆU] [Ngspice v46 User's Manual — .lib & .meas](https://ngspice.sourceforge.io/docs/ngspice-46-manual.pdf)
[TỪ TÀI LIỆU] [SkyWater SKY130 Device Details](https://skywater-pdk.readthedocs.io/en/main/rules/device-details.html)
Nội bộ dự án: reports/RR_T24.md, reports/RR_T25.md, reports/RR_T51.md.
```

## [Tue Dec  1 19:37:28 +07 2026] VERDICT | T52 | PASS + TASK CARD — T53
```text
VERDICT | T52 | PASS
Bằng chứng đã kiểm
Thực thi 4 góc quy trình mới (Pre/Post × ss/ff, VDD = 1.8 V, 27 °C, CL = 10 fF) [ĐO ĐƯỢC]: đối chiếu trực tiếp cả 4 file log logs/T52_pre_ss.log, logs/T52_pre_ff.log, logs/T52_pex_ss.log, logs/T52_pex_ff.log (mỗi file 6020 data rows, ngspice-46 done, exit code 0, không lỗi hội tụ/NaN):

Logic tại 19n (1111, Cout=0), 39n (0000, Cout=1), 59n (1111, Cout=0) đúng 100% ở cả 4 góc (1.80000 V ở mức 1, 8.35 nV – 30.67 µV ở mức 0).

Pre-Layout tpd_r3 / tpd_cout: ff = 586.117 / 483.308 ps, tt = 822.590 / 668.053 ps, ss = 1260.34 / 1008.32 ps (ss/ff = 2.150×).

Post-Layout PEX tpd_r3 / tpd_cout: ff = 1263.54 / 1003.35 ps, tt = 1755.04 / 1370.93 ps, ss = 2663.67 / 2045.23 ps (ss/ff = 2.108×).

Công suất tĩnh TB (p_stat_avg): Pre 13.089 nW (ss) < 95.396 nW (tt) < 2390.250 nW (ff); Post PEX 9.884 nW (ss) < 92.494 nW (tt) < 2387.770 nW (ff).

Công suất TB & PDP đường găng (p_avg_crit / pdp_crit): Pre 21.52 µW / 12.62 fJ (ff), 19.35 µW / 15.91 fJ (tt), 19.48 µW / 24.55 fJ (ss); Post PEX 37.65 µW / 47.58 fJ (ff), 35.21 µW / 61.80 fJ (tt), 35.35 µW / 94.15 fJ (ss).

Kiểm chứng bất đẳng thức vật lý [ĐO ĐƯỢC]: thỏa mãn chặt trên toàn bộ 6 trường hợp (tpd ff < tt < ss, p_stat_avg ss < tt < ff, và hệ số suy giảm ký sinh tpd_post / tpd_pre ổn định ở 2.156× (ff), 2.134× (tt), 2.113× (ss)).

Quản trị Git [ĐO ĐƯỢC]: RR_T52.md §1 ghi nhận đã gắn tag pass-T51 trên commit d5c0385 và cập nhật INBOX.md, TASKS.md, STATE.md, CHANGELOG.md.

Sai lệch
Không có.

Điểm chưa xác minh
Không có.

Task tiếp theo
Chuyển sang T53 (mốc cuối cùng của Pha P5) — Tổng hợp bảng so sánh Pre-Layout vs Post-Layout & ff/tt/ss, xuất biểu đồ trực quan đọc tự động từ log thật, và viết phân tích kỹ thuật có bằng chứng.

TASK CARD — T53
Task ID: T53

Bước: P5 [ADV] — Tổng hợp so sánh Pre-Layout vs Post-Layout PEX & góc quy trình (ff/tt/ss), vẽ biểu đồ đối chiếu và phân tích kỹ thuật có bằng chứng.

Mục tiêu: Tự động hóa trích xuất dữ liệu từ toàn bộ 7 file log gốc (T24, T25, T51, T52) để xuất bảng dữ liệu chuẩn (CSV), 2 biểu đồ so sánh chất lượng báo cáo (nền sáng, không chồng chữ, đọc 100% từ log thật — không gõ cứng số), và bản phân tích kỹ thuật có bằng chứng phục vụ trực tiếp cho báo cáo P6.

Đầu vào:

7 file log gốc đã PASS: logs/T24_ngspice.log, logs/T25_ngspice_crit.log, logs/T51_pex_critical_path.log, logs/T52_pre_ss.log, logs/T52_pre_ff.log, logs/T52_pex_ss.log, logs/T52_pex_ff.log.

Số liệu trích xuất ký sinh từ logs/T50_pex.log (1174 tụ = 879.63 fF, 2594 điện trở R).

Tag Git cần gắn trước khi chạy T53: pass-T52 lên commit hoàn thành T52 (kiểm tra bằng git log -n 3 --oneline).

Hành động yêu cầu:

Ghi VERDICT | T52 | PASS và TASK CARD — T53 vào INBOX.md; gắn tag Git pass-T52 lên commit của T52; cập nhật TASKS.md (T52 → [x], T53 → [~]) và STATE.md.

Viết script scripts/analyze_t53_comparison.py đọc trực tiếp từ 7 file log gốc (tuyệt đối không hardcode số đo), xuất:

reports/t53_comparison_metrics.csv: đầy đủ 6 dòng (Pre_ff, Pre_tt, Pre_ss, Post_ff, Post_tt, Post_ss) với các cột: tphl_r3, tplh_r3, tpd_r3, tpd_cout, tf_r3, tr_r3, tdelay_b0_c1, tdelay_c1_c2, tdelay_c2_c3, tdelay_c3_cout, tdelay_c3_r3, p_stat_avg, p_avg_crit, e_sw_avg, p_peak_crit, pdp_crit, và fmax_comb_mhz = 1e6 / tpd_r3_ps (ghi rõ là tần số tổ hợp lý thuyết 1 / tpd_r3, chưa gồm overhead thanh ghi).

reports/t53_delay_pdp_corners.png: biểu đồ 2×2 nền sáng, rõ nét, không đè chữ, so sánh Pre-Layout vs Post-Layout PEX qua 3 góc ff / tt / ss cho: (a) tpd_r3 & tpd_cout (ps), (b) p_avg_crit (µW), (c) pdp_crit (fJ), và (d) p_stat_avg (nW, trục Y thang log để thể hiện rõ dải ~10 nW → ~2.39 µW).

reports/t53_carry_stage_breakdown.png: biểu đồ phân rã từng chặng đường găng (B0→c1, c1→c2, c2→c3, c3→R3 và đối chiếu nhánh c3→Cout) giữa Pre vs Post tại ff / tt / ss, làm nổi bật chặng chiếm tỉ trọng trễ lớn nhất (c3→R3 và B0→c1).

Kiểm tra trực quan cả 2 file ảnh PNG (không chồng chữ, chú giải sạch, giá trị nhãn khớp 100% với reports/t53_comparison_metrics.csv và log gốc).

Viết reports/RR_T53.md gồm:

Bảng đối chiếu Pre vs Post & tỷ lệ tăng/giảm qua 3 góc (ff / tt / ss).

Bảng phân rã % đóng góp từng chặng đường găng (B0→c1, c1→c2, c2→c3, c3→R3).

Phân tích kỹ thuật dựa trên bằng chứng (gắn nhãn rõ [ĐO ĐƯỢC] và [SUY LUẬN]): (i) vì sao ký sinh R+C làm tăng trễ ~2.11–2.16× và năng lượng động ~1.82× nhưng làm giảm i_peak ~20%, (ii) vì sao góc ff làm tăng rò tĩnh ~183–242× so với ss, (iii) nhận diện nút cổ chai đường găng (c3→R3 qua FA Sum + cây MUX2 + buffer 2 tầng và B0→c1 qua XOR2 đảo B0 + FA0), và (iv) 3 đề xuất tối ưu cụ thể cho thế hệ thiết kế tiếp theo (không sửa layout hiện tại).

Cập nhật TASKS.md (T53 → [R]), STATE.md, CHANGELOG.md, commit sạch và dừng chờ review.

Đầu ra bắt buộc:

scripts/analyze_t53_comparison.py

reports/t53_comparison_metrics.csv

reports/t53_delay_pdp_corners.png

reports/t53_carry_stage_breakdown.png

reports/RR_T53.md

Tag Git pass-T52 trên commit T52; cập nhật INBOX.md, TASKS.md, STATE.md, CHANGELOG.md.

Tiêu chí PASS:

scripts/analyze_t53_comparison.py chạy thoát mã 0, đọc tự động 100% số liệu từ 7 file log thật (không hardcode), sinh reports/t53_comparison_metrics.csv khớp chính xác mọi số đo của T24/T25/T51/T52.

Cả 2 ảnh reports/t53_delay_pdp_corners.png và reports/t53_carry_stage_breakdown.png (> 0 B) sắc nét, nền sáng, không chồng chữ, số liệu trên hình khớp 100% với CSV và log gốc.

reports/RR_T53.md có đầy đủ bảng đối chiếu, bảng phân rã chặng carry, và phân tích kỹ thuật chặt chẽ dựa trên bằng chứng (không suy đoán vô căn cứ, không đụng vào file layout/ hay sim/).

Đã gắn tag pass-T52, cập nhật đầy đủ INBOX.md, TASKS.md (T52 → [x], T53 → [R]), STATE.md, CHANGELOG.md, reports/RR_T53.md, commit sạch (không tự phán quyết PASS).

Nguồn tài liệu tham chiếu:

Nội bộ dự án: logs/T24_ngspice.log, logs/T25_ngspice_crit.log, logs/T50_pex.log, logs/T51_pex_critical_path.log, logs/T52_{pre,pex}_{ss,ff}.log, reports/RR_T50.md, reports/RR_T51.md, reports/RR_T52.md.
```

## [Tue Dec  1 19:53:06 +07 2026] VERDICT | T53 | PASS + Bổ sung RTL (T70..T73) + TASK CARD — T70
```text
VERDICT | T53 | PASS
(Ghi nhận hoàn tất T53 và bổ sung giai đoạn RTL T70..T73 vào sau T53, trước T60 theo chỉ thị T70.)

TASK CARD — T70
Task ID: T70
Bước: RTL (Kiểm chứng ngược — mô hình tham chiếu hành vi cho mạch transistor đã thiết kế, thực hiện sau T53, trước T60).
Mục tiêu:
Xác minh phiên bản thực tế của iverilog, vvp, verilator, yosys trong container scripts/run_eda.sh.
Xây dựng mô hình RTL Verilog chuẩn cho ALU 4-bit (rtl/src/alu4_rtl.v) khớp tên cổng logic với netlist top_alu4, thực hiện kiểm chứng vét cạn 2048/2048 vector (8 opcodes × 16 A × 16 B) trên Icarus Verilog (iverilog + vvp) và đối chiếu 100% với mô hình tham chiếu Python dùng lại logic độc lập của scripts/verify_t23_regression.py, đồng thời kiểm tra riêng các trường hợp biên.
Đầu vào:
DECISIONS.md (đặc tả 8 phép toán và Cout).
verification/lvs/top_alu4_sch.spice và sim/pre_layout/top_alu4.spice (để đọc chính xác tên cổng của top_alu4, không đoán).
scripts/verify_t23_regression.py (tái sử dụng hàm tính chuẩn vàng độc lập từ T23).
AGENTS.md §6, TASKS.md, STATE.md, INBOX.md.
Tag Git cần gắn trước khi chạy T70: pass-T53 lên commit hoàn thành T53 (kiểm tra bằng git log -n 3 --oneline).
Hành động yêu cầu:
Cập nhật INBOX.md với VERDICT | T53 | PASS + ghi nhận bổ sung giai đoạn RTL (T70..T73) vào sau T53, trước T60 + TASK CARD — T70. Gắn tag Git pass-T53 lên commit T53. Cập nhật AGENTS.md §6 bổ sung thư mục rtl/ (rtl/src, rtl/tb, rtl/results, rtl/synth), cập nhật TASKS.md (đánh dấu T53 → [x], chèn T70 [~], T71 [ ], T72 [ ] (tuỳ chọn), T73 [ ] trước T60 [ ]), và cập nhật STATE.md.
Tạo cấu trúc thư mục rtl/src, rtl/tb, rtl/results, rtl/synth.
Ghi nhận sha256sum trước khi chạy của toàn bộ file trong layout/, schematic/, sim/, verification/ (lưu danh sách checksum hoặc ghi nhận so sánh vào log).
Kiểm tra phiên bản công cụ thực tế trong Docker (./scripts/run_eda.sh chạy iverilog -V, verilator --version, yosys -V) và ghi đầy đủ vào logs/T70_rtl_exhaustive.log.
Đọc header .subckt top_alu4 từ verification/lvs/top_alu4_sch.spice để xác nhận chính xác tên chân (A0..A3, B0..B3, S0..S2, Result0..Result3, Cout, trừ VDD/GND là nguồn cấp transistor). Viết rtl/src/alu4_rtl.v (tên cổng bám sát tên chân của top_alu4; chú thích rõ đây là mô hình tham chiếu hành vi ngược cho mạch full-custom đã thiết kế):
Thực hiện phép cộng/trừ bằng mở rộng 5-bit unsigned rõ ràng:
3'b000 (ADD): {Cout, Result} = {1'b0, A} + {1'b0, B};
3'b001 (SUB): {Cout, Result} = {1'b0, A} + {1'b0, ~B} + 5'd1; (Cout = 1 khi không mượn)
3'b010 (AND): Result = A & B; Cout = 1'b0;
3'b011 (OR): Result = A | B; Cout = 1'b0;
3'b100 (XOR): Result = A ^ B; Cout = 1'b0;
3'b101 (NOT): Result = ~A; Cout = 1'b0; (độc lập với B)
3'b110 (SHL): Result = {A[2:0], 1'b0}; Cout = 1'b0;
3'b111 (SHR): Result = {1'b0, A[3:1]}; Cout = 1'b0;
Viết testbench rtl/tb/tb_alu4_exhaustive.v quét đủ 2048 tổ hợp (S = 0..7, A = 0..15, B = 0..15), ghi toàn bộ bảng kết quả ra rtl/results/t70_rtl_exhaustive.csv (các cột: S,op,A,B,Result,Cout), đồng thời in kiểm tra riêng các trường hợp biên (ADD 0+0, ADD 15+1, ADD 15+15, SUB 0-0, SUB 0-1, SUB 5-5, SUB 15-0, NOT với B=0 vs B=15, SHL 8/15, SHR 1/15).
Biên dịch & chạy mô phỏng trong Docker: iverilog -Wall -o rtl/results/tb_alu4_exhaustive.vvp rtl/src/alu4_rtl.v rtl/tb/tb_alu4_exhaustive.v và vvp rtl/results/tb_alu4_exhaustive.vvp (ghi log vào logs/T70_rtl_exhaustive.log).
Viết script Python scripts/rtl_verify_exhaustive.py nhập hàm tính vàng độc lập từ scripts/verify_t23_regression.py, đối chiếu từng dòng trong rtl/results/t70_rtl_exhaustive.csv (2048/2048 vector), xuất tóm tắt kiểm tra theo 8 phép toán và bảng các trường hợp biên ra rtl/results/t70_summary.md + ghi vào logs/T70_rtl_exhaustive.log.
Kiểm tra sha256sum sau khi chạy của toàn bộ layout/, schematic/, sim/, verification/ khớp 100% trước khi chạy (git status không có thay đổi nào ở 4 thư mục này).
Viết reports/RR_T70.md, cập nhật TASKS.md (T70 → [R]), STATE.md, CHANGELOG.md, commit sạch và dừng chờ review.
Điều kiện dừng: Nếu gặp lỗi biên dịch/mô phỏng/đối chiếu và sửa quá 2 lần vẫn thất bại, DỪNG NGAY và báo cáo nguyên nhân + log lỗi để trao đổi trước khi tiếp tục.
Đầu ra bắt buộc:
rtl/src/alu4_rtl.v
rtl/tb/tb_alu4_exhaustive.v
scripts/rtl_verify_exhaustive.py
rtl/results/t70_rtl_exhaustive.csv
rtl/results/t70_summary.md
logs/T70_rtl_exhaustive.log
reports/RR_T70.md
Cập nhật AGENTS.md §6, INBOX.md, TASKS.md, STATE.md, CHANGELOG.md + tag pass-T53.
Tiêu chí PASS:
logs/T70_rtl_exhaustive.log ghi rõ phiên bản thật của iverilog/vvp/verilator/yosys trong container; biên dịch iverilog -Wall không lỗi, exit code 0.
scripts/rtl_verify_exhaustive.py xác nhận 2048/2048 vector khớp 100% với mô hình tham chiếu Python từ scripts/verify_t23_regression.py (exit code 0), kèm bảng xác nhận riêng các trường hợp biên (ADD/SUB/NOT/SHL/SHR).
sha256sum của toàn bộ file hiện có trong layout/, schematic/, sim/, verification/ bất biến 100% trước/sau; mọi file mới chỉ nằm trong rtl/, scripts/rtl_*, logs/, reports/ (+ cập nhật tài liệu quản trị).
Đã gắn tag pass-T53, cập nhật AGENTS.md §6, INBOX.md, TASKS.md (T53 → [x], T70 → [R]), STATE.md, CHANGELOG.md, reports/RR_T70.md, commit sạch (không tự phán quyết PASS).
```

## [Tue Dec  1 20:00:05 +07 2026] VERDICT | T70 | PASS + TASK CARD — T71
```text
VERDICT | T70 | PASS
Bằng chứng đã kiểm
Phiên bản công cụ RTL thực tế trong container scripts/run_eda.sh [ĐO ĐƯỢC]: logs/T70_rtl_exhaustive.log xác nhận:
iverilog / vvp: Icarus Verilog version 14.0 (devel) (s20251012-145-g9b0d46b4-dirty)
verilator: Verilator 5.046 2026-02-28 rev v5.046
yosys: Yosys 0.64 (git sha1 6d2c445ae, g++ 13.3.0-6ubuntu2~24.04.1 -fPIC -O3)
Mã nguồn RTL kiểm chứng ngược [ĐO ĐƯỢC]: rtl/src/alu4_rtl.v (76 dòng) ánh xạ đúng tên chân logic từ top_alu4 (A[3:0], B[3:0], S[2:0], Result[3:0], Cout), dùng mở rộng 5-bit unsigned {1'b0, A} + {1'b0, B} (ADD) và {1'b0, A} + {1'b0, ~B} + 5'd1 (SUB), và gate Cout = 1'b0 cho 6 phép còn lại.
Biên dịch, mô phỏng vét cạn & đối chiếu Python [ĐO ĐƯỢC]: logs/T70_rtl_exhaustive.log (IVERILOG_EXIT: 0 với -Wall, VVP_EXIT: 0, VERIFY_PY_EXIT: 0) và rtl/results/t70_summary.md xác nhận 2048/2048 tổ hợp (10240/10240 bit = 100.00%) khớp hoàn toàn với golden_model_alu4 từ scripts/verify_t23_regression.py, trong đó:
ADD: 256/256 (120 vector Cout=1); SUB: 256/256 (136 vector Cout=1); AND/OR/XOR/NOT/SHL/SHR: mỗi phép 256/256 (0 vector Cout=1).
13/13 trường hợp biên (ADD 0+0, 15+1, 15+15; SUB 0-0, 0-1, 5-5, 15-0; NOT 10 (B=0/15); SHL 8/15; SHR 1/15) đều PASS.
Tính bất biến thiết kế & quản trị Git [ĐO ĐƯỢC]: SHA256_DIFF_EXIT: 0 trên toàn bộ 122/122 file thuộc layout/, schematic/, sim/, verification/; RR_T70.md §1 ghi nhận đã gắn tag pass-T53 trên commit a4c57a8 và cập nhật AGENTS.md §6, INBOX.md, TASKS.md, STATE.md, CHANGELOG.md.
Sai lệch
Không có.
Điểm chưa xác minh
Không có.
Task tiếp theo
Chuyển sang T71 — Chạy mô phỏng RTL alu4_rtl.v trên đúng 24 vector của T23 và lập bảng đối chiếu trực tiếp giữa RTL, Pre-Layout Ngspice (T23), và Post-Layout PEX Ngspice (T51).
TASK CARD — T71
Task ID: T71
Bước: RTL (Kiểm chứng ngược — đối chiếu alu4_rtl.v với kết quả mô phỏng transistor Pre-Layout T23 và Post-Layout PEX T51).
Mục tiêu: Chạy rtl/src/alu4_rtl.v trên đúng 24 vector của T23 (đọc tự động từ reports/t23_regression_table.md hoặc danh sách vector gốc T23) và đối chiếu từng vector (v00..v23, tổng 120 bit ngõ ra) với kết quả đo Ngspice từ logs/T23_ngspice.log (và kèm cột đối chiếu logs/T51_pex_regression.log nếu thuận tiện), chứng minh 24/24 vector khớp 100% giữa mô hình hành vi RTL và mạch transistor thực tế.
Đầu vào:
rtl/src/alu4_rtl.v (từ T70).
reports/t23_regression_table.md và logs/T23_ngspice.log (nguồn Ngspice Pre-Layout chuẩn T23).
reports/t51_pex_regression_table.md và logs/T51_pex_regression.log (nguồn Ngspice Post-Layout PEX chuẩn T51 — tham chiếu bổ sung).
scripts/verify_t23_regression.py (chuẩn kiểm định vector).
Tag Git cần gắn trước khi chạy T71: pass-T70 lên commit hoàn thành T70 (kiểm tra bằng git log -n 3 --oneline).
Hành động yêu cầu:
Ghi VERDICT | T70 | PASS và TASK CARD — T71 vào INBOX.md; gắn tag Git pass-T70 lên commit T70; cập nhật TASKS.md (T70 → [x], T71 → [~]) và STATE.md.
Chụp sha256sum trước khi chạy của toàn bộ 122 file trong layout/, schematic/, sim/, verification/ (dùng để kiểm chứng bất biến sau khi chạy).
Viết script scripts/rtl_run_t23_vectors.py (hoặc sinh testbench từ danh sách vector đọc tự động từ reports/t23_regression_table.md / scripts/verify_t23_regression.py) để:
Tạo testbench rtl/tb/tb_alu4_t23_vectors.v chứa đúng 24 vector (v00..v23) theo đúng thứ tự của T23.
Biên dịch và chạy trong Docker qua iverilog -Wall -o rtl/results/tb_alu4_t23_vectors.vvp rtl/src/alu4_rtl.v rtl/tb/tb_alu4_t23_vectors.v và vvp rtl/results/tb_alu4_t23_vectors.vvp, lưu log vào logs/T71_rtl_vs_ngspice.log.
Parse trực tiếp giá trị đo Result[3:0] và Cout (điện áp tại t_meas, ngưỡng 0.9 V) từ logs/T23_ngspice.log (và reports/t23_regression_table.md, kèm logs/T51_pex_regression.log để đối chiếu 3 chiều RTL vs Pre-Ngspice vs PEX-Ngspice).
Xuất bảng đối chiếu đầy đủ 24 dòng (v00..v23) ra rtl/results/t71_rtl_vs_ngspice.csv và rtl/results/t71_rtl_vs_ngspice.md, kiểm định 24/24 vector (120/120 bit) khớp 100%.
Kiểm tra sha256sum sau khi chạy của layout/, schematic/, sim/, verification/ khớp 100% trước khi chạy (diff -u rỗng).
Viết reports/RR_T71.md (chú thích rõ RTL là mô hình tham chiếu hành vi ngược dùng để đối chiếu mạch transistor đã thiết kế), cập nhật TASKS.md (T71 → [R]), STATE.md, CHANGELOG.md, commit sạch và dừng chờ review.
Điều kiện dừng: Nếu gặp lỗi biên dịch/mô phỏng/đối chiếu và sửa quá 2 lần vẫn thất bại, DỪNG NGAY và báo cáo nguyên nhân + log lỗi để trao đổi.
Đã biết / Chưa xác minh cho các lệnh dùng:
Đã biết [ĐO ĐƯỢC từ T70]: Trong container 2026.04, iverilog và vvp là phiên bản Icarus Verilog 14.0 (devel) (s20251012-145-g9b0d46b4-dirty), biên dịch sạch với cờ -Wall theo [iverilog(1)](https://manpages.ubuntu.com/manpages/tenacious/man1/iverilog.1.html).
Chưa xác minh: Không có lệnh mới nào chưa kiểm; chỉ cần xác nhận tên các phép đo r0_v00..cout_v23 trong logs/T23_ngspice.log khớp đúng cú pháp parser của scripts/verify_t23_regression.py.
Đầu ra bắt buộc:
rtl/tb/tb_alu4_t23_vectors.v
scripts/rtl_run_t23_vectors.py
rtl/results/t71_rtl_vs_ngspice.csv
rtl/results/t71_rtl_vs_ngspice.md
logs/T71_rtl_vs_ngspice.log
reports/RR_T71.md
Tag Git pass-T70 trên commit T70; cập nhật INBOX.md, TASKS.md, STATE.md, CHANGELOG.md.
Tiêu chí PASS:
iverilog -Wall và vvp chạy sạch với exit code 0.
Bảng đối chiếu rtl/results/t71_rtl_vs_ngspice.md và logs/T71_rtl_vs_ngspice.log xác nhận 24/24 vector (120/120 bit) khớp 100% giữa RTL (alu4_rtl.v), Ngspice Pre-Layout (logs/T23_ngspice.log / reports/t23_regression_table.md) (và cả T51 nếu đưa vào cột bổ sung), exit code 0.
sha256sum của toàn bộ 122 file trong layout/, schematic/, sim/, verification/ bất biến 100% trước/sau; không sửa file nào ngoài rtl/, scripts/rtl_*, logs/, reports/ (+ tài liệu quản trị).
Đã gắn tag pass-T70, cập nhật INBOX.md, TASKS.md (T70 → [x], T71 → [R]), STATE.md, CHANGELOG.md, reports/RR_T71.md, commit sạch (không tự phán quyết PASS).
```


## [Tue Dec  1 20:08:21 +07 2026] VERDICT | T71 | PASS + TASK CARD — T72
```text
VERDICT | T71 | PASS
Bằng chứng đã kiểm
Biên dịch & chạy RTL trên 24 vector T23 [ĐO ĐƯỢC]: logs/T71_rtl_vs_ngspice.log xác nhận python3 scripts/rtl_run_t23_vectors.py chạy thành công (IVERILOG_EXIT: 0 với -Wall, VVP_EXIT: 0, SCRIPT_EXIT: 0), xuất rtl/tb/tb_alu4_t23_vectors.v và chạy đủ 24 vector V00..V23.
Đối chiếu 3 chiều RTL ↔ Pre-Layout Ngspice (T23) ↔ Post-Layout PEX (T51) [ĐO ĐƯỢC]: rtl/results/t71_rtl_vs_ngspice.md (24 dòng chi tiết) và logs/T71_rtl_vs_ngspice.log xác nhận:
RTL (alu4_rtl.v) vs Pre-Layout Ngspice (logs/T23_ngspice.log): 24/24 vector (120/120 bit = 100.00%) khớp (mức 0: 0.14–3.58 µV, mức 1: 1.8000 V, ngưỡng 0.9 V).
RTL (alu4_rtl.v) vs Post-Layout PEX (logs/T51_pex_regression.log): 24/24 vector (120/120 bit = 100.00%) khớp (mức 0: 1.05–1.98 µV, mức 1: 1.8000 V).
Tính bất biến thiết kế & quản trị Git [ĐO ĐƯỢC]: SHA256_DIFF_EXIT: 0 trên toàn bộ 122/122 file thuộc layout/, schematic/, sim/, verification/; RR_T71.md §1 ghi nhận đã gắn tag pass-T70 trên commit 5181c4b và cập nhật INBOX.md, TASKS.md, STATE.md, CHANGELOG.md.
Sai lệch
Không có.
Điểm chưa xác minh
Không có.
Task tiếp theo
Theo xác nhận của bạn ("Hãy làm T72"), chuyển sang T72 [tuỳ chọn] — Tổng hợp tham khảo alu4_rtl.v bằng Yosys (0.64) + sky130_fd_sc_hd, mô phỏng gate-level đối chiếu 100% với RTL, và so sánh số cell/diện tích/transistor với thiết kế full-custom top_alu4 (chỉ mang tính so sánh tham khảo).
TASK CARD — T72
Task ID: T72
Bước: RTL [Tuỳ chọn] — Tổng hợp tham khảo bằng Yosys (sky130_fd_sc_hd), mô phỏng Gate-Level (GLS) đối chiếu RTL, và so sánh tham khảo với thiết kế Full-Custom top_alu4.
Mục tiêu:
Kiểm kê thư viện standard cell sky130_fd_sc_hd có sẵn trong /foss/pdks/sky130A/ bên trong container.
Tổng hợp rtl/src/alu4_rtl.v sang netlist gate-level rtl/synth/alu4_synth_sky130.v bằng Yosys 0.64 + thư viện sky130_fd_sc_hd (góc tt, 1.8 V, 25 °C).
Mô phỏng Gate-Level Simulation (GLS) bằng iverilog + vvp trên đủ 2048/2048 vector (hoặc dùng lại vector vét cạn từ T70) và đối chiếu 100% với RTL/mô hình vàng Python.
Lập bảng so sánh tham khảo giữa bản tổng hợp chuẩn cell tự động (Yosys + sky130_fd_sc_hd) và thiết kế full-custom thủ công (top_alu4: 488 MOSFET, 5350.350 µm² tổng / 4684.400 µm² core). Ghi rõ đây chỉ là số liệu so sánh tham khảo, không thay thế kết quả thiết kế full-custom.
Đầu vào:
rtl/src/alu4_rtl.v (từ T70).
rtl/results/t70_rtl_exhaustive.csv và scripts/verify_t23_regression.py (chuẩn đối chiếu 2048 vector).
Số liệu full-custom đã khóa từ T38/T41: 488 MOSFET (244P + 244N), diện tích top_alu4 = 53.000 × 100.950 = 5350.350 µm² (core 49.000 × 95.600 = 4684.400 µm²).
Tag Git cần gắn trước khi chạy T72: pass-T71 lên commit hoàn thành T71 (kiểm tra bằng git log -n 3 --oneline).
Hành động yêu cầu:
Ghi VERDICT | T71 | PASS và TASK CARD — T72 vào INBOX.md; gắn tag Git pass-T71 lên commit T71; cập nhật TASKS.md (T71 → [x], T72 → [~]) và STATE.md.
Chụp sha256sum trước khi chạy của toàn bộ 122 file trong layout/, schematic/, sim/, verification/.
Kiểm kê thư viện sky130_fd_sc_hd trong Docker (ghi vào logs/T72_yosys_gls.log):
Tìm chính xác đường dẫn file .lib (*tt_025C_1v80.lib), file Verilog mô hình cell (sky130_fd_sc_hd.v, primitives.v), và file .cdl / .spice của sky130_fd_sc_hd (nếu có để đếm transistor chính xác). Nếu không có file .lib hợp lệ thì dừng ngay và báo cáo.
Tạo script Yosys rtl/synth/synth_alu4.ys và chạy trong Docker (./scripts/run_eda.sh yosys -s rtl/synth/synth_alu4.ys):
read_verilog rtl/src/alu4_rtl.v
read_liberty -lib <path_to_tt_lib>
synth -top alu4_rtl
dfflibmap -liberty <path_to_tt_lib> (nếu cần giữ chuẩn luồng)
abc -liberty <path_to_tt_lib>
clean
stat -liberty <path_to_tt_lib>
write_verilog -noattr rtl/synth/alu4_synth_sky130.v
Ghi toàn bộ báo cáo stat (số cell từng loại, tổng số cell, tổng diện tích cell Chip area) vào logs/T72_yosys_gls.log.
Mô phỏng Gate-Level (GLS) vét cạn 2048 vector:
Tạo testbench rtl/tb/tb_alu4_gls_exhaustive.v (tái sử dụng cấu trúc tb_alu4_exhaustive.v gọi module alu4_rtl từ rtl/synth/alu4_synth_sky130.v).
Biên dịch với iverilog -Wall kèm primitives.v & sky130_fd_sc_hd.v (nếu cần define -DFUNCTIONAL -DUNIT_DELAY=#1 hoặc bỏ USE_POWER_PINS, kiểm tra trực tiếp từ header file PDK đã tìm thấy ở bước 3), chạy vvp xuất rtl/results/t72_gls_exhaustive.csv.
Viết scripts/rtl_verify_gls.py đối chiếu 2048/2048 vector giữa t72_gls_exhaustive.csv và t70_rtl_exhaustive.csv (cũng như golden_model_alu4), và tính tổng số cell / diện tích cell / số transistor (đọc trực tiếp từ .spice/.cdl của sky130_fd_sc_hd nếu có trong PDK; nếu cell nào không tra được số transistor từ file PDK thì ghi rõ CHƯA XÁC MINH, không đoán). Xuất bảng so sánh tham khảo ra rtl/results/t72_synth_vs_custom.md.
Kiểm tra sha256sum sau khi chạy của 122 file thiết kế khớp 100% trước khi chạy (diff -u rỗng).
Viết reports/RR_T72.md (nhấn mạnh rõ số liệu Yosys chỉ mang tính so sánh tham khảo), cập nhật TASKS.md (T72 → [R]), STATE.md, CHANGELOG.md, commit sạch và dừng chờ review.
Điều kiện dừng: Nếu gặp lỗi tổng hợp/GLS và sửa quá 2 lần vẫn thất bại, DỪNG NGAY và báo cáo nguyên nhân + log lỗi để trao đổi.
Đã biết / Chưa xác minh cho các lệnh dùng:
Đã biết [ĐO ĐƯỢC từ T70 & TỪ TÀI LIỆU]: Yosys 0.64 và Icarus Verilog 14.0 có sẵn trong container; luồng lệnh read_verilog, read_liberty -lib, synth, abc -liberty, stat -liberty, write_verilog -noattr theo tài liệu Technology Mapping - ChipVerify và Yosys Logic Synthesis.
Chưa xác minh: (1) Đường dẫn chính xác của sky130_fd_sc_hd__tt_025C_1v80.lib, primitives.v, sky130_fd_sc_hd.v, và .cdl/.spice dưới /foss/pdks/sky130A/; (2) macro biên dịch (-DFUNCTIONAL, -DUNIT_DELAY, USE_POWER_PINS) cần thiết cho sky130_fd_sc_hd.v trong iverilog 14.0 — Antigravity phải kiểm tra trực tiếp trong container và ghi vào logs/T72_yosys_gls.log.
Đầu ra bắt buộc:
rtl/synth/synth_alu4.ys
rtl/synth/alu4_synth_sky130.v
rtl/tb/tb_alu4_gls_exhaustive.v
scripts/rtl_verify_gls.py
rtl/results/t72_gls_exhaustive.csv
rtl/results/t72_synth_vs_custom.md
logs/T72_yosys_gls.log
reports/RR_T72.md
Tag Git pass-T71 trên commit T71; cập nhật INBOX.md, TASKS.md, STATE.md, CHANGELOG.md.
Tiêu chí PASS:
Yosys tổng hợp thành công alu4_rtl sang thư viện sky130_fd_sc_hd (YOSYS_EXIT: 0), sinh rtl/synth/alu4_synth_sky130.v (> 0 bytes) không còn cell logic trừu tượng chưa map, có báo cáo stat -liberty đầy đủ.
Mô phỏng Gate-Level (iverilog + vvp) đạt 2048/2048 vector khớp 100% với RTL T70 và mô hình vàng Python (exit code 0).
rtl/results/t72_synth_vs_custom.md lập bảng so sánh tham khảo rõ ràng với top_alu4 full-custom (488 MOSFET, 5350.350 µm²), ghi rõ nguồn file đếm transistor/diện tích và lưu ý chỉ mang tính tham khảo.
sha256sum của toàn bộ 122 file thiết kế bất biến 100%; đã gắn tag pass-T71, cập nhật INBOX.md, TASKS.md (T71 → [x], T72 → [R]), STATE.md, CHANGELOG.md, reports/RR_T72.md, commit sạch (không tự phán quyết PASS).
```


## [Tue Dec  1 20:17:25 +07 2026] VERDICT | T72 | PASS + TASK CARD — T73
```text
VERDICT | T72 | PASS
Bằng chứng đã kiểm
Kiểm kê thư viện sky130_fd_sc_hd & tổng hợp Yosys 0.64 [ĐO ĐƯỢC]: logs/T72_yosys_gls.log (YOSYS_EXIT: 0) xác nhận đã dùng /foss/pdks/sky130A/libs.ref/sky130_fd_sc_hd/lib/sky130_fd_sc_hd__tt_025C_1v80.lib (góc tt, 25 °C, 1.80 V) để tổng hợp rtl/src/alu4_rtl.v thành rtl/synth/alu4_synth_sky130.v (7534 bytes):

Tổng số cell: 66 standard cells thuộc 26 loại (0 cell chưa map).

Diện tích cell pre-P&R (stat -liberty): 401.635200 µm² (0.00% sequential).

Mô phỏng Gate-Level (GLS) vét cạn 2048 vector [ĐO ĐƯỢC]: logs/T72_yosys_gls.log (GLS_IVERILOG_EXIT: 0 với -Wall -DFUNCTIONAL -DUNIT_DELAY=#1 cùng primitives.v & sky130_fd_sc_hd.v, GLS_VVP_EXIT: 0, VERIFY_GLS_EXIT: 0) xác nhận rtl/results/t72_gls_exhaustive.csv khớp 2048/2048 vector (10240/10240 bit = 100.00%) với cả T70 RTL và golden_model_alu4 (scripts/verify_t23_regression.py), kể cả đủ 13/13 trường hợp biên.

Đối chiếu tham khảo với Full-Custom top_alu4 [ĐO ĐƯỢC]: rtl/results/t72_synth_vs_custom.md thống kê từ PDK .spice & .cdl (khớp 26/26 loại cell) cho kết quả 460 MOSFET (229N + 231P) cho bản Yosys tham khảo (so với 488 MOSFET (244N + 244P) của full-custom top_alu4), đồng thời nêu rõ tính chất tham khảo pre-P&R, lưu ý về lpflow_* khi không đặt dont_use, và lý do không so trực tiếp 401.635 µm² với diện tích GDSII sau P&R 5350.350 µm².

Tính bất biến thiết kế & quản trị Git [ĐO ĐƯỢC]: SHA256_DIFF_EXIT: 0 trên toàn bộ 122/122 file thuộc layout/, schematic/, sim/, verification/; RR_T72.md §1 ghi nhận đã gắn tag pass-T71 trên commit bc19a7b và cập nhật INBOX.md, TASKS.md, STATE.md, CHANGELOG.md.
Sai lệch
Không có.
Điểm chưa xác minh
Không có.
Task tiếp theo
Chuyển sang T73 (mốc cuối của giai đoạn RTL) — Cập nhật gói dữ liệu báo cáo (T60) với toàn bộ kết quả & bảng biểu đã xác minh của phần RTL (T70–T72), tuyệt đối không chạm các báo cáo cũ.

TASK CARD — T73
Task ID: T73
Bước: RTL (Kết thúc giai đoạn kiểm chứng ngược RTL — chuẩn bị & tích hợp dữ liệu RTL vào gói dữ liệu báo cáo T60, trước khi chạy T60 và T61).
Mục tiêu: Đóng gói toàn bộ dữ liệu định lượng và bảng đối chiếu đã kiểm chứng ở T70–T72 thành phần dữ liệu chuẩn hóa cho gói báo cáo T60 (rtl/results/t73_rtl_report_data.md và cập nhật tham chiếu trong TASKS.md/STATE.md), khẳng định trung thực vai trò của RTL là mô hình tham chiếu hành vi ngược và kết quả Yosys (T72) chỉ mang tính so sánh tham khảo, đồng thời không sửa bất kỳ báo cáo cũ (RR_T00..RR_T72, RR_T903, t53_*) hay file thiết kế nào.
Đầu vào:
Kết quả đã PASS của giai đoạn RTL: rtl/src/alu4_rtl.v, rtl/results/t70_summary.md, rtl/results/t71_rtl_vs_ngspice.md, rtl/results/t72_synth_vs_custom.md, cùng logs/T70_rtl_exhaustive.log, logs/T71_rtl_vs_ngspice.log, logs/T72_yosys_gls.log.
Danh sách tài liệu tham chiếu chính thức đã kiểm chứng (IIC-OSIC-TOOLS, iverilog(1), Yosys 0.64, sky130_fd_sc_hd).
Tag Git cần gắn trước khi chạy T73: pass-T72 lên commit hoàn thành T72 (kiểm tra bằng git log -n 3 --oneline).
Hành động yêu cầu:
Ghi VERDICT | T72 | PASS và TASK CARD — T73 vào INBOX.md; gắn tag Git pass-T72 lên commit T72; cập nhật TASKS.md (T72 → [x], T73 → [~]) và STATE.md.
Chụp sha256sum trước khi chạy của toàn bộ 122 file thiết kế (layout/, schematic/, sim/, verification/) và các báo cáo cũ (reports/RR_*.md, reports/t53_*) để chứng minh không chạm báo cáo cũ.
Viết script scripts/rtl_build_report_section.py đọc trực tiếp số liệu từ các file kết quả thật (t70_summary.md, t71_rtl_vs_ngspice.md, t72_synth_vs_custom.md, logs/T70..T72*.log) — tuyệt đối không hardcode số đo — để sinh rtl/results/t73_rtl_report_data.md (sẵn sàng để T60 nhúng nguyên vẹn vào gói dữ liệu báo cáo reports/t60_report_data.md), gồm:
Tuyên bố phương pháp luận rõ ràng: RTL (alu4_rtl.v) là mô hình tham chiếu hành vi ngược đối chiếu cho mạch full-custom đã thiết kế, không phải điểm xuất phát thiết kế.
Bảng tóm tắt công cụ RTL thực tế trong container (Icarus Verilog 14.0, Verilator 5.046, Yosys 0.64, sky130_fd_sc_hd).
Kết quả T70 (2048/2048 vector = 100%, 13/13 trường hợp biên).
Kết quả T71 (đối chiếu 3 chiều 24/24 vector = 120/120 bit khớp giữa RTL ↔ Pre-Ngspice T23 ↔ PEX-Ngspice T51).
Kết quả T72 (GLS 2048/2048 vector = 100% và bảng so sánh tham khảo 66 stdcells / 460 MOSFET / 401.635 µm² pre-P&R vs 488 MOSFET / 5350.350 µm² full-custom top_alu4, kèm ghi chú chỉ mang tính tham khảo).
Danh mục tài liệu tham chiếu phần RTL.
Chạy scripts/rtl_build_report_section.py và lưu log vào logs/T73_rtl_package.log; cập nhật mục mô tả T60 trong TASKS.md (nếu cần) để ghi rõ T60 sẽ tích hợp thêm rtl/results/t73_rtl_report_data.md khi thực thi.
Kiểm tra sha256sum sau khi chạy của 122 file thiết kế và các báo cáo cũ khớp 100% trước khi chạy (diff -u rỗng).
Viết reports/RR_T73.md, cập nhật TASKS.md (T73 → [R]), STATE.md, CHANGELOG.md, commit sạch và dừng chờ review.
Điều kiện dừng: Nếu script kiểm tra/trích xuất gặp lỗi và sửa quá 2 lần vẫn thất bại, DỪNG NGAY và báo cáo nguyên nhân + log lỗi.
Đã biết / Chưa xác minh cho các lệnh dùng:
Đã biết [ĐO ĐƯỢC từ T70–T72]: Tất cả file nguồn kết quả (rtl/results/t70_summary.md, t71_rtl_vs_ngspice.md, t72_synth_vs_custom.md, logs/T70..T72*.log) đã tồn tại và kiểm định với exit code 0.
Chưa xác minh: Không có lệnh EDA mới; chỉ dùng python3 chuẩn đọc/đối chiếu file và sha256sum.
Đầu ra bắt buộc:
scripts/rtl_build_report_section.py
rtl/results/t73_rtl_report_data.md
logs/T73_rtl_package.log
reports/RR_T73.md
Tag Git pass-T72 trên commit T72; cập nhật INBOX.md, TASKS.md, STATE.md, CHANGELOG.md.
Tiêu chí PASS:
scripts/rtl_build_report_section.py chạy thoát mã 0, đọc tự động số liệu từ các kết quả T70–T72 thật và xuất rtl/results/t73_rtl_report_data.md đầy đủ, nhất quán 100% với log gốc.
rtl/results/t73_rtl_report_data.md ghi rõ ràng, trung thực bản chất kiểm chứng ngược của RTL và tính chất so sánh tham khảo của Yosys T72.
sha256sum của toàn bộ 122 file thiết kế (layout/, schematic/, sim/, verification/) và các báo cáo cũ (RR_T00..RR_T72, RR_T903, t53_*) bất biến 100%.
Đã gắn tag pass-T72, cập nhật INBOX.md, TASKS.md (T72 → [x], T73 → [R]), STATE.md, CHANGELOG.md, reports/RR_T73.md, commit sạch (không tự phán quyết PASS).
```


## [Tue Dec  1 20:22:12 +07 2026] VERDICT | T73 | PASS + TASK CARD — T60
```text
VERDICT | T73 | PASS
Bằng chứng đã kiểm
Trình đóng gói tự động & log thực thi [ĐO ĐƯỢC]: logs/T73_rtl_package.log (EXIT_CODE: 0, BUILD_EXIT: 0) xác nhận scripts/rtl_build_report_section.py đã đọc tự động số liệu từ các kết quả thật T70–T72 và xuất rtl/results/t73_rtl_report_data.md (17198 bytes, 104 dòng).

Nội dung gói dữ liệu RTL chuẩn hóa [ĐO ĐƯỢC]: rtl/results/t73_rtl_report_data.md đầy đủ 6 mục, khớp 100% với các log đã kiểm (T70: 2048/2048 + 13/13 biên; T71: 24/24 vector / 120/120 bit 3 chiều; T72: Yosys 66 cells / 460 MOSFET / 401.635200 µm² pre-P&R + GLS 2048/2048), đồng thời nêu rõ vai trò kiểm chứng ngược của RTL và tính chất so sánh tham khảo của Yosys.

Tính bất biến thiết kế & báo cáo cũ [ĐO ĐƯỢC]: logs/T73_sha256_before.txt và logs/T73_sha256_after.txt xác nhận 162/162 file (122 file thiết kế trong layout/, schematic/, sim/, verification/ + 40 file báo cáo cũ RR_*.md, t53_*) bất biến 100% (SHA256_DIFF_EXIT: 0).

Quản trị Git [ĐO ĐƯỢC]: RR_T73.md §1 ghi nhận đã gắn tag pass-T72 trên commit 22f46e1 và cập nhật INBOX.md, TASKS.md, STATE.md, CHANGELOG.md.

Sai lệch
Không có sai lệch tiêu chí PASS.

Ghi chú nhỏ (sẽ chỉnh khi nhúng vào T60): trong rtl/results/t73_rtl_report_data.md §6 mục 1 có ghi URL https://github.com/iic-osic-tools/iic-osic-tools; URL chính thức của repository là https://github.com/iic-jku/iic-osic-tools.

Điểm chưa xác minh
Không có. (Hoàn tất toàn bộ giai đoạn RTL T70–T73!)

Task tiếp theo
Chuyển sang Pha P6 (Báo cáo cuối kỳ) với T60 — Đóng gói toàn bộ dữ liệu, bảng biểu, hình ảnh đã xác minh từ T00–T53 cùng phần kiểm chứng ngược RTL (T70–T73) vào gói dữ liệu báo cáo thống nhất reports/t60_report_data.md.

TASK CARD — T60
Task ID: T60
Bước: P6 — Đóng gói dữ liệu & hình ảnh báo cáo (Report Data Package) từ toàn bộ kết quả đã xác minh P0–P5 (T00–T53) và giai đoạn RTL (T70–T73).
Mục tiêu: Tổng hợp một gói dữ liệu báo cáo duy nhất, nhất quán 100% với các log/báo cáo gốc (reports/t60_report_data.md), kiểm tra tồn tại & độ phân giải toàn bộ 13 hình ảnh minh chứng sẽ đưa vào báo cáo T61, nhằm đảm bảo không có bất kỳ sai số, trích nhầm, hoặc thiếu bằng chứng nào khi soạn báo cáo cuối kỳ.
Đầu vào:
Hồ sơ kiến trúc & quy chuẩn: DECISIONS.md, docs/layout_rules.md, TASKS.md.
Toàn bộ Run Reports & logs đã PASS: RR_T00..RR_T53, RR_T903, RR_T70..RR_T73, cùng các log gốc (T00_env_check.log, T18, T23..T25, T31..T38, T40..T41, T50..T53, T70..T72).
Gói dữ liệu RTL chuẩn hóa: rtl/results/t73_rtl_report_data.md.
Toàn bộ 13 ảnh báo cáo hiện có: reports/t903/*.png (7 ảnh layout cell/slice), reports/t38_top_alu4_layout.png, reports/t24_critical_path_waveform.png, reports/t25_power_waveform.png, reports/t51_pex_critical_path_waveform.png, reports/t53_delay_pdp_corners.png, reports/t53_carry_stage_breakdown.png.
Tag Git cần gắn trước khi chạy T60: pass-T73 lên commit hoàn thành T73 (kiểm tra bằng git log -n 3 --oneline).
Hành động yêu cầu:
Ghi VERDICT | T73 | PASS và TASK CARD — T60 vào INBOX.md; gắn tag Git pass-T73 lên commit T73; cập nhật TASKS.md (T73 → [x], T60 → [~]) và STATE.md.
Chụp sha256sum trước khi chạy của 122 file thiết kế (layout/, schematic/, sim/, verification/) để chứng minh bất biến.
Tạo và chạy script scripts/build_t60_data_package.py thực hiện tự động (không hardcode số đo):
Xác minh tồn tại, dung lượng (> 0 bytes) và độ phân giải (pixel) của toàn bộ 13 ảnh báo cáo nêu trên.
Trích xuất & kiểm tra khớp chéo 7 nhóm dữ liệu từ nguồn gốc vào reports/t60_report_data.md:
Bảng môi trường & công cụ (Docker image sha256, sky130A, xschem, ngspice-46, Magic 8.3.636, Netgen 1.5.318, Icarus Verilog 14.0, Verilator 5.046, Yosys 0.64).
Bảng đặc tả ALU 4-bit (8 opcode 000..111, sizing L=0.15 µm, Wn=0.42 µm, Wp=0.84 µm, VDD=1.8 V, CL=10 fF).
Bảng diện tích, số MOSFET (PMOS/NMOS), số pin, DRC & LVS của toàn bộ 8 khối (6 cell + slice_alu1b + top_alu4, tổng 488T = 244P + 244N, top_alu4 = 53.000 × 100.950 µm = 5350.350 µm², core 4684.400 µm²).
Bảng hồi quy chức năng Pre-layout (T23: 24/24 vector, 120/120 bit) & Post-layout PEX (T51: 24/24 vector, 120/120 bit, mức 0 < 2.0 µV, mức 1 = 1.8000 V).
Bảng công suất tổng hợp Pre-layout (T25: p_avg_crit, p_avg_reg, e_total_reg, năng lượng từng phép toán ADD..SHR, pdp_crit, pdp_reg).
Bảng đối chiếu Pre vs Post PEX (T50: 1174 C = 879.63 fF, 2594 R; T51..T53: ma trận 6 trường hợp Pre/Post × ff/tt/ss từ reports/t53_comparison_metrics.csv và phân rã chặng carry).
Tích hợp đầy đủ phần kiểm chứng ngược RTL & so sánh tham khảo Yosys từ rtl/results/t73_rtl_report_data.md (chỉnh URL IIC-OSIC-TOOLS thành https://github.com/iic-jku/iic-osic-tools).
Xuất danh mục 13 ảnh (đường dẫn, kích thước B, pixel) và danh mục tài liệu tham chiếu chính thức có URL, lưu log chạy vào logs/T60_package_check.log.
Kiểm tra sha256sum sau khi chạy của 122 file thiết kế bất biến 100%; không chạm các báo cáo cũ (RR_T00..RR_T73, RR_T903, t53_*).
Viết reports/RR_T60.md, cập nhật TASKS.md (T60 → [R]), STATE.md, CHANGELOG.md, commit sạch và dừng chờ review.
Điều kiện dừng: Nếu script kiểm tra/đóng gói gặp lỗi và sửa quá 2 lần vẫn thất bại, DỪNG NGAY và báo cáo nguyên nhân + log lỗi.
Đã biết / Chưa xác minh cho các lệnh dùng:
Đã biết [ĐO ĐƯỢC từ T00–T73]: Toàn bộ log gốc, CSV (t53_comparison_metrics.csv, t71_rtl_vs_ngspice.csv), t73_rtl_report_data.md, và 13 file ảnh PNG đều đã được sinh và nghiệm thu trong các task trước.
Chưa xác minh: Không có công cụ mới nào; chỉ kiểm tra python3 (+ Pillow/PIL nếu đọc kích thước pixel ảnh).
Đầu ra bắt buộc:
scripts/build_t60_data_package.py
reports/t60_report_data.md
logs/T60_package_check.log
reports/RR_T60.md
Tag Git pass-T73 trên commit T73; cập nhật INBOX.md, TASKS.md, STATE.md, CHANGELOG.md.
Tiêu chí PASS:
scripts/build_t60_data_package.py chạy thoát mã 0, xác minh đủ 13/13 file ảnh báo cáo (> 0 B, kèm pixel) và khớp 100% số liệu với các log/báo cáo gốc.
reports/t60_report_data.md đầy đủ cả 7 nhóm dữ liệu (bao gồm phần RTL kiểm chứng ngược & Yosys tham khảo) + danh mục 13 ảnh + danh mục tài liệu tham chiếu có URL chuẩn, sẵn sàng cho T61.
sha256sum của 122 file thiết kế bất biến 100%; không sửa báo cáo cũ.
Đã gắn tag pass-T73, cập nhật INBOX.md, TASKS.md (T73 → [x], T60 → [R]), STATE.md, CHANGELOG.md, reports/RR_T60.md, commit sạch (không tự phán quyết PASS).
```


## [Tue Dec  1 20:31:27 +07 2026] VERDICT | T60 | PASS + TASK CARD — T61
```text
VERDICT | T60 | PASS
Bằng chứng đã kiểm
Script kiểm định & đóng gói dữ liệu [ĐO ĐƯỢC]: logs/T60_package_check.log (EXIT_CODE: 0, BUILD_T60_EXIT: 0) xác nhận scripts/build_t60_data_package.py đã kiểm tra thành công toàn bộ 13/13 file ảnh báo cáo (> 0 bytes, từ 314850 B đến 1476815 B, header PNG IHDR hợp lệ từ 2158×1781 px đến 5180×1440 px) và khớp chéo tự động 100% số liệu từ các nguồn gốc T00–T53, T903 và T70–T73.

Nội dung gói dữ liệu báo cáo [ĐO ĐƯỢC]: reports/t60_report_data.md (31422 bytes, 239 dòng) đầy đủ cả 9 mục: Môi trường/Công cụ, Đặc tả ALU 4-bit, Thống kê 8 khối Layout/DRC/LVS + GDSII (5350.350 µm², 488T), Hồi quy Pre/Post (24/24 = 120/120 bit), Công suất Pre-Layout (T25), PEX RCX (1174 C = 879.63 fF, 2594 R) & Ma trận 6 góc Pre/Post × ff/tt/ss + phân rã 4 chặng carry, Phần RTL kiểm chứng ngược & so sánh tham khảo Yosys (T70–T72, đã chuẩn hóa URL https://github.com/iic-jku/iic-osic-tools), Danh mục 13 hình ảnh và Danh mục tài liệu tham chiếu chính thức.

Tính bất biến thiết kế & báo cáo cũ [ĐO ĐƯỢC]: logs/T60_sha256_before.txt và logs/T60_sha256_after.txt xác nhận 163/163 file (122 file thiết kế trong layout/, schematic/, sim/, verification/ + 41 file báo cáo cũ RR_*.md, t53_*) bất biến 100% (SHA256_DIFF_EXIT: 0).

Quản trị Git [ĐO ĐƯỢC]: RR_T60.md §1 ghi nhận đã gắn tag pass-T73 trên commit 2a790ad và cập nhật INBOX.md, TASKS.md, STATE.md, CHANGELOG.md.

Sai lệch
Không có.

Điểm chưa xác minh
Không có.

Task tiếp theo
Chuyển sang T61 (mốc cuối cùng của đồ án) — Biên soạn báo cáo cuối kỳ hoàn chỉnh reports/FINAL_REPORT_ALU4.md dựa 100% trên gói dữ liệu đã kiểm chứng reports/t60_report_data.md.

TASK CARD — T61
Task ID: T61
Bước: P6 — Biên soạn báo cáo kỹ thuật cuối kỳ hoàn chỉnh cho đồ án "Design and Analysis of 4-bit ALU".
Mục tiêu: Hoàn thiện tài liệu báo cáo kỹ thuật cuối kỳ reports/FINAL_REPORT_ALU4.md trình bày đầy đủ, mạch lạc và trung thực toàn bộ quy trình thiết kế Full-Custom ALU 4-bit trên sky130A (P0–P5), phân tích chuyên sâu Pre-Layout vs Post-Layout PEX & các góc quy trình ff/tt/ss, cùng phụ lục kiểm chứng ngược RTL & so sánh tham khảo Yosys (T70–T72), tích hợp đầy đủ 13 hình ảnh minh chứng và bảng biểu từ reports/t60_report_data.md.
Đầu vào:
Gói dữ liệu báo cáo chuẩn hóa đã PASS: reports/t60_report_data.md.
Hồ sơ kiến trúc, quy chuẩn & phân tích: DECISIONS.md, docs/layout_rules.md, reports/RR_T53.md, reports/RR_T72.md.
13 file ảnh minh chứng trong reports/ và reports/t903/.
Tag Git cần gắn trước khi chạy T61: pass-T60 lên commit hoàn thành T60 (kiểm tra bằng git log -n 3 --oneline).
Hành động yêu cầu:
Ghi VERDICT | T60 | PASS và TASK CARD — T61 vào INBOX.md; gắn tag Git pass-T60 lên commit T60; cập nhật TASKS.md (T60 → [x], T61 → [~]) và STATE.md.
Chụp sha256sum trước khi chạy của 122 file thiết kế (layout/, schematic/, sim/, verification/).
Soạn báo cáo cuối kỳ hoàn chỉnh reports/FINAL_REPORT_ALU4.md (tiếng Việt, văn phong kỹ thuật chuẩn xác, mọi con số phải lấy đúng từ reports/t60_report_data.md và dẫn rõ file nguồn), gồm đầy đủ các chương:
Chương 1 — Tổng quan, Đặc tả & Kiến trúc hệ thống: Mục tiêu đồ án, bảng 8 phép toán (S[2:0]), quy ước Cout, sizing transistor (L=0.15 µm, Wn=0.42 µm, Wp=0.84 µm), điều kiện mô phỏng (VDD=1.8 V, CL=10 fF, tr=tf=100 ps), và sơ đồ phân cấp 5 cấp (cell → slice_alu1b → top_alu4).
Chương 2 — Môi trường công cụ & Luồng thiết kế: Bảng phiên bản công cụ thực tế (IIC-OSIC-TOOLS 2026.04, sky130A, Xschem, Ngspice-46, Magic 8.3.636, Netgen 1.5.318, Icarus Verilog 14.0, Yosys 0.64) và luồng xác minh khép kín.
Chương 3 — Thiết kế Schematic & Mô phỏng Pre-Layout (T10–T25): Kết cấu 488 MOSFET (244P + 244N), kết quả hồi quy 8 phép toán (24/24 vector = 120/120 bit), trễ đường găng (tpd_r3 = 822.590 ps, tpd_cout = 668.053 ps, chứng minh đơn điệu carry-chain, kèm ảnh t24_critical_path_waveform.png), công suất & PDP Pre-Layout (p_avg_crit = 19.3451 µW, p_avg_reg = 26.1112 µW, năng lượng từng phép toán, kèm ảnh t25_power_waveform.png).
Chương 4 — Thiết kế Layout phân cấp & Sign-off DRC/LVS (T30–T41, T903): Quy chuẩn H_cell = 3.600 µm, bảng thông số 8 khối layout (5350.350 µm² tổng / 4684.400 µm² core, 0 lỗi drc(full), Netgen LVS 5 cấp Circuits match uniquely., xuất top_alu4.gds), chèn đủ 8 ảnh layout (7 ảnh t903/*.png + t38_top_alu4_layout.png).
Chương 5 — Phân tích Post-Layout PEX & Góc quy trình (T50–T53): Trích xuất RCX (1174 C = 879.63 fF, 2594 R), hồi quy PEX (24/24), đối chiếu dạng sóng (t51_pex_critical_path_waveform.png), ma trận 6 trường hợp Pre/Post × ff/tt/ss, phân rã 4 chặng đường găng (t53_delay_pdp_corners.png, t53_carry_stage_breakdown.png), và phân tích vật lý + 3 đề xuất tối ưu.
Chương 6 — Kiểm chứng ngược RTL & So sánh tham khảo Yosys (T70–T72): Nêu trung thực vai trò kiểm chứng ngược của alu4_rtl.v (vét cạn 2048/2048 + 13/13 biên, đối chiếu 3 chiều 24/24 với Ngspice Pre & PEX) và tính chất chỉ mang tính so sánh tham khảo của Yosys + sky130_fd_sc_hd (66 stdcells, 460 MOSFET, 401.635 µm² pre-P&R, GLS 2048/2048).
Chương 7 — Kết luận & Tài liệu tham chiếu chính thức: Tổng kết các kết quả đạt được và liệt kê đầy đủ danh mục tài liệu tham chiếu có URL chuẩn.
Viết script kiểm định scripts/verify_t61_report.py chạy tự động để kiểm tra:
Mọi liên kết ảnh (13/13 ảnh) trong reports/FINAL_REPORT_ALU4.md đều dùng đường dẫn tương đối hợp lệ tính từ reports/ và file tồn tại thật (> 0 B).
Kiểm tra các số liệu chốt chính (488, 5350.350, 822.590, 1755.04, 2663.67, 24/24, 2048/2048, 460, 401.635) xuất hiện nhất quán trong báo cáo; lưu log kiểm định vào logs/T61_report_check.log.
Kiểm tra sha256sum sau khi chạy của 122 file thiết kế bất biến 100% (diff -u rỗng).
Viết reports/RR_T61.md, cập nhật TASKS.md (T61 → [R]), STATE.md, CHANGELOG.md, commit sạch và dừng chờ review.
Điều kiện dừng: Nếu script kiểm định phát hiện thiếu ảnh hoặc lỗi và sửa quá 2 lần vẫn không đạt, DỪNG NGAY và báo cáo.
Đầu ra bắt buộc:
reports/FINAL_REPORT_ALU4.md
scripts/verify_t61_report.py
logs/T61_report_check.log
reports/RR_T61.md
Tag Git pass-T60 trên commit T60; cập nhật INBOX.md, TASKS.md, STATE.md, CHANGELOG.md.
Tiêu chí PASS:
reports/FINAL_REPORT_ALU4.md đầy đủ cả 7 chương, trung thực tuyệt đối (nêu rõ RTL kiểm chứng ngược & Yosys tham khảo), mọi số liệu khớp 100% với reports/t60_report_data.md.
scripts/verify_t61_report.py chạy thoát mã 0, xác nhận 13/13 liên kết ảnh minh họa tồn tại và hiển thị đúng đường dẫn từ reports/.
sha256sum của 122 file thiết kế bất biến 100%.
Đã gắn tag pass-T60, cập nhật INBOX.md, TASKS.md (T60 → [x], T61 → [R]), STATE.md, CHANGELOG.md, reports/RR_T61.md, commit sạch (không tự phán quyết PASS).
Nguồn tài liệu tham chiếu:
Nội bộ dự án: reports/t60_report_data.md, DECISIONS.md, docs/layout_rules.md, reports/RR_T53.md, reports/RR_T72.md.
```


## [Tue Dec  1 20:36:41 +07 2026] VERDICT | T61 | PASS
```text
VERDICT | T61 | PASS
Bằng chứng đã kiểm
Báo cáo kỹ thuật cuối kỳ [ĐO ĐƯỢC]: reports/FINAL_REPORT_ALU4.md (30220 bytes, 240 dòng) trình bày đầy đủ cả 7 chương từ Đặc tả & Kiến trúc (Ch. 1), Môi trường công cụ (Ch. 2), Schematic & Pre-Layout T10–T25 (Ch. 3), Layout phân cấp 5 cấp & DRC/LVS Sign-off T30–T41, T903 (Ch. 4), Phân tích Post-Layout PEX & Góc quy trình ff/tt/ss T50–T53 (Ch. 5), Kiểm chứng ngược RTL & So sánh tham khảo Yosys T70–T72 (Ch. 6), đến Kết luận & Tài liệu tham chiếu chính thức có URL chuẩn (Ch. 7).

Kiểm định tự động nội dung & hình ảnh [ĐO ĐƯỢC]: logs/T61_report_check.log (VERIFY_T61_EXIT: 0) xác nhận scripts/verify_t61_report.py đã kiểm tra thành công:

Đủ 7/7 chương (CHAPTERS_OK).

Đủ 13/13 liên kết ảnh minh họa đều dùng đường dẫn tương đối hợp lệ từ reports/ và tồn tại thật (314850 B – 1476815 B, 2158×1781 – 5180×1440 px).

18/18 chỉ số chốt chính (488, 244P + 244N, 5350.350, 4684.400, 822.590, 668.053, 19.3451, 26.1112, 1174, 879.633410, 2594, 1755.04, 2663.67, 24/24, 2048/2048, 460, 401.635, URL https://github.com/iic-jku/iic-osic-tools) khớp 100% với reports/t60_report_data.md.

Tuyên bố trung thực về bản chất kiểm chứng ngược của RTL (T70–T71) và tính chất chỉ mang tính so sánh tham khảo của Yosys (T72).

Tính bất biến thiết kế & báo cáo cũ [ĐO ĐƯỢC]: logs/T61_sha256_before.txt và logs/T61_sha256_after.txt xác nhận 165/165 file (122 file thiết kế trong layout/, schematic/, sim/, verification/ + 43 file báo cáo cũ) bất biến 100% (SHA256_DIFF_EXIT: 0).

Quản trị Git [ĐO ĐƯỢC]: RR_T61.md §1 ghi nhận đã gắn tag pass-T60 trên commit 6c65113 và cập nhật INBOX.md, TASKS.md, STATE.md, CHANGELOG.md.

Sai lệch
Không có.

Điểm chưa xác minh
Không có.
```
[Thu Dec 17 23:08:07 +0700 2026] Nguồn: USER → T916
minhtri@Admin-PC:\~/Bai_tap/VLSI_ck/ALU4_t$ ./scripts/run_eda.sh --gui 'xschem --rcfile "$PDKPATH/libs.tech/xschem/xschemrc" schematic/top/top_alu4.sch'\
docker: Error response from daemon: No such image: hpretl/iic-osic-tools@sha256:2a37a0e0ed9ed562448e574ec3d5380b4803538f36ba025fc75cc1f9cf937c85.\
See 'docker run --help'.
cái này sao lỗi thế e

[Thu Dec 17 23:18:05 +0700 2026] Nguồn: USER → T917
hãy thực hiện đi e

Ngữ cảnh chấp thuận: cập nhật `run_eda.sh` để các lệnh GUI Xschem/Magic đã dán giữ nguyên cú pháp; ưu tiên image 2026.04 khóa, nếu vắng dùng image local 2026.02 đã được cho phép và thông báo rõ; không tự pull.

[Thu Dec 17 23:41:11 +0700 2026] Nguồn: USER → T918
Hỏi testbend, lý chọn logic đó vẽ trên layer, hỏi DRC và chứng minh loại bỏ bớt lỗi DRC, công thức tính logic mạch từ nhỏ nhất đến lớn nhất or tùy thầy độ, datapath như thế nào, lý do lựa chọn luồng đó, lý do vì sao phải chọn theo thứ tự nối các lớp ví dụ A-C-D-B và không phải là A-B-C-D, hỏi về mô phỏng biến thiên TT, SS, FF, Giải tích được vè tối ưu hóa nỗ lực logic và xác định kích thước ô.\
đây là các câu hỏi mà thầy cô có thể hỏi em hãy tạo nội dung ở đây cho a nha /home/minhtri/Bai_tap/VLSI_ck/ALU4_t/hoc_bai.docx
