---
title: Tuổi nợ phải thu
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_account_reports:aged_receivable_report
do_tin_cay: Code
cap_nhat: 2026-12-02
nguon: ollama
---
# Tuổi nợ phải thu

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-02 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.
> Phiên bản: hệ thống đang cài 17.0.0.1.32, source đọc được 17.0.0.1.31; số liệu và cảnh báo có thể khác, cần đối chiếu source mới.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo đối tác → xb_account_reports.aged_receivable_client_menu.
- Ai mở được: theo quyền xem mục cha.
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Tuổi nợ phải thu được sử dụng bởi bộ phận kế toán để theo dõi và quản lý các khoản nợ từ khách hàng chưa thanh toán. Báo cáo này giúp xác định các khoản nợ quá hạn dựa trên các khoảng thời gian cụ thể để có kế hoạch thu hồi nợ kịp thời. Dữ liệu báo cáo được tổng hợp từ các bút toán của các loại tài khoản nợ phải thu và nợ phải trả.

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
Dữ liệu được sử dụng để lập báo cáo Tuổi nợ phải thu bao gồm:

*   Dữ liệu được lấy từ các bút toán kế toán (`account.move.line`) thuộc các loại tài khoản được chỉ định (ví dụ: tài khoản phải thu hoặc tài khoản phải trả).
*   Hệ thống lọc các dòng dựa trên loại tài khoản (`account_type`) và yêu cầu dòng phải có thông tin đối tác (`partner_id` khác trống).
*   Các dòng dữ liệu được chọn dựa trên khoảng thời gian từ ngày đến (`date_to`) và các điều kiện lọc từ báo cáo (như công ty, khoảng ngày, loại tài khoản).
*   Báo cáo tính toán số dư dựa trên số tiền của bút toán sau khi đã trừ đi các khoản đã đối chiếu (`partial_reconcile`) và cộng lại các khoản đối chiếu bổ sung.
*   Dữ liệu được nhóm theo đối tác (`partner_id`), mã kỳ hạn (`period_key`) và tên đối tác.
*   Các dòng dữ liệu được lọc để đảm bảo ngày đến hạn hoặc ngày bút toán nằm trong khoảng thời gian của kỳ báo cáo.
*   Báo cáo loại bỏ các dòng không thuộc loại tài khoản quy định hoặc không có thông tin đối tác liên quan.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Tuổi nợ phải thu hiển thị dữ liệu dựa trên loại tài khoản (Phải thu hoặc Phải trả) và phân loại theo các kỳ hạn nợ.

#### Nhóm dữ liệu
Báo cáo được chia thành các nhóm dựa trên loại tài khoản:
*   Phải thu (Asset Receivable): Hiển thị các khoản nợ phải thu từ khách hàng.
*   Phải trả (Liability Payable): Hiển thị các khoản nợ phải trả cho nhà cung cấp.

#### Thứ tự sắp xếp
Dữ liệu trong báo cáo được sắp xếp theo Tên đối tác (`partner_name`).

