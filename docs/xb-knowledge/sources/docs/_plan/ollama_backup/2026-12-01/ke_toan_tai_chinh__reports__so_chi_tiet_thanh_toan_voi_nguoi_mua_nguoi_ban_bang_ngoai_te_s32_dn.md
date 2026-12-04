---
title: Sổ chi tiết thanh toán với người mua/người bán bằng ngoại tệ (S32-DN)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: S32-DN
report_id: l10n_vn_xb_account_reports_tt200:s32dn_report
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Sổ chi tiết thanh toán với người mua/người bán bằng ngoại tệ (S32-DN)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Sổ chi tiết thanh toán với người mua/người bán bằng ngoại tệ (S32-DN) dùng để theo dõi và đối chiếu các giao dịch thanh toán bằng ngoại tệ với các đối tác. Kế toán sử dụng báo cáo này để kiểm tra số dư và biến động của các tài khoản 131 và 331 có phát sinh giao dịch bằng ngoại tệ. Dữ liệu báo cáo được trích xuất từ các bút toán của tài khoản kế toán.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| [?] Chưa tìm thấy menu mở báo cáo | - |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng màn hình báo cáo. Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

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
*   Dữ liệu được lấy từ các bút toán kế toán (`account.move.line`) có trạng thái đã ghi sổ.
*   Hệ thống lọc các bút toán thuộc các tài khoản có mã bắt đầu bằng `131` hoặc `331`. Nếu người dùng chọn tài khoản cụ thể trên giao diện, hệ thống chỉ lấy các tài khoản đó.
*   Báo cáo chỉ bao gồm các bút toán có loại tiền tệ khác với loại tiền tệ của công ty.
*   Dữ liệu được lọc theo các điều kiện: công ty, sổ nhật ký, đối tác và loại tiền tệ nếu người dùng chọn trên giao diện.
*   Các bút toán không thuộc các tài khoản 131 hoặc 331 (khi không chọn tài khoản cụ thể) hoặc có loại tiền tệ trùng với loại tiền tệ của công ty sẽ bị loại bỏ khỏi báo cáo.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị các dòng dữ liệu được nhóm theo tổ hợp: Số tài khoản, Đối tác và Loại tiền tệ.

Báo cáo chia thành các khối dữ liệu dựa trên các tiêu chí lọc:
*   Số tài khoản: Mặc định bao gồm các tài khoản bắt đầu bằng 131 và 331.
*   Loại tiền tệ: Chỉ bao gồm các bút toán có loại tiền tệ khác với loại tiền tệ của công ty.
*   Trạng thái: Chỉ bao gồm các bút toán đã ghi sổ.

Thứ tự sắp xếp dữ liệu trong báo cáo được thực hiện theo: Ngày, Số chứng từ và ID bút toán.

Dòng tổng được hiển thị cho mỗi nhóm tổ hợp (Số tài khoản, Đối tác, Loại tiền tệ).

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Ngày, tháng ghi sổ | Ngày, tháng ghi sổ | `posting_date` | [?] | Lấy từ trường ngày của bút toán (account.move.line). | Ngày, tháng ghi sổ (posting_date) | [Code] |
| Chứng từ - Số hiệu | Chứng từ - Số hiệu | `voucher_number` | [?] | Lấy từ trường số hiệu của chứng từ (account.move.name). | Chứng từ - Số hiệu (voucher_number) | [Code] |
| Chứng từ - Ngày, tháng | Chứng từ - Ngày, tháng | `voucher_date` | [?] | Lấy từ trường ngày của chứng từ (account.move.date). | Chứng từ - Ngày, tháng (voucher_date) | [Code] |
| Diễn giải | Diễn giải | `description` | [?] | Lấy từ trường diễn giải của bút toán (account.move.line.journal_entry_line.description). | Diễn giải (description) | [Code] |
| TK đối ứng | TK đối ứng | `counterpart_account` | [?] | Lấy từ trường tài khoản đối ứng (account.account). | TK đối ứng (counterpart_account) | [?] |
| Tỷ giá hối đoái | Tỷ giá hối đoái | `exchange_rate` | [?] | [?] | [?] | [?] |
| Thời hạn được chiết khấu | Thời hạn được chiết khấu | `discount_deadline` | [?] | [?] | [?] | [?] |
| Số phát sinh Nợ - Ngoại tệ | Số phát sinh Nợ - Ngoại tệ | `debit_foreign` | [?] | [?] | [?] | [?] |
| Số phát sinh Nợ - Quy ra VND | Số phát sinh Nợ - Quy ra VND | `debit_company` | [?] | [?] | [?] | [?] |
| Số phát sinh Có - Ngoại tệ | Số phát sinh Có - Ngoại tệ | `credit_foreign` | [?] | [?] | [?] | [?] |
| Số phát sinh Có - Quy ra VND | Số phát sinh Có - Quy ra VND | `credit_company` | [?] | Lấy giá trị từ trường balance của bút toán. | Số phát sinh Có - Quy ra VND (credit_company) | [Code] |
| Số dư Nợ - Ngoại tệ | Số dư Nợ - Ngoại tệ | `balance_debit_foreign` | [?] | Lấy giá trị từ trường amount_currency của bút toán. | Số dư Nợ - Ngoại tệ (balance_debit_foreign) | [Code] |
| Số dư Nợ - Quy ra VND | Số dư Nợ - Quy ra VND | `balance_debit_company` | [?] | Lấy giá trị từ trường balance của bút toán. | Số dư Nợ - Quy ra VND (balance_debit_company) | [Code] |
| Số dư Có - Ngoại tệ | Số dư Có - Ngoại tệ | `balance_credit_foreign` | [?] | Lấy giá trị từ trường amount_currency của bút toán. | Số dư Có - Ngoại tệ (balance_credit_foreign) | [Code] |
| Số dư Có - Quy ra VND | Số dư Có - Quy ra VND | `balance_credit_company` | [?] | Lấy giá trị từ trường balance của bút toán. | Số dư Có - Quy ra VND (balance_credit_company) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Số dư đầu kỳ
Số dư đầu kỳ được tính bằng tổng các dòng phát sinh có ngày trước ngày bắt đầu (`date_from`) trong phạm vi các điều kiện lọc:
- Tài khoản thuộc nhóm 131 hoặc 331 (nếu không chọn tài khoản cụ thể).
- Có loại tiền tệ (không phải là loại tiền tệ của công ty).
- Trạng thái tài khoản là Đã ghi sổ (`posted`).
- Các điều kiện lọc bổ sung từ giao diện: Công ty, Nhật ký, Đối tác, Loại tiền tệ.

