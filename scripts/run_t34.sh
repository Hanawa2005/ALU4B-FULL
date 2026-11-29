#!/usr/bin/env bash
set -euo pipefail

mkdir -p logs
LOG="logs/T34_cell_xor2.log"
exec > >(tee "$LOG") 2>&1

echo "=============================================================================="
echo "TASK T34: SINH LAYOUT VA XAC MINH DRC/LVS CHO CELL_XOR2"
echo "Thoi gian bat dau: $(date)"
echo "Host / Moi truong: $(uname -a)"
echo "PDKPATH: ${PDKPATH:-/foss/pdks/sky130A}"
echo "=============================================================================="

echo "--> [1/3] Sinh layout cell_xor2 tu scripts/gen_cell_xor2.tcl..."
magic -dnull -noconsole -rcfile "${PDKPATH:-/foss/pdks/sky130A}/libs.tech/magic/sky130A.magicrc" scripts/gen_cell_xor2.tcl < /dev/null
GEN_EXIT=$?
echo "GEN_EXIT: $GEN_EXIT"

echo "--> [2/3] Chay xac minh DRC (drc(full)) va LVS (Netgen batch)..."
set +e
./scripts/run_drc_lvs.sh cell_xor2
VERIFY_EXIT=$?
set -e
echo "VERIFY_EXIT: $VERIFY_EXIT"

echo "--> [3/3] Kiem tra cac file ket qua va don dep..."
echo "Kiem tra file layout:"
ls -la layout/cell/cell_xor2.mag
echo "Kiem tra file DRC report:"
cat verification/drc/cell_xor2_drc.rpt
echo "Kiem tra file SPICE layout extracted:"
head -n 20 verification/lvs/cell_xor2_lay.spice
echo "Kiem tra ket qua LVS report (Netgen summary):"
grep -A 25 "Subcircuit summary:" verification/lvs/cell_xor2_lvs.rpt
grep -A 10 "Final result:" verification/lvs/cell_xor2_lvs.rpt

EXT_FILES=$(find . -name "*.ext")
if [ -n "$EXT_FILES" ]; then
    echo "CANH BAO: Phat hien file .ext chua duoc don sach:"
    echo "$EXT_FILES"
else
    echo "CLEAN: No temporary .ext files found."
fi

echo "=============================================================================="
echo "Thoi gian ket thuc: $(date)"
if [ $GEN_EXIT -eq 0 ] && [ $VERIFY_EXIT -eq 0 ]; then
    echo "OVERALL VERDICT: PASS"
else
    echo "OVERALL VERDICT: FAIL"
fi
echo "=============================================================================="
