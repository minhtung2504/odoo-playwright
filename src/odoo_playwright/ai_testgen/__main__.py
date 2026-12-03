"""Command line: python -m odoo_playwright.ai_testgen {draft,build,check,models} ..."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from . import checks, context, orchestrator
from .ollama import OllamaClient, OllamaError
from .spec import SpecError, load_suite


def _client(args) -> OllamaClient:
    client = OllamaClient()
    if args.model:
        client.model = args.model
    if args.host:
        client.host = args.host
    if args.num_ctx:
        client.num_ctx = args.num_ctx
    return client


def main(argv: list[str] | None = None) -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(errors="replace")
    parser = argparse.ArgumentParser(prog="python -m odoo_playwright.ai_testgen",
                                     description="Sinh và tự sửa test Playwright bằng Ollama.")
    parser.add_argument("--repo", default=".", help="thư mục gốc repo (có pyproject.toml)")
    parser.add_argument("--model", default="", help="model Ollama (mặc định $OLLAMA_MODEL hoặc gemma4:12b)")
    parser.add_argument("--host", default="", help="địa chỉ Ollama (mặc định $OLLAMA_HOST hoặc localhost:11434)")
    parser.add_argument("--num-ctx", type=int, default=0, help="cửa sổ ngữ cảnh gửi cho Ollama (mặc định 32768)")
    parser.add_argument("--knowledge", default="",
                        help="thư mục XB-KNOWLEDGE (mặc định $XB_KNOWLEDGE_DIR hoặc tự tìm cạnh repo)")
    sub = parser.add_subparsers(dest="command", required=True)

    p_draft = sub.add_parser("draft", help="brief của tester -> nháp test case (trạng thái nháp)")
    p_draft.add_argument("--from", dest="brief", required=True, help="file brief/yêu cầu (md, txt, csv...)")
    p_draft.add_argument("--suite", required=True, help="tên bộ test, ví dụ lien_he")
    p_draft.add_argument("--odoo-model", default="", help="model kỹ thuật chính, ví dụ res.partner")
    p_draft.add_argument("--menu", default="", help="khóa menu trong menus/*.json, ví dụ contacts")
    p_draft.add_argument("--out", default="", help="file nháp ra (mặc định testcases/<suite>.md)")
    p_draft.add_argument("--force", action="store_true", help="ghi đè file nháp đã có")

    p_build = sub.add_parser("build", help="case đã duyệt -> code -> chạy -> sửa đến khi đạt")
    p_build.add_argument("declaration", help="file khai báo (md, yaml, csv, json)")
    p_build.add_argument("--max-attempts", type=int, default=5, help="số vòng viết/sửa tối đa (mặc định 5)")
    p_build.add_argument("--no-run", action="store_true", help="chỉ sinh code và kiểm tra tĩnh, không chạy Odoo")
    p_build.add_argument("--python", default="", help="python dùng để chạy pytest (mặc định môi trường ODOO_TEST_VENV)")
    p_build.add_argument("--timeout", type=int, default=1800, help="giới hạn giây cho mỗi lần chạy pytest")
    p_build.add_argument("--allow-helper", action="append", default=[],
                         help="cho phép một helper đang bị cấm khi nó đã được sửa (lặp lại được)")
    p_build.add_argument("--pytest-arg", action="append", default=[], help="tham số thêm cho pytest")
    p_build.add_argument("--example", default="",
                         help="file test mẫu cho model học theo (mặc định chọn theo nghiệp vụ)")

    p_check = sub.add_parser("check", help="kiểm tra tĩnh một file test đã sinh (chống pass giả)")
    p_check.add_argument("declaration")

    sub.add_parser("models", help="liệt kê model Ollama đang có")

    p_serve = sub.add_parser("serve", help="mở Bàn điều phối Ollama (trang web cục bộ: hàng đợi, duyệt, dashboard)")
    p_serve.add_argument("--port", type=int, default=8790)
    p_serve.add_argument("--python", default="", help="python dùng để chạy pytest (mặc định môi trường ODOO_TEST_VENV)")

    args = parser.parse_args(argv)
    repo = Path(args.repo).resolve()
    try:
        if args.command == "serve":
            from .desk import serve

            serve(repo, port=args.port, knowledge_dir=args.knowledge, python=args.python)
            return 0
        if args.command == "models":
            for name in _client(args).models():
                print(name)
            return 0
        if args.command == "draft":
            orchestrator.draft(repo, Path(args.brief), suite_name=args.suite, client=_client(args),
                               model=args.odoo_model, menu=args.menu,
                               out=Path(args.out) if args.out else None, force=args.force,
                               knowledge_dir=args.knowledge)
            return 0
        if args.command == "check":
            suite, _ = orchestrator.approved_view(load_suite(args.declaration))
            file = repo / suite.test_file
            result = checks.check_source(file.read_text(encoding="utf-8"), suite,
                                         discouraged=context.DISCOURAGED_HELPERS)
            for error in result.errors:
                print("LỖI:", error)
            for warning in result.warnings:
                print("Cảnh báo:", warning)
            print("OK" if result.ok else f"{len(result.errors)} lỗi")
            return 0 if result.ok else 1
        report = orchestrator.build(
            repo, Path(args.declaration), client=_client(args), max_attempts=args.max_attempts,
            run=not args.no_run, python=args.python, pytest_args=args.pytest_arg,
            timeout=args.timeout, allow_helpers=tuple(args.allow_helper),
            knowledge_dir=args.knowledge, example=args.example)
        print()
        print(Path(report.run_dir, "report.md").read_text(encoding="utf-8"))
        return 0 if report.success or (args.no_run and report.final and all(
            v == "not_run" for v in report.final.values())) else 1
    except (SpecError, OllamaError) as exc:
        print(f"Lỗi: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
