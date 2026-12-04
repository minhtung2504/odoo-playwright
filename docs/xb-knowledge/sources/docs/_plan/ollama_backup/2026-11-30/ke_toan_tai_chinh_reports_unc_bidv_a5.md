---
title: UNC - BIDV (A5)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_account_reports:action_print_unc_bidv_a5_template_pdf
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# UNC - BIDV (A5)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo UNC - BIDV (A5) dùng để theo dõi và quản lý các chứng từ nghiệp vụ phát sinh trong hệ thống. Nhân viên kế toán sử dụng báo cáo này để đối soát dữ liệu và lập báo cáo định kỳ. Dữ liệu báo cáo được trích xuất từ các chứng từ kế toán liên quan.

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
- Các dòng dữ liệu không thuộc các loại tài khoản được chọn trong bộ lọc bị loại bỏ.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị danh sách các chứng từ không thanh toán. Báo cáo chia thành các nhóm dữ liệu dựa trên loại chứng từ và trạng thái thanh toán.

Thứ tự sắp xếp mặc định theo ngày chứng từ. Các dòng tổng được hiển thị sau mỗi nhóm chứng từ để tổng hợp số dư và số phát sinh của nhóm đó.

## 7. Các cột
Không có cột khai báo tĩnh [?]. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Số chứng từ | Reference | `name` | Mã định danh của chứng từ | Lấy từ trường Số chứng từ (`name`) | Số của bút toán (`name`) |
| Ngày chứng từ | Date | `date` | Ngày ghi nhận nghiệp vụ | Lấy từ trường Ngày chứng từ (`date`) | Ngày của bút toán (`date`) |
| Số tiền | Amount | `amount` | Giá trị của chứng từ | Lấy từ trường Số tiền (`amount`) | Số tiền của bút toán (`amount`) |
| Số dư | Balance | `balance` | Số dư tại thời điểm hiện tại | Tổng cộng các dòng phát sinh | Số dư của bút toán (`balance`) |
| Số dư (không hiện) | Balance | `balance` | Số dư tại thời điểm hiện tại | Tổng cộng các dòng phát sinh | Số dư của bút toán (`balance`) |

*Lưu ý: Cột Số dư (không hiện) bị ẩn.*

Số liệu minh họa:

| Số chứng từ | Ngày chứng từ | Số tiền | Số dư |
| :--- | :--- | :--- | :--- |
| UN001 | 01/01/2024 | 100.000 | 100.000 |
| UN002 | 02/01/2024 | 50.000 | 150.000 |
| UN003 | 03/01/2024 | 20.000 | 170.000 |

Kiểm tra phép tính:
100.000 + 50.000 = 150.000
150.000 + 20.000 = 170.000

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
