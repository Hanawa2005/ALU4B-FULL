# ==============================================================================
# scripts/gen_cell_fa.tcl
#
# Script Magic Tcl sinh layout phân cấp cho cell_fa (Full Adder 1-bit, SKY130A)
# Ghép 5 subcell: 2x cell_xor2 (12 um) + 3x cell_nand2 (3 um) = 44 MOSFET
# Bố cục 1 hàng abutment: W_cell = 33.000 um, H_cell = 3.600 um
# Đi dây liên kết metal3 (Track 1..4) + via2 + via1
# ==============================================================================

drc off
file delete -force layout/cell/cell_fa.mag
addpath layout/cell
load cell_fa
select top cell
erase

# ------------------------------------------------------------------------------
# 1. Đặt 5 subcell phân cấp (abutment trên 1 hàng chuẩn H_cell = 3.600 um)
# ------------------------------------------------------------------------------
# Xxor1 (Inst 0, cell_xor2): p = A XOR B, X in [0.000, 12.000] um
box 0.000um 0.000um 0.000um 0.000um
getcell cell_xor2

# Xnand1 (Inst 1, cell_nand2): n1 = NAND(A, B), X in [12.000, 15.000] um
box 12.000um 0.000um 12.000um 0.000um
getcell cell_nand2

# Xxor2 (Inst 2, cell_xor2): Sum = p XOR Cin, X in [15.000, 27.000] um
box 15.000um 0.000um 15.000um 0.000um
getcell cell_xor2

# Xnand2 (Inst 3, cell_nand2): n2 = NAND(p, Cin), X in [27.000, 30.000] um
box 27.000um 0.000um 27.000um 0.000um
getcell cell_nand2

# Xnand3 (Inst 4, cell_nand2): Cout = NAND(n1, n2), X in [30.000, 33.000] um
box 30.000um 0.000um 30.000um 0.000um
getcell cell_nand2

# ------------------------------------------------------------------------------
# 2. Đi dây liên kết nội bộ
# ------------------------------------------------------------------------------

# === TRACK 4 (Y in [2.660, 3.000] um): Net B (trái) & Net Cin (phải) ===

# --- Net B ---
# Via2 & metal2 pad trên Xxor1 Port B (X in [0.905, 7.225], Y in [2.620, 2.940])
box 6.740um 2.620um 7.140um 3.000um
paint metal2
box 6.800um 2.690um 7.080um 2.970um
paint via2

# Nối xuống Xnand1 Port B (metal1 pad tại X=[12.880, 13.250], Y=[1.175, 1.525])
box 12.865um 1.175um 13.265um 1.555um
paint metal1
box 12.935um 1.235um 13.195um 1.495um
paint via1
box 12.865um 1.175um 13.265um 3.000um
paint metal2
box 12.925um 2.690um 13.205um 2.970um
paint via2

# Metal3 Track 4 cho Net B
box 0.800um 2.660um 13.265um 3.000um
paint metal3

# --- Net Cin ---
# Via2 & metal2 pad trên Xxor2 Port B (X in [15.905, 22.225], Y in [2.620, 2.940])
box 21.740um 2.620um 22.140um 3.000um
paint metal2
box 21.800um 2.690um 22.080um 2.970um
paint via2

# Nối xuống Xnand2 Port B (metal1 pad tại X=[27.880, 28.250], Y=[1.175, 1.525])
box 27.865um 1.175um 28.265um 1.555um
paint metal1
box 27.935um 1.235um 28.195um 1.495um
paint via1
box 27.865um 1.175um 28.265um 3.000um
paint metal2
box 27.925um 2.690um 28.205um 2.970um
paint via2

# Metal3 Track 4 cho Net Cin
box 16.000um 2.660um 28.265um 3.000um
paint metal3

# === TRACK 3 (Y in [2.000, 2.340] um): Net n1 (kết nối Xnand1 Y tới Xnand3 A) ===
# Nối từ Xnand1 Port Y (metal1 pad X=[13.500, 14.245], Y=[1.110, 1.500])
box 13.740um 1.180um 14.000um 1.440um
paint via1
box 13.670um 1.120um 14.070um 2.340um
paint metal2
box 13.730um 2.030um 14.010um 2.310um
paint via2

# Nối tới Xnand3 Port A (metal1 pad X=[32.420, 32.770], Y=[1.175, 1.525])
box 32.395um 1.175um 32.795um 1.555um
paint metal1
box 32.465um 1.235um 32.725um 1.495um
paint via1
box 32.395um 1.175um 32.795um 2.340um
paint metal2
box 32.455um 2.030um 32.735um 2.310um
paint via2

# Metal3 Track 3 cho Net n1
box 13.670um 2.000um 32.795um 2.340um
paint metal3

