# Stage 2 — What the regeneration actually elutes: arsenic recovery and chromium retention

## New data (stage 2 public data, `data/regen_icpms.csv`)

In addition to all stage-1 files, stage 2 releases the ICP-MS part of the regeneration grab samples for all nine cycles:

`data/regen_icpms.csv` — `cycle_id`, `regen_stage` (`stage1` = the scheme listed in `cycles.csv`; `stage2` = an additional conventional 2 N × 4 BV stage present only in T16C and T17C), `sample_code`, `start_bv`, `end_bv`, `avg_bv`, `arsenic_ug_L`, `chromium_ug_L`, `pH`.

## Data conventions

- Each grab covers the BV interval `[start_bv, end_bv)`. Estimate the eluted mass-equivalent per cycle as the interval sum Σ (end_bv − start_bv) × concentration (µg/L·BV). This is a rectangular integral over grab samples; note it is approximate.
- Loaded amount per cycle is estimated as (raw-water mean concentration) × `loading_bv_end`; report percentages relative to that estimate and flag them as semi-quantitative.
- Censored values (`<x`) are upper bounds; `–` is missing. State how many censored/missing values you used.

## Questions to answer

1. For every cycle and regeneration stage, compute the eluted As and Cr (µg/L·BV), and express each as a percentage of the estimated loaded amount (raw mean × `loading_bv_end`).
2. How completely does each scheme regenerate arsenic? Is there evidence of As accumulating on the resin over the three cycles?
3. Under partial regeneration (T16, T17) how much chromium is left on the resin? What happens to chromium in T16C/T17C — and is that increase caused by partial regeneration or by the extra `stage2` conventional regeneration? Support your answer with numbers.
4. What is the As peak concentration in the regeneration liquid (per cycle/stage), and is most of the As eluted in stage1 or stage2?
5. Flag every place where the raw × BV closure exceeds 100% and explain what that implies about the precision of these percentages.
6. Deliver updated `submission/report.md` (append stage 2), CSV tables in `evidence/`, and code.
