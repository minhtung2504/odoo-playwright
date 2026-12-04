---
title: Bảng kê chứng từ theo hợp đồng
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_account_reports_custom:statement_contract_report
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Bảng kê chứng từ theo hợp đồng

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo tổng hợp → Bảng kê chứng từ theo hợp đồng.
- Ai mở được: theo quyền xem mục cha.
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Bảng kê chứng từ theo hợp đồng giúp kế toán theo dõi và đối soát các bút toán phát sinh liên quan đến từng hợp đồng cụ thể. Báo cáo này được sử dụng để kiểm tra sự khớp đúng giữa số liệu trên sổ cái và các điều khoản trong hợp đồng. Dữ liệu được trích xuất từ các bút toán kế toán (`account.move.line`) có liên quan đến các hợp đồng được chỉ định.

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
*   Dữ liệu được lấy từ các dòng của bút toán kế toán (`account.move.line`).
*   Hệ thống lọc các dòng dựa trên các điều kiện chọn lọc của báo cáo (bao gồm công ty, khoảng ngày, loại tài khoản và các điều kiện khác trong `where_clauses`).
*   Dòng dữ liệu được hiển thị theo từng tài khoản đối ứng. Nếu một bút toán có nhiều tài khoản đối ứng, hệ thống sẽ tách thành nhiều dòng riêng biệt dựa trên mã tài khoản.
*   Số tiền của mỗi dòng được tính toán dựa trên giá trị nhỏ nhất giữa số tiền gốc và số tiền phân bổ của tài khoản đối ứng (`LEAST(source, counterpart)`).
*   Dòng dữ liệu chỉ bao gồm các bút toán không phải là bút toán nhiều đối ứng (`is_manyxmany = False`).
*   Các dòng không thỏa mãn điều kiện lọc trong `where_clauses` hoặc không có sự đối ứng giữa Nợ và Có sẽ bị loại bỏ.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu bằng phần tiêu đề và các thông tin lọc dữ liệu. Nội dung báo cáo được trình bày dưới dạng danh sách phẳng, mỗi dòng tương ứng với một tài khoản đối ứng của bút toán.

Báo cáo không chia khối hoặc nhóm theo cấp bậc. Các dòng dữ liệu được sắp xếp theo thứ tự thời gian và mã tài khoản. Dòng tổng không xuất hiện trong báo cáo này.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Ngày ct | SCR Date | `date` | Ngày của bút toán | Lấy từ trường ngày của bút toán | Ngày của bút toán (date) | [Code] |
| Mã ct | SCR Serial No | `serial_no` | Mã của sổ nhật ký | Lấy từ trường mã của sổ nhật ký | Mã của sổ nhật ký (serial_no) | [Code] |
| Số ct | SCR Name | `name` | Số của chứng từ | Lấy từ trường số của chứng từ | Số của chứng từ (name) | [Code] |
| Mã | SCR Partner Ref | `partner_ref` | Mã tham chiếu của đối tác | Lấy từ trường mã tham chiếu của đối tác | Mã tham chiếu của đối tác (partner_ref) | [Code] |
| Tên khách hàng | SCR Partner Name | `partner_name` | Tên của đối tác | Lấy từ trường tên của đối tác | Tên của đối tác (partner_name) | [Code] |
| Diễn giải | SCR Description | `narration` | Diễn giải của bút toán | Lấy từ trường tên của dòng bút toán | Diễn giải của dòng bút toán (account.move.line.name) | [Code] |
| Tài khoản | SCR Account | `account` | [?] | [?] | [?] | [?] |
| TK đối ứng | SCR Offset Account | `offset_account` | [?] | [?] | [?] | [?] |
| Phát sinh nợ | SCR Debit | `debit` | [?] | [?] | [?] | [?] |
| Phát sinh có | SCR Credit | `credit` | [?] | [?] | [?] | [?] |
| Mã hd | SCR Contract Code | `contract_code` | Mã hợp đồng | Lấy từ trường Mã hợp đồng (contract_code) | Mã hợp đồng (contract_code) | [Code] |
| Mã ct | SCR Project Code | `project_code` | Mã dự án | Lấy từ trường Mã dự án (project_code) | Mã dự án (project_code) | [Code] |
| Mã đợt | SCR Phase Code | `phase_code` | Mã đợt | Lấy từ trường Mã đợt (phase_code) | Mã đợt (phase_code) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Ngày ct | Mã ct | Số ct | Mã | Tên khách hàng | Diễn giải | Mã hd | Mã ct | Mã đợt |
|---|---|---|---|---|---|---|---|---|
| 01/01/2024 | SN001 | SO001 | REF01 | Công ty A | Thanh toán đợt 1 | HD01 | PJ01 | PH01 |
| 02/01/2024 | SN002 | SO002 | REF02 | Công ty B | Thanh toán đợt 2 | HD02 | PJ02 | PH02 |
| 03/01/2024 | SN003 | SO003 | REF03 | Công ty A | Thanh toán đợt 3 | HD01 | PJ01 | PH03 |

Kiểm tra phép tính:
Số lượng dòng hiển thị (3) = Số dòng trong bảng ví dụ (3).

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo tổng hợp → Bảng kê chứng từ theo hợp đồng | Không gắn nhóm riêng, theo quyền xem mục cha |

## 12. Hỏi đáp
#### Cột Ngày ct lấy từ đâu?
Lấy từ trường ngày của bút toán. Nguồn: Ngày của bút toán (date). Xem mục 7.

#### Cột Mã ct lấy từ đâu?
Lấy từ trường mã của sổ nhật ký. Nguồn: Mã của sổ nhật ký. Xem mục 7.

#### Cột Số ct lấy từ đâu?
Lấy từ trường số của chứng từ. Nguồn: Số của chứng từ (name). Xem mục 7.

#### Cột Mã lấy từ đâu?
Lấy từ trường mã tham chiếu của đối tác. Nguồn: Mã tham chiếu của đối tác. Xem mục 7.

#### Cột Tên khách hàng lấy từ đâu?
Lấy từ trường tên của đối tác. Nguồn: Tên của đối tác. Xem mục 7.

#### Vì sao báo cáo thiếu dòng?
Do bộ lọc Đối tác và Tài khoản đang được bật, báo cáo chỉ hiển thị các dòng thỏa mãn điều kiện này.

#### Vì sao báo cáo không hiển thị dòng tổng?
Hệ thống không thiết lập dòng tổng riêng cho báo cáo này.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
