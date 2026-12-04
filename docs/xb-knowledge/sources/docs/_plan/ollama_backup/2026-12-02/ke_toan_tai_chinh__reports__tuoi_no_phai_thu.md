---
title: Tuổi nợ phải thu
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_account_reports:aged_receivable_report
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Tuổi nợ phải thu

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo đối tác → xb_account_reports.aged_receivable_client_menu.
- Ai mở được: theo quyền xem mục cha.
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Tuổi nợ phải thu được sử dụng bởi bộ phận kế toán để theo dõi và quản lý các khoản nợ từ khách hàng hoặc nợ phải trả cho nhà cung cấp theo từng khoảng thời gian. Báo cáo này lấy dữ liệu từ các bút toán và các bản đối chiếu công nợ để xác định số dư nợ quá hạn.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo đối tác → xb_account_reports.aged_receivable_client_menu | Không gắn nhóm riêng, theo quyền xem mục cha |

## 3. Các cách xem và khác biệt
Báo cáo mở dưới dạng bảng phân tích. Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc trên màn hình | Bật |
|---|---|
| Phân cấp tài khoản | không |
| Khoảng ngày | không |
| Mở rộng tất cả | có |
| So sánh kỳ | không |
| Đối tác | có |
| Chỉ bút toán đã vào sổ / Bao gồm bút toán chưa vào sổ | không |

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ các bút toán kế toán (`account.move.line`) có liên kết với đối tác (`partner_id` khác trống).
*   Hệ thống lọc các dòng dựa trên loại tài khoản (`account_type`) tương ứng với loại nợ phải thu hoặc phải trả.
*   Các dòng dữ liệu được lọc theo khoảng ngày dựa trên ngày đến hạn (`date_maturity`) hoặc ngày hạch toán (`date`), tùy thuộc vào việc có dữ liệu ngày đến hạn hay không.
*   Dữ liệu được lọc theo công ty và các điều kiện lọc khác từ cấu hình báo cáo.
*   Hệ thống loại trừ các dòng không thuộc loại tài khoản quy định hoặc không có thông tin đối tác.
*   Số dư được tính toán bằng cách lấy tổng số tiền trên bút toán, trừ đi số tiền đã đối chiếu (`partial_reconcile_debit`) và cộng với số tiền đối chiếu bổ sung (`partial_reconcile_credit`).

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Tuổi nợ phải thu hiển thị dữ liệu dựa trên loại tài khoản (Phải thu hoặc Phải trả) và các kỳ hạn nợ.

#### Nhóm dữ liệu
Báo cáo được chia thành các nhóm dựa trên:
*   Đối tác: Dữ liệu được nhóm theo tên đối tác.
*   Kỳ hạn: Dữ liệu được nhóm theo các khoảng thời gian (periods) được xác định từ ngày đến hạn hoặc ngày hạch toán.

#### Thứ tự sắp xếp
Hệ thống sắp xếp dữ liệu theo thứ tự Tên đối tác (Partner Name).

