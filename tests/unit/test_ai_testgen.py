"""Offline tests of the Ollama test generator: no Ollama, no Odoo, no browser."""
import json
import subprocess
import sys
from pathlib import Path

import pytest

from odoo_playwright.ai_testgen import checks, orchestrator, render, runner
from odoo_playwright.ai_testgen.ollama import extract_code, extract_json
from odoo_playwright.ai_testgen.spec import SpecError, load_suite, to_markdown

ROOT = Path(__file__).resolve().parents[2]
EXAMPLE = ROOT / "testcases" / "vi_du_lien_he.md"

GOOD_CODE = '''
async def create_contact(ui, data, case):
    await ui.click_create()
    await ui.fill_field("name", data.token + " " + case["name"])
    await ui.click_save()


async def test_create_company_contact(async_odoo_ui, odoo_data, guide):
    ui, data = async_odoo_ui, odoo_data
    case = CASE_DATA["test_create_company_contact"]
    await guide.step(ui, "Mở ứng dụng Liên hệ", "Từ màn hình chính chọn ứng dụng Contacts.")
    await open_menu(ui, "contacts")
    await guide.step(ui, "Tạo liên hệ công ty", "Bấm New, chọn loại Company, nhập tên, email và điện thoại.")
    await guide.step(ui, "Lưu liên hệ", "Bấm biểu tượng lưu cạnh tên liên hệ.")
    await create_contact(ui, data, case)
    await guide.shot(ui)
    rows = await data.records_after_save("res.partner", [("name", "=", data.token + " " + case["name"])], ["id"])
    assert len(rows) == 1


async def test_contact_requires_name(async_odoo_ui, odoo_data, guide):
    ui = async_odoo_ui
    case = CASE_DATA["test_contact_requires_name"]
    await guide.step(ui, "Mở ứng dụng Liên hệ", "Từ màn hình chính chọn ứng dụng Contacts.")
    await open_menu(ui, "contacts")
    await guide.step(ui, "Lưu khi chưa nhập tên", "Bấm New rồi bấm lưu ngay, không nhập gì.")
    await guide.shot(ui)
    await ui.click_create()
    with pytest.raises(ValueError):
        await ui.click_save()
    await expect(ui.page.locator(".o_field_invalid[name=" + case["invalid_field"] + "]")).to_be_visible()
'''


def approved_example():
    suite, _ = orchestrator.approved_view(load_suite(EXAMPLE))
    return suite


# ------------------------------------------------------------------------- declarations

def test_markdown_example_reads_cases_data_and_status():
    suite = load_suite(EXAMPLE)
    assert suite.suite == "ai_lien_he" and suite.model == "res.partner" and suite.menu == "contacts"
    first, second, third = suite.cases
    assert first.func == "test_create_company_contact" and first.approved
    assert first.data == {"name": "Công ty TNHH Thử Nghiệm Tự Động", "is_company": True,
                          "email": "lienhe@example.invalid", "phone": "0281234567"}
    assert [s.title for s in first.steps] == ["Mở ứng dụng Liên hệ", "Tạo liên hệ công ty", "Lưu liên hệ"]
    assert second.kind == "negative" and second.approved
    assert third.status == "draft" and third.func == "test_luu_tru_lien_he"


def test_only_approved_cases_are_built():
    suite, skipped = orchestrator.approved_view(load_suite(EXAMPLE))
    assert [c.id for c in suite.cases] == ["LH-01", "LH-02"]
    assert [c.id for c in skipped] == ["LH-03"]


def test_markdown_round_trip(tmp_path):
    suite = load_suite(EXAMPLE)
    copy = tmp_path / "copy.md"
    copy.write_text(to_markdown(suite, ["kiểm tra nhãn nút"]), encoding="utf-8")
    again = load_suite(copy)
    assert [(c.func, c.status, c.data, c.expected) for c in again.cases] == \
        [(c.func, c.status, c.data, c.expected) for c in suite.cases]


