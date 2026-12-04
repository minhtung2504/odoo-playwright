---
title: Bảng tổng hợp kết quả PA
linh_vuc: Nhân sự & Lương
loai: bao_cao
bao_cao: -
report_id: cc1_pa:action_report_print_pa_result_summary
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Bảng tổng hợp kết quả PA

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Bảng tổng hợp kết quả PA được sử dụng để tổng hợp và trình bày kết quả đánh giá nhân sự định kỳ. Bộ phận Nhân sự sử dụng báo cáo này để xem xét các chỉ số KPI và năng lực của nhân viên dựa trên dữ liệu từ các chứng từ đánh giá năng lực.

### Bảng cột

| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
|---|---|---|---|---|---|
| THÔNG TIN CÁ NHÂN / STT | - | `idx + 1` | Số thứ tự | Số thứ tự trong danh sách | - |
| THÔNG TIN CÁ NHÂN / Mã nhân viên | - | `pa.employee_id.code` | Mã định danh nhân viên | Mã của nhân viên | Mã nhân viên (`employee_id.code`) |
| THÔNG TIN CÁ NHÂN / Họ và tên | - | `pa.employee_id.name` | Tên đầy đủ của nhân viên | Tên của nhân viên | Tên nhân viên (`employee_id.name`) |
| THÔNG TIN CÁ NHÂN / Khối | - | `pa.department_id.parent_id.name` | Khối quản lý | Tên của cấp trên trực tiếp của phòng ban | Tên cấp trên (`department_id.parent_id.name`) |
| THÔNG TIN CÁ NHÂN / Phòng Ban | - | `pa.department_id.name` | Phòng ban trực thuộc | Tên của phòng ban | Tên phòng ban (`department_id.name`) |
| THÔNG TIN CÁ NHÂN / Vị trí hiện tại | - | `pa.employee_id.job_id.name` | Chức danh công việc | Tên của vị trí công việc | Tên vị trí (`job_id.name`) |
| THÔNG TIN CÁ NHÂN / Tên cấp N | - | `pa.manager_ids[0].name` | Quản lý trực tiếp | Tên của quản lý đầu tiên trong danh sách quản lý | Tên quản lý (`manager_ids[0].name`) |
| THÔNG TIN CÁ NHÂN / Tên cấp N+1 | - | `pa.indirect_manager_id.name` | Quản lý cấp trên | Tên của quản lý gián tiếp | Tên quản lý gián tiếp (`indirect_manager_id.name`) |
| KẾT QUẢ THÀNH TÍCH CHUNG / KPI | - | `pa.kpi_score` | Điểm KPI | Điểm KPI chia cho 100 | Điểm KPI (`kpi_score`) |
| KẾT QUẢ THÀNH TÍCH CHUNG / Năng lực chung | - | `pa.capacity_score` | Điểm năng lực | Điểm năng lực chia cho 100 | Điểm năng lực (`capacity_score`) |
| KẾT QUẢ THÀNH TÍCH CHUNG / Kết quả thành tích chung | - | `pa.pa_score` | Điểm tổng hợp | Điểm thành tích chung chia cho 100 | Điểm thành tích chung (`pa_score`) |
| Mã nhân viên / 1 | - | `pa.employee_id.code` | Mã định danh nhân viên | Mã của nhân viên | Mã nhân viên (`employee_id.code`) |
| 31/12/2024 / Họ và tên / 2 | - | `pa.employee_id.name` | Tên đầy đủ của nhân viên | Tên của nhân viên | Tên nhân viên (`employee_id.name`) |
| Khối / 3 | - | `pa.department_id.parent_id.name` | Khối quản lý | Tên của cấp trên trực tiếp của phòng ban | Tên cấp trên (`department_id.parent_id.name`) |
| Phòng Ban / 4 | - | `pa.department_id.name` | Phòng ban trực thuộc | Tên của phòng ban | Tên phòng ban (`department_id.name`) |
| Vị trí hiện tại / 5 | - | `pa.employee_id.job_id.name` | Chức danh công việc | Tên của vị trí công việc | Tên vị trí (`job_id.name`) |
| Cấp bậc / 6 | - | `pa.employee_id.grade_id.code` | Cấp bậc nhân viên | Mã cấp bậc của nhân viên | Mã cấp bậc (`grade_id.code`) |
| Loại hợp đồng / 7 | - | `pa.employee_id.get_last_contract().job_type` | Loại hợp đồng | Loại công việc của hợp đồng gần nhất | Loại công việc (`job_type`) |
| Ngày vào công ty / 6 | - | `pa.employee_id.first_contract_date` | Ngày bắt đầu làm việc | Ngày của hợp đồng đầu tiên | Ngày hợp đồng đầu tiên (`first_contract_date`) |
| 15 / ĐÁNH GIÁ THÀNH TÍCH / KẾT QUẢ CÔNG VIỆC 2024 (KPI) / Tài chính / 10 | - | `sum(sum(line.ratio_complete * kpi.weight / 100 for line in kpi.line_ids.filtered(lambda l: l.kpi_group == 'Tài chính')) for kpi in pa.kpi_assessment_ids)` | Điểm KPI mảng Tài chính | Tổng điểm của các dòng thuộc nhóm Tài chính trong đánh giá KPI | Tổng điểm (`kpi_assessment_ids`) |
| 16 / ĐÁNH GIÁ THÀNH TÍCH / KẾT QUẢ CÔNG VIỆC 2024 (KPI) / Khách hàng / 11 | - | `sum(sum(line.ratio_complete * kpi.weight / 100 for line in kpi.line_ids.filtered(lambda l: l.kpi_group == 'Khách hàng')) for kpi in pa.kpi_assessment_ids)` | Điểm KPI mảng Khách hàng | Tổng điểm của các dòng thuộc nhóm Khách hàng trong đánh giá KPI | Tổng điểm (`kpi_assessment_ids`) |
| 17 / ĐÁNH GIÁ THÀNH TÍCH / KẾT QUẢ CÔNG VIỆC 2024 (KPI) / Quy trình / 12 | - | `sum(sum(line.ratio_complete * kpi.weight / 100 for line in kpi.line_ids.filtered(lambda l: l.kpi_group == 'Quy trình')) for kpi in pa.kpi_assessment_ids)` | Điểm KPI mảng Quy trình | Tổng điểm của các dòng thuộc nhóm Quy trình trong đánh giá KPI | Tổng điểm (`kpi_assessment_ids`) |
| 18 / ĐÁNH GIÁ THÀNH TÍCH / KẾT QUẢ CÔNG VIỆC 2024 (KPI) / Con Người / 13 | - | `sum(sum(line.ratio_complete * kpi.weight / 100 for line in kpi.line_ids.filtered(lambda l: l.kpi_group == 'Con người')) for kpi in pa.kpi_assessment_ids)` | Điểm KPI mảng Con Người | Tổng điểm của các dòng thuộc nhóm Con người trong đánh giá KPI | Tổng điểm (`kpi_assessment_ids`) |
| 26 / ĐÁNH GIÁ THÀNH TÍCH / NĂNG LỰC CHUNG (COMPETENCIES) / Quản trị sự thay đổi / 14 | - | `sum(pa.skill_ids.filtered(lambda s: s.skill_id.name == 'Quản trị sự thay đổi').mapped('level_progress'))` | Điểm Quản trị sự thay đổi | Tổng tiến độ của kỹ năng Quản trị sự thay đổi | Tổng tiến độ (`skill_ids`) |
| 27 / ĐÁNH GIÁ THÀNH TÍCH / NĂNG LỰC CHUNG (COMPETENCIES) / Quản lý dự án / 15 | - | `sum(pa.skill_ids.filtered(lambda s: s.skill_id.name == 'Quản lý dự án').mapped('level_progress'))` | Điểm Quản lý dự án | Tổng tiến độ của kỹ năng Quản lý dự án | Tổng tiến độ (`skill_ids`) |
| 28 / ĐÁNH GIÁ THÀNH TÍCH / NĂNG LỰC CHUNG (COMPETENCIES) / Quản trị rủi ro / 16 | - | `sum(pa.skill_ids.filtered(lambda s: s.skill_id.name == 'Quản trị rủi ro').mapped('level_progress'))` | Điểm Quản trị rủi ro | Tổng tiến độ của kỹ năng Quản trị rủi ro | Tổng tiến độ (`skill_ids`) |
| 29 / ĐÁNH GIÁ THÀNH TÍCH / NĂNG LỰC CHUNG (COMPETENCIES) / Giải quyết vấn đề & Ra quyết định / 17 | - | `sum(pa.skill_ids.filtered(lambda s: s.skill_id.name == 'Khả năng giải quyết vấn đề và ra quyết định').mapped('level_progress'))` | Điểm Giải quyết vấn đề | Tổng tiến độ của kỹ năng Khả năng giải quyết vấn đề và ra quyết định | Tổng tiến độ (`skill_ids`) |
| 30 / ĐÁNH GIÁ THÀNH TÍCH / NĂNG LỰC CHUNG (COMPETENCIES) / Lấy khách hàng làm trọng tậm / 18 | - | `sum(pa.skill_ids.filtered(lambda s: s.skill_id.name == 'Lấy khách hàng làm trọng tâm').mapped('level_progress'))` | Điểm Lấy khách hàng làm trọng tâm | Tổng tiến độ của kỹ năng Lấy khách hàng làm trọng tâm | Tổng tiến độ (`skill_ids`) |
| 31 / ĐÁNH GIÁ THÀNH TÍCH / NĂNG LỰC CHUNG (COMPETENCIES) / Kiến thức & Kinh nghiệm / 19 | - | `sum(pa.skill_ids.filtered(lambda s: s.skill_id.name == 'Kiến thức & Kinh nghiệm').mapped('level_progress'))` | Điểm Kiến thức & Kinh nghiệm | Tổng tiến độ của kỹ năng Kiến thức & Kinh nghiệm | Tổng tiến độ (`skill_ids`) |
| 32 / ĐÁNH GIÁ THÀNH TÍCH / NĂNG LỰC CHUNG (COMPETENCIES) / Năng lực lãnh đạo (tùy theo cấp bậc) / 20 | - | `sum(pa.skill_ids.filtered(lambda s: s.skill_id.name in ['Xây dựng niềm tin', 'Sự trao quyền', 'Nhạy bén trong kinh doanh', 'Tư duy hoạch định chiến lược']).mapped('level_progress'))` | Điểm Năng lực lãnh đạo | Tổng tiến độ của các kỹ năng thuộc nhóm Năng lực lãnh đạo | Tổng tiến độ (`skill_ids`) |
| 26 | KẾT QUẢ THÀNH TÍCH CHUNG / KPI (tỷ trọng 80%) / 21 | `pa.kpi_score` | Điểm KPI (80%) | Điểm KPI chia cho 100 | Điểm KPI (`kpi_score`) |
| 27 | KẾT QUẢ THÀNH TÍCH CHUNG / Năng lực chung (tỷ trọng 20%) / 22 | `pa.capacity_score` | Điểm Năng lực (20%) | Điểm năng lực chia cho 100 | Điểm năng lực (`capacity_score`) |
| 28 | KẾT QUẢ THÀNH TÍCH CHUNG / Kết quả thành tích chung / 23 | `pa.pa_score` | Điểm tổng hợp | Điểm thành tích chung chia cho 100 | Điểm thành tích chung (`pa_score`) |

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: Excel (.xlsx). Chọn nhiều chứng từ thì gộp vào một file, mỗi chứng từ một dòng/khối. Bố cục lấy từ file mẫu pa_result_summary_template.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Báo cáo này được trích xuất từ mẫu in của loại chứng từ Đánh giá nhân sự.

