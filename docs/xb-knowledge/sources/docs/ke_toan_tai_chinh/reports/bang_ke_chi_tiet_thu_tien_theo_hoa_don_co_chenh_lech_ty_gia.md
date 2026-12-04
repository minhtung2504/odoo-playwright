---
title: Bảng kê chi tiết thu tiền theo hóa đơn có chênh lệch tỷ giá
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: l10n_vn_cc1_account_reports:invoice_payment_fx_difference_report
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Bảng kê chi tiết thu tiền theo hóa đơn có chênh lệch tỷ giá

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.
> Phiên bản: hệ thống đang cài 17.0.2.0.18, source đọc được 17.0.2.0.16; số liệu và cảnh báo có thể khác, cần đối chiếu source mới.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo dùng để theo dõi chi tiết các khoản thu từ hóa đơn có phát sinh chênh lệch tỷ giá. Nhân viên kế toán sử dụng báo cáo này để đối soát số liệu giữa các hóa đơn và các bút toán thanh toán thực tế. Dữ liệu báo cáo được trích xuất từ các bút toán và các bản ghi đối chiếu thanh toán của hóa đơn.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| [?] Chưa tìm thấy menu mở báo cáo | - |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng màn hình báo cáo. Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc trên màn hình | Bật |
|---|---|
| Khoảng ngày | có |
| Mở rộng tất cả | có |
| Đối tác | có |
| So sánh kỳ | không |

## 5. Dữ liệu nào được đưa vào
*   Hệ thống lấy dữ liệu từ các dòng bút toán (`account.move.line`) thuộc các bút toán (`account.move`) có trạng thái Đã ghi sổ.
*   Dữ liệu chỉ bao gồm các bút toán có liên kết với đối tác và thuộc các nhật ký được cấu hình cho việc thu tiền và chênh lệch tỷ giá.
*   Hệ thống lọc các bút toán có sự tham gia vào quá trình đối chiếu (`account.partial.reconcile`) và thuộc loại tài khoản Phải thu khách hàng (`asset_receivable`) với loại bút toán là Hóa đơn bán hàng (`out_invoice`) hoặc Hoàn tiền (`out_refund`).
*   Dữ liệu chỉ bao gồm các hóa đơn có loại tiền tệ khác với loại tiền tệ của công ty.
*   Hệ thống loại bỏ các dòng không có dữ liệu hoặc không thỏa mãn điều kiện lọc về khoảng ngày, đối tác và trạng thái bút toán.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị danh sách các hóa đơn có phát sinh chênh lệch tỷ giá khi thu tiền. Dữ liệu được nhóm theo hóa đơn và sắp xếp theo đối tác, ngày tháng, và mã số bút toán.

Báo cáo bao gồm các thành phần chính:
*   Thông tin hóa đơn: Hiển thị các thông tin cơ bản của hóa đơn như số hóa đơn, ngày hóa đơn, đối tác và loại tiền tệ.
*   Thông tin thanh toán: Hiển thị số tiền đã thu thực tế và số tiền quy đổi.
*   Thông tin chênh lệch tỷ giá: Hiển thị số tiền chênh lệch tỷ giá phát sinh từ việc thu tiền.

Thứ tự sắp xếp của báo cáo được quy định như sau:
1.  Đối tác (Partner)
2.  Ngày (Date)
3.  Bút toán (Move)
4.  ID (ID)

