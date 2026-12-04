---
title: Bảng kê chi tiết thu tiền theo hóa đơn có chênh lệch tỷ giá
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: l10n_vn_cc1_account_reports:invoice_payment_fx_difference_report
do_tin_cay: Code
cap_nhat: 2026-11-28
nguon: ollama
---
# Bảng kê chi tiết thu tiền theo hóa đơn có chênh lệch tỷ giá

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-28 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Bảng kê chi tiết thu tiền theo hóa đơn có chênh lệch tỷ giá dùng để theo dõi các khoản thanh toán từ khách hàng có phát sinh chênh lệch tỷ giá. Nhân viên kế toán sử dụng báo cáo này để đối soát số tiền thực tế đã thu và số tiền quy đổi trên hóa đơn. Dữ liệu báo cáo được trích xuất từ các bút toán thanh toán và các dòng định khoản liên quan đến hóa đơn đã thanh toán.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| [?] Chưa tìm thấy menu mở báo cáo | - |

## 3. Các cách xem và khác biệt
Báo cáo mở dưới dạng màn hình báo cáo. Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc trên màn hình | Bật |
|---|---|
| Khoảng ngày | có |
| Mở rộng tất cả | có |
| Đối tác | có |
| So sánh kỳ | không |

## 5. Dữ liệu nào được đưa vào
*   Hệ thống lấy dữ liệu từ các dòng bút toán (`account.move.line`) thuộc các bút toán (`account.move`) có trạng thái đã ghi sổ và các chứng từ đối chiếu (`account.partial.reconcile`) có trạng thái đã ghi sổ.
*   Dữ liệu chỉ bao gồm các dòng bút toán có liên kết với đối tác (`partner_id`) và thuộc các nhật ký được cấu hình cho việc thu tiền và chênh lệch tỷ giá.
*   Hệ thống lọc các bút toán có loại là hóa đơn bán hàng (`out_invoice`) hoặc hóa đơn hoàn lại (`out_refund`) và thuộc loại tài khoản phải thu khách hàng (`asset_receivable`).
*   Báo cáo chỉ bao gồm các hóa đơn có loại tiền tệ khác với loại tiền tệ của công ty.
*   Dữ liệu được lọc theo khoảng thời gian từ ngày bắt đầu đến ngày kết thúc, danh sách đối tác và các công ty đang hoạt động.
*   Các dòng bút toán không thuộc các nhật ký được cấu hình hoặc không có đối tác liên kết sẽ bị loại bỏ khỏi báo cáo.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị danh sách các hóa đơn có phát sinh chênh lệch tỷ giá khi thu tiền. Dữ liệu được nhóm theo hóa đơn và sắp xếp theo đối tác, ngày tháng, và mã hóa đơn.

Báo cáo bao gồm các thông tin sau:
*   Thông tin hóa đơn: Mã hóa đơn, đối tác, ngày hóa đơn, loại tiền tệ, và loại tiền tệ của công ty.
*   Thông tin thanh toán: Số tiền đã thu (ngoại tệ), số tiền thanh toán (nội tệ), và chênh lệch tỷ giá.
*   Thông tin chi tiết: Các dòng bút toán liên quan đến việc thanh toán và xử lý chênh lệch tỷ giá.

Thứ tự sắp xếp mặc định của báo cáo là theo Đối tác, sau đó đến Ngày, và cuối cùng là Mã hóa đơn.

