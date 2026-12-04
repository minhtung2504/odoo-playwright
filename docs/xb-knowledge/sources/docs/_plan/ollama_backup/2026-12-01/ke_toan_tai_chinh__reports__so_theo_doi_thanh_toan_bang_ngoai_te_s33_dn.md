---
title: Sổ theo dõi thanh toán bằng ngoại tệ (S33-DN)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: S33-DN
report_id: l10n_vn_xb_account_reports_tt200:s33dn_report
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Sổ theo dõi thanh toán bằng ngoại tệ (S33-DN)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo ngân hàng & tiền mặt → Sổ theo dõi thanh toán bằng ngoại tệ (S33-DN).
- Ai mở được: Hiển thị đầy đủ tính năng kế toán.
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Sổ theo dõi thanh toán bằng ngoại tệ (S33-DN) dùng để theo dõi và quản lý các giao dịch thanh toán bằng ngoại tệ của doanh nghiệp. Nhân viên kế toán sử dụng báo cáo này để kiểm soát số dư và biến động của các tài khoản thanh toán ngoại tệ trong một khoảng thời gian cụ thể. Dữ liệu báo cáo được trích xuất từ các bút toán của các tài khoản có mã bắt đầu bằng 136, 138, 141, 244, 334, 336, 338, 344.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo ngân hàng & tiền mặt → Sổ theo dõi thanh toán bằng ngoại tệ (S33-DN) | Hiển thị đầy đủ tính năng kế toán |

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
*   Dữ liệu được lấy từ các bút toán (Account Move Lines) có tài khoản thuộc nhóm mã: 136, 138, 141, 244, 334, 336, 338, 344.
*   Hệ thống chỉ chọn các bút toán có loại tiền tệ khác với loại tiền của công ty và có trạng thái đã ghi sổ (Posted).
*   Dữ liệu được lọc theo Công ty và Nhật ký kế toán nếu người dùng chọn các điều kiện này trên báo cáo.
*   Các dòng dữ liệu thuộc về các tài khoản không nằm trong danh sách mã trên hoặc không có loại tiền tệ sẽ bị loại bỏ khỏi báo cáo.
*   Dữ liệu được phân nhóm dựa trên sự kết hợp giữa Tài khoản, Đối tác và Loại tiền tệ.
*   Số dư đầu kỳ được tính từ các bút toán có ngày trước ngày bắt đầu chọn, còn số liệu phát sinh được lấy từ các bút toán trong khoảng ngày từ ngày bắt đầu đến ngày kết thúc.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu bằng phần tiêu đề và các thông tin lọc dữ liệu. Nội dung báo cáo được chia thành các nhóm dựa trên sự kết hợp giữa Số tài khoản, Đối tác và Loại tiền.

Các dòng dữ liệu được sắp xếp theo thứ tự thời gian và mã bút toán.

Dòng tổng được hiển thị ở cuối mỗi nhóm dữ liệu.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Ngày, tháng ghi sổ | Ngày, tháng ghi sổ | `posting_date` | Ngày, tháng ghi sổ | Lấy từ trường ngày của bút toán. | Ngày, tháng ghi sổ (date) | [Code] |
| Chứng từ - Số hiệu | Chứng từ - Số hiệu | `voucher_number` | Chứng từ - Số hiệu | Lấy từ trường số hiệu của chứng từ. | Chứng từ - Số hiệu (voucher_number) | [Code] |
| Chứng từ - Ngày, tháng | Chứng từ - Ngày, tháng | `voucher_date` | Chứng từ - Ngày, tháng | Lấy từ trường ngày của chứng từ. | Chứng từ - Ngày, tháng (voucher_date) | [Code] |
| Diễn giải | Diễn giải | `description` | Diễn giải | Lấy từ trường diễn giải của bút toán. | Diễn giải (description) | [Code] |
| TK đối ứng | TK đối ứng | `counterpart_account` | TK đối ứng | Lấy từ trường tài khoản đối ứng. | TK đối ứng (counterpart_account) | [Code] |
| Tỷ giá | Tỷ giá | `exchange_rate` | Tỷ giá | Lấy từ trường Tỷ giá trên bút toán. | Tỷ giá (exchange_rate) | [Code] |
| Số phát sinh Nợ - Ngoại tệ | Số phát sinh Nợ - Ngoại tệ | `debit_foreign` | Số phát sinh Nợ - Ngoại tệ | Lấy từ trường Số phát sinh Nợ - Ngoại tệ trên bút toán. | Số phát sinh Nợ - Ngoại tệ (debit_foreign) | [Code] |
| Số phát sinh Nợ - Quy ra VND | Số phát sinh Nợ - Quy ra VND | `debit_company` | Số phát sinh Nợ - Quy ra VND | Lấy từ trường Số phát sinh Nợ - Quy ra VND trên bút toán. | Số phát sinh Nợ - Quy ra VND (debit_company) | [Code] |
| Số phát sinh Có - Ngoại tệ | Số phát sinh Có - Ngoại tệ | `credit_foreign` | Số phát sinh Có - Ngoại tệ | Lấy từ bình phương Số phát sinh Có - Ngoại tệ trên bút toán. | Số phát sinh Có - Ngoại tệ (credit_foreign) | [Code] |
| Số phát sinh Có - Quy ra VND | Số phát sinh Có - Quy ra VND | `credit_company` | Số phát sinh Có - Quy ra VND | Lấy từ trường Số phát sinh Có - Quy ra VND trên bút toán. | Số phát sinh Có - Quy ra VND (credit_company) | [Code] |
| Số dư Nợ - Ngoại tệ | Số dư Nợ - Ngoại tệ | `balance_debit_foreign` | [?] | Tổng hợp từ số dư đầu kỳ và các bút toán trong kỳ của nhóm tài khoản và đối tác. | Số dư Nợ - Ngoại tệ (amount_currency) | [Code] |
| Số dư Nợ - Quy ra VND | Số dư Nợ - Quy ra VND | `balance_debit_company` | [?] | Tổng hợp từ số dư đầu kỳ và các bút toán trong kỳ của nhóm tài khoản và đối tác. | Số dư Nợ - Quy ra VND (balance) | [Code] |
| Số dư Có - Ngoại tệ | Số dư Có - Ngoại tệ | `balance_credit_foreign` | [?] | Tổng hợp từ số dư đầu kỳ và các bút toán trong tầm kỳ của nhóm tài khoản và đối tác. | Số dư Có - Ngoại tệ (amount_currency) | [Code] |
| Số dư Có - Quy ra VND | Số dư Có - Quy ra VND | `balance_credit_company` | [?] | Tổng hợp từ số dư đầu kỳ và các bút toán lầm kỳ của nhóm tài khoản và đối tác. | Số dư Có - Quy ra VND (balance) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Số dư đầu kỳ
Số dư đầu kỳ được tính dựa trên tổng các bút toán có ngày trước ngày bắt đầu (`date_from`) trong khoảng thời gian lọc.
Công thức: `Tổng (Số tiền ngoại tệ)` của các dòng thuộc cùng một nhóm (Tài khoản, Đối tác, Loại tiền tệ) có ngày nhỏ hơn `date_from`.
Quy tắc ngày: Lấy các bút toán có ngày `<` `date_from`.
Quy tắc làm tròn: Chưa xác định [?].

