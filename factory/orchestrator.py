#!/usr/bin/env python3
"""Factory core: run directory/manifest management and the roll loop.

Python 3.9 stdlib only. Real Hermes agent backends are wired in M3.4;
the loop takes injectable scientist/researcher callables so it can be
tested offline with fakes.
"""
from __future__ import annotations

import difflib
import json
import os
import re
import threading
from datetime import datetime
from pathlib import Path

FACTORY_ROOT = Path(os.environ.get("FACTORY_ROOT", Path(__file__).resolve().parent))

MANIFEST_FIELDS = [
    "run_id",
    "task_id",
    "status",
    "stage",
    "turns",
    "researcher_session_id",
    "scientist_session_id",
    "models",
    "created_at",
    "updated_at",
    "files",
    "validation",
    "receipt",
]

ACTIONS = {"ASK", "ADVANCE", "STOP"}
BANNED_MESSAGES = {"继续", "好的", "谢谢", "再试一下", "可以", "再来", "继续跑"}
_RUN_LOCK = threading.Lock()


class ScientistProtocolError(ValueError):
    """Scientist output does not follow the ASK/ADVANCE/STOP JSON protocol."""


def now_iso() -> str:
    return datetime.now().astimezone().isoformat(timespec="seconds")


def load_config(path=None) -> dict:
    root = get_root()
    cfg_path = Path(path) if path else root / "config.json"
    with open(cfg_path, "r", encoding="utf-8") as fh:
        return json.load(fh)


def get_root() -> Path:
    return Path(os.environ.get("FACTORY_ROOT", FACTORY_ROOT)).resolve()


def write_json(path: Path, data: dict) -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump(data, fh, ensure_ascii=False, indent=2)
        fh.write("\n")
    os.replace(tmp, path)


def read_json(path: Path) -> dict:
    with open(path, "r", encoding="utf-8") as fh:
        return json.load(fh)


def read_manifest(run_dir) -> dict:
    return read_json(Path(run_dir) / "manifest.json")


def save_manifest(run_dir, manifest: dict) -> None:
    manifest["updated_at"] = now_iso()
    write_json(Path(run_dir) / "manifest.json", manifest)


def snapshot_files(root) -> list:
    root = Path(root)
    if not root.exists():
        return []
    return sorted(
        p.relative_to(root).as_posix()
        for p in root.rglob("*")
        if p.is_file()
    )


def _slug(text: str) -> str:
    slug = re.sub(r"[^A-Za-z0-9_-]+", "-", text).strip("-")
    return slug or "task"


def unique_run_id(runs_dir, task_id: str) -> str:
    runs_dir = Path(runs_dir)
    base = datetime.now().strftime("%Y%m%d-%H%M") + "-" + _slug(task_id)
    candidate = base
    n = 2
    while (runs_dir / candidate).exists():
        candidate = f"{base}-{n}"
        n += 1
    return candidate


def create_run(task_id: str, config: dict, root=None, backend: str = "fake", max_turns=None) -> tuple:
    root = Path(root) if root else get_root()
    runs_dir = Path(config.get("runs_dir", "runs"))
    if not runs_dir.is_absolute():
        runs_dir = root / runs_dir
    with _RUN_LOCK:
        runs_dir.mkdir(parents=True, exist_ok=True)
        run_id = unique_run_id(runs_dir, task_id)
        run_dir = runs_dir / run_id
        for sub in ("workspace", "control", "logs"):
            (run_dir / sub).mkdir(parents=True, exist_ok=True)
    stamp = now_iso()
    manifest = {
        "run_id": run_id,
        "task_id": task_id,
        "status": "created",
        "stage": 1,
        "turns": 0,
        "researcher_session_id": None,
        "scientist_session_id": None,
        "models": config.get("models", {}),
        "created_at": stamp,
        "updated_at": stamp,
        "files": [],
        "validation": None,
        "receipt": None,
        "backend": backend,
        "max_turns": int(max_turns) if max_turns is not None else int(config.get("max_turns", 40)),
        "stop_reason": None,
        "error": None,
    }
    save_manifest(run_dir, manifest)
    return run_dir, manifest


