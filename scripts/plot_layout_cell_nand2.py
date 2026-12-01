#!/usr/bin/env python3
"""
scripts/plot_layout_cell_nand2.py

Vẽ layout trực quan chuẩn hóa cho cell_nand2 -> reports/t903/cell_nand2_layout.png.
Toàn bộ thông số kích thước, MOSFET, DRC, LVS đọc động qua scripts/plot_common.py.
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

MAG_FILE = "layout/cell/cell_nand2.mag"
LAY_SPICE = "verification/lvs/cell_nand2_lay.spice"
DRC_RPT = "verification/drc/cell_nand2_drc.rpt"
LVS_RPT = "verification/lvs/cell_nand2_lvs.rpt"
OUT_PNG = "reports/t903/cell_nand2_layout.png"


def plot_layout():
    os.makedirs(os.path.dirname(OUT_PNG), exist_ok=True)
    meta = collect_cell_metadata("cell_nand2", MAG_FILE, LAY_SPICE, DRC_RPT, LVS_RPT)
    mag = meta["mag"]
    xmin, ymin, xmax, ymax = mag["bbox"]

    fig, ax = plt.subplots(figsize=(12.5, 8.2), dpi=220)
    apply_light_theme(ax, fig)

    present = render_layers(ax, mag["all_rects"], draw_contact_x=True)

    ax.add_patch(patches.Rectangle((xmin, ymin), xmax - xmin, ymax - ymin,
                                   fill=False, edgecolor="#1c4587", lw=2.0, ls="--", zorder=16))

    # Gắn nhãn 5 Port hoàn toàn ngoài biên cell
    pin_pos = {
        "VDD": ((xmax + xmin) / 2.0, 4.08, 0.0, "#fce5cd"),
        "GND": ((xmax + xmin) / 2.0, -0.48, 0.0, "#cfe2f3"),
        "B":   (-0.92, 1.35, 0.0, "#ffffff"),
        "A":   (xmax + 0.92, 1.78, 0.0, "#ffffff"),
        "Y":   (xmax + 0.92, 0.95, 0.0, "#ffffff"),
    }
    for lab in mag["labels"]:
        name = lab["name"]
        cx, cy = lab["xc"], lab["yc"]
        col = PIN_COLORS.get(name, "#1155cc")
        ax.plot(cx, cy, marker="o", markersize=4.5, color="#000000", markerfacecolor="#ffff00", zorder=24)
        tx, ty, rad, fc = pin_pos.get(name, (xmax + 0.92, cy, 0.0, "#ffffff"))
        draw_callout(ax, f"Pin: {name} ({lab['layer']})\n({cx:.2f}, {cy:.2f})",
                     xy=(cx, cy), xytext=(tx, ty), color=col, fc=fc, fontsize=8.6, rad=rad)

    # Chú thích PMOS song song / NMOS nối tiếp ngoài biên phải (không chạm biên cell X=3.0)
    draw_callout(ax, "2× PMOS song song (VDD—B—Y—A—VDD)\nWp = 0.840 µm, Lp = 0.150 µm",
                 xy=(2.20, 2.120), xytext=(xmax + 1.75, 2.85),
                 color="#741b47", fc="#f4cccc", fontsize=8.3, rad=0.05)
    draw_callout(ax, "2× NMOS nối tiếp (GND—B—n1—A—Y)\nWn = 0.420 µm, Ln = 0.150 µm",
                 xy=(1.80, 0.860), xytext=(xmax + 1.75, 0.08),
                 color="#274e13", fc="#d9ead3", fontsize=8.3, rad=-0.05)

    draw_dim_bars(ax, xmin, ymin, xmax, ymax, y_wbar=-1.00, x_hbar=-1.75,
                  fontsize=9.8, h_text_offset=-0.10, w_text_offset=-0.12)

    ax.set_xlim(xmin - 2.25, xmax + 3.25)
    ax.set_ylim(ymin - 1.50, ymax + 0.95)
    ax.set_aspect("equal")
    ax.set_xlabel("Tọa độ X (µm)", fontsize=10, fontweight="bold")
    ax.set_ylabel("Tọa độ Y (µm)", fontsize=10, fontweight="bold")
    ax.set_title(format_title(meta, "2-Input NAND"), fontsize=11.5, fontweight="bold", pad=12)

    extra = [Line2D([0], [0], marker="o", color="#ffffff", markerfacecolor="#ffff00",
                    markeredgecolor="#000000", markersize=7, label="Tâm Port ngoài")]
    build_standard_legend(ax, present, extra_entries=extra, loc="center left",
                          bbox_to_anchor=(1.02, 0.5), ncol=1, fontsize=8.5)

    plt.tight_layout()
    plt.savefig(OUT_PNG, dpi=220, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved {OUT_PNG} ({os.path.getsize(OUT_PNG)} bytes)")


if __name__ == "__main__":
    plot_layout()
