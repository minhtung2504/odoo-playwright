---
title: Tuổi nợ phải trả
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_account_reports:aged_payable_report
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Tuổi nợ phải trả

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo đối tác → xb_account_reports.aged_payable_client_menu.
- Ai mở được: theo quyền xem mục cha.
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Tuổi nợ phải trả giúp bộ phận kế toán theo dõi các khoản nợ chưa thanh toán từ đối tác theo từng khoảng thời gian. Báo cáo này được sử dụng để quản lý dòng tiền và đánh giá tình trạng nợ quá hạn của doanh nghiệp. Dữ liệu được trích xuất từ các bút toán có liên quan đến đối tác và các khoản đối chiếu hóa đơn.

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
*   Dữ liệu được lấy từ các bút toán kế toán có liên kết với đối tác (đối tác khác trống).
*   Hệ thống lọc các dòng dựa trên loại tài khoản là Nợ phải trả và các bút toán có liên quan đến đối tác.
*   Dữ liệu được lọc theo khoảng thời gian dựa trên ngày đến hạn hoặc ngày hạch toán nằm trong các kỳ báo cáo được xác định từ ngày đến.
*   Hệ thống loại trừ các dòng không thuộc loại tài khoản nợ phải trả hoặc không có thông tin đối tác.
*   Số dư được tính toán bằng cách lấy tổng số tiền trên bút toán trừ đi số tiền đã đối chiếu nợ và cộng với số tiền đã đối chiếu có.
*   Dữ liệu được nhóm theo đối tác, mã tài khoản và các kỳ hạn nợ để hiển thị trên báo cáo.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Tuổi nợ phải trả hiển thị thông tin chi tiết về các khoản nợ phải trả của đối tác dựa trên các khoảng thời gian (period) được cấu hình.

Báo cáo được chia thành các khối dữ liệu dựa trên:
*   Đối tác: Nhóm các dòng dữ liệu theo tên đối tác.
*   Khoảng thời gian: Nhóm các dòng dữ liệu theo các kỳ tuổi nợ (ví dụ: 0-30 ngày, 31-60 ngày...).

Thứ tự sắp xếp mặc định của báo cáo là theo Tên đối tác.

Dòng tổng được hiển thị tại mỗi nhóm đối tác và mỗi khoảng thời gian để tổng hợp số dư.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Mã khách hàng | Customer ID | `line_code` | Mã khách hàng | Lấy từ trường định danh khách hàng | Mã khách hàng (line_code) | [?] |
| Ngày Hóa đơn | Invoice Date | `invoice_date` | Ngày Hóa đơn | Lấy từ ngày hóa đơn của chứng từ | Ngày Hóa đơn (invoice_date) | [Code] |
| Nguyên tệ | Amount Currency | `amount_currency` | Nguyên tệ | Tính bằng tổng số tiền nguyên tệ trừ đi số tiền đối trừ nợ phải thu cộng với số tiền đối trừ nợ phải trả | Nguyên tệ (amount_currency) | [Code] |
| Tài khoản | Account | `account_name` | Tài khoản | Lấy từ tên tài khoản kế toán | Tài khoản (account_name) | [?] |
| Ngày Đến hạn | Due Date | `due_date` | Ngày Đến hạn | Lấy từ ngày đến hạn của chứng từ | Ngày Đến hạn (due_date) | [?] |
| Tổng | Total | `total` | Tổng số dư nợ phải trả. | Tính tổng số dư dựa trên loại tài khoản nợ phải trả. | Tổng số dư (amount_currency) | [Code] |
| Trong hạn | Current/ Not Due | `period0` | [?] | Tính tổng số dư trong khoảng thời gian hiện tại. | Số dư trong hạn (amount_currency) | [Code] |
| 1-30 | 1-30 | `period1` | [?] | Tính tổng số dư trong khoảng thời gian 1-30 ngày. | Số dư 1-30 (amount_currency) | [Code] |
| 30-60 | 30-60 | `period2` | [?] | Tính tổng số dư trong khoảng thời gian 30-60 ngày. | Số dư 30-60 (amount_currency) | [Code] |
| 60-90 | 60-90 | `period3` | [?] | Tính tổng số dư trong khoảng thời gian 60-90 ngày. | Số dư 60-90 (amount_currency) | [Code] |
| 90-120 | 90-120 | `period4` | Số dư nợ phải trả trong khoảng thời gian từ 90 đến 120 ngày. | Tính tổng số tiền dựa trên các bút toán có ngày đến hạn hoặc ngày chứng từ nằm trong khoảng thời gian 90-120 ngày. | Số dư của bút toán (amount_currency) | [Code] |
| Quá hạn | Overdue | `period5` | Số dư nợ phải trả quá hạn. | Tính tổng số tiền dựa trên các bút toán có ngày đến hạn hoặc ngày chứng từ nằm trong khoảng thời gian Quá hạn. | Số dư của bút toán (amount_currency) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Số dư đầu kỳ
Số dư đầu kỳ được tính dựa trên tổng các dòng phát sinh từ thời điểm bắt đầu đến trước ngày báo cáo.
Công thức: `SUM(Số tiền)`
*   Số tiền: Là giá trị của cột Số tiền sau khi đã xử lý qua hàm `_get_customs_lines_aged_balance`.
*   Điều kiện lọc: Lấy các dòng có ngày đến hạn hoặc ngày chứng từ nhỏ hơn ngày bắt đầu của kỳ báo cáo.
*   Quy tắc ngày: Sử dụng `date_to` từ cấu hình báo cáo để xác định mốc thời gian.
*   Quy tắc làm tròn: Chưa xác định [?].

