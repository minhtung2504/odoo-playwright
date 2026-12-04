---
title: Báo cáo tiến độ đánh giá PA
linh_vuc: Nhân sự & Lương
loai: bao_cao
bao_cao: -
report_id: cc1_pa:action_report_print_pa_progress_report
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Báo cáo tiến độ đánh giá PA

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo dùng để theo dõi tiến độ thực hiện đánh giá năng lực cá nhân (PA) của nhân viên. Bộ phận Nhân sự và Quản lý sử dụng báo cáo này để kiểm soát các giai đoạn đánh giá từ cấp cá nhân đến cấp quản lý. Dữ liệu báo cáo được tổng hợp từ các chứng từ đánh giá năng lực.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: Excel (.xlsx). Chọn nhiều chứng từ thì gộp vào một file, mỗi chứng từ một dòng/khối. Bố cục lấy từ file mẫu pa_progress_report_template.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Báo cáo này được trích xuất từ mẫu đánh giá nhân sự.

*   Dữ liệu được lấy từ mẫu đánh giá nhân sự.
*   Hệ thống duyệt qua danh sách các phòng ban để tạo dòng cho phần Tổng hợp.
*   Hệ thống duyệt qua danh sách các bản ghi đánh giá nhân sự để tạo dòng cho phần Báo cáo tiến độ PA 2024.
*   Các dòng trong phần Tổng hợp được lọc dựa trên mã phòng ban để tính toán số lượng nhân sự và trạng thái hoàn thành của các cấp.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Phần đầu
Báo cáo bao gồm các hàng tiêu đề và các ô gộp sau:
- BÁO CÁO TIẾN ĐỘ ĐÁNH GIÁ PA
- Thời gian xuất dữ liệu báo cáo:
- STT
- KHỐI
- PHÒNG/ BAN
- Số lượng nhân sự cần thực hiện PA
- CÁ NHÂN TỰ ĐÁNH GIÁ (gồm các nhóm: Đã thực hiện, Chưa thực hiện, % hoàn thành)
- QUẢN LÝ CẤP N PHÊ DUYỆT (gồm các nhóm: Đã thực hiện, Chưa thực hiện, % hoàn thành)
- QUẢN LÝ CẤP N+1 PHÊ DUYỆT (gồm các nhóm: Đã thực hiện, Chưa thực hiện, % hoàn thành)
- Tổng cộng

Phần thân
Dữ liệu được hiển thị qua 2 nhóm dòng chính:

1. Nhóm Tổng hợp: Hiển thị theo thứ tự các phòng ban.
   - Số lượng cột: 12 cột.
   - Các nhóm tiêu đề gộp: KHỐI, PHÒNG/ BAN, Số lượng nhân sự cần thực hiện PA, CÁ NHÂN TỰ ĐÁNH GIÁ, QUẢN LÝ CẤP N PHÊ DUYỆT, QUẢN LÝ CẤP N+1 PHÊ DUYỆT.

2. Nhóm Báo cáo tiến độ PA 2024: Hiển thị theo thứ tự chứng từ.
   - Số lượng cột: 18 cột.
   - Các nhóm tiêu đề gộp: Không có.

