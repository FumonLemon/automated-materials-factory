#!/usr/bin/env python3
"""Build stage-wise public CSVs for task_candidate from untouched source_data/.

Stage 1: Thorsson patient table (immune subtype + angio-immune cluster + cancer type)
Stage 2: Survival table with 5-year DSS time/event per patient (drop #N/A times)
Stage 3: By Cancer Type side table (per-cancer cluster counts/proportions, full 11,069)
         + aliquot-level cluster labels for the full 11,069-sample universe

Source: source_data/angio-immune-clusters.xlsx (Dryad 10.5061/dryad.v41ns1s11 mirror,
Zenodo 12000155), parsed with stdlib zipfile + xml.

Run from the source directory: python3 build_public_data.py
"""
import csv
import re
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "source_data"
BOOK = SRC / "angio-immune-clusters.xlsx"
OUT = ROOT / "task_candidate" / "stages"
NS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"


def xlsx_sheets(path):
    z = zipfile.ZipFile(path)
    shared = []
    if "xl/sharedStrings.xml" in z.namelist():
        for si in ET.fromstring(z.read("xl/sharedStrings.xml")).findall(NS + "si"):
            shared.append("".join(t.text or "" for t in si.iter(NS + "t")))
    wb = ET.fromstring(z.read("xl/workbook.xml"))
    rels = {r.get("Id"): r.get("Target") for r in ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))}
    out = {}
    for sh in wb.find(NS + "sheets").findall(NS + "sheet"):
        rid = [v for k, v in sh.attrib.items() if k.endswith("}id")][0]
        tgt = rels[rid].lstrip("/")
        if not tgt.startswith("xl/"):
            tgt = "xl/" + tgt
        rows = []
        for row in ET.fromstring(z.read(tgt)).iter(NS + "row"):
            vals = {}
            for c in row.findall(NS + "c"):
                col = re.match(r"[A-Z]+", c.get("r")).group(0)
                idx = 0
                for ch in col:
                    idx = idx * 26 + ord(ch) - 64
                t = c.get("t")
                v = c.find(NS + "v")
                if t == "s" and v is not None:
                    val = shared[int(v.text)]
                elif t == "inlineStr":
                    val = "".join(x.text or "" for x in c.iter(NS + "t"))
                elif v is None:
                    val = ""
                else:
                    val = v.text
                vals[idx - 1] = val
            w = max(vals) + 1 if vals else 0
            rows.append([vals.get(i, "") for i in range(w)])
        out[sh.get("name")] = rows
    return out


def write(path, header, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


def cell(row, i):
    return row[i].strip() if i < len(row) else ""


def main():
    sh = xlsx_sheets(BOOK)

    # ---- stage 1: Thorsson patient table ----
    th = sh["Thorsson"]
    hdr = [c.strip() for c in th[0]]
    ip, i_s, i_im, i_cl = (hdr.index(k) for k in
                           ("TCGA Participant Barcode", "TCGA Study", "Immune Subtype", "Angio-Immune Cluster"))
    rows1 = []
    for r in th[1:]:
        if not cell(r, i_cl):
            continue
        rows1.append([cell(r, ip), cell(r, i_s), cell(r, i_im), cell(r, i_cl)])
    assert len(rows1) == 10167, len(rows1)
    write(OUT / "1" / "public" / "data" / "thorsson_patient_table.csv",
          ["patient_barcode", "cancer_type", "immune_subtype", "angio_immune_cluster"], rows1)

    # ---- stage 2: Survival DSS table ----
    su = sh["Survival"]
    shdr = [c.strip() for c in su[0]]
    i_al, i_ct, i_pb, i_t, i_e, i_c2 = (shdr.index(k) for k in
                                       ("aliquot_barcode", "cancer type", "bcr_patient_barcode",
                                        "DSS.time.cr", "DSS_cr", "Cluster"))
    rows2, dropped = [], 0
    for r in su[1:]:
        if not r or not cell(r, i_c2):
            continue
        t = cell(r, i_t)
        try:
            float(t)
        except ValueError:
            dropped += 1
            continue
        rows2.append([cell(r, i_pb), cell(r, i_al), cell(r, i_ct), t, cell(r, i_e), cell(r, i_c2)])
    assert dropped == 98 and len(rows2) == 9691, (dropped, len(rows2))
    write(OUT / "2" / "public" / "data" / "survival_dss.csv",
          ["patient_barcode", "aliquot_barcode", "cancer_type", "dss_time_days",
           "dss_event", "angio_immune_cluster"], rows2)

    # ---- stage 3: By Cancer Type side table + full aliquot-level cluster labels ----
    bc = sh["By Cancer Type"]
    side = []
    for r in bc[1:34]:  # 33 side-table rows, aligned to columns I..R (index 8..17)
        ct = cell(r, 8)
        if not ct:
            continue
        side.append([ct, cell(r, 9), cell(r, 10), cell(r, 11), cell(r, 12),
                     cell(r, 15), cell(r, 16), cell(r, 17)])
    assert len(side) == 33, len(side)
    write(OUT / "3" / "public" / "data" / "cancer_type_cluster_counts.csv",
          ["cancer_type", "C1_n", "C2_n", "C3_n", "Total_n",
           "prop_C1", "prop_C2", "prop_C3"], side)

    cl = sh["clusters"]
    cj = [c.strip() for c in cl[0]].index("Cluster")
    rows3 = [[cell(r, 0), cell(r, cj)] for r in cl[1:] if cell(r, cj)]
    assert len(rows3) == 11069, len(rows3)
    write(OUT / "3" / "public" / "data" / "cluster_all_samples.csv",
          ["aliquot_barcode", "angio_immune_cluster"], rows3)

    print("built: stage1 %d, stage2 %d (dropped %d), stage3 %d + %d" %
          (len(rows1), len(rows2), dropped, len(side), len(rows3)))


if __name__ == "__main__":
    main()
