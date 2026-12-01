#!/usr/bin/env python3
"""
scripts/plot_t51_pex_waveform.py

Ve hinh so sanh dang song Critical Path Pre-layout (T24) vs Post-layout PEX (T51)
-> reports/t51_pex_critical_path_waveform.png.
Toan bo thong so delay/power doc dong tu logs/T24_ngspice.log, logs/T25_ngspice_crit.log
va logs/T51_pex_critical_path.log (khong hardcode).
"""

import os
import re
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


PRE_DAT = "sim/pre_layout/tb_alu4_delay_wave.dat"
PEX_DAT = "sim/post_layout/tb_alu4_pex_critical_path_wave.dat"
PRE_T24_LOG = "logs/T24_ngspice.log"
PRE_T25_LOG = "logs/T25_ngspice_crit.log"
PEX_LOG = "logs/T51_pex_critical_path.log"
OUT_PNG = "reports/t51_pex_critical_path_waveform.png"


def parse_meas(path):
    meas = {}
    pat = re.compile(r"^\s*([a-zA-Z0-9_]+)\s*=\s*([+-]?\d+(?:\.\d+)?(?:[eE][+-]?\d+)?)")
    with open(path) as f:
        for line in f:
            m = pat.match(line)
            if m:
                meas[m.group(1).lower()] = float(m.group(2))
    return meas


