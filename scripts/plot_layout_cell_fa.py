#!/usr/bin/env python3
"""
scripts/plot_layout_cell_fa.py

Script vẽ layout trực quan phân cấp cho cell_fa từ:
  - layout/cell/cell_fa.mag
  - layout/cell/cell_xor2.mag
  - layout/cell/cell_nand2.mag
Xuất ảnh: reports/t36_cell_fa_layout.png
"""

import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.lines import Line2D

FA_MAG = "layout/cell/cell_fa.mag"
XOR_MAG = "layout/cell/cell_xor2.mag"
NAND_MAG = "layout/cell/cell_nand2.mag"
OUT_PNG = "reports/t36_cell_fa_layout.png"

SCALE = 0.005  # 1 Magic internal unit = 0.005 um

def parse_mag(filepath):
    layers = {}
    current_layer = None
    labels = []
    subcells = []
    
    with open(filepath, 'r') as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            if line.startswith("<<") and line.endswith(">>"):
                current_layer = line[2:-2].strip()
                if current_layer not in layers:
                    layers[current_layer] = []
            elif line.startswith("rect") and current_layer and current_layer not in ("checkpaint", "end"):
                parts = line.split()
                if len(parts) >= 5:
                    x1 = int(parts[1]) * SCALE
                    y1 = int(parts[2]) * SCALE
                    x2 = int(parts[3]) * SCALE
                    y2 = int(parts[4]) * SCALE
                    layers[current_layer].append((x1, y1, x2 - x1, y2 - y1))
            elif line.startswith("use "):
                parts = line.split()
                cell_name = parts[1]
                inst_name = parts[2]
                subcells.append({"cell": cell_name, "inst": inst_name, "x": 0.0, "y": 0.0})
            elif line.startswith("transform ") and subcells:
                parts = line.split()
                tx = int(parts[3]) * SCALE
                ty = int(parts[6]) * SCALE
                subcells[-1]["x"] = tx
                subcells[-1]["y"] = ty
            elif line.startswith("rlabel"):
                parts = line.split()
                if len(parts) >= 7:
                    layer_name = parts[1]
                    x1 = int(parts[2]) * SCALE
                    y1 = int(parts[3]) * SCALE
                    x2 = int(parts[4]) * SCALE
                    y2 = int(parts[5]) * SCALE
                    text = parts[7] if len(parts) > 7 else parts[6]
                    labels.append((x1, y1, x2, y2, text, layer_name))
    return layers, labels, subcells

def render_nand(ax, nand_layers, dx, dy):
    # N-well
    for (x, y, w, h) in nand_layers.get("nwell", []):
        ax.add_patch(patches.Rectangle((x + dx, y + dy), w, h,
                                      facecolor='#ffe599', edgecolor='none', alpha=0.25, zorder=1))
    # Active diff
    for (x, y, w, h) in nand_layers.get("ndiff", []):
        ax.add_patch(patches.Rectangle((x + dx, y + dy), w, h,
                                      facecolor='#93c47d', edgecolor='none', alpha=0.4, zorder=2))
    for (x, y, w, h) in nand_layers.get("pdiff", []):
        ax.add_patch(patches.Rectangle((x + dx, y + dy), w, h,
                                      facecolor='#ea9999', edgecolor='none', alpha=0.4, zorder=2))
    # Poly
    for (x, y, w, h) in nand_layers.get("poly", []):
        ax.add_patch(patches.Rectangle((x + dx, y + dy), w, h,
                                      facecolor='#e06666', edgecolor='none', alpha=0.5, zorder=3))
    # Locali
    for (x, y, w, h) in nand_layers.get("locali", []):
        ax.add_patch(patches.Rectangle((x + dx, y + dy), w, h,
                                      facecolor='#76a5af', edgecolor='none', alpha=0.4, zorder=4))
    # Contacts
    for cl in ['ndiffc', 'pdiffc', 'polycont', 'psubdiffcont', 'nsubdiffcont', 'viali']:
        for (x, y, w, h) in nand_layers.get(cl, []):
            ax.add_patch(patches.Rectangle((x + dx, y + dy), w, h,
                                          facecolor='#555555', edgecolor='none', alpha=0.6, zorder=5))
    # Metal1 in NAND
    for (x, y, w, h) in nand_layers.get("metal1", []):
        ax.add_patch(patches.Rectangle((x + dx, y + dy), w, h,
                                      facecolor='#6fa8dc', edgecolor='none', alpha=0.45, zorder=6))

