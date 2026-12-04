---
title: re.loan.bank.advice.import.line
linh_vuc: Kế toán & Tài chính
loai: wizard
model: re.loan.bank.advice.import.line
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# re.loan.bank.advice.import.line

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Lệnh chuyển khoản ngân hàng cho khoản vay
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Nháp chuyển sang các trạng thái lỗi tự động như Thiếu ngày tính lãi hoặc Ngày tính lãi sai định dạng
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### re.loan.bank.advice.import.line: Dòng nhập báo cho vay: Tại sao hệ thống báo Ngày tính lãi sai định dạng?
Cách hỏi khác: Lỗi định dạng ngày tính lãi; Tại sao không cho nhập ngày tính lãi?
Hệ thống tự động chuyển sang trạng thái Ngày tính lãi sai định dạng khi dữ liệu nhập vào không đúng định dạng quy định. Xem mục Quy trình.

#### re.loan.bank.advice.import.line: Dòng nhập báo cho vay: Tại sao hệ thống báo Thiếu số tài khoản?
Cách hỏi khác: Tại sao báo thiếu số tài khoản?; Lỗi số tài khoản là gì?
Hệ thống tự động chuyển sang trạng thái Thiếu số tài khoản khi trường Số tài khoản bị bỏ trống. Xem mục Quy trình.

#### re.loan.bank.advice.import.line: Dòng nhập báo cho vay: Tại sao hệ thống báo Không tìm thấy sổ nhật ký ngân hàng?
Cách hỏi khác: Tại sao báo không tìm thấy sổ nhật ký?; Lỗi sổ nhật ký ngân hàng?
Hệ thống tự động chuyển sang trạng thái Không tìm thấy sổ nhật ký ngân hàng khi hệ thống không tìm thấy sổ nhật ký ngân hàng tương ứng. Xem mục Quy trình.

#### re.loan.bank.advice.import.line: Dòng nhập báo cho vay: Tại sao hệ thống báo Mã nội bộ đã được import?
Cách hỏi khác: Tại sao báo mã nội bộ đã import?; Lỗi mã nội bộ?
Hệ thống tự động chuyển sang trạng thái Mã nội bộ đã được import khi mã nội bộ đã tồn tại trong hệ thống. Xem mục Quy trình.

#### re.loan.bank.advice.import.line: Dòng nhập báo cho vay: Tại sao không thể sửa Ngày tính lãi khi ở trạng thái Thiếu ngày tính lãi?
Cách hỏi khác: Tại sao không cho sửa ngày tính lãi?; Lỗi không sửa được ngày tính lãi?
Hệ thống không cho phép sửa tay trường Ngày tính lãi khi chứng từ ở trạng thái Thiếu ngày tính lãi. Xem mục Sửa và xóa theo trạng thái.

#### re.loan.bank.advice.import.line: Dòng nhập báo cho vay: Tại sao không thể sửa Số tài khoản khi ở trạng thái Nhiều sổ nhật ký ngân hàng cùng khớp?
Cách hỏi khác: Tại sao không cho sửa số tài khoản?; Lỗi không sửa được số tài khoản?
Hệ thống không cho phép sửa tay trường Số tài khoản khi chứng từ ở trạng thái Nhiều sổ nhật ký ngân hàng cùng khớp. Xem mục Sửa và xóa theo trạng thái.

#### re.loan.bank.advice.import.line: Tại sao không thể sửa số tài khoản khi hệ thống báo thiếu số tài khoản?
**Cách hỏi khác:** Sửa số tài khoản lỗi, không sửa được số tài khoản
Hệ thống không cho phép sửa tay trường Số tài khoản khi ở trạng thái Thiếu số tài khoản. Xem mục Sửa và xóa theo trạng thái.

#### re.loan.bank.advice.import.line: Tại sao không thể sửa mã nội bộ khi hệ thống báo mã nội bộ đã được import?
**Cách hỏi khác:** Sửa mã nội bộ lỗi, không sửa được mã nội bộ
Hệ thống không cho phép sửa tay trường Mã nội bộ khi ở trạng thái Mã nội bộ đã được import. Xem mục Sửa và xóa theo trạng thái.

