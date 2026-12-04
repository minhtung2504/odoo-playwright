---
title: approval.support.change.data.wizard
linh_vuc: -
loai: wizard
model: approval.support.change.data.wizard
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# approval.support.change.data.wizard

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): không có
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Người dùng mở cửa sổ chức năng và nhấn nút Apply để hệ thống cập nhật dữ liệu.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Nút Apply lọc các dòng mới để xác định chứng từ chi phí và cập nhật dữ liệu bút toán.
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### approval.support.change.data.wizard: apply.action.data.mapping: Các trường dữ liệu nào được giữ nguyên khi bấm Apply?
Cách hỏi khác: Dữ liệu nào không thay đổi khi cập nhật?; Các trường nào giữ nguyên từ chứng từ chi phí?
Ngày đến hạn, Tên và Đơn giá được giữ nguyên từ chứng từ chi phí. Ngày, Ngày ghi sổ và Tham chiếu được lấy từ dòng mới. Số tiền gốc được tính toán dựa trên loại tiền tệ và số dư của dòng mới. Xem mục Apply.

#### approval.support.change.data.wizard: apply.action.multi.line: Hệ thống xử lý thế nào nếu dòng có dữ liệu nhiều dòng mới?
Cách hỏi khác: Nếu có nhiều dòng mới thì xử lý ra sao?
Nếu chứng từ chi phí có các dòng bút toán thanh toán, hệ thống loại bỏ việc đối chiếu của các dòng này. Hệ thống cập nhật danh sách dòng bút toán mới cho chứng từ chi phí. Xem mục Apply.

#### approval.support.change.data.wizard: apply.action.single.line: Hệ thống xử lý thế nào nếu dòng có dữ liệu dòng mới đơn lẻ?
Cách hỏi khác: Nếu chỉ có một dòng mới thì xử lý thế nào?
Hệ thống loại bỏ việc đối chiếu của dòng bút toán cũ và cập nhật dòng bút toán mới cho chứng từ chi phí. Nếu có dòng bút toán cũ và dòng mới đơn lẻ, hệ thống thực hiện thay đổi liên kết trong thanh toán và thực hiện đối chiếu dòng bút toán mới. Xem mục Apply.

#### approval.support.change.data.wizard: apply.action.result: Kết quả sau khi nhấn nút Apply là gì?
Cách hỏi khác: Nhấn Apply xong thì kết quả thế nào?
Chứng từ chi phí được cập nhật dữ liệu và bút toán Nợ/Có được cập nhật theo trường cấu hình. Xem mục Apply.

#### approval.support.change.data.wizard: apply.action.rollback: Có thể hoàn tác sau khi bấm Apply không?
Cách hỏi khác: Có thể hủy bỏ thay đổi sau khi bấm Apply không?
Không hoàn tác được. Xem mục Apply.

#### approval.support.change.data.wizard: Số tiền gốc được tính toán như thế nào?
Cách hỏi khác: Cách tính số tiền gốc; công thức tính số tiền gốc
Số tiền gốc được tính toán dựa trên loại tiền tệ và số dư của dòng mới. Chưa có ví dụ số liệu minh họa trong tài liệu. Xem mục Nút bấm và chức năng.

#### approval.support.change.data.wizard: Hệ thống cập nhật những thông tin nào khi nhấn nút Apply?
Cách hỏi khác: Nút Apply làm gì; cập nhật những gì
Hệ thống cập nhật Ngày, Ngày ghi sổ, Tham chiếu, Số tiền gốc và danh sách dòng bút toán mới cho chứng từ chi phí. Các trường Ngày đến hạn, Tên, Đơn giá được giữ nguyên từ chứng từ chi phí. Xem mục Nút bấm và chức năng.

#### approval.support.change.data.wizard: Hệ thống xử lý thế nào nếu dòng có dữ liệu nhiều dòng mới?
Cách hỏi khác: Xử lý nhiều dòng mới như thế nào; nếu có nhiều dòng mới thì sao
Nếu chứng từ chi phí có các dòng bút toán thanh toán, hệ thống loại bỏ việc đối chiếu của các dòng này. Hệ thống cập nhật danh sách dòng bút toán mới cho chứng từ chi phí. Xem mục Nút bấm và chức năng.

