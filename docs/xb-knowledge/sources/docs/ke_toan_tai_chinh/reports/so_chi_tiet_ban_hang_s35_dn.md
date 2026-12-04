---
title: Sổ chi tiết bán hàng (S35-DN)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: S35-DN
report_id: l10n_vn_xb_account_reports_tt200:s35dn_report
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Sổ chi tiết bán hàng (S35-DN)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo bán hàng → Sổ chi tiết bán hàng (S35-DN).
- Ai mở được: Hiển thị đầy đủ tính năng kế toán.
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Sổ chi tiết bán hàng (S35-DN) dùng để theo dõi chi tiết các dòng hàng hóa phát sinh từ hoạt động bán hàng. Nhân viên kế toán sử dụng báo cáo này để kiểm tra số liệu bán hàng thực tế từ các chứng từ hóa đơn bán hàng và chứng từ hoàn hàng. Dữ liệu báo cáo được trích xuất từ các bút toán có loại chứng từ là Hóa đơn bán hàng và Hoàn hàng.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo bán hàng → Sổ chi tiết bán hàng (S35-DN) | Hiển thị đầy đủ tính năng kế toán |

## 3. Các cách xem và khác biệt
Báo cáo mở dưới dạng màn hình báo cáo. Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc trên màn hình | Bật |
|---|---|
| Khoảng ngày | có |
| Sổ nhật ký | không |
| Mở rộng tất cả | không |
| So sánh kỳ | không |

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ các bút toán thuộc loại Hóa đơn bán hàng (`out_invoice`) và Hoàn tiền bán hàng (`out_refund`).
*   Hệ thống chỉ chọn các dòng có số dư bên Có (`credit`) lớn hơn 0.
*   Dữ liệu được lọc theo công ty hiện tại của người dùng.
*   Dữ liệu chỉ bao gồm các dòng có thông tin sản phẩm (`product_id` không trống).
*   Dữ liệu được lọc theo khoảng ngày và các điều kiện bổ sung từ bộ lọc của báo cáo.
*   Nếu người dùng chọn sản phẩm cụ thể, hệ thống sẽ lọc thêm theo danh sách sản phẩm đó.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu bằng phần tiêu đề và các thông tin định danh báo cáo. Nội dung báo cáo được chia thành các dòng dữ liệu chi tiết dựa trên các bút toán phát sinh.

Báo cáo sắp xếp theo thứ tự:
1. Ngày chứng từ
2. Số tham chiếu bút toán
3. ID dòng bút toán

Các dòng tổng không được xác định [?].

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Ngày, tháng ghi sổ | Ngày, tháng ghi sổ | `date` | Ngày, tháng ghi sổ | Lấy từ trường Ngày của bút toán (account_move_line.date) | Ngày của bút toán (account_move_line.date) | [Code] |
| Số hiệu | Số hiệu | `voucher_number` | Số hiệu | Lấy từ trường Số hiệu của bút toán (account_move.name) | Số hiệu của bút toán (account_move.name) | [Code] |
| Ngày, tháng | Ngày, tháng | `voucher_date` | Ngày, tháng | Lấy từ trường Ngày của bút toán (account_move.date) | Ngày của bút toán (account_move.date) | [Code] |
| Diễn giải | Diễn giải | `description` | Diễn giải | Lấy từ trường Diễn giải của bút toán (account_move_line.name) | Diễn giải của bút tác (account_move_line.name) | [Code] |
| TK đối ứng | TK đối ứng | `corresponding_account` | TK đối ứng | Lấy từ trường Mã tài khoản của bút toán (account_account.code) | Mã tài khoản của bút toán (account_account.code) | [Code] |
| Số lượng | Số lượng | `quantity` | Số lượng hàng hóa | Lấy từ trường quantity của dòng hóa đơn | Số lượng (account.move.line.quantity) | [Code] |
| Đơn giá | Đơn giá | `unit_price` | Đơn giá sản phẩm | Lấy từ trường unit_price của dòng hóa đơn | Đơn giá (account.move.line.unit_price) | [Code] |
| Thành tiền | Thành tiền | `revenue_amount` | Thành tiền của sản phẩm | Lấy từ trường price_total của dòng hóa đơn | Thành tiền (account.move.line.price_total) | [Code] |
| Thuế | Thuế | `tax` | Số tiền thuế | Lấy từ trường amount_tax của dòng hóa đơn | Thuế (account.move.line.amount_tax) | [Code] |
| Khác (521) | Khác (521) | `other_deduction` | Số tiền giảm trừ khác | Lấy từ trường amount_discount của dòng hóa đơn | Khác (521) (account.move.line.amount_discount) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Số dư đầu kỳ
Không có dòng tổng riêng.

Số dư cuối kỳ
Không có dòng tổng riêng.

Dòng tổng
Không có dòng tổng riêng.

## 9. Ví dụ
| Ngày, tháng ghi sổ | Số hiệu | Ngày, tháng | Diễn giải | TK đối ứng | Số lượng | Đơn giá | Thành tiền | Thuế | Khác (521) |
|---|---|---|---|---|---|---|---|---|---|
| 01/01/2024 | SO001 | 01/01/2024 | Bán hàng hóa A | 111 | 10 | 100 | 1,000 | 50 | 0 |
| 01/01/2024 | SO001 | 01/01/2024 | Bán hàng hóa B | 111 | 5 | 200 | 1,000 | 25 | 0 |
| 02/01/2024 | SO002 | 02/01/2024 | Bán hàng hóa C | 111 | 2 | 500 | 1,000 | 0 | 0 |

Kiểm tra phép tính:
Số lượng (10) * Đơn giá (100) = Thành tiền (1,000)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo bán hàng → Sổ chi tiết bán hàng (S35-DN) | Hiển thị đầy đủ tính năng kế toán |

## 12. Hỏi đáp
#### Cột Số lượng lấy từ đâu?
Lấy từ trường quantity của dòng hóa đơn. Nguồn: Số lượng. Xem mục 7.

#### Cột Đơn giá lấy từ đâu?
Lấy từ trường unit_price của dòng hóa đơn. Nguồn: Đơn giá. Xem mục 7.

#### Cột Thành tiền lấy từ đâu?
Lấy từ trường price_total của dòng hóa đơn. Nguồn: Thành tiền. Xem mục 7.

#### Cột Thuế lấy từ đâu?
Lấy từ trường amount_tax của dòng hóa đơn. Nguồn: Thuế. Xem mục 7.

#### Cột Khác (521) lấy từ đâu?
Lấy từ trường amount_discount của dòng hóa đơn. Nguồn: Khác (521). Xem mục 7.

#### Vì sao báo cáo thiếu dòng tổng?
Báo cáo không có dòng tổng riêng cho Số dư đầu kỳ, Số dư cuối kỳ và Dòng tổng.

#### Vì sao báo cáo thiếu dòng Sổ nhật ký?
Do bộ lọc Sổ nhật ký và Mở rộng tất cả đang ở trạng thái tắt.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