def render_xor(ax, xor_layers, nand_layers, dx, dy):
    # 4 subcells of NAND inside XOR
    for i in range(4):
        render_nand(ax, nand_layers, dx + i * 3.000, dy)
    # Metal1 in XOR
    for (x, y, w, h) in xor_layers.get("metal1", []):
        ax.add_patch(patches.Rectangle((x + dx, y + dy), w, h,
                                      facecolor='#6fa8dc', edgecolor='none', alpha=0.5, zorder=6))
    # Via1 in XOR
    for (x, y, w, h) in xor_layers.get("via1", []):
        ax.add_patch(patches.Rectangle((x + dx, y + dy), w, h,
                                      facecolor='#8e7cc3', edgecolor='none', alpha=0.8, zorder=7))
    # Metal2 in XOR
    for (x, y, w, h) in xor_layers.get("metal2", []):
        ax.add_patch(patches.Rectangle((x + dx, y + dy), w, h,
                                      facecolor='#b4a7d6', edgecolor='#674ea7', lw=0.5, alpha=0.5, zorder=8))

def plot_layout():
    os.makedirs(os.path.dirname(OUT_PNG), exist_ok=True)
    
    fa_layers, fa_labels, subcells = parse_mag(FA_MAG)
    xor_layers, xor_labels, _ = parse_mag(XOR_MAG)
    nand_layers, nand_labels, _ = parse_mag(NAND_MAG)
    
    fig, ax = plt.subplots(figsize=(26, 10), dpi=300)
    
    # 1. Render Subcells
    subcell_names = {
        0.0: ("Xxor1", "cell_xor2 (12 µm)", "#e6b8af"),
        12.0: ("Xnand1", "cell_nand2 (3 µm)", "#c9daf8"),
        15.0: ("Xxor2", "cell_xor2 (12 µm)", "#f4cccc"),
        27.0: ("Xnand2", "cell_nand2 (3 µm)", "#d9d2e9"),
        30.0: ("Xnand3", "cell_nand2 (3 µm)", "#d0e0e3")
    }
    
    for inst in subcells:
        cname = inst["cell"]
        dx = inst["x"]
        dy = inst["y"]
        if cname == "cell_xor2":
            render_xor(ax, xor_layers, nand_layers, dx, dy)
            w = 12.000
        else:
            render_nand(ax, nand_layers, dx, dy)
            w = 3.000
            
        # Draw subcell outline
        info = subcell_names.get(round(dx, 3), ("Subcell", cname, "#ffffff"))
        ax.add_patch(patches.Rectangle((dx, dy), w, 3.600,
                                      fill=False, edgecolor='#666666', lw=1.2, ls=':', zorder=12))
        ax.annotate(f"{info[0]}: {info[1]}", xy=(dx + w/2, 3.400),
                    ha='center', va='center', fontsize=10, fontweight='bold', color='#1f497d',
                    bbox=dict(boxstyle="round,pad=0.2", fc=info[2], ec='#1f497d', lw=1.0, alpha=0.85),
                    zorder=22)

    # 2. Render cell_fa Top-level Layers
    # Metal1 in cell_fa
    for (x, y, w, h) in fa_layers.get("metal1", []):
        ax.add_patch(patches.Rectangle((x, y), w, h,
                                      facecolor='#6fa8dc', edgecolor='#0b5394', lw=0.8, alpha=0.6, zorder=9))
    # Via1 in cell_fa
    for (x, y, w, h) in fa_layers.get("via1", []):
        ax.add_patch(patches.Rectangle((x, y), w, h,
                                      facecolor='#674ea7', edgecolor='black', lw=0.6, zorder=10))
    # Metal2 in cell_fa
    for (x, y, w, h) in fa_layers.get("metal2", []):
        ax.add_patch(patches.Rectangle((x, y), w, h,
                                      facecolor='#b4a7d6', edgecolor='#351c75', lw=1.0, alpha=0.7, zorder=11))
    # Via2 in cell_fa
    for (x, y, w, h) in fa_layers.get("via2", []):
        ax.add_patch(patches.Rectangle((x, y), w, h,
                                      facecolor='#cc0000', edgecolor='black', lw=0.8, zorder=14))
        ax.plot([x, x + w], [y, y + h], color='white', lw=1, zorder=15)
        ax.plot([x, x + w], [y + h, y], color='white', lw=1, zorder=15)

    # Metal3 in cell_fa (phân biệt màu sắc theo Net)
    # Track 4: Y in [2.66, 3.00] -> Net B (X < 14) & Net Cin (X > 15)
    # Track 3: Y in [2.00, 2.34] -> Net n1
    # Track 2: Y in [1.34, 1.68] -> Net p
    # Track 1: Y in [0.68, 1.02] -> Net A (X < 15) & Net n2 (X > 25)
    net_colors = {
        'A': ('#274e13', '#d9ead3', 'Net A (M3 Track 1)'),
        'B': ('#b45f06', '#fce5cd', 'Net B (M3 Track 4)'),
        'Cin': ('#0c343d', '#d0e0e3', 'Net Cin (M3 Track 4)'),
        'p': ('#4c1130', '#ead1dc', 'Net p (M3 Track 2)'),
        'n1': ('#134f5c', '#cfe2f3', 'Net n1 (M3 Track 3)'),
        'n2': ('#783f04', '#fff2cc', 'Net n2 (M3 Track 1)')
    }

    for (x, y, w, h) in fa_layers.get("metal3", []):
        cy = y + h/2
        cx = x + w/2
        if cy > 2.5: # Track 4
            net_name = 'B' if cx < 15.0 else 'Cin'
        elif cy > 1.8: # Track 3
            net_name = 'n1'
        elif cy > 1.2: # Track 2
            net_name = 'p'
        else: # Track 1
            net_name = 'A' if cx < 20.0 else 'n2'
            
        color, fill_c, desc = net_colors[net_name]
        ax.add_patch(patches.Rectangle((x, y), w, h,
                                      facecolor=fill_c, edgecolor=color, lw=1.8, alpha=0.85, zorder=16))
        # Label on track
        if w > 3.0:
            ax.annotate(f"{desc}", xy=(cx, cy), ha='center', va='center',
                        fontsize=9.5, fontweight='bold', color=color, zorder=23)

    # 3. Khung tế bào tổng thể cell_fa
    cell_w, cell_h = 33.000, 3.600
    ax.add_patch(patches.Rectangle((0, 0), cell_w, cell_h, fill=False, edgecolor='#000080', lw=2.5, zorder=20))

    # 4. Gắn nhãn 7 Port rõ ràng (không chồng chéo)
    port_configs = {
        'VDD': dict(pos=(16.5, 3.36), text_pos=(16.5, 4.05), color='#cc0000', rad=0.0),
        'GND': dict(pos=(16.5, 0.24), text_pos=(16.5, -0.55), color='#0b5394', rad=0.0),
        'A': dict(pos=(1.40, 0.85), text_pos=(1.40, -0.45), color='#274e13', rad=0.0),
        'B': dict(pos=(1.40, 2.83), text_pos=(1.40, 4.05), color='#b45f06', rad=0.0),
        'Cin': dict(pos=(16.60, 2.83), text_pos=(13.0, 4.05), color='#0c343d', rad=-0.15),
        'Sum': dict(pos=(25.87, 1.305), text_pos=(25.87, -0.45), color='#741b47', rad=0.0),
        'Cout': dict(pos=(31.87, 1.305), text_pos=(31.87, -0.45), color='#351c75', rad=0.0)
    }

    for x1, y1, x2, y2, text, layer_name in fa_labels:
        cx = (x1 + x2) / 2
        cy = (y1 + y2) / 2
        cfg = port_configs.get(text)
        if cfg:
            px, py = cfg['pos']
            tx, ty = cfg['text_pos']
            col = cfg['color']
            ax.annotate(f"Port: {text} ({layer_name})", xy=(px, py), xytext=(tx, ty),
                        ha='center', va='center', fontsize=11, fontweight='bold', color=col,
                        bbox=dict(boxstyle="round,pad=0.3", fc="#ffffff", ec=col, lw=1.6, alpha=0.95),
                        arrowprops=dict(arrowstyle="->", connectionstyle=f"arc3,rad={cfg['rad']}", color=col, lw=1.6),
                        zorder=25)

    # 5. Kích thước & Tiêu đề
    ax.annotate(r"$H_{cell} = 3.600\ \mu\mathrm{m}$", xy=(-0.15, 1.800), xytext=(-0.75, 1.800),
                ha='center', va='center', rotation=90, fontsize=12, fontweight='bold', color='#000080',
                arrowprops=dict(arrowstyle="<->", color='#000080', lw=2), zorder=25)
    ax.annotate(r"$W_{cell} = 33.000\ \mu\mathrm{m}$ (1 Hàng Abutment: 2$\times$ cell_xor2 + 3$\times$ cell_nand2 = 44 MOSFET)",
                xy=(16.500, -0.15), xytext=(16.500, -0.90),
                ha='center', va='center', fontsize=12, fontweight='bold', color='#000080',
                arrowprops=dict(arrowstyle="<->", color='#000080', lw=2), zorder=25)

    ax.set_xlim(-1.2, 34.2)
    ax.set_ylim(-1.1, 4.4)
    ax.set_aspect('equal')
    ax.set_xlabel(r"Tọa độ X ($\mu\mathrm{m}$)", fontsize=11, fontweight='bold')
    ax.set_ylabel(r"Tọa độ Y ($\mu\mathrm{m}$)", fontsize=11, fontweight='bold')
    ax.set_title("Layout Phân Cấp cell_fa (Full Adder 1-bit, SKY130A)\nDRC: 0 Lỗi (drc(full)) | LVS: Match Uniquely (5 Subcells, 44 MOSFETs, 7 Ports)",
                 fontsize=14, fontweight='bold', pad=15)
    ax.grid(True, which='both', color='#e0e0e0', linestyle=':', lw=0.7)

    legend_elements = [
        patches.Patch(facecolor='#ffe599', edgecolor='#d6b656', label='N-well (VDD substrate)'),
        patches.Patch(facecolor='#6fa8dc', edgecolor='#0b5394', label='Metal1 (Rails VDD/GND, Sum, Cout)'),
        patches.Patch(facecolor='#b4a7d6', edgecolor='#351c75', label='Metal2 (Stubs & Bridges)'),
        patches.Patch(facecolor='#d9ead3', edgecolor='#274e13', label='Metal3 Track 1: Net A'),
        patches.Patch(facecolor='#fce5cd', edgecolor='#b45f06', label='Metal3 Track 4: Net B'),
        patches.Patch(facecolor='#d0e0e3', edgecolor='#0c343d', label='Metal3 Track 4: Net Cin'),
        patches.Patch(facecolor='#ead1dc', edgecolor='#4c1130', label='Metal3 Track 2: Net p (XOR1->XOR2/NAND2)'),
        patches.Patch(facecolor='#cfe2f3', edgecolor='#134f5c', label='Metal3 Track 3: Net n1 (NAND1->NAND3)'),
        patches.Patch(facecolor='#fff2cc', edgecolor='#783f04', label='Metal3 Track 1: Net n2 (NAND2->NAND3)'),
        Line2D([0], [0], marker='s', color='#cc0000', label='Via2 (M2 <-> M3)', markerfacecolor='#cc0000', markersize=8)
    ]
    ax.legend(handles=legend_elements, loc='upper center', bbox_to_anchor=(0.5, -0.22),
              ncol=5, fontsize=9.5, frameon=True, shadow=True)

    plt.tight_layout()
    plt.savefig(OUT_PNG, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"PASS: Đã xuất ảnh layout: {OUT_PNG} ({os.path.getsize(OUT_PNG)} bytes)")

if __name__ == '__main__':
    plot_layout()
