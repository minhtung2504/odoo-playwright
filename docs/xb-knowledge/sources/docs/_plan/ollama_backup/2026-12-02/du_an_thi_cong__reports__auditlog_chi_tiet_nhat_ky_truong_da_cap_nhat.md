---
title: Auditlog - Chi tiết nhật ký (trường đã cập nhật)
linh_vuc: Dự án & Thi công
loai: bao_cao
bao_cao: -
report_id: auditlog:auditlog.log.line.view
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Auditlog - Chi tiết nhật ký (trường đã cập nhật)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Cài đặt → Kỹ thuật → Kiểm toán → Dòng nhật ký.
- Ai mở được: theo quyền xem mục cha.
- Loại: Phân tích (SQL view).

## 1. Báo cáo dùng để làm gì
Báo cáo dùng để theo dõi chi tiết các thay đổi dữ liệu trong hệ thống, phục vụ công tác kiểm soát và truy vết lịch sử chỉnh sửa. Nhân viên quản trị và bộ phận kiểm toán sử dụng báo cáo này để xác định ai đã thay đổi dữ liệu, thay đổi nội dung gì và vào thời điểm nào. Dữ liệu được trích xuất từ các bản ghi nhật ký hệ thống.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Cài đặt → Kỹ thuật → Kiểm toán → Dòng nhật ký | Không gắn nhóm riêng, theo quyền xem mục cha |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng danh sách (tree). Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
Báo cáo mở dạng phân tích: dùng ô tìm kiếm, bộ lọc và nhóm theo các trường ở mục 7. Không có màn hình chọn điều kiện riêng.

## 5. Dữ liệu nào được đưa vào
Dữ liệu được đưa vào báo cáo bao gồm:
- Dữ liệu lấy từ các bản ghi nhật ký kiểm toán (Audit Log) trong hệ thống.
- Các dòng nhật ký thuộc về công ty được chọn trong bộ lọc.
- Các dòng nhật ký nằm trong khoảng thời gian được chọn.
- Các dòng nhật ký có trạng thái phù hợp với điều kiện lọc.
- Các dòng nhật ký có loại tài khoản phù hợp với điều kiện lọc.
- Các dòng nhật ký không thuộc về công ty được chọn sẽ bị loại bỏ.
- Các dòng nhật ký nằm ngoài khoảng thời gian được chọn sẽ bị loại bỏ.
- Các dòng nhật ký không khớp với loại tài khoản được chọn sẽ bị loại bỏ.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị danh sách các bản ghi nhật ký kiểm toán. Dữ liệu được chia thành các khối thông tin dựa trên các trường dữ liệu của nhật ký.

Thứ tự sắp xếp mặc định là theo thời gian phát sinh của nhật ký.

Dòng tổng không có trong báo cáo này.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Trường | Field | `field_id` | [?] | Lấy từ trường field_id (account.move.name) [?] | Trường (field_id) | [?] |
| Nhật ký | Log | `log_id` | [?] | [?] | [?] | [?] |
| Giá trị cũ | Old Value | `old_value` | [?] | [?] | [?] | [?] |
| Giá trị mới | New Value | `new_value` | [?] | [?] | [?] | [?] |
| Giá trị cũ (chữ) | Old value Text | `old_value_text` | [?] | [?] | [?] | [?] |
| Giá trị mới (chữ) | New value Text | `new_value_text` | [?] | [?] | [?] | [?] |
| Tên kỹ thuật | Technical name | `field_name` | [?] | [?] | [?] | [?] |
| Mô tả | Description | `field_description` | [?] | [?] | [?] | [?] |
| Tên | Name | `name` | [?] | [?] | [?] | [?] |
| Đối tượng | Model Id | `model_id` | [?] | [?] | [?] | [?] |
| Tên đối tượng | Model Name | `model_name` | [?] | [?] | [?] | [?] |
| Tên kỹ thuật đối tượng | Model Model | `model_model` | [?] | [?] | [?] | [?] |
| Res | Res Id | `res_id` | [?] | [?] | [?] | [?] |
| Người sử dụng | User Id | `user_id` | [?] | [?] | [?] | [?] |
| Phương thức | Method | `method` | [?] | [?] | [?] | [?] |
| Phiên | Session | `http_session_id` | Phiên làm việc của người dùng trên hệ thống. | Lấy từ trường Phiên (http_session_id). | Phiên của phiên làm việc (http_session_id) | [Code] |
| Yêu cầu HTTP | HTTP Request | `http_request_id` | [?] | [?] | [?] | [?] |
| Loại | Type | `log_type` | [?] | [?] | [?] | [?] |
| Công ty | Company | `company_id` | [?] | [?] | [?] | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Trường | Nhật ký | Giá trị cũ | Giá trị mới | Giá trị cũ (chữ) | Giá trị mới (chữ) | Tên kỹ thuật | Mô tả | Tên | Đối tượng | Tên đối tượng | Tên kỹ thuật đối tượng | Res | Người sử dụng | Phương thức | Phiên | Yêu cầu HTTP | Loại | Công ty |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Số hóa đơn | 101 | 100 | 200 | "Một trăm" | "Hai trăm" | [?] | [?] | Đơn hàng | Sale Order | sale.order | [?] | [?] | [?] | [?] | [?] | [?] | [?] | [?] |
| Số điện thoại | 102 | 090 | 091 | "Không" | "Một" | [?] | [?] | Khách hàng | Contact | contact | [?] | [? ] | [?] | [?] | [?] | [?] | [?] | [?] |
| Mã giảm giá | 103 | 10% | 20% | "Mười" | "Hai mươi" | [?] | [?] | Đơn hàng | Sale Order | sale.order | [?] | [?] | [?] | [?] | [?] | [?] | [?] | [?] |

Phép tính kiểm tra:
100 + 100 = 200 (Số hóa đơn)
0 + 1 = 1 (Số điện thoại)
10 + 10 = 20 (Mã giảm giá)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Cài đặt → Kỹ thuật → Kiểm toán → Dòng nhật ký | Không gắn nhóm riêng, theo quyền xem mục cha |

## 12. Hỏi đáp
#### Cột Phiên lấy từ đâu?
Lấy từ trường Phiên (http_session_id). Nguồn: Phiên của phiên làm việc. Xem mục 7.

#### Vì sao báo cáo thiếu dòng tổng?
Báo cáo không có dòng tổng riêng. Người dùng sử dụng ô tìm kiếm, bộ lọc và nhóm theo các trường ở mục 7 để phân tích dữ liệu.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Dự án & Thi công](../menus/du_an_thi_cong.md)
