---
title: Task Report
linh_vuc: Dự án & Thi công
loai: bao_cao
bao_cao: -
report_id: odoo_job_costing_management:task_report
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Task Report

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Task Report được sử dụng để tổng hợp và theo dõi tiến độ thực hiện công việc của các dự án. Quản lý dự án và người phụ trách công việc sử dụng báo cáo này để xem xét khối lượng công việc đã hoàn thành, thời gian thực tế và các tài nguyên đã tiêu thụ. Dữ liệu báo cáo được trích xuất từ các công việc, bảng phân bổ thời gian, kế hoạch vật tư và các lệnh xuất kho liên quan.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Báo cáo Task Report được trích xuất từ dữ liệu của công việc.

- Báo cáo được in từ các công việc được chọn.
- Với mỗi công việc, hệ thống sinh ra các dòng dữ liệu dựa trên các mối quan hệ: người thực hiện (user_ids), bảng chấm công (timesheet_ids), công việc con (child_task_ids), kế hoạch vật tư (material_plan_ids), vật tư đã tiêu thụ (consumed_material_ids), yêu cầu cấp phát (picking_ids), các dòng yêu cầu cấp phát (move_ids) và chuyển kho vật tư (stock_move_id).
- Các dòng con được lọc và hiển thị dựa trên các trường tương ứng của từng loại dữ liệu (ví dụ: tên sản phẩm, mô tả, số lượng, đơn vị tính, ngày yêu cầu, trạng thái...).

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bao gồm các nhóm thông tin sau:

Phần đầu
Bao gồm các hàng tiêu đề cột và các ô gộp cho các nhóm dữ liệu sau:
- Dự án, Khách hàng, Người thực hiện, Ngày giao việc, Hạn chót.
- Ngày, Người dùng, Mô tả, Tài khoản phân tích, Thời lượng.
- Giờ lập kế hoạch ban đầu, Giờ thực tế, Giờ còn lại.
- Tiêu đề công việc, Dự án, Người được giao, Giờ lập kế hoạch ban đầu, Giờ còn lại, Giai đoạn.
- Sản phẩm, Mô tả, Số lượng, Đơn vị tính.
- Sản phẩm, Mô tả, Số lượng, Đơn vị tính.
- Tham chiếu, Khu vực vị trí đích, Ngày yêu cầu, Tài khoản phân tích, Trạng thái.
- Loại yêu cầu, Ngày, Sản phẩm, Mô tả.

Phần thân
Các dòng dữ liệu được hiển thị theo thứ tự chứng từ được chọn, bao gồm các nhóm:
- Thông tin chung của công việc (bao gồm các trường: tên, giai đoạn, dự án, khách hàng, người thực hiện, ngày giao việc, hạn chót).
- Chi tiết thời gian (bao gồm các trường: ngày, người dùng, mô tả, tài khoản phân tích, thời lượng).
- Chỉ số giờ (bao gồm các trường: giờ lập kế hoạch ban đầu, giờ thực tế, giờ còn lại).
- Danh sách công việc con (bao gồm các trường: tên, dự án, người thực hiện, giờ lập kế hoạch ban đầu, giờ còn lại, giai đoạn).
- Kế hoạch vật tư (bao gồm các trường: sản phẩm, mô tả, số lượng, đơn vị tính).
- Vật tư đã tiêu thụ (bao gồm các trường: sản phẩm, mô tả, số lượng, đơn vị tính).
- Danh sách lấy hàng (bao gồm các trường: tên, khu vực vị trí đích, ngày yêu cầu, tài khoản phân tích, trạng thái).
- Danh sách chuyển động (bao gồm các trường: loại yêu cầu, ngày tạo, sản phẩm, mô tả).
- Danh sách chuyển động kho (bao gồm các trường: sản phẩm, tên, số lượng, đơn vị tính).

