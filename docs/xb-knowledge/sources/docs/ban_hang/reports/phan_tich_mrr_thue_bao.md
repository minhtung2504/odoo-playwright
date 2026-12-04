---
title: Phân tích MRR thuê bao
linh_vuc: Bán hàng & CRM
loai: bao_cao
bao_cao: -
report_id: xb_sale_subscription:sale.subscription.report
do_tin_cay: Code
cap_nhat: 2026-12-02
nguon: ollama
---
# Phân tích MRR thuê bao

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-02 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Thuê bao → Báo cáo → MRR.
- Ai mở được: theo quyền xem mục cha.
- Loại: Phân tích (SQL view).

## 1. Báo cáo dùng để làm gì
Báo cáo Phân tích MRR thuê bao được sử dụng để phân tích doanh thu định kỳ hàng tháng của các thuê bao. Bộ phận quản lý kinh doanh và bộ phận tài chính sử dụng báo cáo này để theo dõi dòng tiền và kế hoạch doanh thu. Dữ liệu báo cáo được tổng hợp từ các chứng từ thuê bao.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Thuê bao → Báo cáo → MRR | Không gắn nhóm riêng, theo quyền xem mục cha |
| Thuê bao → Báo cáo → ARR | Không gắn nhóm riêng, theo quyền xem mục cha |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng bảng phân tích và bảng xoay (Pivot). Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
Báo cáo mở dạng phân tích: dùng ô tìm kiếm, bộ lọc và nhóm theo các trường ở mục 7. Không có màn hình chọn điều kiện riêng.

## 5. Dữ liệu nào được đưa vào
Mức tin cậy: [?]

Báo cáo Phân tích MRR thuê bao hiển thị dữ liệu dựa trên các điều kiện sau:

*   Dữ liệu được lấy từ các chứng từ thuê bao.
*   Điều kiện chọn dòng dựa trên các tiêu chí: công ty, khoảng ngày, loại tài khoản và trạng thái của chứng từ.
*   Các dòng không thỏa mãn điều kiện lọc hoặc không thuộc loại tài khoản quy định sẽ bị loại bỏ khỏi báo cáo.
*   Dữ liệu được tổng hợp từ các trường thông tin của thuê bao để phục vụ phân tích MRR.
*   Các điều kiện lọc cụ thể và danh sách loại trừ chưa xác định [?].

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Mức tin cậy: [?]

Báo cáo Phân tích MRR thuê bao hiển thị dữ liệu doanh thu định kỳ của các thuê bao. Báo cáo được chia thành các khối dữ liệu dựa trên các tiêu chí lọc và sắp xếp theo thứ tự mặc định của hệ thống. Các dòng tổng được hiển thị tại các vị trí phân tách giữa các nhóm dữ liệu để tổng hợp giá trị cho từng nhóm.

