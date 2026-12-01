#!/usr/bin/env python3
"""
scripts/analyze_t53_comparison.py

Doc tu dong 100% so lieu tu 7 file log Ngspice goc (T24, T25, T51, T52) — khong hardcode —
de xuat:
  1. reports/t53_comparison_metrics.csv
  2. reports/t53_delay_pdp_corners.png
  3. reports/t53_carry_stage_breakdown.png
"""

import csv
import os
import re
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


SOURCES = [
    ("Pre_ff",  "Pre-Layout",      "ff", ["logs/T52_pre_ff.log"]),
    ("Pre_tt",  "Pre-Layout",      "tt", ["logs/T24_ngspice.log", "logs/T25_ngspice_crit.log"]),
    ("Pre_ss",  "Pre-Layout",      "ss", ["logs/T52_pre_ss.log"]),
    ("Post_ff", "Post-Layout PEX", "ff", ["logs/T52_pex_ff.log"]),
    ("Post_tt", "Post-Layout PEX", "tt", ["logs/T51_pex_critical_path.log"]),
    ("Post_ss", "Post-Layout PEX", "ss", ["logs/T52_pex_ss.log"]),
]

CSV_PATH = "reports/t53_comparison_metrics.csv"
PNG_CORNERS = "reports/t53_delay_pdp_corners.png"
PNG_STAGES = "reports/t53_carry_stage_breakdown.png"

MEAS_PAT = re.compile(r"^\s*([a-zA-Z0-9_]+)\s*=\s*([+-]?\d+(?:\.\d+)?(?:[eE][+-]?\d+)?)")


def parse_logs(paths):
    data = {}
    for p in paths:
        if not os.path.exists(p):
            raise FileNotFoundError(f"Thieu log nguon: {p}")
        with open(p, "r") as f:
            for line in f:
                m = MEAS_PAT.match(line)
                if m:
                    data[m.group(1).lower()] = float(m.group(2))
    return data


def build_rows():
    rows = []
    for case_id, flow, corner, log_files in SOURCES:
        d = parse_logs(log_files)
        tpd_r3_ps = d["tpd_r3"] * 1e12
        rows.append({
            "case": case_id,
            "flow": flow,
            "corner": corner,
            "tphl_r3_ps": d["tphl_r3"] * 1e12,
            "tplh_r3_ps": d["tplh_r3"] * 1e12,
            "tpd_r3_ps": tpd_r3_ps,
            "tpd_cout_ps": d["tpd_cout"] * 1e12,
            "tf_r3_ps": d["tf_r3"] * 1e12,
            "tr_r3_ps": d["tr_r3"] * 1e12,
            "tdelay_b0_c1_ps": d["tdelay_b0_c1"] * 1e12,
            "tdelay_c1_c2_ps": d["tdelay_c1_c2"] * 1e12,
            "tdelay_c2_c3_ps": d["tdelay_c2_c3"] * 1e12,
            "tdelay_c3_cout_ps": d["tdelay_c3_cout"] * 1e12,
            "tdelay_c3_r3_ps": d["tdelay_c3_r3"] * 1e12,
            "p_stat_avg_nw": d["p_stat_avg"] * 1e9,
            "p_avg_crit_uw": d["p_avg_crit"] * 1e6,
            "e_sw_avg_fj": d["e_sw_avg"] * 1e15,
            "p_peak_crit_uw": d["p_peak_crit"] * 1e6,
            "pdp_crit_fj": d["pdp_crit"] * 1e15,
            # Tan so to hop ly thuyet 1 / tpd_r3 (chua gom overhead thanh ghi)
            "fmax_comb_mhz": 1e6 / tpd_r3_ps,
            "source_logs": ";".join(log_files),
        })
    return rows


