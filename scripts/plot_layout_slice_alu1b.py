#!/usr/bin/env python3
"""
scripts/plot_layout_slice_alu1b.py

Vẽ layout phân cấp trực quan cho slice_alu1b từ layout/slice/slice_alu1b.mag
và các subcell trong layout/cell/*.mag.
Xuất ảnh: reports/t37_slice_alu1b_layout.png
"""

import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.lines import Line2D

SLICE_MAG = "layout/slice/slice_alu1b.mag"
CELL_DIR = "layout/cell"
OUT_PNG = "reports/t37_slice_alu1b_layout.png"
SCALE = 0.005  # 1 internal unit = 0.005 um


def parse_mag(filepath):
    layers = {}
    current_layer = None
    labels = []
    subcells = []

    with open(filepath, "r") as f:
        for raw in f:
            line = raw.strip()
            if not line:
                continue
            if line.startswith("<<") and line.endswith(">>"):
                current_layer = line[2:-2].strip()
                layers.setdefault(current_layer, [])
            elif line.startswith("rect") and current_layer and current_layer not in ("checkpaint", "end"):
                parts = line.split()
                if len(parts) >= 5:
                    x1, y1, x2, y2 = [int(p) * SCALE for p in parts[1:5]]
                    layers[current_layer].append((x1, y1, x2 - x1, y2 - y1))
            elif line.startswith("use "):
                parts = line.split()
                subcells.append({"cell": parts[1], "inst": parts[2], "x": 0.0, "y": 0.0})
            elif line.startswith("transform ") and subcells:
                parts = line.split()
                subcells[-1]["x"] = int(parts[3]) * SCALE
                subcells[-1]["y"] = int(parts[6]) * SCALE
            elif line.startswith("rlabel"):
                parts = line.split()
                if len(parts) >= 7:
                    layer_name = parts[1]
                    x1, y1, x2, y2 = [int(p) * SCALE for p in parts[2:6]]
                    text = parts[7] if len(parts) > 7 else parts[6]
                    labels.append((x1, y1, x2, y2, text, layer_name))
    return layers, labels, subcells


CELL_CACHE = {}


def load_cell(cell_name):
    if cell_name not in CELL_CACHE:
        path = os.path.join(CELL_DIR, f"{cell_name}.mag")
        CELL_CACHE[cell_name] = parse_mag(path)
    return CELL_CACHE[cell_name]


def collect_rects(cell_data, dx=0.0, dy=0.0, out=None):
    if out is None:
        out = {}
    layers, _, subcells = cell_data
    for lay, rects in layers.items():
        if lay in ("checkpaint", "end", "labels"):
            continue
        bucket = out.setdefault(lay, [])
        for x, y, w, h in rects:
            bucket.append((x + dx, y + dy, w, h))
    for sc in subcells:
        collect_rects(load_cell(sc["cell"]), dx + sc["x"], dy + sc["y"], out)
    return out


SUBCELL_BOXES = [
    # Row 1 (Y=0.000)
    (2.000, 0.000, 12.000, 3.600, "Xxor_b (cell_xor2)"),
    (14.000, 0.000, 33.000, 3.600, "Xfa (cell_fa)"),
    # Row 2 (Y=6.000)
    (2.000, 6.000, 3.000, 3.600, "Xnand_and"),
    (5.000, 6.000, 2.000, 3.600, "Xinv_and"),
    (7.000, 6.000, 3.000, 3.600, "Xnor_or"),
    (10.000, 6.000, 2.000, 3.600, "Xinv_or"),
    (12.000, 6.000, 12.000, 3.600, "Xxor_log (cell_xor2)"),
    (24.000, 6.000, 2.000, 3.600, "Xinv_not"),
    # Row 3 (Y=14.000)
    (2.000, 14.000, 4.900, 3.600, "Xmux_01"),
    (6.900, 14.000, 4.900, 3.600, "Xmux_10"),
    (11.800, 14.000, 4.900, 3.600, "Xmux_11"),
    (16.700, 14.000, 4.900, 3.600, "Xmux_l2_0"),
    (21.600, 14.000, 4.900, 3.600, "Xmux_l2_1"),
    (26.500, 14.000, 4.900, 3.600, "Xmux_l3"),
    (31.400, 14.000, 2.000, 3.600, "Xbuf1"),
    (33.400, 14.000, 2.000, 3.600, "Xbuf2"),
]


