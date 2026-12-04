---
title: Purchase Requisition
linh_vuc: Mua hàng
loai: bao_cao
bao_cao: -
report_id: material_purchase_requisitions:report_purchase_requisition
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Purchase Requisition

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Đề nghị mua hàng được sử dụng để quản lý và theo dõi quá trình yêu cầu vật tư trong quy trình mua hàng. Bộ phận mua hàng và các bộ phận liên quan sử dụng báo cáo này để kiểm soát danh mục vật tư cần mua, số lượng và tiến độ phê duyệt. Dữ liệu báo cáo được lấy từ các chứng từ Đề nghị mua hàng.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: Excel (.xlsx). Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
- In từ chứng từ yêu cầu mua hàng.
- Vòng lặp qua các dòng trong chứng từ yêu cầu mua hàng để sinh dòng cho báo cáo.
- Các dòng con được lọc theo các trường và thông tin liên quan đến sản phẩm, đơn vị tính và nhà cung cấp.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bao gồm các phần sau:
- Phần đầu: Hiển thị các hàng tiêu đề cột và các ô gộp thông tin chung.
- Phần thân: Vòng lặp sinh dòng cho các chứng từ được chọn và các dòng chi tiết sản phẩm.
- Phần cuối: Không có dòng tổng.

#### Thứ tự sắp xếp
Các dòng trong báo cáo được sắp xếp theo thứ tự chứng từ được chọn.

