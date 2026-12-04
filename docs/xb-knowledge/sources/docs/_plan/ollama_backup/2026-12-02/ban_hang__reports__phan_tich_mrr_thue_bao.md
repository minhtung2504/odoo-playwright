---
title: Phân tích MRR thuê bao
linh_vuc: Bán hàng & CRM
loai: bao_cao
bao_cao: -
report_id: xb_sale_subscription:sale.subscription.report
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Phân tích MRR thuê bao

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Thuê bao → Báo cáo → MRR.
- Ai mở được: theo quyền xem mục cha.
- Loại: Phân tích (SQL view).

## 1. Báo cáo dùng để làm gì
Báo cáo Phân tích MRR thuê bao dùng để phân tích doanh thu định kỳ hàng tháng của các thuê bao. Nhân viên quản lý thuê bao và bộ phận kinh doanh sử dụng báo cáo này để theo dõi biến động doanh thu. Dữ liệu được lấy từ các chứng từ liên quan đến thuê bao.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Thuê bao → Báo cáo → MRR | Không gắn nhóm riêng, theo quyền xem mục cha |
| Thuê bao → Báo cáo → ARR | Không gắn nhóm riêng, theo quyền xem mục cha |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng bảng phân tích và biểu đồ. Người dùng có thể xem dữ liệu trực tiếp trên màn hình, xem dưới dạng bảng xoay (Pivot) hoặc biểu đồ (Graph). Báo cáo không hỗ trợ xuất file PDF hoặc Excel.

## 4. Bộ lọc và ảnh hưởng
Báo cáo mở dạng phân tích: dùng ô tìm kiếm, bộ lọc và nhóm theo các trường ở mục 7. Không có màn hình chọn điều kiện riêng.

## 5. Dữ liệu nào được đưa vào
* Dữ liệu lấy từ các chứng từ thuộc loại Thuê bao.
* Điều kiện chọn dòng dựa trên công ty, khoảng ngày và loại tài khoản.
* Các dòng không thuộc phạm vi báo cáo sẽ bị loại bỏ dựa trên điều kiện lọc của hệ thống.
* Các điều kiện lọc cụ thể chưa xác định [?].

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Phân tích MRR thuê bao hiển thị dữ liệu doanh thu định kỳ hàng tháng của các thuê bao. Báo cáo được chia thành các khối dữ liệu dựa trên các tiêu chí lọc và nhóm dữ liệu từ hệ thống.

Thứ tự sắp xếp mặc định của báo cáo chưa xác định [?].

Dòng tổng của báo cáo nằm ở vị trí chưa xác định [?].

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Tên | Name | `name` | Tên của gói đăng ký. | Lấy từ trường Tên (name). | Tên (name) | [Code] |
| Log đơn bán | Sale Order Log | `log_id` | Log đơn bán hàng của gói đăng ký. | Lấy từ trường Log đơn bán (log_id). | Log đơn bán (log_id) | [Code] |
| Ngày đặt hàng | Order Date | `date_order` | Ngày đặt hàng của gói đăng ký. | Lấy từ trường Ngày đặt hàng (date_order). | Ngày đặt hàng (date_order) | [Code] |
| Ngày kết thúc | End Date | `subscr_date_end` | Ngày kết thúc của gói đăng ký. | Lấy từ trường Ngày kết thúc (subscr_date_end). | Ngày kết thúc (subscr_date_end) | [Code] |
| Khách hàng | Customer | `partner_id` | Khách hàng sử dụng gói đăng ký. | Lấy từ trường Khách hàng (partner_id). | Khách hàng (partner_id) | [Code] |
| Nhân viên kinh doanh | Salesperson | `user_id` | [?] | Lấy từ trường Nhân viên kinh doanh (user_id). | Nhân viên kinh doanh (user_id) | [Code] |
| Đội ngũ bán hàng | Sales Team | `team_id` | [?] | [?] | [?] | [?] |
| Công ty | Company | `company_id` | [?] | [?] | [?] | [?] |
| Đơn bán | Sale Order | `order_id` | [?] | [?] | [?] | [?] |
| MRR | MRR | `mrr` | [?] | [?] | [?] | [?] |
| MRR thuê bao mới | New Biz MRR | `new_biz_mrr` | [?] | Lấy giá trị từ trường new_biz_mrr. | MRR thuê bao mới (new_biz_mrr) | [?] |
| MRR gia tăng | Expansion MRR | `expansion_mrr` | [?] | [?] | [?] | [?] |
| MRR rời bỏ | Churn MRR | `churn_mrr` | [?] | [?] | [?] | [?] |
| MRR giảm trừ | Contraction MRR | `contraction_mrr` | [?] | [?] | [?] | [?] |
| MRR Kích hoạt lại | Reactivation MRR | `reactivation_mrr` | [?] | [?] | [?] | [?] |
| Kiểu | Type | `type` | [?] | Lấy từ trường Kiểu (type) | Kiểu (type) | [?] |
| ARR | ARR | `arr` | [?] | [?] | [?] | [?] |
| Tỷ lệ doanh thu rời bỏ (%) | Revenue Churn Rate (%) | `revenue_churn_rate` | [?] | [?] | [?] | [?] |
| Tỷ lệ doanh thu gia tăng (%) | Revenue Upsell Rate (%) | `revenue_upsell_rate` | [?] | [?] | [?] | [?] |
| Tỷ lệ doanh thu duy trì (%) | Revenue Retention Rate (%) | `revenue_retention_rate` | [?] | [?] | [?] | [?] |
| Ngày ghi nhận MRR | MRR Date | `event_date` | [?] | Lấy từ trường Ngày ghi nhận (sale.subscription.event_date) | Ngày ghi nhận MRR (sale.subscription.event_date) | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.
Không có số dư đầu kỳ.
Không có số dư cuối kỳ.

