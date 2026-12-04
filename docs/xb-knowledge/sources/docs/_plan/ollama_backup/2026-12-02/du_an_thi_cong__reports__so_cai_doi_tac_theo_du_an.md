---
title: Sổ cái đối tác theo dự án
linh_vuc: Dự án & Thi công
loai: bao_cao
bao_cao: -
report_id: xb_account_partner_ledger_by_project_report:partner_ledger_by_business_plan_report
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Sổ cái đối tác theo dự án

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo đối tác → xb_account_partner_ledger_by_project_report.partner_ledger_by_bp_client_menu.
- Ai mở được: theo quyền xem mục cha.
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Sổ cái đối tác theo dự án được sử dụng để theo dõi và đối chiếu số dư, biến động phát sinh của các đối tác dựa trên từng dự án cụ thể. Bộ phận Kế toán sử dụng báo cáo này để quản lý công nợ và dòng tiền liên quan đến các dự án thi công. Dữ liệu báo cáo được tổng hợp từ các bút toán của đối tác trong các loại khoản vay và các tài khoản liên quan đến dự án.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo đối tác → xb_account_partner_ledger_by_project_report.partner_ledger_by_bp_client_menu | Không gắn nhóm riêng, theo quyền xem mục cha |

## 3. Các cách xem và khác biệt
Báo cáo mở dưới dạng màn hình báo cáo. Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc trên màn hình | Bật |
|---|---|
| Mở rộng tất cả | có |
| So sánh kỳ | không |
| Tài khoản | có |
| Đối tác | có |
| Chỉ bút toán đã vào sổ / Bao gồm bút toán chưa vào sổ | có |
| Chỉ chưa đối soát | có |

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được trích xuất từ các bút toán kế toán (`account.move.line`).
*   Hệ thống lọc các dòng dựa trên các điều kiện từ báo cáo gốc (bao gồm công ty, khoảng ngày, loại tài khoản và các điều kiện khác từ `where_clauses`).
*   Dữ liệu được nhóm theo đối tác (`partner_id`) và tài khoản phân tích (`analytic_account_id`).
*   Các dòng dữ liệu được tính toán dựa trên tỷ giá và độ chính xác của loại tiền tệ tại ngày kết thúc của khoảng thời gian lọc.
*   Dòng dữ liệu bị loại nếu không có đối tác liên kết hoặc không thuộc phạm vi lọc của báo cáo gốc.
*   Dữ liệu hiển thị bao gồm tổng phát sinh Nợ, Tổng phát sinh Có, Số dư Nợ và Số dư Có của từng đối tác theo dự án.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu bằng các thông tin định danh và tiêu đề. Nội dung báo cáo được chia thành các khối theo Đối tác.

Thứ tự sắp xếp các dòng trong báo cáo được thực hiện theo tên Đối tác.

Dòng tổng của mỗi Đối tác nằm ngay sau dòng thông tin chung của Đối tác đó và trước các dòng chi tiết phát sinh.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Tài khoản | Account | `account_code` | Tài khoản kế toán của bút toán. | Lấy từ trường account_code của bút toán. | Tài khoản (account_code) | [Code] |
| Số chứng từ | Ref | `ref` | Số chứng từ của bút toán. | Lấy từ trường ref của bút toán. | Số chứng từ (ref) | [Code] |
| Ngày hóa đơn | Invoice Date | `invoice_date` | Ngày hóa đơn của bút toán. | Lấy từ trường invoice_date của bút toán. | Ngày hóa đơn (invoice_date) | [Code] |
| Ngày đến hạn | Due Date | `date_maturity` | Ngày đến hạn của hóa đơn. | Lấy từ trường date_maturity của bút toán. | Ngày đến hạn (date_maturity) | [Code] |
| Nợ | Debit | `debit` | Số tiền bên Nợ của bút toán. | Tính bằng tổng (SUM) của (debit * tỷ giá). | Nợ (debit) | [Code] |
| Có | Credit | `credit` | Số tiền ghi nhận trên bên Có của bút toán. | Tính bằng tổng (SUM) của (account_move_line.credit * currency_table.rate). | Số Có của bút toán (account_move_line.credit) | [Code] |
| Số dư bên nợ | Balance Debit | `balance_debit` | Số dư bên Nợ của đối tác. | Tính bằng tổng (SUM) của (account_move_line.balance * currency_table.rate) khi giá trị lớn hơn hoặc bằng 0.0. | Số dư bên Nợ (account_move_line.balance) | [Code] |
| Số dư bên có | Balance Credit | `balance_credit` | Số dư bên Có của đối tác. | Tính bằng tổng (SUM) của (account_move_line.balance * currency_table.rate) khi giá trị nhỏ hơn 0.0 và nhân với -1. | Số dư bên Có (account_move_line.balance) | [Code] |
| Ngày hạch toán | Date | `date` | Ngày hạch toán của bút toán. | [?] | Ngày hạch toán (date) | [?] |
| Diễn giải | Description | `description` | Nội dung diễn giải của bút toán. | [?] | Diễn giải (description) | [?] |
| TK đối ứng | Ctp. Account | `ctp_account` | Cho biết tài khoản đối ứng của bút toán. | Lấy từ trường tài khoản đối ứng trên bút toán. | Tài khoản đối ứng (account.move.line) | [Code] |
| STT | Index | `index` | Số thứ tự của dòng báo cáo. | Tính dựa trên thứ tự xuất hiện của dòng trong báo cáo. | Số thứ tự (index) | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Số dư đầu kỳ
Hệ thống tính toán số dư đầu kỳ dựa trên dữ liệu phát sinh từ thời điểm bắt đầu của khoảng thời gian lọc.
Công thức tính:
- Số dư đầu kỳ = Tổng các dòng phát sinh trong khoảng thời gian lọc (từ ngày bắt đầu đến ngày kết thúc) cộng với số dư tại thời điểm bắt đầu.
- Cách tính: Hệ thống lấy tổng các dòng phát sinh từ các bút toán có tài khoản và đối tác tương ứng, sau đó thực hiện tính toán dựa trên các dòng mở rộng được xác định bởi hàm `_get_partner_ledger_by_business_plan_initial_balance`.
- Quy tắc làm tròn: Hệ thống sử dụng độ chính xác của loại tiền tệ (`currency_table.precision`) để làm tròn các giá trị phát sinh và số dư.
- Quy tắc ngày: Dữ liệu được lấy từ khoảng thời gian được chọn trong bộ lọc báo cáo.