#### Các nhóm tiêu đề và cột
Báo cáo hiển thị 3 nhóm tiêu đề gộp và các cột tương ứng:
- Nhóm thông tin chung: Gồm các cột Nhân viên, Ngày yêu cầu, Phòng ban, Ngày nhận, Người chịu trách nhiệm yêu cầu, Hạn định yêu cầu, Công ty, Tài khoản phân tích.
- Nhóm xác nhận và phê duyệt: Gồm các cột Xác nhận bởi, Ngày xác nhận, Quản lý phòng ban, Ngày phê duyệt phòng ban, Phê duyệt bởi, Ngày phê duyệt, Từ chối bởi, Ngày từ chối.
- Nhóm vị trí và vận chuyển: Gồm các cột Vị trí nguồn, Vị trí đích, Lệnh lấy hàng nội bộ, Lý do.
- Nhóm chi tiết yêu cầu: Gồm các cột Loại yêu cầu, Sản phẩm, Mô tả, Số lượng, Đơn vị tính, Nhà cung cấp.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Employee | - | `doc.employee_id` | Người yêu cầu mua hàng | Lấy từ trường Nhân viên trên yêu cầu mua hàng | Nhân viên (employee_id) | [Code] |
| Requisition Date | - | `doc.request_date` | Ngày yêu cầu mua hàng | Lấy từ trường Ngày yêu cầu trên đơn yêu cầu mua hàng | Ngày yêu cầu (request_date) | [Code] |
| Department | - | `doc.department_id.name` | [?] | [?] | [?] | [?] |
| Received Date | - | `doc.receive_date` | [?] | [?] | [?] | [?] |
| Requisition Responsible | - | `doc.requisiton_responsible_id.sudo().name` | [?] | [?] | [?] | [?] |
| Requisition Deadline | - | `doc.date_end` | [?] | [?] | [?] | [?] |
| Company | - | `doc.company_id.name` | Tên công ty chủ quản của yêu cầu mua hàng | Lấy từ trường Tên công ty trên bản ghi yêu cầu mua hàng | Tên công ty (company_id.name) | [Code] |
| Analytic Account | - | `doc.analytic_account_id.name` | [?] | [?] | [?] | [?] |
| Confirmed By | - | `doc.employee_confirm_id` | Người xác nhận yêu cầu mua hàng | Lấy giá trị từ trường Người xác nhận trên mẫu yêu cầu mua hàng | Người xác nhận (employee_confirm_id) | [Code] |
| Confirmed Date | - | `doc.confirm_date` | [?] | [?] | [?] | [?] |
| Department Manager | - | `doc.approve_manager_id` | [?] | [?] | [?] | [?] |
| Department Approval Date | - | `doc.managerapp_date` | [?] | [?] | [?] | [?] |
| Approved By | - | `doc.approve_employee_id` | [?] | [?] | [?] | [?] |
| Approved Date | - | `doc.userrapp_date` | [?] | [?] | [?] | [?] |
| Rejected By | - | `doc.reject_employee_id` | [?] | [?] | [?] | [?] |
| Rejected Date | - | `doc.userreject_date` | [?] | [?] | [?] | [?] |
| Source Location | - | `doc.location_id.name` | [?] | [?] | [?] | [?] |
| Destination Location | - | `doc.dest_location_id.name` | Địa điểm đến của yêu cầu mua hàng | Lấy từ tên của địa điểm đến trong yêu cầu mua hàng. | Tên của địa điểm đến (dest_location_id) | [Code] |
| Internal Picking | - | `doc.delivery_picking_id.name` | [?] | [?] | [?] | [?] |
| (trường) | - | `doc.reason` | [?] | [?] | [?] | [?] |
| (trường) | - | `line.requisition_type` | [?] | [?] | [?] | [?] |
| (trường) | - | `line.product_id.display_name` | [?] | [?] | [?] | [?] |
| (trường) | - | `line.qty` | [?] | [?] | [?] | [?] |
| (trường) | - | `line.uom.name` | [?] | [?] | [?] | [?] |
| (trường) | - | `vendore.name` | Tên nhà cung cấp | Lấy từ trường Tên nhà cung cấp (vendor.name) | Tên nhà cung cấp (vendor.name) | [Code] |
| (trường) | - | `doc.name` | Số hiệu yêu cầu mua hàng | Lấy từ trường Tên yêu cầu mua hàng (name) | Số hiệu yêu cầu mua hàng (name) | [Code] |
| (trường) | - | `doc.state` | [?] | [?] | [?] | [?] |
| (trường) | - | `doc.task_id.name` | Tên của yêu cầu mua hàng liên quan đến nhiệm vụ | Lấy từ trường Tên của nhiệm vụ liên quan | Tên của nhiệm vụ liên quan (task_id) | [Code] |
| (trường) | - | `doc.task_user_id.name` | Người phụ trách yêu cầu mua hàng | Lấy từ tên của người dùng được gán cho nhiệm vụ của yêu cầu mua hàng. | Người phụ trách yêu cầu mua hàng (nhan) | [Code] |
| (trường) | - | `doc.project_id.name` | [?] | [?] | [?] | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Employee | Requisition Date | Department | Received Date | Requisition Responsible | Requisition Deadline | Company | Analytic Account | Confirmed By | Confirmed Date | Department Manager | Department Approval Date | Approved By | Approved Date | Rejected By | Rejected Date | Source Location | Destination Location | Internal Picking | (trường) | (trường) | (trường) | (trường) | (trường) | (trường) | (trường) | (trường) | (trường) | (trường) | (trường) | (trường) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Nguyễn Văn A | 01/01/2024 | Phòng Kinh doanh | - | Trần Văn B | 10/01/2024 | Công ty X | - | Lê Văn C | 02/01/2024 | - | - | - | - | - | - | Kho A | Kho B | - | - | - | - | - | - | Nhà cung cấp Y | REQ001 | - | - | - | - | - |
| Trần Thị D | 02/01/2024 | Phòng Sản xuất | - | Nguyễn Văn E | 12/01/2024 | Công ty X | - | - | - | - | - | - | - | - | - | Kho A | Kho C | - | - | - | - | - | Nhà cung cấp Z | REQ002 | - | - | - | - | - |
| Lê Văn F | 03/01/2024 | Phòng Hành chính | - | Phạm Văn G | 15/01/2024 | Công ty X | - | - | - | - | - | - | - | - | - | Kho B | Kho D | - | - | - | - | - | Nhà cung cấp K | REQ003 | - | - | - | - | - |

Kiểm tra phép tính:
REQ001 + REQ002 = REQ003 (Số liệu minh họa)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột Employee lấy từ đâu?
Lấy từ trường Nhân viên trên yêu cầu mua hàng. Nguồn: Nhân viên. Xem mục 7.

#### Cột Requisition Date lấy từ đâu?
Lấy từ trường Ngày yêu cầu trên đơn yêu cầu mua hàng. Nguồn: Ngày yêu cầu. Xem mục 7.

#### Cột Company lấy từ đâu?
Lấy từ trường Tên công ty trên bản ghi yêu cầu mua hàng. Nguồn: Tên công ty. Xem mục 7.

#### Cột Confirmed By lấy từ đâu?
Lấy giá trị từ trường Người xác nhận trên mẫu yêu cầu mua hàng. Nguồn: Người xác nhận. Xem mục 7.

#### Cột Destination Location lấy từ đâu?
Lấy từ tên của địa điểm đến trong yêu cầu mua hàng. Nguồn: Tên của địa điểm đến. Xem mục 7.

#### Vì sao báo cáo không có bộ lọc?
Báo cáo in theo chứng từ đang chọn.

#### Vì sao báo cáo không có dòng tổng riêng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Mua hàng](../menus/mua_hang.md)