#### approval.support.change.data.wizard: Ai có quyền thực hiện thay đổi dữ liệu hỗ trợ phê duyệt?
Cách hỏi khác: Ai được làm; quyền thực hiện
Nhóm người dùng có quyền Đọc, Ghi, Tạo và Xóa đối với chức năng Thay đổi dữ liệu hỗ trợ phê duyệt. Các quyền khác và chức năng cụ thể của từng vai trò chưa xác định [?]. Xem mục Phân quyền.

## Cấu hình trước khi dùng

Mức tin cậy: [?]

### Cấu hình trước khi dùng

Đường dẫn menu: không có.
Danh mục cần khai báo trước: không có.
Tham số cần bật: không có.
Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ này không có trường trạng thái.

### Quy trình thực hiện
1. Người dùng mở cửa sổ chức năng để thực hiện thay đổi dữ liệu.
2. Nhấn nút Apply để thực hiện yêu cầu.
3. Hệ thống thực hiện xử lý sau khi nhấn nút.

> **Lưu ý:** Hệ thống chưa xác định hành vi cụ thể sau khi nhấn nút [?].

## Hướng dẫn thao tác

1. Nhấn nút Apply.
2. Hệ thống thực hiện xử lý thay đổi dữ liệu.

Kết quả: Hệ thống cập nhật dữ liệu theo yêu cầu.

## Kịch bản minh họa

Người dùng thực hiện thay đổi dữ liệu cho một dòng có dữ liệu dòng mới đơn lẻ.

1. Người dùng mở cửa sổ chức năng và nhập thông tin cho dòng mới.
2. Người dùng nhấn nút Apply.
3. Hệ thống xác định chứng từ chi phí tương ứng và dòng bút toán cũ.
4. Hệ thống chuẩn bị dữ liệu cập nhật:
   - Ngày đến hạn, Tên, Đơn giá giữ nguyên từ chứng từ chi phí.
   - Ngày, Ngày ghi sổ, Tham chiếu lấy từ dòng mới.
   - Số tiền gốc tính toán dựa trên loại tiền tệ và số dư của dòng mới.
5. Hệ thống loại bỏ việc đối chiếu của dòng bút toán cũ và cập nhật dòng bút toán mới cho chứng từ chi phí.
6. Hệ thống ghi dữ liệu cập nhật vào chứng từ chi phí.
7. Hệ thống thực hiện thay đổi liên kết trong thanh toán và đối chiếu dòng bút toán mới.

Số liệu minh họa:
- Dòng mới có Số tiền gốc là 1.000.000.
- Hệ thống cập nhật chứng từ chi phí với Số tiền gốc là 1.000.000.
- Bút toán Nợ/Có được ghi nhận theo trường cấu hình.

### Kịch bản cập nhật dòng bút toán nhiều dòng mới

Người dùng thực hiện thay đổi dữ liệu cho một dòng có dữ liệu nhiều dòng mới.

1. Người dùng mở cửa sổ chức năng và nhập thông tin cho các dòng mới.
2. Người dùng nhấn nút Apply.
3. Hệ thống xác định chứng từ chi phí tương ứng và dòng bút toán cũ.
4. Hệ thống chuẩn bị dữ liệu cập nhật:
   - Ngày đến hạn, Tên, Đơn giá giữ nguyên từ chứng từ chi phí.
   - Ngày, Ngày ghi sổ, Tham chiếu lấy từ dòng mới.
   - Số tiền gốc tính toán dựa trên loại tiền tệ và số dư của dòng mới.
5. Vì chứng từ chi phí có các dòng bút toán thanh toán, hệ thống loại bỏ việc đối chiếu của các dòng này.
6. Hệ thống cập nhật danh sách dòng bút toán mới cho chứng từ chi phí.
7. Hệ thống ghi dữ liệu cập nhật vào chứng từ chi phí.

