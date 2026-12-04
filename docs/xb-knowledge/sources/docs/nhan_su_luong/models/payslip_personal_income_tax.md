---
title: Thuế thu nhập cá nhân
linh_vuc: Nhân sự & Lương
loai: chung_tu
model: payslip.personal.income.tax
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Thuế thu nhập cá nhân

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ Thuế thu nhập cá nhân
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): không có
- [Trường và công thức chính](#công-thức-tính): Giá trị Thuế = Cơ sở tính thuế * Thuế suất / 100
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): Hệ thống báo lỗi khi lưu thay đổi Phiếu lương hoặc Tiền tệ không khớp với loại tiền tệ của Phiếu lương
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Thuế thu nhập cá nhân: Hệ thống báo lỗi gì khi loại tiền tệ của chứng từ không khớp với Phiếu lương?
Cách hỏi khác: Lỗi Currency Discrepancy là gì; Tại sao báo lỗi tiền tệ?
Hệ thống hiển thị thông báo: "Currency Discrepancy on payslip personal income tax. It should be in the same currency as the payslip's." Xem mục Quy tắc chặn.

#### Thuế thu nhập cá nhân: Giá trị Thuế được tính toán như thế nào?
Cách hỏi khác: Công thức tính thuế; Cách tính thuế?
Giá trị Thuế được tính toán dựa trên Cơ sở tính thuế và Thuế suất theo công thức: Giá trị Thuế = Cơ sở tính thuế * Thuế suất / 100. Ví dụ: nếu Cơ sở tính thuế là 10.000.000 và Thuế suất là 10, Giá trị Thuế sẽ là 1.000.000 (số liệu minh họa). Xem mục Công thức tính.

#### Thuế thu nhập cá nhân: Có thể xóa chứng từ này không?
Cách hỏi khác: Làm sao để xóa chứng từ; Cho phép xóa không?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### Thuế thu nhập cá nhân: Khi nhấn nút Lưu, hệ thống thực hiện hành động gì?
Cách hỏi khác: Lưu chứng từ thì sao; Nút Lưu có tác dụng gì?
Hệ thống tạo mới chứng từ Thuế thu nhập cá nhân. Xem mục Tạo mới.

#### Thuế thu nhập cá nhân: Các trường nào không cho sửa sau khi lưu?
Cách hỏi khác: Những trường nào bị khóa không cho chỉnh sửa?; Có thể sửa các trường như Phiếu lương hay Thuế suất không?
Các trường Phiếu lương, Quy tắc Thuế TNCN, Chính sách thuế, Thuế Luỹ tiến, Tiền tệ, Cơ sở tính thuế, Thu nhập bị tính thuế và Thuế suất không cho phép chỉnh sửa thủ công.
Xem mục Sửa và xóa theo trạng thái.

#### Thuế thu nhập cá nhân: Hệ thống báo lỗi gì khi loại tiền tệ không khớp?
Cách hỏi khác: Tại sao báo lỗi tiền tệ?; Lỗi Currency Discrepancy là gì?
Hệ thống hiển thị thông báo "Currency Discrepancy on payslip personal income tax. It should be in the same currency as the payslip's" nếu loại tiền tệ của chứng từ không khớp với loại tiền tệ của Phiếu lương.
Xem mục Sửa và xóa theo trạng thái.

#### Thuế thu nhập cá nhân: Ai có quyền thao tác với dữ liệu này?
Cách hỏi khác: Ai được phép xem và chỉnh sửa thuế TNCN?; Quyền hạn của nhóm Nhân viên lương?
Người dùng thuộc nhóm Nhân viên lương được quyền xem, tạo, chỉnh sửa và xóa dữ liệu Thuế thu nhập cá nhân.
Xem mục Phân quyền.

#### Thuế thu nhập cá nhân: Giá trị Thuế tự động điền từ đâu?
Cách hỏi khác: Trường Giá trị Thuế lấy từ đâu?; Giá trị Thuế có tự động nhảy không?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

