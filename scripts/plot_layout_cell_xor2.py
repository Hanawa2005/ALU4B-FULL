#!/usr/bin/env python3
"""
scripts/plot_layout_cell_xor2.py

Vẽ layout phân cấp chuẩn hóa cho cell_xor2 -> reports/t903/cell_xor2_layout.png.
Chuyển sang nền sáng đồng bộ; đặt nhãn Track và Port ngoài biên/vùng thoáng không bị thanh/via che.
"""

import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.lines import Line2D
from scripts.plot_common import (
    collect_cell_metadata, format_title, apply_light_theme,
    render_layers, draw_callout, draw_dim_bars, build_standard_legend, PIN_COLORS,
)

MAG_FILE = "layout/cell/cell_xor2.mag"
LAY_SPICE = "verification/lvs/cell_xor2_lay.spice"
DRC_RPT = "verification/drc/cell_xor2_drc.rpt"
LVS_RPT = "verification/lvs/cell_xor2_lvs.rpt"
OUT_PNG = "reports/t903/cell_xor2_layout.png"


def plot_layout():
    os.makedirs(os.path.dirname(OUT_PNG), exist_ok=True)
    meta = collect_cell_metadata("cell_xor2", MAG_FILE, LAY_SPICE, DRC_RPT, LVS_RPT)
    mag = meta["mag"]
    xmin, ymin, xmax, ymax = mag["bbox"]

    fig, ax = plt.subplots(figsize=(18.5, 7.6), dpi=220)
    apply_light_theme(ax, fig)

    # Giảm alpha lớp dưới một chút để 5 track Metal2 nổi bật sạch sẽ
    present = render_layers(ax, mag["all_rects"], draw_contact_x=False,
                            alpha_overrides={"metal1": 0.42, "metal2": 0.15})

    # Tô màu phân biệt 5 track Metal2 ở top cell_xor2
    track_styles = {
        "B":  ("#dd6b20", "#fce5cd", "Track 1 (M2): Net B = NAND input"),
        "n1": ("#274e13", "#d9ead3", "Track 2 (M2): Net n1 = NAND(A,B)"),
        "n2": ("#741b47", "#ead1dc", "Track 3 (M2): Net n2 = NAND(A,n1)"),
        "A":  ("#0c343d", "#d0e0e3", "Track 4 (M2 trái): Net A"),
        "n3": ("#783f04", "#fff2cc", "Track 5 (M2 phải): Net n3 = NAND(B,n1)"),
    }
    for x, y, w, h in mag["top"]["layers"].get("metal2", []):
        cy = y + 0.5 * h
        cx = x + 0.5 * w
        if cy > 2.5:
            key = "B"
        elif cy > 2.0:
            key = "n1"
        elif cy > 1.5:
            key = "n2"
        elif cx < 6.5:
            key = "A"
        else:
            key = "n3"
        ec, fc, _ = track_styles[key]
        ax.add_patch(patches.Rectangle((x, y), w, h, facecolor=fc, edgecolor=ec, lw=1.2, alpha=0.88, zorder=10))

    # Vẽ khung 4 subcell cell_nand2 + nhãn gọn ở dải Y = 3.76 (ngoài cell)
    subcell_roles = ["X1: n1=NAND(A,B)", "X2: n2=NAND(A,n1)", "X3: n3=NAND(B,n1)", "X4: Y=NAND(n2,n3)"]
    for idx, sc in enumerate(sorted(mag["subcells"], key=lambda s: s["dx"])):
        dx, dy = sc["dx"], sc["dy"]
        ax.add_patch(patches.Rectangle((dx, dy), 3.000, 3.600, fill=False, edgecolor="#555555", lw=1.1, ls=":", zorder=14))
        lbl = subcell_roles[idx] if idx < len(subcell_roles) else sc["inst"]
        ax.text(dx + 1.500, ymax + 0.14, lbl, ha="center", va="bottom", fontsize=8.0, fontweight="bold",
                color="#1c4587", bbox=dict(boxstyle="round,pad=0.18", fc="#eef4fa", ec="#6fa8dc", lw=0.8), zorder=20)

    # Khung tổng thể cell_xor2
    ax.add_patch(patches.Rectangle((xmin, ymin), xmax - xmin, ymax - ymin,
                                   fill=False, edgecolor="#1c4587", lw=2.0, zorder=15))

    # Đặt nhãn 5 Track hoàn toàn ngoài biên trái / phải -> KHÔNG BỊ THANH/VIA CHE
    draw_callout(ax, "Track 1: Net B", xy=(0.95, 2.78), xytext=(-1.15, 2.85),
                 color="#dd6b20", fc="#fce5cd", fontsize=8.5)
    draw_callout(ax, "Track 2: Net n1", xy=(1.75, 2.30), xytext=(-1.15, 2.05),
                 color="#274e13", fc="#d9ead3", fontsize=8.5)
    draw_callout(ax, "Track 4: Net A", xy=(2.48, 0.86), xytext=(-1.15, 0.86),
                 color="#0c343d", fc="#d0e0e3", fontsize=8.5)

    draw_callout(ax, "Track 3: Net n2", xy=(11.72, 1.82), xytext=(xmax + 1.15, 2.35),
                 color="#741b47", fc="#ead1dc", fontsize=8.5)
    draw_callout(ax, "Track 5: Net n3", xy=(10.18, 0.86), xytext=(xmax + 1.15, 0.42),
                 color="#783f04", fc="#fff2cc", fontsize=8.5)

    # Đặt nhãn 5 Port hoàn toàn ngoài biên trên / dưới / phải
    port_pos = {
        "B":   (3.400, 4.52, 0.0, "#fce5cd"),
        "VDD": (6.150, 4.52, 0.0, "#f4cccc"),
        "A":   (4.100, -0.52, 0.0, "#d0e0e3"),
        "GND": (8.500, -0.52, 0.0, "#cfe2f3"),
        "Y":   (xmax + 1.15, 1.32, 0.0, "#ffffff"),
    }
    for lab in mag["labels"]:
        name = lab["name"]
        cx, cy = lab["xc"], lab["yc"]
        col = PIN_COLORS.get(name, "#1155cc")
        ax.plot(cx, cy, marker="o", markersize=4.5, color="#000000", markerfacecolor="#ffff00", zorder=24)
        tx, ty, rad, fc = port_pos.get(name, (xmax + 1.15, cy, 0.0, "#ffffff"))
        draw_callout(ax, f"Port: {name} ({lab['layer']}) ({cx:.2f}, {cy:.2f})",
                     xy=(cx, cy), xytext=(tx, ty), color=col, fc=fc, fontsize=8.8, rad=rad)

    draw_dim_bars(ax, xmin, ymin, xmax, ymax, y_wbar=-1.08, x_hbar=-2.25,
                  fontsize=9.8, h_text_offset=-0.12, w_text_offset=-0.12)

    ax.set_xlim(xmin - 2.95, xmax + 2.35)
    ax.set_ylim(ymin - 1.55, ymax + 1.35)
    ax.set_aspect("equal")
    ax.set_xlabel("Tọa độ X (µm)", fontsize=10, fontweight="bold")
    ax.set_ylabel("Tọa độ Y (µm)", fontsize=10, fontweight="bold")
    ax.set_title(format_title(meta, "4× NAND2 Abutment"), fontsize=12.0, fontweight="bold", pad=12)

    present_leg = present - {"metal2"}
    extra = [
        patches.Patch(facecolor="#fce5cd", edgecolor="#dd6b20", label="M2 Track 1: Net B"),
        patches.Patch(facecolor="#d9ead3", edgecolor="#274e13", label="M2 Track 2: Net n1"),
        patches.Patch(facecolor="#ead1dc", edgecolor="#741b47", label="M2 Track 3: Net n2"),
        patches.Patch(facecolor="#d0e0e3", edgecolor="#0c343d", label="M2 Track 4: Net A"),
        patches.Patch(facecolor="#fff2cc", edgecolor="#783f04", label="M2 Track 5: Net n3"),
        Line2D([0], [0], marker="o", color="#ffffff", markerfacecolor="#ffff00",
               markeredgecolor="#000000", markersize=7, label="5 External Ports"),
    ]
    build_standard_legend(ax, present_leg, extra_entries=extra, loc="upper center",
                          bbox_to_anchor=(0.5, -0.14), ncol=5, fontsize=8.3)

    plt.tight_layout()
    plt.savefig(OUT_PNG, dpi=220, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved {OUT_PNG} ({os.path.getsize(OUT_PNG)} bytes)")


if __name__ == "__main__":
    plot_layout()