## 9. Ví dụ
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Tên | Name | `name` | Tên của gói đăng ký. | Lấy từ trường Tên (name). | Tên (name) | [Code] |
| Log đơn bán | Sale Order Log | `log_id` | Log đơn bán hàng của gói đăng ký. | Lấy từ trường Log đơn bán (log_id). | Log đơn bán (log_id) | [Code] |
| Ngày đặt hàng | Order Date | `date_order` | Ngày đặt hàng của gói đăng ký. | Lấy từ trường Ngày đặt hàng (date_order). | Ngày đặt hàng (date_order) | [Code] |
| Ngày kết thúc | End Date | `subscr_date_end` | Ngày kết thúc của gói đăng ký. | Lấy từ trường Ngày kết thúc (subscr_date_end). | Ngày kết thúc (subscr_date_end) | [Code] |
| Khách hàng | Customer | `partner_id` | Khách hàng sử dụng gói đăng ký. | Lấy từ trường Khách hàng (partner_id). | Khách hàng (partner_id) | [Code] |
| Nhân viên kinh doanh | Salesperson | `user_id` | Chưa xác định [?] | Lấy từ trường Nhân viên kinh doanh (user_id). | Nhân viên kinh doanh (user_id) | [Code] |
| Đội ngũ bán hàng | Sales Team | `team_id` | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] | [?] |
| Công ty | Company | `company_id` | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] | [?] |
| Đơn bán | Sale Order | `order_id` | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] | [?] |
| MRR | MRR | `mrr` | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] | [?] |
| MRR thuê bao mới | New Biz MRR | `new_biz_mrr` | Chưa xác định [?] | Lấy giá trị từ trường new_biz_mrr. | MRR thuê bao mới (new_biz_mrr) | [?] |
| MRR gia tăng | Expansion MRR | `expansion_mrr` | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] | [?] |
| MRR rời bỏ | Churn MRR | `churn_mrr` | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] | [?] |
| MRR giảm trừ | Contraction MRR | `contraction_mrr` | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] | [?] |
| MRR Kích hoạt lại | Reactivation MRR | `reactivation_mrr` | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] | [?] |
| Kiểu | Type | `type` | Chưa xác định [?] | Lấy từ trường Kiểu (type) | Kiểu (type) | [?] |
| ARR | ARR | `arr` | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] | [?] |
| Tỷ lệ doanh thu rời bỏ (%) | Revenue Churn Rate (%) | `revenue_churn_rate` | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] | [?] |
| Tỷ lệ doanh thu gia tăng (%) | Revenue Upsell Rate (%) | `revenue_upsell_rate` | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] | [?] |
| Tỷ lệ doanh thu duy trì (%) | Revenue Retention Rate (%) | `revenue_retention_rate` | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] | [?] |
| Ngày ghi nhận MRR | MRR Date | `event_date` | Chưa xác định [?] | Lấy từ trường Ngày ghi nhận (sale.subscription.event_date) | Ngày ghi nhận MRR (sale.subscription.event_date) | [?] |

| Tên | Log đơn bán | Ngày đặt hàng | Ngày kết thúc | Khách hàng | Nhân viên kinh doanh |
|---|---|---|---|---|---|
| Gói Cơ bản | LOG001 | 01/01/2023 | 01/01/2024 | Công ty A | Nguyễn Văn A |
| Gói Cao cấp | LOG002 | 02/01/2023 | 02/01/2024 | Công ty B | Trần Thị B |
| Gói VIP | LOG003 | 03/01/2023 | 03/01/2024 | Công ty C | Lê Văn C |

Kiểm tra phép tính:
Gói Cơ bản (LOG001) + Gói Cao cấp (LOG002) = 2 dòng dữ liệu.

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Thuê bao → Báo cáo → MRR | Không gắn nhóm riêng, theo quyền xem mục cha |
| Thuê bao → Báo cáo → ARR | Không gắn nhóm riêng, theo quyền xem mục cha |

Báo cáo đọc dữ liệu bằng truy vấn trực tiếp; quyền xem từng bản ghi không được kiểm tra lại. [Code]

## 12. Hỏi đáp
#### Cột MRR thuê bao mới lấy từ đâu?
Lấy giá trị từ trường new_biz_mrr. Nguồn: MRR thuê bao mới. Xem mục 7.

#### Cột Tên lấy từ đâu?
Lấy từ trường Tên (name). Nguồn: Tên (name). Xem mục 7.

#### Cột Log đơn bán lấy từ đâu?
Lấy từ trường Log đơn bán (log_id). Nguồn: Log đơn bán. Xem mục 7.

#### Cột Ngày đặt hàng lấy từ đâu?
Lấy từ trường Ngày đặt hàng (date_order). Nguồn: Ngày đặt hàng. Xem mục 7.

#### Cột Ngày kết thúc lấy từ đâu?
Lấy từ trường Ngày kết thúc (subscr_date_end). Nguồn: Ngày kết thúc. Xem mục 7.

#### Vì sao báo cáo không có dòng tổng và số dư?
Báo cáo không có dòng tổng riêng và không có số dư đầu kỳ hoặc cuối kỳ.

#### Vì sao báo cáo thiếu dòng dữ liệu?
Báo cáo sử dụng ô tìm kiếm và bộ lọc dựa trên các trường ở mục 7.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Bán hàng & CRM](../menus/ban_hang.md)
