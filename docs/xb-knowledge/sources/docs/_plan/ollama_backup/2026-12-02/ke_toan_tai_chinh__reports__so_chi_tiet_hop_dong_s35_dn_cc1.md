---
title: Sổ chi tiết hợp đồng (S35-DN) - CC1
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: S35-DN
report_id: xb_account_reports_custom:contract_detail_report_cc1
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Sổ chi tiết hợp đồng (S35-DN) - CC1

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Sổ chi tiết hợp đồng (S35-DN) - CC1 được sử dụng để theo dõi và đối soát các nghiệp vụ phát sinh liên quan đến hợp đồng trong kỳ kế toán. Nhân viên kế toán sử dụng báo cáo này để kiểm tra số dư và các dòng phát sinh chi tiết từ các bút toán của các loại tài khoản liên quan đến hợp đồng. Dữ liệu báo cáo được trích xuất từ các bút toán của tài khoản kế toán.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| [?] Chưa tìm thấy menu mở báo cáo | - |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng bảng phân tích. Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc trên màn hình | Bật |
|---|---|
| Phân cấp tài khoản | không |
| Khoảng ngày | có |
| Mở rộng tất cả | có |
| So sánh kỳ | không |
| Chỉ bút toán đã vào sổ / Bao gồm bút toán chưa vào sổ | không |
| Đối tác | có |
| Tài khoản | có |

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ các bút toán kế toán (`account.move.line`) và các chứng từ liên quan (`account.move`).
*   Hệ thống lấy số dư đầu kỳ từ các bút toán có ngày trước ngày bắt đầu (`date_from`) dựa trên các điều kiện lọc của báo cáo.
*   Dữ liệu phát sinh trong kỳ được lấy từ các bút toán nằm trong khoảng thời gian được chọn (`strict_range`).
*   Nếu người dùng chọn tài khoản, hệ thống sẽ lấy tất cả các tài khoản có mã bắt đầu bằng mã của tài khoản được chọn.
*   Các dòng dữ liệu được lọc dựa trên các điều kiện: công ty, khoảng ngày, và các tài khoản được chọn.
*   Dữ liệu được tính toán dựa trên tỷ giá của loại tiền tệ tương ứng tại ngày kết thúc (`date_to`) của khoảng thời gian báo cáo.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu bằng phần thông tin chung và các tiêu đề cột. Nội dung báo cáo được chia thành các khối dữ liệu dựa trên các loại dòng phát sinh trong kỳ.

Thứ tự sắp xếp các dòng trong báo cáo được thực hiện theo:
1. Ngày chứng từ: Sắp xếp theo thời gian từ cũ đến mới.
2. Số hiệu chứng từ: Sắp xếp theo thứ tự tăng dần trong cùng một ngày.
3. Số thứ tự: Sắp xếp theo thứ tự tăng dần nếu các thông tin trên trùng khớp.

Các dòng tổng được hiển thị tại các vị trí sau:
- Tổng cộng: Nằm ở cuối báo cáo để tổng hợp toàn bộ dữ liệu trong kỳ.
- Tổng cộng theo tài khoản: Nằm sau mỗi nhóm tài khoản hoặc mỗi loại nghiệp vụ (nếu có).

> **Lưu ý:** Hệ thống lấy dữ liệu từ các bút toán có sự thay đổi về số dư hoặc phát sinh trong khoảng thời gian được chọn.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Ngày lập | Invoice Date | `invoice_date` | Ngày lập hóa đơn | Lấy giá trị từ trường invoice_date của đối tượng account.move. Lấy giá trị từ trường invoice_date của đối tượng account.move. Nếu không có, lấy từ trường date của đối tượng account_move_line. | Ngày lập (account.move.invoice_date) | [Code] |
| Ngày ct | Document Date | `date` | Ngày chứng từ | Lấy từ trường date của đối tượng account_move_line. | Ngày ct (account_move_line.date) | [Code] |
| Mã ct0 | Document Code | `serial_no` | Mã chứng từ 0 | Lấy từ trường serial_no của đối tượng account_move_line. | Mã ct0 (account_move_line.serial_no) | [Code] |
| Số ct | Name | `doc_number` | Số chứng từ | Lấy từ trường name của đối tượng account.move. | Số ct (account.move.name) | [Code] |
| Mã kh | Customer Code | `partner_ref` | Mã khách hàng | Lấy từ trường ref của đối tượng res.partner. | Mã kh (res.partner.ref) | [Code] |
| Tên khách hàng | Partner Name | `partner_name` | Tên của đối tác liên quan đến bút toán. | Lấy từ trường tên của đối tác (res.partner.name). | Tên của đối tác (res.partner.name) | [Code] |
| Diễn giải | Description | `narration` | Nội dung diễn giải của bút toán. | Lấy từ trường tên của bút toán (account.move.line.name). | Nội dung diễn giải của bút toán (account.move.line.name) | [Code] |
| TK đối ứng | Offset Account | `offset_account` | Mã tài khoản đối ứng của bút toán. | Lấy từ trường tài khoản đối ứng (account.move.counterpart_account). | Mã tài khoản đối ứng (account.move.counterpart_account) | [Code] |
| Phát sinh nợ | Debit Amount | `debit` | Số tiền phát sinh nợ của bút toán. | Tính bằng cách nhân số dư nợ (account.move.line.debit) với tỷ giá (res.currency.rate) và làm tròn theo độ chính xác của tiền tệ. | Số phát sinh nợ (account.move.line.debit) | [Code] |
| Phát sinh có | Credit Amount | `credit` | Số tiền phát sinh có của bút toán. | Tính bằng cách nhân số dư có (account.move.line.credit) với tỷ giá (res.currency.rate) và&amp; làm tròn theo độ chính xác của tiền tệ. | Số phát sinh có (account.move.line.credit) | [Code] |
| Mã hđ | Contract Code | `contract_code` | Mã hợp đồng | Lấy từ trường Mã hợp đồng (contract_code) | Mã hợp đồng (contract_code) | [?] |
| Mã ct | Project Code | `project_code` | [?] | [?] | [?] | [?] |
| Mã đợt | Phase Code | `phase_code` | [?] | [?] | [?] | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Số dư đầu kỳ được tính toán dựa trên các bút toán phát sinh trước ngày bắt đầu của khoảng thời gian lọc. Hệ thống lấy dữ liệu từ các bút toán có tài khoản thuộc phạm vi lọc, thực hiện quy đổi ngoại tệ dựa trên tỷ giá tại ngày cuối cùng của khoảng thời gian lọc.

