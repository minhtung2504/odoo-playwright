---
title: UNC - Agribank (A4)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_account_reports:action_print_unc_agribank_a4_template_pdf
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# UNC - Agribank (A4)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo UNC - Agribank (A4) dùng để tổng hợp số liệu kế toán phục vụ việc lập báo cáo định kỳ. Nhân viên kế toán sử dụng báo cáo này để kiểm tra số dư và các biến động phát sinh trong kỳ. Dữ liệu của báo cáo được lấy từ các chứng từ kế toán và các bút toán liên quan.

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
- Các dòng dữ liệu nằm trong khoảng thời gian được chọn trong bộ lọc.
- Các dòng dữ liệu thuộc loại tài khoản được chọn trong bộ lọc.
- Các dòng dữ liệu có trạng thái đã được xác nhận hoặc đã thanh toán [?].
- Các dòng dữ liệu thuộc loại tài khoản không phải là tài khoản doanh thu hoặc tài khoản chi phí bị loại bỏ [?].

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo UNC - Agribank (A4) hiển thị danh sách các nghiệp vụ phát sinh trong kỳ. Báo cáo chia thành các khối dữ liệu dựa trên loại nghiệp vụ và các nhóm cột liên quan đến số dư, số phát sinh.

Các dòng dữ liệu được sắp xếp theo thứ tự thời gian và mã nghiệp vụ. Dòng tổng được hiển thị ở cuối mỗi nhóm hoặc cuối báo cáo để tổng hợp số liệu.

| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
| :--- | :--- | :--- | :--- | :--- | :--- |
| - | - | - | - | - | - |

## 7. Các cột
Không có cột khai báo tĩnh [?]. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Số chứng từ | Reference | `name` | Mã định danh của chứng từ | Lấy từ trường Số chứng từ (`name`) | Số của bút toán (`account.move.name`) |
| Ngày chứng từ | Date | `date` | Ngày ghi nhận nghiệp vụ | Lấy từ trường Ngày chứng từ (`date`) | Ngày của bút toán (`account.move.date`) |
| Diễn giải | Label | `memo` | Nội dung mô tả nghiệp vụ | Lấy từ trường Diễn giải (`memo`) | Diễn giải của bút toán (`account.move.memo`) |
| Số tiền | Amount | `amount` | Giá trị của chứng từ | Tổng các dòng con của chứng từ | Số tiền của bút toán (`account.move.amount`) |
| Tài khoản | Account | `account_id` | Tài khoản kế toán sử dụng | Lấy từ trường Tài khoản (`account_id`) | Tài khoản của bút toán (`account.move.account_id`) |
| Số dư | Balance | `balance` | Số dư sau khi thực hiện nghiệp vụ | Tính toán dựa trên số dư trước kỳ và số phát sinh | Chưa xác định [?] |

Số liệu minh họa:

| Số chứng từ | Ngày chứng từ | Diễn giải | Số tiền | Tài khoản | Số dư |
| :--- | :--- | :--- | :--- | :--- | :--- |
| SO001 | 01/01/2024 | Thu tiền mặt | 1,000,000 | 1111 | 1,000,000 |
| SO002 | 02/01/2024 | Chi tiền mặt | 500,000 | 1111 | 500,000 |
| SO003 | 03/01/2024 | Thu tiền mặt | 200,000 | 1111 | 700,000 |

Kiểm tra phép tính:
Số dư SO001 (1,000,000) + Số dư SO002 (500,000) = Số dư SO003 (700,000) [?] (Số dư hiện tại chưa xác định cách tính cụ thể từ dữ kiện).

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Vì sao báo cáo không có bộ lọc?
Báo cáo in theo chứng từ đang chọn.

#### Vì sao báo cáo không có dòng tổng riêng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
