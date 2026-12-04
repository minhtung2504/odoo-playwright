---
title: Sổ Nhật ký bán hàng (S03a4-DN)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: S03a4-DN
report_id: l10n_vn_xb_account_reports_tt200:s03a4dn_report
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Sổ Nhật ký bán hàng (S03a4-DN)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo bán hàng → Sổ Nhật ký bán hàng (S03a4-DN).
- Ai mở được: Hiển thị đầy đủ tính năng kế toán.
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Sổ Nhật ký bán hàng (S03a4-DN) được sử dụng để theo dõi chi tiết các nghiệp vụ phát sinh liên quan đến doanh thu và các khoản phải thu từ khách hàng. Nhân viên kế toán sử dụng báo cáo này để kiểm tra biến động số dư và đối chiếu dữ liệu bán hàng định kỳ. Dữ liệu của báo cáo được trích xuất từ các bút toán thuộc loại sổ bán hàng và các tài khoản thuộc loại Phải thu khách hàng.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo bán hàng → Sổ Nhật ký bán hàng (S03a4-DN) | Hiển thị đầy đủ tính năng kế toán |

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
*   Lấy dữ liệu từ các bút toán kế toán thuộc loại tài khoản Phải thu khách hàng.
*   Lọc các bút toán có số tiền Nợ khác 0 và thuộc các chứng từ có loại Nhật ký là Bán hàng.
*   Dữ liệu được lọc theo công ty hiện tại của người dùng.
*   Dữ liệu được lọc trong khoảng ngày từ ngày bắt đầu đến ngày kết thúc của bộ lọc báo cáo.
*   Dữ liệu được lấy từ các bút toán có liên quan đến các tài khoản thuộc loại Phải thu khách hàng.
*   Dữ liệu được lấy từ các bút toán có liên quan đến các chứng từ thuộc loại Nhật ký Bán hàng.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu bằng phần tiêu đề và các thông tin lọc dữ liệu. Nội dung báo cáo được chia thành các dòng dữ liệu phát sinh dựa trên các bút toán thuộc loại tài khoản Phải thu khách hàng (Asset Receivable) và thuộc loại sổ nhật ký Bán hàng (Sale).

Các dòng dữ liệu được sắp xếp theo thứ tự thời gian của ngày hạch toán, sau đó là theo mã chứng từ.

Dòng tổng không được xác định [?].

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Ngày tháng ghi sổ | Ngày tháng ghi sổ | `date` | Ngày tháng ghi sổ | Lấy từ trường ngày của bút toán. | Ngày của bút toán (account_move_line.date) | [Code] |
| Chứng từ - Số hiệu | Chứng từ - Số hiệu | `voucher_number` | Số hiệu chứng từ | Lấy từ trường tham chiếu của chứng từ. | Số tham chiếu của chứng từ (account_move.ref) | [?] |
| Chứng từ - Ngày tháng | Chứng từ - Ngày tháng | `voucher_date` | Ngày tháng của chứng từ | Lấy từ trường ngày của chứng từ. | Ngày của chứng từ (account_move.date) | [Code] |
| Diễn giải | Diễn giải | `description` | Diễn giải | Lấy từ trường diễn giải của bút toán. | Diễn giải của bút toán (account_move_line.name) | [Code] |
| Tài khoản nợ | Tài khoản nợ | `debit_account` | Tài khoản nợ | Lấy từ trường mã tài khoản của bút toán. | Mã tài khoản của bút toán (acc.code) | [Code] |
| Tài khoản có | Tài khoản có | `credit_account` | Cho biết tài khoản kế toán được sử dụng cho dòng ghi có. | Lấy từ trường tài khoản trên dòng bút toán. | Tài khoản có (account_move_line.account_id) | [Code] |
| Phải thu từ người mua (ghi nợ) | Phải thu từ người mua (ghi nợ) | `receivables_debit` | Cho biết số tiền phải thu từ người mua khi ghi nợ. | Lấy từ trường số tiền ghi nợ trên dòng bút toán. | Phải thu từ người mua (ghi nợ) (account_move_line.debit) | [Code] |
| Hàng hóa | Hàng hóa | `revenue_goods` | Cho biết số tiền doanh thu từ hàng hóa. | Lấy từ trường số tiền ghi nợ trên dòng bút toán. | [?] | [Code] |
| Thành phẩm | Thành phẩm | `revenue_finished` | Cho biết số tiền doanh thu từ thành phẩm. | Lấy từ trường số tiền ghi nợ trên dòng bút toán. | Thành phẩm (account_move_line.debit) | [Code] |
| Dịch vụ | Dịch vụ | `revenue_services` | Cho biết số tiền doanh thu từ dịch vụ. | Lấy từ trường số tiền ghi nợ trên dòng bút toán. | Dịch vụ (account_move_line.debit) | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Ngày tháng ghi sổ | Chứng từ - Số hiệu | Diễn giải | Tài khoản nợ | Tài khoản có | Phải thu từ người mua (ghi nợ) | Hàng hóa | Thành phẩm | Dịch vụ |
|---|---|---|---|---|---|---|---|---|
| 01/01/2024 | SO001 | Bán hàng hóa | 131 | 511 | 100.000 | 80.000 | - | - |
| 01/01/2024 | SO002 | Bán thành phẩm | 131 | 511 | 200.000 | - | 150.000 | - |
| 02/01/2024 | SO003 | Bán dịch vụ | 131 | 511 | 50.000 | - | - | 30.000 |

