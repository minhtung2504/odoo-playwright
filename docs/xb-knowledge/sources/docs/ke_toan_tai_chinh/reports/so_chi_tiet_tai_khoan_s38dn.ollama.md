---
title: Sổ chi tiết tài khoản (S38-DN)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: S38-DN
report_id: l10n_vn_xb_account_reports:l10n_vn.s38dn
do_tin_cay: Code
cap_nhat: 2026-11-28
nguon: ollama
---
# Sổ chi tiết tài khoản (S38-DN)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-28 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo kế toán Việt Nam → Sổ chi tiết tài khoản (S38-DN).
- Ai mở được: Hiển thị đầy đủ tính năng kế toán.
- Loại: Wizard (PDF/Excel).

## 1. Báo cáo dùng để làm gì
Báo cáo Sổ chi tiết tài khoản (S38-DN) được sử dụng để theo dõi biến động chi tiết của từng tài khoản kế toán trong một khoảng thời gian nhất định. Kế toán viên sử dụng báo cáo này để kiểm tra số dư, đối chiếu các bút toán phát sinh và rà soát các nghiệp vụ kinh tế phát sinh trên từng tài khoản. Số liệu trong báo cáo được lấy từ các bút toán của các chứng từ kế toán trong hệ thống.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo kế toán Việt Nam → Sổ chi tiết tài khoản (S38-DN) | Hiển thị đầy đủ tính năng kế toán |

## 3. Các cách xem và khác biệt
| Cách xem | Nút | Kiểm tra trước khi chạy | Khác biệt |
| :--- | :--- | :--- | :--- |
| Xem báo cáo trực tiếp | Watch Report | Không kiểm tra | Hiển thị trên giao diện web của hệ thống. |
| In PDF | Print | Không kiểm tra | Xuất file định dạng PDF. |
| Xuất Excel | Export Excel | Kiểm tra ngày từ đến | Xuất file định dạng Excel. |

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc | Mặc định | Hệ thống lọc thế nào | Ảnh hưởng |
|---|---|---|---|
| Công ty (khóa, không sửa được trên form; ẩn theo điều kiện) | Công ty đang chọn | [?] | [?] |
| Sổ nhật ký (ẩn theo điều kiện) | [?] | [?] | [?] |
| Ngày bắt đầu | 01/01 của năm khi hệ thống khởi động lần cuối | [?] | [?] |
| Ngày kết thúc | Hôm nay | [?] | [?] |
| Lọc bút toán (khóa, không sửa được trên form) | posted | [?] | [?] |
| Báo cáo theo | journal | [?] | [?] |
| Tài khoản (ẩn theo điều kiện) | - | [?] | [?] |
| Đối tác | - | [?] | [?] |
| Tách dòng đối ứng | - | [?] | [?] |
| Bao gồm thông tin bổ sung | - | [?] | [?] |
| Tài khoản phân tích (ẩn theo điều kiện) | - | [?] | [?] |
| Xuất thông tin đối tác? | Tắt | [?] | [?] |
| Xuất thông tin phân bổ phân tích? | Tắt | [?] | [?] |
| Kế hoạch phân tích (ẩn theo điều kiện) | - | [?] | [?] |

### 4.1 Tổ hợp bộ lọc dễ nhầm
*   Ngày bắt đầu và Ngày kết thúc: Hệ thống mặc định lấy ngày bắt đầu là ngày đầu tiên của năm tài chính hiện tại và ngày kết thúc là ngày hiện tại. Nếu người dùng muốn xem dữ liệu của một khoảng thời gian cụ thể trong quá khứ hoặc tương lai, phải chủ động thay đổi cả hai trường này để tránh việc hệ thống tự động lấy dữ liệu quá rộng hoặc quá hẹp.
*   Lọc bút toán và Báo cáo theo: Hệ thống mặc định lọc các bút toán đã ghi sổ (posted) và nhóm theo sổ nhật ký (journal). Khi cần xem các bút toán đang nháp hoặc các bút toán chưa được ghi sổ, người dùng cần thay đổi trạng thái lọc bút toán.
*   Tài khoản và Đối tác: Do hệ thống mặc định không chọn tài khoản và đối tác cụ thể, kết quả sẽ hiển thị tất cả các tài khoản có phát sinh trong khoảng thời gian đã chọn. Để xem chi tiết cho một tài khoản hoặc đối tác nhất định, người dùng cần chọn đúng giá trị tại các trường này.

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ các bút toán (Account Move Lines).
*   Hệ thống lọc các dòng dựa trên điều kiện từ báo cáo gốc (thông qua `_query_get` của model `account.move.line`).
*   Dữ liệu được nhóm theo mã tài khoản (Account ID).
*   Hệ thống chỉ lấy các dòng có tổng số tiền chuyển đổi (`ctp_amount`) khác 0.
*   Các dòng phát sinh được tính toán dựa trên sự chênh lệch giữa Nợ và Có của bút toán.
*   Số dư đầu kỳ được xác định từ các bút toán phát sinh trong kỳ trước đó, tính đến ngày trước ngày bắt đầu của khoảng thời gian chọn.
*   Dữ liệu được lọc theo công ty, khoảng ngày và các điều kiện lọc mặc định của loại tài khoản.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu bằng thông tin định danh bao gồm:
*   Mã tài khoản: Danh sách mã tài khoản được chọn.
*   Ngày hiện tại: Ngày hệ thống lấy dữ liệu.
*   Đối tác: Danh sách tên đối tác liên quan.

