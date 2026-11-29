# scripts/gen_cell_inv.tcl
tech load $env(PDKPATH)/libs.tech/magic/sky130A.tech
scalegrid 1 2
drc euclidean on

cellname create cell_inv
box 0um 0um 0um 0um

# 1. Power rails (metal1)
# GND rail: Y = [0.000, 0.480] um
box 0.000um 0.000um 2.000um 0.480um
paint metal1
label GND center metal1
port make
port class inout
port use ground

# VDD rail: Y = [3.120, 3.600] um
box 0.000um 3.120um 2.000um 3.600um
paint metal1
label VDD center metal1
port make
port class inout
port use power

# 2. N-well: Y = [1.450, 3.600] um
box 0.000um 1.450um 2.000um 3.600um
paint nwell

# 3. Substrate tap (P-tap) connected to GND
# ptap: X = [0.200, 0.700] um, Y = [0.100, 0.380] um
box 0.200um 0.100um 0.700um 0.380um
paint ptap
# psc contact: 0.170 x 0.170 um at X = [0.380, 0.550] um, Y = [0.155, 0.325] um
# Overhang in X: 0.380 - 0.200 = 0.180 um >= 0.120 um (licon.7)
box 0.380um 0.155um 0.550um 0.325um
paint psc
# locali covering psc: X = [0.300, 0.630] um (overlap 0.080 um in X on both sides for li.5)
box 0.300um 0.155um 0.630um 0.325um
paint locali
# mcon to GND rail:
box 0.380um 0.155um 0.550um 0.325um
paint mcon

# 4. Well tap (N-tap) connected to VDD
# ntap: X = [0.200, 0.700] um, Y = [2.900, 3.180] um
# N-well overlap of ntap: 0.200 - 0.000 = 0.200 um >= 0.180 um (diff/tap.10)
# Top overlap: 3.600 - 3.180 = 0.420 um >= 0.180 um (diff/tap.10)
box 0.200um 2.900um 0.700um 3.180um
paint ntap
# nsc contact: 0.170 x 0.170 um at X = [0.380, 0.550] um, Y = [2.955, 3.125] um
# Overhang in X: 0.380 - 0.200 = 0.180 um >= 0.120 um (licon.7)
box 0.380um 2.955um 0.550um 3.125um
paint nsc
# locali covering nsc: X = [0.300, 0.630] um (overlap 0.080 um in X for li.5), Y = [2.955, 3.400] um
box 0.300um 2.955um 0.630um 3.400um
paint locali
# mcon to VDD rail:
box 0.380um 3.200um 0.550um 3.370um
paint mcon

# 5. NMOS (Wn = 0.420 um, L = 0.150 um)
# ndiff: X = [0.950, 1.800] um, Y = [0.650, 1.070] um
box 0.950um 0.650um 1.800um 1.070um
paint ndiff
# Gate poly: X = [1.300, 1.450] um, Y = [0.520, 1.200] um
box 1.300um 0.520um 1.450um 1.200um
paint poly
# Source contact (left): ndc at X = [1.050, 1.220] um, Y = [0.775, 0.945] um
box 1.050um 0.775um 1.220um 0.945um
paint ndc
# locali connecting Source to GND rail: X = [1.050, 1.220] um, Y = [0.200, 1.025] um
# Overlap in Y: 0.775 - 0.200 = 0.575 um >= 0.080 um; 1.025 - 0.945 = 0.080 um >= 0.080 um (li.5 satisfied!)
# Distance to Pin A locali (Y=1.225): 1.225 - 1.025 = 0.200 um >= 0.170 um (li.3 satisfied!)
box 1.050um 0.200um 1.220um 1.025um
paint locali
# mcon to GND rail:
box 1.050um 0.200um 1.220um 0.370um
paint mcon

