---
title: Progress Billing
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: odoo_customer_progress_billing:customer_progress_billing_custom
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Progress Billing

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Thanh toán theo tiến độ được sử dụng để theo dõi và quản lý các khoản thanh toán dựa trên tiến độ hoàn thành công việc của khách hàng. Bộ phận kế toán và quản lý dự án sử dụng báo cáo này để đối chiếu số liệu thực tế với các mốc thanh toán đã thỏa thuận. Dữ liệu báo cáo được trích xuất từ các bút toán liên quan đến việc thanh toán tiến độ.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Mức tin cậy: [Code]

Báo cáo Progress Billing được thiết lập với các đặc điểm sau:

- Báo cáo được trích xuất từ dữ liệu của Bút toán.
- Hệ thống duyệt qua danh sách các Bút toán được chọn để tạo dòng cho báo cáo.
- Các dòng dữ liệu được hiển thị dựa trên danh sách Bút toán trong mẫu in.
- Báo cáo không có bộ lọc.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Mức tin cậy: [Code]

### Cấu trúc báo cáo và thứ tự sắp xếp

Báo cáo Progress Billing hiển thị danh sách các chứng từ được chọn.

#### Phần đầu
Phần đầu của báo cáo bao gồm các hàng tiêu đề cột và các ô gộp.

#### Phần thân
Phần thân báo cáo hiển thị danh sách các chứng từ dựa trên vòng lặp qua các bản ghi được chọn. Thứ tự hiển thị của các dòng là thứ tự của chứng từ được chọn.

#### Phần cuối
Chưa xác định [?].

## 7. Các cột
Không có cột khai báo tĩnh [?]. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Mức tin cậy: [Code]

### Báo cáo Progress Billing

Báo cáo Progress Billing hiển thị thông tin thanh toán theo tiến độ của khách hàng.

#### Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Chưa lập ví dụ vì chưa trích được bảng cột [?]. Chạy report_template_extract.py --all-print rồi viết lại.

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Vì sao báo cáo không có dòng tổng?
Báo cáo không có dòng tổng riêng vì báo cáo in theo chứng từ đang chọn.

#### Vì sao báo cáo không có số dư đầu kỳ và cuối kỳ?
Báo cáo không có dòng tổng riêng vì báo cáo in lặp theo chứng từ đang chọn.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
