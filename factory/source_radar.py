"""Source Radar helper: inspect a paper+dataset pair and check hard gates.

This is intentionally small: fetch Zenodo + OpenAlex metadata, check the
binding/license/open-data hard gates, and write a source card. Soft scoring
(authority/insight/forge potential) stays a separate review record.
"""
from __future__ import annotations

import argparse
import json
import urllib.parse
import urllib.request
from pathlib import Path

OPEN_LICENSES = {"cc-by-4.0", "cc-zero", "cc-by-3.0", "cc0-1.0"}
RELATION_OK = {"isSupplementTo", "isSupplementedBy", "isPublishedIn", "references", "isDocumentedBy"}
MAX_PREFERRED_FILE_BYTES = 200 * 1024 * 1024


def _get_json(url: str):
    req = urllib.request.Request(url, headers={"User-Agent": "automated-materials-factory-source-radar/1.0"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)


def fetch_zenodo(record_id):
    return _get_json(f"https://zenodo.org/api/records/{int(record_id)}")


def fetch_openalex(doi: str):
    doi = doi.strip()
    if doi.startswith("https://doi.org/"):
        doi = doi[len("https://doi.org/"):]
    return _get_json("https://api.openalex.org/works/https://doi.org/" + urllib.parse.quote(doi, safe="/"))


def binding_relations(zenodo_record, paper_doi: str) -> list:
    paper_doi = paper_doi.strip().lower()
    found = []
    for rel in (zenodo_record.get("metadata") or {}).get("related_identifiers") or []:
        ident = str(rel.get("identifier") or "").strip().lower()
        if paper_doi and (ident == paper_doi or ident.endswith("/" + paper_doi) or paper_doi in ident):
            found.append({"relation": rel.get("relation"), "identifier": rel.get("identifier")})
    return found


def evaluate_gates(zenodo_record, paper_doi: str, paper_meta=None, scores=None, notes=None) -> dict:
    """Evaluate hard gates from metadata + explicit score/notes record."""
    md = zenodo_record.get("metadata") or {}
    paper_meta = paper_meta or {}
    scores = scores or {}
    notes = notes or {}
    gates = {}
    rel = binding_relations(zenodo_record, paper_doi)
    creators = {c.get("name") for c in md.get("creators") or []}
    paper_authors = {a.get("author", {}).get("display_name") for a in (paper_meta.get("authorships") or [])}
    binding_note = notes.get("binding") or ""
    # Binding can be explicit related identifier, or a reviewed note with same creator/companion data paper.
    gates["binding"] = bool(rel) or bool(binding_note and ((creators & paper_authors) or "same team" in binding_note.lower() or notes.get("binding_verified")))
    license_id = ((md.get("license") or {}).get("id") or "").lower()
    files = zenodo_record.get("files") or []
    gates["open_license"] = license_id in OPEN_LICENSES and bool(files)
    article_type = (paper_meta.get("type") or "").lower()
    notes_article = notes.get("research_article")
    gates["research_article"] = notes_article if isinstance(notes_article, bool) else article_type == "article"
    gates["mechanistic_insight"] = bool(notes.get("mechanistic_insight"))
    gates["stage_capacity"] = bool(notes.get("stage_capacity"))
    passed = all(gates.values())
    return {
        "paper_doi": paper_doi,
        "zenodo_id": zenodo_record.get("id"),
        "title": md.get("title"),
        "license": license_id,
        "article_type": article_type,
        "binding_relations": rel,
        "binding_note": binding_note,
        "files": [{"key": f.get("key"), "size": f.get("size")} for f in files],
        "large_files": [f.get("key") for f in files if (f.get("size") or 0) > MAX_PREFERRED_FILE_BYTES],
        "gates": gates,
        "hard_gates_passed": passed,
        "scores": scores,
        "score_total": sum(float(v) for v in scores.values()) if scores else None,
        "notes": notes,
    }


def write_source_card(report: dict, out_dir) -> Path:
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "source_scorecard.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    lines = [
        f"# 题源卡：{report.get('title')}",
        "",
        f"- Zenodo record: {report.get('zenodo_id')}",
        f"- 论文 DOI: `{report.get('paper_doi')}`",
        f"- 许可: `{report.get('license')}` · 论文类型（OpenAlex）: `{report.get('article_type')}`",
        f"- 硬门槛: {'PASS' if report.get('hard_gates_passed') else 'FAIL'}",
        "",
        "## 硬门槛明细",
        "",
    ]
    for k, v in (report.get("gates") or {}).items():
        lines.append(f"- {'✅' if v else '❌'} `{k}`")
    lines += ["", "## 绑定关系", "", f"- 相关 identifier: {report.get('binding_relations') or '无（需绑定说明）'}", f"- 绑定说明: {report.get('binding_note') or '无'}", "", "## 文件", ""]
    for f in report.get("files") or []:
        lines.append(f"- `{f.get('key')}` ({f.get('size')} bytes)")
    if report.get("large_files"):
        lines += ["", f"- ⚠️ 超过 200MB 的文件: {', '.join(report['large_files'])}"]
    lines += ["", "## 评分与备注", "", "```json", json.dumps({"scores": report.get("scores"), "score_total": report.get("score_total"), "notes": report.get("notes")}, ensure_ascii=False, indent=2), "```", ""]
    card = out_dir / "source_card.md"
    card.write_text("\n".join(lines), encoding="utf-8")
    return card


def inspect_source(zenodo_id, paper_doi, out_dir=None, notes=None, scores=None):
    rec = fetch_zenodo(zenodo_id)
    try:
        paper_meta = fetch_openalex(paper_doi)
    except Exception as exc:  # noqa: BLE001
        paper_meta = {"error": str(exc)}
    report = evaluate_gates(rec, paper_doi, paper_meta, scores=scores, notes=notes)
    if paper_meta and "title" in paper_meta:
        report["paper_title"] = paper_meta.get("title")
        report["venue"] = ((paper_meta.get("primary_location") or {}).get("source") or {}).get("display_name")
        report["cited_by_count"] = paper_meta.get("cited_by_count")
    if out_dir:
        write_source_card(report, out_dir)
    return report


def main(argv=None):
    parser = argparse.ArgumentParser(description="Source Radar inspect helper")
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("inspect")
    p.add_argument("--zenodo-id", required=True)
    p.add_argument("--paper-doi", required=True)
    p.add_argument("--out", default=None)
    p.add_argument("--notes", default="{}")
    p.add_argument("--scores", default="{}")
    args = parser.parse_args(argv)
    if args.cmd == "inspect":
        report = inspect_source(args.zenodo_id, args.paper_doi, out_dir=args.out, notes=json.loads(args.notes), scores=json.loads(args.scores))
        print(json.dumps({k: report.get(k) for k in ("zenodo_id", "title", "license", "binding_relations", "gates", "hard_gates_passed", "score_total")}, ensure_ascii=False, indent=2))
        return 0
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
