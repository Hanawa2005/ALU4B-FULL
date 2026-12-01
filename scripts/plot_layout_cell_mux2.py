#!/usr/bin/env python3
"""
scripts/plot_layout_cell_mux2.py

Vẽ layout trực quan chuẩn hóa cho cell_mux2 -> reports/t903/cell_mux2_layout.png.
Khắc phục triệt để: tách Pin GND khỏi W_cell; không để hộp Cầu Metal2 đè Pin Y; toàn bộ nhãn đặt ngoài biên.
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

MAG_FILE = "layout/cell/cell_mux2.mag"
LAY_SPICE = "verification/lvs/cell_mux2_lay.spice"
DRC_RPT = "verification/drc/cell_mux2_drc.rpt"
LVS_RPT = "verification/lvs/cell_mux2_lvs.rpt"
OUT_PNG = "reports/t903/cell_mux2_layout.png"


def plot_layout():
    os.makedirs(os.path.dirname(OUT_PNG), exist_ok=True)
    meta = collect_cell_metadata("cell_mux2", MAG_FILE, LAY_SPICE, DRC_RPT, LVS_RPT)
    mag = meta["mag"]
    xmin, ymin, xmax, ymax = mag["bbox"]

    fig, ax = plt.subplots(figsize=(14.0, 8.6), dpi=220)
    apply_light_theme(ax, fig)

    present = render_layers(ax, mag["all_rects"], draw_contact_x=True)

    ax.add_patch(patches.Rectangle((xmin, ymin), xmax - xmin, ymax - ymin,
                                   fill=False, edgecolor="#1c4587", lw=2.0, ls="--", zorder=16))

    # Gắn nhãn 7 Port hoàn toàn ngoài biên, tách bạch hoàn toàn khỏi W_cell và Cầu Metal2
    pin_pos = {
        "S":   (1.15, 4.18, 0.08, "#ffffff"),
        "VDD": (2.55, 4.18, 0.00, "#fce5cd"),
        "SB":  (4.00, 4.18, -0.08, "#ffffff"),
        "D0":  (-1.00, 2.15, 0.00, "#ffffff"),
        "Y":   (xmax + 1.05, 2.12, 0.00, "#ffffff"),
        "D1":  (xmax + 1.05, 1.25, 0.00, "#ffffff"),
        "GND": (1.20, -0.52, 0.00, "#cfe2f3"),
    }
    for lab in mag["labels"]:
        name = lab["name"]
        cx, cy = lab["xc"], lab["yc"]
        col = PIN_COLORS.get(name, "#1155cc")
        ax.plot(cx, cy, marker="o", markersize=4.5, color="#000000", markerfacecolor="#ffff00", zorder=24)
        tx, ty, rad, fc = pin_pos.get(name, (xmax + 1.05, cy, 0.0, "#ffffff"))
        draw_callout(ax, f"Pin: {name} ({lab['layer']})\n({cx:.2f}, {cy:.2f})",
                     xy=(cx, cy), xytext=(tx, ty), color=col, fc=fc, fontsize=8.5, rad=rad)

    # Các chú thích cấu trúc TG & cầu dây nằm hoàn toàn ngoài biên
    draw_callout(ax, "TG0 (D0 ↔ Y)\nPMOS=S | NMOS=SB",
                 xy=(1.775, 1.400), xytext=(-1.00, 0.85),
                 color="#351c75", fc="#ede7f6", fontsize=8.2, rad=-0.06)
    draw_callout(ax, "Cầu Metal2 (Net SB)\nVượt qua Metal1 của Net S",
                 xy=(2.300, 2.810), xytext=(xmax + 1.05, 3.05),
                 color="#4a148c", fc="#f3e5f5", fontsize=8.2, rad=0.06)
    draw_callout(ax, "TG1 (D1 ↔ Y)\nPMOS=SB | NMOS=S",
                 xy=(3.775, 1.400), xytext=(xmax + 1.05, 0.38),
                 color="#351c75", fc="#ede7f6", fontsize=8.2, rad=0.06)
    draw_callout(ax, "Cầu Metal1 (Net S)\nNối PMOS TG0 ↔ NMOS TG1",
                 xy=(2.550, 1.730), xytext=(3.55, -0.52),
                 color="#0b5394", fc="#e1f5fe", fontsize=8.2, rad=0.10)

    # Thanh W_cell ở Y = -1.12 tách biệt hẳn khỏi Pin GND (Y=-0.52) và Net S (Y=-0.52)
    draw_dim_bars(ax, xmin, ymin, xmax, ymax, y_wbar=-1.12, x_hbar=-1.95,
                  fontsize=9.8, h_text_offset=-0.10, w_text_offset=-0.12)

    ax.set_xlim(xmin - 2.45, xmax + 2.35)
    ax.set_ylim(ymin - 1.65, ymax + 1.05)
    ax.set_aspect("equal")
    ax.set_xlabel("Tọa độ X (µm)", fontsize=10, fontweight="bold")
    ax.set_ylabel("Tọa độ Y (µm)", fontsize=10, fontweight="bold")
    ax.set_title(format_title(meta, "Transmission Gate MUX 2:1"), fontsize=11.5, fontweight="bold", pad=12)

    extra = [Line2D([0], [0], marker="o", color="#ffffff", markerfacecolor="#ffff00",
                    markeredgecolor="#000000", markersize=7, label="Tâm Port ngoài")]
    build_standard_legend(ax, present, extra_entries=extra, loc="center left",
                          bbox_to_anchor=(1.02, 0.5), ncol=1, fontsize=8.3)

    plt.tight_layout()
    plt.savefig(OUT_PNG, dpi=220, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved {OUT_PNG} ({os.path.getsize(OUT_PNG)} bytes)")


if __name__ == "__main__":
    plot_layout()
