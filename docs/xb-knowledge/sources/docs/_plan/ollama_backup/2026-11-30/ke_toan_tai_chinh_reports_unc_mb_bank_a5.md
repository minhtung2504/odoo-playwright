---
title: UNC - MB Bank (A5)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_account_reports:action_print_unc_mb_bank_a5_template_pdf
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# UNC - MB Bank (A5)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo UNC - MB Bank (A5) dùng để lập báo cáo ủy nhiệm chi cho ngân hàng MB Bank. Nhân viên kế toán sử dụng báo cáo này để đối soát dữ liệu từ các chứng từ thanh toán và chuyển khoản. Báo cáo lấy số liệu từ các chứng từ liên quan đến giao dịch ngân hàng.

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
- Các dòng dữ liệu có loại tài khoản thuộc loại được chọn trong bộ lọc.
- Các dòng dữ liệu có trạng thái là "Đã ghi sổ" (`posted`).
- Các dòng dữ liệu có loại bút toán là "Phát sinh" (`move_type` khác `payment` hoặc `entry` tùy thuộc vào cấu hình hệ thống [?]).

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu bằng phần thông tin chung và các tiêu đề cột. Nội dung báo cáo được chia thành các khối dữ liệu theo từng loại nghiệp vụ. Các dòng dữ liệu được sắp xếp theo thứ tự thời gian và mã định danh của chứng từ. Dòng tổng được hiển thị ở cuối mỗi nhóm hoặc cuối báo cáo tùy theo cấu hình hiển thị.

## 7. Các cột
Không có cột khai báo tĩnh [?]. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.
Không có số dư đầu kỳ.
Không có số dư cuối kỳ.

## 9. Ví dụ
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
| :--- | :--- | :--- | :--- | :--- | :--- |
| - | - | - | - | - | - |

Chưa xác định [?] vì không có cột khai báo tĩnh. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Vì sao báo cáo không có số dư đầu kỳ và cuối kỳ?
Báo cáo không có dòng tổng riêng, không có số dư đầu kỳ và không có số dư cuối kỳ.

#### Vì sao báo cáo không có dòng tổng?
Bản báo cáo này không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
