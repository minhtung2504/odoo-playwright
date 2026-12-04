---
title: Sổ cái
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_account_reports:general_ledger_report
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Sổ cái

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo kiểm toán → xb_account_reports.general_ledger_client_menu.
- Ai mở được: theo quyền xem mục cha.
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Sổ cái được sử dụng để theo dõi chi tiết các nghiệp vụ phát sinh và biến động số dư của từng tài khoản kế toán trong một khoảng thời gian nhất định. Nhân viên kế toán và quản trị viên sử dụng báo cáo này để kiểm tra tính chính xác của việc ghi nhận bút toán và đối chiếu số dư. Dữ liệu báo cáo được tổng hợp từ các bút toán của các chứng từ kế toán.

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
*   Dữ liệu được lấy từ các bút toán (`account.move.line`) liên kết với tài khoản kế toán (`account.account`).
*   Hệ thống lấy dữ liệu dựa trên hai phạm vi:
    *   Số dư đầu kỳ và phạm vi nghiêm ngặt cho các tài khoản có cấu hình bao gồm số dư đầu kỳ (`include_initial_balance` là True).
    *   Phạm vi nghiêm ngặt cho các tài khoản không bao gồm số dư đầu kỳ (`include_initial_balance` là False).
*   Các dòng dữ liệu được lọc theo công ty, khoảng ngày và các điều kiện lọc từ người dùng.
*   Hệ thống chỉ lấy các dòng có tổng số phát sinh Nợ, tổng số phát sinh Có hoặc số dư của tài khoản khác 0.
*   Dữ liệu được nhóm theo mã tài khoản (`account.code`) và ID tài khoản (`account_id`).
*   Các giá trị Nợ, Có và Số dư được tính toán dựa trên tỷ giá của loại tiền tệ tương ứng tại ngày kết thúc của khoảng thời gian lọc.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Sổ cái hiển thị danh sách các tài khoản và biến động số dư trong kỳ. Dữ liệu được nhóm theo tài khoản và sắp xếp theo mã tài khoản.

Báo cáo chia thành các khối dữ liệu sau:
*   Số dư đầu kỳ: Hiển thị thông tin số dư từ các tài khoản có cấu hình bao gồm số dư đầu kỳ.
*   Phát sinh trong kỳ: Hiển thị các dòng bút toán trong phạm vi thời gian lọc.

Các dòng dữ liệu được sắp xếp theo thứ tự mã tài khoản tăng dần. Dòng tổng của mỗi tài khoản nằm ở cuối mỗi nhóm tài khoản tương ứng.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Ngày | Date | `date` | Ngày của bút toán | Lấy từ dữ liệu trong khoảng thời gian lọc của báo cáo | Ngày (date) | [?] |
| Ghi chú | Communication | `communication` | Ghi chú của bút toán | Lấy từ trường Ghi chú trên bút toán | Ghi chú (communication) | [?] |
| Đối tác | Partner | `partner_name` | Tên đối tác liên quan | Lấy từ trường Đối tác trên bút toán | Đối tác (partner_name) | [?] |
| Nguyên tệ | Amount Currency | `amount_currency` | Số tiền bằng nguyên tệ | Lấy từ trường Nguyên tệ trên bút toán | Nguyên tệ (amount_currency) | [?] |
| Nợ | Debit | `debit` | Tổng số tiền Nợ | Tính bằng tổng (account_move_line.debit * currency_table.rate) theo độ chính xác của loại tiền tệ | Nợ (debit) | [Code] |
| Có | Credit | `credit` | Số tiền ghi Có của bút toán. | Tính bằng tổng các giá trị Có của bút toán nhân với tỷ giá quy đổi. | Số Có của bút toán (account.move.line.credit) | [Code] |
| Số dư | Balance | `balance` | Số dư của bút toán. | Tính bằng tổng các giá trị Số dư của bút toán nhân với tỷ giá quy đổi. | Số dư của bút toán (account.move.line.balance) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Số dư đầu kỳ
Hệ thống lấy dữ liệu từ các bút toán có cấu hình cho phép bao gồm số dư đầu kỳ.
- Cách tính: Tổng các dòng có `account_id.include_initial_balance` là `True`.
- Quy tắc làm tròn: Làm tròn theo độ chính xác của loại tiền tệ (`currency_table.precision`).
- Quy tắc ngày: Dữ liệu được lấy từ phạm vi từ đầu đến hiện tại (`from_beginning`).

