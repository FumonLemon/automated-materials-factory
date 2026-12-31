#!/usr/bin/env python3
"""Recompute the reference numbers from the public CSVs only (stdlib only).

Run: python3 private/verify_reference.py
Prints PASS/FAIL per check; exit 1 on any failure.
"""
import csv
import statistics
from collections import defaultdict
from pathlib import Path

TD = Path(__file__).resolve().parent.parent
P1 = TD / "stages" / "1" / "public" / "data"
P2 = TD / "stages" / "2" / "public" / "data"
P3 = TD / "stages" / "3" / "public" / "data"


def load(p):
    with open(p, newline="", encoding="utf-8") as f:
        return [{k: (v if v != "" else None) for k, v in row.items()}
                for row in csv.DictReader(f)]


def num(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


base = load(P1 / "baseline.csv")
base_full = load(P3 / "baseline_full.csv")
s1 = load(P1 / "longitudinal_to_2017.csv")
s2 = load(P2 / "longitudinal_2018_2019.csv")
s3 = load(P3 / "longitudinal_2020_2021.csv")

checks = []


def chk(name, got, want, tol=0.02):
    ok = got is not None and want is not None and abs(got - want) <= tol
    checks.append((ok, name, got, want))


# row counts
chk("baseline rows", len(base), 123, 0)
chk("s1 rows", len(s1), 3835, 0)
chk("s2 rows", len(s2), 537, 0)
chk("s3 rows", len(s3), 302, 0)
chk("total long rows", len(s1) + len(s2) + len(s3), 4674, 0)

dose = {r["Nr"]: int(num(r["RTdose"])) for r in base}


def fl(rows, c):
    per = defaultdict(list)
    for r in rows:
        t, v = num(r["Time"]), num(r[c])
        if t is not None and v is not None:
            per[r["Nr"]].append((t, v))
    ch = {}
    for n, pts in per.items():
        pts.sort()
        ch[n] = pts[-1][1] - pts[0][1]
    return ch


def by_dose(ch):
    out = {}
    for d in (42, 50, 51, 66):
        seg = [ch[n] for n in ch if dose.get(n) == d]
        out[d] = round(statistics.mean(seg), 2)
    return out


# stage 1 first-last (to 2017)
for c, want, n_dec in (("LVEF2", -0.87, 63), ("FVC", -0.30, 108), ("FEV1", -0.24, 105), ("DLCO", -1.20, 90)):
    ch = fl(s1, c)
    chk(f"s1 {c} mean_change", round(statistics.mean(ch.values()), 2), want)
    chk(f"s1 {c} n_declined", sum(1 for x in ch.values() if x < 0), n_dec, 0)
chk("s1 LVEF2 dose66", by_dose(fl(s1, "LVEF2"))[66], 0.17)
chk("s1 DLCO dose50", by_dose(fl(s1, "DLCO"))[50], -1.78)

# stage 2 to 2019
for c, want in (("LVEF2", -1.16), ("FVC", -0.37), ("FEV1", -0.27), ("DLCO", -1.58)):
    chk(f"s2 {c} mean_change(to 2019)", round(statistics.mean(fl(s1 + s2, c).values()), 2), want)

allrows = s1 + s2 + s3


def annual(rows, c, y):
    return [num(r[c]) for r in rows if r[c] is not None and num(r["Year"]) == y]


for c, y, want_n, want_mean in (
    ("LVEF2", 2019, 16, 59.85), ("LVEF2", 2020, 18, 57.32), ("LVEF2", 2021, 7, 59.11),
    ("DLCO", 2020, 16, 13.51), ("fAEHeart", 2020, 46, 4.30), ("fAELung", 2020, 44, 4.25),
    ("fAEHeart", 2018, 119, 4.52), ("fAELung", 2018, 118, 4.47),
):
    v = annual(allrows, c, y)
    chk(f"{c} {y} n", len(v), want_n, 0)
    chk(f"{c} {y} mean", round(statistics.mean(v), 2), want_mean)


def pct_lt5(c, y):
    v = annual(allrows, c, y)
    return round(100 * sum(1 for x in v if x < 5) / len(v), 1)


chk("fAEHeart <5 2019", pct_lt5("fAEHeart", 2019), 13.7, 0.1)
chk("fAEHeart <5 2020", pct_lt5("fAEHeart", 2020), 26.1, 0.1)
chk("fAEHeart <5 2018", pct_lt5("fAEHeart", 2018), 20.2, 0.1)
chk("fAELung <5 2020", pct_lt5("fAELung", 2020), 31.8, 0.1)
chk("fAELung <5 2018", pct_lt5("fAELung", 2018), 24.6, 0.1)

# rows per year 2019/2020
rows19 = sum(1 for r in allrows if num(r["Year"]) == 2019)
rows20 = sum(1 for r in allrows if num(r["Year"]) == 2020)
chk("rows 2019", rows19, 220, 0)
chk("rows 2020", rows20, 134, 0)
pats20 = len({r["Nr"] for r in allrows if num(r["Year"]) == 2020})
chk("patients 2020", pats20, 71, 0)


def lastval(rows, c, y):
    d = {}
    for r in rows:
        if num(r["Year"]) != y:
            continue
        v = num(r[c])
        if v is None:
            continue
        t = num(r["Time"])
        if r["Nr"] not in d or t > d[r["Nr"]][0]:
            d[r["Nr"]] = (t, v)
    return {k: v for k, (_, v) in d.items()}


for c, want_n, want_mean in (("LVEF2", 3, -0.47), ("DLCO", 5, -2.59), ("FVC", 7, -0.15), ("fAEHeart", 18, -0.33)):
    a, b = lastval(allrows, c, 2019), lastval(allrows, c, 2020)
    com = [n for n in a if n in b]
    chk(f"pair 19-20 {c} n", len(com), want_n, 0)
    chk(f"pair 19-20 {c} mean", round(statistics.mean(b[n] - a[n] for n in com), 2), want_mean)

# deaths
died = {r["Nr"] for r in base_full if r["Died"] == "1"}
chk("deaths total", len(died), 20, 0)
yLFU = defaultdict(int)
for r in base_full:
    yLFU[int(num(r["YearLFU"]))] += 1
chk("YearLFU 2020", yLFU[2020], 4, 0)
chk("YearLFU 2019", yLFU[2019], 4, 0)

# PRO 2020 empty
chk("fDY rows 2020", sum(1 for r in allrows if num(r["Year"]) == 2020 and r["fDY"] is not None), 0, 0)
chk("fDY rows 2019", sum(1 for r in allrows if num(r["Year"]) == 2019 and r["fDY"] is not None), 24, 0)

bad = [c for c in checks if not c[0]]
for ok, name, got, want in checks:
    print(f"{'PASS' if ok else 'FAIL'}  {name}: got={got} want={want}")
print(f"\n{len(checks) - len(bad)}/{len(checks)} checks passed")
raise SystemExit(1 if bad else 0)
