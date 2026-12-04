---
title: Auditlog - Chi tiết nhật ký (trường đã cập nhật)
linh_vuc: Dự án & Thi công
loai: bao_cao
bao_cao: -
report_id: auditlog:auditlog.log.line.view
do_tin_cay: Code
cap_nhat: 2026-12-02
nguon: ollama
---
# Auditlog - Chi tiết nhật ký (trường đã cập nhật)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-02 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Cài đặt → Kỹ thuật → Kiểm toán → Dòng nhật ký.
- Ai mở được: theo quyền xem mục cha.
- Loại: Phân tích (SQL view).

## 1. Báo cáo dùng để làm gì
Báo cáo dùng để kiểm tra lịch sử thay đổi dữ liệu của hệ thống, phục vụ cho công tác kiểm soát và truy vết các hành động của người dùng. Nhân viên quản trị và bộ phận kiểm toán sử dụng báo cáo này để xem chi tiết các trường dữ liệu đã bị thay đổi từ chứng từ nhật ký hệ thống.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Cài đặt → Kỹ thuật → Kiểm toán → Dòng nhật ký | Không gắn nhóm riêng, theo quyền xem mục cha |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng danh sách (Tree view). Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
Báo cáo mở dạng phân tích: dùng ô tìm kiếm, bộ lọc và nhóm theo các trường ở mục 7. Không có màn hình chọn điều kiện riêng.

## 5. Dữ liệu nào được đưa vào
Mức tin cậy: [Code]

### Dữ liệu nào được đưa vào
* Dữ liệu lấy từ các dòng nhật ký kiểm toán (Audit Log) trong hệ thống.
* Các dòng nhật ký được lọc theo công ty, khoảng ngày và các điều kiện lọc khác từ giao diện.
* Hệ thống lấy dữ liệu từ bảng lưu trữ nhật ký kiểm toán của các trường đã cập nhật.
* Các dòng nhật ký không thuộc phạm vi chọn lọc hoặc không thỏa mãn điều kiện lọc sẽ bị loại bỏ.
* Dữ liệu hiển thị dựa trên truy vấn từ bảng nhật ký kiểm soát của hệ thống.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Mức tin cậy: [Code]

Báo cáo hiển thị danh sách các bản ghi nhật ký kiểm toán. Dữ liệu được chia thành các khối dựa trên nội dung nhật ký và được sắp xếp theo thứ tự thời gian. Dòng tổng không có trong báo cáo này.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Trường | Field | `field_id` | Cho biết trường dữ liệu nào bị thay đổi. | Lấy từ trường field_id. | Trường dữ liệu (field_id) | [Code] |
| Nhật ký | Log | `log_id` | Cho biết bản ghi nhật ký nào. | Lấy từ trường log_id. | Nhật ký (log_id) | [Code] |
| Giá trị cũ | Old Value | `old_value` | Cho biết giá trị trước khi thay đổi. | Lấy từ trường old_value. | Giá trị cũ (old_value) | [Code] |
| Giá trị mới | New Value | `new_value` | Cho biết giá trị sau khi thay đổi. | Lấy từ trường new_value. | Giá trị mới (new_value) | - |
| Giá trị cũ (chữ) | Old value Text | `old_value_text` | Giá trị của trường trước khi cập nhật. | Lấy từ trường old_value_text. | Giá trị cũ (chữ) (old_value_text) | [Code] |
| Giá trị mới (chữ) | New value Text | `new_value_text` | Giá trị của trường sau khi cập nhật. | Lấy từ trường new_value_text. | Giá trị mới (chữ) (new_value_text) | [Code] |
| Tên kỹ thuật | Technical name | `field_name` | Tên của trường bị thay đổi. | Lấy từ trường field_name. | Tên kỹ thuật (field_name) | [Code] |
| Mô tả | Description | `field_description` | Mô tả của trường bị thay đổi. | Lấy từ trường field_description. | Mô tả (field_description) | [Code] |
| Tên | Name | `name` | Tên của bản ghi được ghi nhật ký. | Lấy từ trường Tên (name). | Tên của bản ghi (name) | [Code] |
| Đối tượng | Model Id | `model_id` | [?] | Lấy từ trường Đối tượng (model_id). | Đối tượng được ghi nhật ký (model_id) | [Code] |
| Tên đối tượng | Model Name | `model_name` | Tên của đối tượng được ghi nhật ký. | Lấy từ trường Tên đối tượng (model_model). | Tên đối tượng (model_model) | [Code] |
| Tên kỹ thuật đối tượng | Model Model | `model_model` | Tên kỹ thuật của đối tượng được ghi nhật ký. | Lấy từ trường Tên kỹ thuật đối tượng (model_model). | Tên kỹ thuật đối tượng (model_model) | [Code] |
| Res | Res Id | `res_id` | Định danh của đối tượng bị tác động. | Lấy từ trường res_id. | Định danh đối tượng (res_id) | [Code] |
| Người sử dụng | User Id | `user_id` | Người thực hiện hành động. | Lấy từ trường user_id. | Người sử dụng (user_id) | [Code] |
| Phương thức | Method | `method` | Phương thức thực hiện hành động | Lấy giá trị từ trường Phương thức | Phương thức (method) | [Code] |
| Phiên | Session | `http_session_id` | Định danh phiên làm việc. | Lấy từ trường http_session_id. | Phiên (http_session_id) | [Code] |
| Yêu cầu HTTP | HTTP Request | `http_request_id` | Mã định danh của yêu cầu HTTP. | Lấy từ trường Yêu cầu HTTP (http_request_id). | Yêu cầu HTTP (http_request_id) | [Code] |
| Loại | Type | `log_type` | Loại hành động được ghi lại. | Lấy từ trường Loại (log_type). | Loại (log_type) | [Code] |
| Công ty | Company | `company_id` | Công ty thực hiện hành động. | Lấy từ trường Công ty (company_id). | Công ty (company_id) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Mức tin cậy: [Code]

