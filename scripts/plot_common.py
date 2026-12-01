#!/usr/bin/env python3
"""
scripts/plot_common.py

Module dùng chung cho việc vẽ trực quan layout SKY130A (T903):
  1. Đọc động toàn bộ thông số từ file thật (.mag, _lay.spice, _drc.rpt, _lvs.rpt);
     tuyệt đối không hardcode kích thước, số MOSFET, DRC hay kết quả LVS.
     Mọi mục không đọc được trả về nguyên văn "CHƯA XÁC MINH".
  2. Chuẩn hóa nền sáng, bảng màu lớp, chú giải thống nhất cho 7 ảnh trong reports/t903/.
  3. Cung cấp các hàm vẽ hình học phân cấp và đặt nhãn/mũi tên ngoài biên chống đè chữ.
"""

import os
import re
from collections import Counter
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.lines import Line2D


UNVERIFIED = "CHƯA XÁC MINH"

# Bảng màu & thứ tự vẽ thống nhất (nền sáng) theo quy chuẩn lớp SKY130A
LAYER_DRAW_SPEC = [
    ("nwell",        "#fff2cc", "#d6b656", 0.35, 1, 1.0, None,  "N-well (VDD body)"),
    ("psubdiff",     "#d9ead3", "#6aa84f", 0.60, 2, 0.9, None,  "P-tap (GND substrate tap)"),
    ("nsubdiff",     "#cfe2f3", "#3c78d8", 0.60, 2, 0.9, None,  "N-tap (VDD well tap)"),
    ("ndiff",        "#93c47d", "#38761d", 0.60, 3, 0.9, None,  "N-diffusion (NMOS active)"),
    ("pdiff",        "#ea9999", "#cc0000", 0.60, 3, 0.9, None,  "P-diffusion (PMOS active)"),
    ("nmos",         "#e69138", "#b45f06", 0.78, 4, 1.2, "//",  "NMOS gate channel"),
    ("pmos",         "#c27ba0", "#741b47", 0.78, 4, 1.2, "//",  "PMOS gate channel"),
    ("poly",         "#e06666", "#990000", 0.72, 5, 0.9, None,  "Polysilicon (Gates)"),
    ("locali",       "#76a5af", "#134f5c", 0.65, 6, 0.8, None,  "Locali (li1)"),
    ("metal1",       "#6fa8dc", "#0b5394", 0.55, 8, 1.0, None,  "Metal1 (Rails & leaf pins)"),
    ("metal2",       "#b4a7d6", "#351c75", 0.75, 9, 0.9, None,  "Metal2 (Local/channel routing)"),
    ("metal3",       "#f6b26b", "#783f04", 0.82, 11, 1.0, None, "Metal3 (FA tracks / Vert. trunks)"),
    ("metal4",       "#cc0000", "#660000", 0.90, 13, 1.1, None, "Metal4 (FA bridges / Select ports)"),
]

CONTACT_LAYERS = ("ndiffc", "pdiffc", "polycont", "psubdiffcont", "nsubdiffcont", "viali", "mcon")
ELECTRICAL_LAYERS = {
    "nwell", "psubdiff", "nsubdiff", "ndiff", "pdiff", "nmos", "pmos",
    "poly", "locali", *CONTACT_LAYERS,
    "metal1", "via1", "metal2", "via2", "metal3", "via3", "metal4",
}

PIN_COLORS = {
    "VDD": "#cc0000",
    "GND": "#0b5394",
    "A": "#274e13",
    "B": "#b45f06",
    "Y": "#741b47",
    "D0": "#274e13",
    "D1": "#0c343d",
    "S": "#351c75",
    "SB": "#6a1b9a",
    "Cin": "#0c343d",
    "Sum": "#741b47",
    "Cout": "#351c75",
    "A_prev": "#1b5e20",
    "A_next": "#004d40",
    "Result": "#880e4f",
    "S0": "#4a148c",
    "S0B": "#6a1b9a",
    "S1": "#1a237e",
    "S1B": "#283593",
    "S2": "#880e4f",
    "S2B": "#ad1457",
}


