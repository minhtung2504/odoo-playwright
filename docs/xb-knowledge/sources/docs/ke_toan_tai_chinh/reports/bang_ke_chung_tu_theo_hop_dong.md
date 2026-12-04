---
title: Bảng kê chứng từ theo hợp đồng
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_account_reports_custom:statement_contract_report
do_tin_cay: Code
cap_nhat: 2026-12-02
nguon: ollama
---
# Bảng kê chứng từ theo hợp đồng

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-02 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo tổng hợp → Bảng kê chứng từ theo hợp đồng.
- Ai mở được: theo quyền xem mục cha.
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Bảng kê chứng từ theo hợp đồng được sử dụng để liệt kê chi tiết các bút toán phát sinh liên quan đến từng hợp đồng. Báo cáo này phục vụ cho kế toán và bộ phận quản lý hợp đồng trong việc đối soát dữ liệu giữa các chứng từ kế toán và các điều khoản trong hợp đồng. Dữ liệu được trích xuất từ các bút toán kế toán có liên quan đến các tài khoản và đối tác trong phạm vi hợp đồng.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo tổng hợp → Bảng kê chứng từ theo hợp đồng | Không gắn nhóm riêng, theo quyền xem mục cha |

## 3. Các cách xem và khác biệt
Báo cáo mở dưới dạng màn hình báo cáo. Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc trên màn hình | Bật |
|---|---|
| Phân cấp tài khoản | không |
| Khoảng ngày | có |
| Mở rộng tất cả | không |
| So sánh kỳ | không |
| Đối tác | có |
| Chỉ bút toán đã vào sổ / Bao gồm bút toán chưa vào sổ | không |
| Sổ nhật ký | không |
| Tài khoản | có |

## 5. Dữ liệu nào được đưa vào
*   Lấy dữ liệu từ các dòng bút toán (`account.move.line`) thuộc các bút toán (`account.move`) có liên quan đến hợp đồng.
*   Lọc các dòng dựa trên điều kiện thời gian, công ty và các điều kiện lọc khác từ cấu hình báo cáo.
*   Lấy dữ liệu từ các tài khoản đối ứng (`account.account`) được liên kết với từng dòng bút toán trong cùng một nhóm dòng (`line_group`).
*   Dòng dữ liệu được phân tách dựa trên mã tài khoản đối ứng; mỗi mã tài khoản đối ứng khác nhau sẽ tạo ra một dòng riêng biệt trong báo cáo.
*   Số tiền Nợ và Có của mỗi dòng được tính toán dựa trên giá trị nhỏ nhất (`LEAST`) giữa số tiền của dòng gốc và tổng số tiền của tài khoản đối ứng tương ứng.
*   Loại bỏ các dòng không thỏa mãn điều kiện lọc hoặc không có dữ liệu đối ứng hợp lệ.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Bảng kê chứng từ theo hợp đồng hiển thị danh sách các dòng bút toán kế toán liên quan đến hợp đồng. Báo cáo này được thiết kế dưới dạng danh sách phẳng (Flat list), mỗi dòng tương ứng với một tài khoản đối ứng.

Báo cáo không chia nhóm (No parent grouping) và không có nút mở rộng (No expand button).

