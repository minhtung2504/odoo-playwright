---
title: Báo cáo theo dõi nợ quá hạn (S10-DN)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: S10-DN
report_id: l10n_vn_cc1_account_reports:overdue_debt_tracking_report
do_tin_cay: Code
cap_nhat: 2026-11-28
nguon: ollama
---
# Báo cáo theo dõi nợ quá hạn (S10-DN)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-28 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo đối tác → Báo cáo theo dõi nợ quá hạn (S10-DN).
- Ai mở được: theo quyền xem mục cha.
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo theo dõi nợ quá hạn (S10-DN) giúp bộ phận kế toán theo dõi các khoản nợ quá hạn của khách hàng dựa trên ngày đến hạn của chứng từ. Báo cáo này lấy dữ liệu từ các bút toán thuộc loại hóa đơn bán hàng và hoàn tiền bán hàng, kết hợp với dữ liệu đối chiếu để xác định số tiền đã thanh toán.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo đối tác → Báo cáo theo dõi nợ quá hạn (S10-DN) | Không gắn nhóm riêng, theo quyền xem mục cha |

## 3. Các cách xem và khác biệt
Báo cáo mở dưới dạng màn hình báo cáo. Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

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
*   Dữ liệu được lấy từ các dòng bút toán kế toán (`account.move.line`) thuộc loại tài khoản Phải thu khách hàng (`asset_receivable`).
*   Hệ thống chỉ chọn các dòng bút toán có liên kết với đối tác (`partner_id`) và đối tác đó phải có xếp hạng khách hàng (`customer_rank`) lớn hơn 0.
*   Các dòng bút toán phải thuộc loại chứng từ là Hóa đơn bán hàng (`out_invoice`) hoặc Hoàn tiền bán hàng (`out_refund`).
*   Dữ liệu được lọc theo khoảng ngày dựa trên trường Ngày đến hạn (`date_maturity`) và Ngày hạch toán (`date`) tính đến ngày chọn trong bộ lọc.
*   Hệ thống loại bỏ các dòng không có đối tác hoặc không thuộc loại tài khoản và loại chứng từ quy định.
*   Số tiền gốc được tính bằng tổng số dư của dòng bút toán sau khi quy đổi theo tỷ giá tại ngày đến hạn.
*   Số tiền đã thanh toán được tính dựa trên tổng số tiền từ các chứng từ đối chiếu một phần (`account.partial_reconcile`) có ngày đối chiếu (`max_date`) nhỏ hơn hoặc bằng ngày chọn trong bộ lọc.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu bằng các thông tin về đối tác và các bút toán phát sinh. Dữ liệu được nhóm theo đối tác, ngày đến hạn và ngày hạch toán.

Thứ tự sắp xếp mặc định của báo cáo dựa trên:
1. Tên đối tác.
2. Ngày đến hạn.
3. ID của dòng hạch toán.

