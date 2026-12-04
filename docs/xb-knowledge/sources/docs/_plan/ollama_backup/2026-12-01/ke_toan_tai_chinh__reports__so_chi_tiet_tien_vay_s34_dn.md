---
title: Sổ chi tiết tiền vay (S34-DN)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: S34-DN
report_id: l10n_vn_xb_account_reports_tt200:s34dn_report
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Sổ chi tiết tiền vay (S34-DN)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo vay → Sổ chi tiết tiền vay (S34-DN).
- Ai mở được: Hiển thị đầy đủ tính năng kế toán.
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Sổ chi tiết tiền vay (S34-DN) dùng để theo dõi biến động dư nợ và các nghiệp vụ phát sinh liên quan đến các khoản vay của doanh nghiệp. Nhân viên kế toán sử dụng báo cáo này để kiểm tra chi tiết các dòng bút toán phát sinh trên các tài khoản vay. Dữ liệu báo cáo được trích xuất từ các bút toán kế toán có liên quan đến các tài khoản vay được cấu hình trong hệ thống.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo vay → Sổ chi tiết tiền vay (S34-DN) | Hiển thị đầy đủ tính năng kế toán |

## 3. Các cách xem và khác biệt
Báo cáo mở dưới dạng màn hình báo cáo. Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc trên màn hình | Bật |
|---|---|
| Khoảng ngày | có |
| Sổ nhật ký | có |
| Mở rộng tất cả | không |
| So sánh kỳ | không |

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ các bút toán kế toán (`account.move.line`) thuộc các tài khoản vay được xác định trong hệ thống.
*   Hệ thống lọc dữ liệu theo công ty hiện tại và các tài khoản vay thuộc danh mục vay.
*   Dữ liệu được lọc theo khoảng ngày và các điều kiện bổ sung từ bộ lọc báo cáo (ví dụ: loại tài khoản, trạng thái).
*   Hệ thống chỉ lấy các bút toán có số tiền Nợ hoặc Có khác 0.
*   Dữ liệu được kết nối với thông tin từ chứng từ kế toán (`account.move`), sổ nhật ký (`account.journal`), tài khoản kế toán (`account.account`) và đối tác (`res.partner`).
*   Dữ liệu được lọc theo phạm vi ngày dựa trên cấu hình `strict_range`.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu bằng phần tiêu đề và các thông tin định danh báo cáo. Nội dung báo cáo được trình bày theo dạng danh sách các dòng dữ liệu phát sinh từ các bút toán liên quan đến tài khoản vay.

Báo cáo không chia thành các khối nhóm riêng biệt mà hiển thị trực tiếp các dòng dữ liệu. Thứ tự sắp xếp mặc định của báo cáo dựa trên các tiêu chí sau:
1. Ngày hạch toán
2. Mã số bút toán
3. ID dòng hạch toán

Dòng tổng không xuất hiện trong báo cáo này.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Ngày, tháng ghi sổ | Ngày, tháng ghi sổ | `posting_date` | Ngày, tháng ghi sổ | Lấy từ trường ngày của bút toán (account_move_line.date) | Ngày, tháng ghi sổ (account_move_line.date) | [Code] |
| Chứng từ - Số hiệu | Chứng từ - Số hiệu | `voucher_number` | Chứng từ - Số hiệu | Lấy từ trường mã số hiệu của bút toán (account_move.ref) | Chứng từ - Số hiệu (account_move.ref) | [Code] |
| Chứng từ - Ngày, tháng | Chứng từ - Ngày, tháng | `voucher_date` | Chứng từ - Ngày, tháng | Lấy từ trường ngày của bút toán (account_move.date) | Chứng từ - Ngày, tháng (account_move.date) | [Code] |
| Diễn giải | Diễn giải | `description` | Diễn giải | Lấy từ trường diễn giải của bút toán (account_move_line.name) | Diễn giải (account_move_line.name) | [Code] |
| TK đối ứng | TK đối ứng | `corresponding_account` | TK đối ứng | Lấy từ trường mã tài khoản của bút toán (account_move.account_id) | TK đối ứng (account_move.account_id) | [Code] |
| Ngày đến hạn thanh toán | Ngày đến hạn thanh toán | `due_date` | [?] | Lấy từ hàm _get_loan_due_dates dựa trên move_id của bút toán | Ngày đến hạn thanh toán (account_move_line.date) | [Code] |
| Số tiền - Nợ | Số tiền - Nợ | `debit` | [?] | [?] | [?] | [?] |
| Số tiền - Có | Số tiền - Có | `credit` | [?] | [?] | [?] | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Ngày, tháng ghi sổ | Chứng từ - Số hiệu | Chứng từ - Ngày, tháng | Diễn giải | TK đối ứng | Ngày đến hạn thanh toán | Số tiền - Nợ | Số tiền - Có |
|---|---|---|---|---|---|---|---|
| 01/01/2024 | CV001 | 01/01/2024 | Giải ngân vốn vay | 111 | 01/01/2025 | - | 100,000,000 |
| 02/01/2024 | CV002 | 02/01/2024 | Trả lãi định kỳ | 112 | 02/01/2024 | 500,000 | - |
| 03/01/2024 | CV003 | 03/01/2024 | Trả gốc định kỳ | 112 | 03/01/2024 | - | 10,000,000 |

