---
title: Sổ cái đối tác theo dự án
linh_vuc: Dự án & Thi công
loai: bao_cao
bao_cao: -
report_id: xb_account_partner_ledger_by_project_report:partner_ledger_by_business_plan_report
do_tin_cay: Code
cap_nhat: 2026-12-02
nguon: ollama
---
# Sổ cái đối tác theo dự án

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-02 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo đối tác → xb_account_partner_ledger_by_project_report.partner_ledger_by_bp_client_menu.
- Ai mở được: theo quyền xem mục cha.
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Sổ cái đối tác theo dự án được sử dụng để theo dõi và đối chiếu số dư, biến động phát sinh của từng đối tác dựa trên từng dự án cụ thể. Báo cáo này phục vụ bộ phận Kế toán và Quản lý dự án trong việc kiểm soát dòng tiền và công nợ liên quan đến các gói thầu hoặc dự án thi công. Dữ liệu báo cáo được tổng hợp từ các bút toán của đối tác, kết hợp với thông tin tài khoản phân tích của dự án.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo đối tác → xb_account_partner_ledger_by_project_report.partner_ledger_by_bp_client_menu | Không gắn nhóm riêng, theo quyền xem mục cha |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng bảng phân tích. Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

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
*   Dữ liệu được trích xuất từ các bút toán kế toán (`account.move.line`) gắn với đối tác và tài khoản phân tích dự án.
*   Hệ thống lọc các dòng dữ liệu dựa trên các điều kiện: công ty, khoảng ngày, và các điều kiện lọc từ báo cáo gốc (từ `from_beginning`).
*   Dữ liệu được nhóm theo đối tác (`partner_id`) và tài khoản phân tích dự án (`analytic_account_id`).
*   Các giá trị hiển thị bao gồm: Số phát sinh Nợ, Số phát sinh Tín, Số dư Nợ và Số dư Tín.
*   Các giá trị được tính toán dựa trên tỷ giá và độ chính xác của loại tiền tệ tại ngày kết thúc của khoảng ngày chọn lọc.
*   Dòng dữ liệu không có đối tác hoặc không thuộc phạm vi lọc của báo cáo sẽ bị loại bỏ khỏi kết quả hiển thị.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Sổ cái đối tác theo dự án hiển thị dữ liệu được nhóm theo Đối tác và Dự án.

#### Nhóm dữ liệu
Báo cáo chia thành các khối dựa trên Đối tác. Mỗi đối tác sẽ bao gồm:
*   Dòng tổng của đối tác: Hiển thị tổng số dư và phát sinh của đối tác đó.
*   Các dòng chi tiết: Hiển thị chi tiết phát sinh và số dư theo từng dự án thuộc đối tác đó.

#### Thứ tự sắp xếp
Dữ liệu trong báo cáo được sắp xếp theo Tên đối tác.

#### Dòng tổng
Dòng tổng của mỗi đối tác nằm ngay trên các dòng chi tiết của đối tác đó.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Tài khoản | Account | `account_code` | Cho biết tài khoản kế toán của bút toán. | Lấy từ trường account_code của bút toán. | Tài khoản (account_code) | [Code] |
| Số chứng từ | Ref | `ref` | Cho biết số của chứng từ. | Lấy từ trường ref của bút toán. | Số chứng từ (ref) | [Code] |
| Ngày hóa đơn | Invoice Date | `invoice_date` | Cho biết ngày của hóa đơn. | Lấy từ trường invoice_date của bút toán. | Ngày hóa đơn (invoice_date) | [Code] |
| Ngày đến hạn | Due Date | `date_maturity` | Cho biết ngày đến hạn của hóa đơn. | Lấy từ trường date_maturity của bút toán. | Ngày đến hạn (date_maturity) | [Code] |
| Nợ | Debit | `debit` | Số tiền ghi nhận trên bên nợ của bút toán. | Tính tổng (SUM) của giá trị Nợ (debit) nhân với tỷ giá (rate) và làm tròn theo độ chính xác (precision) của tiền tệ. | Số dư bên nợ (account.move.line.debit) | [?] |
| Có | Credit | `credit` | Số tiền ghi nhận trên bên có của bút toán. | Tính tổng (SUM) của giá trị Có (credit) nhân với tỷ giá (rate) và làm tròn theo độ chính xác (precision) của tiền tệ. | Số dư bên có (account.move.line.credit) | [?] |
| Số dư bên nợ | Balance Debit | `balance_debit` | Số dư còn lại trên bên nợ. | Nếu tổng (SUM) của số dư (balance) nhân với tỷ giá (rate) và làm tròn theo độ chính xác (precision) lớn hơn hoặc bằng 0.0 thì lấy giá trị đó, ngược lại lấy 0.0. | Số dư bên nợ (account.move.line.balance) | [?] |
| Số dư bên có | Balance Credit | `balance_credit` | Số dư còn lại trên bên có. | Nếu tổng (SUM) của số dư (balance) nhân với tỷ giá (rate) và làm tròn theo độ chính xác (precision) nhỏ hơn 0.0 thì lấy giá trị tuyệt đối của nó, ngược lại lấy 0.0. | Số dư bên có (account.move.line.balance) | [?] |
| Ngày hạch toán | Date | `date` | Ngày thực hiện bút toán. | Lấy từ trường date của bút toán. | Ngày hạch toán (date) | [Code] |
| Diễn giải | Description | `description` | Nội dung diễn giải của bút toán. | Lấy từ trường description của bút toán. | Diễn giải (description) | [Code] |
| TK đối ứng | Ctp. Account | `ctp_account` | Tài khoản đối ứng của bút toán. | Chưa xác định [?] | TK đối ứng (ctp_account) | [?] |
| STT | Index | `index` | Số thứ tự của dòng báo cáo. | Chưa xác định [?] | STT (index) | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Số dư đầu kỳ
Số dư đầu kỳ được tính dựa trên các dòng phát sinh trong khoảng thời gian từ đầu kỳ đến trước ngày báo cáo. Hệ thống lấy tổng các dòng phát sinh từ các bút toán có ngày lập trước ngày báo cáo và thực hiện tính toán dựa trên loại tài khoản và dự án.
- Cách tính: Tổng (Số phát sinh Nợ - Số phát sinh Có) của các dòng phát sinh trong giai đoạn trước ngày báo cáo.
- Quy tắc làm tròn: Hệ thống thực hiện làm tròn dựa trên độ chính xác của loại tiền tệ tương ứng với công ty tại ngày báo cáo.
- Quy tắc ngày: Lấy dữ liệu từ các bút toán có ngày lập trước ngày báo cáo.

