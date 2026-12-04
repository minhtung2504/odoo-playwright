---
title: UNC - PGBank (A5)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_account_reports:action_print_unc_pg_bank_a5_template_pdf
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# UNC - PGBank (A5)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo UNC - PGBank (A5) dùng để theo dõi và đối soát các giao dịch chuyển khoản từ ngân hàng PGBank. Nhân viên kế toán sử dụng báo cáo này để kiểm tra số dư và các dòng phát sinh từ các chứng từ chuyển khoản. Dữ liệu báo cáo được lấy từ các chứng từ chuyển khoản và các bút toán liên quan trong hệ thống.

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
- Các dòng dữ liệu có loại tài khoản thuộc loại được chọn trong bộ lọc.
- Các dòng dữ liệu có trạng thái đã được xác nhận hoặc đã được thanh toán [?].
- Các dòng dữ liệu thuộc loại tài khoản không phải là tài khoản doanh thu hoặc tài khoản chi phí bị loại bỏ [?].

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo UNC - PGBank (A5) hiển thị danh sách các chứng từ phát sinh. Báo cáo được chia thành các nhóm dữ liệu dựa trên loại chứng từ và các dòng tổng hợp được đặt tại cuối mỗi nhóm để tổng hợp số dư hoặc số phát sinh. Thứ tự sắp xếp mặc định theo thời gian và số chứng từ.

Báo cáo bao gồm các thành phần chính:
- Danh sách chứng từ: Hiển thị chi tiết các dòng nghiệp vụ phát sinh trong kỳ.
- Dòng tổng: Hiển thị tổng cộng cho từng nhóm hoặc tổng cộng toàn bộ báo cáo.

Thứ tự sắp xếp của báo cáo chưa xác định [?].

## 7. Các cột
Không có cột khai báo tĩnh [?]. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Số chứng từ | Reference | `name` | Mã định danh của chứng từ | Lấy từ trường Số chứng từ (`name`) | Số của bút toán (`name`) |
| Ngày chứng từ | Date | `date` | Ngày lập chứng từ | Lấy từ trường Ngày chứng từ (`date`) | Ngày của bút toán (`date`) |
| Số tiền | Amount | `amount` | Giá trị tiền của chứng từ | Lấy từ trường Số tiền (`amount`) | Số tiền của bút toán (`amount`) |
| Số dư | Balance | `balance` | Số dư tại thời điểm hiện tại | Tính toán dựa trên số dư lũy kế | Số dư của bút toán (`balance`) |
| Nội dung | Description | `memo` | Diễn giải nội dung | Lấy từ trường Nội dung (`memo`) | Nội dung của bút toán (`memo`) |
| Mã loại | Type | `type` | Loại chứng từ | Lấy từ trường Mã loại (`type`) | Loại của bút toán (`type`) |

Số liệu minh họa:

| Số chứng từ | Ngày chứng từ | Số tiền | Số dư | Nội dung | Mã loại |
| :--- | :--- | :--- | :--- | :--- | :--- |
| UN001 | 01/01/2024 | 100.000 | 100.000 | Thanh toán tiền hàng | Thu |
| UN002 | 02/01/2024 | 50.000 | 150.000 | Thu tiền mặt | Thu |
| UN003 | 03/01/2024 | 20.000 | 130.000 | Chi trả dịch vụ | Chi |

Kiểm tra phép tính:
100.000 + 50.000 = 150.000 (Số dư của UN002)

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