Phần cuối
- Tổng cộng (không có dữ liệu bổ sung).

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| STT | - | `idx + 1` | Số thứ tự của dòng dữ liệu. | Lấy từ chỉ số của vòng lặp cộng 1. | Số thứ tự (idx + 1) | [Code] |
| KHỐI | - | `department.parent_id.name or ''` | Tên khối chức năng của phòng ban. | Lấy từ tên của phòng ban cha. | Tên khối (department.parent_id.name) | [Code] |
| PHÒNG/ BAN / Tổng cộng | - | `department.name or ''` | Tên phòng ban hoặc dòng tổng cộng. | Lấy từ tên của phòng ban. | Tên phòng ban (department.name) | [Code] |
| Số lượng nhân sự cần thực hiện PA / 0 | - | `data['_object_'].search_count([('department_id', '=', department.id)])` | Số lượng nhân sự thuộc phòng ban đó. | Đếm số lượng bản ghi trong model với điều kiện phòng ban trùng khớp. | Số lượng nhân sự (data['_object_'].search_count([('department_id', '=', department.id)])) | [Code] |
| CÁ NHÂN TỰ ĐÁNH GIÁ / Đã thực hiện / 0 | - | `data['_object_'].search_count([('department_id', '=', department.id), ('state', 'in', ['submitted', 'confirmed', 'done']` | Số lượng nhân sự đã tự đánh giá. | Đếm số lượng bản ghi (hr.appraisal) có department_id trùng với phòng ban và trạng thái trong danh sách ['submitted', 'confirmed', 'done']. | Số lượng bản ghi (hr.appraisal) có trạng thái trong danh sách ['submitted', 'confirmed', 'done'] (state) | [Code] |
| CÁ NHÂN TỰ ĐÁNH GIÁ / Chưa thực hiện / 0 | - | `data['_object_'].search_count([('department_id', '=', department.id), ('state', 'not in', ['submitted', 'confirmed', 'do` | Số lượng nhân sự chưa tự đánh giá. | Đếm số lượng bản ghi (hr.appraisal) có department_id trùng với phòng ban và trạng thái không nằm trong danh sách ['submitted', 'confirmed', 'done']. | Số lượng bản ghi (hr.appraisal) có trạng thái không nằm trong danh sách ['submitted', 'confirmed', 'done'] (state) | [Code] |
| QUẢN LÝ CẤP N PHÊ DUYỆT / Đã thực hiện / 0 | - | `data['_object_'].search_count([('department_id', '=', department.id), ('state', 'in', ['confirmed', 'done'])])` | Số lượng nhân sự đã được cấp N phê duyệt. | Đếm số lượng bản ghi (hr.appraisal) có department_id trùng với phòng ban và trạng thái trong danh sách ['confirmed', 'done']. | Số lượng bản ghi (hr.appraisal) có trạng thái trong danh sách ['confirmed', 'done'] (state) | [Code] |
| QUẢN LÝ CẤP N PHÊ DUYỆT / Chưa thực hiện / 0 | - | `data['_object_'].search_count([('department_id', '=', department.id), ('state', 'not in', ['confirmed', 'done'])])` | Số lượng nhân sự chưa được cấp N cấp N phê duyệt. | Đếm số lượng bản ghi (hr.appraisal) có department_id trùng với phòng ban và trạng thái không nằm trong danh sách ['confirmed', 'done']. | Số lượng bản ghi (hr.appraisal) có trạng thái không nằm trong danh sách ['confirmed', 'done'] (state) | [Code] |
| QUẢN LÝ CẤP N+1 PHÊ DUYỆT / Đã thực hiện / 0 | - | `data['_object_'].search_count([('department_id', '=', department.id), ('state', '=', 'done')])` | Số lượng đánh giá hoàn thành bởi quản lý cấp N+1. | Đếm số lượng bản ghi có trạng thái là done và thuộc về phòng ban. | Số lượng quản lý cấp N+1 đã thực hiện (state) | [Code] |
| QUẢN LÝ CẤP N+1 PHÊ DUYỆT / Chưa thực hiện / 0 | - | `data['_object_'].search_count([('department_id', '=', department.id), ('state', '!=', 'done')])` | Số lượng đánh giá chưa hoàn thành bởi quản lý cấp N+1. | Đếm số lượng bản ghi có trạng thái khác với done và thuộc về phòng giây. | Số lượng quản lý cấp N+1 chưa thực hiện (state) | [Code] |
| Stt | - | `idx + 1` | Số thứ tự của dòng. | Lấy giá trị từ chỉ số của vòng lặp. | Số thứ tự (idx) | [Code] |
| MSNV | - | `pa.employee_id.code or ''` | Mã số nhân viên. | Lấy từ trường mã nhân viên của bản ghi. | Mã số nhân viên (employee_id.code) | [Code] |
| Họ và tên | - | `pa.employee_id.name or ''` | Cho biết tên của nhân viên. | Lấy từ trường tên của nhân viên (employee_id.name). | Họ và tên (employee_id.name) | [Code] |
| Khối | - | `pa.department_id.parent_id.name or ''` | Cho biết khối công việc của nhân viên. | Lấy từ trường tên của phòng ban cấp trên (department_id.parent_id.name). | Khối (department_id.parent_id.name) | [Code] |
| Phòng ban | - | `pa.department_id.name or ''` | Cho biết tên phòng ban của nhân viên. | Lấy từ thực hiện từ trường tên phòng ban (department_id.name). | Phòng ban (department_id.name) | [Code] |
| Chức danh | - | `pa.employee_id.job_id.name or ''` | Cho biết chức danh của nhân viên. | Lấy từ trường tên chức danh (employee_id.job_id.name). | Chức danh (employee_id.job_id.name) | [Code] |
| Cấp bậc | - | `pa.employee_id.grade_id.name or ''` | Cho biết cấp bậc của nhân viên. | Lấy từ trường tên cấp bậc của nhân viên (employee_id.grade_id.name). | Cấp bậc (employee_id.grade_id.name) | [Code] |
| Ký hiệu cấp bậc | - | `pa.employee_id.grade_id.code or ''` | Cho biết ký hiệu của cấp bậc. | Lấy từ trường ký hiệu cấp bậc của nhân viên (employee_id.grade_id.code). | Ký hiệu cấp bậc (employee_id.grade_id.code) | [Code] |
| Ngày vào công ty | - | `data['_tools_'].format_date(pa.employee_id.first_contract_date) or ''` | Cho biết ngày nhân viên vào công ty. | Định dạng ngày từ trường ngày vào công ty của nhân viên (employee_id.first_contract_date). | Ngày vào công ty (employee_id.first_contract_date) | [Code] |
| Ngày bắt đầu HĐLĐ | - | `data['_tools_'].format_date(pa.employee_id.first_non_trial_contract_date) or ''` | Cho biết ngày bắt đầu hợp đồng lao động. | Định dạng ngày từ trường ngày bắt đầu hợp đồng lao động của nhân viên (employee_id.first_non_trial_contract_date). | Ngày bắt đầu HĐLĐ (employee_id.first_non_trial_contract_dates) | [Code] |
| Cá nhân tự đánh giá | - | `pa.state in ['submitted', 'confirmed', 'done'] and 'Hoàn thành' or 'Chưa hoàn thành'` | Cho biết trạng thái hoàn thành của cá nhân tự đánh giá. | Kiểm tra trạng thái (state) của bản ghi. Nếu trạng thái nằm trong danh sách ['submitted', 'confirmed', 'done'] thì trả về 'Hoàn thành', ngược lại trả về 'Chưa hoàn thành'. | Trạng thái bản ghi (state) | [Code] |
| Cấp N đánh giá | - | `pa.state in ['confirmed', 'done'] and 'Hoàn thành' or 'Chưa hoàn thành'` | Cho biết trạng thái hoàn thành của cấp N đánh giá. | Kiểm tra trạng thái (state) của bản ghi. Nếu trạng thái nằm trong danh sách ['confirmed', 'done'] thì trả về 'Hoàn thành', ngược lượng lại trả về 'Chưa hoàn thành'. | Trạng thái bản ghi (state) | [Code] |
| Cấp N+1 phê duyệt | - | `pa.state == 'done' and 'Hoàn thành' or 'Chưa hoàn thành'` | Cho biết trạng thái hoàn thành của cấp N+1 phê duyệt. | Kiểm tra trạng thái (state) của bản ghi. Nếu trạng thái bằng 'done' thì trả về 'Hoàn thành', ngược lại trả về 'Chưa hoàn thành'. | Trạng thái bản ghi (state) | [Code] |
| Tên cấp N | - | `pa.manager_ids and pa.manager_ids[0].name or ''` | Cho biết tên của cấp quản lý cấp N. | Lấy tên từ danh sách quản lý (manager_ids). Nếu có dữ liệu thì lấy tên của quản lý đầu tiên. | Tên cấp quản lý (manager_ids) | [Code] |
| Tên cấp N+1 | - | `pa.indirect_manager_id.name or ''` | Cho biết tên của cấp quản lý trực tiếp cấp trên của cấp quản lý trực tiếp. | Lấy giá trị từ trường Tên cấp N+1 (indirect_manager_id.name). | Tên cấp N+1 (indirect_manager_id.name) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| STT | KHỐI | PHÒNG/ BAN / Tổng cộng | Số lượng nhân sự cần thực hiện PA / 0 | CÁ NHÂN TỰ ĐÁNH GIÁ / Đã thực hiện / 0 | CÁ NHÂN TỰ ĐÁNH GIÁ / Chưa thực hiện / 0 | QUẢN LÝ CẤP N PHÊ DUYỆT / Đã thực hiện / 0 | QUẢN LÝ CẤP N PHÊ DUYỆT / Chưa thực hiện / 0 | QUẢN LÝ CẤP N+1 PHÊ DUYỆT / Đã thực hiện / 0 | QUẢN LÝ CẤP N+1 PHÊ DUYỆT / Chưa thực hiện / 0 | Stt | MSNV | Họ và tên | Khối |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Khối Nhân sự | Phòng Hành chính | 10 | 8 | 2 | 5 | 5 | 3 | 7 | 1 | NV001 | Nguyễn Văn A | Khối Nhân sự |
| 2 | Khối Sản xuất | Xưởng May | 20 | 15 | 5 | 10 | 10 | 5 | 15 | 2 | NV002 | Trần Thị B | Khối Sản xuất |