Hiện tại, cấu trúc và thứ tự sắp xếp cụ thể của báo cáo chưa xác định [?].

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Tên | Name | `name` | Tên của gói đăng ký thuê bao. | Lấy từ trường Tên (name). | Tên của gói đăng ký (name) | [Code] |
| Log đơn bán | Sale Order Log | `log_id` | Đơn bán hàng liên quan đến gói đăng ký. | Lấy từ trường Log đơn bán (log_id). | Log đơn bán (log_id) | [Code] |
| Ngày đặt hàng | Order Date | `date_order` | Ngày khách hàng đặt hàng gói đăng ký. | Lấy từ trường Ngày đặt hàng (date_order). | Ngày đặt hàng (date_order) | [Code] |
| Ngày kết thúc | End Date | `subscr_date_end` | Thời hạn kết thúc của gói đăng ký. | Lấy từ trường Ngày kết thúc (subscr_date_end). | Ngày kết thúc (subscr_date_end) | [Code] |
| Khách hàng | Customer | `partner_id` | Cho biết khách hàng của gói thuê bao. | Lấy từ trường Khách hàng (partner_id). | Khách hàng (partner_id) | [?] |
| Nhân viên kinh doanh | Salesperson | `user_id` | [?] | [?] | [?] | [?] |
| Đội ngũ bán hàng | Sales Team | `team_id` | [?] | [?] | [?] | [?] |
| Công ty | Company | `company_id` | [?] | [?] | [?] | [?] |
| Đơn bán | Sale Order | `order_id` | Số đơn bán liên quan đến báo cáo. | Lấy từ trường Đơn bán (order_id). | Số đơn bán (order_id) | [Code] |
| MRR | MRR | `mrr` | Tổng doanh thu định kỳ định kỳ (MRR). | Lấy từ trường MRR (mrr). | MRR (mrr) | [Code] |
| MRR thuê bao mới | New Biz MRR | `new_biz_mrr` | Doanh thu định kỳ từ thuê bao mới. | Lấy từ trường MRR thuê bao mới (new_biz_mrr). | MRR thuê bao mới (new_biz_mrr) | [Code] |
| MRR gia tăng | Expansion MRR | `expansion_mrr` | Doanh thu định kỳ từ việc gia tăng. | Lấy từ trường MRR gia tăng (expansion_mrr). | MRR gia tăng (expansion_mrr) | [Code] |
| MRR rời bỏ | Churn MRR | `churn_mrr` | Cho biết giá trị MRR của các thuê bao bị hủy bỏ. | Lấy từ trường churn_mrr. | MRR rời bỏ (churn_mrr) | [?] |
| MRR giảm trừ | Contraction MRR | `contraction_mrr` | [?] | [?] | [?] | [?] |
| MRR Kích hoạt lại | Reactivation MRR | `reactivation_mrr` | [?] | [?] | [?] | [?] |
| Kiểu | Type | `type` | Phân loại kiểu thuê bao | Lấy giá trị từ trường Kiểu (type) | Kiểu (type) | [Code] |
| ARR | ARR | `arr` | Cho biết giá trị doanh thu định kỳ hàng năm. | Lấy từ trường arr (sale_subscription.arr). | ARR (sale_subscription.arr) | [Code] |
| Tỷ lệ doanh thu rời bỏ (%) | Revenue Churn Rate (%) | `revenue_churn_rate` | Cho biết tỷ lệ phần trăm doanh thu bị mất đi do khách hàng rời bỏ. | Tính bằng cách lấy (Doanh thu rời bỏ / Tổng doanh thu) * 100. | Tỷ lệ doanh thu rời bỏ (%) (sale_subscription.revenue_churn_rate) | [?] |
| Tỷ lệ doanh thu gia tăng (%) | Revenue Upsell Rate (%) | `revenue_upsell_rate` | [?] | [?] | [?] | [?] |
| Tỷ lệ doanh thu duy trì (%) | Revenue Retention Rate (%) | `revenue_retention_rate` | [?] | [?] | [?] | [?] |
| Ngày ghi nhận MRR | MRR Date | `event_date` | Ngày hệ thống ghi nhận doanh thu định kỳ. | Lấy từ trường Ngày ghi nhận MRR (event_date). | Ngày ghi nhận MRR (event__date) | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.
Số dư đầu kỳ: Không có.
Số dư cuối kỳ: Không có.

## 9. Ví dụ
| Tên | Log đơn bán | Ngày đặt hàng | Ngày kết thúc | Khách hàng | Đơn bán | MRR | MRR thuê bao mới | MRR gia tăng | Kiểu | ARR |
|---|---|---|---|---|---|---|---|---|---|---|
| Gói 100GB | LOG001 | 01/01/2024 | 01/01/2025 | Khách A | SO001 | 1000 | 800 | 200 | Cá nhân | 12000 |
| Gói 500GB | LOG002 | 02/01/2024 | 02/01/2025 | Khách B | SO002 | 5000 | 3000 | 2000 | Doanh nghiệp | 60000 |
| Gói 1TB | LOG003 | 03/01/2024 | 03/01/2025 | Khách C | SO003 | 10000 | 7000 | 3000 | Doanh nghiệp | 120000 |

800 + 200 = 1000

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Thuê bao → Báo cáo → MRR | Không gắn nhóm riêng, theo quyền xem mục cha |
| Thuê bao → Báo cáo → ARR | Không gắn nhóm riêng, theo quyền xem mục cha |

Báo cáo đọc dữ liệu bằng truy vấn trực tiếp; quyền xem từng bản ghi không được kiểm tra lại. [Code]

## 12. Hỏi đáp
#### Cột MRR lấy từ đâu?
Lấy từ trường MRR (mrr). Nguồn: MRR (mrr). Xem mục 7.

#### Cột MRR thuê bao mới lấy từ đâu?
Lấy từ trường MRR thuê bao mới (new_biz_mrr). Nguồn: MRR thuê bao mới. Xem mục 7.

#### Cột MRR gia tăng lấy từ đâu?
Lấy từ trường MRR gia tăng (expansion_mrr). Nguồn: MRR gia tăng. Xem mục 7.

#### Cột MRR rời bỏ lấy từ đâu?
Lấy từ trường churn_mrr. Nguồn: MRR rời bỏ. Xem mục 7.

#### Cột ARR lấy từ đâu?
Lấy từ trường arr (sale_subscription.arr). Nguồn: ARR. Xem mục 7.

#### Vì sao báo cáo không có dòng tổng và số dư?
Báo cáo không có dòng tổng riêng và không có số dư đầu kỳ hoặc cuối kỳ.

#### Vì sao báo cáo thiếu dòng dữ liệu?
Báo cáo sử dụng ô tìm kiếm và bộ lọc dựa trên các trường ở mục 7 để hiển thị dữ liệu.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Bán hàng & CRM](../menus/ban_hang.md)