Dòng tổng được hiển thị dựa trên các nhóm đối tác và ngày đến hạn.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Stt | No. | `stt` | Số thứ tự của dòng trong báo cáo. | Lấy từ số thứ tự của dòng. | Số thứ tự (stt) | [?] |
| Mã khách | Customer Code | `partner_code` | Mã khách hàng. | Lấy từ mã khách hàng. | Mã khách hàng (partner_code) | [?] |
| Tên khách hàng | Customer Name | `partner_name` | Tên khách hàng. | Lấy từ tên khách hàng. | Tên khách hàng (partner_name) | [Code] |
| Phân loại khách hàng | Customer Type | `partner_type` | Phân loại khách hàng. | Lấy từ phân loại khách hàng. | Phân loại khách hàng (partner_type) | [?] |
| Lãi suất quá hạn | Overdue Interest Rate | `overdue_interest_rate` | Lãi suất quá hạn. | Lấy từ lãi suất quá hạn. | Lãi suất quá hạn (overdue_interest_rate) | [?] |
| Số hóa đơn | Invoice Number | `invoice_number` | Số hóa đơn | Lấy từ trường Số hóa đơn (account.move.name) của bút toán. | Số hóa đơn (account.move.name) | [Code] |
| Ngày hóa đơn | Invoice Date | `invoice_date` | Ngày hóa đơn | Lấy từ trường Ngày hóa đơn (account.move.date) của bút toán. | Ngày hóa đơn (account.move.date) | [Code] |
| Hàng hóa dịch vụ | Goods and Services | `goods_service` | Hàng hóa dịch vụ | Lấy từ trường Hàng hóa dịch vụ (account.move.description) của bút toán. | Hàng hóa dịch vụ (account.move.description) | [?] |
| Thời hạn công nợ | Payment Term | `payment_term` | Thời hạn công nợ | Lấy từ trường Thời hạn công nợ (account.move.payment_term_id) của bút toán. | Thời hạn công nợ (account.move.payment_term_id) | [?] |
| Hạn t.toán | Due Date | `due_date` | Hạn thanh toán | Lấy từ trường Hạn thanh toán (account.move.line.date_maturity) của bút toán. | Hạn thanh toán (account.move.line.date_maturity) | [Code] |
| Số tiền khách hàng phải thanh toán | Invoice Amount | `invoice_amount` | Số tiền khách hàng phải thanh toán | Lấy tổng số dư của bút toán kế toán (balance) nhân với tỷ giá tại ngày đến hạn. | Số tiền gốc của bút toán (account_move.line.balance) | [Code] |
| Đã thanh toán | Paid Amount | `paid_amount` | Số tiền đã thanh toán | Tổng hợp từ các bút toán đối chiếu (partial_reconcile) thuộc loại nợ (debit) và có ngày đối chiếu nhỏ hơn hoặc bằng ngày đến hạn. | Số tiền đã thanh toán (partial_reconcile.amount) | [Code] |
| Còn phải thanh toán | Outstanding Amount | `residual_amount` | Số tiền còn phải thanh toán | Số tiền gốc của bút toán trừ đi số tiền đã thanh toán. | Số tiền còn lại (account_move.line.balance) | [Code] |
| Trong hạn | Current | `current_amount` | Số tiền trong hạn | Chưa xác định [?] | Số tiền trong hạn (current_amount) | [?] |
| Quá hạn 1-30 | Overdue 1-30 | `overdue_1_30` | Số tiền quá hạn 1-30 ngày | [?] | Số tiền quá hạn 1-30 ngày (overdue_1_30) | [?] |
| Quá hạn 31-60 | Overdue 31-60 | `overdue_31_60` | [?] | [?] | [?] | [?] |
| Quá hạn 61-90 | Overdue 61-90 | `overdue_61_90` | [?] | [?] | [?] | [?] |
| Quá hạn 91-150 | Overdue 91-150 | `overdue_91_150` | [?] | [?] | [?] | [?] |
| Quá hạn 151-180 | Overdue 151-180 | `overdue_151_180` | [?] | [?] | [?] | [?] |
| Quá hạn 181-365 | Overdue 181-365 | `overdue_181_365` | [?] | [?] | [?] | [?] |
| Quá hạn >365 | Overdue Over 365 | `overdue_over_365` | Số tiền quá hạn trên 365 ngày. | Tính tổng số dư của bút toán kế toán (account.move.line) thuộc loại tài sản phải thu. | Số dư của bút toán (account.move.line.balance) | [Code] |
| Lãi quá hạn | Late Interest | `late_interest` | Số tiền lãi quá hạn. | Chưa xác định [?] | Số tiền lãi quá hạn (late_interest) | [?] |
| Hạn mức nợ | Credit Limit | `credit_limit` | Hạn mức nợ. | Chưa xác định [?] | Hạn mức nợ (credit_limit) | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Stt | Mã khách | Tên khách hàng | Phân loại khách hàng | Số hóa đơn | Ngày hóa đơn | Hạn t.toán | Số tiền khách hàng phải thanh toán | Đã thanh toán | Còn phải thanh toán | Quá hạn >365 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | KH001 | Công ty A | Khách hàng lẻ | INV/2023/001 | 01/01/2023 | 01/02/2023 | 1.000.000 | 200.000 | 800.000 | 800.000 |
| 2 | KH002 | Công ty B | Đại lý | INV/2023/002 | 01/01/2023 | 01/02/2023 | 500.000 | 500.000 | 0 | 0 |
| 3 | KH003 | Công ty C | Khách hàng lẻ | INV/2023/003 | 01/01/2023 | 01/02/2023 | 2.000.000 | 1.000.000 | 1.000.000 | 1.000.000 |

Kiểm tra phép tính:
Số tiền khách hàng phải thanh toán (1.000.000) - Đã thanh toán (200.000) = Còn phải thanh toán (800.000)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo đối tác → Báo cáo theo dõi nợ quá hạn (S10-DN) | Không gắn nhóm riêng, theo quyền xem mục cha |

## 12. Hỏi đáp
#### Cột Số tiền khách hàng phải thanh toán lấy từ đâu?
Lấy tổng số dư của bút toán kế toán (balance) nhân với tỷ giá tại ngày đến hạn. Nguồn: Số tiền gốc của bút toán. Xem mục 7.

#### Cột Đã thanh toán lấy từ đâu?
Tổng hợp từ các bút toán đối chiếu (partial_reconcile) thuộc loại nợ (debit) và có ngày đối chiếu nhỏ hơn hoặc bằng ngày đến hạn. Nguồn: Số tiền đã thanh toán. Xem mục 7.

#### Cột Còn phải thanh toán lấy từ đâu?
Số tiền gốc của bút toán trừ đi số tiền đã thanh toán. Nguồn: Số tiền còn lại. Xem mục 7.

#### Cột Quá hạn >365 lấy từ đâu?
Tính tổng số dư của bút toán kế toán (account.move.line) thuộc loại tài sản phải thu. Nguồn: Số dư của bút toán. Xem mục 7.

#### Cột Stt lấy từ đâu?
Lấy từ số thứ tự của dòng. Nguồn: Số thứ tự (stt). Xem mục 7.

#### Vì sao báo cáo thiếu dòng của các đối tác?
Do bộ lọc Đối tác đang tắt.

#### Vì sao báo cáo không hiển thị các bút toán chưa vào sổ?
Vì bộ lọc Chỉ bút toán đã vào sổ / Bao gồm bút toán chưa vào sổ đang tắt.

#### Vì sao báo cáo không hiển thị các bút toán thuộc các khoảng ngày khác nhau?
Vì bộ lộc Khoảng ngày đang tắt.

#### Vì sao báo cáo không hiển thị các bút toán thuộc các phân cấp tài khoản?
Vì bộ lọc Phân cấp tài khoản đang tắt.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