Kiểm tra phép tính:
8 + 2 = 10

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột STT lấy từ đâu?
Lấy từ chỉ số của vòng lặp cộng 1. Nguồn: Số thứ tự (idx + 1). Xem mục 7.

#### Cột KHỐI lấy từ đâu?
Lấy từ tên của phòng ban cha. Nguồn: Tên khối. Xem mục 7.

#### Cột PHÒNG/ BAN / Tổng cộng lấy từ đâu?
Lấy từ tên của phòng ban. Nguồn: Tên phòng ban. Xem mục 7.

#### Cột Số lượng nhân sự cần thực hiện PA / 0 lấy từ đâu?
Đếm số lượng bản ghi trong model với điều kiện phòng ban trùng khớp. Nguồn: Số lượng nhân sự])). Xem mục 7.

#### Cột CÁ NHÂN TỰ ĐÁNH GIÁ / Đã thực hiện / 0 lấy từ đâu?
Đếm số lượng bản ghi (hr.appraisal) có department_id trùng với phòng ban và trạng thái trong danh sách ['submitted', 'confirmed', 'done']. Nguồn: Số lượng bản ghi có trạng thái trong danh sách ['submitted', 'confirmed', 'done'] (state). Xem mục 7.

#### Vì sao báo cáo không có bộ lọc?
Báo cáo in theo chứng từ đang chọn.

#### Vì sao báo cáo không có dòng tổng riêng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Nhân sự & Lương](../menus/nhan_su_luong.md)
