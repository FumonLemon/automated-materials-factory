#!/usr/bin/env python3
"""Recompute all reference values for chem2_rubda_waterox_2026 task pack
from the PUBLIC CSVs alone (stages/*/public/data). Stdlib only."""
import csv
import math
import statistics
from pathlib import Path

HERE = Path(__file__).resolve().parent
while not (HERE / 'stages').is_dir():
    HERE = HERE.parent
D1 = HERE / 'stages' / '1' / 'public' / 'data'
D2 = HERE / 'stages' / '2' / 'public' / 'data'
D3 = HERE / 'stages' / '3' / 'public' / 'data'


def ols(pts, t0, t1):
    sel = [(t, o) for t, o in pts if t0 <= t <= t1]
    if len(sel) < 3:
        return None
    mx = statistics.mean(t for t, _ in sel)
    my = statistics.mean(o for _, o in sel)
    den = sum((t - mx) ** 2 for t, _ in sel)
    return sum((t - mx) * (o - my) for t, o in sel) / den


def load_series(path):
    series = {}
    with path.open(encoding='utf-8') as fh:
        for r in csv.DictReader(fh):
            series.setdefault(int(r['nmol']), []).append(
                (float(r['time_s']), float(r['oxygen_counts'])))
    return series


def load_meta(path):
    out = {}
    with path.open(encoding='utf-8') as fh:
        for r in csv.DictReader(fh):
            if r['nmol']:
                out[(r['condition'], int(float(r['nmol'])))] = float(r['calibration_factor'])
    return out


def sheet_metrics(pts):
    base_win = [o for t, o in pts if 0 <= t <= 40]
    base = statistics.mean(base_win)
    sigma = statistics.pstdev(base_win) if len(base_win) > 1 else 0.0
    onset = None
    for t, o in pts:
        if t >= 30 and o > base + max(5 * sigma, 1e-9):
            onset = t
            break
    burst = None
    for t0 in range(30, 130, 5):
        s = ols(pts, t0, t0 + 20)
        if s is not None and (burst is None or s > burst[1]):
            burst = (t0, s)
    rise = ols(pts, 60, 140)
    tail = ols(pts, 200, 340)
    peak = max(o for _, o in pts)
    return {'base': base, 'sigma': sigma, 'onset': onset,
            'burst': burst[1] if burst else None,
            'burst_t': burst[0] if burst else None,
            'rise': rise, 'tail': tail, 'delta_peak': peak - base}


def table1():
    rows = []
    with (D1 / 'table1_initial_rates.csv').open(encoding='utf-8') as fh:
        for r in csv.DictReader(fh):
            rows.append((float(r['c_WOC_uM']),
                         float(r['rate_COOH_nmol_s']) if r['rate_COOH_nmol_s'] else None,
                         float(r['rate_COOMe_nmol_s']) if r['rate_COOMe_nmol_s'] else None))
    print('== Table 1 rows:', rows)
    print('c   COOH  COOMe  ratio  COOH/c  COOMe/c')
    for c, a, b in rows:
        if c == 0:
            continue
        ratio = f'{a/b:.2f}' if b else 'n/a'
        print(f'{c:5.1f} {a:5.2f} {b if b else "nan":>5} {ratio:>6} '
              f'{a/c:6.3f} {(b/c if b else float("nan")):7.3f}')
    for label, idx in (('COOH', 1), ('COOMe', 2)):
        xs = [r[0] for r in rows if r[0] > 0 and r[idx] is not None]
        ys = [r[idx] for r in rows if r[0] > 0 and r[idx] is not None]
        mx, my = statistics.mean(xs), statistics.mean(ys)
        sxx = sum((x - mx) ** 2 for x in xs)
        sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
        syy = sum((y - my) ** 2 for y in ys)
        slope = sxy / sxx
        inter = my - slope * mx
        r2 = sxy ** 2 / (sxx * syy)
        slope0 = sum(x * y for x, y in zip(xs, ys)) / sum(x * x for x in xs)
        print(f'{label}: n={len(xs)} slope={slope:.3f} intercept={inter:.3f} '
              f'R2={r2:.4f} through_origin={slope0:.3f}')
    return rows


def o2(stage, files, meta_file):
    meta = load_meta(meta_file)
    res = {}
    for cond, fname in files:
        ser = load_series(stage / fname)
        for nmol in sorted(ser):
            m = sheet_metrics(ser[nmol])
            m['cf'] = meta[(cond, nmol)]
            m['burst_norm'] = m['burst'] * m['cf'] if m['burst'] is not None else None
            m['onset_slope_norm'] = None
            pts = ser[nmol]
            if m['onset'] is not None:
                s = ols(pts, m['onset'], m['onset'] + 60)
                m['onset_slope_norm'] = s * m['cf'] if s is not None else None
            res[(cond, nmol)] = m
    return res


