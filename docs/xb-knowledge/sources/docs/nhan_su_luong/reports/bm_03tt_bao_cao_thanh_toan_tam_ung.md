---
title: BM.03TT - Báo cáo thanh toán tạm ứng
linh_vuc: Nhân sự & Lương
loai: bao_cao
bao_cao: -
report_id: cc1_approval_report:payment_advance_request_report
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# BM.03TT - Báo cáo thanh toán tạm ứng

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo thanh toán tạm ứng được sử dụng để tổng hợp và theo dõi các khoản tạm ứng của nhân viên trong quá trình thực hiện công việc. Bộ phận Nhân sự và Quản lý sử dụng báo cáo này để kiểm tra số liệu từ các chứng từ yêu cầu thanh toán tạm ứng. Báo cáo lấy số liệu từ các bản ghi thuộc loại chứng từ thanh toán tạm ứng.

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

*   Báo cáo lấy dữ liệu từ mẫu Phiếu yêu cầu thanh toán.
*   Vòng lặp `o in docs` sinh ra các dòng dựa trên danh sách chứng từ được chọn.
*   Hệ thống hiển thị thông tin Công ty và loại báo cáo là "Thanh toán tạm ứng".
*   Các dòng dữ liệu được lọc và hiển thị dựa trên các điều kiện trong mẫu in báo cáo yêu cầu thanh toán tạm ứng.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Mức tin cậy: [Code+View]

### Cấu trúc báo cáo và thứ tự sắp xếp

Báo cáo Báo cáo thanh toán tạm ứng được trình bày theo cấu trúc mẫu in chuẩn của hệ thống.

#### Phần đầu
Phần đầu của báo cáo hiển thị thông tin công ty và loại chứng từ. Các thông tin này được trình bày trên cùng một hàng để xác định phạm vi báo cáo.

#### Phần thân
Báo cáo hiển thị danh sách các chứng từ được chọn. Thứ tự hiển thị của các dòng dựa trên thứ tự của chứng từ được chọn trong hệ thống.

#### Phần cuối
[?] chưa xác định mẫu báo cáo có dòng tổng hoặc các dòng tổng kết cuối báo cáo.

## 7. Các cột
Không có cột khai báo tĩnh [?]. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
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
#### Vì sao báo cáo không có bộ lọc?
Báo cáo in theo chứng từ đang chọn.

#### Vì sao báo cáo không có dòng tổng riêng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Nhân sự & Lương](../menus/nhan_su_luong.md)
