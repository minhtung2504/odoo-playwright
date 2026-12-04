---
title: Sổ Nhật ký bán hàng (S03a4-DN)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: S03a4-DN
report_id: l10n_vn_xb_account_reports_tt200:s03a4dn_report
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Sổ Nhật ký bán hàng (S03a4-DN)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo bán hàng → Sổ Nhật ký bán hàng (S03a4-DN).
- Ai mở được: Hiển thị đầy đủ tính năng kế toán.
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Sổ Nhật ký bán hàng (S03a4-DN) được sử dụng để theo dõi và kiểm soát các nghiệp vụ phát sinh từ hoạt động bán hàng của doanh nghiệp. Nhân viên kế toán sử dụng báo cáo này để đối soát dữ liệu giữa các chứng từ bán hàng và các tài khoản kế toán liên quan. Dữ liệu của báo cáo được trích xuất từ các bút toán thuộc loại sổ bán hàng, tập trung vào các tài khoản thuộc loại Phải thu khách hàng.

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
*   Dữ liệu được lấy từ các bút toán kế toán thuộc loại tài khoản Phải thu khách hàng (Asset Receivable).
*   Hệ thống lọc các bút toán có số dư Nợ khác không phải 0.
*   Chỉ lấy các bút toán thuộc các chứng từ có loại Nhật ký là Bán hàng (Sale).
*   Dữ liệu được lọc theo khoảng ngày và công ty dựa trên bộ lọc của người dùng.
*   Dữ liệu được lấy từ các bút toán có liên kết với Nhật ký bán hàng, bao gồm thông tin về tài khoản, tên bút toán, ngày định khoản, số tiền Nợ/Có, mã nhật ký và thông tin đối tác.
*   Các dòng dữ liệu được sắp xếp theo ngày định khoản và ID của bút toán.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu bằng các thông tin về khoảng thời gian và các điều kiện lọc được chọn. Nội dung báo cáo được chia thành các nhóm dòng dựa trên các bút toán phát sinh trong kỳ.

Thứ tự sắp xếp của báo cáo được mặc định theo Ngày hạch toán và Số tham chiếu của chứng từ.

Dòng tổng được hiển thị tại cuối báo cáo.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Ngày tháng ghi sổ | Ngày tháng ghi sổ | `date` | Ngày ghi sổ của bút toán. | Lấy từ trường ngày của bút toán. | Ngày của bút toán (account_move_line.date) | [Code] |
| Chứng từ - Số hiệu | Chứng từ - Số hiệu | `voucher_number` | Số hiệu của chứng từ. | Lấy từ trường tên của chứng từ. | Tên của chứng từ (account_move.name) | [Code] |
| Chứng từ - Ngày tháng | Chứng từ - Ngày tháng | `voucher_date` | Ngày của chứng từ. | Lấy từ trường ngày của chứng từ. | Ngày của chứng từ (account_move.date) | [Code] |
| Diễn giải | Diễn giải | `description` | Nội dung diễn giải của bút toán. | Lấy từ trường diễn giải của bút toán. | Diễn giải của bút toán (account_move_line.name) | [Code] |
| Tài khoản nợ | Tài khoản nợ | `debit_account` | Cho biết tài khoản nợ của bút toán. | Lấy từ trường tài khoản của bút toán (account.move.line.account_id). | Tài khoản nợ (account.move.line.account_id) | [Code] |
| Tài khoản có | Tài khoản có | `credit_account` | Cho biết tài khoản có của bút toán. | Lấy từ trường tài khoản của bút toán (account.move.line.account_id). | Tài khoản có (account.move.line.account_id) | [Code] |
| Phải thu từ người mua (ghi nợ) | Phải thu từ người mua (ghi nợ) | `receivables_debit` | Cho biết số tiền ghi nợ vào tài khoản Phải thu từ người mua. | Lấy từ trường số tiền ghi nợ (account.move.line.debit) của bút toán thuộc tài khoản Phải thu từ người mua. | Số tiền ghi nợ (account.move.line.debit) | [Code] |
| Hàng hóa | Hàng hóa | `revenue_goods` | Cho biết số tiền hàng hóa. | Chưa xác định [?] | Chưa xác định [?] | [?] |
| Thành phẩm | Thành phẩm | `revenue_finished` | Giá trị doanh thu từ sản phẩm thành phẩm. | Lấy từ cột doanh thu thành phẩm (revenue_finished). | Doanh thu thành phẩm (revenue__finished) | [Code] |
| Dịch vụ | Dịch vụ | `revenue_services` | Giá trị doanh thu từ dịch vụ. | Lấy từ cột doanh thu dịch vụ (revenue_services). | Doanh thu dịch vụ (revenue_services) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Số dư đầu kỳ
Không có dòng tổng riêng.

