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
Báo cáo Task Report được sử dụng để tổng hợp thông tin chi tiết về tiến độ, nguồn lực và vật tư của các công việc trong dự án. Quản lý dự án và người phụ trách công việc sử dụng báo cáo này để theo dõi khối lượng công việc thực tế so với kế hoạch. Dữ liệu được trích xuất từ các công việc, bảng chấm công, kế hoạch vật tư và các lệnh xuất kho liên quan.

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
- Hệ thống lặp qua các dòng thời gian (timesheet_ids) của mỗi công việc để hiển thị thông tin chi tiết về thời gian thực hiện.
- Hệ thống lặp qua các công việc con (child_task_ids) để hiển thị thông tin về tiến độ và phân bổ của từng công việc con.
- Hệ thống lặp qua các kế hoạch vật tư (material_plan_ids) và vật tư đã tiêu thụ (consumed_material_ids) để liệt kê chi tiết sản phẩm và số lượng.
- Hệ thống lặp qua các yêu cầu cấp phát (picking_ids) và các dòng yêu cầu (move_ids) để hiển thị thông tin về vị trí và trạng thái cấp phát.
- Hệ thống lặp qua dữ liệu di chuyển kho (stock_move_id) để hiển thị thông tin sản phẩm và số lượng thực tế từ mẫu in kế thừa.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Phần đầu của báo cáo bao gồm các hàng tiêu đề và các ô gộp cho các nhóm dữ liệu sau:
- Dự án, Khách hàng, Người thực hiện, Ngày giao việc, Hạn chót.
- Ngày, Người dùng, Mô tả, Tài khoản phân tích, Thời lượng.
- Giờ lập kế hoạch ban đầu, Giờ thực tế, Giờ còn lại.
- Tiêu đề công việc, Dự án, Người được giao, Giờ lập kế hoạch ban đầu, Giờ còn lại, Giai đoạn.
- Sản phẩm, Mô tả, Số lượng, Đơn vị tính.
- Sản phẩm, Mô tả, Số lượng, Đơn vị tính.
- Tham chiếu, Khu vực vị trí đích, Ngày yêu cầu, Tài khoản phân tích, Trạng thái.
- Loại yêu cầu, Ngày, Sản phẩm, Mô tả.
- Sản phẩm, Mô tả, Số lượng, Đơn vị tính.

Phần thân của báo cáo hiển thị dữ liệu theo thứ tự chứng từ được chọn, bao gồm các nhóm dòng sau:
- Dòng thông tin chung của công việc.
- Dòng chi tiết thời gian ghi nhận (Timesheet).
- Dòng thông tin giờ dự kiến và thực tế.
- Dòng chi tiết công việc con.
- Dòng kế hoạch vật tư.
- Dòng vật tư đã tiêu thụ.
- Dòng yêu cầu cấp phát.
- Dòng chuyển động kho (Move).
- Dòng chi tiết tiêu thụ vật tư của lệnh sản xuất.

