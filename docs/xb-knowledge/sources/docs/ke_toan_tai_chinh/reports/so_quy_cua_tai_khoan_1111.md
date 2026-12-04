---
title: Sổ quỹ của tài khoản 1111
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: l10n_vn_cc1_account_reports:s07dn_cc1_report
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Sổ quỹ của tài khoản 1111

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.
> Phiên bản: hệ thống đang cài 17.0.2.0.18, source đọc được 17.0.2.0.16; số liệu và cảnh báo có thể khác, cần đối chiếu source mới.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo ngân hàng & tiền mặt → Sổ quỹ của tài khoản 1111.
- Ai mở được: Hiển thị đầy đủ tính năng kế toán.
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Sổ quỹ của tài khoản 1111 được sử dụng để theo dõi biến động dòng tiền và số dư của tài khoản tiền mặt. Nhân viên kế toán sử dụng báo cáo này để đối soát số liệu thực tế với sổ sách. Dữ liệu báo cáo được trích xuất từ các chứng từ kế toán liên quan đến tài khoản 1111.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo ngân hàng & tiền mặt → Sổ quỹ của tài khoản 1111 | Hiển thị đầy đủ tính năng kế toán |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng bảng phân tích. Người dùng có thể xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc trên màn hình | Bật |
|---|---|
| Khoảng ngày | có |
| Sổ nhật ký | có |
| Chỉ bút toán đã vào sổ / Bao gồm bút toán chưa vào sổ | không |
| So sánh kỳ | không |
| Mở rộng tất cả | có |

## 5. Dữ liệu nào được đưa vào
Dữ liệu được đưa vào báo cáo bao gồm:
- Dữ liệu được lấy từ các bút toán kế toán.
- Các dòng dữ liệu được lọc theo công ty, khoảng ngày và loại tài khoản.
- Hệ thống kiểm tra điều kiện `use_filter_s07dn_cc1_mode` để xác định chế độ hiển thị.
- Dòng dữ liệu được phân loại và hiển thị dựa trên cấu hình `s07dn_cc1_is_period` để quyết định hiển thị theo kỳ hoặc theo ngày.
- Các dòng không thỏa mãn điều kiện lọc của báo cáo sẽ bị loại bỏ.
- Các dòng dữ liệu cụ thể được lấy từ hàm `_s07dn_cc1_get_period_lines` hoặc `_s07dn_cc1_get_day_lines` tùy thuộc vào cấu hình người dùng [Code].

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Mức tin cậy: [Code]

### Cấu trúc báo cáo và thứ tự sắp xếp

Báo cáo hiển thị các dòng dữ liệu dựa trên cấu hình chế độ xem. Hệ thống xác định loại báo cáo dựa trên tùy chọn lọc để quyết định hiển thị dữ liệu theo kỳ hoặc theo ngày.

Báo cáo được chia thành các nhóm dòng dựa trên cấu hình của `filter_options`:
- Dòng theo kỳ: Hiển thị khi tùy chọn `s07dn_cc1_is_period` được kích hoạt.
- Dòng theo ngày: Hiển thị khi tùy chọn `s07dn_cc1_is_period` không được kích hoạt.

Thứ tự sắp xếp và các dòng tổng được xác định bởi hàm xử lý dòng tùy biến của hệ thống. [?]

> **Lưu ý:** Hệ thống tự động thiết lập `use_filter_s07dn_cc1_mode` thành `True` mỗi khi tải báo cáo để đảm bảo dữ liệu hiển thị đúng với cấu hình hiện tại.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Ngày CT | Doc. Date | `voucher_date` | Ngày lập bút toán | Lấy từ trường Ngày CT (voucher_date) | Ngày lập bút toán (voucher_date) | [Code] |
| Mã CT | Doc. Code | `voucher_code` | Mã định danh của bút toán | Lấy từ trường Mã CT (voucher_code) | Mã định danh của bút toán (voucher_code) | [Code] |
| Số CT | Doc. No. | `voucher_number` | Số của bút toán | Lấy từ trường Số CT (voucher_number) | Số của bút toán (voucher_number) | [Code] |
| Mã khách | Partner Code | `partner_code` | Mã của khách hàng | Lấy từ trường Mã khách (partner_code) | Mã của khách hàng (partner_code) | [Code] |
| Tên khách hàng | Customer Name | `partner_name` | Tên của khách hàng liên quan đến bút toán. | Lấy từ trường Tên khách hàng (partner_name). | Tên khách hàng (partner_name) | [Code] |
| Diễn giải | Description | `description` | Nội dung diễn giải của bút toán. | Lấy từ trường Diễn giải (description). | Diễn giải (description) | [Code] |
| Phát sinh nợ | Debit | `debit` | Số tiền phát sinh bên Nợ của bút toán. | Lấy từ trường Phát sinh nợ (debit). | Phát sinh nợ (debit) | [Code] |
| Phát sinh có | Credit | `credit` | Số tiền phát sinh bên Có của bút toán. | Lấy từ trường Phát sinh có (credit). | Phát sinh có (credit) | [Code] |
| Số dư | Balance | `balance` | Số dư của tài khoản 1111 tại thời điểm báo cáo. | Lấy từ trường balance (account.move.line.balance). | Số dư (balance) | [Code] |
| Vụ việc | Incident | `incident` | Nội dung vụ việc liên quan đến tài khoản 1111. | Lấy từ trường incident (account.move.line.incident). | Vụ việc (incident) | [Code] |
| Mã CT | Doc. Code | `project_code` | Mục mã công trình/dự án liên quan đến tài khoản 1111. | Lấy từ trường project_code (account.move.line.project_code). | Mã CT (project_code) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Mức tin cậy: [Code]

