---
title: Sổ nhật ký mua hàng (S03a3-DN)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: S03a3-DN
report_id: l10n_vn_xb_account_reports_tt200:s03a3dn_report
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Sổ nhật ký mua hàng (S03a3-DN)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo mua hàng → Sổ nhật ký mua hàng (S03a3-DN).
- Ai mở được: Hiển thị đầy đủ tính năng kế toán.
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Sổ nhật ký mua hàng (S03a3-DN) được sử dụng để theo dõi và tổng hợp các nghiệp vụ mua hàng phát sinh trong kỳ. Kế toán sử dụng báo cáo này để kiểm tra chi tiết các khoản nợ phải trả người bán và đối chiếu với chứng từ gốc. Báo cáo lấy dữ liệu từ các bút toán thuộc tài khoản thuộc nhóm Phải trả người bán (mã tài khoản bắt đầu bằng 331) có số dư bên Có.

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
*   Dữ liệu được lọc theo khoảng ngày từ ngày bắt đầu đến ngày kết thúc dựa trên bộ lọc thời gian của báo cáo.
*   Báo cáo lấy thông tin từ các bút toán có liên quan đến chứng từ kế toán, bao gồm thông tin về ngày ghi sổ, số tiền bên Nợ, số tiền bên Có, diễn giải, tài khoản kế toán, mã chứng từ, trạng thái chứng từ, mã sổ nhật ký, tên tài khoản và tên đối tác.
*   Hệ thống lấy tất cả các dòng bên Nợ (Debit) trong cùng một chứng từ để hiển thị cho mỗi dòng phát sinh của báo cáo.
*   Dữ liệu được sắp xếp theo ngày ghi sổ và mã chứng từ.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu bằng phần tiêu đề và các thông tin lọc dữ liệu. Nội dung báo cáo được chia thành các dòng chi tiết dựa trên các bút toán phát sinh trong kỳ.

Báo cáo sắp xếp theo thứ tự thời gian của ngày hạch toán (`date`), sau đó là mã số chứng từ (`move_id`).

Dòng tổng nằm ở cuối báo cáo. [?]

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Ngày tháng ghi sổ | Posting Date | `date` | Ngày tháng ghi sổ | Lấy từ trường ngày của bút toán (account.move.line.date). | Ngày của bút toán (account.move.line.date) | [Code] |
| Chứng từ - Số hiệu | Invoice / Voucher No. | `origin_no` | Số hiệu của chứng từ | Lấy từ trường tham chiếu của bút toán (account.move.ref). | Số tham chiếu của bút toán (account.move.ref) | [Code] |
| Chứng từ - Ngày tháng | Invoice / Voucher Date | `origin_date` | Ngày của chứng từ | Lấy từ trường ngày của bút toán (account.move.date). | Ngày của bút toán (account.move.date) | [Code] |
| Diễn giải | Description | `description` | Diễn giải của bút toán | Lấy từ trường tên của bút toán (account.move.line.name). | Tên của bút toán (account.move.line.name) | [Code] |
| Hàng hóa | Goods | `goods` | [?] | Lấy từ trường nợ của bút toán (account.move.line.debit). | Số tiền nợ của bút toán (account.move.line.debit) | [Code] |
| Nguyên vật liệu | Raw Materials | `materials` | [?] | [?] | [?] | [?] |
| TK khác - Số hiệu | Other Accounts - Code | `other_account_code` | [?] | [?] | [?] | [?] |
| TK khác - Số tiền | Other Accounts - Amount | `other_account_amount` | [?] | [?] | [?] | [?] |
| Phải trả người bán (ghi có) | Accounts Payable (Credit) | `credit` | [?] | [?] | [?] | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Số dư đầu kỳ
Số dư đầu kỳ được tính dựa trên các bút toán có tài khoản thuộc nhóm Phải trả người bán (mã tài khoản bắt đầu bằng 331) và có số dư bên Có (Credit > 0).
*   Công thức: Tổng các dòng có số dư của tài khoản Phải trả người bán tính đến trước ngày bắt đầu của khoảng thời gian lọc.
*   Quy tắc ngày: Sử dụng ngày bắt đầu của khoảng thời gian lọc (`date_from`).
*   Quy tắc làm tròn: Chưa xác định [?].

