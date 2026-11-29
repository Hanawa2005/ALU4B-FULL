# ==============================================================================
# scripts/gen_cell_xor2.tcl
#
# Script Magic Tcl sinh layout phân cấp cho cell_xor2 (SKY130A)
#
# Kiến trúc:
#   - Ghép 4 instance cell_nand2 liền kề (abutment) trên 1 hàng chuẩn H_cell = 3.600 um:
#     * X1 (inst 0): X = 0.000 um (A, B -> net1)
#     * X2 (inst 1): X = 3.000 um (A, net1 -> net2)
#     * X3 (inst 2): X = 6.000 um (net1, B -> net3)
#     * X4 (inst 3): X = 9.000 um (net2, net3 -> Y)
#   - Kích thước cell tổng thể: W_cell = 12.000 um x H_cell = 3.600 um.
#   - Ray GND (Y=[0.000, 0.480] um), VDD (Y=[3.120, 3.600] um) và N-well (Y=[1.450, 3.600] um)
#     liền mạch suốt X in [0.000, 12.000] um.
#   - Đi dây liên kết nội bộ:
#     * Vertical stubs trên metal1 từ các pad pin của cell_nand2.
#     * Via1 (0.260 x 0.260 um) chuyển tiếp lên metal2.
#     * Horizontal tracks trên metal2 trong khoảng Y in [0.600, 3.000] um:
#       + Track 1: Net B   (Y in [2.620, 2.940] um, center Y = 2.780 um)
#       + Track 2: Net net1(Y in [2.140, 2.460] um, center Y = 2.300 um)
#       + Track 3: Net net2(Y in [1.660, 1.980] um, center Y = 1.820 um)
#       + Track 4: Net A   (Y in [0.700, 1.020] um, center Y = 0.860 um, X in [2.440, 5.760])
#       + Track 5: Net net3(Y in [0.700, 1.020] um, center Y = 0.860 um, X in [7.700, 10.220])
#   - 5 Port cấp cell_xor2:
#     * GND:  metal1, Y=[0.000, 0.480], X=[0.000, 12.000], inout, ground
#     * VDD:  metal1, Y=[3.120, 3.600], X=[0.000, 12.000], inout, power
#     * A:    metal2, Y=[0.700, 1.020], X=[2.440, 5.760], input, signal
#     * B:    metal2, Y=[2.620, 2.940], X=[0.905, 7.225], input, signal
#     * Y:    metal1, Y=[1.110, 1.500], X=[10.500, 11.245], output, signal
#
# Sử dụng:
#   ./scripts/run_eda.sh 'magic -dnull -noconsole -rcfile "$PDKPATH/libs.tech/magic/sky130A.magicrc" scripts/gen_cell_xor2.tcl < /dev/null'
# ==============================================================================

drc off
file delete -force layout/cell/cell_xor2.mag
addpath layout/cell
load cell_xor2
select top cell
erase

# ------------------------------------------------------------------------------
# 1. Đặt 4 instance cell_nand2 (abutment liên tục)
# ------------------------------------------------------------------------------
box 0.000um 0.000um 0.000um 0.000um
getcell cell_nand2
box 3.000um 0.000um 3.000um 0.000um
getcell cell_nand2
box 6.000um 0.000um 6.000um 0.000um
getcell cell_nand2
box 9.000um 0.000um 9.000um 0.000um
getcell cell_nand2

# ------------------------------------------------------------------------------
# 2. Đi dây liên kết nội bộ (metal1 stubs + via1 + metal2 tracks)
# ------------------------------------------------------------------------------

# --- Track 1: Net B (Y in [2.620, 2.940] um, center Y = 2.780 um) ---
# Stub B0 (từ Inst 0 Pin B pad X=[0.880, 1.250], Y=[1.175, 1.525])
box 0.905um 1.400um 1.225um 2.940um
paint metal1
box 0.935um 2.650um 1.195um 2.910um
paint via1

# Stub B2 (từ Inst 2 Pin B pad X=[6.880, 7.250], Y=[1.175, 1.525])
box 6.905um 1.400um 7.225um 2.940um
paint metal1
box 6.935um 2.650um 7.195um 2.910um
paint via1

# Metal2 Track B
box 0.905um 2.620um 7.225um 2.940um
paint metal2
label B center metal2
port make
port class input
port use signal

