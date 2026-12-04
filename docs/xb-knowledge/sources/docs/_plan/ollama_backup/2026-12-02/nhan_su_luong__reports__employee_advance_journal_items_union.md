---
title: Employee Advance Journal Items Union
linh_vuc: Nhân sự & Lương
loai: bao_cao
bao_cao: -
report_id: xb_hr_expense_advance_opening:employee.advance.union
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Employee Advance Journal Items Union

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: Phân tích (SQL view).

## 1. Báo cáo dùng để làm gì
Báo cáo dùng để tổng hợp và phân tích các khoản tạm ứng của nhân viên còn tồn đọng. Bộ phận Nhân sự và Kế toán sử dụng báo cáo này để theo dõi số dư chưa thanh quyết toán. Dữ liệu được lấy từ các bút toán nghiệp vụ và các chứng từ tạm ứng đã hoàn tất nhưng vẫn còn số tiền cần đối soát.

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
- Dữ liệu từ các dòng bút toán kế toán (`account.move.line`) có trạng thái đã ghi sổ (`posted`), có số tiền bên Nợ lớn hơn 0, số dư còn lại khác 0 và thuộc loại tài khoản phải thu hoặc phải trả.
- Dữ liệu từ các khoản tạm ứng nhân viên (`employee_advance`) có trạng thái đã hoàn tất (`done`) và số tiền còn lại cần đối soát lớn hơn 0.
- Các dòng bút toán kế toán được chọn nếu không có liên kết với khoản thanh toán hoặc có liên kết nhưng khoản thanh toán đó chưa được gán cho khoản tạm ứng nhân viên nào.
- Dữ liệu được lọc theo công ty, khoảng ngày và loại tài khoản dựa trên cấu hình của báo cáo.
- Các dòng bút toán có số tiền bên Nợ bằng 0 hoặc có số dư còn lại bằng 0 bị loại bỏ.
- Các dòng bút toán thuộc loại tài khoản khác ngoài tài khoản phải thu và phải trả bị loại bỏ.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị danh sách các khoản tạm ứng của nhân viên chưa thanh toán hoặc chưa đối chiếu. Dữ liệu bao gồm các bút toán từ tài khoản tài sản phải thu và nợ phải trả, kết hợp với các khoản tạm ứng đang ở trạng thái hoàn tất nhưng vẫn còn số dư cần đối chiếu.

Báo cáo được chia thành các nhóm dữ liệu sau:
*   Bút toán tài khoản: Lấy từ các dòng bút toán có số dư còn lại khác 0, thuộc loại tài sản phải thu hoặc nợ phải trả, và không có liên kết với khoản thanh toán nào đã được gán cho khoản tạm ứng.
*   Khoản tạm ứng trực tiếp: Lấy từ các bản ghi tạm ứng có trạng thái hoàn tất và còn số dư cần đối chiếu.

Thứ tự sắp xếp mặc định của báo cáo dựa trên trường Ngày (`date`).

Dòng tổng không được xác định [?].

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Số hóa đơn/chứng từ | Reference | `name` | [?] | [?] | [?] | [?] |
| Số | Number | `number` | [?] | [?] | [?] | [?] |
| Nguồn | Source | `reference` | [?] | [?] | [?] | [?] |
| Đối tượng thụ hưởng | Partner | `partner_id` | [?] | [?] | [?] | [?] |
| Ngày | Date | `date` | [?] | [?] | [?] | [?] |
| Ngày trả | Date Return | `date_return` | Ngày trả của bút toán | Lấy từ trường date_maturity của bút toán (account_move_line). | Ngày trả (date_maturity) | [Code] |
| Số tiền | Amount | `amount` | Số tiền của bút toán | Lấy từ trường balance của bút tác (account_move_line). | Số tiền (balance) | [Code] |
| Số tiền còn lại | Residual Amount | `residual_amount` | Số tiền còn lại của bút toán | Lấy từ trường amount_residual của bút tác (account_move_line). | Số tiền còn lại (amount_residual) | [Code] |
| Tiền tệ | Currency | `currency_id` | Tiền tệ của bút tác | Lấy từ trường company_currency_id của bút tác (account_move_line). | Tiền tệ (company_currency_id) | [Code] |
| Công ty | Company | `company_id` | Công ty của bút tác | Lấy từ trường company_id của bút tác (account_move_line). | Công ty (company_id) | [Code] |
| Nhân viên | Employee | `employee_id` | [?] | Lấy từ trường employee_id của bảng employee_advance. | Nhân viên (employee_id) | [Code] |
| Hạch toán | Journal Item | `move_line_id` | [?] | Lấy từ trường id của bảng account_move_line. | Hạch toán (move_line_id) | [Code] |
| Tạm ứng nhân viên | Employee Advance | `advance_id` | [?] | Lấy từ trường id của bảng employee_advance. | Tạm ứng nhân viên (advance__id) | [Code] |
| Tài khoản | Account | `account_id` | [?] | Lấy từ trường account_id của bảng account_move_line. | Tài khoản (account_id) | [Code] |
| Loại tài khoản | Account Type | `account_type` | [?] | Lấy từ trường account_type của bảng account_move_line. | Loại tài khoản (account_type) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

