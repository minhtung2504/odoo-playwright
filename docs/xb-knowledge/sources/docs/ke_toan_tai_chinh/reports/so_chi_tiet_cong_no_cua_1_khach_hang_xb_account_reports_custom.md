---
title: Sổ chi tiết công nợ của 1 khách hàng
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_account_reports_custom:customer_account_detail_ledger_report
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Sổ chi tiết công nợ của 1 khách hàng

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Sổ chi tiết công nợ của 1 khách hàng giúp kế toán theo dõi biến động công nợ của từng khách hàng theo thời gian. Báo cáo này phục vụ bộ phận kế toán và quản lý công nợ để kiểm soát các khoản phải thu hoặc phải trả. Dữ liệu được lấy từ các bút toán của khách hàng trong các chứng từ kế toán.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| [?] Chưa tìm thấy menu mở báo cáo | - |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng bảng phân tích. Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc trên màn hình | Bật |
|---|---|
| Phân cấp tài khoản | không |
| Khoảng ngày | có |
| Mở rộng tất cả | có |
| So sánh kỳ | không |
| Đối tác | có |
| Chỉ bút toán đã vào sổ / Bao gồm bút toán chưa vào sổ | không |
| Sổ nhật ký | không |
| Tài khoản phân tích | có |
| Tài khoản | có |

## 5. Dữ liệu nào được đưa vào
* Dữ liệu được lấy từ các dòng bút toán (`account.move.line`) thuộc các chứng từ kế toán.
* Hệ thống lọc các dòng bút toán dựa trên các điều kiện: công ty, khoảng ngày, loại tài khoản và các điều kiện lọc khác từ cấu hình báo cáo.
* Các dòng bút toán được lấy từ bảng dữ liệu của loại tài khoản tương ứng với tài khoản được chọn trong báo cáo.
* Hệ thống lấy dữ liệu từ các bút toán có liên quan đến đối tác (partner) được xác định từ trường đối tác trên dòng bút toán hoặc trên chứng từ gốc.
* Dữ liệu được lấy từ các bút toán có sự đối ứng giữa các tài khoản (counterpart) trong cùng một nhóm dòng (`line_group`) của cùng một chứng từ.
* Hệ thống lấy số dư đầu kỳ bằng cách tổng hợp các dòng bút toán thuộc loại tài khoản được chọn trong khoảng thời gian trước ngày bắt đầu của báo cáo.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị danh sách phẳng các dòng bút toán của khách hàng. Hệ thống không sử dụng cơ chế nhóm cha (parent grouping) và không có nút mở rộng (expand).

Báo cáo được sắp xếp theo thứ tự:
1. Ngày hạch toán
2. Tên bút toán
3. ID của dòng bút toán

Mỗi dòng trong báo cáo tương ứng với một dòng bút toán (`account.move.line`). Dòng tổng không được hiển thị trong báo cáo này.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Ngày | Date | `date` | Ngày của bút toán. | Lấy từ trường ngày của bút toán. | Ngày của bút toán (account.move.line.date) | [Code] |
| Mã ct | Code | `code` | Mã tài khoản đối ứng. | Lấy từ trường mã tài khoản của tài khoản đối ứng nếu bút toán không phải là bút toán nhiều đối ứng. | Mã tài khoản đối ứng (account.move.line.account_id) | [Code] |
| Số ct | Name | `name` | Số của bút toán. | Lấy từ trường tên của bút toán. | Số của bút toán (account.move.name) | [Code] |
| Số xác thực | Serial No | `confirm_number` | Số xác thực của bút toán. | Lấy từ trường số thứ tự của bút toán. | Số xác thực của bút toán (account.move.line.serial_no) | [Code] |
| Diễn giải | Description | `narration` | Diễn giải của bút toán. | Lấy từ trường diễn giải của bút toán. | Diễn giải của bút toán (account.move.line.name) | [Code] |
| TK Đ.Ứng | Counterpart Account | `counterpart_account` | Số tài khoản đối ứng | Lấy từ kết quả gộp chuỗi các mã tài khoản (account_account.code) có phát sinh giao dịch đối ứng trong cùng một bút toán (account_move.id) và cùng nhóm dòng (account_move_line.line_group). | Số tài khoản đối ứng (counterpart_account) | [Code] |
| PS Nợ | Debit | `debit` | Số tiền bên Nợ | Lấy giá trị debit (account_move_line.debit) nhân với tỷ giá (currency_table.rate) và làm tròn theo độ chính xác (currency_table.precision). | Số tiền bên Nợ (debit) | [Code] |
| PS có | Credit | `credit` | Số tiền bên Có | Lấy giá trị credit (account_move_line.credit) nhân với tỷ giá (currency_table.rate) và làm tròn theo độ chính xác (currency_table.precision). | Số tiền bên Có (credit) | [Code] |
| Vụ việc | Business Plan | `analytic_vv` | Vụ việc | Chưa xác định [?] | Vụ việc (analytic_vv) | [?] |
| Mã tự do | Free code | `free_code` | Mã tự do | Chưa xác định [?] | Mã tự do (free_code) | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Số dư đầu kỳ được tính toán dựa trên các bút toán có ngày lập trước hoặc bằng ngày bắt đầu của khoảng thời gian lọc. Hệ thống lấy tổng các giá trị từ trường Nợ và Có của các dòng có loại hiển thị không phải là phần mục hoặc ghi chú, trong phạm vi điều kiện lọc của báo cáo.

Số dư cuối kỳ được tính bằng cách cộng dồn Số dư đầu kỳ với tổng các dòng phát sinh trong khoảng thời gian lọc.

