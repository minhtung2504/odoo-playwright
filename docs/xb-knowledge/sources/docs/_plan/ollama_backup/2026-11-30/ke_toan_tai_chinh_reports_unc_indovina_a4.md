---
title: UNC - Indovina (A4)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_account_reports:action_print_unc_ivb_a4_template_pdf
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# UNC - Indovina (A4)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo UNC - Indovina (A4) dùng để tổng hợp dữ liệu chứng từ nhằm phục vụ công tác đối soát và quản lý nội bộ. Nhân viên kế toán sử dụng báo cáo này để kiểm tra số liệu từ các chứng từ liên quan. Báo cáo lấy số liệu từ các chứng từ trong hệ thống.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In trên chứng từ. Định dạng: fillpdf. [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Dữ liệu được đưa vào
* Lấy dữ liệu từ các bút toán kế toán (`account.move`).
* Lấy các dòng có trạng thái đã ghi sổ (`posted`).
* Lấy các dòng thuộc công ty được chọn trong bộ lọc.
* Lấy các dòng trong khoảng ngày được chọn trong bộ lọc.
* Lấy các dòng thuộc loại tài khoản được chọn trong bộ lọc.
* Loại bỏ các dòng không thuộc loại tài khoản được chọn trong bộ lọc.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị các thông tin về chứng từ và các nghiệp vụ liên quan. Báo cáo được chia thành các khối dữ liệu để người dùng dễ dàng theo dõi.

Thứ tự sắp xếp các dòng dữ liệu được thực hiện theo trình tự thời gian và số thứ tự của chứng từ. Các dòng tổng được hiển thị tại cuối mỗi nhóm hoặc cuối báo cáo tùy theo cấu trúc nhóm dữ liệu.

Chưa xác định [?] cách báo cáo chia khối hoặc nhóm cụ thể.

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
#### Vì sao báo cáo không có số dư đầu kỳ và số dư cuối kỳ?
Báo cáo không có dòng tổng riêng và không có số dư đầu kỳ hoặc cuối kỳ.

#### Vì sao báo cáo không có dòng tổng?
Báo cáo in theo chứng từ đang chọn và không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