def test_csv_and_json_declarations(tmp_path):
    csv_file = tmp_path / "ban_hang.csv"
    csv_file.write_text(
        "bo_test,model,menu,ma,tieu_de,trang_thai,buoc,cach_lam,ket_qua_mong_doi,du_lieu\n"
        "ban_hang,sale.order,sales,BH-01,Tạo báo giá,duyệt,Mở Bán hàng,Chọn Sales,,qty=200;price=120000\n"
        ",,,,,,Lưu báo giá,Bấm lưu,Trạng thái draft,\n", encoding="utf-8")
    suite = load_suite(csv_file)
    case = suite.cases[0]
    assert suite.model == "sale.order" and case.approved and case.data == {"qty": 200, "price": 120000}
    assert [s.title for s in case.steps] == ["Mở Bán hàng", "Lưu báo giá"]
    assert case.expected == ["Trạng thái draft"]

    json_file = tmp_path / "x.json"
    json_file.write_text(json.dumps({"suite": "x", "title": "X", "status": "approved", "cases": [
        {"id": "X-01", "title": "Một", "steps": ["Bước một | làm gì"], "expected": ["ok"]}]}),
        encoding="utf-8")
    assert load_suite(json_file).cases[0].approved  # inherits the suite status


def test_approved_case_without_expected_result_is_refused(tmp_path):
    file = tmp_path / "x.md"
    file.write_text("# X\n- bộ test: x\n## X-01: Một\n- trạng thái: duyệt\n### Các bước\n1. Làm\n",
                    encoding="utf-8")
    with pytest.raises(SpecError, match="kết quả mong đợi"):
        load_suite(file)


def test_unknown_status_is_refused(tmp_path):
    file = tmp_path / "x.md"
    file.write_text("# X\n- bộ test: x\n## X-01: Một\n- trạng thái: chắc là được\n", encoding="utf-8")
    with pytest.raises(SpecError, match="Trạng thái"):
        load_suite(file)


# ------------------------------------------------------------------------- render + checks

def test_generated_file_passes_the_header_rules(tmp_path):
    source = render.assemble(approved_example(), GOOD_CODE)
    file = tmp_path / "test_ai_lien_he.py"
    file.write_text(source, encoding="utf-8")
    script = ROOT / ".claude/skills/odoo-test-case-writer/scripts/check_header.py"
    completed = subprocess.run([sys.executable, str(script), str(file)], capture_output=True, text=True)
    assert completed.returncode == 0, completed.stdout
    assert "from odoo_playwright.testing.support import open_menu" in source
    assert "from playwright.async_api import expect" in source
    assert checks.check_source(source, approved_example()).ok


@pytest.mark.parametrize("snippet, message", [
    ("    try:\n        assert rows\n    except Exception:\n        pass\n", "bỏ qua"),
    ("    try:\n        assert rows\n    except:\n        raise\n", "trần"),
    ("    try:\n        assert rows\n    except AssertionError:\n        await ui.click_save()\n", "nuốt"),
    ("    pytest.skip('later')\n", "pytest.skip"),
    ("    assert True\n", "luôn đúng"),
    ("    await ui.click_delete()\n", "click_delete"),
])
def test_fake_pass_patterns_are_rejected(snippet, message):
    code = GOOD_CODE.replace("    assert len(rows) == 1\n", "    assert len(rows) == 1\n" + snippet)
    result = checks.check_source(render.assemble(approved_example(), code), approved_example(),
                                 discouraged={"click_delete": "dùng RPC"})
    assert any(message in e for e in result.errors), result.errors


def test_test_without_any_assertion_is_rejected():
    code = GOOD_CODE.replace("    assert len(rows) == 1\n", "    print(rows)\n")
    errors = checks.check_source(render.assemble(approved_example(), code), approved_example()).errors
    assert any("test_create_company_contact không có assert" in e for e in errors)


def test_missing_steps_extra_tests_and_wrong_fixtures_are_rejected():
    code = (GOOD_CODE.replace('"Lưu liên hệ"', '"Lưu lại"')
            .replace("(async_odoo_ui, odoo_data, guide):\n    ui = async_odoo_ui",
                     "(guide, async_odoo_ui):\n    ui = async_odoo_ui")
            + "\n\nasync def test_bonus(async_odoo_ui, guide):\n    assert 1 == 1\n")
    errors = checks.check_source(render.assemble(approved_example(), code), approved_example()).errors
    assert any("['Lưu liên hệ']" in e for e in errors)
    assert any("test_bonus" in e for e in errors)
    assert any("guide phải đứng cuối" in e for e in errors)