Số liệu minh họa:
- Các dòng mới có tổng Số tiền gốc là 2.000.000.
- Hệ thống cập nhật chứng từ chi phí với tổng Số tiền gốc là 2.000.000.
- Bút toán Nợ/Có được ghi nhận theo trường cấu hình.

## Các trường

Chưa tìm thấy bản dịch tiếng Việt của module; hai cột nhãn dùng chuỗi gốc trong mã nguồn.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (1 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Lines | Lines | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Lines | Người dùng nhập | - | - | Luôn sửa được |



## Giá trị tự động điền

Không có giá trị tự động điền ngoài giá trị người dùng nhập. [Code+View]

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Apply | luôn hiện | - | Tùy chỉnh Xboss | có |

#### Apply
- Kích hoạt: nút Apply trên cửa sổ thay đổi dữ liệu
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống lọc các dòng có dữ liệu dòng mới hoặc các dòng mới.
  2. Với mỗi dòng thỏa mãn điều kiện, hệ thống xác định chứng từ chi phí tương ứng.
  3. Hệ thống xác định dòng bút toán cũ của chứng từ chi phí.
  4. Hệ thống chuẩn bị dữ liệu cập nhật bao gồm:
     - Ngày đến hạn: giữ nguyên từ chứng từ chi phí.
     - Tên: giữ nguyên từ chứng từ chi phí.
     - Đơn giá: giữ nguyên từ chứng từ chi phí.
     - Ngày: lấy từ Ngày hóa đơn hoặc Ngày của dòng mới.
     - Ngày ghi sổ: lấy từ Ngày của dòng mới.
     - Tham chiếu: lấy từ Tham chiếu hoặc Tên bút toán của dòng mới hoặc "/".
     - Số tiền gốc: tính toán dựa trên loại tiền tệ và số dư của dòng mới.
  5. Nếu dòng có dữ liệu dòng mới đơn lẻ:
     - Hệ thống loại bỏ việc đối chiếu của dòng bút toán cũ.
     - Hệ thống cập nhật dòng bút toán mới cho chứng từ chi phí.
  6. Nếu dòng có dữ liệu nhiều dòng mới:
     - Nếu chứng từ chi phí có các dòng bút toán thanh toán, hệ thống loại bỏ việc đối chiếu của các dòng này.
     - Hệ thống cập nhật danh sách dòng bút toán mới cho chứng từ chi phí.
  7. Hệ thống thực hiện ghi dữ liệu cập nhật vào chứng từ chi phí.
  8. Nếu có dòng bút toán cũ và dòng mới đơn lẻ, hệ thống thực hiện thay đổi liên kết trong thanh toán và thực hiện đối chiếu dòng bút toán mới.
- Dữ liệu tự lấy: Ngày đến hạn, Tên, Đơn giá lấy từ chứng từ chi phí; Ngày, Ngày ghi sổ, Tham chiếu, Số tiền gốc lấy từ dòng mới
- Kết quả: chứng từ chi phí được cập nhật dữ liệu; bút toán Nợ/Có theo trường cấu hình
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

Chi tiết điều kiện thay đổi

*   Thêm/Sửa: Chưa xác định [?].
*   Xóa: Chưa xác định [?].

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
| Approval Support Change Data | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn nếu mẫu dữ liệu có trường công ty và có quy tắc lọc theo công ty. Quyền truy cập mẫu dữ liệu được gộp qua nhóm người dùng; các quy tắc toàn cục phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện. Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng được gán. Hệ thống hỗ trợ các chức năng chạy vượt phân quyền cho các tác vụ đặc thù.

Nhóm người dùng có quyền Đọc, Ghi, Tạo và Xóa đối với chức năng Thay đổi dữ liệu hỗ trợ phê duyệt. Các quyền khác và chức năng cụ thể của từng vai trò chưa xác định [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Lines | Danh sách dòng con của chứng từ | - |

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/approval_support_change_data_wizard.md](../../_tech/ke_toan_tai_chinh/approval_support_change_data_wizard.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