Báo cáo không có dòng tổng.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Project | Project | `t-field=doc.project_id.name` | Tên dự án | Lấy từ trường Tên dự án trên bản ghi dự án | Tên dự án (project_id.name) | [Code] |
| Customer | Customer | `t-field=doc.partner_id.name` | Tên khách hàng | Lấy từ trường Tên trên đối tác liên quan | Tên khách hàng (doc.partner_id.name) | [Code] |
| Assignees | Assignees | `t-field=user.name` | Người thực hiện nhiệm vụ | [?] | Người thực hiện (Assignees) | [Code] |
| Assigning Date | Assigning Date | `t-field=doc.date_assign` | [?] | [?] | [?] | [?] |
| Deadline | Deadline | `t-field=doc.date_deadline` | Thời hạn hoàn thành công việc | Lấy từ trường Ngày hết hạn trên mẫu báo cáo | Ngày hết hạn (date_deadline) | [Code] |
| Date | Date | `t-field=time.date` | Ngày tạo báo cáo | Lấy từ trường Ngày tạo trên mẫu báo cáo | Ngày tạo (Date) | [Code] |
| User | User | `t-field=time.user_id.name` | [?] | [?] | [?] | [?] |
| Description | Description | `t-field=time.name` | Mô tả công việc | Lấy giá trị từ trường Tên công việc | Mô tả công việc (Description) | [Code] |
| Analytic Account | Analytic Account | `t-field=time.account_id.name` | [?] | [?] | [?] | [?] |
| Duration | Duration | `t-field=time.unit_amount` | Thời gian thực hiện công việc | Lấy giá trị từ trường Thời gian thực hiện (unit_amount). | Thời gian thực hiện (unit_amount) | [Code] |
| Initially Planned Hours | Initially Planned Hours | `t-field=doc.allocated_hours` | [?] | [?] | [?] | [?] |
| Effective Hours | Effective Hours | `t-field=doc.effective_hours` | [?] | [?] | [?] | [?] |
| Remaining Hours | Remaining Hours | `t-field=doc.remaining_hours` | [?] | [?] | [?] | [?] |
| Task Title | Task Title | `t-field=subtask.name` | Tên của công việc con | Lấy từ trường Tên của công việc con (subtask.name) | Tên của công việc con (Task Title) | [Code] |
| Project | Project | `t-field=subtask.project_id.name` | Tên dự án của công việc | Lấy từ tên dự án liên kết với công việc | Tên dự án (project_id.name) | [Code] |
| Assigned To | Assigned To | `t-field=user.name` | Người chịu trách nhiệm thực hiện công việc | Lấy từ trường tên người dùng trên hệ thống | Người chịu trách nhiệm (Assigned To) | [Code] |
| Intially Planned Hours | Intially Planned Hours | `t-field=subtask.allocated_hours` | Cho biết số giờ kế hoạch ban đầu của công việc con. | Lấy từ trường allocated_hours của đối tượng subtask. | Số giờ kế hoạch ban đầu (subtask.allocated_hours) | [Code] |
| Remaining Hours | Remaining Hours | `t-field=subtask.remaining_hours` | Cho biết số giờ còn lại của công việc con. | Lấy từ trường remaining_hours của đối tượng subtask. | Số giờ còn lại (subtask.remaining_hours) | [Code] |
| Stage | Stage | `t-field=subtask.stage_id.name` | Cho biết giai đoạn của công việc con. | Lấy từ trường name của đối tượng stage_id. | Giai đoạn (subtask.stage_id.name) | [Code] |
| Product | Product | `t-field=plan.product_id.name` | Cho biết tên sản phẩm trong kế hoạch vật tư. | Lấy từ trường name của đối tượng product_id. | Sản phẩm (plan.product_id.name) | [Code] |
| Description | Description | `t-field=plan.description` | Mô tả kế hoạch vật tư | Lấy từ trường mô tả của kế hoạch vật tư | Mô tả kế hoạch vật tư (plan.description) | [Code] |
| Quantity | Quantity | `t-field=plan.product_uom_qty` | Số lượng vật tư kế hoạch | Lấy từ trường số lượng vật tư kế hoạch | Số lượng vật tư kế hoạch (plan.product_uom_qty) | [Code] |
| Unit of Measure | Unit of Measure | `t-field=plan.product_uom.name` | Đơn vị tính | Lấy từ trường đơn vị tính của sản phẩm | Đơn vị tính (plan.product_uom.name) | [Code] |
| Product | Product | `t-field=consumed.product_id.name` | Sản phẩm tiêu thụ | Lấy từ trường tên sản phẩm tiêu thụ | Sản phẩm tiêu thụ (consumed.product_id.name) | [Code] |
| Description | Description | `t-field=consumed.description` | Mô tả nội dung công việc | Lấy từ trường Mô tả của tác vụ | Mô tả (Description) | [Code] |
| Quantity | Quantity | `t-field=consumed.product_uom_qty` | [?] | [?] | [?] | [?] |
| Unit of Measure | Unit of Measure | `t-field=consumed.product_uom.name` | [?] | [?] | [?] | [?] |
| Reference | Reference | `t-field=picking.name` | Số tham chiếu của công việc | Lấy từ trường Tên công việc (name) | Số tham chiếu (Reference) | [Code] |
| Destination Location Zone | Destination Location Zone | `t-field=picking.location_id.name` | [?] | [?] | [?] | [?] |
| Requisition Date | Requisition Date | `t-field=picking.request_date` | [?] | [?] | [?] | [?] |
| Analytic Account | Analytic Account | `t-field=picking.analytic_account_id.name` | [?] | [?] | [?] | [?] |
| Status | Status | `t-field=picking.state` | [?] | [?] | [?] | [?] |
| Requisition Type | Requisition Type | `t-field=move.requisition_type` | Loại yêu cầu | Lấy từ trường Loại yêu cầu trên đối tượng công việc | Loại yêu cầu (requisition_type) | [Code] |
| Date | Date | `t-field=move.create_date` | [?] | [?] | [?] | [?] |
| Product | Product | `t-field=move.product_id.name` | [?] | [?] | [?] | [?] |
| Description | Description | `t-field=move.description` | Mô tả nội dung công việc | Lấy từ trường Mô tả trên bản ghi công việc | Mô tả (Description) | [Code] |
| Product | Product | `t-field=stocks_move.product_id.name` | Tên sản phẩm liên quan đến công việc | Lấy từ tên sản phẩm trong dữ liệu di chuyển kho | Tên sản phẩm (stocks_move.product_id.name) | [Code] |
| Description | Description | `t-field=stocks_move.name` | Mô tả công việc | Lấy từ trường Tên công việc trên mẫu báo cáo | Mô tả công việc (Description) | [Code] |
| Quantity | Quantity | `t-field=stocks_move.product_uom_qty` | Số lượng sản phẩm | Lấy từ trường Số lượng sản phẩm trên bản ghi di chuyển kho. | Số lượng sản phẩm (product_uom_qty) | [Code] |
| Unit of Measure | Unit of Measure | `t-field=stocks_move.product_uom.name` | Đơn vị tính của sản phẩm | Lấy từ tên đơn vị tính của sản phẩm liên quan đến công việc | Tên đơn vị tính (stocks_move.product_uom.name) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo Task Report cung cấp thông tin chi tiết về tiến độ và khối lượng công việc của các công việc con (subtasks) trong dự án, bao gồm kế hoạch vật tư và thực tế tiêu thụ.

