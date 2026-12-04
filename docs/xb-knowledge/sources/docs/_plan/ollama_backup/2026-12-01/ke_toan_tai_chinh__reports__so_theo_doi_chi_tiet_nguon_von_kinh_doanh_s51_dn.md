---
title: Sổ theo dõi chi tiết nguồn vốn kinh doanh (S51-DN)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: S51-DN
report_id: l10n_vn_xb_account_reports_tt200:s51dn_report
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Sổ theo dõi chi tiết nguồn vốn kinh doanh (S51-DN)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo tổng hợp → Sổ theo dõi chi tiết nguồn vốn kinh doanh (S51-DN).
- Ai mở được: Hiển thị đầy đủ tính năng kế toán.
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Sổ theo dõi chi tiết nguồn vốn kinh doanh (S51-DN) dùng để theo dõi và quản lý biến động của các nguồn vốn kinh doanh trong một khoảng thời gian nhất định. Nhân viên kế toán sử dụng báo cáo này để kiểm soát số dư và các nghiệp vụ phát sinh liên quan đến vốn góp, lợi nhuận và các nguồn vốn khác. Dữ liệu báo cáo được tổng hợp từ các bút toán thuộc các tài khoản thuộc nhóm 411 (vốn chủ sở hữu).

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo tổng hợp → Sổ theo dõi chi tiết nguồn vốn kinh doanh (S51-DN) | Hiển thị đầy đủ tính năng kế toán |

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
*   Dữ liệu được lấy từ các bút toán thuộc các tài khoản có mã bắt đầu bằng "411" (ví dụ: 4111, 4112).
*   Hệ thống chỉ chọn các bút toán có trạng thái đã ghi sổ.
*   Dữ liệu được lọc theo công ty và nhật ký nếu người dùng chọn trong bộ lọc.
*   Các bút toán được phân loại thành ba nhóm dựa trên mã tài khoản:
    *   Đóng góp: mã bắt đầu bằng "4111".
    *   Thặng dư: mã bắt đầu bằng "4112".
    *   Khác: các mã còn lại thuộc nhóm 411.
*   Số dư đầu kỳ được tính bằng cách lấy tổng số dư (Số tiền ghi Có - Số tiền ghi Nợ) của các bút toán có ngày trước ngày bắt đầu chọn.
*   Dữ liệu được lọc theo khoảng ngày và các điều kiện chọn lọc khác từ bộ lọc của báo cáo.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu bằng dòng Số dư đầu kỳ.

Báo cáo được chia thành các nhóm nội dung sau:
*   Số dư đầu kỳ: Hiển thị số dư của các loại vốn dựa trên tài khoản kế toán thuộc nhóm 411.
*   Số phát sinh trong kỳ: Nhóm các dòng dữ liệu phát sinh trong khoảng thời gian được chọn.

Thứ tự sắp xếp các dòng dữ liệu được quy định như sau:
1.  Dòng Số dư đầu kỳ (được tính toán từ các bút toán có ngày trước ngày bắt đầu của kỳ báo cáo).
2.  Dòng tiêu đề Số phát sinh trong kỳ.
3.  Các dòng chi tiết phát sinh trong kỳ.

