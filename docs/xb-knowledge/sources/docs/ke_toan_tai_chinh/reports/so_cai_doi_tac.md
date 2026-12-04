---
title: Sổ cái đối tác
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_account_reports:partner_ledger_report
do_tin_cay: Code
cap_nhat: 2026-12-02
nguon: ollama
---
# Sổ cái đối tác

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-02 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.
> Phiên bản: hệ thống đang cài 17.0.0.1.32, source đọc được 17.0.0.1.31; số liệu và cảnh báo có thể khác, cần đối chiếu source mới.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo đối tác → xb_account_reports.partner_ledger_client_menu.
- Ai mở được: theo quyền xem mục cha.
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Sổ cái đối tác được sử dụng để theo dõi và tổng hợp các biến động phát sinh liên quan đến từng đối tác cụ thể. Bộ phận Kế toán sử dụng báo cáo này để kiểm tra số dư và chi tiết các bút toán của đối tác trong một khoảng thời gian nhất định. Dữ liệu được trích xuất từ các bút toán của đối tác trong hệ thống.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo đối tác → xb_account_reports.partner_ledger_client_menu | Không gắn nhóm riêng, theo quyền xem mục cha |

## 3. Các cách xem và khác biệt
Báo cáo mở dưới dạng bảng phân tích. Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc trên màn hình | Bật |
|---|---|
| Mở rộng tất cả | có |
| So sánh kỳ | không |
| Đối tác | có |
| Chỉ bút toán đã vào sổ / Bao gồm bút toán chưa vào sổ | có |
| Chỉ chưa đối soát | có |

## 5. Dữ liệu nào được đưa vào
Dữ liệu được đưa vào báo cáo bao gồm:

*   Dữ liệu được lấy từ các bút toán kế toán (`account.move.line`) gắn với đối tác.
*   Hệ thống lọc các dòng dựa trên các điều kiện từ báo cáo chuẩn (bao gồm công ty, khoảng ngày, loại tài khoản và các điều kiện khác từ `where_clauses`).
*   Dữ liệu được nhóm theo mã định danh đối tác (`partner_id`) và tên đối tác (`partner.complete_name`).
*   Các dòng không có mã định danh đối tác (`partner_id` trống) sẽ bị loại bỏ khỏi báo cáo.
*   Số liệu được tính toán dựa trên tỷ giá và độ chính xác của loại tiền tệ tương ứng với ngày kết thúc của khoảng thời gian lọc.
*   Các giá trị Nợ, Có và Số dư được tính toán dựa trên tổng các bút toán thuộc về đối tác đó trong khoảng thời gian được chọn.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Sổ cái đối tác hiển thị dữ liệu theo từng đối tác. Báo cáo được chia thành các khối dữ liệu chính bao gồm:
*   Số dư đầu kỳ: Hiển thị số dư của đối tác tại thời điểm bắt đầu của khoảng thời gian lọc.
*   Phát sinh trong kỳ: Hiển thị các dòng phát sinh giao dịch trong khoảng thời gian lọc.
*   Số dư cuối kỳ: Hiển thị số dư của đối tác tại thời điểm kết thúc của khoảng thời gian lọc.

