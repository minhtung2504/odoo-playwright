---
title: Sổ theo dõi thuế giá trị gia tăng (S61-DN)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: S61-DN
report_id: l10n_vn_xb_account_reports_tt200:s61dn_report
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Sổ theo dõi thuế giá trị gia tăng (S61-DN)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo thuế → Sổ theo dõi thuế giá trị gia tăng (S61-DN).
- Ai mở được: Hiển thị đầy đủ tính năng kế toán.
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Sổ theo dõi thuế giá trị gia tăng (S61-DN) được sử dụng để theo dõi và quản lý các nghiệp vụ liên quan đến thuế giá trị gia tăng của doanh nghiệp. Nhân viên kế toán sử dụng báo cáo này để kiểm tra số dư và biến động phát sinh của các tài khoản thuế. Dữ liệu báo cáo được tổng hợp từ các bút toán thuộc các tài khoản có mã bắt đầu bằng 133.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo thuế → Sổ theo dõi thuế giá trị gia tăng (S61-DN) | Hiển thị đầy đủ tính năng kế toán |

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
*   Lấy dữ liệu từ các bút toán từ các tài khoản có mã bắt đầu bằng "133".
*   Lọc các bút toán thuộc công ty hiện tại và có trạng thái đã ghi sổ.
*   Lọc dữ liệu trong khoảng ngày được chọn trên báo cáo.
*   Số dư đầu kỳ được tính từ các bút toán có ngày nhỏ hơn hoặc bằng ngày trước ngày bắt đầu chọn trên báo cáo.
*   Số dư đầu kỳ được tính dựa trên tổng số tiền của các bút toán thuộc các tài khoản thuế giá trị gia tăng.
*   Dữ liệu của các bút toán không thuộc công ty hiện tại hoặc không có trạng thái đã ghi sổ sẽ bị loại bỏ.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu bằng dòng Số dư đầu kỳ.

Báo cáo được chia thành các nhóm dữ liệu dựa trên các bút toán phát sinh trong khoảng thời gian được chọn, lọc theo các tài khoản thuộc loại 133.

Các dòng dữ liệu được sắp xếp theo thời gian phát sinh.

Dòng Số dư đầu kỳ nằm ở trên cùng của báo cáo.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Chứng từ - Số hiệu | Chứng từ - Số hiệu | `voucher_number` | Số hiệu của chứng từ. | Lấy từ trường Số hiệu (ref) của bút toán. | Số hiệu của bút toán (account.move.ref) | [Code] |
| Chứng từ - Ngày, tháng | Chứng từ - Ngày, tháng | `voucher_date` | Ngày tháng của chứng từ. | Lấy từ trường Ngày (date) của bút toán. | Ngày của bút toán (account.move.line.date) | [Code] |
| Diễn giải | Diễn giải | `description` | Nội dung diễn giải của chứng từ. | Lấy từ trường Diễn giải (name) của bút toán. | Diễn giải của bút toán (account.move.line.name) | [Code] |
| Số tiền thuế GTGT đã nộp | Số tiền thuế GTGT đã nộp | `vat_paid` | Số tiền thuế GTGT đã nộp. | Tổng số dư tín dụng của các bút toán thuộc tài khoản 133. | Số dư tín dụng của bút toán (account.move.line.credit) | [Code] |
| Số tiền thuế GTGT phải nộp | Số tiền thuế GTGT phải nộp | `vat_payable` | Số tiền thuế GTGT phải nộp. | Tổng số dư nợ của các bút toán thuộc tài khoản 133. | Số dư nợ của bút toán (account.move.line.debit) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Số dư đầu kỳ được tính dựa trên tổng các dòng phát sinh của các tài khoản thuộc loại 133 (Thuế giá trị gia tăng được khấu trừ) tính đến ngày trước ngày bắt đầu chọn trong bộ lọc.

Số dư đầu kỳ:
*   Cách tính: Tổng số tiền của các dòng phát sinh có ngày nhỏ hơn hoặc bằng ngày trước ngày bắt đầu chọn (`date_from - 1 ngày`) và có trạng thái đã ghi sổ (`posted`).
*   Công thức: `Số dư đầu kỳ = Tổng (Số tiền Có) - Tổng (Số tiền Nợ)` của các dòng phát sinh trong khoảng thời gian trước ngày bắt đầu chọn.
*   Quy tắc ngày: Tính đến hết ngày trước ngày bắt đầu chọn trong bộ lọc.
*   Quy tắc làm tròn: Chưa xác định [?].

