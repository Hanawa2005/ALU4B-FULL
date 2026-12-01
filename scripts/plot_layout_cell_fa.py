#!/usr/bin/env python3
"""
scripts/plot_layout_cell_fa.py

Vẽ layout phân cấp chuẩn hóa cho cell_fa -> reports/t903/cell_fa_layout.png.
Khắc phục triệt để: mỗi net Metal3 chỉ gắn nhãn 1 lần; legend phân biệt rõ đoạn trái/phải
(Track 1a/1b, Track 4a/4b); toàn bộ thông số đọc động qua scripts/plot_common.py.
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

MAG_FILE = "layout/cell/cell_fa.mag"
LAY_SPICE = "verification/lvs/cell_fa_lay.spice"
DRC_RPT = "verification/drc/cell_fa_drc.rpt"
LVS_RPT = "verification/lvs/cell_fa_lvs.rpt"
OUT_PNG = "reports/t903/cell_fa_layout.png"


def plot_layout():
    os.makedirs(os.path.dirname(OUT_PNG), exist_ok=True)
    meta = collect_cell_metadata("cell_fa", MAG_FILE, LAY_SPICE, DRC_RPT, LVS_RPT)
    mag = meta["mag"]
    xmin, ymin, xmax, ymax = mag["bbox"]

    fig, ax = plt.subplots(figsize=(26.0, 8.2), dpi=200)
    apply_light_theme(ax, fig)

    present = render_layers(ax, mag["all_rects"], draw_contact_x=False,
                            alpha_overrides={"metal1": 0.45, "metal2": 0.65, "metal3": 0.15})

    # Tô màu 6 mạng Metal3 rõ ràng, mỗi net có Track riêng biệt trong chú giải
    net_styles = {
        "A":   ("#274e13", "#d9ead3", "M3 Track 1a (trái): Net A"),
        "n2":  ("#783f04", "#fff2cc", "M3 Track 1b (phải): Net n2"),
        "p":   ("#4c1130", "#ead1dc", "M3 Track 2: Net p"),
        "n1":  ("#134f5c", "#cfe2f3", "M3 Track 3: Net n1"),
        "B":   ("#b45f06", "#fce5cd", "M3 Track 4a (trái): Net B"),
        "Cin": ("#0c343d", "#d0e0e3", "M3 Track 4b (phải): Net Cin"),
    }
    for x, y, w, h in mag["top"]["layers"].get("metal3", []):
        cy = y + 0.5 * h
        cx = x + 0.5 * w
        if cy > 2.5:
            net = "B" if cx < 15.0 else "Cin"
        elif cy > 1.8:
            net = "n1"
        elif cy > 1.2:
            net = "p"
        else:
            net = "A" if cx < 20.0 else "n2"
        ec, fc, _ = net_styles[net]
        ax.add_patch(patches.Rectangle((x, y), w, h, facecolor=fc, edgecolor=ec, lw=1.4, alpha=0.88, zorder=15))

    # Gắn nhãn ĐÚNG 1 LẦN cho mỗi trong 6 mạng Metal3 tại vị trí thoáng nhất
    single_net_labels = [
        ("Net A (Track 1a)",  7.80, 0.85, "#274e13", "#ffffff"),
        ("Net B (Track 4a)",  7.80, 2.83, "#b45f06", "#ffffff"),
        ("Net p (Track 2)",   20.50, 1.51, "#4c1130", "#ffffff"),
        ("Net n1 (Track 3)",  21.50, 2.17, "#134f5c", "#ffffff"),
        ("Net Cin (Track 4b)",22.50, 2.83, "#0c343d", "#ffffff"),
    ]
    for txt, tx, ty, col, fc in single_net_labels:
        ax.text(tx, ty, txt, ha="center", va="center", fontsize=8.5, fontweight="bold", color=col,
                bbox=dict(boxstyle="round,pad=0.14", fc=fc, ec=col, lw=0.8, alpha=0.90), zorder=22)
    # Net n2 ngắn (28.67..31.26) đưa chú thích gọn ngay ngoài bên dưới giữa Sum và Cout
    draw_callout(ax, "Net n2 (Track 1b)", xy=(29.95, 0.85), xytext=(29.00, -0.58),
                 color="#783f04", fc="#fff2cc", fontsize=8.2)

    # Khung và nhãn 5 subcell đặt phía trên cell (Y = 3.76) không che track
    sub_meta = [
        (0.0,  12.0, "Xxor1 (cell_xor2)", "#e6b8af"),
        (12.0,  3.0, "Xnand1",            "#c9daf8"),
        (15.0, 12.0, "Xxor2 (cell_xor2)", "#f4cccc"),
        (27.0,  3.0, "Xnand2",            "#d9d2e9"),
        (30.0,  3.0, "Xnand3",            "#d0e0e3"),
    ]
    for sx, sw, sname, sbg in sub_meta:
        ax.add_patch(patches.Rectangle((sx, 0.0), sw, 3.600, fill=False, edgecolor="#555555", lw=1.1, ls=":", zorder=14))
        ax.text(sx + 0.5 * sw, ymax + 0.14, sname, ha="center", va="bottom", fontsize=8.5, fontweight="bold",
                color="#1c4587", bbox=dict(boxstyle="round,pad=0.18", fc=sbg, ec="#666666", lw=0.8), zorder=20)

    ax.add_patch(patches.Rectangle((xmin, ymin), xmax - xmin, ymax - ymin,
                                   fill=False, edgecolor="#000080", lw=2.0, zorder=16))

    # Gắn nhãn 7 Port hoàn toàn ngoài biên trên (Y=4.55) / dưới (Y=-0.58)
    port_pos = {
        "B":    (1.40, 4.55, "#fce5cd"),
        "VDD":  (9.80, 4.55, "#f4cccc"),
        "Cin":  (16.60, 4.55, "#d0e0e3"),
        "A":    (1.40, -0.58, "#d9ead3"),
        "GND":  (16.50, -0.58, "#cfe2f3"),
        "Sum":  (25.20, -0.58, "#ffffff"),
        "Cout": (32.30, -0.58, "#ffffff"),
    }
    for lab in mag["labels"]:
        name = lab["name"]
        cx, cy = lab["xc"], lab["yc"]
        if name == "VDD":
            cx, cy = 9.800, 3.360
        col = PIN_COLORS.get(name, "#1155cc")
        ax.plot(cx, cy, marker="o", markersize=4.5, color="#000000", markerfacecolor="#ffff00", zorder=24)
        tx, ty, fc = port_pos.get(name, (cx, ymax + 0.8, "#ffffff"))
        draw_callout(ax, f"Port: {name} ({lab['layer']})\n({cx:.2f}, {cy:.2f})",
                     xy=(cx, cy), xytext=(tx, ty), color=col, fc=fc, fontsize=8.8)

    draw_dim_bars(ax, xmin, ymin, xmax, ymax, y_wbar=-1.20, x_hbar=-0.75,
                  fontsize=10.5, h_text_offset=-0.12, w_text_offset=-0.14)

    ax.set_xlim(xmin - 1.60, xmax + 1.40)
    ax.set_ylim(ymin - 1.72, ymax + 1.45)
    ax.set_aspect("equal")
    ax.set_xlabel("Tọa độ X (µm)", fontsize=10.5, fontweight="bold")
    ax.set_ylabel("Tọa độ Y (µm)", fontsize=10.5, fontweight="bold")
    ax.set_title(format_title(meta, "Full Adder 1-bit"), fontsize=13.0, fontweight="bold", pad=12)

    present_leg = present - {"metal3"}
    extra = [
        patches.Patch(facecolor="#d9ead3", edgecolor="#274e13", label="Metal3 Track 1a (trái): Net A"),
        patches.Patch(facecolor="#fff2cc", edgecolor="#783f04", label="Metal3 Track 1b (phải): Net n2"),
        patches.Patch(facecolor="#ead1dc", edgecolor="#4c1130", label="Metal3 Track 2: Net p"),
        patches.Patch(facecolor="#cfe2f3", edgecolor="#134f5c", label="Metal3 Track 3: Net n1"),
        patches.Patch(facecolor="#fce5cd", edgecolor="#b45f06", label="Metal3 Track 4a (trái): Net B"),
        patches.Patch(facecolor="#d0e0e3", edgecolor="#0c343d", label="Metal3 Track 4b (phải): Net Cin"),
        Line2D([0], [0], marker="o", color="#ffffff", markerfacecolor="#ffff00",
               markeredgecolor="#000000", markersize=7, label="7 External Ports"),
    ]
    build_standard_legend(ax, present_leg, extra_entries=extra, loc="upper center",
                          bbox_to_anchor=(0.5, -0.15), ncol=5, fontsize=8.8)

    plt.tight_layout()
    plt.savefig(OUT_PNG, dpi=200, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved {OUT_PNG} ({os.path.getsize(OUT_PNG)} bytes)")


if __name__ == "__main__":
    plot_layout()
