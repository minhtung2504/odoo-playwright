---
title: Sổ chi tiết hợp đồng (S35-DN) - CC1
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: S35-DN
report_id: xb_account_reports_custom:contract_detail_report_cc1
do_tin_cay: Code
cap_nhat: 2026-12-02
nguon: ollama
---
# Sổ chi tiết hợp đồng (S35-DN) - CC1

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-02 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Sổ chi tiết hợp đồng (S35-DN) - CC1 được sử dụng để theo dõi và đối chiếu chi tiết các nghiệp vụ phát sinh liên quan đến hợp đồng. Báo cáo này phục vụ cho bộ phận kế toán và quản lý để kiểm soát dòng tiền và các bút toán định kỳ. Dữ liệu báo cáo được trích xuất từ các bút toán của loại khoản vay và các bút toán liên quan đến hợp đồng.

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
*   Hệ thống lấy số dư đầu kỳ từ các bút toán có ngày trước ngày bắt đầu (`date_from`) dựa trên các điều kiện lọc được thiết lập.
*   Dữ liệu phát sinh trong kỳ được lấy từ các bút toán nằm trong khoảng thời gian được chọn (`strict_range`).
*   Nếu người dùng chọn tài khoản, hệ thống sẽ lấy tất cả các tài khoản có mã bắt đầu bằng mã của tài khoản được chọn.
*   Dữ liệu được lọc theo công ty, khoảng ngày và các tài khoản được chọn.
*   Các dòng không thuộc phạm vi công ty hoặc không nằm trong khoảng thời gian lọc sẽ bị loại bỏ.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu bằng phần thông tin tổng quát và các bộ lọc lựa chọn. Nội dung báo cáo được chia thành các khối dữ liệu dựa trên tài khoản và các dòng phát sinh trong kỳ.

Thứ tự sắp xếp các dòng dữ liệu dựa trên các tiêu chí sau:
*   Ngày: Sắp xếp theo ngày phát sinh của bút toán.
*   Số hiệu: Sắp xếp theo số thứ tự của chứng từ.
*   Tên tài khoản: Sắp xếp theo mã tài khoản.

Các dòng tổng được hiển thị tại các vị trí sau:
*   Tổng cộng đầu kỳ: Hiển thị sau khi kết thúc nhóm dữ liệu của từng tài khoản trước thời điểm bắt đầu kỳ.
*   Tổng cộng cuối kỳ: Hiển thị sau khi kết thúc nhóm dữ liệu của từng tài khoản tại thời điểm kết thúc kỳ.
*   Tổng cộng cuối cùng: Hiển thị ở cuối báo cáo để tổng hợp toàn bộ dữ liệu.

[Code] Hệ thống thực hiện lấy dữ liệu từ các bút toán có mã tài khoản tương ứng với mã tài khoản được chọn trong bộ lọc (sử dụng toán tử LIKE).

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Ngày lập | Invoice Date | `invoice_date` | Ngày lập của chứng từ. | Lấy từ trường invoice_date của hóa đơn. | Ngày lập (invoice_date) | [Code] |
| Ngày ct | Document Date | `date` | Ngày của chứng từ. | Lấy từ trường date của bút toán. | Ngày ct (date) | [Code] |
| Mã ct0 | Document Code | `serial_no` | Mã của chứng từ. | Lấy từ trường serial_no của bút toán. | Mã ct0 (serial_no) | [Code] |
| Số ct | Name | `doc_number` | Số của chứng từ. | Lấy từ trường name của hóa đơn. | Số ct (name) | [Code] |
| Mã kh | Customer Code | `partner_ref` | Mã định danh của khách hàng. | Lấy từ trường partner_ref của đối tác. | Mã khách hàng (partner_ref) | [Code] |
| Tên khách hàng | Partner Name | `partner_name` | Tên của khách hàng. | Lấy từ trường partner_name của đối tác. | Tên khách hàng (partner_name) | [Code] |
| Diễn giải | Description | `narration` | Nội dung diễn giải của bút toán. | Lấy từ trường narration của bút toán. | Diễn giải (narration) | [Code] |
| TK đối ứng | Offset Account | `offset_account` | Tài khoản đối ứng của bút toán. | Lấy từ trường counterpart_account khi move.is_manyxmany là False. | TK đối ứng (counterpart_account) | [Code] |
| Phát sinh nợ | Debit Amount | `debit` | Số tiền phát sinh nợ của bút toán. | Lấy giá trị debit của bút toán nhân với tỷ giá quy đổi và làm tròn theo độ chính xác của tiền tệ. | Số phát sinh nợ (debit) | [Code] |
| Phát sinh có | Credit Amount | `credit` | Số tiền phát sinh có của bút toán. | Lấy giá trị credit của bút toán nhân với tỷ giá quy đổi và làm tròn theo độ chính xác của tiền tệ. | Số phát sinh có (credit) | [Code] |
| Mã hđ | Contract Code | `contract_code` | Mã của hợp đồng. | Lấy từ trường mã hợp đồng. | Mã hợp đồng (contract_code) | [?] |
| Mã ct | Project Code | `project_code` | Mã của dự án. | Lấy từ trường mã dự án. | Mã dự án (project_code) | [?] |
| Mã đợt | Phase Code | `phase_code` | Mã định danh của đợt giải ngân hoặc thanh toán. | Lấy từ trường phase_code của bút toán. | Mã đợt (phase_code) | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Số dư đầu kỳ được tính toán dựa trên các bút toán phát sinh trước ngày bắt đầu của kỳ báo cáo. Hệ thống lấy tổng các giá trị Nợ và Có từ các dòng dữ liệu thuộc các tài khoản được chọn, sau đó thực hiện phép tính:
Số dư đầu kỳ = Tổng Nợ - Tổng Có (đối với tài khoản tài sản/chi phí) hoặc Tổng Có - Tổng Nợ (đối với tài khoản nguồn vốn/doanh thu).

