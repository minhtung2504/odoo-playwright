# Scenario kiểm thử: PMS: Cập nhập menu Progress Report (project.progress.report)

- Khai báo nguồn: testcases/pms_progress_report.md
- File test: tests/pms_progress_report/test_pms_progress_report.py
- Trạng thái: Đã duyệt bởi tester (chỉ các case có 'trạng thái: duyệt' trong khai báo)
- Sinh bởi: odoo_playwright.ai_testgen

## 3. Danh sách test case

| Mã | Hàm test | Tiêu đề | Loại |
|---|---|---|---|
| TC01 | `test_tc01_dang_nhap_vao_menu_xay_lap_bao_cao_san_luong_progress_report` | Đăng nhập, vào menu Xây Lắp > Báo cáo Sản lượng (Progress Report) | Luồng chính |
| TC02 | `test_tc02_vao_menu_xay_lap_bao_cao_san_luong_progress_report` | Vào menu Xây Lắp > Báo cáo Sản lượng (Progress Report) | Luồng chính |
| TC03 | `test_tc03_vao_menu_xay_lap_bao_cao_san_luong_progress_report` | Vào menu Xây Lắp > Báo cáo Sản lượng (Progress Report) | Luồng chính |
| TC04 | `test_tc04_vao_menu_xay_lap_bao_cao_san_luong_progress_report` | Vào menu Xây Lắp > Báo cáo Sản lượng (Progress Report) | Luồng chính |
| TC05 | `test_tc05_vao_menu_xay_lap_bao_cao_san_luong_progress_report_voi_nhom` | Vào menu Xây Lắp > Báo cáo Sản lượng (Progress Report) với nhóm mặc định | Luồng chính |

## 4. Chi tiết từng test case

### TC01 — Đăng nhập, vào menu Xây Lắp > Báo cáo Sản lượng (Progress Report) (`test_tc01_dang_nhap_vao_menu_xay_lap_bao_cao_san_luong_progress_report`)

- Kịch bản: Nhóm: Yêu Cầu 1: Bộ lọc mặc định (nhóm Tháng > Dự án > Hợp đồng).
- Tiền điều kiện: Tài khoản có quyền xem Báo cáo sản lượng; Có báo cáo thuộc nhiều tháng, nhiều dự án, nhiều hợp đồng
- Dữ liệu: -
- Các bước (trùng tiêu đề trong FLOWS):
  1. Đăng nhập, vào menu Xây Lắp > Báo cáo Sản lượng (Progress Report) — Đăng nhập, vào menu Xây Lắp > Báo cáo Sản lượng (Progress Report)
  2. Quan sát danh sách và thanh tìm kiếm khi vừa mở, không thao tác thêm — Quan sát danh sách và thanh tìm kiếm khi vừa mở, không thao tác thêm
- Kết quả mong đợi:
  - Danh sách tự nhóm 3 cấp theo thứ tự: Tháng (Ngày bắt đầu) > Dự án > Hợp đồng
  - Thanh tìm kiếm hiển thị sẵn các tiêu chí nhóm mặc định
  - Không cần chọn thủ công

### TC02 — Vào menu Xây Lắp > Báo cáo Sản lượng (Progress Report) (`test_tc02_vao_menu_xay_lap_bao_cao_san_luong_progress_report`)

- Kịch bản: Nhóm: Yêu Cầu 1: Bộ lọc mặc định (nhóm Tháng > Dự án > Hợp đồng).
- Tiền điều kiện: Tài khoản có quyền xem Báo cáo sản lượng; Một hợp đồng có nhiều đợt báo cáo
- Dữ liệu: -
- Các bước (trùng tiêu đề trong FLOWS):
  1. Vào menu Xây Lắp > Báo cáo Sản lượng (Progress Report) — Vào menu Xây Lắp > Báo cáo Sản lượng (Progress Report)
  2. Mở lần lượt nhóm Tháng > Dự án > Hợp đồng — Mở lần lượt nhóm Tháng > Dự án > Hợp đồng
  3. Đối chiếu các Báo cáo sản lượng trong nhóm với thông tin trên từng bá… — Đối chiếu các Báo cáo sản lượng trong nhóm với thông tin trên từng báo cáo
