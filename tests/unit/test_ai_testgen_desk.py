"""Offline tests of the Ollama desk (queue, review actions, dashboard, HTTP guard)."""
import json
import sys
import threading
import urllib.error
import urllib.request
from http.server import ThreadingHTTPServer
from pathlib import Path

import pytest

from odoo_playwright.ai_testgen import desk as desk_module
from odoo_playwright.ai_testgen import runner
from odoo_playwright.ai_testgen.spec import load_suite, set_case_statuses

from .test_ai_testgen import (
    CASE1_CODE,
    CASE2_CODE,
    EXAMPLE,
    PLAN1,
    PLAN2,
    FakeClient,
    fake_pytest,
    fence,
    make_repo,
)

DRAFT_REPLY = json.dumps({"title": "Liên hệ", "model": "res.partner", "menu": "contacts", "cases": [
    {"id": "LH-01", "title": "Tạo liên hệ công ty", "func": "test_create_company_contact",
     "data": {"name": "Công ty TNHH Thử Nghiệm Tự Động"},
     "steps": [{"title": "Mở ứng dụng Liên hệ", "how": "Từ màn hình chính chọn ứng dụng Contacts."}],
     "expected": ["Lưu được"]}], "review_notes": ["Nhãn nút cần xác nhận"]}, ensure_ascii=False)


@pytest.fixture
def desk(tmp_path, monkeypatch):
    repo, _ = make_repo(tmp_path)
    (repo / "testcases" / "lien_he.md").unlink()
    instance = desk_module.Desk(repo, python=sys.executable)
    replies = []
    monkeypatch.setattr(instance, "client", lambda task: FakeClient(replies))
    instance.replies = replies
    return instance


def run_next(desk):
    task = desk.store.next_task()
    assert task is not None
    desk.execute(task)
    return desk.store.get(task["id"])


def test_draft_task_waits_for_review_then_approval_queues_a_build(desk):
    desk.replies.append(DRAFT_REPLY)
    task_id = desk.create({"type": "draft", "suite": "lien_he", "brief": "Kiểm thử liên hệ", "by": "Kevin"})
    done = run_next(desk)
    assert done["id"] == task_id and done["status"] == "review"
    assert [s["state"] for s in done["steps"]] == ["done", "done", "done", "wait"]
    detail = desk.detail(task_id)
    assert detail["cases"][0]["status"] == "draft" and detail["review_notes"] == ["Nhãn nút cần xác nhận"]
    with pytest.raises(desk_module.SpecError, match="chưa có case nào"):
        desk.create({"type": "build", "suite": "lien_he"})
    created = desk.act(task_id, "approve", {"statuses": {"LH-01": "approved"}, "build": True})
    assert desk.store.get(task_id)["status"] == "done"
    build = desk.store.get(created["created"])
    assert build["type"] == "build" and build["status"] == "queued"
    assert load_suite(desk.repo / "testcases" / "lien_he.md").cases[0].approved


def test_redraft_sends_feedback_and_previous_draft(desk):
    desk.replies += [DRAFT_REPLY, DRAFT_REPLY]
    task_id = desk.create({"type": "draft", "suite": "lien_he", "brief": "Kiểm thử liên hệ"})
    run_next(desk)
    created = desk.act(task_id, "redraft", {"feedback": "Thêm case thiếu tên"})["created"]
    again = desk.store.get(created)
    assert again["params"]["force"] and "Thêm case thiếu tên" in again["params"]["brief"]
    assert "Bản nháp trước" in again["params"]["brief"]


