---
title: Sổ cái đối tác
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_account_reports:partner_ledger_report
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Sổ cái đối tác

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo đối tác → xb_account_reports.partner_ledger_client_menu.
- Ai mở được: theo quyền xem mục cha.
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Sổ cái đối tác được sử dụng để theo dõi và đối chiếu chi tiết các nghiệp vụ phát sinh với từng đối tác cụ thể. Kế toán sử dụng báo cáo này để kiểm tra số dư, các dòng phát sinh và biến động tài chính của đối tác trong một khoảng thời gian nhất định. Dữ liệu báo cáo được tổng hợp từ các bút toán của đối tác trong hệ thống.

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
*   Dữ liệu được lấy từ các bút toán kế toán (`account.move.line`).
*   Hệ thống lọc các dòng dựa trên điều kiện từ báo cáo chuẩn (bao gồm công ty, khoảng ngày, và các điều kiện khác từ `where_clauses`).
*   Dữ liệu được nhóm theo mã đối tác (`partner_id`) và tên đối tác (`partner.complete_name`).
*   Các dòng không có mã đối tác (`partner_id` trống) sẽ bị loại bỏ khỏi báo cáo.
*   Số liệu hiển thị bao gồm tổng Nợ, tổng Có, và số dư Nợ/Có được tính toán dựa trên tỷ giá và độ chính xác của từng loại tiền tệ tại ngày kết thúc báo cáo.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Sổ cái đối tác hiển thị danh sách các đối tác dựa trên dữ liệu từ các bút toán kế toán. Báo cáo được chia thành các khối dữ liệu theo từng đối tác, trong đó mỗi đối tác bao gồm các dòng chi tiết về số dư đầu kỳ và các dòng phát sinh trong kỳ.

Thứ tự sắp xếp của báo cáo dựa trên tên đối tác.

Dòng tổng được hiển thị ở cuối báo cáo với cấp độ 3, hiển thị đậm để phân biệt với các dòng dữ liệu chi tiết.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Sổ nhật ký | Journal | `journal_code` | Sổ nhật ký của bút toán. | Lấy từ dữ liệu sổ nhật ký. | Sổ nhật ký (journal_code) | [?] |
| Tài khoản | Account | `account_code` | Mã tài khoản kế toán. | Lấy từ dữ liệu tài khoản. | Tài khoản (account_code) | [?] |
| Số chứng từ | Ref | `ref` | [?] | Lấy từ dữ liệu số chứng từ. | Số chứng từ (ref) | [?] |
| Ngày Hóa đơn | Invoice Date | `invoice_date` | Ngày phát hành hóa đơn. | Lấy từ dữ liệu ngày hóa đơn. | Ngày Hóa đơn (invoice_date) | [?] |
| Ngày Đến hạn | Due Date | `date_maturity` | Ngày đến hạn của hóa đơn. | Lấy từ dữ liệu ngày đến hạn. | Ngày Đến hạn (date_maturity) | [?] |
| MS khớp | Matching | `matching_number` | Số khớp của đối tác. | Lấy từ dữ liệu đối tác. | Số khớp (account.move.line.partner_id) | [?] |
| Nợ | Debit | `debit` | Tổng số tiền nợ. | Tính bằng tổng các bút toán nợ sau khi quy đổi tỷ giá. | Tổng nợ (account.move.line.debit) | [Code] |
| Có | Credit | `credit` | Tổng số tiền có. | Tính bằng tổng các bút toán có sau khi quy đổi tỷ giá. | Tổng có (account.move.line.credit) | [Code] |
| Nguyên tệ | Amount Currency | `amount_currency` | Số tiền bằng nguyên tệ. | Chưa xác định [?] | Nguyên tệ (account.move.line.amount_currency) | [?] |
| Số dư bên nợ | Balance Debit | `balance_debit` | Số dư bên nợ. | Tính bằng tổng số dư nếu tổng số dư lớn hơn hoặc bằng 0.0. | Số dư bên nợ (account.move.line.balance) | [Code] |
| Số dư bên có | Balance Credit | `balance_credit` | Số dư bên có của đối tác. | Tính bằng cách lấy tổng số dư (balance) nhân với tỷ giá (rate) và độ chính xác (precision). Nếu tổng số dư nhỏ hơn 0.0 thì lấy giá trị tuyệt đối của nó, ngược lại thì bằng 0.0. | Số dư bên có (account.move.line.balance) | [Code] |
| Ngày, tháng ghi sổ | Date | `date` | Ngày, tháng ghi sổ. | Lấy từ trường ngày tháng của bút toán. | Ngày, tháng ghi sổ (account.move.line.date) | [?] |
| Diễn giải | Description | `description` | [?] | Lấy từ trường diễn giải của bút toán. | Diễn giải (account.move.line.journal_entry_description) | [?] |
| TK đối ứng | Ctp. Account | `ctp_account` | Tài khoản đối ứng. | Lấy từ trường tài khoản đối ứng. | TK đối ứng (account.move.line.account_id) | [?] |
| STT | Index | `index` | Số thứ tự. | Lấy từ số thứ tự của dòng báo cáo. | STT (index) | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Dòng tổng
Dòng tổng được tính bằng tổng các giá trị của các dòng con thuộc cùng một đối tác.
- Nợ (Số phát sinh): Tổng các giá trị Nợ của các dòng con.
- Có (Số phát sinh): Tổng các giá trị Có của các dòng con.
- Số dư Nợ: Tổng các giá trị Số dư Nợ của các dòng con.
- Số dư Có: Tổng các giá trị Số dư Có của các dòng con.