Thứ tự sắp xếp của báo cáo dựa trên tên đối tác. Dòng tổng được hiển thị ở cuối báo cáo với cấp độ 3.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Sổ nhật ký | Journal | `journal_code` | Cho biết mã sổ nhật ký của bút toán. | Lấy từ trường journal_code. | Mã sổ nhật ký (journal_code) | [Code] |
| Tài khoản | Account | `account_code` | Cho biết mã tài khoản kế toán. | Lấy từ trường account_code. | Mã tài khoản (account_code) | [Code] |
| Số chứng từ | Ref | `ref` | Cho biết số tham chiếu của bút toán. | Lấy từ trường ref. | Số chứng từ (ref) | [Code] |
| Ngày Hóa đơn | Invoice Date | `invoice_date` | Cho biết ngày của hóa đơn. | Lấy từ trường invoice_date. | Ngày Hóa đơn (invoice_date) | [?] |
| Ngày Đến hạn | Due Date | `date_maturity` | Ngày đến hạn của bút toán. | Lấy từ trường date_maturity. | Ngày Đến hạn (date_maturity) | [?] |
| MS khớp | Matching | `matching_number` | [?] | [?] | [?] | [?] |
| Nợ | Debit | `debit` | [?] | [?] | [?] | [?] |
| Có | Credit | `credit` | [?] | [?] | [?] | [?] |
| Nguyên tệ | Amount Currency | `amount_currency` | Số tiền của bút toán bằng đơn vị tiền tệ gốc. | Lấy từ trường balance của bút toán và nhân với tỷ giá tại ngày báo cáo. | Số dư của bút toán (account.move.line.balance) | [?] |
| Số dư bên nợ | Balance Debit | `balance_debit` | Tổng số dư tích lũy của đối tác. | Tính bằng cách cộng tổng số dư (balance) của các bút toán. Nếu tổng số dư >= 0.0 thì lấy giá trị đó làm Số dư bên nợ, ngược lại lấy 0.0. | Số dư của bút toán (account.move.line.balance) | [?] |
| Số dư bên có | Balance Credit | `balance_credit` | Tổng số dư tích lũy của đối tác. | Tính bằng gộp tổng số dư (balance) của các bút toán. Nếu tổng số dư < 0.0 thì lấy giá trị tuyệt đối của tổng số dư đó làm Số dư bên có, ngược lại lấy 0.0. | Số dư của bút toán (account.move.line.balance) | [?] |
| Ngày, tháng ghi sổ | Date | `date` | Thời điểm ghi nhận bút toán. | Lấy từ trường date của bút toán. | Ngày ghi sổ (account.move.line.date) | [?] |
| Diễn giải | Description | `description` | Cho biết nội dung diễn giải của bút toán. | Lấy từ trường description của bút toán. | Diễn giải (description) | [Code] |
| TK đối ứng | Ctp. Account | `ctp_account` | Cho biết tài khoản đối ứng của bút toán. | Lấy từ trường ctp_account của bút toán. | TK đối ứng (ctp_account) | [Code] |
| STT | Index | `index` | Cho biết số thứ tự của dòng. | Lấy từ trường index của bút toán. | STT (index) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Dòng tổng
Dòng tổng được tính bằng tổng các giá trị của các dòng con thuộc cùng một đối tác.
- Cách tính:
  - Nợ: Tổng các giá trị Nợ của các dòng con.
  - Có: Tổng các giá trị Có của các dòng con.
  - Số dư Nợ: Nếu tổng (Nợ - Có) $\ge$ 0, giá trị là tổng (Nợ - Có). Nếu không, giá trị là 0.
  - Số dư Có: Nếu tổng (Nợ - Có) < 0, giá trị là trị tuyệt đối của tổng (Nợ - Có). Nếu không, giá trị là 0.
- Quy tắc làm tròn: Giá trị được làm tròn dựa trên độ chính xác của loại tiền tệ (`currency_table.precision`) tại thời điểm báo cáo.
- Quy tắc ngày: Dữ liệu được lấy từ bảng dữ liệu kế toán (`account.move.line`) với điều kiện lọc từ báo cáo (`where_clauses`).

Số dư đầu kỳ
Số dư đầu kỳ được lấy từ hàm `_get_partner_ledger_initial_balance`.
- Cách tính: Hệ thống lấy số dư từ các dòng phát sinh trước thời điểm bắt đầu của báo cáo.
- Quy tắc ngày: Dữ liệu được lọc dựa trên `extend_domain` và các điều kiện thời gian trong `filter_options`.
- Quy tắc làm tròn: Giá trị được làm tròn dựa trên độ chính xác của loại tiền tệ tại thời điểm báo cáo.

