---
title: UNC - Vietcombank (A5)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_account_reports:action_print_unc_vcb_a5_template_pdf
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# UNC - Vietcombank (A5)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo UNC - Vietcombank (A5) dùng để lập chứng từ ủy nhiệm chi gửi ngân hàng Vietcombank. Nhân viên kế toán sử dụng báo cáo này để đối soát số liệu trước khi gửi đi. Dữ liệu báo cáo được lấy từ các chứng từ kế toán liên quan đến giao dịch ngân hàng.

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
- Các dòng dữ liệu có trạng thái đã được xác nhận hoặc đã thanh toán [?].
- Các dòng dữ liệu không thuộc loại tài khoản được chọn bị loại bỏ.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu bằng phần thông tin chung và các tiêu đề nhóm. Nội dung báo cáo được chia thành các khối dữ liệu theo thứ tự nghiệp vụ. Các dòng tổng được đặt tại cuối mỗi nhóm hoặc cuối báo cáo tùy theo cấu trúc của từng loại chứng từ.

Thứ tự sắp xếp các dòng dữ liệu dựa trên các tiêu chí lọc và nhóm của báo cáo. [?]

## 7. Các cột
Không có cột khai báo tĩnh [?]. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Số chứng từ | Reference | `name` | Mã định danh của chứng từ | Lấy từ trường Số chứng từ của bút toán | Số của bút toán (`name`) |
| Ngày chứng từ | Date | `date` | Ngày lập chứng từ | Lấy từ trường Ngày chứng từ của bút toán | Ngày của bút toán (`date`) |
| Diễn giải | Label | `label` | Nội dung mô tả chứng từ | Lấy từ trường Diễn giải của bút toán | Diễn giải của bút toán (`label`) |
| Số tiền | Amount | `amount` | Giá trị tiền của chứng từ | Lấy từ trường Số tiền của bút toán | Số tiền của bút toán (`amount`) |

Số liệu minh họa:

| Số chứng từ | Ngày chứng từ | Diễn giải | Số tiền |
| :--- | :--- | :--- | :--- |
| UN001 | 01/01/2024 | Thanh toán hóa đơn | 1.000.000 |
| UN002 | 02/01/2024 | Thanh toán tiền điện | 500.000 |
| UN003 | 03/01/2024 | Thanh toán tiền nước | 200.000 |

Kiểm tra phép tính:
1.000.000 + 500.000 + 200.000 = 1.700.000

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
