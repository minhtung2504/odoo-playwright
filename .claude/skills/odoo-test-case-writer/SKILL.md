---
name: odoo-test-case-writer
description: "Viết scenario và test case Playwright cho một chứng từ Odoo 17 Xboss (job.costing, sale.order, purchase.order...) từ tài liệu hướng dẫn sử dụng trong XB-KNOWLEDGE/docs, kiểm chứng trên màn hình thật bằng Claude in Chrome, rồi sinh file tests/<flow>/test_<flow>.py có phần KHAI BÁO DỮ LIỆU TEST ở đầu file giống hệt tests/scm_e2e/test_scm_e2e.py. Dùng khi người dùng nói: viết test case, viết scenario, viết kịch bản kiểm thử, chuẩn bị test cho <chứng từ>, đọc tài liệu để ra test, tạo file test mới, test Job Costing / Dự toán chi phí - PAKD."
---

# odoo-test-case-writer: Từ tài liệu hướng dẫn đến test case Playwright

Skill gồm 4 bước, làm theo đúng thứ tự. Không bỏ bước 2 (kiểm chứng trên Chrome): tài liệu trong
`XB-KNOWLEDGE/docs` do máy sinh từ mã nguồn, có chỗ sai hoặc mâu thuẫn, và không có tên kỹ thuật
của trường.

| Bước | Đầu vào | Đầu ra | Tài liệu chi tiết |
|---|---|---|---|
| 1. Đọc tài liệu | `XB-KNOWLEDGE/docs/<lĩnh vực>/models/<model>.md` | Danh sách ý kiểm thử thô | [references/doc-to-scenario.md](references/doc-to-scenario.md) |
| 2. Kiểm chứng trên Chrome | Odoo đang đăng nhập trong Chrome | Bảng tên kỹ thuật, trạng thái, nút, menu, dữ liệu sẵn có | [references/chrome-discovery.md](references/chrome-discovery.md) |
| 3. Viết scenario | Kết quả bước 1 + 2 | `tests/<flow>/scenarios.md` để người dùng duyệt | [references/scenario-template.md](references/scenario-template.md) |
| 4. Viết test | Scenario đã duyệt | `tests/<flow>/test_<flow>.py` | [references/header-rules.md](references/header-rules.md) |

Ví dụ đã làm sẵn cho Job Costing: [examples/job_costing_scenarios.md](examples/job_costing_scenarios.md).

## Bước 1: Đọc tài liệu hướng dẫn

1. Tìm file tài liệu theo model: `grep -rl "^model: <model>" XB-KNOWLEDGE/docs`.
2. Đọc phần frontmatter (`model`, `do_tin_cay`, `cap_nhat`) và toàn bộ các mục. Mỗi mục sinh ra một
   loại test case khác nhau; bảng ánh xạ ở `references/doc-to-scenario.md`.
3. Ghi lại mọi chỗ có `[?]`, chỗ hai mục nói ngược nhau, hoặc chỗ nghe không hợp lý về nghiệp vụ.
   Đó là các điểm phải xác minh ở bước 2; không đưa vào assert khi chưa xác minh.

## Bước 2: Kiểm chứng trên màn hình thật bằng Chrome

1. Nạp skill `anthropic-skills:chrome-browser` trước lần dùng Chrome đầu tiên trong phiên.
2. Làm việc trong một tab mới; hỏi người dùng URL Odoo nếu chưa có tab nào đăng nhập.
3. **Chỉ đọc.** Không bấm Lưu, Confirm, Approve, Cancel, Xóa trên dữ liệu thật. Chỉ mở form mới
   rồi Discard nếu cần xem ô bắt buộc. Gọi RPC chỉ dùng các method đọc: `fields_get`, `get_views`,
   `search_read`, `search_count`, `read`, `check_access_rights`.
4. Thu thập theo checklist trong `references/chrome-discovery.md`: đường dẫn menu, tên kỹ thuật trường,
   giá trị kỹ thuật của selection/state, ô bắt buộc, điều kiện hiện nút, thông báo lỗi, dữ liệu
   master đã có sẵn.
5. Ghi kết quả vào mục "Kết quả kiểm chứng" của `scenarios.md`, kèm cột "Tài liệu nói / Thực tế".

Không có Chrome (chưa cài extension, tab chưa đăng nhập): nói rõ với người dùng, vẫn viết
`scenarios.md` nhưng đánh dấu mọi tên kỹ thuật là `<xác minh>` và dừng trước bước 4.

## Bước 3: Viết scenario

Tạo `tests/<flow>/scenarios.md` theo `references/scenario-template.md`. Mỗi test case có mã
(`JC-01`...), tên hàm test, mục tài liệu làm nguồn, tiền điều kiện, các bước, kết quả mong đợi có
số liệu tính tay. Đưa cho người dùng duyệt trước khi viết code; người dùng có thể bỏ, thêm hoặc sửa
test case.

## Bước 4: Viết file test