def test_model_imports_are_hoisted_and_unused_ones_dropped():
    source = render.assemble(approved_example(), "import json\n" + GOOD_CODE)
    head = source.split("KHAI BÁO DỮ LIỆU TEST")[0]
    assert "import json" in head and "import re\n" not in head and "Decimal" not in head


# ------------------------------------------------------------------------- runner

def test_junit_only_counts_real_passes(tmp_path):
    junit = tmp_path / "junit.xml"
    junit.write_text("""<testsuites><testsuite>
      <testcase name="test_a"/>
      <testcase name="test_b"><skipped message="no data"/></testcase>
      <testcase name="test_c"><failure message="AssertionError">trace</failure></testcase>
    </testsuite></testsuites>""", encoding="utf-8")
    outcomes = runner.parse_junit(junit, ["test_a", "test_b", "test_c", "test_d"])
    assert {k: v.outcome for k, v in outcomes.items()} == {
        "test_a": "passed", "test_b": "skipped", "test_c": "failed", "test_d": "missing"}


def test_extract_code_and_json():
    assert extract_code("text\n```python\nx = 1\n```\nmore") == "x = 1"
    assert extract_code("<think>hmm</think>```py\ny = 2\n```") == "y = 2"
    assert extract_json('Here:\n```json\n{"a": 1}\n```') == {"a": 1}


# ------------------------------------------------------------------------- the loop

class FakeClient:
    model = "fake"

    def __init__(self, replies):
        self.replies, self.prompts = list(replies), []

    def chat(self, system, user, json_mode=False):
        self.prompts.append(user)
        return self.replies.pop(0)


def make_repo(tmp_path):
    repo = tmp_path / "repo"
    (repo / "testcases").mkdir(parents=True)
    (repo / "menus").mkdir()
    (repo / "menus" / "contacts.json").write_text('{"app": "Contacts"}', encoding="utf-8")
    declaration = repo / "testcases" / "lien_he.md"
    declaration.write_text(EXAMPLE.read_text(encoding="utf-8"), encoding="utf-8")
    return repo, declaration


def fake_pytest(results):
    calls = []

    def run(repo, test_file, wanted, log_dir, **kwargs):
        calls.append(test_file.read_text(encoding="utf-8"))
        outcome = results.pop(0)
        return runner.RunResult(1, 0.1, "log", {
            name: runner.CaseOutcome(name, outcome.get(name, "passed"), "boom", "Traceback ...")
            for name in wanted})
    return run, calls


CASE1_CODE, CASE2_CODE = GOOD_CODE.split("\n\n\nasync def test_contact_requires_name")
CASE2_CODE = "async def test_contact_requires_name" + CASE2_CODE


def plan_reply(*titles):
    return json.dumps({"steps": [{"title": t, "actions": [{"do": "open_app", "target": "", "value": ""}]}
                                 for t in titles], "doubts": []}, ensure_ascii=False)


PLAN1 = plan_reply("Mở ứng dụng Liên hệ", "Tạo liên hệ công ty", "Lưu liên hệ")
PLAN2 = plan_reply("Mở ứng dụng Liên hệ", "Lưu khi chưa nhập tên")
fence = "```python\n{}\n```".format


