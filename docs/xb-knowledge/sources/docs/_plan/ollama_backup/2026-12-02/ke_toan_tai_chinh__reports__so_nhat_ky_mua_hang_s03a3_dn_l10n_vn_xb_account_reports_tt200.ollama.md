---
title: Sổ nhật ký mua hàng (S03a3-DN)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: S03a3-DN
report_id: l10n_vn_xb_account_reports_tt200:s03a3dn_report
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Sổ nhật ký mua hàng (S03a3-DN)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo mua hàng → Sổ nhật ký mua hàng (S03a3-DN).
- Ai mở được: Hiển thị đầy đủ tính năng kế toán.
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Sổ nhật ký mua hàng (S03a3-DN) được sử dụng để theo dõi và tổng hợp các nghiệp vụ mua hàng phát sinh trong kỳ. Báo cáo này dành cho kế toán viên để kiểm soát các khoản phải trả và biến động hàng hóa. Dữ liệu được trích xuất từ các bút toán thuộc tài khoản phải trả người bán (đầu 331) trong các chứng từ kế toán.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo mua hàng → Sổ nhật ký mua hàng (S03a3-DN) | Hiển thị đầy đủ tính năng kế toán |

## 3. Các cách xem và khác biệt
Báo cáo mở dưới dạng màn hình báo cáo. Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc trên màn hình | Bật |
|---|---|
| Khoảng ngày | có |
| Sổ nhật ký | có |
| Mở rộng tất cả | không |
| So sánh kỳ | không |

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ các bút toán kế toán thuộc loại tài khoản Phải trả người bán (mã tài khoản bắt đầu bằng 331) và có loại tài khoản là nợ phải trả.
*   Hệ thống lọc các bút toán thuộc công ty hiện tại và có số dư bên Có (Credit) lớn hơn 0.
*   Dữ liệu được lọc theo khoảng ngày từ ngày bắt đầu đến ngày kết thúc trong bộ lọc báo cáo.
*   Các dòng dữ liệu được lấy từ các chứng từ có liên quan đến các tài khoản Phải trả người bán này.
*   Hệ thống lấy đầy đủ các dòng bên Nợ (Debit) trong cùng một chứng từ của các dòng thỏa mãn điều kiện trên.
*   Dữ liệu bao gồm thông tin về ngày định khoản, số tiền bên Nợ, số tiền bên Có, diễn giải, tài khoản kế toán, chứng từ gốc, tên chứng từ, trạng thái, mã sổ nhật ký, mã tài khoản đối ứng, tên tài khoản đối ứng và tên đối tác.
*   Các dòng không thuộc công ty hiện tại hoặc không thuộc loại tài khoản Phải trả người bán sẽ bị loại bỏ khỏi báo cáo.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu bằng các thông tin định danh và bộ lọc thời gian. Nội dung báo cáo được chia thành các nhóm dòng dữ liệu dựa trên các bút toán phát sinh trong kỳ.

Thứ tự sắp xếp mặc định của báo cáo là theo Ngày định khoản và Mã chứng từ.

Dòng tổng nằm ở cuối báo cáo.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Ngày tháng ghi sổ | Posting Date | `date` | Ngày ghi sổ của bút toán. | Lấy từ trường date của bút toán. | Ngày của bút toán (account.move.line.date) | [Code] |
| Chứng từ - Số hiệu | Invoice / Voucher No. | `origin_no` | Số hiệu của chứng từ. | Lấy từ trường ref của chứng từ. | Số hiệu của chứng từ (account.move.ref) | [Code] |
| Chứng từ - Ngày tháng | Invoice / Voucher Date | `origin_date` | Ngày của chứng từ. | Lấy từ trường date của chứng từ. | Ngày của chứng từ (account.move.date) | [Code] |
| Diễn giải | Description | `description` | Nội dung diễn giải của bút toán. | Lấy từ trường name của bút toán. | Diễn giải của bút toán (account.move.line.name) | [Code] |
| Hàng hóa | Goods | `goods` | Giá trị hàng hóa trong chứng từ. | Lấy từ trường goods. | Giá trị hàng hóa (goods) | [Code] |
| Nguyên vật liệu | Raw Materials | `materials` | Giá trị nguyên vật liệu trong chứng từ. | Lấy từ trường materials. | Giá trị nguyên vật liệu (materials) | [Code] |
| TK khác - Số hiệu | Other Accounts - Code | `other_account_code` | Số hiệu tài khoản khác. | Lấy từ trường other_account_code. | Số hiệu tài khoản khác (other_account_code) | [Code] |
| TK khác - Số tiền | Other Accounts - Amount | `other_account_amount` | Số tiền của tài khoản khác. | Lấy từ trường other_account_amount. | Số tiền của tài khoản khác (other_account_amount) | [Code] |
| Phải trả người bán (ghi có) | Accounts Payable (Credit) | `credit` | Số dư ghi có của các tài khoản thuộc loại Phải trả người bán. | Lấy giá trị credit của dòng bút toán từ các tài khoản có mã bắt đầu bằng 331 và thuộc loại liability_payable. | Số dư ghi có của dòng bút toán (account.move.line.credit) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Số dư đầu kỳ
Không có dòng tổng riêng.

Số dư cuối kỳ
Không có dòng tổng riêng.

