#!/usr/bin/env python3
"""
scripts/plot_layout_slice_alu1b.py

Vẽ layout phân cấp chuẩn hóa cho slice_alu1b -> reports/t903/slice_alu1b_layout.png.
Khắc phục triệt để: chuyển nhãn Row/Channel ra ngoài biên phải khỏi đường nguồn dọc;
dời hộp tọa độ A_prev/A_next ra vùng trống phía trên không đè dây metal3.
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

MAG_FILE = "layout/slice/slice_alu1b.mag"
LAY_SPICE = "verification/lvs/slice_alu1b_lay.spice"
DRC_RPT = "verification/drc/slice_alu1b_drc.rpt"
LVS_RPT = "verification/lvs/slice_alu1b_lvs.rpt"
OUT_PNG = "reports/t903/slice_alu1b_layout.png"

SUBCELL_BOXES = [
    (2.000, 0.000, 12.000, 3.600, "Xxor_b"),
    (14.000, 0.000, 33.000, 3.600, "Xfa (cell_fa)"),
    (2.000, 6.000, 3.000, 3.600, "Xnand_and"),
    (5.000, 6.000, 2.000, 3.600, "Xinv_and"),
    (7.000, 6.000, 3.000, 3.600, "Xnor_or"),
    (10.000, 6.000, 2.000, 3.600, "Xinv_or"),
    (12.000, 6.000, 12.000, 3.600, "Xxor_log"),
    (24.000, 6.000, 2.000, 3.600, "Xinv_not"),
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
    meta = collect_cell_metadata("slice_alu1b", MAG_FILE, LAY_SPICE, DRC_RPT, LVS_RPT)
    mag = meta["mag"]
    xmin, ymin, xmax, ymax = mag["bbox"]

    fig, ax = plt.subplots(figsize=(23.0, 10.5), dpi=180)
    apply_light_theme(ax, fig)

    # Dải nền phân biệt 3 hàng và 3 hành lang routing (nhãn đặt NGOÀI biên phải X > 49.4)
    row_bands = [
        (0.0,  3.6,  "#eef4fa", "Row 1: Arithmetic"),
        (3.6,  6.0,  "#f9f9f9", "Channel 1 (A, B, S0)"),
        (6.0,  9.6,  "#eef7ee", "Row 2: Logic"),
        (9.6,  14.0, "#f9f9f9", "Channel 2 (7 tracks M2)"),
        (14.0, 17.6, "#fdf3eb", "Row 3: MUX 8:1 + Buf"),
        (17.6, ymax, "#f9f9f9", "Channel 3 (Select)"),
    ]
    for y0, y1, bg, rlabel in row_bands:
        ax.add_patch(patches.Rectangle((xmin, y0), xmax - xmin, y1 - y0, facecolor=bg, edgecolor="none", zorder=0))
        ax.text(xmax + 0.55, 0.5 * (y0 + y1), rlabel, fontsize=8.3, fontweight="bold", color="#333333",
                ha="left", va="center", bbox=dict(boxstyle="round,pad=0.18", fc=bg, ec="#bbbbbb", lw=0.7), zorder=18)

    present = render_layers(ax, mag["all_rects"], draw_contact_x=False,
                            alpha_overrides={"metal1": 0.48, "metal2": 0.72, "metal3": 0.80, "metal4": 0.90})

    # Khung 16 subcell + nhãn ngắn gọn đặt trên dải VDD rail (Y = sy + 3.36) không che dây signal bên trong
    for sx, sy, sw, sh, sname in SUBCELL_BOXES:
        ax.add_patch(patches.Rectangle((sx, sy), sw, sh, fill=False, edgecolor="#333333", lw=0.85, ls="--", zorder=15))
        ax.text(sx + 0.5 * sw, sy + 3.36, sname, fontsize=6.5, fontweight="bold", color="#111111",
                ha="center", va="center",
                bbox=dict(boxstyle="round,pad=0.12", fc="#ffffff", ec="#999999", alpha=0.90, lw=0.45), zorder=17)

    ax.add_patch(patches.Rectangle((xmin, ymin), xmax - xmin, ymax - ymin,
                                   fill=False, edgecolor="#1c4587", lw=1.8, zorder=16))

    # Vị trí 15 Port hoàn toàn thoáng, A_prev/A_next dời lên khoảng trống đỉnh (giữa S0B X=5.78 và S1 X=18.48)
    port_pos = {
        "GND":    (-2.30, 0.24,  0.0,  "#cfe2f3"),
        "A":      (-2.30, 4.00,  0.0,  "#d9ead3"),
        "B":      (-2.30, 4.95,  0.0,  "#fce5cd"),
        "VDD":    (-2.30, 17.36, 0.0,  "#f4cccc"),
        "Cin":    (30.60, -1.10, 0.0,  "#d0e0e3"),
        "Cout":   (45.87, -1.10, 0.0,  "#ffffff"),
        "Result": (39.50, 15.35, 0.0,  "#ffffff"),
        "S0":     (3.20,  20.65, 0.0,  "#ede7f6"),
        "S0B":    (6.80,  20.65, 0.0,  "#ede7f6"),
        "A_prev": (10.80, 20.65, -0.08,"#e8f5e9"),
        "A_next": (14.60, 20.65, 0.08, "#e0f2f1"),
        "S1":     (18.50, 20.65, 0.0,  "#e8eaf6"),
        "S1B":    (22.20, 20.65, 0.0,  "#e8eaf6"),
        "S2":     (27.80, 20.65, 0.0,  "#fce4ec"),
        "S2B":    (31.60, 20.65, 0.0,  "#fce4ec"),
    }

    for lab in mag["labels"]:
        name = lab["name"]
        cx, cy = lab["xc"], lab["yc"]
        if name == "GND":
            cx, cy = 0.500, 0.240
        elif name == "VDD":
            cx, cy = 1.200, 17.360
        col = PIN_COLORS.get(name, "#1155cc")
        ax.plot(cx, cy, marker="o", markersize=4.5, color="#000000", markerfacecolor="#ffff00", zorder=24)
        tx, ty, rad, fc = port_pos.get(name, (cx, ymax + 1.5, 0.0, "#ffffff"))
        draw_callout(ax, f"{name} ({lab['layer']})\n({cx:.2f}, {cy:.2f})",
                     xy=(cx, cy), xytext=(tx, ty), color=col, fc=fc, fontsize=7.5, rad=rad)

    # Thanh kích thước W_active và H_active ngoài cùng không chạm nhãn Row/Channel hay Port
    draw_dim_bars(ax, xmin, ymin, xmax, ymax, y_wbar=-2.15, x_hbar=-4.45,
                  w_label=f"$W_{{slice}} = {xmax - xmin:.3f}\\ \\mu\\mathrm{{m}}$",
                  h_label=f"$H_{{active}} = {ymax - ymin:.3f}\\ \\mu\\mathrm{{m}}$",
                  fontsize=10.5, h_text_offset=-0.20, w_text_offset=-0.18)

    ax.set_xlim(xmin - 5.45, xmax + 5.60)
    ax.set_ylim(ymin - 2.95, ymax + 3.05)
    ax.set_aspect("equal")
    ax.set_xlabel("Tọa độ X (µm)", fontsize=10.5, fontweight="bold")
    ax.set_ylabel("Tọa độ Y (µm)", fontsize=10.5, fontweight="bold")
    ax.set_title(format_title(meta, "1-bit ALU Bit-Slice"), fontsize=12.5, fontweight="bold", pad=12)

    extra = [Line2D([0], [0], marker="o", color="#ffffff", markerfacecolor="#ffff00",
                    markeredgecolor="#000000", markersize=7, label="15 External Ports")]
    build_standard_legend(ax, present, extra_entries=extra, loc="upper center",
                          bbox_to_anchor=(0.5, -0.10), ncol=6, fontsize=8.3)

    plt.tight_layout()
    plt.savefig(OUT_PNG, dpi=180, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved {OUT_PNG} ({os.path.getsize(OUT_PNG)} bytes)")


if __name__ == "__main__":
    plot_layout()
