---
title: Sổ theo dõi chi tiết nguồn vốn kinh doanh (S51-DN)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: S51-DN
report_id: l10n_vn_xb_account_reports_tt200:s51dn_report
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Sổ theo dõi chi tiết nguồn vốn kinh doanh (S51-DN)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo tổng hợp → Sổ theo dõi chi tiết nguồn vốn kinh doanh (S51-DN).
- Ai mở được: Hiển thị đầy đủ tính năng kế toán.
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Sổ theo dõi chi tiết nguồn vốn kinh doanh (S51-DN) được sử dụng để theo dõi và quản lý các biến động của nguồn vốn kinh doanh trong một khoảng thời gian nhất định. Kế toán sử dụng báo cáo này để kiểm soát các khoản đóng góp, thặng dư và các nguồn vốn khác từ các tài khoản thuộc nhóm 411. Dữ liệu của báo cáo được tổng hợp từ các bút toán của các tài khoản có mã bắt đầu bằng 411 và có trạng thái đã ghi sổ.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo tổng hợp → Sổ theo dõi chi tiết nguồn vốn kinh doanh (S51-DN) | Hiển thị đầy đủ tính năng kế toán |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng bảng phân tích. Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc trên màn hình | Bật |
|---|---|
| Khoảng ngày | có |
| Sổ nhật ký | có |
| Mở rộng tất cả | không |
| So sánh kỳ | không |

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ các bút toán thuộc các tài khoản có mã bắt đầu bằng 411 (ví dụ: 4111, 4112).
*   Hệ thống chỉ lấy các bút toán có trạng thái Đã ghi sổ.
*   Dữ liệu được lọc theo Công ty và Nhật ký nếu người dùng chọn trong bộ lọc.
*   Số dư đầu kỳ được tính từ các bút toán có ngày trước ngày bắt đầu chọn trong bộ lọc.
*   Số dư đầu kỳ được phân loại thành ba nhóm dựa trên mã tài khoản:
    *   Đóng góp: Tài khoản có mã bắt đầu bằng 4111.
    *   Thặng dư: Tài khoản có mã bắt đầu bằng 4112.
    *   Khác: Các tài khoản khác thuộc nhóm 411.
*   Các bút toán không thuộc nhóm tài khoản 411 hoặc không ở trạng thái Đã ghi sổ sẽ bị loại bỏ khỏi báo cáo.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu bằng dòng Số dư đầu kỳ. Dữ liệu này được phân loại thành ba nhóm dựa trên mã tài khoản: Đóng góp, Thặng dư và Khác.

Tiếp theo là nhóm Số phát sinh trong kỳ. Các dòng dữ liệu trong nhóm này được sắp xếp theo thứ tự thời gian và nội dung nghiệp vụ.

Dòng Số dư cuối kỳ nằm ở cuối báo cáo, được tính toán bằng cách cộng dồn số dư đầu kỳ và các dòng phát sinh trong kỳ.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Ngày, tháng ghi sổ | Ngày, tháng ghi sổ | `posting_date` | Ngày hệ thống ghi nhận bút toán. | Lấy từ trường Ngày, tháng ghi sổ (posting_date). | Ngày, tháng ghi sổ (posting_date) | [Code] |
| Số hiệu chứng từ | Số hiệu chứng từ | `voucher_number` | Số hiệu của chứng từ kế toán. | Lấy từ trường Số hiệu chứng từ (voucher_number). | Số hiệu chứng từ (voucher_number) | [Code] |
| Ngày, tháng chứng từ | Ngày, tháng chứng từ | `voucher_date` | Ngày lập chứng từ. | Lấy từ ngày trường Ngày, tháng chứng từ (voucher_date). | Ngày, tháng chứng từ (voucher_date) | [Code] |
| Diễn giải | Diễn giải | `description` | Nội dung diễn giải của bút toán. | Lấy từ trường Diễn giải (description). | Diễn giải (description) | [Code] |
| Tài khoản đối ứng | Tài khoản đối ứng | `counterpart_account` | Cho biết tài khoản đối ứng của bút toán. | Lấy từ trường counterpart_account của bút toán. | Tài khoản đối ứng (account.move.line.counterpart_account) | [Code] |
| Nợ (giảm) - Vốn góp | Nợ (giảm) - Vốn góp | `debit_contributed` | Cho biết số phát sinh nợ của loại vốn góp. | Tính tổng số phát sinh nợ trong kỳ cho tài khoản bắt đầu bằng 4111. Lấy từ trường credit của bút toán. | Nợ (giảm) - Vốn góp (account.move.line.credit) | [Code] |
| Nợ (giảm) - Thặng dư | Nợ (giảm) - Thặng dư | `debit_surplus` | Cho biết số phát sinh nợ của loại thặng dư. | Tính tổng số phát sinh nợ trong kỳ cho tài khoản bắt đầu bằng 4111. Lấy từ trường credit của bút toán. | Nợ (giảm) - Thặng dư (account.move.line.credit) | [Code] |
| Nợ (giảm) - Vốn khác | Nợ (giảm) - Vốn khác | `debit_other` | Cho biết số phát sinh nợ của loại vốn khác. | Tính tổng số phát sinh nợ trong kỳ cho tài khoản bắt đầu bằng bạn 4112. Lấy từ trường credit của bút toán. | Nợ (giảm) - Vốn khác (account.move.line.credit) | [Code] |
| Có (tăng) - Vốn góp | Có (tăng) - Vốn góp | `credit_contributed` | [?] | [?] | [?] | [?] |
| Có (tăng) - Thặng dư | Có (tăng) - Thặng dư | `credit_surplus` | [?] | [?] | [?] | [?] |
| Có (tăng) - Vốn khác | Có (tăng) - Vốn khác | `credit_other` | [?] | [?] | [?] | [?] |
| Số dư - Vốn góp | Số dư - Vốn góp | `balance_contributed` | [?] | [?] | [?] | [?] |
| Số dư - Thặng dư vốn | Số dư - Thặng dư vốn | `balance_surplus` | Số dư của loại vốn thặng dư. | Lấy từ số dư đầu kỳ cộng với tổng phát sinh trong kỳ. | Số dư của tài khoản thặng dư vốn (account.move.line.credit - account.move.line.debit) | [?] |
| Số dư - Vốn khác | Số dư - Vốn khác | `balance_other` | Số dư của loại vốn khác. | Lấy từ số dư đầu kỳ mở rộng cho các tài khoản bắt đầu bằng 4112. | Số dư của tài khoản vốn khác (account.move.line.credit - account.move.line.debit) | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Số dư đầu kỳ
Số dư đầu kỳ được tính dựa trên các bút toán có ngày định khoản trước ngày bắt đầu của khoảng thời gian lọc.
- Cách tính: Hệ thống lấy tổng số dư của các tài khoản thuộc nhóm 411 (tài khoản vốn chủ sở hữu) có trạng thái đã ghi sổ. Số dư được tính bằng tổng số tiền bên Có trừ đi tổng số tiền bên Nợ.
- Phân loại: Số dư được phân loại vào ba nhóm dựa trên mã tài khoản:
  - Đóng góp: Tài khoản bắt đầu bằng mã 4111.
  - Thặng dư: Tài khoản bắt đầu bằng mã 4112.
  - Khác: Các tài khoản khác thuộc nhóm 411.
