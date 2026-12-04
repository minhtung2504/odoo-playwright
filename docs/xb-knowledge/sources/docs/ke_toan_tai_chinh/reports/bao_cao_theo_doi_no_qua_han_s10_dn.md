---
title: Báo cáo theo dõi nợ quá hạn (S10-DN)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: S10-DN
report_id: l10n_vn_cc1_account_reports:overdue_debt_tracking_report
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Báo cáo theo dõi nợ quá hạn (S10-DN)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.
> Phiên bản: hệ thống đang cài 17.0.2.0.18, source đọc được 17.0.2.0.16; số liệu và cảnh báo có thể khác, cần đối chiếu source mới.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo đối tác → Báo cáo theo dõi nợ quá hạn (S10-DN).
- Ai mở được: theo quyền xem mục cha.
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo theo dõi nợ quá hạn (S10-DN) được sử dụng để theo dõi các khoản nợ của khách hàng đã đến hạn thanh toán nhưng chưa được chi trả. Bộ phận kế toán và quản lý công nợ sử dụng báo cáo này để kiểm soát tình trạng nợ quá hạn của từng đối tác. Dữ liệu báo cáo được lấy từ các bút toán thuộc loại hóa đơn bán hàng và hoàn tiền bán hàng, dựa trên ngày đến hạn thanh toán của các dòng bút toán.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo đối tác → Báo cáo theo dõi nợ quá hạn (S10-DN) | Không gắn nhóm riêng, theo quyền xem mục cha |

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
*   Dữ liệu được lấy từ các dòng của bút toán kế toán.
*   Hệ thống chỉ chọn các dòng thuộc loại tài khoản Phải thu khách hàng.
*   Dòng phải có thông tin đối tác và đối tác đó phải có hạng khách hàng lớn hơn 0.
*   Dòng thuộc các loại bút toán Hóa đơn bán hàng hoặc Hoàn tiền bán hàng.
*   Dữ liệu được lọc theo khoảng ngày dựa trên ngày đến hạn (date_to) và các điều kiện lọc mặc định của báo cáo.
*   Các dòng không thuộc loại tài khoản Phải thu khách hàng hoặc không có thông tin đối tác sẽ bị loại bỏ khỏi báo cáo.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị danh sách các dòng bút toán có ngày đến hạn (Date Maturity) tính đến ngày chọn trong bộ lọc. Dữ liệu được nhóm theo đối tác, ngày và ID bút toán.

Báo cáo được sắp xếp theo thứ tự:
1. Tên đối tác
2. Ngày của dòng bút toán
3. ID bút toán

Dòng tổng được tính toán dựa trên tổng số tiền gốc của các dòng thuộc cùng một đối tác và cùng ngày.

> **Lưu ý:** Báo cáo chỉ bao gồm các bút toán thuộc loại tài khoản Phải thu khách hàng, có liên kết với đối tác có hạng khách hàng lớn hơn 0 và thuộc loại chứng từ Hóa đơn bán hàng hoặc Hoàn tiền bán hàng.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Stt | No. | `stt` | [?] | Số thứ tự tăng dần. | Số thứ tự (stt) | [?] |
| Mã khách | Customer Code | `partner_code` | [?] | [?] | [?] | [?] |
| Tên khách hàng | Customer Name | `partner_name` | [?] | [?] | [?] | [?] |
| Phân loại khách hàng | Customer Type | `partner_type` | [?] | [?] | [?] | [?] |
| Lãi suất quá hạn | Overdue Interest Rate | `overdue_interest_rate` | Cho biết lãi suất áp dụng cho khoản nợ quá hạn. | Lấy từ trường lãi suất quá hạn trên bút toán. | Lãi suất quá hạn (overdue_interest_rate) | [?] |
| Số hóa đơn | Invoice Number | `invoice_number` | [?] | [?] | [?] | [?] |
| Ngày hóa đơn | Invoice Date | `invoice_date` | Ngày phát hành hóa đơn | Lấy từ trường Ngày hóa đơn trên hóa đơn | Ngày hóa đơn (invoice_date) | [Code] |
| Hàng hóa dịch vụ | Goods and Services | `goods_service` | [?] | [?] | [?] | [?] |
| Thời hạn công nợ | Payment Term | `payment_term` | Thời hạn thanh toán của hóa đơn. | Lấy từ trường date_maturity. | Ngày đến hạn (account.move.line.date_maturity) | [Code] |
| Hạn t.toán | Due Date | `due_date` | Ngày đến hạn thanh toán. | Lấy từ trường date_maturity. | Ngày đến hạn (account.move.line.date_maturity) | [Code] |
| Số tiền khách hàng phải thanh toán | Invoice Amount | `invoice_amount` | Tổng số tiền trên hóa đơn. | Lấy từ trường balance của bút toán. | Số dư (account.move.line.balance) | [Code] |
| Đã thanh toán | Paid Amount | `paid_amount` | Tổng số tiền đã thanh toán. | Tổng hợp từ các bút toán đối chiếu (account.partial_reconcile) có max_date <= date_to. | Số tiền đối chiếu (account.partial_reconcile.amount) | [Code] |
| Còn phải thanh toán | Outstanding Amount | `residual_amount` | Số dư còn lại của bút toán. | Lấy giá trị từ trường balance (account.move.line.balance). | Số dư của bút toán (account.move.line.balance) | [Code] |
| Trong hạn | Current | `current_amount` | Số tiền trong hạn thanh toán. | Chưa xác định [?] | Chưa xác định [?] | [?] |
| Quá hạn 1-30 | Overdue 1-30 | `overdue_1_30` | Số tiền quá hạn từ 1 đến 30 ngày. | Chưa xác định [?] | Chưa xác định [?] | [?] |
| Quá hạn 31-60 | Overdue 31-60 | `overdue_31_60` | [?] | Chưa xác định [?] | Chưa xác định [?] | [?] |
| Quá hạn 61-90 | Overdue 61-90 | `overdue_61_90` | Số dư nợ quá hạn trong khoảng từ 61 đến 90 ngày. | Tính tổng số dư của các bút toán có ngày đến hạn quá hạn từ 61 đến 90 ngày. | Số dư nợ quá hạn 61-90 (account.move.line.balance) | [Code] |
| Quá hạn 91-150 | Overdue 91-150 | `overdue_91_150` | Số dư nợ quá hạn trong khoảng từ 91 đến 150 ngày. | Tính tổng số dư của các bút toán có ngày đến hạn quá hạn từ 91 đến 150 ngày. | Số dư ná quá hạn 91-150 (account.move.line.balance) | [Code] |
| Quá hạn 151-180 | Overdue 151-180 | `overdue_151_180` | Số dư nợ quá hạn trong khoảng từ 151 đến 180 ngày. | Tính tổng số dư của các bút toán có ngày đến hạn quá hạn từ 151 đến 180 ngày. | Số dư nợ quá hạn 151-180 (account.move.line.balance) | [Code] |
| Quá hạn 181-365 | Overdue 181-365 | `overdue_181_365` | Số dư nợ quá hạn trong khoảng từ 181 đến 365 ngày. | [?] | Số dư nợ quá hạn 181-365 (account.move.line.balance) | [Code] |
| Quá hạn >365 | Overdue Over 365 | `overdue_over_365` | Số dư nợ quá hạn trên 365 ngày. | Lấy từ trường ngày đến hạn (date_maturity) và so sánh với ngày hiện tại. | Số dư nợ quá hạn trên 365 ngày (overdue_over_365) | [Code] |
| Lãi quá hạn | Late Interest | `late_interest` | Số tiền lãi phát sinh từ việc chậm thanh toán. | Lấy từ trường lãi quá hạn (late_interest). | Số tiền lãi quá hạn (late_intent) | [?] |
| Hạn mức nợ | Credit Limit | `credit_limit` | [?] | [?] | [?] | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Truy cập báo cáo tại: Kế toán → Báo cáo → Báo cáo đối tác → Báo cáo theo dõi nợ quá hạn (S10-DN).

