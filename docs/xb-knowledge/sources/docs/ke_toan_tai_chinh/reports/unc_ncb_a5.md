---
title: UNC - NCB (A5)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_account_reports:action_print_unc_ncb_a5_template_pdf
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# UNC - NCB (A5)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo UNC - NCB (A5) được sử dụng để lập chứng từ thanh toán theo mẫu quy định của ngân hàng. Nhân viên kế toán sử dụng báo cáo này để trích xuất dữ liệu từ các bút toán thanh toán nhằm phục vụ việc giao dịch với ngân hàng.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: [?]. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Mẫu in này được trích xuất từ loại chứng từ Thanh toán.

*   Hệ thống lấy dữ liệu từ model Thanh toán.
*   Mỗi chứng từ được chọn sẽ sinh ra các dòng dữ liệu dựa trên cấu trúc của mẫu in `UNC_NCB`.
*   Các dòng dữ liệu được lọc và hiển thị dựa trên các điều kiện định nghĩa trong mẫu in `unc_ncb_a5_template_pdf`.
*   Mẫu in không có bộ lọc.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Mức tin cậy: [Code]

### Cấu trúc báo cáo và thứ tự sắp xếp

Báo cáo UNC - NCB (A5) được thiết kế để in chứng từ với cấu trúc gồm ba phần:

Phần đầu
Phần này bao gồm các hàng tiêu đề cột và các ô gộp thông tin chung của chứng từ.

Phần thân
Phần này hiển thị danh sách các dòng dữ liệu. Thứ tự hiển thị của các dòng được sắp xếp theo thứ tự của chứng từ được chọn.

Phần cuối
Mẫu in không có dòng tổng.

## 7. Các cột
Không có cột khai báo tĩnh [?]. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Mức tin cậy: [Code]

### Dòng tổng, số dư đầu kỳ và cuối kỳ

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
#### Vì sao báo cáo không có dòng tổng riêng?
Hệ thống không thiết lập dòng tổng riêng cho báo cáo này. Báo cáo in theo chứng từ đang chọn.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
