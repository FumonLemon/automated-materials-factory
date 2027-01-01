"""Hermes CLI backends for the simulated scientist and research agent."""
from __future__ import annotations

import os
import re
import subprocess
from pathlib import Path

from orchestrator import ScientistProtocolError, parse_scientist_output

SESSION_RE = re.compile(r"^\s*session_id:\s*(\S+)\s*$", re.M)


def _model_args(cfg: dict) -> list:
    args = []
    if cfg.get("provider"):
        args += ["--provider", str(cfg["provider"])]
    if cfg.get("model"):
        args += ["-m", str(cfg["model"])]
    return args


def _run_hermes(args: list, cwd, timeout: int):
    try:
        proc = subprocess.run(
            ["hermes", *args],
            cwd=str(cwd),
            capture_output=True,
            text=True,
            timeout=timeout,
            env=os.environ.copy(),
        )
    except subprocess.TimeoutExpired as exc:
        raise RuntimeError(f"hermes timed out after {timeout}s") from exc
    except FileNotFoundError as exc:
        raise RuntimeError("hermes CLI not found on PATH") from exc
    if proc.returncode != 0:
        tail = ((proc.stderr or "") + "\n" + (proc.stdout or "")).strip()[-1000:]
        raise RuntimeError(f"hermes exited {proc.returncode}: {tail}")
    return proc.stdout or "", proc.stderr or ""


def _split_session(stdout: str, stderr: str = ""):
    combined = stdout + "\n" + stderr
    m = SESSION_RE.search(combined)
    sid = m.group(1) if m else None
    reply = SESSION_RE.sub("", stdout).strip()
    lines = [ln for ln in reply.splitlines() if not ln.startswith("↻ Resumed session")]
    return sid, "\n".join(lines).strip()


def _write_query(path: Path, text: str) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def build_scientist_message(context: dict) -> str:
    stage_turns = int(context.get("stage_turns", 0) or 0)
    min_stage_turns = int(context.get("min_stage_turns", 2) or 2)
    lines = [
        "你在自动化材料工厂中扮演模拟科学家（人类科学家）。",
        "你在只读资料视图中工作：可以读公开资料，但不要写文件、不要运行终端命令。",
        f"当前阶段：{context.get('stage')}/{context.get('stages', '?')}；本阶段已完成 {stage_turns} 轮，至少完成 {min_stage_turns} 轮才能 ADVANCE。",
        f"阶段目标（仅供你理解，不要整段照抄或逐条改写成任务书）：{context.get('stage_goal', '')}",
        f"隐藏验收条件（仅你判断用，禁止整段转发或逐条列出）：{context.get('acceptance', '')}",
        f"隐藏参考答案（仅你判断用，禁止透露具体数值、结论或检查清单）：{context.get('reference', '')}",
        f"当前公开资料：{', '.join(context.get('public_files', [])) or '（无）'}",
        f"已用总轮次：{context.get('turn', 0)} / {context.get('max_turns', 0)}",
        f"上一轮科研助手回复：{context.get('last_reply') or '（尚无回复）'}",
        f"上一轮文件变化：{', '.join(context.get('files_changed', [])) or '（无）'}",
    ]
    first_max = int(context.get("max_scientist_first_turn_chars", 800) or 800)
    followup_max = int(context.get("max_scientist_followup_chars", 1200) or 1200)
    if stage_turns == 0:
        lines.append(
            f"这是当前阶段的第 1 轮消息：用 300–600 字（硬上限 {first_max} 字）说清研究背景/目标、当前可用数据文件、本阶段核心问题、阶段交付物与产物位置、2–3 条最关键的硬约束。"
            "不要逐条照抄阶段目标，不要一次性列出全部验收细则/异常点/参考答案数值，也不要替助手写好每一步分析步骤；先让助手探索并给出初步判断。"
        )
    else:
        lines.append(
            f"这是当前阶段的第 {stage_turns + 1} 轮：必须引用上一轮的具体数值/文件/结果，做一次追问、质疑、补充 1–2 条约束、或要求复算/换方法验证；不要重复首轮任务书。"
            f"通常写 250–650 字（硬上限 {followup_max} 字），聚焦 1–2 个核心问题、3–5 个要点；超过 1,000 字只能用于核对多个具体数值/文件，否则拆到下一轮。"
            "如果当前阶段已满足最少轮次且验收基本达标，可以 ADVANCE，但 ADVANCE 消息要简短，只说验收依据和下一阶段核心变化，不要把下一阶段完整任务书塞进去。"
        )
    lines.append(
        f"像人类顶尖科学家一样直接、有判断：先指出具体数值/定义/文件的问题，不要每轮重述背景或套用对称的编号清单；"
        f"长度自然变化。系统硬上限：阶段首条 {first_max} 字，阶段内后续 {followup_max} 字；不要泄露隐藏验收/参考材料。"
    )
    if context.get("retry_reason"):
        lines.append(f"上次输出不符合要求：{context['retry_reason']}。请按原因重写，只输出一个合法 JSON 对象。")
    lines.append(
        "请输出下一条发给科研助手的消息。只输出一个 JSON 对象，格式："
        '{"action":"ASK|ADVANCE|STOP","intent":"追问|补充|质疑|验证|推进|停止","message":"..."}。'
        "禁止只输出“继续”“好的”“谢谢”。只有当前阶段验收满足且已完成至少两轮实质交互才用 ADVANCE；全部完成才用 STOP。"
    )
    return "\n".join(lines)


class HermesResearcher:
    def __init__(self, workspace, model_cfg: dict, timeout: int = 600):
        self.workspace = Path(workspace)
        self.model_cfg = dict(model_cfg or {})
        self.timeout = int(timeout)
        self.session_id = None
        self.query_path = self.workspace.parent / "logs" / "researcher_query.txt"

    def __call__(self, context: dict) -> dict:
        message = context["message"]
        qpath = _write_query(self.query_path, message)
        args = ["chat"]
        if self.session_id:
            args += ["--resume", self.session_id]
        args += ["--in", str(self.workspace), *_model_args(self.model_cfg)]
        args += ["--query-file", str(qpath), "-Q"]
        stdout, stderr = _run_hermes(args, cwd=self.workspace, timeout=self.timeout)
        sid, reply = _split_session(stdout, stderr)
        if sid:
            self.session_id = sid
        if not self.session_id:
            raise RuntimeError("hermes did not return a session_id for researcher")
        return {"reply": reply, "session_id": self.session_id}


class HermesScientist:
    def __init__(self, view_dir, model_cfg: dict, timeout: int = 240):
        self.view_dir = Path(view_dir)
        self.model_cfg = dict(model_cfg or {})
        self.timeout = int(timeout)
        self.session_id = None
        self.query_path = self.view_dir.parent / "scientist_query.txt"

    def __call__(self, context: dict) -> dict:
        prompt = build_scientist_message(context)
        qpath = _write_query(self.query_path, prompt)
        args = ["chat"]
        if self.session_id:
            args += ["--resume", self.session_id]
        args += ["-t", "file", "--in", str(self.view_dir), *_model_args(self.model_cfg)]
        args += ["--query-file", str(qpath), "-Q"]
        stdout, stderr = _run_hermes(args, cwd=self.view_dir, timeout=self.timeout)
        sid, reply = _split_session(stdout, stderr)
        if sid:
            self.session_id = sid
        try:
            action = parse_scientist_output(reply)
        except ScientistProtocolError:
            action = {"action": "INVALID", "intent": "unknown", "message": reply}
        if self.session_id:
            action["session_id"] = self.session_id
        return action