Các giá trị được lấy từ các dòng dữ liệu có ngày lập trước ngày bắt đầu của kỳ báo cáo. Hệ thống sử dụng tỷ giá quy đổi và độ chính xác của loại tiền tệ tại ngày kết thúc của kỳ báo cáo để tính toán.

Số dư cuối kỳ được tính toán dựa trên các bút toán phát sinh trong phạm vi từ ngày bắt đầu đến ngày kết thúc của kỳ báo cáo. Hệ thống lấy tổng các giá trị Nợ và Có của các dòng dữ liệu trong kỳ, sau đó thực hiện phép tính:
Số dư cuối kỳ = Số dư đầu kỳ + Tổng phát sinh trong kỳ (đối với tài khoản tài sản/chi phí) hoặc Số dư cuối kỳ = Số dư đầu kỳ + Tổng phát sinh trong kỳ (đối với tài khoản nguồn vốn/doanh thu).

Các giá trị phát sinh trong kỳ được lấy từ các dòng dữ liệu có ngày lập nằm trong khoảng từ ngày bắt đầu đến ngày kết thúc của kỳ báo cáo. Hệ thống sử dụng tỷ giá quy đổi và độ chính xác của loại tiền tệ tại ngày kết thúc của kỳ báo cáo để tính toán.

Quy tắc làm tròn:
Hệ thống thực hiện làm tròn giá trị Nợ và Có dựa trên độ chính xác của loại tiền tệ (`precision`) tại ngày kết thúc của kỳ báo cáo.

Quy tắc ngày:
Hệ thống sử dụng ngày kết thúc của kỳ báo cáo (`date_to`) để xác định tỷ giá quy đổi và độ chính xác của loại tiền tệ.

## 9. Ví dụ
| Ngày lập | Ngày ct | Mã ct0 | Số ct | Mã kh | Tên khách hàng | Diễn giải | TK đối ứng | Phát sinh nợ | Phát sinh có | Mã hđ | Mã ct | Mã đợt |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 01/01/2024 | 01/01/2024 | CT001 | SO001 | KH01 | Khách hàng A | Thanh toán đợt 1 | 1111 | 1000 | - | H001 | P001 | D001 |
| 02/01/2024 | 02/01/2024 | CT002 | SO002 | KH01 | Khách hàng A | Thu hồi nợ | 1112 | - | 2000 | H001 | P001 | D002 |
| 03/01/2024 | 03/01/2024 | CT003 | SO003 | KH02 | Khách hàng B | Đặt cọc | 1113 | 500 | - | H002 | P002 | D003 |

Kiểm tra phép tính:
1000 + 2000 + 500 = 3500 (Tổng phát sinh nợ)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| [?] Chưa tìm thấy menu mở báo cáo | - |

## 12. Hỏi đáp
#### Cột Phát sinh nợ lấy từ đâu?
Lấy giá trị debit của bút toán nhân với tỷ giá quy đổi và làm tròn theo độ chính xác của tiền tệ. Nguồn: Số phát sinh nợ (debit). Xem mục 7.

#### Cột Phát sinh có lấy từ đâu?
Lấy giá trị credit của bút toán nhân với tỷ giá quy đổi và làm tròn theo độ chính xác của tiền tệ. Nguồn: Số phát sinh có (credit). Xem mục 7.

#### Cột Ngày lập lấy từ đâu?
Lấy từ trường invoice_date của hóa đơn. Nguồn: Ngày lập. Xem mục 7.

#### Cột Ngày ct lấy từ đâu?
Lấy từ trường date của bút toán. Nguồn: Ngày ct (date). Xem mục 7.

#### Cột Mã ct0 lấy từ đâu?
Lấy từ trường serial_no của bút toán. Nguồn: Mã ct0. Xem mục 7.

#### Vì sao số dư đầu kỳ của tài khoản nguồn vốn/doanh thu khác với số dư cuối kỳ?
Số dư đầu kỳ được tính từ các bút toán phát sinh trước ngày bắt đầu của kỳ báo cáo. Số dư cuối kỳ được tính từ các bút toán phát sinh trong phạm vi từ ngày bắt đầu đến ngày kết thúc của kỳ báo cáo.

#### Vì sao báo cáo thiếu dòng dữ liệu?
Người dùng cần kiểm tra bộ lọc Khoảng ngày và Đối tác hoặc Tài khoản để đảm bảo các dòng dữ liệu thuộc phạm vi báo cáo được chọn.

#### Vì sao số dư đầu kỳ của tài khoản tài sản/chi phí khác với số dư cuối kỳ?
Số dư đầu kỳ được tính từ các bút toán lặp trước ngày bắt đầu của kỳ báo cáo. Số lê cuối kỳ được tính từ các bút toán phát sinh trong phạm vi từ ngày bắt đầu đến ngày kết thúc của kỳ báo cáo.

#### Vì sao số dư đầu kỳ của tài khoản nguồn vốn/chi phí khác với số dư cuối kỳ?
Số dư đầu kỳ được tính từ các bút toán phát sinh trước ngày bắt đầu ngày bắt đầu của kỳ báo cáo. Số dư cuối kỳ được tính từ các bút tác phát sinh trong phạm vi từ ngày bắt đầu đến ngày kết thúc của kỳ báo cáo.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
