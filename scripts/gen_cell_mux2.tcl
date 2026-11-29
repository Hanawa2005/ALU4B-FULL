# scripts/gen_cell_mux2.tcl
# Script Tcl sinh layout leaf cell cell_mux2 (Transmission Gate MUX 2:1, 4 MOSFET)
# Chuẩn SKY130A, H_cell = 3.600 um, W_cell = 4.900 um
# Tuân thủ tuyệt đối docs/layout_rules.md và schematic verification/lvs/cell_mux2_sch.spice

tech load $env(PDKPATH)/libs.tech/magic/sky130A.tech
scalegrid 1 2
drc euclidean on

cellname create cell_mux2
box 0um 0um 0um 0um

# ------------------------------------------------------------------------------
# 1. Đường ray nguồn GND & VDD (metal1)
# ------------------------------------------------------------------------------
# Ray GND: Y = [0.000, 0.480] um, rộng suốt cell X = [0.000, 4.900] um
box 0.000um 0.000um 4.900um 0.480um
paint metal1
label GND center metal1
port make
port class inout
port use ground

# Ray VDD: Y = [3.120, 3.600] um, rộng suốt cell X = [0.000, 4.900] um
box 0.000um 3.120um 4.900um 3.600um
paint metal1
label VDD center metal1
port make
port class inout
port use power

# ------------------------------------------------------------------------------
# 2. Vùng giếng N-well (nwell)
# ------------------------------------------------------------------------------
# N-well: Y = [1.450, 3.600] um, phủ toàn bộ nửa trên của cell
box 0.000um 1.450um 4.900um 3.600um
paint nwell

# ------------------------------------------------------------------------------
# 3. Substrate tap (P-tap) nối GND & Well tap (N-tap) nối VDD
# ------------------------------------------------------------------------------
# P-tap: X = [0.200, 0.700] um, Y = [0.100, 0.380] um
box 0.200um 0.100um 0.700um 0.380um
paint ptap
box 0.380um 0.155um 0.550um 0.325um
paint psc
box 0.300um 0.155um 0.630um 0.325um
paint locali
box 0.380um 0.155um 0.550um 0.325um
paint mcon

# N-tap: X = [0.200, 0.700] um, Y = [2.900, 3.180] um
box 0.200um 2.900um 0.700um 3.180um
paint ntap
box 0.380um 2.955um 0.550um 3.125um
paint nsc
box 0.300um 2.955um 0.630um 3.400um
paint locali
box 0.380um 3.200um 0.550um 3.370um
paint mcon

# ------------------------------------------------------------------------------
# 4. Vùng khuếch tán chủ động (ndiff & pdiff)
# ------------------------------------------------------------------------------
# NMOS: Wn = 0.420 um, Y = [0.650, 1.070] um, X = [0.980, 4.570] um
box 0.980um 0.650um 4.570um 1.070um
paint ndiff

# PMOS: Wp = 0.840 um, Y = [1.700, 2.540] um, X = [0.980, 4.570] um
box 0.980um 1.700um 4.570um 2.540um
paint pdiff

# ------------------------------------------------------------------------------
# 5. Cổng Poly kênh NMOS & PMOS (tách rời kênh, L = 0.150 um)
# ------------------------------------------------------------------------------
# Gate 0 (Left Gate, TG0): X = [1.700, 1.850] um
# NMOS Gate 0 (kênh XMn0, gate SB): Y = [0.520, 1.200] um
box 1.700um 0.520um 1.850um 1.200um
paint poly
# PMOS Gate 0 (kênh XMp0, gate S): Y = [1.570, 2.670] um
box 1.700um 1.570um 1.850um 2.670um
paint poly

# Gate 1 (Right Gate, TG1): X = [3.700, 3.850] um
# NMOS Gate 1 (kênh XMn1, gate S): Y = [0.520, 1.200] um
box 3.700um 0.520um 3.850um 1.200um
paint poly
# PMOS Gate 1 (kênh XMp1, gate SB): Y = [1.570, 2.670] um
box 3.700um 1.570um 3.850um 2.670um
paint poly

# ------------------------------------------------------------------------------
# 6. Poly contacts & nhánh ngang NMOS
# ------------------------------------------------------------------------------
# NMOS Left Gate (Net SB): nhánh ngang sang phải tại Y = [1.150, 1.330] um
box 1.700um 1.150um 2.200um 1.330um
paint poly
box 2.100um 1.200um 2.450um 1.520um
paint poly
box 2.190um 1.275um 2.360um 1.445um
paint pc
box 2.110um 1.235um 2.440um 1.485um
paint locali
box 2.190um 1.275um 2.360um 1.445um
paint mcon
box 2.115um 1.160um 2.435um 1.510um
paint metal1
box 2.145um 1.220um 2.405um 1.480um
paint via1
box 2.115um 1.160um 2.435um 1.540um
paint metal2

