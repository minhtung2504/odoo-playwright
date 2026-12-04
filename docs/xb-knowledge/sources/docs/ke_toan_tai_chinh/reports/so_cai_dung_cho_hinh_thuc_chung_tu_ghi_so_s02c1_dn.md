---
title: Sổ Cái (dùng cho hình thức Chứng từ ghi sổ) (S02c1-DN)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: S02c1-DN
report_id: l10n_vn_xb_account_reports_tt200:s02c1dn_report
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Sổ Cái (dùng cho hình thức Chứng từ ghi sổ) (S02c1-DN)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo tổng hợp → Sổ Cái (dùng cho hình thức Chứng từ ghi sổ) (S02c1-DN).
- Ai mở được: Hiển thị đầy đủ tính năng kế toán.
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Sổ Cái (dùng cho hình thức Chứng từ ghi sổ) (S02c1-DN) được sử dụng để theo dõi biến động số dư và các nghiệp vụ phát sinh của từng tài khoản kế toán trong một khoảng thời gian nhất định. Nhân viên kế toán sử dụng báo cáo này để kiểm tra tính chính xác của việc ghi chép sổ sách và đối chiếu số liệu giữa các tài khoản. Dữ liệu của báo cáo được lấy từ các bút toán phát sinh trên các chứng từ kế toán đã được ghi sổ.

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
*   Lấy dữ liệu từ các bút toán kế toán (`account.move.line`) có trạng thái đã ghi sổ.
*   Lọc theo danh sách tài khoản được chọn; nếu không chọn tài khoản nào, hệ thống lấy tất cả tài khoản.
*   Lọc theo công ty được chọn; nếu không chọn công ty nào, hệ thống lấy tất cả công ty hiện tại.
*   Lọc theo sổ nhật ký được chọn (nếu có).
*   Lọc theo khoảng ngày từ `date_from` đến `date_to`.
*   Dữ liệu bao gồm số dư đầu kỳ (các bút toán có ngày trước `date_from`) và các phát sinh trong kỳ (các bút toán có ngày từ `date_from` đến `date_to`).

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu bằng phần thông tin chung và các bộ lọc lựa chọn. Nội dung báo cáo được chia thành các khối dữ liệu theo từng tài khoản kế toán.

Thứ tự sắp xếp các dòng trong báo cáo được thực hiện theo:
1. Ngày hạch toán.
2. Số bút toán.
3. ID của dòng bút toán.

Dòng tổng của mỗi tài khoản nằm ở cuối mỗi nhóm tài khoản tương ứng.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Ngày, tháng ghi sổ | Ngày, tháng ghi sổ | `posting_date` | Ngày, tháng thực hiện ghi sổ. | Lấy từ trường Ngày, tháng ghi sổ (posting_date). | Ngày, tháng ghi sổ (posting_date) | [Code] |
| Chứng từ ghi sổ - Số hiệu | Chứng từ ghi sổ - Số hiệu | `voucher_number` | Số hiệu của chứng từ ghi sổ. | Lấy từ trường Chứng từ ghi sổ - Số hiệu (voucher_number). | Chứng từ ghi sổ - Số hiệu (voucher_number) | [Code] |
| Chứng từ ghi sổ - Ngày, tháng | Chứng từ ghi sổ - Ngày, tháng | `voucher_date` | Ngày, tháng phát sinh của chứng từ ghi sổ. | Lấy từ trường Chứng từ ghi sổ - Ngày, tháng (voucher_date). | Chứng từ ghi sổ - Ngày, tháng (voucher_date) | [Code] |
| Diễn giải | Diễn giải | `description` | Nội dung diễn giải của bút toán. | Lấy từ trường Diễn giải (description). | Diễn giải (description) | [Code] |
| Số hiệu TK đối ứng | Số hiệu TK đối ứng | `corresponding_account` | Số hiệu tài khoản đối ứng của bút toán. | Lấy từ trường Số hiệu TK đối ứng (corresponding_account). | Số hiệu TK đối ứng (corresponding_account) | [Code] |
| Số tiền - Nợ | Số tiền - Nợ | `debit` | Số tiền ghi nhận trên bên Nợ của bút toán. | Lấy từ trường Số tiền - Nợ (debit). | Số tiền - Nợ (debit) | [Code] |
| Số tiền - Có | Số tiền - Có | `credit` | Số tiền ghi nhận trên bên Có của bút toán. | Lấy từ trường Số tiền - Có (credit). | Số tiền - Có (credit) | [Code] |
| Ghi chú | Ghi chú | `notes` | Nội dung ghi chú của bút toán. | Lấy từ trường Ghi chú (notes). | Ghi chú (notes) | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Số dư đầu kỳ
Số dư đầu kỳ được tính dựa trên tổng các bút toán có ngày định khoản trước ngày bắt đầu của khoảng thời gian lọc.
- Công thức: Tổng (Số tiền Nợ) - Tổng (Số tiền Có) của các bút toán thuộc tài khoản được chọn, có trạng thái đã ghi sổ và có ngày trước ngày bắt đầu.
- Quy tắc ngày: Ngày định khoản < Ngày bắt đầu.
- Quy tắc làm tròn: Chưa xác định [?].

