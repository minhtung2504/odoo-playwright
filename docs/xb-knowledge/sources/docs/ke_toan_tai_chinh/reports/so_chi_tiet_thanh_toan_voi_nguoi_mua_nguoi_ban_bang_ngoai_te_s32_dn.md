---
title: Sổ chi tiết thanh toán với người mua/người bán bằng ngoại tệ (S32-DN)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: S32-DN
report_id: l10n_vn_xb_account_reports_tt200:s32dn_report
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Sổ chi tiết thanh toán với người mua/người bán bằng ngoại tệ (S32-DN)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Sổ chi tiết thanh toán với người mua/người bán bằng ngoại tệ (S32-DN) được sử dụng để theo dõi và đối chiếu các giao dịch thanh toán bằng ngoại tệ phát sinh với khách hàng hoặc nhà cung cấp. Kế toán sử dụng báo cáo này để kiểm soát số dư và biến động của các tài khoản phải thu (131) và phải trả (331) có phát sinh ngoại tệ. Dữ liệu báo cáo được trích xuất từ các bút toán của tài khoản kế toán có loại tiền tệ khác với loại tiền tệ của công ty.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| [?] Chưa tìm thấy menu mở báo cáo | - |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng bảng phân tích. Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc trên màn hình | Bật |
|---|---|
| Khoảng ngày | có |
| Sổ nhật ký | có |
| Tài khoản | có |
| Đối tác | có |
| Mở rộng tất cả | không |
| So sánh kỳ | không |

## 5. Dữ liệu nào được đưa vào
*   Lấy dữ liệu từ các bút toán kế toán có trạng thái Đã ghi sổ.
*   Lọc theo các tài khoản có mã bắt đầu bằng 131 hoặc 331. Nếu người dùng chọn tài khoản cụ thể trên giao diện, hệ thống sẽ chỉ lấy các tài khoản đó.
*   Chỉ lấy các bút toán có loại tiền tệ khác với loại tiền tệ của công ty.
*   Lọc theo các điều kiện chọn từ người dùng bao gồm: Công ty, Nhật ký, Đối tác và Loại tiền tệ.
*   Dữ liệu được lấy từ các bút toán có ngày trước ngày bắt đầu để tính toán số dư đầu kỳ.
*   Các bút toán không thuộc các tài khoản 131 hoặc 331 (khi không chọn tài khoản cụ thể) hoặc có loại tiền tệ trùng với loại tiền tệ của công ty sẽ bị loại bỏ.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu bằng phần thông tin chung và các bộ lọc lựa chọn. Nội dung báo cáo được chia thành các nhóm dữ liệu dựa trên sự kết hợp giữa Số tài khoản, Đối tác và Loại tiền tệ.

Các dòng dữ liệu được sắp xếp theo thứ tự thời gian, mã bút toán và ID của dòng.

Dòng tổng được tính toán và hiển thị cho mỗi nhóm dữ liệu.

> **Lưu ý:** Báo cáo chỉ hiển thị các bút toán có loại tiền tệ khác với loại tiền của công ty và có trạng thái đã ghi sổ.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Ngày, tháng ghi sổ | Ngày, tháng ghi sổ | `posting_date` | Ngày, tháng ghi sổ của bút toán. | Lấy từ trường Ngày (date). | Ngày, tháng ghi sổ (posting_date) | [Code] |
| Chứng từ - Số hiệu | Chứng từ - Số hiệu | `voucher_number` | Số hiệu của chứng từ. | Lấy từ trường Số hiệu (voucher_number). | Chứng từ - Số hiệu (voucher_number) | [Code] |
| Chứng từ - Ngày, tháng | Chứng từ - Ngày, tháng | `voucher_date` | [?] | Lấy từ trường Ngày (voucher_date). | Chứng từ - Ngày, tháng (voucher_date) | [Code] |
| Diễn giải | Diễn giải | `description` | Nội dung diễn giải của bút toán. | Lấy từ trường Diễn giải (description). | Diễn giải (description) | [Code] |
| TK đối ứng | TK đối ứng | `counterpart_account` | Cho biết tài khoản đối ứng của bút toán. | Lấy từ trường Tài khoản (account.account) của bút toán. | Tài khoản đối ứng (account.account) | [Code] |
| Tỷ giá hối đoái | Tỷ giá hối đoái | `exchange_rate` | [?] | Lấy từ trường Tỷ giá (exchange_rate) của bút toán. | Tỷ giá hối đoái (exchange_rate) | [Code] |
| Thời hạn được chiết khấu | Thời hạn được chiết khấu | `discount_deadline` | [?] | Lấy từ trường Thời hạn được chiết khấu (discount_deadline) của bút toán. | Thời hạn được chiết khấu (discount_deadline) | [?] |
| Số phát sinh Nợ - Ngoại tệ | Số phát sinh Nợ - Ngoại tệ | `debit_foreign` | [?] | [?] | [?] | [?] |
| Số phát sinh Nợ - Quy ra VND | Số phát sinh Nợ - Quy ra VND | `debit_company` | Số tiền phát sinh Nợ quy đổi sang đơn vị tiền tệ của công ty. | Lấy giá trị từ trường balance (account.move.line). | Số phát sinh Nợ (balance) | [Code] |
| Số phát sinh Có - Ngoại tệ | Số phát sinh Có - Ngoại tệ | `credit_foreign` | Số tiền phát sinh Có bằng ngoại tệ. | Lấy giá trị từ trường amount_currency (account.move.line). | Số phát sinh Có (amount_currency) | [Code] |
| Số phát sinh Có - Quy ra VND | Số phát sinh Có - Quy ra VND | `credit_company` | Số tiền phát sinh Có quy đổi sang đơn vị tiền tệ của công ty. | Lấy giá trị từ trường balance (account.move.line). | Số phát sinh Có (balance) | [Code] |
| Số dư Nợ - Ngoại tệ | Số dư Nợ - Ngoại tệ | `balance_debit_foreign` | Số dư Nợ bằng ngoại tệ. | Tính bằng tổng số dư đầu kỳ (opening_foreign) cộng với tổng số phát sinh Nợ (amount_currency) trừ đi tổng số phát sinh Có (amount_currency). | Số dư Nợ - Ngoại tệ | [Code] |
| Số dư Nợ - Quy ra VND | Số dư Nợ - Quy ra VND | `balance_debit_company` | Số dư Nợ của tài khoản tại thời điểm trước ngày bắt đầu báo cáo. | Lấy giá trị balance từ các bút toán trước ngày bắt đầu báo cáo. | Số dư Nợ của tài khoản (balance) | [Code] |
| Số dư Có - Ngoại tệ | Số dư Có - Ngoại tệ | `balance_credit_foreign` | Số dư Có của tài khoản tại thời điểm trước ngày bắt đầu báo cáo. | Lấy giá trị amount_currency từ các bút toán trước ngày bắt đầu báo cáo. | Số dư Có của tài khoản (amount_currency) | [Code] |
| Số dư Có - Quy ra VND | Số dư Có - Quy ra VND | `balance_credit_company` | Số dư Có của tài khoản tại thời điểm lình trước ngày bắt đầu báo cáo | Lấy giá trị balance từ các bút toán trước ngày bắt đầu báo cáo. | Số dư Có của tài khoản (balance) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Số dư đầu kỳ được tính dựa trên các bút toán có ngày trước ngày bắt đầu của bộ lọc.