Báo cáo được chia thành các khối dữ liệu dựa trên Mã tài khoản. Mỗi tài khoản sẽ hiển thị một nhóm dữ liệu riêng biệt bao gồm:
*   Số dư đầu kỳ: Hiển thị số dư tại thời điểm trước ngày bắt đầu của khoảng thời gian chọn.
*   Các dòng phát sinh: Danh sách các bút toán phát sinh trong kỳ.
*   Số dư cuối kỳ: Tổng hợp số dư sau khi cộng dồn các dòng phát sinh.

Thứ tự sắp xếp của các dòng phát sinh trong mỗi tài khoản được sắp xếp theo Ngày tăng dần.

Dòng tổng của mỗi tài khoản nằm ở cuối nhóm dữ liệu của tài khoản đó.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Ngày, tháng ghi sổ | Date | `date` / `date` | Ngày, tháng ghi sổ | Lấy từ trường ngày của bút toán (account.move.line.date) | Ngày của bút toán (account.move.line.date) | [Code] |
| Số hiệu | Reference | `ref_name` / `ref_name` | Số hiệu | Lấy từ trường tên của bút toán (account.move.line.name) | Số hiệu của bút toán (account.move.line.name) | [Code] |
| Ngày, tháng | Ref Date | `ref_date` / `ref_date` | Ngày, tháng | Chưa xác định [?] | Ngày của bút toán (account.move.line.date) | [?] |
| Ký hiệu hóa đơn | Serial Number | `serial_no` / `serial_no` | Ký hiệu hóa đơn | Chưa xác định [?] | Ký hiệu hóa đơn (serial_no) | [?] |
| Số hóa đơn | Invoice Number | `invoice_no` / `invoice_no` | Số hóa đơn | Chưa xác định [?] | Số hóa đơn (invoice_no) | [?] |
| Mã khách hàng | Customer Code | `ref_partner` / `ref_partner` | Mã khách hàng | Lấy từ trường mã khách hàng | Mã khách hàng (ref_partner) | [Code] |
| Tên khách hàng | Customer Name | `partner_name` / `partner_name` | Tên khách hàng | Lấy từ trường tên khách hàng | Tên khách hàng (partner_name) | [Code] |
| Diễn giải | Description | `description` | Diễn giải | Lấy từ trường diễn giải | Diễn giải (description) | [Code] |
| Tài khoản đối ứng | Counterpart Accounts | `counterpart_account` | Tài khoản đối ứng | Lấy từ trường tài khoản đối ứng | Tài khoản đối ứng (counterpart_account) | [Code] |
| Số phát sinh Nợ | Incurred Debit | `debit` / `debit` | Số phát sinh Nợ | Tổng hợp từ trường số phát sinh Nợ | Số phát sinh Nợ (debit) | [Code] |
| Số phát sinh Có | Incurred Credit | `credit` / `credit` | Số phát sinh Có của tài khoản trong kỳ. | Tổng hợp từ trường credit (account.move.line) của các bút toán. | Số phát sinh Có (credit) | [Code] |
| Số dư Nợ | Balance Debit | `balance_debit` | Số dư Nợ của tài khoản. | Tính toán dựa trên số dư cuối kỳ của tài khoản. | Số dư Nợ (balance_debit) | [Code] |
| Số dư Có | Balance Credit | `balance_credit` | Số dư Có của tài khoản. | Tính toán dựa trên số dư cuối kỳ của tài khoản. | Số dư Có (balance_credit) | [Code] |
| Số hiệu Tham chiếu | Reference No. | `ref_indirect` / `ref_name` | Số hiệu Tham chiếu của bút toán. | Lấy từ trường ref_indirect (account.move.line). | Số hiệu Tham chiếu (ref_indirect) | [?] |
| Tài khoản đối ứng gián tiếp | Indirect Counterpart Accounts | `indirect_counterpart` / `indirect_ctp_account_id` | Tài khoản đối ứng gián tiếp của bút toán. | Lấy từ trường indirect_ctp_account_id (account.move.line). | Tài khoản đối ứng gián tiếp (indirect_counterpart) | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Số dư đầu kỳ
Số dư đầu kỳ được tính dựa trên dữ liệu của kỳ kế toán trước đó. Hệ thống xác định ngày kết thúc của kỳ trước bằng cách lấy ngày bắt đầu của kỳ hiện tại trừ đi 1 ngày. Kết quả được lấy từ các bút toán có ngày thuộc phạm vi từ đầu kỳ đến ngày kết thúc của kỳ trước.