# === TRACK 2 (Y in [1.340, 1.680] um): Net p ===
# Nối từ Xxor1 Port Y (metal1 pad X=[10.500, 11.245], Y=[1.110, 1.500])
box 10.740um 1.210um 11.000um 1.470um
paint via1
# Cầu ngang metal2 từ X=[10.680, 12.540] um ở Y=[1.210, 1.470] um (tránh va chạm Track net2 bên trên)
box 10.680um 1.210um 12.540um 1.470um
paint metal2
# Nối lên Track 2 tại vùng trống Xnand1 (X=[12.200, 12.600] um, Y=[1.340, 1.680] um)
box 12.200um 1.340um 12.600um 1.680um
paint metal2
box 12.260um 1.370um 12.540um 1.650um
paint via2

# Nối tới Xxor2 Port A (metal2 track tại Y in [0.700, 1.020] um)
box 17.800um 0.700um 18.200um 1.680um
paint metal2
box 17.860um 1.370um 18.140um 1.650um
paint via2

# Nối tới Xnand2 Port A (metal1 pad X=[29.420, 29.770], Y=[1.175, 1.525])
box 29.395um 1.175um 29.795um 1.555um
paint metal1
box 29.465um 1.235um 29.725um 1.495um
paint via1
box 29.395um 1.175um 29.795um 1.680um
paint metal2
box 29.455um 1.370um 29.735um 1.650um
paint via2

# Metal3 Track 2 cho Net p
box 12.200um 1.340um 29.795um 1.680um
paint metal3

# === TRACK 1 (Y in [0.680, 1.020] um): Net A (trái) & Net n2 (phải) ===

# --- Net A ---
# Via2 & metal2 pad trên Xxor1 Port A (X in [2.440, 5.760], Y in [0.700, 1.020])
box 5.300um 0.680um 5.700um 1.020um
paint metal2
box 5.360um 0.710um 5.640um 0.990um
paint via2

# Nối xuống Xnand1 Port A (metal1 pad X=[14.420, 14.770], Y=[1.175, 1.525])
box 14.395um 1.175um 14.795um 1.555um
paint metal1
box 14.465um 1.235um 14.725um 1.495um
paint via1
box 14.395um 0.680um 14.795um 1.555um
paint metal2
box 14.455um 0.710um 14.735um 0.990um
paint via2

# Metal3 Track 1 cho Net A
box 0.800um 0.680um 14.795um 1.020um
paint metal3

# --- Net n2 (kết nối Xnand2 Y tới Xnand3 B) ---
# Nối từ Xnand2 Port Y (metal1 pad X=[28.500, 29.245], Y=[1.110, 1.500])
box 28.740um 1.180um 29.000um 1.440um
paint via1
box 28.670um 0.680um 29.070um 1.500um
paint metal2
box 28.730um 0.710um 29.010um 0.990um
paint via2

# Nối tới Xnand3 Port B (metal1 pad X=[30.880, 31.250], Y=[1.175, 1.525])
box 30.865um 1.175um 31.265um 1.555um
paint metal1
box 30.935um 1.235um 31.195um 1.495um
paint via1
box 30.865um 0.680um 31.265um 1.555um
paint metal2
box 30.925um 0.710um 31.205um 0.990um
paint via2

# Metal3 Track 1 cho Net n2
box 28.670um 0.680um 31.265um 1.020um
paint metal3

# ------------------------------------------------------------------------------
# 3. Ray nguồn VDD & GND ở cấp cell_fa (phủ suốt 33.000 um)
# ------------------------------------------------------------------------------
box 0.000um 0.000um 33.000um 0.480um
paint metal1
label GND center metal1
port make
port class inout
port use ground

box 0.000um 3.120um 33.000um 3.600um
paint metal1
label VDD center metal1
port make
port class inout
port use power

# ------------------------------------------------------------------------------
# 4. Port cấp cell_fa: A, B, Cin, Sum, Cout
# ------------------------------------------------------------------------------
# Port A (trên Metal3 Track 1)
box 0.800um 0.680um 2.000um 1.020um
label A center metal3
port make
port class input
port use signal

# Port B (trên Metal3 Track 4)
box 0.800um 2.660um 2.000um 3.000um
label B center metal3
port make
port class input
port use signal

# Port Cin (trên Metal3 Track 4)
box 16.000um 2.660um 17.200um 3.000um
label Cin center metal3
port make
port class input
port use signal

# Port Sum (trên Metal1 của Xxor2 Port Y, X=[25.500, 26.245], Y=[1.110, 1.500])
box 25.500um 1.110um 26.245um 1.500um
paint metal1
label Sum center metal1
port make
port class output
port use signal

# Port Cout (trên Metal1 của Xnand3 Port Y, X=[31.500, 32.245], Y=[1.110, 1.500])
box 31.500um 1.110um 32.245um 1.500um
paint metal1
label Cout center metal1
port make
port class output
port use signal

# ------------------------------------------------------------------------------
# 5. Lưu layout cell_fa.mag
# ------------------------------------------------------------------------------
save layout/cell/cell_fa.mag
puts "=== ĐÃ SINH THÀNH CÔNG layout/cell/cell_fa.mag ==="
quit -noprompt
