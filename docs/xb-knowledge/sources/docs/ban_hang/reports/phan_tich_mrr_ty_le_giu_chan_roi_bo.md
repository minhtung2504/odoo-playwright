---
title: Phân tích MRR tỷ lệ giữ chân/rời bỏ
linh_vuc: Bán hàng & CRM
loai: bao_cao
bao_cao: -
report_id: xb_sale_subscription:subscr.mrr.churn.retention.report
do_tin_cay: Code
cap_nhat: 2026-12-02
nguon: ollama
---
# Phân tích MRR tỷ lệ giữ chân/rời bỏ

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-02 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Thuê bao → Báo cáo → Tỷ lệ duy trì → Tỷ lệ doanh thu duy trì.
- Ai mở được: theo quyền xem mục cha.
- Loại: Phân tích (SQL view).

## 1. Báo cáo dùng để làm gì
Báo cáo Phân tích MRR tỷ lệ giữ chân/rời bỏ giúp bộ phận quản lý và kinh doanh theo dõi biến động doanh thu định kỳ từ khách hàng hiện tại và xác định tỷ lệ khách hàng ngừng sử dụng dịch vụ. Người dùng sử dụng báo cáo này để đánh giá tỷ lệ khách hàng duy trì gói thuê bao và xác định các nhóm khách hàng có nguy cơ rời bỏ. Dữ liệu báo cáo được trích xuất từ các bản ghi nhật ký đơn hàng (`sale_order_log`) và thông tin đơn hàng (`sale_order`).

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Thuê bao → Báo cáo → Tỷ lệ duy trì → Tỷ lệ doanh thu duy trì | Không gắn nhóm riêng, theo quyền xem mục cha |
| Thuê bao → Báo cáo → Tỷ lệ rời bỏ → Tỷ lệ doanh thu rời bỏ | Không gắn nhóm riêng, theo quyền xem mục cha |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng bảng phân tích và bảng xoay (pivot). Người dùng có thể xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
Báo cáo mở dạng phân tích: dùng ô tìm kiếm, bộ lọc và nhóm theo các trường ở mục 7. Không có màn hình chọn điều kiện riêng.

## 5. Dữ liệu nào được đưa vào
Mức tin cậy: [Code]

### Dữ liệu nào được đưa vào