Số dư cuối kỳ
Số dư cuối kỳ là tổng hợp của số dư đầu kỳ và các dòng phát sinh trong kỳ báo cáo.
- Cách tính: Số dư đầu kỳ + (Tổng phát sinh Nợ - Tổng phát sinh Có) trong kỳ.
- Quy tắc làm tròn: Hệ thống thực hiện làm tròn dựa trên độ chính xác của loại tiền tệ tương ứng với công ty tại ngày báo cáo.
- Quy tắc ngày: Lấy dữ liệu từ các bút toán trong khoảng thời gian từ ngày bắt đầu đến ngày kết thúc của báo cáo.

Dòng tổng
Báo cáo không có dòng tổng riêng.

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
Tính tổng (SUM) của giá trị Nợ (debit) nhân với tỷ giá (rate) và làm tròn theo độ chính xác (precision) của tiền tệ. Nguồn: Số dư bên nợ. Xem mục 7.

#### Cột Có lấy từ đâu?
Tính tổng (SUM) của giá trị Có (credit) nhân với tỷ giá (rate) và làm tròn theo độ chính xác (precision) của tiền tệ. Nguồn: Số dư bên có. Xem mục 7.

#### Cột Số dư bên nợ lấy từ đâu?
Nếu tổng (SUM) của số dư (balance) nhân với tỷ giá (rate) và làm tròn theo độ chính xác (precision) lớn hơn hoặc bằng 0.0 thì lấy giá trị đó, ngược lại lấy 0.0. Nguồn: Số dư bên nợ. Xem mục 7.

#### Cột Số dư bên có lấy từ đâu?
Nếu tổng (SUM) của số dư (balance) nhân với tỷ giá (rate) và làm tròn theo độ chính xác (precision) nhỏ hơn 0.0 thì lấy giá trị tuyệt đối của nó, ngược lại lấy 0.0. Nguồn: Số dư bên có. Xem mục 7.

#### Cột Tài khoản lấy từ đâu?
Lấy từ trường account_code của bút toán. Nguồn: Tài khoản. Xem mục 7.

#### Vì sao số dư đầu kỳ khác với số dư cuối kỳ?
Số dư đầu kỳ được tính từ các bút toán có ngày lập trước ngày báo cáo. Số dư cuối kỳ là tổng của số dư đầu kỳ cộng với phát sinh trong kỳ.

#### Vì sao báo cáo thiếu dòng tổng?
Báo cáo không có dòng tổng riêng.

#### Vì sao số dư đầu kỳ được tính toán dựa trên loại tài khoản và dự án?
Hệ thống lấy tổng các dòng phát sinh từ các bút toán có ngày lập hiện trước ngày báo cáo và tính toán dựa trên loại tài khoản và dự án.

#### Vì sao báo cáo hiển thị các bút toán chưa vào sổ?
Bộ lọc Chỉ bút toán đã vào sổ / Bao gồm bút toán chưa vào sổ đang được bật.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Dự án & Thi công](../menus/du_an_thi_cong.md)
