---
title: Bảng điều khiển của tôi
linh_vuc: Hệ thống & CNTT
loai: bao_cao
bao_cao: -
report_id: xb_approval_document:action_xb_approval_personal_dashboard
do_tin_cay: Code
cap_nhat: 2026-12-02
nguon: ollama
---
# Bảng điều khiển của tôi

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-02 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Trình ký chủ trương → Bảng điều khiển của tôi.
- Ai mở được: theo quyền xem mục cha.
- Loại: Màn hình JS (client action).

## 1. Báo cáo dùng để làm gì
Bảng điều khiển giúp người dùng theo dõi và quản lý các yêu cầu phê duyệt cá nhân. Người dùng sử dụng màn hình này để xem danh sách các yêu cầu đang xử lý, các bước phê duyệt còn lại và các thông báo liên quan đến hồ sơ cá nhân. Dữ liệu được lấy từ các chứng từ yêu cầu phê duyệt.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Trình ký chủ trương → Bảng điều khiển của tôi | Không gắn nhóm riêng, theo quyền xem mục cha |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng màn hình JS (client action). Hệ thống không hỗ trợ xuất PDF hoặc Excel cho báo cáo này.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc | Mặc định | Hệ thống lọc thế nào | Ảnh hưởng |
| :--- | :--- | :--- | :--- |
| - | - | - | - |

### 4.1 Tổ hợp bộ lọc dễ nhầm
Vì dữ kiện về bộ lọc và hệ thống lọc chưa được cung cấp trong yêu cầu, nội dung mục này chưa xác định [?].

## 5. Dữ liệu nào được đưa vào
Dữ liệu của Bảng điều khiển được tổng hợp từ các yêu cầu phê duyệt với các điều kiện sau:

*   Dữ liệu lấy từ các yêu cầu phê duyệt (`xb.approval.request`).
*   Chỉ bao gồm các yêu cầu thuộc quyền sở hữu hoặc quyền quản lý của người dùng hiện tại.
*   Dữ liệu hiển thị dựa trên trạng thái của yêu cầu và các bước phê duyệt đang diễn ra.
*   Các yêu cầu đã hoàn thành hoặc bị hủy có thể bị loại bỏ hoặc hiển thị tùy theo cấu hình hiển thị của bảng điều khiển.
*   Dữ liệu được lọc theo khoảng thời gian và các tiêu chí tùy chỉnh khác nếu có trên giao diện.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Bảng điều khiển hiển thị các thông tin tổng quát về trạng thái và hoạt động của các yêu cầu phê duyệt. Báo cáo được chia thành các khối thông tin chính để người dùng theo dõi tiến độ công việc.

Các khối thông tin bao gồm:
*   Danh sách yêu cầu: Hiển thị các yêu cầu đang trong quá trình xử lý.
*   Thông tin hành động: Các nút chức năng để mở danh sách, tạo yêu cầu từ tệp đính kèm hoặc truy cập cài đặt.
*   Phần xem trước: Các thành phần hỗ trợ xem trước nội dung và bình luận.

Thứ tự sắp xếp các dòng dữ liệu dựa trên trạng thái và thời gian cập nhật mới nhất. Dòng tổng nằm ở cuối mỗi khối để hiển thị số lượng hoặc trạng thái tổng quát của nhóm dữ liệu đó.

> **Lưu ý:** Các chức năng như mở danh sách, tạo yêu cầu từ tệp đính kèm và các nút điều hướng liên quan đến quy trình phê duyệt được tích hợp trực tiếp trên giao diện này.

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
| Trình ký chủ trương → Bảng điều khiển của tôi | Không gắn nhóm riêng, theo quyền xem mục cha |

## 12. Hỏi đáp
#### Vì sao báo cáo không có dòng tổng?
Hệ thống không thiết lập dòng tổng riêng cho báo cáo này.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Hệ thống & CNTT](../menus/he_thong_cntt.md)
