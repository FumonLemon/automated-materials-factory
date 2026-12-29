"""Draft a task pack from a seed using the topic bot prompt."""
from __future__ import annotations

import json
import re
import shutil
from datetime import datetime
from pathlib import Path

from hermes_agents import _model_args, _run_hermes
from taskpack import validate_task

DEFAULT_STAGE_GOALS = [
    "阶段 1：读取公开数据，核对字段与质量，完成探索性汇总并写初步报告。",
    "阶段 2：结合新增资料提出并检验一个可证伪的假设，更新证据表与报告。",
    "阶段 3：做验证或决策，给出最终结论、局限与后续建议，完成报告。",
]


def _parse_json_object(text: str):
    raw = (text or "").strip()
    if raw.startswith("```"):
        raw = re.sub(r"^```(?:json)?\s*|\s*```$", "", raw, flags=re.S).strip()
    try:
        return json.loads(raw)
    except json.JSONDecodeError:
        i, j = raw.find("{"), raw.rfind("}")
        if i != -1 and j > i:
            try:
                return json.loads(raw[i : j + 1])
            except json.JSONDecodeError:
                pass
    raise ValueError("topic bot did not return a JSON object")


def _fallback_spec(title_hint: str, seed_text: str) -> dict:
    title = title_hint or "草稿任务（待人工补充）"
    return {
        "title": title,
        "task_md": f"# {title}\n\n> 草稿：来源种子未成功生成 JSON，以下为占位，需人工补全。\n\n{seed_text[:2000]}",
        "stages": [{"goal": g} for g in DEFAULT_STAGE_GOALS],
        "reference_md": "PLACEHOLDER：待根据真实数据补全参考答案。",
        "acceptance_md": "- PLACEHOLDER：报告、证据表、代码与关键结论待补。",
        "provenance_md": "- 来源：见 task.md；许可：**许可待核对**。",
    }


def draft_task(source: str, task_id: str, root, model_cfg=None, timeout: int = 300) -> tuple:
    root = Path(root)
    src = Path(source).expanduser()
    seed_text = src.read_text(encoding="utf-8") if src.is_file() else str(source)
    prompt_path = root / "prompts" / "topic.md"
    prompt = prompt_path.read_text(encoding="utf-8") if prompt_path.exists() else ""
    query = (
        prompt
        + "\n\n## 种子材料\n\n"
        + seed_text
        + f"\n\n请生成任务 id 为 {task_id} 的三阶段任务包 JSON。"
    )
    qpath = root / "tasks" / f".draft_{task_id}_query.txt"
    qpath.parent.mkdir(parents=True, exist_ok=True)
    qpath.write_text(query, encoding="utf-8")
    warning = ""
    try:
        stdout, stderr = _run_hermes(
            ["chat", *(_model_args(model_cfg or {})), "--query-file", str(qpath), "-Q"],
            cwd=root,
            timeout=int(timeout),
        )
        spec = _parse_json_object(stdout)
    except Exception as exc:  # noqa: BLE001
        warning = f"topic bot failed ({exc}); used fallback draft"
        title_line = next((ln.strip("# ").strip() for ln in seed_text.splitlines() if ln.strip()), task_id)
        spec = _fallback_spec(title_line[:60], seed_text)
    finally:
        try:
            qpath.unlink()
        except OSError:
            pass

    task_dir = root / "tasks" / task_id
    if task_dir.exists():
        shutil.rmtree(task_dir)
    (task_dir / "stages").mkdir(parents=True)
    (task_dir / "private").mkdir(parents=True)
    title = str(spec.get("title") or task_id)
    marker = f"DRAFT_PRIVATE_{re.sub(r'[^A-Za-z0-9_]', '_', task_id)}"
    (task_dir / "task.md").write_text(str(spec.get("task_md") or f"# {title}\n\n草稿任务，待人工补全。"), encoding="utf-8")
    (task_dir / "task.json").write_text(
        json.dumps({"task_id": task_id, "title": title, "not_for_upload": True, "leak_markers": [marker]}, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    stages = spec.get("stages") if isinstance(spec.get("stages"), list) else []
    for i in range(3):
        stage_dir = task_dir / "stages" / str(i + 1)
        (stage_dir / "public" / "data").mkdir(parents=True)
        goal = ""
        if i < len(stages) and isinstance(stages[i], dict):
            goal = str(stages[i].get("goal") or "").strip()
        (stage_dir / "goal.md").write_text(goal or DEFAULT_STAGE_GOALS[i], encoding="utf-8")
        (stage_dir / "public" / "data" / "PLACEHOLDER_seed.csv").write_text(
            "note,value\nPLACEHOLDER：草稿数据，需按种子补全真实数据,0\n", encoding="utf-8"
        )
    reference = str(spec.get("reference_md") or "").strip() or "PLACEHOLDER"
    (task_dir / "private" / "reference.md").write_text(f"{reference}\n\n{marker}\n", encoding="utf-8")
    acceptance = str(spec.get("acceptance_md") or "").strip() or "- PLACEHOLDER：验收条件待补。"
    (task_dir / "acceptance.md").write_text(acceptance + "\n", encoding="utf-8")
    provenance = str(spec.get("provenance_md") or "").strip()
    if "许可待核对" not in provenance:
        provenance = (provenance + "\n- 许可：**许可待核对**").strip()
    (task_dir / "provenance.md").write_text(provenance + "\n", encoding="utf-8")
    errors = validate_task(task_dir)
    return task_dir, errors, warning
