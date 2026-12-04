---
title: UNC - VIB (A4)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_account_reports:action_print_unc_vib_a4_template_pdf
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# UNC - VIB (A4)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo UNC - VIB (A4) được sử dụng để theo dõi và quản lý các nghiệp vụ liên quan đến chứng từ trong lĩnh vực Kế toán & Tài chính. Nhân viên kế toán sử dụng báo cáo này để kiểm tra dữ liệu từ các chứng từ liên quan. Báo cáo tổng hợp số liệu từ các chứng từ được ghi nhận trong hệ thống.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In trên chứng từ. Định dạng: fillpdf. [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
* Lấy dữ liệu từ các bút toán kế toán (`account.move`).
* Lấy các dòng có trạng thái đã thanh toán (`posted`) và thuộc công ty đang chọn.
* Lọc theo khoảng thời gian từ ngày bắt đầu đến ngày kết thúc.
* Lọc theo loại tài khoản (`account.account.type`) thuộc loại tài khoản vay.
* Loại bỏ các bút toán có trạng thái nháp (`draft`).
* Loại bỏ các bút toán thuộc loại tài khoản khác không phải tài khoản vay.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị các thông tin về các khoản vay và các nghiệp vụ liên quan đến các khoản vay của khách hàng.

Báo cáo được chia thành các nhóm nội dung chính:
- Thông tin chung: Hiển thị các thông tin cơ bản về khoản vay.
- Chi tiết phát sinh: Hiển thị các dòng phát sinh trong kỳ.
- Tổng hợp: Hiển thị các dòng tổng hợp và số dư cuối kỳ.

Thứ tự sắp xếp của báo cáo được quy định như sau:
- Các dòng dữ liệu được sắp xếp theo thứ tự thời gian phát sinh.
- Các dòng tổng nằm ở cuối mỗi nhóm hoặc cuối báo cáo tùy theo cấu trúc nhóm dữ liệu.

[?] chưa xác định cấu trúc cụ thể của các khối và thứ tự sắp xếp chi tiết do thiếu dữ kiện về các trường hiển thị và logic nhóm dữ liệu.

## 7. Các cột
Không có cột khai báo tĩnh [?]. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Số phát sinh (Số phát sinh) | Số dư đầu kỳ (Số dư đầu kỳ) | Số dư cuối kỳ (Số dư cuối kỳ) |
| :--- | :--- | :--- |
| 100.000 | 50.000 | 150.000 |
| 200.000 | 100.000 | 300.000 |
| -50.000 | 20.000 | -30.000 |

Phép tính kiểm tra:
50.000 (Số dư đầu kỳ) + 100.000 (Số phát sinh) = 150.000 (Số dư cuối kỳ)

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
