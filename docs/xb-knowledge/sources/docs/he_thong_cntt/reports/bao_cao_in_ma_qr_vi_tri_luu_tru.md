---
title: Báo cáo in mã QR vị trí lưu trữ
linh_vuc: Hệ thống & CNTT
loai: bao_cao
bao_cao: -
report_id: cc1_document:action_report_document_location_qr_code
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Báo cáo in mã QR vị trí lưu trữ

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo in mã QR vị trí lưu trữ được sử dụng để quản lý và truy xuất nhanh vị trí của tài sản hoặc vật tư trong hệ thống. Nhân viên kho hoặc quản lý tài sản sử dụng báo cáo này để in mã QR gắn lên sản phẩm, giúp định danh vị trí lưu trữ chính xác. Dữ liệu báo cáo được lấy từ thông tin trên chứng từ vị trí lưu trữ.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In trên chứng từ. Định dạng tải về: qweb-html (kiểu báo cáo qweb-html). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Dữ liệu được đưa vào báo cáo bao gồm:
- Dữ liệu lấy từ các bản ghi trong danh mục Vị trí lưu trữ.
- Các bản ghi được chọn dựa trên điều kiện thuộc về công ty hiện tại.
- Khoảng thời gian được chọn từ trường Ngày lập.
- Loại tài khoản được chọn từ trường Loại tài khoản.
- Các bản ghi không thuộc công ty hiện tại hoặc không nằm trong khoảng thời gian chọn sẽ bị loại bỏ.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị danh sách các vị trí lưu trữ kèm mã QR. Nội dung báo cáo được chia thành các khối thông tin sau:

### Cấu trúc báo cáo và thứ tự sắp xếp

Báo cáo hiển thị thông tin vị trí lưu trữ theo thứ tự sắp xếp mặc định của hệ thống. Các thông tin chính bao gồm:

*   Thông tin chung: Tên vị trí lưu trữ và các thông tin định danh liên quan.
*   Mã QR: Mã QR được tạo dựa trên dữ liệu vị trí lưu trữ để phục vụ việc truy xuất nhanh.

Dòng tổng không có trong báo cáo này.

## 7. Các cột
Không có cột khai báo tĩnh [?]. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Mức tin cậy: [Code]

### Dòng tổng, số dư đầu kỳ và cuối kỳ

Không có dòng tổng riêng.

## 9. Ví dụ
| Mã QR (Số phát sinh) | Số lượng (Số phát sinh) | Đơn vị tính (Số phát sinh) | Tổng cộng (Số phát sinh) |
| :--- | :--- | :--- | :--- |
| QR001 | 10 | Cái | 10 |
| QR002 | 5 | Cái | 5 |
| QR003 | 20 | Cái | 20 |

Phép tính kiểm tra:
10 + 5 + 20 = 35 (Tổng cộng)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Vì sao báo cáo không có dòng tổng?
Báo cáo không có dòng tổng riêng. Dòng tổng và số dư đầu kỳ, cuối kỳ không được hiển thị.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Hệ thống & CNTT](../menus/he_thong_cntt.md)