Công thức tính:
`Số dư đầu kỳ = Tổng (Số tiền ngoại tệ)`
*Lưu ý: Số tiền ngoại tệ được lấy từ trường `amount_currency` của các bút toán.*

Số dư cuối kỳ
Số dư cuối kỳ được tính bằng tổng các dòng phát sinh trong khoảng thời gian từ ngày bắt đầu (`date_from`) đến ngày kết thúc (`date_to`) trong phạm vi các điều kiện lọc:
- Tài khoản thuộc nhóm 131 hoặc 331 (nếu không chọn tài khoản cụ thể).
- Có loại tiền tệ (không phải là loại tiền tệ của công ty).
- Trạng thái tài khoản là Đã ghi sổ (`posted`).
- Các điều kiện lọc bổ sung từ giao diện: Công ty, Nhật ký, Đối tác, Loại tiền tệ.

Công thức tính:
`Số dư cuối kỳ = Tổng (Số tiền ngoại tệ)`
*Lưu ý: Số tiền ngoại tệ được lấy từ trường `amount_currency` của các bút toán.*

Dòng tổng
Không có dòng tổng riêng.

## 9. Ví dụ
[?] Chưa sinh được ví dụ.

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| [?] Chưa tìm thấy menu mở báo cáo | - |

## 12. Hỏi đáp
#### Cột Số phát sinh Có - Quy ra VND lấy từ đâu?
Lấy giá trị từ trường balance của bút toán. Nguồn: Số phát sinh Có - Quy ra VND. Xem mục 7.

#### Cột Số dư Nợ - Ngoại tệ lấy từ đâu?
Lấy giá trị từ trường amount_currency của bút toán. Nguồn: Số dư Nợ - Ngoại tệ. Xem mục 7.

#### Cột Số dư Nợ - Quy ra VND lấy từ đâu?
Lấy giá trị từ trường balance của bút toán. Nguồn: Số dư Nợ - Quy ra VND. Xem mục 7.

#### Cột Số dư Có - Ngoại tệ lấy từ đâu?
Lấy giá trị từ trường amount_currency của bút toán. Nguồn: Số dư Có - Ngoại tệ. Xem mục 7.

#### Cột Số dư Có - Quy ra VND lấy từ đâu?
Lấy giá trị từ trường balance của bút toán. Nguồn: Số dư Có - Quy ra VND. Xem mục 7.

#### Vì sao số dư đầu kỳ khác với số dư cuối kỳ?
Số dư đầu kỳ được tính từ các dòng phát sinh trước ngày bắt đầu trong phạm vi các điều kiện lọc. Số dư cuối kỳ được tính từ các dòng phát sinh trong khoảng thời gian từ ngày bắt đầu đến ngày kết thúc.

#### Vì sao báo cáo thiếu dòng?
Báo cáo chỉ hiển thị các bút toán có loại tiền tệ khác với loại tiền tệ của công ty. Các điều kiện lọc bổ sung từ giao diện như Công ty, Nhật ký, Đối tác, Loại tiền tệ đều ảnh hưởng đến kết quả hiển thị.

#### Vì sao số dư đầu kỳ không khớp với số dư cuối kỳ của kỳ trước?
Số dư đầu kỳ được tính dựa trên các điều kiện lọc bao gồm Tài khoản thuộc nhóm 131 hoặc 331, trạng thái Đã ghi sổ và các điều kiện lọc bổ sung từ giao diện.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