# NMOS Right Gate (Net S): nhánh ngang sang trái tại Y = [1.150, 1.330] um
box 3.350um 1.150um 3.850um 1.330um
paint poly
box 3.100um 1.200um 3.450um 1.520um
paint poly
box 3.190um 1.275um 3.360um 1.445um
paint pc
box 3.110um 1.235um 3.440um 1.485um
paint locali
box 3.190um 1.275um 3.360um 1.445um
paint mcon
box 3.125um 1.200um 3.425um 1.500um
paint metal1

# ------------------------------------------------------------------------------
# 7. Poly contacts PMOS (đặt phía trên PMOS, Y >= 2.670 um)
# ------------------------------------------------------------------------------
# PMOS Left Gate (Net S):
box 1.620um 2.670um 1.930um 3.030um
paint poly
box 1.690um 2.780um 1.860um 2.950um
paint pc
box 1.610um 2.740um 1.940um 2.980um
paint locali
box 1.690um 2.780um 1.860um 2.950um
paint mcon
box 1.625um 2.680um 1.925um 2.980um
paint metal1

# PMOS Right Gate (Net SB):
box 3.620um 2.670um 3.930um 3.030um
paint poly
box 3.690um 2.780um 3.860um 2.950um
paint pc
box 3.610um 2.740um 3.940um 2.980um
paint locali
box 3.690um 2.780um 3.860um 2.950um
paint mcon
box 3.585um 2.640um 3.940um 2.980um
paint metal1
box 3.645um 2.700um 3.905um 2.960um
paint via1
box 3.615um 2.640um 3.935um 3.020um
paint metal2

# ------------------------------------------------------------------------------
# 8. Tiếp điểm khuếch tán & các cổng D0, Y, D1
# ------------------------------------------------------------------------------
# Cực D0: X = [1.200, 1.370] um (nối PMOS D0 và NMOS D0 bằng locali)
box 1.200um 0.775um 1.370um 0.945um
paint ndc
box 1.200um 2.035um 1.370um 2.205um
paint pdc
box 1.200um 0.670um 1.370um 2.310um
paint locali
box 1.200um 2.035um 1.370um 2.205um
paint mcon
box 1.120um 1.950um 1.450um 2.290um
paint metal1
label D0 center metal1
port make
port class input
port use signal

# Cực ngõ ra Y: X = [2.700, 2.870] um (nối PMOS Y và NMOS Y bằng locali)
box 2.700um 0.775um 2.870um 0.945um
paint ndc
box 2.700um 2.035um 2.870um 2.205um
paint pdc
box 2.700um 0.670um 2.870um 2.310um
paint locali
box 2.700um 2.035um 2.870um 2.205um
paint mcon
box 2.620um 1.950um 2.950um 2.290um
paint metal1
label Y center metal1
port make
port class output
port use signal

# Cực D1: X = [4.180, 4.350] um (nối PMOS D1 và NMOS D1 bằng locali)
box 4.180um 0.775um 4.350um 0.945um
paint ndc
box 4.180um 2.035um 4.350um 2.205um
paint pdc
box 4.180um 0.670um 4.350um 2.310um
paint locali
box 4.180um 2.035um 4.350um 2.205um
paint mcon
box 4.100um 1.950um 4.430um 2.290um
paint metal1
label D1 center metal1
port make
port class input
port use signal

# ------------------------------------------------------------------------------
# 9. Đi dây Net S (trên metal1, nối PMOS Left Gate sang NMOS Right Gate)
# ------------------------------------------------------------------------------
# Đường dọc từ pad PMOS Left Gate: X = [1.700, 1.850] um, Y = [1.660, 2.680] um
box 1.700um 1.660um 1.850um 2.680um
paint metal1
# Đường ngang chạy qua giữa: X = [1.700, 3.275] um, Y = [1.660, 1.800] um
box 1.700um 1.660um 3.275um 1.800um
paint metal1
# Đường dọc nối xuống pad NMOS Right Gate: X = [3.125, 3.275] um, Y = [1.500, 1.660] um
box 3.125um 1.500um 3.275um 1.660um
paint metal1

# Port S trên metal1:
box 1.625um 2.680um 1.925um 2.980um
label S center metal1
port make
port class input
port use signal

# ------------------------------------------------------------------------------
# 10. Đi dây Net SB (trên metal2 qua Via1, nối PMOS Right Gate sang NMOS Left Gate)
# ------------------------------------------------------------------------------
# Đường dọc metal2 từ NMOS Left Gate lên Y = 2.960 um:
box 2.145um 1.220um 2.405um 2.960um
paint metal2
# Đường ngang metal2 sang PMOS Right Gate: X = [2.145, 3.905] um, Y = [2.700, 2.960] um
box 2.145um 2.700um 3.905um 2.960um
paint metal2

# Port SB trên metal2:
box 3.615um 2.640um 3.935um 2.980um
label SB center metal2
port make
port class input
port use signal

# ------------------------------------------------------------------------------
# 11. Lưu file layout .mag
# ------------------------------------------------------------------------------
file mkdir layout/cell
save layout/cell/cell_mux2.mag
puts "=== ĐÃ SINH THÀNH CÔNG layout/cell/cell_mux2.mag ==="
quit -noprompt