Các dòng phát sinh được lấy từ truy vấn SQL với các điều kiện sau:
- Lấy dữ liệu từ bảng bút toán.
- Kết nối với bảng tài khoản, bảng chứng từ và bảng đối tác.
- Lọc theo các điều kiện trong cấu hình báo cáo (thường là khoảng thời gian và loại tài khoản).
- Sắp xếp theo ngày, tên chứng từ và ID của bút toán.

Giá trị của các cột Nợ và Có được tính toán bằng cách lấy giá trị gốc nhân với tỷ giá tại ngày đến hạn, sau đó làm tròn theo độ chính xác của loại tiền tệ tương ứng.

> **Lưu ý:** Hệ thống không có dòng tổng riêng cho từng loại tài khoản trong báo cáo này.

## 9. Ví dụ
Dữ liệu gốc

| Ngày | Mã ct | Số ct | Số xác thực | Diễn giải | TK Đ.Ứng | PS Nợ | PS có | Vụ việc | Mã tự do |
|---|---|---|---|---|---|---|---|---|---|
| 01/01/2024 | 1110001 | INV/001 | SN001 | Thanh toán nợ | 1121000 | 100.00 | - | Dự án A | FC01 |
| 01/01/2024 | 1110001 | INV/001 | SN001 | Thanh toán nợ | 1121000 | - | 100.00 | Dự án A | FC01 |
| 02/01/2024 | 1110002 | INV/002 | SN002 | Thu tiền mặt | 1111000 | - | 50.00 | Dự án B | FC02 |
| 02/01/2024 | 1110002 | INV/002 | SN002 | Thu tiền mặt | 1111000 | 50.00 | - | Dự án B | FC02 |

Kết quả thay đổi theo bộ lọc

| Bộ lọc | Ngày | Mã ct | Số ct | Số xác thực | Diễn giải | TK Đ.Ứng | PS Nợ | PS có | Vụ việc | Mã tự do |
|---|---|---|---|---|---|---|---|---|---|---|
| Không chọn | 01/01/2024 | 1110001 | INV/001 | SN001 | Thanh toán nợ | 1121000 | 100.00 | - | Dự án A | FC01 |
| Không chọn | 01/01/2024 | 1110001 | INV/001 | SN001 | Thanh toán nợ | 1121000 | - | 100.00 | Dự án A | FC01 |
| Không chọn | 02/01/2024 | 1110002 | INV/002 | SN002 | Thu tiền mặt | 1111000 | - | 50.00 | Dự án B | FC02 |
| Không chọn | 02/01/2024 | 1110002 | INV/002 | SN002 | Thu tiền mặt | 1111000 | 50.00 | - | Dự án B | FC02 |
| Ngày 01/01/2024 | 01/01/2024 | 1110001 | INV/001 | SN001 | Thanh toán nợ | 1121000 | 100.00 | - | Dự án A | FC01 |
| Ngày 01/01/2024 | 01/01/2024 | 1110001 | INV/001 | SN001 | Thanh toán nợ | 1121000 | - | 100.00 | Dự án A | FC01 |
| Mã ct 1110002 | 02/01/2024 | 1110002 | INV/002 | SN002 | Thu tiền mặt | 1111000 | - | 50.00 | Dự án B | FC02 |
| Mã ct 1110002 | 02/01/2024 | 1110002 | INV/002 | SN002 | Thu tiền mặt | 1111000 | 50.00 | - | Dự án B | FC02 |

Kiểm tra phép tính

100.00 (PS Nợ) + 0.00 (PS có) = 100.00 (Tổng phát sinh)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| [?] Chưa tìm thấy menu mở báo cáo | - |

## 12. Hỏi đáp
#### Cột PS Nợ lấy từ đâu?
Lấy giá trị debit (account_move_line.debit) nhân với tỷ giá (currency_table.rate) và làm tròn theo độ chính xác (currency_table.precision). Nguồn: Số tiền bên Nợ (debit). Xem mục 7.

#### Cột PS có lấy từ đâu?
Lấy giá trị credit (account_move_line.credit) nhân với tỷ giá (currency_table.rate) và làm tròn theo độ chính xác (currency_table.precision). Nguồn: Số tiền bên Có (credit). Xem mục 7.

#### Cột Ngày lấy từ đâu?
Lấy từ trường ngày của bút toán. Nguồn: Ngày của bút toán. Xem mục 7.

#### Cột Mã ct lấy từ đâu?
Lấy từ trường mã tài khoản của tài khoản đối ứng nếu bút toán không phải là bút toán nhiều đối ứng. Nguồn: Mã tài khoản đối ứng. Xem mục 7.

#### Cột Số ct lấy từ đâu?
Lấy từ trường tên của bút toán. Nguồn: Số của bút toán. Xem mục 7.

#### Vì sao số dư đầu kỳ khác với tổng các dòng phát sinh trong kỳ?
Số dư đầu kỳ được tính toán dựa trên các bút toán có ngày lập trước hoặc bằng ngày bắt đầu của khoảng thời gian lọc. Tổng các dòng phát ứng trong kỳ được lấy từ truy vấn SQL với các điều kiện lọc trong cấu hình báo cáo.

#### Vì sao báo cáo thiếu dòng của các bút toán chưa vào sổ?
Bộ lọc Chỉ bút toán đã vào sổ hoặc Bao gồm bút toán chưa vào sổ hiện đang tắt.

#### Vì sao số dư cuối kỳ khác với tổng các dòng phát sinh trong kỳ?
Số dư cuối kỳ được tính bằng cách cộng dồn Số dư đầu kỳ với tổng các dòng phát sinh trong kỳ.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