def parse_mag_single(filepath):
    """Đọc 1 file .mag đơn lẻ (tọa độ quy đổi trực tiếp sang micromet theo magscale)."""
    if not os.path.exists(filepath):
        return None
    layers = {}
    current_layer = None
    labels = []
    subcells = []
    scale = 0.005  # mặc định nếu magscale 1 2 (sẽ cập nhật theo dòng magscale)

    with open(filepath, "r", encoding="utf-8", errors="replace") as f:
        for raw in f:
            line = raw.strip()
            if not line:
                continue
            if line.startswith("magscale "):
                parts = line.split()
                if len(parts) >= 3:
                    a, b = int(parts[1]), int(parts[2])
                    if b != 0:
                        scale = 0.010 * a / b
            elif line.startswith("<<") and line.endswith(">>"):
                current_layer = line[2:-2].strip()
                layers.setdefault(current_layer, [])
            elif line.startswith("rect") and current_layer and current_layer not in ("checkpaint", "end"):
                parts = line.split()
                if len(parts) >= 5:
                    x1, y1, x2, y2 = [int(p) * scale for p in parts[1:5]]
                    xa, xb = min(x1, x2), max(x1, x2)
                    ya, yb = min(y1, y2), max(y1, y2)
                    layers[current_layer].append((xa, ya, xb - xa, yb - ya))
            elif line.startswith("use "):
                parts = line.split()
                if len(parts) >= 3:
                    subcells.append({"cell": parts[1], "inst": parts[2], "dx": 0.0, "dy": 0.0})
            elif line.startswith("transform ") and subcells:
                parts = line.split()
                if len(parts) >= 7:
                    subcells[-1]["dx"] = int(parts[3]) * scale
                    subcells[-1]["dy"] = int(parts[6]) * scale
            elif line.startswith("rlabel "):
                parts = line.split()
                if len(parts) >= 7:
                    layer_name = parts[1]
                    x1, y1, x2, y2 = [int(p) * scale for p in parts[2:6]]
                    name = parts[7] if len(parts) > 7 else parts[6]
                    labels.append({
                        "name": name,
                        "layer": layer_name,
                        "x1": min(x1, x2),
                        "y1": min(y1, y2),
                        "x2": max(x1, x2),
                        "y2": max(y1, y2),
                        "xc": 0.5 * (x1 + x2),
                        "yc": 0.5 * (y1 + y2),
                    })
    return {"layers": layers, "labels": labels, "subcells": subcells, "scale": scale}


def _find_subcell_mag(cell_name, search_dirs):
    for d in search_dirs:
        cand = os.path.join(d, f"{cell_name}.mag")
        if os.path.exists(cand):
            return cand
    return None


def load_mag_hierarchy(mag_path, search_dirs=("layout/cell", "layout/slice", "layout/top")):
    """Đọc đệ quy toàn bộ hình học điện học, kích thước W x H và danh sách port từ file .mag."""
    top_data = parse_mag_single(mag_path)
    if top_data is None:
        return None

    cache = {}
    all_rects = {}

    def walk(data, dx=0.0, dy=0.0):
        for lay, rects in data["layers"].items():
            if lay not in ELECTRICAL_LAYERS:
                continue
            bucket = all_rects.setdefault(lay, [])
            for x, y, w, h in rects:
                bucket.append((x + dx, y + dy, w, h))
        for sc in data["subcells"]:
            cname = sc["cell"]
            if cname not in cache:
                cpath = _find_subcell_mag(cname, search_dirs)
                cache[cname] = parse_mag_single(cpath) if cpath else None
            if cache[cname] is not None:
                walk(cache[cname], dx + sc["dx"], dy + sc["dy"])

    walk(top_data, 0.0, 0.0)

    xs, ys = [], []
    for rects in all_rects.values():
        for x, y, w, h in rects:
            xs.extend((x, x + w))
            ys.extend((y, y + h))

    if not xs or not ys:
        bbox = None
        width, height = None, None
    else:
        xmin, xmax = min(xs), max(xs)
        ymin, ymax = min(ys), max(ys)
        bbox = (xmin, ymin, xmax, ymax)
        width, height = xmax - xmin, ymax - ymin

    return {
        "top": top_data,
        "all_rects": all_rects,
        "labels": top_data["labels"],
        "subcells": top_data["subcells"],
        "bbox": bbox,
        "width": width,
        "height": height,
    }