Dòng tổng được hiển thị ở cuối mỗi nhóm hóa đơn.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Ngày h.toán | Posting Date | `posting_date` | Ngày thực hiện bút toán. | Lấy từ trường ngày của bút toán. | Ngày của bút toán (account.move.line.date) | [Code] |
| Ngày ct | Document Date | `document_date` | Ngày của chứng từ. | Lấy từ trường ngày của chứng từ. | Ngày của chứng từ (account.move.date) | [Code] |
| Mã ct | Document Code | `doc_code` | [?] | Lấy từ trường mã của chứng từ. | Mã của chứng từ (account.move.name) | [Code] |
| Số ct | Document Number | `doc_number` | Số chứng từ | Lấy từ trường Số chứng từ. | Số chứng từ (doc_number) | [Code] |
| Mã khách | Customer Code | `partner_code` | Mã định danh của khách hàng. | Lấy từ trường mã khách hàng (partner_code). | Mã khách hàng (partner_code) | [Code] |
| Tên khách hàng | Customer Name | `partner_name` | Tên đầy đủ của khách hàng. | Lấy từ trường tên khách hàng (partner_name). | Tên khách hàng (partner_name) | [Code] |
| Số tiền | Document Amount | `invoice_amount` | Số tiền của hóa đơn. | Lấy từ trường số tiền hóa đơn (invoice_amount). | Số tiền hóa đơn (invoice_amount) | [Code] |
| Đã thu | Collected | `paid_amount` | Số tiền đã thu của hóa đơn. | Lấy từ trường số tiền đã thu (paid_amount). | Số tiền đã thu (paid_amount) | [Code] |
| Phải thu | Receivable | `receivable_amount` | Số tiền phải thu của hóa đơn. | Lấy từ trường Phải thu (receivable_amount) của hóa đơn. | Số tiền phải thu (receivable_amount) | [?] |
| Hạn t.toán | Due Date | `due_date` | Ngày hết hạn của hóa đơn. | Lấy từ trường Hạn t.toán (due_date) của đơn hàng. | Ngày hết hạn (due__date) | [?] |
| Ngày t.toán | Payment Posting Date | `payment_posting_date` | Ngày ghi nhận thanh toán. | [?] | Ngày t.toán (payment_posting_date) | [?] |
| Vụ việc | Incident | `incident` | Mô tả sự việc liên quan đến chênh lệch tỷ giá. | Lấy từ trường Vụ việc (incident) của bút toán. | Vụ việc (incident) | [?] |
| Tài khoản | Account | `account_code` | Cho biết tài khoản kế toán sử dụng cho bút toán. | Lấy từ trường tài khoản (account_code) của dòng bút toán. | Tài khoản của dòng bút toán (account_code) | [Code] |
| Diễn giải | Description | `narration` | Cho biết nội dung diễn giải của bút toán. | Lấy từ trường diễn giải (narration) của dòng bút toán. | Diễn giải của dòng bút toán (narration) | [Code] |
| Mã khách | Project Code | `project_code` | Cho biết mã khách hàng. | Lấy từ trường mã khách (project_code) của dòng bút toán. | Mã khách của dòng bút toán (project_code) | [Code] |
| Số tham chiếu | Reference | `reference` | [?] | Lấy từ trường số tham chiếu (reference) của dòng bút toán. | Số tham chiếu của dòng bút toán (reference) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Ngày h.toán | Ngày ct | Mã ct | Số ct | Mã khách | Tên khách hàng | Số tiền | Đã thu | Phải thu | Hạn t.toán | Ngày t.toán | Vụ việc | Tài khoản | Diễn giải | Mã khách | Số tham chiếu |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2023-10-01 | 2023-09-30 | INV-001 | 1000 | KH01 | Công ty A | 1000 | 800 | 200 | 2023-10-15 | 2023-10-01 | Chênh lệch tỷ giá | 1111 | Thanh toán đợt 1 | PR01 | REF-001 |
| 2023-10-02 | 2023-10-01 | INV-002 | 2000 | KH02 | Công ty B | 500 | 500 | 0 | 2023-10-20 | 2023-10-02 | - | 1111 | Thanh toán đủ | PR02 | REF-002 |
| 2023-10-03 | 2023-10-02 | INV-003 | 3000 | KH01 | Công ty A | 1500 | 1000 | 500 | 2023-10-25 | 2023-10-03 | Chênh lệch tỷ giá | 1111 | Thanh toán đợt 1 | PR01 | REF-003 |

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
Lấy từ trường số tiền hóa đơn (invoice_amount). Nguồn: Số tiền hóa đơn. Xem mục 7.

#### Cột Đã thu lấy từ đâu?
Lấy từ trường số tiền đã thu (paid_amount). Nguồn: Số tiền đã thu. Xem mục 7.

#### Cột Phải thu lấy từ đâu?
Lấy từ trường Phải thu (receivable_amount) của hóa đơn. Nguồn: Số tiền phải thu. Xem mục 7.

#### Cột Ngày h.toán lấy từ đâu?
Lấy từ trường ngày của bút toán. Nguồn: Ngày của bút toán. Xem mục 7.

#### Cột Ngày ct lấy từ đâu?
Lấy từ trường ngày của chứng từ. Nguồn: Ngày của chứng từ. Xem mục 7.

#### Vì sao báo cáo có sự khác biệt giữa các kỳ?
Hệ thống không bật bộ lọc So sánh kỳ nên báo cáo không hiển thị dữ liệu so sánh giữa các kỳ.

#### Vì sao báo cáo thiếu dòng tổng?
Hệ thống không có dòng tổng riêng cho báo cáo này.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