Dòng tổng được hiển thị ở cuối mỗi nhóm hóa đơn.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Ngày h.toán | Posting Date | `posting_date` | Ngày h.toán của bút toán. | Lấy từ trường date của model account.move.line. | Ngày h.toán (date) | [Code] |
| Ngày ct | Document Date | `document_date` | Ngày lập chứng từ. | Lấy từ trường date của model account.move. | Ngày ct (date) | [Code] |
| Mã ct | Document Code | `doc_code` | Mã chứng từ. | [?] | Mã ct (code) | [Code] |
| Số ct | Document Number | `doc_number` | Số chứng từ. | Lấy từ trường name của model account.move. | Số ct (name) | [Code] |
| Mã khách | Customer Code | `partner_code` | Mã khách hàng. | Lấy từ trường code của model res.partner. | Mã khách (partner_code) | [Code] |
| Tên khách hàng | Customer Name | `partner_name` | Tên khách hàng | Lấy từ trường tên khách hàng | Tên khách hàng (partner_name) | [Code] |
| Số tiền | Document Amount | `invoice_amount` | Số tiền | Lấy từ trường số tiền của hóa đơn | Số tiền (invoice_amount) | [Code] |
| Đã thu | Collected | `paid_amount` | Đã thu | Lấy từ trường số tiền đã thu | Đã thu (paid_amount) | [Code] |
| Phải thu | Receivable | `receivable_amount` | Phải thu | Lấy từ trường số tiền phải thu | Phải thu (receivable_amount) | [Code] |
| Hạn t.toán | Due Date | `due_date` | Hạn thanh toán | Lấy từ trường ngày hạn thanh toán | Hạn thanh toán (due_date) | [Code] |
| Ngày t.toán | Payment Posting Date | `payment_posting_date` | Ngày thanh toán | Lấy từ trường ngày của bút toán (account.move.line). | Ngày của bút toán (account.move.line.date) | [Code] |
| Vụ việc | Incident | `incident` | Vụ việc | Lấy từ trường diễn giải của bút toán (account.move.line). | Diễn giải của bút toán (account.move.line.journal_entry_description) | [?] |
| Tài khoản | Account | `account_code` | Tài khoản | Lấy từ trường tài khoản của bút toán (account.move.line.account_id.code) | Mã tài khoản của bút toán (account.move.line.account_id.code) | [Code] |
| Diễn giải | Description | `narration` | Diễn giải | Lấy từ trường diễn giải của bút toán (account.move.line.journal_entry_description) | Diễn giải của bút toán (account.move.line.journal_entry_description) | [Code] |
| Mã khách | Project Code | `project_code` | [?] | [?] | [?] | [?] |
| Số tham chiếu | Reference | `reference` | Số tham chiếu của bút toán. | Lấy từ trường reference của bút toán. | Số tham chiếu (reference) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Ngày h.toán | Ngày ct | Mã ct | Số ct | Mã khách | Tên khách hàng | Số tiền | Đã thu | Phải thu | Hạn t.toán | Ngày t.toán | Vụ việc | Tài khoản | Diễn giải | Số tham chiếu |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 01/01/2024 | 30/12/2023 | INV/001 | SO-001 | C001 | Công ty A | 1000 | 800 | 200 | 15/01/2024 | 01/01/2024 | Thanh toán đợt 1 | 1111 | Thu tiền hóa đơn | REF-001 |
| 02/01/2024 | 30/12/2023 | INV/002 | SO-002 | C001 | Công ty A | 500 | 500 | 0 | 20/01/2024 | 02/01/2024 | Thanh toán đủ | 1111 | Thu tiền hóa đơn | REF-002 |
| 03/01/2024 | 30/12/2023 | INV/003 | SO-003 | C002 | Công ty B | 2000 | 1000 | 1000 | 25/01/2024 | 03/01/2024 | Thanh toán một phần | 1111 | Thu tiền hóa đơn | REF-003 |

Kiểm tra phép tính:
Số tiền (1000) - Đã thu (800) = Phải thu (200)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| [?] Chưa tìm thấy menu mở báo cáo | - |

## 12. Hỏi đáp
#### Cột Số tiền lấy từ đâu?
Lấy từ trường số tiền của hóa đơn. Nguồn: Số tiền. Xem mục 7.

#### Cột Đã thu lấy từ đâu?
Lấy từ trường số tiền đã thu. Nguồn: Đã thu. Xem mục 7.

#### Cột Phải thu lấy từ đâu?
Lấy từ trường số tiền phải thu. Nguồn: Phải thu. Xem mục 7.

#### Cột Ngày h.toán lấy từ đâu?
Lấy từ trường date của model account.move.line. Nguồn: Ngày h.toán (date). Xem mục 7.

#### Cột Ngày ct lấy từ đâu?
Lấy từ trường date của model account.move. Nguồn: Ngày ct (date). Xem mục 7.

#### Vì sao báo cáo thiếu dòng tổng?
Báo cáo không có dòng tổng riêng.

#### Vì sao báo cáo thiếu dòng số dư?
Bá cáo không có dòng số dư.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
