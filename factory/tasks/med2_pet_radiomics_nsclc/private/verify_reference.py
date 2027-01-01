"""Recompute key reference numbers directly from public stage data."""
import csv, math, sys
from pathlib import Path

TC = Path(__file__).resolve().parents[1]
D1 = TC / "stages/1/public/data/cohort_tumor_stage1.csv"
D2 = TC / "stages/2/public/data/cohort_full_stage2.csv"
D3 = TC / "stages/3/public/data"


def rankdata(x):
    order = sorted(range(len(x)), key=lambda i: x[i])
    r = [0.0] * len(x)
    i = 0
    while i < len(x):
        j = i
        while j + 1 < len(x) and x[order[j + 1]] == x[order[i]]:
            j += 1
        avg = (i + 1 + j + 1) / 2
        for k in range(i, j + 1):
            r[order[k]] = avg
        i = j + 1
    return r


def pearson(x, y):
    n = len(x)
    mx = sum(x) / n
    my = sum(y) / n
    sx = math.sqrt(sum((a - mx) ** 2 for a in x))
    sy = math.sqrt(sum((b - my) ** 2 for b in y))
    if sx == 0 or sy == 0:
        return 0.0
    return sum((a - mx) * (b - my) for a, b in zip(x, y)) / (sx * sy)


def auc(vals, labels):
    n1 = sum(labels)
    n0 = len(labels) - n1
    order = sorted(range(len(vals)), key=lambda i: vals[i])
    ranks = [0.0] * len(vals)
    i = 0
    while i < len(vals):
        j = i
        while j + 1 < len(vals) and vals[order[j + 1]] == vals[order[i]]:
            j += 1
        avg = (i + 1 + j + 1) / 2
        for k in range(i, j + 1):
            ranks[order[k]] = avg
        i = j + 1
    s1 = sum(ranks[k] for k in range(len(vals)) if labels[k] == 1)
    return (s1 - n1 * (n1 + 1) / 2) / (n1 * n0)


def partial_spearman(x, y, z):
    rx, ry, rz = rankdata(x), rankdata(y), rankdata(z)
    rxy, rxz, ryz = pearson(rx, ry), pearson(rx, rz), pearson(ry, rz)
    return (rxy - rxz * ryz) / math.sqrt((1 - rxz ** 2) * (1 - ryz ** 2))


def load(path):
    with open(path, newline="") as f:
        rd = csv.DictReader(f)
        return rd.fieldnames, list(rd)


h1, r1 = load(D1)
assert len(h1) == 79 and len(r1) == 262
status = [int(r["Status"]) for r in r1]
surv = [float(r["Survival"]) for r in r1]
assert sum(status) == 189
tumor = [c for c in h1 if c.startswith("Tumor_")]
assert len(tumor) == 77
a_uni = auc([float(r["Tumor_Stats_uniformity"]) for r in r1], status)
a_md = auc([float(r["Tumor_Stats_md"]) for r in r1], status)
assert abs(a_uni - 0.5508) < 0.001, a_uni
assert abs(a_md - 0.4391) < 0.001, a_md

h2, r2 = load(D2)
assert len(h2) == 119 and len(r2) == 262
a_rl = auc([float(r["Nodes_RLGL_runLengthNonuniformity"]) for r in r2], status)
assert abs(a_rl - 0.6241) < 0.001, a_rl
tv = [float(r["Tumor_Shape_volume"]) for r in r2]
nv = [float(r["Nodes_Shape_volume"]) for r in r2]
vol = [float(r["Volume"]) for r in r2]
assert max(abs(vol[i] - tv[i] - nv[i]) for i in range(262)) < 1e-6
assert abs(pearson(tv, nv) + 0.0444) < 0.002
rl = [float(r["Nodes_RLGL_runLengthNonuniformity"]) for r in r2]
assert abs(partial_spearman(rl, surv, tv) + 0.2962) < 0.002

# stage 3 agreement
def sheet(name):
    with open(D3 / name, newline="") as f:
        rd = csv.reader(f)
        h = next(rd)
        return h, [[float(x) for x in row] for row in rd]

sa = sheet("nodes_largest_node.csv")
sb = sheet("nodes_node_maximum_suv.csv")
sc = sheet("nodes_merged_structure.csv")
assert sa[0] == sb[0] == sc[0] and len(sa[0]) == 118 and len(sa[1]) == 88


