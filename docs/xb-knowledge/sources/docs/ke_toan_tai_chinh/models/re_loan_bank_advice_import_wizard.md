---
title: re.loan.bank.advice.import.wizard
linh_vuc: Kế toán & Tài chính
loai: wizard
model: re.loan.bank.advice.import.wizard
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# re.loan.bank.advice.import.wizard

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ nhập thông báo biến động số dư ngân hàng
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Người dùng tải mẫu nhập liệu và thực hiện nhập khẩu dữ liệu vào hệ thống
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Nút Download Template cho phép tải mẫu báo cáo ngân hàng
- [Chặn chính](#quy-tắc-chặn): Hệ thống báo lỗi nếu thiếu thư viện openpyxl trên máy chủ
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### re.loan.bank.advice.import.wizard: Nhập liệu Ủy nhiệm chi: Tại sao không tải được mẫu nhập liệu?
Cách hỏi khác: Lỗi khi bấm Download Template; Tại sao hệ thống báo lỗi openpyxl?
Hệ thống báo lỗi nếu máy chủ chưa cài đặt thư viện openpyxl. Hệ thống hiển thị thông báo lỗi và hướng dẫn người dùng tự tạo mẫu theo các cột quy định. Xem mục Nút bấm và chức năng.

#### re.loan.bank.advice.import.wizard: Nhập liệu Ủy nhiệm chi: Hệ thống tự động điền thông tin gì khi tạo mới?
Cách hỏi khác: Trường nào tự động điền?; Khi tạo mới có thông tin nào mặc định không?
Hệ thống mặc định điền trường Công ty lúc tạo mới. Xem mục Giá trị tự động điền.

#### re.loan.bank.advice.import.wizard: Chứng từ báo cáo ngân hàng: Trường Công ty có tự động điền không và có thể sửa sau khi tạo không?
Cách hỏi khác: Công ty có tự điền không?; Sửa trường Công ty được không?
Trường Công ty mặc định tính lúc tạo mới. Trường này không cho phép sửa tay.
Xem mục Giá trị tự động điền và Sửa và xóa theo trạng thái.

#### re.loan.bank.advice.import.wizard: Chứng từ báo cáo ngân hàng: Hệ thống có tạo chứng từ báo cáo ngân hàng sau khi xử lý không?
Cách hỏi khác: Có tạo báo cáo ngân hàng không?; Tạo chứng từ báo cáo ngân hàng như thế nào?
Hệ thống tạo chứng từ báo cáo ngân hàng khi thực hiện quy trình báo cáo. Trạng thái và bút toán của chứng từ này chưa xác định [?].
Xem mục Liên kết phân hệ khác.

#### re.loan.bank.advice.import.wizard: Chứng từ báo cáo ngân hàng: Ai có quyền sử dụng nút Download Template?
Cách hỏi khác: Ai được bấm nút Download Template?; Quyền sử dụng nút Download Template.
Chưa đủ dữ liệu trong tài liệu.
Xem mục Nút bấm và chức năng.

## Cấu hình trước khi dùng

Đường dẫn menu: không có.
Danh mục cần khai báo trước: Công ty.
Tham số cần bật: không có.
Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ này không có trường trạng thái.

### Quy trình nhập khẩu thông báo biến động số dư

Các bước chính của chức năng:
1. Người dùng nhấn nút Download Template để tải về mẫu nhập liệu.
2. Người dùng chuẩn bị dữ liệu theo mẫu và thực hiện nhập khẩu vào hệ thống.

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| - | - | **Download Template** | - | - |

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tải mẫu nhập liệu
1. Nhấn nút Download Template.
2. Hệ thống cung cấp tệp mẫu để chuẩn bị dữ liệu nhập liệu.

## Kịch bản minh họa

Người dùng thực hiện nhập khẩu thông báo biến động số dư từ ngân hàng bằng cách sử dụng mẫu có sẵn.

#### Nhập thông báo biến động số dư từ mẫu chuẩn
1. Người dùng nhấn nút Download Template trên phiếu nhập thông báo ngân hàng để tải về mẫu báo cáo ngân hàng.
2. Hệ thống kiểm tra thư viện trên máy chủ. Nếu không có, hệ thống hiển thị thông báo lỗi và hướng dẫn người dùng tự tạo mẫu theo các cột quy định.
3. Hệ thống tạo file Excel với tiêu đề "Bank advice", lấy tiêu đề cột dựa trên ngôn ngữ đang sử dụng.
4. Hệ thống ghi dữ liệu mẫu vào dòng thứ hai với ngày mẫu là 25/10/2026.
5. Hệ thống định dạng cột số tiền gốc và lãi là định dạng số có dấu ngăn cách hàng nghìn.
6. Hệ thống định dạng màu nền tiêu đề là màu xanh dương, chữ trắng, in đậm và điều chỉnh độ rộng cột là 28.
7. Người dùng chuẩn bị dữ liệu theo mẫu và thực hiện nhập khẩu vào hệ thống.
8. Hệ thống tạo chứng từ báo cáo ngân hàng.
9. Trạng thái của chứng từ báo cáo ngân hàng chưa xác định [?].
10. Bút toán của chứng từ báo cáo ngân hàng chưa xác định [?].

> **Lưu ý:** Người dùng cần cài đặt thư viện openpyxl trên máy chủ để hệ thống tạo mẫu tự động. Nếu không có thư viện này, hệ thống hiển thị thông báo lỗi và hướng dẫn người dùng tự tạo mẫu theo các cột quy định.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (1 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Công ty | Company | Chọn công ty quản lý dữ liệu. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Công ty | Hệ thống điền | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Không sửa tay |



## Giá trị tự động điền

Lúc tạo mới:
- Công ty: mặc định tính lúc tạo mới [Code]

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Download Template | luôn hiện | - | Tùy chỉnh Xboss | có |

#### Download Template
- Kích hoạt: nút Download Template trên phiếu nhập thông báo ngân hàng
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống kiểm tra thư viện openpyxl trên máy chủ. Nếu không có, hệ thống báo lỗi: "openpyxl must be installed on the server to generate the template. In the meantime, build it by hand with these columns: [danh sách cột]"
  2. Hệ thống lấy tiêu đề cột dựa trên ngôn ngữ đang sử dụng.
  3. Hệ thống tạo file Excel mới với tiêu đề "Bank advice".
  4. Hệ thống ghi tiêu đề cột vào dòng đầu tiên.
  5. Hệ thống ghi dữ liệu mẫu vào dòng thứ hai với ngày mẫu là 25/10/2026.
  6. Hệ thống định dạng cột số tiền gốc và lãi là định dạng số có dấu ngăn cách hàng nghìn.
  7. Hệ thống định dạng màu nền tiêu đề là màu xanh dương, chữ trắng, in đậm.
  8. Hệ thống điều chỉnh độ rộng cột là 28.
  9. Hệ thống trả về đường dẫn để tải file.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: sinh tệp đính kèm; không có bút toán
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

Không có công thức tính riêng.

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Bấm nút Download Template | "openpyxl must be installed on the server to generate the template. In the meantime, build it by hand with these columns:  %s" | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Công ty | - | Không sửa tay |

Chi tiết điều kiện:
- Không có dữ kiện về việc thêm hoặc xóa được khi nào [?].
- Không có dữ kiện về việc xóa chứng từ được ở trạng thái nào [?].

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Mức tin cậy: [Code]

### Liên kết phân hệ khác

Hệ thống thực hiện các hành động sau khi xử lý chứng từ:

Tải mẫu báo cáo
Hệ thống cho phép tải tệp đính kèm mẫu báo cáo ngân hàng.
*   Điều kiện: Người dùng cần cài đặt thư viện openpyxl trên máy chủ để hệ thống tạo mẫu tự động.
*   Hành vi: Nếu không có thư viện này, hệ thống hiển thị thông báo lỗi và hướng dẫn người dùng tự tạo mẫu theo các cột quy định.

Tạo chứng từ báo cáo ngân hàng
Hệ thống tạo chứng từ báo cáo ngân hàng khi thực hiện quy trình báo cáo.
*   Chứng từ tạo ra: Báo cáo ngân hàng.
*   Trạng thái: Chưa xác định [?].
*   Bút toán: Chưa xác định [?].

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| (không có dòng quyền riêng cho model này) | - | - | - | - |

Mức tin cậy: [?]

Hệ thống áp dụng quyền truy cập dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn vì hệ thống có trường Công ty và quy tắc lọc theo công ty. Quyền truy cập mẫu dữ liệu được gộp qua các nhóm; trong đó quy tắc toàn cục phải thỏa mãn đồng thời, còn quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện. Các trường, nút và menu được ẩn hoặc hiển thị dựa trên nhóm người dùng. Hệ thống có chức năng chạy vượt phân quyền cho các tác vụ quản trị. [?]

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/re_loan_bank_advice_import_wizard.md](../../_tech/ke_toan_tai_chinh/re_loan_bank_advice_import_wizard.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