Số dư cuối kỳ
Số dư cuối kỳ được tính dựa trên tổng các bút toán trong khoảng thời gian lọc.
- Công thức: Tổng (Số tiền Nợ) - Tổng (Số tiền Có) của các bút toán thuộc tài khoản được chọn, có trạng thái đã ghi sổ và nằm trong khoảng từ ngày bắt đầu đến ngày kết thúc.
- Quy tắc ngày: Ngày định khoản >= Ngày bắt đầu và Ngày định khoản <= Ngày kết thúc.
- Quy tắc làm tròn: Chưa xác định [?].

Dòng tổng
Không có dòng tổng riêng.

## 9. Ví dụ
Truy cập báo cáo tại đường dẫn: Kế toán → Báo cáo → Báo cáo tổng hợp → Sổ Cái (dùng cho hình thức Chứng từ ghi sổ) (S02c1-DN).

#### Bảng cột


#### Ví dụ
Ví dụ số liệu minh họa cho báo cáo:

| Ngày, tháng ghi sổ | Chứng từ ghi sổ - Số hiệu | Chứng từ ghi sổ - Ngày, tháng | Diễn giải | Số hiệu TK đối ứng | Số tiền - Nợ | Số tiền - Có | Ghi chú |
|---|---|---|---|---|---|---|---|
| 01/01/2024 | CV001 | 01/01/2024 | Thu tiền mặt | 1111 | 1000 | - | |
| 01/01/2024 | CV001 | 01/01/2024 | Thu tiền mặt | 1111 | - | 1000 | |
| 02/01/2024 | CV002 | 02/01/2024 | Chi tiền mặt | 1111 | - | 500 | |

Kiểm tra phép tính: 1000 + 0 = 1000

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo tổng hợp → Sổ Cái (dùng cho hình thức Chứng từ ghi sổ) (S02c1-DN) | Hiển thị đầy đủ tính năng kế toán |

## 12. Hỏi đáp
#### Cột Số tiền - Nợ lấy từ đâu?
Lấy từ trường Số tiền - Nợ (debit). Nguồn: Số tiền - Nợ (debit). Xem mục 7.

#### Cột Số tiền - Có lấy từ đâu?
Lấy từ trường Số tiền - Có (credit). Nguồn: Số tiền - Có (credit). Xem mục 7.

#### Cột Ngày, tháng ghi sổ lấy từ đâu?
Lấy từ trường Ngày, tháng ghi sổ (posting_date). Nguồn: Ngày, tháng ghi sổ. Xem mục 7.

#### Cột Chứng từ ghi sổ - Số hiệu lấy từ đâu?
Lấy từ trường Chứng từ ghi sổ - Số hiệu (voucher_number). Nguồn: Chứng từ ghi sổ - Số hiệu. Xem mục 7.

#### Cột Chứng từ ghi sổ - Ngày, tháng lấy từ đâu?
Lấy từ trường Chứng từ ghi sổ - Ngày, tháng (voucher_date). Nguồn: Chứng từ ghi sổ - Ngày, tháng. Xem mục 7.

#### Vì sao số dư đầu kỳ khác với số dư cuối kỳ?
Số dư đầu kỳ dựa trên các bút toán có ngày định khoản trước ngày bắt đầu. Số dư cuối kỳ dựa trên các bút toán trong khoảng thời gian lọc từ ngày bắt đầu đến ngày kết thúc.

#### Vì sao báo cáo thiếu dòng tổng?
Hệ thống không có dòng tổng riêng cho báo cáo này.

#### Vì sao số dư đầu kỳ được tính dựa trên các bút toán có trạng thái đã ghi sổ?
Số dư đầu kỳ được tính từ các bút toán thuộc tài khoản được chọn, có trạng thái đã ghi sổ và có ngày trước ngày bắt đầu.

#### Vì sao báo cáo chỉ hiển thị các bút toán thuộc tài khoản được chọn?
Báo cáo sử dụng bộ lọc Tài khoản để lọc dữ liệu trước khi tính toán số dư.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
