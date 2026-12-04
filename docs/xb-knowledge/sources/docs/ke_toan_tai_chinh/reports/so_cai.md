---
title: Sổ cái
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_account_reports:general_ledger_report
do_tin_cay: Code
cap_nhat: 2026-12-02
nguon: ollama
---
# Sổ cái

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-02 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo kiểm toán → xb_account_reports.general_ledger_client_menu.
- Ai mở được: theo quyền xem mục cha.
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Sổ cái được sử dụng để theo dõi chi tiết các nghiệp vụ phát sinh và biến động số dư của từng tài khoản kế toán trong một khoảng thời gian nhất định. Nhân viên kế toán và quản lý sử dụng báo cáo này để kiểm tra tính chính xác của việc ghi chép sổ sách, đối chiếu số liệu và phục vụ công tác quản trị tài chính. Dữ liệu của báo cáo được tổng hợp từ các bút toán trên các chứng từ kế toán.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo kiểm toán → xb_account_reports.general_ledger_client_menu | Không gắn nhóm riêng, theo quyền xem mục cha |

## 3. Các cách xem và khác biệt
Báo cáo Sổ cái hiển thị dưới dạng bảng phân tích. Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc trên màn hình | Bật |
|---|---|
| Khoảng ngày | có |
| Mở rộng tất cả | có |
| So sánh kỳ | không |
| Tài khoản phân tích | có |
| Sổ nhật ký | có |

## 5. Dữ liệu nào được đưa vào
Dữ liệu được lấy từ các bút toán kế toán (`account.move.line`) và tài khoản kế toán (`account.account`).

*   Hệ thống lấy dữ liệu từ hai phạm vi: từ đầu kỳ (bao gồm các tài khoản có thiết lập lấy số dư đầu kỳ) và phạm vi nghiêm ngặt (không bao gồm các tài khoản có thiết lập lấy số dư đầu kỳ).
*   Dữ liệu được lọc theo công ty, khoảng ngày và các điều kiện lọc khác từ người dùng.
*   Hệ thống chỉ lấy các dòng có tổng số phát sinh Nợ, tổng số phát sinh Có hoặc số dư của tài khoản khác 0.
*   Dữ liệu được nhóm theo mã tài khoản và ID tài khoản.
*   Các dòng dữ liệu được sắp xếp theo mã tài khoản trước khi hiển thị.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Sổ cái hiển thị danh sách các tài khoản và biến động số dư trong kỳ. Dữ liệu được trình bày theo cấu trúc phân cấp và nhóm theo tài khoản.

#### Khối dữ liệu
Báo cáo chia thành các khối nội dung sau:
*   Số dư đầu kỳ: Hiển thị số dư của tài khoản tại thời điểm bắt đầu khoảng thời gian lọc.
*   Phát sinh trong kỳ: Hiển thị các bút toán phát sinh trong khoảng thời gian được chọn.

#### Thứ tự sắp xếp
Dữ liệu trong báo cáo được sắp xếp theo Mã tài khoản (`account.code`).

#### Dòng tổng
Dòng tổng được tính toán và hiển thị trong phần mở rộng của từng tài khoản khi người dùng nhấn vào dòng đó. Cụ thể:
*   Số dư đầu kỳ: Lấy từ dữ liệu có cấu hình bao gồm số dư đầu kỳ.
*   Phát sinh trong kỳ: Lấy từ dữ liệu trong khoảng thời gian nghiêm ngặt (strict range) với điều kiện không bao gồm số dư đầu kỳ.
*   Số dư cuối kỳ: Được tính bằng cách cộng dồn các giá trị phát sinh từ số dư đầu kỳ.

> **Lưu ý:** Hệ thống chỉ hiển thị các dòng có giá trị phát sinh hoặc số dư khác 0.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Ngày | Date | `date` | Ngày của bút toán. | Lấy từ trường ngày của bút toán. | Ngày của bút toán (date) | [?] |
| Ghi chú | Communication | `communication` | [?] | [?] | [?] | [?] |
| Đối tác | Partner | `partner_name` | [?] | [?] | [?] | [?] |
| Nguyên tệ | Amount Currency | `amount_currency` | [?] | [?] | [?] | [?] |
| Nợ | Debit | `debit` | Số tiền ghi nhận trên bên Nợ của bút toán. | Tính tổng bằng cách lấy giá trị Nợ (account_move.line.debit) nhân với tỷ giá (res.currency.rate) và làm tròn theo độ chính xác của tiền tệ. | Số tiền Nợ (account_move.line.debit) | [Code] |
| Có | Credit | `credit` | Số tiền ghi nhận trên bên Có của bút toán. | Tính tổng bằng cách lấy giá trị Có (account_move.line.credit) nhân với tỷ giá (res.currency.rate) và làm tròn theo độ chính xác của tiền tệ. | Số tiền Có (account_move.line.credit) | [Code] |
| Số dư | Balance | `balance` | Số dư của tài khoản tại thời điểm báo cáo. | Tính tổng bằng cách lấy giá trị Số dư (account_move.line.balance) nhân với tỷ giá (res.currency.rate) và làm tròn theo độ chính xác của tiền tệ. | Số dư (account_move.line.balance) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Số dư đầu kỳ
Số dư đầu kỳ được tính dựa trên dữ liệu từ các bút toán có cấu hình bao gồm số dư đầu kỳ. Hệ thống lấy tổng giá trị của các bút toán trong phạm vi từ thời điểm bắt đầu đến thời điểm hiện tại của tài khoản.
*   Công thức: Tổng (Làm tròn (Số tiền Nợ * Tỷ giá, Độ chính xác của tiền tệ)))
*   Quy tắc làm tròn: Sử dụng độ chính xác của loại tiền tệ tương ứng.
*   Quy tắc ngày: Lấy dữ liệu từ phạm vi `from_beginning` với điều kiện tài khoản có cấu hình bao gồm số dư đầu kỳ.

