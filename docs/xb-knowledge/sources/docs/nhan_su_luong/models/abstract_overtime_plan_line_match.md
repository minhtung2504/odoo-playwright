---
title: Khớp dòng kế hoạch làm thêm giờ
linh_vuc: Nhân sự & Lương
loai: chung_tu
model: abstract.overtime.plan.line.match
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Khớp dòng kế hoạch làm thêm giờ

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chức năng quản lý các dòng khớp kế hoạch làm thêm giờ.
- [Ai thao tác](#phân-quyền): Người dùng quản lý kế hoạch làm thêm giờ.
- [Quy trình](#quy-trình): Tạo và quản lý các dòng khớp kế hoạch làm thêm giờ. Kiểm tra và đối chiếu dữ liệu. Xác nhận việc khớp dòng.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Khớp dòng kế hoạch làm thêm giờ: Hệ thống yêu cầu nhập những thông tin gì khi tạo mới?
Cách hỏi khác: Cần nhập những trường nào; Các trường bắt buộc là gì?
Hệ thống yêu cầu nhập các trường Dòng Kế hoạch Tăng ca, Kế hoạch Tăng ca, Ngày bắt đầu và Ngày Kết thúc. Xem mục Hướng dẫn thao tác.

#### Khớp dòng kế hoạch làm thêm giờ: Làm thế nào để ghi nhận thông tin kế hoạch làm thêm giờ?
Cách hỏi khác: Cách tạo kế hoạch làm thêm giờ; Quy trình ghi nhận thông tin?
Người dùng nhập thông tin vào các trường Kế hoạch Tăng ca, Ngày bắt đầu và Ngày Kết thúc trong mục Dòng Kế hoạch Tăng ca. Hệ thống sẽ ghi nhận thông tin kế hoạch làm thêm giờ. Xem mục Hướng dẫn thao tác.

#### Khớp dòng kế hoạch làm thêm giờ: Làm thế nào để kiểm tra và đối chiếu dữ liệu?
Cách hỏi khác: Cách đối chiếu dữ liệu; Kiểm tra dữ liệu như thế nào?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### Khớp dòng kế hoạch làm thêm giờ: Làm thế nào để xác nhận việc khớp dòng?
Cách hỏi khác: Cách hoàn tất quy trình xử lý; Xác nhận khớp dòng như thế nào?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### Khớp dòng kế hoạch làm thêm giờ: Làm thế nào để xóa chứng từ này?
Cách hỏi khác: Cách xóa bản ghi; Xóa chứng từ như thế nào?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### Khớp dòng kế hoạch làm thêm giờ:
Cách hỏi khác: Có thể sửa các trường trong Dòng Kế hoạch Tăng ca không?; Các trường Ngày bắt đầu và Ngày Kết thúc có cho phép chỉnh sửa không?
Các trường Dòng Kế hoạch Tăng ca, Kế hoạch Tăng ca, Ngày bắt đầu và Ngày Kết thúc đều không cho phép sửa tay. Xem mục Sửa và xóa theo trạng thái.

#### Khớp dòng kế hoạch làm thêm giờ:
Cách hỏi khác: Hệ thống tự động điền những trường nào?; Các trường nào được tự động tính toán khi lưu?
Hệ thống tự động điền trường Giờ hợp lệ và Số Giờ không hợp lệ khi lưu. [?]
Xem mục Các trường.

#### Khớp dòng kế hoạch làm thêm giờ:
Cách hỏi khác: Ai có quyền thực hiện việc khớp dòng kế hoạch làm thêm giờ?; Quy định phân quyền cho chức năng này là gì?
Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Vai trò cụ thể của người dùng chưa xác định [?]. Xem mục Phân quyền.

## Cấu hình trước khi dùng

Đường dẫn menu mở chứng từ: không có.

Các danh mục cần khai báo trước:
- Dòng Kế hoạch Tăng ca
- Kế hoạch Tăng ca

Các tham số cần bật: không có.

Cách cấp số chứng tự: không có.

## Quy trình

Khớp dòng kế hoạch làm thêm giờ không có trường trạng thái.

Các bước chính của chức năng:
1. Tạo và quản lý các dòng khớp kế hoạch làm thêm giờ.
2. Kiểm tra và đối chiếu dữ liệu giữa kế hoạch và thực tế làm thêm giờ.
3. Xác nhận việc khớp dòng để hoàn tất quy trình xử lý.

## Hướng dẫn thao tác

1. Chọn mục Dòng Kế hoạch Tăng ca
2. Nhập thông tin vào các trường:
   - Kế hoạch Tăng ca
   - Ngày bắt đầu
   - Ngày Kết thúc
3. Hệ thống yêu cầu nhập các trường: Dòng Kế hoạch Tăng ca, Kế hoạch Tăng ca, Ngày bắt đầu, Ngày Kết thúc.
4. Chưa xác định [?] các nút và số chứng từ liên quan đến tác vụ này.
5. Chưa xác định [?] đường dẫn menu để thực hiện tác vụ này.

Kết quả: Hệ thống ghi nhận thông tin kế hoạch làm thêm giờ.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản khớp dòng kế hoạch làm thêm giờ

Người dùng thực hiện tạo và quản lý các dòng khớp kế hoạch làm thêm giờ để kiểm tra và đối chiếu dữ liệu giữa kế hoạch và thực tế làm thêm giờ. Sau khi đối chiếu, người dùng xác nhận việc khớp dòng để hoàn tất quy trình xử lý.

Hệ thống chưa xác định các trường tự động điền [?].
Hệ thống chưa xác định các chứng từ được sinh [?].
Hệ thống chưa xác định các bút toán Nợ/Có [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (6 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Dòng Kế hoạch Tăng ca | Overtime Plan Line | Chọn dòng kế hoạch tăng ca cụ thể. | Tùy chỉnh Xboss |
| Kế hoạch Tăng ca | Overtime Plan | Chọn kế hoạch tăng ca. | Tùy chỉnh Xboss |
| Ngày bắt đầu | Start Date | Chọn ngày bắt đầu. | Tùy chỉnh Xboss |
| Ngày Kết thúc | End Date | Nhập ngày kết thúc. | Tùy chỉnh Xboss |
| Giờ hợp lệ | Match Hours | Số giờ làm việc thực tế khớp với kế hoạch. | Tùy chỉnh Xboss |
| Số Giờ không hợp lệ | Unmatched Hours | Số giờ làm việc thực tế không khớp với kế hoạch. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Dòng Kế hoạch Tăng ca | Hệ thống điền | - | Luôn bắt buộc | Không sửa tay |
| Kế hoạch Tăng ca | Hệ thống điền | - | Luôn bắt buộc | Không sửa tay |
| Ngày bắt đầu | Hệ thống điền | - | Luôn bắt buộc | Không sửa tay |
| Ngày Kết thúc | Hệ thống điền | - | Luôn bắt buộc | Không sửa tay |
| Giờ hợp lệ | Tự tính | tự tính từ Ngày bắt đầu, Ngày Kết thúc (có lưu) | - | Luôn sửa được |
| Số Giờ không hợp lệ | Tự tính | tự tính (có lưu) | - | Luôn sửa được |



## Giá trị tự động điền


Khi lưu (trường tính có lưu và giá trị gán thêm):
- Giờ hợp lệ, Số Giờ không hợp lệ

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|



## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

Không có quy tắc chặn riêng được khai báo bằng ràng buộc hay thông báo lỗi trong code.

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Dòng Kế hoạch Tăng ca | Không sửa tay | Không |
| Kế hoạch Tăng ca | Không sửa tay | Không |
| Ngày bắt đầu | Không sửa tay | Không |
| Ngày Kết thúc | Không sửa tay | Không |

Chi tiết điều kiện:
*   Thêm mới: Chưa xác định [?].
*   Xóa: Chưa xác định [?].
*   Xóa chứng từ: Chưa xác định [?].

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

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/abstract_overtime_plan_line_match.md](../../_tech/nhan_su_luong/abstract_overtime_plan_line_match.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