*   Dữ liệu được trích xuất từ model Đánh giá nhân sự.
*   Hệ thống thực hiện vòng lặp qua danh sách các bản ghi Đánh giá nhân sự để sinh ra các dòng dữ liệu cho báo cáo.
*   Các dòng dữ liệu được lọc và hiển thị dựa trên các điều kiện trong mẫu in.
*   Báo cáo không có bộ lọc.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Bảng tổng hợp kết quả PA được thiết kế với cấu trúc gồm các phần chính sau:

#### Phần đầu
Phần này bao gồm các hàng tiêu đề và các ô gộp để phân loại thông tin. Các nhóm tiêu đề gộp bao gồm:
- THÔNG TIN CÁ NHÂN
- KẾT QUẢ THÀNH TÍCH CHUNG
- CAREER ORIENTATION (ĐỊNH HƯỚNG NGHỀ NGHIỆP)

#### Phần thân
Phần thân của báo cáo chứa dữ liệu chi tiết của từng bản ghi. Các dòng được hiển thị theo thứ tự của chứng từ được chọn. Báo cáo hiển thị tổng cộng 36 cột dữ liệu, bao gồm:
- Các thông tin định danh nhân viên (STT, Mã nhân viên, Họ và tên, Khối, Phòng Ban, Vị trí hiện tại, Tên cấp N, Tên cấp N+1).
- Các chỉ số đánh giá thành tích (KPI, Năng lực chung, Kết quả thành tích chung).
- Chi tiết kết quả công việc 2024 theo từng nhóm (Tài chính, Khách hàng, Quy trình, Con Người).
- Các chỉ số năng lực chung (Quản trị sự thay đổi, Quản lý dự án, Quản trị rủi ro, Giải quyết vấn đề & Ra quyết định, Lấy khách hàng làm trọng tâm, Kiến thức & Kinh nghiệm, Năng lực lãnh đạo).
- Các chỉ số định hướng nghề nghiệp (Tiếp tục làm việc ở vị trí cũ, Làm việc tại vị trí cũ nhưng thay đổi Phòng Ban, Thuyên chuyển sang một vị trí khác cùng cấp nhưng không thay đổi Phòng Ban, Thuyên chuyển sang một vị trí khác cùng cấp và thay đổi Phòng Ban, Thuyên chuyển lên vị trí ở cấp cao hơn nhưng không thay đổi Phòng Ban).

