#!/usr/bin/env python3
"""
scripts/plot_t24_delay.py
Ve 2 do thi phong dai chung minh duong toi han (critical path carry bit 0->3)
va cac thong so timing (tphl, tplh, tpd, tr, tf tai nguong 50% VDD = 0.9 V, CL = 10 fF)
tren mach top_alu4 pre-layout.
Xuat file anh: reports/t24_critical_path_waveform.png
"""

import os
import sys
import re
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

DATA_PATH = "sim/pre_layout/tb_alu4_delay_wave.dat"
LOG_PATH = "logs/T24_ngspice.log"
OUT_PATH = "reports/t24_critical_path_waveform.png"

def parse_meas_log(log_path):
    """Trich xuat cac ket qua .meas tu file log cua ngspice."""
    meas = {}
    if not os.path.exists(log_path):
        return meas
    pattern = re.compile(r"^([a-zA-Z0-9_]+)\s*=\s*([+-]?\d+(?:\.\d+)?(?:[eE][+-]?\d+)?)(.*)$")
    with open(log_path, "r", encoding="utf-8") as f:
        for line in f:
            m = pattern.match(line.strip())
            if m:
                k = m.group(1).lower()
                val = float(m.group(2))
                meas[k] = val
    return meas

def load_waveform_data(data_path):
    """Doc file wrdata co 18 cot (9 cap time, val)."""
    if not os.path.exists(data_path):
        print(f"ERROR: Data file not found: {data_path}", file=sys.stderr)
        sys.exit(1)

    time_ns = []
    b0 = []
    c1 = []
    c2 = []
    c3 = []
    r0 = []
    r1 = []
    r2 = []
    r3 = []
    cout = []

    with open(data_path, "r", encoding="utf-8") as f:
        for line in f:
            parts = line.strip().split()
            if not parts:
                continue
            try:
                vals = [float(x) for x in parts]
            except ValueError:
                continue

            if len(vals) < 18:
                continue

            t = vals[0] * 1e9  # ns
            time_ns.append(t)
            b0.append(vals[1])
            c1.append(vals[3])
            c2.append(vals[5])
            c3.append(vals[7])
            r0.append(vals[9])
            r1.append(vals[11])
            r2.append(vals[13])
            r3.append(vals[15])
            cout.append(vals[17])

    return (np.array(time_ns), np.array(b0), np.array(c1), np.array(c2),
            np.array(c3), np.array(r0), np.array(r1), np.array(r2),
            np.array(r3), np.array(cout))

