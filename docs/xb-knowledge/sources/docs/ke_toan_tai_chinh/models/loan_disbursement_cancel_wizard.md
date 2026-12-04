---
title: Hủy giải ngân khế ước
linh_vuc: Kế toán – Cầu nối duyệt vay
loai: wizard
model: loan.disbursement.cancel.wizard
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Hủy giải ngân khế ước

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Hủy giải ngân khế ước
- [Ai thao tác](#phân-quyền): Người dùng thuộc nhóm Người dùng khoản vay
- [Quy trình](#quy-trình): Người dùng chọn chứng từ giải ngân khế ước cần hủy và nhấn nút Confirm cancellation
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Confirm cancellation
- [Chặn chính](#quy-tắc-chặn): Hệ thống báo Enter a cancellation reason. khi lý do hủy trống
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Hủy giải ngân khế ước: Nút Confirm cancellation có tác dụng gì?
Cách hỏi khác: Nút Confirm cancellation làm gì?
Hệ thống kiểm tra lý do hủy và thực hiện hủy giải ngân với lý do đã nhập. Sau khi thực hiện, Giải ngân khế ước chuyển sang trạng thái đã hủy và ghi nhận bút toán Nợ/Có theo trường cấu hình. Xem mục Nút bấm và chức năng.

#### Hủy giải ngân khế ước: Tại sao không bấm được nút Confirm cancellation?
Cách hỏi khác: Lỗi khi bấm nút Confirm cancellation; Tại sao hệ thống báo Enter a cancellation reason?
Hệ thống yêu cầu trường Lý do hủy không được để trống. Nếu thiếu thông tin này, hệ thống sẽ báo lỗi "Enter a cancellation reason." Xem mục Quy tắc chặn.

#### Hủy giải ngân khế ước: Các trường nào là bắt buộc khi hủy?
Cách hỏi khác: Cần nhập những thông tin gì khi hủy?
Người dùng phải nhập thông tin vào các trường bắt buộc là Giải ngân và Lý do hủy. Xem mục Hướng dẫn thao tác.

#### Hủy giải ngân khế ước: Hệ thống có cho phép hoàn tác sau khi hủy không?
Cách hỏi khác: Có thể hoàn tác sau khi bấm Confirm cancellation không?
Hệ thống không hoàn tác được sau khi thực hiện nút Confirm cancellation. Xem mục Nút bấm và chức năng.

#### Hủy giải ngân khế ước: Hệ thống yêu cầu gì khi bấm nút xác nhận hủy?
Cách hỏi khác: Điều kiện bấm nút xác nhận hủy; Cần nhập gì khi hủy giải ngân?
Người dùng phải nhập Lý do hủy. Nếu để trống hệ thống báo "Enter a cancellation reason."
Xem mục Nút bấm và chức năng.

#### Hủy giải ngân khế ước: Các trường nào là bắt buộc khi thực hiện hủy?
Cách hỏi khác: Cần nhập thông tin gì khi hủy?
Người dùng phải nhập thông tin vào các trường Giải ngân và Lý do hủy.
Xem mục Hướng dẫn thao tác.

#### Hủy giải ngân khế ước: Sau khi bấm xác nhận hủy thì hệ thống xử lý thế nào?
Cách hỏi khác: Kết quả sau khi bấm nút xác nhận hủy; Hệ thống làm gì sau khi hủy?
Hệ thống kiểm tra lý do hủy và thực hiện hủy giải ngân với lý do đã nhập. Giải ngân khế ước chuyển sang trạng thái đã hủy và ghi nhận bút toán Nợ/Có theo trường cấu hình.
Xem mục Nút bấm và chức năng.

#### Hủy giải ngân khế ước: Trường Giải ngân có cho phép chỉnh sửa thủ công không?
Cách hỏi khác: Có sửa được trường Giải ngân không?
Trường Giải ngân không cho sửa tay.
Xem mục Sửa và xóa theo trạng thái.

#### Hủy giải ngân khế ước: Hệ thống có tự động điền thông tin nào không?
Cách hỏi khác: Có trường nào tự động điền không?
Không có giá trị tự động điền ngoài giá trị người dùng nhập.
Xem mục Giá trị tự động điền.

## Cấu hình trước khi dùng

Mở chứng từ tại menu: không có.
Các danh mục cần khai báo trước: Giải ngân.
Các tham số cần bật: không có.
Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ này không có trường trạng thái.

Các bước chính của chức năng:
1. Người dùng thực hiện các thao tác liên quan đến việc hủy giải ngân khế ước.
2. Người dùng nhấn nút Confirm cancellation để thực hiện việc hủy.

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| - | - | **Confirm cancellation** | - | - |

> **Lưu ý:** Hệ thống chưa xác định [?] hành vi sau khi nhấn nút **Confirm cancellation**.

## Hướng dẫn thao tác

1. Chọn chứng từ giải ngân khế ước cần hủy.
2. Nhấn nút Confirm cancellation.
3. Nhập thông tin vào các trường bắt buộc:
    - Giải ngân
    - Lý do hủy
4. Xác nhận thực hiện thao tác.

Sau khi thực hiện, hệ thống ghi nhận trạng thái hủy cho chứng từ.

> **Lưu ý:** Các trường **Giải ngân** và **Lý do hủy** là bắt buộc khi thực hiện thao tác này.

## Kịch bản minh họa

Người dùng thực hiện các bước sau để hủy giải ngân khi khách hàng thay đổi kế hoạch vay:

1. Người dùng chọn chứng từ Giải ngân khế ước cần hủy.
2. Người dùng nhập nội dung vào trường Lý do hủy.
3. Người dùng nhấn nút Confirm cancellation.
4. Hệ thống kiểm tra Lý do hủy.
5. Hệ thống thực hiện hủy giải ngân với lý do đã nhập.
6. Hệ thống chuyển trạng thái Giải ngân khế ước sang đã hủy.
7. Hệ thống ghi nhận bút toán Nợ/Có theo trường cấu hình.

Số liệu minh họa:
- Lý do hủy: Khách hàng thay đổi kế hoạch vay.
- Bút toán: Ghi nhận theo cấu hình tại trường cấu hình tương ứng.

> **Lưu ý:** Hệ thống chưa xác định [?] hành vi sau khi nhấn nút **Confirm cancellation**.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (2 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Giải ngân | Disbursement | Chọn giải ngân tương ứng. | Tùy chỉnh Xboss |
| Lý do hủy | Cancellation reason | Nhập lý do hủy giao dịch. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Giải ngân | Hệ thống điền | - | Luôn bắt buộc | Không sửa tay |
| Lý do hủy | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |



## Giá trị tự động điền

Không có giá trị tự động điền ngoài giá trị người dùng nhập. [Code+View]

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Confirm cancellation | luôn hiện | - | Tùy chỉnh Xboss | có |

#### Confirm cancellation
- Kích hoạt: nút Confirm cancellation trên Hủy giải ngân khế ước
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Lý do hủy không được để trống. Thiếu thì hệ thống báo "Enter a cancellation reason."
- Các bước xử lý:
  1. Hệ thống kiểm tra lý do hủy.
  2. Hệ thống thực hiện hủy giải ngân với lý do đã nhập.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: Giải ngân khế ước chuyển sang trạng thái đã hủy; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

Không có công thức tính riêng.

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Bấm nút Confirm cancellation | "Enter a cancellation reason." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Giải ngân | - | Không sửa tay |

Chi tiết thay đổi:
- Không có thông tin về việc thêm hoặc xóa trường khi thay đổi trạng thái.
- Không có thông tin về việc xóa chứng từ ở các trạng thái cụ thể.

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
| loan user | có | có | có | có |
| loan user | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Người dùng khoản vay có quyền Đọc, Ghi, Tạo và Xóa đối với các bản ghi liên quan đến hủy giải ngân.

Quy tắc lọc bản ghi hiện chưa có quy định cụ thể [?]. Hệ thống kiểm tra quyền truy cập dựa trên sự kết hợp giữa quyền mẫu dữ liệu và quy tắc lọc. Trong trường hợp đa công ty, hệ thống không có trường công ty trên mẫu dữ liệu và không có quy tắc lọc theo công ty.

Các trường, nút và menu không bị ẩn theo nhóm. Các chức năng chạy quyền hệ thống chưa được xác định [?]. Vai trò của người dùng trong các tác vụ cụ thể chưa được xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/loan_disbursement_cancel_wizard.md](../../_tech/ke_toan_tai_chinh/loan_disbursement_cancel_wizard.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