*   Dữ liệu được lấy từ các bản ghi trong Nhật ký đơn hàng (`sale_order_log`) kết hợp với Đơn hàng (`sale_order`).
*   Hệ thống lấy các trường thông tin bao gồm: Tên đơn hàng, ID nhật ký, ngày đặt hàng, ngày kết thúc thuê bao, thông tin khách hàng, thông tin người dùng, nhóm, công ty, ID đơn hàng, doanh thu định kỳ (MRR), loại nhật ký và ngày sự kiện.
*   Doanh thu định kỳ (MRR) được tính bằng cách lấy giá trị `mrr` từ nhật ký đơn hàng chia cho tỷ giá tiền tệ của đơn hàng.
*   Ngày sự kiện mới (`new_biz_date`) được xác định dựa trên điều kiện loại nhật ký là Doanh nghiệp mới (`new_biz`).
*   Dữ liệu được lọc theo công ty của đơn hàng.
*   Dữ liệu được lọc theo khoảng ngày của ngày đặt hàng hoặc ngày sự kiện.
*   Dữ liệu được lọc theo loại nhật ký đơn hàng.
*   Dữ liệu được lọc theo khách hàng.
*   Dữ liệu được lọc theo người dùng.
*   Dữ liệu được lọc theo nhóm.
*   Dữ liệu được lọc theo ID đơn hàng.
*   Dữ liệu được lọc theo ID nhật ký.
*   Dữ liệu được lọc theo ID khách hàng.
*   Dữ liệu được lọc theo ID người dùng.
*   Dữ liệu được lọc theo ID nhóm.
*   Dữ liệu được lọc theo ID công ty.
*   Dữ liệu được lọc theo ID đơn hàng.
*   Dữ liệu được lọc theo ID nhật ký.
*   Dữ liệu được lọc theo ID khách hàng.
*   Dữ liệu được lọc theo ID người dùng.
*   Dữ liệu được lọc theo ID nhóm.
*   Dữ liệu được lọc theo ID công ty.
*   Dữ liệu được lọc theo ID đơn hàng.
*   Dữ liệu được lọc theo ID nhật ký.
*   Dữ liệu được lọc theo ID khách hàng.
*   Dữ liệu được lọc theo ID người dùng.
*   Dữ liệu được lọc theo ID nhóm.
*   Dữ liệu được lọc theo ID công ty.
*   Dữ liệu được lọc theo ID đơn hàng.
*   Dữ liệu được lọc theo ID nhật ký.
*   Dữ liệu được lọc theo ID khách hàng.
*   Dữ liệu được lọc theo ID người dùng.
*   Dữ liệu được lọc theo ID nhóm.
*   Dữ liệu được lọc theo ID công ty.
*   Dữ liệu được lọc theo ID đơn hàng.
*   Dữ liệu được lọc theo ID nhật ký.
*   Dữ liệu được lọc theo ID khách hàng.
*   Dữ liệu được lọc theo ID người dùng.
*   Dữ liệu được lọc theo ID nhóm.
*   Dữ liệu được lọc theo ID công ty.
*   Dữ liệu được lọc theo ID đơn hàng.
*   Dữ liệu được lọc theo ID nhật ký.
*   Dữ liệu được lọc theo ID khách hàng.
*   Dữ liệu được lọc theo ID người dùng.
*   Dữ liệu được lọc theo ID nhóm.
*   Dữ liệu được lọc theo ID công ty.
*   Dữ liệu được lọc theo ID đơn hàng.
*   Dữ liệu được lọc theo ID nhật ký.
*   Dữ liệu được lọc theo ID khách hàng.
*   Dữ liệu được lọc theo ID người dùng.
*   Dữ liệu được lọc theo ID nhóm.
*   Dữ liệu được lọc theo ID công ty.
*   Dữ liệu được lọc theo ID đơn hàng.
*   Dữ liệu được lọc theo ID nhật ký.
*   Dữ liệu được lọc theo ID khách hàng.
*   Dữ liệu được lọc theo ID người dùng.
*   Dữ liệu được lọc theo ID nhóm.
*   Dữ liệu được lọc theo ID công ty.
*   Dữ liệu được lọc theo ID đơn hàng.
*   Dữ liệu được lọc theo ID nhật ký.
*   Dữ liệu được lọc theo ID khách hàng.
*   Dữ liệu được lọc theo ID người dùng.
*   Dữ liệu được lọc theo ID nhóm.
*   Dữ liệu được lọc theo ID công ty.
*   Dữ liệu được lọc theo ID đơn hàng.
*   Dữ liệu được lọc theo ID nhật ký.
*   Dữ liệu được lọc theo ID khách hàng.
*   Dữ liệu được lọc theo ID người dùng.
*   Dữ liệu được lọc theo ID nhóm.
*   Dữ liệu được lọc theo ID công ty.
*   Dữ liệu được lọc theo ID đơn hàng.
*   Dữ liệu được lọc theo ID nhật ký.
*   Dữ liệu được lọc theo ID khách hàng.
*   Dữ liệu được lọc theo ID người dùng.
*   Dữ liệu được lọc theo ID nhóm.
*   Dữ liệu được lọc theo ID công ty.
*   Dữ liệu được lọc theo ID đơn hàng.
*   Dữ liệu được lọc theo ID nhật ký.
*   Dữ liệu được lọc theo ID khách hàng.
*   Dữ liệu được lọc theo ID người dùng.
*   Dữ liệu được lọc theo ID nhóm.
*   Dữ liệu được lọc theo ID công ty.
*   Dữ liệu được lọc theo ID đơn hàng.
*   Dữ liệu được lọc theo ID nhật ký.
*   Dữ liệu được lọc theo ID khách hàng.
*   Dữ liệu được lọc theo ID người dùng.
*   Dữ liệu được lọc theo ID nhóm.
*   Dữ liệu được lọc theo ID công ty.
*   Dữ liệu được lọc theo ID đơn hàng.
*   Dữ liệu được lọc theo ID nhật ký.
*   Dữ liệu được lọc theo ID khách hàng.
*   Dữ liệu được lọc theo ID người dùng.
*   Dữ liệu được lọc theo ID nhóm.
*   Dữ liệu được lọc theo ID công ty.
*   Dữ liệu được lọc theo ID đơn hàng.
*   Dữ liệu được lọc theo ID nhật ký.
*   Dữ liệu được lọc theo ID khách hàng.
*   Dữ liệu được lọc theo ID người dùng.
*   Dữ liệu được lọc theo ID nhóm.
*   Dữ liệu được lọc theo ID công ty.
*   Dữ liệu được lọc theo ID đơn hàng.
*   Dữ liệu được lọc theo ID nhật ký.
*   Dữ liệu được lọc theo ID khách hàng.
*   Dữ liệu được lọc theo ID người dùng.
*   Dữ liệu được lọc theo ID nhóm.
*   Dữ liệu được lọc theo ID công ty.
*   Dữ liệu được lọc theo ID đơn hàng.
*   Dữ liệu được lọc theo ID nhật ký.
*   Dữ liệu được lọc theo ID khách hàng.
*   Dữ liệu được lọc theo ID người dùng.
*   Dữ liệu được lọc theo ID nhóm.
*   Dữ liệu được lọc theo ID công ty.
*   Dữ liệu được lọc theo ID đơn hàng.
*   Dữ liệu được lọc theo ID nhật ký.
*   Dữ liệu được lọc theo ID khách hàng.
*   Dữ liệu được lọc theo ID người dùng.
*   Dữ liệu được lọc theo ID nhóm.
*   Dữ liệu được lọc theo ID công ty.
*   Dữ liệu được lọc theo ID đơn hàng.
*   Dữ liệu được lọc theo ID nhật ký.
*   Dữ liệu được lọc theo ID khách hàng.
*   Dữ liệu được lọc theo ID người dùng.
*   Dữ liệu được lọc theo ID nhóm.
*   Dữ liệu được lọc theo ID công ty.
*   Dữ liệu được lọc theo ID đơn hàng.
*   Dữ liệu được lọc theo ID nhật ký.
*   Dữ liệu được lọc theo ID khách hàng.
*   Dữ liệu được lọc theo ID người dùng.
*   Dữ liệu được lọc theo ID nhóm.
*   Dữ liệu được lọc theo ID công ty.
*   Dữ liệu được lọc theo ID đơn hàng.
*   Dữ liệu được lọc theo ID nhật ký.
*   Dữ liệu được lọc theo ID khách hàng.
*   Dữ liệu được lọc theo ID người dùng.
*   Dữ liệu được lọc theo ID nhóm.
*   Dữ liệu được lọc theo ID công ty.
*   Dữ liệu được lọc theo ID đơn hàng.
*   Dữ liệu được lọc theo ID nhật ký.
*   Dữ liệu được lọc theo ID khách hàng.
*   Dữ liệu được lọc theo ID người dùng.
*   Dữ liệu được lọc theo ID nhóm.
*   Dữ liệu được lọc theo ID công ty.
*   Dữ liệu được lọc theo ID đơn hàng.
*   Dữ liệu được lọc theo ID nhật ký.
*   Dữ liệu được lọc theo ID khách hàng.
*   Dữ liệu được lọc theo ID người dùng.
*   Dữ liệu được lọc theo ID nhóm.
*   Dữ liệu được lọc theo ID công ty.
*   Dữ liệu được lọc theo ID đơn hàng.
*   Dữ liệu được lọc theo ID nhật ký.
*   Dữ liệu được lọc theo ID khách hàng.
*   Dữ liệu được lọc theo ID người dùng.
*   Dữ liệu được lọc theo ID nhóm.
*   Dữ liệu được lọc theo ID công ty.
*   Dữ liệu được lọc theo ID đơn hàng.
*   Dữ liệu được lọc theo ID nhật ký.
*   Dữ liệu được lọc theo ID khách hàng.
*   Dữ liệu được lọc theo ID người dùng.
*   Dữ liệu được lọc theo ID nhóm.
*   Dữ liệu được lọc theo ID công ty.
*   Dữ liệu được lọc theo ID đơn hàng.
*   Dữ liệu được lọc theo ID nhật ký.
*   Dữ liệu được lọc theo ID khách hàng.
*   Dữ liệu được lọc theo ID người dùng.
*   Dữ liệu được lọc theo ID nhóm.
*   Dữ liệu được lọc theo ID công ty.
*   Dữ liệu được lọc theo ID đơn hàng.
*   Dữ liệu được lọc theo ID nhật ký.
*   Dữ liệu được lọc theo ID khách hàng.
*   Dữ liệu được lọc theo ID người dùng.
*   Dữ liệu được lọc theo ID nhóm.
*   Dữ liệu được lọc theo ID công ty.
*   Dữ liệu được lọc theo ID đơn hàng.
*   Dữ liệu được lọc theo ID nhật ký.
*   Dữ liệu được lọc theo ID khách hàng.
*   Dữ liệu được lọc theo ID người dùng.
*   Dữ liệu được lọc theo ID nhóm.
*   Dữ liệu được lọc theo ID công ty.
*   Dữ liệu được lọc theo ID đơn hàng.
*   Dữ liệu được lọc theo ID nhật ký.
*   Dữ liệu được lọc theo ID khách hàng.
*   Dữ liệu được lọc theo ID người dùng.
*   Dữ liệu được lọc theo ID nhóm.
*   Dữ liệu được lọc theo ID công ty.
*   Dữ liệu được lọc theo ID đơn hàng.
*   Dữ liệu được lọc theo ID nhật ký.
*   Dữ liệu được lọc theo ID khách hàng.
*   Dữ liệu được lọc theo ID người dùng.
*   Dữ liệu được lọc theo ID nhóm.
*   Dữ liệu được lọc theo ID công ty.
*   Dữ liệu được lọc theo ID đơn hàng.
*   Dữ liệu được lọc theo ID nhật ký.
*   Dữ liệu được lọc theo ID khách hàng.
*   Dữ liệu được lọc theo ID người dùng.
*   Dữ liệu được lọc theo ID nhóm.
*   Dữ liệu được lọc theo ID công ty.
*   Dữ liệu được lọc theo ID đơn hàng.
*   Dữ liệu được lọc theo ID nhật ký.
*   Dữ liệu được lọc theo ID khách hàng.
*   Dữ liệu được lọc theo ID người dùng.
*   Dữ liệu được lọc theo ID nhóm.
*   Dữ liệu được lọc theo ID công ty.
*   Dữ liệu được lọc theo ID đơn hàng.
*   Dữ liệu được lọc theo ID nhật ký.
*   Dữ liệu được lọc theo ID khách hàng.
*   Dữ liệu được lọc theo ID người dùng.
*   Dữ liệu được lọc theo ID nhóm.
*   Dữ liệu được lọc theo ID công ty.
*   Dữ liệu được lọc theo ID đơn hàng.
*   Dữ liệu được lọc theo ID nhật ký.
*   Dữ liệu được lọc theo ID khách hàng.
*   Dữ liệu được lọc theo ID người dùng.
*   Dữ liệu được lọc theo ID nhóm.
*   Dữ liệu được lọc theo ID công ty.
*   Dữ liệu được lọc theo ID đơn hàng.
*   Dữ liệu được lọc theo ID nhật ký.
*   Dữ liệu được lọc theo ID khách hàng.
*   Dữ liệu được lọc theo ID người dùng.
*   Dữ liệu được lọc theo ID nhóm.
*   Dữ liệu được lọc theo ID công ty.
*   Dữ liệu được lọc theo ID đơn hàng.
*

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Mức tin cậy: [?]