Dòng tổng Số phát sinh trong kỳ nằm sau dòng tiêu đề Số phát sinh trong kỳ và trước các dòng chi tiết phát sinh (chưa xác định [?]).

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Ngày, tháng ghi sổ | Ngày, tháng ghi sổ | `posting_date` | [?] | [?] | [?] | [?] |
| Số hiệu chứng từ | Số hiệu chứng từ | `voucher_number` | [?] | [?] | [?] | [?] |
| Ngày, tháng chứng từ | Ngày, tháng chứng từ | `voucher_date` | [?] | [?] | [?] | [?] |
| Diễn giải | Diễn giải | `description` | [?] | [?] | [?] | [?] |
| Tài khoản đối ứng | Tài khoản đối ứng | `counterpart_account` | [?] | [?] | [?] | [?] |
| Nợ (giảm) - Vốn góp | Nợ (giảm) - Vốn góp | `debit_contributed` | Số tiền nợ của loại vốn góp. | Lấy giá trị credit trừ đi giá trị debit của các bút toán có mã tài khoản bắt đầu bằng 4111. | Số dư của loại vốn góp (account.move.line.credit) - (account.move.line.debit) | [Code] |
| Nợ (giảm) - Thặng dư | Nợ (giảm) - Thặng dư | `debit_surplus` | Số tiền nợ của loại thặng dư. | Lấy giá trị credit trừ đi giá trị debit của các bút toán có mã tài khoản bắt đầu bằng 4112. | Số dư của loại thặng dư (account.move.line.credit) - (account.move.line.debit) | [Code] |
| Nợ (giảm) - Vốn khác | Nợ (giảm) - Vốn khác | `debit_other` | Số tiền nợ của loại vốn khác. | Lập tổng các bút toán có mã tài khoản không bắt đầu bằng 4111 hoặc 4112. | Số dư của loại vốn khác (account.move.line.credit) - (account.move.line.debit) | [Code] |
| Có (tăng) - Vốn góp | Có (tăng) - Vốn góp | `credit_contributed` | [?] | Lấy giá trị credit trừ đi giá trị debit của các bút toán có mã tài khoản bắt đầu bằng 4111. | Số dư của loại vốn góp (account.move.line.credit) - (account.move.line.debit) | [Code] |
| Có (tăng) - Thặng dư | Có (tăng) - Thặng dư | `credit_surplus` | Số tiền có của loại thặng dư. | Lấy giá trị credit tính cho các bút toán có mã tài khoản bắt đầu bằng 4112. | Số dư của loại thặng dư (account.move.line.credit) - (account.move.line.debit) | [Code] |
| Có (tăng) - Vốn khác | Có (tăng) - Vốn khác | `credit_other` | Số tiền phát sinh tăng vốn khác trong kỳ. | Lấy giá trị credit của bút toán trong kỳ. | Số tiền phát sinh (account.move.line.credit) | [Code] |
| Số dư - Vốn góp | Số dư - Vốn góp | `balance_contributed` | Số dư vốn góp tại thời điểm bắt đầu kỳ báo cáo. | Tổng hợp từ các bút toán có ngày trước ngày bắt đầu kỳ báo cáo. | Số dư đầu kỳ (account.move.line.credit - account.move.line.debit) | [Code] |
| Số dư - Thặng dư vốn | Số dư - Thặng dư vốn | `balance_surplus` | Số dư thặng dư vốn tại thời điểm bắt đầu kỳ báo cáo. | Tổng hợp từ các bút toán có ngày trước ngày bắt đầu ký báo cáo. | Số dư đầu kỳ (account.move.line.credit - account.move.line.debit) | [Code] |
| Số dư - Vốn khác | Số dư - Vốn khác | `balance_other` | Số dư vốn khác tại thời điểm đầu kỳ báo cáo. | Tổng hợp từ các bút soát toán có ngày trước ngày bắt đầu kỳ báo cáo. | Số dư đầu kỳ (account.move.line.credit - amount) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Số dư đầu kỳ được tính dựa trên các bút toán có ngày trước ngày bắt đầu (`date_from`) trong khoảng thời gian lọc. Hệ thống lọc các tài khoản thuộc nhóm vốn chủ sở hữu (mã tài khoản bắt đầu bằng `411`) có trạng thái đã ghi sổ.

Công thức tính số dư đầu kỳ cho từng loại:
- Số dư đầu kỳ (Đóng góp): Tổng (Số dư Có - Số dư Nợ) của các bút toán thuộc loại đóng góp (mã tài khoản bắt đầu bằng `4111`) trước ngày `date_from`.
- Số dư đầu kỳ (Thặng dư): Tổng (Số dư Có - Số dư Nợ) của các bút toán thuộc loại thặng dư (mã tài khoản bắt đầu bằng `4112`) trước ngày `date_from`.
- Số dư đầu kỳ (Khác): Tổng (Số dư Có - Số dư Nợ) của các bút toán thuộc loại khác (mã tài khoản không bắt đầu bằng `4111` và `4112`) trước ngày `date_from`.

Hệ thống hiển thị dòng Số phát sinh trong kỳ để phân tách phần dữ liệu phát sinh trong khoảng thời gian chọn.

Số dư cuối kỳ chưa xác định [?].

Quy tắc ngày:
- Ngày bắt đầu và ngày kết thúc được lấy từ bộ lọc thời gian của báo cáo.
- Các bút toán được tính vào số dư đầu kỳ nếu có ngày nhỏ hơn ngày bắt đầu.