#### Dòng tổng
Dòng tổng được hiển thị dựa trên kết quả nhóm của đối tác và kỳ hạn. [?]

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Mã khách hàng | Customer ID | `line_code` | Mã khách hàng | Lấy từ trường tên của chứng từ (move_name) | Tên của chứng từ (move_name) | [Code] |
| Ngày Hóa đơn | Invoice Date | `invoice_date` | Ngày Hóa đơn | Lấy từ trường ngày hóa đơn của chứng từ (invoice_date) | Ngày hóa đơn của chứng từ (invoice_date) | [Code] |
| Nguyên tệ | Amount Currency | `amount_currency` | Nguyên tệ | Tính bằng tổng số tiền nguyên tệ (amount_currency) trừ đi tổng số tiền đối trừ nợ phải thu (debit_amount_currency) cộng với tổng số tiền đối trừ nợ phải trả (credit_amount_currency) nhân với hệ số (sign) | Số tiền nguyên tệ (amount_currency) | [Code] |
| Tài khoản | Account | `account_name` | Tài khoản | Lấy từ trường tên tài khoản (account_name) | Tên tài khoản (account_name) | [?] |
| Ngày Đến hạn | Due Date | `due_date` | Ngày Đến hạn | Lấy từ trường ngày đến hạn (date_maturity) hoặc ngày chứng từ (date) nếu ngày đến hạn trống | Ngày đến hạn (date_maturity) | [Code] |
| Tổng | Total | `total` | Tổng số dư nợ phải thu. | Tính tổng số dư dựa trên loại tài khoản nợ phải thu. | Tổng số dư (account.move.line.amount_currency) | [?] |
| Trong hạn | Current/ Not Due | `period0` | Số dư trong hạn. | Tính tổng số dư có ngày đến hạn hoặc ngày chứng từ trong khoảng thời gian hiện tại. | Số dư trong hạn (account.move.line.amount_currency) | [?] |
| 1-30 | 1-30 | `period1` | Số dư từ 1 đến 30 ngày quá hạn. | Tính tổng số dư có ngày đến hạn hoặc ngày chứng từ trong khoảng thời gian từ 1 đến 30 ngày. | Số dư 1-30 (account.move.line.amount_currency) | [?] |
| 30-60 | 30-60 | `period2` | Số dư từ 30 đến 60 ngày quá hạn. | Tính tổng số dư có ngày đến hạn hoặc ngày chứng từ trong khoảng thời gian từ 30 đến 60 ngày. | Số dư 30-60 (account.move.line.amount_currency) | [?] |
| 60-90 | 60-90 | `period3` | Số dư từ 60 đến 90 ngày quá hạn. | Tính tổng số dư có tích lũy từ 60 đến 90 ngày. | Số dư 60-90 (account.move.line.amount_currency) | [?] |
| 90-120 | 90-120 | `period4` | Số dư nợ phải thu trong khoảng thời gian từ 90 đến 120 ngày. | Tính tổng số tiền từ các bút toán có ngày đến hạn hoặc ngày chứng từ nằm trong khoảng thời gian 90-120 ngày. | Số dư của bút toán (account.move.line.amount_currency) | [Code] |
| Quá hạn | Overdue | `period5` | Số dư nợ phải thu quá hạn. | Tính tổng số tiền từ các bút toán có ngày đến hạn hoặc ngày chứng từ nằm ngoài khoảng thời gian quy định của báo cáo. | Số dư của bút toán (account.move.line.amount_currency) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Số dư đầu kỳ
Số dư đầu kỳ được tính bằng tổng các dòng phát sinh từ thời điểm bắt đầu đến trước ngày bắt đầu của kỳ báo cáo.
Công thức: `SUM(Số tiền)`
*   Số tiền: Được tính bằng tổng `Số tiền tiền tệ` của các dòng phát sinh, sau khi đã trừ đi số tiền đã đối chiếu (nếu có) và cộng lại số tiền đối chiếu ngược lại.
*   Quy tắc ngày: Hệ thống lấy ngày đến hạn (`date_maturity`) hoặc ngày hạch toán (`date`) tùy theo dữ liệu hiện có để so sánh với khoảng thời gian của kỳ báo cáo.
*   Quy tắc làm tròn: Chưa xác định [?].

Số dư cuối kỳ
Số dư cuối kỳ được tính bằng tổng các dòng phát sinh từ thời điểm bắt đầu đến ngày kết thúc của kỳ báo cáo.
Công thức: `SUM(Số tiền)`
*   Số tiền: Được tính bằng tổng `Số tiền tiền tệ` của các dòng phát sinh, sau khi đã trừ đi số tiền đã đối chiếu (nếu có) và cộng lại số tiền đối chiếu ngược lại.
*   Quy tắc ngày: Hệ thống lấy ngày đến hạn (`date_maturity`) hoặc ngày hạch toán (`date`) tùy theo dữ liệu hiện có để so sánh với khoảng thời gian của kỳ báo cáo.
*   Quy tắc làm tròn: Chưa xác định [?].