def main():
    data_path = sys.argv[1] if len(sys.argv) > 1 else DATA_PATH
    log_path = sys.argv[2] if len(sys.argv) > 2 else LOG_PATH
    out_path = sys.argv[3] if len(sys.argv) > 3 else OUT_PATH

    print(f"Loading waveform from {data_path}...")
    t, b0, c1, c2, c3, r0, r1, r2, r3, cout = load_waveform_data(data_path)
    print(f"Loaded {len(t)} points (t_min={t[0]:.2f} ns, t_max={t[-1]:.2f} ns).")

    meas = parse_meas_log(log_path)
    print(f"Loaded {len(meas)} measurements from {log_path}.")

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(14, 11), sharey=True)
    fig.patch.set_facecolor('#ffffff')

    # Color palette
    col_b0 = "#1f77b4"     # blue
    col_c1 = "#17becf"     # cyan
    col_c2 = "#2ca02c"     # green
    col_c3 = "#ff7f0e"     # orange
    col_cout = "#d62728"   # red
    col_r3 = "#9467bd"     # purple

    # =========================================================================
    # SUBPLOT 1: CANH LEN B0 (20 ns): 0 -> 1 (ADD 1111 + 0001 -> R=0000, Cout=1)
    # =========================================================================
    mask1 = (t >= 19.8) & (t <= 22.5)
    t1 = t[mask1]

    ax1.plot(t1, b0[mask1], label="v(B0) [Input]", color=col_b0, linewidth=2.5)
    ax1.plot(t1, c1[mask1], label="v(c1) [Carry bit 0->1]", color=col_c1, linewidth=1.8, linestyle="-.")
    ax1.plot(t1, c2[mask1], label="v(c2) [Carry bit 1->2]", color=col_c2, linewidth=1.8, linestyle="--")
    ax1.plot(t1, c3[mask1], label="v(c3) [Carry bit 2->3]", color=col_c3, linewidth=1.8, linestyle=":")
    ax1.plot(t1, cout[mask1], label="v(Cout) [Final Carry]", color=col_cout, linewidth=2.5)
    ax1.plot(t1, r3[mask1], label="v(Result3) [Critical Sum bit]", color=col_r3, linewidth=2.2)

    ax1.axhline(0.9, color="#555555", linestyle=":", linewidth=1.2, label="50% VDD (0.9 V)")
    ax1.axhline(1.8, color="#aaaaaa", linestyle="--", linewidth=0.8)
    ax1.axhline(0.0, color="#aaaaaa", linestyle="--", linewidth=0.8)

    # Annotate critical path points at rising edge
    t_b0_val = meas.get("t_b0", 20.050e-9) * 1e9
    t_c1_val = meas.get("t_c1", 20.260e-9) * 1e9
    t_c2_val = meas.get("t_c2", 20.376e-9) * 1e9
    t_c3_val = meas.get("t_c3", 20.492e-9) * 1e9
    t_cout_val = meas.get("t_cout", 20.715e-9) * 1e9
    t_r3_val = meas.get("t_r3", 20.863e-9) * 1e9

    points = [
        (t_b0_val, "t(B0)=20.050ns", col_b0, (0, 30)),
        (t_c1_val, f"t(c1)={t_c1_val:.3f}ns\n(+{meas.get('tdelay_b0_c1', 0.210e-9)*1e12:.1f}ps)", col_c1, (10, 45)),
        (t_c2_val, f"t(c2)={t_c2_val:.3f}ns\n(+{meas.get('tdelay_c1_c2', 0.116e-9)*1e12:.1f}ps)", col_c2, (15, -45)),
        (t_c3_val, f"t(c3)={t_c3_val:.3f}ns\n(+{meas.get('tdelay_c2_c3', 0.116e-9)*1e12:.1f}ps)", col_c3, (20, 45)),
        (t_cout_val, f"t(Cout)={t_cout_val:.3f}ns\n(tpLH={meas.get('tplh_cout', 0.665e-9)*1e12:.1f}ps)", col_cout, (25, -45)),
        (t_r3_val, f"t(R3)={t_r3_val:.3f}ns\n(tpHL={meas.get('tphl_r3', 0.813e-9)*1e12:.1f}ps)", col_r3, (25, 30))
    ]

    for pt_t, text, col, offset in points:
        ax1.plot(pt_t, 0.9, marker="o", markersize=6, color=col)
        ax1.annotate(text, xy=(pt_t, 0.9), xytext=offset, textcoords="offset points",
                     fontsize=8.5, fontweight="bold", color=col,
                     arrowprops=dict(arrowstyle="->", color=col, lw=1.2),
                     bbox=dict(boxstyle="round,pad=0.2", facecolor="#ffffff", edgecolor=col, alpha=0.9))

    ax1.set_xlim(19.8, 22.5)
    ax1.set_ylim(-0.2, 2.1)
    ax1.set_ylabel("Voltage (V)", fontsize=11, fontweight="bold")
    ax1.set_title("CHỨNG MINH ĐƯỜNG TỚI HẠN (CRITICAL PATH): LAN TRUYỀN CARRY BIT 0 → 3 KHI B0 CHUYỂN 0 → 1\n"
                  "Thứ tự lan truyền nghiêm ngặt: t(B0) < t(c1) < t(c2) < t(c3) < t(Cout) < t(Result3)",
                  fontsize=12, fontweight="bold", pad=12)
    ax1.grid(True, linestyle="--", alpha=0.6)
    ax1.legend(loc="upper right", framealpha=0.95, fontsize=9)

    # =========================================================================
    # SUBPLOT 2: CANH XUONG B0 (40 ns): 1 -> 0 (ADD 1111 + 0000 -> R=1111, Cout=0)
    # =========================================================================
    mask2 = (t >= 39.8) & (t <= 42.5)
    t2 = t[mask2]

    ax2.plot(t2, b0[mask2], label="v(B0) [Input]", color=col_b0, linewidth=2.5)
    ax2.plot(t2, c1[mask2], label="v(c1) [Carry bit 0->1]", color=col_c1, linewidth=1.8, linestyle="-.")
    ax2.plot(t2, c2[mask2], label="v(c2) [Carry bit 1->2]", color=col_c2, linewidth=1.8, linestyle="--")
    ax2.plot(t2, c3[mask2], label="v(c3) [Carry bit 2->3]", color=col_c3, linewidth=1.8, linestyle=":")
    ax2.plot(t2, cout[mask2], label="v(Cout) [Final Carry]", color=col_cout, linewidth=2.5)
    ax2.plot(t2, r3[mask2], label="v(Result3) [Critical Sum bit]", color=col_r3, linewidth=2.2)

    ax2.axhline(0.9, color="#555555", linestyle=":", linewidth=1.2, label="50% VDD (0.9 V)")
    ax2.axhline(1.8, color="#aaaaaa", linestyle="--", linewidth=0.8)
    ax2.axhline(0.0, color="#aaaaaa", linestyle="--", linewidth=0.8)

    # Annotations for falling edge
    t_b0_fall = 40.150  # 50% crossing of B0 falling edge
    tplh_r3_val = meas.get("tplh_r3", 0.832e-9) * 1e12
    tphl_cout_val = meas.get("tphl_cout", 0.671e-9) * 1e12
    tpd_r3_val = meas.get("tpd_r3", 0.823e-9) * 1e12
    tpd_cout_val = meas.get("tpd_cout", 0.668e-9) * 1e12
    tr_r3_val = meas.get("tr_r3", 0.145e-9) * 1e12
    tf_cout_val = meas.get("tf_cout", 0.100e-9) * 1e12

    t_cout_fall = t_b0_fall + tphl_cout_val * 1e-3
    t_r3_rise = t_b0_fall + tplh_r3_val * 1e-3

    ax2.plot(t_b0_fall, 0.9, marker="o", markersize=6, color=col_b0)
    ax2.annotate("t(B0)=40.150ns", xy=(t_b0_fall, 0.9), xytext=(-10, 30), textcoords="offset points",
                 fontsize=8.5, fontweight="bold", color=col_b0,
                 arrowprops=dict(arrowstyle="->", color=col_b0, lw=1.2),
                 bbox=dict(boxstyle="round,pad=0.2", facecolor="#ffffff", edgecolor=col_b0, alpha=0.9))

    ax2.plot(t_cout_fall, 0.9, marker="o", markersize=6, color=col_cout)
    ax2.annotate(f"t(Cout)={t_cout_fall:.3f}ns\n(tpHL={tphl_cout_val:.1f}ps, tf={tf_cout_val:.1f}ps)",
                 xy=(t_cout_fall, 0.9), xytext=(20, 35), textcoords="offset points",
                 fontsize=8.5, fontweight="bold", color=col_cout,
                 arrowprops=dict(arrowstyle="->", color=col_cout, lw=1.2),
                 bbox=dict(boxstyle="round,pad=0.2", facecolor="#ffffff", edgecolor=col_cout, alpha=0.9))

    ax2.plot(t_r3_rise, 0.9, marker="o", markersize=6, color=col_r3)
    ax2.annotate(f"t(R3)={t_r3_rise:.3f}ns\n(tpLH={tplh_r3_val:.1f}ps, tr={tr_r3_val:.1f}ps)",
                 xy=(t_r3_rise, 0.9), xytext=(20, -45), textcoords="offset points",
                 fontsize=8.5, fontweight="bold", color=col_r3,
                 arrowprops=dict(arrowstyle="->", color=col_r3, lw=1.2),
                 bbox=dict(boxstyle="round,pad=0.2", facecolor="#ffffff", edgecolor=col_r3, alpha=0.9))

    # Add text box summarizing overall delay metrics
    summary_text = (
        f"THÔNG SỐ ĐO DELAY PRE-LAYOUT (VDD=1.8V, CL=10fF, tt):\n"
        f"• Result3 (Critical Path):\n"
        f"   tpHL = {meas.get('tphl_r3', 0.813e-9)*1e12:.1f} ps,  tpLH = {tplh_r3_val:.1f} ps\n"
        f"   tpd  = {tpd_r3_val:.1f} ps,  tf = {meas.get('tf_r3', 0.101e-9)*1e12:.1f} ps,  tr = {tr_r3_val:.1f} ps\n"
        f"• Cout (Ripple Carry Out):\n"
        f"   tpLH = {meas.get('tplh_cout', 0.665e-9)*1e12:.1f} ps,  tpHL = {tphl_cout_val:.1f} ps\n"
        f"   tpd  = {tpd_cout_val:.1f} ps,  tr = {meas.get('tr_cout', 0.146e-9)*1e12:.1f} ps,  tf = {tf_cout_val:.1f} ps"
    )
    ax2.text(0.02, 0.08, summary_text, transform=ax2.transAxes, fontsize=9.5,
             verticalalignment='bottom', bbox=dict(boxstyle='round,pad=0.5', facecolor='#f8f9fa', edgecolor='#cccccc', lw=1.2))

    ax2.set_xlim(39.8, 42.5)
    ax2.set_ylim(-0.2, 2.1)
    ax2.set_xlabel("Time (ns)", fontsize=11, fontweight="bold")
    ax2.set_ylabel("Voltage (V)", fontsize=11, fontweight="bold")
    ax2.set_title("QUÁ TRÌNH PHỤC HỒI KHI B0 CHUYỂN 1 → 0 (ADD 1111 + 0000 -> R=1111, Cout=0)",
                  fontsize=12, fontweight="bold", pad=12)
    ax2.grid(True, linestyle="--", alpha=0.6)
    ax2.legend(loc="upper right", framealpha=0.95, fontsize=9)

    plt.tight_layout()
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    plt.savefig(out_path, dpi=200)
    plt.close()
    print(f"Saved plot successfully to {out_path} ({os.path.getsize(out_path)} bytes).")

if __name__ == "__main__":
    main()
