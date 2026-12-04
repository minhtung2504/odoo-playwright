---
title: Chia sẻ logics nghiệp vụ giữa các đồ thuật xuất hoá đơn lãi vay/cho vay
linh_vuc: Tài chính – Vay & cho vay
loai: chung_tu
model: abstract.interest.invoicing.wizard
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# Chia sẻ logics nghiệp vụ giữa các đồ thuật xuất hoá đơn lãi vay/cho vay

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ hóa đơn lãi vay hoặc cho vay
- [Ai thao tác](#phân-quyền): chưa xác định [?]
- [Quy trình](#quy-trình): Người dùng tạo và xem hóa đơn qua nút Create & View Invoice hoặc Create Invoices
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Create & View Invoice và Create Invoices
- [Chặn chính](#quy-tắc-chặn): Hệ thống báo lỗi khi dòng lãi không có dữ liệu hoặc chưa xác nhận hoặc đã thanh toán đủ
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Chia sẻ logics nghiệp vụ giữa các đồ thuật xuất hoá đơn lãi vay/cho vay: Tại sao không bấm được nút Create & View Invoice?
Cách hỏi khác: Tại sao hệ thống báo lỗi khi bấm Create & View Invoice?; Điều kiện để bấm nút Create & View Invoice là gì?
Hệ thống yêu cầu dòng lãi phải có dữ liệu, trạng thái phải là Confirmed và chưa được thanh toán đầy đủ. Nếu thiếu điều kiện này hệ thống sẽ báo lỗi "No interest line to invoice" hoặc các thông báo liên quan đến trạng thái và việc thanh toán đầy đủ. Xem mục Create & View Invoice.

#### Chia sẻ logics nghiệp vụ giữa các đồ thuật xuất hoá đơn lãi vay/cho vay: Hệ thống báo lỗi "No interest line to invoice" khi nào?
Cách hỏi khác: Lỗi No interest line to invoice là gì?; Tại sao báo lỗi No interest line to invoice?
Hệ thống báo lỗi này khi người dùng bấm nút Create & View Invoice hoặc Create Invoices mà dòng lãi không có dữ liệu. Xem mục Quy tắc chặn.

#### Chia sẻ logics nghiệp vụ giữa các đồ thuật xuất hoá đơn lãi vay/cho vay: Hệ thống báo lỗi khi dòng lãi chưa ở trạng thái Confirmed?
Cách hỏi khác: Tại sao báo lỗi khi trạng thái không phải Confirmed?; Lỗi trạng thái Confirmed là gì?
Hệ thống báo lỗi khi người dùng bấm nút Create & View Invoice hoặc Create Invoices nếu dòng lãi chưa được xác nhận. Xem mục Quy tắc chặn.

#### Chia sẻ logics nghiệp vụ giữa các đồ thuật xuất hoá đơn lãi vay/cho vay: Hệ thống báo lỗi khi dòng lãi đã được xuất hóa đơn đầy đủ?
Cách hỏi khác: Tại sao báo lỗi khi đã thanh toán đầy đủ?; Lỗi đã được hóa đơn đầy đủ là gì?
Hệ thống báo lỗi "The interest '%s' of the contract '%s' has been fully invoiced." khi người dùng bấm nút Create & View Invoice hoặc Create Invoices cho dòng lãi đã được hóa đơn đầy đủ. Xem mục Quy tắc chặn.

#### Chia sẻ logics nghiệp vụ giữa các đồ thuật xuất hoá đơn lãi vay/cho vay: Bấm nút Create Invoices hệ thống báo lỗi gì?
Cách hỏi khác: Nút Create Invoices báo lỗi gì?; Tại sao bấm Create Invoices không được?
Hệ thống báo lỗi "No interest line to invoice", lỗi trạng thái không phải Confirmed hoặc lỗi đã được hóa đơn đầy đủ tùy vào dữ liệu dòng lãi. Xem mục Quy tắc chặn.

#### Chia sẻ logics nghiệp vụ giữa các đồ thuật xuất hoá đơn lãi vay/cho vay: Điều kiện để hệ thống cho phép tạo hóa đơn lãi vay là gì?
Cách hỏi khác: Tại sao không tạo được hóa đơn; Điều kiện tạo hóa đơn là gì?
Dòng lãi phải phải có dữ liệu, ở trạng thái Confirmed và chưa được thanh toán đầy đủ. Nếu thiếu điều kiện này hệ thống sẽ báo lỗi. Xem mục Nút bấm và chức năng.

#### Chia sẻ logics nghiệp vụ giữa các đồ thuật xuất hoá đơn lãi vay/cho vay: Hệ thống xử lý thế nào khi bấm nút tạo hóa đơn?
Cách hỏi khác: Quy trình tạo hóa đơn; Các bước tạo hóa đơn là gì?
Hệ thống xác định đơn vị kinh doanh và trung tâm chi phí từ các dòng lãi phải trả. Sau đó nhóm các dòng lãi theo công ty, loại tiền tệ, đối tác, sổ nhật ký và vị trí tài chính để chuẩn bị dữ liệu hóa đơn. Cuối cùng hệ thống tạo hóa đơn mới ở trạng thái Draft với bút toán Nợ/Có theo cấu hình. Xem mục Nút bấm và chức năng.

#### Chia sẻ logics nghiệp vụ giữa các đồ thuật xuất hoá đơn lãi vay/cho vay: Ai có quyền thực hiện thao tác tạo hóa đơn?
Cách hỏi khác: Ai được phép tạo hóa đơn; Phân quyền tạo hóa đơn?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### Chia sẻ logics nghiệp vụ giữa các đồ thuật xuất hoá đơn lãi vay/cho vay: Các trường nào tự động điền khi tạo hóa đơn?
Cách hỏi khác: Có trường nào tự điền không; Giá trị tự động điền?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

## Cấu hình trước khi dùng

Không có.

## Quy trình

Chứng từ không có trường trạng thái. Các bước chính của chức năng bao gồm:

1. Tạo và xem hóa đơn: Người dùng thực hiện thao tác qua nút Create & View Invoice.
2. Tạo hóa đơn: Người dùng thực hiện thao tác qua nút Create Invoices.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới hóa đơn lãi vay/cho vay

1. Chọn nút Create & View Invoice hoặc Create Invoices.
2. Nhập thông tin hóa đơn.
3. Lưu hóa đơn.

Kết quả: Hệ thống tạo mới hóa đơn lãi vay/cho vay.

## Kịch bản minh họa

Người dùng thực hiện quy trình tạo hóa đơn từ các dòng lãi phải trả thông qua nút Create & View Invoice.

Điều kiện thực hiện:
- Dòng lãi phải có dữ liệu.
- Trạng thái dòng lãi phải là Confirmed.
- Dòng lãi chưa được thanh toán đầy đủ.

Nếu không thỏa mãn các điều kiện trên, hệ thống sẽ hiển thị thông báo lỗi tùy theo trường hợp cụ thể: "No interest line to invoice", "You may not be able to invoice the interest line '%s' which is not in Confirmed state..." hoặc "The interest '%s' of the contract '%s' has been fully invoiced."

Các bước thực hiện:
1. Hệ thống xác định đơn vị kinh doanh và trung tâm chi phí từ các dòng lãi phải trả.
2. Hệ thống nhóm các dòng lãi phải trả theo công ty, loại tiền tệ, đối tác, sổ nhật ký và vị trí tài chính.
3. Hệ thống chuẩn bị dữ liệu hóa đơn cho từng nhóm bao gồm:
   - Công ty
   - Đối tác
   - Loại tiền tệ
   - Sổ nhật ký
   - Nguồn gốc (liệt kê tên các đơn hàng)
   - Người dùng
   - Vị trí tài chính
   - Các dòng hóa đơn (lấy từ dữ liệu chuẩn bị của dòng lãi)
4. Hệ thống tạo hóa đơn mới từ dữ liệu đã chuẩn bị.

Kết quả:
- Hệ thống sinh hóa đơn ở trạng thái Draft.
- Hệ thống ghi nhận bút toán Nợ/Có theo trường cấu hình.

Ví dụ minh họa:
Người dùng chọn các dòng lãi phải trả có trạng thái Confirmed và chưa thanh toán. Hệ thống tự động lấy đơn vị kinh doanh và trung tâm chi phí từ dữ liệu dòng lãi để nhóm và chuẩn bị dữ liệu. Sau khi nhấn nút, hệ thống tạo hóa đơn ở trạng thái Draft với các dòng hóa đơn tương ứng và ghi nhận bút toán dựa trên các tài khoản được cấu hình.

> **Lưu ý:** Hệ thống không hỗ trợ hoàn tác cho hành động này.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (0 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|



## Giá trị tự động điền

Không có giá trị tự động điền ngoài giá trị người dùng nhập. [Code+View]

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Create & View Invoice | luôn hiện | - | Tùy chỉnh Xboss | có |
| Create Invoices | luôn hiện | - | Tùy chỉnh Xboss | có |

#### Create & View Invoice
- Kích hoạt: nút Create & View Invoice trên chứng từ
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: dòng lãi phải có dữ liệu, trạng thái phải là Confirmed, chưa được thanh toán đầy đủ. Thiếu thì hệ thống báo "No interest line to invoice", "You may not be able to invoice the interest line '%s' which is not in Confirmed state. Tips: massively confirmation action is available at Interest list views..." hoặc "The interest '%s' of the contract '%s' has been fully invoiced."
- Các bước xử lý:
  1. Xác định đơn vị kinh doanh từ các dòng lãi phải trả.
  2. Xác định trung tâm chi phí từ các dòng lãi phải trả.
  3. Nhóm các dòng lãi phải trả theo công ty, loại tiền tệ, đối tác, sổ nhật ký và vị trí tài chính.
  4. Chuẩn bị dữ liệu hóa đơn cho từng nhóm:
     - Công ty
     - Đối tác
     - Loại tiền tệ
     - Sổ nhật ký
     - Nguồn gốc (liệt kê tên các đơn hàng)
     - Người dùng
     - Vị trí tài chính
     - Các dòng hóa đơn (lấy từ dữ liệu chuẩn bị của dòng lãi)
  5. Tạo hóa đơn mới từ dữ liệu đã chuẩn bị.
- Dữ liệu tự lấy: đơn vị kinh doanh và trung tâm chi phí lấy từ các dòng lãi phải trả
- Kết quả: sinh hóa đơn ở trạng thái Draft; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

Không có công thức tính riêng.

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Bấm nút Create & View Invoice | "No interest line to invoice" | [?] |
| Bấm nút Create & View Invoice | "You may not be able to invoice the interest line '%s' which is not in Confirmed state. Tips: massively confirmation action is available at Interest list views..." | [?] |
| Bấm nút Create & View Invoice | "The interest '%s' of the contract '%s' has been fully invoiced." | [?] |
| Bấm nút Create Invoices | "No interest line to invoice" | [?] |
| Bấm nút Create Invoices | "You may not be able to invoice the interest line '%s' which is not in Confirmed state. Tips: massively confirmation action is available at Interest list views..." | [?] |
| Bấm nút Create Invoices | "The interest '%s' of the contract '%s' has been fully invoiced." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [?]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Cho phép sửa | Cho phép xóa |
| :--- | :--- | :--- | :--- |
| - | - | - | - |

Chi tiết điều kiện thay đổi

*   Thêm mới: Chưa xác định [?].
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

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn vì hệ thống không có trường công ty và không có quy tắc lọc theo công ty [?]. Quyền truy cập được gộp từ quyền mẫu dữ liệu và quyền của nhóm. Quy tắc toàn cục yêu cầu thỏa mãn đồng thời tất cả điều kiện, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện. Các trường, nút và menu được ẩn hoặc hiển thị dựa trên nhóm người dùng. Một số chức năng được thực hiện vượt phân quyền để đảm bảo vận hành hệ thống. Vai trò cụ thể của người dùng chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-095 | Hệ thống kiểm tra trạng thái dòng lãi suất trước khi tạo hóa đơn, yêu cầu trạng thái Xác nhận và kiểm tra xem dòng lãi suất đã được hóa đơn đầy đủ chưa. | Việc kiểm tra này đảm bảo dữ liệu hóa đơn được tạo ra từ các dòng lãi suất hợp lệ và chưa được thanh toán. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/abstract_interest_invoicing_wizard.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là kiểm tra nghiệp vụ quan trọng. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/abstract_interest_invoicing_wizard.md](../../_tech/ke_toan_tai_chinh/abstract_interest_invoicing_wizard.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