def identity(x, y):
    same = 0
    total = 0
    cors = []
    for j in range(len(x[0])):
        xa = [r[j] for r in x[1]]
        xb = [r[j] for r in y[1]]
        total += len(xa)
        same += sum(1 for u, v in zip(xa, xb) if u == v)
        cors.append(pearson(xa, xb))
    return same / total, sum(cors) / len(cors)


id_rate, corr = identity(sa, sb)
assert abs(id_rate - 0.6455) < 0.001 and abs(corr - 0.8522) < 0.001
id_rate2, corr2 = identity(sa, sc)
assert abs(id_rate2 - 0.0740) < 0.001 and abs(corr2 - 0.8265) < 0.001
id_rate3, corr3 = identity(sb, sc)
assert abs(id_rate3 - 0.0877) < 0.001 and abs(corr3 - 0.8370) < 0.001


# ---- stage 3: row alignment, cohort matching, per-strategy AUC ----
def colvals(t, name):
    j = t[0].index(name)
    return [row[j] for row in t[1]]


assert colvals(sc, "Stats_max") == colvals(sb, "Stats_max")
vol_m, vol_l, vol_x = colvals(sc, "Shape_volume"), colvals(sa, "Shape_volume"), colvals(sb, "Shape_volume")
assert all(a >= b - 1e-12 for a, b in zip(vol_m, vol_l))
assert all(a >= b - 1e-12 for a, b in zip(vol_m, vol_x))
assert sum(1 for ra, rb in zip(sa[1], sb[1]) if ra == rb) == 56

shared = [c for c in sa[0] if "Nodes_" + c in h2 and c not in ("RLGL_grayLevelNonuniformity", "RLGL_runLengthNonuniformity")]
assert len(shared) == 36


def close(a, b):
    return abs(a - b) <= 1e-7 * max(1.0, abs(a), abs(b))


matches = []
for i in range(88):
    cands = [j for j, r in enumerate(r2) if all(close(colvals(sc, c)[i], float(r["Nodes_" + c])) for c in shared)]
    matches.append(cands)
assert sum(1 for c in matches if len(c) == 1) == 78
assert sum(1 for c in matches if not c) == 10 and sum(1 for c in matches if len(c) > 1) == 0
matched = [(i, c[0]) for i, c in enumerate(matches) if len(c) == 1]
ys = [int(r2[j]["Status"]) for _, j in matched]
assert sum(ys) == 57
_sv = sorted(float(r2[j]["Survival"]) for _, j in matched)
assert abs((_sv[38] + _sv[39]) / 2 - 1.59) < 0.01

for f, exp in [("RLGL_runLengthNonuniformity", (0.5931, 0.5714, 0.4929)),
               ("GLCM_entrop2", (0.6274, 0.5881, 0.6107)),
               ("Shape_volume", (0.5739, 0.5731, 0.6366)),
               ("Stats_max", (0.5898, 0.6007, 0.5898))]:
    got = tuple(auc([colvals(t, f)[i] for i, _ in matched], ys) for t in (sc, sa, sb))
    assert all(abs(g - e) < 0.002 for g, e in zip(got, exp)), (f, got)


def auc_vec(t):
    return [auc([colvals(t, c)[i] for i, _ in matched], ys) for c in t[0]]


vm, vl, vx = auc_vec(sc), auc_vec(sa), auc_vec(sb)
rank_of = lambda v: sorted(range(len(v)), key=lambda i: -abs(v[i] - 0.5))[:10]
assert abs(pearson(rankdata(vm), rankdata(vl)) - 0.757) < 0.002
assert abs(pearson(rankdata(vm), rankdata(vx)) - 0.559) < 0.002
assert abs(pearson(rankdata(vl), rankdata(vx)) - 0.621) < 0.002
assert len(set(rank_of(vm)) & set(rank_of(vl))) == 0
assert len(set(rank_of(vm)) & set(rank_of(vx))) == 0

assert sum(1 for a, b in zip(colvals(sc, "Shape_volumeNumber"), colvals(sa, "Shape_volumeNumber")) if a == b) == 9
assert sum(1 for a, b in zip(colvals(sc, "Shape_volumeNumber"), colvals(sb, "Shape_volumeNumber")) if a == b) == 5
print("reference recompute OK")