def plot_layout():
    os.makedirs(os.path.dirname(OUT_PNG), exist_ok=True)
    top_layers, top_labels, top_subcells = parse_mag(SLICE_MAG)
    all_rects = collect_rects((top_layers, top_labels, top_subcells))

    fig, ax = plt.subplots(figsize=(20, 9.5), dpi=180)
    ax.set_facecolor("#fafafa")

    # Background bands for rows & routing channels
    row_bands = [
        (0.0, 3.6, "#eef4fa", "Row 1: Arithmetic (Y=0.0..3.6)"),
        (3.6, 6.0, "#f9f9f9", "Channel 1"),
        (6.0, 9.6, "#eef7ee", "Row 2: Logic (Y=6.0..9.6)"),
        (9.6, 14.0, "#f9f9f9", "Channel 2 (7 tracks)"),
        (14.0, 17.6, "#fdf3eb", "Row 3: MUX 8:1 + Buf (Y=14.0..17.6)"),
        (17.6, 20.0, "#f9f9f9", "Channel 3 (Select)"),
    ]
    for y0, y1, col, rlabel in row_bands:
        ax.add_patch(patches.Rectangle((0.0, y0), 49.0, y1 - y0, facecolor=col, edgecolor="none", zorder=0))
        ax.text(48.8, (y0 + y1) / 2, rlabel, fontsize=7.5, color="#555555", ha="right", va="center", zorder=1)

    layer_styles = [
        ("nwell", "#fff2cc", "none", 0.30, 1),
        ("ndiff", "#93c47d", "none", 0.45, 2),
        ("pdiff", "#ea9999", "none", 0.45, 2),
        ("poly", "#e06666", "none", 0.55, 3),
        ("locali", "#76a5af", "none", 0.45, 4),
        ("metal1", "#3d85c6", "#1c4587", 0.50, 5),
        ("metal2", "#8e7cc3", "#351c75", 0.72, 6),
        ("metal3", "#e69138", "#783f04", 0.78, 7),
        ("metal4", "#cc0000", "#660000", 0.90, 8),
        ("via1", "#351c75", "none", 0.95, 9),
        ("via2", "#b45f06", "none", 0.95, 10),
        ("via3", "#000000", "none", 1.00, 11),
    ]

    for lay, fc, ec, alpha, z in layer_styles:
        rects = all_rects.get(lay, [])
        lw = 0.25 if ec != "none" else 0.0
        for x, y, w, h in rects:
            ax.add_patch(patches.Rectangle((x, y), w, h, facecolor=fc, edgecolor=ec, linewidth=lw, alpha=alpha, zorder=z))

    # Draw subcell boundary boxes and names
    for x, y, w, h, name in SUBCELL_BOXES:
        ax.add_patch(patches.Rectangle((x, y), w, h, facecolor="none", edgecolor="#222222", linewidth=0.9, linestyle="--", zorder=12))
        ax.text(x + w / 2.0, y + 0.62, name, fontsize=6.5, fontweight="bold", color="#111111",
                ha="center", va="bottom", bbox=dict(boxstyle="round,pad=0.15", facecolor="white", edgecolor="#999999", alpha=0.82, lw=0.4), zorder=13)

    # Highlight 15 external ports with non-overlapping callouts
    port_offsets = {
        "GND": (-0.6, -1.1),
        "VDD": (-0.6, 17.85),
        "A": (-1.5, 4.10),
        "B": (-1.5, 4.85),
        "Cin": (30.6, -1.1),
        "Cout": (45.872, -1.1),
        "A_prev": (13.085, 13.0),
        "A_next": (16.065, 13.0),
        "Result": (37.5, 15.35),
        "S0": (3.775, 20.6),
        "S0B": (7.2, 20.6),
        "S1": (18.475, 20.6),
        "S1B": (22.0, 20.6),
        "S2": (28.275, 20.6),
        "S2B": (31.8, 20.6),
    }

    for x1, y1, x2, y2, pname, play in top_labels:
        xc = (x1 + x2) / 2.0
        yc = (y1 + y2) / 2.0
        if pname == "GND":
            xc, yc = 0.500, 0.240
        elif pname == "VDD":
            xc, yc = 1.200, 17.360
        ax.plot(xc, yc, marker="o", markersize=4.5, color="#000000", markerfacecolor="#ffff00", zorder=14)
        tx, ty = port_offsets.get(pname, (xc, yc + 1.0))
        ax.annotate(
            f"{pname} ({play})\n({xc:.2f}, {yc:.2f})",
            xy=(xc, yc),
            xytext=(tx, ty),
            fontsize=6.5,
            fontweight="bold",
            color="#000000",
            ha="center",
            va="center",
            bbox=dict(boxstyle="round,pad=0.2", facecolor="#fff9c4", edgecolor="#333333", lw=0.7),
            arrowprops=dict(arrowstyle="->", color="#333333", lw=0.8),
            zorder=15,
        )

    # Bounding frame & dimension annotations
    ax.add_patch(patches.Rectangle((0.0, 0.0), 49.0, 20.0, facecolor="none", edgecolor="#000000", linewidth=1.3, zorder=13))
    ax.annotate("", xy=(49.0, -2.0), xytext=(0.0, -2.0), arrowprops=dict(arrowstyle="<->", lw=1.2, color="#000000"))
    ax.text(24.5, -2.4, "W_slice = 49.000 µm", ha="center", va="top", fontsize=9, fontweight="bold")
    ax.annotate("", xy=(50.3, 20.0), xytext=(50.3, 0.0), arrowprops=dict(arrowstyle="<->", lw=1.2, color="#000000"))
    ax.text(50.8, 10.0, "H_slice = 20.000 µm", ha="left", va="center", rotation=90, fontsize=9, fontweight="bold")

    legend_items = [
        patches.Patch(facecolor="#3d85c6", edgecolor="#1c4587", alpha=0.7, label="metal1 (Rails / Cell pins)"),
        patches.Patch(facecolor="#8e7cc3", edgecolor="#351c75", alpha=0.8, label="metal2 (Horiz. channels & power straps)"),
        patches.Patch(facecolor="#e69138", edgecolor="#783f04", alpha=0.85, label="metal3 (Vert. trunks & cell_fa tracks)"),
        patches.Patch(facecolor="#cc0000", edgecolor="#660000", alpha=0.9, label="metal4 (cell_fa bridges & Select ports)"),
        Line2D([0], [0], marker="o", color="w", label="15 External Ports", markerfacecolor="#ffff00", markeredgecolor="#000000", markersize=7),
    ]
    ax.legend(handles=legend_items, loc="upper right", fontsize=7.5, framealpha=0.95, ncol=2)

    ax.set_xlim(-3.2, 52.2)
    ax.set_ylim(-3.2, 22.0)
    ax.set_aspect("equal")
    ax.set_xlabel("X (µm)", fontsize=10)
    ax.set_ylabel("Y (µm)", fontsize=10)
    ax.set_title(
        "slice_alu1b Hierarchical Layout (SKY130A) — 16 Subcells / 118 MOSFETs / 15 Ports | 49.000 × 20.000 µm | DRC: 0 | LVS: MATCH",
        fontsize=11.5, fontweight="bold", pad=12
    )
    ax.grid(True, linestyle=":", alpha=0.35, color="#888888")

    plt.tight_layout()
    plt.savefig(OUT_PNG, dpi=180)
    plt.close(fig)
    print(f"Saved {OUT_PNG} ({os.path.getsize(OUT_PNG)} bytes)")


if __name__ == "__main__":
    plot_layout()
