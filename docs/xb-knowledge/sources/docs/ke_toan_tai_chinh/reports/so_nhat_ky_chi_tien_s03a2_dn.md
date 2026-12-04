---
title: Sổ Nhật ký chi tiền (S03a2-DN)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: S03a2-DN
report_id: l10n_vn_xb_account_reports_tt200:s03a2dn_report
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Sổ Nhật ký chi tiền (S03a2-DN)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo ngân hàng & tiền mặt → Sổ Nhật ký chi tiền (S03a2-DN).
- Ai mở được: Hiển thị đầy đủ tính năng kế toán.
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Sổ Nhật ký chi tiền (S03a2-DN) được sử dụng để theo dõi và quản lý các nghiệp vụ chi tiền mặt hoặc tiền gửi ngân hàng trong kỳ kế toán. Nhân viên kế toán sử dụng báo cáo này để kiểm tra chi tiết các dòng phát sinh chi tiền từ các chứng từ kế toán. Dữ liệu của báo cáo được trích xuất từ các bút toán và dòng định khoản thuộc loại tài khoản tiền mặt.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo ngân hàng & tiền mặt → Sổ Nhật ký chi tiền (S03a2-DN) | Hiển thị đầy đủ tính năng kế toán |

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
*   Dữ liệu được lấy từ các dòng bút toán thuộc các chứng từ có chứa tài khoản thuộc loại Tiền mặt (asset_cash).
*   Hệ thống lọc các dòng bút toán có số dư bên Có (Credit) lớn hơn 0.
*   Dữ liệu được lọc theo công ty hiện tại của người dùng.
*   Dữ liệu được lọc trong khoảng ngày từ ngày bắt đầu đến ngày kết thúc được chọn trong bộ lọc.
*   Dữ liệu được lấy từ các dòng bút toán có liên kết với chứng từ kế toán.
*   Dữ liệu được lọc theo các tài khoản thuộc loại Tiền mặt được xác định trong hệ thống.
*   Các dòng bút toán không thuộc loại Tiền mặt hoặc không có số dư bên Có trong khoảng thời gian được chọn sẽ bị loại bỏ.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu bằng phần tiêu đề và các thông tin lọc dữ liệu. Nội dung báo cáo được chia thành các dòng chi tiết cho từng bút toán phát sinh trong kỳ.

Các dòng dữ liệu được sắp xếp theo thứ tự thời gian của ngày hạch toán, sau đó là theo mã chứng từ.

Dòng tổng không được xác định [?].

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Ngày ghi số | Date Entry | `date` | Ngày ghi sổ của bút toán. | Lấy từ trường date của account_move_line. | Ngày của bút toán (account_move_line.date) | [Code] |
| Mã chứng từ | Journal Code | `journal_code` | Mã của sổ nhật ký. | Lấy từ trường code của account_journal. | Mã sổ nhật ký (journal.code) | [Code] |
| Số chứng từ | Doc Number | `move_name` | Số của bút toán. | Lấy từ trường name của account_move. | Số của bút toán (account_move.name) | [Code] |
| Diễn giải | Description | `description` | Nội dung diễn giải của bút toán. | Lấy từ trường name của account_move_line. | Diễn giải của bút toán (account_move_line.name) | [Code] |
| TK có khác | Credit Account | `credit_account` | Số tài khoản có của bút toán. | Lấy từ trường tài khoản (account.account) | Số tài khoản (account.account.code) | [Code] |
| Ghi có 111, 112 | Credit 111,112 | `credit_111_112` | Số tiền ghi có cho tài khoản 111, 112. | Chưa xác định [?] | Chưa xác định [?] | [?] |
| Hàng hóa | Goods | `goods` | Giá trị hàng hóa. | Chưa xác định [?] | Chưa xác định [?] | [?] |
| Phải trả | Payables | `payables` | Số tiền phải trả. | [?] | Chưa xác định [?] | [?] |
| Chi phí bán hàng | Selling Expenses | `selling_expenses` | Số tiền chi phí bán hàng. | Lấy từ trường selling_expenses. | Số tiền chi phí bán hàng (selling_expenses) | [Code] |
| Chi phí quản lý | Administrative Expenses | `admin_expenses` | Số tiền chi phí quản lý. | Lấy từ trường admin_expenses. | Số tiền chi phí quản lý (admin_expenses) | [Code] |
| Ghi nợ khác | Other Debit | `other_debit` | Số tiền ghi nợ khác. | Lấy từ tiền gửi hoặc tiền mặt. | Số tiền ghi nợ khác (other_debit) | [?] |
| Tài khoản nợ | Debit Account | `debit_account` | Tên tài khoản nợ. | Lấy từ trường debit_account. | Tên tài khoản nợ (debit_account) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo Sổ Nhật ký chi tiền (S03a2-DN) hiển thị danh sách các bút toán chi tiền từ sổ nhật ký. Người dùng có thể xem báo cáo này tại đường dẫn: Kế toán → Báo cáo → Báo cáo ngân hàng & tiền mặt → Sổ Nhật ký chi tiền (S03a2-DN).