Báo cáo này cung cấp thông tin chi tiết về tình trạng nợ của khách hàng, phân loại nợ theo các khoảng thời gian quá hạn khác nhau và tính toán lãi suất quá hạn dựa trên các bút toán phát sinh.

#### Bảng cột



#### Ví dụ

Ví dụ số liệu minh họa cho báo cáo.

| Stt | Mã khách | Tên khách hàng | Phân loại khách hàng | Lãi suất quá hạn | Ngày hóa đơn | Hạn t.toán | Số tiền khách hàng phải thanh toán | Đã thanh toán | Còn phải thanh toán | Quá hạn 61-90 | Quá hạn 91-150 | Quá hạn 151-180 | Quá hạn 181-365 | Quá hạn >365 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | C001 | Công ty A | Đại lý | 1.5% | 01/01/2023 | 01/02/2023 | 10,000,000 | 2,000,000 | 8,000,000 | 0 | 0 | 0 | 0 | 8,000,000 |
| 2 | C002 | Công ty B | Khách lẻ | 1.2% | 01/01/2023 | 01/02/2023 | 5,000,000 | 0 | 5,000,000 | 0 | 0 | 0 | 0 | 5,000,000 |
| 3 | C003 | Công ty C | Đại lý | 1.5% | 01/01/2023 | 01/02/2023 | 2,000,000 | 0 | 2,000,000 | 0 | 0 | 0 | 0 | 2,000,000 |

Kiểm tra phép tính:
10,000,000 (Số tiền khách hàng phải thanh toán) - 2,000,000 (Đã thanh toán) = 8,000,000 (Còn phải thanh toán)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo đối tác → Báo cáo theo dõi nợ quá hạn (S10-DN) | Không gắn nhóm riêng, theo quyền xem mục cha |

## 12. Hỏi đáp
#### Cột Số tiền khách hàng phải thanh toán lấy từ đâu?
Lấy từ trường balance của bút toán. Nguồn: Số dư. Xem mục 7.

#### Cột Đã thanh toán lấy từ đâu?
Tổng hợp từ các bút toán đối chiếu (account.partial_reconcile) có max_date <= date_to. Nguồn: Số tiền đối chiếu. Xem mục 7.

#### Cột Còn phải thanh toán lấy từ đâu?
Lấy giá trị từ trường balance (account.move.line.balance). Nguồn: Số dư của bút toán. Xem mục 7.

#### Cột Quá hạn 61-90 lấy từ đâu?
Tính tổng số dư của các bút toán có ngày đến hạn quá hạn từ 61 đến 90 ngày. Nguồn: Số dư nợ quá hạn 61-90. Xem mục 7.

#### Cột Quá hạn 91-150 lấy từ đâu?
Tính tổng số dư của các bút toán có ngày đến hạn quá hạn từ 91 đến 150 ngày. Nguồn: Số dư ná quá hạn 91-150. Xem mục 7.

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
