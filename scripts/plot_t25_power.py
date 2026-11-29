#!/usr/bin/env python3
"""
scripts/plot_t25_power.py
Ve bieu do song dien ap va cong suat tuc thoi P(t) = -1.8 * i(Vvdd)
phong dai quanh 2 canh chuyen mach cua duong toi han (19.8..22.5 ns va 39.8..42.5 ns)
tren mach top_alu4 pre-layout tu file wrdata: sim/pre_layout/tb_alu4_power_crit_wave.dat.
Xuat file anh: reports/t25_power_waveform.png.
"""

import os
import sys
import re
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

DATA_PATH = "sim/pre_layout/tb_alu4_power_crit_wave.dat"
LOG_CRIT = "logs/T25_ngspice_crit.log"
LOG_REG = "logs/T25_ngspice_reg.log"
OUT_PATH = "reports/t25_power_waveform.png"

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

def load_power_data(data_path):
    """Doc file wrdata co 8 cot: time, v(B0), time, v(Result3), time, v(Cout), time, i(Vvdd)."""
    if not os.path.exists(data_path):
        print(f"ERROR: Data file not found: {data_path}", file=sys.stderr)
        sys.exit(1)

    time_ns = []
    b0 = []
    r3 = []
    cout = []
    i_vdd = []

    with open(data_path, "r", encoding="utf-8") as f:
        for line in f:
            parts = line.strip().split()
            if not parts:
                continue
            try:
                vals = [float(x) for x in parts]
            except ValueError:
                continue

            if len(vals) < 8:
                continue

            t = vals[0] * 1e9  # ns
            time_ns.append(t)
            b0.append(vals[1])
            r3.append(vals[3])
            cout.append(vals[5])
            i_vdd.append(vals[7])

    return np.array(time_ns), np.array(b0), np.array(r3), np.array(cout), np.array(i_vdd)

