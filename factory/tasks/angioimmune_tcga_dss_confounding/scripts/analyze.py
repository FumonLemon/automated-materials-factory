#!/usr/bin/env python3
"""Pan-cancer angio-immune clusters (TCGA) — cluster/subtype/survival recomputation (stdlib only).

Reads source_data/angio-immune-clusters.xlsx (sheets: clusters, Thorsson, Survival, By Cancer Type).
Writes: evidence/analysis_output.json
"""
import json
import math
import re
import zipfile
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "source_data"
NS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
BOOK = "angio-immune-clusters.xlsx"


def xlsx_sheets(path):
    z = zipfile.ZipFile(path)
    shared = []
    if "xl/sharedStrings.xml" in z.namelist():
        for si in ET.fromstring(z.read("xl/sharedStrings.xml")).findall(NS + "si"):
            shared.append("".join(t.text or "" for t in si.iter(NS + "t")))
    wb = ET.fromstring(z.read("xl/workbook.xml"))
    rels = {r.get("Id"): r.get("Target") for r in ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))}
    out = {}
    for sh in wb.find(NS + "sheets").findall(NS + "sheet"):
        rid = [v for k, v in sh.attrib.items() if k.endswith("}id")][0]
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
        out[sh.get("name")] = rows
    return out


def fnum(x):
    try:
        v = float(x)
        return v if math.isfinite(v) else None
    except (TypeError, ValueError):
        return None


def mat_inv(m):
    n = len(m)
    a = [row[:] + [1.0 if i == j else 0.0 for j in range(n)] for i, row in enumerate(m)]
    for col in range(n):
        piv = max(range(col, n), key=lambda r: abs(a[r][col]))
        a[col], a[piv] = a[piv], a[col]
        pv = a[col][col]
        if abs(pv) < 1e-12:
            return None
        a[col] = [x / pv for x in a[col]]
        for r in range(n):
            if r != col and a[r][col] != 0:
                f = a[r][col]
                a[r] = [x - f * y for x, y in zip(a[r], a[col])]
    return [row[n:] for row in a]


def km(times, events, tmax=1825.0):
    """Kaplan-Meier survival S(t) at tmax; returns (S, variance via Greenwood)."""
    pts = sorted(zip(times, events), key=lambda x: x[0])
    s = 1.0
    var_sum = 0.0
    n_risk = len(pts)
    i = 0
    while i < len(pts):
        t = pts[i][0]
        if t > tmax:
            break
        d = 0
        while i < len(pts) and pts[i][0] == t:
            d += pts[i][1]
            i += 1
        if n_risk > 0 and d > 0:
            s *= (1 - d / n_risk)
            var_sum += d / (n_risk * (n_risk - d)) if n_risk > d else 0
        n_risk -= d
    return {"s": round(s, 4), "se": round(s * math.sqrt(var_sum), 4) if var_sum else 0.0}


def logrank(groups, tmax=None):
    """groups: dict label -> list of (time, event). Returns chi2, df, p-ish."""
    labels = sorted(groups)
    obs = Counter()
    exp = Counter()
    # risk sets
    all_times = sorted({t for g in groups.values() for t, e in g if e == 1})
    V = [[0.0] * len(labels) for _ in labels]
    for t in all_times:
        if tmax and t > tmax:
            break
        n = {l: sum(1 for tt, ee in groups[l] if tt >= t) for l in labels}
        d = {l: sum(1 for tt, ee in groups[l] if tt == t and ee == 1) for l in labels}
        N = sum(n.values())
        D = sum(d.values())
        if N == 0 or D == 0:
            continue
        for l in labels:
            obs[l] += d[l]
            exp[l] += D * n[l] / N
        if N > 1:
            for i, a in enumerate(labels):
                for j, b in enumerate(labels):
                    V[i][j] += D * (n[a] / N) * ((1 if a == b else 0) - n[b] / N) * (N - D) / (N - 1)
    # drop last group for the test
    k = len(labels) - 1
    if k < 1:
        return None
    dvec = [obs[l] - exp[l] for l in labels[:k]]
    Vk = [[V[i][j] for j in range(k)] for i in range(k)]
    inv = mat_inv(Vk)
    if inv is None:
        return None
    chi2 = sum(dvec[i] * inv[i][j] * dvec[j] for i in range(k) for j in range(k))
    return {"chi2": round(chi2, 2), "df": k, "observed": {l: obs[l] for l in labels},
            "expected": {l: round(exp[l], 1) for l in labels}}


def chi2_table(rows):
    """rows: list of lists (contingency table). Returns (chi2, df)."""
    r = [sum(x) for x in rows]
    c = [sum(row[j] for row in rows) for j in range(len(rows[0]))]
    n = sum(r)
    if not n:
        return None
    chi2 = 0.0
    for i, row in enumerate(rows):
        for j, o in enumerate(row):
            e = r[i] * c[j] / n
            if e > 0:
                chi2 += (o - e) ** 2 / e
    return round(chi2, 2), (len(rows) - 1) * (len(rows[0]) - 1)