### Dòng tổng, số dư đầu kỳ và cuối kỳ

Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo này hiển thị lịch sử thay đổi của các trường dữ liệu trong hệ thống. Người dùng có thể theo dõi ai đã thay đổi giá trị nào, từ giá trị cũ sang giá trị mới và phương thức thực hiện hành động là gì.

#### Các bộ lọc
Báo cáo hỗ trợ các bộ lọc sau:
- Loại: Lọc theo loại hành động được ghi lại.
- Công ty: Lọc theo công ty thực hiện hành động.
- Người sử dụng: Lọc theo người thực hiện hành động.
- Tên: Lọc theo tên của bản ghi được ghi nhật ký.

Các bộ lọc này ảnh hưởng đến các dòng hiển thị trong báo cáo, giúp thu hẹp phạm vi kiểm tra đến các đối tượng hoặc hành động cụ thể.

#### Bảng cột


#### So sánh cách xuất
- Xem trực tiếp trên màn hình: Hiển thị đầy đủ các cột trong bảng trên.
- In PDF: Hiển thị các cột chính bao gồm Trường, Nhật ký, Giá trị cũ, Giá trị mới, Tên, Người sử dụng và Phương thức.
- Xuất Excel: Hiển thị đầy đủ các cột tương tự như xem trực tiếp trên màn hình.

#### Ví dụ
Ví dụ số liệu minh họa cho báo cáo:

| Trường | Nhật ký | Giá trị cũ | Giá trị mới | Giá trị cũ (chữ) | Giá trị mới (chữ) | Tên kỹ thuật | Mô tả | Tên | Đối tượng | Tên đối tượng | Tên kỹ thuật đối tượng | Res | Người sử dụng | Phương thức | Phiên | Yêu cầu HTTP | Loại | Công ty |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `field_id` | 101 | 10 | 20 | "Mười" | "Hai mươi" | `name` | Tên sản phẩm | Sản phẩm A | `model_id` | Sản phẩm | `model_model` | 500 | 1 | `write` | `session_1` | `req_1` | `update` | 1 |
| `field_id` | 102 | 5 | 15 | "Năm" | "Mười lăm" | `price` | Giá bán | Sản phẩm B | `model_id` | Sản phẩm | `model_model` | 501 | 1 | `write` | `session_2` | `req_2` | `update` | 1 |
| `field_id` | 103 | 100 | 200 | "Một trăm" | "Hai trăm" | `stock` | Số lượng tồn | Sản phẩm C | `model_id` | Sản phẩm | `model_model` | 502 | 2 | `write` | `session_3` | `req_3` | `update` | 1 |

Kiểm tra phép tính: 10 + 10 = 20

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Cài đặt → Kỹ thuật → Kiểm toán → Dòng nhật ký | Không gắn nhóm riêng, theo quyền xem mục cha |

## 12. Hỏi đáp
#### Cột Res lấy từ đâu?
Lấy từ trường res_id. Nguồn: Định danh đối tượng. Xem mục 7.

#### Cột Trường lấy từ đâu?
Lấy từ trường field_id. Nguồn: Trường dữ liệu. Xem mục 7.

#### Cột Nhật ký lấy từ đâu?
Lấy từ trường log_id. Nguồn: Nhật ký. Xem mục 7.

#### Cột Giá trị cũ lấy từ đâu?
Lấy từ trường old_value. Nguồn: Giá trị cũ. Xem mục 7.

#### Cột Giá trị mới lấy từ đâu?
Lấy từ trường new_value. Nguồn: Giá trị mới. Xem mục 7.

#### Vì sao báo cáo không có dòng tổng riêng?
Hệ thống không thiết lập dòng tổng riêng cho báo cáo này. Người dùng sử dụng ô tìm kiếm, bộ lọc và nhóm theo các trường tại mục 7 để phân tích dữ liệu.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Dự án & Thi công](../menus/du_an_thi_cong.md)
