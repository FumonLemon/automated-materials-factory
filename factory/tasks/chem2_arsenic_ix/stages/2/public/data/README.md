# Data notes — stage 2

Adds `regen_icpms.csv`: the ICP-MS and pH portion of the regeneration grab
samples from the same workbook sheets (section "Regeneration Grab Samples").

## Columns

- `cycle_id`, `regen_stage` — `stage1` is the regeneration scheme named in
  `cycles.csv`; `stage2` exists only for T16C and T17C and is an additional
  conventional regeneration (2 N × 4 BV) recorded on the same sheet.
- `sample_code`, `start_bv`, `end_bv`, `avg_bv` — the grab covers the BV interval
  `[start_bv, end_bv)` of regeneration liquid passed through the column.
- `arsenic_ug_L`, `chromium_ug_L`, `pH`.

## Coded values

`<x` = below detection limit (e.g. `<3.0`, `<6.0`, `<30.0` for metals in
regeneration samples); `–` = missing. Stage-2 samples are frequently censored
for arsenic. The sample BV span of the regeneration profiles is roughly 10 BV,
which is larger than the nominal label BV (4 or 6 BV) — the profiles cover the
full rinse sequence, not only the concentrated salt step.