# 6. PMOS (Wp = 0.840 um, L = 0.150 um)
# pdiff: X = [0.950, 1.800] um, Y = [1.700, 2.540] um
box 0.950um 1.700um 1.800um 2.540um
paint pdiff
# Gate poly: X = [1.300, 1.450] um, Y = [1.570, 2.670] um
box 1.300um 1.570um 1.450um 2.670um
paint poly
# Source contact (left): pdc at X = [1.050, 1.220] um, Y = [2.035, 2.205] um
box 1.050um 2.035um 1.220um 2.205um
paint pdc
# locali connecting Source to VDD rail: X = [1.050, 1.220] um, Y = [1.930, 3.370] um
# Overlap in Y: 2.035 - 1.930 = 0.105 um >= 0.080 um; 3.370 - 2.205 = 1.165 um >= 0.080 um (li.5 satisfied!)
box 1.050um 1.930um 1.220um 3.370um
paint locali
# mcon to VDD rail:
box 1.050um 3.200um 1.220um 3.370um
paint mcon

# 7. Gate connection & Input Pin A
# Continuous poly connecting NMOS & PMOS gates:
box 1.300um 1.200um 1.450um 1.570um
paint poly
# Poly extension to the left: X = [0.850, 1.300] um, Y = [1.200, 1.500] um
box 0.850um 1.200um 1.300um 1.500um
paint poly
# pc contact: 0.170 x 0.170 um at X = [0.950, 1.120] um, Y = [1.265, 1.435] um
# Spacing to PMOS diff (Y=1.700): 1.700 - 1.435 = 0.265 um >= 0.235 um (licon.9)
# Spacing to NMOS diff (Y=1.070): 1.265 - 1.070 = 0.195 um >= 0.190 um (licon.14)
box 0.950um 1.265um 1.120um 1.435um
paint pc
# locali over pc: X = [0.870, 1.200] um (nhô ra 0.080 um theo X hai bên cho li.5), Y = [1.225, 1.475] um
box 0.870um 1.225um 1.200um 1.475um
paint locali
# mcon to metal1:
box 0.950um 1.265um 1.120um 1.435um
paint mcon
# metal1 pad for Pin A: X = [0.850, 1.200] um, Y = [1.175, 1.525] um
# Area = 0.350 x 0.350 = 0.1225 um2 >= 0.083 um2 (met1.6)
box 0.850um 1.175um 1.200um 1.525um
paint metal1
label A center metal1
port make
port class input
port use signal

# 8. Drain connection & Output Pin Y
# Drain contact NMOS: ndc at X = [1.530, 1.700] um, Y = [0.775, 0.945] um
box 1.530um 0.775um 1.700um 0.945um
paint ndc
# Drain contact PMOS: pdc at X = [1.530, 1.700] um, Y = [2.035, 2.205] um
box 1.530um 2.035um 1.700um 2.205um
paint pdc
# locali connecting Drain NMOS and Drain PMOS:
# X = [1.530, 1.700] um, Y = [0.670, 2.310] um
# Overlap in Y for NMOS: 0.775 - 0.670 = 0.105 um >= 0.080 um; 2.310 - 0.945 = 1.365 um >= 0.080 um (li.5)
# Overlap in Y for PMOS: 2.035 - 0.670 = 1.365 um >= 0.080 um; 2.310 - 2.205 = 0.105 um >= 0.080 um (li.5)
# Space to Source locali (X=1.220): 1.530 - 1.220 = 0.310 um >= 0.170 um (li.3)
box 1.530um 0.670um 1.700um 2.310um
paint locali
# mcon to metal1:
box 1.530um 1.265um 1.700um 1.435um
paint mcon
# metal1 pad for Pin Y: X = [1.450, 1.800] um, Y = [1.175, 1.525] um
# Area = 0.350 x 0.350 = 0.1225 um2 >= 0.083 um2 (met1.6)
# Space to Pin A (X=1.200): 1.450 - 1.200 = 0.250 um >= 0.140 um (met1.2)
box 1.450um 1.175um 1.800um 1.525um
paint metal1
label Y center metal1
port make
port class output
port use signal

# 9. Save cell
file mkdir layout/cell
save layout/cell/cell_inv.mag
quit -noprompt