#### Phần cuối
Báo cáo không có dòng tổng.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| THÔNG TIN CÁ NHÂN / STT | - | `idx + 1` | Số thứ tự của nhân viên trong danh sách. | Lấy giá trị tăng dần từ 1. | Số thứ tự (idx + 1) | [Code] |
| THÔNG TIN CÁ NHÂN / Mã nhân viên | - | `pa.employee_id.code or ''` | Mã định danh của nhân viên. | Lấy từ trường Mã nhân viên (employee_id.code). | Mã nhân viên (pa.employee_id.code) | [Code] |
| THÔNG TIN CÁ NHÂN / Họ và tên | - | `pa.employee_id.name or ''` | Họ và tên đầy đủ của nhân viên. | Lấy từ trường Họ và tên (pa.employee_id.name). | Họ và tên (pa.employee_id.name) | [Code] |
| THÔNG TIN CÁ NHÂN / Khối | - | `pa.department_id.parent_id.name or ''` | Khối chức năng của nhân viên. | Lấy từ trường tên của cấp trên trực tiếp của phòng ban (pa.department_id.parent_id.name). | Khối (pa.department_id.parent_id.name) | [Code] |
| THÔNG TIN CÁ NHÂN / Phòng Ban | - | `pa.department_id.name or ''` | Cho biết tên phòng ban của nhân viên. | Lấy từ trường tên phòng ban. | Phòng Ban (department_id.name) | [Code] |
| THÔNG TIN CÁ NHÂN / Vị trí hiện tại | - | `pa.employee_id.job_id.name or ''` | Cho biết vị trí công việc hiện tại của nhân viên. | Lấy từ trường tên vị trí công việc. | Vị trí hiện tại (employee_id.job_id.name) | [Code] |
| THÔNG TIN CÁ NHÂN / Tên cấp N | - | `pa.manager_ids and pa.manager_ids[0].name or ''` | Cho biết tên cấp quản lý trực tiếp. | Lấy từ trường tên cấp quản lý trực tiếp. | Tên cấp N (manager_ids.name) | [Code] |
| THÔNG TIN CÁ NHÂN / Tên cấp N+1 | - | `pa.indirect_manager_id.name or ''` | Cho biết tên cấp quản lý cấp trên của cấp quản lý trực tiếp. | Lấy từ trường tên cấp quản lý cấp trên. | Tên cấp N+1 (indirect_manager_id.name) | [Code] |
| KẾT QUẢ THÀNH TÍCH CHUNG / KPI | - | `pa.kpi_score / 100` | Cho biết kết quả KPI của nhân viên. | Lấy giá trị pa.kpi_score chia cho 100. | Kết quả KPI (pa.kpi_score) | [Code] |
| KẾT QUẢ THÀNH TÍCH CHUNG / Năng lực chung | - | `pa.capacity_score / 100` | Cho biết kết quả năng lực chung của nhân viên. | Lấy giá trị pa.capacity_score chia cho 100. | Kết quả năng lực chung (pa.capacity_score) | [Code] |
| KẾT QUẢ THÀNH TÍCH CHUNG / Kết quả thành tích chung | - | `pa.pa_score / 100` | Cho biết kết quả thành tích chung của nhân viên. | Lấy giá trị pa.pa_score chia cho 100. | Kết quả thành tích chung (pa.pa_score) | [Code] |
| THÔNG TIN CÁ NHÂN / STT / 0 | - | `idx + 1` | Số thứ tự của nhân viên trong danh sách. | Lấy chỉ số idx cộng thêm 1. | Số thứ tự (idx) | [Code] |
| Mã nhân viên / 1 | - | `pa.employee_id.code or ''` | Mã định danh của nhân viên. | Lấy từ trường mã nhân viên (employee_id.code). | Mã nhân viên (employee_id.code) | [Code] |
| 31/12/2024 / Họ và tên / 2 | - | `pa.employee_id.name or ''` | Họ và tên của nhân viên. | Lấy từ trường tên nhân viên (employee_id.name). | Họ và tên (employee_id.name) | [Code] |
| Khối / 3 | - | `pa.department_id.parent_id.name or ''` | Khối quản lý của phòng ban. | Lấy từ trường tên của phòng ban cấp trên (department_id.parent_id.name). | Khối (department_id.parent_id.name) | [Code] |
| Phòng Ban / 4 | - | `pa.department_id.name or ''` | Tên phòng ban trực thuộc. | Lấy từ trường tên phòng ban (department_id.name). | Phòng Ban (department_id.name) | [Code] |
| Vị trí hiện tại / 5 | - | `pa.employee_id.job_id.name or ''` | Cho biết vị trí công việc hiện tại của nhân viên. | Lấy tên vị trí từ trường job_id của nhân viên. | Vị trí hiện tại (pa.employee_id.job_id.name) | [Code] |
| Cấp bậc / 6 | - | `pa.employee_id.grade_id.code or ''` | Cho biết cấp bậc của nhân viên. | Lấy mã cấp bậc từ trường grade_id.code của nhân viên. | Cấp bậc (pa.employee_id.grade_id.code) | [Code] |
| Loại hợp đồng / 7 | - | `pa.employee_id.sudo().get_last_contract() and dict(data['_object_'].env['hr.contract.type']._fields['job_type']._descrip` | Cho biết loại hợp đồng của nhân viên. | Lấy mô tả loại hợp đồng từ hợp đồng gần nhất của nhân viên. | Loại hợp đồng (pa.employee_id.sudo().get_last_contract()) | [Code] |
| Ngày vào công ty / 6 | - | `pa.employee_id.first_contract_date or ''` | Cho biết ngày nhân viên bắt đầu làm việc tại công ty. | Lấy ngày từ trường first_contract_date của nhân viên. | Ngày vào công ty (pa.employee_id.first_contract_date) | [Code] |
| 15 / ĐÁNH GIÁ THÀNH TÍCH / KẾT QUẢ CÔNG VIỆC 2024 (KPI) / Tài chính / 10 | - | `sum(sum(line.ratio_complete * kpi.weight / 100 for line in kpi.line_ids.filtered(lambda l: l.kpi_group == 'Tài chính')) ` | Cột cho biết kết quả KPI thuộc nhóm Tài chính. | Tính tổng của tổng (tỷ lệ hoàn thành * trọng số / 100) cho các dòng thuộc nhóm Tài chính. Chia cho 100. | Kết quả KPI nhóm Tài chính (kpi_assessment_ids) | [Code] |
| 16 / ĐÁNH GIÁ THÀNH TÍCH / KẾT QUẢ CÔNG VIỆC 2024 (KPI) / Khách hàng / 11 | - | `sum(sum(line.ratio_complete * kpi.weight / 100 for line in kpi.line_ids.filtered(lambda l: l.kpi_group == 'Khách hàng'))` | Cột cho biết kết quả KPI thuộc nhóm Khách hàng. | Tính tổng của tổng (tỷ lệ hoàn thành * trọng số / 100) cho các dòng thuộc nhóm Khách hàng. Chia cho 100. | Kết quả KPI nhóm Khách hàng (kpi_assessment_ids) | [Code] |
| 17 / ĐÁNH GIÁ THÀNH TÍCH / KẾT QUẢ CÔNG VIỆC 2024 (KPI) / Quy trình / 12 | - | `sum(sum(line.ratio_complete * kpi.weight / 100 for line in kpi.line_ids.filtered(lambda l: l.kpi_group == 'Quy trình')) ` | Cột cho biết kết quả KPI thuộc nhóm Quy trình. | Tính tổng của tổng (tỷ lệ hoàn thành * trọng số / 100) cho các dòng thuộc nhóm Quy trình. Chia cho 100. | Kết quả KPI nhóm Quy trình (kpi_assessment_ids) | [Code] |
| 18 / ĐÁNH GIÁ THÀNH TÍCH / KẾT QUẢ CÔNG VIỆC 2024 (KPI) / Con Người / 13 | - | `sum(sum(line.ratio_complete * kpi.weight / 100 for line in kpi.line_ids.filtered(lambda l: l.kpi_group == 'Con người')) ` | Cột cho biết kết quả KPI nhóm Con Người. | Tính tổng của tổng (tỷ lệ hoàn thành * trọng số / 100) cho các dòng thuộc nhóm Con người. Chia cho 100. | Kết quả KPI nhóm Con người (kpi_assessment_ids) | [Code] |
| 26 / ĐÁNH GIÁ THÀNH TÍCH / NĂNG LỰC CHUNG (COMPETENCIES) / Quản trị sự thay đổi / 14 | - | `sum(pa.skill_ids.filtered(lambda s: s.skill_id.name == 'Quản trị sự thay đổi').mapped('level_progress')) / 20` | Cột cho biết mức độ hoàn thành kỹ năng Quản trị sự thay đổi. | Tính tổng điểm tiến độ cấp độ của các kỹ năng có tên là Quản trị sự thay đổi rồi chia cho 20. | Tổng điểm tiến độ kỹ năng Quản trị sự thay đổi (skill_ids) [?] | [Code] |
| 27 / ĐÁNH GIÁ THÀNH TÍCH / NĂNG LỰC CHUNG (COMPETENCIES) / Quản lý dự án / 15 | - | `sum(pa.skill_ids.filtered(lambda s: s.skill_id.name == 'Quản lý dự án').mapped('level_progress')) / 20` | Cột cho biết mức độ hoàn thành kỹ năng Quản lý dự án. | Tính tổng điểm tiến độ cấp độ của các kỹ năng có tên là Quản lý dự án rồi chia cho 20. | Tổng điểm tiến độ kỹ năng Quản lý dự án (skill_ids) [?] | [Code] |
| 28 / ĐÁNH GIÁ THÀNH TÍCH / NĂNG LỰC CHUNG (COMPETENCIES) / Quản trị rủi ro / 16 | - | `sum(pa.skill_ids.filtered(lambda s: s.skill_id.name == 'Quản trị rủi ro').mapped('level_progress')) / 20` | Cột cho biết mức độ hoàn thành kỹ năng Quản trị rủi ro. | Tính tổng điểm tiến độ cấp độ của các kỹ năng có tên là Quản trị rủi ro rồi chia cho 20. | Tổng điểm tiến độ kỹ năng Quản trị rủi ro (skill_ids) [?] | [Code] |
| 29 / ĐÁNH GIÁ THÀNH TÍCH / NĂNG LỰC CHUNG (COMPETENCIES) / Giải quyết vấn đề & Ra quyết định / 17 | - | `sum(pa.skill_ids.filtered(lambda s: s.skill_id.name == 'Khả năng giải quyết vấn đề và ra quyết định').mapped('level_prog` | Cột cho biết mức độ hoàn thành kỹ năng Giải quyết vấn đề và ra quyết định. | Tính tổng điểm tiến độ cấp độ của các kỹ năng có tên là Khả năng giải quyết vấn đề và ra quyết định rồi chia cho 20. | Tổng điểm tiến độ kỹ năng Giải quyết vấn đề và ra quyết định (skill_ids) [?] | [Code] |
| 30 / ĐÁNH GIÁ THÀNH TÍCH / NĂNG LỰC CHUNG (COMPETENCIES) / Lấy khách hàng làm trọng tậm / 18 | - | `sum(pa.skill_ids.filtered(lambda s: s.skill_id.name == 'Lấy khách hàng làm trọng tâm').mapped('level_progress')) / 10` | Cho biết điểm đánh giá năng lực lấy khách hàng làm trọng tâm. | Tính tổng điểm tiến độ cấp độ của các kỹ năng có tên là Lấy khách hàng làm trọng tâm rồi chia cho 10. | Tổng điểm tiến độ cấp độ của kỹ năng Lấy khách hàng làm trọng tâm (skill_ids) [?] | [Code] |
| 31 / ĐÁNH GIÁ THÀNH TÍCH / NĂNG LỰC CHUNG (COMPETENCIES) / Kiến thức & Kinh nghiệm / 19 | - | `sum(pa.skill_ids.filtered(lambda s: s.skill_id.name == 'Kiến thức & Kinh nghiệm').mapped('level_progress')) / 10` | Cho biết điểm đánh giá năng lực kiến thức và kinh nghiệm. | Tính tổng điểm tiến độ cấp độ của các kỹ năng có tên là Kiến thức & Kinh nghiệm rồi chia cho 10. | Tổng điểm tiến độ cấp độ của kỹ năng Kiến thức & Kinh nghiệm (skill_ids) [?] | [Code] |
| 32 / ĐÁNH GIÁ THÀNH TÍCH / NĂNG LỰC CHUNG (COMPETENCIES) / Năng lực lãnh đạo (tùy theo cấp bậc) / 20 | - | `sum(pa.skill_ids.filtered(lambda s: s.skill_id.name in ['Xây dựng niềm tin', 'Sự trao quyền', 'Nhạy bén trong kinh doanh` | Cho biết điểm đánh giá năng lực lãnh đạo. | Tính tổng điểm tiến độ cấp độ của các kỹ năng thuộc danh sách Xây dựng niềm tin, Sự trao quyền, Nhạy bén trong kinh doanh, Tư duy hoạch định chiến lược rồi chia cho 10. | Tổng điểm tiến độ cấp độ của các kỹ năng lãnh đạo (skill_ids) [?] | [Code] |
| KẾT QUẢ THÀNH TÍCH CHUNG / KPI (tỷ trọng 80%) / 21 | - | `pa.kpi_score / 100` | Cho biết điểm thành tích chung dựa trên KPI. | Lấy điểm KPI (kpi_score) chia cho 100. | Điểm KPI (kpi_score) [?] | [Code] |
| KẾT QUẢ THÀNH TÍCH CHUNG / Năng lực chung (tỷ trọng 20%) / 22 | - | `pa.capacity_score / 100` | Cho biết điểm số năng lực chung của nhân viên. | Lấy giá trị capacity_score chia cho 100. | Năng lực chung (capacity_score) | [Code] |
| KẾT QUẢ THÀNH TÍCH CHUNG / Kết quả thành tích chung / 23 | - | `pa.pa_score / 100` | Cho biết điểm số thành tích chung của nhân viên. | Lấy giá trị pa_score chia cho 100. | Kết quả thành tích chung (pa_score) | [Code] |
| CAREER ORIENTATION / ĐỊNH HƯỚNG NGHỀ NGHIỆP / Tiếp tục làm việc ở vị trí cũ / 26 | - | `pa.proposed_roadmap == 'continue_current' and 'X' or ''` | Cho biết định hướng nghề nghiệp là tiếp tục làm việc ở vị trí cũ. | Kiểm tra nếu proposed_roadmap bằng 'continue_current' thì trả về 'X', ngược lại trả về chuỗi rỗng. | Định hướng nghề nghiệp (proposed_roadmap) | [Code] |
| CAREER ORIENTATION / ĐỊNH HƯỚNG NGHỀ NGHIỆP / Làm việc tại vị trí cũ nhưng thay đổi Phòng Ban / Bộ phận khác / 27 | - | `pa.proposed_roadmap == 'current_position_new_dept' and 'X' or ''` | Cho biết định hướng nghề nghiệp là làm việc tại vị trí cũ nhưng thay đổi phòng ban. | Kiểm tra nếu proposed_roadmap bằng 'current_position_new_dept' thì trả về 'X', ngược lại trả về chuỗi rỗng. | Định hướng nghề nghiệp (proposed_roadmap) | [Code] |
| CAREER ORIENTATION / ĐỊNH HƯỚNG NGHỀ NGHIỆP / Thuyên chuyển sang một vị trí khác cùng cấp nhưng không thay đổi Phòng Ban / Bộ phận khác / 28 | - | `pa.proposed_roadmap == 'same_level_new_position' and 'X' or ''` | Cho biết định hướng nghề nghiệp là chuyển sang vị trí khác cùng cấp nhưng không thay đổi phòng ban. | Kiểm tra nếu proposed_roadmap bằng 'same_level_new_position' thì hiển thị 'X'. | Định hướng nghề nghiệp (proposed_roadmap) | [Code] |
| CAREER ORIENTATION / ĐỊNH HƯỚNG NGHỀ NGHIỆP / Thuyên chuyển sang một vị trí khác cùng cấp và thay đổi Phòng Ban / Bộ phận khác / 29 | - | `pa.proposed_roadmap == 'same_level_new_position_new_dept' and 'X' or ''` | Cho biết định hướng nghề nghiệp là chuyển sang vị trí khác cùng cấp và thay đổi phòng ban. | Kiểm tra nếu proposed_roadmap bằng 'same_level_new_position_new_dept' thì hiển thị 'X'. | Định hướng nghề nghiệp (proposed_roadmap) | [Code] |
| CAREER ORIENTATION / ĐỊNH HƯỚNG NGHỀ NGHIỆP / Thuyên chuyển lên vị trí ở cấp cao hơn nhưng không thay đổi Phòng Ban / Bộ phận khác / 30 | - | `pa.proposed_roadmap == 'higher_level_same_dept' and 'X' or ''` | Cho biết định hướng nghề nghiệp là chuyển lên vị trí ở cấp cao hơn nhưng không thay đổi phòng ban. | Kiểm tra nếu proposed_roadmap bằng 'higher_level_same_dept' thì hiển thị 'X'. | Định hướng nghề nghiệp (proposed_roadmap) | [Code] |
| CAREER ORIENTATION / ĐỊNH HƯỚNG NGHỀ NGHIỆP / Thuyên chuyển lên vị trí ở cấp cao hơn và thay đổi Phòng Ban / Bộ phận khác / 31 | - | `pa.proposed_roadmap == 'higher_level_new_dept' and 'X' or ''` | Cho biết định hướng nghề nghiệp là chuyển lên vị trí ở cấp cao hơn và thay đổi phòng ban. | Kiểm tra nếu proposed_roadmap bằng 'higher_level_new_dept' thì hiển thị 'X'. | Định hướng nghề nghiệp (proposed_roadmap) | [Code] |
| CAREER ORIENTATION / ĐỊNH HƯỚNG NGHỀ NGHIỆP / Chuyển hướng nghề nghiệp (Thay đổi ngành nghề) / 32 | - | `pa.proposed_roadmap == 'career_shift' and 'X' or ''` | Cho biết nhân viên có định hướng chuyển đổi ngành nghề hay không. | Nếu proposed_roadmap là career_shift thì trả về X, ngược lại trả về chuỗi trống. | Chuyển hướng nghề nghiệp (Thay đổi ngành nghề) (proposed_roadmap) | [Code] |
| CAREER ORIENTATION / ĐỊNH HƯỚNG NGHỀ NGHIỆP / Ý kiến của Cấp quản lý / 33 | - | `pa.proposed_manager_content or ''` | Cho biết ý kiến của cấp quản lý về định hướng nghề nghiệp của nhân viên. | Lấy giá trị từ trường proposed_manager_content. | Ý kiến của Cấp quản lý (proposed_manager_content) | [Code] |
| Stt | - | `idx + 1` | Số thứ tự của dòng dữ liệu. | Tính bằng cách lấy chỉ số idx cộng 1. | Số thứ tự (idx) | [Code] |
| Tổng Công Ty | - | `department.company_id.name or ''` | Cho biết tên công ty thuộc về phòng ban đó. | Lấy giá trị từ trường name của công ty liên kết với phòng ban. | Tổng Công Ty (department.company_id.name) | [Code] |
| Khối | - | `department.parent_id.name or ''` | Cho biết khối quản lý của phòng ban. | Lấy tên của phòng ban cấp trên (department.parent_id.name). | Khối (department.parent_id.name) | [Code] |
| Phòng Ban / Tổng | - | `department.name or ''` | Cho biết tên phòng ban hoặc tổng công ty. | Lấy tên của phòng ban (department.name). | Phòng Ban / Tổng (department.name) | [Code] |
| (cột 1) | - | `department.name or ''` | Cho biết tên phòng ban hoặc tổng công ty. | Lấy tên của phòng ban (department.name). | (cột 1) (department.name) | [Code] |
| (cột 1) | - | `department.name or ''` | Cho biết tên phòng ban hoặc tổng công ty. | Lấy tên của phòng ban (department.name). | (cột 1) (department.name) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Báo cáo này được sử dụng để tổng hợp và trình bày kết quả đánh giá nhân sự, bao gồm các chỉ số về KPI, năng lực chung và định hướng nghề nghiệp của nhân viên trong tổ chức.