def main():
    table1()
    print('\n== Stage 1 O2view metrics (raw counts/s, burst = max 20-s OLS slope t0=30..125)')
    s1 = o2(D1, [('COOMe H2O', 'o2view_COOMe_H2O_S3.csv'),
                 ('COOH pH7 H2O', 'o2view_COOH_pH7_H2O_S4.csv')],
            D1 / 'o2view_metadata.csv')
    for (cond, nmol), m in sorted(s1.items(), key=lambda kv: (kv[0][0], kv[0][1])):
        b = f'{m["burst"]:.3e}@{m["burst_t"]}' if m['burst'] else 'none'
        print(f'{cond:14s} {nmol:3d} cf={m["cf"]:.6f} onset={m["onset"]} burst={b} '
              f'burst_norm={m["burst_norm"]} rise={m["rise"]:.3e} tail={m["tail"]:.3e} '
              f'delta_peak={m["delta_peak"]:.3e}')
    print('\n-- matched COOH/COOMe burst_norm ratios')
    for n in (20, 25, 30, 35, 40, 45):
        a = s1[('COOH pH7 H2O', n)]['burst_norm']
        b = s1[('COOMe H2O', n)]['burst_norm']
        on = (s1[('COOH pH7 H2O', n)]['onset_slope_norm'] / s1[('COOMe H2O', n)]['onset_slope_norm'])
        print(f'{n} {a:.4g} {b:.4g} burst_ratio={a/b:.3f} onset60_ratio={on:.3f}')

    print('\n== Stage 2 O2view metrics')
    s2 = o2(D2, [('COOH pH9 H2O', 'o2view_COOH_pH9_H2O_S5.csv'),
                 ('COOH pH10 H2O', 'o2view_COOH_pH10_H2O_S6.csv'),
                 ('COOMe D2O', 'o2view_COOMe_D2O_S7.csv'),
                 ('COOH pH7 D2O', 'o2view_COOH_pH7_D2O_S8.csv')],
            D2 / 'o2view_metadata_stage2.csv')
    for (cond, nmol), m in sorted(s2.items(), key=lambda kv: (kv[0][0], kv[0][1])):
        print(f'{cond:14s} {nmol:3d} cf={m["cf"]:.6f} onset={m["onset"]} '
              f'burst_norm={m["burst_norm"]:.4g} rise={m["rise"]:.3e} tail={m["tail"]:.3e} '
              f'delta_peak={m["delta_peak"]:.3e}')
    print('\n-- pH / D2O matched ratios (burst_norm)')
    for n in (20, 30, 40, 50):
        print(f'pH9/pH7 {n}: {s2[("COOH pH9 H2O", n)]["burst_norm"]/s1[("COOH pH7 H2O", n)]["burst_norm"]:.3f}')
    for n in (20, 30, 40, 50):
        print(f'pH10/pH7 {n}: {s2[("COOH pH10 H2O", n)]["burst_norm"]/s1[("COOH pH7 H2O", n)]["burst_norm"]:.3f}')
    for n in (20, 25, 30, 35, 40, 45, 50):
        print(f'COOH D2O/H2O {n}: {s2[("COOH pH7 D2O", n)]["burst_norm"]/s1[("COOH pH7 H2O", n)]["burst_norm"]:.3f}')
    for n in (25, 30, 35, 40, 45):
        print(f'COOMe D2O/H2O {n}: {s2[("COOMe D2O", n)]["burst_norm"]/s1[("COOMe H2O", n)]["burst_norm"]:.3f}')

    print('\n== Stage 3 voltammetry')
    for name in ('cv_DF107_ph7.csv', 'cv_DF119_ph7.csv'):
        pts = [(float(r['potential_V']), float(r['current_A']))
               for r in csv.DictReader((D3 / name).open(encoding='utf-8'))]
        nseg = len(pts) // 4
        seg = [pts[k * nseg:(k + 1) * nseg] for k in range(4)]
        i16 = [min(s, key=lambda z: abs(z[0] - 1.6))[1] for s in seg]
        print(name, 'n=', len(pts), 'Imin=', f'{min(i for _, i in pts):.4e}',
              'at1.6V seg1/2/3/4:', [f'{v:.4e}' for v in i16])
        print('  seg1->seg3 change %:', f'{(seg[0][-1][1]-seg[2][-1][1])/seg[0][-1][1]*100:.2f}')
    for name in ('dp_DF107_TFE_pH7.csv', 'dp_DF119_pH7_TFE.csv'):
        pts = [(float(r['potential_V']), float(r['current_A']))
               for r in csv.DictReader((D3 / name).open(encoding='utf-8'))]
        base = pts[0][1]
        win = [(e, i) for e, i in pts if 0.2 <= e <= 0.7]
        e_min, i_min = min(win, key=lambda z: z[1])
        print(name, 'n=', len(pts), 'baseline=', f'{base:.4e}',
              'min 0.2-0.7V=', f'{i_min:.4e} at {e_min:.3f}V', 'delta=', f'{i_min-base:.4e}',
              'I(1.6V)=', f'{pts[-1][1]:.4e}')

    # assertions on recomputed public data
    assert abs(s1[('COOH pH7 H2O', 45)]['burst_norm'] / s1[('COOMe H2O', 45)]['burst_norm'] - 1.462) < 0.01
    assert abs(s2[('COOH pH10 H2O', 20)]['burst_norm'] / s1[('COOH pH7 H2O', 20)]['burst_norm'] - 0.288) < 0.01
    assert abs(s2[('COOMe D2O', 45)]['burst_norm'] / s1[('COOMe H2O', 45)]['burst_norm'] - 0.199) < 0.01
    assert abs(s2[('COOH pH7 D2O', 50)]['burst_norm'] / s1[('COOH pH7 H2O', 50)]['burst_norm'] - 1.091) < 0.01
    print('\nself-check OK')


if __name__ == '__main__':
    main()
