---
title: UNC - NCB (A5)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_account_reports:action_print_unc_ncb_a5_template_pdf
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# UNC - NCB (A5)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo UNC - NCB (A5) dùng để theo dõi và đối chiếu số dư giữa các loại khoản vay. Nhân viên kế toán sử dụng báo cáo này để kiểm tra tính chính xác của dữ liệu từ các chứng từ liên quan đến khoản vay. Báo cáo lấy số liệu từ các chứng từ kế toán và dữ liệu phát sinh trong kỳ.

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
- Các dòng dữ liệu thuộc các loại tài khoản được cấu hình trong hệ thống.
- Dữ liệu được lọc theo công ty (`company`), khoảng thời gian (`date`), và trạng thái của bút toán.
- Các dòng không thuộc loại tài khoản cần báo cáo hoặc không nằm trong khoảng thời gian chọn sẽ bị loại bỏ.
- Dữ liệu được lấy từ các bút toán có trạng thái đã được xác nhận hoặc đã ghi sổ [?].

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị các thông tin liên quan đến các khoản vay và các nghiệp vụ phát sinh liên quan đến các khoản vay này. Báo cáo được chia thành các khối dữ liệu để người dùng dễ dàng theo dõi.

Thứ tự sắp xếp của báo cáo được quy định như sau:
- Các dòng dữ liệu được sắp xếp theo thứ tự thời gian phát sinh.
- Các dòng tổng được hiển thị sau mỗi nhóm dữ liệu hoặc tại cuối báo cáo tùy theo cấu trúc nhóm.

Các dòng tổng nằm ở vị trí cuối của mỗi nhóm dữ liệu để tổng hợp số dư và phát sinh của nhóm đó.

## 7. Các cột
Không có cột khai báo tĩnh [?]. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
| :--- | :--- | :--- | :--- | :--- | :--- |
| - | - | - | - | - | - |

Chưa xác định [?] vì không có cột khai báo tĩnh. Cần mở mẫu để đối chiếu.

Ví dụ số liệu minh họa:

| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
| :--- | :--- | :--- | :--- | :--- | :--- |
| - | - | - | - | - | - |

Chưa xác định [?] vì không có cột khai báo tĩnh. Cần mở diện mẫu để đối chiếu.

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