#### Dòng tổng, số dư đầu kỳ và cuối kỳ

Không có dòng tổng riêng.

#### Bảng cột

| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
|---|---|---|---|---|---|
| STT | STT | `idx + 1` | Số thứ tự của dòng | Số thứ tự tăng dần | Số thứ tự (`idx`) |
| Mã nhân viên | `pa.employee_id.code` | `pa.employee_id.code` | Mã định danh nhân viên | Lấy từ mã nhân viên | Mã nhân viên (`pa.employee_id.code`) |
| Họ và tên | `pa.employee_id.name` | `pa.employee_id.name` | Tên đầy đủ của nhân viên | Lấy từ tên nhân viên | Họ và tên (`pa.employee_id.name`) |
| Khối | `pa.department_id.parent_id.name` | `pa.department_id.parent_id.name` | Tên khối quản lý | Lấy từ tên cấp trên của phòng ban | Khối (`pa.department_id.parent_id.name`) |
| Phòng Ban | `pa.department_id.name` | `pa.department_id.name` | Tên phòng ban trực thuộc | Lấy từ tên phòng ban | Phòng Ban (`pa.department_id.name`) |
| Vị trí hiện tại | `pa.employee_id.job_id.name` | `pa.employee_id.job_id.name` | Tên vị trí công việc hiện tại | Lấy từ tên vị trí công việc | Vị trí hiện tại (`pa.employee_id.job_id.name`) |
| Tên cấp N | `pa.manager_ids[0].name` | `pa.manager_ids[0].name` | Tên quản lý trực tiếp | Lấy từ tên quản lý đầu tiên | Tên cấp N (`pa.manager_ids[0].name`) |
| Tên cấp N+1 | `pa.indirect_manager_id.name` | `pa.indirect_manager_id.name` | Tên quản lý gián tiếp | Lấy từ tên quản lý gián tiếp | Tên cấp N+1 (`pa.indirect_manager_id.name`) |
| KPI | `pa.kpi_score` | `pa.kpi_score` | Điểm KPI của nhân viên | Chia điểm KPI cho 100 | KPI (`pa.kpi_score`) |
| Năng lực chung | `pa.capacity_score` | `pa.capacity_score` | Điểm năng lực chung | Chia điểm năng lực cho 100 | Năng lực chung (`pa.capacity_score`) |
| Kết quả thành tích chung | `pa.pa_score` | `pa.pa_score` | Điểm kết quả thành tích chung | Chia điểm kết quả cho 100 | Kết quả thành tích chung (`pa.pa_score`) |
| Cấp bậc | `pa.employee_id.grade_id.code` | `pa.employee_id.grade_id.code` | Cấp bậc của nhân viên | Lấy từ mã cấp bậc | Cấp bậc (`pa.employee_id.grade_id.code`) |
| Loại hợp đồng | `pa.employee_id.get_last_contract().job_type` | `pa.employee_id.get_last_contract().job_type` | Loại hợp đồng hiện tại | Lấy từ loại công việc của hợp đồng gần nhất | Loại hợp đồng (`pa.employee_id.get_last_contract().job_type`) |
| Ngày vào công ty | `pa.employee_id.first_contract_date` | `pa.employee_id.first_contract_date` | Ngày bắt đầu làm việc | Lấy từ ngày hợp đồng đầu tiên | Ngày vào công ty (`pa.employee_id.first_contract_date`) |
| KẾT QUẢ CÔNG VIỆC 2024 (KPI) / Tài chính | `pa.kpi_assessment_ids` | `pa.kpi_assessment_ids` | Điểm KPI mảng Tài chính | Tổng (Tổng (Tỷ lệ hoàn thành * Trọng số / 100) cho các dòng thuộc nhóm Tài chính) / 100 | Kết quả công việc (KPI) (`pa.kpi_assessment_ids`) |
| KẾT QUẢ CÔNG VIỆC 2024 (KPI) / Khách hàng | `pa.kpi_assessment_ids` | `pa.kpi_assessment_ids` | Điểm KPI mảng Khách hàng | Tổng (Tổng (Tỷ lệ hoàn thành * Trọng số / 100) cho các dòng thuộc nhóm Khách hàng) / 100 | Kết quả công việc (KPI) (`pa.kpi_assessment_ids`) |
| KẾT QUẢ CÔNG VIỆC 2024 (KPI) / Quy trình | `pa.kpi_assessment_ids` | `pa.kpi_assessment_ids` | Điểm KPI mảng Quy trình | Tổng (Tổng (Tỷ lệ hoàn thành * Trọng số / 100) cho các dòng thuộc nhóm Quy trình) / 100 | Kết quả công việc (KPI) (`pa.kpi_assessment_ids`) |
| KẾT QUẢ CÔNG VIỆC 2024 (KPI) / Con Người | `pa.kpi_assessment_ids` | `pa.kpi_assessment_ids` | Điểm KPI mảng Con người | Tổng (Tổng (Tỷ lệ hoàn thành * Trọng số / 100) cho các dòng thuộc nhóm Con người) / 100 | Kết quả công việc (KPI) (`pa.kpi_assessment_ids`) |
| Quản trị sự thay đổi | `pa.skill_ids` | `pa.skill_ids` | Điểm kỹ năng Quản trị sự thay đổi | Tổng (Tiến độ mức độ của các kỹ năng có tên Quản trị sự thay đổi) / 20 | Quản trị sự thay đổi (`pa.skill_ids`) |
| Quản lý dự án | `pa.skill_ids` | `pa.skill_ids` | Điểm kỹ năng Quản lý dự án | Tổng (Tiến độ mức độ của các kỹ năng có tên Quản lý dự án) / 20 | Quản lý dự án (`pa.skill_ids`) |
| Quản trị rủi ro | `pa.skill_ids` | `pa.skill_ids` | Điểm kỹ năng Quản trị rủi ro | Tổng (Tiến độ mức độ của các kỹ năng có tên Quản trị rủi ro) / 20 | Quản trị rủi ro (`pa.skill_ids`) |
| Giải quyết vấn đề & Ra quyết định | `pa.skill_ids` | `pa.skill_ids` | Điểm kỹ năng Giải quyết vấn đề & Ra quyết định | Tổng (Tiến độ mức độ của các kỹ năng có tên Khả năng giải quyết vấn đề và ra quyết định) / 20 | Giải quyết vấn đề & Ra quyết định (`pa.skill_ids`) |
| Lấy khách hàng làm trọng tâm | `pa.skill_ids` | `pa.skill_ids` | Điểm kỹ năng Lấy khách hàng làm trọng tâm | Tổng (Tiến độ mức độ của các kỹ năng có tên Lấy khách hàng làm trọng tâm) / 10 | Lấy khách hàng làm trọng tâm (`pa.skill_ids`) |
| Kiến thức & Kinh nghiệm | `pa.skill_ids` | `pa.skill_ids` | Điểm kỹ năng Kiến thức & Kinh nghiệm | Tổng (Tiến độ mức độ của các kỹ năng có tên Kiến thức & Kinh nghiệm) / 10 | Kiến thức & Kinh nghiệm (`pa.skill_ids`) |
| Năng lực lãnh đạo (tùy theo cấp bậc) | `pa.skill_ids` | `pa.skill_ids` | Điểm kỹ năng Năng lực lãnh đạo | Tổng (Tiến độ mức độ của các kỹ năng có tên trong danh sách: Xây dựng niềm tin, Sự trao quyền, Nhạy bén trong kinh doanh, Tư duy hoạch định chiến lược) / 10 | Năng lực lãnh đạo (`pa.skill_ids`) |
| KPI (tỷ trọng 80%) | `pa.kpi_score` | `pa.kpi_score` | Điểm KPI trọng số 80% | Chia điểm KPI cho 100 | KPI (`pa.kpi_score`) |
| Năng lực chung (tỷ trọng 20%) | `pa.capacity_score` | `pa.capacity_score` | Điểm năng lực chung trọng số 20% | Chia điểm năng lực cho 100 | Năng lực chung (`pa.capacity_score`) |
| Kết quả thành tích chung | `pa.pa_score` | `pa.pa_score` | Điểm kết quả thành tích chung | Chia điểm kết quả cho 100 | Kết quả thành tích chung (`pa.pa_score`) |
| Tiếp tục làm việc ở vị trí cũ | `pa.proposed_roadmap` | `pa.proposed_roadmap` | Trạng thái giữ nguyên vị trí | Hiển thị 'X' nếu lộ trình đề xuất là tiếp tục làm việc ở vị trí cũ | Tiếp tục làm việc ở vị trí cũ (`pa.proposed_roadmap`) |
| Làm việc tại vị trí cũ nhưng thay đổi Phòng Ban / Bộ phận khác | `pa.proposed_roadmap` | `pa.proposed_roadmap` | Trạng thái đổi phòng ban | Hiển thị 'X' nếu lộ trình đề xuất là làm việc tại vị trí cũ nhưng thay đổi Phòng Ban | Làm việc tại vị trí cũ nhưng thay đổi Phòng Ban (`pa.proposed_roadmap`) |
| Thuyên chuyển sang một vị trí khác cùng cấp nhưng không thay đổi Phòng Ban / Bộ phận khác | `pa.proposed_roadmap` | `pa.proposed_roadmap` | Trạng thái đổi vị trí cùng cấp | Hiển thị 'X' nếu lộ trình đề suất là thuyên chuyển sang một vị trí khác cùng cấp nhưng không thay đổi Phòng Ban | Thuyên chuyển sang một vị trí khác cùng cấp nhưng không thay đổi Phòng Ban (`pa.proposed_roadmap`) |
| Thuyên chuyển sang một vị trí khác cùng cấp và thay đổi Phòng Ban / Bộ phận khác | `pa.proposed_roadmap` | `pa.proposed_roadmap` | Trạng thái đổi vị trí và phòng ban | Hiển thị 'X' nếu lộ trình đề xuất là thuyên chuyển sang một vị trí khác cùng cấp và thay đổi Phòng Ban | Thuyên chuyển sang một vị trí khác cùng cấp và thay đổi Phòng Ban (`pa.proposed_roadmap`) |
| Thuyên chuyển lên vị trí ở cấp cao hơn nhưng không thay đổi Phòng Ban / Bộ phận khác | `pa.proposed_roadmap` | `pa.proposed_roadmap` | Trạng thái lên cấp | Hiển thị 'X' nếu lộ trình đề xuất là thuyên chuyển lên vị trí ở cấp cao hơn nhưng không thay đổi Phòng Ban | Thuyên chuyển lên vị trí ở cấp cao hơn nhưng không thay đổi Phòng Ban (`pa.proposed_roadmap`) |
| Thuyên chuyển lên vị trí ở cấp cao hơn và thay đổi Phòng Ban / Bộ phận khác | `pa.proposed_roadmap` | `pa.proposed_roadmap` | Trạng thái lên cấp và đổi phòng ban | Hiển thị 'X' nếu lộ trình đề xuất là thuyên chuyển lên vị trí ở cấp cao hơn và thay đổi Phòng Ban | Thuyên chuyển lên vị trí ở cấp cao hơn và thay đổi Phòng ban (`pa.proposed_roadmap`) |
| Chuyển hướng nghề nghiệp (Thay đổi ngành nghề) | `pa.proposed_roadmap` | `pa.proposed_roadmap` | Trạng thái đổi ngành nghề | Hiển thị 'X' nếu lộ trình đề xuất là chuyển hướng nghề nghiệp | Chuyển hướng nghề nghiệp (`pa.proposed_roadmap`) |
| Ý kiến của Cấp quản lý | `pa.proposed_manager_content` | `pa.proposed_manager_content` | Nội dung ý kiến quản lý | Lấy từ nội dung đề xuất của cấp quản lý | Ý kiến của Cấp quản lý (`pa.proposed_manager_content`) |

