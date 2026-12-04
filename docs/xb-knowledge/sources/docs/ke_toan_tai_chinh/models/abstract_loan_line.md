---
title: Dòng khoản vay
linh_vuc: Tài chính – Vay & cho vay
loai: chung_tu
model: abstract.loan.line
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# Dòng khoản vay

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): -
- [Ai thao tác](#phân-quyền): -
- [Quy trình](#quy-trình): -
- [Trường và công thức chính](#công-thức-tính): -
- [Nút chính](#nút-bấm-và-chức-năng): -
- [Chặn chính](#quy-tắc-chặn): -
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): -

## Hỏi đáp nhanh

#### Dòng khoản vay: Hệ thống lấy ngày nào làm Ngày của bản ghi?
Cách hỏi khác: Ngày của bản ghi lấy từ đâu?
Hệ thống lấy Ngày Hoàn thành Thanh toán hoặc Ngày đến hạn hoặc Ngày xác nhận. Nếu Ngày Hoàn thành Thanh toán có giá trị thì lấy Ngày Hoàn thành Thanh toán. Nếu không có, lấy Ngày đến hạn. Nếu không có cả Ngày đến hạn, lấy Ngày xác nhận.
Xem mục Công thức tính.

#### Dòng khoản vay: Tại sao không lưu được thay đổi Tổng tiền?
Cách hỏi khác: Lỗi khi lưu Tổng tiền là gì?
Hệ thống báo lỗi "Zero amount makes no sense. Please input a none zero amount." khi bạn lưu thay đổi Tổng tiền. Cách xử lý chưa xác định [?].
Xem mục Quy tắc chặn.

#### Dòng khoản vay: Ngày thanh toán Đầu tiên và Ngày thanh toán cuối được xác định thế nào?
Cách hỏi khác: Cách tính ngày thanh toán đầu và cuối?
Ngày thanh toán Đầu tiên là Ngày của bản ghi thanh toán đầu tiên trong danh sách các bản ghi thanh toán. Ngày thanh toán cuối là Ngày của bản ghi thanh toán cuối cùng trong danh sách các bản ghi thanh toán.
Xem mục Công thức tính.

#### Dòng khoản vay: Những trường nào được tự động điền khi lưu?
Cách hỏi khác: Hệ thống tự điền những trường nào?
Hệ thống tự điền các trường Ngày, Ngày thanh toán Đầu tiên, Ngày thanh toán cuối, Ngày Hoàn thành Thanh toán.
Xem mục Giá trị tự động điền.

#### Dòng khoản vay: Làm thế nào để xóa hoặc sửa dòng khoản vay?
Cách hỏi khác: Quy định xóa và sửa dòng khoản vay?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### Dòng khoản vay: Ngày Hoàn thành Thanh toán tính như thế nào?
Cách hỏi khác: Ngày hoàn thành thanh toán tính thế nào
Ngày Hoàn thành Thanh toán bằng Ngày thanh toán cuối khi Trạng thái là Đã thanh toán. Nếu Trạng thái khác Đã thanh toán, trường này để trống. Xem mục Công thức tính.

#### Dòng khoản vay: Ngày thanh toán Đầu tiên và Ngày thanh toán cuối lấy từ đâu?
Cách hỏi khác: Ngày thanh toán đầu tiên lấy từ đâu; Ngày thanh toán cuối lấy từ đâu
Ngày thanh toán Đầu tiên là Ngày của bản ghi thanh toán đầu tiên trong danh sách các bản ghi thanh toán. Ngày thanh toán cuối là Ngày của bản ghi thanh toán cuối cùng trong danh sách các bản ghi thanh toán. Xem mục Công thức tính.

#### Dòng khoản vay: Các trường nào tự động điền khi lưu?
Cách hỏi khác: Trường nào tự động điền; Các trường tự động cập nhật là gì
Hệ thống tự động điền các trường Ngày, Ngày thanh toán Đầu tiên, Ngày thanh toán cuối, Ngày Hoàn thành Thanh toán khi lưu. Xem mục Giá trị tự động điền.

#### Ai có quyền thực hiện các tác vụ trên dòng khoản vay?
Cách hỏi khác: Ai được phép làm; Phân quyền như thế nào
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### Hệ thống có báo cáo nào cho dòng khoản vay không?
Cách hỏi khác: Xem báo cáo nào; Báo cáo lấy từ đâu
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### Dòng khoản vay có gửi dữ liệu sang phân hệ khác không?
Cách hỏi khác: Có sang kế toán không; Có sang kho không
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

## Cấu hình trước khi dùng

Đường dẫn menu: không có
Danh mục cần khai báo trước:
- Đối tác

Tham số cần bật: không có
Cách cấp số chứng từ: không có

## Quy trình

Dòng khoản vay không có trường trạng thái.

Các bước chính của chức năng:
- Tạo mới dòng khoản vay.
- Cập nhật thông tin dòng khoản vay.
- Xóa dòng khoản vay.

## Hướng dẫn thao tác

Vì dữ kiện cung cấp cho chứng từ Dòng khoản vay không chứa thông tin về nút, số chứng từ, trường bắt buộc, menu và các bước thao tác cụ thể, các nội dung dưới đây chưa xác định [?].

### Tạo mới
1. Chưa xác định [?]
2. Chưa xác định [?]
3. Chưa xác định [?]
Kết quả: Chưa xác định [?]

### Xác nhận
1. Chưa xác định [?]
2. Chưa xác định [?]
3. Chưa xác định [?]
Kết quả: Chưa xác định [?]

### Hủy
1. Chưa xác định [?]
2. Chưa xác định [?]
3. Chưa xác định [?]
Kết quả: Chưa xác định [?]

### Đảo hoặc điều chỉnh
1. Chưa xác định [?]
2. Chưa xác định [?]
3. Chưa xác định [?]
Kết quả: Chưa xác định [?]

## Kịch bản minh họa

Mức tin cậy: [Code]

### Kịch bản thanh toán đầy đủ
Kịch bản này mô tả quá trình tạo và cập nhật dòng khoản vay khi đã hoàn tất thanh toán.

1. Tạo mới dòng khoản vay với các thông tin cơ bản.
2. Cập nhật thông tin dòng khoản vay.
3. Thực hiện thanh toán cho dòng khoản vay.
4. Hệ thống cập nhật các trường sau:
- Ngày thanh toán cuối: Hệ thống tự điền bằng Ngày của bản ghi thanh toán cuối cùng trong danh sách các bản ghi thanh toán.
- Ngày Hoàn thành Thanh toán: Hệ thống tự điền bằng Ngày thanh toán cuối vì Trạng thái là Đã thanh toán.
- Ngày: Hệ thống tự điền bằng Ngày Hoàn thành Thanh toán.
- Ngày thanh toán Đầu tiên: Hệ thống tự điền bằng Ngày của bản ghi thanh toán đầu tiên trong danh sách các bản ghi thanh toán.

Số liệu minh họa:
- Ngày đến hạn: 31/12/2023
- Ngày xác nhận: 01/01/2024
- Ngày thanh toán đầu tiên: 05/01/2024
- Ngày thanh toán cuối: 10/01/2024
- Trạng thái: Đã thanh toán
- Ngày Hoàn thành Thanh toán: 10/01/2024
- Ngày: 10/01/2024

Chứng từ và bút toán:
- Chứng từ được sinh: [?]
- Bút toán: [?]

### Kịch bản cập nhật ngày xác nhận
Kịch bản này mô tả việc cập nhật dòng khoản vay khi chưa có dữ liệu thanh toán.

1. Tạo mới dòng khoản vay.
2. Cập nhật thông tin dòng khoản vay với Ngày xác nhận là 15/02/2024.
3. Hệ thống cập nhật các trường sau:
- Ngày: Hệ thống tự điền bằng Ngày xác nhận là 15/02/2024 vì Ngày Hoàn thành Thanh toán và Ngày đến hạn đều trống.

Số liệu minh họa:
- Ngày đến hạn: trống
- Ngày xác nhận: 15/02/2024
- Ngày: 15/02/2024

Chứng từ và bút toán:
- Chứng từ được sinh: [?]
- Bút toán: [?]

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (6 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tổng tiền | Amount | - | Tùy chỉnh Xboss |
| Đối tác | Partner | - | Tùy chỉnh Xboss |
| Ngày | Date | The magic date which is either Full Payment Date or Due Date or Date Confirmed which is available first | Tùy chỉnh Xboss |
| Ngày thanh toán Đầu tiên | First Payment Date | - | Tùy chỉnh Xboss |
| Ngày thanh toán cuối | Last Payment Date | - | Tùy chỉnh Xboss |
| Ngày Hoàn thành Thanh toán | Full Payment Date | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tổng tiền | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Đối tác | Người dùng nhập | - | - | Luôn sửa được |
| Ngày | Tự tính | tự tính từ Ngày Hoàn thành Thanh toán, Date maturity, Date confirmed (có lưu) | - | Luôn sửa được |
| Ngày thanh toán Đầu tiên | Tự tính | tự tính từ State, Payment ids (có lưu) | - | Luôn sửa được |
| Ngày thanh toán cuối | Tự tính | tự tính từ State, Payment ids (có lưu) | - | Luôn sửa được |
| Ngày Hoàn thành Thanh toán | Tự tính | tự tính từ State, Payment ids (có lưu) | - | Luôn sửa được |



## Giá trị tự động điền


Khi lưu (trường tính có lưu và giá trị gán thêm):
- Ngày, Ngày thanh toán Đầu tiên, Ngày thanh toán cuối, Ngày Hoàn thành Thanh toán

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|



## Công thức tính

Mức tin cậy: [Code]

### Công thức tính

Ngày
Công thức: Ngày = Ngày Hoàn thành Thanh toán hoặc Ngày đến hạn hoặc Ngày xác nhận.
Trường hợp biên: Nếu Ngày Hoàn thành Thanh toán có giá trị thì lấy Ngày Hoàn thành Thanh toán. Nếu không có, lấy Ngày đến hạn. Nếu không có cả Ngày đến hạn, lấy Ngày xác nhận.

Ngày thanh toán Đầu tiên
Công thức: Ngày thanh toán Đầu tiên = Ngày của bản ghi thanh toán đầu tiên trong danh sách các bản ghi thanh toán.

Ngày thanh toán cuối
Công thức: Ngày thanh toán cuối = Ngày của bản ghi thanh toán cuối cùng trong danh sách các bản ghi thanh toán.

Ngày Hoàn thành Thanh toán
Công thức: Ngày Hoàn thành Thanh toán = Ngày thanh toán cuối.
Điều kiện: Chỉ tính khi Trạng thái là Đã thanh toán.
Trường hợp biên: Nếu Trạng thái khác Đã thanh toán, Ngày Hoàn thành Thanh toán là trống.

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Tổng tiền | "Zero amount makes no sense. Please input a none zero amount." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| - | - | - |

| Hành động | Điều kiện |
| :--- | :--- |
| Thêm | Chưa xác định [?] |
| Xóa | Chưa xác định [?] |
| Xóa chứng từ | Chưa xác định [?] |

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

Hệ thống áp dụng quyền truy cập dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Quy tắc lọc bản ghi áp dụng cho mọi người trong hệ thống. Đối với dữ liệu đa công ty, hệ thống không có trường công ty trên mẫu dữ liệu và không có quy tắc lọc theo công ty [?].

Quyền truy cập được gộp từ quyền mẫu dữ liệu và quyền của nhóm. Quy tắc lọc toàn cục yêu cầu thỏa mãn đồng thời tất cả điều kiện, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện. Các trường, nút và menu được ẩn hoặc hiển thị dựa trên nhóm người dùng. Hệ thống có chức năng chạy quyền hệ thống để thực hiện các tác vụ vượt phân quyền.

Vai trò cụ thể của người dùng chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-100 | Trường Số tiền không xuất hiện trên bất kỳ giao diện nào trong phạm vi quét. | Việc thiếu hiển thị không ảnh hưởng đến tính toán và quy trình nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/abstract_loan_line.md#trường) | Giữ nguyên vì trường này vẫn cần thiết cho việc lưu trữ và tính toán dữ liệu. |
| HT-KT-101 | Trường Đối tác không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến chức năng nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/abstract_loan_line.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các view tùy chỉnh hoặc các chức năng bổ sung trong tương lai. |
| HT-KT-102 | Trường Ngày không xuất hiện trên bất kỳ giao diện nào trong phạm vi quét. | Việc thiếu hiển thị không ảnh hưởng đến tính toán và lưu trữ dữ liệu. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/abstract_loan_line.md#trường) | Giữ nguyên vì trường này được sử dụng để tính toán và lưu trữ giá trị cho các trường Ngày thanh toán đầu tiên, Ngày thanh toán cuối cùng và Ngày thanh toán toàn bộ. |
| HT-KT-103 | Trường Ngày thanh toán đầu tiên không xuất hiện trên bất kỳ giao diện nào. | Việc thiếu hiển thị này không ảnh hưởng đến tính toán của hệ thống. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/abstract_loan_line.md#trường) | Giữ nguyên vì trường này được sử dụng để tính toán và lưu trữ dữ liệu. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/abstract_loan_line.md](../../_tech/ke_toan_tai_chinh/abstract_loan_line.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