Phần cuối
Báo cáo không có dòng tổng.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Project | Project | `t-field=doc.project_id.name` | Tên dự án của công việc | Lấy từ trường Tên của dự án liên kết | Tên dự án (project_id.name) | [Code] |
| Customer | Customer | `t-field=doc.partner_id.name` | [?] | [?] | [?] | [?] |
| Assignees | Assignees | `t-field=user.name` | Người thực hiện nhiệm vụ | [?] | Người thực hiện nhiệm vụ (Assignees) | [Code] |
| Assigning Date | Assigning Date | `t-field=doc.date_assign` | [?] | [?] | [?] | [?] |
| Deadline | Deadline | `t-field=doc.date_deadline` | Thời hạn hoàn thành công việc | Lấy từ trường Ngày hết hạn trên báo cáo | Ngày hết hạn (date_deadline) | [Code] |
| Date | Date | `t-field=time.date` | Thời điểm ghi nhận nhiệm vụ | [?] | Ngày (Date) | [Code] |
| User | User | `t-field=time.user_id.name` | [?] | [?] | [?] | [?] |
| Description | Description | `t-field=time.name` | [?] | [?] | [?] | [?] |
| Analytic Account | Analytic Account | `t-field=time.account_id.name` | [?] | [?] | [?] | [?] |
| Duration | Duration | `t-field=time.unit_amount` | Thời gian thực hiện công việc | Lấy giá trị từ trường Thời gian thực hiện (unit_amount). | Thời gian thực hiện (unit_amount) | [Code] |
| Initially Planned Hours | Initially Planned Hours | `t-field=doc.allocated_hours` | [?] | [?] | [?] | [?] |
| Effective Hours | Effective Hours | `t-field=doc.effective_hours` | [?] | [?] | [?] | [?] |
| Remaining Hours | Remaining Hours | `t-field=doc.remaining_hours` | [?] | [?] | [?] | [?] |
| Task Title | Task Title | `t-field=subtask.name` | Tên công việc con | Lấy từ trường Tên công việc con (subtask.name) | Tên công việc con (Task Title) | [Code] |
| Project | Project | `t-field=subtask.project_id.name` | [?] | [?] | [?] | [?] |
| Assigned To | Assigned To | `t-field=user.name` | Người chịu trách nhiệm thực hiện công việc | Lấy từ tên của người được chỉ định trong hệ thống | Người chịu trách nhiệm (Assigned To) | [Code] |
| Intially Planned Hours | Intially Planned Hours | `t-field=subtask.allocated_hours` | Số giờ kế hoạch ban đầu của công việc con. | Lấy từ trường allocated_hours của đối tượng subtask. | Số giờ kế hoạch ban đầu (subtask.allocated_hours) | [Code] |
| Remaining Hours | Remaining Hours | `t-field=subtask.remaining_hours` | Số giờ còn lại của công việc con. | Lấy từ trường remaining_hours của đối tượng subtask. | Số giờ còn lại (subtask.remaining_hours) | [Code] |
| Stage | Stage | `t-field=subtask.stage_id.name` | Giai đoạn của công việc con. | Lấy từ trường name của đối tượng stage_id. | Giai đoạn (subtask.stage_id.name) | [Code] |
| Product | Product | `t-field=plan.product_id.name` | Sản phẩm trong kế hoạch vật tư. | Lấy từ trường name của đối tượng product_id. | Sản phẩm (plan.product_id.name) | [Code] |
| Description | Description | `t-field=plan.description` | Cho biết mô tả của kế hoạch vật tư. | Lấy từ trường description của đối tượng plan. | Mô tả kế hoạch vật tư (plan.description) | [Code] |
| Quantity | Quantity | `t-field=plan.product_uom_qty` | Cho biết số lượng vật tư trong kế hoạch. | Lấy từ trường product_uom_qty của đối tượng plan. | Số lượng vật tư kế hoạch (plan.product_uom_qty) | [Code] |
| Unit of Measure | Unit of Measure | `t-field=plan.product_uom.name` | Cho biết đơn vị tính của vật tư trong kế hoạch. | Lấy từ trường product_uom.name của đối tượng plan. | Đơn vị tính vật tư kế hoạch (plan.product_uom.name) | [Code] |
| Product | Product | `t-field=consumed.product_id.name` | Cho biết tên sản phẩm vật tư đã tiêu thụ. | Lấy từ trường product_id.name của đối tượng consumed. | Sản phẩm tiêu thụ (consumed.product_id.name) | [Code] |
| Description | Description | `t-field=consumed.description` | Mô tả nội dung công việc | Lấy từ trường Mô tả của công việc | Mô tả (Description) | [Code] |
| Quantity | Quantity | `t-field=consumed.product_uom_qty` | [?] | [?] | [?] | [?] |
| Unit of Measure | Unit of Measure | `t-field=consumed.product_uom.name` | [?] | [?] | [?] | [?] |
| Reference | Reference | `t-field=picking.name` | Số tham chiếu của công việc | Lấy từ trường Tên công việc (name) | Số tham chiếu (Reference) | [Code] |
| Destination Location Zone | Destination Location Zone | `t-field=picking.location_id.name` | [?] | [?] | [?] | [?] |
| Requisition Date | Requisition Date | `t-field=picking.request_date` | [?] | [?] | [?] | [?] |
| Analytic Account | Analytic Account | `t-field=picking.analytic_account_id.name` | [?] | [?] | [?] | [?] |
| Status | Status | `t-field=picking.state` | [?] | [?] | [?] | [?] |
| Requisition Type | Requisition Type | `t-field=move.requisition_type` | Loại yêu cầu | Lấy giá trị từ trường Loại yêu cầu trên bản ghi | Loại yêu cầu (requisition_type) | [Code] |
| Date | Date | `t-field=move.create_date` | [?] | [?] | [?] | [?] |
| Product | Product | `t-field=move.product_id.name` | Tên sản phẩm | Lấy từ trường Tên sản phẩm trên bản ghi sản phẩm | Tên sản phẩm (product_id.name) | [Code] |
| Description | Description | `t-field=move.description` | Mô tả nội dung công việc | Lấy từ trường Mô tả của tác vụ | Mô tả (Description) | [Code] |
| Product | Product | `t-field=stocks_move.product_id.name` | Tên sản phẩm của công việc | Lấy từ tên sản phẩm gắn với công việc | Tên sản phẩm (stocks_move.product_id.name) | [Code] |
| Description | Description | `t-field=stocks_move.name` | Mô tả công việc | Lấy giá trị từ trường Tên công việc | Mô tả công việc (Description) | [Code] |
| Quantity | Quantity | `t-field=stocks_move.product_uom_qty` | Số lượng sản phẩm | Lấy từ trường sản phẩm số lượng đơn vị đo lường | Số lượng sản phẩm (product_uom_qty) | [Code] |
| Unit of Measure | Unit of Measure | `t-field=stocks_move.product_uom.name` | Đơn vị tính của sản phẩm | Lấy từ tên đơn vị tính của sản phẩm liên quan đến tác vụ | Tên đơn vị tính (stocks_move.product_uom.name) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo công việc cung cấp thông tin chi tiết về tiến độ, thời gian và nguồn lực sử dụng cho các công việc con trong dự án. Báo cáo cho phép theo dõi số giờ kế hoạch, số giờ thực tế và số giờ còn lại của từng công việc.