- Quy tắc ngày: Tính cho các bút toán có ngày nhỏ hơn ngày bắt đầu (`date_from`) trong bộ lọc.
- Quy tắc làm tròn: Chưa xác định [?].

Số phát sinh trong kỳ
Báo cáo hiển thị dòng tiêu đề Số phát sinh trong kỳ để nhóm các dòng dữ liệu phát sinh trong khoảng thời gian được chọn.

Số dư cuối kỳ
Chưa xác định [?].

## 9. Ví dụ
[?] Chưa sinh được ví dụ.

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo tổng hợp → Sổ theo dõi chi tiết nguồn vốn kinh doanh (S51-DN) | Hiển thị đầy đủ tính năng kế toán |

## 12. Hỏi đáp
#### Cột Nợ (giảm) - Vốn góp lấy từ đâu?
Tính tổng số phát sinh nợ trong kỳ cho tài khoản bắt đầu bằng 4111. Lấy từ trường credit của bút toán. Nguồn: Nợ (giảm) - Vốn góp. Xem mục 7.

#### Cột Nợ (giảm) - Thặng dư lấy từ đâu?
Tính tổng số phát sinh nợ trong kỳ cho tài khoản bắt đầu bằng 4111. Lấy từ trường credit của bút toán. Nguồn: Nợ (giảm) - Thặng dư. Xem mục 7.

#### Cột Nợ (giảm) - Vốn khác lấy từ đâu?
Tính tổng số phát sinh nợ trong kỳ cho tài khoản bắt đầu bằng bạn 4112. Lấy từ trường credit của bút toán. Nguồn: Nợ (giảm) - Vốn khác. Xem mục 7.

#### Cột Số dư - Thặng dư vốn lấy từ đâu?
Lấy từ số dư đầu kỳ cộng với tổng phát sinh trong kỳ. Nguồn: Số dư của tài khoản thặng dư vốn. Xem mục 7.

#### Cột Số dư - Vốn khác lấy từ đâu?
Lấy từ số dư đầu kỳ mở rộng cho các tài khoản bắt đầu bằng 4112. Nguồn: Số dư của tài khoản vốn khác. Xem mục 7.

#### Cần lưu ý gì khi dùng báo cáo này (HT-KT-246)?
Mã tài khoản 411 được viết cứng trong logic lọc dữ liệu báo cáo Sổ theo dõi chi tiết nguồn vốn kinh doanh. Hệ thống không thể linh hoạt thay đổi tài khoản thuộc nhóm vốn chủ sở hữu khi cấu hình thay đổi. Xem mục 13.

#### Vì sao số dư đầu kỳ khác với tổng số dư hiện tại của tài khoản?
Số dư đầu kỳ được tính dựa trên các bút toán có ngày định khoản trước ngày bắt đầu của khoảng thời gian lọc. Hệ thống lấy tổng số dư của các tài khoản thuộc nhóm 411 có trạng thái đã ghi sổ.

#### Vì sao báo cáo hiển thị dòng Số phát sinh trong kỳ?
Dòng này dùng để nhóm các dòng dữ liệu phát sinh trong khoảng thời gian được chọn.

#### Vì sao số dư đầu kỳ được phân loại thành Đóng góp, Thặng dư và Khác?
Hệ thống phân loại dựa trên mã tài khoản: 4111 cho Đóng góp, 4112 cho Thặng dư và các tài khoản khác thuộc nhóm 411 cho nhóm Khác.

## 13. Đánh giá hiện trạng
| Mã | Phát hiện | Ảnh hưởng | Mức | Mức tin cậy |
|---|---|---|---|---|
| HT-KT-246 | Mã tài khoản 411 được viết cứng trong logic lọc dữ liệu báo cáo Sổ theo dõi chi tiết nguồn vốn kinh doanh. | Hệ thống không thể linh hoạt thay đổi tài khoản thuộc nhóm vốn chủ sở hữu khi cấu hình thay đổi. | Cao | [Code] |

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
