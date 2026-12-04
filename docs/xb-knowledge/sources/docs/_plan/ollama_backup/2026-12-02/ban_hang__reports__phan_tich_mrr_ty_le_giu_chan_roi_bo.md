---
title: Phân tích MRR tỷ lệ giữ chân/rời bỏ
linh_vuc: Bán hàng & CRM
loai: bao_cao
bao_cao: -
report_id: xb_sale_subscription:subscr.mrr.churn.retention.report
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Phân tích MRR tỷ lệ giữ chân/rời bỏ

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Thuê bao → Báo cáo → Tỷ lệ duy trì → Tỷ lệ doanh thu duy trì.
- Ai mở được: theo quyền xem mục cha.
- Loại: Phân tích (SQL view).

## 1. Báo cáo dùng để làm gì
Báo cáo Phân tích MRR tỷ lệ giữ chân/rời bỏ giúp bộ phận kinh doanh và quản lý theo dõi doanh thu định kỳ từ khách hàng hiện tại và xác định tỷ lệ khách hàng ngừng sử dụng dịch vụ. Người dùng sử dụng báo cáo này để đánh giá sức khỏe danh mục thuê bao, lấy dữ liệu từ các bản ghi nhật ký đơn hàng và thông tin đơn hàng.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Thuê bao → Báo cáo → Tỷ lệ duy trì → Tỷ lệ doanh thu duy trì | Không gắn nhóm riêng, theo quyền xem mục cha |
| Thuê bao → Báo cáo → Tỷ lệ rời bỏ → Tỷ lệ doanh thu rời bỏ | Không gắn nhóm riêng, theo quyền xem mục cha |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng bảng phân tích và bảng xoay (pivot). Người dùng có thể xem trực tiếp trên màn hình và xuất báo cáo ra định dạng PDF hoặc Excel.

## 4. Bộ lọc và ảnh hưởng
Báo cáo mở dạng phân tích: dùng ô tìm kiếm, bộ lọc và nhóm theo các trường ở mục 7. Không có màn hình chọn điều kiện riêng.

## 5. Dữ liệu nào được đưa vào
*   Lấy dữ liệu từ các bản ghi trong Nhật ký đơn hàng (`sale_order_log`) kết nối với Đơn hàng (`sale_order`).
*   Lấy các trường thông tin bao gồm: Tên đơn hàng, ID nhật ký, ngày đặt hàng, ngày hết hạn thuê bao, thông tin khách hàng, thông tin người dùng, nhóm, công ty, ID đơn hàng, doanh thu định kỳ (MRR), loại nhật ký và ngày sự kiện.
*   Dữ liệu được lọc dựa trên các trường thuộc đơn hàng và nhật ký đơn hàng.
*   Dòng dữ liệu được lấy từ các bản ghi có sự liên kết giữa nhật ký đơn hàng và đơn hàng tương ứng.
*   Chưa xác định [?] điều kiện loại bỏ dòng dữ liệu.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị danh sách các bản ghi từ nhật ký đơn hàng. Dữ liệu được nhóm theo các trường thông tin bao gồm tên đơn hàng, ngày đặt hàng, ngày kết thúc thuê bao, thông tin khách hàng và thông tin nhân viên quản lý.

