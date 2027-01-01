# Stage 1 — Salt cost vs. treated-water quality across three cycles

## Data available (stage 1 public data, `data/`)

- `data/cycles.csv` — per cycle: regeneration approach label, NaCl normality (N) and regeneration volume (BV) as labelled, EBCT, bed volume, and the loading end point (`loading_bv_end`, BV).
- `data/raw_water.csv` — raw water samples (4 per cycle): `nitrate_as_N_mg_L`, `nitrate_as_NO3_mg_L`, `sulfate_mg_L`, `chloride_mg_L`, `arsenic_ug_L`, `chromium_ug_L`, pH, conductivity, total alkalinity.
- `data/loading_grabs.csv` — loading grab samples (13 per cycle) with average BV and the same water-quality columns.
- `data/effluent_composite.csv` — effluent composite samples (4 per cycle) with the same columns.

## Data conventions

- Censored cells are written as strings such as `<0.1`, `<0.6`, `<3.0`; treat the number as an upper bound (or report as "<DL").
- Missing/unquantified cells are `–` or `Out of Range`; skip them and report how many per cycle.
- Arsenic and chromium are in µg/L; nitrate can be read as mg/L-N or mg/L-NO3.

## Questions to answer

1. For each of the three schemes (T15, T16, T17), compute the salt consumption in N·BV from the regeneration approach label and the percent saving relative to the conventional scheme. Note any discrepancy between the label's BV and the BV span actually sampled in the regeneration profile (that profile is released in stage 2).
2. For every cycle, report:
   - raw-water mean As, Cr, nitrate-N (mg/L) and sulfate;
   - the maximum arsenic in the loading grab samples and in the effluent composites, and the maximum loading BV;
   - the maximum and minimum nitrate-N in the loading grab samples, and the ratio max/raw-mean;
   - for cycles B and C, the nitrate-N of the FIRST loading sample (after regeneration).
3. Using the As drinking-water limit of 10 µg/L: for each scheme, does the 3-cycle run stay below it on (a) grab maxima and (b) composite maxima? Which scheme has the smallest / largest As excursion?
4. Does nitrate behave like arsenic? Compare the nitrate-N peak/raw ratio for the three schemes and state which scheme shows an effluent nitrate excursion above raw water.
5. Deliver: a short `submission/report.md`, numerical tables (CSV) in `evidence/`, and the script(s) you used.

Be explicit about censored values and missing points in your conclusions.