- Kết quả mong đợi:
  - Cấp cuối cùng là danh sách Báo cáo sản lượng
  - Mỗi báo cáo nằm đúng nhóm Dự án và Hợp đồng của nó
  - Số đếm trên mỗi nhóm bằng số báo cáo bên trong
  - Không báo cáo nào bị thiếu hoặc lặp giữa các nhóm

### TC03 — Vào menu Xây Lắp > Báo cáo Sản lượng (Progress Report) (`test_tc03_vao_menu_xay_lap_bao_cao_san_luong_progress_report`)

- Kịch bản: Nhóm: Yêu Cầu 1: Bộ lọc mặc định (nhóm Tháng > Dự án > Hợp đồng).
- Tiền điều kiện: Tài khoản có quyền xem Báo cáo sản lượng; Có báo cáo có Ngày bắt đầu và Ngày kết thúc thuộc 2 tháng khác nhau
- Dữ liệu: -
- Các bước (trùng tiêu đề trong FLOWS):
  1. Vào menu Xây Lắp > Báo cáo Sản lượng (Progress Report) — Vào menu Xây Lắp > Báo cáo Sản lượng (Progress Report)
  2. Chọn báo cáo có Ngày bắt đầu và Ngày kết thúc (hoặc ngày tạo) khác th… — Chọn báo cáo có Ngày bắt đầu và Ngày kết thúc (hoặc ngày tạo) khác tháng nhau
  3. Xem báo cáo đó nằm ở nhóm tháng nào — Xem báo cáo đó nằm ở nhóm tháng nào
- Kết quả mong đợi:
  - Báo cáo được xếp vào nhóm tháng của Ngày bắt đầu
  - Không xếp theo Ngày kết thúc hay ngày tạo

### TC04 — Vào menu Xây Lắp > Báo cáo Sản lượng (Progress Report) (`test_tc04_vao_menu_xay_lap_bao_cao_san_luong_progress_report`)

- Kịch bản: Nhóm: Yêu Cầu 1: Bộ lọc mặc định (nhóm Tháng > Dự án > Hợp đồng).
- Tiền điều kiện: Tài khoản có quyền xem Báo cáo sản lượng
- Dữ liệu: -
- Các bước (trùng tiêu đề trong FLOWS):
  1. Vào menu Xây Lắp > Báo cáo Sản lượng (Progress Report) — Vào menu Xây Lắp > Báo cáo Sản lượng (Progress Report)
  2. Bỏ nhóm mặc định, thử tìm kiếm / lọc / nhóm theo tiêu chí khác — Bỏ nhóm mặc định, thử tìm kiếm / lọc / nhóm theo tiêu chí khác
  3. Thoát ra rồi vào lại menu (hoặc tải lại trang) — Thoát ra rồi vào lại menu (hoặc tải lại trang)
- Kết quả mong đợi:
  - Người dùng bỏ được nhóm mặc định, tìm kiếm và lọc khác vẫn hoạt động bình thường
  - Khi vào lại menu, danh sách trở về nhóm mặc định Tháng (Ngày bắt đầu) > Dự án > Hợp đồng

### TC05 — Vào menu Xây Lắp > Báo cáo Sản lượng (Progress Report) với nhóm mặc định (`test_tc05_vao_menu_xay_lap_bao_cao_san_luong_progress_report_voi_nhom`)

- Kịch bản: Nhóm: Yêu Cầu 1: Bộ lọc mặc định (nhóm Tháng > Dự án > Hợp đồng).
- Tiền điều kiện: Tài khoản có quyền xem Báo cáo sản lượng
- Dữ liệu: -
- Các bước (trùng tiêu đề trong FLOWS):
  1. Vào menu Xây Lắp > Báo cáo Sản lượng (Progress Report) với nhóm mặc đ… — Vào menu Xây Lắp > Báo cáo Sản lượng (Progress Report) với nhóm mặc định
  2. Mở 1 báo cáo từ danh sách đã nhóm — Mở 1 báo cáo từ danh sách đã nhóm
  3. Quay lại danh sách bằng breadcrumb — Quay lại danh sách bằng breadcrumb
- Kết quả mong đợi:
  - Mở được form báo cáo từ danh sách đã nhóm
  - Khi quay lại, danh sách vẫn giữ nhóm mặc định
  - Không phát sinh lỗi
