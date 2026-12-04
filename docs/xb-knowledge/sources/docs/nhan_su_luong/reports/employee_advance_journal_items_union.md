---
title: Employee Advance Journal Items Union
linh_vuc: Nhân sự & Lương
loai: bao_cao
bao_cao: -
report_id: xb_hr_expense_advance_opening:employee.advance.union
do_tin_cay: Code
cap_nhat: 2026-12-02
nguon: ollama
---
# Employee Advance Journal Items Union

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-02 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: Phân tích (SQL view).

## 1. Báo cáo dùng để làm gì
Báo cáo dùng để tổng hợp và phân tích các khoản tạm ứng của nhân viên còn tồn đọng. Bộ phận Nhân sự và Kế toán sử dụng báo cáo này để theo dõi số dư chưa đối chiếu từ các bút toán và chứng từ tạm ứng. Dữ liệu được lấy từ các dòng bút toán có số dư còn lại khác không và các chứng từ tạm ứng đã hoàn tất nhưng vẫn còn số tiền cần đối chiếu.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| [?] Chưa tìm thấy menu mở báo cáo | - |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng bảng phân tích (SQL view). Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
Báo cáo mở dạng phân tích: dùng ô tìm kiếm, bộ lọc và nhóm theo các trường ở mục 7. Không có màn hình chọn điều kiện riêng.

## 5. Dữ liệu nào được đưa vào
Dữ liệu được đưa vào báo cáo bao gồm:

*   Dữ liệu từ các dòng bút toán kế toán (`account.move.line`) có trạng thái đã ghi sổ (`posted`), có số tiền bên Nợ lớn hơn 0, số dư còn lại khác 0 và thuộc loại tài khoản phải thu hoặc phải trả.
*   Dữ liệu từ các chứng từ Tạm ứng nhân viên (`employee.advance`) có trạng thái đã hoàn tất (`done`) và số tiền còn lại cần đối soát lớn hơn 0.
*   Các dòng bút toán kế toán được chọn nếu không có mã thanh toán hoặc có mã thanh toán nhưng mã thanh toán đó không liên kết với bất kỳ chứng từ tạm ứng nào.
*   Dữ liệu được lọc theo công ty, khoảng ngày và loại tài khoản dựa trên cấu hình của báo cáo.
*   Các dòng bút toán có trạng thái khác `posted` hoặc có số tiền bên Nợ bằng 0 bị loại bỏ.
*   Các dòng bút toán thuộc loại tài khoản không phải là tài khoản phải thu hoặc phải trả bị loại bỏ.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị danh sách các bút toán và khoản tạm ứng của nhân viên. Dữ liệu được nhóm và hiển thị dựa trên các thông tin sau:

Phạm vi dữ liệu
Báo cáo bao gồm các dòng có số dư còn lại khác 0 và thuộc loại tài khoản tài sản phải thu hoặc nợ phải trả. Hệ thống lọc các bút toán đã được ghi nhận (posted) và có số tiền bên Nợ lớn hơn 0.

Các thành phần dữ liệu
Báo cáo kết hợp dữ liệu từ hai nguồn:
*   Bút toán tài khoản: Lấy từ các dòng bút toán có liên quan đến khoản tạm ứng nhưng chưa được gán cho khoản tạm ứng cụ thể hoặc chưa có thông tin thanh toán.
*   Khoản tạm ứng: Lấy từ các khoản tạm ứng đã hoàn thành (done) và còn số tiền cần đối soát.

Thứ tự sắp xếp
Dữ liệu được sắp xếp theo các tiêu chí sau:
*   Ngày: Sắp xếp theo ngày của bút toán hoặc ngày đến hạn trả.
*   Số hiệu: Sắp xếp theo số hiệu của bút toán hoặc tên của khoản tạm ứng.

Vị trí dòng tổng
Dòng tổng được hiển thị ở cuối báo cáo để tổng hợp số dư còn lại của các khoản tạm ứng và bút toán liên quan.