## 9. Ví dụ
| THÔNG TIN CÁ NHÂN / STT | Mã nhân viên | Họ và tên | Khối | Phòng Ban | Vị trí hiện tại | Tên cấp N | Tên cấp N+1 | KPI | Năng lực chung | Kết quả thành tích chung |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | NV001 | Nguyễn Văn A | Khối Kinh doanh | Phòng Sale | Nhân viên kinh doanh | Trần Văn B | Lê Văn C | 8.5 | 7.0 | 7.5 |
| 2 | NV002 | Trần Thị B | Khối Kỹ thuật | Phòng IT | Lập trình viên | Lê Văn C | Nguyễn Văn D | 9.0 | 8.0 | 8.5 |
| 3 | NV003 | Lê Văn C | Khối Hành chính | Phòng Nhân sự | Chuyên viên | Nguyễn Văn D | Phạm Văn E | 7.0 | 6.5 | 6.8 |

8.5 + 7.0 = 15.5 (Số liệu minh họa)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột THÔNG TIN CÁ NHÂN / STT lấy từ đâu?
Lấy giá trị tăng dần từ 1. Nguồn: Số thứ tự (idx + 1). Xem mục 7.

#### Cột THÔNG TIN CÁ NHÂN / Mã nhân viên lấy từ đâu?
Lấy từ trường Mã nhân viên (employee_id.code). Nguồn: Mã nhân viên. Xem mục 7.