Số dư cuối kỳ
Số dư cuối kỳ được lấy từ hàm `_get_partner_ledger_strict_date`.
- Cách tính: Hệ thống lấy số dư tại thời điểm kết thúc của báo cáo.
- Quy tắc ngày: Dữ liệu được lọc dựa trên `extend_domain` và các điều kiện thời gian trong `filter_options`.
- Quy tắc làm tròn: Giá trị được làm tròn dựa trên độ chính xác của loại tiền tệ tại thời điểm báo cáo.

## 9. Ví dụ
Số liệu minh họa. Điều kiện: Đối tác: Nguyễn Văn A, Loại khoản vay: Khoản vay ngắn hạn. Tài khoản 131.

| Ngày | Số hiệu | Diễn giải | TK đối ứng | PS Nợ | PS Có | Số dư Nợ | Số dư Có |
|---|---|---|---|---|---|---|---|
| - | - | Số dư đầu kỳ | - | - | - | 100.000.000 | - |
| 01/01 | PT001 | Phát sinh phát sinh phát sinh phát sinh phát sinh phát sinh phát sinh phát ứng dụng | 111 | 50.000.000 | - | 150.000.000 | - |
| 02/01 | - | - | - | - | - | 150.000.000 | - |
| 03/01 | PT001 | Thu nhập từ dịch vụ | - | - | - | 150.000.000 | - |
| 04/01 | PT001 | - | - | - | - | 150.000.000 | - |
| 05/01 | PT001 | Thu nhập từ dịch vụ | - | - | - | 150.000.000 | - |
| - | - | Cộng số phát sinh | - | 50.000.000 | - | - | - |
| - | - | Số dư cuối kỳ | - | - | - | 150.000.000 | - |

Kiểm tra: 100.000.000 + 50.000.000 - - = 150.000.000.

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo đối tác → xb_account_reports.partner_ledger_client_menu | Không gắn nhóm riêng, theo quyền xem mục cha |

## 12. Hỏi đáp
#### Cột Nguyên tệ lấy từ đâu?
Lấy từ trường balance của bút toán và nhân với tỷ giá tại ngày báo cáo. Nguồn: Số dư của bút toán. Xem mục 7.

#### Cột Số dư bên nợ lấy từ đâu?
Tính bằng cách cộng tổng số dư (balance) của các bút toán. Nếu tổng số dư >= 0.0 thì lấy giá trị đó làm Số dư bên nợ, ngược lại lấy 0.0. Nguồn: Số dư của bút toán. Xem mục 7.

#### Cột Số dư bên có lấy từ đâu?
Tính bằng gộp tổng số dư (balance) của các bút toán. Nếu tổng số dư < 0.0 thì lấy giá trị tuyệt đối của tổng số dư đó làm Số dư bên có, ngược lại lấy 0.0. Nguồn: Số dư của bút toán. Xem mục 7.

#### Cột Sổ nhật ký lấy từ đâu?
Lấy từ trường journal_code. Nguồn: Mã sổ nhật ký. Xem mục 7.

#### Cột Tài khoản lấy từ đâu?
Lấy từ trường account_code. Nguồn: Mã tài khoản. Xem mục 7.

#### Vì sao số dư cuối kỳ của báo cáo Sổ cái đối tác khác với tổng các dòng con?
Số dư cuối kỳ được tính tại thời điểm kết thúc của báo cáo, trong khi dòng tổng được tính bằng tổng các giá trị của các dòng con thuộc cùng một đối tác.

#### Vì sao báo cáo thiếu dòng?
Báo cáo có các bộ lọc như Chỉ chưa đối soát và Đối tác, dữ liệu hiển thị phụ thuộc vào các điều kiện lọc từ báo cáo.

#### Vì sao số dư đầu kỳ của báo cáo Sổ cái đối tác khác với số dư đầu kỳ của các dòng con?
Số dư đầu kỳ được lấy từ các dòng phát sinh trước thời điểm bắt đầu của báo cáo.

#### Vì sao số dư cuối kỳ của báo cáo Sổ cái đối tác khác với số dư đầu kỳ của các dòng con?
Số dư cuối kỳ được lấy tại thời điểm kết thúc của báo cáo.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
