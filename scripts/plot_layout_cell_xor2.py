#!/usr/bin/env python3
"""
scripts/plot_layout_cell_xor2.py

Script vẽ layout trực quan cho cell_xor2 từ layout/cell/cell_xor2.mag
và các subcell layout/cell/cell_nand2.mag.
Xuất ảnh: reports/t34_cell_xor2_layout.png
"""

import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.lines import Line2D

XOR_MAG = "layout/cell/cell_xor2.mag"
NAND_MAG = "layout/cell/cell_nand2.mag"
OUT_PNG = "reports/t34_cell_xor2_layout.png"

SCALE = 0.005  # 1 Magic unit = 0.005 um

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
            elif line.startswith("rect") and current_layer and current_layer not in ["checkpaint", "end"]:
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
                # transform r00 r01 tx r10 r11 ty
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

def plot_layout():
    os.makedirs(os.path.dirname(OUT_PNG), exist_ok=True)
    
    xor_layers, xor_labels, subcells = parse_mag(XOR_MAG)
    nand_layers, nand_labels, _ = parse_mag(NAND_MAG)
    
    fig, ax = plt.subplots(figsize=(20, 9), dpi=300)
    ax.set_facecolor('#1e1e1e')
    
    # 1. Vẽ các lớp nền của 4 subcell cell_nand2
    for inst in subcells:
        dx = inst["x"]
        dy = inst["y"]
        
        # N-well
        for (x, y, w, h) in nand_layers.get("nwell", []):
            rect = patches.Rectangle((x + dx, y + dy), w, h,
                                     facecolor='#3a4d39', edgecolor='#557a55',
                                     alpha=0.4, linewidth=0.5, zorder=1)
            ax.add_patch(rect)
            
        # P-tap & N-tap
        for (x, y, w, h) in nand_layers.get("ptap", []):
            rect = patches.Rectangle((x + dx, y + dy), w, h,
                                     facecolor='#6b4423', edgecolor='none',
                                     alpha=0.5, zorder=2)
            ax.add_patch(rect)
        for (x, y, w, h) in nand_layers.get("ntap", []):
            rect = patches.Rectangle((x + dx, y + dy), w, h,
                                     facecolor='#8c6239', edgecolor='none',
                                     alpha=0.5, zorder=2)
            ax.add_patch(rect)
            
        # P-diff & N-diff
        for (x, y, w, h) in nand_layers.get("pdiff", []):
            rect = patches.Rectangle((x + dx, y + dy), w, h,
                                     facecolor='#b33939', edgecolor='#d9534f',
                                     alpha=0.5, linewidth=0.5, zorder=3)
            ax.add_patch(rect)
        for (x, y, w, h) in nand_layers.get("ndiff", []):
            rect = patches.Rectangle((x + dx, y + dy), w, h,
                                     facecolor='#2b6cb0', edgecolor='#4299e1',
                                     alpha=0.5, linewidth=0.5, zorder=3)
            ax.add_patch(rect)
            
        # Poly
        for (x, y, w, h) in nand_layers.get("poly", []):
            rect = patches.Rectangle((x + dx, y + dy), w, h,
                                     facecolor='#d69e2e', edgecolor='#ecc94b',
                                     alpha=0.6, linewidth=0.5, zorder=4)
            ax.add_patch(rect)
            
        # Subcell Contacts (li1, mcon, etc.)
        for (x, y, w, h) in nand_layers.get("locali", []):
            rect = patches.Rectangle((x + dx, y + dy), w, h,
                                     facecolor='#805ad5', edgecolor='#9f7aea',
                                     alpha=0.4, linewidth=0.5, zorder=5)
            ax.add_patch(rect)
            
        # Subcell Metal1
        for (x, y, w, h) in nand_layers.get("metal1", []):
            rect = patches.Rectangle((x + dx, y + dy), w, h,
                                     facecolor='#3182ce', edgecolor='#63b3ed',
                                     alpha=0.4, linewidth=0.5, zorder=6)
            ax.add_patch(rect)
            
        # Ranh giới subcell
        cell_rect = patches.Rectangle((dx, dy), 3.000, 3.600,
                                      facecolor='none', edgecolor='#a0aec0',
                                      linestyle='--', linewidth=1.2, zorder=15)
        ax.add_patch(cell_rect)
        
        # Nhãn tên subcell instance
        ax.text(dx + 1.500, 0.05, f"{inst['inst']} (3.0µm)", color='#e2e8f0',
                fontsize=9, fontweight='bold', ha='center', va='bottom', zorder=25,
                bbox=dict(facecolor='#2d3748', edgecolor='#718096', boxstyle='round,pad=0.2', alpha=0.85))

    # 2. Vẽ các lớp cấp top của cell_xor2
    # Ray nguồn VDD & GND
    for (x, y, w, h) in xor_layers.get("metal1", []):
        if y >= 3.100 or (y + h) <= 0.500:
            rect = patches.Rectangle((x, y), w, h,
                                     facecolor='#2b6cb0', edgecolor='#63b3ed',
                                     alpha=0.65, linewidth=0.8, zorder=7)
            ax.add_patch(rect)
        else:
            # Metal1 stubs nội bộ
            rect = patches.Rectangle((x, y), w, h,
                                     facecolor='#4299e1', edgecolor='#90cdf4',
                                     alpha=0.85, linewidth=0.8, zorder=8)
            ax.add_patch(rect)
            
    # Via1
    for (x, y, w, h) in xor_layers.get("via1", []):
        rect = patches.Rectangle((x, y), w, h,
                                 facecolor='#ffffff', edgecolor='#000000',
                                 linewidth=0.8, zorder=12)
        ax.add_patch(rect)
        # Chữ X nhỏ thể hiện contact
        ax.plot([x, x + w], [y, y + h], color='#2d3748', linewidth=0.6, zorder=13)
        ax.plot([x, x + w], [y + h, y], color='#2d3748', linewidth=0.6, zorder=13)
        
    # Metal2 tracks
    for (x, y, w, h) in xor_layers.get("metal2", []):
        # Chọn màu sắc phân biệt theo track Y
        cy = y + h / 2.0
        if cy > 2.5:
            # Track B (Y ~ 2.78 um)
            track_color = '#dd6b20'  # Cam đậm
            edge_color = '#ed8936'
            net_name = "Net B (Track 1)"
        elif cy > 2.0:
            # Track net1 (Y ~ 2.30 um)
            track_color = '#38a169'  # Xanh lá
            edge_color = '#48bb78'
            net_name = "Net n1 (Track 2)"
        elif cy > 1.5:
            # Track net2 (Y ~ 1.82 um)
            track_color = '#d53f8c'  # Hồng tím
            edge_color = '#ed64a6'
            net_name = "Net n2 (Track 3)"
        elif x < 6.5:
            # Track A (Y ~ 0.86 um, X < 6.5)
            track_color = '#319795'  # Xanh mòng két (teal)
            edge_color = '#4fd1c5'
            net_name = "Net A (Track 4)"
        else:
            # Track net3 (Y ~ 0.86 um, X > 6.5)
            track_color = '#d69e2e'  # Vàng đất
            edge_color = '#ecc94b'
            net_name = "Net n3 (Track 5)"
            
        rect = patches.Rectangle((x, y), w, h,
                                 facecolor=track_color, edgecolor=edge_color,
                                 alpha=0.90, linewidth=1.0, zorder=10)
        ax.add_patch(rect)

    # 3. Vẽ nhãn Port chính
    port_boxes = [
        {"name": "GND", "x": 6.000, "y": 0.240, "color": "#000000", "bg": "#48bb78"},
        {"name": "VDD", "x": 6.000, "y": 3.360, "color": "#000000", "bg": "#f56565"},
        {"name": "A",   "x": 4.100, "y": 0.860, "color": "#ffffff", "bg": "#319795"},
        {"name": "B",   "x": 4.065, "y": 2.780, "color": "#ffffff", "bg": "#dd6b20"},
        {"name": "Y",   "x": 10.872, "y": 1.305, "color": "#ffffff", "bg": "#805ad5"},
    ]
    
    for p in port_boxes:
        ax.text(p["x"], p["y"], f" Port {p['name']} ",
                color=p["color"], fontsize=11, fontweight='bold',
                ha='center', va='center', zorder=30,
                bbox=dict(facecolor=p["bg"], edgecolor='#ffffff',
                          boxstyle='round,pad=0.3', alpha=0.95))

    # Nhãn track chú thích
    ax.text(0.200, 2.780, "Track 1: Net B (metal2)", color='#ed8936', fontsize=9, fontweight='bold', va='center', zorder=20)
    ax.text(0.200, 2.300, "Track 2: Net n1 (metal2)", color='#48bb78', fontsize=9, fontweight='bold', va='center', zorder=20)
    ax.text(0.200, 1.820, "Track 3: Net n2 (metal2)", color='#ed64a6', fontsize=9, fontweight='bold', va='center', zorder=20)
    ax.text(0.200, 0.860, "Track 4: Net A (metal2)", color='#4fd1c5', fontsize=9, fontweight='bold', va='center', zorder=20)
    ax.text(11.800, 0.860, "Track 5: Net n3 (metal2)", color='#ecc94b', fontsize=9, fontweight='bold', ha='right', va='center', zorder=20)

    # Khung biên cell 12.000 x 3.600 um
    boundary = patches.Rectangle((0, 0), 12.000, 3.600,
                                 facecolor='none', edgecolor='#e2e8f0',
                                 linewidth=2.0, zorder=20)
    ax.add_patch(boundary)
    
    # Thiết lập trục tọa độ
    ax.set_xlim(-0.5, 12.5)
    ax.set_ylim(-0.4, 4.0)
    ax.set_aspect('equal')
    
    ax.set_xticks([0, 1.5, 3.0, 4.5, 6.0, 7.5, 9.0, 10.5, 12.0])
    ax.set_yticks([0, 0.48, 1.07, 1.45, 1.70, 2.54, 3.12, 3.60])
    ax.grid(True, which='both', color='#4a5568', linestyle=':', linewidth=0.5, alpha=0.6)
    
    ax.tick_params(colors='#e2e8f0', labelsize=9)
    for spine in ax.spines.values():
        spine.set_color('#718096')
        
    ax.set_xlabel('Tọa độ X (µm) — Chiều rộng W_cell = 12.000 µm (4× cell_nand2 abutment)',
                  color='#e2e8f0', fontsize=11, fontweight='bold', labelpad=8)
    ax.set_ylabel('Tọa độ Y (µm) — Chiều cao H_cell = 3.600 µm',
                  color='#e2e8f0', fontsize=11, fontweight='bold', labelpad=8)
    
    ax.set_title('LAYOUT PHÂN CẤP CELL_XOR2 (SKY130A, 1.8V)\n'
                 '4× cell_nand2 Abutment | 16 MOSFETs | 5 Ports (A, B, Y, VDD, GND) | DRC: 0 Lỗi | LVS: Match Uniquely',
                 color='#ffffff', fontsize=13, fontweight='bold', pad=12)

    # Chú giải Legend
    legend_elements = [
        patches.Patch(facecolor='#3a4d39', edgecolor='#557a55', label='N-well (Y=[1.45, 3.60])'),
        patches.Patch(facecolor='#b33939', edgecolor='#d9534f', label='PMOS Diff (W=0.84µm)'),
        patches.Patch(facecolor='#2b6cb0', edgecolor='#4299e1', label='NMOS Diff (W=0.42µm)'),
        patches.Patch(facecolor='#d69e2e', edgecolor='#ecc94b', label='Poly Gate (L=0.15µm)'),
        patches.Patch(facecolor='#4299e1', edgecolor='#90cdf4', label='Metal1 Feeders/Rails'),
        patches.Patch(facecolor='#ffffff', edgecolor='#000000', label='Via1 (0.26×0.26µm)'),
        patches.Patch(facecolor='#dd6b20', label='Metal2 Net B (Trk 1)'),
        patches.Patch(facecolor='#38a169', label='Metal2 Net n1 (Trk 2)'),
        patches.Patch(facecolor='#d53f8c', label='Metal2 Net n2 (Trk 3)'),
        patches.Patch(facecolor='#319795', label='Metal2 Net A (Trk 4)'),
        patches.Patch(facecolor='#d69e2e', label='Metal2 Net n3 (Trk 5)'),
    ]
    ax.legend(handles=legend_elements, loc='upper center', bbox_to_anchor=(0.5, -0.15),
              ncol=6, facecolor='#2d3748', edgecolor='#718096', fontsize=8, labelcolor='#ffffff')

    plt.tight_layout()
    plt.savefig(OUT_PNG, dpi=300, facecolor='#1e1e1e', edgecolor='none')
    plt.close()
    
    print(f"[OK] Đã xuất ảnh layout trực quan: {OUT_PNG} ({os.path.getsize(OUT_PNG)} bytes)")

if __name__ == "__main__":
    plot_layout()