#### re.loan.bank.advice.import.line: Tại sao không thể sửa sổ nhật ký khi mã nội bộ đã được import?
**Cách hỏi khác:** Sửa sổ nhật ký lỗi, không sửa được sổ nhật ký
Hệ thống không cho phép sửa tay trường Sổ nhật ký khi ở trạng thái Mã nội bộ đã được import. Xem mục Sửa và xóa theo trạng thái.

#### re.loan.bank.advice.import.line: Tại sao không thể sửa tài khoản ngân hàng khi mã nội bộ đã được import?
**Cách hỏi khác:** Sửa tài khoản ngân hàng lỗi, không sửa được tài khoản ngân hàng
Hệ thống không cho phép sửa tay trường Tài khoản ngân hàng khi ở trạng thái Mã nội bộ đã được import. Xem mục Sửa và xóa theo trạng thái.

## Cấu hình trước khi dùng

Đường dẫn menu: không có.
Danh mục cần khai báo trước:
- Note Id
- Sổ nhật ký
- Tài khoản ngân hàng
Tham số cần bật: không có.
Cách cấp số chứng từ: không có.

## Quy trình

Nháp -> Thiếu ngày tính lãi / Ngày tính lãi sai định dạng / Chưa có lịch lãi / Thiếu số tài khoản / Không tìm thấy sổ nhật ký ngân hàng / Nhiều sổ nhật ký ngân hàng cùng khớp / Ngày tính lãi khớp nhiều kỳ / Mã nội bộ đã được import

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Nháp | Thiếu ngày tính lãi | Tự động | - | Ngày tính lãi trống |
| Nháp | Ngày tính lãi sai định dạng | Tự động | - | Ngày tính lãi sai định dạng |
| Nháp | Chưa có lịch lãi | Tự động | - | Chưa có lịch lãi |
| Nháp | Thiếu số tài khoản | Tự động | - | Số tài khoản trống |
| Nháp | Không tìm thấy sổ nhật ký ngân hàng | Tự động | - | Không tìm thấy sổ nhật ký ngân hàng |
| Nháp | Nhiều sổ nhật ký ngân hàng cùng khớp | Tự động | - | Nhiều sổ nhật ký ngân hàng cùng khớp |
| Nháp | Ngày tính lãi khớp nhiều kỳ | Tự động | - | Ngày tính lãi khớp nhiều kỳ |
| Nháp | Mã nội bộ đã được import | Tự động | - | Mã nội bộ đã được import |

## Hướng dẫn thao tác

Vì dữ kiện cung cấp cho chứng từ **Lệnh chuyển khoản ngân hàng cho khoản vay** không chứa thông tin về nút, số chứng từ, trường bắt buộc, menu và các bước thao tác cụ thể, các nội dung dưới đây chưa xác định [?].

### Tạo mới
1. Truy cập vào menu chưa xác định [?].
2. Thực hiện các bước chưa xác định [?].
3. Kết quả sau khi thực hiện chưa xác định [?].

## Kịch bản minh họa

Mức tin cậy: [Code]

### Nhập dữ liệu thiếu ngày tính lãi
Người dùng thực hiện nhập dữ liệu vào dòng nhập ngân hàng. Hệ thống tự động chuyển trạng thái từ Nháp sang Thiếu ngày tính lãi khi trường Ngày tính lãi trống [Code].

Kịch bản minh họa:
1. Người dùng nhập dữ liệu với các thông tin cơ bản nhưng để trống Ngày tính lãi.
2. Hệ thống kiểm tra và chuyển trạng thái sang Thiếu ngày tính lãi.
3. Người dùng bổ sung Ngày tính lãi hợp lệ.
4. Hệ thống kiểm tra các điều kiện khác như Số tài khoản, Sổ nhật ký ngân hàng và Mã nội bộ.
5. Nếu các điều kiện khác đều hợp lệ, hệ thống chuyển sang trạng thái tiếp theo.

Số liệu minh họa:
- Số tài khoản: 123456789
- Sổ nhật ký ngân hàng: [?]
- Mã nội bộ: [?]

Chứng từ và bút toán:
- Chứng từ được sinh: [?]
- Bút toán: [?]

### Nhập dữ liệu thiếu số tài khoản
Người dùng nhập dữ liệu vào dòng nhập ngân hàng. Hệ thống tự động chuyển trạng thái từ Nháp sang Thiếu số tài khoản khi trường Số tài khoản trống [Code].

