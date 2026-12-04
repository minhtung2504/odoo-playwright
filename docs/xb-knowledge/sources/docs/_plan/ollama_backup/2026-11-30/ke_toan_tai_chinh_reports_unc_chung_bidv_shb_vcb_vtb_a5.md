---
title: UNC chung (BIDV, SHB, VCB, VTB) (A5)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_account_reports:action_print_unc_dungchung_a5_template_pdf
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# UNC chung (BIDV, SHB, VCB, VTB) (A5)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo UNC chung (BIDV, SHB, VCB, VTB) (A5) dùng để tổng hợp và theo dõi các khoản thanh toán không chuyển tiền hoặc các giao dịch chuyển tiền chung giữa các ngân hàng. Nhân viên kế toán sử dụng báo cáo này để đối soát số dư và kiểm tra các bút toán phát sinh từ các chứng từ thanh toán. Số liệu trong báo cáo được trích xuất từ các chứng từ thanh toán và các bút toán liên quan đến các ngân hàng được chỉ định.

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
- Dữ liệu từ các bút toán kế toán (`account.move`).
- Các bút toán thuộc công ty được chọn trong bộ lọc.
- Các bút toán có ngày hạch toán nằm trong khoảng ngày được chọn.
- Các bút toán có loại tài khoản thuộc loại tài khoản vay.
- Các bút toán có trạng thái đã được xác nhận.
- Các bút toán có loại tài khoản không thuộc loại tài khoản vay bị loại bỏ.
- Các bút toán có trạng thái dự thảo bị loại bỏ.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Mức tin cậy: [?]

### Cấu trúc báo cáo và thứ tự sắp xếp

Báo cáo hiển thị danh sách các chứng từ chuyển tiền chung. Báo cáo được chia thành các khối dữ liệu dựa trên loại chứng từ và trạng thái thanh toán.

Thứ tự sắp xếp mặc định theo thời gian phát sinh của chứng từ. Các dòng tổng được hiển thị ở cuối mỗi nhóm chứng từ để tổng hợp số dư và số phát sinh.

Các thành phần chính của báo cáo bao gồm:
*   Khối thông tin chung: Hiển thị các thông tin cơ bản của chứng từ.
*   Khối chi tiết phát sinh: Hiển thị các dòng nghiệp vụ phát sinh trong kỳ.
*   Khối tổng hợp: Hiển thị dòng tổng của từng nhóm chứng từ.

Chưa xác định [?] cách phân nhóm cụ thể của báo cáo này.

## 7. Các cột
Không có cột khai báo tĩnh [?]. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Số chứng từ | Reference | `name` | Mã định danh của chứng từ | Lấy từ trường Số chứng từ | Số của bút toán (`name`) |
| Ngày chứng từ | Date | `date` | Ngày lập chứng từ | Lấy từ trường Ngày chứng từ | Ngày của bút toán (`date`) |
| Số tiền | Amount | `amount` | Giá trị của chứng từ | Lấy từ trường Số tiền | Số tiền của bút toán (`amount`) |
| Số dư | Balance | `balance` | Số dư tại thời điểm báo cáo | Tổng cộng lũy kế | Số dư của bút toán (`balance`) |

Số liệu minh họa:

| Số chứng từ | Ngày chứng từ | Số tiền | Số dư |
| :--- | :--- | :--- | :--- |
| UNC001 | 01/01/2024 | 100.000.000 | 100.000.000 |
| UNC002 | 02/01/2024 | 50.000.000 | 150.000.000 |
| UNC003 | 03/01/2024 | 20.000.000 | 170.000.000 |

Kiểm tra phép tính:
100.000.000 + 50.000.000 = 150.000.000
150.000.000 + 20.000.000 = 170.000.000

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Vì sao báo cáo không có dòng tổng?
Báo cáo không có dòng tổng riêng vì hệ thống không cấu hình dòng tổng cho báo cáo này.

#### Vì sao báo cáo in theo chứng từ đang chọn?
Báo cáo in theo chứng từ đang chọn vì hệ thống không có bộ lọc cho báo cáo này.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
