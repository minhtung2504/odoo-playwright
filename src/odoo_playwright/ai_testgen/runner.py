"""Run the generated file under pytest and read, case by case, what really happened.

Only a JUnit `passed` testcase counts. Skipped, deselected, xfailed, missing from the report,
or a run that collected nothing are all "not passed", so a green exit code alone never makes
a case pass.
"""
from __future__ import annotations

import os
import subprocess
import sys
import time
import xml.etree.ElementTree as ET
from dataclasses import dataclass, field
from pathlib import Path

from .snapshot import ENV_VAR, describe


@dataclass
class CaseOutcome:
    func: str
    outcome: str  # passed | failed | error | skipped | missing
    message: str = ""
    details: str = ""

    @property
    def passed(self) -> bool:
        return self.outcome == "passed"


@dataclass
class RunResult:
    exit_code: int
    seconds: float
    output: str
    outcomes: dict[str, CaseOutcome] = field(default_factory=dict)
    snapshots: Path | None = None

    @property
    def all_passed(self) -> bool:
        return bool(self.outcomes) and all(o.passed for o in self.outcomes.values())

    def failing(self) -> list[CaseOutcome]:
        return [o for o in self.outcomes.values() if not o.passed]


def resolve_test_python(repo: Path, explicit: str = "") -> str:
    """The interpreter the project runs live tests with (ODOO_TEST_VENV), else this one."""
    if explicit:
        return explicit
    try:
        sys.path.insert(0, str(repo / "src"))
        from odoo_playwright.testing.launcher import env_file_value
    except ImportError:
        return sys.executable
    import tempfile

    configured = env_file_value(repo, "ODOO_TEST_VENV")
    venv = Path(configured or Path(tempfile.gettempdir()) / "xboss-odoo-playwright-py312")
    for candidate in (venv / "bin" / "python", venv / "Scripts" / "python.exe"):
        if candidate.exists():
            return str(candidate)
    return sys.executable


def parse_junit(path: Path, wanted: list[str]) -> dict[str, CaseOutcome]:
    outcomes = {name: CaseOutcome(name, "missing", "Không có trong kết quả pytest (không được "
                                                   "thu thập hoặc bị bỏ chọn)") for name in wanted}
    if not path.is_file():
        return outcomes
    try:
        root = ET.parse(path).getroot()
    except ET.ParseError:
        return outcomes
    for case in root.iter("testcase"):
        name = case.get("name", "").split("[", 1)[0]
        if name not in outcomes:
            continue
        outcome, message, details = "passed", "", ""
        for tag in ("failure", "error", "skipped"):
            node = case.find(tag)
            if node is not None:
                outcome = {"failure": "failed"}.get(tag, tag)
                message = node.get("message", "")
                details = (node.text or "").strip()
                break
        previous = outcomes[name]
        # A parametrised test passes only if every instance passed.
        if previous.outcome == "missing" or previous.passed:
            outcomes[name] = CaseOutcome(name, outcome, message, details)
    return outcomes


def run_pytest(repo: Path, test_file: Path, wanted: list[str], log_dir: Path, *,
               python: str, timeout: int = 1800, extra_args: list[str] | None = None,
               live: bool = True) -> RunResult:
    log_dir.mkdir(parents=True, exist_ok=True)
    junit = log_dir / "junit.xml"
    command = [python, "-m", "pytest", str(test_file.relative_to(repo)), "-p", "no:cacheprovider",
               "-o", "junit_family=xunit2", f"--junitxml={junit}", "-rA", "--tb=short", "-q"]
    if live:
        command.append("--odoo-live")
    command += list(extra_args or [])
    env = dict(os.environ)
    env.setdefault("HEADLESS", "true")
    env[ENV_VAR] = str(log_dir / "snapshots")
    # The tests import the framework of the repository under test, never another checkout's.
    env["PYTHONPATH"] = str(repo / "src")
    started = time.monotonic()
    try:
        completed = subprocess.run(command, cwd=repo, env=env, capture_output=True, text=True,
                                   timeout=timeout)
        output, code = completed.stdout + completed.stderr, completed.returncode
    except subprocess.TimeoutExpired as exc:
        output = (exc.stdout or b"").decode("utf-8", "replace") if isinstance(exc.stdout, bytes) \
            else (exc.stdout or "")
        output += f"\n\nTIMEOUT: pytest chạy quá {timeout} giây và bị dừng."
        code = -1
    seconds = time.monotonic() - started
    (log_dir / "pytest.log").write_text(" ".join(command) + "\n\n" + output, encoding="utf-8")
    result = RunResult(code, seconds, output, parse_junit(junit, wanted), log_dir / "snapshots")
    if code == 5:  # pytest: no tests collected
        for outcome in result.outcomes.values():
            outcome.outcome, outcome.message = "missing", "pytest không thu thập được test nào"
    return result


def failure_digest(run: RunResult, limit: int = 12000) -> str:
    """What the model needs to fix the failures: each failing case's error, then the log tail."""
    parts = []
    for outcome in run.failing():
        text = outcome.details or outcome.message
        if len(text) > 2500:
            text = text[:600] + "\n...\n" + text[-1900:]
        part = f"### {outcome.func}: {outcome.outcome}\n{outcome.message}\n{text}"
        page = describe(run.snapshots, outcome.func) if run.snapshots else ""
        if page:
            part += "\n\nPage at the moment of failure (use these real names/labels):\n" + page
        parts.append(part)
    digest = "\n\n".join(parts)
    if not any(o.details for o in run.failing()):
        digest += "\n\n### Cuối log pytest\n" + run.output[-3000:]
    return digest[-limit:] if len(digest) > limit else digest