## Cấu hình trước khi dùng

Mở chứng từ tại: không có.
Các danh mục cần khai báo trước:
* Phiếu lương
* Quy tắc Thuế TNCN
* Thuế Luỹ tiến
* Tiền tệ
Các tham số cần bật: không có.
Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ này không có trường trạng thái.

Các bước chính của chức năng:
- [?] chưa xác định.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
1. Truy cập menu Thuế thu nhập cá nhân.
2. Nhấn nút Tạo.
3. Nhập các thông tin vào các trường bắt buộc.
4. Nhấn nút Lưu.

Kết quả: Hệ thống tạo mới chứng từ Thuế thu nhập cá nhân.

## Kịch bản minh họa

Giả sử một bản ghi có Cơ sở tính thuế là 10.000.000 và Thuế suất là 10.
Giá trị Thuế = 10.000.000 * 10 / 100 = 1.000.000 (số liệu minh họa).

Hệ thống tự điền Giá trị Thuế dựa trên Cơ sở tính thuế và Thuế suất.

Chứng từ này không có trường trạng thái.

Chưa xác định [?] các bước chính của chức năng.

Chưa xác định [?] quy tắc làm tròn.

Chưa xác định [?] Ngày tính.

Chưa xác định [?] Tỷ giá.

Chưa xác định [?] Trường hợp biên.

Chứng từ được sinh sau khi hoàn tất các bước nghiệp vụ.