def _validate_action(payload: dict) -> dict:
    if not isinstance(payload, dict):
        raise ScientistProtocolError("scientist output must be a JSON object")
    action = str(payload.get("action", "")).upper()
    if action not in ACTIONS:
        raise ScientistProtocolError("action must be ASK, ADVANCE or STOP")
    message = str(payload.get("message") or "").strip()
    if action in ("ASK", "ADVANCE") and not message:
        raise ScientistProtocolError("ASK/ADVANCE requires a non-empty message")
    if action == "ASK" and message.rstrip("。.!！ ") in BANNED_MESSAGES:
        raise ScientistProtocolError("scientist message is too vague/banned")
    out = {
        "action": action,
        "intent": str(payload.get("intent") or "").strip(),
        "message": message,
    }
    if payload.get("session_id"):
        out["session_id"] = payload["session_id"]
    return out


def parse_scientist_output(text: str) -> dict:
    """Parse the scientist's strict JSON output.

    Non-JSON plain text degrades to an ASK carrying the raw text, so a
    formatting slip does not kill a run. JSON that parses but violates the
    protocol raises ScientistProtocolError.
    """
    raw = (text or "").strip()
    if not raw:
        raise ScientistProtocolError("empty scientist output")
    candidate = raw
    if candidate.startswith("```"):
        candidate = re.sub(r"^```(?:json)?\s*|\s*```$", "", candidate, flags=re.S).strip()
    try:
        payload = json.loads(candidate)
    except json.JSONDecodeError:
        i, j = raw.find("{"), raw.rfind("}")
        payload = None
        if i != -1 and j > i:
            try:
                payload = json.loads(raw[i : j + 1])
            except json.JSONDecodeError:
                payload = None
        if payload is None:
            if re.search(r'"action"\s*:', raw):
                raise ScientistProtocolError("scientist output looked like JSON but could not be parsed")
            return _validate_action({"action": "ASK", "intent": "unknown", "message": raw})
    return _validate_action(payload)


def is_duplicate_message(message: str, previous: list, threshold: float = 0.95) -> bool:
    for old in previous:
        if difflib.SequenceMatcher(None, message, old).ratio() >= threshold:
            return True
    return False


def hidden_overlap_ratio(message: str, hidden_texts, n: int = 12) -> float:
    """Fraction of message n-grams that appear verbatim in hidden reference/acceptance."""
    norm = lambda s: re.sub(r"[\s`*#>\-—_;:：。，,.!?！？、()（）\[\]【】\"']+", "", str(s or ""))
    msg = norm(message)
    hidden = "\n".join(norm(t) for t in hidden_texts)
    if len(msg) < n or not hidden:
        return 0.0
    grams = {msg[i : i + n] for i in range(len(msg) - n + 1)}
    if not grams:
        return 0.0
    return sum(1 for g in grams if g in hidden) / len(grams)


