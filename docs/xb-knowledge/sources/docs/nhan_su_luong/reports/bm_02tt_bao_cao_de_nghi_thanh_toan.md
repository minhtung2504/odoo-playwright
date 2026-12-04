---
title: BM.02TT - Báo cáo đề nghị thanh toán
linh_vuc: Nhân sự & Lương
loai: bao_cao
bao_cao: -
report_id: cc1_approval_report:payment_request_report
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# BM.02TT - Báo cáo đề nghị thanh toán

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo đề nghị thanh toán được sử dụng để tổng hợp và trình duyệt phê duyệt các yêu cầu thanh toán từ các phiếu đề nghị thanh toán. Bộ phận Nhân sự hoặc các bộ phận liên quan sử dụng báo cáo này để quản lý dòng tiền và kiểm soát chi phí. Dữ liệu báo cáo được trích xuất từ các chứng từ đề nghị thanh toán trong hệ thống.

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

### Dữ liệu nào được đưa vào
*   Báo cáo được in từ mẫu chứng từ Đề nghị thanh toán.
*   Mỗi chứng từ được chọn sẽ sinh ra các dòng dữ liệu dựa trên danh sách chứng từ được chọn.
*   Hệ thống hiển thị thông tin công ty và loại báo cáo là "Đề nghị thanh toán".
*   Chưa xác định [?] các điều kiện ẩn/hiện hoặc lọc dòng con trong mẫu in.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Mức tin cậy: [Code+View]

### Cấu trúc báo cáo và thứ tự sắp xếp

Báo cáo hiển thị tiêu đề gồm tên công ty và loại yêu cầu thanh toán.

Phần thân báo cáo hiển thị danh sách các chứng từ được chọn. Thứ tự hiển thị dựa trên thứ tự chứng từ được chọn trong danh sách lọc.

Báo cáo gồm 2 nhóm tiêu đề gộp và 10 cột dữ liệu.

## 7. Các cột
Không có cột khai báo tĩnh [?]. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Mức tin cậy: [UI]

### Dòng tổng, số dư đầu kỳ và cuối kỳ

Báo cáo in không có dòng tổng riêng.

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
Báo cáo in theo chứng từ đang chọn và không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Nhân sự & Lương](../menus/nhan_su_luong.md)
