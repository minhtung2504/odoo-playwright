# PMS: Cập nhập menu Progress Report (IMPROVE 14874)

- **Nguồn:** `tests/Sprint 45-46_2026/[HIGH][IMPROVE - 14874] PMS_ Cập nhập menu Progress Report.xlsx`, sheet `Test case`, 5 case.
- **Dùng với:** skill `odoo-automation-test`. Mỗi mục `## TCxx` bên dưới là đầu vào cho Bước 0 của skill.
- **Gợi ý tên bộ test:** `bo_test = pms_progress_report_menu`, file `tests/pms_progress_report_menu/test_pms_progress_report_menu.py`.
  (Không ghi đè `tests/pms_progress_report/`, thư mục đó là bản do `ai_testgen` sinh ra.)
- **Môi trường:** chỉ chạy trên database test trong `.env`. Excel ghi cả 5 case "Đạt" ngày 22/11/2026, kết quả thực tế trùng với kết quả mong đợi.
- **Loại:** cả 5 case là **A (cấu trúc UI, chỉ đọc)**. Không tạo, sửa hay xóa dữ liệu.

## Phạm vi chung (CẦN THĂM DÒ một lần, dùng cho cả 5 case)

| Mục | Ghi trong Excel | Gợi ý có sẵn trong repo | Cần xác minh |
|---|---|---|---|
| Menu | Xây Lắp > Báo cáo Sản lượng (Progress Report) | `menus/xay_lap.json`: app `Xây lắp`, submenu `progress_report` = `Báo Cáo Sản Lượng/Báo Cáo Sản Lượng AB` | Excel không nói AB hay BB'. Thăm dò xem nhóm mặc định áp dụng cho AB, BB' hay cả hai |
| Model | — | `project.progress.report` (ghi trong `testcases/pms_progress_report.md`) | CẦN THĂM DÒ: `res_model` của action |
| Nhóm mặc định | Tháng (Ngày bắt đầu) > Dự án > Hợp đồng | — | CẦN THĂM DÒ: `context` của action (`group_by` / `search_default_*`), tên field Ngày bắt đầu, Dự án, Hợp đồng; nhãn facet trên thanh tìm kiếm |
| Selector nhóm | — | — | Odoo 17: dòng nhóm `tr.o_group_header`, facet `.o_searchview_facet`. Kiểm khớp đúng phần tử trước khi dùng |
| Tài khoản | "Tài khoản có quyền xem Báo cáo sản lượng" | Đăng nhập theo `.env` | Kiểm user `.env` có quyền đọc model |

**Dữ liệu có sẵn cần có trên DB test** (tìm bằng RPC chỉ đọc, không tạo mới):
- Báo cáo thuộc ≥ 2 tháng, ≥ 2 dự án, ≥ 2 hợp đồng (TC01, TC02).
- Một hợp đồng có ≥ 2 đợt báo cáo (TC02).
- Một báo cáo có Ngày bắt đầu và Ngày kết thúc khác tháng (TC03).

Thiếu dữ liệu thì `assert` đỏ, nêu điều kiện còn thiếu. Không tự tạo bù: bản AI trước tạo `project.progress.report` với field đoán (`progress_type: "Customer"`).

## Bảng tổng hợp

| Mã | Hàm test gợi ý | Loại | Tạo/sửa dữ liệu | Thứ tự làm |
|---|---|---|---|---|
| TC01 | `test_tc01_nhom_mac_dinh_khi_mo_menu` | A | Không | 1 |
| TC02 | `test_tc02_bao_cao_nam_dung_nhom` | A (+ đối chiếu RPC) | Không | 2 |
| TC03 | `test_tc03_nhom_thang_theo_ngay_bat_dau` | A (+ RPC) | Không | 3 |
| TC04 | `test_tc04_bo_nhom_va_vao_lai_menu` | A | Không | 4 |
| TC05 | `test_tc05_mo_form_va_quay_lai_giu_nhom` | A | Không | 5 |

---

## TC01: Vừa mở menu, danh sách tự nhóm Tháng > Dự án > Hợp đồng

- **Nhóm yêu cầu:** Yêu cầu 1: Bộ lọc mặc định (nhóm Tháng > Dự án > Hợp đồng)
- **Tiền điều kiện:**
  - Tài khoản có quyền xem Báo cáo sản lượng
  - Có báo cáo thuộc nhiều tháng, nhiều dự án, nhiều hợp đồng
- **Các bước:**
  1. Đăng nhập, vào menu Xây Lắp > Báo cáo Sản lượng (Progress Report)
  2. Quan sát danh sách và thanh tìm kiếm khi vừa mở, không thao tác thêm
- **Kết quả mong đợi (mỗi dòng một assert):**
  - [ ] Danh sách tự nhóm 3 cấp theo thứ tự: Tháng (Ngày bắt đầu) > Dự án > Hợp đồng
  - [ ] Thanh tìm kiếm hiển thị sẵn các tiêu chí nhóm mặc định
  - [ ] Không cần chọn thủ công
- **Gợi ý kiểm:**
  - UI: đọc facet group-by trên thanh tìm kiếm, assert đúng thứ tự 3 nhãn.
  - UI: dòng `o_group_header` cấp 1 là tháng; mở 1 nhóm thì cấp 2 là dự án, mở tiếp thì cấp 3 là hợp đồng.
  - "Không cần chọn thủ công" nghĩa là test không bấm gì giữa bước mở menu và bước assert.
- **Dữ liệu tạo ra:** không.

## TC02: Mỗi báo cáo nằm đúng nhóm, số đếm nhóm đúng

- **Nhóm yêu cầu:** Yêu cầu 1
- **Tiền điều kiện:**
  - Tài khoản có quyền xem Báo cáo sản lượng
  - Một hợp đồng có nhiều đợt báo cáo