def main():
    os.makedirs(os.path.dirname(OUT_PNG), exist_ok=True)
    m_pre24 = parse_meas(PRE_T24_LOG)
    m_pre25 = parse_meas(PRE_T25_LOG)
    m_pex = parse_meas(PEX_LOG)

    d_pre = np.loadtxt(PRE_DAT)
    d_pex = np.loadtxt(PEX_DAT)

    t_pre_ns = d_pre[:, 0] * 1e9
    b0_pre = d_pre[:, 1]
    r3_pre = d_pre[:, 15]
    cout_pre = d_pre[:, 17]

    t_pex_ns = d_pex[:, 0] * 1e9
    b0_pex = d_pex[:, 1]
    c1_pex = d_pex[:, 3]
    c2_pex = d_pex[:, 5]
    c3_pex = d_pex[:, 7]
    r3_pex = d_pex[:, 15]
    cout_pex = d_pex[:, 17]

    plt.rcParams.update({
        "figure.facecolor": "#ffffff",
        "axes.facecolor": "#ffffff",
        "axes.edgecolor": "#444444",
        "axes.grid": True,
        "grid.color": "#dcdcdc",
        "grid.linestyle": "--",
        "grid.linewidth": 0.6,
        "font.size": 10,
    })

    fig, axes = plt.subplots(3, 2, figsize=(15.5, 10.5), dpi=180, sharex="col", sharey=True)

    windows = [
        (19.7, 22.6, "Cạnh lên B0: 0 → 1 (ADD 1111 + 0000 → 0001)"),
        (39.7, 42.6, "Cạnh xuống B0: 1 → 0 (ADD 1111 + 0001 → 0000)"),
    ]

    row_specs = [
        ("B0 & Carry (PEX)\nĐiện áp (V)", [
            (t_pre_ns, b0_pre, "B0 (Input)", "#111111", "-", 2.0),
            (t_pex_ns, c1_pex, "c1 (PEX)", "#8e24aa", ":", 1.5),
            (t_pex_ns, c2_pex, "c2 (PEX)", "#00897b", "-.", 1.5),
            (t_pex_ns, c3_pex, "c3 (PEX)", "#fb8c00", "--", 1.5),
        ]),
        ("Result3\nĐiện áp (V)", [
            (t_pre_ns, r3_pre, "Result3 Pre-layout (T24)", "#1e88e5", "--", 2.0),
            (t_pex_ns, r3_pex, "Result3 Post-layout PEX (T51)", "#d32f2f", "-", 2.3),
        ]),
        ("Cout\nĐiện áp (V)", [
            (t_pre_ns, cout_pre, "Cout Pre-layout (T24)", "#1e88e5", "--", 2.0),
            (t_pex_ns, cout_pex, "Cout Post-layout PEX (T51)", "#d32f2f", "-", 2.3),
        ]),
    ]

    legend_locs = {
        (0, 0): "lower right",
        (0, 1): "lower right",
        (1, 0): "lower left",
        (1, 1): "upper left",
        (2, 0): "lower right",
        (2, 1): "upper right",
    }

    for col_idx, (t0, t1, col_title) in enumerate(windows):
        for row_idx, (row_title, curves) in enumerate(row_specs):
            ax = axes[row_idx, col_idx]
            ax.axhline(0.9, color="#777777", lw=0.9, ls=":", label="0.9 V (50% VDD)" if col_idx == 0 and row_idx > 0 else None)
            for tx, yv, lbl, col, ls, lw in curves:
                mask = (tx >= t0) & (tx <= t1)
                ax.plot(tx[mask], yv[mask], color=col, linestyle=ls, linewidth=lw, label=lbl)
            ax.set_xlim(t0, t1)
            ax.set_ylim(-0.12, 1.98)
            if row_idx == 0:
                ax.set_title(col_title, fontsize=11, fontweight="bold", pad=8)
            if col_idx == 0:
                ax.set_ylabel(row_title, fontsize=10, fontweight="bold")
            if row_idx == 2:
                ax.set_xlabel("Thời gian (ns)", fontsize=10, fontweight="bold")
            ax.legend(loc=legend_locs[(row_idx, col_idx)], fontsize=8.3, framealpha=0.94, edgecolor="#bbbbbb")

    # Chu thich gia tri delay tai moc 50% VDD (dat o vung thoang tuyet doi khong de duong cong hay legend)
    axes[1, 0].annotate(
        f"tPHL Pre = {m_pre24['tphl_r3']*1e12:.1f} ps\ntPHL PEX = {m_pex['tphl_r3']*1e12:.1f} ps",
        xy=(m_pex["t_r3"] * 1e9, 0.9), xytext=(20.92, 1.25),
        fontsize=8.5, fontweight="bold", color="#b71c1c",
        bbox=dict(boxstyle="round,pad=0.25", fc="#fff8f8", ec="#d32f2f", lw=0.8),
        arrowprops=dict(arrowstyle="->", color="#d32f2f", lw=1.0),
    )
    axes[1, 1].annotate(
        f"tPLH Pre = {m_pre24['tplh_r3']*1e12:.1f} ps\ntPLH PEX = {m_pex['tplh_r3']*1e12:.1f} ps",
        xy=(40.15 + m_pex["tplh_r3"] * 1e9, 0.9), xytext=(41.05, 0.35),
        fontsize=8.5, fontweight="bold", color="#b71c1c",
        bbox=dict(boxstyle="round,pad=0.25", fc="#fff8f8", ec="#d32f2f", lw=0.8),
        arrowprops=dict(arrowstyle="->", color="#d32f2f", lw=1.0),
    )
    axes[2, 0].annotate(
        f"tPLH_cout Pre = {m_pre24['tplh_cout']*1e12:.1f} ps\ntPLH_cout PEX = {m_pex['tplh_cout']*1e12:.1f} ps",
        xy=(m_pex["t_cout"] * 1e9, 0.9), xytext=(19.85, 1.45),
        fontsize=8.5, fontweight="bold", color="#b71c1c",
        bbox=dict(boxstyle="round,pad=0.25", fc="#fff8f8", ec="#d32f2f", lw=0.8),
        arrowprops=dict(arrowstyle="->", color="#d32f2f", lw=1.0),
    )
    axes[2, 1].annotate(
        f"tPHL_cout Pre = {m_pre24['tphl_cout']*1e12:.1f} ps\ntPHL_cout PEX = {m_pex['tphl_cout']*1e12:.1f} ps",
        xy=(40.15 + m_pex["tphl_cout"] * 1e9, 0.9), xytext=(39.85, 0.25),
        fontsize=8.5, fontweight="bold", color="#b71c1c",
        bbox=dict(boxstyle="round,pad=0.25", fc="#fff8f8", ec="#d32f2f", lw=0.8),
        arrowprops=dict(arrowstyle="->", color="#d32f2f", lw=1.0),
    )

    title_line1 = "So sánh đường găng Pre-layout (T24/T25) vs Post-layout PEX R+C (T51) — top_alu4 (tt, 1.8 V, 27 °C, CL = 10 fF)"
    title_line2 = (
        f"tpd_R3: {m_pre24['tpd_r3']*1e12:.1f} -> {m_pex['tpd_r3']*1e12:.1f} ps ({m_pex['tpd_r3']/m_pre24['tpd_r3']:.2f}x) | "
        f"tpd_Cout: {m_pre24['tpd_cout']*1e12:.1f} -> {m_pex['tpd_cout']*1e12:.1f} ps | "
        f"Pavg: {m_pre25['p_avg_crit']*1e6:.2f} -> {m_pex['p_avg_crit']*1e6:.2f} µW | "
        f"PDP: {m_pre25['pdp_crit']*1e15:.2f} -> {m_pex['pdp_crit']*1e15:.2f} fJ"
    )
    fig.suptitle(f"{title_line1}\n{title_line2}", fontsize=11.8, fontweight="bold", y=0.985)

    plt.tight_layout(rect=[0.0, 0.0, 1.0, 0.935])
    plt.savefig(OUT_PNG, dpi=180, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved {OUT_PNG} ({os.path.getsize(OUT_PNG)} bytes)")


if __name__ == "__main__":
    main()
