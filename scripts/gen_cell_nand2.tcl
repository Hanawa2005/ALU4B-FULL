# scripts/gen_cell_nand2.tcl
tech load $env(PDKPATH)/libs.tech/magic/sky130A.tech
scalegrid 1 2
drc euclidean on

cellname create cell_nand2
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

# 5. NMOS (2 in series: Wn = 0.420 um, Ln = 0.150 um)
# ndiff: X = [1.000, 2.300] um, Y = [0.650, 1.070] um
box 1.000um 0.650um 2.300um 1.070um
paint ndiff
# Gate B poly (left): X = [1.330, 1.480] um, Y = [0.520, 1.200] um
box 1.330um 0.520um 1.480um 1.200um
paint poly
# Gate A poly (right): X = [1.810, 1.960] um, Y = [0.520, 1.200] um
box 1.810um 0.520um 1.960um 1.200um
paint poly

# Source Mn2 (left): ndc at X = [1.080, 1.250] um, Y = [0.775, 0.945] um (connected to GND)
box 1.080um 0.775um 1.250um 0.945um
paint ndc
# locali connecting Source to GND rail: X = [1.080, 1.250] um, Y = [0.200, 1.025] um
box 1.080um 0.200um 1.250um 1.025um
paint locali
# mcon to GND rail:
box 1.080um 0.200um 1.250um 0.370um
paint mcon

# Internal node net1: X = [1.480, 1.810] um (between Gate B and Gate A) -> continuous ndiff, no contact needed!

# Drain Mn1 (right): ndc at X = [2.040, 2.210] um, Y = [0.775, 0.945] um (connected to Y)
box 2.040um 0.775um 2.210um 0.945um
paint ndc
# locali connecting Drain to Pin Y pad: X = [2.040, 2.210] um, Y = [0.695, 1.350] um
box 2.040um 0.695um 2.210um 1.350um
paint locali
# mcon to metal1:
box 2.040um 1.175um 2.210um 1.345um
paint mcon

# 6. PMOS (2 in parallel: Wp = 0.840 um, Lp = 0.150 um)
# pdiff: X = [1.000, 2.300] um, Y = [1.700, 2.540] um
box 1.000um 1.700um 2.300um 2.540um
paint pdiff
# Gate B poly (left): X = [1.330, 1.480] um, Y = [1.570, 2.670] um
box 1.330um 1.570um 1.480um 2.670um
paint poly
# Gate A poly (right): X = [1.810, 1.960] um, Y = [1.570, 2.670] um
box 1.810um 1.570um 1.960um 2.670um
paint poly

# Source Mp2 (left): pdc at X = [1.080, 1.250] um, Y = [2.035, 2.205] um (connected to VDD)
box 1.080um 2.035um 1.250um 2.205um
paint pdc
# locali connecting Source to VDD rail: X = [1.080, 1.250] um, Y = [1.955, 3.370] um
box 1.080um 1.955um 1.250um 3.370um
paint locali
# mcon to VDD rail:
box 1.080um 3.200um 1.250um 3.370um
paint mcon

# Drain Mp1 & Mp2 (center): pdc at X = [1.560, 1.730] um, Y = [2.035, 2.205] um (connected to Y)
box 1.560um 2.035um 1.730um 2.205um
paint pdc
# locali connecting Drain to Pin Y pad: X = [1.560, 1.730] um, Y = [1.265, 2.285] um
box 1.560um 1.265um 1.730um 2.285um
paint locali
# mcon to metal1:
box 1.560um 1.265um 1.730um 1.435um
paint mcon

# Source Mp1 (right): pdc at X = [2.040, 2.210] um, Y = [2.035, 2.205] um (connected to VDD)
box 2.040um 2.035um 2.210um 2.205um
paint pdc
# locali connecting Source to VDD rail: X = [2.040, 2.210] um, Y = [1.955, 3.370] um
box 2.040um 1.955um 2.210um 3.370um
paint locali
# mcon to VDD rail:
box 2.040um 3.200um 2.210um 3.370um
paint mcon

# 7. Gate routing through channel
# Continuous Gate B poly (left):
box 1.330um 1.200um 1.480um 1.570um
paint poly
# Continuous Gate A poly (right):
box 1.810um 1.200um 1.960um 1.570um
paint poly

# 8. Gate B Poly contact & Pin B (on the left)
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
# metal1 pad for Pin B: X = [0.880, 1.250] um, Y = [1.175, 1.525] um
box 0.880um 1.175um 1.250um 1.525um
paint metal1
label B center metal1
port make
port class input
port use signal

# 9. Gate A Poly contact & Pin A (on the right)
# Poly extension right: X = [1.960, 2.750] um, Y = [1.200, 1.500] um
# Overhang of pc in X: 2.750 - 2.630 = 0.120 um >= 0.080 um (licon.8a satisfied!)
box 1.960um 1.200um 2.750um 1.500um
paint poly
# pc contact: 0.170 x 0.170 um at X = [2.460, 2.630] um, Y = [1.265, 1.435] um
box 2.460um 1.265um 2.630um 1.435um
paint pc
# locali over pc: X = [2.380, 2.710] um (overlap 0.080 um in X for li.5), Y = [1.225, 1.475] um
box 2.380um 1.225um 2.710um 1.475um
paint locali
# mcon to metal1:
box 2.460um 1.265um 2.630um 1.435um
paint mcon
# metal1 pad for Pin A: X = [2.420, 2.770] um, Y = [1.175, 1.525] um
# Space to Pin Y (ends at 2.245): 2.420 - 2.245 = 0.175 um >= 0.140 um (met1.2 satisfied!)
box 2.420um 1.175um 2.770um 1.525um
paint metal1
label A center metal1
port make
port class input
port use signal

# 10. Output Pin Y (connecting PMOS Drain and NMOS Drain on metal1)
# metal1 strap connecting PMOS mcon (X=[1.560, 1.730]) and NMOS mcon (X=[2.040, 2.210]):
# X = [1.500, 2.245] um, Y = [1.110, 1.500] um
# Overlap of NMOS mcon (Y=[1.175, 1.345]): 1.175 - 1.110 = 0.065 um >= 0.060 um bottom; 1.500 - 1.345 = 0.155 um >= 0.060 um top (met1.5 satisfied!)
# Overlap of PMOS mcon (Y=[1.265, 1.435]): 1.265 - 1.110 = 0.155 um >= 0.060 um bottom; 1.500 - 1.435 = 0.065 um >= 0.060 um top (met1.5 satisfied!)
box 1.500um 1.110um 2.245um 1.500um
paint metal1
label Y center metal1
port make
port class output
port use signal

# 11. Save cell
file mkdir layout/cell
save layout/cell/cell_nand2.mag
quit -noprompt
