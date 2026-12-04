---
title: Hình thức kỷ luật
linh_vuc: Nhân sự & Lương
loai: chung_tu
model: hr.corrective.action
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Hình thức kỷ luật

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Hình thức kỷ luật là danh mục để quản lý các hình thức xử lý vi phạm.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Người dùng tạo mới hình thức kỷ luật và xác nhận thông tin.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Làm thế nào để tạo mới một Hình thức kỷ luật?
Cách hỏi khác: Cách tạo mới; Các bước tạo mới
Nhấn nút lưu sau khi nhập các thông tin bắt buộc gồm Tên, Trừ lương và Tùy chọn. Hệ thống sẽ tạo mới bản ghi với các thông tin đã nhập.
Xem mục Tạo mới Hình thức kỷ luật.

#### Hình thức kỷ luật: Hệ thống tự động điền những gì khi tạo mới?
Cách hỏi khác: Giá trị mặc định khi tạo mới; Các trường tự động điền
Trường Tích cực mặc định là True và trường Tùy chọn mặc định là fix_amount. Trường Trừ lương mặc định là none.
Xem mục Giá trị tự động điền.

#### Ai có quyền xóa bản ghi Hình thức kỷ luật?
Cách hỏi khác: Ai được quyền xóa; Quyền xóa thuộc về ai?
Người dùng thuộc nhóm Quản trị kỷ luật có quyền xóa bản ghi.
Xem mục Phân quyền.

#### Hình thức kỷ luật: Người dùng nhóm Nhân viên kỷ luật có quyền gì?
Cách hỏi khác: Quyền của nhóm Nhân viên kỷ luật; Nhân viên kỷ luật được làm gì?
Người dùng thuộc nhóm Nhân viên kỷ luật có quyền xem, tạo và sửa bản ghi.
Xem mục Phân quyền.

#### Hình thức kỷ luật: Người dùng nhóm Người dùng cơ bản có quyền gì?
Cách hỏi khác: Quyền của nhóm Người dùng cơ bản; Người dùng cơ bản được làm gì?
Người dùng thuộc nhóm Người dùng cơ bản chỉ có quyền xem bản ghi.
Xem mục Phân quyền.

#### Hình thức kỷ luật: Các trường nào tự động điền khi tạo mới?
Cách hỏi khác: Trường nào mặc định có giá trị; Giá trị mặc định của các trường?
Trường Tích cực mặc định là True, trường Trừ lương mặc định là none và trường Tùy chọn mặc định là fix_amount. Xem mục Giá trị tự động điền.

#### Hình thức kỷ luật có quy tắc chặn nào không?
Cách hỏi khác: Có ràng buộc gì khi tạo hình thức kỷ luật?; Quy tắc chặn của hình thức kỷ luật?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập đường dẫn: Nhân viên ‣ Cấu hình ‣ Kỷ luật ‣ Hành động khắc phục.

Các danh mục cần khai báo trước:
- Hành động

Các tham số cần bật:
- không có

Cách cấp số chứng từ:
- không có

## Quy trình

Hình thức kỷ luật không có trường trạng thái.

### Quy trình thực hiện
1. Tạo mới hình thức kỷ luật.
2. Lưu và xác nhận thông tin hình thức kỷ luật.
3. Hệ thống ghi nhận hình thức kỷ luật vào cơ sở dữ liệu.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới Hình thức kỷ luật

1. Truy cập menu Corrective Action.
2. Chọn chức năng tạo mới Hình thức kỷ luật.
3. Nhập các thông tin bắt buộc:
   - Tên
   - Trừ lương
   - Tùy chọn
4. Nhấn nút lưu để hoàn tất.

Kết quả: Hệ thống tạo mới bản ghi Hình thức kỷ luật với các thông tin đã nhập.

## Kịch bản minh họa

