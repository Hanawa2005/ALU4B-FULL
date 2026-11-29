# scripts/gen_cell_nor2.tcl
tech load $env(PDKPATH)/libs.tech/magic/sky130A.tech
scalegrid 1 2
drc euclidean on

cellname create cell_nor2
box 0um 0um 0um 0um

# 1. Power rails (metal1)
# GND rail: Y = [0.000, 0.480] um
box 0.000um 0.000um 3.000um 0.480um
paint metal1
label GND center metal1
port make
port class inout
port use ground

# VDD rail: Y = [3.120, 3.600] um
box 0.000um 3.120um 3.000um 3.600um
paint metal1
label VDD center metal1
port make
port class inout
port use power

# 2. N-well: Y = [1.450, 3.600] um
box 0.000um 1.450um 3.000um 3.600um
paint nwell

# 3. Substrate tap (P-tap) connected to GND
# ptap: X = [0.200, 0.700] um, Y = [0.100, 0.380] um
box 0.200um 0.100um 0.700um 0.380um
paint ptap
# psc contact: 0.170 x 0.170 um at X = [0.380, 0.550] um, Y = [0.155, 0.325] um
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
box 0.200um 2.900um 0.700um 3.180um
paint ntap
# nsc contact: 0.170 x 0.170 um at X = [0.380, 0.550] um, Y = [2.955, 3.125] um
box 0.380um 2.955um 0.550um 3.125um
paint nsc
# locali covering nsc: X = [0.300, 0.630] um (overlap 0.080 um in X for li.5), Y = [2.955, 3.400] um
box 0.300um 2.955um 0.630um 3.400um
paint locali
# mcon to VDD rail:
box 0.380um 3.200um 0.550um 3.370um
paint mcon

# 5. NMOS (2 in parallel: Wn = 0.420 um, Ln = 0.150 um)
# ndiff: X = [1.000, 2.300] um, Y = [0.650, 1.070] um
box 1.000um 0.650um 2.300um 1.070um
paint ndiff
# Gate A poly (left): X = [1.330, 1.480] um, Y = [0.520, 1.200] um
box 1.330um 0.520um 1.480um 1.200um
paint poly
# Gate B poly (right): X = [1.810, 1.960] um, Y = [0.520, 1.200] um
box 1.810um 0.520um 1.960um 1.200um
paint poly

# Source Mn1 (left): ndc at X = [1.080, 1.250] um, Y = [0.775, 0.945] um (connected to GND)
box 1.080um 0.775um 1.250um 0.945um
paint ndc
# locali connecting Source to GND rail: X = [1.080, 1.250] um, Y = [0.200, 1.025] um
box 1.080um 0.200um 1.250um 1.025um
paint locali
# mcon to GND rail:
box 1.080um 0.200um 1.250um 0.370um
paint mcon

# Drain Mn1 & Mn2 (center): ndc at X = [1.560, 1.730] um, Y = [0.775, 0.945] um (connected to Y)
box 1.560um 0.775um 1.730um 0.945um
paint ndc
# locali connecting Drain to Pin Y pad: X = [1.560, 1.730] um, Y = [0.695, 1.435] um
box 1.560um 0.695um 1.730um 1.435um
paint locali
# mcon to metal1:
box 1.560um 1.265um 1.730um 1.435um
paint mcon

# Source Mn2 (right): ndc at X = [2.040, 2.210] um, Y = [0.775, 0.945] um (connected to GND)
box 2.040um 0.775um 2.210um 0.945um
paint ndc
# locali connecting Source to GND rail: X = [2.040, 2.210] um, Y = [0.200, 1.025] um
box 2.040um 0.200um 2.210um 1.025um
paint locali
# mcon to GND rail:
box 2.040um 0.200um 2.210um 0.370um
paint mcon