def test_build_task_records_results_and_dashboard_reads_them(desk, monkeypatch):
    (desk.repo / "testcases" / "ai_lien_he.md").write_text(EXAMPLE.read_text(encoding="utf-8"), encoding="utf-8")
    desk.replies += [PLAN1, PLAN2, fence(CASE1_CODE), fence(CASE2_CODE)]
    run, _ = fake_pytest([{}, {}, {}, {}])  # probe, case 1, case 2, whole file
    monkeypatch.setattr(runner, "run_pytest", run)
    task_id = desk.create({"type": "build", "suite": "ai_lien_he", "notes": "dùng open_app"})
    done = run_next(desk)
    assert done["status"] == "done" and done["result"]["success"]
    board = desk.dashboard()
    suite = next(s for s in board["suites"] if s["key"] == "ai_lien_he")
    assert suite["approved"] == 2 and suite["scripted"] == 2 and suite["last"]["pass"] == 2 and suite["runs"][-1] == 2
    assert suite["area"] == "Dữ liệu gốc" and suite["src"] == "ai"
    assert desk.store.get(task_id)["steps"][-1]["state"] == "done"


def test_run_task_fails_when_a_case_does_not_pass(desk, monkeypatch):
    folder = desk.repo / "tests" / "tay"
    folder.mkdir(parents=True)
    (folder / "test_tay.py").write_text("async def test_a(async_odoo_ui):\n    assert 1\n\n"
                                        "async def test_b(async_odoo_ui):\n    assert 1\n", encoding="utf-8")
    run, _ = fake_pytest([{"test_b": "failed"}])
    monkeypatch.setattr(runner, "run_pytest", lambda repo, path, wanted, log_dir, **kw: run(
        repo, folder / "test_tay.py", wanted, log_dir, **kw))
    desk.create({"type": "run", "suite": "tay"})
    done = run_next(desk)
    assert done["status"] == "failed" and done["result"]["pass"] == 1
    suite = next(s for s in desk.dashboard()["suites"] if s["key"] == "tay")
    assert suite["src"] == "tay" and suite["last"] == {"pass": 1, "fail": 1, "skip": 0, "notrun": 0}


def test_queue_order_priority_waits_and_cancel(desk):
    a = desk.create({"type": "run", "suite": "x1"})
    b = desk.create({"type": "run", "suite": "x2", "priority": "Cao", "waits_for": str(a)})
    c = desk.create({"type": "run", "suite": "x3"})
    assert desk.store.next_task()["id"] == a  # b is Cao but waits for a
    desk.act(c, "up", {})
    desk.act(a, "cancel", {})
    assert desk.store.next_task()["id"] == c  # b still waits: a was cancelled, not done
    assert b


def test_set_case_statuses_keeps_the_rest_of_the_file():
    text = EXAMPLE.read_text(encoding="utf-8")
    new = set_case_statuses(text, {"LH-01": "draft", "LH-03": "approved", "LH-02": "removed"})
    assert "## LH-02" not in new and "Ví dụ khai báo test case" in new
    assert new.count("- trạng thái: duyệt") == 1


def test_http_serves_the_page_and_refuses_cross_site_posts(desk):
    desk_module.Handler.desk = desk
    server = ThreadingHTTPServer(("127.0.0.1", 0), desk_module.Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{server.server_address[1]}"
    try:
        page = urllib.request.urlopen(base + "/").read().decode("utf-8")
        assert "Bàn điều phối Ollama" in page
        state = json.loads(urllib.request.urlopen(base + "/api/state").read())
        assert state["tasks"] == [] and "contacts" in state["menus"]
        request = urllib.request.Request(base + "/api/tasks", data=b'{"type":"run","suite":"x"}',
                                         headers={"Content-Type": "application/json", "Origin": "http://evil.example"})
        with pytest.raises(urllib.error.HTTPError) as refused:
            urllib.request.urlopen(request)
        assert refused.value.code == 403
        ok = urllib.request.Request(base + "/api/tasks", data=b'{"type":"run","suite":"x"}',
                                    headers={"Content-Type": "application/json"})
        assert json.loads(urllib.request.urlopen(ok).read())["id"] == 1
    finally:
        server.shutdown()
        Path(desk.repo / "ai_runs").exists()