Số dư trong kỳ
Hệ thống lấy dữ liệu từ các bút toán không bao gồm số dư đầu kỳ.
- Cách tính: Tổng các dòng có `account_id.include_initial_balance` là `False`.
- Quy tắc làm tròn: Làm tròn theo độ chính xác của loại tiền tệ (`currency_table.precision`).
- Quy tắc ngày: Dữ liệu được lấy trong phạm vi nghiêm ngặt (`strict_range`).

Số dư cuối kỳ
Hệ thống tính toán số dư cuối kỳ dựa trên tổng hợp các dòng phát sinh trong kỳ và số dư đầu kỳ.
- Cách tính: Số dư cuối kỳ = Số dư đầu kỳ + (Tổng Nợ - Tổng Có).
- Quy tắc làm tròn: Làm tròn theo độ chính xác của loại tiền tệ (`currency_table.precision`).
- Quy tắc ngày: Dữ liệu được lấy trong phạm vi nghiêm ngặt (`strict_range`).

> **Lưu ý:** Hệ thống loại bỏ các dòng có tổng Nợ, tổng Có và số dư bằng 0 khỏi báo cáo.

## 9. Ví dụ
[?] Chưa sinh được ví dụ.

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo kiểm toán → xb_account_reports.general_ledger_client_menu | Không gắn nhóm riêng, theo quyền xem mục cha |

## 12. Hỏi đáp
#### Cột Nguyên tệ lấy từ đâu?
Lấy từ trường Nguyên tệ trên bút toán. Nguồn: Nguyên tệ. Xem mục 7.

#### Cột Nợ lấy từ đâu?
Tính bằng tổng (account_move_line.debit * currency_table.rate) theo độ chính xác của loại tiền tệ. Nguồn: Nợ (debit). Xem mục 7.

#### Cột Có lấy từ đâu?
Tính bằng tổng các giá trị Có của bút toán nhân với tỷ giá quy đổi. Nguồn: Số Có của bút toán. Xem mục 7.

#### Cột Số dư lấy từ đâu?
Tính bằng tổng các giá trị Số dư của bút toán nhân với tỷ giá quy đổi. Nguồn: Số dư của bút toán. Xem mục 7.

#### Cột Ngày lấy từ đâu?
Lấy từ dữ liệu trong khoảng thời gian lọc của báo cáo. Nguồn: Ngày (date). Xem mục 7.

#### Cần lưu ý gì khi dùng báo cáo này (HT-KT-249)?
Việc sử dụng UNION ALL mà không xử lý trùng lặp ID giữa các nguồn dữ liệu có thể dẫn đến việc hiển thị sai lệch hoặc trùng lặp dòng dữ liệu trên báo cáo Sổ cái. Hệ thống có thể lấy dữ liệu từ nhiều nguồn khác nhau nhưng không đảm bảo tính duy nhất của bản ghi, gây ảnh hưởng đến độ chính xác của số dư và doanh thu. Xem mục 13.

#### Vì sao số dư đầu kỳ khác số dư cuối kỳ?
Số dư đầu kỳ lấy từ các bút toán có cấu hình bao gồm số dư đầu kỳ. Số dư cuối kỳ được tính toán bằng cách cộng Số dư đầu kỳ với (Tổng Nợ - Tổng Có) trong kỳ.

#### Vì sao báo cáo thiếu dòng?
Hệ thống loại bỏ các dòng có tổng Nợ, tổng Có và số dư bằng 0 khỏi báo cáo.

#### Vì sao số dư trong kỳ khác số dư cuối kỳ?
Số dư trong kỳ lấy từ các bút toán không bao gồm số dư đầu kỳ. Số dư cuối ký được tính toán dựa trên tổng hợp các dòng phát sinh trong kỳ và số dư đầu kỳ.

## 13. Đánh giá hiện trạng
| Mã | Phát hiện | Ảnh hưởng | Mức | Mức tin cậy |
|---|---|---|---|---|
| HT-KT-249 | Việc sử dụng UNION ALL mà không xử lý trùng lặp ID giữa các nguồn dữ liệu có thể dẫn đến việc hiển thị sai lệch hoặc trùng lặp dòng dữ liệu trên báo cáo Sổ cái. | Hệ thống có thể lấy dữ liệu từ nhiều nguồn khác nhau nhưng không đảm bảo tính duy nhất của bản ghi, gây ảnh hưởng đến độ chính xác của số dư và doanh thu. | Trung bình | [Code] |

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
