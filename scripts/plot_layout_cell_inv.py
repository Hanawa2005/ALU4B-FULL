#!/usr/bin/env python3
"""
scripts/plot_layout_cell_inv.py

Script vẽ layout trực quan cho cell_inv từ file layout/cell/cell_inv.mag.
Xuất ảnh: reports/t31_cell_inv_layout.png
"""

import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.lines import Line2D

MAG_FILE = "layout/cell/cell_inv.mag"
OUT_PNG = "reports/t31_cell_inv_layout.png"

# Hệ số quy đổi Magic internal units -> microns (1 unit = 0.005 um)
SCALE = 0.005

def parse_mag(filepath):
    layers = {}
    current_layer = None
    labels = []
    
    with open(filepath, 'r') as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            if line.startswith("<<") and line.endswith(">>"):
                current_layer = line[2:-2].strip()
                if current_layer not in layers:
                    layers[current_layer] = []
            elif line.startswith("rect") and current_layer and current_layer != "checkpaint" and current_layer != "end":
                parts = line.split()
                if len(parts) >= 5:
                    x1 = int(parts[1]) * SCALE
                    y1 = int(parts[2]) * SCALE
                    x2 = int(parts[3]) * SCALE
                    y2 = int(parts[4]) * SCALE
                    layers[current_layer].append((x1, y1, x2 - x1, y2 - y1))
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
    return layers, labels