def read_spice_counts(lay_spice_path, top_cell):
    """Đếm đệ quy PMOS/NMOS và subcell trực tiếp từ verification/lvs/<cell>_lay.spice."""
    if not os.path.exists(lay_spice_path):
        return {"ok": False, "mosfets": UNVERIFIED, "pmos": UNVERIFIED, "nmos": UNVERIFIED, "subcells": UNVERIFIED}

    with open(lay_spice_path, "r", encoding="utf-8", errors="replace") as f:
        raw_lines = f.readlines()

    merged = []
    for raw in raw_lines:
        s = raw.strip()
        if not s:
            continue
        if s.startswith("+") and merged:
            merged[-1] = merged[-1] + " " + s[1:].strip()
        else:
            merged.append(s)

    subckts = {}
    curr = None
    for line in merged:
        toks = line.split()
        head = toks[0].lower()
        if head == ".subckt" and len(toks) >= 2:
            curr = toks[1]
            subckts[curr] = []
        elif head == ".ends":
            curr = None
        elif curr is not None:
            subckts[curr].append(line)

    if top_cell not in subckts:
        return {"ok": False, "mosfets": UNVERIFIED, "pmos": UNVERIFIED, "nmos": UNVERIFIED, "subcells": UNVERIFIED}

    parsed = {}
    for name, body in subckts.items():
        pmos = 0
        nmos = 0
        insts = []
        for line in body:
            if line.startswith("*") or line.startswith("."):
                continue
            parts = line.split()
            if "sky130_fd_pr__pfet_01v8" in line:
                pmos += 1
            elif "sky130_fd_pr__nfet_01v8" in line:
                nmos += 1
            elif parts[0].lower().startswith("x"):
                cname = parts[-1]
                if "=" in cname:
                    for tok in reversed(parts[:-1]):
                        if "=" not in tok:
                            cname = tok
                            break
                insts.append((parts[0], cname))
        parsed[name] = {"pmos": pmos, "nmos": nmos, "instances": insts}

    memo = {}

    def count_rec(cname):
        if cname in memo:
            return memo[cname]
        if cname not in parsed:
            return (0, 0)
        p = parsed[cname]["pmos"]
        n = parsed[cname]["nmos"]
        for _, child in parsed[cname]["instances"]:
            cp, cn = count_rec(child)
            p += cp
            n += cn
        memo[cname] = (p, n)
        return (p, n)

    tot_p, tot_n = count_rec(top_cell)
    direct_insts = parsed[top_cell]["instances"]
    breakdown = Counter(child for _, child in direct_insts)
    return {
        "ok": True,
        "pmos": tot_p,
        "nmos": tot_n,
        "mosfets": tot_p + tot_n,
        "subcells": len(direct_insts),
        "breakdown": breakdown,
    }


def read_drc_report(drc_rpt_path):
    """Đọc số lỗi DRC và chế độ DRC thực tế từ verification/drc/<cell>_drc.rpt."""
    if not os.path.exists(drc_rpt_path):
        return {"ok": False, "errors": UNVERIFIED, "style": UNVERIFIED, "text": f"DRC: {UNVERIFIED}"}

    content = open(drc_rpt_path, "r", encoding="utf-8", errors="replace").read()
    m_err = re.search(r"(?:TỔNG SỐ LỖI DRC|Total DRC errors found):\s*(-?\d+)", content)
    m_style = re.search(r"DRC Style:\s*(.+)", content)
    if not m_err:
        return {"ok": False, "errors": UNVERIFIED, "style": UNVERIFIED, "text": f"DRC: {UNVERIFIED}"}

    n_err = int(m_err.group(1))
    style = m_style.group(1).strip() if m_style else "drc"
    return {
        "ok": True,
        "errors": n_err,
        "style": style,
        "text": f"DRC: {n_err} lỗi ({style})",
    }


