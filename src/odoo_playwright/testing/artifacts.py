"""Where a test writes its results: `results/` next to the test file, one folder per test."""
from __future__ import annotations

import re
from pathlib import Path

RESULTS_DIRNAME = "results"


def results_dir(test_file: str | Path, *, create: bool = True) -> Path:
    """`<folder of test_file>/results`."""
    folder = Path(test_file).resolve().parent / RESULTS_DIRNAME
    if create:
        folder.mkdir(parents=True, exist_ok=True)
    return folder


def artifact_dir(request, *, create: bool = True) -> Path:
    """`<test folder>/results/<test name>/` for the running pytest item."""
    safe = re.sub(r"[^a-zA-Z0-9_.-]", "_", request.node.name)[:120]
    folder = results_dir(request.node.path, create=create) / safe
    if create:
        folder.mkdir(parents=True, exist_ok=True)
    return folder


def screenshot_path(ui, name: str) -> Path:
    """`<results of the running test>/<name>.png`; `screenshots/` outside pytest."""
    folder = Path(getattr(ui, "results_dir", None) or "screenshots")
    folder.mkdir(parents=True, exist_ok=True)
    return folder / f"{name}.png"


def failed(request) -> bool:
    return any(getattr(request.node, "rep_" + stage, None) is not None
               and getattr(request.node, "rep_" + stage).failed for stage in ("setup", "call"))