def plot_layout():
    layers, labels = parse_mag(MAG_FILE)
    
    fig, ax = plt.subplots(figsize=(10, 14), dpi=300)
    
    # Thứ tự vẽ và màu sắc của các lớp
    # 1. N-well
    if 'nwell' in layers:
        for x, y, w, h in layers['nwell']:
            ax.add_patch(patches.Rectangle((x, y), w, h, facecolor='#ffe599', edgecolor='#d6b656', alpha=0.4, lw=1.5, zorder=1, label='N-well'))
            
    # 2. Substrate / Well tap diffusion
    if 'psubdiff' in layers:
        for x, y, w, h in layers['psubdiff']:
            ax.add_patch(patches.Rectangle((x, y), w, h, facecolor='#b6d7a8', edgecolor='#6aa84f', alpha=0.6, lw=1, zorder=2, label='P-tap'))
    if 'nsubdiff' in layers:
        for x, y, w, h in layers['nsubdiff']:
            ax.add_patch(patches.Rectangle((x, y), w, h, facecolor='#a4c2f4', edgecolor='#3c78d8', alpha=0.6, lw=1, zorder=2, label='N-tap'))
            
    # 3. Active diffusion (ndiff, pdiff)
    if 'ndiff' in layers:
        for x, y, w, h in layers['ndiff']:
            ax.add_patch(patches.Rectangle((x, y), w, h, facecolor='#93c47d', edgecolor='#38761d', alpha=0.6, lw=1, zorder=3, label='N-diff'))
    if 'pdiff' in layers:
        for x, y, w, h in layers['pdiff']:
            ax.add_patch(patches.Rectangle((x, y), w, h, facecolor='#ea9999', edgecolor='#cc0000', alpha=0.6, lw=1, zorder=3, label='P-diff'))
            
    # 4. Channel gate regions (nmos, pmos)
    if 'nmos' in layers:
        for x, y, w, h in layers['nmos']:
            ax.add_patch(patches.Rectangle((x, y), w, h, facecolor='#e69138', edgecolor='#b45f06', hatch='//', alpha=0.7, lw=1.5, zorder=4, label='NMOS gate'))
    if 'pmos' in layers:
        for x, y, w, h in layers['pmos']:
            ax.add_patch(patches.Rectangle((x, y), w, h, facecolor='#c27ba0', edgecolor='#741b47', hatch='//', alpha=0.7, lw=1.5, zorder=4, label='PMOS gate'))
            
    # 5. Polysilicon
    if 'poly' in layers:
        for x, y, w, h in layers['poly']:
            ax.add_patch(patches.Rectangle((x, y), w, h, facecolor='#e06666', edgecolor='#990000', alpha=0.7, lw=1, zorder=5, label='Poly'))
            
    # 6. Local interconnect (locali)
    if 'locali' in layers:
        for x, y, w, h in layers['locali']:
            ax.add_patch(patches.Rectangle((x, y), w, h, facecolor='#76a5af', edgecolor='#134f5c', alpha=0.7, lw=1, zorder=6, label='Local Interconnect (li1)'))
            
    # 7. Contacts (ndiffc, pdiffc, polycont, psubdiffcont, nsubdiffcont, viali)
    contact_layers = ['ndiffc', 'pdiffc', 'polycont', 'psubdiffcont', 'nsubdiffcont', 'viali']
    for cl in contact_layers:
        if cl in layers:
            for x, y, w, h in layers[cl]:
                ax.add_patch(patches.Rectangle((x, y), w, h, facecolor='#434343', edgecolor='black', lw=1, zorder=7))
                # Vẽ dấu X cho tiếp xúc
                ax.plot([x, x + w], [y, y + h], color='#d9d9d9', lw=1, zorder=8)
                ax.plot([x, x + w], [y + h, y], color='#d9d9d9', lw=1, zorder=8)
                
    # 8. Metal1
    if 'metal1' in layers:
        for x, y, w, h in layers['metal1']:
            ax.add_patch(patches.Rectangle((x, y), w, h, facecolor='#6fa8dc', edgecolor='#0b5394', alpha=0.55, lw=1.5, zorder=9, label='Metal1'))
            
    # Khung tế bào chuẩn (Cell boundary)
    cell_w, cell_h = 2.000, 3.600
    ax.add_patch(patches.Rectangle((0, 0), cell_w, cell_h, fill=False, edgecolor='#1c4587', lw=2.5, ls='--', zorder=15))
    
    # Gắn nhãn các Pin
    pin_colors = {'GND': '#0b5394', 'VDD': '#cc0000', 'A': '#274e13', 'Y': '#741b47'}
    for x1, y1, x2, y2, text, l_name in labels:
        cx = (x1 + x2) / 2
        cy = (y1 + y2) / 2
        color = pin_colors.get(text, '#1155cc')
        ax.annotate(f"Pin: {text}", xy=(cx, cy), xytext=(cx + 0.15, cy + (0.15 if cy < 3.0 else -0.25)),
                    fontsize=12, fontweight='bold', color=color,
                    bbox=dict(boxstyle="round,pad=0.3", fc="#ffffff", ec=color, lw=1.5, alpha=0.9),
                    arrowprops=dict(arrowstyle="->", connectionstyle="arc3,rad=.1", color=color, lw=1.5),
                    zorder=20)
                    
    # Kích thước và thông số chú thích hình học
    ax.annotate(r"$H_{cell} = 3.600\ \mu\mathrm{m}$", xy=(-0.05, 1.800), xytext=(-0.45, 1.800),
                ha='center', va='center', rotation=90, fontsize=12, fontweight='bold', color='#1c4587',
                arrowprops=dict(arrowstyle="<->", color='#1c4587', lw=2), zorder=20)
    ax.annotate(r"$W_{cell} = 2.000\ \mu\mathrm{m}$", xy=(1.000, -0.05), xytext=(1.000, -0.30),
                ha='center', va='center', fontsize=12, fontweight='bold', color='#1c4587',
                arrowprops=dict(arrowstyle="<->", color='#1c4587', lw=2), zorder=20)
                
    # Chú thích linh kiện
    ax.annotate(r"PMOS" + "\n" + r"$W_p=0.840\ \mu\mathrm{m}$" + "\n" + r"$L_p=0.150\ \mu\mathrm{m}$", xy=(1.375, 2.120), xytext=(1.85, 2.40),
                fontsize=10, fontweight='bold', color='#741b47',
                bbox=dict(boxstyle="square,pad=0.2", fc="#f4cccc", ec='#741b47', lw=1.2),
                arrowprops=dict(arrowstyle="->", color='#741b47', lw=1.2), zorder=20)

    ax.annotate(r"NMOS" + "\n" + r"$W_n=0.420\ \mu\mathrm{m}$" + "\n" + r"$L_n=0.150\ \mu\mathrm{m}$", xy=(1.375, 0.860), xytext=(1.85, 0.60),
                fontsize=10, fontweight='bold', color='#274e13',
                bbox=dict(boxstyle="square,pad=0.2", fc="#d9ead3", ec='#274e13', lw=1.2),
                arrowprops=dict(arrowstyle="->", color='#274e13', lw=1.2), zorder=20)
                
    ax.annotate(r"VDD Rail (Metal1)" + "\n" + r"$Y=[3.120, 3.600]\ \mu\mathrm{m}$", xy=(0.5, 3.36), xytext=(0.5, 3.75),
                ha='center', fontsize=9, fontweight='bold', color='#cc0000',
                bbox=dict(boxstyle="square,pad=0.2", fc="#fce5cd", ec='#cc0000', lw=1),
                arrowprops=dict(arrowstyle="->", color='#cc0000', lw=1), zorder=20)

    ax.annotate(r"GND Rail (Metal1)" + "\n" + r"$Y=[0.000, 0.480]\ \mu\mathrm{m}$", xy=(0.5, 0.24), xytext=(0.5, -0.55),
                ha='center', fontsize=9, fontweight='bold', color='#0b5394',
                bbox=dict(boxstyle="square,pad=0.2", fc="#cfe2f3", ec='#0b5394', lw=1),
                arrowprops=dict(arrowstyle="->", color='#0b5394', lw=1), zorder=20)

    # Cấu hình trục
    ax.set_xlim(-0.6, 2.5)
    ax.set_ylim(-0.7, 4.0)
    ax.set_aspect('equal')
    ax.set_xlabel(r"Tọa độ X ($\mu\mathrm{m}$)", fontsize=11, fontweight='bold')
    ax.set_ylabel(r"Tọa độ Y ($\mu\mathrm{m}$)", fontsize=11, fontweight='bold')
    ax.set_title("Layout Chuẩn Tế Bào cell_inv (SKY130A)\nDRC: 0 Lỗi (drc(full)) | LVS: Match Uniquely", fontsize=14, fontweight='bold', pad=15)
    ax.grid(True, which='both', color='#e0e0e0', linestyle=':', lw=0.8)
    
    # Legend tùy biến
    legend_elements = [
        patches.Patch(facecolor='#ffe599', edgecolor='#d6b656', label='N-well'),
        patches.Patch(facecolor='#ea9999', edgecolor='#cc0000', label='P-diffusion (PMOS active)'),
        patches.Patch(facecolor='#93c47d', edgecolor='#38761d', label='N-diffusion (NMOS active)'),
        patches.Patch(facecolor='#a4c2f4', edgecolor='#3c78d8', label='N-tap (Well tap VDD)'),
        patches.Patch(facecolor='#b6d7a8', edgecolor='#6aa84f', label='P-tap (Substrate tap GND)'),
        patches.Patch(facecolor='#e06666', edgecolor='#990000', label='Polysilicon (Gate)'),
        patches.Patch(facecolor='#76a5af', edgecolor='#134f5c', label='Local Interconnect (li1)'),
        patches.Patch(facecolor='#6fa8dc', edgecolor='#0b5394', label='Metal1 (Rails & Pins)'),
        Line2D([0], [0], marker='s', color='#434343', label='Contacts (licon/mcon)', markerfacecolor='#434343', markersize=8)
    ]
    ax.legend(handles=legend_elements, loc='upper right', bbox_to_anchor=(1.35, 1.0), fontsize=9, frameon=True, shadow=True)
    
    os.makedirs(os.path.dirname(OUT_PNG), exist_ok=True)
    plt.tight_layout()
    plt.savefig(OUT_PNG, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"PASS: Đã xuất ảnh layout: {OUT_PNG} ({os.path.getsize(OUT_PNG)} bytes)")

if __name__ == '__main__':
    plot_layout()