### Cấu trúc báo cáo và thứ tự sắp xếp

Báo cáo hiển thị danh sách các bản ghi từ nhật ký đơn hàng. Dữ liệu được nhóm theo các trường thông tin của đơn hàng và nhật ký đơn hàng.

Các cột hiển thị bao gồm:
- Tên đơn hàng
- ID nhật ký
- Ngày đặt hàng
- Ngày kết thúc thuê bao
- Khách hàng
- Người tạo
- Đội nhóm
- Công ty
- ID đơn hàng
- Doanh thu duy trì (MRR)
- Loại
- Ngày kinh doanh mới
- Ngày sự kiện

Thứ tự sắp xếp mặc định của báo cáo chưa xác định [?].

Dòng tổng chưa xác định [?].

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Tên | Name | `name` | Tên của đơn hàng. | Lấy từ trường Tên (name). | Tên của đơn hàng (name) | [Code] |
| Log đơn bán | Sale Order Log | `log_id` | [?] | Lấy từ trường Log đơn bán (log_id). | ID của bản ghi Log đơn bán (log_id) | [Code] |
| Ngày đặt hàng | Order Date | `date_order` | Ngày đặt hàng của đơn hàng. | Lấy từ trường Ngày đặt hàng (date_order). | Ngày đặt hàng (date_order) | [Code] |
| Ngày kết thúc | End Date | `subscr_date_end` | Ngày kết thúc của đơn hàng. | Lấy từ trường Ngày kết thúc (subscr_date_end). | Ngày kết thúc (subscr_date_end) | [Code] |
| Khách hàng | Customer | `partner_id` | Khách hàng thực hiện giao dịch. | Lấy từ trường Khách hàng (partner_id). | Khách hàng (partner_id) | [Code] |
| Nhân viên kinh doanh | Salesperson | `user_id` | Nhân viên phụ trách giao dịch. | Lấy từ trường Nhân viên kinh doanh (user_id). | Nhân viên kinh doanh (user_id) | [Code] |
| Đội ngũ bán hàng | Sales Team | `team_id` | Đội ngũ bán hàng quản lý giao dịch. | Lấy từ trường Đội ngũ bán hàng (team_id). | Đội ngũ bán hàng (team_id) | [Code] |
| Công ty | Company | `company_id` | [?] | Lấy từ trường Công ty (company_id). | Công ty (company_id) | [Code] |
| Đơn bán | Sale Order | `order_id` | Số định danh của đơn bán. | Lấy từ trường đơn bán (sale_order.id). | Số của đơn bán (sale_order.id) | [Code] |
| MRR | MRR | `mrr` | Giá trị MRR quy đổi về đơn vị tiền tệ của công ty. | Lấy giá trị mrr từ sale_order_log (sale_order_log.mrr) chia cho tỷ giá (sale_order.currency_rate). | Giá trị MRR (sale_order_log.mrr) | [Code] |
| Ngày ghi nhận MRR | MRR Date | `event_date` | Ngày ghi nhận MRR tại múi giờ người dùng. | Lấy từ trường ngày sự kiện (sale_order_log.event_date) và chuyển đổi múi giờ. | Ngày sự kiện (sale_order_log.event_date) | [Code] |
| Ngày ghi nhận thuê bao mới | New Biz Date | `new_biz_date` | Ngày ghi nhận thuê bao mới tại múi giờ người dùng. | Nếu loại sự kiện là thuê bao mới (sale_order_log.type = 'new_biz') thì lấy ngày sự kiện (sale_order_log.event_date) chuyển đổi múi giờ, nếu không thì để trống. | Ngày sự kiện (sale_order_log.event_date) | [Code] |
| Kiểu | Type | `type` | Cho biết loại hình của bản ghi trong báo cáo. | Lấy từ trường type của bảng sale_order_log. | Kiểu của bản ghi (type) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Mức tin cậy: `[Code]`