Số dư cuối kỳ
Hệ thống tính toán số dư cuối kỳ dựa trên tổng phát sinh trong khoảng thời gian lọc.
Công thức tính:
- Số dư cuối kỳ = Số dư đầu kỳ + Tổng phát sinh trong kỳ.
- Cách tính: Hệ thống tính toán dựa trên các dòng mở rộng được xác định bởi hàm `_get_partner_ledger_by_business_plan_strict_date`.
- Quy tắc làm tròn: Hệ thống sử dụng độ chính xác của loại tiền tệ (`currency_table.precision`) để làm tròn các giá trị phát sinh và số dư.
- Quy tắc ngày: Dữ liệu được lấy từ khoảng thời gian được chọn trong bộ lọc báo cáo.

Dòng tổng
Hệ thống tính toán dòng tổng cho mỗi đối tác và dự án.
Công thức tính:
- Dòng tổng = Tổng (Nợ) + Tổng (Có).
- Cách tính: Hệ thống nhóm dữ liệu theo đối tác và dự án, sau đó tính tổng các giá trị phát sinh (`debit`, `credit`) và số dư (`Số dư Nợ`, `Số dư Có`) từ các bút toán liên quan.
- Quy tắc làm tròn: Hệ thống sử dụng độ chính xác của loại tiền tệ (`currency_table.precision`) để làm tròn các giá trị phát sinh và số dư.
- Quy tắc ngày: Dữ liệu được lấy từ khoảng thời gian được chọn trong bộ lọc báo cáo.

> **Lưu ý:** Hệ thống thực hiện chuyển đổi loại tiền tệ dựa trên tỷ giá tại ngày kết thúc của khoảng thời gian lọc (`date_to`).

## 9. Ví dụ
[?] Chưa sinh được ví dụ.

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo đối tác → xb_account_partner_ledger_by_project_report.partner_ledger_by_bp_client_menu | Không gắn nhóm riêng, theo quyền xem mục cha |

## 12. Hỏi đáp
#### Cột Nợ lấy từ đâu?
Tính bằng tổng (SUM) của (debit * tỷ giá). Nguồn: Nợ (debit). Xem mục 7.

#### Cột Có lấy từ đâu?
Tính bằng tổng (SUM) của (account_move_line.credit * currency_table.rate). Nguồn: Số Có của bút toán. Xem mục 7.

#### Cột Số dư bên nợ lấy từ đâu?
Tính bằng tổng (SUM) của (account_move_line.balance * currency_table.rate) khi giá trị lớn hơn hoặc bằng 0.0. Nguồn: Số dư bên Nợ. Xem mục 7.

#### Cột Số dư bên có lấy từ đâu?
Tính bằng tổng (SUM) của (account_move_line.balance * currency_table.rate) khi giá trị nhỏ hơn 0.0 và nhân với -1. Nguồn: Số dư bên Có. Xem mục 7.

#### Cột Tài khoản lấy từ đâu?
Lấy từ trường account_code của bút toán. Nguồn: Tài khoản. Xem mục 7.

#### Vì sao số dư đầu kỳ khác với tổng phát sinh trong kỳ?
Số dư đầu kỳ được tính dựa trên các dòng mở rộng được xác định bởi hàm _get_partner_ledger_by_business_plan_initial_balance. Tổng phát sinh trong kỳ được tính dựa trên các dòng mở rộng được xác định bởi hàm _get_partner_ledger_by_business_plan_strict_date.

#### Vì sao báo cáo thiếu dòng?
Người dùng có thể chưa bật bộ lọc Chỉ chưa đối soát hoặc các bộ lọc khác như Tài khoản, Đối tác, hoặc Chỉ bút toán đã vào sổ. Kiểm tra xem các bộ lọc này có đang được chọn đúng không.

#### Vì sao số dư đầu kỳ khác với số dư cuối kỳ?
Số dư cuối kỳ được tính bằng công thức Số dư đầu kỳ + Tổng phát sinh trong kỳ.

#### Tổ hợp bộ lọc nào ảnh hưởng đến việc hiển thị dòng dữ liệu?
Các bộ lọc như Mở rộng tất cả, Tài khoản, Đối tác, Chỉ bút toán đã vào sổ, và Chỉ chưa đối soát ảnh hưởng trực tiếp đến việc lọc dữ liệu hiển thị trên báo cáo.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Dự án & Thi công](../menus/du_an_thi_cong.md)
