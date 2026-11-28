v {xschem version=3.4.8RC file_version=1.2}
G {}
K {}
V {}
S {}
E {}
N -140 0 -60 0 { lab=A}
N 60 0 140 0 { lab=Y}
N 0 -100 0 -40 { lab=VDD}
N 0 40 0 100 { lab=GND}
C {devices/ipin.sym} -140 0 0 0 {name=p1 lab=A}
C {devices/opin.sym} 140 0 0 0 {name=p2 lab=Y}
C {devices/iopin.sym} 0 -100 0 0 {name=p3 lab=VDD}
C {devices/iopin.sym} 0 100 0 0 {name=p4 lab=GND}
C {cell/cell_inv.sym} 0 0 0 0 {name=X1}
