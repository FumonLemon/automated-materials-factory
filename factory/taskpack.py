"""Task packs: stage public data, scientist view, validation and leak checks."""
from __future__ import annotations

import json
import os
import re
import shutil
from pathlib import Path

STAGES = (1, 2, 3)
BAD_NAME_RE = re.compile(r"(^|/)(reference|acceptance|private|rubric|answer[_-]?key)(\.|/|$)", re.I)
SKIP_DIRS = {".venv", "venv", "__pycache__", ".git", "node_modules"}


def _is_dependency_path(path: Path) -> bool:
    return any(part in SKIP_DIRS for part in path.parts)


def _make_writable(path: Path) -> None:
    if not path.exists():
        return
    if path.is_dir():
        for root, dirs, files in os.walk(path):
            os.chmod(root, 0o755)
            for name in files:
                os.chmod(os.path.join(root, name), 0o644)
    else:
        path.chmod(0o644)


def _read(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except FileNotFoundError:
        return ""


class TaskPack:
    def __init__(self, task_dir):
        self.dir = Path(task_dir)
        meta_path = self.dir / "task.json"
        self.meta = json.loads(meta_path.read_text(encoding="utf-8")) if meta_path.exists() else {}

    def goal(self, stage: int) -> str:
        return _read(self.dir / "stages" / str(stage) / "goal.md").strip()

    def reference(self) -> str:
        return _read(self.dir / "private" / "reference.md").strip()

    def acceptance(self) -> str:
        return _read(self.dir / "acceptance.md").strip()

    def public_sources(self, stage: int):
        """Yield (stage, relative_path, absolute_path) for all files exposed up to stage."""
        for s in range(1, int(stage) + 1):
            public = self.dir / "stages" / str(s) / "public"
            if not public.is_dir():
                continue
            for p in sorted(public.rglob("*")):
                if p.is_file():
                    yield s, p.relative_to(public).as_posix(), p

    def public_files(self, stage: int):
        seen = []
        for _, rel, _ in self.public_sources(stage):
            if rel not in seen:
                seen.append(rel)
        return sorted(seen)

    def copy_public(self, stage: int, workspace) -> list:
        """Copy public files cumulatively into workspace; private files never copied."""
        workspace = Path(workspace)
        workspace.mkdir(parents=True, exist_ok=True)
        for _, rel, src in self.public_sources(stage):
            dst = workspace / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)
        return self.public_files(stage)

    def build_scientist_view(self, stage: int, view_dir, prompt_path) -> list:
        """Rebuild a read-only view containing public files + scientist AGENTS.md."""
        view_dir = Path(view_dir)
        _make_writable(view_dir)
        if view_dir.exists():
            shutil.rmtree(view_dir)
        view_dir.mkdir(parents=True, exist_ok=True)
        files = self.copy_public(stage, view_dir)
        if prompt_path:
            shutil.copy2(prompt_path, view_dir / "AGENTS.md")
            files.append("AGENTS.md")
        # lock files and directories so scientist cannot write (even with file toolset)
        for p in view_dir.rglob("*"):
            if p.is_file():
                p.chmod(0o444)
        for p in sorted(view_dir.rglob("*"), reverse=True):
            if p.is_dir():
                p.chmod(0o555)
        view_dir.chmod(0o555)
        return sorted(files)


def validate_task(task_dir) -> list:
    """Structural validation for a task pack. Returns a list of errors (empty = ok)."""
    task_dir = Path(task_dir)
    errors = []
    if not task_dir.is_dir():
        return [f"task dir not found: {task_dir}"]
    for rel in ("task.md", "acceptance.md", "provenance.md", "private/reference.md"):
        if not (task_dir / rel).is_file():
            errors.append(f"missing {rel}")
    for stage in STAGES:
        goal = task_dir / "stages" / str(stage) / "goal.md"
        public = task_dir / "stages" / str(stage) / "public"
        if not goal.is_file() or not goal.read_text(encoding="utf-8").strip():
            errors.append(f"missing or empty stages/{stage}/goal.md")
        if not public.is_dir() or not any(p.is_file() for p in public.rglob("*")):
            errors.append(f"missing public files in stages/{stage}/public")
    return errors


def leak_check(workspace, task_dir) -> list:
    """Find private files or reference markers that leaked into the workspace."""
    workspace = Path(workspace)
    task_dir = Path(task_dir)
    findings = []
    if not workspace.is_dir():
        return findings
    meta_path = task_dir / "task.json"
    markers = []
    if meta_path.exists():
        try:
            markers = json.loads(meta_path.read_text(encoding="utf-8")).get("leak_markers", [])
        except json.JSONDecodeError:
            markers = []
    # filenames that should never appear in the workspace (ignore dependency dirs)
    for p in workspace.rglob("*"):
        rel = p.relative_to(workspace)
        if _is_dependency_path(rel):
            continue
        rel_s = rel.as_posix()
        if BAD_NAME_RE.search(rel_s):
            findings.append(f"private-named path in workspace: {rel_s}")
    # marker strings must not appear in workspace contents
    if markers:
        for p in workspace.rglob("*"):
            rel = p.relative_to(workspace)
            if not p.is_file() or _is_dependency_path(rel):
                continue
            try:
                text = p.read_text(encoding="utf-8")
            except (UnicodeDecodeError, OSError):
                continue
            for marker in markers:
                if marker and marker in text:
                    findings.append(f"leak marker {marker!r} found in {rel.as_posix()}")
    else:
        # fallback: long distinctive lines from reference.md
        ref = _read(task_dir / "private" / "reference.md")
        lines = [ln.strip("- ").strip() for ln in ref.splitlines()]
        lines = [ln for ln in lines if len(ln) >= 40]
        for p in workspace.rglob("*"):
            rel = p.relative_to(workspace)
            if not p.is_file() or _is_dependency_path(rel):
                continue
            try:
                text = p.read_text(encoding="utf-8")
            except (UnicodeDecodeError, OSError):
                continue
            for ln in lines:
                if ln in text:
                    findings.append(f"reference line leaked into {rel.as_posix()}")
                    break
    return sorted(set(findings))
