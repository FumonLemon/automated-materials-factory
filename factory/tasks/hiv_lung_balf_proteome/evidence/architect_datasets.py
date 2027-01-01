#!/usr/bin/env python3
"""Build staged public data for med2_hiv_lung_proteome task_candidate and compute
reference statistics from source_data/ (stdlib only, no modification of source_data)."""
import csv
import json
import math
import random
import re
import zipfile
import xml.etree.ElementTree as ET
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
TASK = HERE.parent
ROOT = TASK.parent
SRC = ROOT / "source_data"
NS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
ANN = "SomaScan_V4.1_7K_Annotated_Content_2020_External_12.14.20.xlsx"


def xlsx_first_sheet(path):
    z = zipfile.ZipFile(path)
    shared = []
    if "xl/sharedStrings.xml" in z.namelist():
        for si in ET.fromstring(z.read("xl/sharedStrings.xml")).findall(NS + "si"):
            shared.append("".join(t.text or "" for t in si.iter(NS + "t")))
    wb = ET.fromstring(z.read("xl/workbook.xml"))
    sheet = wb.find(NS + "sheets").findall(NS + "sheet")[0]
    rid = [v for k, v in sheet.attrib.items() if k.endswith("}id")][0]
    rels = {r.get("Id"): r.get("Target") for r in ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))}
    tgt = rels[rid].lstrip("/")
    if not tgt.startswith("xl/"):
        tgt = "xl/" + tgt
    rows = []
    for row in ET.fromstring(z.read(tgt)).iter(NS + "row"):
        vals = {}
        for c in row.findall(NS + "c"):
            col = re.match(r"[A-Z]+", c.get("r")).group(0)
            idx = 0
            for ch in col:
                idx = idx * 26 + ord(ch) - 64
            t = c.get("t")
            v = c.find(NS + "v")
            if t == "s" and v is not None:
                val = shared[int(v.text)]
            elif t == "inlineStr":
                val = "".join(x.text or "" for x in c.iter(NS + "t"))
            elif v is None:
                val = ""
            else:
                val = v.text
            vals[idx - 1] = val
        w = max(vals) + 1 if vals else 0
        rows.append([vals.get(i, "") for i in range(w)])
    return rows


def mean(xs):
    return sum(xs) / len(xs) if xs else None