#### Cột THÔNG TIN CÁ NHÂN / Họ và tên lấy từ đâu?
Lấy từ trường Họ và tên (pa.employee_id.name). Nguồn: Họ và tên. Xem mục 7.

#### Cột THÔNG TIN CÁ NHÂN / Khối lấy từ đâu?
Lấy từ trường tên của cấp trên trực tiếp của phòng ban (pa.department_id.parent_id.name). Nguồn: Khối. Xem mục 7.

#### Cột THÔNG TIN CÁ NHÂN / Phòng Ban lấy từ đâu?
Lấy từ trường tên phòng ban. Nguồn: Phòng Ban. Xem mục 7.

#### Cần lưu ý gì khi dùng báo cáo này (HT-NS-130)?
Mẫu in chọn dữ liệu theo tên viết cứng: Khả năng giải quyết vấn đề và ra quyết định, Kiến thức & Kinh nghiệm, Lấy khách hàng làm trọng tâm, Quản lý dự án, Quản trị rủi ro, Quản trị sự thay đổi. Đổi tên danh mục (hoặc tên khác ngôn ngữ) thì cột tương ứng ra 0 mà không báo lỗi. Xem mục 13.

#### Vì sao báo cáo thiếu dòng?
Báo cáo không có bộ lọc và in theo chứng từ đang chọn. Dòng tổng không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
| Mã | Phát hiện | Ảnh hưởng | Mức | Mức tin cậy |
|---|---|---|---|---|
| HT-NS-130 | Mẫu in chọn dữ liệu theo tên viết cứng: Khả năng giải quyết vấn đề và ra quyết định, Kiến thức & Kinh nghiệm, Lấy khách hàng làm trọng tâm, Quản lý dự án, Quản trị rủi ro, Quản trị sự thay đổi | Đổi tên danh mục (hoặc tên khác ngôn ngữ) thì cột tương ứng ra 0 mà không báo lỗi | Trung bình | [Code] |

## 14. Xem thêm
- [Menu: Nhân sự & Lương](../menus/nhan_su_luong.md)
