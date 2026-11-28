#!/usr/bin/env python3
"""Plot T10 cell_inv transient waveform from Ngspice wrdata output."""

import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


DATA_PATH = "sim/pre_layout/tb_inv_wave.dat"
OUT_PATH = "reports/t10_inv_waveform.png"


def load_waveform(path):
    """Load time (ns), V(A), and V(Y) from Ngspice wrdata text output."""
    times_ns, va, vy = [], [], []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            parts = line.strip().split()
            if not parts:
                continue
            try:
                vals = [float(x) for x in parts]
            except ValueError:
                continue
            if len(vals) == 3:
                t, a, y = vals
            elif len(vals) >= 4:
                t, a, y = vals[0], vals[1], vals[3]
            else:
                continue
            times_ns.append(t * 1e9)
            va.append(a)
            vy.append(y)
    if not times_ns:
        raise RuntimeError(f"No waveform samples loaded from {path}")
    return times_ns, va, vy


def main():
    times_ns, va, vy = load_waveform(DATA_PATH)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)

    fig, (ax1, ax2) = plt.subplots(2, 1, sharex=True, figsize=(9, 5.5), dpi=150)

    ax1.plot(times_ns, va, color="#1f77b4", linewidth=1.8, label="V(A) [Input]")
    ax1.axhline(0.9, color="#7f7f7f", linestyle="--", linewidth=1.0, label="50% VDD (0.9 V)")
    ax1.set_ylabel("Voltage (V)")
    ax1.set_ylim(-0.15, 1.95)
    ax1.set_title("T10: cell_inv Transient Simulation (sky130A tt, VDD=1.8 V, CL=10 fF)")
    ax1.grid(True, linestyle=":", alpha=0.6)
    ax1.legend(loc="upper right", fontsize=9)

    ax2.plot(times_ns, vy, color="#d62728", linewidth=1.8, label="V(Y) [Output]")
    ax2.axhline(0.9, color="#7f7f7f", linestyle="--", linewidth=1.0, label="50% VDD (0.9 V)")
    ax2.set_xlabel("Time (ns)")
    ax2.set_ylabel("Voltage (V)")
    ax2.set_ylim(-0.15, 1.95)
    ax2.set_xlim(0, 50)
    ax2.grid(True, linestyle=":", alpha=0.6)
    ax2.legend(loc="upper right", fontsize=9)

    fig.tight_layout()
    fig.savefig(OUT_PATH)
    print(f"Saved {OUT_PATH} ({len(times_ns)} samples)")


if __name__ == "__main__":
    main()
