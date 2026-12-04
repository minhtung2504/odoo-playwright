---
title: Sổ chi tiết thuế GTGT được hoàn lại (S62-DN)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: S62-DN
report_id: l10n_vn_xb_account_reports_tt200:s62dn_report
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Sổ chi tiết thuế GTGT được hoàn lại (S62-DN)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo thuế → Sổ chi tiết thuế GTGT được hoàn lại (S62-DN).
- Ai mở được: Hiển thị đầy đủ tính năng kế toán.
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Sổ chi tiết thuế GTGT được hoàn lại (S62-DN) dùng để theo dõi và quản lý các khoản thuế giá trị gia tăng được hoàn lại trong kỳ kế toán. Nhân viên kế toán sử dụng báo cáo này để đối chiếu số liệu giữa tài khoản 133, 3331 và 112. Dữ liệu báo cáo được trích xuất từ các bút toán có trạng thái đã ghi sổ của các tài khoản bắt đầu bằng mã 133, 3331 và 112.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo thuế → Sổ chi tiết thuế GTGT được hoàn lại (S62-DN) | Hiển thị đầy đủ tính năng kế toán |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng màn hình báo cáo. Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc trên màn hình | Bật |
|---|---|
| Khoảng ngày | có |
| Sổ nhật ký | có |
| Mở rộng tất cả | không |
| So sánh kỳ | không |

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ các bút toán kế toán có trạng thái Đã ghi sổ.
*   Hệ thống lọc các bút toán thuộc các tài khoản có mã bắt đầu bằng 133, 3331 và 112.
*   Dữ liệu được lọc theo công ty và sổ nhật ký nếu người dùng chọn trong bộ lọc.
*   Dữ liệu được lọc trong khoảng thời gian từ ngày bắt đầu đến ngày kết thúc do người dùng chọn.
*   Hệ thống chỉ lấy dữ liệu nếu tài khoản có mã bắt đầu bằng 133 tồn tại trong hệ thống.
*   Các bút toán không thuộc các tài khoản 133, 3331, 112 hoặc không ở trạng thái Đã ghi sổ sẽ bị loại bỏ khỏi báo cáo.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu bằng các thông tin định danh và điều kiện lọc. Nội dung báo cáo được chia thành các nhóm dòng dựa trên các bút toán phát sinh trong kỳ.

Thứ tự sắp xếp các dòng dữ liệu dựa trên ngày tháng của bút toán.

Dòng tổng nằm ở cuối báo cáo.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Chứng từ - Số hiệu | Chứng từ - Số hiệu | `voucher_number` | Số hiệu của chứng từ. | Lấy từ trường Số hiệu của chứng từ (account.move.name). | Số hiệu của chứng từ (account.move.name) | [Code] |
| Chứng từ - Ngày, tháng | Chứng từ - Ngày, tháng | `voucher_date` | Ngày lập chứng từ. | Lấy từ trường Ngày của chứng từ (account.move.date). | Ngày của chứng từ (account.move.date) | [Code] |
| Diễn giải | Diễn giải | `description` | Nội dung diễn giải của chứng từ. | Lấy từ trường Diễn giải của chứng từ (account.move.description). | Diễn giải của chứng từ (account.move.description) | [Code] |
| Số thuế GTGT được hoàn lại | Số thuế GTGT được hoàn lại | `vat_refundable` | Số thuế GTGT được hoàn lại. | Tính bằng tổng giá trị nhỏ nhất giữa số dư Nợ/Có của tài khoản 133 và số dư Nợ/Có của tài khoản 3331 trong cùng một bút toán. Lấy từ trường Số thuế GTGT được hoàn lại (account.move.line.debit/credit). | Số thuế GTGT được hoàn lại (account.move.line.debit/credit) | [Code] |
| Số thuế GTGT đã hoàn lại | Số thuế GTGT đã hoàn lại | `vat_refunded` | Số thuế GTGT đã hoàn lại. | Chưa xác định [?]. | Số thuế GTGT đã hoàn lại (account.move.line.debit/credit) | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Số dư đầu kỳ
Không có dòng tổng riêng.

Số dư cuối kỳ
Không có dòng tổng riêng.

Dòng tổng
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo này hiển thị chi tiết các bút toán liên quan đến số thuế GTGT được hoàn lại. Người dùng có thể xem báo cáo tại đường dẫn: Kế toán → Báo cáo → Báo cáo thuế → Sổ chi tiết thuế GTGT được hoàn lại (S62-DN).