def test_build_plans_then_writes_and_fixes_one_case_at_a_time(tmp_path, monkeypatch):
    repo, declaration = make_repo(tmp_path)
    bad = fence("async def test_create_company_contact(async_odoo_ui, guide):\n    pass")
    client = FakeClient([PLAN1, PLAN2, bad, fence(CASE1_CODE), fence(CASE2_CODE), fence(CASE2_CODE)])
    run, calls = fake_pytest([{}, {"test_contact_requires_name": "failed"}, {}, {}])
    monkeypatch.setattr(runner, "run_pytest", run)
    report = orchestrator.build(repo, declaration, client=client, max_attempts=5, python=sys.executable,
                                probe_screen=False, log=lambda _: None)
    assert report.success
    assert [(r.case, r.kind) for r in report.rounds] == [
        ("LH-01", "static"), ("LH-01", "pytest"), ("LH-02", "pytest"), ("LH-02", "pytest")]
    assert len(calls) == 4  # three per-case runs and the final whole-file run
    assert "test_contact_requires_name" not in calls[0]  # case 1 ran before case 2 existed
    assert "Code already in the file" in client.prompts[4] and "async def test_create_company_contact" in client.prompts[4]
    assert "Static checks rejected" in client.prompts[3]
    assert set(report.plans) == {"test_create_company_contact", "test_contact_requires_name"}
    run_dir = Path(report.run_dir)
    assert (run_dir / "LH-01_round_01" / "checks.json").exists() and (run_dir / "plans.json").exists()
    final = (repo / report.test_file).read_text(encoding="utf-8")
    assert final.count("async def test_create_company_contact") == 1 and "async def test_contact_requires_name" in final
    assert render.GENERATED_MARK in final


def test_build_keeps_passing_cases_when_another_runs_out_of_attempts(tmp_path, monkeypatch):
    repo, declaration = make_repo(tmp_path)
    run, _ = fake_pytest([{}, {"test_contact_requires_name": "failed"}, {"test_contact_requires_name": "failed"},
                          {"test_contact_requires_name": "failed"}])
    monkeypatch.setattr(runner, "run_pytest", run)
    client = FakeClient([PLAN1, PLAN2, fence(CASE1_CODE), fence(CASE2_CODE), fence(CASE2_CODE)])
    report = orchestrator.build(repo, declaration, client=client, max_attempts=2, python=sys.executable,
                                probe_screen=False, log=lambda _: None)
    assert not report.success
    assert report.final == {"test_create_company_contact": "passed", "test_contact_requires_name": "failed"}
    assert "1/2 case đạt" in report.stopped_because


def test_plan_names_are_checked_against_screen_and_source():
    case = approved_example().cases[0]
    plan = {"steps": [{"title": "Mở ứng dụng Liên hệ", "actions": [
        {"do": "fill", "target": "is_company"}, {"do": "click", "target": "button[name='action_approve']"},
        {"do": "click", "target": "button[name='schedule_meeting']"}, {"do": "teleport", "target": "x"}]}]}
    issues = orchestrator.check_plan(plan, case, fields={"name", "company_type"}, buttons={"schedule_meeting"},
                                     known_fields={"is_company", "name"}, known_buttons={"create_company"})
    assert any("is_company" in i and "not visible" in i for i in issues)
    assert any("action_approve" in i for i in issues) and not any("schedule_meeting" in i for i in issues)
    assert any("teleport" in i for i in issues) and any("steps missing" in i for i in issues)


def test_build_refuses_without_approved_cases_and_never_overwrites_hand_written_tests(tmp_path):
    repo, declaration = make_repo(tmp_path)
    declaration.write_text(declaration.read_text(encoding="utf-8").replace("trạng thái: duyệt",
                                                                         "trạng thái: nháp"), encoding="utf-8")
    with pytest.raises(SpecError, match="chưa có case nào"):
        orchestrator.build(repo, declaration, client=FakeClient([]), log=lambda _: None)
    declaration.write_text(EXAMPLE.read_text(encoding="utf-8"), encoding="utf-8")
    hand = repo / "tests" / "ai_lien_he" / "test_ai_lien_he.py"
    hand.parent.mkdir(parents=True)
    hand.write_text("def test_mine():\n    assert 1\n", encoding="utf-8")
    with pytest.raises(SpecError, match="không ghi đè"):
        orchestrator.build(repo, declaration, client=FakeClient([]), log=lambda _: None)