Lưu ý:
> **Lưu ý:** Báo cáo này sử dụng SQL view để tổng hợp dữ liệu từ bảng bút toán và bảng khoản tạm ứng. Các dòng từ bảng khoản tạm ứng sẽ được hiển thị với ID âm để phân biệt với các bút toán tài khoản.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Số hóa đơn/chứng từ | Reference | `name` | Số của bút toán kế toán. | Lấy từ trường name của bút toán. | Số hóa đơn/chứng từ (name) | [Code] |
| Số | Number | `number` | Số của bút toán hoặc số của khoản vay. | Lấy từ trường move_name của bút toán hoặc trường name của khoản vay. Nếu là bút toán, lấy move_name. Nếu là khoản vay, lấy name. | Số (number) | [Code] |
| Nguồn | Source | `reference` | Cột này luôn để trống. | Giá trị mặc định là NULL. | Nguồn (reference) | [Code] |
| Đối tượng thụ hưởng | Partner | `partner_id` | Đối tượng nhận tiền hoặc đối tượng liên quan. | Lấy từ trường partner_id của bút toán hoặc trường partner_id của khoản vay. | Đối tượng thụ hưởng (partner_id) | [Code] |
| Ngày | Date | `date` | Thời điểm phát sinh giao dịch | Lấy giá trị từ trường Ngày | Ngày (date) | [Code] |
| Ngày trả | Date Return | `date_return` | [?] | [?] | [?] | [?] |
| Số tiền | Amount | `amount` | Số tiền của khoản ứng trước của nhân viên | Lấy từ trường Số tiền trên bản ghi | Số tiền (amount) | [Code] |
| Số tiền còn lại | Residual Amount | `residual_amount` | [?] | [?] | [?] | [?] |
| Tiền tệ | Currency | `currency_id` | Đơn vị tiền tệ của công ty. | Lấy từ trường currency_id. | Tiền tệ của công ty (currency_id) | [Code] |
| Công ty | Company | `company_id` | Công ty quản lý bút toán. | Lấy từ trường company_id. | Công ty (company_id) | [Code] |
| Nhân viên | Employee | `employee_id` | Nhân viên thực hiện nghiệp vụ. | Lấy từ trường employee_id. | Nhân viên (employee_id) | [Code] |
| Hạch toán | Journal Item | `move_line_id` | Định danh bút toán. | Lấy từ trường move_line_id. | Hạch toán (move_line_id) | [Code] |
| Tạm ứng nhân viên | Employee Advance | `advance_id` | Cho biết ID của khoản tạm ứng. | Lấy từ trường advance_id của bảng employee_advance. | ID của khoản tạm ứng (advance_id) | [Code] |
| Tài khoản | Account | `account_id` | Cho biết tài khoản kế toán sử dụng. | Lấy từ trường account_id của bảng account_move_line. | Tài khoản (account_id) | [Code] |
| Loại tài khoản | Account Type | `account_type` | Cho bịt loại tài khoản. | Lấy từ trường account_type của bảng account_move_line. | Loại tài khoản (account_type) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Số dư đầu kỳ
Không có dòng tổng riêng.

Dòng phát sinh
Số tiền phát sinh được tính dựa trên giá trị của trường Số tiền (`amount`) trong báo cáo.
- Quy tắc tính: Lấy giá trị từ trường Số tiền (`amount`) của các dòng dữ liệu.
- Quy tắc làm tròn: Không có quy tắc làm tròn riêng.
- Quy tắc ngày: Không có quy tắc ngày.

Dòng tổng
Không có dòng tổng riêng.

Số dư cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Số hóa đơn/chứng từ | Số | Nguồn | Đối tượng thụ hưởng | Ngày | Số tiền | Tiền tệ | Công ty | Nhân viên | Hạch toán | Tạm ứng nhân viên | Tài khoản | Loại tài khoản |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| INV/001 | 101 | - | Đối tác A | 01/01/2024 | 1000 | VND | Công ty X | NV01 | Line01 | Adv01 | Acc01 | Tài sản |
| INV/002 | 102 | - | Đối tác B | 02/01/2024 | 2000 | VND | Công ty X | NV02 | Line02 | Adv02 | Nợ phải trả |
| INV/003 | 103 | - | Đối tác A | 03/01/2024 | 3000 | VND | Công ty X | NV01 | Line03 | Adv03 | Tài sản |

Phép tính:
1000 + 2000 = 3000

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| [?] Chưa tìm thấy menu mở báo cáo | - |

Báo cáo đọc dữ liệu bằng truy vấn trực tiếp; quyền xem từng bản ghi không được kiểm tra lại. [Code]

## 12. Hỏi đáp
#### Cột Số tiền lấy từ đâu?
Lấy từ trường Số tiền trên bản ghi. Nguồn: Số tiền (amount). Xem mục 7.

#### Cột Số hóa đơn/chứng từ lấy từ đâu?
Lấy từ trường name của bút toán. Nguồn: Số hóa đơn/chứng từ (name). Xem mục 7.

#### Cột Số lấy từ đâu?
Lấy từ trường move_name của bút toán hoặc trường name của khoản vay. Nếu là bút toán, lấy move_name. Nếu là khoản vay, lấy name. Nguồn: Số (number). Xem mục 7.

#### Cột Nguồn lấy từ đâu?
Giá trị mặc định là NULL. Nguồn: Nguồn (reference). Xem mục 7.

#### Cột Đối tượng thụ hưởng lấy từ đâu?
Lấy từ trường partner_id của bút toán hoặc trường partner_id của khoản vay. Nguồn: Đối tượng thụ hưởng. Xem mục 7.

#### Vì sao báo cáo không có dòng tổng riêng?
Báo cáo không có dòng tổng riêng cho các mục Số dư đầu kỳ, Dòng phát sinh, và Số dư cuối kỳ.

#### Vì sao số tiền phát sinh được tính toán như thế nào?
Số tiền phát sinh được tính dựa trên giá trị của trường Số tiền (amount) của các dòng dữ liệu.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Nhân sự & Lương](../menus/nhan_su_luong.md)