Kịch bản minh họa:
1. Người dùng nhập dữ liệu nhưng không nhập Số tài khoản.
2. Hệ thống kiểm tra và chuyển trạng thái sang Thiếu số tài khoản.
3. Người dùng nhập Số tài khoản hợp lệ.
4. Hệ thống kiểm tra các điều kiện khác như Ngày tính lãi, Sổ nhật ký ngân hàng và Mã nội bộ.
5. Nếu các điều kiện khác đều hợp lệ, hệ thống chuyển sang trạng trị tiếp theo.

Số liệu minh họa:
- Ngày tính lãi: 01/01/2024
- Sổ nhật ký ngân hàng: [?]
- Mã nội bộ: [?]

Chứng từ và bút toán:
- Chứng từ được sinh: [?]
- Bút toán: [?]

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (9 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Note Id | Note Id | - | Tùy chỉnh Xboss |
| Ngày tính lãi | Interest date | - | Tùy chỉnh Xboss |
| Số tiền gốc | Principal | - | Tùy chỉnh Xboss |
| Số tiền lãi | Interest | - | Tùy chỉnh Xboss |
| Số tài khoản | Bank account number | - | Tùy chỉnh Xboss |
| Mã nội bộ | Internal note | - | Tùy chỉnh Xboss |
| Sổ nhật ký | Journal | - | Tùy chỉnh Xboss |
| Tài khoản ngân hàng | Bank account | - | Tùy chỉnh Xboss |
| Status | Status | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Note Id | Người dùng nhập | - | - | Luôn sửa được |
| Ngày tính lãi | Hệ thống điền | - | - | Không sửa tay |
| Số tiền gốc | Người dùng nhập | - | - | Luôn sửa được |
| Số tiền lãi | Người dùng nhập | - | - | Luôn sửa được |
| Số tài khoản | Hệ thống điền | - | - | Không sửa tay |
| Mã nội bộ | Hệ thống điền | - | - | Không sửa tay |
| Sổ nhật ký | Hệ thống điền | - | - | Không sửa tay |
| Tài khoản ngân hàng | Hệ thống điền | - | - | Không sửa tay |
| Status | Người dùng nhập | - | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Status:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Thiếu ngày tính lãi | - |
| Ngày tính lãi sai định dạng | - |
| Chưa có lịch lãi | - |
| Thiếu số tài khoản | - |
| Không tìm thấy sổ nhật ký ngân hàng | - |
| Nhiều sổ nhật ký ngân hàng cùng khớp | - |
| Ngày tính lãi khớp nhiều kỳ | - |
| Mã nội bộ đã được import | - |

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

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Ngày tính lãi | Thiếu ngày tính lãi | Không sửa tay |
| Ngày tính lãi | Ngày tính lãi sai định dạng | Không sửa tay |
| Ngày tính lãi | Chưa có lịch lãi | Không sửa tay |
| Số tài khoản | Thiếu số tài khoản | Không sửa tay |
| Số tài khoản | Không tìm thấy sổ nhật ký ngân hàng | Không sửa tay |
| Số tài khoản | Nhiều sổ nhật ký ngân hàng cùng khớp | Không sửa tay |
| Số tài khoản | Ngày tính lãi khớp nhiều kỳ | Không sửa tay |
| Mã nội bộ | Mã nội bộ đã được import | Không sửa tay |
| Sổ nhật ký | Mã nội bộ đã được import | Không sửa tay |
| Tài khoản ngân hàng | Mã nội bộ đã được import | Không sửa tay |

Chi tiết thêm/xóa:
Chưa xác định [?].

Xóa chứng từ:
Chưa xác định [?].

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

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-183 | Trường Ghi chú không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/re_loan_bank_advice_import_line.md#trường) | Giữ nguyên. |
| HT-KT-184 | Trường Ngày lãi suất không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/re_loan_bank_advice_import_line.md#trường) | Giữ nguyên vì trường này có thể được sử dụng trong các tiến trình xử lý ngầm. |
| HT-KT-185 | Trường Gốc chưa xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/re_loan_bank_advice_import_line.md#trường) | Giữ nguyên. |
| HT-KT-186 | Trường Lãi suất không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/re_loan_bank_advice_import_line.md#trường) | Giữ nguyên vì trường này có thể được sử dụng trong các xử lý logic nội bộ. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/re_loan_bank_advice_import_line.md](../../_tech/ke_toan_tai_chinh/re_loan_bank_advice_import_line.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