# 6. PMOS (2 in series: Wp = 0.840 um, Lp = 0.150 um)
# pdiff: X = [1.000, 2.300] um, Y = [1.700, 2.540] um
box 1.000um 1.700um 2.300um 2.540um
paint pdiff
# Gate A poly (left): X = [1.330, 1.480] um, Y = [1.570, 2.670] um
box 1.330um 1.570um 1.480um 2.670um
paint poly
# Gate B poly (right): X = [1.810, 1.960] um, Y = [1.570, 2.670] um
box 1.810um 1.570um 1.960um 2.670um
paint poly

# Source Mp1 (left): pdc at X = [1.080, 1.250] um, Y = [2.035, 2.205] um (connected to VDD)
box 1.080um 2.035um 1.250um 2.205um
paint pdc
# locali connecting Source to VDD rail: X = [1.080, 1.250] um, Y = [1.955, 3.370] um
box 1.080um 1.955um 1.250um 3.370um
paint locali
# mcon to VDD rail:
box 1.080um 3.200um 1.250um 3.370um
paint mcon

# Internal node net1: X = [1.480, 1.810] um (between Gate A and Gate B) -> continuous pdiff, no contact needed!

# Drain Mp2 (right): pdc at X = [2.040, 2.210] um, Y = [2.035, 2.205] um (connected to Y)
box 2.040um 2.035um 2.210um 2.205um
paint pdc
# locali connecting Drain to Pin Y pad: X = [2.040, 2.210] um, Y = [1.240, 2.285] um
box 2.040um 1.240um 2.210um 2.285um
paint locali
# mcon to metal1:
box 2.040um 1.265um 2.210um 1.435um
paint mcon

# 7. Gate routing through channel
# Continuous Gate A poly (left):
box 1.330um 1.200um 1.480um 1.570um
paint poly
# Continuous Gate B poly (right):
box 1.810um 1.200um 1.960um 1.570um
paint poly

# 8. Gate A Poly contact & Pin A (on the left)
# Poly extension left: X = [0.880, 1.330] um, Y = [1.200, 1.500] um
box 0.880um 1.200um 1.330um 1.500um
paint poly
# pc contact: 0.170 x 0.170 um at X = [0.980, 1.150] um, Y = [1.265, 1.435] um
box 0.980um 1.265um 1.150um 1.435um
paint pc
# locali over pc: X = [0.900, 1.230] um (overlap 0.080 um in X for li.5), Y = [1.225, 1.475] um
box 0.900um 1.225um 1.230um 1.475um
paint locali
# mcon to metal1:
box 0.980um 1.265um 1.150um 1.435um
paint mcon
# metal1 pad for Pin A: X = [0.880, 1.250] um, Y = [1.175, 1.525] um
box 0.880um 1.175um 1.250um 1.525um
paint metal1
label A center metal1
port make
port class input
port use signal

# 9. Gate B Poly contact & Pin B (on the right)
# Poly extension right: X = [1.960, 2.770] um, Y = [1.200, 1.500] um
box 1.960um 1.200um 2.770um 1.500um
paint poly
# pc contact: 0.170 x 0.170 um at X = [2.480, 2.650] um, Y = [1.265, 1.435] um
box 2.480um 1.265um 2.650um 1.435um
paint pc
# locali over pc: X = [2.400, 2.730] um (overlap 0.080 um in X for li.5), Y = [1.225, 1.475] um
box 2.400um 1.225um 2.730um 1.475um
paint locali
# mcon to metal1:
box 2.480um 1.265um 2.650um 1.435um
paint mcon
# metal1 pad for Pin B: X = [2.440, 2.770] um, Y = [1.175, 1.525] um
box 2.440um 1.175um 2.770um 1.525um
paint metal1
label B center metal1
port make
port class input
port use signal

# 10. Output Pin Y (connecting PMOS Drain and NMOS Drain on metal1)
# metal1 strap connecting NMOS mcon (X=[1.560, 1.730]) and PMOS mcon (X=[2.040, 2.210]):
# X = [1.500, 2.245] um, Y = [1.110, 1.500] um
box 1.500um 1.110um 2.245um 1.500um
paint metal1
label Y center metal1
port make
port class output
port use signal

# 11. Save cell
file mkdir layout/cell
save layout/cell/cell_nor2.mag
quit -noprompt