Các dòng dữ liệu được sắp xếp theo thứ tự thời gian và mã tài khoản. Các dòng tổng không xuất hiện trong báo cáo này vì dữ liệu được trình bày theo từng dòng đối ứng riêng biệt.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Ngày ct | SCR Date | `date` | Ngày của bút toán. | Lấy từ trường date của bút toán. | Ngày của bút toán (account.move.line.date) | [Code] |
| Mã ct | SCR Serial No | `serial_no` | Mã của nhật ký | Lấy từ trường code của nhật ký. | Mã của nhật ký (account.journal.code) | [Code] |
| Số ct | SCR Name | `name` | Số của bút toán. | Lấy từ trường name của bút toán. | Số của bút toán (account.move.name) | [Code] |
| Mã | SCR Partner Ref | `partner_ref` | Mã của đối tác. | Lấy từ trường ref của đối tác. | Mã của đối tác (res.partner.ref) | [Code] |
| Tên khách hàng | SCR Partner Name | `partner_name` | Tên của đối tác liên quan đến bút toán. | Lấy từ trường tên của đối tác (partner_name). | Tên của đối tác (partner_name) | [Code] |
| Diễn giải | SCR Description | `narration` | Nội dung mô tả của bút toán. | Lấy từ trường diễn giải (narration). | Diễn giải của bút toán (narration) | [Code] |
| Tài khoản | SCR Account | `account` | Mã tài khoản kế toán. | Lấy từ trường mã tài khoản (account_code). | Mã tài khoản (account_code) | [Code] |
| TK đối ứng | SCR Offset Account | `offset_account` | Mã tài khoản đối ứng của bút toán. | Lấy từ trường mã tài khoản đối ứng (offset_account) từ kết quả truy vấn LATERAL. | Mã tài khoản đối ứng (offset_account) | [Code] |
| Phát sinh nợ | SCR Debit | `debit` | Số tiền phát sinh nợ của dòng bút toán. | Lấy giá trị từ trường debit của dòng bút toán sau khi quy đổi và làm tròn. | Số tiền phát sinh nợ (debit) | [?] |
| Phát sinh có | SCR Credit | `credit` | Số tiền phát sinh có của dòng bút toán. | Lấy giá trị từ trường credit của dòng bút toán sau khi quy đổi và làm tròn. | Số tiền phát sinh có (credit) | [?] |
| Mã hd | SCR Contract Code | `contract_code` | Mã hợp đồng của bút toán. | Lấy từ trường contract_code. | Mã hợp đồng (contract_code) | [?] |
| Mã ct | SCR Project Code | `project_code` | Mã dự án của bút toán. | Lấy từ trường project_code. | Mã dự án (project_code) | [?] |
| Mã đợt | SCR Phase Code | `phase_code` | Mã của đợt thanh toán. | Lấy từ trường phase_code. | Mã đợt (phase_code) | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo Bảng kê chứng từ theo hợp đồng hiển thị chi tiết các bút toán phát sinh liên quan đến hợp toán, cho phép đối chiếu số liệu giữa các đợt thanh toán và mã dự án.

#### Cách xem báo cáo
Truy cập đường dẫn: Kế toán → Báo cáo → Báo cáo tổng hợp → Bảng kê chứng từ theo hợp đồng.



#### Ví dụ số liệu minh họa
Ví dụ số liệu minh họa cho báo cáo với các dòng dữ liệu giả định:

| Ngày ct | Mã ct | Số ct | Mã | Tên khách hàng | Diễn giải | Tài khoản | TK đối ứng | Phát sinh nợ | Phát ứng có | Mã hd | Mã ct | Mã đợt |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 01/01/2024 | J001 | INV/001 | P001 | Công ty A | Thanh toán đợt 1 | 1111 | 1311 | 1000 | - | H001 | P001 | D001 |
| 02/01/2024 | J001 | INV/002 | P001 | Công ty A | Thanh toán đợt 2 | 1111 | 1311 | - | 2000 | H001 | P001 | D002 |
| 03/01/2024 | J001 | INV/003 | P001 | Công ty A | Thanh toán đợt 3 | 1111 | 1311 | 3000 | - | H001 | P001 | D003 |

Kiểm tra phép tính: 1000 + 2000 = 3000

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo tổng hợp → Bảng kê chứng từ theo hợp đồng | Không gắn nhóm riêng, theo quyền xem mục cha |

## 12. Hỏi đáp
#### Cột Phát sinh nợ lấy từ đâu?
Lấy giá trị từ trường debit của dòng bút toán sau khi quy đổi và làm tròn. Nguồn: Số tiền phát sinh nợ (debit). Xem mục 7.

#### Cột Phát sinh có lấy từ đâu?
Lấy giá trị từ trường credit của dòng bút toán sau khi quy đổi và làm tròn. Nguồn: Số tiền phát sinh có (credit). Xem mục 7.

#### Cột Ngày ct lấy từ đâu?
Lấy từ trường date của bút toán. Nguồn: Ngày của bút toán. Xem mục 7.

#### Cột Mã ct lấy từ đâu?
Lấy từ trường code của nhật ký. Nguồn: Mã của nhật ký. Xem mục 7.

#### Cột Số ct lấy từ đâu?
Lấy từ trường name của bút toán. Nguồn: Số của bút toán. Xem mục 7.

#### Vì sao báo cáo thiếu dòng khi chọn bộ lọc Đối tác?
Hệ thống lọc dữ liệu dựa trên Đối tác được chọn. Nếu đối tác không có phát sinh giao dịch, báo cáo sẽ không hiển thị dòng dữ liệu.

#### Vì sao báo cáo không hiển thị dòng tổng?
Báo cáo không có dòng tổng riêng.

#### Vì sao báo cáo thiếu dòng khi chọn bộ lọc Tài khoản?
Hệ thống lọc dữ liệu dựa trên Tài khoản được chọn. Nếu tài khoản không có phát sinh giao dịch, báo cáo sẽ không hiển thị dòng dữ liệu.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