def read_lvs_report(lvs_rpt_path, cell_name):
    """Đọc kết quả Netgen LVS, số net và số pin khớp từ verification/lvs/<cell>_lvs.rpt."""
    if not os.path.exists(lvs_rpt_path):
        return {"ok": False, "result": UNVERIFIED, "devices": UNVERIFIED, "nets": UNVERIFIED, "pins": UNVERIFIED, "text": f"LVS: {UNVERIFIED}"}

    lines = open(lvs_rpt_path, "r", encoding="utf-8", errors="replace").read().splitlines()

    final_result = UNVERIFIED
    for line in lines:
        m = re.match(r"Final result:\s*(.+)", line.strip())
        if m:
            final_result = m.group(1).strip()

    # Tìm block Subcircuit summary của cell_name
    devices = UNVERIFIED
    nets = UNVERIFIED
    pin_count = UNVERIFIED
    pins_equiv = False

    i = 0
    while i < len(lines):
        s = lines[i].strip()
        if s.startswith(f"Circuit 1: {cell_name}") and i > 0 and "Subcircuit summary:" in lines[i - 1]:
            j = i + 1
            while j < len(lines) and not lines[j].strip().startswith("Final result:") and not lines[j].strip().startswith("Subcircuit summary:"):
                line_j = lines[j].strip()
                m_dev = re.match(r"Number of devices:\s*(\d+)", line_j)
                if m_dev:
                    devices = int(m_dev.group(1))
                m_net = re.match(r"Number of nets:\s*(\d+)", line_j)
                if m_net:
                    nets = int(m_net.group(1))
                if line_j == "Subcircuit pins:":
                    # Đọc bảng pin ngay sau header
                    k = j + 3
                    cnt = 0
                    while k < len(lines) and not lines[k].strip().startswith("---"):
                        if "|" in lines[k]:
                            cnt += 1
                        k += 1
                    pin_count = cnt
                if line_j == "Cell pin lists are equivalent.":
                    pins_equiv = True
                j += 1
        i += 1

    if final_result == "Circuits match uniquely." and pins_equiv:
        short_res = f"LVS: Match uniquely ({pin_count} pins, {nets} nets)"
    elif final_result != UNVERIFIED:
        short_res = f"LVS: {final_result}"
    else:
        short_res = f"LVS: {UNVERIFIED}"

    return {
        "ok": final_result == "Circuits match uniquely.",
        "result": final_result,
        "devices": devices,
        "nets": nets,
        "pins": pin_count,
        "pins_equiv": pins_equiv,
        "text": short_res,
    }


def collect_cell_metadata(cell_name, mag_path, lay_spice_path, drc_rpt_path, lvs_rpt_path):
    """Tổng hợp toàn bộ metadata đọc động từ 4 nguồn file thật."""
    mag = load_mag_hierarchy(mag_path)
    spice = read_spice_counts(lay_spice_path, cell_name)
    drc = read_drc_report(drc_rpt_path)
    lvs = read_lvs_report(lvs_rpt_path, cell_name)

    if mag is not None and mag["width"] is not None and mag["height"] is not None:
        w_str = f"{mag['width']:.3f}"
        h_str = f"{mag['height']:.3f}"
        n_ports = len(mag["labels"])
    else:
        w_str, h_str = UNVERIFIED, UNVERIFIED
        n_ports = UNVERIFIED

    return {
        "cell": cell_name,
        "mag": mag,
        "width_str": w_str,
        "height_str": h_str,
        "port_count": n_ports,
        "spice": spice,
        "drc": drc,
        "lvs": lvs,
    }


