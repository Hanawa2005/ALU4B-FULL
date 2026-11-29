#!/usr/bin/env bash
# ==============================================================================
# scripts/run_drc_lvs.sh
# 
# Script tự động hóa kiểm tra DRC (Magic batch) & LVS (Netgen batch)
# cho dự án VLSI 4-bit ALU (SkyWater SKY130A).
#
# Sử dụng:
#   ./scripts/run_drc_lvs.sh <cell_name> [options]
#   ./scripts/run_eda.sh './scripts/run_drc_lvs.sh <cell_name> [options]'
#
# Tùy chọn:
#   --mag <path>    Đường dẫn tường minh tới file layout .mag
#   --sch <path>    Đường dẫn tường minh tới file netlist schematic LVS .spice
#   --drc-only      Chỉ chạy kiểm tra DRC
#   --lvs-only      Chỉ chạy kiểm tra LVS
#   --help          Hiển thị hướng dẫn sử dụng
#
# Tiêu chí PASS (Exit code 0):
#   - DRC: 0 lỗi (drc style drc(full))
#   - LVS: Netgen báo cáo "Circuits match uniquely."
# ==============================================================================

set -euo pipefail

# Nếu đang chạy trên host (chưa vào trong Docker container), tự động bọc qua run_eda.sh
if [ ! -d "/foss/pdks/sky130A" ]; then
    if [ -f "./scripts/run_eda.sh" ]; then
        exec ./scripts/run_eda.sh "$0" "$@"
    else
        echo "LỖI: Không tìm thấy /foss/pdks/sky130A và không có ./scripts/run_eda.sh trên host!" >&2
        exit 1
    fi
fi

# Thiết lập đường dẫn PDK trong container
PDKPATH="${PDKPATH:-/foss/pdks/sky130A}"
MAGICRC="${PDKPATH}/libs.tech/magic/sky130A.magicrc"
NETGEN_SETUP="${PDKPATH}/libs.tech/netgen/sky130A_setup.tcl"

show_help() {
    cat << EOF
Cú pháp: $0 <cell_name> [options]

Tham số bắt buộc:
  cell_name       Tên khối cần kiểm tra (ví dụ: cell_inv, cell_nand2, slice_alu1b, top_alu4)

Tùy chọn:
  --mag <file>       Chỉ định file layout .mag (mặc định: tự tìm trong layout/cell, layout/slice, layout/top)
  --sch <file>       Chỉ định file schematic LVS .spice (mặc định: verification/lvs/<cell>_sch.spice)
  --sch-cell <name>  Chỉ định tên subcircuit trong schematic (mặc định: giống cell_name)
  --drc-only         Chỉ thực hiện DRC, bỏ qua LVS
  --lvs-only         Chỉ thực hiện LVS, bỏ qua DRC
  --help             Hiển thị thông tin này

Đầu ra:
  verification/drc/<cell>_drc.rpt
  verification/lvs/<cell>_lay.spice
  verification/lvs/<cell>_lvs.rpt
EOF
}

if [ $# -lt 1 ]; then
    show_help
    exit 1
fi

CELL=""
MAG_FILE=""
SCH_FILE=""
SCH_CELL=""
RUN_DRC=1
RUN_LVS=1

while [ $# -gt 0 ]; do
    case "$1" in
        --help|-h)
            show_help
            exit 0
            ;;
        --mag)
            MAG_FILE="$2"
            shift 2
            ;;
        --sch)
            SCH_FILE="$2"
            shift 2
            ;;
        --sch-cell)
            SCH_CELL="$2"
            shift 2
            ;;
        --drc-only)
            RUN_LVS=0
            shift
            ;;
        --lvs-only)
            RUN_DRC=0
            shift
            ;;
        -*)
            echo "LỖI: Tùy chọn không hợp lệ: $1" >&2
            show_help
            exit 1
            ;;
        *)
            if [ -z "$CELL" ]; then
                CELL="$1"
            else
                echo "LỖI: Thừa đối số: $1" >&2
                exit 1
            fi
            shift
            ;;
    esac
done

if [ -z "$CELL" ]; then
    echo "LỖI: Chưa chỉ định cell_name!" >&2
    exit 1
fi

# Tự động gán SCH_CELL = CELL nếu chưa chỉ định
SCH_CELL="${SCH_CELL:-$CELL}"

