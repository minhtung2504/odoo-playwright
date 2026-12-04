---
title: Kết quả KPI
linh_vuc: -
loai: chung_tu
model: kpi.result
do_tin_cay: Code+View
cap_nhat: 2026-11-26
---
# Kết quả KPI

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-26 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Kết quả KPI không có trường trạng thái.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): chưa xác định [?]
- [Trường và công thức chính](#công-thức-tính): không có công thức tính riêng.
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có quy tắc chặn riêng được khai báo bằng ràng buộc hay thông báo lỗi trong code.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có phát sinh sang phân hệ khác trong dữ kiện.

## Hỏi đáp nhanh

#### Kết quả KPI: Người dùng thông thường có quyền gì với bản ghi?
Cách hỏi khác: Quyền của người dùng thông thường; Người dùng thông thường được làm gì?
Người dùng thông thường có quyền Xem, Tạo và Sửa bản ghi kết quả KPI.
Xem mục Phân quyền.

#### Kết quả KPI: Người dùng nhóm Quản lý đánh giá có quyền gì?
Cách hỏi khác: Quyền của nhóm Quản lý đánh giá; Quản lý đánh giá được làm gì?
Người dùng thuộc nhóm Quản lý đánh giá có quyền Xem, Tạo, Sửa, Xóa và Cập nhật bản ghi kết quả KPI.
Xem mục Phân quyền.

#### Kết quả KPI: Hệ thống có tự động điền giá trị nào cho bản ghi không?
Cách hỏi khác: trường tự động điền; giá trị mặc định
Chưa đủ dữ liệu trong tài liệu.
Xem mục Giá trị tự động điền.

#### Kết quả KPI: Bản ghi kết quả KPI có liên kết sang phân hệ nào không?
Cách hỏi khác: ghi sổ sang kế toán; liên kết kho
Chưa đủ dữ liệu trong tài liệu.
Xem mục Liên kết phân hệ khác.

#### Kết quả KPI: Bản ghi kết quả KPI có quy tắc chặn nào không?
Cách hỏi khác: điều kiện bắt buộc; lỗi hệ thống
Chưa đủ dữ liệu trong tài liệu.
Xem mục Quy tắc chặn.

#### Kết quả KPI: Có báo cáo nào cho kết quả KPI không?
Cách hỏi khác: xem báo cáo KPI; báo cáo liên quan
Chưa đủ dữ liệu trong tài liệu.
Xem mục Báo cáo liên quan.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Không có.

## Quy trình

Kết quả KPI không có trường trạng thái.

Các bước chính của chức năng:
- [?] chưa xác định.

## Hướng dẫn thao tác

Vì dữ kiện cung cấp cho chứng từ Kết quả KPI không chứa thông tin về các nút, số chứng từ, trường bắt buộc, hay đường dẫn menu, nên các nội dung hướng dẫn thao tác chưa xác định [?].

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản 1
Chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (9 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Đánh giá | Appraisal Id | Chọn đánh giá nhân viên tương ứng. | Tùy chỉnh Xboss |
| Tên | Name | Đặt tên cho bản ghi. | Tùy chỉnh Xboss |
| Dòng KPI | Line Ids | Danh sách các dòng KPI. | Tùy chỉnh Xboss |
| Từ ngày | Date From | Ngày bắt đầu. | Tùy chỉnh Xboss |
| Đến ngày | Date To | Ngày kết thúc. | Tùy chỉnh Xboss |
| Tổng điểm | Total Score | Tổng điểm đạt được. | Tùy chỉnh Xboss |
| Điểm tự đánh giá | Total Score Employee | Điểm tự đánh giá của nhân viên. | Tùy chỉnh Xboss |
| Trạng thái | State | Trạng thái hiện tại của bản ghi. | Tùy chỉnh Xboss |
| Trọng số | Weight | Trọng số của chỉ tiêu KPI. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Đánh giá | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Tên | Người dùng nhập | - | - | Luôn sửa được |
| Dòng KPI | Người dùng nhập | - | - | Luôn sửa được |
| Từ ngày | Người dùng nhập | - | - | Luôn sửa được |
| Đến ngày | Người dùng nhập | - | - | Luôn sửa được |
| Tổng điểm | Người dùng nhập | - | - | Luôn sửa được |
| Điểm tự đánh giá | Người dùng nhập | - | - | Luôn sửa được |
| Trạng thái | Người dùng nhập | - | - | Luôn sửa được |
| Trọng số | Người dùng nhập | - | - | Luôn sửa được |



## Giá trị tự động điền

Không có giá trị tự động điền ngoài giá trị người dùng nhập. [Code+View]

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
| user | có | có | có | - |
| hr appraisal manager | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản lý đánh giá có quyền Xem, Tạo, Sửa, Xóa và Cập nhật bản ghi kết quả KPI. Người dùng thông thường chỉ có quyền Xem, Tạo và Sửa bản ghi kết quả KPI.

Quy tắc lọc bản ghi chưa được thiết lập [?]. Hệ thống không có quy tắc lọc theo công ty vì mẫu dữ liệu không có trường công ty. Các trường, nút và menu không bị ẩn theo nhóm. Các chức năng chạy quyền hệ thống chưa được xác định [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Dòng KPI | Danh sách dòng con của chứng từ | Kết quả KPI |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-036 | Trường Đánh giá không xuất hiện trên bất kỳ giao diện nào. | Người dùng không thể nhìn thấy hoặc tương tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/kpi_result.md#trường) | cần hỏi khách |
| HT-NS-037 | Trường Tên không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/kpi_result.md#trường) | Giữ nguyên. |
| HT-NS-038 | Trường Dòng kết quả KPI không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/kpi_result.md#trường) | Giữ nguyên. |
| HT-NS-039 | Trường Ngày bắt đầu không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc nhập liệu cho trường Ngày bắt đầu. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/kpi_result.md#trường) | Giữ nguyên vì trường này có thể được sử dụng trong các view cấu hình hoặc báo cáo. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/kpi_result.md](../../_tech/nhan_su_luong/kpi_result.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