Bút toán Nợ/Có được ghi nhận dựa trên các trường cấu hình của hệ thống.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (9 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Phiếu lương | Payslip | Chọn Phiếu lương để liên kết với quy tắc thuế. | Tùy chỉnh Xboss |
| Quy tắc Thuế TNCN | Personal Tax Rule | Chọn Quy tắc Thuế TNCN để áp dụng cho dòng thuế. | Tùy chỉnh Xboss |
| Chính sách thuế | Tax Policy | Chọn Chính sách thuế để xác định loại thuế. | Tùy chỉnh Xboss |
| Thuế Luỹ tiến | Tax Escalation | Chọn Quy tắc thuế TNCN lũy tiến để áp dụng. | Tùy chỉnh Xboss |
| Tiền tệ | Currency | Chọn loại Tiền tệ cho các giá trị tiền tệ. | Tùy chỉnh Xboss |
| Cơ sở tính thuế | Tax Computation Base | Nhập Cơ sở tính thuế để làm căn cứ tính thuế. | Tùy chỉnh Xboss |
| Thu nhập bị tính thuế | Taxed Income | - | Tùy chỉnh Xboss |
| Thuế suất | Tax Rate | Nhập Thuế suất để xác định tỷ lệ thuế. | Tùy chỉnh Xboss |
| Giá trị Thuế | Tax Amount | Hệ thống tự động tính Giá trị Thuế dựa trên Cơ sở tính thuế và Thuế suất. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Phiếu lương | Hệ thống điền | - | Luôn bắt buộc | Không sửa tay |
| Quy tắc Thuế TNCN | Hệ thống điền | - | Luôn bắt buộc | Không sửa tay |
| Chính sách thuế | Hệ thống điền | - | Luôn bắt buộc | Không sửa tay |
| Thuế Luỹ tiến | Hệ thống điền | - | - | Không sửa tay |
| Tiền tệ | Hệ thống điền | - | Luôn bắt buộc | Không sửa tay |
| Cơ sở tính thuế | Hệ thống điền | - | Luôn bắt buộc | Không sửa tay |
| Thu nhập bị tính thuế | Hệ thống điền | - | Luôn bắt buộc | Không sửa tay |
| Thuế suất | Hệ thống điền | - | Luôn bắt buộc | Không sửa tay |
| Giá trị Thuế | Tự tính | tự tính từ Cơ sở tính thuế, Thuế suất (có lưu) | - | Luôn sửa được |



## Giá trị tự động điền


Khi lưu (trường tính có lưu và giá trị gán thêm):
- Giá trị Thuế

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|



## Công thức tính

Giá trị Thuế được tính toán dựa trên Cơ sở tính thuế và Thuế suất.

Công thức tính:
Giá trị Thuế = Cơ sở tính thuế * Thuế suất / 100

Làm tròn:
Chưa xác định [?]

Ngày tính:
Chưa xác định [?]

Tỷ giá:
Chưa xác định [?]

Trường hợp biên:
Chưa xác định [?]

Ví dụ minh họa:
Giả sử một bản ghi có Cơ sở tính thuế là 10.000.000 và Thuế suất là 10.
Giá trị Thuế = 10.000.000 * 10 / 100 = 1.000.000 (số liệu minh họa).

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Phiếu lương, Tiền tệ | "Currency Discrepancy on payslip personal income tax. It should be in the same currency as the payslip's." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Phiếu lương | Không sửa tay | Không |
| Quy tắc Thuế TNCN | Không sửa tay | Không |
| Chính sách thuế | Không sửa tay | Không |
| Thuế Luỹ tiến | Không sửa tay | Không |
| Tiền tệ | Không sửa tay | Không |
| Cơ sở tính thuế | Không sửa tay | Không |
| Thu nhập bị tính thuế | Không sửa tay | Không |
| Thuế suất | Không sửa tay | Không |

Các trường trên không cho phép chỉnh sửa thủ công.

Xóa và sửa
Hệ thống kiểm tra sự nhất quán của loại tiền tệ. Nếu loại tiền tệ của chứng từ không khớp với loại tiền tệ của Phiếu lương, hệ thống hiển thị thông báo: "Currency Discrepancy on payslip personal income tax. It should be in the same currency as the payslip's." [Code]

Xóa chứng từ
Trạng thái cho phép xóa chứng từ chưa được xác định [?].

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
| user | có | - | - | - |
| Officer | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Nhân viên lương được quyền xem, tạo, chỉnh sửa và xóa dữ liệu Thuế thu nhập cá nhân. Quyền truy cập được gộp từ các nhóm mà người dùng tham gia; trong đó quy tắc toàn cục phải thỏa mãn đồng thời, còn quy tắc nhóm chỉ cần thỏa mãn một trong các nhóm.

Hệ thống không có quy tắc lọc theo công ty cho mẫu dữ liệu này. Các trường, nút và menu được hiển thị dựa trên quyền của nhóm người dùng. Các chức năng chạy quyền hệ thống cho phép thực hiện hành động vượt phân quyền khi cần thiết.

Vai trò của người dùng thuộc nhóm Nhân viên lương bao gồm:
- Xem, tạo, chỉnh sửa và xóa dữ liệu Thuế thu nhập cá nhân.
- [?] Các quyền khác chưa xác định.

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-109 | Trường Phiếu lương không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/payslip_personal_income_tax.md#trường) | Giữ nguyên vì trường này được thiết lập để chỉ đọc và bắt buộc nhập, nhưng không có view nào sử dụng trường này. |
| HT-NS-110 | Trường Quy tắc thuế cá nhân không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ vì trường này chỉ dùng để tính toán và lưu trữ dữ liệu. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/payslip_personal_income_tax.md#trường) | Giữ nguyên vì trường này cần thiết cho việc tính toán và lưu trữ giá trị thuế. |
| HT-NS-111 | Trường Chính sách thuế cá nhân không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/payslip_personal_income_tax.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các tính toán nội bộ hoặc các logic xử lý dữ liệu. |
| HT-NS-112 | Trường Thuế lũy kế chưa xuất hiện trên bất kỳ giao diện người dùng nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/payslip_personal_income_tax.md#trường) | Giữ nguyên. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/payslip_personal_income_tax.md](../../_tech/nhan_su_luong/payslip_personal_income_tax.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
