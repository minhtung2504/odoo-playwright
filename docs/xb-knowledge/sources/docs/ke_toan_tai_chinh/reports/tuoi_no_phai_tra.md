---
title: Tuổi nợ phải trả
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_account_reports:aged_payable_report
do_tin_cay: Code
cap_nhat: 2026-12-02
nguon: ollama
---
# Tuổi nợ phải trả

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-02 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.
> Phiên bản: hệ thống đang cài 17.0.0.1.32, source đọc được 17.0.0.1.31; số liệu và cảnh báo có thể khác, cần đối chiếu source mới.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo đối tác → xb_account_reports.aged_payable_client_menu.
- Ai mở được: theo quyền xem mục cha.
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Tuổi nợ phải trả được sử dụng để theo dõi và phân tích các khoản nợ phải trả cho đối tác theo các khoảng thời gian quá hạn khác nhau. Bộ phận kế toán sử dụng báo cáo này để quản lý dòng tiền và đánh giá tình trạng nợ của doanh nghiệp. Dữ liệu báo cáo được tổng hợp từ các bút toán của các loại tài khoản nợ phải trả.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo đối tác → xb_account_reports.aged_payable_client_menu | Không gắn nhóm riêng, theo quyền xem mục cha |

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
Dữ liệu báo cáo Tuổi nợ phải trả được tổng hợp từ các nguồn và điều kiện sau:

*   Dữ liệu được lấy từ các bút toán (Account Move Lines) có liên kết với đối tác (Partner).
*   Hệ thống lọc các bút toán dựa trên loại tài khoản (Account Type) là Nợ phải thu (asset_receivable) hoặc Nợ phải trả (liability_payable).
*   Các dòng dữ liệu được lọc theo khoảng thời gian dựa trên ngày đến hạn (Date Maturity) hoặc ngày hạch toán (Date) nằm trong các kỳ báo cáo được xác định từ ngày đến hạn của báo cáo.
*   Hệ thống loại bỏ các bút toán không có đối tác liên kết (Partner ID là trống).
*   Số dư của mỗi dòng được tính toán bằng cách lấy tổng số tiền trên bút toán, trừ đi số tiền đã đối chiếu (Partial Reconciliation) ở bên Nợ và cộng với số tiền đã đối chiếu ở bên Có.
*   Dữ liệu được nhóm theo đối tác, mã tài khoản và kỳ báo cáo.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Tuổi nợ phải trả hiển thị dữ liệu phân tích số dư nợ phải trả của các đối tác dựa trên các khoảng thời gian (periods) được xác định từ ngày đến hiện tại.

Báo cáo được chia thành các khối dữ liệu dựa trên đối tác và các khoảng thời gian nợ. Cụ thể:
*   Nhóm theo đối tác: Dữ liệu được nhóm theo tên đối tác.
*   Nhóm theo thời kỳ: Dữ liệu được phân bổ vào các cột tương ứng với các khoảng thời gian nợ (ví dụ: 0-30 ngày, 31-60 ngày...).

Thứ tự sắp xếp của báo cáo được quy định như sau:
1.  Tên đối tác: Các dòng được sắp xếp theo thứ tự bảng chữ cái của tên đối tác.
2.  Thời kỳ: Trong cùng một đối tác, các dòng được sắp xếp theo thứ tự các khoảng thời gian nợ.

