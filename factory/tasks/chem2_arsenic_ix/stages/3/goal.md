# Stage 3 — Mechanism of the nitrate penalty and an engineering recommendation

## New data (stage 3 public data, `data/regen_ic.csv`)

In addition to all stage 1–2 files, stage 3 releases the ion-chromatography / bulk-water part of the regeneration grab samples:

`data/regen_ic.csv` — `cycle_id`, `regen_stage` (`stage1` / `stage2`), `sample_code`, `start_bv`, `end_bv`, `avg_bv`, `nitrate_as_N_mg_L`, `nitrate_as_NO3_mg_L`, `sulfate_mg_L`, `conductivity_mS_cm`, `total_alkalinity_mg_L_CaCO3`.

Note: conductivity in the regeneration profiles is in mS/cm (loading profiles in stage 1 are in µS/cm).

## Questions to answer

1. For every cycle and regeneration stage, compute the eluted amounts (interval integral Σ ΔBV × C) of nitrate-N, sulfate and total alkalinity, and express nitrate-N and sulfate as percentages of the estimated loaded amount (raw mean × `loading_bv_end`).
2. Compare the recovery of the four target/background species in the partial schemes (T16, T17) versus conventional (T15):
   - As and Cr (from stage 2),
   - nitrate-N, sulfate, alkalinity (stage 3).
   Which species are eluted efficiently by partial regeneration and which are left on the resin?
3. Report the peak nitrate-N and peak conductivity in the regeneration liquid per scheme. What does the regenerant composition imply about how much nitrate the partial scheme can remove from the resin?
4. Connect stage 3 to stage 1: explain mechanistically why the partial-regeneration cycles show effluent nitrate peaks above raw water (and why the next cycle's first loading sample already carries nitrate). Name the responsible process(es).
5. Give a defensible engineering conclusion for the 0.2 N × 6 BV scheme (T17):
   - salt saving,
   - As and Cr performance over 3 cycles,
   - the nitrate cost and how it could be managed,
   - at least three explicit limitations of the evidence (cycles, data quality, scale, closure, missing parameters).
   A one-sentence verdict must be consistent with your numbers.
6. Deliver final `submission/report.md`, evidence CSVs, and code.
