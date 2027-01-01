"""Shared single-run execution used by `run`, `batch`, and `retry`."""
from __future__ import annotations

import shutil
from pathlib import Path

import orchestrator as core
from hermes_agents import HermesResearcher, HermesScientist
from taskpack import TaskPack, validate_task


def run_one(task_id: str, root, config: dict, max_turns=None, backend: str = "hermes"):
    root = Path(root)
    task_dir = root / "tasks" / task_id
    if not task_dir.is_dir():
        return None, {"status": "failed", "error": f"task not found: {task_id}"}, f"task not found: {task_id}"
    max_turns = int(max_turns if max_turns is not None else config.get("max_turns", 40))
    stages = config.get("stages", 3)
    try:
        if backend == "hermes":
            task = TaskPack(task_dir)
            errors = validate_task(task_dir)
            if errors:
                msg = "invalid task pack: " + "; ".join(errors)
                return None, {"status": "failed", "error": msg}, msg
            run_dir, manifest = core.create_run(task_id, config, root=root, backend=backend, max_turns=max_turns)
            shutil.copy2(root / "prompts" / "researcher.md", run_dir / "workspace" / "AGENTS.md")
            timeouts = config.get("timeouts", {})
            scientist = HermesScientist(
                run_dir / "control" / "scientist_view",
                config.get("models", {}).get("scientist", {}),
                timeout=int(timeouts.get("scientist", 240)),
            )
            researcher = HermesResearcher(
                run_dir / "workspace",
                config.get("models", {}).get("researcher", {}),
                timeout=int(timeouts.get("researcher", 600)),
            )
            orch = core.Orchestrator(
                run_dir,
                scientist=scientist,
                researcher=researcher,
                max_turns=max_turns,
                stages=stages,
                task=task,
                scientist_prompt_path=root / "prompts" / "scientist.md",
                min_stage_turns=int(config.get("min_stage_turns", 2)),
                max_scientist_first_turn_chars=int(config.get("scientist_first_turn_max_chars", 800)),
                max_scientist_followup_chars=int(config.get("scientist_followup_max_chars", 1200)),
            )
        elif backend == "fake":
            run_dir, manifest = core.create_run(task_id, config, root=root, backend=backend, max_turns=max_turns)
            orch = core.Orchestrator(
                run_dir,
                scientist=core.FakeScientist(),
                researcher=core.FakeResearcher(),
                max_turns=max_turns,
                stages=stages,
            )
        else:
            msg = f"unknown backend: {backend}"
            return None, {"status": "failed", "error": msg}, msg
    except Exception as exc:  # noqa: BLE001
        msg = f"{type(exc).__name__}: {exc}"
        return None, {"status": "failed", "error": msg}, msg
    try:
        manifest = orch.run()
        return run_dir, manifest, None
    except Exception as exc:  # noqa: BLE001
        manifest = core.read_manifest(run_dir)
        return run_dir, manifest, f"{type(exc).__name__}: {exc}"