Số dư đầu kỳ
Số dư đầu kỳ được tính bằng tổng các dòng phát sinh trước ngày chọn trong báo cáo.
Công thức: `Tổng (Số tiền)`
Quy tắc làm tròn: Không có.
Quy tắc ngày: Tính dựa trên ngày của bút toán.

Số dư cuối kỳ
Số dư cuối kỳ được tính bằng tổng các dòng phát sinh từ ngày bắt đầu đến ngày kết thúc trong báo cáo.
Công thức: `Tổng (Số tiền)`
Quy tắc làm tròn: Không có.
Quy tắc ngày: Tính dựa trên ngày của bút toán.

## 9. Ví dụ
| Số hóa đơn/chứng từ | Số | Nguồn | Đối tượng thụ hưởng | Ngày | Ngày trả | Số tiền | Số tiền còn lại | Tiền tệ | Công ty | Nhân viên | Hạch toán | Tạm ứng nhân viên | Tài khoản | Loại tài khoản |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| INV/001 | 101 | Đề nghị 01 | Nguyễn Văn A | 01/01/2024 | 10/01/2024 | 1,000,000 | 800,000 | VND | Công ty A | Trần Văn B | [?] | [?] | [?] | [?] |
| INV/002 | 102 | Đề nghị 02 | Lê Văn C | 02/01/2024 | 12/01/2024 | 500,000 | 500,000 | VND | Công ty A | Trần Văn B | [?] | [?] | [?] | [?] |
| INV/003 | 103 | Đề nghị 03 | Phạm Văn D | 03/01/2024 | 15/01/2024 | 200,000 | 0 | VND | Công ty A | Trần Văn B | [?] | [?] | [?] | [?] |

Kiểm tra phép tính:
Số tiền (1,000,000) - Số tiền còn lại (800,000) = 200,000 (Số tiền đã chi trả).

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| [?] Chưa tìm thấy menu mở báo cáo | - |

Báo cáo đọc dữ liệu bằng truy vấn trực tiếp; quyền xem từng bản ghi không được kiểm tra lại. [Code]

## 12. Hỏi đáp
#### Cột Số tiền lấy từ đâu?
Lấy từ trường balance của bút tác (account_move_line). Nguồn: Số tiền (balance). Xem mục 7.

#### Cột Số tiền còn lại lấy từ đâu?
Lấy từ trường amount_residual của bút tác (account_move_line). Nguồn: Số tiền còn lại. Xem mục 7.

#### Cột Ngày trả lấy từ đâu?
Lấy từ trường date_maturity của bút toán (account_move_line). Nguồn: Ngày trả. Xem mục 7.

#### Cột Tiền tệ lấy từ đâu?
Lấy từ trường company_currency_id của bút tác (account_move_line). Nguồn: Tiền tệ. Xem mục 7.

#### Cột Công ty lấy từ đâu?
Lấy từ trường company_id của bút tác (account_move_line). Nguồn: Công ty. Xem mục 7.

#### Vì sao số dư đầu kỳ khác với tổng số tiền phát sinh trước ngày chọn?
Số dư đầu kỳ được tính bằng tổng các dòng phát sinh trước ngày chọn trong báo cáo.

#### Vì sao báo cáo không có dòng tổng riêng?
Hệ thống không có dòng tổng riêng cho báo cáo này.

#### Vì sao số dư cuối kỳ khác với tổng số tiền phát sinh từ ngày bắt đầu đến ngày kết thúc?
Số dư cuối kỳ được tính bằng tổng các dòng phát tính phát sinh từ ngày bắt đầu đến ngày kết thúc trong báo cáo.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Nhân sự & Lương](../menus/nhan_su_luong.md)
