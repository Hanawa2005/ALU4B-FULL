#!/usr/bin/env bash
set -euo pipefail

mkdir -p logs
LOG="logs/T37_slice_alu1b.log"
exec > >(tee "$LOG") 2>&1

echo "=============================================================================="
echo "TASK T37: SINH LAYOUT VA XAC MINH DRC/LVS CHO SLICE_ALU1B"
echo "Thoi gian bat dau: $(date)"
echo "Host / Moi truong: $(uname -a)"
echo "PDKPATH: ${PDKPATH:-/foss/pdks/sky130A}"
echo "=============================================================================="

echo "--> [0/3] Trich xuat quy tac DRC via3 va met4 tu sky130A.tech..."
sed -n "4698,4733p" "${PDKPATH:-/foss/pdks/sky130A}/libs.tech/magic/sky130A.tech"

echo "--> [1/3] Tao scripts/gen_slice_alu1b.tcl va sinh layout slice_alu1b..."
python3 scripts/build_slice_alu1b.py
magic -dnull -noconsole -rcfile "${PDKPATH:-/foss/pdks/sky130A}/libs.tech/magic/sky130A.magicrc" scripts/gen_slice_alu1b.tcl < /dev/null
GEN_EXIT=$?
echo "GEN_EXIT: $GEN_EXIT"

echo "--> [2/3] Chay xac minh DRC (drc(full)) va LVS (Netgen batch)..."
set +e
./scripts/run_drc_lvs.sh slice_alu1b
VERIFY_EXIT=$?
set -e
echo "VERIFY_EXIT: $VERIFY_EXIT"

echo "--> [3/3] Kiem tra cac file ket qua va don dep..."
echo "Kiem tra file layout:"
ls -la layout/slice/slice_alu1b.mag
echo "Kiem tra file DRC report:"
cat verification/drc/slice_alu1b_drc.rpt
echo "Kiem tra file SPICE layout extracted:"
cat verification/lvs/slice_alu1b_lay.spice
echo "Kiem tra ket qua LVS report (Netgen summary):"
grep -A 45 "Subcircuit summary:" verification/lvs/slice_alu1b_lvs.rpt || true
grep -A 10 "Final result:" verification/lvs/slice_alu1b_lvs.rpt || true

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
exit $VERIFY_EXIT