- **Các bước:**
  1. Vào menu Xây Lắp > Báo cáo Sản lượng (Progress Report)
  2. Mở lần lượt nhóm Tháng > Dự án > Hợp đồng
  3. Đối chiếu các Báo cáo sản lượng trong nhóm với thông tin trên từng báo cáo
- **Kết quả mong đợi:**
  - [ ] Cấp cuối cùng là danh sách Báo cáo sản lượng
  - [ ] Mỗi báo cáo nằm đúng nhóm Dự án và Hợp đồng của nó
  - [ ] Số đếm trên mỗi nhóm bằng số báo cáo bên trong
  - [ ] Không báo cáo nào bị thiếu hoặc lặp giữa các nhóm
- **Gợi ý kiểm:**
  - Chọn qua RPC một hợp đồng có ≥ 2 báo cáo; mở đúng nhánh Tháng > Dự án > Hợp đồng của nó trên UI.
  - So số trong ngoặc của từng nhóm với `read_group` (cùng domain và group-by của action).
  - Các báo cáo ở cấp cuối: so tên/ID với `search_read` theo dự án và hợp đồng.
  - "Không thiếu, không lặp": tổng số đếm các nhóm cấp 1 = `search_count` của domain action.
- **Ghi chú:** không mở hết mọi nhóm trên UI (chậm). Mở 1 nhánh trên UI, kiểm toàn bộ bằng RPC.

## TC03: Báo cáo vắt 2 tháng xếp theo tháng của Ngày bắt đầu

- **Nhóm yêu cầu:** Yêu cầu 1
- **Tiền điều kiện:**
  - Tài khoản có quyền xem Báo cáo sản lượng
  - Có báo cáo có Ngày bắt đầu và Ngày kết thúc thuộc 2 tháng khác nhau
- **Các bước:**
  1. Vào menu Xây Lắp > Báo cáo Sản lượng (Progress Report)
  2. Chọn báo cáo có Ngày bắt đầu và Ngày kết thúc (hoặc ngày tạo) khác tháng nhau
  3. Xem báo cáo đó nằm ở nhóm tháng nào
- **Kết quả mong đợi:**
  - [ ] Báo cáo được xếp vào nhóm tháng của Ngày bắt đầu
  - [ ] Không xếp theo Ngày kết thúc hay ngày tạo
- **Gợi ý kiểm:**
  - RPC: tìm báo cáo có tháng(Ngày bắt đầu) ≠ tháng(Ngày kết thúc). Tên field ngày: CẦN THĂM DÒ.
  - UI: mở nhóm tháng của Ngày bắt đầu > dự án > hợp đồng, assert báo cáo có trong đó.
  - Assert ngược: nhóm tháng của Ngày kết thúc (nếu có trên UI) không chứa báo cáo đó.
  - Nhãn tháng phụ thuộc ngôn ngữ UI (vd "tháng 11 2026"). Lấy nhãn thật khi thăm dò, không ghi cứng "January".
- **Dữ liệu tạo ra:** không. Không có bản ghi phù hợp thì assert đỏ với thông báo rõ.

## TC04: Bỏ nhóm mặc định được, vào lại menu thì nhóm trở lại

- **Nhóm yêu cầu:** Yêu cầu 1
- **Tiền điều kiện:** Tài khoản có quyền xem Báo cáo sản lượng
- **Các bước:**
  1. Vào menu Xây Lắp > Báo cáo Sản lượng (Progress Report)
  2. Bỏ nhóm mặc định, thử tìm kiếm / lọc / nhóm theo tiêu chí khác
  3. Thoát ra rồi vào lại menu (hoặc tải lại trang)
- **Kết quả mong đợi:**
  - [ ] Người dùng bỏ được nhóm mặc định
  - [ ] Tìm kiếm và lọc khác vẫn hoạt động bình thường
  - [ ] Khi vào lại menu, danh sách trở về nhóm mặc định Tháng (Ngày bắt đầu) > Dự án > Hợp đồng
- **Gợi ý kiểm:**
  - Bấm xóa facet group-by, assert không còn `o_group_header` và có dòng dữ liệu phẳng.
  - Tìm theo tên một báo cáo có thật (lấy qua RPC), assert số dòng = kết quả `search_count` tương ứng. Không gõ giá trị giả như "Test".
  - Thử thêm 1 nhóm khác (vd Trạng thái, nhãn: CẦN THĂM DÒ), assert nhóm mới xuất hiện.
  - Vào lại menu qua `open_menu`, assert lại 3 facet như TC01.

## TC05: Mở form từ danh sách đã nhóm, quay lại vẫn giữ nhóm

- **Nhóm yêu cầu:** Yêu cầu 1
- **Tiền điều kiện:** Tài khoản có quyền xem Báo cáo sản lượng
- **Các bước:**
  1. Vào menu Xây Lắp > Báo cáo Sản lượng (Progress Report) với nhóm mặc định
  2. Mở 1 báo cáo từ danh sách đã nhóm
  3. Quay lại danh sách bằng breadcrumb
- **Kết quả mong đợi:**
  - [ ] Mở được form báo cáo từ danh sách đã nhóm
  - [ ] Khi quay lại, danh sách vẫn giữ nhóm mặc định
  - [ ] Không phát sinh lỗi
- **Gợi ý kiểm:**
  - Mở nhóm cấp 1 > 2 > 3, bấm dòng báo cáo đầu tiên, assert `.o_form_view` hiện và tên trên form khớp dòng đã bấm.
  - Bấm breadcrumb đầu (nhãn: CẦN THĂM DÒ), assert lại 3 facet nhóm mặc định.
  - "Không lỗi": không có `.o_error_dialog` / notification lỗi trong suốt case.