Số dư đầu kỳ
Hệ thống lấy dữ liệu từ hàm `_get_partner_ledger_initial_balance`.
- Nợ (Số phát sinh): Giá trị tại thời điểm bắt đầu kỳ báo cáo.
- Có (Số phát sinh): Giá trị tại thời điểm bắt đầu kỳ báo cáo.
- Số dư Nợ: Giá trị tại thời điểm bắt đầu kỳ báo cáo.
- Số dư Có: Giá trị tại thời điểm bắt đầu kỳ báo cáo.

Số dư cuối kỳ
Hệ thống lấy dữ liệu từ hàm `_get_partner_ledger_strict_date`.
- Nợ (Số phát sinh): Giá trị tại thời điểm kết thúc kỳ báo cáo.
- Có (Số phát sinh): Giá trị tại thời điểm kết thúc kỳ báo cáo.
- Số dư Nợ: Giá trị tại thời điểm kết thúc kỳ báo cáo.
- Số dư Có: Giá trị tại thời điểm kết thúc kỳ báo cáo.

Quy tắc làm tròn
Hệ thống sử dụng độ chính xác của loại tiền tệ (`currency.precision`) để làm tròn các giá trị tính toán.

Quy tắc ngày
Dữ liệu được lấy dựa trên ngày kết thúc của bộ lọc thời gian hiện tại (`date_to`).

## 9. Ví dụ
[?] Chưa sinh được ví dụ.

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo đối tác → xb_account_reports.partner_ledger_client_menu | Không gắn nhóm riêng, theo quyền xem mục cha |

## 12. Hỏi đáp
#### Cột Nợ lấy từ đâu?
Tính bằng tổng các bút toán nợ sau khi quy đổi tỷ giá. Nguồn: Tổng nợ. Xem mục 7.

#### Cột Có lấy từ đâu?
Tính bằng tổng các bút toán có sau khi quy đổi tỷ giá. Nguồn: Tổng có. Xem mục 7.

#### Cột Số dư bên nợ lấy từ đâu?
Tính bằng tổng số dư nếu tổng số dư lớn hơn hoặc bằng 0.0. Nguồn: Số dư bên nợ. Xem mục 7.

#### Cột Số dư bên có lấy từ đâu?
Tính bằng cách lấy tổng số dư (balance) nhân với tỷ giá (rate) và độ chính xác (precision). Nếu tổng số dư nhỏ hơn 0.0 thì lấy giá trị tuyệt đối của nó, ngược lại thì bằng 0.0. Nguồn: Số dư bên có. Xem mục 7.

#### Cột Sổ nhật ký lấy từ đâu?
Lấy từ dữ liệu sổ nhật ký. Nguồn: Sổ nhật ký. Xem mục 7.

#### Vì sao số dư cuối kỳ của báo cáo Sổ cái đối tác khác với tổng các dòng con?
Số dư cuối kỳ được tính tại thời điểm kết thúc kỳ báo cáo. Tổng các dòng con là tổng các giá trị của các dòng con thuộc cùng một đối tác.

#### Vì sao báo cáo thiếu dòng?
Bộ lọc Chỉ chưa đối soát có thể khiến báo cáo không hiển thị dòng dữ liệu.

#### Vì sao số phát sinh Nợ của dòng tổng được tính khác nhau?
Số phát sinh Nợ của dòng tổng được tính bằng tổng các giá trị Nợ của các dòng con thuộc cùng một đối tác.

#### Vì sao số dư đầu kỳ của báo cáo Sổ cái đối tác khác với tổng các dòng con?
Số dư đầu kỳ được lấy từ dữ liệu tại thời điểm bắt đầu kỳ báo cáo.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