#### Dòng tổng
Dòng tổng được hiển thị dựa trên kết quả nhóm của các dòng dữ liệu theo Đối tác và Khóa kỳ (`period_key`).

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Mã khách hàng | Customer ID | `line_code` | Mã định danh của khách hàng. | Lấy từ trường partner_id trên bút toán. | Mã khách hàng (partner_id) | [Code] |
| Ngày Hóa đơn | Invoice Date | `invoice_date` | Ngày phát hành hóa đơn. | Lấy từ trường invoice_date trên bút toán. | Ngày Hóa đơn (invoice_date) | [Code] |
| Nguyên tệ | Amount Currency | `amount_currency` | Số tiền bằng đồng tiền gốc của hóa đơn. | Tính bằng tổng (amount_currency) trừ đi (debit_amount_currency) cộng với (credit_amount_currency) rồi nhân với hệ số sign. | Nguyên tệ (amount_currency) | [Code] |
| Tài khoản | Account | `account_name` | Tên tài khoản kế toán. | Lấy từ trường account_name trên bút toán. | Tài khoản (account_name) | [Code] |
| Ngày Đến hạn | Due Date | `due_date` | Cho biết ngày đến hạn của khoản nợ. | Lấy từ trường date_maturity hoặc date của bút toán. | Ngày đến hạn của bút toán (account.move.line.date_maturity) | [Code] |
| Tổng | Total | `total` | Cho biết tổng số dư nợ. | Tính bằng tổng (amount_currency - partial_reconcile_debit + partial_reconcile_credit) * sign. | Tổng số tiền (account.move.line.amount_currency) | [Code] |
| Trong hạn | Current/ Not Due | `period0` | Cho biết số dư nợ trong hạn. | Tính bằng tổng (amount_currency - partial_reconcile_debit + partial_reconcile_credit) * sign cho các dòng có ngày đến hạn nằm trong khoảng thời gian của period_table_cte. | Số tiền trong hạn (account.move.line.amount_currency) | [Code] |
| 1-30 | 1-30 | `period1` | Cho biết số dư nợ từ 1 đến 30 ngày. | Tính bằng tổng (amount_currency - partial_reconcile_debit + partial_re_credit) * sign cho các dòng có ngày đến hạn nằm trong khoảng thời gian của period_table_cte. | Số tiền từ 1-30 ngày (account.move.line.amount_currency) | [Code] |
| 30-60 | 30-60 | `period2` | Số dư nợ phải thu trong khoảng thời gian từ 30 đến 60 ngày. | Tính tổng số tiền từ các bút toán có ngày đến hạn hoặc ngày chứng từ nằm trong khoảng thời gian quy định bởi period_table_cte. | Số dư từ các bút toán thuộc loại tài khoản phải thu (asset_receivable) (account_move_line.amount_currency) | [Code] |
| 60-90 | 60-90 | `period3` | Số dư nợ phải thu trong khoảng thời gian từ 60 đến 90 ngày. | Tính tổng số tiền từ các bút toán có ngày đến hạn hoặc ngày chứng từ nằm trong khoảng thời gian quy định bởi period_table_cte. | Số dư từ các bút toán thuộc loại tài khoản phải thu (asset_receivable) (account_move_line.amount_currency) | [Code] |
| 90-120 | 90-120 | `period4` | Số dư nợ phải thu trong khoảng thời gian từ 90 đến 120 ngày. | Tính tổng số tiền từ các bút toán có các ngày đến hạn hoặc ngày chứng từ nằm trong khoảng thời gian quy định bởi period_table_cte. | Số dư từ các bút toán thuộc loại tài khoản phải thu (asset_receivable) (account_move_line.amount_currency) | [Code] |
| Quá hạn | Overdue | `period5` | Số dư nợ phải thu quá hạn. | Tính tổng số tiền từ các bút toán có ngày đến hạn hoặc ngày chứng từ nằm trong khoảng thời gian quy định bởi period_table_cte. | Số dư từ các bút toán thuộc loại tài khoản phải thu (asset_receivable) (account_move_line.amount_currency) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Số dư đầu kỳ
Hệ thống lấy tổng số tiền từ các bút toán có ngày đến hạn hoặc ngày hạch toán nằm trong khoảng thời gian từ trước ngày bắt đầu của kỳ báo cáo đến ngày kết thúc của kỳ báo cáo.
Công thức tính:
`Tổng (Số tiền của bút toán - Số tiền đối chiếu nợ + Số tiền đối chiếu có) * Hệ số loại tài khoản`
Trong đó:
- Số tiền của bút toán: Tổng `Số tiền ngoại tệ` của các dòng hạch toán.
- Số tiền đối chiếu nợ: Tổng `Số tiền ngoại tệ` từ bảng đối chiếu thanh toán (`account_partial_reconcile`) với `Ngày đối chiếu tối đa` nhỏ hơn hoặc bằng ngày báo cáo.
- Số tiền đối chiếu có: Tổng `Số tiền ngoại tệ` từ bảng đối chiếu thanh toán (`account_partial_reconcile`) với `Ngày đối chiếu tối đa` nhỏ hơn hoặc bằng ngày báo cáo.
- Hệ số loại tài khoản: Bằng 1 nếu là tài khoản loại `asset_receivable` (Phải thu), bằng -1 nếu là tài khoản loại `liability_payable` (Phải trả).

Số dư cuối kỳ
Hệ thống lấy tổng số tiền từ các bút toán có ngày đến hạn hoặc ngày hạch toán nằm trong khoảng thời gian từ trước ngày bắt đầu của kỳ báo cáo đến ngày kết thúc của kỳ báo cáo.
Công thức tính:
`Tổng (Số tiền của bút toán - Số tiền đối chiếu nợ + Số tiền đối chiếu có) * Hệ số loại tài khoản`
Trong đó:
- Số tiền của bút toán: Tổng `Số tiền ngoại tệ` của các dòng hạch toán.
- Số tiền đối chiếu nợ: Tổng `Số tiền ngoại tệ` từ bảng đối chiếu thanh toán (`account_partial_reconcile`) với `Ngày đối chiếu tối đa` nhỏ hơn hoặc bằng ngày báo cáo.
- Số tiền đối chiếu có: Tổng `Số tiền ngoại tệ` từ bảng đối chiếu thanh toán (`account_partial_reconcile`) với `Ngày đối chiếu tối đa` nhỏ hơn hoặc bằng ngày báo cáo.
- Hệ số loại tài khoản: Bằng 1 nếu là tài khoản loại `asset_receivable` (Phải thu), bằng -1 nếu là tài khoản loại `liability_payable` (Phải trả).