Công thức tính số dư đầu kỳ:
Số dư đầu kỳ = Tổng (Số tiền Nợ - Số tiền Có) của các bút toán trước ngày bắt đầu.

Quy tắc làm tròn:
Số tiền được làm tròn theo độ chính xác của loại tiền tệ tương ứng.

Quy tắc ngày:
Dữ liệu được lấy từ các bút toán có ngày chứng từ trước ngày bắt đầu của khoảng thời gian lọc.

Số dư cuối kỳ được tính toán dựa trên các bút toán phát sinh trong khoảng thời gian lọc. Hệ thống lấy dữ liệu từ các bút toán có tài khoản thuộc phạm vi lọc, thực hiện quy đổi ngoại tệ dựa trên tỷ giá tại ngày cuối cùng của khoảng thời gian lọc.

Công thức tính số dư cuối kỳ:
Số dư cuối kỳ = Số dư đầu kỳ + Tổng (Số tiền Nợ - Số tiền Có) trong khoảng thời gian lọc.

Quy tắc làm tròn:
Số tiền được làm tròn theo độ chính xác của loại tiền tệ tương ứng.

Quy tắc ngày:
Dữ liệu được lấy từ các bút toán có ngày chứng từ nằm trong khoảng thời gian lọc.

Không có dòng tổng riêng.

## 9. Ví dụ
| Ngày lập | Ngày ct | Mã ct0 | Số ct | Mã kh | Tên khách hàng | Diễn giải | TK đối ứng | Phát sinh nợ | Phát sinh có | Mã hđ | Mã ct | Mã đợt |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 01/01/2024 | 01/01/2024 | CT001 | SO001 | KH01 | Công ty A | Thanh toán đợt 1 | 1111 | 100.00 | - | HD01 | - | - |
| 01/01/2024 | 01/01/2024 | CT002 | SO001 | KH01 | Công ty A | Thu tiền hàng | 1311 | - | 100.00 | - | - |
| 02/01/2024 | 02/01/2024 | CT003 | SO002 | KH02 | Công ty B | Thanh toán đợt 2 | 1111 | 200.00 | - | HD02 | - | - |
| **Tổng cộng** | | | | | | | | **300.00** | **100.00** | | | |

Kiểm tra phép tính:
100.00 (Phát sinh nợ) + 0.00 (Phát sinh có) = 100.00 (Tổng phát sinh)
200.00 (Phát sinh nợ) + 0.00 (Phát sinh có) = 200.00 (Tổng phát sinh)
100.00 (Phát sinh nợ) + 100.00 (Phát sinh có) = 200.00 (Tổng phát sinh)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| [?] Chưa tìm thấy menu mở báo cáo | - |

## 12. Hỏi đáp
#### Cột Phát sinh nợ lấy từ đâu?
Tính bằng cách nhân số dư nợ (account.move.line.debit) với tỷ giá (res.currency.rate) và làm tròn theo độ chính xác của tiền tệ. Nguồn: Số phát sinh nợ. Xem mục 7.

#### Cột Phát sinh có lấy từ đâu?
Tính bằng cách nhân số dư có (account.move.line.credit) với tỷ giá (res.currency.rate) và&amp; làm tròn theo độ chính xác của tiền tệ. Nguồn: Số phát sinh có. Xem mục 7.

#### Cột Ngày lập lấy từ đâu?
Lấy giá trị từ trường invoice_date của đối tượng account.move. Lấy giá trị từ trường invoice_date của đối tượng account.move. Nếu không có, lấy từ trường date của đối tượng account_move_line. Nguồn: Ngày lập. Xem mục 7.

#### Cột Ngày ct lấy từ đâu?
Lấy từ trường date của đối tượng account_move_line. Nguồn: Ngày ct. Xem mục 7.

#### Cột Mã ct0 lấy từ đâu?
Lấy từ trường serial_no của đối tượng account_move_line. Nguồn: Mã ct0. Xem mục 7.

#### Vì sao số dư đầu kỳ khác với số dư cuối kỳ?
Số dư đầu kỳ được tính từ các bút toán trước ngày bắt đầu của khoảng thời gian lọc. Số dư cuối kỳ được tính từ các bút toán phát sinh trong khoảng thời gian lọc.

#### Vì sao báo cáo thiếu dòng dữ liệu?
Người dùng cần kiểm tra bộ lọc Đối tác và Tài khoản vì các bộ lọc Phân cấp tài khoản, So sánh kỳ, và Chỉ bút toán đã vào sổ đều đang tắt.

#### Vì sao số dư cuối kỳ không khớp với số dư hiện tại?
Số dư cuối kỳ được tính toán dựa trên các bút toán có ngày chứng từ nằm trong khoảng thời gian lọc. Hệ thống thực hiện quy đổi ngoại tệ dựa lừa dựa trên tỷ giá tại ngày cuối cùng của khoảng thời gian lọc [?].

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
