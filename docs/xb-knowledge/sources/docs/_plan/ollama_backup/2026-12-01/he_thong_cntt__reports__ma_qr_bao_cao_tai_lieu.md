---
title: Mã QR báo cáo tài liệu
linh_vuc: Hệ thống & CNTT
loai: bao_cao
bao_cao: -
report_id: xb_document_base:action_report_document_document_qr_code
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Mã QR báo cáo tài liệu

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Mã QR báo cáo tài liệu được sử dụng để hiển thị mã QR của tài liệu, giúp người dùng truy cập nhanh thông tin hoặc liên kết liên quan đến tài liệu đó. Người dùng quản trị hoặc người quản lý tài liệu sử dụng báo cáo này để kiểm tra và xác thực tài liệu nhanh chóng. Báo cáo lấy dữ liệu từ tài liệu và hiển thị tên tài liệu cùng với mã QR tương ứng.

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

### Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ các chứng từ thuộc loại tài liệu.
*   Hệ thống lấy dữ liệu từ danh sách chứng từ được chọn trong báo cáo.
*   Dòng dữ liệu được lọc dựa trên các chứng từ có tên và mã QR tương ứng.
*   Dòng dữ liệu được lấy từ các chứng từ có giá trị mã QR được tạo từ hàm `_get_qr_code_value()`.
*   Dòng dữ liệu bị loại nếu không có giá trị mã QR hoặc không thuộc loại tài liệu được chọn.
*   Dữ liệu được lấy từ các chứng từ có trạng thái và công ty phù hợp với bộ lọc của báo cáo. [?]

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Mã QR báo cáo tài liệu hiển thị thông tin định danh của tài liệu dưới dạng mã QR. Báo cáo bao gồm các thành phần sau:

### Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị thông tin tài liệu bao gồm:
*   Mã QR: Hiển thị mã QR chứa giá trị từ hàm lấy mã QR của tài liệu.
*   Tên tài liệu: Hiển thị tên của tài liệu.

Các thông tin này được sắp xếp theo thứ tự từ trên xuống dưới. Dòng tổng không có trong báo cáo này.

## 7. Các cột
Không có cột khai báo tĩnh [?]. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Mã QR báo cáo tài liệu
Document Report QR Code

### Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Mã QR báo cáo tài liệu cho phép người dùng truy cập nhanh thông tin tài liệu thông qua mã QR.

#### Cách sử dụng
1. Truy cập vào báo cáo tài liệu.
2. Chọn mẫu in có chứa mã QR.
3. Hệ thống sẽ tạo mã QR dựa trên thông tin tài liệu.

#### Xem báo cáo
Hệ thống hiển thị báo cáo trực tiếp trên màn hình, xuất file PDF và xuất file Excel.
- Xem trực tiếp trên màn hình: Hiển thị các thông tin cơ bản của tài liệu.
- In PDF: Hiển thị đầy đủ các thông tin và mã QR theo mẫu in.
- Xuất Excel: Hiển thị các thông tin của tài liệu dưới dạng bảng dữ liệu.

#### Bảng cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
| :--- | :--- | :--- | :--- | :--- | :--- |
| - | - | - | - | - | - |

#### Ví dụ số liệu minh họa
Ví dụ số liệu minh họa cho báo cáo Mã QR báo cáo tài liệu.

| Cột (nhãn tiếng Việt) | Cột (nhãn tiếng Việt) | Cột (nhãn tiếng Việt) |
| :--- | :--- | :--- |
| - | - | - |
| - | - | - |
| - | - | - |

Phép tính kiểm tra:
- [?] = [?]

> **Lưu ý:** Hiện tại chưa xác định các cột cụ thể vì không có cột khai báo tĩnh [?]. Cần mở mẫu in để đối chiếu các cột do template hoặc mẫu in sinh ra.

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Vì sao báo cáo không có dòng tổng?
Báo cáo không có dòng tổng riêng. Nội dung báo cáo in theo chứng từ đang chọn.

#### Vì sao báo cáo thiếu dòng tổng và số dư?
Báo cáo không có dòng tổng riêng. Nội dung báo cáo in theo chứng từ đang chọn.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Hệ thống & CNTT](../menus/he_thong_cntt.md)