#### Cấu trúc báo cáo
Báo cáo hiển thị các thông tin sau:
*   Thông tin dự án và khách hàng: Tên dự án, tên khách hàng, người thực hiện nhiệm vụ, thời hạn hoàn thành và ngày tạo báo cáo.
*   Chi tiết công việc con: Tên công việc con, người chịu trách nhiệm, số giờ kế hoạch ban đầu, số giờ còn lại và giai đoạn hiện tại.
*   Kế hoạch và tiêu thụ vật tư: Tên sản phẩm, mô tả kế hoạch, số lượng vật tư kế hoạch, đơn vị tính và sản phẩm tiêu thụ.

#### Bảng cột


#### Ví dụ số liệu minh họa
Ví dụ về dữ liệu báo cáo cho một công việc con cụ thể:

| Task Title | Assigned To | Intially Planned Hours | Remaining Hours | Stage |
|---|---|---|---|---|
| Thiết kế giao diện | Nguyễn Văn A | 10 | 4 | Đang thực hiện |
| Kiểm thử chức năng | Trần Thị B | 5 | 5 | Chưa bắt đầu |
| Viết tài liệu | Lê Văn C | 3 | 0 | Hoàn thành |

Phép tính kiểm tra:
10 (Intially Planned Hours) - 6 (Thời gian đã thực hiện) = 4 (Remaining Hours)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột Project lấy từ đâu?
Lấy từ trường Tên dự án trên bản ghi dự án. Nguồn: Tên dự án. Xem mục 7.

#### Cột Customer lấy từ đâu?
Lấy từ trường Tên trên đối tác liên quan. Nguồn: Tên khách hàng. Xem mục 7.

#### Cột Deadline lấy từ đâu?
Lấy từ trường Ngày hết hạn trên mẫu báo cáo. Nguồn: Ngày hết hạn. Xem mục 7.

#### Cột Date lấy từ đâu?
Lấy từ trường Ngày tạo trên mẫu báo cáo. Nguồn: Ngày tạo (Date). Xem mục 7.

#### Cột Description lấy từ đâu?
Lấy giá trị từ trường Tên công việc. Nguồn: Mô tả công việc (Description). Xem mục 7.

#### Vì sao báo cáo không hiển thị dòng tổng?
Báo cáo không có dòng tổng riêng. Hệ thống hiển thị dữ liệu theo chứng từ đang chọn.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Dự án & Thi công](../menus/du_an_thi_cong.md)