def median(xs):
    s = sorted(xs)
    n = len(s)
    if not n:
        return None
    return s[n // 2] if n % 2 else (s[n // 2 - 1] + s[n // 2]) / 2


def r3(x, nd=4):
    return None if x is None else round(x, nd)


def rankdata(xs):
    order = sorted(range(len(xs)), key=lambda i: xs[i])
    ranks = [0.0] * len(xs)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and xs[order[j + 1]] == xs[order[i]]:
            j += 1
        r = (i + j) / 2 + 1
        for k in range(i, j + 1):
            ranks[order[k]] = r
        i = j + 1
    return ranks


def pearson(xs, ys):
    if len(xs) < 3:
        return None
    mx, my = mean(xs), mean(ys)
    cov = sum((a - mx) * (b - my) for a, b in zip(xs, ys))
    sx = math.sqrt(sum((a - mx) ** 2 for a in xs))
    sy = math.sqrt(sum((b - my) ** 2 for b in ys))
    return cov / (sx * sy) if sx and sy and sx > 0 and sy > 0 else None


def spearman(xs, ys):
    return pearson(rankdata(xs), rankdata(ys))


def auc(pos, neg):
    r = rankdata(pos + neg)
    n1, n0 = len(pos), len(neg)
    u = sum(r[:n1]) - n1 * (n1 + 1) / 2
    return u / (n1 * n0)


def main():
    clin = list(csv.DictReader(open(SRC / "Clinical_Data_ERJ_Open.csv", encoding="utf-8-sig")))
    clin_head = list(clin[0].keys())
    pairs = defaultdict(list)
    for r in clin:
        pairs[r["Pair"]].append(r)
    pair_rows = {}
    for p, rs in pairs.items():
        rs = sorted(rs, key=lambda r: float(r["fev1fvc"]))
        pair_rows[p] = {"case": rs[0], "control": rs[1]}

    prot_path = SRC / "Somascan_Cleaned_ERJ_Open.csv"
    prot_rows = list(csv.reader(open(prot_path, encoding="utf-8", errors="replace")))
    prot_head = prot_rows[0]
    prot_by_id = {r[0]: r for r in prot_rows[1:] if r and r[0]}
    aptamers = prot_head[1:]

    # annotation CSV derived from xlsx (all rows, values as-is)
    ann_rows = xlsx_first_sheet(SRC / ANN)
    ann_head = [str(c).strip() for c in ann_rows[0]]
    ann_out = [ann_head + ["aptamer"]]
    ann_dict = {}
    for r in ann_rows[1:]:
        if not r or not str(r[0]).strip():
            continue
        row = {ann_head[j]: (str(r[j]).strip() if j < len(r) else "") for j in range(len(ann_head))}
        key = row["SeqID"].replace("-", ".")
        row["aptamer"] = "seq." + key
        ann_dict[key] = row
        ann_out.append([row[h] for h in ann_head] + [row["aptamer"]])

    odd_pairs = sorted([p for p in pair_rows if int(p) % 2 == 1], key=int)
    even_pairs = sorted([p for p in pair_rows if int(p) % 2 == 0], key=int)
    odd_ids = sorted([r["id"] for p in odd_pairs for r in pairs[p]], key=int)
    even_ids = sorted([r["id"] for p in even_pairs for r in pairs[p]], key=int)

    # ---- write public staged data ----
    def write_clin(path, cols, ids):
        path.parent.mkdir(parents=True, exist_ok=True)
        by_id = {r["id"]: r for r in clin}
        with open(path, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(cols)
            for i in ids:
                w.writerow([by_id[i][c] for c in cols])

    def write_prot(path, ids):
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(path, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(prot_head)
            for i in ids:
                w.writerow(prot_by_id[i])

    core_cols = ["id", "Pair", "fev1", "fvc", "fev1fvc"]
    s1 = TASK / "stages/1/public/data"
    s2 = TASK / "stages/2/public/data"
    s3 = TASK / "stages/3/public/data"
    write_clin(s1 / "stage1_clinical_odd_pairs.csv", core_cols, odd_ids)
    write_prot(s1 / "stage1_proteome_odd_pairs.csv", odd_ids)
    ann_path = s1 / "aptamer_annotation.csv"
    with open(ann_path, "w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows(ann_out)
    write_clin(s2 / "stage2_clinical_even_pairs.csv", core_cols, even_ids)
    write_prot(s2 / "stage2_proteome_even_pairs.csv", even_ids)
    write_clin(s3 / "stage3_clinical_full_covariates.csv", clin_head, sorted([r["id"] for r in clin], key=int))

    # ---- analysis helpers ----
    def group_ids(pair_list):
        return {pair_rows[p]["case"]["id"] for p in pair_list}, {pair_rows[p]["control"]["id"] for p in pair_list}

    def matrix(ids, cols):
        # cols: aptamer ids without the "seq." prefix (e.g. "9183.7")
        idx = {h[4:]: j + 1 for j, h in enumerate(prot_head[1:])}
        return {sid: [float(prot_by_id[sid][idx[c]]) for c in cols] for sid in ids}

    def univariate(ids, case_set):
        m = matrix(ids, [a[4:] for a in aptamers])
        pos_ids = [i for i in ids if i in case_set]
        neg_ids = [i for i in ids if i not in case_set]
        out = []
        for j, a in enumerate(aptamers):
            p = [m[i][j] for i in pos_ids]
            n = [m[i][j] for i in neg_ids]
            out.append({"aptamer": a[4:], "auc": auc(p, n), "delta_mean": mean(p) - mean(n), "j": j})
        return out

    def build_score(ids, case_set, top_n=20):
        st = univariate(ids, case_set)
        st.sort(key=lambda x: -abs(x["auc"] - 0.5))
        sel = st[:top_n]
        up = [s for s in sel if s["auc"] > 0.5]
        down = [s for s in sel if s["auc"] < 0.5]
        return st, sel, up, down

    def score_values(ids, up, down):
        m = matrix(ids, [a["aptamer"] for a in up] + [a["aptamer"] for a in down])
        out = {}
        n_up = len(up)
        for i in ids:
            v = m[i]
            out[i] = mean(v[:n_up] + [-x for x in v[n_up:]])
        return out

    def name_of(apt):
        return (ann_dict.get(apt) or {}).get("Target Name", "")

    out = {}

    # ---------- stage 1: odd pairs (14 pairs, 28 samples) ----------
    odd_cases, odd_ctrls = group_ids(odd_pairs)
    st1, sel1, up1, dn1 = build_score(odd_ids, odd_cases)
    sc1 = score_values(odd_ids, up1, dn1)
    fv = {r["id"]: float(r["fev1fvc"]) for r in clin}
    f1 = {r["id"]: float(r["fev1"]) for r in clin}
    out["stage1"] = {
        "case_fev1fvc_median": r3(median([float(pair_rows[p]["case"]["fev1fvc"]) for p in odd_pairs]), 3),
        "control_fev1fvc_median": r3(median([float(pair_rows[p]["control"]["fev1fvc"]) for p in odd_pairs]), 3),
        "case_fev1_median": r3(median([float(pair_rows[p]["case"]["fev1"]) for p in odd_pairs]), 3),
        "control_fev1_median": r3(median([float(pair_rows[p]["control"]["fev1"]) for p in odd_pairs]), 3),
        "odd_pairs_both_below_0.70": [int(p) for p in odd_pairs if float(pair_rows[p]["control"]["fev1fvc"]) < 0.70],
        "null_auc_sd_14v14": r3(math.sqrt((14 + 14 + 1) / (12 * 14 * 14)), 4),
        "n_pairs": len(odd_pairs), "pair_ids": [int(p) for p in odd_pairs],
        "n_samples": len(odd_ids), "n_cases": len(odd_cases),
        "n_auc_ge_0.70": sum(1 for s in st1 if s["auc"] >= 0.70),
        "n_auc_le_0.30": sum(1 for s in st1 if s["auc"] <= 0.30),
        "n_abs_auc_ge_0.20": sum(1 for s in st1 if abs(s["auc"] - 0.5) >= 0.20),
        "n_abs_auc_ge_0.25": sum(1 for s in st1 if abs(s["auc"] - 0.5) >= 0.25),
        "top_10": [{"rank": k + 1, "aptamer": s["aptamer"], "target": name_of(s["aptamer"]),
                    "auc": r3(s["auc"]), "delta_mean": r3(s["delta_mean"], 3)}
                   for k, s in enumerate(sel1[:10])],
        "score": {
            "n_up": len(up1), "n_down": len(dn1),
            "auc": r3(auc([sc1[i] for i in odd_cases], [sc1[i] for i in odd_ctrls])),
            "spearman_fev1fvc": r3(spearman([sc1[i] for i in odd_ids], [fv[i] for i in odd_ids])),
            "spearman_fev1": r3(spearman([sc1[i] for i in odd_ids], [f1[i] for i in odd_ids])),
            "mean_case": r3(mean([sc1[i] for i in odd_cases]), 3),
            "mean_control": r3(mean([sc1[i] for i in odd_ctrls]), 3),
        },
        "selected_top20": [{"aptamer": s["aptamer"], "target": name_of(s["aptamer"]), "auc_train": r3(s["auc"])} for s in sel1],
    }

    # ---------- stage 2: even pairs (12 pairs, 24 samples) ----------
    even_cases, even_ctrls = group_ids(even_pairs)
    sc1_even = score_values(even_ids, up1, dn1)
    st2, sel2, up2, dn2 = build_score(even_ids, even_cases)
    sc2_even = score_values(even_ids, up2, dn2)
    m2 = matrix(even_ids, [a["aptamer"] for a in sel1])
    sel1_even = []
    for k, s in enumerate(sel1):
        p = [m2[i][k] for i in even_ids if i in even_cases]
        n = [m2[i][k] for i in even_ids if i not in even_cases]
        a2 = auc(p, n)
        sel1_even.append({"aptamer": s["aptamer"], "target": name_of(s["aptamer"]),
                          "auc_train": r3(s["auc"]), "auc_test": r3(a2),
                          "sign_kept": bool((a2 - 0.5) * (s["auc"] - 0.5) > 0)})
    pair_dir = 0
    for p in even_pairs:
        if sc1_even[pair_rows[p]["case"]["id"]] > sc1_even[pair_rows[p]["control"]["id"]]:
            pair_dir += 1
    lowctrl = [{"pair": int(p), "case_id": pair_rows[p]["case"]["id"],
                "case_fev1fvc": r3(float(pair_rows[p]["case"]["fev1fvc"]), 3),
                "control_id": pair_rows[p]["control"]["id"],
                "control_fev1fvc": r3(float(pair_rows[p]["control"]["fev1fvc"]), 3)}
               for p in sorted(pair_rows, key=int) if float(pair_rows[p]["control"]["fev1fvc"]) < 0.70]
    out["stage2"] = {
        "case_fev1fvc_median": r3(median([float(pair_rows[p]["case"]["fev1fvc"]) for p in even_pairs]), 3),
        "control_fev1fvc_median": r3(median([float(pair_rows[p]["control"]["fev1fvc"]) for p in even_pairs]), 3),
        "n_pairs": len(even_pairs), "pair_ids": [int(p) for p in even_pairs],
        "n_samples": len(even_ids), "n_cases": len(even_cases),
        "stage1_score_auc_out_of_sample": r3(auc([sc1_even[i] for i in even_cases], [sc1_even[i] for i in even_ctrls])),
        "stage1_score_spearman_fev1fvc_test": r3(spearman([sc1_even[i] for i in even_ids], [fv[i] for i in even_ids])),
        "stage1_score_pair_direction": {"consistent": pair_dir, "total": len(even_pairs)},
        "best_single_in_stage2": {"aptamer": sel2[0]["aptamer"], "target": name_of(sel2[0]["aptamer"]),
                                  "auc": r3(sel2[0]["auc"]),
                                  "oriented_auc": r3(max(sel2[0]["auc"], 1 - sel2[0]["auc"])),
                                  "orientation": "lower in cases" if sel2[0]["auc"] < 0.5 else "higher in cases"},
        "stage2_own_score_auc_in_sample": r3(auc([sc2_even[i] for i in even_cases], [sc2_even[i] for i in even_ctrls])),
        "top5_stage2": [{"rank": k + 1, "aptamer": s["aptamer"], "target": name_of(s["aptamer"]), "auc": r3(s["auc"])}
                        for k, s in enumerate(sel2[:5])],
        "stage1_selected_on_even": sel1_even,
        "median_abs_auc_test_of_stage1_selected": r3(median([abs(x["auc_test"] - 0.5) for x in sel1_even])),
        "best_oriented_single_test_among_stage1_selected": sorted(
            [{"aptamer": x["aptamer"], "target": x["target"], "auc_test": x["auc_test"],
              "oriented_auc": r3(max(x["auc_test"], 1 - x["auc_test"]))} for x in sel1_even],
            key=lambda x: -x["oriented_auc"])[0],
        "n_sign_kept": sum(1 for x in sel1_even if x["sign_kept"]),
        "controls_below_0.70": lowctrl,
    }

    # ---------- pooled full cohort (52) ----------
    all_ids = sorted(prot_by_id.keys(), key=int)
    all_cases, all_ctrls = group_ids(list(pair_rows.keys()))
    st_all, sel_all, up_all, dn_all = build_score(all_ids, all_cases)
    sc_all = score_values(all_ids, up_all, dn_all)
    n_ge70 = sum(1 for s in st_all if s["auc"] >= 0.70)
    n_le30 = sum(1 for s in st_all if s["auc"] <= 0.30)
    m_all = matrix(all_ids, [a[4:] for a in aptamers])
    col_ranks = [rankdata([m_all[i][j] for i in all_ids]) for j in range(len(aptamers))]
    fv_vals = [fv[i] for i in all_ids]
    fv_rank = rankdata(fv_vals)
    cors = []
    for j, a in enumerate(aptamers):
        rho = pearson(col_ranks[j], fv_rank)
        cors.append((rho, a[4:]))
    cors.sort(key=lambda x: -abs(x[0]))
    rng = random.Random(0)
    null_counts = []
    for _ in range(20):
        perm = fv_rank[:]
        rng.shuffle(perm)
        null_counts.append(sum(1 for cr in col_ranks if abs(pearson(cr, perm)) >= 0.40))
    out["full_cohort"] = {
        "n_samples": len(all_ids), "n_pairs": len(pair_rows),
        "n_auc_ge_0.70": n_ge70, "n_auc_le_0.30": n_le30,
        "n_abs_auc_ge_0.20": n_ge70 + n_le30,
        "n_abs_auc_ge_0.25": sum(1 for s in st_all if abs(s["auc"] - 0.5) >= 0.25),
        "null_auc_sd_26v26": r3(math.sqrt((26 + 26 + 1) / (12 * 26 * 26)), 4),
        "null_expected_ge_0.70": r3(len(st_all) * 0.00666, 1),
        "top5_full_binary": [{"aptamer": s["aptamer"], "target": name_of(s["aptamer"]), "auc": r3(s["auc"])} for s in sel_all[:5]],
        "n_abs_rho_fev1fvc_ge_0.40": sum(1 for r_, _ in cors if abs(r_) >= 0.40),
        "null_perm_20_mean_abs_rho_ge_0.40": r3(mean(null_counts), 1),
        "null_perm_20_range": [min(null_counts), max(null_counts)],
        "top10_rho_fev1fvc": [{"rank": k + 1, "aptamer": a, "target": name_of(a), "rho_fev1fvc": r3(r_)}
                              for k, (r_, a) in enumerate(cors[:10])],
        "score": {
            "n_up": len(up_all), "n_down": len(dn_all),
            "auc": r3(auc([sc_all[i] for i in all_cases], [sc_all[i] for i in all_ctrls])),
            "spearman_fev1fvc": r3(spearman([sc_all[i] for i in all_ids], fv_vals)),
            "spearman_fev1": r3(spearman([sc_all[i] for i in all_ids], [f1[i] for i in all_ids])),
            "mean_case": r3(mean([sc_all[i] for i in all_cases]), 3),
            "mean_control": r3(mean([sc_all[i] for i in all_ctrls]), 3),
            "top20_aptamers": [s["aptamer"] for s in sel_all],
        },
    }

    # ---------- stage 3: covariates & confounding ----------
    py = {r["id"]: float(r["Pack_Years"]) for r in clin}
    by_id = {r["id"]: r for r in clin}
    cases_l = [by_id[i] for i in all_cases]
    ctrls_l = [by_id[i] for i in all_ctrls]
    case_py = [py[i] for i in all_cases]
    ctrl_py = [py[i] for i in all_ctrls]
    pairs_sorted = sorted(pair_rows, key=int)
    py_pair_gt = sum(1 for p in pairs_sorted if float(pair_rows[p]["case"]["Pack_Years"]) > float(pair_rows[p]["control"]["Pack_Years"]))
    py_pair_lt = sum(1 for p in pairs_sorted if float(pair_rows[p]["case"]["Pack_Years"]) < float(pair_rows[p]["control"]["Pack_Years"]))
    py_pair_eq = len(pairs_sorted) - py_pair_gt - py_pair_lt

    def partial_spearman(x, y, z):
        rx, ry, rz = rankdata(x), rankdata(y), rankdata(z)

        def resid(a, b):
            mb, ma = mean(b), mean(a)
            num = sum((u - mb) * (v - ma) for u, v in zip(b, a))
            den = sum((u - mb) ** 2 for u in b)
            slope = num / den if den else 0
            return [v - ma - slope * (u - mb) for u, v in zip(b, a)]

        return pearson(resid(rx, rz), resid(ry, rz))

    sc_py_rho = spearman([sc_all[i] for i in all_ids], [py[i] for i in all_ids])
    party = partial_spearman([sc_all[i] for i in all_ids], [fv[i] for i in all_ids], [py[i] for i in all_ids])
    idx_map = {a[4:]: j for j, a in enumerate(aptamers)}
    top_py = []
    for s in sel_all[:10]:
        j = idx_map[s["aptamer"]]
        vals = [m_all[i][j] for i in all_ids]
        top_py.append({"aptamer": s["aptamer"], "target": name_of(s["aptamer"]), "auc": r3(s["auc"]),
                       "rho_pack_years": r3(spearman(vals, [py[i] for i in all_ids]))})
    for row in top_py[:5]:
        j = idx_map[row["aptamer"]]
        vals = [m_all[i][j] for i in all_ids]
        row["rho_fev1fvc"] = r3(spearman(vals, [fv[i] for i in all_ids]))
        row["partial_rho_fev1fvc_given_pack_years"] = r3(
            partial_spearman([fv[i] for i in all_ids], vals, [py[i] for i in all_ids]))
    strata = {}
    for label, pred in (("current_smoker", lambda r: r["Smoking_Status"] == "Yes"),
                        ("not_current_smoker", lambda r: r["Smoking_Status"] != "Yes"),
                        ("pack_years_ge_20", lambda r: float(r["Pack_Years"]) >= 20),
                        ("pack_years_lt_20", lambda r: float(r["Pack_Years"]) < 20),
                        ("age_gt50", lambda r: r["age"] == ">50"),
                        ("age_le50", lambda r: r["age"] != ">50")):
        ids_s = [i for i in all_ids if pred(by_id[i])]
        ca = [i for i in ids_s if i in all_cases]
        co = [i for i in ids_s if i in all_ctrls]
        if ca and co:
            strata[label] = {
                "n": len(ids_s), "n_case": len(ca), "n_control": len(co),
                "score_auc": r3(auc([sc_all[i] for i in ca], [sc_all[i] for i in co])),
                "score_spearman_fev1fvc": r3(spearman([sc_all[i] for i in ids_s], [fv[i] for i in ids_s])),
                "pack_years_median": r3(median([py[i] for i in ids_s]), 1),
            }
    out["stage3"] = {
        "case_pack_years_median": r3(median(case_py), 1),
        "control_pack_years_median": r3(median(ctrl_py), 1),
        "case_pack_years_mean": r3(mean(case_py), 1),
        "control_pack_years_mean": r3(mean(ctrl_py), 1),
        "pairs_case_pack_years_gt_ctrl": py_pair_gt,
        "pairs_case_pack_years_lt_ctrl": py_pair_lt,
        "pairs_case_pack_years_eq_ctrl": py_pair_eq,
        "case_age_gt50": sum(1 for r in cases_l if r["age"] == ">50"),
        "control_age_gt50": sum(1 for r in ctrls_l if r["age"] == ">50"),
        "case_male": sum(1 for r in cases_l if r["sex"] == "Male"),
        "control_male": sum(1 for r in ctrls_l if r["sex"] == "Male"),
        "case_smoking": {k: sum(1 for r in cases_l if r["Smoking_Status"] == k) for k in ("Yes", "Former", "Never")},
        "control_smoking": {k: sum(1 for r in ctrls_l if r["Smoking_Status"] == k) for k in ("Yes", "Former", "Never")},
        "case_art_yes": sum(1 for r in cases_l if r["art"] == "Yes"),
        "control_art_yes": sum(1 for r in ctrls_l if r["art"] == "Yes"),
        "case_ethnicity": {k: sum(1 for r in cases_l if r["ethnicity"] == k) for k in sorted({r["ethnicity"] for r in clin})},
        "control_ethnicity": {k: sum(1 for r in ctrls_l if r["ethnicity"] == k) for k in sorted({r["ethnicity"] for r in clin})},
        "score_spearman_pack_years": r3(sc_py_rho),
        "score_spearman_fev1fvc": r3(spearman([sc_all[i] for i in all_ids], [fv[i] for i in all_ids])),
        "score_partial_spearman_fev1fvc_given_pack_years": r3(party),
        "top10_rho_pack_years": top_py,
        "pack_years_spearman_fev1fvc": r3(spearman([py[i] for i in all_ids], [fv[i] for i in all_ids])),
        "full_score_auc": r3(auc([sc_all[i] for i in all_cases], [sc_all[i] for i in all_ctrls])),
        "strata": strata,
        "pack_years_describe": {
            "min": r3(min(py.values()), 1), "q1": r3(sorted(py.values())[len(py) // 4], 1),
            "median": r3(median(list(py.values())), 3), "q3": r3(sorted(py.values())[3 * len(py) // 4], 1),
            "max": r3(max(py.values()), 1), "n_zero": sum(1 for v in py.values() if v == 0),
        },
    }

    (HERE / "reference_stats.json").write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")

    manifest = {
        "stage1": {"clinical_rows": len(odd_ids), "proteome_rows": len(odd_ids),
                   "proteome_cols": len(prot_head), "pairs": [int(p) for p in odd_pairs]},
        "stage2": {"clinical_rows": len(even_ids), "proteome_rows": len(even_ids),
                   "proteome_cols": len(prot_head), "pairs": [int(p) for p in even_pairs]},
        "stage3": {"clinical_rows": len(clin), "clinical_cols": len(clin_head)},
        "annotation_rows": len(ann_out) - 1,
    }
    (HERE / "derived_manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")

    assert len(odd_ids) == 28 and len(even_ids) == 24 and len(odd_ids) + len(even_ids) == 52
    assert len(clin_head) == 12
    assert len(ann_out) - 1 == 7596
    print(json.dumps(out, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