#### Cấu trúc báo cáo
Báo cáo bao gồm các cột thông tin sau:

| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Chứng từ - Số hiệu | Chứng từ - Số hiệu | Số hiệu của chứng từ | Số hiệu của chứng từ. | Lấy từ trường Số hiệu của chứng từ (account.move.name). | Số hiệu của chứng từ (account.move.name) | [Code] |
| Chứng từ - Ngày, tháng | Chứng từ - Ngày, tháng | Ngày của chứng từ | Ngày lập chứng từ. | Lấy từ trường Ngày của chứng từ (account.move.date). | Ngày của chứng từ (account.move.date) | [Code] |
| Diễn giải | Diễn giải | Diễn giải của chứng từ | Nội dung diễn giải của chứng từ. | Lấy từ trường Diễn giải của chứng từ (account.move.description). | Diễn giải của chứng từ (account.move.description) | [Code] |
| Số thuế GTGT được hoàn lại | Số thuế GTGT được hoàn lại | Số thuế GTGT được hoàn lại | Số thuế GTGT được hoàn lại. | Tính bằng tổng giá trị nhỏ nhất giữa số dư Nợ/Có của tài khoản 133 và số dư Nợ/Có của tài khoản 3331 trong cùng một bút toán. Lấy từ trường Số thuế GTGT được hoàn lại (account.move.line.debit/credit). | Số thuế GTGT được hoàn lại (account.move.line.debit/credit) | [Code] |
| Số thuế GTGT đã hoàn lại | Số thuế GTGT đã hoàn lại | Số thuế GTGT đã hoàn lại | Số thuế GTGT đã hoàn lại. | Chưa xác định [?]. | Số thuế GTGT đã hoàn lại (account.move.line.debit/credit) | [?] |

#### Ví dụ
Ví dụ số liệu minh họa cho báo cáo:

| Chứng từ - Số hiệu | Chứng từ - Ngày, tháng | Diễn giải | Số thuế GTGT được hoàn lại | Số thuế GTGT đã hoàn lại |
|---|---|---|---|---|
| HD001 | 01/01/2024 | Hoàn thuế kỳ 1 | 100.000 | 0 |
| HD002 | 02/01/2024 | Hoàn thuế kỳ 2 | 200.000 | 50.000 |
| HD003 | 03/01/2024 | Hoàn thuế kỳ 3 | 300.000 | 100.000 |

Kiểm tra phép tính:
100.000 + 200.000 = 300.000 (Tổng số thuế được hoàn lại của HD001 và HD002)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo thuế → Sổ chi tiết thuế GTGT được hoàn lại (S62-DN) | Hiển thị đầy đủ tính năng kế toán |

## 12. Hỏi đáp
#### Cột Số thuế GTGT được hoàn lại lấy từ đâu?
Tính bằng tổng giá trị nhỏ nhất giữa số dư Nợ/Có của tài khoản 133 và số dư Nợ/Có của tài khoản 3331 trong cùng một bút toán. Lấy từ trường Số thuế GTGT được hoàn lại (account.move.line.debit/credit). Nguồn: Số thuế GTGT được hoàn lại. Xem mục 7.

#### Cột Chứng từ - Số hiệu lấy từ đâu?
Lấy từ trường Số hiệu của chứng từ (account.move.name). Nguồn: Số hiệu của chứng từ. Xem mục 7.

#### Cột Chứng từ - Ngày, tháng lấy từ đâu?
Lấy từ trường Ngày của chứng từ (account.move.date). Nguồn: Ngày của chứng từ. Xem mục 7.

#### Cột Diễn giải lấy từ đâu?
Lấy từ trường Diễn giải của chứng từ (account.move.description). Nguồn: Diễn giải của chứng từ. Xem mục 7.

#### Vì sao báo cáo Sổ chi tiết thuế GTGT được hoàn lại (S62-DN) không có dòng tổng?
Báo cáo không có dòng tổng riêng cho Số dư đầu kỳ, Số dư cuối kỳ và Dòng tổng.

#### Vì sao báo cáo Sổ chi tiết thuế GTGT được hoàn loại lại không có dòng tổng?
Báo cáo không thực hiện hiển thị dòng tổng riêng cho Số dư đầu kỳ, Số các kỳ cuối kỳ và Dòng tổng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