Kiểm tra phép tính:
100,000,000 (Số tiền - Có) + 500,000 (Số tiền - Nợ) = 100,500,000 (Tổng phát sinh)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo vay → Sổ chi tiết tiền vay (S34-DN) | Hiển thị đầy đủ tính năng kế toán |

## 12. Hỏi đáp
#### Cột Ngày, tháng ghi sổ lấy từ đâu?
Lấy từ trường ngày của bút toán (account_move_line.date). Nguồn: Ngày, tháng ghi sổ. Xem mục 7.

#### Cột Chứng từ - Số hiệu lấy từ đâu?
Lấy từ trường mã số hiệu của bút toán (account_move.ref). Nguồn: Chứng từ - Số hiệu. Xem mục 7.

#### Cột Chứng từ - Ngày, tháng lấy từ đâu?
Lấy từ trường ngày của bút toán (account_move.date). Nguồn: Chứng từ - Ngày, tháng. Xem mục 7.

#### Cột Diễn giải lấy từ đâu?
Lấy từ trường diễn giải của bút toán (account_move_line.name). Nguồn: Diễn giải. Xem mục 7.

#### Cột TK đối ứng lấy từ đâu?
Lấy từ trường mã tài khoản của bút toán (account_move.account_id). Nguồn: TK đối ứng. Xem mục 7.

#### Cần lưu ý gì khi dùng báo cáo này (HT-KT-244)?
Mã tài khoản được viết cứng trong code bằng cách sử dụng toán tử like với mã 341% và 342%. Khi cần thay đổi hoặc bổ sung mã tài khoản cho loại tiền vay, hệ thống không cho phép cấu hình linh hoạt và yêu cầu can thiệp vào mã nguồn. Xem mục 13.

#### Vì sao báo cáo thiếu dòng khi chọn bộ lọc Khoảng ngày?
Hệ thống lọc dữ liệu theo Khoảng ngày và Sổ nhật ký. Dữ liệu không nằm trong khoảng thời gian hoặc sổ nhật ký được chọn sẽ bị ẩn.

#### Vì sao báo cáo không hiển thị dòng tổng?
Báo cáo không có dòng tổng riêng.

#### Vì sao báo cáo thiếu dòng khi chọn bộ lọc So sánh kỳ?
Báo cáo không hiển thị dữ liệu khi bộ lọc So sánh kỳ không được bật.

## 13. Đánh giá hiện trạng
| Mã | Phát hiện | Ảnh hưởng | Mức | Mức tin cậy |
|---|---|---|---|---|
| HT-KT-244 | Mã tài khoản được viết cứng trong code bằng cách sử dụng toán tử like với mã 341% và 342% | Khi cần thay đổi hoặc bổ sung mã tài khoản cho loại tiền vay, hệ thống không cho phép cấu hình linh hoạt và yêu cầu can thiệp vào mã nguồn | Cao | [Code] |

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
