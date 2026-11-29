#!/usr/bin/env python3
"""
scripts/plot_layout_cell_mux2.py

Script vẽ layout trực quan cho cell_mux2 từ file layout/cell/cell_mux2.mag.
Xuất ảnh: reports/t35_cell_mux2_layout.png
"""

import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.lines import Line2D

MAG_FILE = "layout/cell/cell_mux2.mag"
OUT_PNG = "reports/t35_cell_mux2_layout.png"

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
            elif line.startswith("rect") and current_layer and current_layer not in ("checkpaint", "end"):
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
    
    fig, ax = plt.subplots(figsize=(15, 12), dpi=300)
    
    # 1. N-well
    if 'nwell' in layers:
        for x, y, w, h in layers['nwell']:
            ax.add_patch(patches.Rectangle((x, y), w, h, facecolor='#ffe599', edgecolor='#d6b656', alpha=0.35, lw=1.5, zorder=1, label='N-well'))
            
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
            ax.add_patch(patches.Rectangle((x, y), w, h, facecolor='#93c47d', edgecolor='#38761d', alpha=0.55, lw=1, zorder=3, label='N-diff'))
    if 'pdiff' in layers:
        for x, y, w, h in layers['pdiff']:
            ax.add_patch(patches.Rectangle((x, y), w, h, facecolor='#ea9999', edgecolor='#cc0000', alpha=0.55, lw=1, zorder=3, label='P-diff'))
            
    # 4. Channel gate regions (nmos, pmos)
    if 'nmos' in layers:
        for x, y, w, h in layers['nmos']:
            ax.add_patch(patches.Rectangle((x, y), w, h, facecolor='#e69138', edgecolor='#b45f06', hatch='//', alpha=0.75, lw=1.5, zorder=4, label='NMOS gate'))
    if 'pmos' in layers:
        for x, y, w, h in layers['pmos']:
            ax.add_patch(patches.Rectangle((x, y), w, h, facecolor='#c27ba0', edgecolor='#741b47', hatch='//', alpha=0.75, lw=1.5, zorder=4, label='PMOS gate'))
            
    # 5. Polysilicon
    if 'poly' in layers:
        for x, y, w, h in layers['poly']:
            ax.add_patch(patches.Rectangle((x, y), w, h, facecolor='#e06666', edgecolor='#990000', alpha=0.7, lw=1, zorder=5, label='Polysilicon'))
            
    # 6. Local interconnect (locali)
    if 'locali' in layers:
        for x, y, w, h in layers['locali']:
            ax.add_patch(patches.Rectangle((x, y), w, h, facecolor='#76a5af', edgecolor='#134f5c', alpha=0.65, lw=1, zorder=6, label='Local Interconnect (li1)'))
            
    # 7. Contacts (ndiffc, pdiffc, polycont, psubdiffcont, nsubdiffcont, viali)
    contact_layers = ['ndiffc', 'pdiffc', 'polycont', 'psubdiffcont', 'nsubdiffcont', 'viali']
    for cl in contact_layers:
        if cl in layers:
            for x, y, w, h in layers[cl]:
                ax.add_patch(patches.Rectangle((x, y), w, h, facecolor='#434343', edgecolor='black', lw=0.8, zorder=7))
                ax.plot([x, x + w], [y, y + h], color='#d9d9d9', lw=0.8, zorder=8)
                ax.plot([x, x + w], [y + h, y], color='#d9d9d9', lw=0.8, zorder=8)
                
    # 8. Metal1
    if 'metal1' in layers:
        for x, y, w, h in layers['metal1']:
            ax.add_patch(patches.Rectangle((x, y), w, h, facecolor='#6fa8dc', edgecolor='#0b5394', alpha=0.6, lw=1.2, zorder=9, label='Metal1'))
            
    # 9. Via1
    if 'via1' in layers:
        for x, y, w, h in layers['via1']:
            ax.add_patch(patches.Rectangle((x, y), w, h, facecolor='#674ea7', edgecolor='#351c75', lw=1, zorder=10, label='Via1'))
            ax.plot([x, x + w], [y, y + h], color='#ffffff', lw=1.2, zorder=11)
            ax.plot([x, x + w], [y + h, y], color='#ffffff', lw=1.2, zorder=11)

    # 10. Metal2
    if 'metal2' in layers:
        for x, y, w, h in layers['metal2']:
            ax.add_patch(patches.Rectangle((x, y), w, h, facecolor='#b4a7d6', edgecolor='#351c75', alpha=0.65, lw=1.5, zorder=12, label='Metal2'))
            
    # Khung tế bào chuẩn (Cell boundary)
    cell_w, cell_h = 4.900, 3.600
    ax.add_patch(patches.Rectangle((0, 0), cell_w, cell_h, fill=False, edgecolor='#1c4587', lw=2.5, ls='--', zorder=15))
    
    # Gắn nhãn các Pin
    pin_colors = {
        'GND': '#0b5394',
        'VDD': '#cc0000',
        'D0': '#274e13',
        'D1': '#bf9000',
        'Y': '#741b47',
        'S': '#0c343d',
        'SB': '#4c1130'
    }
    
    for x1, y1, x2, y2, text, l_name in labels:
        cx = (x1 + x2) / 2
        cy = (y1 + y2) / 2
        color = pin_colors.get(text, '#1155cc')
        
        # Tinh chỉnh vị trí chú thích pin
        if text == 'GND':
            ax.annotate(f"Pin: {text} (M1)", xy=(cx, cy), xytext=(cx, -0.45),
                        ha='center', fontsize=11, fontweight='bold', color=color,
                        bbox=dict(boxstyle="round,pad=0.3", fc="#ffffff", ec=color, lw=1.5, alpha=0.9),
                        arrowprops=dict(arrowstyle="->", connectionstyle="arc3,rad=0", color=color, lw=1.5),
                        zorder=20)
        elif text == 'VDD':
            ax.annotate(f"Pin: {text} (M1)", xy=(cx, cy), xytext=(cx, 3.85),
                        ha='center', fontsize=11, fontweight='bold', color=color,
                        bbox=dict(boxstyle="round,pad=0.3", fc="#ffffff", ec=color, lw=1.5, alpha=0.9),
                        arrowprops=dict(arrowstyle="->", connectionstyle="arc3,rad=0", color=color, lw=1.5),
                        zorder=20)
        elif text == 'D0':
            ax.annotate(f"Pin: {text} (M1)", xy=(cx, cy), xytext=(cx - 0.40, cy + 0.35),
                        ha='center', fontsize=11, fontweight='bold', color=color,
                        bbox=dict(boxstyle="round,pad=0.3", fc="#ffffff", ec=color, lw=1.5, alpha=0.9),
                        arrowprops=dict(arrowstyle="->", connectionstyle="arc3,rad=.15", color=color, lw=1.5),
                        zorder=20)
        elif text == 'Y':
            ax.annotate(f"Pin: {text} (M1)", xy=(cx, cy), xytext=(cx, cy + 0.45),
                        ha='center', fontsize=11, fontweight='bold', color=color,
                        bbox=dict(boxstyle="round,pad=0.3", fc="#ffffff", ec=color, lw=1.5, alpha=0.9),
                        arrowprops=dict(arrowstyle="->", connectionstyle="arc3,rad=0", color=color, lw=1.5),
                        zorder=20)
        elif text == 'D1':
            ax.annotate(f"Pin: {text} (M1)", xy=(cx, cy), xytext=(cx + 0.40, cy + 0.35),
                        ha='center', fontsize=11, fontweight='bold', color=color,
                        bbox=dict(boxstyle="round,pad=0.3", fc="#ffffff", ec=color, lw=1.5, alpha=0.9),
                        arrowprops=dict(arrowstyle="->", connectionstyle="arc3,rad=-.15", color=color, lw=1.5),
                        zorder=20)
        elif text == 'S':
            ax.annotate(f"Pin: {text} (M1)", xy=(cx, cy), xytext=(cx - 0.50, cy + 0.40),
                        ha='center', fontsize=11, fontweight='bold', color=color,
                        bbox=dict(boxstyle="round,pad=0.3", fc="#ffffff", ec=color, lw=1.5, alpha=0.9),
                        arrowprops=dict(arrowstyle="->", connectionstyle="arc3,rad=.15", color=color, lw=1.5),
                        zorder=20)
        elif text == 'SB':
            ax.annotate(f"Pin: {text} (M2)", xy=(cx, cy), xytext=(cx + 0.50, cy + 0.40),
                        ha='center', fontsize=11, fontweight='bold', color=color,
                        bbox=dict(boxstyle="round,pad=0.3", fc="#ffffff", ec=color, lw=1.5, alpha=0.9),
                        arrowprops=dict(arrowstyle="->", connectionstyle="arc3,rad=-.15", color=color, lw=1.5),
                        zorder=20)

    # Kích thước và thông số chú thích hình học
    ax.annotate(r"$H_{cell} = 3.600\ \mu\mathrm{m}$", xy=(-0.05, 1.800), xytext=(-0.55, 1.800),
                ha='center', va='center', rotation=90, fontsize=12, fontweight='bold', color='#1c4587',
                arrowprops=dict(arrowstyle="<->", color='#1c4587', lw=2), zorder=20)
    ax.annotate(r"$W_{cell} = 4.900\ \mu\mathrm{m}$", xy=(2.450, -0.05), xytext=(2.450, -0.45),
                ha='center', va='center', fontsize=12, fontweight='bold', color='#1c4587',
                arrowprops=dict(arrowstyle="<->", color='#1c4587', lw=2), zorder=20)

    # Chú thích cấu trúc Transmission Gate
    ax.annotate("TG0 (D0 ↔ Y)\nPMOS Gate = S\nNMOS Gate = SB",
                xy=(1.775, 1.400), xytext=(1.000, 1.400), ha='center', va='center',
                fontsize=9.5, fontweight='bold', color='#351c75',
                bbox=dict(boxstyle="square,pad=0.25", fc="#ede7f6", ec='#512da8', lw=1.2),
                arrowprops=dict(arrowstyle="->", color='#512da8', lw=1.2), zorder=20)

    ax.annotate("TG1 (D1 ↔ Y)\nPMOS Gate = SB\nNMOS Gate = S",
                xy=(3.775, 1.400), xytext=(4.400, 1.400), ha='center', va='center',
                fontsize=9.5, fontweight='bold', color='#351c75',
                bbox=dict(boxstyle="square,pad=0.25", fc="#ede7f6", ec='#512da8', lw=1.2),
                arrowprops=dict(arrowstyle="->", color='#512da8', lw=1.2), zorder=20)

    # Chú thích đường nhảy cầu Net SB (Metal2 qua Via1)
    ax.annotate("Cầu Metal2 (Net SB)\nTránh cắt Net S trên Metal1",
                xy=(2.275, 2.300), xytext=(2.275, 2.650), ha='center', va='center',
                fontsize=9, fontweight='bold', color='#4a148c',
                bbox=dict(boxstyle="square,pad=0.2", fc="#f3e5f5", ec='#4a148c', lw=1),
                arrowprops=dict(arrowstyle="->", color='#4a148c', lw=1), zorder=20)

    # Chú thích đường nối ngang Net S (Metal1)
    ax.annotate("Đường nối Net S (Metal1)\nNối PMOS Left ↔ NMOS Right",
                xy=(2.700, 1.730), xytext=(3.300, 0.400), ha='center', va='center',
                fontsize=9, fontweight='bold', color='#0b5394',
                bbox=dict(boxstyle="square,pad=0.2", fc="#e1f5fe", ec='#0288d1', lw=1),
                arrowprops=dict(arrowstyle="->", connectionstyle="arc3,rad=.2", color='#0288d1', lw=1), zorder=20)

    ax.set_xlim(-0.8, 5.7)
    ax.set_ylim(-0.8, 4.3)
    ax.set_aspect('equal')
    ax.set_xlabel(r"Tọa độ X ($\mu\mathrm{m}$)", fontsize=11, fontweight='bold')
    ax.set_ylabel(r"Tọa độ Y ($\mu\mathrm{m}$)", fontsize=11, fontweight='bold')
    ax.set_title("Layout Leaf Cell cell_mux2 (Transmission Gate MUX 2:1, SKY130A)\nDRC: 0 Lỗi (drc(full)) | LVS: Match Uniquely (4 MOSFETs, 7 Pins)",
                 fontsize=13, fontweight='bold', pad=15)
    ax.grid(True, which='both', color='#e0e0e0', linestyle=':', lw=0.8)

    legend_elements = [
        patches.Patch(facecolor='#ffe599', edgecolor='#d6b656', label='N-well (VDD substrate)'),
        patches.Patch(facecolor='#ea9999', edgecolor='#cc0000', label='P-diffusion (PMOS active)'),
        patches.Patch(facecolor='#93c47d', edgecolor='#38761d', label='N-diffusion (NMOS active)'),
        patches.Patch(facecolor='#a4c2f4', edgecolor='#3c78d8', label='N-tap (VDD well tap)'),
        patches.Patch(facecolor='#b6d7a8', edgecolor='#6aa84f', label='P-tap (GND substrate tap)'),
        patches.Patch(facecolor='#e06666', edgecolor='#990000', label='Polysilicon (TG Gates)'),
        patches.Patch(facecolor='#76a5af', edgecolor='#134f5c', label='Locali (li1 contacts & straps)'),
        patches.Patch(facecolor='#6fa8dc', edgecolor='#0b5394', label='Metal1 (Rails, D0/D1/Y, Net S)'),
        patches.Patch(facecolor='#b4a7d6', edgecolor='#351c75', label='Metal2 (Bridge Net SB)'),
        Line2D([0], [0], marker='s', color='#434343', label='Contacts (licon/mcon)', markerfacecolor='#434343', markersize=7),
        Line2D([0], [0], marker='s', color='#674ea7', label='Via1 (M1 ↔ M2)', markerfacecolor='#674ea7', markersize=8)
    ]
    ax.legend(handles=legend_elements, loc='upper right', bbox_to_anchor=(1.32, 1.0), fontsize=9, frameon=True, shadow=True)

    os.makedirs(os.path.dirname(OUT_PNG), exist_ok=True)
    plt.tight_layout()
    plt.savefig(OUT_PNG, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"PASS: Đã xuất ảnh layout: {OUT_PNG} ({os.path.getsize(OUT_PNG)} bytes)")

if __name__ == '__main__':
    plot_layout()