Kiểm tra phép tính:
80.000 (Hàng hóa) + 150.000 (Thành phẩm) + 30.000 (Dịch vụ) = 260.000 (Tổng doanh thu)

> **Lưu ý:** Các giá trị trong bảng trên là số liệu minh họa để kiểm tra cấu trúc báo cáo.

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo bán hàng → Sổ Nhật ký bán hàng (S03a4-DN) | Hiển thị đầy đủ tính năng kế toán |

## 12. Hỏi đáp
#### Cột Phải thu từ người mua (ghi nợ) lấy từ đâu?
Lấy từ trường số tiền ghi nợ trên dòng bút toán. Nguồn: Phải thu từ người mua (ghi nợ). Xem mục 7.

#### Cột Hàng hóa lấy từ đâu?
Lấy từ trường số tiền ghi nợ trên dòng bút toán. Xem mục 7.

#### Cột Thành phẩm lấy từ đâu?
Lấy từ trường số tiền ghi nợ trên dòng bút toán. Nguồn: Thành phẩm. Xem mục 7.

#### Cột Dịch vụ lấy từ đâu?
Lấy từ trường số tiền ghi nợ trên dòng bút toán. Nguồn: Dịch vụ. Xem mục 7.

#### Cột Ngày tháng ghi sổ lấy từ đâu?
Lấy từ trường ngày của bút toán. Nguồn: Ngày của bút toán. Xem mục 7.

#### Cần lưu ý gì khi dùng báo cáo này (HT-KT-242)?
Mã tài khoản được thiết lập cứng trong code thay vì sử dụng cấu hình linh hoạt. Người dùng không thể thay đổi tài khoản kế toán khi cấu hình hệ thống. Xem mục 13.

#### Vì sao báo cáo không có dòng tổng riêng?
Hệ thống không thiết lập dòng tổng riêng cho báo cáo này.

#### Vì sao báo cáo thiếu dòng khi chọn bộ lọc Khoảng ngày?
Báo cáo hiển thị dữ liệu dựa trên bộ lọc Khoảng ngày và Sổ nhật ký.

## 13. Đánh giá hiện trạng
| Mã | Phát hiện | Ảnh hưởng | Mức | Mức tin cậy |
|---|---|---|---|---|
| HT-KT-242 | Mã tài khoản được thiết lập cứng trong code thay vì sử dụng cấu hình linh hoạt. | Người dùng không thể thay đổi tài khoản kế toán khi cấu hình hệ thống. | Trung bình | [Code] |

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