1. Người dùng tạo mới một hình thức kỷ luật với các thông tin cơ bản.
2. Người dùng nhấn Lưu và xác nhận thông tin.
3. Hệ thống ghi nhận hình thức kỷ luật vào cơ sở dữ liệu.

Số liệu minh họa:
- Tên hình thức kỷ luật: Cảnh cáo (số liệu minh họa).
- Các thông tin khác: chưa xác định [?].

Trạng thái:
- Hình thức kỷ luật không có trường trạng thái.

Chứng từ được sinh:
- Hệ thống ghi nhận hình thức kỷ luật vào cơ sở dữ liệu.

Bút toán:
- Chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (9 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tên | Name | Nhập tên của bản ghi. | Tùy chỉnh Xboss |
| Mô tả | Description | Nhập mô tả chi tiết cho bản ghi. | Tùy chỉnh Xboss |
| Tích cực | Active | Đánh dấu bản ghi đang hoạt động. | Tùy chỉnh Xboss |
| Trừ lương | Salary Adjustment | Chọn loại hình trừ lương. | Tùy chỉnh Xboss |
| Tùy chọn | Option | Chọn phương án điều chỉnh. | Tùy chỉnh Xboss |
| Ngày | Days | Nhập số ngày trừ lương. | Tùy chỉnh Xboss |
| Số tiền | Amount | Nhập số tiền trừ lương. | Tùy chỉnh Xboss |
| Dựa trên | Based On | Chọn căn cứ để tính toán. | Tùy chỉnh Xboss |
| Hành động | Action | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tên | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Mô tả | Người dùng nhập | - | - | Luôn sửa được |
| Tích cực | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Trừ lương | Người dùng nhập | mặc định none | Luôn bắt buộc | Luôn sửa được |
| Tùy chọn | Người dùng nhập | mặc định fix_amount | Luôn bắt buộc | Luôn sửa được |
| Ngày | Người dùng nhập | - | Khi Tùy chọn là salary_day | Luôn sửa được |
| Số tiền | Người dùng nhập | - | Khi Tùy chọn là fix_amount | Luôn sửa được |
| Dựa trên | Người dùng nhập | - | Khi Tùy chọn là salary_day | Luôn sửa được |
| Hành động | Người dùng nhập | - | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Dựa trên:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Lương cơ bản | - |
| Lương tổng | - |

## Giá trị tự động điền

Lúc tạo mới:
- Tích cực: mặc định True
- Trừ lương: mặc định none
- Tùy chọn: mặc định fix_amount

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

Mức tin cậy: [?]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Cho phép sửa | Cho phép xóa |
| :--- | :--- | :--- | :--- |
| - | - | - | - |

Chi tiết điều kiện:
- Chưa xác định [?] khi nào có thể thêm hoặc xóa.
- Chưa xác định [?] chứng từ được xóa ở trạng thái nào.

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
| user | có | - | - | - |
| Hr Discipline User | có | có | có | - |
| Hr Discipline Manager | có | có | có | có |

Mức tin cậy: [Code]

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản trị kỷ luật có quyền xem, tạo, sửa và xóa bản ghi. Người dùng thuộc nhóm Nhân viên kỷ luật có quyền xem, tạo và sửa bản ghi. Người dùng thuộc nhóm Người dùng cơ bản chỉ có quyền xem bản ghi.

Quy tắc lọc bản ghi chưa xác định [?]. Hệ thống không có quy tắc lọc theo công ty vì mẫu dữ liệu không có trường công ty. Các trường, nút và menu không bị ẩn theo nhóm. Các chức năng chạy quyền hệ thống chưa xác định [?].

> **Lưu ý:** Quyền truy cập được gộp theo thứ tự kế thừa nhóm. Người dùng thuộc nhóm Quản trị kỷ luật mặc định có quyền của nhóm Nhân viên kỷ luật.

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/hr_corrective_action.md](../../_tech/nhan_su_luong/hr_corrective_action.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