Số dư đầu kỳ
Số dư đầu kỳ của mỗi nhóm (được xác định bởi Tài khoản, Đối tác và Loại tiền tệ) là tổng giá trị của các dòng có ngày nhỏ hơn ngày bắt đầu (`date_from`) trong bộ lọc.
*   Cách tính: Tổng `Số tiền ngoại tệ` (`amount_currency`) của các bút toán thuộc tài khoản thanh toán (có mã bắt đầu bằng 131 hoặc 331), có loại tiền tệ khác với loại tiền tệ của công ty, và có trạng thái đã ghi sổ.
*   Quy tắc ngày: Lấy các bút toán có ngày nhỏ hơn ngày bắt đầu của bộ lọc.
*   Quy tắc làm tròn: Chưa xác định [?].

Dòng tổng
Không có dòng tổng riêng.

Số dư cuối kỳ
Chưa xác định [?].

## 9. Ví dụ
[?] Chưa sinh được ví dụ.

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| [?] Chưa tìm thấy menu mở báo cáo | - |

## 12. Hỏi đáp
#### Cột Tỷ giá hối đoái lấy từ đâu?
Lấy từ trường Tỷ giá (exchange_rate) của bút toán. Nguồn: Tỷ giá hối đoái. Xem mục 7.

#### Cột Số phát sinh Nợ - Quy ra VND lấy từ đâu?
Lấy giá trị từ trường balance (account.move.line). Nguồn: Số phát sinh Nợ (balance). Xem mục 7.

#### Cột Số phát sinh Có - Ngoại tệ lấy từ đâu?
Lấy giá trị từ trường amount_currency (account.move.line). Nguồn: Số phát sinh Có. Xem mục 7.

#### Cột Số phát sinh Có - Quy ra VND lấy từ đâu?
Lấy giá trị từ trường balance (account.move.line). Nguồn: Số phát sinh Có (balance). Xem mục 7.

#### Cột Số dư Nợ - Ngoại tệ lấy từ đâu?
Tính bằng tổng số dư đầu kỳ (opening_foreign) cộng với tổng số phát sinh Nợ (amount_currency) trừ đi tổng số phát sinh Có (amount_currency). Nguồn: Số dư Nợ - Ngoại tệ. Xem mục 7.

#### Vì sao số dư đầu kỳ của mỗi nhóm không khớp với tổng số dư của tài khoản?
Số dư đầu kỳ được tính dựa trên các bút toán có ngày nhỏ hơn ngày bắt đầu của bộ lọc. Hệ thống tính tổng Số tiền ngoại tệ của các bút toán thuộc tài khoản thanh toán (mã bắt đầu bằng 131 hoặc 331) có loại tiền tệ khác với loại tiền tệ của công ty và có trạng thái đã ghi sổ.

#### Vì sao báo cáo thiếu dòng?
Báo cáo lọc dữ liệu dựa trên Khoảng ngày, Sổ nhật ký, Tài khoản, và Đối tác. Nếu các bút toán thuộc tài khoản thanh toán có ngày nằm ngoài khoảng ngày chọn lọc, báo cáo sẽ không hiển thị dòng cho các bút toán đó.

#### Vì sao số dư đầu kỳ của mỗi nhóm khác với số dư thực tế trên sổ cái?
Số dư đầu kỳ được tính dựa trên các bút toán có ngày nhỏ hơn ngày bắt đầu của bộ lọc. Hệ thống chỉ tính toán dựa trên các bút toán thuộc tài khoản thanh toán (mã bắt đầu bằng chân số 131 hoặc 331) và có loại tiền tệ khác với loại tiền tệ của công ty.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
