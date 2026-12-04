---
title: Sổ theo dõi thanh toán bằng ngoại tệ (S33-DN)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: S33-DN
report_id: l10n_vn_xb_account_reports_tt200:s33dn_report
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Sổ theo dõi thanh toán bằng ngoại tệ (S33-DN)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo ngân hàng & tiền mặt → Sổ theo dõi thanh toán bằng ngoại tệ (S33-DN).
- Ai mở được: Hiển thị đầy đủ tính năng kế toán.
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Sổ theo dõi thanh toán bằng ngoại tệ (S33-DN) được sử dụng để theo dõi và quản lý các dòng tiền phát sinh từ hoạt động thanh toán bằng ngoại tệ của doanh nghiệp. Báo cáo này phục vụ cho bộ phận kế toán trong việc kiểm soát số dư và biến động của các tài khoản liên quan đến thanh toán ngoại tệ. Dữ liệu báo cáo được tổng hợp từ các bút toán của các tài khoản có mã bắt đầu bằng 136, 138, 141, 244, 334, 336, 338, 344.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo ngân hàng & tiền mặt → Sổ theo dõi thanh toán bằng ngoại tệ (S33-DN) | Hiển thị đầy đủ tính năng kế toán |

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
Dữ liệu được đưa vào báo cáo bao gồm:
- Dữ liệu được lấy từ các bút toán kế toán có tài khoản thuộc nhóm mã: 136, 138, 141, 244, 334, 336, 338, 344.
- Các bút toán phải có loại tiền tệ và loại tiền tệ này phải khác với loại tiền tệ của công ty.
- Chỉ lấy các bút toán có trạng thái đã ghi sổ.
- Dữ liệu được lọc theo công ty và nhật ký kế toán nếu người dùng chọn trong bộ lọc.
- Các dòng dữ liệu được nhóm theo Tài khoản, Đối tác và Loại tiền tệ.
- Các bút toán không thuộc các loại tài khoản nêu trên hoặc có loại tiền tệ trùng với loại tiền tệ của công ty sẽ bị loại bỏ khỏi báo cáo.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu bằng các thông tin định danh và bộ lọc lựa chọn. Nội dung báo cáo được chia thành các nhóm dựa trên sự kết hợp giữa Số tài khoản, Đối tác và Loại tiền tệ.

Thứ tự sắp xếp các dòng trong báo cáo được thực hiện theo trình tự: Ngày, Số bút toán, và ID dòng.

Dòng tổng của mỗi nhóm nằm ở cuối mỗi nhóm dữ liệu.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Ngày, tháng ghi sổ | Ngày, tháng ghi sổ | `posting_date` | Ngày, tháng thực hiện ghi sổ cho bút toán. | Lấy từ trường Ngày (account.move.line). | Ngày ghi sổ của bút toán (account.move.line.date) | [Code] |
| Chứng từ - Số hiệu | Chứng từ - Số hiệu | `voucher_number` | Số hiệu của chứng từ. | Lấy từ trường Số hiệu (account.move.name) | Số hiệu của chứng từ (account.move.name) | [Code] |
| Chứng từ - Ngày, tháng | Chứng từ - Ngày, tháng | `voucher_date` | Ngày, tháng phát sinh của chứng từ. | Lấy từ trường Ngày (account.move.date) | Ngày phát sinh của chứng từ (account.move.date) | [Code] |
| Diễn giải | Diễn giải | `description` | Nội dung diễn giải của bút toán. | [?] | Diễn giải của bút toán (account.move.line.journal_entry_line_description) | [Code] |
| TK đối ứng | TK đối ứng | `counterpart_account` | Cho biết tài khoản đối ứng của bút toán. | Lấy từ trường đối ứng (counterpart_account). | Tài khoản đối ứng (counterpart_account) | [Code] |
| Tỷ giá | Tỷ giá | `exchange_rate` | Cho biết tỷ giá quy đổi. | Lấy từ trường tỷ giá (exchange_rate). | Tỷ giá (exchange_rate) | [Code] |
| Số phát sinh Nợ - Ngoại tệ | Số phát sinh Nợ - Ngoại tệ | `debit_foreign` | Cho biết số phát sinh Nợ bằng ngoại tệ. | Lấy từ trường số phát sinh Nợ - Ngoại tệ (debit_foreign). | Số phát sinh Nợ - Ngoại tệ (debit_foreign) | [Code] |
| Số phát sinh Nợ - Quy ra VND | Số phát sinh Nợ - Quy ra VND | `debit_company` | Cho biết số phát sinh Nợ quy đổi ra VND. | Lấy từ trường số phát sinh Nợ - Quy ra VND (debit_company). | Số phát sinh Nợ - Quy ra VND (debit_company) | [Code] |
| Số phát sinh Có - Ngoại tệ | Số phát sinh Có - Ngoại tệ | `credit_foreign` | Số phát sinh Có của bút toán trong loại tiền tệ khác với đồng tiền của công ty. | Lấy giá trị amount_currency của bút toán. | Số phát sinh Có của bút toán (account.move.line.amount_currency) | [Code] |
| Số phát sinh Có - Quy ra VND | Số phát sinh Có - Quy ra VND | `credit_company` | Số phát sinh Có của bút toán quy đổi ra đồng tiền của công ty. | Lấy giá trị balance của bút toán. | Số phát sinh Có của bút toán (account.move.line.balance) | [Code] |
| Số dư Nợ - Ngoại tệ | Số dư Nợ - Ngoại tệ | `balance_debit_foreign` | Số dư Nấy của bút toán trong loại tiền tệ khác với công ty. | Lấy giá trị amount_currency của bút toán. | Số phát sinh Có của bút toán (account.move.line.amount_currency) | [Code] |
| Số dư Nợ - Quy ra VND | Số dư Nợ - Quy ra VND | `balance_debit_company` | Số dư Nấy của bút toán quy đổi ra đồng tiền của công ty. | Lấy giá trị balance của bút toán. | Số phát sinh Có của bút toán (account.move.line.balance) | [Code] |
| Số dư Có - Ngoại tệ | Số dư Có - Ngoại tệ | `balance_credit_foreign` | Số dư Có của tài khoản trong loại ngoại tệ. | Tổng hợp từ trường amount_currency của các bút toán trong giai đoạn báo cáo. | Số dư Có của bút toán (amount_currency) | [Code] |
| Số dư Có - Quy ra VND | Số dư Có - Quy ra VND | `balance_credit_company` | Số dư Có của tài khoản quy đổi sang đơn vị tiền tệ của công ty. | Tổng hợp từ trường balance của các bút tác trong giai đoạn báo cáo. | Số dư Có của bút toán (balance) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Số dư đầu kỳ
Số dư đầu kỳ được tính dựa trên tổng các dòng phát sinh có ngày trước ngày bắt đầu (`date_from`) của bộ lọc.
- Công thức: Tổng `Số tiền ngoại tệ` (`amount_currency`) của các dòng thuộc cùng một nhóm (Tài khoản, Đối tác, Loại tiền tệ) có ngày nhỏ hơn `date_from`.
- Quy tắc ngày: Lấy các dòng có ngày `<` `date_from`.
- Quy tắc làm tròn: Chưa xác định [?].