def test_draft_writes_every_case_as_draft(tmp_path):
    repo, _ = make_repo(tmp_path)
    brief = repo / "brief.md"
    brief.write_text("Kiểm thử tạo liên hệ", encoding="utf-8")
    reply = json.dumps({"title": "Liên hệ", "model": "res.partner", "menu": "contacts", "cases": [
        {"id": "LH-01", "title": "Tạo liên hệ", "status": "approved", "steps": [
            {"title": "Mở Liên hệ", "how": "Chọn Contacts"}], "expected": ["Lưu được"]}],
        "review_notes": ["Nhãn nút Lưu cần xác nhận"]}, ensure_ascii=False)
    target = orchestrator.draft(repo, brief, suite_name="lien_he_moi", client=FakeClient([reply]),
                                log=lambda _: None)
    suite = load_suite(target)
    assert [c.status for c in suite.cases] == ["draft"]  # the model cannot approve its own case
    assert "Nhãn nút Lưu cần xác nhận" in target.read_text(encoding="utf-8")
    with pytest.raises(SpecError, match="đã có"):
        orchestrator.draft(repo, brief, suite_name="lien_he_moi", client=FakeClient([reply]), log=lambda _: None)


def test_ui_created_record_without_cleanup_token_is_rejected():
    code = GOOD_CODE.replace('data.token + " " + case["name"]', 'case["name"]')
    errors = checks.check_source(render.assemble(approved_example(), code), approved_example()).errors
    assert any("odoo_data.token" in e and "test_create_company_contact" in e for e in errors)
    assert not any("test_contact_requires_name" in e and "token" in e for e in errors)  # negative case


def test_typing_the_bare_declared_name_is_rejected():
    code = GOOD_CODE.replace('await ui.fill_field("name", data.token + " " + case["name"])',
                             'await ui.fill_field("name", case["name"])\n    data.token')
    errors = checks.check_source(render.assemble(approved_example(), code), approved_example()).errors
    assert any("không có token" in e for e in errors), errors


def test_failure_digest_includes_the_page_state(tmp_path):
    from odoo_playwright.ai_testgen import snapshot

    (tmp_path / "test_a.json").write_text(json.dumps({
        "url": "https://odoo/web#model=res.partner", "view": "o_form_view", "breadcrumb": "New",
        "fields": [{"name": "company_type", "widget": "o_field_radio", "label": "",
                    "inputs": ["input:radio value=person", "input:radio value=company"]}],
        "invalid_fields": ["name"], "buttons": ["Save [name=save] .o_form_button_save"]}), encoding="utf-8")
    run = runner.RunResult(1, 1.0, "log", {"test_a": runner.CaseOutcome("test_a", "failed", "Timeout", "trace")},
                           tmp_path)
    digest = runner.failure_digest(run)
    assert "company_type | o_field_radio" in digest and "invalid_fields: ['name']" in digest
    compile(snapshot.CONFTEST, "conftest.py", "exec")


def test_guessing_menu_labels_is_rejected_when_the_suite_names_a_menu():
    code = GOOD_CODE.replace('await open_menu(ui, "contacts")', 'await ui.go_to_menu("Contacts")')
    errors = checks.check_source(render.assemble(approved_example(), code), approved_example()).errors
    assert any("open_app" in e for e in errors)
    source = render.assemble(approved_example(), GOOD_CODE.replace('open_menu(ui, "contacts")', "open_app(ui)"))
    assert "async def open_app(ui):" in source and checks.check_source(source, approved_example()).ok


def test_reading_an_undeclared_case_key_is_rejected():
    code = GOOD_CODE.replace('case["invalid_field"]', 'case["name"]')
    errors = checks.check_source(render.assemble(approved_example(), code), approved_example()).errors
    assert any("không có khóa 'name'" in e for e in errors), errors


def test_unawaited_action_is_rejected():
    code = GOOD_CODE.replace("    await ui.click_create()\n    with", "    ui.page.locator('x').click()\n    with")
    errors = checks.check_source(render.assemble(approved_example(), code), approved_example()).errors
    assert any("thiếu await" in e for e in errors), errors