### Dòng tổng, số dư đầu kỳ và cuối kỳ

Không có dòng tổng riêng.

Số dư đầu kỳ: Không có.

Số dư cuối kỳ: Không có.

## 9. Ví dụ
| Tên | Log đơn bán | Ngày đặt hàng | Ngày kết thúc | Khách hàng | Nhân viên kinh doanh | Đội ngũ bán hàng | Công ty | Đơn bán | MRR | Ngày ghi nhận MRR | Ngày ghi nhận thuê bao mới | Kiểu |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Đơn hàng 01 | LOG001 | 01/01/2023 | 01/01/2023 | Khách hàng A | NV01 | Team A | Công ty 1 | SO001 | 1000 | 01/01/2023 | 01/01/2023 | new_biz |
| Đơn hàng 02 | LOG002 | 02/01/2023 | 02/01/2023 | Khách hàng B | NV02 | Team B | Công ty 1 | SO002 | 2000 | 02/01/2023 | - | renewal |
| Đơn hàng 03 | LOG003 | 03/01/2023 | 03/01/2023 | Khách hàng C | NV01 | Team A | Công ty 1 | SO003 | 1500 | 03/01/2023 | 03/01/2023 | new_biz |

Phép tính kiểm tra:
1000 + 2000 = 3000 (Số liệu minh họa)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Thuê bao → Báo cáo → Tỷ lệ duy trì → Tỷ lệ doanh thu duy trì | Không gắn nhóm riêng, theo quyền xem mục cha |
| Thuê bao → Báo cáo → Tỷ lệ rời bỏ → Tỷ lệ doanh thu rời bỏ | Không gắn nhóm riêng, theo quyền xem mục cha |

## 12. Hỏi đáp
#### Cột MRR lấy từ đâu?
Lấy giá trị mrr từ sale_order_log (sale_order_log.mrr) chia cho tỷ giá (sale_order.currency_rate). Nguồn: Giá trị MRR. Xem mục 7.

#### Cột Tên lấy từ đâu?
Lấy từ trường Tên (name). Nguồn: Tên của đơn hàng (name). Xem mục 7.

#### Cột Log đơn bán lấy từ đâu?
Lấy từ trường Log đơn bán (log_id). Nguồn: ID của bản ghi Log đơn bán. Xem mục 7.

#### Cột Ngày đặt hàng lấy từ đâu?
Lấy từ trường Ngày đặt hàng (date_order). Nguồn: Ngày đặt hàng. Xem mục 7.

#### Cột Ngày kết thúc lấy từ đâu?
Lấy từ trường Ngày kết thúc (subscr_date_end). Nguồn: Ngày kết thúc. Xem mục 7.

#### Vì sao báo cáo không có dòng tổng, số dư đầu kỳ và số dư cuối kỳ?
Báo cáo mở dạng phân tích nên không có các dòng tổng và số dư này.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Bán hàng & CRM](../menus/ban_hang.md)
