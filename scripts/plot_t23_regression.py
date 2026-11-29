#!/usr/bin/env python3
"""
scripts/plot_t23_regression.py
Ve bieu do song dang song tong quan cho 24 vector hoi quy du 8 phep toan
tren mach top_alu4 tu file wrdata: sim/pre_layout/tb_alu4_regression_wave.dat.
Xuat file anh: reports/t23_regression_waveform.png.
"""

import os
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

DATA_PATH = "sim/pre_layout/tb_alu4_regression_wave.dat"
OUT_PATH = "reports/t23_regression_waveform.png"

def load_data(path):
    if not os.path.exists(path):
        print(f"ERROR: Data file not found: {path}", file=sys.stderr)
        sys.exit(1)

    time_ns = []
    s2, s1, s0 = [], [], []
    r3, r2, r1, r0 = [], [], [], []
    cout = []

    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            parts = line.strip().split()
            if not parts:
                continue
            try:
                vals = [float(x) for x in parts]
            except ValueError:
                continue

            # Expected 32 columns: 16 pairs of (time, val)
            if len(vals) < 32:
                continue

            t = vals[0] * 1e9  # ns
            time_ns.append(t)
            s2.append(vals[1])
            s1.append(vals[3])
            s0.append(vals[5])
            r3.append(vals[23])
            r2.append(vals[25])
            r1.append(vals[27])
            r0.append(vals[29])
            cout.append(vals[31])

    if not time_ns:
        raise RuntimeError(f"No samples loaded from {path}")

    return time_ns, s2, s1, s0, r3, r2, r1, r0, cout

def main():
    if len(sys.argv) > 1:
        data_path = sys.argv[1]
    else:
        data_path = DATA_PATH

    print(f"Loading waveform from {data_path}...")
    time_ns, s2, s1, s0, r3, r2, r1, r0, cout = load_data(data_path)

    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)

    fig, axes = plt.subplots(4, 1, sharex=True, figsize=(14, 10), dpi=150)
    ax_s, ax_r_high, ax_r_low, ax_c = axes

    # Regions for 8 operations: 60ns each (3 vectors x 20ns)
    op_regions = [
        (0, 60, "000: ADD", "#e6f2ff"),
        (60, 120, "001: SUB", "#ffe6e6"),
        (120, 180, "010: AND", "#e6ffe6"),
        (180, 240, "011: OR", "#fff0e6"),
        (240, 300, "100: XOR", "#f3e6ff"),
        (300, 360, "101: NOT", "#ffffe6"),
        (360, 420, "110: SHL", "#e6ffff"),
        (420, 480, "111: SHR", "#f0f0f0"),
    ]

    for ax in axes:
        for t_start, t_end, name, color in op_regions:
            ax.axvspan(t_start, t_end, color=color, alpha=0.35)
            if t_start > 0:
                ax.axvline(t_start, color="#666666", linestyle="--", linewidth=0.8, alpha=0.7)
        ax.grid(True, linestyle=":", alpha=0.5)
        ax.set_ylim(-0.15, 2.05)
        ax.set_ylabel("Voltage (V)", fontsize=10)

    # Label operations above ax_s
    for t_start, t_end, name, _ in op_regions:
        mid = (t_start + t_end) / 2
        ax_s.text(mid, 1.88, name, ha="center", va="bottom", fontsize=9, fontweight="bold",
                  bbox=dict(boxstyle="round,pad=0.2", facecolor="white", edgecolor="#aaaaaa", alpha=0.8))

    # Subplot 1: Opcode S[2:0]
    ax_s.plot(time_ns, s2, label="S2", color="#800000", linewidth=1.5)
    ax_s.plot(time_ns, s1, label="S1", color="#008000", linewidth=1.5)
    ax_s.plot(time_ns, s0, label="S0", color="#000080", linewidth=1.5)
    ax_s.set_title("T23: Pre-Layout Full Regression Waveform (top_alu4: 8 Operations, 24 Vectors = 480 ns)", fontsize=12, fontweight="bold")
    ax_s.legend(loc="upper right", ncol=3, fontsize=9)

    # Subplot 2: Result bits R3, R2
    ax_r_high.plot(time_ns, r3, label="Result3", color="#d62728", linewidth=1.4)
    ax_r_high.plot(time_ns, r2, label="Result2", color="#ff7f0e", linewidth=1.4)
    ax_r_high.axhline(0.9, color="#999999", linestyle=":", linewidth=0.8, label="50% VDD")
    ax_r_high.legend(loc="upper right", ncol=3, fontsize=9)

    # Subplot 3: Result bits R1, R0
    ax_r_low.plot(time_ns, r1, label="Result1", color="#2ca02c", linewidth=1.4)
    ax_r_low.plot(time_ns, r0, label="Result0", color="#1f77b4", linewidth=1.4)
    ax_r_low.axhline(0.9, color="#999999", linestyle=":", linewidth=0.8, label="50% VDD")
    ax_r_low.legend(loc="upper right", ncol=3, fontsize=9)

    # Subplot 4: Cout
    ax_c.plot(time_ns, cout, label="Cout (Carry/Borrow)", color="#9467bd", linewidth=1.6)
    ax_c.axhline(0.9, color="#999999", linestyle=":", linewidth=0.8, label="50% VDD")
    ax_c.set_xlabel("Time (ns)", fontsize=11, fontweight="bold")
    ax_c.set_xlim(0, 480)
    ax_c.legend(loc="upper right", ncol=2, fontsize=9)

    plt.tight_layout()
    fig.savefig(OUT_PATH, dpi=150)
    plt.close(fig)
    print(f"Saved regression waveform image: {OUT_PATH}")

if __name__ == "__main__":
    main()
