---
title: Bảng kê chi tiết thu tiền của hóa đơn
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: l10n_vn_cc1_account_reports:invoice_payment_detail_report
do_tin_cay: Code
cap_nhat: 2026-11-28
nguon: ollama
---
# Bảng kê chi tiết thu tiền của hóa đơn

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-28 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo đối tác → Bảng kê chi tiết thu tiền của hóa đơn.
- Ai mở được: Hiển thị đầy đủ tính năng kế toán.
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Bảng kê chi tiết thu tiền của hóa đơn được sử dụng để theo dõi và đối soát các khoản thanh toán thực tế từ khách hàng đối với các hóa đơn bán hàng. Nhân viên kế toán sử dụng báo cáo này để kiểm tra dòng tiền vào dựa trên các bút toán đã được đối chiếu. Dữ liệu báo cáo được trích xuất từ các bút toán của hóa đơn bán hàng và các bản ghi đối chiếu thanh toán một phần.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo đối tác → Bảng kê chi tiết thu tiền của hóa đơn | Hiển thị đầy đủ tính năng kế toán |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng màn hình báo cáo. Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc trên màn hình | Bật |
|---|---|
| Khoảng ngày | có |
| Đối tác | có |
| Tài khoản | có |
| Mở rộng tất cả | có |
| So sánh kỳ | không |

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ các bút toán thuộc hóa đơn khách hàng và hóa đơn hoàn tiền đã được ghi nhận.
*   Hệ thống chỉ chọn các bút toán có trạng thái đã ghi nhận và thuộc về các hóa đơn đã ghi nhận.
*   Dữ liệu được lọc theo công ty hiện tại, loại tài khoản là Tài khoản phải thu khách hàng, và có thông tin đối tác.
*   Hệ thống lọc theo khoảng ngày từ ngày bắt đầu đến ngày kết thúc và lọc theo danh sách đối tác hoặc danh sách tài khoản nếu người dùng chọn.
*   Các dòng dữ liệu không thuộc loại hóa đơn khách hàng hoặc hóa đơn hoàn tiền, hoặc không có thông tin đối tác, hoặc thuộc loại tài khoản khác sẽ bị loại bỏ.
*   Dữ liệu hiển thị được trích xuất từ các bản ghi đối chiếu thanh toán (Partial Payments) có liên quan đến các bút toán trong khoảng thời gian và điều kiện lọc đã chọn.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị các dòng chi tiết thu tiền của hóa đơn trong khoảng thời gian được chọn. Dữ liệu được nhóm theo đối tác, ngày tháng và mã số bút toán.

Hệ thống sắp xếp dữ liệu theo thứ tự:
1. Đối tác (Partner)
2. Ngày (Date)
3. Bút toán (Move)
4. ID dòng (ID)

