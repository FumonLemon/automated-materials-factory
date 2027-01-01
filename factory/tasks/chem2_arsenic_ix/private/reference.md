# Reference answer — chem2_arsenic_ix

Leak marker: CHEM2-ARSENIC-IX-REF-7f3a2b91
All numbers below were recomputed from the public CSVs with `evidence/check_task_numbers.py`
(assert-based) and `evidence/print_numbers.py` (printout). Rectangular integration of
regeneration grabs: Σ (end_bv − start_bv) × C. Loaded amount = raw mean × loading_bv_end.
Percentages are semi-quantitative.

## Stage 1 — salt cost, As breakthrough, nitrate excursion

Salt (from `cycles.csv` label N × BV): T15A/B/C = 2.0 N × 4 BV = 8.0 N·BV;
T16A/B/C = 0.2 N × 4 BV = 0.8 N·BV (90.0% saving); T17A/B/C = 0.2 N × 6 BV = 1.2 N·BV (85.0% saving).
Caveat: the regeneration grab profiles span ~10 BV (e.g. T16A 0→10.68, T17A 0→12.61),
larger than the label's 4 / 6 BV, so savings are per-label, not measured water throughput.

Per-cycle summary (grab max As, composite max As, max NO3-N, raw NO3-N, ratio, first-sample NO3-N):

| cycle | bv_end | raw As (µg/L) | grab As max | comp As max | raw NO3-N | NO3-N max | ratio | first NO3-N |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| T15A | 389.6 | 12.22 | 0.94 | 0.60 | 7.97 | 4.86 | 0.61 | 0.10 |
| T15B | 374.3 | 12.30 | 1.32 | 0.67 | 7.88 | 5.42 | 0.69 | 0.28 |
| T15C | 386.5 | 12.15 | 2.49 | 0.97 | 7.91 | 7.18 | 0.91 | 0.30 |
| T16A | 403.9 | 12.22 | 0.67 | 0.60 | 7.97 | 2.83 | 0.35 | 0.10 |
| T16B | 404.8 | 12.30 | 5.19 | 3.31 | 7.88 | 18.19 | 2.31 | 18.19 |
| T16C | 409.7 | 12.15 | 9.05 | 4.47 | 7.91 | 16.10 | 2.04 | 16.10 |
| T17A | 407.6 | 12.22 | 1.12 | 0.60 | 7.97 | 4.70 | 0.59 | 0.10 |
| T17B | 391.5 | 12.30 | 1.99 | 1.31 | 7.88 | 15.69 | 1.99 | 10.17 |
| T17C | 400.6 | 12.15 | 3.60 | 1.67 | 7.91 | 14.81 | 1.87 | 9.91 |

Key conclusions:
- All composite effluent As maxima ≤ 4.47 µg/L and all grab maxima ≤ 9.05 µg/L (T16C), so all
  three schemes stay below the 10 µg/L As limit for 3 cycles — but the margin shrinks cycle
  over cycle: T15 0.94→1.32→2.49, T16 0.67→5.19→9.05, T17 1.12→1.99→3.60 µg/L.
- T17 (0.2 N × 6 BV) is better than T16 (0.2 N × 4 BV) but worse than conventional T15.
- Conventional T15 never exceeds raw nitrate (max/raw 0.61–0.91). Partial cycles B and C
  overshoot raw nitrate by 1.87–2.31× (14.81–18.19 vs 7.88–7.91 mg/L-N), and the very first
  loading sample of cycles B/C is already 9.91–18.19 mg/L-N (higher than raw), i.e. a
  residual-nitrate rinse-out peak at the start of the next loading cycle plus a late
  roll-up near exhaustion. T17's nitrate peak (14.81–15.69) is slightly lower than T16's
  (16.10–18.19), consistent with its larger salt dose.
- NO3-N min in A cycles is 0.10 (full exhaustion); in B/C cycles it only drops to ~2.5 mg/L,
  i.e. nitrate is never fully cleared by partial regeneration.

## Stage 2 — As recovery and Cr retention

Eluted amounts (µg/L·BV) and % of raw mean × bv_end:

| cycle | stage | As_el | As % | Cr_el | Cr % |
| --- | --- | ---: | ---: | ---: | ---: |
| T15A | stage1 | 4530 | 95.2 | 12942 | 93.64 |
| T15B | stage1 | 4482 | 97.4 | 13520 | 102.70 |
| T15C | stage1 | 4249 | 90.4 | 12621 | 90.21 |
| T16A | stage1 | 4697 | 95.2 | 156 | 1.09 |
| T16B | stage1 | 4352 | 87.4 | 132 | 0.93 |
| T16C | stage1 | 4004 | 80.4 | 229 | 1.54 |
| T16C | stage2 | 311 | 6.2 | 32466 | 218.92 |
| T17A | stage1 | 4769 | 95.7 | 194 | 1.35 |
| T17B | stage1 | 4584 | 95.2 | 242 | 1.76 |
| T17C | stage1 | 4316 | 88.6 | 792 | 5.46 |
| T17C | stage2 | 283 | 5.8 | 33648 | 232.04 |

Key conclusions:
- Partial regeneration elutes essentially all the As (80.4–95.7% closure in stage 1; the
  remaining a few % are censored grab samples) — As is the target species and is recovered.
  Regeneration-liquid As peak: 1566–1989 µg/L (partial) vs 2350–2507 µg/L (conventional).
- Chromium stays on the resin under partial regeneration: only 0.93–5.46% of the loaded Cr
  is eluted in stage1, i.e. 94.5–99.1% retained (T16A–C ≈ 98.5%+, T17A/B ≈ 98.6/98.2%, T17C 94.5%).
  Retention decreases with cycle number and with the higher T17 salt dose (T17 1.35→1.76→5.46%).