class Orchestrator:
    def __init__(self, run_dir, scientist, researcher, max_turns: int = 40, stages: int = 3,
                 task=None, scientist_prompt_path=None, scientist_view_dir=None,
                 min_stage_turns: int = 2, max_scientist_first_turn_chars: int = 800,
                 max_scientist_followup_chars: int = 1200):
        self.run_dir = Path(run_dir)
        self.workspace = self.run_dir / "workspace"
        self.logs_dir = self.run_dir / "logs"
        self.scientist_view_dir = Path(scientist_view_dir) if scientist_view_dir else self.run_dir / "control" / "scientist_view"
        self.scientist_prompt_path = Path(scientist_prompt_path) if scientist_prompt_path else None
        self.task = task
        self.manifest = read_manifest(self.run_dir)
        self.scientist = scientist
        self.researcher = researcher
        self.max_turns = int(max_turns)
        self.stages = int(stages)
        self.min_stage_turns = int(min_stage_turns)
        self.max_scientist_first_turn_chars = int(max_scientist_first_turn_chars)
        self.max_scientist_followup_chars = int(max_scientist_followup_chars)
        self._stage_turns = 0
        self._history = []

    def _save(self) -> None:
        save_manifest(self.run_dir, self.manifest)

    def _log(self, record: dict) -> None:
        record = dict(record)
        record.setdefault("ts", now_iso())
        self.logs_dir.mkdir(parents=True, exist_ok=True)
        with open(self.logs_dir / "transcript.jsonl", "a", encoding="utf-8") as fh:
            fh.write(json.dumps(record, ensure_ascii=False) + "\n")
        if record.get("event") == "turn":
            self._history.append(
                {"user_message": record.get("user_message"), "assistant_reply": record.get("assistant_reply")}
            )

    def _prepare_stage(self, stage):
        if not self.task:
            return
        self.task.copy_public(stage, self.workspace)
        if self.scientist_prompt_path:
            self.task.build_scientist_view(stage, self.scientist_view_dir, self.scientist_prompt_path)

    def _scientist_context(self, last_reply, last_changed):
        m = self.manifest
        context = {
            "stage": m["stage"],
            "stages": self.stages,
            "turn": m["turns"],
            "max_turns": self.max_turns,
            "stage_turns": self._stage_turns,
            "min_stage_turns": self.min_stage_turns,
            "max_scientist_first_turn_chars": self.max_scientist_first_turn_chars,
            "max_scientist_followup_chars": self.max_scientist_followup_chars,
            "last_reply": last_reply,
            "files": list(m.get("files", [])),
            "files_changed": list(last_changed),
            "history": list(self._history),
        }
        if self.task:
            context.update(
                {
                    "stage_goal": self.task.goal(m["stage"]),
                    "reference": self.task.reference(),
                    "acceptance": self.task.acceptance(),
                    "public_files": self.task.public_files(m["stage"]),
                }
            )
        return context

    def _ask_scientist(self, context):
        previous = [h["user_message"] for h in self._history if h.get("user_message")]
        reason = ""
        for _ in range(2):
            ctx = dict(context)
            ctx["retry_reason"] = reason
            try:
                raw = self.scientist(ctx)
                action = parse_scientist_output(raw) if isinstance(raw, str) else _validate_action(raw)
            except ScientistProtocolError as exc:
                reason = str(exc)
                continue
            if action["action"] == "ASK" and is_duplicate_message(action["message"], previous):
                reason = "message repeats a previous user message"
                continue
            msg_limit = self.max_scientist_first_turn_chars if self._stage_turns == 0 else self.max_scientist_followup_chars
            msg_kind = "first-turn" if self._stage_turns == 0 else "follow-up"
            if action["action"] in ("ASK", "ADVANCE") and len(action["message"]) > msg_limit:
                reason = (
                    f"{msg_kind} message too long ({len(action['message'])} chars > {msg_limit}); "
                    "keep 1-2 focal points and 3-5 key points, and leave detailed grading criteria for later turns"
                )
                continue
            if action["action"] == "ADVANCE" and self._stage_turns < self.min_stage_turns:
                reason = (
                    f"stage {self.manifest.get('stage')} has only {self._stage_turns} turn(s); "
                    f"ask at least {self.min_stage_turns} substantive turns (initial ask + result-based follow-up/verification) "
                    "before ADVANCE"
                )
                continue
            if self.task:
                markers = self.task.meta.get("leak_markers", []) or []
                if action["action"] in ("ASK", "ADVANCE") and any(m and m in action["message"] for m in markers):
                    reason = "message contains a private reference marker"
                    continue
                hidden = [self.task.reference(), self.task.acceptance()]
                if action["action"] in ("ASK", "ADVANCE") and hidden_overlap_ratio(action["message"], hidden) >= 0.35:
                    reason = (
                        "message copies too much from hidden acceptance/reference; "
                        "say the research request in your own words and do not dump grading criteria"
                    )
                    continue
            return action
        raise ScientistProtocolError(f"scientist output invalid after retry: {reason}")

    def run(self) -> dict:
        m = self.manifest
        m["status"] = "running"
        m["max_turns"] = self.max_turns
        self._save()
        last_reply = None
        last_changed = []
        try:
            self._prepare_stage(m["stage"])
            while True:
                if m["turns"] >= self.max_turns:
                    m["stop_reason"] = "max_turns"
                    break
                context = self._scientist_context(last_reply, last_changed)
                action = self._ask_scientist(context)
                if action.get("session_id"):
                    m["scientist_session_id"] = action["session_id"]

                if action["action"] == "STOP":
                    m["stop_reason"] = "stop"
                    self._log({"event": "stop", "message": action["message"], "intent": action["intent"]})
                    break

                if action["action"] == "ADVANCE":
                    if m["stage"] >= self.stages:
                        m["stop_reason"] = "all_stages"
                        self._log(
                            {
                                "event": "advance",
                                "stage": m["stage"],
                                "message": action["message"],
                                "intent": action["intent"],
                                "note": "last stage already active",
                            }
                        )
                        break
                    m["stage"] += 1
                    self._stage_turns = 0
                    self._prepare_stage(m["stage"])
                    self._log(
                        {
                            "event": "advance",
                            "stage": m["stage"],
                            "message": action["message"],
                            "intent": action["intent"],
                        }
                    )
                    self._save()
                    continue

                message = action["message"]
                before = snapshot_files(self.workspace)
                reply_raw = self.researcher(
                    {
                        "message": message,
                        "turn": m["turns"] + 1,
                        "stage": m["stage"],
                        "workspace": str(self.workspace),
                    }
                )
                if isinstance(reply_raw, dict):
                    if reply_raw.get("session_id"):
                        m["researcher_session_id"] = reply_raw["session_id"]
                    reply = str(reply_raw.get("reply") or "")
                else:
                    reply = str(reply_raw or "")

                m["turns"] += 1
                self._stage_turns += 1
                after = snapshot_files(self.workspace)
                changed = sorted(set(after) ^ set(before))
                m["files"] = after
                self._log(
                    {
                        "event": "turn",
                        "turn": m["turns"],
                        "stage": m["stage"],
                        "intent": action["intent"],
                        "user_message": message,
                        "assistant_reply": reply,
                        "files_changed": changed,
                    }
                )
                self._save()
                last_reply = reply
                last_changed = changed

            m["status"] = "validating"
            self._save()
            m["validation"] = m.get("validation") or {
                "passed": None,
                "note": "M3 run; full validator arrives in M4",
            }
            m["status"] = "done"
            self._save()
        except Exception as exc:  # noqa: BLE001 - recorded, then re-raised for CLI exits
            m["status"] = "failed"
            m["error"] = f"{type(exc).__name__}: {exc}"
            self._save()
            raise
        return m


class FakeScientist:
    """Deterministic scientist used by the M2 fake backend and tests."""

    def __init__(self, steps=None):
        self.steps = steps or [
            {"action": "ASK", "intent": "追问", "message": "请读取工作区资料，完成任务并把结果写成报告。"},
            {"action": "ASK", "intent": "验证", "message": "请把分析过程保存成可复现代码，并在报告中写明依据。"},
            {"action": "STOP", "intent": "停止", "message": ""},
        ]
        self.i = 0

    def __call__(self, context):
        step = self.steps[min(self.i, len(self.steps) - 1)]
        self.i += 1
        return dict(step)


class FakeResearcher:
    """Deterministic researcher used by the M2 fake backend and tests."""

    def __call__(self, context):
        workspace = Path(context["workspace"])
        turn = context["turn"]
        out = workspace / "notes.md"
        with open(out, "a", encoding="utf-8") as fh:
            fh.write(f"turn {turn}: {context['message']}\n")
        return {"reply": f"已记录第 {turn} 轮任务，产物 notes.md。", "session_id": "fake-session"}
