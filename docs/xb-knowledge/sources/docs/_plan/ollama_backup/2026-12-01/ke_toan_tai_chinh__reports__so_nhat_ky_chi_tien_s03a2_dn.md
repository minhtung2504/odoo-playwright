---
title: Sổ Nhật ký chi tiền (S03a2-DN)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: S03a2-DN
report_id: l10n_vn_xb_account_reports_tt200:s03a2dn_report
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Sổ Nhật ký chi tiền (S03a2-DN)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo ngân hàng & tiền mặt → Sổ Nhật ký chi tiền (S03a2-DN).
- Ai mở được: Hiển thị đầy đủ tính năng kế toán.
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Sổ Nhật ký chi tiền (S03a2-DN) dùng để theo dõi và tổng hợp các nghiệp vụ chi tiền mặt hoặc tiền gửi ngân hàng trong một khoảng thời gian nhất định. Kế toán sử dụng báo cáo này để kiểm soát dòng tiền ra và đối chiếu với sổ quỹ hoặc sổ tiền gửi. Dữ liệu của báo cáo được trích xuất từ các bút toán thuộc loại tài khoản tiền mặt và tiền gửi ngân hàng.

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
*   Dữ liệu được lấy từ các bút toán kế toán thuộc loại tài khoản tiền mặt (asset_cash).
*   Hệ thống lọc các bút toán có số dư bên Có (credit) lớn hơn 0.
*   Dữ liệu chỉ bao gồm các bút toán thuộc công ty hiện tại đang đăng nhập.
*   Dữ liệu được lọc theo khoảng ngày từ ngày bắt đầu đến ngày kết thúc trong bộ lọc báo cáo.
*   Các bút toán không thuộc loại tài khoản tiền mặt hoặc không có số dư bên Có sẽ bị loại bỏ khỏi báo cáo.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu bằng các thông tin định danh và tiêu đề. Nội dung báo cáo được chia thành các dòng dữ liệu chi tiết của các bút toán phát sinh trong kỳ.

Các dòng dữ liệu được sắp xếp theo thứ tự thời gian của ngày hạch toán, sau đó là theo mã chứng từ.

Dòng tổng nằm ở cuối báo cáo.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Ngày ghi số | Date Entry | `date` | Ngày ghi số của bút toán | Lấy từ trường ngày của bút toán | Ngày của bút toán (account.move.line.date) | [Code] |
| Mã chứng từ | Journal Code | `journal_code` | Mã chứng từ | Lấy từ trường mã của sổ nhật ký | Mã sổ nhật ký (account.journal.code) | [Code] |
| Số chứng từ | Doc Number | `move_name` | Số chứng từ | Lấy từ trường tên của chứng từ | Tên chứng từ (account.move.name) | [Code] |
| Diễn giải | Description | `description` | Diễn giải | Lấy từ trường diễn giải của bút toán | Diễn giải bút toán (account.move.line.name) | [Code] |
| TK có khác | Credit Account | `credit_account` | TK có khác | Lấy từ trường mã tài khoản của bút toán | Mã tài khoản (account.account.code) | [Code] |
| Ghi có 111, 112 | Credit 111,112 | `credit_111_112` | Số tiền ghi có cho tài khoản 111, 112 | Lấy giá trị từ trường Credit của bút toán (account.move.line). | Số tiền ghi có của bút toán (account.move.line.credit) | [Code] |
| Hàng hóa | Goods | `goods` | Giá trị hàng hóa | Chưa xác định [?] | Chưa xác định [?] | [?] |
| Phải trả | Payables | `payables` | Số tiền phải trả | Chưa xác định [?] | Chưa xác định [?] | [?] |
| Chi phí bán hàng | Selling Expenses | `selling_expenses` | [?] | Chưa xác định [?] | Chưa xác định [?] | [?] |
| Chi phí quản lý | Administrative Expenses | `admin_expenses` | [?] | [?] | [?] | [?] |
| Ghi nợ khác | Other Debit | `other_debit` | [?] | Lấy giá trị từ trường Debit của dòng bút toán. | Giá trị Debit của dòng bút toán (account.move.line.debit) | [Code] |
| Tài khoản nợ | Debit Account | `debit_account` | [?] | [?] | [?] | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

Số dư đầu kỳ: Không có.

Số dư cuối kỳ: Không có.

## 9. Ví dụ
| Ngày ghi số | Mã chứng từ | Số chứng từ | Diễn giải | TK có khác | Ghi có 111, 112 | Ghi nợ khác |
|---|---|---|---|---|---|---|
| 01/01/2024 | NK001 | DN/2024/001 | Thanh toán tiền điện | 111 | 1.000.000 | - |
| 02/01/2024 | NK001 | DN/2024/002 | Thanh toán tiền nước | 112 | 500.000 | - |
| 03/01/2024 | NK002 | DN/2024/003 | Thanh toán lương | 111 | 2.000.000 | - |

Kiểm tra phép tính:
1.000.000 (Ghi có 111, 112) + 0 (Ghi nợ khác) = 1.000.000 (Tổng dòng 1)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo ngân hàng & tiền mặt → Sổ Nhật ký chi tiền (S03a2-DN) | Hiển thị đầy đủ tính năng kế toán |

## 12. Hỏi đáp
#### Cột Ghi có 111, 112 lấy từ đâu?
Lấy giá trị từ trường Credit của bút toán (account.move.line). Nguồn: Số tiền ghi có của bút toán. Xem mục 7.

#### Cột Ghi nợ khác lấy từ đâu?
Lấy giá trị từ trường Debit của dòng bút toán. Nguồn: Giá trị Debit của dòng bút toán. Xem mục 7.

#### Cột Ngày ghi số lấy từ đâu?
Lấy từ trường ngày của bút toán. Nguồn: Ngày của bút toán. Xem mục 7.

#### Cột Mã chứng từ lấy từ đâu?
Lấy từ trường mã của sổ nhật ký. Nguồn: Mã sổ nhật ký. Xem mục 7.

#### Cột Số chứng từ lấy từ đâu?
Lấy từ trường tên của chứng từ. Nguồn: Tên chứng từ. Xem mục 7.

#### Vì sao báo cáo thiếu dòng tổng?
Báo cáo không có dòng tổng riêng.

#### Vì sao báo cáo thiếu dòng số dư đầu kỳ và cuối kỳ?
Báo cáo không có số dư đầu kỳ và cuối kỳ.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