# Tự động tìm file .mag nếu chưa chỉ định
if [ -z "$MAG_FILE" ]; then
    if [ -f "layout/cell/${CELL}.mag" ]; then
        MAG_FILE="layout/cell/${CELL}.mag"
    elif [ -f "layout/slice/${CELL}.mag" ]; then
        MAG_FILE="layout/slice/${CELL}.mag"
    elif [ -f "layout/top/${CELL}.mag" ]; then
        MAG_FILE="layout/top/${CELL}.mag"
    elif [ -f "${CELL}.mag" ]; then
        MAG_FILE="${CELL}.mag"
    else
        echo "LỖI: Không tìm thấy file layout cho cell '${CELL}'!" >&2
        echo "Đã tìm: layout/cell/${CELL}.mag, layout/slice/${CELL}.mag, layout/top/${CELL}.mag" >&2
        exit 1
    fi
fi

if [ ! -f "$MAG_FILE" ]; then
    echo "LỖI: File layout '$MAG_FILE' không tồn tại!" >&2
    exit 1
fi

# Tự động tìm file schematic LVS .spice nếu chưa chỉ định
if [ $RUN_LVS -eq 1 ] && [ -z "$SCH_FILE" ]; then
    if [ -f "verification/lvs/${CELL}_sch.spice" ]; then
        SCH_FILE="verification/lvs/${CELL}_sch.spice"
    elif [ -f "sim/pre_layout/${CELL}.spice" ]; then
        SCH_FILE="sim/pre_layout/${CELL}.spice"
    else
        echo "LỖI: Không tìm thấy netlist schematic LVS cho cell '${CELL}'!" >&2
        echo "Đã tìm: verification/lvs/${CELL}_sch.spice, sim/pre_layout/${CELL}.spice" >&2
        exit 1
    fi
fi

# Tạo các thư mục lưu trữ kết quả
mkdir -p verification/drc verification/lvs logs

DRC_RPT="verification/drc/${CELL}_drc.rpt"
LAY_SPICE="verification/lvs/${CELL}_lay.spice"
LVS_RPT="verification/lvs/${CELL}_lvs.rpt"
TMP_DIR=$(mktemp -d "/tmp/drc_lvs_${CELL}_XXXXXX")

MAG_DIR=$(dirname "$MAG_FILE")

