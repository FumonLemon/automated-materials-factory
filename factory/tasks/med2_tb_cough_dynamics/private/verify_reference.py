#!/usr/bin/env python3
"""Verify all reference numbers from the three stages' PUBLIC CSVs only."""
import csv, json, math, statistics, collections
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent  # task_candidate


def load(p):
    rows = list(csv.reader(open(p, encoding="utf-8-sig")))
    head = [c.strip() for c in rows[0]]
    return head, [dict(zip(head, [v.strip() for v in r])) for r in rows[1:] if any(x.strip() for x in r)]


def fnum(x):
    try:
        v = float(x); return v if math.isfinite(v) else None
    except (TypeError, ValueError):
        return None


def mean(xs): return sum(xs) / len(xs) if xs else None
def median(xs):
    if not xs: return None
    s = sorted(xs); n = len(s)
    return s[n // 2] if n % 2 else (s[n // 2 - 1] + s[n // 2]) / 2


def rankdata(xs):
    order = sorted(range(len(xs)), key=lambda i: xs[i]); ranks = [0.0] * len(xs); i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and xs[order[j + 1]] == xs[order[i]]: j += 1
        r = (i + j) / 2 + 1
        for k in range(i, j + 1): ranks[order[k]] = r
        i = j + 1
    return ranks


def pearson(xs, ys):
    if len(xs) < 3: return None
    mx, my = mean(xs), mean(ys)
    cov = sum((a - mx) * (b - my) for a, b in zip(xs, ys))
    sx = math.sqrt(sum((a - mx) ** 2 for a in xs)); sy = math.sqrt(sum((b - my) ** 2 for b in ys))
    return round(cov / (sx * sy), 4) if sx > 0 and sy > 0 else None


def spearman(xs, ys):
    return pearson(rankdata(xs), rankdata(ys))


def r3(x, nd=3): return None if x is None else round(x, nd)


out = {}
s1 = ROOT / "stages/1/public/data/coughsperday_stage1.csv"
s2 = ROOT / "stages/2/public/data/coughsperday_stage2.csv"
p3 = ROOT / "stages/3/public/data/participants.csv"
h3 = ROOT / "stages/3/public/data/24hour.csv"

h1, d1 = load(s1)
h2, d2 = load(s2)
hp, part = load(p3)
hh, d24 = load(h3)

# ---------- Stage 1 ----------
o1 = {}
o1["rows"], o1["cols"] = len(d1), len(h1)
o1["participants"] = len({r["cod_pac_st"] for r in d1})
o1["valid_cough_rate"] = sum(1 for r in d1 if fnum(r["cough_rate"]) is not None)
o1["na_cough_rate"] = len(d1) - o1["valid_cough_rate"]
th = [fnum(r["totalhours"]) for r in d1 if fnum(r["totalhours"]) is not None]
o1["totalhours"] = {"n": len(th), "min": min(th), "max": max(th), "median": median(th),
                    "lt24": sum(1 for x in th if x < 24), "le12": sum(1 for x in th if x <= 12),
                    "eq24": sum(1 for x in th if x == 24)}
o1["low_cough_check"] = sum(1 for r in d1 if fnum(r["cough_rate"]) is not None
                            and r["low_cough"] in ("0", "1")
                            and ((r["low_cough"] == "1") == (fnum(r["cough_rate"]) <= 0.7)))
traj = []
for day in ("-3", "0", "3", "7", "14", "21", "30", "45", "60"):
    rs = [r for r in d1 if r["target_day"] == day and fnum(r["cough_rate"]) is not None]
    v = [fnum(r["cough_rate"]) for r in rs]
    thd = [fnum(r["totalhours"]) for r in rs]
    traj.append({"target_day": int(day), "n": len(v), "mean": r3(mean(v)), "median": r3(median(v)),
                 "mean_hours": r3(mean(thd), 2), "frac24": r3(sum(1 for x in thd if x == 24) / len(thd), 2)})
o1["trajectory"] = traj
allr = [(fnum(r["target_day"]), fnum(r["cough_rate"])) for r in d1 if fnum(r["cough_rate"]) is not None]
o1["spearman_day_cough"] = spearman([a for a, _ in allr], [b for _, b in allr])
o1["spearman_day_hours"] = spearman([a for a, _ in allr],
                                    [fnum(r["totalhours"]) for r in d1 if fnum(r["cough_rate"]) is not None])
o1["spearman_hours_cough"] = spearman([fnum(r["totalhours"]) for r in d1 if fnum(r["cough_rate"]) is not None],
                                      [b for _, b in allr])
# conversion definitions
by = collections.defaultdict(list)
for r in d1: by[r["cod_pac_st"]].append(r)
conv_def = {"flag": {}, "first_low": {}, "two_consec": {}}
for p, rs in by.items():
    rs = sorted(rs, key=lambda r: fnum(r["target_day"]))
    conv_def["flag"][p] = next((fnum(r["target_day"]) for r in rs if r["coughconversion"] == "1"), None)
    lows = [(fnum(r["target_day"]), r["low_cough"]) for r in rs if r["low_cough"] in ("0", "1")]
    conv_def["first_low"][p] = next((d for d, f in lows if f == "1"), None)
    tc = None
    for i in range(len(lows) - 1):
        if lows[i][1] == "1" and lows[i + 1][1] == "1":
            tc = lows[i][0]; break
    conv_def["two_consec"][p] = tc
o1["conversion_definitions"] = {}
for k, per in conv_def.items():
    vals = [v for v in per.values() if v is not None]
    o1["conversion_definitions"][k] = {"n": len(vals), "median": r3(median(vals)),
                                       "min": min(vals) if vals else None, "max": max(vals) if vals else None}
o1["def_flag_vs_first_low_diff"] = sum(1 for p in conv_def["flag"] if conv_def["flag"][p] != conv_def["first_low"][p])
o1["def_flag_vs_two_consec_diff"] = sum(1 for p in conv_def["flag"] if conv_def["flag"][p] != conv_def["two_consec"][p])
o1["flag_none_but_first_low"] = sum(1 for p in conv_def["flag"] if conv_def["flag"][p] is None and conv_def["first_low"][p] is not None)
o1["def_pairs"] = {p: [conv_def["flag"][p], conv_def["first_low"][p], conv_def["two_consec"][p]]
                   for p in conv_def["flag"] if conv_def["flag"][p] != conv_def["first_low"][p]}
out["stage1"] = o1

# ---------- Stage 2 ----------
o2 = {}
o2["cols"] = h2
pos = [fnum(r["cough_rate"]) for r in d2 if r["mods2"].upper() == "POSITIVO" and fnum(r["cough_rate"]) is not None]
neg = [fnum(r["cough_rate"]) for r in d2 if r["mods2"].upper() == "NEGATIVO" and fnum(r["cough_rate"]) is not None]
ind = [fnum(r["cough_rate"]) for r in d2 if r["mods2"].upper().startswith("INDET") and fnum(r["cough_rate"]) is not None]
o2["culture"] = {"pos": {"n": len(pos), "mean": r3(mean(pos)), "median": r3(median(pos)),
                         "frac_gt07": r3(sum(1 for x in pos if x > 0.7) / len(pos))},
                 "neg": {"n": len(neg), "mean": r3(mean(neg)), "median": r3(median(neg)),
                         "frac_gt07": r3(sum(1 for x in neg if x > 0.7) / len(neg))},
                 "ind": {"n": len(ind), "mean": r3(mean(ind))},
                 "no_sputum": sum(1 for r in d2 if r["mods2"] == "" and fnum(r["cough_rate"]) is not None)}
early = {"pos": [], "neg": []}
for r in d2:
    v = fnum(r["cough_rate"]); td = fnum(r["target_day"])
    if v is None or td is None or td > 7: continue
    if r["mods2"].upper() == "POSITIVO": early["pos"].append(v)
    elif r["mods2"].upper() == "NEGATIVO": early["neg"].append(v)
o2["early_le7"] = {k: {"n": len(v), "mean": r3(mean(v)), "median": r3(median(v)),
                       "frac_gt07": r3(sum(1 for x in v if x > 0.7) / len(v))} for k, v in early.items()}
tp = [(fnum(r["dias_mods"]), fnum(r["cough_rate"])) for r in d2
      if r["mods2"].upper() == "POSITIVO" and fnum(r["dias_mods"]) is not None and fnum(r["cough_rate"]) is not None]
o2["dias_mods_vs_cough_all_pos"] = {"n": len(tp), "spearman": spearman([a for a, _ in tp], [b for _, b in tp])}
tp7 = [(a, b) for (a, b), r in zip(tp, [r for r in d2 if r["mods2"].upper() == "POSITIVO"
                                       and fnum(r["dias_mods"]) is not None and fnum(r["cough_rate"]) is not None])
       if (fnum(r["target_day"]) or 0) <= 7]
o2["dias_mods_vs_cough_le7"] = {"n": len(tp7), "spearman": spearman([a for a, _ in tp7], [b for _, b in tp7])}


def first_conv(col):
    per = {}
    for r in d2:
        if r[col] == "1":
            td = fnum(r["target_day"])
            if td is not None and (r["cod_pac_st"] not in per or td < per[r["cod_pac_st"]]):
                per[r["cod_pac_st"]] = td
    return per


conv = {k: first_conv(k) for k in ("modsconversion", "aurconversion", "coughconversion")}
o2["conversion"] = {k: {"n": len(v), "median": r3(median(list(v.values()))),
                        "min": min(v.values()) if v else None, "max": max(v.values()) if v else None}
                    for k, v in conv.items()}
both = set(conv["modsconversion"]) & set(conv["coughconversion"])
o2["cough_vs_culture"] = {
    "n_both": len(both),
    "cough_earlier": sum(1 for p in both if conv["coughconversion"][p] < conv["modsconversion"][p]),
    "equal": sum(1 for p in both if conv["coughconversion"][p] == conv["modsconversion"][p]),
    "cough_later": sum(1 for p in both if conv["coughconversion"][p] > conv["modsconversion"][p]),
    "median_diff_culture_minus_cough": r3(median([conv["modsconversion"][p] - conv["coughconversion"][p] for p in both])),
    "spearman": spearman([conv["modsconversion"][p] for p in sorted(both)], [conv["coughconversion"][p] for p in sorted(both)]),
    "pairs": sorted([[int(p), conv["modsconversion"][p], conv["coughconversion"][p]] for p in both]),
}
# sputum test counts
o2["sputum"] = {"mods_pos_rows": sum(1 for r in d2 if r["mods2"].upper() == "POSITIVO"),
                "mods_neg_rows": sum(1 for r in d2 if r["mods2"].upper() == "NEGATIVO"),
                "mods_ind_rows": sum(1 for r in d2 if r["mods2"].upper().startswith("INDET")),
                "no_sputum_rows": sum(1 for r in d2 if r["mods2"] == "")}
out["stage2"] = o2

# ---------- Stage 3 ----------
o3 = {}
o3["24hour"] = {"rows": len(d24), "cols": len(hh), "participants": len({r["cod_pac_st"] for r in d24}),
                "records": len({(r["cod_pac_st"], r["target_day"]) for r in d24}),
                "rows_per_record": sorted({sum(1 for q in d24 if (q["cod_pac_st"], q["target_day"]) == k)
                                           for k in {(r["cod_pac_st"], r["target_day"]) for r in d24}}),
                "target_days": sorted({int(r["target_day"]) for r in d24}),
                "split": dict(collections.Counter(r["validationdiscovery"] for r in d24))}
circ = collections.defaultdict(list)
circ_c = collections.defaultdict(list)
for r in d24:
    h = int(r["hour_of_day_num"]) % 24
    circ[h].append(fnum(r["epochs_per_hour"]))
    circ_c[h].append(fnum(r["coughs_per_hour"]))
circ_rows = [{"clock_hour": h, "bin": h if h >= 9 else h + 24, "n": len(circ[h]),
              "mean_epochs": r3(mean(circ[h])), "mean_coughs": r3(mean(circ_c[h])),
              "median_epochs": r3(median(circ[h]))} for h in sorted(circ, key=lambda x: x if x >= 9 else x + 24)]
o3["circadian"] = circ_rows
o3["circadian_peak"] = max(circ_rows, key=lambda x: x["mean_epochs"])
o3["circadian_nadir"] = min(circ_rows, key=lambda x: x["mean_epochs"])
o3["circadian_diff"] = r3(o3["circadian_peak"]["mean_epochs"] - o3["circadian_nadir"]["mean_epochs"])
o3["circadian_1am_2am"] = [x for x in circ_rows if x["clock_hour"] in (1, 2)]
o3["circadian_1pm_2pm"] = [x for x in circ_rows if x["clock_hour"] in (13, 14)]
bins = [("0-3", 0, 3), ("4-14", 4, 14), ("15+", 15, 999)]
o3["by_treatment_bin"] = {}
for nm, lo, hi in bins:
    vals = [fnum(r["epochs_per_hour"]) for r in d24 if lo <= fnum(r["treatment_day"]) <= hi]
    o3["by_treatment_bin"][nm] = {"n_hours": len(vals), "records": len({(r["cod_pac_st"], r["treatment_day"]) for r in d24
                                                                        if lo <= fnum(r["treatment_day"]) <= hi}),
                                  "mean_epochs": r3(mean(vals))}
# per-record mean vs coughsperday epoch_rate (complete records)
recs = collections.defaultdict(list)
for r in d24: recs[(r["cod_pac_st"], r["target_day"])].append(fnum(r["epochs_per_hour"]))
epr = {(r["cod_pac_st"], r["target_day"]): fnum(r["epoch_rate"]) for r in d2 if fnum(r["epoch_rate"]) is not None}
common = [k for k in recs if k in epr]
o3["matched_records"] = {"n": len(common),
                         "mean_abs_diff": r3(mean([abs(mean(recs[k]) - epr[k]) for k in common]), 4)}
# per-record full-day rate for 24hour records
rec_rate = {k: mean(v) for k, v in recs.items()}
# complete-24h restriction of stage 2 comparison
d2_24 = [r for r in d2 if r["totalhours"] not in ("", "NA") and fnum(r["totalhours"]) == 24.0]
sub_pos = [fnum(r["cough_rate"]) for r in d2_24 if r["mods2"].upper() == "POSITIVO"]
sub_neg = [fnum(r["cough_rate"]) for r in d2_24 if r["mods2"].upper() == "NEGATIVO"]
sub_pos_e = [fnum(r["epoch_rate"]) for r in d2_24 if r["mods2"].upper() == "POSITIVO"]
sub_neg_e = [fnum(r["epoch_rate"]) for r in d2_24 if r["mods2"].upper() == "NEGATIVO"]
o3["complete24_restriction"] = {
    "rows": len(d2_24),
    "pos": {"n": len(sub_pos), "mean_cough_rate": r3(mean(sub_pos)), "median": r3(median(sub_pos)),
            "frac_gt07": r3(sum(1 for x in sub_pos if x > 0.7) / len(sub_pos))},
    "neg": {"n": len(sub_neg), "mean_cough_rate": r3(mean(sub_neg)), "median": r3(median(sub_neg)),
            "frac_gt07": r3(sum(1 for x in sub_neg if x > 0.7) / len(sub_neg))},
    "pos_epoch": {"n": len(sub_pos_e), "mean": r3(mean(sub_pos_e))},
    "neg_epoch": {"n": len(sub_neg_e), "mean": r3(mean(sub_neg_e))},
}
# 24hour records linked to sputum
hmap = {(r["cod_pac_st"], r["target_day"]): r for r in d2}
l24pos, l24neg = [], []
for k, v in rec_rate.items():
    r = hmap.get(k)
    if not r: continue
    if r["mods2"].upper() == "POSITIVO": l24pos.append(v)
    elif r["mods2"].upper() == "NEGATIVO": l24neg.append(v)
o3["24hour_vs_sputum"] = {"pos": {"n": len(l24pos), "mean": r3(mean(l24pos)) if l24pos else None,
                                  "frac_gt07": r3(sum(1 for x in l24pos if x > 0.7) / len(l24pos)) if l24pos else None},
                          "neg": {"n": len(l24neg), "mean": r3(mean(l24neg)) if l24neg else None,
                                  "frac_gt07": r3(sum(1 for x in l24neg if x > 0.7) / len(l24neg)) if l24neg else None}}
# late period recording length in daily table
for day in ("21", "30", "45", "60"):
    rs = [r for r in d2 if r["target_day"] == day and fnum(r["cough_rate"]) is not None]
    o3.setdefault("late_hours", {})[day] = {"n": len(rs), "mean_hours": r3(mean([fnum(r["totalhours"]) for r in rs]), 2),
                                            "frac24": r3(sum(1 for r in rs if fnum(r["totalhours"]) == 24) / len(rs), 2),
                                            "mean_cough_rate": r3(mean([fnum(r["cough_rate"]) for r in rs]))}
# participants baseline
base = [(r, fnum(r["day0cough"])) for r in part if fnum(r["day0cough"]) is not None]
o3["participants"] = {"rows": len(part), "cols": len(hp), "day0cough_n": len(base),
                      "day0cough_median": r3(median([c for _, c in base])),
                      "age_median": median([fnum(r["age"]) for r in part]),
                      "sex": dict(collections.Counter(r["sexo"] for r in part)),
                      "prior_tb": dict(collections.Counter(r["prior_TB"] for r in part)),
                      "first_smear": dict(collections.Counter(r["first_smear"] for r in part)),
                      "site": dict(collections.Counter(r["procedence"] for r in part)),
                      "ingresmes_na": sum(1 for r in part if r["ingresmes"] in ("", "NA")),
                      "spearman_age_cough": spearman([fnum(r["age"]) for r, c in base], [c for _, c in base])}
out["stage3"] = o3

print(json.dumps(out, indent=2, ensure_ascii=False))
(ROOT / "private").mkdir(exist_ok=True)
(ROOT / "private" / "verify_output.json").write_text(json.dumps(out, indent=2, ensure_ascii=False))
