#!/usr/bin/env bash
# ==============================================================================
# scripts/extract_pex.sh
#
# Trich xuat netlist ky sinh day du R+C (RCX/PEX) cho top_alu4 bang Magic >= 8.3.597.
# Nguon tham chieu: https://opencircuitdesign.com/magic/howto.html
# Quy trinh:
#   - Khong luu / khong sua bat ky file .mag nao (bo qua drc, locking, crashbackups).
#   - Flatten trong bo nho (flatten myflat -> rename top_alu4).
#   - extract do unique + extract do resistance + extresist simplify off
#     + extresist threshold 10000 + extract all vao thu muc tam extfiles_pex/.
#     (extresist simplify off giu nguyen cac port GND, VDD, S0, S1, S2 ket noi
#      truc tiep vao mang RC thay bi xoa boi killnode khi rut gon cay tro.)
#   - ext2spice lvs + cthresh 0.1 + extresist on -> sim/post_layout/top_alu4_pex.spice.
#   - Don sach hoan toan thu muc tam extfiles_pex/.
# ==============================================================================

set -euo pipefail

if [ ! -d "/foss/pdks/sky130A" ]; then
    if [ -f "./scripts/run_eda.sh" ]; then
        exec ./scripts/run_eda.sh "$0" "$@"
    else
        echo "LOI: Khong tim thay /foss/pdks/sky130A va khong co ./scripts/run_eda.sh!" >&2
        exit 1
    fi
fi

PDKPATH="${PDKPATH:-/foss/pdks/sky130A}"
MAGICRC="${PDKPATH}/libs.tech/magic/sky130A.magicrc"
EXT_DIR="extfiles_pex"
OUT_SPICE="sim/post_layout/top_alu4_pex.spice"

mkdir -p "$(dirname "$OUT_SPICE")"
rm -rf "$EXT_DIR"
mkdir -p "$EXT_DIR"

magic -dnull -noconsole -rcfile "$MAGICRC" << EOF
drc off
locking disable
crashbackups stop
box 0 0 0 0
addpath layout/cell
addpath layout/slice
addpath layout/top
load top_alu4
select top cell
flatten myflat
load myflat
cellname delete top_alu4
cellname rename myflat top_alu4
select top cell
extract path $EXT_DIR
extract do unique
extract do resistance
extresist simplify off
extresist threshold 10000
extract all
ext2spice lvs
ext2spice cthresh 0.1
ext2spice extresist on
ext2spice -p $EXT_DIR -o $OUT_SPICE
quit -noprompt
EOF

rm -rf "$EXT_DIR"
echo "=== PEX EXTRACTION HOAN TAT: $OUT_SPICE ==="
ls -la "$OUT_SPICE"
