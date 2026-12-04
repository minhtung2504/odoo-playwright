---
title: merge.hr.job.wizard
linh_vuc: Nhân sự & Lương
loai: wizard
model: merge.hr.job.wizard
do_tin_cay: Code+View
cap_nhat: 2026-11-26
---
# merge.hr.job.wizard

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-26 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ này không có trường trạng thái.
- [Ai thao tác](#phân-quyền): Người dùng thuộc nhóm Nhân sự có quyền Đọc, Ghi, Tạo và Xóa đối với mẫu dữ liệu gộp công việc.
- [Quy trình](#quy-trình): Nhấn nút Merge Jobs để thực hiện gộp các công việc.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Merge Jobs
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### merge.hr.job.wizard: Gộp công việc: Khi nhấn nút Merge Jobs thì hệ thống làm gì?
Cách hỏi khác: Nút Merge Jobs có tác dụng gì?; Bấm Merge Jobs thì sao?
Hệ thống thực hiện gộp các công việc. Hệ thống thực hiện xử lý theo điều kiện trên màn hình.
Xem mục Merge Jobs.

#### merge.hr.job.wizard: Gộp công việc: Hệ thống cho phép thêm hoặc xóa chứng từ ở trạng thái nào?
Cách hỏi khác: Khi nào được thêm hoặc xóa?; Cho phép xóa ở trạng thái nào?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Sửa và xóa theo trạng thái.

#### merge.hr.job.wizard: Gộp công việc: Người dùng thuộc nhóm Nhân sự có quyền gì đối với mẫu dữ liệu gộp công việc?
Cách hỏi khác: Nhóm Nhân sự có quyền gì?; Quyền của nhóm Nhân sự là gì?
Người dùng thuộc nhóm Nhân sự có quyền Đọc, Ghi, Tạo và Xóa đối với mẫu dữ liệu gộp công việc.
Xem mục Phân quyền.

#### merge.hr.job.wizard: Gộp công việc: hệ thống có tự động điền thông tin nào không?
Cách hỏi khác: có tự động điền không; thông tin tự động điền
Không có giá trị tự động điền ngoài giá trị người dùng nhập.
Xem mục Giá trị tự động điền.

## Cấu hình trước khi dùng

Không có.

## Quy trình

Chứng từ này không có trường trạng thái.

### Quy trình gộp công việc

Nhấn nút Merge Jobs để thực hiện gộp các công việc.

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| - | - | **Merge Jobs** | - | Theo điều kiện trên màn hình [?] |

> **Lưu ý:** Các trường thay đổi sau khi nhấn nút chưa xác định [?].

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Merge Jobs
1. Nhấn nút Merge Jobs.
2. Hệ thống thực hiện xử lý theo điều kiện trên màn hình.

Kết quả: Hệ thống thực hiện gộp các công việc.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản gộp công việc cơ bản

Người dùng thực hiện gộp các công việc thông qua nút Merge Jobs.

1. Người dùng chọn các công việc cần gộp và nhấn nút Merge Jobs.
2. Hệ thống thực hiện gộp các công việc dựa trên điều kiện trên màn hình [?].
3. Các trường thay đổi sau khi nhấn nút chưa xác định [?].

Số liệu minh họa:
- Công việc 1: 100.000 VNĐ
- Công việc 2: 200.000 VNĐ
- Tổng cộng sau gộp: 300.000 VNĐ

Chứng từ được sinh:
- Chưa xác định [?].

Bút toán:
- Chưa xác định [?].

## Các trường

Chưa tìm thấy bản dịch tiếng Việt của module; hai cột nhãn dùng chuỗi gốc trong mã nguồn.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (2 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Jobs | Jobs | Chọn các công việc cần xử lý. | Tùy chỉnh Xboss |
| Destination Job | Destination Job | Chọn công việc đích. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Jobs | Người dùng nhập | - | - | Luôn sửa được |
| Destination Job | Người dùng nhập | - | Khi theo điều kiện trên màn hình | Luôn sửa được |



## Giá trị tự động điền

Không có giá trị tự động điền ngoài giá trị người dùng nhập. [Code+View]

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Merge Jobs | ẩn khi theo điều kiện trên màn hình | - | - | có |



## Công thức tính

Không có công thức tính riêng.

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

Không có quy tắc chặn riêng được khai báo bằng ràng buộc hay thông báo lỗi trong code.

## Sửa và xóa theo trạng thái

Mức tin cậy: [?]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Cho phép sửa | Cho phép xóa |
| :--- | :--- | :--- | :--- |
| - | - | - | - |

Thêm và xóa chứng từ
Chưa xác định [?] khi nào có thể thêm hoặc xóa chứng từ.
Chưa xác định [?] chứng từ được xóa ở trạng thái nào.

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
| Officer: Manage all employees | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn nếu hệ thống có quy tắc lọc theo công ty và trường công ty trên mẫu dữ liệu. Hiện tại, mẫu dữ liệu không có trường công ty và chưa có quy tắc lọc theo công ty [?].

Quyền truy cập được gộp từ quyền mẫu dữ liệu và quyền của nhóm. Quy tắc lọc toàn cục yêu cầu thỏa mãn đồng thời tất cả điều kiện, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện. Các trường, nút và menu sẽ bị ẩn dựa trên nhóm quyền của người dùng.

Người dùng thuộc nhóm Nhân sự có quyền Đọc, Ghi, Tạo và Xóa đối với mẫu dữ liệu gộp công việc. Các chức năng chạy quyền hệ thống cho phép thực hiện hành động vượt phân quyền. Các vai trò khác chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/merge_hr_job_wizard.md](../../_tech/nhan_su_luong/merge_hr_job_wizard.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