def write_csv(rows):
    os.makedirs(os.path.dirname(CSV_PATH), exist_ok=True)
    fieldnames = list(rows[0].keys())
    with open(CSV_PATH, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        for r in rows:
            fmt = dict(r)
            for k, v in r.items():
                if isinstance(v, float):
                    fmt[k] = f"{v:.4f}"
            w.writerow(fmt)
    print(f"Wrote {CSV_PATH} ({len(rows)} rows)")


def setup_theme():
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


def plot_corners(rows):
    by_key = {(r["flow"], r["corner"]): r for r in rows}
    corners = ["ff", "tt", "ss"]
    x = np.arange(len(corners))

    setup_theme()
    fig, axes = plt.subplots(2, 2, figsize=(16.5, 11.2), dpi=180)

    c_pre_r3 = "#1e88e5"
    c_post_r3 = "#d32f2f"
    c_pre_c = "#64b5f6"
    c_post_c = "#ef9a9a"

    # (a) Delay Result3 & Cout (4 cot gon moi goc)
    ax = axes[0, 0]
    w = 0.19
    pre_r3 = [by_key[("Pre-Layout", c)]["tpd_r3_ps"] for c in corners]
    post_r3 = [by_key[("Post-Layout PEX", c)]["tpd_r3_ps"] for c in corners]
    pre_c = [by_key[("Pre-Layout", c)]["tpd_cout_ps"] for c in corners]
    post_c = [by_key[("Post-Layout PEX", c)]["tpd_cout_ps"] for c in corners]

    b1 = ax.bar(x - 1.5 * w, pre_r3, width=w, color=c_pre_r3, edgecolor="#111111", lw=0.6, label="Pre Result3")
    b2 = ax.bar(x - 0.5 * w, post_r3, width=w, color=c_post_r3, edgecolor="#111111", lw=0.6, label="Post PEX Result3")
    b3 = ax.bar(x + 0.5 * w, pre_c, width=w, color=c_pre_c, edgecolor="#111111", lw=0.6, hatch="//", label="Pre Cout")
    b4 = ax.bar(x + 1.5 * w, post_c, width=w, color=c_post_c, edgecolor="#111111", lw=0.6, hatch="//", label="Post PEX Cout")

    for bars in (b1, b2, b3, b4):
        for bar in bars:
            h = bar.get_height()
            ax.text(bar.get_x() + bar.get_width() / 2, h + 45, f"{h:.0f}",
                    ha="center", va="bottom", fontsize=7.8, fontweight="bold", rotation=90)
    ax.set_xticks(x)
    ax.set_xticklabels([c.upper() for c in corners], fontsize=10.5, fontweight="bold")
    ax.set_ylabel("Trễ truyền t_pd (ps)", fontweight="bold")
    ax.set_title("(a) Trễ đường găng Result3 & Cout qua các góc ff / tt / ss", fontsize=11, fontweight="bold", pad=8)
    ax.set_ylim(0, max(post_r3) * 1.28)
    ax.legend(loc="upper left", ncol=2, fontsize=8.3, framealpha=0.95)

    # Ham phu ve cap cot Pre vs Post cho (b), (c), (d)
    def plot_pair(ax_sub, key, ylabel, title, fmt_str, log_y=False, mult_top=1.24, show_ratio=True):
        w2 = 0.32
        v_pre = [by_key[("Pre-Layout", c)][key] for c in corners]
        v_post = [by_key[("Post-Layout PEX", c)][key] for c in corners]
        bp1 = ax_sub.bar(x - w2 / 2, v_pre, width=w2, color=c_pre_r3, edgecolor="#111111", lw=0.7, label="Pre-Layout")
        bp2 = ax_sub.bar(x + w2 / 2, v_post, width=w2, color=c_post_r3, edgecolor="#111111", lw=0.7, label="Post-Layout PEX")
        if log_y:
            ax_sub.set_yscale("log")
            ax_sub.set_ylim(min(min(v_pre), min(v_post)) * 0.5, max(max(v_pre), max(v_post)) * 3.8)
        else:
            ax_sub.set_ylim(0, max(max(v_pre), max(v_post)) * mult_top)
        for i, (r_pre, r_post) in enumerate(zip(bp1, bp2)):
            h1, h2 = r_pre.get_height(), r_post.get_height()
            off1 = h1 * 1.15 if log_y else h1 + max(v_post) * 0.02
            off2 = h2 * 1.15 if log_y else h2 + max(v_post) * 0.02
            ax_sub.text(r_pre.get_x() + r_pre.get_width() / 2, off1, fmt_str.format(h1),
                        ha="center", va="bottom", fontsize=8.5, fontweight="bold", color="#0d47a1")
            lbl2 = f"{fmt_str.format(h2)}\n({h2/h1:.2f}x)" if show_ratio else fmt_str.format(h2)
            ax_sub.text(r_post.get_x() + r_post.get_width() / 2, off2, lbl2,
                        ha="center", va="bottom", fontsize=8.5, fontweight="bold", color="#b71c1c")
        ax_sub.set_xticks(x)
        ax_sub.set_xticklabels([c.upper() for c in corners], fontsize=10.5, fontweight="bold")
        ax_sub.set_ylabel(ylabel, fontweight="bold")
        ax_sub.set_title(title, fontsize=11, fontweight="bold", pad=8)
        ax_sub.legend(loc="upper left" if not log_y else "upper left", fontsize=8.8, framealpha=0.95)

    plot_pair(axes[0, 1], "p_avg_crit_uw", "Công suất trung bình (µW)",
              "(b) Công suất trung bình đường găng p_avg_crit (µW)", "{:.2f}")
    plot_pair(axes[1, 0], "pdp_crit_fj", "Tích công suất – trễ PDP (fJ)",
              "(c) Power-Delay Product đường găng pdp_crit = p_avg × tpd_r3 (fJ)", "{:.2f}")
    plot_pair(axes[1, 1], "p_stat_avg_nw", "Công suất rò tĩnh TB (nW, thang log)",
              "(d) Công suất rò tĩnh trung bình p_stat_avg (nW — thang log)", "{:.1f}",
              log_y=True, show_ratio=False)

    fig.suptitle(
        "Đối chiếu hiệu năng Pre-Layout vs Post-Layout PEX (R+C) qua 3 góc quy trình (ff / tt / ss)\n"
        "top_alu4 — SKY130A | VDD = 1.8 V, T = 27 °C, CL = 10 fF (nguồn đọc trực tiếp từ log Ngspice T24/T25/T51/T52)",
        fontsize=12.5, fontweight="bold", y=0.985,
    )
    plt.tight_layout(rect=[0.0, 0.0, 1.0, 0.935])
    plt.savefig(PNG_CORNERS, dpi=180, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved {PNG_CORNERS} ({os.path.getsize(PNG_CORNERS)} bytes)")


def plot_stages(rows):
    setup_theme()
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(17.0, 7.6), dpi=180, gridspec_kw={"width_ratios": [1.35, 1.0]})

    # (a) Phan ra 4 chang noi tiep tao nen tPHL(Result3)
    labels = [f"{'Pre' if r['flow']=='Pre-Layout' else 'PEX'}\n{r['corner'].upper()}" for r in rows]
    x = np.arange(len(rows))
    s1 = np.array([r["tdelay_b0_c1_ps"] for r in rows])
    s2 = np.array([r["tdelay_c1_c2_ps"] for r in rows])
    s3 = np.array([r["tdelay_c2_c3_ps"] for r in rows])
    s4 = np.array([r["tdelay_c3_r3_ps"] for r in rows])
    totals = s1 + s2 + s3 + s4

    stage_specs = [
        ("Chặng 1: B0 → c1 (XOR_B0 + FA0)", s1, "#1e88e5"),
        ("Chặng 2: c1 → c2 (FA1 carry)",    s2, "#43a047"),
        ("Chặng 3: c2 → c3 (FA2 carry)",    s3, "#fb8c00"),
        ("Chặng 4: c3 → Result3 (FA3 Sum + MUX8:1 + Buf)", s4, "#e53935"),
    ]

    bottom = np.zeros(len(rows))
    for slabel, vals, col in stage_specs:
        bars = ax1.bar(x, vals, width=0.58, bottom=bottom, color=col, edgecolor="#111111", lw=0.6, label=slabel)
        for i, v in enumerate(vals):
            pct = 100.0 * v / totals[i]
            if v >= 165:
                txt = f"{v:.0f} ps\n({pct:.1f}%)" if v >= 240 else f"{v:.0f} ({pct:.0f}%)"
                ax1.text(x[i], bottom[i] + 0.5 * v, txt, ha="center", va="center",
                         fontsize=7.6, fontweight="bold", color="#ffffff")
        bottom += vals

    for i, tot in enumerate(totals):
        ax1.text(x[i], tot + 45, f"Σ = {tot:.1f} ps", ha="center", va="bottom",
                 fontsize=8.6, fontweight="bold", color="#111111")

    ax1.set_xticks(x)
    ax1.set_xticklabels(labels, fontsize=9.8, fontweight="bold")
    ax1.set_ylabel("Trễ tích lũy cạnh lên B0 → cạnh xuống Result3 (ps)", fontweight="bold")
    ax1.set_title("(a) Phân rã 4 chặng đường găng t_PHL(Result3)", fontsize=11.2, fontweight="bold", pad=8)
    ax1.set_ylim(0, max(totals) * 1.18)
    ax1.legend(loc="upper left", fontsize=8.4, framealpha=0.95)

    # (b) Doi chieu nhanh cuoi: c3 -> Cout vs c3 -> Result3
    c_cout = np.array([r["tdelay_c3_cout_ps"] for r in rows])
    c_r3 = s4
    w = 0.34
    bc = ax2.bar(x - w / 2, c_cout, width=w, color="#00897b", edgecolor="#111111", lw=0.6, label="c3 → Cout (Gating Cout)")
    br = ax2.bar(x + w / 2, c_r3, width=w, color="#e53935", edgecolor="#111111", lw=0.6, label="c3 → Result3 (FA3 Sum + MUX8:1 + Buf)")

    for bar1, bar2 in zip(bc, br):
        h1, h2 = bar1.get_height(), bar2.get_height()
        ax2.text(bar1.get_x() + bar1.get_width() / 2, h1 + 22, f"{h1:.0f}",
                 ha="center", va="bottom", fontsize=7.8, fontweight="bold", color="#004d40")
        ax2.text(bar2.get_x() + bar2.get_width() / 2, h2 + 22, f"{h2:.0f}\n({h2/h1:.2f}x)",
                 ha="center", va="bottom", fontsize=7.8, fontweight="bold", color="#b71c1c")

    ax2.set_xticks(x)
    ax2.set_xticklabels(labels, fontsize=9.8, fontweight="bold")
    ax2.set_ylabel("Trễ nhánh cuối (ps)", fontweight="bold")
    ax2.set_title("(b) So sánh nút cổ chai nhánh cuối: c3 → Cout vs c3 → Result3", fontsize=11.2, fontweight="bold", pad=8)
    ax2.set_ylim(0, max(c_r3) * 1.24)
    ax2.legend(loc="upper left", fontsize=8.6, framealpha=0.95)

    fig.suptitle(
        "Phân rã từng chặng chuỗi Carry Ripple (0 → 3) & nhận diện nút cổ chai đường găng — top_alu4\n"
        "Cạnh lên B0 (ADD 1111 + 0000 → 0001) | SKY130A, VDD = 1.8 V, T = 27 °C, CL = 10 fF",
        fontsize=12.5, fontweight="bold", y=0.985,
    )
    plt.tight_layout(rect=[0.0, 0.0, 1.0, 0.91])
    plt.savefig(PNG_STAGES, dpi=180, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved {PNG_STAGES} ({os.path.getsize(PNG_STAGES)} bytes)")


def main():
    rows = build_rows()
    write_csv(rows)
    plot_corners(rows)
    plot_stages(rows)


if __name__ == "__main__":
    main()
