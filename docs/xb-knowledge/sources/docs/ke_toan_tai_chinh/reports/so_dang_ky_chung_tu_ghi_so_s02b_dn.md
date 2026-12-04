---
title: Sổ Đăng ký Chứng từ ghi sổ (S02b-DN)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: S02b-DN
report_id: l10n_vn_xb_account_reports_tt200:s02bdn_report
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Sổ Đăng ký Chứng từ ghi sổ (S02b-DN)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo tổng hợp → Sổ Đăng ký Chứng từ ghi sổ (S02b-DN).
- Ai mở được: Hiển thị đầy đủ tính năng kế toán.
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Sổ Đăng ký Chứng từ ghi sổ (S02b-DN) được sử dụng để theo dõi và liệt kê chi tiết các bút toán phát sinh trong kỳ kế toán. Báo cáo này phục vụ cho kế toán viên trong việc kiểm tra tính chính xác của các bút toán đã ghi sổ và đối chiếu dữ liệu. Dữ liệu báo cáo được lấy từ các bút toán của chứng từ kế toán.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo tổng hợp → Sổ Đăng ký Chứng từ ghi sổ (S02b-DN) | Hiển thị đầy đủ tính năng kế toán |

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
*   Dữ liệu được lấy từ các bút toán kế toán (`account.move.line`) thuộc các công ty được chọn trong bộ lọc.
*   Hệ thống lọc các dòng dựa trên các điều kiện từ bộ lọc của người dùng (khoảng ngày, loại tài khoản, v.v.) và bổ sung điều kiện thuộc về công ty hiện tại.
*   Dữ liệu được kết hợp với thông tin từ các bút toán (`account.move`), tài khoản kế toán (`account.account`), sổ nhật ký (`account.journal`) và đối tác (`res.partner`).
*   Các dòng có cả số dư Nợ và Số dư Có đều bằng 0 sẽ bị loại bỏ khỏi báo cáo.
*   Dữ liệu được sắp xếp theo Ngày, Mã bút toán và ID của dòng bút toán.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu bằng các thông tin định danh và thời gian của bút toán. Nội dung báo cáo được nhóm theo từng bút toán (Move), trong đó mỗi bút toán bao gồm các dòng định khoản liên quan.

Thứ tự sắp xếp dữ liệu dựa trên các tiêu chí sau:
1. Ngày hạch toán.
2. Mã số bút toán.
3. ID của dòng hạch toán.

Dòng tổng của mỗi bút toán nằm ở cuối mỗi nhóm bút toán tương ứng.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Số hiệu | Số hiệu | `voucher_number` | Số hiệu của bút toán. | Lấy từ trường tên của bút toán. | Số hiệu của bút toán (account_move.name) | [Code] |
| Ngày tháng | Ngày tháng | `date` | Ngày của bút toán. | Lấy từ trường ngày của bút toán. | Ngày của bút toán (account_move.date) | [Code] |
| Diễn giải | Diễn giải | `description` | Diễn giải của bút toán. | Lấy từ trường tham chiếu của bút toán, nếu trống lấy từ trường diễn giải của bút toán, nếu trống lấy từ trường tên của bút toán. | Diễn giải của bút toán (account_move.ref, account_move_line.description, account_move.name) | [Code] |
| Tiền | Tiền | `amount` | Số tiền của bút toán. | Lấy từ trường nợ hoặc có của bút toán. | Số tiền của bút toán (account_move_line.debit, account_move_line.credit) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo Sổ Đăng ký Chứng từ ghi sổ (S02b-DN) hiển thị danh sách các bút toán kế toán. Người dùng có thể xem báo cáo này tại đường dẫn: Kế toán → Báo cáo → Báo cáo tổng hợp → Sổ Đăng ký Chứng từ ghi sổ (S02b-DN).

#### Cấu trúc báo cáo
Báo cáo bao gồm các cột sau:



#### Ví dụ
Ví dụ số liệu minh họa cho báo cáo:

| Số hiệu | Ngày tháng | Diễn giải | Tiền |
|---|---|---|---|
| SO001 | 01/01/2024 | Thu tiền khách hàng | 1000000 |
| SO002 | 02/01/2024 | Chi tiền lương | 500000 |
| SO003 | 03/01/2024 | Thuế GTGT | 200000 |

Kiểm tra phép tính: 1000000 + 500000 = 1500000

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo tổng hợp → Sổ Đăng ký Chứng từ ghi sổ (S02b-DN) | Hiển thị đầy đủ tính năng kế toán |

## 12. Hỏi đáp
#### Cột Tiền lấy từ đâu?
Lấy từ trường nợ hoặc có của bút toán. Nguồn: Số tiền của bút toán. Xem mục 7.

#### Cột Số hiệu lấy từ đâu?
Lấy từ trường tên của bút toán. Nguồn: Số hiệu của bút toán. Xem mục 7.

#### Cột Ngày tháng lấy từ đâu?
Lấy từ trường ngày của bút toán. Nguồn: Ngày của bút toán. Xem mục 7.

#### Cột Diễn giải lấy từ đâu?
Lấy từ trường tham chiếu của bút toán, nếu trống lấy từ trường diễn giải của bút toán, nếu trống lấy từ trường tên của bút toán. Nguồn: Diễn giải của bút toán. Xem mục 7.

#### Vì sao báo cáo thiếu dòng tổng?
Báo cáo không có dòng tổng riêng.

#### Vì sao báo cáo thiếu dòng số dư?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