#### Các bộ lọc và ảnh hưởng
Báo cáo hỗ trợ các bộ lọc sau:
*   Ngày bắt đầu và Ngày kết thúc: Lọc các dòng phát sinh trong khoảng thời gian được chọn.
*   Số tài khoản: Lọc các dòng có tài khoản thuộc danh mục được chọn.
*   Số chứng từ: Lọc các bút toán có số chứng từ khớp với điều kiện.
*   Diễn giải: Lọc các bút toán có nội dung diễn giải chứa từ khóa được chọn.

Các bộ lọc này ảnh hưởng đến các dòng phát sinh trong báo cáo. Các dòng không thỏa mãn điều kiện sẽ bị loại bỏ khỏi danh sách hiển thị.

#### Cột báo cáo


#### Ví dụ
Ví dụ số liệu minh họa cho báo cáo:

| Ngày ghi số | Mã chứng từ | Số chứng từ | Diễn giải | TK có khác | Ghi có 111, 112 | Hàng hóa | Phải trả | Chi phí bán hàng | Chi phí quản lý | Ghi nợ khác | Tài khoản nợ |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 01/01/2024 | J001 | INV/001 | Thanh toán tiền hàng | 111 | 1,000,000 | 800,000 | 200,000 | 0 | 0 | 0 | Tài khoản A |
| 02/01/2024 | J001 | INV/002 | Chi phí vận chuyển | 111 | 0 | 0 | 0 | 50,000 | 0 | 0 | Tài khoản B |
| 03/01/2024 | J001 | INV/003 | Chi phí văn phòng | 111 | 0 | 0 | 0 | 0 | 30,000 | 0 | Tài khoản C |

Kiểm tra phép tính: 800,000 + 200,000 = 1,000,000 (Số liệu minh họa)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo ngân hàng & tiền mặt → Sổ Nhật ký chi tiền (S03a2-DN) | Hiển thị đầy đủ tính năng kế toán |

## 12. Hỏi đáp
#### Cột Chi phí bán hàng lấy từ đâu?
Lấy từ trường selling_expenses. Nguồn: Số tiền chi phí bán hàng. Xem mục 7.

#### Cột Chi phí quản lý lấy từ đâu?
Lấy từ trường admin_expenses. Nguồn: Số tiền chi phí quản lý. Xem mục 7.

#### Cột Ghi nợ khác lấy từ đâu?
Lấy từ tiền gửi hoặc tiền mặt. Nguồn: Số tiền ghi nợ khác. Xem mục 7.

#### Cột Ngày ghi số lấy từ đâu?
Lấy từ trường date của account_move_line. Nguồn: Ngày của bút toán. Xem mục 7.

#### Cột Mã chứng từ lấy từ đâu?
Lấy từ trường code của account_journal. Nguồn: Mã sổ nhật ký. Xem mục 7.

#### Vì sao báo cáo không có dòng tổng riêng?
Hệ thống không thiết lập dòng tổng riêng cho báo cáo này.

#### Vì sao báo cáo thiếu dòng khi chọn bộ lọc Khoảng ngày?
Hệ thống lọc dữ liệu theo Khoảng ngày và Sổ nhật ký nhưng không mở rộng tất cả dữ liệu.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