def format_title(meta, subtitle_role=""):
    """Sinh chuỗi tiêu đề 2 dòng hoàn toàn từ dữ liệu đọc động."""
    cell = meta["cell"]
    w_s, h_s = meta["width_str"], meta["height_str"]
    dim_part = f"{w_s} × {h_s} µm" if w_s != UNVERIFIED else UNVERIFIED

    sp = meta["spice"]
    mos_part = f"{sp['mosfets']} MOSFETs ({sp['pmos']}P+{sp['nmos']}N)" if sp["ok"] else f"MOSFET: {UNVERIFIED}"
    sub_part = f"{sp['subcells']} Subcells | " if sp["ok"] and sp["subcells"] > 0 else ""

    ports_part = f"{meta['port_count']} Ports" if meta["port_count"] != UNVERIFIED else f"Ports: {UNVERIFIED}"
    drc_part = meta["drc"]["text"]
    lvs_part = meta["lvs"]["text"]

    role = f" ({subtitle_role})" if subtitle_role else ""
    line1 = f"Layout {cell}{role} — SKY130A | Kích thước: {dim_part}"
    line2 = f"{sub_part}{mos_part} | {ports_part} | {drc_part} | {lvs_part}"
    return f"{line1}\n{line2}"


def apply_light_theme(ax, fig):
    """Áp dụng nền sáng thống nhất cho figure và axes."""
    fig.patch.set_facecolor("#ffffff")
    ax.set_facecolor("#fafafa")
    for spine in ax.spines.values():
        spine.set_color("#888888")
        spine.set_linewidth(0.8)
    ax.tick_params(colors="#222222", labelsize=9.5)
    ax.grid(True, which="both", color="#dcdcdc", linestyle=":", linewidth=0.7, zorder=0)


def render_layers(ax, rects_by_layer, draw_contact_x=True, alpha_overrides=None):
    """Vẽ toàn bộ các lớp hình học theo bảng màu chuẩn và z-order đồng nhất."""
    alpha_overrides = alpha_overrides or {}
    present = set()

    for lay, fc, ec, alpha, z, lw, hatch, _ in LAYER_DRAW_SPEC:
        rects = rects_by_layer.get(lay, [])
        if not rects:
            continue
        present.add(lay)
        a = alpha_overrides.get(lay, alpha)
        for x, y, w, h in rects:
            ax.add_patch(
                patches.Rectangle(
                    (x, y), w, h,
                    facecolor=fc, edgecolor=ec, alpha=a,
                    linewidth=lw, hatch=hatch, zorder=z,
                )
            )

    # Contacts (licon / mcon)
    has_contacts = False
    for cl in CONTACT_LAYERS:
        rects = rects_by_layer.get(cl, [])
        if rects:
            has_contacts = True
            for x, y, w, h in rects:
                ax.add_patch(patches.Rectangle((x, y), w, h, facecolor="#434343", edgecolor="#000000", lw=0.6, zorder=7))
                if draw_contact_x:
                    ax.plot([x, x + w], [y, y + h], color="#e0e0e0", lw=0.55, zorder=7.5)
                    ax.plot([x, x + w], [y + h, y], color="#e0e0e0", lw=0.55, zorder=7.5)
    if has_contacts:
        present.add("contacts")

    # Vias (via1, via2, via3)
    via_styles = [
        ("via1", "#674ea7", "#20124d", 10),
        ("via2", "#b45f06", "#000000", 12),
        ("via3", "#111111", "#000000", 14),
    ]
    for vlay, fc, ec, z in via_styles:
        rects = rects_by_layer.get(vlay, [])
        if not rects:
            continue
        present.add(vlay)
        for x, y, w, h in rects:
            ax.add_patch(patches.Rectangle((x, y), w, h, facecolor=fc, edgecolor=ec, lw=0.7, zorder=z))
            if draw_contact_x:
                ax.plot([x, x + w], [y, y + h], color="#ffffff", lw=0.65, zorder=z + 0.2)
                ax.plot([x, x + w], [y + h, y], color="#ffffff", lw=0.65, zorder=z + 0.2)

    return present


def draw_callout(ax, text, xy, xytext, color="#111111", fc="#ffffff", fontsize=9.5,
                 rad=0.0, ha="center", va="center", zorder=25, boxstyle="round,pad=0.28", lw=1.3):
    """Đặt hộp chú thích kèm mũi tên gọn gàng."""
    ax.annotate(
        text,
        xy=xy,
        xytext=xytext,
        ha=ha,
        va=va,
        fontsize=fontsize,
        fontweight="bold",
        color=color,
        bbox=dict(boxstyle=boxstyle, facecolor=fc, edgecolor=color, linewidth=lw, alpha=0.95),
        arrowprops=dict(arrowstyle="->", connectionstyle=f"arc3,rad={rad}", color=color, linewidth=lw),
        zorder=zorder,
    )