Các dòng tổng được hiển thị sau mỗi nhóm đối tác hoặc nhóm ngày tùy thuộc vào cấu hình hiển thị của báo cáo. [?]

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Ngày | Date | `doc_date` | Ngày của chứng từ | Lấy từ trường date của bút toán | Ngày của bút toán (date) | [Code] |
| Ngày ct | Document Date | `doc_date_ct` | Ngày của chứng từ | Lấy từ trường date của chứng từ | Ngày của chứng từ (date) | [?] |
| Mã CT | Doc Code | `doc_code` | [?] | [?] | [?] | [?] |
| Số ct | Doc Number | `doc_number` | [?] | [?] | [?] | [?] |
| Mã khách | Partner Code | `partner_code` | [?] | [?] | [?] | [?] |
| Tên khách hàng | Customer Name | `partner_name` | [?] | Lấy từ trường Tên khách hàng (partner_name) của đối tác | Tên khách hàng (partner_name) | [Code] |
| Số tiền | Amount | `amount` | [?] | Lấy từ trường Số tiền (amount) của bút toán | Số tiền (amount) | [Code] |
| Đã thu | Collected | `collected` | [?] | Tổng hợp từ các bút toán đã được đối chiếu trong account.partial.reconcile | Số tiền đã thu (collected) | [Code] |
| Phải thu | Receivable | `receivable` | [?] | Lấy từ trường Phải thu (receivable) | [?] | [?] |
| Hạn t.toán | Due Date | `due_date` | [?] | Lấy từ trường Hạn t.toán (due__date) | Hạn t.toán (due_date) | [?] |
| Ngày t.toán | Payment Date | `payment_date` | Ngày thanh toán | Lấy từ trường ngày của bút toán | Ngày của bút toán (date) | [Code] |
| Vụ việc | Incident | `incident` | Vụ việc | Lấy từ trường vụ việc | Vụ việc (incident) | [?] |
| Tài khoản | Account | `account_code` | Tài khoản | Lấy từ trường tài khoản | Tài khoản (account_code) | [?] |
| Diễn giải | Description | `narration` | Diễn giải | Lấy từ trường diễn giải | Diễn giải (narration) | [?] |
| Mã khách | Project Code | `project_code` | Mã khách | Lấy từ trường mã khách | Mã khách (project_code) | [?] |
| Số tham chiếu | Reference | `reference` | Số tham chiếu của bút toán. | Lấy từ trường reference của bút toán. | Số tham chiếu của bút toán (account.move.line.reference) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Ngày | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
|---|---|---|---|---|---|
| 01/01/2024 | Date | Ngày của chứng từ | Ngày của chứng từ | Lấy từ trường date của bút toán | Ngày của bút toán (date) |
| 01/01/2024 | Document Date | Ngày của chứng từ | Ngày của chứng từ | Chưa xác định [?] | Chưa xác định [?] |
| [?] | Doc Code | Mã chứng từ | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |
| [?] | Doc Number | Số chứng từ | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |
| [?] | Partner Code | Mã đối tác | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |
| Khách hàng A | Customer Name | Tên khách hàng | Tên khách hàng | Lấy từ trường Tên khách hàng (partner_name) của đối tác | Tên khách hàng (partner_name) |
| 1.000.000 | Amount | Số tiền | Số tiền | Lấy từ trường Số tiền (amount) của bút toán | Số tiền (amount) |
| 1.000.000 | Collected | Tổng hợp từ các bút toán đã được đối chiếu trong account.partial.reconcile | Số tiền đã thu (collected) | Số tiền đã thu (collected) |
| [?] | Receivable | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |
| [?] | Due Date | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |
| 01/01/2024 | Payment Date | Ngày thanh toán | Ngày thanh toán | Lấy từ trường ngày của bút toán | Ngày của bút toán (date) |
| [?] | Incident | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |
| [?] | Account | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |
| [?] | Description | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |
| [?] | Project Code | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |
| [?] | Reference | Số tham chiếu của bút toán. | Lấy từ trường reference của bút toán. | Số tham chiếu của bút toán (account.move.line.reference) |

Phép tính kiểm tra:
Số tiền (1.000.000) = Số tiền đã thu (1.000.000) + Phải thu (0)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo đối tác → Bảng kê chi tiết thu tiền của hóa đơn | Hiển thị đầy đủ tính năng kế toán |

## 12. Hỏi đáp
#### Cột Số tiền lấy từ đâu?
Lấy từ trường Số tiền (amount) của bút toán. Nguồn: Số tiền (amount). Xem mục 7.

#### Cột Đã thu lấy từ đâu?
Tổng hợp từ các bút toán đã được đối chiếu trong account.partial.reconcile. Nguồn: Số tiền đã thu (collected). Xem mục 7.

#### Cột Phải thu lấy từ đâu?
Lấy từ trường Phải thu (receivable). Xem mục 7.

#### Cột Ngày lấy từ đâu?
Lấy từ trường date của bút toán. Nguồn: Ngày của bút toán (date). Xem mục 7.

#### Cột Ngày ct lấy từ đâu?
Lấy từ trường date của chứng từ. Nguồn: Ngày của chứng từ (date). Xem mục 7.

#### Vì sao báo cáo thiếu dòng tổng?
Báo cáo không có dòng tổng riêng.

#### Vì sao báo cáo thiếu dòng số dư?
Bào cáo không có dòng số dư.

#### Vì sao báo cáo hiển thị các dòng dữ liệu khác nhau khi chọn đối tác?
Báo cáo lọc theo Đối tác và Khoảng ngày.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
