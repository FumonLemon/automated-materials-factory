# Data notes — stage 3

Adds `regen_ic.csv`: the ion-chromatography and bulk-water portion of the
regeneration grab samples from the same workbook sheets.

## Columns

- `cycle_id`, `regen_stage` (`stage1` / `stage2`, as in stage 2),
- `sample_code`, `start_bv`, `end_bv`, `avg_bv`,
- `nitrate_as_N_mg_L`, `nitrate_as_NO3_mg_L`, `sulfate_mg_L`,
- `conductivity_mS_cm` (note: mS/cm in the regeneration samples, whereas the
  loading/raw-water conductivities in stage 1 are in µS/cm),
- `total_alkalinity_mg_L_CaCO3`.

## Coded values

`<x` = below detection limit (e.g. `<0.1`, `<1`); `–` = missing. Differences in
the number of sampled intervals between cycles (11–16 samples per stage) come
from how the laboratory split the grab series.