def fake_knowledge(tmp_path):
    docs = tmp_path / "XB-KNOWLEDGE" / "docs"
    (docs / "master_data" / "models").mkdir(parents=True)
    (docs / "_tech" / "master_data").mkdir(parents=True)
    (docs / "master_data" / "models" / "res_partner.md").write_text(
        "---\ntitle: Liên hệ\nmodel: res.partner\ndo_tin_cay: Code+View\ncap_nhat: 2026-11-26\n---\n# Liên hệ\n"
        "## Hỏi đáp nhanh\nbỏ qua\n## Quy tắc chặn\n| Khi | Thông báo |\n|---|---|\n| Thiếu tên | Contacts require a name |\n"
        "## Các trường\n### Trường lựa chọn\n| Loại | company / person |\n", encoding="utf-8")
    (docs / "_tech" / "master_data" / "res_partner.md").write_text(
        "# Hồ sơ kỹ thuật: `res.partner`\n## Trường\n"
        "| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |\n"
        "|---|---|---|---|---|---|---|---|---|---|---|\n"
        "| Company Type | `company_type` | Selection | Chuẩn Odoo | - | - | - | - | `person`; `company` | base | - |\n"
        "| Complete Name | `complete_name` | Char | Chuẩn | - | - | - | compute `_x` | - | base | - |\n"
        "## Ràng buộc\n| SQL `check_name` | Contacts require a name |\n", encoding="utf-8")
    return docs


def test_knowledge_keeps_test_relevant_sections_only(tmp_path):
    from odoo_playwright.ai_testgen import knowledge

    docs = fake_knowledge(tmp_path)
    root = knowledge.find_root(tmp_path, str(docs.parent))
    found = knowledge.load(root, "res.partner")
    assert found.business_file.name == "res_partner.md" and found.tech_file is not None
    assert "Contacts require a name" in found.business and "bỏ qua" not in found.business
    assert "`company_type`" in found.tech and "complete_name" not in found.tech  # computed fields dropped
    assert "Trường lựa chọn" in found.business
    assert "do_tin_cay Code+View" in found.source_line(root)
    assert knowledge.load(root, "no.such.model").found is False


def test_draft_sends_the_background_and_records_its_source(tmp_path):
    repo, _ = make_repo(tmp_path)
    docs = fake_knowledge(tmp_path)
    brief = repo / "brief.md"
    brief.write_text("Kiểm thử tạo liên hệ", encoding="utf-8")
    reply = json.dumps({"title": "Liên hệ", "cases": [{"id": "LH-01", "title": "Tạo", "steps": ["Mở | x"],
                                                       "expected": ["ok"]}]})
    client = FakeClient([reply])
    target = orchestrator.draft(repo, brief, suite_name="kn", client=client, model="res.partner",
                                knowledge_dir=str(docs.parent), log=lambda _: None)
    assert "Contacts require a name" in client.prompts[0] and "may contain mistakes" in client.prompts[0]
    assert "Tài liệu nền: docs/master_data/models/res_partner.md" in target.read_text(encoding="utf-8")


CHAIN_MD = """# Mua hàng
- bộ test: mua_chuoi
- model: purchase.order
- menu: purchase

## RFQ-01: Lập RFQ
- trạng thái: duyệt
- hàm: test_rfq_01
### Dữ liệu
- qty: 100
### Các bước
1. Lập RFQ | Bấm New
### Kết quả mong đợi
- RFQ ở draft

## XN-01: Xác nhận đơn
- trạng thái: duyệt
- hàm: test_xn_01
- phụ thuộc: RFQ-01
### Các bước
1. Xác nhận đơn | Bấm Confirm
### Kết quả mong đợi
- Đơn ở purchase
### Giả định
- M2: Confirm đi thẳng sang purchase
"""

CHAIN_CODE = '''
async def test_rfq_01(async_odoo_ui, odoo_data, guide):
    ui = async_odoo_ui
    await guide.step(ui, "Lập RFQ", "Bấm New")
    await open_app(ui)
    await guide.shot(ui)
    FLOW["po_id"] = 1
    assert FLOW["po_id"]


async def test_xn_01(async_odoo_ui, odoo_data, guide):
    ui = async_odoo_ui
    assumption("M2", "Confirm đi thẳng sang purchase")
    await guide.step(ui, "Xác nhận đơn", "Bấm Confirm")
    await guide.shot(ui)
    assert FLOW["po_id"] == 1
'''


