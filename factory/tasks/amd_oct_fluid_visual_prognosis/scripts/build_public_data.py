#!/usr/bin/env python3
"""Derive the three-stage public CSVs from source_data/dataframe.csv (stdlib only).

Visit index is derived by sorting each eye's rows by `time` (README/R script
reference an `inj_num` column that is absent from the CSV). Cell values are
never modified; only a `visit` column (1..5) is added.
"""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
SRC = HERE.parent / "source_data" / "dataframe.csv"
OUT = HERE / "stages"


def load():
    with SRC.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    header = list(rows[0].keys())
    by_eye = {}
    for i, r in enumerate(rows):
        by_eye.setdefault(r["anonid"], []).append((i, r))
    out = []
    for eye_rows in by_eye.values():
        eye_rows.sort(key=lambda ir: (float(ir[1]["time"]), ir[0]))
        for k, (_, r) in enumerate(eye_rows, 1):
            d = dict(r)
            d["visit"] = str(k)
            out.append(d)
    out.sort(key=lambda r: int(r[""]))
    return header + ["visit"], out


def write(path, header, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=header)
        w.writeheader()
        w.writerows(rows)
    print(path.relative_to(HERE), len(rows))


def main():
    header, rows = load()
    write(OUT / "1/public/data/amd_oct_baseline.csv", header,
          [r for r in rows if r["visit"] == "1"])
    write(OUT / "2/public/data/amd_oct_baseline_12m.csv", header,
          [r for r in rows if r["visit"] in ("1", "5")])
    write(OUT / "3/public/data/amd_oct_full.csv", header, rows)


if __name__ == "__main__":
    main()