def main():
    sh = xlsx_sheets(SRC / BOOK)
    out = {}
    # ---------- raw clusters sheet (all 11,069 samples) ----------
    cl = sh["clusters"]
    chdr = [str(c).strip() for c in cl[0]]
    cj = chdr.index("Cluster")
    cl_counts = Counter(str(r[cj]).strip() for r in cl[1:] if len(r) > cj and str(r[cj]).strip())
    out["clusters_sheet"] = {"rows": len(cl) - 1, "cluster_counts": dict(sorted(cl_counts.items())),
                             "unique_barcodes": len({str(r[0]).strip() for r in cl[1:] if r})}
    # ---------- clusters / Thorsson ----------
    th = sh["Thorsson"]
    hdr = [str(c).strip() for c in th[0]]
    ia, ib, ic, id_ = hdr.index("TCGA Participant Barcode"), hdr.index("TCGA Study"), hdr.index("Immune Subtype"), hdr.index("Angio-Immune Cluster")
    recs = []
    for r in th[1:]:
        if len(r) <= max(ia, ib, ic, id_):
            r = list(r) + [""] * (max(ia, ib, ic, id_) + 1 - len(r))
        if not str(r[id_]).strip():
            continue
        recs.append({"patient": str(r[ia]).strip(), "study": str(r[ib]).strip(),
                     "immune": str(r[ic]).strip(), "cluster": str(r[id_]).strip()})
    out["coverage"] = {
        "samples_with_cluster": len(recs),
        "unique_patients": len({r["patient"] for r in recs}),
        "cluster_counts": dict(sorted(Counter(r["cluster"] for r in recs).items())),
        "immune_subtype_counts": dict(sorted(Counter(r["immune"] for r in recs).items())),
        "n_cancer_types": len({r["study"] for r in recs}),
        "cancer_type_counts_top10": Counter(r["study"] for r in recs).most_common(10),
    }
    # cluster x immune subtype
    ct = defaultdict(Counter)
    for r in recs:
        ct[r["cluster"]][r["immune"]] += 1
    out["cluster_by_immune_subtype"] = {k: dict(sorted(v.items())) for k, v in sorted(ct.items())}
    out["cluster_by_immune_subtype_pct"] = {
        k: {kk: round(vv / sum(v.values()), 4) for kk, vv in sorted(v.items())} for k, v in sorted(ct.items())}

    # cluster x cancer type (Thorsson 10,167) — composition confound check
    cc = defaultdict(Counter)
    for r in recs:
        cc[r["study"]][r["cluster"]] += 1
    out["cluster_by_cancer_type"] = {
        c: {"n": sum(v.values()), **{k: v.get(k, 0) for k in ("1", "2", "3")},
            "pct": {k: round(v.get(k, 0) / sum(v.values()), 3) for k in ("1", "2", "3")}}
        for c, v in sorted(cc.items(), key=lambda kv: -sum(kv[1].values()))}
    table = [[cc[c].get(k, 0) for c in sorted(cc)] for k in ("1", "2", "3")]
    out["chi2_cluster_by_cancer_type"] = chi2_table(table)

    # ---------- survival ----------
    su = sh["Survival"]
    shdr = [str(c).strip() for c in su[0]]
    jt, je, jc = shdr.index("DSS.time.cr"), shdr.index("DSS_cr"), shdr.index("Cluster")
    jct = shdr.index("cancer type")
    srecs = []
    bad_time = 0
    for r in su[1:]:
        if not r or len(r) <= max(jt, je, jc):
            continue
        t, e, c = fnum(r[jt]), fnum(r[je]), str(r[jc]).strip()
        if t is None:
            bad_time += 1
            continue
        if not c or e is None:
            continue
        srecs.append({"t": t, "e": int(e), "cluster": c, "cancer": str(r[jct]).strip()})
    out["survival"] = {
        "rows": len(srecs), "dropped_non_numeric_time": bad_time,
        "events": sum(r["e"] for r in srecs),
        "event_rate": round(sum(r["e"] for r in srecs) / len(srecs), 4),
        "cluster_counts": dict(sorted(Counter(r["cluster"] for r in srecs).items())),
        "median_followup_days": sorted(r["t"] for r in srecs)[len(srecs) // 2],
    }
    # KM 5-year DSS by cluster
    byc = defaultdict(list)
    for r in srecs:
        byc[r["cluster"]].append((r["t"], r["e"]))
    out["km_5y_by_cluster"] = {k: km([t for t, e in v], [e for t, e in v]) for k, v in sorted(byc.items())}
    out["five_year_death_overall_by_cluster"] = {}
    for k, v in sorted(byc.items()):
        d5 = sum(1 for t, e in v if e == 1 and t <= 1825)
        out["five_year_death_overall_by_cluster"][k] = {"n": len(v), "death_5y": d5, "rate": round(d5 / len(v), 4)}
    out["logrank_cluster"] = logrank(dict(byc))
    # KM by immune subtype
    imm = {r["patient"]: r["immune"] for r in recs}
    # survival sheet has bcr barcode? check column 'bcr_patient_barcode'
    jb = shdr.index("bcr_patient_barcode") if "bcr_patient_barcode" in shdr else None
    out["km_5y_by_immune_subtype"] = {}
    out["logrank_immune_subtype"] = None
    if jb is not None:
        byi = defaultdict(list)
        for r in su[1:]:
            if not r or len(r) <= max(jt, je, jb):
                continue
            t, e, bc = fnum(r[jt]), fnum(r[je]), str(r[jb]).strip()
            if t is None or e is None:
                continue
            byi[imm.get(bc, "")].append((t, int(e)))
        byi = {k: v for k, v in byi.items() if k and len(v) > 50}
        out["km_5y_by_immune_subtype"] = {k: km([t for t, e in v], [e for t, e in v]) for k, v in sorted(byi.items())}
        out["logrank_immune_subtype"] = logrank(dict(byi))

    # stratified by cancer type: 5-year death proportion by cluster (largest 8 cancer types)
    ctypes = Counter(r["cancer"] for r in srecs)
    by_ct0 = defaultdict(list)
    for r in srecs:
        by_ct0[r["cancer"]].append(r)
    out["cancer_types_in_survival"] = len(ctypes)
    strat = {}
    for c, n in ctypes.most_common(8):
        blk = {}
        for cl in ("1", "2", "3"):
            sub = [r for r in srecs if r["cancer"] == c and r["cluster"] == cl]
            if not sub:
                continue
            d5 = 0
            for r in sub:
                if r["e"] == 1 and r["t"] <= 1825:
                    d5 += 1
            blk[cl] = {"n": len(sub), "death_5y": d5, "rate": round(d5 / len(sub), 4) if sub else None}
        strat[c] = blk
    out["five_year_death_by_cancer"] = {
        c: {"n": len(v), "death_5y": sum(1 for r in v if r["e"] == 1 and r["t"] <= 1825),
            "rate": round(sum(1 for r in v if r["e"] == 1 and r["t"] <= 1825) / len(v), 4)}
        for c, v in sorted(by_ct0.items())}
    out["five_year_death_by_cancer_cluster"] = strat

    # Mantel-Haenszel pooled risk ratio cluster 3 vs cluster 1 across cancer types (5y death, restricted to 5y)
    def mh(stratum_key):
        """Mantel-Haenszel pooled risk ratio (5-year death) across cancer types."""
        num = den = 0.0
        for c in {r["cancer"] for r in srecs}:
            a = [r for r in srecs if r["cancer"] == c and r["cluster"] == stratum_key[0]]
            b = [r for r in srecs if r["cancer"] == c and r["cluster"] == stratum_key[1]]
            if not a or not b:
                continue
            ea = sum(1 for r in a if r["e"] == 1 and r["t"] <= 1825)
            eb = sum(1 for r in b if r["e"] == 1 and r["t"] <= 1825)
            na, nb = len(a), len(b)
            ntot = na + nb
            num += ea * nb / ntot
            den += eb * na / ntot
        rr = (num / den) if den else None
        return round(rr, 3) if rr else None

    out["mh_pooled_rr_5y_death_cluster3_vs_cluster1"] = mh(("3", "1"))
    out["mh_pooled_rr_5y_death_cluster2_vs_cluster1"] = mh(("2", "1"))

    # direct standardization of 5y death by cancer type (common set: each cluster n>=10)
    by_ct = defaultdict(lambda: defaultdict(list))
    for r in srecs:
        by_ct[r["cancer"]][r["cluster"]].append(r)
    common = sorted(c for c, v in by_ct.items() if all(len(v.get(k, [])) >= 10 for k in ("1", "2", "3")))
    wtot = sum(sum(len(by_ct[c].get(k, [])) for k in ("1", "2", "3")) for c in common)
    std = {}
    for k in ("1", "2", "3"):
        num = 0.0
        d5 = nn = 0
        for c in common:
            sub = by_ct[c].get(k, [])
            d = sum(1 for r in sub if r["e"] == 1 and r["t"] <= 1825)
            d5 += d
            nn += len(sub)
            w_c = sum(len(by_ct[c].get(j, [])) for j in ("1", "2", "3")) / wtot
            num += w_c * (d / len(sub))
        std[k] = {"n": nn, "crude_5y_death": round(d5 / nn, 4), "std_5y_death": round(num, 4)}
    out["standardized_5y_death_by_cluster"] = {"cancers_used": common, "n_cancers": len(common),
                                               "by_cluster": std}

    (ROOT / "evidence").mkdir(exist_ok=True)
    (ROOT / "evidence" / "analysis_output.json").write_text(json.dumps(out, indent=2, ensure_ascii=False))
    print(json.dumps(out, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