Dòng tổng
Hệ thống không có dòng tổng riêng.

Số dư cuối kỳ
Số dư cuối kỳ được tính bằng cách cộng dồn số dư đầu kỳ và các dòng phát sinh trong kỳ. Các dòng phát sinh được lấy từ các bút toán có ngày nằm trong khoảng từ ngày bắt đầu đến ngày kết thúc của kỳ hiện tại.

Quy tắc làm tròn
Số liệu được làm tròn theo quy định của loại tiền tệ tương ứng.

Quy tắc ngày
Hệ thống sử dụng ngày của bút toán để xác định việc phân loại vào các dòng phát sinh trong kỳ.

## 9. Ví dụ
[?] Chưa sinh được ví dụ.

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo kế toán Việt Nam → Sổ chi tiết tài khoản (S38-DN) | Hiển thị đầy đủ tính năng kế toán |

## 12. Hỏi đáp
#### Cột Số phát sinh Nợ lấy từ đâu?
Tổng hợp từ trường số phát sinh Nợ. Nguồn: Số phát sinh Nợ (debit). Xem mục 7.

#### Cột Số phát sinh Có lấy từ đâu?
Tổng hợp từ trường credit (account.move.line) của các bút toán. Nguồn: Số phát sinh Có (credit). Xem mục 7.

#### Cột Số dư Nợ lấy từ đâu?
Tính toán dựa trên số dư cuối kỳ của tài khoản. Nguồn: Số dư Nợ. Xem mục 7.

#### Cột Số dư Có lấy từ đâu?
Tính toán dựa trên số dư cuối kỳ của tài khoản. Nguồn: Số dư Có. Xem mục 7.

#### Cột Ngày, tháng ghi sổ lấy từ đâu?
Lấy từ trường ngày của bút toán (account.move.line.date). Nguồn: Ngày của bút toán. Xem mục 7.

#### Cần lưu ý gì khi dùng báo cáo này (HT-?)?
Giá trị mặc định của ngày được tính một lần khi hệ thống khởi động lại, không phải khi mở màn hình. Đầu năm hoặc đầu tháng dễ chạy báo cáo với ngày của kỳ trước. Xem mục 13.

#### Cần lưu ý gì khi dùng báo cáo này (HT-?)?
Chế độ lấy tất cả bút toán bỏ hẳn điều kiện trạng thái, nên lấy cả bút toán đã hủy. Số phát sinh và số dư bị cộng thừa bút toán đã hủy. Xem mục 13.

#### Vì sao báo cáo thiếu dữ liệu phát sinh trong kỳ?
Người dùng cần kiểm tra lại trường Lọc bút toán vì hệ thống mặc định lọc các bút toán đã ghi sổ (posted).

#### Vì sao báo cáo hiển thị quá nhiều dữ liệu không mong muốn?
Hệ thống mặc định không chọn tài khoản và đối tác cụ thể nên kết quả hiển thị tất cả các tài khoản có phát sinh trong khoảng thời gian đã chọn.

#### Vì sao số dư đầu kỳ không khớp với kỳ trước?
Hệ thống xác định ngày kết thúc của kỳ trước bằng cách lấy ngày bắt đầu của kỳ hiện tại trừ đi 1 ngày để tính toán số dư đầu kỳ.

## 13. Đánh giá hiện trạng
| Mã | Phát hiện | Ảnh hưởng | Mức | Mức tin cậy |
|---|---|---|---|---|
| HT-? | Giá trị mặc định của ngày được tính một lần khi hệ thống khởi động lại, không phải khi mở màn hình | Đầu năm hoặc đầu tháng dễ chạy báo cáo với ngày của kỳ trước | Trung bình | [Code] |
| HT-? | Chế độ lấy tất cả bút toán bỏ hẳn điều kiện trạng thái, nên lấy cả bút toán đã hủy | Số phát sinh và số dư bị cộng thừa bút toán đã hủy | Cao | [Code] |

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
