---
title: Tạm dừng hành động đóng góp từ lương
linh_vuc: Nhân sự & Lương
loai: wizard
model: hr.payroll.contrib.action.suspend
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Tạm dừng hành động đóng góp từ lương

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ này dùng để đăng ký yêu cầu tạm dừng đóng góp từ lương.
- [Ai thao tác](#phân-quyền): Người dùng thuộc nhóm Nhân viên lương được quyền xem, tạo, sửa và xóa các bản ghi.
- [Quy trình](#quy-trình): Người dùng tạo mới và lưu thông tin tạm dừng đóng góp từ lương, sau đó xác nhận và phê duyệt yêu cầu.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Tạm dừng hành động đóng góp từ lương: Hệ thống có quy định chặn nào khi tạo chứng từ không?
Cách hỏi khác: -
Quy tắc chặn khi tạo; Điều kiện bắt buộc
Chưa đủ dữ liệu trong tài liệu.
Xem mục Quy tắc chặn.

#### Tạm dừng hành động đóng góp từ lương: Làm thế nào để biết quyền đối với chức năng này?
Cách hỏi khác: -
Quyền của người dùng là gì
Người dùng thuộc nhóm Nhân viên lương được quyền xem, tạo, sửa và xóa các bản ghi liên quan đến hành động tạm dừng đóng góp. Quyền truy cập này được kế thừa từ các nhóm quản lý hợp đồng và quản lý nhân sự.
Xem mục Phân quyền.

#### Tạm dừng hành động đóng góp từ lương: Trường Đăng ký Đóng góp từ Lương được điền tự động như thế nào?
Cách hỏi khác: Trường Đăng ký Đóng góp từ Lương lấy dữ liệu từ đâu?; Có tự động điền không?
Trường này mặc định theo màn hình hoặc nút mở chứng từ khi tạo mới. Xem mục Giá trị tự động điền.

## Cấu hình trước khi dùng

Đường dẫn menu mở chứng từ: không có.
Danh mục cần khai báo trước: không có.
Tham số cần bật: không có.
Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ này không có trường trạng thái.

Các bước chính của chức năng:
1. Tạo mới và lưu thông tin tạm dừng đóng góp từ lương.
2. Xác nhận và phê duyệt yêu cầu tạm dừng.
3. Theo dõi lịch sử thay đổi và các nội dung đóng góp bị ảnh hưởng.

## Hướng dẫn thao tác

1. Truy cập vào chức năng Tạm dừng hành động đóng góp từ Lương.
2. Nhập thông tin vào trường Đăng ký Đóng góp từ Lương.
3. Thực hiện các bước tiếp theo để hoàn tất chứng từ.

Kết quả: Hệ thống ghi nhận yêu cầu tạm dừng đóng góp từ lương.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản tạm dừng đóng góp từ lương đơn giản
Người dùng tạo mới yêu cầu tạm dừng đóng góp từ lương với các thông tin cần thiết. Hệ thống tự điền các trường dựa trên cấu hình và dữ liệu liên quan. Người dùng thực hiện xác nhận và phê duyệt yêu cầu để hoàn tất quy trình. Hệ thống ghi nhận lịch sử thay đổi và các nội dung đóng góp bị ảnh hưởng từ thời điểm phê duyệt.

Số liệu minh họa:
- Ngày bắt đầu: 01/01/2024
- Ngày kết thúc: 31/12/2024
- Nội dung đóng góp bị ảnh hưởng: [?]

Chứng từ được sinh:
- Chứng từ tạm dừng đóng góp từ lương.

Bút toán:
- Chưa xác định [?]

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (1 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Đăng ký Đóng góp từ Lương | Payroll Contribution Register | Chọn các loại đóng góp từ lương của nhân viên. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Đăng ký Đóng góp từ Lương | Người dùng nhập | mặc định theo màn hình hoặc nút mở chứng từ | Luôn bắt buộc | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Đăng ký Đóng góp từ Lương: mặc định theo màn hình hoặc nút mở chứng từ

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|



## Công thức tính

Không có công thức tính riêng.

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

Không có quy tắc chặn riêng được khai báo bằng ràng buộc hay thông báo lỗi trong code.

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Cho phép sửa | Cho phép xóa |
| :--- | :--- | :--- | :--- |
| Tạm dừng hành động đóng góp từ lương | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |

Chi tiết điều kiện:
- Cho phép thêm: Chưa xác định [?].
- Cho phép xóa: Chưa xác định [?].
- Cho phép xóa chứng từ: Chưa xác định [?].

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Không có phát sinh sang phân hệ khác trong dữ kiện.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Officer | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Nhân viên lương được quyền xem, tạo, sửa và xóa các bản ghi liên quan đến hành động tạm dừng đóng góp. Quyền truy cập này được kế thừa từ các nhóm quản lý hợp đồng và quản lý nhân sự.

Quy tắc lọc bản ghi hiện chưa có quy định cụ thể [?]. Hệ thống kiểm tra quyền truy cập dựa trên các nhóm người dùng và quy tắc toàn cục. Đối với dữ liệu đa công ty, hệ thống chưa xác định có trường công ty hoặc quy tắc lọc theo công ty hay không [?]. Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Một số chức năng có thể chạy vượt phân quyền để thực hiện các tác vụ hệ thống.

Vai trò cụ thể của từng nhóm người dùng trong các chức năng chưa được xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/hr_payroll_contrib_action_suspend.md](../../_tech/nhan_su_luong/hr_payroll_contrib_action_suspend.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
