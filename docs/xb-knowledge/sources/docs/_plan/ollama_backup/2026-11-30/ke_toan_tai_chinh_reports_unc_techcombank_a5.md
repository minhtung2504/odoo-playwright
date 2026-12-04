---
title: UNC - Techcombank (A5)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_account_reports:action_print_unc_techcombank_a5_template_pdf
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# UNC - Techcombank (A5)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo UNC - Techcombank (A5) dùng để lập chứng từ ủy nhiệm chi theo mẫu quy định của ngân hàng Techcombank. Nhân viên kế toán sử dụng báo cáo này để đối soát dữ liệu và trích xuất thông tin từ các chứng từ kế toán liên quan. Báo cáo tổng hợp dữ liệu từ các chứng từ để phục vụ việc gửi giao dịch qua ngân hàng.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In trên chứng từ. Định dạng: fillpdf. [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Dữ liệu được đưa vào báo cáo bao gồm:
- Dữ liệu lấy từ các bút toán kế toán (`account.move`).
- Các dòng dữ liệu thuộc công ty được chọn trong bộ lọc.
- Các dòng dữ liệu nằm trong khoảng ngày được chọn trong bộ lọc.
- Các dòng dữ liệu thuộc loại tài khoản được chọn trong bộ lọc.
- Các dòng dữ liệu có trạng thái được chọn trong bộ lọc.
- Các dòng dữ liệu không thuộc loại tài khoản được chọn trong bộ lọc bị loại bỏ.
- Các dòng dữ liệu không thuộc công ty được chọn trong bộ lọc bị loại bỏ.
- Các dòng dữ liệu không nằm trong khoảng ngày được chọn trong bộ lọc bị loại bỏ.
- Các dòng dữ liệu không thuộc trạng thái được chọn trong bộ lọc bị loại bỏ.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị các thông tin liên quan đến chứng từ UNC của Techcombank. Báo cáo được chia thành các nhóm dữ liệu để người dùng dễ dàng theo dõi.

Thứ tự sắp xếp các dòng dữ liệu dựa trên các tiêu chí sau:
- Ngày chứng từ: Sắp xếp theo thời gian phát sinh.
- Số chứng từ: Sắp xếp theo thứ tự tăng dần.
- Số tiền: Sắp xếp theo giá trị giao dịch.

Các dòng tổng được hiển thị tại vị trí sau:
- Dòng tổng nằm ở cuối mỗi nhóm dữ liệu.
- Dòng tổng hiển thị tổng cộng của các dòng thuộc nhóm đó.

## 7. Các cột
Không có cột khai báo tĩnh [?]. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

Số dư đầu kỳ: Không có.
Số dư cuối kỳ: Không có.

## 9. Ví dụ
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Số chứng từ | Reference | `name` | Mã định danh của chứng từ | Lấy từ trường Số chứng từ (`name`) | Số của bút toán (`account.move.name`) |
| Ngày chứng từ | Date | `date` | Ngày lập chứng từ | Lấy từ trường Ngày chứng từ (`date`) | Ngày của bút toán (`account.move.date`) |
| Diễn giải | Label | `memo` | Nội dung diễn giải | Lấy từ trường Diễn giải (`memo`) | Diễn giải của bút toán (`account.move.memo`) |
| Số tiền | Amount | `amount` | Giá trị của chứng từ | Lấy từ trường Số tiền (`amount`) | Số tiền của bút toán (`account.move.amount`) |
| Tài khoản | Account | `account_id` | Tài khoản kế toán | Lấy từ trường Tài khoản (`account_id`) | Tài khoản của bút toán (`account.move.account_id`) |

Số liệu minh họa:

| Số chứng từ | Ngày chứng từ | Diễn giải | Số tiền | Tài khoản |
| :--- | :--- | :--- | :--- | :--- |
| INV/2023/001 | 01/01/2023 | Thanh toán tiền hàng | 1.000.000 | 1121 |
| INV/2023/002 | 02/01/2023 | Thu tiền khách hàng | 500.000 | 1121 |
| **Tổng cộng** | | | **1.500.000** | |

Kiểm tra phép tính:
1.000.000 + 500.000 = 1.500.000

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Vì sao báo cáo thiếu dòng tổng và số dư?
Báo cáo không có dòng tổng riêng và không có số dư đầu kỳ hoặc cuối kỳ.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