# --- Track 2: Net net1 (Y in [2.140, 2.460] um, center Y = 2.300 um) ---
# Stub Y0 (từ Inst 0 Pin Y strap X=[1.500, 2.245], Y=[1.110, 1.500])
box 1.710um 1.400um 2.030um 2.460um
paint metal1
box 1.740um 2.170um 2.000um 2.430um
paint via1

# Stub B1 (từ Inst 1 Pin B pad X=[3.880, 4.250], Y=[1.175, 1.525])
box 3.905um 1.400um 4.225um 2.460um
paint metal1
box 3.935um 2.170um 4.195um 2.430um
paint via1

# Stub A2 (từ Inst 2 Pin A pad X=[8.420, 8.770], Y=[1.175, 1.525])
box 8.435um 1.400um 8.755um 2.460um
paint metal1
box 8.465um 2.170um 8.725um 2.430um
paint via1

# Metal2 Track net1
box 1.710um 2.140um 8.755um 2.460um
paint metal2

# --- Track 3: Net net2 (Y in [1.660, 1.980] um, center Y = 1.820 um) ---
# Stub Y1 (từ Inst 1 Pin Y strap X=[4.500, 5.245], Y=[1.110, 1.500])
box 4.710um 1.400um 5.030um 1.980um
paint metal1
box 4.740um 1.690um 5.000um 1.950um
paint via1

# Stub A3 (từ Inst 3 Pin A pad X=[11.420, 11.770], Y=[1.175, 1.525])
box 11.435um 1.400um 11.755um 1.980um
paint metal1
box 11.465um 1.690um 11.725um 1.950um
paint via1

# Metal2 Track net2
box 4.710um 1.660um 11.755um 1.980um
paint metal2

# --- Lower Track: Net A & Net net3 (Y in [0.700, 1.020] um, center Y = 0.860 um) ---
# Stub A0 (từ Inst 0 Pin A pad X=[2.420, 2.770], Y=[1.175, 1.525])
box 2.440um 0.700um 2.760um 1.250um
paint metal1
box 2.470um 0.730um 2.730um 0.990um
paint via1

# Stub A1 (từ Inst 1 Pin A pad X=[5.420, 5.770], Y=[1.175, 1.525])
box 5.440um 0.700um 5.760um 1.250um
paint metal1
box 5.470um 0.730um 5.730um 0.990um
paint via1

# Metal2 Track A
box 2.440um 0.700um 5.760um 1.020um
paint metal2
label A center metal2
port make
port class input
port use signal

# Stub Y2 (từ Inst 2 Pin Y strap X=[7.500, 8.245], Y=[1.110, 1.500])
box 7.700um 0.700um 8.020um 1.250um
paint metal1
box 7.730um 0.730um 7.990um 0.990um
paint via1

# Stub B3 (từ Inst 3 Pin B pad X=[9.880, 10.250], Y=[1.175, 1.525])
box 9.900um 0.700um 10.220um 1.250um
paint metal1
box 9.930um 0.730um 10.190um 0.990um
paint via1

# Metal2 Track net3
box 7.700um 0.700um 10.220um 1.020um
paint metal2

# ------------------------------------------------------------------------------
# 3. Port Y, GND, VDD ở cấp top cell_xor2
# ------------------------------------------------------------------------------
# Port Y (trên Pin Y strap của Inst 3 X=[10.500, 11.245], Y=[1.110, 1.500])
box 10.500um 1.110um 11.245um 1.500um
paint metal1
label Y center metal1
port make
port class output
port use signal

# Ray nguồn GND liên tục suốt X = [0.000, 12.000] um
box 0.000um 0.000um 12.000um 0.480um
paint metal1
label GND center metal1
port make
port class inout
port use ground

# Ray nguồn VDD liên tục suốt X = [0.000, 12.000] um
box 0.000um 3.120um 12.000um 3.600um
paint metal1
label VDD center metal1
port make
port class inout
port use power

# ------------------------------------------------------------------------------
# 4. Lưu cell & Kiểm tra DRC
# ------------------------------------------------------------------------------
file mkdir layout/cell
save layout/cell/cell_xor2

drc on
drc check
drc catchup
set drc_err [drc list count total]
puts "=============================================================================="
puts "GEN_CELL_XOR2 HOÀN TẤT: layout/cell/cell_xor2.mag"
puts "DRC Errors Found: $drc_err"
puts "=============================================================================="

quit -noprompt
