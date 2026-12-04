---
title: Appraisal Survey Results (/appraisal/<int:appraisal_id>/results)
linh_vuc: Nhân sự & Lương
loai: bao_cao
bao_cao: -
report_id: xb_hr_appraisal_survey:route.appraisal.results
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Appraisal Survey Results (/appraisal/<int:appraisal_id>/results)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: Trang web/portal.

## 1. Báo cáo dùng để làm gì
Trang web Kết quả khảo sát đánh giá được sử dụng để hiển thị và tổng hợp kết quả khảo sát từ các nhân viên. Bộ phận Nhân sự sử dụng trang này để theo dõi phản hồi và đánh giá dựa trên dữ liệu từ các phiếu khảo sát. Hệ thống lấy số liệu từ các bản ghi khảo sát và phản hồi của người dùng.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| [?] Chưa tìm thấy menu mở báo cáo | - |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng trang web. Hệ thống chưa xác định khả năng xuất PDF hoặc Excel [?].

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc | Mặc định | Hệ thống lọc thế nào | Ảnh hưởng |
| :--- | :--- | :--- | :--- |
| Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |

### 4.1 Tổ hợp bộ lọc dễ nhầm
*   Chưa xác định [?]
*   Chưa xác định [?]
*   Chưa xác định [?]

## 5. Dữ liệu nào được đưa vào
Mức tin cậy: [?]

### Dữ liệu nào được đưa vào

*   Dữ liệu được lấy từ các phản hồi của người dùng đối với các khảo sát đánh giá.
*   Hệ thống lọc các phản hồi dựa trên ID của khảo sát cụ thể được chỉ định trong đường dẫn.
*   Dữ liệu hiển thị bao gồm các thông tin từ khảo sát của người dùng.
*   Điều kiện chọn dòng dựa trên sự liên kết giữa phản hồi và khảo sát.
*   Dữ liệu từ các khảo sát khác không thuộc ID chỉ định sẽ bị loại bỏ.
*   Dữ liệu từ các phản hồi không thuộc khảo sát được chọn sẽ bị loại bỏ.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Mức tin cậy: [Code]

### Cấu trúc báo cáo và thứ tự sắp xếp

Báo cáo hiển thị kết quả khảo sát đánh giá gồm các thông tin tổng quát và chi tiết về phản hồi của người dùng.

Báo cáo được chia thành các khối nội dung sau:
- Thông tin chung: Hiển thị các chỉ số thống kê cơ bản của khảo sát.
- Chi tiết kết quả: Hiển thị danh sách các câu hỏi và phản hồi cụ thể.

Thứ tự sắp xếp các dòng dữ liệu trong báo cáo được thực hiện theo thứ tự mặc định của hệ thống [?].

Dòng tổng nằm ở cuối mỗi nhóm câu hỏi hoặc cuối báo cáo tùy thuộc vào cấu hình hiển thị của khảo sát.

## 7. Các cột
Không có cột khai báo tĩnh [?]. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Mức tin cậy: [?]

### Dòng tổng, số dư đầu kỳ và cuối kỳ

Không có dòng tổng riêng.

## 9. Ví dụ
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Không có cột khai báo tĩnh [?] | - | - | - | - | - |

Số liệu minh họa:

| Cột (nhãn tiếng Việt) | Giá trị |
| :--- | :--- |
| Không có cột khai báo tĩnh [?] | - |

Kiểm tra phép tính:
- [?] = [?]

> **Lưu ý:** Hiện tại không có dữ kiện về các cột cụ thể trong báo cáo này nên không thể lập bảng ví dụ và kiểm tra phép tính.

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| [?] Chưa tìm thấy menu mở báo cáo | - |

## 12. Hỏi đáp
#### Cần lưu ý gì khi dùng báo cáo này (HT-?)?
Hệ thống lấy dữ liệu báo cáo kết quả đánh giá bỏ qua quyền truy cập của người dùng. Người dùng không có quyền vẫn có thể xem được dữ liệu đánh giá của người khác. Xem mục 13.

#### Vì sao báo cáo thiếu dòng tổng?
Hệ thống không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
| Mã | Phát hiện | Ảnh hưởng | Mức | Mức tin cậy |
|---|---|---|---|---|
| HT-? | Hệ thống lấy dữ liệu báo cáo kết quả đánh giá bỏ qua quyền truy cập của người dùng. | Người dùng không có quyền vẫn có thể xem được dữ liệu đánh giá của người khác. | Cao | [Code] |

## 14. Xem thêm
- [Menu: Nhân sự & Lương](../menus/nhan_su_luong.md)
