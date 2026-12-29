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
    lines = [
        "你在自动化材料工厂中扮演模拟科学家（人类科学家）。",
        "你现在在只读资料视图中工作，可以直接读取公开资料，但不要写文件、不要运行终端命令。",
        f"当前阶段：{context.get('stage')}/{context.get('stages', '?')}",
        f"阶段目标：{context.get('stage_goal', '')}",
        f"验收条件：{context.get('acceptance', '')}",
        f"参考答案（仅你可见，不要直接透露给科研助手）：{context.get('reference', '')}",
        f"当前公开资料：{', '.join(context.get('public_files', [])) or '（无）'}",
        f"已用轮次：{context.get('turn', 0)} / {context.get('max_turns', 0)}",
        f"上一轮科研助手回复：{context.get('last_reply') or '（尚无回复）'}",
        f"上一轮文件变化：{', '.join(context.get('files_changed', [])) or '（无）'}",
    ]
    if context.get("retry_reason"):
        lines.append(f"上次输出不符合要求：{context['retry_reason']}。请重新只输出一个合法 JSON 对象。")
    lines.append(
        "请输出下一条发给科研助手的消息。只输出一个 JSON 对象，格式："
        '{"action":"ASK|ADVANCE|STOP","intent":"追问|补充|质疑|验证|推进|停止","message":"..."}。'
        "第一轮要说清研究背景、目标、数据文件、约束和期望产物；"
        "之后必须针对助手回复中的具体结果/数值/文件提问或要求验证；"
        "禁止只输出“继续”“好的”“谢谢”。只有当前阶段验收满足才用 ADVANCE；全部完成才用 STOP。"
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