Số dư cuối kỳ
Số dư cuối kỳ được tính dựa trên các bút toán có tài khoản thuộc nhóm Phải trả người bán (mã tài khoản bắt đầu bằng 331) và có số dư bên Có (Credit > 0).
*   Công thức: Tổng các dòng có số dư của tài khoản Phải trả người bán tính đến ngày kết thúc của khoảng thời gian lọc.
*   Quy tắc ngày: Sử dụng ngày kết thúc của khoảng thời gian lọc (`date_to`).
*   Quy tắc làm tròn: Chưa xác định [?].

Dòng tổng
Không có dòng tổng riêng.

## 9. Ví dụ
| Ngày tháng ghi sổ | Chứng từ - Số hiệu | Chứng từ - Ngày tháng | Diễn giải | Hàng hóa |
|---|---|---|---|---|
| 01/01/2024 | INV/001 | 01/01/2024 | Mua nguyên liệu A | 1.000.000 |
| 02/01/2024 | INV/002 | 02/01/2024 | Mua thiết bị B | 2.000.000 |
| 03/01/2024 | INV/003 | 03/01/2024 | Mua linh kiện C | 500.000 |

Kiểm tra phép tính:
1.000.000 + 2.000.000 + 500.000 = 3.500.000

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo mua hàng → Sổ nhật ký mua hàng (S03a3-DN) | Hiển thị đầy đủ tính năng kế toán |

## 12. Hỏi đáp
#### Cột Hàng hóa lấy từ đâu?
Lấy từ trường nợ của bút toán (account.move.line.debit). Nguồn: Số tiền nợ của bút toán. Xem mục 7.

#### Cột Ngày tháng ghi sổ lấy từ đâu?
Lấy từ trường ngày của bút toán (account.move.line.date). Nguồn: Ngày của bút toán. Xem mục 7.

#### Cột Chứng từ - Số hiệu lấy từ đâu?
Lấy từ trường tham chiếu của bút toán (account.move.ref). Nguồn: Số tham chiếu của bút toán. Xem mục 7.

#### Cột Chứng từ - Ngày tháng lấy từ đâu?
Lấy từ trường ngày của bút toán (account.move.date). Nguồn: Ngày của bút toán. Xem mục 7.

#### Cột Diễn giải lấy từ đâu?
Lấy từ trường tên của bút toán (account.move.line.name). Nguồn: Tên của bút toán. Xem mục 7.

#### Cần lưu ý gì khi dùng báo cáo này (HT-KT-245)?
Mã tài khoản 331 được viết cứng trong mã nguồn của báo cáo Sổ nhật ký mua hàng. Hệ thống không thể linh hoạt thay đổi tài khoản kế toán khi cấu hình thay đổi hoặc khi sử dụng cho các công ty có quy ước tài khoản khác nhau. Xem mục 13.

#### Vì sao số dư đầu kỳ khác số dư cuối kỳ?
Số dư đầu kỳ được tính dựa trên các bút toán thuộc nhóm Phải trả người bán có số dư bên Có tính đến trước ngày bắt đầu của khoảng thời gian lọc. Số dư cuối kỳ được tính dựa trên các bút toán thuộc nhất định thuộc nhóm Phải trả người bán có số dư bên Có tính đến ngày kết thúc của khoảng diễn lọc.

#### Vì sao báo cáo thiếu dòng?
Báo cáo không có dòng tổng riêng. Các dòng được hiển thị dựa trên bộ lọc Khoảng ngày và Sổ nhật ký.

## 13. Đánh giá hiện trạng
| Mã | Phát hiện | Ảnh hưởng | Mức | Mức tin cậy |
|---|---|---|---|---|
| HT-KT-245 | Mã tài khoản 331 được viết cứng trong mã nguồn của báo cáo Sổ nhật ký mua hàng. | Hệ thống không thể linh hoạt thay đổi tài khoản kế toán khi cấu hình thay đổi hoặc khi sử dụng cho các công ty có quy ước tài khoản khác nhau. | Cao | [Code] |

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