Dòng tổng
Không có dòng tổng riêng.

## 9. Ví dụ
| Mã khách hàng | Ngày Hóa đơn | Nguyên tệ | Tài khoản | Ngày Đến hạn | Tổng | Trong hạn | 1-30 | 30-60 | 60-90 | 90-120 | Quá hạn |
|---|---|---|---|---|---|---|---|---|---|---|---|
| KH001 | 01/01/2024 | 10,000,000 | 1121 | 15/01/2024 | 10,000,000 | 10,000,000 | 0 | 0 | 0 | 0 | 0 |
| KH002 | 01/01/2024 | 5,000,000 | 1121 | 01/01/2024 | 5,000,000 | 0 | 0 | 0 | 0 | 0 | 5,000,000 |
| KH003 | 01/01/2024 | 2,000,000 | 1121 | 01/01/2024 | 2,000,000 | 0 | 0 | 0 | 0 | 0 | 2,000,000 |
| KH004 | 01/01/2024 | 3,000,000 | 1121 | 01/01/2024 | 3,000,000 | 0 | 0 | 0 | 0 | 0 | 3,000,000 |

Kiểm tra phép tính:
10,000,000 (Tổng) = 10,000,000 (Trong hạn) + 0 (1-30) + 0 (30-60) + 0 (60-90) + 0 (90-120) + 0 (Quá hạn)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo đối tác → xb_account_reports.aged_receivable_client_menu | Không gắn nhóm riêng, theo quyền xem mục cha |

## 12. Hỏi đáp
#### Cột Nguyên tệ lấy từ đâu?
Tính bằng tổng số tiền nguyên tệ (amount_currency) trừ đi tổng số tiền đối trừ nợ phải thu (debit_amount_currency) cộng với tổng số tiền đối trừ nợ phải trả (credit_amount_currency) nhân với hệ số (sign). Nguồn: Số tiền nguyên tệ. Xem mục 7.

#### Cột Tổng lấy từ đâu?
Tính tổng số dư dựa trên loại tài khoản nợ phải thu. Nguồn: Tổng số dư. Xem mục 7.

#### Cột Trong hạn lấy từ đâu?
Tính tổng số dư có ngày đến hạn hoặc ngày chứng từ trong khoảng thời gian hiện tại. Nguồn: Số dư trong hạn. Xem mục 7.

#### Cột 1-30 lấy từ đâu?
Tính tổng số dư có ngày đến hạn hoặc ngày chứng từ trong khoảng thời gian từ 1 đến 30 ngày. Nguồn: Số dư 1-30. Xem mục 7.

#### Cột 30-60 lấy từ đâu?
Tính tổng số dư có ngày đến hạn hoặc ngày chứng từ trong khoảng thời gian từ 30 đến 60 ngày. Nguồn: Số dư 30-60. Xem mục 7.

#### Vì sao số dư đầu kỳ khác số dư cuối kỳ?
Số dư đầu kỳ tính từ thời điểm bắt đầu đến trước ngày bắt đầu của kỳ báo cáo, còn số dư cuối kỳ tính từ thời điểm bắt đầu đến ngày kết thúc của kỳ báo cáo.

#### Vì sao báo cáo thiếu dòng tổng?
Hệ thống không có dòng tổng riêng.

#### Vì sao số dư đầu kỳ và cuối kỳ đều sử dụng quy tắc ngày?
Hệ thống lấy ngày đến hạn hoặc ngày hạch toán tùy theo dữ liệu hiện có để so sánh với khoảng thời gian của kỳ báo cáo.

#### Vì sao số tiền trong báo cáo được tính toán khác nhau?
Số tiền được tính bằng tổng Số tiền tiền tệ sau khi trừ đi số tiền đã đối chiếu và cộng lại số tiền đối chiếu ngược lại.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