Dòng tổng
Không có dòng tổng riêng.

Số dư cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo Sổ Nhật ký bán hàng (S03a4-DN) hiển thị chi tiết các bút toán phát sinh liên quan đến doanh thu bán hàng. Người dùng có thể xem báo cáo này tại đường dẫn: Kế toán → Báo cáo → Báo cáo bán hàng → Sổ Nhật ký bán hàng (S03a4-DN).

#### Các bộ lọc và ảnh hưởng
Báo cáo hỗ trợ các bộ lọc sau:
- Ngày bắt đầu và Ngày kết thúc: Lọc các dòng phát sinh trong khoảng thời gian được chọn.
- Tài khoản: Lọc các dòng có tài khoản thuộc danh mục được chọn.
- Loại chứng từ: Lọc các dòng thuộc loại chứng từ được chọn.

Các bộ lọc này ảnh hưởng trực quan đến:
- Đầu kỳ: Không thay đổi.
- Dòng phát sinh: Chỉ hiển thị các dòng thỏa mãn điều kiện lọc.
- Dòng tổng: Tổng hợp dựa trên các dòng phát sinh sau khi lọc.
- Cuối kỳ: Không thay đổi.
- Cột hiển thị: Không thay đổi.

#### So sánh các hình thức xem báo cáo
- Xem trực tiếp trên màn hình: Hiển thị đầy đủ các cột trong bảng báo cáo.
- In PDF: Hiển thị đầy đủ các cột trong bảng báo cáo.
- Xuất Excel: Hiển thị đầy đủ các cột trong bảng báo cáo.

#### Bảng cột


#### Ví dụ
Ví dụ số liệu minh họa cho báo cáo:

| Ngày tháng ghi sổ | Chứng từ - Số hiệu | Chứng từ - Ngày tháng | Diễn giải | Tài khoản nợ | Tài khoản có | Phải thu từ người mua (ghi nợ) | Hàng hóa | Thành phẩm | Dịch vụ |
|---|---|---|---|---|---|---|---|---|---|
| 01/01/2024 | SO001 | 01/01/2024 | Bán hàng hóa | 131 | 511 | 100 | 50 | 30 | 20 |
| 02/01/2024 | SO002 | 02/01/2024 | Bán dịch vụ | 131 | 511 | 200 | 10 | 0 | 90 |

Kiểm tra phép tính: 50 + 30 + 20 = 100

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo bán hàng → Sổ Nhật ký bán hàng (S03a4-DN) | Hiển thị đầy đủ tính năng kế toán |

## 12. Hỏi đáp
#### Cột Phải thu từ người mua (ghi nợ) lấy từ đâu?
Lấy từ trường số tiền ghi nợ (account.move.line.debit) của bút toán thuộc tài khoản Phải thu từ người mua. Nguồn: Số tiền ghi nợ. Xem mục 7.

#### Cột Thành phẩm lấy từ đâu?
Lấy từ cột doanh thu thành phẩm (revenue_finished). Nguồn: Doanh thu thành phẩm. Xem mục 7.

#### Cột Dịch vụ lấy từ đâu?
Lấy từ cột doanh thu dịch vụ (revenue_services). Nguồn: Doanh thu dịch vụ. Xem mục 7.

#### Cột Ngày tháng ghi sổ lấy từ đâu?
Lấy từ trường ngày của bút toán. Nguồn: Ngày của bút toán. Xem mục 7.

#### Cột Chứng từ - Số hiệu lấy từ đâu?
Lấy từ trường tên của chứng từ. Nguồn: Tên của chứng từ. Xem mục 7.

#### Vì sao báo cáo không có dòng tổng riêng cho Số dư đầu kỳ?
Báo cáo không có dòng tổng riêng cho Số dư đầu kỳ.

#### Vì sao báo cáo không có dòng tổng riêng cho Số dư cuối kỳ?
Báo cáo không lịêt kê dòng tổng riêng cho Số dư cuối kỳ.

#### Vì sao báo cáo không có dòng tổng riêng cho Số dư cuối kỳ?
Báo cáo không có dòng tổng riêng cho, Số dư cuối kỳ.

#### vi sao báo cáo thiếu dòng tổng cho các dòng dữ liệu?
Báo cáo không có dòng tổng riêng cho các dòng dữ liệu.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
