#!/usr/bin/env python3
"""
scripts/plot_layout_top_alu4.py

Vẽ layout phân cấp chuẩn hóa toàn chip top_alu4 -> reports/t38_top_alu4_layout.png.
Toàn bộ thông số kích thước, MOSFET, DRC, LVS và 18 ports đọc động từ file thật
qua scripts/plot_common.py.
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

MAG_FILE = "layout/top/top_alu4.mag"
LAY_SPICE = "verification/lvs/top_alu4_lay.spice"
DRC_RPT = "verification/drc/top_alu4_drc.rpt"
LVS_RPT = "verification/lvs/top_alu4_lvs.rpt"
OUT_PNG = "reports/t38_top_alu4_layout.png"

Y_SLICES = [3.200, 26.200, 49.200, 72.200]
Y_TOP = 95.200

TOP_CELL_BOXES = [
    (2.750,  Y_TOP, 2.000, 3.600, "Xinv_s0"),
    (17.450, Y_TOP, 2.000, 3.600, "Xinv_s1"),
    (27.250, Y_TOP, 2.000, 3.600, "Xinv_s2"),
    (32.000, Y_TOP, 3.000, 3.600, "Xnor_en"),
    (37.000, Y_TOP, 3.000, 3.600, "Xnand_cout"),
    (42.000, Y_TOP, 2.000, 3.600, "Xinv_cout"),
]


def plot_layout():
    os.makedirs(os.path.dirname(OUT_PNG), exist_ok=True)
    meta = collect_cell_metadata("top_alu4", MAG_FILE, LAY_SPICE, DRC_RPT, LVS_RPT)
    mag = meta["mag"]
    xmin, ymin, xmax, ymax = mag["bbox"]

    fig, ax = plt.subplots(figsize=(17.0, 23.0), dpi=180)
    apply_light_theme(ax, fig)

    # Dải nền đánh dấu 4 Bit-Slice + Row Top (gating & S0..S2 inv), đặt nhãn ngoài biên phải
    slice_colors = ["#eef4fa", "#eef7ee", "#fdf3eb", "#f3effa"]
    for i, ys in enumerate(Y_SLICES):
        bg = slice_colors[i]
        ax.add_patch(patches.Rectangle((0.0, ys), 49.0, 18.950, facecolor=bg, edgecolor="#666666",
                                       lw=0.9, ls="--", zorder=0))
        ax.text(53.0, ys + 9.475, f"Xslice{i} (Bit {i})\nslice_alu1b\nY = {ys:.1f}..{ys+18.95:.1f} µm",
                fontsize=8.5, fontweight="bold", color="#222222", ha="left", va="center",
                bbox=dict(boxstyle="round,pad=0.25", fc=bg, ec="#999999", lw=0.8), zorder=18)

    ax.add_patch(patches.Rectangle((0.0, Y_TOP), 49.0, 3.600, facecolor="#fff3e0", edgecolor="#7f6000",
                                   lw=0.9, ls="--", zorder=0))
    ax.text(53.0, Y_TOP + 6.0, "Row Top: S0..S2 Inv &\nCout Gating (NOR+NAND+INV)",
            fontsize=8.5, fontweight="bold", color="#222222", ha="left", va="center",
            bbox=dict(boxstyle="round,pad=0.25", fc="#fff3e0", ec="#b45f06", lw=0.8), zorder=18)

    present = render_layers(ax, mag["all_rects"], draw_contact_x=False,
                            alpha_overrides={"metal1": 0.45, "metal2": 0.70, "metal3": 0.80, "metal4": 0.90})

    # Khung 6 leaf cell trên Row Top
    for sx, sy, sw, sh, sname in TOP_CELL_BOXES:
        ax.add_patch(patches.Rectangle((sx, sy), sw, sh, fill=False, edgecolor="#333333",
                                       lw=0.9, ls=":", zorder=15))
        ax.text(sx + 0.5 * sw, sy - 0.85, sname, fontsize=7.0, fontweight="bold", color="#111111",
                ha="center", va="top",
                bbox=dict(boxstyle="round,pad=0.14", fc="#ffffff", ec="#999999", alpha=0.92, lw=0.5), zorder=17)

    # Khung bao core và khung bounding box toàn chip
    ax.add_patch(patches.Rectangle((0.0, 3.200), 49.0, 95.600, fill=False, edgecolor="#444444",
                                   lw=1.1, ls="-.", zorder=16))
    ax.add_patch(patches.Rectangle((xmin, ymin), xmax - xmin, ymax - ymin,
                                   fill=False, edgecolor="#1c4587", lw=2.0, zorder=16))

    # Gọi tọa độ 18 External Ports ra biên ngoài thoáng, tránh hoàn toàn đè chữ
    port_pos = {
        "GND":     (53.0,  3.44,  0.0, "#cfe2f3"),
        "VDD":     (-4.2,  98.56, 0.0, "#f4cccc"),
        "Cout":    (53.0,  96.55, 0.0, "#fce5cd"),
        "S0":      (3.78,  105.2, 0.0, "#ede7f6"),
        "S1":      (18.48, 105.2, 0.0, "#e8eaf6"),
        "S2":      (28.28, 105.2, 0.0, "#fce4ec"),
    }
    for i, ys in enumerate(Y_SLICES):
        port_pos[f"A{i}"] = (-4.2, ys + 4.40, 0.0, "#d9ead3")
        port_pos[f"B{i}"] = (-4.2, ys - 1.50, 0.0, "#fce5cd")
        port_pos[f"Result{i}"] = (53.0, ys + 15.35, 0.0, "#e8f5e9")

    for lab in mag["labels"]:
        name = lab["name"]
        cx, cy = lab["xc"], lab["yc"]
        if name == "GND":
            cx, cy = 48.500, 3.440
        elif name == "VDD":
            cx, cy = 1.200, 98.560
        col = PIN_COLORS.get(name, PIN_COLORS.get(name.rstrip("0123"), "#1155cc"))
        ax.plot(cx, cy, marker="o", markersize=5.0, color="#000000", markerfacecolor="#ffff00", zorder=24)
        tx, ty, rad, fc = port_pos[name]
        ha_align = "right" if tx < 0 else ("left" if tx > xmax else "center")
        va_align = "center" if (tx < 0 or tx > xmax) else "bottom"
        draw_callout(ax, f"{name} ({lab['layer']})\n({cx:.2f}, {cy:.2f})",
                     xy=(cx, cy), xytext=(tx, ty), color=col, fc=fc,
                     fontsize=7.8, rad=rad, ha=ha_align, va=va_align)

    draw_dim_bars(ax, xmin, ymin, xmax, ymax, y_wbar=-3.0, x_hbar=-12.8,
                  w_label=f"$W_{{top}} = {xmax - xmin:.3f}\\ \\mu\\mathrm{{m}}$ (Core 49.000 µm)",
                  h_label=f"$H_{{top}} = {ymax - ymin:.3f}\\ \\mu\\mathrm{{m}}$",
                  fontsize=10.5, h_text_offset=-0.45, w_text_offset=-0.45)

    ax.set_xlim(xmin - 13.8, xmax + 14.5)
    ax.set_ylim(ymin - 5.2, ymax + 7.2)
    ax.set_aspect("equal")
    ax.set_xlabel("Tọa độ X (µm)", fontsize=11.0, fontweight="bold")
    ax.set_ylabel("Tọa độ Y (µm)", fontsize=11.0, fontweight="bold")
    ax.set_title(format_title(meta, "4-bit Full ALU Hierarchical Top"), fontsize=13.0, fontweight="bold", pad=14)

    extra = [Line2D([0], [0], marker="o", color="#ffffff", markerfacecolor="#ffff00",
                    markeredgecolor="#000000", markersize=7, label="18 External Ports")]
    build_standard_legend(ax, present, extra_entries=extra, loc="upper center",
                          bbox_to_anchor=(0.5, -0.045), ncol=6, fontsize=8.8)

    plt.tight_layout()
    plt.savefig(OUT_PNG, dpi=180, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved {OUT_PNG} ({os.path.getsize(OUT_PNG)} bytes)")


if __name__ == "__main__":
    plot_layout()
