---
title: Bảng kê chi tiết thu tiền của hóa đơn
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: l10n_vn_cc1_account_reports:invoice_payment_detail_report
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Bảng kê chi tiết thu tiền của hóa đơn

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.
> Phiên bản: hệ thống đang cài 17.0.2.0.18, source đọc được 17.0.2.0.16; số liệu và cảnh báo có thể khác, cần đối chiếu source mới.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo đối tác → Bảng kê chi tiết thu tiền của hóa đơn.
- Ai mở được: Hiển thị đầy đủ tính năng kế toán.
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Bảng kê chi tiết thu tiền của hóa đơn được sử dụng để theo dõi và đối soát các khoản thanh toán thực tế từ khách hàng đối với các hóa đơn bán hàng. Nhân viên kế toán sử dụng báo cáo này để kiểm tra dòng tiền vào dựa trên các bút toán đã được đối chiếu. Dữ liệu báo cáo được lấy từ các bút toán thuộc hóa đơn bán hàng và các bản ghi đối chiếu thanh toán một phần.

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
*   Dữ liệu được lấy từ các dòng bút toán thuộc các hóa đơn khách hàng và chứng từ hoàn tiền khách hàng đã được xác nhận.
*   Hệ thống chỉ chọn các dòng bút toán có trạng thái đã ghi sổ và thuộc về các loại chứng từ hóa đơn khách hàng hoặc hoàn tiền khách hàng.
*   Dữ liệu được lọc theo khoảng thời gian từ ngày bắt đầu đến ngày kết thúc, đồng thời lọc theo công ty hiện tại.
*   Hệ thống chỉ lấy các dòng bút toán có liên kết với đối tác và thuộc loại tài khoản phải thu khách hàng.
*   Dòng dữ liệu được chọn phải có sự xuất hiện trong các bản ghi đối chiếu thanh toán một phần, trong đó cả bút toán nợ và bút toán có hoặc của các chứng từ liên quan đều phải ở trạng thái đã ghi sổ.
*   Các dòng bút toán không thuộc loại tài khoản phải thu khách hàng hoặc không có đối tác liên kết sẽ bị loại bỏ khỏi báo cáo.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị các dòng chi tiết liên quan đến việc thu tiền từ hóa đơn khách hàng trong khoảng thời gian được chọn.

Báo cáo được chia thành các nhóm dữ liệu dựa trên các bút toán có trạng thái đã ghi sổ và thuộc loại hóa đơn khách hàng hoặc hoàn tiền khách hàng. Các dòng dữ liệu được sắp xếp theo thứ tự: Đối tác, Ngày, Số hóa đơn và ID.

Dòng tổng được hiển thị tại cuối báo cáo.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Ngày | Date | `doc_date` | Ngày của bút toán. | Lấy từ trường date của bút toán. | Ngày của bút toán (date) | [Code] |
| Ngày ct | Document Date | `doc_date_ct` | Ngày của chứng từ. | Lấy từ trường date_ct của chứng từ. | Ngày của chứng từ (doc_date_ct) | [?] |
| Mã CT | Doc Code | `doc_code` | [?] | [?] | [?] | [?] |
| Số ct | Doc Number | `doc_number` | [?] | [?] | [?] | [?] |
| Mã khách | Partner Code | `partner_code` | Mã định danh của khách hàng. | Lấy từ trường partner_code. | Mã khách hàng (partner_code) | [Code] |
| Tên khách hàng | Customer Name | `partner_name` | Tên của khách hàng. | Lấy từ trường partner_name. | Tên khách hàng (partner_name) | [Code] |
| Số tiền | Amount | `amount` | Số tiền của hóa đơn. | Lấy từ trường amount. | Số tiền (amount) | [Code] |
| Đã thu | Collected | `collected` | Số tiền đã thu của hóa đơn. | [?] | Số tiền đã thu (collected) | [Code] |
| Phải thu | Receivable | `receivable` | Số tiền phải thu của khách hàng. | Lấy từ trường receivable (account.move.line.receivable). | Số tiền phải thu (receivable) | [Code] |
| Hạn t.toán | Due Date | `due_date` | Ngày hết hạn của hóa đơn. | Lấy từ trường due_date (account.move.line.due_date). | Hạn thanh toán (due_date) | [Code] |
| Ngày t.toán | Payment Date | `payment_date` | Ngày thực hiện thanh toán. | Lấy từ trường payment_date (account.move.line.payment_date). | Ngày thanh toán (payment_date) | [Code] |
| Vụ việc | Incident | `incident` | Nội dung vụ việc liên quan đến thanh toán. | Lấy từ trường incident (account.move.line.incident). | Vụ việc (incident) | [?] |
| Tài khoản | Account | `account_code` | Cho biết tài khoản kế toán sử dụng cho bút toán. | Lấy từ trường tài khoản (account_id). | Tài khoản của bút toán (account_id) | [Code] |
| Diễn giải | Description | `narration` | Cho biết nội dung diễn giải của bút toán. | Lấy từ trường diễn giải (narration). | Diễn giải của bút toán (narration) | [Code] |
| Mã khách | Project Code | `project_code` | Cho biết mã khách hàng. | Lấy từ trường mã khách (project_code). | Mã khách (project_code) | [Code] |
| Số tham chiếu | Reference | `reference` | Cho biết số tham chiếu của bút toán. | Lấy từ trường số tham chiếu (reference). | Số tham chiếu của bút toán (reference) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo này hiển thị chi tiết các khoản thanh toán liên quan đến hóa đơn của khách hàng.