#### Cột báo cáo



#### Ví dụ

| Project | Task Title | Intially Planned Hours | Remaining Hours |
|---|---|---|---|
| Dự án A | Thiết kế giao diện | 10 | 2 |
| Dự án A | Lập trình Backend | 20 | 5 |
| Dự án B | Viết tài liệu | 5 | 5 |

Kiểm tra: 10 - 8 = 2 (Số liệu minh họa)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột Project lấy từ đâu?
Lấy từ trường Tên của dự án liên kết. Nguồn: Tên dự án. Xem mục 7.

#### Cột Deadline lấy từ đâu?
Lấy từ trường Ngày hết hạn trên báo cáo. Nguồn: Ngày hết hạn. Xem mục 7.

#### Cột Duration lấy từ đâu?
Lấy giá trị từ trường Thời gian thực hiện (unit_amount). Nguồn: Thời gian thực hiện. Xem mục 7.

#### Cột Task Title lấy từ đâu?
Lấy từ trường Tên công việc con (subtask.name). Nguồn: Tên công việc con (Task Title). Xem mục 7.

#### Cột Assigned To lấy từ đâu?
Lấy từ tên của người được chỉ định trong hệ thống. Nguồn: Người chịu trách nhiệm (Assigned To). Xem mục 7.

#### Vì sao báo cáo không hiển thị dòng tổng?
Báo cáo không có dòng tổng riêng. Hệ thống hiển thị dữ liệu theo chứng từ đang chọn.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Dự án & Thi công](../menus/du_an_thi_cong.md)
