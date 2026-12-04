---
title: Trình hủy kế hoạch tăng ca
linh_vuc: Nhân sự & Lương
loai: wizard
model: hr.overtime.plan.cancel
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Trình hủy kế hoạch tăng ca

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Trình hủy kế hoạch tăng ca
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Chọn kế hoạch tăng ca cần hủy và nhấn nút Delete Overtime Plan
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Delete Overtime Plan thực hiện hành động hủy kế hoạch tăng ca dựa trên lý do được cung cấp
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Trình hủy kế hoạch tăng ca: Hệ thống có cho phép hoàn tác sau khi hủy không?
Cách hỏi khác: Có thể khôi phục sau khi bấm Delete Overtime Plan không?
Hệ thống không cho phép hoàn tác sau khi thực hiện hành động hủy. Xem mục Nút bấm và chức năng.

#### Trình hủy kế hoạch tăng ca: Tại sao không thể xóa hoặc sửa kế hoạch tăng ca?
Cách hỏi khác: Tại sao không cho phép sửa/xóa?
Chưa xác định [?].
Xem mục Các trường.

#### Trình hủy kế hoạch tăng ca: Tại sao không thể thực hiện một số thao tác?
Cách hỏi khác: Có quy tắc chặn nào không?
Chưa xác định [?].
Xem mục Các trường.

#### Trình hủy kế hoạch tăng ca: Nút Delete Overtime Plan có tác dụng gì?
Cách hỏi khác: Nút Delete Overtime Plan làm gì?; Chức năng của nút Delete Overtime Plan
Hệ thống thực hiện hành động hủy kế hoạch tăng ca dựa trên lý do được cung cấp và hiển thị thông báo "Your overtime plan has been canceled.". Trạng thái kế hoạch tăng ca được chuyển sang trạng thái đã hủy.
Xem mục Delete Overtime Plan.

#### Trình hủy kế hoạch tăng ca: Ai có quyền thực hiện hủy kế hoạch tăng ca?
Cách hỏi khác: Ai được phép bấm nút Delete Overtime Plan?; Quyền hạn hủy kế hoạch tăng ca
Chưa đủ dữ liệu trong tài liệu.
Xem mục Phân quyền.

#### Trình hủy kế hoạch tăng ca: Hệ thống có tự động điền thông tin nào khi hủy không?
Cách hỏi khác: Có trường nào tự động điền không?; Giá trị tự động điền khi hủy
Không có giá trị tự động điền ngoài giá trị người dùng nhập.
Xem mục Giá trị tự động điền.

## Cấu hình trước khi dùng

Mở chứng từ tại đường dẫn: không có.
Các danh mục cần khai báo trước:
- Kế hoạch Tăng ca
Các tham số cần bật: không có.
Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ không có trường trạng thái.

### Quy trình hủy kế hoạch tăng ca

Nhấn nút Delete Overtime Plan để thực hiện hủy kế hoạch.

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| - | - | Delete Overtime Plan | - | - |

> **Lưu ý:** Hệ thống chưa xác định hành vi sau khi nhấn nút Delete Overtime Plan [?].

## Hướng dẫn thao tác

1. Chọn kế hoạch tăng ca cần hủy.
2. Nhấn nút Delete Overtime Plan.
3. Hệ thống thực hiện xóa kế hoạch tăng ca.

> **Lưu ý:** Các trường bắt buộc phải điền khi tạo mới gồm Kế hoạch Tăng ca và Lý do.

## Kịch bản minh họa

Nhân viên thực hiện hủy kế hoạch tăng ca thông qua Trình hủy kế hoạch tăng ca.

1. Người dùng chọn kế hoạch tăng ca cần hủy và nhấn nút Delete Overtime Plan.
2. Hệ thống thực hiện hành động hủy kế hoạch tăng ca dựa trên lý do được cung cấp.
3. Hệ thống hiển thị thông báo "Your overtime plan has been canceled." và đóng cửa sổ hiện tại.
4. Trạng thái kế hoạch tăng ca chuyển sang trạng thái đã hủy.

Số liệu minh họa:
- Lý do hủy: Nhân viên có việc riêng.
- Trạng thái sau khi hủy: Đã hủy.

Chứng từ và bút toán:
- Hệ thống không sinh chứng từ mới.
- Bút toán Nợ/Có được ghi nhận theo trường cấu hình.

> **Lưu ý:** Hệ thống chưa xác định hành vi sau khi nhấn nút **Delete Overtime Plan** [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (2 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Kế hoạch Tăng ca | Overtime Plan | Chọn kế hoạch tăng ca cho đơn hàng. | Tùy chỉnh Xboss |
| Lý do | Reason | Nhập lý do cho việc tăng ca. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Kế hoạch Tăng ca | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Lý do | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |



## Giá trị tự động điền

Không có giá trị tự động điền ngoài giá trị người dùng nhập. [Code+View]

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Delete Overtime Plan | luôn hiện | - | Tùy chỉnh Xboss | có |

#### Delete Overtime Plan
- Kích hoạt: nút Delete Overtime Plan trên Trình hủy kế hoạch tăng ca
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống thực hiện hành động hủy kế hoạch tăng ca dựa trên lý do được cung cấp.
  2. Hệ thống hiển thị thông báo "Your overtime plan has been canceled." và đóng cửa sổ hiện tại.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trạng thái kế hoạch tăng ca được chuyển sang trạng thái đã hủy; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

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

Trạng thái của Trình hủy kế hoạch tăng ca chưa xác định [?].
Việc thêm hoặc xóa dữ liệu chưa xác định [?].
Việc xóa chứng từ chưa xác định [?].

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
| (không có dòng quyền riêng cho model này) | - | - | - | - |

Mức tin cậy: [?]

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn vì hệ thống không có trường công ty và không có quy tắc lọc theo công ty [?]. Quyền truy cập được gộp từ quyền mẫu dữ liệu và quyền của nhóm. Quy tắc toàn cục yêu cầu thỏa mãn đồng thời tất cả điều kiện, trong khi quy tắc nhóm chỉ cần thỏa mãn một điều kiện. Các trường, nút và menu được ẩn hoặc hiển thị dựa trên nhóm người dùng. Hệ thống có chức năng chạy vượt phân quyền cho các tác vụ hệ thống. Vai trò cụ thể của người dùng chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/hr_overtime_plan_cancel.md](../../_tech/nhan_su_luong/hr_overtime_plan_cancel.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