Dòng tổng
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo Tuổi nợ phải thu hiển thị chi tiết các khoản nợ của khách hàng dựa trên thời gian quá hạn. Hệ thống phân loại số dư nợ vào các khoảng thời gian cụ thể để quản trị viên dễ dàng theo dõi các khoản nợ khó đòi.

Truy cập báo cáo tại: Kế toán → Báo cáo → Báo cáo đối tác → Tuổi nợ phải thu.

#### Cấu trúc báo cáo
Báo cáo hiển thị các thông tin sau:



#### Ví dụ
Ví dụ số liệu minh họa cho báo cáo Tuổi nợ phải thu.

| Mã khách hàng | Ngày Hóa đơn | Nguyên tệ | Tài khoản | Ngày Đến hạn | Tổng | Trong hạn | 1-30 | 30-60 | 60-90 | 90-120 | Quá hạn |
|---|---|---|---|---|---|---|---|---|---|---|---|
| C001 | 01/01/2023 | 1000 | 1210 | 01/01/2023 | 1000 | 0 | 0 | 0 | 0 | 0 | 1000 |
| C002 | 01/01/2023 | 500 | 1210 | 01/01/2023 | 500 | 0 | 0 | 0 | 0 | 0 | 500 |
| C003 | 01/01/2023 | 2000 | 1210 | 01/01/2023 | 2000 | 0 | 0 | 0 | 0 | 0 | 2000 |

Kiểm tra phép tính: 0 + 0 + 0 + 0 + 0 = 0 (Dòng 1)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo đối tác → xb_account_reports.aged_receivable_client_menu | Không gắn nhóm riêng, theo quyền xem mục cha |

## 12. Hỏi đáp
#### Cột Nguyên tệ lấy từ đâu?
Tính bằng tổng (amount_currency) trừ đi (debit_amount_currency) cộng với (credit_amount_currency) rồi nhân với hệ số sign. Nguồn: Nguyên tệ. Xem mục 7.

#### Cột Tổng lấy từ đâu?
Tính bằng tổng (amount_currency - partial_reconcile_debit + partial_reconcile_credit) * sign. Nguồn: Tổng số tiền. Xem mục 7.

#### Cột Trong hạn lấy từ đâu?
Tính bằng tổng (amount_currency - partial_reconcile_debit + partial_reconcile_credit) * sign cho các dòng có ngày đến hạn nằm trong khoảng thời gian của period_table_cte. Nguồn: Số tiền trong hạn. Xem mục 7.

#### Cột 1-30 lấy từ đâu?
Tính bằng tổng (amount_currency - partial_reconcile_debit + partial_re_credit) * sign cho các dòng có ngày đến hạn nằm trong khoảng thời gian của period_table_cte. Nguồn: Số tiền từ 1-30 ngày. Xem mục 7.

#### Cột 30-60 lấy từ đâu?
Tính tổng số tiền từ các bút toán có ngày đến hạn hoặc ngày chứng từ nằm trong khoảng thời gian quy định bởi period_table_cte. Nguồn: Số dư từ các bút toán thuộc loại tài khoản phải thu. Xem mục 7.

#### Vì sao số dư đầu kỳ khác với tổng số tiền của các bút toán?
Hệ thống tính toán dựa trên công thức (Số tiền của bút toán - Số tiền đối chiếu nợ + Số tiền đối chiếu có) * Hệ số loại tài khoản.

#### Vì sao báo cáo thiếu dòng?
Do bộ lọc Mở rộng tất cả đang được bật và các bộ lọc khác như Phân cấp tài khoản, Khoảng ngày, So sánh kỳ, Chỉ bút toán đã vào sổ đều đang tắt.

#### Vì sao số dư cuối kỳ khác với số tiền của các bút toán?
Hập thể thống toán dựa trên công thức (Số tiền của bút toán - Số tiền đối chiếu chiếu nợ + Số tiền đối chiếu có) * Hệ số loại tài khoản.

#### Vì sao báo cáo thiếu dòng?
Do bộ lọc Mở rộng tất cả được bật và các bộ lọc khác như Phân cấp tài khoản, Khoảng ngày, Số sánh kỳ, Chỉ vào sổ đều tắt.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
