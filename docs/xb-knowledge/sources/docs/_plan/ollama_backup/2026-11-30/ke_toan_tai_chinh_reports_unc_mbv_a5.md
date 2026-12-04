---
title: UNC - MBV (A5)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_account_reports:action_print_unc_mbv_a5_template_pdf
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# UNC - MBV (A5)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo UNC - MBV (A5) dùng để tổng hợp dữ liệu cho các nghiệp vụ liên quan đến chứng từ. Nhân viên kế toán sử dụng báo cáo này để theo dõi và đối soát số liệu từ các chứng từ phát sinh trong hệ thống.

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
- Các dòng dữ liệu thuộc các loại tài khoản vay và loại tài khoản tiền gửi.
- Các bút toán có trạng thái đã xác nhận (`posted`).
- Dữ liệu được lọc theo công ty, khoảng thời gian và loại tài khoản.
- Các bút toán không thuộc loại tài khoản vay hoặc tiền gửi bị loại bỏ.
- Các bút toán chưa được xác nhận bị loại bỏ.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị danh sách các chứng từ không thanh toán (Uncollected) và các biến động liên quan đến các khoản vay (MBV).

Báo cáo được chia thành các nhóm nội dung sau:
*   Nhóm thông tin chung: Hiển thị các thông tin cơ bản của chứng từ.
*   Nhóm biến động: Hiển thị các dòng phát sinh và số dư.

Thứ tự sắp xếp mặc định của báo cáo là theo ngày chứng từ.

Dòng tổng được hiển thị ở cuối mỗi nhóm nội dung.

## 7. Các cột
Không có cột khai báo tĩnh [?]. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Số chứng từ (Số chứng từ) | Đối tác (Đối tác) | Số tiền (Số tiền) |
| :--- | :--- | :--- |
| INV/2023/001 | Công ty A | 1.000.000 |
| INV/2023/002 | Công ty B | 500.000 |
| INV/2023/003 | Công ty A | 200.000 |

Phép tính kiểm tra:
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