Dòng tổng của báo cáo nằm ở cuối mỗi nhóm đối tác hoặc cuối báo cáo tùy thuộc vào cấu hình hiển thị của báo cáo đối tác. [?]

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Mã khách hàng | Customer ID | `line_code` | Mã định danh của đối tác. | Lấy từ trường partner_id của bút toán. | Mã khách hàng (partner_id) | [Code] |
| Ngày Hóa đơn | Invoice Date | `invoice_date` | Ngày phát hành hóa đơn. | Lấy từ trường invoice_date của hóa đơn. | Ngày Hóa đơn (invoice_date) | [Code] |
| Nguyên tệ | Amount Currency | `amount_currency` | Số tiền trên đơn vị tiền tệ gốc. | Tính bằng tổng (amount_currency của bút toán - tổng debit_amount_currency của đối chiếu một phần + tổng credit_amount_currency của đối chiếu một phần) nhân với hệ số sign. | Nguyên tệ (amount_currency) | [Code] |
| Tài khoản | Account | `account_name` | Tên tài khoản kế toán. | Lấy từ trường account_name của bút toán. | Tài khoản (account_name) | [Code] |
| Ngày Đến hạn | Due Date | `due_date` | Ngày đến hạn của bút toán. | Lấy từ trường ngày đến hạn (date_maturity) hoặc ngày bút toán (date). | Ngày đến hạn của bút toán (date__maturity) | [Code] |
| Tổng | Total | `total` | Tổng số tiền của bút toán. | Tính bằng tổng (amount) của các bút toán trong kỳ. | Tổng số tiền (amount) | [Code] |
| Trong hạn | Current/ Not Due | `period0` | [?] | Tính bằng tổng (amount) của các bút toán có ngày đến hạn nằm trong khoảng thời gian của kỳ hiện tại. | Số tiền trong hạn (amount) | [Code] |
| 1-30 | 1-30 | `period1` | [?] | Tính bằng tổng (amount) của các bút toán có ngày đến hạn nằm trong khoảng thời gian của kỳ 1-30 ngày. | Số tiền trong khoảng 1-30 ngày (amount) | [Code] |
| 30-60 | 30-60 | `period2` | Số dư nợ phải trả trong khoảng thời gian từ 30 đến 60 ngày. | Tính tổng số tiền từ các bút toán có ngày đến hạn hoặc ngày chứng từ nằm trong khoảng thời gian được xác định bởi period_table_cte. | Số dư từ các bút toán thuộc loại tài khoản nợ phải trả (liability_payable) (account_move_line.amount_currency) | [Code] |
| 60-90 | 60-90 | `period3` | Số dư nợ phải trả trong khoảng thời gian từ 60 đến 90 ngày. | Tính tổng số tiền từ các bút toán có ngày đến hạn hoặc ngày chứng từ nằm trong khoảng thời gian được xác định bởi period_table_cte. | Số dư từ các bút toán thuộc loại tài khoản nợ phải trả (liability_payable) (account_move_line.amount_currency) | [Code] |
| 90-120 | 90-120 | `period4` | Số dư nợ phải trả trong khoảng thời gian từ 90 đến 120 ngày. | Tính tổng số tiền từ các bút toán có ngày đến hạn hoặc ngày chứng từ nằm trong khoảng thời gian được xác định bởi period_table_cte. | Số dư từ các bút toán thuộc loại tài khoản nợ phải trả (liability_payable) (account_move_line.amount_currency) | [Code] |
| Quá hạn | Overdue | `period5` | Số dư nợ phải trả quá hạn. | Tính tổng số tiền từ các bút toán có ngày đến hạn hoặc ngày chứng từ nằm trong khoảng thời gian được xác định bởi period_table_cte. | Số dư từ các bút toán thuộc loại tài khoản nợ phải trả (liability_payable) (account_move_line.amount_currency) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Số dư đầu kỳ
Số dư đầu kỳ được tính dựa trên tổng các dòng phát sinh từ trước thời điểm báo cáo.
Công thức: `SUM(Số tiền)` của các dòng có ngày đến hạn hoặc ngày chứng từ trước ngày bắt đầu của kỳ báo cáo.
Quy tắc ngày: Hệ thống lấy ngày từ trường Ngày đến hạn (nếu có) hoặc Ngày chứng từ để so sánh với khoảng thời gian của kỳ báo cáo.
Quy tắc làm tròn: Không có dòng tổng riêng.

Số dư cuối kỳ
Số dư cuối kỳ được tính dựa trên tổng các dòng phát sinh đến thời điểm báo cáo.
Công thức: `SUM(Số tiền)` của các dòng có ngày đến hạn hoặc ngày chứng từ nằm trong khoảng thời gian từ ngày bắt đầu đến ngày kết thúc của kỳ báo cáo.
Quy tắc ngày: Hệ thống lấy ngày từ trường Ngày đến hạn (nếu có) hoặc Ngày chứng từ để so sánh với khoảng thời gian của kỳ báo cáo.
Quy tắc làm tròn: Không có dòng tổng riêng.