Quy tắc làm tròn:
- Chưa xác định [?].

## 9. Ví dụ
Số liệu minh họa. Điều kiện: không có điều kiện lọc. Tài khoản 1111.

| Ngày | Số hiệu | Diễn giải | TK đối ứng | PS Nợ | PS Có | Số dư Nợ | Số dư Có |
|---|---|---|---|---|---|---|---|
| - | - | Số dư đầu kỳ | - | - | - | - | - |
| 01/01 | PT001 | Thu nhập từ bán hàng | 1111 | 100.000.000 | - | 100.000.000 | - |
| 01/01 | - | Chuyển khoản thanh toán | 1111 | 100.000.000 | - | 200.000.000 | - |
| 01/01 | PT001 | Thu nhập từ bán đóng gói | 1111 | - | - | 200.000.000 | - |
| - | - | Cộng số phát sinh | - | 200.000.000 | - | - | - |
| - | - | Số dư cuối kỳ | - | - | - | 200.000.000 | - |

Kiểm tra: - + 200.000.000 - - = 200.000.000.

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo tổng hợp → Sổ theo dõi chi tiết nguồn vốn kinh doanh (S51-DN) | Hiển thị đầy đủ tính năng kế toán |

## 12. Hỏi đáp
#### Cột Nợ (giảm) - Vốn góp lấy từ đâu?
Lấy giá trị credit trừ đi giá trị debit của các bút toán có mã tài khoản bắt đầu bằng 4111. Nguồn: Số dư của loại vốn góp -. Xem mục 7.

#### Cột Nợ (giảm) - Thặng dư lấy từ đâu?
Lấy giá trị credit trừ đi giá trị debit của các bút toán có mã tài khoản bắt đầu bằng 4112. Nguồn: Số dư của loại thặng dư -. Xem mục 7.

#### Cột Nợ (giảm) - Vốn khác lấy từ đâu?
Lập tổng các bút toán có mã tài khoản không bắt đầu bằng 4111 hoặc 4112. Nguồn: Số dư của loại vốn khác -. Xem mục 7.

#### Cột Có (tăng) - Vốn góp lấy từ đâu?
Lấy giá trị credit trừ đi giá trị debit của các bút toán có mã tài khoản bắt đầu bằng 4111. Nguồn: Số dư của loại vốn góp -. Xem mục 7.

#### Cột Có (tăng) - Thặng dư lấy từ đâu?
Lấy giá trị credit tính cho các bút toán có mã tài khoản bắt đầu bằng 4112. Nguồn: Số dư của loại thặng dư -. Xem mục 7.

#### Cần lưu ý gì khi dùng báo cáo này (HT-KT-246)?
Mã tài khoản 411 được viết cứng trong logic lọc dữ liệu báo cáo Sổ theo dõi chi tiết nguồn vốn kinh doanh. Hệ thống không thể linh hoạt thay đổi tài khoản thuộc nhóm vốn chủ sở hữu khi cấu hình thay đổi. Xem mục 13.

#### Vì sao số dư đầu kỳ (Đóng góp) khác số dư đầu kỳ (Thặng dư)?
Do hệ thống tính toán dựa trên mã tài khoản bắt đầu bằng 4111 cho loại Đóng góp và 4112 cho loại Thặng dư.

#### Vì sao báo cáo hiển thị dòng Số phát sinh trong kỳ?
Hệ thống hiển thị dòng này để phân tách dữ liệu phát sinh trong khoảng thời gian chọn.

#### Vì sao số dư đầu kỳ (Khác) khác số dư đầu kỳ (Đóng góp)?
Hập nhất dựa trên mã tài khoản không bắt đầu bằng 4111 và 4112.

#### Vì sao báo cáo thiếu dòng Số dư cuối kỳ?
Số dư cuối kỳ chưa xác định [?].

## 13. Đánh giá hiện trạng
| Mã | Phát hiện | Ảnh hưởng | Mức | Mức tin cậy |
|---|---|---|---|---|
| HT-KT-246 | Mã tài khoản 411 được viết cứng trong logic lọc dữ liệu báo cáo Sổ theo dõi chi tiết nguồn vốn kinh doanh. | Hệ thống không thể linh hoạt thay đổi tài khoản thuộc nhóm vốn chủ sở hữu khi cấu hình thay đổi. | Cao | [Code] |

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