Số dư cuối kỳ:
*   Không có dòng tổng riêng.

Dòng tổng:
*   Không có dòng tổng riêng.

## 9. Ví dụ
Dữ liệu gốc:
- Bút toán 1: Tài khoản 133, Số dư Nợ: 1.000.000, Ngày: 01/01/2024, Diễn giải: Thuế GTGT đầu vào.
- Bút toán 2: Tài khoản 133, Số dư Nợ: 500.000, Ngày: 02/01/2024, Diễn giải: Thuế GTGT đầu ra.
- Bút toán 3: Tài khoản 133, Số dư Có: 200.000, Ngày: 03/01/2024, Diễn giải: Thuế GTGT đã nộp.

Bảng kết quả theo bộ lọc:

| Chứng từ - Số hiệu | Chứng từ - Ngày, tháng | Diễn giải | Số tiền thuế GTGT đã nộp | Số tiền thuế GTGT phải nộp |
|---|---|---|---|---|
| SO001 | 01/01/2024 | Thuế GTGT đầu vào | - | 1.000.000 |
| SO002 | 02/01/2024 | Thuế GTGT đầu ra | - | 500.000 |
| SO003 | 03/01/2024 | Thuế GTGT đã nộp | 200.000 | - |

Kiểm tra phép tính:
- Bút toán 1: 0 + 1.000.000 = 1.000.000
- Bút toán 2: 0 + 500.000 = 500.000
- Bút toán 3: 200.000 + 0 = 200.000

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo thuế → Sổ theo dõi thuế giá trị gia tăng (S61-DN) | Hiển thị đầy đủ tính năng kế toán |

## 12. Hỏi đáp
#### Cột Số tiền thuế GTGT đã nộp lấy từ đâu?
Tổng số dư tín dụng của các bút toán thuộc tài khoản 133. Nguồn: Số dư tín dụng của bút toán. Xem mục 7.

#### Cột Số tiền thuế GTGT phải nộp lấy từ đâu?
Tổng số dư nợ của các bút toán thuộc tài khoản 133. Nguồn: Số dư nợ của bút toán. Xem mục 7.

#### Cột Chứng từ - Số hiệu lấy từ đâu?
Lấy từ trường Số hiệu (ref) của bút toán. Nguồn: Số hiệu của bút toán. Xem mục 7.

#### Cột Chứng từ - Ngày, tháng lấy từ đâu?
Lấy từ trường Ngày (date) của bút toán. Nguồn: Ngày của bút toán. Xem mục 7.

#### Cột Diễn giải lấy từ đâu?
Lấy từ trường Diễn giải (name) của bút toán. Nguồn: Diễn giải của bút toán. Xem mục 7.

#### Cần lưu ý gì khi dùng báo cáo này (HT-KT-248)?
Mã tài khoản 133 được viết cứng trong logic truy vấn dữ liệu báo cáo Sổ theo dõi thuế giá trị gia tăng. Hệ thống không thể thay đổi tài khoản thuế GTGT nếu cấu hình thay đổi hoặc sử dụng cho các loại tài khoản khác nhau. Xem mục 13.

#### Vì sao số dư đầu kỳ khác với số dư cuối kỳ của kỳ trước?
Hệ thống tính số dư đầu kỳ dựa trên tổng các dòng phát sinh có trạng thái đã ghi sổ trong khoảng thời gian trước ngày bắt đầu chọn trong bộ lọc.

#### Vì sao báo cáo thiếu dòng?
Báo cáo không có dòng tổng riêng và không có dòng tổng cho số dư cuối kỳ.

#### Vì sao số dư đầu kỳ khác với số dư cuối kỳ của kỳ trước?
Số dư đầu kỳ được tính dựa trên tổng các dòng phát sinh của các tài khoản thuộc loại 133 (Thuế giá trị gia tăng được khấu trừ) tính đến ngày trước ngày bắt đầu chọn trong bộ lọc.

#### Dòng tổng của báo cáo có khác với số dư cuối kỳ không?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
| Mã | Phát hiện | Ảnh hưởng | Mức | Mức tin cậy |
|---|---|---|---|---|
| HT-KT-248 | Mã tài khoản 133 được viết cứng trong logic truy vấn dữ liệu báo cáo Sổ theo dõi thuế giá trị gia tăng. | Hệ thống không thể thay đổi tài khoản thuế GTGT nếu cấu hình thay đổi hoặc sử dụng cho các loại tài khoản khác nhau. | Cao | [Code] |

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