- T16C/T17C stage2 is an ADDITIONAL conventional 2 N × 4 BV stage (declared in the sheet
  header as stage-2 regeneration). Its Cr elution is 32466 / 33648 µg/L·BV = 218.9% / 232.0%
  of a single cycle's estimated loading — a multi-cycle accumulation being flushed out, not
  a partial-regeneration effect. Its As elution is tiny (311 / 283 µg/L·BV, 5.8–6.2%; As peak
  in stage2 grabs is only 60–80 µg/L), confirming As is already removed in stage 1.
- Cr closure exceeding 100% (conventional 90.2–102.7%, stage2 219–232%) shows the
  raw×BV estimate of Cr loading is biased low (raw Cr varies 34.4–37.6 µg/L, grab
  integration is rectangular, stage-2 flushes accumulated Cr from 3 cycles). Therefore no
  absolute recovery claim can be made; only the order of magnitude (Cr mostly retained
  under partial regen) is defensible.

## Stage 3 — mechanism of the nitrate penalty

IC / bulk elution (stage1 unless noted), as % of estimated loaded amount:

| cycle | NO3-N eluted | NO3-N % | SO4 eluted | SO4 % | alkalinity (mg/L·BV) | NO3-N peak (mg/L) | cond max (mS/cm) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| T15A | 2911 | 93.7 | 27366 | 92.9 | 25547 | 1258 | 144.8 |
| T15B | 2815 | 95.4 | 26997 | 96.7 | 19594 | 1118 | 145.1 |
| T15C | 2862 | 93.7 | 28257 | 97.7 | 23729 | 1194 | 147.1 |
| T16A | 557 | 17.3 | 10911 | 35.7 | 28885 | 137 | 16.1 |
| T16B | 474 | 14.9 | 19068 | 63.1 | 16784 | 102 | 16.3 |
| T16C | 489 | 15.1 | 21908 | 71.4 | 16948 | 95 | 16.5 |
| T17A | 835 | 25.7 | 25293 | 82.1 | 26155 | 177 | 17.6 |
| T17B | 802 | 26.0 | 28089 | 96.2 | 20865 | 162 | 17.3 |
| T17C | 840 | 26.5 | 28302 | 94.4 | 23958 | 159 | 17.4 |
| T16C | stage2 | 2130 | 65.8 | 19246 | 62.7 | 3705 | 861 | 142.8 |
| T17C | stage2 | 2070 | 65.4 | 4389 | 14.6 | 3478 | 904 | 144.4 |

Mechanism (supported by the data):
- Partial regeneration uses 0.2 N NaCl (10× lower than 2 N) and 4–6 BV, so its elution
  strength is charge-selective:  monovalent Cl⁻ at low concentration efficiently exchanges
  arsenic and bicarbonate/alkalinity, plus sulfate at the higher T17 dose, but it does NOT
  displace nitrate efficiently — only 14.9–17.3% (T16) and 25.7–26.5% (T17) of loaded
  nitrate-N is eluted in stage 1 vs 93.7–95.4% for conventional T15. Regeneration-liquid
  NO3-N peaks only 95–177 mg/L (partial) vs 1118–1258 mg/L (conventional); conductivity peaks
  16–17.6 mS/cm vs 145–147 mS/cm.
- Therefore nitrate remains on the resin after partial regeneration. At the start of the
  next loading cycle the incoming water/exchange displaces that residual nitrate (first
  loading samples of B/C = 9.91–18.19 mg/L-N), and later the accumulated nitrate rolls up
  as a chromatographic wave near exhaustion (14.81–18.19 mg/L-N), giving 1.87–2.31× raw.
- Arsenic, by contrast, is eluted in stage 1 (80–96%), so As breakthrough stays <10 µg/L
  for the three cycles; Cr is barely eluted (0.93–5.46%) until the extra conventional stage
  in T16C/T17C flushes it out (218.9–232.0% of one cycle's load).
- Stage-2 conventional elutes only 65.4–65.8% of nitrate-N; the remainder corresponds to
  nitrate that had already passed through in the previous loading cycle(s) as the observed
  effluent peak, plus closure error.

## Verdict

0.2 N × 6 BV segmented regeneration (T17) cuts salt by 85% (1.2 vs 8.0 N·BV) and keeps As
below 10 µg/L for three consecutive cycles (max grab 3.60, max composite 1.67 µg/L) while
retaining ~94.5–98.6% of chromium on the resin; the cost is nitrate: partial regeneration
elutes only ~26% of loaded nitrate, producing effluent NO3-N peaks of 14.8–15.7 mg/L-N
(1.87–2.0× raw) and residual nitrate at the start of the next cycle. This needs management
(staggered/multistream blending, nitrate monitoring, or periodic conventional regeneration —
as done in T17C stage2). Evidence is limited to 3 bench cycles, one groundwater, semi-quantitative
raw×BV closure (>100% for Cr), censored/missing As points, and no mass-transfer parameters.

## Limitations to state

1. Only 3 consecutive cycles, bench scale, single CW groundwater; long-term capacity
   (how many partial cycles before Cr breakthrough / As slips) is not established.
2. Cr closure exceeds 100% (stage1 90.2–102.7%; stage2 218.9–232.0%): percentages are
   semi-quantitative only.
3. Censored (`<DL`) and missing (`–`, `Out of Range`) values: As grab series has only ~8–10
   usable points per cycle; `<DL` treated as upper bound.
4. Salt saving is computed from the scheme label (N × BV); the grab-profile BV span is ~10 BV,
   so actual rinse water/salt usage may differ.
5. Conductivity units differ between loading (µS/cm) and regeneration (mS/cm).
6. Mechanistic inference is from concentration profiles only — no surface speciation,
   resin capacity (mg/g) measurement, or transport model.
