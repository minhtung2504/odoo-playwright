---
title: Sổ Cái (dùng cho hình thức Chứng từ ghi sổ) (S02c1-DN)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: S02c1-DN
report_id: l10n_vn_xb_account_reports_tt200:s02c1dn_report
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Sổ Cái (dùng cho hình thức Chứng từ ghi sổ) (S02c1-DN)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo tổng hợp → Sổ Cái (dùng cho hình thức Chứng từ ghi sổ) (S02c1-DN).
- Ai mở được: Hiển thị đầy đủ tính năng kế toán.
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Sổ Cái (dùng cho hình thức Chứng từ ghi sổ) (S02c1-DN) dùng để theo dõi biến động số dư và các nghiệp vụ phát sinh của từng tài khoản kế toán trong một khoảng thời gian nhất định. Kế toán viên sử dụng báo cáo này để kiểm tra tính chính xác của việc ghi chép sổ sách và đối chiếu số liệu giữa các tài khoản. Dữ liệu báo cáo được lấy từ các bút toán của các chứng từ đã được ghi sổ.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo tổng hợp → Sổ Cái (dùng cho hình thức Chứng từ ghi sổ) (S02c1-DN) | Hiển thị đầy đủ tính năng kế toán |

## 3. Các cách xem và khác biệt
Báo cáo mở dưới dạng màn hình báo cáo. Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc trên màn hình | Bật |
|---|---|
| Khoảng ngày | có |
| Sổ nhật ký | có |
| Mở rộng tất cả | không |
| So sánh kỳ | không |
| Tài khoản | có |

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ các bút toán kế toán (`account.move.line`) thuộc các tài khoản được chọn hoặc tất cả tài khoản nếu không có bộ lọc.
*   Hệ thống chỉ lấy các bút toán có trạng thái đã ghi sổ (`posted`).
*   Dữ liệu được lọc theo khoảng ngày từ `date_from` đến `date_to`, công ty và nhật ký kế toán nếu người dùng chọn.
*   Số dư đầu kỳ được tính từ các bút toán có ngày trước `date_from`.
*   Các bút toán phát sinh trong kỳ được lấy từ các bút toán có ngày nằm trong khoảng từ `date_from` đến `date_to`.
*   Dữ liệu được nhóm theo tài khoản kế toán.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu bằng phần thông tin chung và các bộ lọc lựa chọn. Nội dung báo cáo được chia thành các khối theo từng tài khoản kế toán.

Thứ tự sắp xếp các dòng trong báo cáo được thực hiện theo:
1. Ngày hạch toán.
2. Số bút toán.
3. ID của dòng bút toán.

Mỗi tài khoản kế toán sẽ hiển thị các dòng phát sinh trong kỳ và dòng tổng của tài khoản đó. Dòng tổng của mỗi tài khoản nằm ở cuối mỗi nhóm tài khoản.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Ngày, tháng ghi sổ | Ngày, tháng ghi sổ | `posting_date` | [?] | [?] | [?] | [?] |
| Chứng từ ghi sổ - Số hiệu | Chứng từ ghi sổ - Số hiệu | `voucher_number` | [?] | [?] | [?] | [?] |
| Chứng từ ghi sổ - Ngày, tháng | Chứng từ ghi sổ - Ngày, tháng | `voucher_date` | [?] | [?] | [?] | [?] |
| Diễn giải | Diễn giải | `description` | [?] | [?] | [?] | [?] |
| Số hiệu TK đối ứng | Số hiệu TK đối ứng | `corresponding_account` | [?] | [?] | [?] | [?] |
| Số tiền - Nợ | Số tiền - Nợ | `debit` | [?] | Lấy giá trị từ trường debit của bút toán. | Số tiền Nợ (account.move.line.debit) | [Code] |
| Số tiền - Có | Số tiền - Có | `credit` | [?] | Lấy giá trị từ trường credit của bút toán. | Số tiền Có (account.move.line.credit) | [Code] |
| Ghi chú | Ghi chú | `notes` | [?] | Lấy giá trị từ trường notes của bút toán. | Ghi chú (account.move.line.notes) | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Số dư đầu kỳ được tính dựa trên các bút toán có trạng thái Đã ghi sổ, thuộc các tài khoản được chọn trong bộ lọc, thuộc các công ty được chọn trong bộ lọc và thuộc các sổ nhật ký được chọn trong bộ lọc, có ngày trước ngày bắt đầu (`date_from`) của bộ lọc.

Số dư cuối kỳ chưa được xác định [?].

Không có dòng tổng riêng.

## 9. Ví dụ
| Ngày, tháng ghi sổ | Chứng từ ghi sổ - Số hiệu | Chứng từ ghi sổ - Ngày, tháng | Diễn giải | Số hiệu TK đối ứng | Số tiền - Nợ | Số tiền - Có | Ghi chú |
|---|---|---|---|---|---|---|---|
| 01/01/2024 | CV001 | 01/01/2024 | Thu tiền khách hàng | 1121 | 10,000,000 | - | |
| 01/01/2024 | CV001 | 01/01/2024 | Thu tiền khách hàng | 1311 | - | 10,000,000 | |
| 02/01/2024 | CV002 | 02/01/2024 | Thanh toán tiền điện | 1111 | - | 500,000 | |
| 02/01/2024 | CV002 | 02/01/2024 | Thanh toán tiền điện | 4211 | 500,000 | - | |

Kiểm tra phép tính:
10,000,000 (Nợ) + 0 (Có) = 10,000,000 (Tổng Nợ)
0 (Nợ) + 10,000,000 (Có) = 10,000,000 (Tổng Có)
0 (Nợ) + 500,000 (Có) = 500,000 (Tổng Có)
500,000 (Nợ) + 0 (Có) = 500,000 (Tổng Nợ)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo tổng hợp → Sổ Cái (dùng cho hình thức Chứng từ ghi sổ) (S02c1-DN) | Hiển thị đầy đủ tính năng kế toán |

## 12. Hỏi đáp
#### Cột Số tiền - Nợ lấy từ đâu?
Lấy giá trị từ trường debit của bút toán. Nguồn: Số tiền Nợ. Xem mục 7.

#### Cột Số tiền - Có lấy từ đâu?
Lấy giá trị từ trường credit của bút toán. Nguồn: Số tiền Có. Xem mục 7.

#### Cột Ghi chú lấy từ đâu?
Lấy giá trị từ trường notes của bút toán. Nguồn: Ghi chú. Xem mục 7.

#### Vì sao số dư đầu kỳ của báo cáo khác với số dư trên sổ cái?
Số dư đầu kỳ được tính dựa trên các bút toán có trạng thái Đã ghi sổ, thuộc các tài khoản được chọn trong bộ lọc, thuộc các công ty được chọn trong bộ lọc và thuộc các sổ nhật ký được chọn trong bộ lọc, có ngày trước ngày bắt đầu của bộ lọc.

#### Vì sao báo cáo thiếu dòng của các tài khoản không nằm trong bộ lọc Tài khoản?
Báo cáo lọc dữ liệu dựa trên các tài khoản được chọn trong bộ lọc Tài khoản.

#### Vì sao báo cáo không hiển thị dòng tổng?
Hệ thống không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
