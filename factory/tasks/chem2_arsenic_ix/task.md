# Partial regeneration of a strong-base anion-exchange column for arsenic and chromium — can you cut salt by 85% and still meet the treatment goal?

## Context

A pilot-scale strong-base anion-exchange (PFA300) column treats a groundwater (the "CW" groundwater) that carries nitrate, sulfate, arsenic and chromium at the same time. In the source study the column is loaded for ~375–410 bed volumes (BV) and then regenerated with NaCl in one of three ways, three consecutive cycles each:

- T15A/B/C — conventional regeneration, 2 N NaCl × 4 BV (8.0 N·BV of salt)
- T16A/B/C — partial ("segmented") regeneration, 0.2 N NaCl × 4 BV (0.8 N·BV)
- T17A/B/C — partial ("segmented") regeneration, 0.2 N NaCl × 6 BV (1.2 N·BV)

T16C and T17C also include an extra conventional stage (2 N × 4 BV) recorded separately as `stage2` regeneration grab samples; this is a deliberate escalation in those cycles, not the partial-regeneration scheme itself.

All data are real laboratory measurements from Korak et al. (2026), published in the Zenodo dataset 10.5281/zenodo.15686710 (CC-BY-4.0). Censored values (`<0.1`, `<0.6`, `<3.0`), missing values (`–`, `Out of Range`) appear verbatim.

## Your task (three stages)

1. Stage 1 — from the loading/effluent data, quantify the salt use of the three schemes and the arsenic and nitrate behaviour of the treated water across the three cycles.
2. Stage 2 — add the regeneration-profile ICP-MS data and quantify how much arsenic and chromium each regeneration actually elutes relative to what was loaded.
3. Stage 3 — add the regeneration-profile ion-chromatography / alkalinity / conductivity data and explain the mechanism behind the nitrate penalty, then give a defensible engineering recommendation with its limits.

Each stage has its own `goal.md`; public data for a stage are in that stage's `public/data/` directory (cumulative: stage 3 sees stages 1–3 data). Write your answers, numbers, and code into the workspace as instructed in the stage goal.
