# PMS: Cập nhập menu Progress Report

<!-- Tester duyệt từng case: sửa nội dung nếu cần, rồi đổi 'trạng thái: nháp' thành
     'trạng thái: duyệt'. Generator chỉ viết code cho case đã duyệt. -->

- bộ test: pms_progress_report
- model: project.progress.report
- menu: xay_lap
- nghiệp vụ: PMS: Cập nhập menu Progress Report
- ghi chú: Nguồn: [HIGH][IMPROVE - 14874] PMS_ Cập nhập menu Progress Report.xlsx (sheet Test case), 5 case.

## TC01: Đăng nhập, vào menu Xây Lắp > Báo cáo Sản lượng (Progress Report)

- trạng thái: duyệt
- hàm: test_tc01_dang_nhap_vao_menu_xay_lap_bao_cao_san_luong_progress_report
- mô tả: Nhóm: Yêu Cầu 1: Bộ lọc mặc định (nhóm Tháng > Dự án > Hợp đồng). 
- tiền điều kiện: Tài khoản có quyền xem Báo cáo sản lượng; Có báo cáo thuộc nhiều tháng, nhiều dự án, nhiều hợp đồng
- loại: dương

### Các bước

1. Đăng nhập, vào menu Xây Lắp > Báo cáo Sản lượng (Progress Report) | Đăng nhập, vào menu Xây Lắp > Báo cáo Sản lượng (Progress Report)
2. Quan sát danh sách và thanh tìm kiếm khi vừa mở, không thao tác thêm | Quan sát danh sách và thanh tìm kiếm khi vừa mở, không thao tác thêm

### Kết quả mong đợi

- Danh sách tự nhóm 3 cấp theo thứ tự: Tháng (Ngày bắt đầu) > Dự án > Hợp đồng
- Thanh tìm kiếm hiển thị sẵn các tiêu chí nhóm mặc định
- Không cần chọn thủ công

## TC02: Vào menu Xây Lắp > Báo cáo Sản lượng (Progress Report)

- trạng thái: duyệt
- hàm: test_tc02_vao_menu_xay_lap_bao_cao_san_luong_progress_report
- mô tả: Nhóm: Yêu Cầu 1: Bộ lọc mặc định (nhóm Tháng > Dự án > Hợp đồng). 
- tiền điều kiện: Tài khoản có quyền xem Báo cáo sản lượng; Một hợp đồng có nhiều đợt báo cáo
- loại: dương

### Các bước

1. Vào menu Xây Lắp > Báo cáo Sản lượng (Progress Report) | Vào menu Xây Lắp > Báo cáo Sản lượng (Progress Report)
2. Mở lần lượt nhóm Tháng > Dự án > Hợp đồng | Mở lần lượt nhóm Tháng > Dự án > Hợp đồng
3. Đối chiếu các Báo cáo sản lượng trong nhóm với thông tin trên từng bá… | Đối chiếu các Báo cáo sản lượng trong nhóm với thông tin trên từng báo cáo

### Kết quả mong đợi

- Cấp cuối cùng là danh sách Báo cáo sản lượng
- Mỗi báo cáo nằm đúng nhóm Dự án và Hợp đồng của nó
- Số đếm trên mỗi nhóm bằng số báo cáo bên trong
- Không báo cáo nào bị thiếu hoặc lặp giữa các nhóm

## TC03: Vào menu Xây Lắp > Báo cáo Sản lượng (Progress Report)

- trạng thái: duyệt
- hàm: test_tc03_vao_menu_xay_lap_bao_cao_san_luong_progress_report
- mô tả: Nhóm: Yêu Cầu 1: Bộ lọc mặc định (nhóm Tháng > Dự án > Hợp đồng). 
- tiền điều kiện: Tài khoản có quyền xem Báo cáo sản lượng; Có báo cáo có Ngày bắt đầu và Ngày kết thúc thuộc 2 tháng khác nhau
- loại: dương

### Các bước

1. Vào menu Xây Lắp > Báo cáo Sản lượng (Progress Report) | Vào menu Xây Lắp > Báo cáo Sản lượng (Progress Report)
2. Chọn báo cáo có Ngày bắt đầu và Ngày kết thúc (hoặc ngày tạo) khác th… | Chọn báo cáo có Ngày bắt đầu và Ngày kết thúc (hoặc ngày tạo) khác tháng nhau
3. Xem báo cáo đó nằm ở nhóm tháng nào | Xem báo cáo đó nằm ở nhóm tháng nào

### Kết quả mong đợi

- Báo cáo được xếp vào nhóm tháng của Ngày bắt đầu
- Không xếp theo Ngày kết thúc hay ngày tạo

## TC04: Vào menu Xây Lắp > Báo cáo Sản lượng (Progress Report)

- trạng thái: duyệt
- hàm: test_tc04_vao_menu_xay_lap_bao_cao_san_luong_progress_report
- mô tả: Nhóm: Yêu Cầu 1: Bộ lọc mặc định (nhóm Tháng > Dự án > Hợp đồng). 
- tiền điều kiện: Tài khoản có quyền xem Báo cáo sản lượng
- loại: dương

### Các bước

1. Vào menu Xây Lắp > Báo cáo Sản lượng (Progress Report) | Vào menu Xây Lắp > Báo cáo Sản lượng (Progress Report)
2. Bỏ nhóm mặc định, thử tìm kiếm / lọc / nhóm theo tiêu chí khác | Bỏ nhóm mặc định, thử tìm kiếm / lọc / nhóm theo tiêu chí khác
3. Thoát ra rồi vào lại menu (hoặc tải lại trang) | Thoát ra rồi vào lại menu (hoặc tải lại trang)

### Kết quả mong đợi

- Người dùng bỏ được nhóm mặc định, tìm kiếm và lọc khác vẫn hoạt động bình thường
- Khi vào lại menu, danh sách trở về nhóm mặc định Tháng (Ngày bắt đầu) > Dự án > Hợp đồng

## TC05: Vào menu Xây Lắp > Báo cáo Sản lượng (Progress Report) với nhóm mặc định

- trạng thái: duyệt
- hàm: test_tc05_vao_menu_xay_lap_bao_cao_san_luong_progress_report_voi_nhom
- mô tả: Nhóm: Yêu Cầu 1: Bộ lọc mặc định (nhóm Tháng > Dự án > Hợp đồng). 
- tiền điều kiện: Tài khoản có quyền xem Báo cáo sản lượng
- loại: dương

### Các bước

1. Vào menu Xây Lắp > Báo cáo Sản lượng (Progress Report) với nhóm mặc đ… | Vào menu Xây Lắp > Báo cáo Sản lượng (Progress Report) với nhóm mặc định
2. Mở 1 báo cáo từ danh sách đã nhóm | Mở 1 báo cáo từ danh sách đã nhóm
3. Quay lại danh sách bằng breadcrumb | Quay lại danh sách bằng breadcrumb

### Kết quả mong đợi

- Mở được form báo cáo từ danh sách đã nhóm
- Khi quay lại, danh sách vẫn giữ nhóm mặc định
- Không phát sinh lỗi