Các dòng dữ liệu được sắp xếp theo thứ tự mặc định của hệ thống. Dòng tổng không được xác định [?].

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Tên | Name | `name` | [?] | [?] | [?] | [?] |
| Log đơn bán | Sale Order Log | `log_id` | [?] | [?] | [?] | [?] |
| Ngày đặt hàng | Order Date | `date_order` | [?] | [?] | [?] | [?] |
| Ngày kết thúc | End Date | `subscr_date_end` | [?] | [?] | [?] | [?] |
| Khách hàng | Customer | `partner_id` | [?] | [?] | [?] | [?] |
| Nhân viên kinh doanh | Salesperson | `user_id` | [?] | Lấy từ trường user_id của đơn bán. | Nhân viên kinh doanh (user_id) | [Code] |
| Đội ngũ bán hàng | Sales Team | `team_id` | [?] | Lấy từ trường team_id của đơn bán. | Đội ngũ bán hàng (team_id) | [Code] |
| Công ty | Company | `company_id` | [?] | Lấy từ trường company_id của đơn bán. | Công ty (company_id) | [Code] |
| Đơn bán | Sale Order | `order_id` | [?] | Lấy từ trường id của đơn bán. | Đơn bán (order_id) | [Code] |
| MRR | MRR | `mrr` | [?] | Lấy giá trị mrr từ sale_order_log chia cho currency_rate của đơn bán. | MRR (mrr) | [Code] |
| Ngày ghi nhận MRR | MRR Date | `event_date` | [?] | Lấy từ trường event_date của bảng sale_order_log, chuyển đổi múi giờ từ UTC sang múi giờ của người dùng. | Ngày ghi nhận MRR (event_date) | [Code] |
| Ngày ghi nhận thuê bao mới | New Biz Date | `new_biz_date` | [?] | Lấy từ trường event_date của bảng sale_đ_log nếu kiểu là new_biz, nếu không thì để trống. | Ngày ghi nhận thuê bạc mới (new_biz_date) | [Code] |
| Kiểu | Type | `type` | [?] | Lấy từ trường type của bảng sale_order_log. | Kiểu (type) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.
Không có số dư đầu kỳ.
Không có số dư cuối kỳ.

## 9. Ví dụ
| Tên | Log đơn bán | Ngày đặt hàng | Ngày kết thúc | Khách hàng | Nhân viên kinh doanh | Đội ngũ bán hàng | Công ty | Đơn bán | MRR | Ngày ghi nhận MRR | Ngày ghi nhận thuê bao mới | Kiểu |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Đơn hàng 001 | LOG001 | 01/01/2023 | 01/01/2024 | Khách hàng A | Nguyễn Văn A | Team 1 | Công ty X | SO001 | 1000.00 | 01/01/2023 | 01/01/2023 | New Biz |
| Đơn hàng 002 | LOG002 | 02/01/2023 | 02/01/2024 | Khách hàng B | Trần Thị B | Team 1 | Công ty X | SO002 | 2000.00 | 02/01/2023 | - | Renewal |
| Đơn hàng 003 | LOG003 | 03/01/2023 | 03/01/2024 | Khách hàng C | Lê Văn C | Team 2 | Công ty X | SO003 | 1500.00 | 03/01/2023 | - | New Biz |

Kiểm tra phép tính:
1000.00 (MRR Đơn hàng 001) + 2000.00 (MRR Đơn hàng 002) = 3000.00 (Tổng MRR)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Thuê bao → Báo cáo → Tỷ lệ duy trì → Tỷ lệ doanh thu duy trì | Không gắn nhóm riêng, theo quyền xem mục cha |
| Thuê bao → Báo cáo → Tỷ lệ rời bỏ → Tỷ lệ doanh thu rời bỏ | Không gắn nhóm riêng, theo quyền xem mục cha |

## 12. Hỏi đáp
#### Cột MRR lấy từ đâu?
Lấy giá trị mrr từ sale_order_log chia cho currency_rate của đơn bán. Nguồn: MRR (mrr). Xem mục 7.

#### Cột Nhân viên kinh doanh lấy từ đâu?
Lấy từ trường user_id của đơn bán. Nguồn: Nhân viên kinh doanh. Xem mục 7.

#### Cột Đội ngũ bán hàng lấy từ đâu?
Lấy từ trường team_id của đơn bán. Nguồn: Đội ngũ bán hàng. Xem mục 7.

#### Cột Công ty lấy từ đâu?
Lấy từ trường company_id của đơn bán. Nguồn: Công ty. Xem mục 7.

#### Cột Đơn bán lấy từ đâu?
Lấy từ trường id của đơn bán. Nguồn: Đơn bán. Xem mục 7.

#### Vì sao báo cáo không có dòng tổng và số dư?
Báo cáo không có dòng tổng riêng và không có số dư đầu kỳ hoặc cuối kỳ.

#### Vì sao báo cáo thiếu dòng tổng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Bán hàng & CRM](../menus/ban_hang.md)
