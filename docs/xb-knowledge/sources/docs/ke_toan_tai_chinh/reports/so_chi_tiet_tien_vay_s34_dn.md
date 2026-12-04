---
title: Sổ chi tiết tiền vay (S34-DN)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: S34-DN
report_id: l10n_vn_xb_account_reports_tt200:s34dn_report
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Sổ chi tiết tiền vay (S34-DN)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo vay → Sổ chi tiết tiền vay (S34-DN).
- Ai mở được: Hiển thị đầy đủ tính năng kế toán.
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Sổ chi tiết tiền vay (S34-DN) được sử dụng để theo dõi biến động dư nợ và các nghiệp vụ phát sinh liên quan đến các khoản vay của doanh nghiệp. Nhân viên kế toán sử dụng báo cáo này để kiểm tra chi tiết từng dòng bút toán, đối chiếu số dư và quản lý các khoản vay theo từng tài khoản kế toán. Dữ liệu của báo cáo được trích xuất từ các bút toán của các tài khoản vay được cấu hình trong hệ thống.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo vay → Sổ chi tiết tiền vay (S34-DN) | Hiển thị đầy đủ tính năng kế toán |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng màn hình báo cáo. Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc trên màn hình | Bật |
|---|---|
| Khoảng ngày | có |
| Sổ nhật ký | có |
| Mở rộng tất cả | không |
| So sánh kỳ | không |

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ các bút toán kế toán (`account.move.line`) thuộc các tài khoản vay được xác định trong hệ thống.
*   Hệ thống chỉ lấy các bút toán thuộc công ty hiện tại và có tài khoản nằm trong danh sách tài khoản vay.
*   Dữ liệu được lọc theo các điều kiện từ bộ lọc báo cáo (bao gồm khoảng ngày, loại tài khoản, v.v.) và áp dụng quy tắc phạm vi nghiêm ngặt (`strict_range`).
*   Các dòng dữ liệu có số tiền Nợ và Số tiền Có đều bằng 0 sẽ bị loại bỏ khỏi báo cáo.
*   Dữ liệu được kết hợp với thông tin từ các bảng: Bút toán (`account.move`), Hệ thống tài khoản (`account.account`), Nhật ký (`account.journal`), Đối tác (`res.partner`) và Tiền tệ (`res.currency`).
*   Dữ liệu hiển thị bao gồm ngày ghi sổ, số tiền Nợ, Số tiền Có, diễn giải, mã tài khoản, tên tài khoản, mã nhật ký, tên bút toán, ngày bút toán, tham chiếu bút toán, tham chiếu dòng và tên đối tác.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu bằng các thông tin chung về kỳ báo cáo và các điều kiện lọc dữ liệu. Nội dung báo cáo được chia thành các dòng chi tiết dựa trên các bút toán phát sinh trong kỳ.

Các dòng dữ liệu được sắp xếp theo thứ tự:
1. Ngày hạch toán
2. Số tham chiếu của bút toán
3. ID của dòng hạch toán