Số dư cuối kỳ
Số dư cuối kỳ là tổng các dòng phát sinh tính đến ngày báo cáo.
Công thức: `SUM(Số tiền)`
*   Số tiền: Là giá trị của cột Số tiền sau khi đã xử lý qua hàm `_get_customs_lines_aged_balance`.
*   Điều kiện lọc: Lấy các dòng có ngày đến hạn hoặc ngày chứng từ nhỏ hơn hoặc bằng ngày `date_to` từ cấu hình báo cáo.
*   Quy tắc ngày: Sử dụng `date_to` từ cấu hình báo cáo để xác định mốc thời gian.
*   Quy tắc làm tròn: Chưa xác định [?].

Dòng tổng
Không có dòng tổng riêng.

## 9. Ví dụ
| Mã khách hàng | Ngày Hóa đơn | Nguyên tệ | Tài khoản | Ngày Đến hạn | Tổng | Trong hạn | 1-30 | 30-60 | 60-90 | 90-120 | Quá hạn |
|---|---|---|---|---|---|---|---|---|---|---|---|
| KH001 | 01/01/2024 | 10,000,000 | 3311 | 15/01/2024 | 10,000,000 | 10,000,000 | - | - | - | - | - |
| KH002 | 01/01/2024 | 5,000,000 | 3311 | 01/02/2024 | 5,000,000 | - | 5,000,000 | - | - | - | - |
| KH003 | 01/01/2024 | 2,000,000 | 3311 | 01/01/2024 | 2,000,000 | - | - | - | - | - | 2,000,000 |

Kiểm tra phép tính:
10,000,000 (Tổng) = 10,000,000 (Trong hạn) + 0 (1-30) + 0 (30-60) + 0 (60-90) + 0 (90-120) + 0 (Quá hạn)
5,000,000 (Tổng) = 0 (Trong hạn) + 5,000,000 (1-30) + 0 (30-60) + 0 (60-90) + 0 (90-120) + 0 (Quá hạn)
2,000,000 (Tổng) = 0 (Trong hạn) + 0 (1-30) + 0 (30-60) + 0 (60-90) + 0 (90-120) + 2,000,000 (Quá hạn)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo đối tác → xb_account_reports.aged_payable_client_menu | Không gắn nhóm riêng, theo quyền xem mục cha |

## 12. Hỏi đáp
#### Cột Nguyên tệ lấy từ đâu?
Tính bằng tổng số tiền nguyên tệ trừ đi số tiền đối trừ nợ phải thu cộng với số tiền đối trừ nợ phải trả. Nguồn: Nguyên tệ. Xem mục 7.

#### Cột Tổng lấy từ đâu?
Tính tổng số dư dựa trên loại tài khoản nợ phải trả. Nguồn: Tổng số dư. Xem mục 7.

#### Cột Trong hạn lấy từ đâu?
Tính tổng số dư trong khoảng thời gian hiện tại. Nguồn: Số dư trong hạn. Xem mục 7.

#### Cột 1-30 lấy từ đâu?
Tính tổng số dư trong khoảng thời gian 1-30 ngày. Nguồn: Số dư 1-30. Xem mục 7.

#### Cột 30-60 lấy từ đâu?
Tính tổng số dư trong khoảng thời gian 30-60 ngày. Nguồn: Số dư 30-60. Xem mục 7.

#### Vì sao số dư đầu kỳ khác số dư cuối kỳ?
Số dư đầu kỳ tính trên các dòng có ngày đến hạn hoặc ngày chứng từ nhỏ hơn ngày bắt đầu của kỳ báo cáo. Số dư cuối kỳ tính trên các dòng có ngày đến hạn hoặc ngày chứng từ nhỏ hơn hoặc bằng ngày date_to từ cấu hình báo cáo.

#### Vì sao báo cáo thiếu dòng?
Bộ lọc Mở rộng tất cả đang được bật và bộ lọc Phân cấp tài khoản, Khoảng ngày, So sánh kỳ, Chỉ bút toán đã vào sổ đều đang tắt.

#### Vì sao số dư đầu kỳ được tính dựa trên tổng các dòng phát sinh từ thời điểm bắt đầu đến trước ngày báo cáo?
Hệ thống tính toán dựa trên tổng giá trị của cột Số tiền sau khi xử lý qua hàm _get_customs_lines_aged_balance với điều kiện lọc ngày đến hạn hoặc ngày chứng từ nhỏ hơn ngày bắt đầu của kỳ báo cáo.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
