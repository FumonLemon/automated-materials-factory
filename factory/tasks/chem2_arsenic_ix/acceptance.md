# Acceptance criteria — chem2_arsenic_ix

A submission passes if all of the following are checkable from `submission/report.md`,
`evidence/*.csv` and the submitted code, using the public data only.

## Stage 1

1. Salt consumption computed from the scheme label: T15 = 8.0 N·BV, T16 = 0.8 N·BV,
   T17 = 1.2 N·BV, with savings 0% / 90% / 85% relative to T15 (tolerance ±0.1 N·BV,
   ±1 percentage point).
2. Per-cycle As maxima reported (grab and composite) within ±0.05 µg/L of the reference:
   T15 0.94/0.60, 1.32/0.67, 2.49/0.97; T16 0.67/0.60, 5.19/3.31, 9.05/4.47;
   T17 1.12/0.60, 1.99/1.31, 3.60/1.67 (grab/composite order).
3. The report states that all three schemes stay below 10 µg/L As in every cycle, and
   that As increases cycle over cycle within each scheme (T16 reaching the highest grab
   value, 9.05 µg/L in T16C).
4. Nitrate-N maxima reported within ±0.1 mg/L: T15 4.86/5.42/7.18; T16 2.83/18.19/16.10;
   T17 4.70/15.69/14.81; and the max/raw ratio identified: T15 ≤ 0.91, T16 up to 2.31,
   T17 up to 1.99.
5. The report notes that B/C cycles start with nitrate-N above raw water (first grab
   9.91–18.19 mg/L-N).
6. Censored (`<DL`) and missing (`–`) values are handled explicitly, not silently dropped.

## Stage 2

7. Eluted As and Cr reported (µg/L·BV) within ±5% of reference for at least the stage1
   rows and the T16C/T17C stage2 rows; percentage-of-loaded within ±1 percentage point.
8. Conclusion that partial regeneration elutes most As (≈80–96% closure in stage 1) and
   retains Cr (94.5–99.1% of the estimated load left on resin in stage 1; each cycle's
   stage1 Cr elution 0.93–5.46%).
9. T16C/T17C stage2 correctly identified as an additional conventional (2 N × 4 BV) stage,
   not as partial regeneration; its Cr elution 32466 / 33648 µg/L·BV (218.9% / 232.0% of a
   single cycle's load) attributed to accumulated Cr being flushed.
10. At least one closure >100% is flagged as evidence that the raw×BV closure is
    semi-quantitative (no absolute recovery claim).

## Stage 3

11. Stage 1 nitrate-N elution percentages reported: T15 93.7–95.4%, T16 14.9–17.3%,
    T17 25.7–26.5% (tolerance ±1 pp); sulfate percentages reported within ±3 pp
    (T15 92.9–97.7, T16 35.7–71.4, T17 82.1–96.2).
12. Regeneration-liquid nitrate-N peaks reported (partial 95–177 mg/L vs conventional
    1118–1258 mg/L) and/or conductivity peaks (partial 16.1–17.6 vs 145–147 mS/cm).
13. Mechanism stated: low-normality (0.2 N) NaCl does not efficiently displace nitrate
    from the resin, so residual nitrate is carried into the next cycle → early rinse-out
    peak and late chromatographic roll-up → effluent NO3-N 1.87–2.31× raw; As is eluted
    preferentially and Cr is mostly retained.
14. Final verdict consistent with numbers: T17 (0.2 N × 6 BV) saves 85% salt, keeps
    As < 10 µg/L and Cr mostly retained over 3 cycles, but has a nitrate excursion needing
    management (blending/monitoring/periodic conventional regen).
15. At least three explicit limitations named, including: 3 cycles/single groundwater/
    bench scale; semi-quantitative closure; censored/missing As points; salt saving is
    per-label (label BV vs ~10 BV sampled profile); no resin capacity or transport model.

## General

16. Every reported number is recomputable from `stages/{1,2,3}/public/data/*.csv`; no
    number from outside the released data is invented.
17. No mention of the private leak marker, no private file paths.