1. Tạo `tests/<flow>/__init__.py` (rỗng) và `tests/<flow>/test_<flow>.py`.
2. Nếu app chưa có trong `menus/`, thêm `menus/<app>.json` theo đường dẫn menu đã xác minh.
3. Phần đầu file bắt buộc theo đúng `references/header-rules.md` (docstring, launcher, imports,
   khối KHAI BÁO DỮ LIỆU TEST với 3 mục, banner HẾT PHẦN KHAI BÁO).
4. Code bên dưới tái dùng helper của `odoo_playwright.testing.support` (`open_menu`, `OdooData`,
   `unambiguous_record`, `displayed_amounts`...) và `GuideBook/GuideSpec`; tham khảo
   `tests/scm_e2e/test_scm_e2e.py`.
5. Kiểm tra trước khi giao:
   ```bash
   ruff check tests/<flow>
   pytest tests/<flow> --collect-only -q          # thu thập được, không lỗi import
   python .claude/skills/odoo-test-case-writer/scripts/check_header.py tests/<flow>/test_<flow>.py
   ```
   Chạy live (`pytest tests/<flow> --odoo-live`) chỉ khi người dùng đồng ý và `.env` trỏ vào database test.

## Nguyên tắc chung

- Không bịa tên trường, giá trị state hay thông báo lỗi. Chưa xác minh được thì để `<xác minh>`
  trong `scenarios.md` và không viết assert cho nó.
- **Không bịa master data.** Không viết tên nhà cung cấp, khách hàng, sản phẩm, thuế... tự nghĩ ra
  (kiểu `"AUTO-Công ty TNHH ..."`) rồi chờ bản ghi đó có trong DB. Trước khi viết test, kết nối
  XML-RPC tới DB test và xem có bản ghi thật nào thỏa điều kiện nghiệp vụ của case:
  `python -m odoo_playwright.testing.master_data` (luồng mua hàng), hoặc `OdooRPC().search_read(...)`
  trong `src/odoo_playwright/testing/master_data.py` cho loại khác. Mẫu kết nối gốc:
  `odoo-replication/replication/helpers.py::connect_odoo`.
- Lúc chạy, test tự dò lại bản ghi qua hàm `find_*`/`resolve_*` trong `master_data.py` (fixture
  `scope="session"`), không chép cứng tên vừa tìm được vào file test. Ghim một bản ghi cụ thể
  bằng biến `ODOO_TEST_*` trong `common.env`; bản ghi ghim vẫn được kiểm tra đủ điều kiện.
  Điều kiện chọn: active, đúng loại/cấu hình case cần, ưu tiên bản ghi đã dùng trong chứng từ thật,
  tên duy nhất và `ilike` không quá 7 kết quả (để chọn được trong dropdown). Không tìm được thì
  raise `MasterDataError` nêu điều kiện đã lọc, không tự tạo bù. Không còn file mẫu nào trong repo
  minh hoạ fixture `master` này (file trước đây đã bị xoá); đọc thẳng `find_*`/`resolve_*` và
  `PurchaseMasterData` trong `src/odoo_playwright/testing/master_data.py` để viết fixture tương tự.
- **Chỉ tạo mới khi case cần**: case kiểm tra chính việc tạo/sửa master data đó, hoặc cần một cấu
  hình không có sẵn và không được làm bẩn bản ghi dùng chung (ví dụ sản phẩm không thuế, user chỉ
  đọc). Khi đó tạo bằng `OdooData.create` (tiền tố `PWTEST-` qua `data.token`, tự dọn sau khi chạy)
  — không còn file mẫu nào trong repo cho biến thể này (file trước đây minh hoạ đã bị xoá); xem
  `OdooData.create`/`OdooData.register` trong `src/odoo_playwright/testing/support.py`, và ghi lý
  do trong chú thích mục MASTER DATA.
- Kênh XML-RPC chỉ đọc (`search_read`, `search_count`, `read`); thao tác nghiệp vụ đi qua giao diện.
- **Đăng nhập một lần cho cả file.** Không dùng `async_odoo_ui` của plugin (mỗi test mở trình
  duyệt mới và đăng nhập lại). Khai báo `session_ui` (`@pytest_asyncio.fixture(scope="module",
  loop_scope="module")`: mở trình duyệt, đăng nhập một lần) và `ui` cấp hàm dùng lại phiên đó (gán
  `results_dir`, chụp `page-0.png` khi lỗi, đóng hộp thoại và Discard form dở sau mỗi test); thêm
  `pytest.mark.asyncio(loop_scope="module")` vào `pytestmark` và `loop_scope="module"` cho fixture
  async `guide`. Chép nguyên mẫu từ `tests/scm_e2e/test_scm_e2e.py`. Chỉ case cần **user
  khác** (phân quyền, người duyệt) mới mở context riêng và đăng nhập user đó, rồi đóng context
  ngay trong case.
- Một test case trong `scenarios.md` = một hàm test = một khóa trong `CASE_DATA`, `CASES`, `FLOWS`.