Đường dẫn menu: Kế toán → Báo cáo → Báo cáo đối tác → Bảng kê chi tiết thu tiền của hóa đơn

#### Các bộ lọc
*   Đầu kỳ: Lọc các dòng dữ liệu phát sinh trước thời điểm bắt đầu của khoảng thời gian chọn.
*   Dòng phát sinh: Hiển thị các dòng có biến động trong khoảng thời gian chọn.
*   Dòng tổng: Hiển thị tổng cộng các dòng phát sinh trong khoảng thời gian chọn.
*   Cuối kỳ: Hiển thị các dòng dữ liệu tại thời điểm kết thúc của khoảng thời gian chọn.
*   Cột hiển thị: Ảnh hưởng đến các cột được hiển thị trên báo cáo dựa trên cấu hình hiển thị.

#### So sánh các hình thức xuất báo cáo
*   Xem trực tiếp trên màn hình: Hiển thị đầy đủ các cột và dòng dữ liệu theo cấu hình mặc định của hệ thống.
*   In PDF: Định dạng báo cáo chuẩn để in ấn, giữ nguyên các cột và hàng theo cấu hình báo cáo.
*   Xuất Excel: Xuất dữ liệu ra file Excel, giữ nguyên các cột và hàng theo cấu hình báo cáo.

#### Ví dụ
Số liệu minh họa dưới đây sử dụng các giá trị từ các trường kỹ thuật để tính toán.

| Ngày | Ngày ct | Mã CT | Số ct | Mã khách | Tên khách hàng | Số tiền | Đã thu | Phải thu | Hạn t.toán | Ngày t.toán | Vụ việc | Tài khoản | Diễn giải | Mã khách | Số tham chiếu |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 01/01/2024 | 01/01/2024 | [?] | [?] | KH01 | Công ty A | 1000 | 500 | 500 | 15/01/2024 | 02/01/2024 | [?] | 1111 | Thanh toán đợt 1 | [?] | REF001 |
| 02/01/2024 | 02/01/2024 | [?] | [?] | KH01 | Công ty A | 2000 | 2000 | 0 | 20/01/2024 | 02/01/2024 | [?] | 1111 | Thanh toán đủ | [?] | REF002 |
| 03/01/2024 | 03/01/2024 | [?] | [?] | KH02 | Công ty B | 3000 | 1000 | 2000 | 30/01/2024 | 03/01/2024 | [?] | 1111 | Thanh toán một phần | [?] | REF003 |

Kiểm tra phép tính:
Số tiền (1000) - Đã thu (500) = Phải thu (500)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo đối tác → Bảng kê chi tiết thu tiền của hóa đơn | Hiển thị đầy đủ tính năng kế toán |

## 12. Hỏi đáp
#### Cột Số tiền lấy từ đâu?
Lấy từ trường amount. Nguồn: Số tiền (amount). Xem mục 7.

#### Cột Phải thu lấy từ đâu?
Lấy từ trường receivable (account.move.line.receivable). Nguồn: Số tiền phải thu (receivable). Xem mục 7.

#### Cột Ngày lấy từ đâu?
Lấy từ trường date của bút toán. Nguồn: Ngày của bút toán (date). Xem mục 7.

#### Cột Ngày ct lấy từ đâu?
Lấy từ trường date_ct của chứng từ. Nguồn: Ngày của chứng từ. Xem mục 7.

#### Cột Mã khách lấy từ đâu?
Lấy từ trường partner_code. Nguồn: Mã khách hàng. Xem mục 7.

#### Vì sao báo cáo thiếu dòng tổng?
Báo cáo không có dòng tổng riêng.

#### Vì sao báo cáo thiếu dòng số dư?
Bào cáo không có dòng số dư.

#### Vì sao báo cáo hiển thị các dòng dữ liệu khác nhau khi chọn Đối tác?
Bộ lọc Đối tác có tác dụng trên báo cáo này.

#### Vì sao báo cáo hiển thị các dòng dữ liệu khác nhau khi chọn Khoảng ngày?
Bộ lọc Khoảng ngày có tác dụng trên báo cáo này.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