Dòng tổng
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo Tuổi nợ phải trả hiển thị chi tiết số dư nợ phải trả của khách hàng theo các khoảng thời gian quá hạn khác nhau. Báo cáo này giúp kế toán theo dõi các khoản nợ đến hạn và quá hạn để có kế hoạch thu hồi nợ kịp thời.

Truy cập báo cáo tại: Kế toán → Báo cáo → Báo cáo đối tác → Tuổi nợ phải trả.

#### Cấu trúc báo cáo
Báo cáo hiển thị các cột sau:



#### Ví dụ số liệu minh họa
Ví dụ về cách hiển thị dữ liệu trên báo cáo với các số liệu minh họa:

| Mã khách hàng | Ngày Hóa đơn | Nguyên tệ | Tài khoản | Ngày Đến hạn | Tổng | Trong hạn | 1-30 | 30-60 | 60-90 | 90-120 | Quá hạn |
|---|---|---|---|---|---|---|---|---|---|---|---|
| C001 | 01/01/2023 | 1000 | 113100 | 01/01/2023 | 1000 | 1000 | - | - | - | - | - |
| C001 | 01/01/2023 | 500 | 113100 | 01/01/2023 | 500 | - | 500 | - | - | - | - |
| C001 | 01/01/2023 | 200 | 113100 | 01/01/2023 | 200 | - | - | 200 | - | - | - |

Kiểm tra phép tính:
1000 + 500 + 200 = 1700 (Tổng cộng các giá trị tại cột Tổng)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo đối tác → xb_account_reports.aged_payable_client_menu | Không gắn nhóm riêng, theo quyền xem mục cha |

## 12. Hỏi đáp
#### Cột Nguyên tệ lấy từ đâu?
Tính bằng tổng (amount_currency của bút toán - tổng debit_amount_currency của đối chiếu một phần + tổng credit_amount_currency của đối chiếu một phần) nhân với hệ số sign. Nguồn: Nguyên tệ. Xem mục 7.

#### Cột Tổng lấy từ đâu?
Tính bằng tổng (amount) của các bút toán trong kỳ. Nguồn: Tổng số tiền (amount). Xem mục 7.

#### Cột Trong hạn lấy từ đâu?
Tính bằng tổng (amount) của các bút toán có ngày đến hạn nằm trong khoảng thời gian của kỳ hiện tại. Nguồn: Số tiền trong hạn (amount). Xem mục 7.

#### Cột 1-30 lấy từ đâu?
Tính bằng tổng (amount) của các bút toán có ngày đến hạn nằm trong khoảng thời gian của kỳ 1-30 ngày. Nguồn: Số tiền trong khoảng 1-30 ngày (amount). Xem mục 7.

#### Cột 30-60 lấy từ đâu?
Tính tổng số tiền từ các bút toán có ngày đến hạn hoặc ngày chứng từ nằm trong khoảng thời gian được xác định bởi period_table_cte. Nguồn: Số dư từ các bút toán thuộc loại tài khoản nợ phải trả. Xem mục 7.

#### Vì sao số dư đầu kỳ khác với số dư cuối kỳ?
Số dư đầu kỳ được tính từ các dòng phát sinh trước ngày bắt đầu của kỳ báo cáo. Số dư cuối kỳ được tính từ các dòng phát sinh trong khoảng thời gian từ ngày bắt đầu đến ngày kết thúc của kỳ báo báo cáo.

#### Vì sao báo cáo thiếu dòng?
Hệ thống sử dụng bộ lọc Mở rộng tất cả và Đối tác để hiển thị dữ liệu. Nếu dữ liệu không khớp với các điều kiện lọc này, dòng sẽ bị ẩn.

#### Vì sao số dư đầu kỳ khác với số dư cuối cấp tài khoản?
Số dư đầu kỳ được tính dựa trên ngày đến hạn hoặc ngày chứng từ trước ngày bắt đầu của kỳ báo cáo. Phân cấp tài khoản không được bật trong cấu hình mặc định của báo cáo này.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
