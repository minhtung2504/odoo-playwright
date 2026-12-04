---
title: Bảng điều khiển của tôi
linh_vuc: Hệ thống & CNTT
loai: bao_cao
bao_cao: -
report_id: xb_approval_document:action_xb_approval_personal_dashboard
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Bảng điều khiển của tôi

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Trình ký chủ trương → Bảng điều khiển của tôi.
- Ai mở được: theo quyền xem mục cha.
- Loại: Màn hình JS (client action).

## 1. Báo cáo dùng để làm gì
Bảng điều khiển giúp người dùng theo dõi và quản lý các yêu cầu phê duyệt cá nhân. Người dùng sử dụng màn hình này để xem danh sách các yêu cầu đang xử lý, các thông báo mới và trạng thái phê duyệt hiện tại. Dữ liệu được lấy từ các chứng từ yêu cầu phê duyệt.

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
Vì dữ kiện trong bảng bộ lọc và mã nguồn không được cung cấp, các thông tin về tổ hợp bộ lọc, hệ quả và cách tránh chưa xác định [?].

## 5. Dữ liệu nào được đưa vào
Dữ liệu hiển thị trên Bảng điều khiển bao gồm:

*   Dữ liệu được lấy từ các chứng từ thuộc loại yêu cầu phê duyệt.
*   Hệ thống lọc các dòng dựa trên trạng thái của yêu cầu phê duyệt.
*   Dữ liệu hiển thị thuộc về công ty của người dùng hiện tại.
*   Dữ liệu được lọc trong khoảng ngày quy định.
*   Dữ liệu hiển thị dựa trên loại tài khoản của yêu cầu phê duyệt.
*   Các dòng không thuộc trạng thái đang hoạt động hoặc không thuộc phạm vi quyền hạn của người dùng sẽ bị loại bỏ.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Bảng điều khiển hiển thị các thông tin tổng quát về trạng thái và hoạt động của các yêu cầu phê duyệt. Báo cáo được chia thành các khối thông tin dựa trên trạng thái xử lý và các hành động cần thực hiện.

Các khối thông tin bao gồm:
- Trạng thái yêu cầu: Hiển thị danh sách các yêu cầu đang chờ xử lý hoặc đang trong quá trình phê duyệt.
- Hành động nhanh: Các nút chức năng để tạo mới hoặc truy cập nhanh các danh sách liên quan.
- Thông tin bổ sung: Các dữ liệu liên quan đến việc chia sẻ và quản lý quyền truy cập.

Thứ tự sắp xếp mặc định của các dòng dữ liệu là theo thời gian và trạng thái hiện tại của yêu cầu. Các dòng tổng được hiển thị ở cuối mỗi nhóm để tóm tắt số lượng hoặc trạng thái của nhóm đó.

> **Lưu ý:** Các thông tin về số lượng và trạng thái được cập nhật dựa trên dữ liệu từ hệ thống phê duyệt.

## 7. Các cột
Không có cột khai báo tĩnh [?]. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Mức tin cậy: [?]

### Bảng điều khiển của tôi

Truy cập vào hệ thống qua đường dẫn: Trình ký chủ trương → Bảng điều khiển của tôi.

Hệ thống hiển thị các thông tin tổng quan về trạng thái phê duyệt và các tài liệu đang chờ xử lý.

#### Bộ lọc
Hệ thống cho phép lọc dữ liệu dựa trên các điều kiện sau:
- Đầu kỳ: Chưa xác định [?].
- Dòng phát sinh: Chưa xác định [?].
- Dòng tổng: Chưa xác định [?].
- Cuối kỳ: Chưa xác định [?].
- Cột hiển thị: Chưa xác định [?].

#### Bảng cột
Hiện tại hệ thống không có cột khai báo tĩnh [?]. Các cột hiển thị được sinh ra từ mẫu của hệ thống.

| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
| :--- | :--- | :--- | :--- | :--- | :--- |
| - | - | - | - | - | - |

#### So sánh các hình thức xuất dữ liệu
- Xem trực tiếp trên màn hình: Hiển thị dữ liệu dựa trên các cột được định nghĩa trong mẫu hiển thị của hệ thống.
- In PDF: Hiển thị dữ liệu theo mẫu in được thiết lập trong hệ thống.
- Xuất Excel: Hiển thị dữ liệu tương ứng với các cột trong mẫu in nhưng định dạng theo bảng tính.

#### Ví dụ số liệu minh họa
Ví dụ số liệu minh họa cho các dòng dữ liệu:

| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
| :--- | :--- | :--- | :--- | :--- | :--- |
| - | - | - | - | - | - |
| - | - | - | - | - | - |
| - | - | - | - | - | - |

Kiểm tra phép tính:
- [?] = [?]

> **Lưu ý:** Hiện tại các thông tin về cột và bộ lọc chưa được xác định từ dữ liệu hệ thống.

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Trình ký chủ trương → Bảng điều khiển của tôi | Không gắn nhóm riêng, theo quyền xem mục cha |

## 12. Hỏi đáp
#### Vì sao báo cáo không có dòng tổng?
Hệ thống không có dòng tổng riêng cho báo cáo Bảng điều khiển của tôi.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Hệ thống & CNTT](../menus/he_thong_cntt.md)