def test_chained_cases_get_flow_skip_logic_markers_and_assumptions(tmp_path):
    file = tmp_path / "chuoi.md"
    file.write_text(CHAIN_MD, encoding="utf-8")
    suite, _ = orchestrator.approved_view(load_suite(file))
    assert suite.cases[1].depends == ["RFQ-01"] and suite.cases[1].assumptions == [("M2", "Confirm đi thẳng sang purchase")]
    source = render.assemble(suite, CHAIN_CODE)
    assert "DEPENDS = {'test_xn_01': ['test_rfq_01']}" in source and "def _ai_chain(request):" in source
    assert "@pytest.mark.case('XN-01')\n@pytest.mark.assumption('M2')\nasync def test_xn_01(" in source
    assert checks.check_source(source, suite).ok, checks.check_source(source, suite).errors
    # the round trip keeps dependencies and assumptions
    again = tmp_path / "again.md"
    again.write_text(to_markdown(load_suite(file)), encoding="utf-8")
    assert load_suite(again).cases[1].assumptions == [("M2", "Confirm đi thẳng sang purchase")]
    # wrong order and a silent assumption are rejected
    swapped = CHAIN_CODE.split("\n\n\nasync def test_xn_01")
    reordered = "async def test_xn_01" + swapped[1] + "\n\n" + swapped[0]
    errors = checks.check_source(render.assemble(suite, reordered.replace('    assumption("M2", "Confirm đi thẳng sang purchase")\n', "")), suite).errors
    assert any("thứ tự" in e for e in errors) and any("giả định ['M2']" in e for e in errors)


def test_dependency_on_a_draft_or_later_case_is_refused(tmp_path):
    file = tmp_path / "x.md"
    file.write_text(CHAIN_MD.replace("- trạng thái: duyệt\n- hàm: test_rfq_01", "- trạng thái: nháp\n- hàm: test_rfq_01"),
                    encoding="utf-8")
    with pytest.raises(SpecError, match="còn nháp"):
        load_suite(file)


def test_guide_steps_use_the_approved_how_and_take_screenshots():
    source = render.assemble(approved_example(), GOOD_CODE)
    assert "'LH-01: Tạo liên hệ công ty. Tạo một liên hệ" in source  # docstring from the case
    code = GOOD_CODE.replace("Bấm biểu tượng lưu cạnh tên liên hệ.", "Bấm lưu.").replace(
        "    await guide.shot(ui)\n    await ui.click_create()", "    await ui.click_create()")
    errors = checks.check_source(render.assemble(approved_example(), code), approved_example()).errors
    assert any("phải dùng đúng chữ cách làm" in e for e in errors)
    assert any("test_contact_requires_name: chưa gọi await guide.shot" in e for e in errors), errors


def test_model_copies_of_scaffold_helpers_are_dropped():
    code = "async def open_app(ui):\n    await ui.go_to_app('Contacts')\n\nFLOW = {}\n" + GOOD_CODE
    source = render.assemble(approved_example(), code)
    assert source.count("async def open_app(ui):") == 1 and "go_to_app('Contacts')" not in source
    assert checks.check_source(source, approved_example()).ok


def test_plan_actions_map_to_framework_calls_and_bad_imports_are_caught(tmp_path):
    text = orchestrator.plan_text({"steps": [{"title": "Lưu", "actions": [
        {"do": "save"}, {"do": "click", "target": "button[name='button_confirm']"},
        {"do": "choose_radio", "target": "company_type", "value": "Company"}]}]})
    assert "-> await ui.click_save()" in text
    assert "button[name='button_confirm']:visible" in text and 'get_by_text(\'Company\', exact=True)' in text
    errors = checks.check_imports("from odoo_playwright.testing.support import open_menu, open_app\n", ROOT)
    assert errors and "open_app" in errors[0] and "open_menu" not in errors[0]
    source = render.assemble(approved_example(), "from odoo_playwright.testing.po_completion import open_app\n" + GOOD_CODE)
    assert "import open_app" not in source


def test_unknown_new_and_save_clicks_become_framework_actions():
    plan = {"steps": [{"title": "x", "actions": [{"do": "click", "target": "button[name='action_control_panel_new']"},
                                                 {"do": "click", "target": "button[name='New']"},
                                                 {"do": "click", "target": "Save"},
                                                 {"do": "click", "target": "button[name='button_confirm']"}]}]}
    out = orchestrator.normalize_plan(plan, buttons=set(), known_buttons={"button_confirm"})
    assert [a["do"] for a in out["steps"][0]["actions"]] == ["create", "create", "save", "click"]