Dòng tổng
Hệ thống không hiển thị dòng tổng riêng cho từng nhóm.
Số dư cuối kỳ được tính bằng cách cộng dồn `Số dư đầu kỳ` và `Số tiền ngoại tệ` của các bút toán phát sinh trong khoảng thời gian lọc (từ `date_from` đến `date_to`).
Công thức: `Số dư đầu kỳ` + `Tổng (Số tiền ngoại tệ)` của các dòng thuộc cùng một nhóm trong khoảng thời gian lọc.
Quy tắc ngày: Lấy các bút toán có ngày `>=` `date_from` và `<=` `date_to`.
Quy tắc làm tròn: Chưa xác định [?].

## 9. Ví dụ
[?] Chưa sinh được ví dụ.

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo ngân hàng & tiền mặt → Sổ theo dõi thanh toán bằng ngoại tệ (S33-DN) | Hiển thị đầy đủ tính năng kế toán |

## 12. Hỏi đáp
#### Cột Tỷ giá lấy từ đâu?
Lấy từ trường Tỷ giá trên bút toán. Nguồn: Tỷ giá. Xem mục 7.

#### Cột Số phát sinh Nợ - Ngoại tệ lấy từ đâu?
Lấy từ trường Số phát sinh Nợ - Ngoại tệ trên bút toán. Nguồn: Số phát sinh Nợ - Ngoại tệ. Xem mục 7.

#### Cột Số phát sinh Nợ - Quy ra VND lấy từ đâu?
Lấy từ trường Số phát sinh Nợ - Quy ra VND trên bút toán. Nguồn: Số phát sinh Nợ - Quy ra VND. Xem mục 7.

#### Cột Số phát sinh Có - Ngoại tệ lấy từ đâu?
Lấy từ bình phương Số phát sinh Có - Ngoại tệ trên bút toán. Nguồn: Số phát sinh Có - Ngoại tệ. Xem mục 7.

#### Cột Số phát sinh Có - Quy ra VND lấy từ đâu?
Lấy từ trường Số phát sinh Có - Quy ra VND trên bút toán. Nguồn: Số phát sinh Có - Quy ra VND. Xem mục 7.

#### Cần lưu ý gì khi dùng báo cáo này (HT-KT-247)?
Mã tài khoản được thiết lập cố định trong mã nguồn thay vì cấu hình linh hoạt. Người dùng không thể thay đổi danh sách tài khoản thanh toán bằng ngoại tệ nếu không can thiệp vào mã nguồn. Xem mục 13.

#### Vì sao số dư đầu kỳ khác với tổng số tiền ngoại tệ trong kỳ?
Số dư đầu kỳ được tính từ các bút toán có ngày nhỏ hơn ngày bắt đầu lọc. Tổng số tiền ngoại việc trong kỳ được tính từ các bút toán có ngày từ ngày bắt đầu đến ngày kết thúc lọc.

#### Vì sao báo cáo thiếu dòng của các bút phát toán phát sinh trong kỳ?
Báo cáo chỉ hiển thị các bút toán có ngày nằm trong khoảng thời gian lọc từ ngày bắt đầu đến ngày kết thúc lọc.

## 13. Đánh giá hiện trạng
| Mã | Phát hiện | Ảnh hưởng | Mức | Mức tin cậy |
|---|---|---|---|---|
| HT-KT-247 | Mã tài khoản được thiết lập cố định trong mã nguồn thay vì cấu hình linh hoạt. | Người dùng không thể thay đổi danh sách tài khoản thanh toán bằng ngoại tệ nếu không can thiệp vào mã nguồn. | Cao | [Code] |

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
