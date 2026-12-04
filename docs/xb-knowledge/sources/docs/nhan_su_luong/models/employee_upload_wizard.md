---
title: Đồ thuật upload nhân viên
linh_vuc: Nhân sự & Lương
loai: wizard
model: employee.upload.wizard
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Đồ thuật upload nhân viên

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Đồ thuật upload nhân viên không có trường trạng thái.
- [Ai thao tác](#phân-quyền): nhóm quản lý thiết bị điểm danh
- [Quy trình](#quy-trình): Truy cập chức năng Upload Employees rồi nhấn nút Upload Employees để tải lên dữ liệu nhân viên.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): nút Upload Employees thực thi hành động upload nhân viên cho các dòng dữ liệu liên quan
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Đồ thuật upload nhân viên: Hệ thống tự động điền thông tin gì khi tạo mới?
Cách hỏi khác: Trường nào được tự động điền khi tạo mới?; Có trường nào tự động điền không?
Trường Nhân viên để upload được mặc định tính lúc tạo mới. Xem mục Giá trị tự động điền.

#### Đồ thuật upload nhân viên: Làm thế nào để upload dữ liệu nhân viên?
Cách hỏi khác: Các bước để upload nhân viên?; Làm sao để tải lên dữ liệu nhân viên?
Người dùng nhấn nút Upload Employees, nhập thông tin vào trường Máy chấm công và trường Nhân viên để upload, sau đó lưu chứng từ. Xem mục Upload Employees.

#### Đồ thuật upload nhân viên: Hệ thống xử lý gì sau khi nhấn nút Upload Employees?
Cách hỏi khác: Sau khi bấm nút Upload Employees thì hệ thống làm gì?; Kết quả sau khi nhấn nút Upload Employees là gì?
Chưa xác định [?].
Xem mục Các trường.

#### Đồ thuật upload nhân viên: Trường Nhân viên để upload được tự động điền giá trị nào?
Cách hỏi khác: trường Nhân viên để upload lấy dữ liệu từ đâu?; nhân viên để upload mặc định là gì
Trường Nhân viên để upload mặc định tính lúc tạo mới.
Xem mục Giá trị tự động điền.

#### Đồ thuật upload nhân viên: Hệ thống thực hiện những gì khi nhấn nút Upload Employees?
Cách hỏi khác: nút Upload Employees làm gì?; chức năng upload nhân viên xử lý thế nào
Hệ thống thực thi hành động upload nhân viên cho các dòng dữ liệu liên quan.
Xem mục Nút bấm và chức năng.

## Cấu hình trước khi dùng

Đường dẫn menu mở chứng từ: không có.
Danh mục cần khai báo trước: không có.
Tham số cần bật: không có.
Cách cấp số chứng từ: không có.

## Quy trình

Đồ thuật upload nhân viên không có trường trạng thái.

### Quy trình thực hiện
1. Truy cập vào chức năng Upload Employees.
2. Nhấn nút Upload Employees để thực hiện việc tải lên dữ liệu nhân viên.

> **Lưu ý:** Việc hệ thống xử lý sau khi nhấn nút Upload Employees chưa xác định [?].

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Upload Employees
1. Nhấn nút Upload Employees.
2. Nhập thông tin vào trường Máy chấm công.
3. Nhập thông tin vào trường Nhân viên để upload.
4. Lưu chứng từ.

Kết quả: Hệ thống ghi nhận thông tin máy chấm công và danh sách nhân viên để thực hiện việc tải lên.

> **Lưu ý:** Người dùng cần có quyền quản trị chấm công để thực hiện thao tác này.

## Kịch bản minh họa

Hệ thống chưa xác định [?] các bước xử lý và kết quả sau khi nhấn nút Upload Employees. Do đó, không có kịch bản minh họa cho quy trình này.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (3 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Máy chấm công | Devices | Chọn máy chấm công. | Tùy chỉnh Xboss |
| Nhân viên để upload | Employees to upload | Chọn nhân viên để tải lên. | Tùy chỉnh Xboss |
| Chi tiết tải lên | Upload Details | Chọn chi tiết tải lên. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Máy chấm công | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Nhân viên để upload | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Luôn sửa được |
| Chi tiết tải lên | Tự tính | tự tính từ Nhân viên để upload, Máy chấm công (có lưu) | - | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Nhân viên để upload: mặc định tính lúc tạo mới [Code]

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Chi tiết tải lên

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Upload Employees | luôn hiện | hr attendance manager | Tùy chỉnh Xboss | có |

#### Upload Employees
- Kích hoạt: nút Upload Employees trên Đồ thuật upload nhân viên
- Ai được chạy: hr attendance manager. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống thực thi hành động upload nhân viên cho các dòng dữ liệu liên quan
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

không có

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
| attendance devices manager | có | có | có | - |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn nếu mẫu dữ liệu có trường công ty và có quy tắc lọc công ty [?]. Quyền truy cập được gộp từ quyền mẫu dữ liệu và quyền nhóm; các quy tắc toàn cục phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện.

Nhóm quản lý thiết bị điểm danh có quyền xem và tạo bản ghi cho mẫu dữ liệu tải lên nhân viên. Nút Upload Employees chỉ hiển thị cho nhóm này. Các chức năng chạy quyền hệ thống cho phép thực hiện hành động vượt phân quyền [?]. Các vai trò khác không có quyền truy cập hoặc thực hiện các thao tác này [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Chi tiết tải lên | Danh sách dòng con của chứng từ | Chi tiết tải lên của nhân viên |

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/employee_upload_wizard.md](../../_tech/nhan_su_luong/employee_upload_wizard.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