def draw_dim_bars(ax, xmin, ymin, xmax, ymax, y_wbar, x_hbar,
                  w_label=None, h_label=None, color="#1c4587", fontsize=10.5,
                  h_text_offset=-0.22, w_text_offset=-0.16):
    """Vẽ thanh đo kích thước W_cell và H_cell nằm tách biệt ngoài biên cell."""
    w_val = xmax - xmin
    h_val = ymax - ymin
    w_txt = w_label or f"$W_{{cell}} = {w_val:.3f}\\ \\mu\\mathrm{{m}}$"
    h_txt = h_label or f"$H_{{cell}} = {h_val:.3f}\\ \\mu\\mathrm{{m}}$"

    # Thanh ngang W
    ax.annotate("", xy=(xmax, y_wbar), xytext=(xmin, y_wbar),
                arrowprops=dict(arrowstyle="<->", color=color, lw=1.6), zorder=20)
    ax.plot([xmin, xmin], [ymin, y_wbar], color=color, ls=":", lw=0.8, zorder=19)
    ax.plot([xmax, xmax], [ymin, y_wbar], color=color, ls=":", lw=0.8, zorder=19)
    ax.text((xmin + xmax) / 2.0, y_wbar + w_text_offset, w_txt,
            ha="center", va="top", fontsize=fontsize, fontweight="bold", color=color, zorder=22)

    # Thanh dọc H
    ax.annotate("", xy=(x_hbar, ymax), xytext=(x_hbar, ymin),
                arrowprops=dict(arrowstyle="<->", color=color, lw=1.6), zorder=20)
    ax.plot([x_hbar, xmin], [ymin, ymin], color=color, ls=":", lw=0.8, zorder=19)
    ax.plot([x_hbar, xmin], [ymax, ymax], color=color, ls=":", lw=0.8, zorder=19)
    ax.text(x_hbar + h_text_offset, (ymin + ymax) / 2.0, h_txt,
            ha="right", va="center", rotation=90, fontsize=fontsize, fontweight="bold", color=color, zorder=22)


def build_standard_legend(ax, present_layers, extra_entries=None, loc="upper center",
                          bbox_to_anchor=(0.5, -0.14), ncol=4, fontsize=8.8):
    """Tạo chú giải đồng nhất theo đúng các lớp xuất hiện trong layout."""
    handles = []
    for lay, fc, ec, alpha, _, _, hatch, desc in LAYER_DRAW_SPEC:
        if lay in present_layers:
            handles.append(patches.Patch(facecolor=fc, edgecolor=ec, alpha=min(0.95, alpha + 0.15), hatch=hatch, label=desc))
    if "contacts" in present_layers:
        handles.append(Line2D([0], [0], marker="s", color="#ffffff", markerfacecolor="#434343",
                              markeredgecolor="#000000", markersize=7.5, label="Contacts (licon/mcon)"))
    if "via1" in present_layers:
        handles.append(Line2D([0], [0], marker="s", color="#ffffff", markerfacecolor="#674ea7",
                              markeredgecolor="#20124d", markersize=7.5, label="Via1 (M1 ↔ M2)"))
    if "via2" in present_layers:
        handles.append(Line2D([0], [0], marker="s", color="#ffffff", markerfacecolor="#b45f06",
                              markeredgecolor="#000000", markersize=7.5, label="Via2 (M2 ↔ M3)"))
    if "via3" in present_layers:
        handles.append(Line2D([0], [0], marker="s", color="#ffffff", markerfacecolor="#111111",
                              markeredgecolor="#000000", markersize=7.5, label="Via3 (M3 ↔ M4)"))
    if extra_entries:
        handles.extend(extra_entries)

    ax.legend(handles=handles, loc=loc, bbox_to_anchor=bbox_to_anchor,
              ncol=ncol, fontsize=fontsize, frameon=True, facecolor="#ffffff", edgecolor="#bbbbbb")