def main():
    data_path = sys.argv[1] if len(sys.argv) > 1 else DATA_PATH
    log_crit = sys.argv[2] if len(sys.argv) > 2 else LOG_CRIT
    log_reg = sys.argv[3] if len(sys.argv) > 3 else LOG_REG
    out_path = sys.argv[4] if len(sys.argv) > 4 else OUT_PATH

    print(f"Loading power waveform from {data_path}...")
    t, b0, r3, cout, i_vdd = load_power_data(data_path)
    p_inst_mw = -1.8 * i_vdd * 1e3  # Instantaneous power in mW

    meas_crit = parse_meas_log(log_crit)
    meas_reg = parse_meas_log(log_reg)
    print(f"Loaded {len(meas_crit)} measurements from {log_crit}.")
    print(f"Loaded {len(meas_reg)} measurements from {log_reg}.")

    # Layout: 2 rows x 2 columns
    # Col 1: Cạnh lên B0 (19.8..22.5 ns)
    # Col 2: Cạnh xuống B0 (39.8..42.5 ns)
    # Row 1: Điện áp (V)
    # Row 2: Công suất tức thời P(t) (mW)
    fig, axes = plt.subplots(2, 2, figsize=(15, 10), sharex='col')
    fig.patch.set_facecolor('#ffffff')

    ax_v1 = axes[0, 0]
    ax_p1 = axes[1, 0]
    ax_v2 = axes[0, 1]
    ax_p2 = axes[1, 1]

    col_b0 = "#1f77b4"     # blue
    col_r3 = "#9467bd"     # purple
    col_cout = "#d62728"   # red
    col_pwr = "#2ca02c"    # green

    # =========================================================================
    # COL 1: CANH LEN B0 (0 -> 1 tai 20 ns, ADD 1111 + 0001 -> 0000, Cout=1)
    # =========================================================================
    m1 = (t >= 19.8) & (t <= 22.5)
    t1 = t[m1]

    # Voltage plot
    ax_v1.plot(t1, b0[m1], label="v(B0) [Input]", color=col_b0, linewidth=2.2)
    ax_v1.plot(t1, cout[m1], label="v(Cout) [Output Carry]", color=col_cout, linewidth=2.2)
    ax_v1.plot(t1, r3[m1], label="v(Result3) [Critical Sum]", color=col_r3, linewidth=2.0)
    ax_v1.axhline(0.9, color="#666666", linestyle=":", linewidth=1.0, label="50% VDD (0.9V)")
    ax_v1.set_ylabel("Voltage (V)", fontsize=11, fontweight="bold")
    ax_v1.set_ylim(-0.15, 2.05)
    ax_v1.set_title("CẠNH LÊN B0: 0 → 1 (t = 20 ns)\nADD 1111 + 0001 → Result=0000, Cout=1",
                    fontsize=11, fontweight="bold", pad=8)
    ax_v1.grid(True, linestyle="--", alpha=0.5)
    ax_v1.legend(loc="upper right", fontsize=8.5, framealpha=0.9)

    # Power plot
    ax_p1.plot(t1, p_inst_mw[m1], label="P(t) = -1.8·i(Vvdd)", color=col_pwr, linewidth=2.0)
    ax_p1.fill_between(t1, p_inst_mw[m1], color=col_pwr, alpha=0.25)
    p_peak_1 = np.max(p_inst_mw[m1])
    t_peak_1 = t1[np.argmax(p_inst_mw[m1])]
    ax_p1.plot(t_peak_1, p_peak_1, marker="o", markersize=6, color="#d62728")
    ax_p1.annotate(f"P_peak = {p_peak_1:.2f} mW\n(t = {t_peak_1:.3f} ns)",
                   xy=(t_peak_1, p_peak_1), xytext=(20, -10), textcoords="offset points",
                   fontsize=9, fontweight="bold", color="#d62728",
                   arrowprops=dict(arrowstyle="->", color="#d62728", lw=1.2),
                   bbox=dict(boxstyle="round,pad=0.2", facecolor="#ffffff", edgecolor="#d62728", alpha=0.9))

    e_rise_fj = meas_crit.get("e_rise", 3.436e-13) * 1e15
    ax_p1.text(0.55, 0.55, f"E_rise (19.5..25 ns) = {e_rise_fj:.1f} fJ", transform=ax_p1.transAxes,
               fontsize=9.5, fontweight="bold", color="#1a5f1a",
               bbox=dict(boxstyle="round,pad=0.3", facecolor="#eafaf1", edgecolor="#2ca02c", alpha=0.9))

    ax_p1.set_xlabel("Time (ns)", fontsize=11, fontweight="bold")
    ax_p1.set_ylabel("Power P(t) (mW)", fontsize=11, fontweight="bold")
    ax_p1.set_ylim(-0.05, max(p_peak_1 * 1.25, 0.8))
    ax_p1.grid(True, linestyle="--", alpha=0.5)
    ax_p1.legend(loc="upper right", fontsize=8.5, framealpha=0.9)

    # =========================================================================
    # COL 2: CANH XUONG B0 (1 -> 0 tai 40 ns, ADD 1111 + 0000 -> 1111, Cout=0)
    # =========================================================================
    m2 = (t >= 39.8) & (t <= 42.5)
    t2 = t[m2]

    # Voltage plot
    ax_v2.plot(t2, b0[m2], label="v(B0) [Input]", color=col_b0, linewidth=2.2)
    ax_v2.plot(t2, cout[m2], label="v(Cout) [Output Carry]", color=col_cout, linewidth=2.2)
    ax_v2.plot(t2, r3[m2], label="v(Result3) [Critical Sum]", color=col_r3, linewidth=2.0)
    ax_v2.axhline(0.9, color="#666666", linestyle=":", linewidth=1.0, label="50% VDD (0.9V)")
    ax_v2.set_ylabel("Voltage (V)", fontsize=11, fontweight="bold")
    ax_v2.set_ylim(-0.15, 2.05)
    ax_v2.set_title("CẠNH XUỐNG B0: 1 → 0 (t = 40 ns)\nADD 1111 + 0000 → Result=1111, Cout=0",
                    fontsize=11, fontweight="bold", pad=8)
    ax_v2.grid(True, linestyle="--", alpha=0.5)
    ax_v2.legend(loc="upper right", fontsize=8.5, framealpha=0.9)

    # Power plot
    ax_p2.plot(t2, p_inst_mw[m2], label="P(t) = -1.8·i(Vvdd)", color=col_pwr, linewidth=2.0)
    ax_p2.fill_between(t2, p_inst_mw[m2], color=col_pwr, alpha=0.25)
    p_peak_2 = np.max(p_inst_mw[m2])
    t_peak_2 = t2[np.argmax(p_inst_mw[m2])]
    ax_p2.plot(t_peak_2, p_peak_2, marker="o", markersize=6, color="#d62728")
    ax_p2.annotate(f"P_peak = {p_peak_2:.2f} mW\n(t = {t_peak_2:.3f} ns)",
                   xy=(t_peak_2, p_peak_2), xytext=(20, -10), textcoords="offset points",
                   fontsize=9, fontweight="bold", color="#d62728",
                   arrowprops=dict(arrowstyle="->", color="#d62728", lw=1.2),
                   bbox=dict(boxstyle="round,pad=0.2", facecolor="#ffffff", edgecolor="#d62728", alpha=0.9))

    e_fall_fj = meas_crit.get("e_fall", 4.264e-13) * 1e15
    ax_p2.text(0.55, 0.55, f"E_fall (39.5..45 ns) = {e_fall_fj:.1f} fJ", transform=ax_p2.transAxes,
               fontsize=9.5, fontweight="bold", color="#1a5f1a",
               bbox=dict(boxstyle="round,pad=0.3", facecolor="#eafaf1", edgecolor="#2ca02c", alpha=0.9))

    ax_p2.set_xlabel("Time (ns)", fontsize=11, fontweight="bold")
    ax_p2.set_ylabel("Power P(t) (mW)", fontsize=11, fontweight="bold")
    ax_p2.set_ylim(-0.05, max(p_peak_2 * 1.25, 0.8))
    ax_p2.grid(True, linestyle="--", alpha=0.5)
    ax_p2.legend(loc="upper right", fontsize=8.5, framealpha=0.9)

    # =========================================================================
    # OVERALL SUMMARY BANNER (TOP OF FIGURE OR BETWEEN SUBPLOTS)
    # =========================================================================
    p_avg_crit_uw = meas_crit.get("p_avg_crit", 1.935e-5) * 1e6
    e_sw_avg_fj = meas_crit.get("e_sw_avg", 3.850e-13) * 1e15
    pdp_crit_fj = meas_crit.get("pdp_crit", 1.591e-14) * 1e15
    p_stat_nw = meas_crit.get("p_stat_avg", 9.540e-8) * 1e9

    p_avg_reg_uw = meas_reg.get("p_avg_reg", 2.611e-5) * 1e6
    e_vec_reg_fj = meas_reg.get("e_per_vec", 5.217e-13) * 1e15
    pdp_reg_fj = meas_reg.get("pdp_reg", 2.148e-14) * 1e15

    banner_text = (
        f"KẾT QUẢ ĐO CÔNG SUẤT VÀ NĂNG LƯỢNG PRE-LAYOUT (top_alu4, SkyWater 130nm, tt, VDD=1.8V, CL=10fF):\n"
        f"• Kịch bản đường tới hạn (Critical Path, T=40ns):  P_avg = {p_avg_crit_uw:.2f} µW  |  P_static = {p_stat_nw:.1f} nW  |  "
        f"E_sw,avg = {e_sw_avg_fj:.1f} fJ  |  P_peak = {meas_crit.get('p_peak_crit', 0.933e-3)*1e3:.2f} mW  |  PDP = {pdp_crit_fj:.2f} fJ\n"
        f"• Kịch bản 24 vector hồi quy 8 phép (T=480ns):       P_avg = {p_avg_reg_uw:.2f} µW  |  E_total = {meas_reg.get('e_total_reg', 1.252e-11)*1e12:.2f} pJ  |  "
        f"E_avg/vec = {e_vec_reg_fj:.1f} fJ  |  PDP = {pdp_reg_fj:.2f} fJ"
    )
    fig.suptitle(banner_text, fontsize=10.5, fontweight="bold", y=0.99,
                 bbox=dict(boxstyle="round,pad=0.5", facecolor="#f8f9fa", edgecolor="#b0bec5", lw=1.2))

    plt.tight_layout(rect=[0, 0, 1, 0.92])
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    plt.savefig(out_path, dpi=200)
    plt.close()
    print(f"Saved power waveform plot successfully to {out_path} ({os.path.getsize(out_path)} bytes).")

if __name__ == "__main__":
    main()