Dòng tổng
Hệ thống không hiển thị dòng tổng riêng cho từng nhóm.
- Công thức: Tổng `Số dư` (`balance`) của các dòng phát sinh trong khoảng thời gian từ `date_from` đến `date_to`.
- Quy tắc ngày: Lấy các dòng có ngày `>=` `date_from` và `<=` `date_to`.
- Quy tắc làm tròn: Chưa xác định [?].

Số dư cuối kỳ
Số dư cuối kỳ được tính bằng tổng cộng của Số dư đầu kỳ và các dòng phát sinh trong kỳ.
- Công thức: Số dư đầu kỳ + Tổng `Số dư` (`balance`) của các dòng phát sinh trong khoảng thời gian từ `date_from` đến `date_to`.
- Quy tắc ngày: Lấy các dòng có ngày `>=` `date_from` và `<=` `date_to`.
- Quy tắc làm tròn: Chưa xác định [?].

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
Lấy từ trường tỷ giá (exchange_rate). Nguồn: Tỷ giá. Xem mục 7.

#### Cột Số phát sinh Nợ - Ngoại tệ lấy từ đâu?
Lấy từ trường số phát sinh Nợ - Ngoại tệ (debit_foreign). Nguồn: Số phát sinh Nợ - Ngoại tệ. Xem mục 7.

#### Cột Số phát sinh Nợ - Quy ra VND lấy từ đâu?
Lấy từ trường số phát sinh Nợ - Quy ra VND (debit_company). Nguồn: Số phát sinh Nợ - Quy ra VND. Xem mục 7.

#### Cột Số phát sinh Có - Ngoại tệ lấy từ đâu?
Lấy giá trị amount_currency của bút toán. Nguồn: Số phát sinh Có của bút toán. Xem mục 7.

#### Cột Số phát sinh Có - Quy ra VND lấy từ đâu?
Lấy giá trị balance của bút toán. Nguồn: Số phát sinh Có của bút toán. Xem mục 7.

#### Cần lưu ý gì khi dùng báo cáo này (HT-KT-247)?
Mã tài khoản được viết cứng trong mã nguồn thay vì cấu hình linh hoạt. Người dùng không thể thay đổi danh sách tài khoản thanh toán bằng ngoại tệ nếu không can thiệp vào mã nguồn. Xem mục 13.

#### Vì sao Số dư đầu kỳ khác với Số dư cuối kỳ?
Số dư đầu kỳ được tính từ các dòng có ngày nhỏ hơn ngày bắt đầu của bộ lọc. Số dư cuối kỳ là tổng của Số dư đầu kỳ cộng với các dòng phát sinh trong khoảng thời gian từ ngày bắt đầu đến ngày kết thúc.

#### Vì sao báo cáo thiếu dòng?
Do bộ lọc Khoảng ngày và Sổ nhật ký đang được bật, hệ thống chỉ hiển thị các dòng phát ký phát sinh trong khoảng thời gian và sổ nhật ký được chọn.

#### Vì sao Số dư cuối kỳ của một nhóm không khớp với tổng số dư của các nhóm?
Số dư cuối kỳ được tính bằng tổng cộng của Số dư đầu kỳ và các dòng phát sinh trong kỳ. Hệ thống không hiển thị dòng tổng riêng cho từng nhóm.

#### Vì sao báo cáo không hiển thị dòng tổng?
Hệ thống không hiển thị dòng tổng riêng cho từng nhóm nhưng vẫn tính toán Số dư cuối kỳ dựa trên các dòng phát sinh trong khoảng thời gian từ ngày bắt đầu đến ngày kết thúc.

## 13. Đánh giá hiện trạng
| Mã | Phát hiện | Ảnh hưởng | Mức | Mức tin cậy |
|---|---|---|---|---|
| HT-KT-247 | Mã tài khoản được viết cứng trong mã nguồn thay vì cấu hình linh hoạt. | Người dùng không thể thay đổi danh sách tài khoản thanh toán bằng ngoại tệ nếu không can thiệp vào mã nguồn. | Cao | [Code] |

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