Dòng tổng không được xác định [?].

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Ngày, tháng ghi sổ | Ngày, tháng ghi sổ | `posting_date` | Ngày hệ thống ghi nhận bút toán. | Lấy từ trường date của bút toán. | Ngày của bút toán (account_move_line.date) | [Code] |
| Chứng từ - Số hiệu | Chứng từ - Số hiệu | `voucher_number` | Số hiệu của chứng từ kế toán. | Lấy từ trường ref của bút toán. | Số hiệu của bút toán (account_move.ref) | [Code] |
| Chứng từ - Ngày, tháng | Chứng từ - Ngày, tháng | `voucher_date` | Ngày lập chứng từ | Lấy từ trường Ngày, tháng trên chứng từ | Ngày, tháng (voucher_date) | [Code] |
| Diễn giải | Diễn giải | `description` | Nội dung diễn giải của bút toán. | Lấy từ trường name của bút toán. | Diễn giải của bút toán (account_move_line.name) | [Code] |
| TK đối ứng | TK đối ứng | `corresponding_account` | Cho biết tài khoản đối ứng của bút toán. | Lấy từ trường account_id của bút toán. | Tài khoản đối ứng (account_id) | [Code] |
| Ngày đến hạn thanh toán | Ngày đến hạn thanh toán | `due_date` | Cho biết ngày đến hạn thanh toán của khoản vay. | Lấy từ hàm _get_loan_due_dates dựa trên move_ids. | Ngày đến hạn thanh toán (due_date) | [Code] |
| Số tiền - Nợ | Số tiền - Nợ | `debit` | Cho biết số tiền bên Nợ của bút toán. | Lấy từ trường debit của bút toán. | Số tiền - Nợ (debit) | [Code] |
| Số tiền - Có | Số tiền - Có | `credit` | Cho biết số tiền bên Có của bút toán. | Lấy từ trường credit của bút toán. | Số tiền - Có (credit) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Ngày, tháng ghi sổ | Chứng từ - Số hiệu | Chứng từ - Ngày, tháng | Diễn giải | TK đối ứng | Ngày đến hạn thanh toán | Số tiền - Nợ | Số tiền - Có |
|---|---|---|---|---|---|---|---|
| 01/01/2024 | VV001 | 01/01/2024 | Giải ngân vốn vay | 111 | 01/01/2025 | - | 100,000,000 |
| 02/01/2024 | VV002 | 02/01/2024 | Trả gốc lãi | 112 | 02/01/2025 | 10,000,000 | - |
| 03/01/2024 | VV003 | 03/01/2024 | Thu lãi vay | 111 | 03/01/2025 | 500,000 | - |

Kiểm tra phép tính:
Số tiền - Nợ (10,000,000) + Số tiền - Có (100,000,000) = 110,000,000 (Tổng phát sinh).

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo vay → Sổ chi tiết tiền vay (S34-DN) | Hiển thị đầy đủ tính năng kế toán |

## 12. Hỏi đáp
#### Cột Số tiền - Nợ lấy từ đâu?
Lấy từ trường debit của bút toán. Nguồn: Số tiền - Nợ (debit). Xem mục 7.

#### Cột Số tiền - Có lấy từ đâu?
Lấy từ trường credit của bút toán. Nguồn: Số tiền - Có (credit). Xem mục 7.

#### Cột Ngày, tháng ghi sổ lấy từ đâu?
Lấy từ trường date của bút toán. Nguồn: Ngày của bút toán. Xem mục 7.

#### Cột Chứng từ - Số hiệu lấy từ đâu?
Lấy từ trường ref của bút toán. Nguồn: Số hiệu của bút toán. Xem mục 7.

#### Cột Chứng từ - Ngày, tháng lấy từ đâu?
Lấy từ trường Ngày, tháng trên chứng từ. Nguồn: Ngày, tháng. Xem mục 7.

#### Cần lưu ý gì khi dùng báo cáo này (HT-KT-244)?
Mã tài khoản được viết cứng trong hàm lấy danh sách tài khoản tiền vay với điều kiện bắt đầu bằng 341 và 342. Hệ thống không thể linh hoạt thay đổi tài khoản tiền vay nếu không sửa đổi mã nguồn. Xem mục 13.

#### Vì sao báo cáo thiếu dòng khi chọn bộ lọc Khoảng ngày?
Hệ thống lọc dữ liệu theo Khoảng ngày và Sổ nhật ký. Nếu dữ liệu không nằm trong khoảng ngày hoặc sổ nhật ký được chọn, dòng sẽ bị ẩn.

#### Vì sao báo cáo không hiển thị dòng tổng?
Báo cáo Sổ chi tiết tiền vay (S34-DN) không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
| Mã | Phát hiện | Ảnh hưởng | Mức | Mức tin cậy |
|---|---|---|---|---|
| HT-KT-244 | Mã tài khoản được viết cứng trong hàm lấy danh sách tài khoản tiền vay với điều kiện bắt đầu bằng 341 và 342 | Hệ thống không thể linh hoạt thay đổi tài khoản tiền vay nếu không sửa đổi mã nguồn | Cao | [Code] |

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