cleanup() {
    rm -rf "$TMP_DIR"
    # Dọn dẹp file trích xuất tạm thời của Magic để tránh rác workspace (cả cell cha lẫn subcell)
    rm -f "${CELL}.ext" "${CELL}.spice" "${MAG_DIR}/${CELL}.ext" "${MAG_DIR}/${CELL}.spice"
    rm -f ./*.ext layout/cell/*.ext layout/slice/*.ext layout/top/*.ext
}
trap cleanup EXIT

echo "=============================================================================="
echo "BẮT ĐẦU XÁC MINH LAYOUT: ${CELL}"
echo "Thời gian: $(date)"
echo "File layout: ${MAG_FILE}"
[ $RUN_LVS -eq 1 ] && echo "File schematic LVS: ${SCH_FILE}"
echo "=============================================================================="

DRC_STATUS="SKIPPED"
DRC_ERR_COUNT=0

# ------------------------------------------------------------------------------
# 1. KIỂM TRA DRC (MAGIC BATCH)
# ------------------------------------------------------------------------------
if [ $RUN_DRC -eq 1 ]; then
    echo "--> [1/2] Đang chạy Magic DRC (drc(full))..."
    MAGIC_DRC_TCL="${TMP_DIR}/run_drc.tcl"
    MAG_DIR=$(dirname "$MAG_FILE")
    cat << EOF > "$MAGIC_DRC_TCL"
addpath "${MAG_DIR}"
addpath layout/cell
addpath layout/slice
addpath layout/top
load "${CELL}"
select top cell
box

# Thiết lập chế độ DRC đầy đủ
drc style drc(full)
drc check
drc catchup
drc count total

# Nếu có lỗi, ghi rõ lý do
puts "___DRC_VIOLATION_DETAILS___:"
drc why
quit -noprompt
EOF

    MAGIC_DRC_OUT="${TMP_DIR}/magic_drc.out"
    magic -dnull -noconsole -rcfile "$MAGICRC" "$MAGIC_DRC_TCL" < /dev/null > "$MAGIC_DRC_OUT" 2>&1 || true

    # Trích xuất số lỗi DRC từ dòng "Total DRC errors found: <N>"
    RAW_ERR_LINE=$(grep "Total DRC errors found:" "$MAGIC_DRC_OUT" | tail -n 1 || true)
    if [ -n "$RAW_ERR_LINE" ]; then
        DRC_ERR_COUNT=$(echo "$RAW_ERR_LINE" | sed 's/.*Total DRC errors found:[[:space:]]*//' | tr -d ' \r\n')
    else
        DRC_ERR_COUNT=-1
    fi

    # Lưu báo cáo DRC
    cat << EOF > "$DRC_RPT"
==============================================================================
BÁO CÁO DRC: ${CELL}
File layout: ${MAG_FILE}
Thời gian kiểm tra: $(date)
PDK: ${PDKPATH}
DRC Style: drc(full)
==============================================================================
TỔNG SỐ LỖI DRC: ${DRC_ERR_COUNT}

EOF

    if [ "$DRC_ERR_COUNT" -eq 0 ]; then
        DRC_STATUS="PASS"
        echo "DRC RESULT: CLEAN (0 errors)" >> "$DRC_RPT"
        echo "    [DRC] PASS: 0 lỗi DRC!"
    else
        DRC_STATUS="FAIL"
        echo "DRC RESULT: VIOLATIONS FOUND (${DRC_ERR_COUNT} errors)" >> "$DRC_RPT"
        echo "CHI TIẾT LỖI TỪ MAGIC:" >> "$DRC_RPT"
        grep -A 100 "___DRC_VIOLATION_DETAILS___:" "$MAGIC_DRC_OUT" >> "$DRC_RPT" || true
        echo "    [DRC] FAIL: Tìm thấy ${DRC_ERR_COUNT} lỗi DRC! Chi tiết ghi tại: ${DRC_RPT}"
    fi
fi

# ------------------------------------------------------------------------------
# 2. TRÍCH XUẤT LAYOUT SPICE & CHẠY LVS (NETGEN BATCH)
# ------------------------------------------------------------------------------
LVS_STATUS="SKIPPED"
MATCH_STATUS="NO"

if [ $RUN_LVS -eq 1 ]; then
    echo "--> [2/2] Đang trích xuất SPICE và so sánh LVS (Netgen)..."
    
    # Bước 2a: Trích xuất layout sang SPICE bằng Magic
    MAGIC_EXT_TCL="${TMP_DIR}/run_ext.tcl"
    MAG_DIR=$(dirname "$MAG_FILE")
    cat << EOF > "$MAGIC_EXT_TCL"
addpath "${MAG_DIR}"
addpath layout/cell
addpath layout/slice
addpath layout/top
load "${CELL}"
select top cell
box

# Trích xuất netlist phục vụ LVS
extract all
ext2spice lvs
ext2spice -o "${LAY_SPICE}"
quit -noprompt
EOF

    MAGIC_EXT_OUT="${TMP_DIR}/magic_ext.out"
    magic -dnull -noconsole -rcfile "$MAGICRC" "$MAGIC_EXT_TCL" < /dev/null > "$MAGIC_EXT_OUT" 2>&1 || true

    if [ ! -s "$LAY_SPICE" ]; then
        echo "    [LVS] LỖI: Magic không trích xuất được file netlist '$LAY_SPICE'!" >&2
        cat "$MAGIC_EXT_OUT" >&2
        exit 1
    fi
    echo "    Đã trích xuất layout SPICE: ${LAY_SPICE} ($(wc -c < "$LAY_SPICE") bytes)"

    # Bước 2b: Chạy Netgen batch LVS
    NETGEN_OUT="${TMP_DIR}/netgen.out"
    set +e
    netgen -batch lvs \
        "${LAY_SPICE} ${CELL}" \
        "${SCH_FILE} ${SCH_CELL}" \
        "${NETGEN_SETUP}" \
        "${LVS_RPT}" > "$NETGEN_OUT" 2>&1
    NETGEN_EXIT=$?
    set -e

    # Kiểm tra kết quả trong file báo cáo Netgen LVS
    if [ -f "$LVS_RPT" ] && grep -q "Circuits match uniquely\." "$LVS_RPT"; then
        LVS_STATUS="PASS"
        MATCH_STATUS="YES"
        echo "    [LVS] PASS: Circuits match uniquely! Báo cáo: ${LVS_RPT}"
    else
        LVS_STATUS="FAIL"
        MATCH_STATUS="NO"
        echo "    [LVS] FAIL: Netlists do not match! Chi tiết xem tại: ${LVS_RPT}"
    fi
fi

# ------------------------------------------------------------------------------
# 3. TỔNG HỢP KẾT QUẢ & VERDICT
# ------------------------------------------------------------------------------
echo "=============================================================================="
echo "KẾT QUẢ TỔNG HỢP: ${CELL}"
echo "  - DRC (${DRC_STATUS}): ${DRC_ERR_COUNT} errors  -> ${DRC_RPT}"
if [ $RUN_LVS -eq 1 ]; then
    echo "  - LVS (${LVS_STATUS}): Circuits match uniquely = ${MATCH_STATUS}  -> ${LVS_RPT}"
fi
echo "=============================================================================="

if [ "$DRC_STATUS" != "FAIL" ] && [ "$LVS_STATUS" != "FAIL" ]; then
    echo "OVERALL VERDICT: PASS"
    exit 0
else
    echo "OVERALL VERDICT: FAIL"
    exit 1
fi