Dòng tổng
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo Sổ nhật ký mua hàng (S03a3-DN) hiển thị chi tiết các bút toán phát sinh liên quan đến việc mua hàng. Hệ thống tổng hợp dữ liệu từ các bút toán, cho phép theo dõi số dư và các tài khoản liên quan như Phải trả người bán.

#### Cách xem báo cáo
Truy cập theo đường dẫn: Kế toán → Báo cáo → Báo cáo mua hàng → Sổ nhật ký mua hàng (S03a3-DN).

#### Các bộ lọc và ảnh hưởng
Báo cáo hỗ trợ các bộ lọc sau:
*   Khoảng ngày: Lọc các dòng phát sinh trong khoảng thời gian được chọn.
*   Khoảng tài khoản: Lọc các dòng thuộc các tài khoản trong danh sách được chọn.
*   Khoảng loại tài khoản: Lọc các dòng thuộc các loại tài khoản được chọn.
*   Khoảng loại bút toán: Lọc các dòng thuộc các loại bút toán được chọn.

Các bộ lọc này ảnh hưởng đến:
*   Đầu kỳ: Không thay đổi.
*   Dòng phát sinh: Chỉ hiển thị các dòng thỏa mãn điều kiện lọc.
*   Dòng tổng: Tổng hợp dựa trên các dòng phát sinh thỏa mãn điều kiện lọc.
*   Cuối kỳ: Không thay đổi.
*   Cột hiển thị: Không thay đổi.

#### Bảng cột


#### So sánh các cách xuất báo cáo
*   Xem trực tiếp trên màn hình: Hiển thị đầy đủ các cột và dòng dữ liệu theo cấu hình hiện tại.
*   In PDF: Giữ nguyên các cột và điều kiện kiểm tra như trên màn hình. Định dạng số âm và các ký hiệu tiền tệ tuân theo cấu hình hệ thống.
*   Xuất Excel: Các cột và điều kiện kiểm tra tương tự như trên màn hình và PDF. Định dạng số trong Excel được giữ nguyên giá trị số để thuận tiện cho việc tính toán.

#### Ví dụ
Ví dụ số liệu minh họa cho báo cáo:

| Ngày tháng ghi sổ | Chứng từ - Số hiệu | Chứng từ - Ngày tháng | Diễn giải | Hàng hóa | Nguyên vật liệu | TK khác - Số hiệu | TK khác - Số tiền | Phải trả người bán (ghi có) |
|---|---|---|---|---|---|---|---|---|
| 01/01/2024 | INV/001 | 01/01/2024 | Mua hàng tháng 1 | 1000 | 500 | 111 | 1500 | 1500 |
| 02/01/2024 | INV/002 | 02/01/2024 | Mua nguyên liệu | 0 | 2000 | 111 | 2000 | 2000 |
| 03/01/2024 | INV/003 | 03/01/2024 | Mua hàng hỗn hợp | 500 | 500 | 111 | 1000 | 1000 |

Kiểm tra phép tính: 1000 (Hàng hóa) + 500 (Nguyên vật liệu) = 1500 (Phải trả người bán (ghi có)).

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo mua hàng → Sổ nhật ký mua hàng (S03a3-DN) | Hiển thị đầy đủ tính năng kế toán |

## 12. Hỏi đáp
#### Cột Hàng hóa lấy từ đâu?
Lấy từ trường goods. Nguồn: Giá trị hàng hóa (goods). Xem mục 7.

#### Cột Nguyên vật liệu lấy từ đâu?
Lấy từ trường materials. Nguồn: Giá trị nguyên vật liệu (materials). Xem mục 7.

#### Cột TK khác - Số tiền lấy từ đâu?
Lấy từ trường other_account_amount. Nguồn: Số tiền của tài khoản khác. Xem mục 7.

#### Cột Phải trả người bán (ghi có) lấy từ đâu?
Lấy giá trị credit của dòng bút toán từ các tài khoản có mã bắt đầu bằng 331 và thuộc loại liability_payable. Nguồn: Số dư ghi có của dòng bút toán. Xem mục 7.

#### Cột Ngày tháng ghi sổ lấy từ đâu?
Lấy từ trường date của bút toán. Nguồn: Ngày của bút toán. Xem mục 7.

#### Cần lưu ý gì khi dùng báo cáo này (HT-KT-245)?
Mã tài khoản 331 được viết cứng trong mã nguồn của báo cáo Sổ nhật ký mua hàng. Hệ thống không thể linh hoạt thay đổi tài khoản kế toán khi cấu hình thay đổi hoặc khi sử dụng cho các công ty có quy định khác nhau. Xem mục 13.

#### Vì sao báo cáo thiếu dòng tổng?
Báo cáo không có dòng tổng riêng cho Số dư đầu kỳ, Số dư cuối kỳ và Dòng tổng.

#### Vì sao báo cáo không hiển thị các dòng tổng?
Do cấu hình bộ lọc trên màn hình là tắt cho mục Mở rộng tất cả và So sánh kỳ.

## 13. Đánh giá hiện trạng
| Mã | Phát hiện | Ảnh hưởng | Mức | Mức tin cậy |
|---|---|---|---|---|
| HT-KT-245 | Mã tài khoản 331 được viết cứng trong mã nguồn của báo cáo Sổ nhật ký mua hàng | Hệ thống không thể linh hoạt thay đổi tài khoản kế toán khi cấu hình thay đổi hoặc khi sử dụng cho các công ty có quy định khác nhau | Cao | [Code] |

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
