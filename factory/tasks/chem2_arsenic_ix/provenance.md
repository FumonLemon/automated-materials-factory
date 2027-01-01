# Provenance — chem2_arsenic_ix

## Source article

Korak, J. A., Shahi, A. R., Klaus, J. T., & Gold, T. J. (2026). *Partial regeneration
decreases the salt costs for ion exchange treatment of co-occurring contaminants*.
Journal of Hazardous Materials, 141712.
DOI: https://doi.org/10.1016/j.jhazmat.2026.141712

## Data

Zenodo record 15686710 — DOI https://doi.org/10.5281/zenodo.15686710
File: `Korak_JHM_2026_Data.xlsx` (264,058 B, 24 sheets)
许可：CC-BY-4.0（Zenodo `metadata.license.id = cc-by-4.0`；`source_data/zenodo_record.json` 复核，2027-01-01）
SHA-256 (matches `source_data/SHA256SUMS.txt`):
`d5ca5bc766404f36a19ca4ca72ff712a0e2d12f4b7c2346e6fb0f0dc7e25c980`

Binding: Zenodo `related_identifiers` has `relation=isPublishedIn` →
`10.1016/j.jhazmat.2026.141712`, and the workbook's own README sheet cites the same DOI.

## Binding & derivation (public CSVs)

All public CSVs are derived verbatim from the ten "Overview" sheets of block 4–6
(`4.1–4.3 CW T15A/B/C`, `5.1–5.3 CW T16A/B/C`, `6.1–6.3 CW T17A/B/C`) by
`evidence/extract_public.py`, run against the unmodified
`source_data/Korak_JHM_2026_Data.xlsx`:

- stage 1: `cycles.csv` (scheme metadata parsed from the sheet's Regeneration Approach
  cell + `loading_bv_end`), `raw_water.csv`, `loading_grabs.csv`, `effluent_composite.csv`;
- stage 2: `regen_icpms.csv` (regen grab samples: start/end/avg BV, As, Cr, pH);
- stage 3: `regen_ic.csv` (regen grab samples: start/end/avg BV, nitrate-N, nitrate-NO3,
  sulfate, conductivity mS/cm, total alkalinity).

No values were transformed except string formatting; censored (`<x`) and missing (`–`,
`Out of Range`) cells are copied verbatim. Derived quantities (eluted amounts, percentages,
ratios) are computed by the solver and cross-checked in `evidence/check_task_numbers.py`.

## Scope note

Public data cover only the CW bench-scale three-cycle block (T15–T17). The NW block,
the single-cycle T11–T14 block, and the pilot block (3.1–3.4) in the same workbook were
not released in this task pack; they remain available in the original dataset.
