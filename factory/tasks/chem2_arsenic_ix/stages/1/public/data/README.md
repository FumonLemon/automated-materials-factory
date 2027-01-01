# Data notes — stage 1

Source: Korak et al. (2026) supplementary workbook `Korak_JHM_2026_Data.xlsx`,
sheet block "CW T15–T17" (sheets 4.1–4.3, 5.1–5.3, 6.1–6.3), extracted verbatim.
Dataset DOI 10.5281/zenodo.15686710 (CC-BY-4.0).

## Files

- `cycles.csv` — one row per loading–regeneration cycle (9 rows). `naCl_normality_N`
  and `regen_BV` are parsed from the sheet's `Regeneration Approach` label;
  `loading_bv_end` is the average BV of the last loading grab.
- `raw_water.csv`, `loading_grabs.csv`, `effluent_composite.csv` — the three
  sampling sections of each sheet. Columns:
  - `avg_bv` — average bed volumes processed at sampling time;
  - `nitrate_as_N_mg_L`, `nitrate_as_NO3_mg_L`, `sulfate_mg_L`, `chloride_mg_L` — IC;
  - `arsenic_ug_L`, `chromium_ug_L` — ICP-MS;
  - `pH`, `conductivity` (µS/cm), `total_alkalinity_mg_L_CaCO3`.

## Coded values (verbatim from the workbook)

- `<x` — below detection limit; the number is the reporting limit.
- `–`, `Out of Range`, `N/R`, `n.a` — missing / not quantified.
- Loading grab samples are sparse (13 per cycle); As has 2–8 censored and
  3–4 missing cells per cycle.

## Schemes

T15 = Conventional Regeneration (2 N 4 BV); T16 = Segmented Regeneration
(0.2 N 4 BV); T17 = Segmented Regeneration (0.2 N 6 BV). A/B/C are three
consecutive loading–regeneration cycles on the same column (PFA300, bench scale,
EWCT 4 min loading, 24 min regeneration).