Số dư cuối kỳ
Số dư cuối kỳ được tính dựa trên dữ liệu trong phạm vi thời gian được chọn. Hệ thống lấy tổng giá trị của các bút toán trong phạm vi thời gian cụ thể của tài khoản.
*   Công thức: Tổng (Làm tròn (Số tiền Nợ * Tỷ giá, Độ chính xác của tiền tệ)))
*   Quy tắc làm tròn: Sử dụng độ chính xác của loại tiền tệ tương ứng.
*   Quy tắc ngày: Lấy dữ liệu từ phạm vi `strict_range` với điều kiện tài khoản không bao gồm số dư đầu kỳ.

Số dư cuối kỳ (khi mở rộng dòng)
Khi người dùng nhấn vào một dòng để xem chi tiết, số dư cuối kỳ được tính bằng cách cộng dồn giá trị của các dòng phát sinh trong kỳ.
*   Công thức: Số dư = Tổng (Số tiền Nợ) - Tổng (Số tiền Có)
*   Quy tắc làm tròn: Hệ thống sử dụng hàm định dạng giá trị dựa trên loại dữ liệu và cấu hình hiển thị trống nếu bằng không.
*   Quy tắc ngày: Dữ liệu được lấy từ các dòng phát sinh trong phạm vi thời gian được chọn của tài khoản.

Dòng tổng
Không có dòng tổng riêng.

## 9. Ví dụ
Số liệu minh họa. Điều kiện: không có điều kiện lọc. Tài khoản 1111.

| Ngày | Số hiệu | Diễn giải | TK đối ứng | PS Nợ | PS Có | Số dư Nợ | Số dư Có |
|---|---|---|---|---|---|---|---|
| - | - | Số dư đầu kỳ | - | - | - | - | - |
| 01/01 | PV001 | Thu nhập từ bán hàng | 1111 | 1.000.000 | - | 1.000.000 | - |
| 01/01 | - | - | - | - | 5.000.000 | - | 4.000.000 |
| 01/01 | PV001 | Thu nhập từ bán hàng | 11_01 | - | 1.000.000 | - | 5.000.000 |
| 01/01 | - | Thu nhập từ bán hàng | - | - | - | - | 5.000.000 |
| - | - | Cộng số phát sinh | - | 1.000.000 | 6.000.000 | - | - |
| - | - | Số dư cuối kỳ | - | - | - | - | 5.000.000 |

Kiểm tra: - + 1.000.000 - 6.000.000 = -5.000.000.

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo kiểm toán → xb_account_reports.general_ledger_client_menu | Không gắn nhóm riêng, theo quyền xem mục cha |

## 12. Hỏi đáp
#### Cột Nợ lấy từ đâu?
Tính tổng bằng cách lấy giá trị Nợ (account_move.line.debit) nhân với tỷ giá (res.currency.rate) và làm tròn theo độ chính xác của tiền tệ. Nguồn: Số tiền Nợ. Xem mục 7.

#### Cột Có lấy từ đâu?
Tính tổng bằng cách lấy giá trị Có (account_move.line.credit) nhân với tỷ giá (res.currency.rate) và làm tròn theo độ chính xác của tiền tệ. Nguồn: Số tiền Có. Xem mục 7.

#### Cột Số dư lấy từ đâu?
Tính tổng bằng cách lấy giá trị Số dư (account_move.line.balance) nhân với tỷ giá (res.currency.rate) và làm tròn theo độ chính xác của tiền tệ. Nguồn: Số dư. Xem mục 7.

#### Cột Ngày lấy từ đâu?
Lấy từ trường ngày của bút toán. Nguồn: Ngày của bút toán (date). Xem mục 7.

#### Cần lưu ý gì khi dùng báo cáo này (HT-KT-249)?
Việc sử dụng UNION ALL mà không xử lý trùng lặp ID tài khoản có thể dẫn đến việc hiển thị sai dữ liệu hoặc lặp dòng trên báo cáo Sổ cái. Dữ liệu báo cáo không chính xác, gây khó khăn cho việc đối soát. Xem mục 13.

#### Vì sao số dư đầu kỳ khác số dư cuối kỳ?
Số dư đầu kỳ lấy từ phạm vi từ thời điểm bắt đầu đến thời điểm hiện tại của tài khoản. Số dư cuối kỳ tính dựa trên dữ liệu trong phạm vi thời gian được chọn.

#### Vì sao báo cáo thiếu dòng?
Người dùng cần kiểm tra bộ lọc Tài khoản phân tích và Sổ nhật ký. Các bộ lọc này đang được bật và có thể loại bỏ các dòng dữ liệu.

#### Vì sao số dư cuối kỳ khi mở rộng dòng khác với số dư cuối kỳ trên báo cáo?
Số dư cuối kỳ trên báo cáo tính dựa trên phạm việc thời gian được chọn. Số dư cuối kỳ khi mở rộng dòng được tính bằng cách cộng dồn giá trị của các dòng phát sinh trong kỳ.

## 13. Đánh giá hiện trạng
| Mã | Phát hiện | Ảnh hưởng | Mức | Mức tin cậy |
|---|---|---|---|---|
| HT-KT-249 | Việc sử dụng UNION ALL mà không xử lý trùng lặp ID tài khoản có thể dẫn đến việc hiển thị sai dữ liệu hoặc lặp dòng trên báo cáo Sổ cái. | Dữ liệu báo cáo không chính xác, gây khó khăn cho việc đối soát. | Trung bình | [Code] |

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
