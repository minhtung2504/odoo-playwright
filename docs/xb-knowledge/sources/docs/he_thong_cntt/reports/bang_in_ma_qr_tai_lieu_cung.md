---
title: Bảng in mã QR tài liệu cứng
linh_vuc: Hệ thống & CNTT
loai: bao_cao
bao_cao: -
report_id: cc1_document:action_report_document_transfer_qr_code
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Bảng in mã QR tài liệu cứng

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Bảng in mã QR tài liệu cứng được sử dụng để tạo mã QR cho các chứng từ chuyển giao tài liệu. Nhân viên quản trị hệ thống hoặc người phụ trách lưu trữ sử dụng báo cáo này để in mã QR lên tài liệu cứng, giúp việc tra cứu và quản lý tài liệu thuận tiện hơn. Dữ liệu được lấy từ các chứng từ thuộc loại chuyển giao tài liệu trong hệ thống.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In trên chứng từ. Định dạng tải về: qweb-html (kiểu báo cáo qweb-html). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Mức tin cậy: [Code]

### Dữ liệu báo cáo

Báo cáo lấy dữ liệu từ các chứng từ chuyển giao tài liệu.

*   Dữ liệu được lấy từ các bản ghi trong hệ thống với các điều kiện:
    *   Trạng thái của chứng từ là đã hoàn thành.
    *   Công ty quản lý chứng từ thuộc công ty đang chọn.
    *   Ngày chứng từ nằm trong khoảng thời gian được chọn.
    *   Loại tài khoản thuộc loại tài khoản được chọn.
*   Các dòng không thỏa mãn điều kiện về trạng thái, công ty, khoảng ngày hoặc loại tài khoản sẽ bị loại bỏ khỏi báo cáo.
*   Dữ liệu được lấy từ các bản ghi có mã QR hợp lệ. [?]

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Mức tin cậy: [UI]

### Cấu trúc báo cáo và thứ tự sắp xếp

Báo cáo hiển thị danh sách các chứng từ chuyển giao tài liệu. Nội dung báo cáo được chia thành các khối thông tin bao gồm: thông tin chung của chứng từ, danh sách các mã QR và các chi tiết liên quan đến việc chuyển giao.

Các dòng dữ liệu được sắp xếp theo thứ tự mặc định của hệ thống. Dòng tổng không có trong báo cáo này.

## 7. Các cột
Không có cột khai báo tĩnh [?]. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
| :--- | :--- | :--- | :--- | :--- | :--- |
| - | - | - | - | - | - |

Đổi bộ lọc thì kết quả đổi thế nào
Chưa xác định [?] do thiếu dữ kiện về các bộ lọc và cấu trúc cột của mẫu in.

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
- [Menu: Hệ thống & CNTT](../menus/he_thong_cntt.md)
