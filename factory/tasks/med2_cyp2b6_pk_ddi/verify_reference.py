"""Recompute reference anchors from task_candidate public CSVs only (stdlib)."""
import csv
import math
from collections import defaultdict
from pathlib import Path

TASK = Path(__file__).resolve().parent
D1 = TASK / "stages/1/public/data/arm_dha_samples.csv"
D2 = TASK / "stages/2/public/data/cyp2b6_genotypes.csv"
D3 = TASK / "stages/3/public/data/lf_dlf_samples.csv"

geno = {r["subject_id"]: (r["group"], r["CYP2B6_516G_T_genotype"]) for r in csv.DictReader(D2.open())}
arm = list(csv.DictReader(D1.open()))
lf = list(csv.DictReader(D3.open()))

LLOQ = {"ARM_ng_mL": 1.14, "DHA_ng_mL": 1.14, "LF_ng_mL": 7.77, "DLF_ng_mL": 0.808}


def val(s, col, rule="zero"):
    if s.strip().upper().startswith("<"):
        return 0.0 if rule == "zero" else LLOQ[col] / 2
    return float(s)


def trapz(pts):
    pts = sorted(pts)
    return sum((c0 + c1) / 2 * (t1 - t0) for (t0, c0), (t1, c1) in zip(pts, pts[1:]))


def gmean(xs):
    xs = [x for x in xs if x > 0]
    return math.exp(sum(math.log(x) for x in xs) / len(xs))


def med(xs):
    xs = sorted(xs)
    n = len(xs)
    return xs[n // 2] if n % 2 else (xs[n // 2 - 1] + xs[n // 2]) / 2


def metrics(rows, col, rule="zero", tmax_h=8.0, complete_only=False, minpts=4, day=0):
    by = defaultdict(list)
    for r in rows:
        if int(r["day"]) != day:
            continue
        by[r["subject_id"]].append((float(r["hour"]), val(r[col], col, rule)))
    out = {}
    for s, pts in by.items():
        if complete_only and len(pts) < 8:
            continue
        sel = [(t, c) for t, c in pts if t <= tmax_h]
        if len(sel) >= minpts:
            out[s] = {"auc": trapz(sel), "cmax": max(c for _, c in sel),
                      "tmax": max(sel, key=lambda p: p[1])[0]}
    return out


def table(m, keyfn):
    res = {}
    for g in ("GG", "TT"):
        res[g] = {}
        for G in ("patient", "volunteer"):
            vals = [m[s] for s in m if keyfn(s) == (G, g)]
            res[g][G] = {"n": len(vals), "auc": gmean([v["auc"] for v in vals]),
                         "cmax": gmean([v["cmax"] for v in vals])}
        res[g]["p_v"] = res[g]["patient"]["auc"] / res[g]["volunteer"]["auc"]
        res[g]["p_v_cmax"] = res[g]["patient"]["cmax"] / res[g]["volunteer"]["cmax"]
    res["tt_gg_patient"] = res["TT"]["patient"]["auc"] / res["GG"]["patient"]["auc"]
    res["tt_gg_volunteer"] = res["TT"]["volunteer"]["auc"] / res["GG"]["volunteer"]["auc"]
    res["interaction"] = res["tt_gg_patient"] / res["tt_gg_volunteer"]
    res["interaction_cmax"] = (res["TT"]["patient"]["cmax"] / res["GG"]["patient"]["cmax"]) / (
        res["TT"]["volunteer"]["cmax"] / res["GG"]["volunteer"]["cmax"])
    return res


def by_subject_arm(s):
    return geno[s]


def by_subject_genotype(s):
    return geno[s][1]


def show(label, r):
    print(f"== {label}")
    for g in ("GG", "TT"):
        b = r[g]
        print(f"  {g}: n {b['patient']['n']}/{b['volunteer']['n']} "
              f"AUC {b['patient']['auc']:.3f} vs {b['volunteer']['auc']:.3f} P/V {b['p_v']:.3f} "
              f"Cmax {b['patient']['cmax']:.2f}/{b['volunteer']['cmax']:.2f} P/V {b['p_v_cmax']:.3f}")
    print(f"  TT/GG patient {r['tt_gg_patient']:.3f} volunteer {r['tt_gg_volunteer']:.3f} "
          f"interaction {r['interaction']:.2f} cmax_interaction {r['interaction_cmax']:.2f}")


assert len({r["subject_id"] for r in arm}) == 62 and len(arm) == 484
assert len({r["subject_id"] for r in lf}) == 62 and len(lf) == 598
assert len(geno) == 302
pk_ids = sorted({r["subject_id"] for r in arm})
cells = {(G, g): sum(1 for s in pk_ids if geno[s] == (G, g)) for G in ("patient", "volunteer") for g in ("GG", "TT", "GT")}
print("cells", cells)
assert cells == {("patient", "GG"): 16, ("patient", "TT"): 15, ("patient", "GT"): 0,
                 ("volunteer", "GG"): 16, ("volunteer", "TT"): 15, ("volunteer", "GT"): 0}

# stage 1 group-only
for col in ("ARM_ng_mL", "DHA_ng_mL"):
    m = metrics(arm, col)
    p = gmean([m[s]["auc"] for s in m if geno[s][0] == "patient"])
    v = gmean([m[s]["auc"] for s in m if geno[s][0] == "volunteer"])
    cp = gmean([m[s]["cmax"] for s in m if geno[s][0] == "patient"])
    cv = gmean([m[s]["cmax"] for s in m if geno[s][0] == "volunteer"])
    print(col, "stage1 P/V auc", round(p / v, 3), "cmax", round(cp / cv, 3), "P", round(p, 3), "V", round(v, 3))

# stage 2
r_arm = table(metrics(arm, "ARM_ng_mL"), by_subject_arm)
show("ARM default", r_arm)
r_dha = table(metrics(arm, "DHA_ng_mL"), by_subject_arm)
show("DHA default", r_dha)
# stage 3 sensitivity
show("ARM LLOQ/2", table(metrics(arm, "ARM_ng_mL", rule="half"), by_subject_arm))
show("DHA LLOQ/2", table(metrics(arm, "DHA_ng_mL", rule="half"), by_subject_arm))
show("ARM complete", table(metrics(arm, "ARM_ng_mL", complete_only=True), by_subject_arm))
show("ARM 0-4h", table(metrics(arm, "ARM_ng_mL", tmax_h=4.0), by_subject_arm))
show("DHA 0-4h", table(metrics(arm, "DHA_ng_mL", tmax_h=4.0), by_subject_arm))
# LF
r_lf = table(metrics(lf, "LF_ng_mL"), by_subject_arm)
show("LF D0", r_lf)
r_dlf = table(metrics(lf, "DLF_ng_mL"), by_subject_arm)
show("DLF D0", r_dlf)
dlf_lloq = [(r["subject_id"], r["timepoint"]) for r in lf if r["DLF_ng_mL"].upper().startswith("<")]
print("DLF <LLOQ subjects", {s for s, _ in dlf_lloq}, len(dlf_lloq))
for tp in ("D7 H168", "D14 H336"):
    for col in ("LF_ng_mL", "DLF_ng_mL"):
        for g in ("GG", "TT"):
            row = []
            for G in ("patient", "volunteer"):
                xs = [val(r[col], col) for r in lf if r["timepoint"] == tp and geno[r["subject_id"]] == (G, g)]
                row.append((len(xs), round(gmean(xs), 1), round(med(xs), 1)))
            print(tp, col, g, row, "P/V", round(row[0][1] / row[1][1], 3))
print("assertions OK")
