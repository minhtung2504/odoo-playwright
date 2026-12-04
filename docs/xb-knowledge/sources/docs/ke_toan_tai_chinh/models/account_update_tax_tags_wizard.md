---
title: Công cụ cập nhật thẻ thuế
linh_vuc: Kế toán & Tài chính
loai: wizard
model: account.update.tax.tags.wizard
do_tin_cay: Code+View
cap_nhat: 2026-11-26
---
# Công cụ cập nhật thẻ thuế

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-26 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): -
- [Ai thao tác](#phân-quyền): -
- [Quy trình](#quy-trình): -
- [Trường và công thức chính](#công-thức-tính): -
- [Nút chính](#nút-bấm-và-chức-năng): -
- [Chặn chính](#quy-tắc-chặn): -
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): -

## Hỏi đáp nhanh

#### Nút Update trên Công cụ cập nhật thẻ thuế làm gì?
Cách hỏi khác: -
Nút Update có tác dụng gì; Bấm Update thì hệ thống làm gì?
Hệ thống kiểm tra số lượng thuế con của các thuế cha. Hệ thống cập nhật quan hệ giữa các dòng bút toán và thẻ thuế dựa trên cấu hình thuế hiện tại. Hệ thống thực hiện cập nhật các dòng bút toán có ngày từ ngày bắt đầu được chọn. Xem mục Nút bấm và chức năng.

#### Công cụ cập nhật thẻ thuế: Các trường bắt buộc khi cập nhật thẻ thuế là gì?
Cách hỏi khác: -
Cần nhập những trường nào; Trường bắt buộc là gì?
Người dùng phải nhập các trường Công ty và Bắt đầu từ. Xem mục Cập nhật thẻ thuế.

#### Công cụ cập nhật thẻ thuế: Hệ thống tự động điền thông tin nào khi tạo mới?
Cách hỏi khác: -
Thông tin nào tự động điền; Khi tạo mới có gì tự động?
Hệ thống mặc định tính trường Công ty lúc tạo mới. Xem mục Giá trị tự động điền.

#### Công cụ cập nhật thẻ thuế có trạng thái không?
Cách hỏi khác: -
Trạng thái của công cụ cập nhật thẻ thuế; Có trạng thái nào không?
Công cụ cập nhật thẻ thuế không có trạng thái. Xem mục Quy trình.

#### Công cụ cập nhật thẻ thuế: Có thể sửa trường Công ty bằng tay không?
Cách hỏi khác: -
Có sửa được trường Công ty không?
Không sửa tay được trường Công ty. Xem mục Sửa và xóa theo trạng thái.

#### Công cụ cập nhật thẻ thuế: trường Công ty có thể sửa sau khi lưu không?
Cách hỏi khác: sửa trường Công ty, chỉnh sửa Công ty
Trường Công ty không cho phép sửa tay.
Xem mục Sửa và xóa theo trạng thái.

#### Công cụ cập nhật thẻ thuế: nút Update xử lý như thế nào?
Cách hỏi khác: nút Update làm gì, quy trình nút Update
Hệ thống kiểm tra số lượng thuế con của các thuế cha. Nếu số lượng thuế con lớn hơn số lượng thuế con của các thuế cha hiện tại, hệ thống báo "Update with children taxes that are child of multiple parents is not supported." Hệ thống cập nhật quan hệ giữa các dòng bút toán và thẻ thuế dựa trên cấu hình thuế hiện tại. Hệ thống thực hiện cập nhật các dòng bút toán có ngày từ ngày bắt đầu được chọn.
Xem mục Nút bấm và chức năng.

#### Công cụ cập nhật thẻ thuế: trường Công ty tự động điền như thế nào?
Cách hỏi khác: tự động điền Công ty, mặc định Công ty
Trường Công ty mặc định tính lúc tạo mới.
Xem mục Giá trị tự động điền.

## Cấu hình trước khi dùng

không có

## Quy trình

Công cụ cập nhật thẻ thuế không có trạng thái.

Các bước chính của chức năng:
1. Người dùng mở công cụ cập nhật thẻ thuế.
2. Người dùng nhấn nút Update để thực hiện cập nhật.
3. Hệ thống thực hiện cập nhật thẻ thuế.
4. Kết quả cập nhật sau khi nhấn nút Update chưa xác định [?].

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Cập nhật thẻ thuế

1. Chọn công cụ cập nhật thẻ thuế cần chỉnh sửa.
2. Nhấn nút Update.
3. Hệ thống cập nhật thông tin.

Kết quả: Thông tin thẻ thuế được cập nhật.

> **Lưu ý:** Các trường **Công ty** và **Bắt đầu từ** là bắt buộc phải nhập.

## Kịch bản minh họa

Người dùng mở Công cụ cập nhật thẻ thuế và nhấn nút Update. Hệ thống kiểm tra số lượng thuế con của các thuế cha. Nếu số lượng thuế con lớn hơn số lượng thuế con của các thuế cha hiện tại, hệ thống hiển thị thông báo "Update with children taxes that are child of multiple parents is not supported." [Code]

### Kịch bản cập nhật thẻ thuế thành công
Người dùng mở Công cụ cập nhật thẻ thuế và nhấn nút Update. Hệ thống thực hiện các bước sau:
1. Hệ thống cập nhật quan hệ giữa các dòng bút toán và thẻ thuế dựa trên cấu hình thuế hiện tại.
2. Hệ thống thực hiện cập nhật các dòng bút toán có ngày từ ngày bắt đầu được chọn.

Kết quả cập nhật sau khi nhấn nút Update chưa xác định [?].
Dữ liệu tự lấy chưa xác định [?].
Người được phép chạy và điều kiện trước khi thực hiện chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (3 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Công ty | Company Id | Chọn công ty quản lý dữ liệu. | Chuẩn Odoo |
| Bắt đầu từ | Starting from | Chọn ngày bắt đầu cập nhật dữ liệu. | Chuẩn Odoo |
| Hiển thị cảnh báo ngày khoá sổ | Display Lock Date Warning | Hiển thị cảnh báo khi ngày chọn nằm trong kỳ đã khóa. | Chuẩn Odoo |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Công ty | Hệ thống điền | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Không sửa tay |
| Bắt đầu từ | Tự tính | tự tính từ Công ty (có lưu) | Luôn bắt buộc | Luôn sửa được |
| Hiển thị cảnh báo ngày khoá sổ | Tự tính | tự tính từ Bắt đầu từ | - | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Công ty: mặc định tính lúc tạo mới [Code]

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Bắt đầu từ

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Update | luôn hiện | - | Chuẩn Odoo | có |

#### Update
- Kích hoạt: nút Update trên Công cụ cập nhật thẻ thuế
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống kiểm tra số lượng thuế con của các thuế cha. Nếu số lượng thuế con lớn hơn số lượng thuế con của các thuế cha hiện tại, hệ thống báo "Update with children taxes that are child of multiple parents is not supported."
  2. Hệ thống cập nhật quan hệ giữa các dòng bút toán và thẻ thuế dựa trên cấu hình thuế hiện tại.
  3. Hệ thống thực hiện cập nhật các dòng bút toán có ngày từ ngày bắt đầu được chọn.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: cập nhật quan hệ giữa dòng bút toán và thẻ thuế; chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Bấm nút Update | "Update with children taxes that are child of multiple parents is not supported." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Công ty | - | Không sửa tay |

Chi tiết điều kiện chỉnh sửa và xóa

*   Thêm mới: Chưa xác định [?]
*   Xóa: Chưa xác định [?]
*   Xóa chứng từ: Chưa xác định [?]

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
| Billing Administrator | có | có | có | - |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn vì hệ thống có trường công ty và quy tắc lọc theo công ty. Quyền truy cập được gộp từ quyền mẫu dữ liệu và quyền từ các nhóm kế thừa. Các quy tắc lọc toàn cục phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện. Các trường, nút và menu được ẩn hoặc hiển thị dựa trên nhóm người dùng. Hệ thống có chức năng chạy vượt phân quyền cho các tác vụ quản trị. Vai trò Quản lý kế toán có quyền xem, tạo và chỉnh sửa đối với các bản ghi liên quan đến cập nhật thẻ thuế [Code]. Các quyền khác của vai trò này chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/account_update_tax_tags_wizard.md](../../_tech/ke_toan_tai_chinh/account_update_tax_tags_wizard.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