### Dòng tổng, số dư đầu kỳ và cuối kỳ

Số dư đầu kỳ
Số dư đầu kỳ được tính dựa trên dữ liệu của kỳ trước đó.
Công thức: Tổng các dòng phát sinh trong kỳ trước cộng với số dư đầu kỳ của kỳ trước.
Quy tắc ngày: Tính đến ngày cuối cùng của kỳ trước.
Quy tắc làm tròn: Chưa xác định [?].

Số dư cuối kỳ
Số dư cuối kỳ được tính dựa trên dữ liệu của kỳ hiện tại.
Công thức: Số dư đầu kỳ cộng với tổng các dòng phát sinh trong kỳ.
Quy tắc ngày: Tính đến ngày cuối cùng của kỳ hiện tại.
Quy tắc làm tròn: Chưa xác định [?].

Dòng tổng
Không có dòng tổng riêng.

## 9. Ví dụ
[?] Chưa sinh được ví dụ.

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo ngân hàng & tiền mặt → Sổ quỹ của tài khoản 1111 | Hiển thị đầy đủ tính năng kế toán |

## 12. Hỏi đáp
#### Cột Phát sinh nợ lấy từ đâu?
Lấy từ trường Phát sinh nợ (debit). Nguồn: Phát sinh nợ (debit). Xem mục 7.

#### Cột Phát sinh có lấy từ đâu?
Lấy từ trường Phát sinh có (credit). Nguồn: Phát sinh có (credit). Xem mục 7.

#### Cột Số dư lấy từ đâu?
Lấy từ trường balance (account.move.line.balance). Nguồn: Số dư (balance). Xem mục 7.

#### Cột Ngày CT lấy từ đâu?
Lấy từ trường Ngày CT (voucher_date). Nguồn: Ngày lập bút toán. Xem mục 7.

#### Cột Mã CT lấy từ đâu?
Lấy từ trường Mã CT (voucher_code). Nguồn: Mã định danh của bút toán. Xem mục 7.

#### Cần lưu ý gì khi dùng báo cáo này (HT-KT-239)?
Hệ thống sử dụng quyền sudo để lấy cấu hình kế toán từ hệ thống, có thể gây rủi ro bảo mật nếu dữ liệu cấu hình không được phân quyền chặt chẽ. [?]. Xem mục 13.

#### Cần lưu ý gì khi dùng báo cáo này (HT-KT-240)?
Mã tài khoản 1111 được viết cứng trong điều kiện tìm kiếm tài khoản. Hệ thống không thể hiển thị báo cáo cho các tài khoản khác hoặc khi cấu hình thay đổi. Xem mục 13.

#### Vì sao số dư đầu kỳ khác với số dư cuối kỳ của kỳ trước?
Số dư đầu kỳ được tính dựa trên dữ liệu của kỳ trước đó. Công thức tính là tổng các dòng phát sinh trong kỳ trước cộng với số dư đầu kỳ của kỳ trước.

#### Vì sao báo cáo Sổ quỹ của tài khoản 1111 có dòng tổng?
Báo cáo không có dòng tổng riêng.

#### Vì sao báo cáo thiếu dòng khi chọn lọc theo ngày?
Báo cáo sử dụng bộ lọc Khoảng ngày và Sổ nhật ký. Các dòng phát sinh trong kỳ được tính đến ngày cuối cùng của kỳ.

## 13. Đánh giá hiện trạng
| Mã | Phát hiện | Ảnh hưởng | Mức | Mức tin cậy |
|---|---|---|---|---|
| HT-KT-239 | Hệ thống sử dụng quyền sudo để lấy cấu hình kế toán từ hệ thống, có thể gây rủi ro bảo mật nếu dữ liệu cấu hình không được phân quyền chặt chẽ. | [?] | Thấp | [Code] |
| HT-KT-240 | Mã tài khoản 1111 được viết cứng trong điều kiện tìm kiếm tài khoản. | Hệ thống không thể hiển thị báo cáo cho các tài khoản khác hoặc khi cấu hình thay đổi. | Cao | [Code] |

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
