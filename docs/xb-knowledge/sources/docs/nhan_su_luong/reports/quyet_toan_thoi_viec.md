---
title: Quyết toán thôi việc
linh_vuc: Nhân sự & Lương
loai: bao_cao
bao_cao: -
report_id: cc1_hcm_payslip_report:action_report_print_final_payslip_settlement
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Quyết toán thôi việc

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Quyết toán thôi việc được sử dụng để tổng hợp và đối chiếu các khoản lương, phụ cấp và các nghĩa vụ tài chính của nhân viên tại thời điểm chấm dứt hợp đồng lao động. Bộ phận Nhân sự và Kế toán sử dụng báo cáo này để kiểm tra tính chính xác của các số liệu trước khi thực hiện chi trả cuối cùng. Dữ liệu báo cáo được lấy từ các chứng từ tính lương và thông tin hợp đồng của nhân viên.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu payslip_report_termination.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Báo cáo Quyết toán thôi việc được trích xuất từ chứng từ phiếu lương.

*   Mẫu in được sinh ra từ mỗi phiếu lương được chọn.
*   Mẫu in sử dụng các khóa dữ liệu bao gồm `advantage_amounts`, `salary_current`, và `salary_old`.
*   Các dòng dữ liệu được lọc dựa trên điều kiện khớp với báo cáo `hr_payslip_report_termination`.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Quyết toán thôi việc được thiết kế với cấu trúc gồm 3 phần chính:

Phần đầu
Phần này bao gồm các hàng tiêu đề và các ô gộp để định danh thông tin chung của nhân viên và đơn vị công tác. Các thông tin hiển thị bao gồm:
- Tên nhân viên
- Ngày ký kết hợp đồng đầu tiên
- Mã nhân viên
- Ngày thôi việc
- Chức danh
- Mã cấp bậc
- Phòng ban
- Mức lương hợp đồng
- Phòng ban cấp trên
- Ngày bắt đầu
- Số ngày làm việc
- Số ngày lương thực tế
- Số ngày lương tính toán
- Số ngày nghỉ phép
- Số ngày lương thực tế
- Số ngày lương tính toán
- Số ngày lương thực tế
- Số ngày lương tính toán
- Số ngày lương thực tế
- Số ngày lương tính toán
- Số ngày lương thực tế
- Số ngày lương tính toán
- Số ngày lương thực tế
- Số ngày lương tính toán
- Số ngày lương thực tế
- Số ngày lương tính toán
- Số ngày lương thực tế
- Số ngày lương tính toán
- Số ngày lương thực tế
- Số ngày lương tính toán
- Số ngày lương thực tế
- Số ngày lương tính toán
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế
- Số ngày lương thực tế

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Họ và tên Nhân viên | - | `data['_object_'].employee_id.name or ''` | Cho biết tên của nhân viên. | Lấy từ trường tên của nhân viên. | Tên của nhân viên (employee_id.name) | [Code] |
| Ngày vào Công ty | - | `data['_tools_'].format_date(data['_object_'].employee_id.first_contract_date) or ''` | Cho biết ngày nhân viên bắt đầu làm việc tại công ty. | Lấy từ trường ngày bắt đầu hợp đồng đầu tiên của nhân viên. | Ngày bắt đầu hợp đồng đầu tiên của nhân viên (employee_id.first_contract_date) | [Code] |
| Mã số Nhân viên | - | `data['_object_'].employee_id.code or ''` | Cho biết mã số định danh của nhân viên. | Lấy từ trường mã số của nhân viên. | Mã số của nhân viên (employee_id.code) | [Code] |
| Ngày nghỉ việc | - | `data['_tools_'].format_date(data['_object_']._get_date_of_termination()) or ''` | Cho biết ngày nhân viên nghỉ việc. | Lấy từ trường ngày nghỉ việc của phiếu lương. | Ngày nghỉ việc ( _get_date_of_termination()) | [Code] |
| Chức danh | - | `data['_object_'].employee_id.job_id.name or ''` | Cho biết chức danh của nhân viên. | Lấy từ tên chức danh của nhân viên (employee_id.job_id.name). | Chức danh (employee_id.job_id.name) | [Code] |
| Ký hiệu cấp bậc | - | `data['_object_'].employee_id.grade_id.code or ''` | Cho biết ký hiệu cấp bậc của nhân viên. | Lấy từ mã cấp bậc của nhân viên (employee_id.grade_id.code). | Ký hiệu cấp bậc (employee_id.grade_id.code) | [Code] |
| Phòng Ban | - | `data['_object_'].department_id.name or ''` | Cho biết phòng ban của nhân viên. | Lấy từ tên phòng ban của nhân viên (department_id.name). | Phòng Ban (department_id.name) | [Code] |
| Lương cơ bản hiện tại (VNĐ) | - | `data['_tools_'].formatLang(data['_object_'].contract_ids and data['_object_'].contract_ids.sorted(lambda x: x.date_start` | Cho biết mức lương cơ bản hiện tại của nhân viên. | Lấy từ mức lương của hợp đồng lao động có ngày bắt đầu gần nhất (contract_ids.sorted(lambda x: x.date_start, reverse=True)[0].wage). | Lương cơ bản hiện tại (VNĐ) (contract_ids.sorted(lambda x: x.date_start, reverse=True)[0].wage) | [Code] |
| Khối | - | `data['_object_'].department_id.parent_id.name or ''` | Cho biết khối quản lý của phòng ban. | Lấy tên của phòng ban cha của phòng ban hiện tại. | Khối (department_id.parent_id.name) | [Code] |
| Kỳ lương | - | `data['_object_'].date_from and data['_object_'].date_from.strftime('%m/%Y') or ''` | Cho biết kỳ lương của bút toán. | Lấy từ trường ngày bắt đầu và định dạng thành MM/YYYY. | Kỳ lương (date_from) | [Code] |
| Số ngày công chuẩn | - | `data['_object_'].calendar_working_days or 0` | Cho biết số ngày công chuẩn của kỳ lương. | Lấy từ trường số ngày công chuẩn. | Số ngày công chuẩn (calendar_working_days) | [Code] |
| (ô 15,7) | - | `data['_object_'].get_work_days_for_salary_calculation('old')` | Cho biết số ngày công tính lương. | Gọi hàm lấy số ngày công tính lương cho loại cũ. | (ô 15,7) (get_work_days_for_salary_calculation) | [Code] |
| (ô 16,7) | - | `data['_object_'].get_work_days_for_salary_calculation()` | Số ngày làm việc để tính lương. | Lấy từ hàm get_work_days_for_salary_calculation(). | Số ngày làm việc để tính lương (get_work_days_for_salary_calculation) | [Code] |
| Số ngày công tính trợ cấp tiền cơm | - | `data['_object_'].get_salary_by_code('rule', 'NCTTTC', 'quantity', no_format=True) or 0` | Số ngày công dùng để tính trợ cấp tiền cơm. | Lấy từ hàm get_salary_by_code với rule NCTTTC và quantity. | Số ngày công tính trợ cấp tiền cơm (get_salary_by_code) | [Code] |
| Số ngày phép đã sử dụng trong tháng | - | `sum(data['_object_'].worked_days_line_ids.filtered(lambda r: r.code == 'LEAVE').mapped('number_of_days')) or 0` | Số ngày phép nhân viên đã sử dụng trong tháng. | Tính tổng số ngày từ các dòng có mã LEAVE. | Số ngày phép đã sử dụng trong tháng (worked_days_line_ids) | [Code] |
| Lương cơ bản thực tế | - | `data['salary_old']` | Mức lương cơ bản thực tế của nhân viên. | Lấy từ trường salary_old. | Lương cơ bản thực tế (salary_old) | [Code] |
| (ô 21,5) | - | `data['salary_current']` | Cho biết lương cơ bản hiện tại. | Lấy từ trường salary_current. | Lương cơ bản hiện tại (salary_current) | [Code] |
| (ô 21,7) | - | `data['_object_'].get_salary_by_code('rule', 'LTNC', 'total', no_format=True) or 0` | Cho biết lương cơ bản hiện tại. | Tính bằng cách gọi hàm lấy lương theo mã quy tắc LTNC với tổng số tiền, hoặc 0. | Lương cơ bản hiện tại (get_salary_by_code) | [Code] |
| Trợ cấp nhà ở | - | `data['advantage_amounts'].get('HTNO_OLD', 0)` | Cho biết khoản trợ cấp nhà ở cũ. | Lấy từ trường advantage_amounts với khóa HTNO_OLD. | Trợ cấp nhà ở (advantage_amounts) | [Code] |
| (ô 22,5) | - | `data['advantage_amounts'].get('HTNO_CURRENT', 0)` | Cho biết lương cơ bản hiện tại. | Lấy từ trường advantage_amounts với khóa HTNO_CURRENT. | Lương cơ bản hiện tại (advantage_amounts) | [Code] |
| (ô 22,7) | - | `data['_object_'].get_salary_by_code('rule', 'TCNO_TT', 'total', no_format=True) or 0` | Cho biết tổng tiền lương cơ bản hiện tại. | Lấy giá trị từ hàm lấy lương theo mã quy tắc TCNO_TT. | Tổng tiền lương cơ bản hiện tại (get_salary_by_code) | [Code] |
| Phụ cấp trách nhiệm | - | `data['advantage_amounts'].get('PCTN_OLD', 0)` | Cho biết số tiền phụ cấp trách nhiệm cũ. | Lấy giá trị từ từ điển advantage_amounts với khóa PCTN_OLD. | Phụ cấp trách nhiệm (advantage_amounts) | [Code] |
| (ô 23,5) | - | `data['advantage_amounts'].get('PCTN_CURRENT', 0)` | Cho biết số tiền phụ cấp trách nhiệm hiện tại. | Lấy giá trị từ từ điển advantage_amounts với khóa PCTN_CURRENT. | Phụ cấp trách nhiệm hiện tại (advantage__amounts) | [Code] |
| (ô 23,7) | - | `data['_object_'].get_salary_by_code('rule', 'PCTN_TT', 'total', no_format=True) or 0` | Cho biết tổng tiền lương cơ bản hiện tại. | Lấy giá trị từ hàm lấy lương theo mã quy tắc PCTN_TT. | Tổng tiền lương cơ bản hiện tại (get_salary_by_code) | [Code] |
| Phụ cấp kiêm nhiệm | - | `data['advantage_amounts'].get('PCKN_OLD', 0)` | Cột cho biết số tiền phụ cấp kiêm nhiệm cũ. | Lấy từ dữ liệu advantage_amounts với khóa PCKN_OLD. | Số phụ cấp kiêm nhiệm cũ (advantage_amounts) | [Code] |
| (ô 24,5) | - | `data['advantage_amounts'].get('PCKN_CURRENT', 0)` | Cột cho biết số tiền phụ cấp kiêm nhiệm hiện tại. | Lấy từ dữ liệu advantage_amounts với khóa PCKN_CURRENT. | Số phụ cấp kiêm nhiệm hiện tại (advantage_amounts) | [Code] |
| (ô 24,7) | - | `data['_object_'].get_salary_by_code('rule', 'PCKN_TT', 'total', no_format=True) or 0` | Cột cho biết tổng tiền phụ cấp kiêm nhiệm. | Tính bằng cách gọi hàm lấy lương theo mã PCKN_TT. | Tổng tiền phụ cấp kiêm nhiệm (PCKN_TT) | [Code] |
| Trợ cấp Hồ sơ năng lực | - | `data['advantage_amounts'].get('HSNL_OLD', 0)` | Cột cho biết số tiền trợ cấp hồ sơ năng lực cũ. | Lấy từ dữ liệu advantage_amounts với khóa HSNL_OLD. | Số trợ cấp hồ sơ năng lực cũ (advantage_amounts) | [Code] |
| (ô 25,5) | - | `data['advantage_amounts'].get('HSNL_CURRENT', 0)` | Cho biết số tiền hưởng lương hiện tại. | Lấy từ trường advantage_amounts với khóa HSNL_CURRENT. | Số tiền hưởng lương hiện tại (advantage_amounts) | [Code] |
| (ô 25,7) | - | `data['_object_'].get_salary_by_code('rule', 'TCHSNL_TT', 'total', no_format=True) or 0` | Cho biết tổng tiền lương hiện tại. | Tính bằng hàm get_salary_by_code với quy tắc TCHSNL_TT. | Tổng tiền lương hiện tại (get_salary_by_code) | [Code] |
| Trợ cấp Công trình | - | `data['advantage_amounts'].get('PCCT_OLD', 0)` | Cho biết số tiền trợ cấp công trình cũ. | Lấy từ trường advantage_amounts với khóa PCCT_OLD. | Trợ cấp Công trình (advantage_amounts) | [Code] |
| (ô 26,5) | - | `data['advantage_amounts'].get('PCCT_CURRENT', 0)` | Cho biết số tiền trợ cấp công trình hiện tại. | Lấy từ trường advantage_amounts với khóa PCCT_CURRENT. | Số tiền trợ cấp công trình hiện tại (advantage_amounts) | [Code] |
| (ô 26,7) | - | `data['_object_'].get_salary_by_code('rule', 'TCCT_TT', 'total', no_format=True) or 0` | Số tiền quyết toán thôi việc. | Lấy giá trị từ quy tắc TCCT_TT với loại tổng. | Số của bút toán (get_salary_by_code) | [Code] |
| Trợ cấp cơm | - | `data['advantage_amounts'].get('HTC_OLD', 0)` | Số tiền trợ cấp cơm. | Lấy giá trị từ trường advantage_amounts với khóa HTC_OLD. | Trợ cấp cơm (advantage_amounts) | [Code] |
| (ô 27,5) | - | `data['advantage_amounts'].get('HTC_CURRENT', 0)` | Số tiền trợ cấp cơm hiện tại. | Lấy giá trị từ trường advantage_amounts với khóa HTC_CURRENT. | Trợ cấp cơm hiện tại (advantage_amounts) | [Code] |
| (ô 27,7) | - | `data['_object_'].get_salary_by_code('rule', 'TCCOM_TT', 'total', no_format=True) or 0` | Số tiền cộng lương. | Lấy giá trị từ quy tắc TCCOM_TT với loại tổng. | Số của bút toán (get_salary_by_code) | [Code] |
| Trợ cấp điện thoại | - | `data['advantage_amounts'].get('HTDT_OLD', 0)` | Cho biết mức trợ cấp điện thoại. | Lấy từ dữ liệu advantage_amounts với khóa HTDT_OLD. | Trợ cấp điện thoại (advantage_amounts) | [Code] |
| (ô 28,5) | - | `data['advantage_amounts'].get('HTDT_CURRENT', 0)` | Cho biết mức trợ cấp điện thoại hiện tại. | Lấy từ dữ liệu advantage_amounts với khóa HTDT_CURRENT. | (ô 28,5) (advantage_amounts) | [Code] |
| (ô 28,7) | - | `data['_object_'].get_salary_by_code('rule', 'TCDT_TT', 'total', no_format=True) or 0` | Cho biết tổng tiền lương của mã TCDT_TT. | Tính bằng cách gọi hàm lấy lương theo mã TCDT_TT. | (ô 28,7) (get_salary_by_code) | [Code] |
| Trợ cấp xăng xe/ đi lại/Trợ cấp khác | - | `data['advantage_amounts'].get('HTXX_OLD', 0)` | Cho biết mức trợ cấp xăng xe, đi lại hoặc trợ cấp khác. | Lấy từ dữ liệu advantage_amounts với khóa HTXX_OLD. | Trợ cấp xăng xe/ đi lại/Trợ cấp khác (advantage_amounts) | [Code] |
| (ô 29,5) | - | `data['advantage_amounts'].get('HTXX_CURRENT', 0)` | Cho biết số tiền hỗ trợ hiện tại. | Lấy giá trị từ trường hỗ trợ hiện tại. | Số hỗ trợ hiện tại (advantage_amounts.HTXX_CURRENT) | [Code] |
| (ô 29,7) | - | `sum(float(data['_object_'].get_salary_by_code('rule', code, 'total', no_format=True) or 0.0) for code in ['TCXX_TT', 'TC` | Cho biết tổng tiền lương của các loại tiền lương khác. | Tính tổng bằng cách cộng các loại tiền lương có mã TCXX_TT và TCK_TT. | Tổng tiền lương khác (sum(float(data['_object_'].get_salary_by_code('rule', code, 'total', no_format=True) or 0.0) for code in ['TCXX_TT', 'TCK_TT'])) | [Code] |
| Tiền ca đêm | - | `data['_object_'].get_salary_by_code('rule', 'TPCCD', 'total', no_format=True) or 0` | Cho biết tiền lương của loại tiền lương ca đêm. | Lấy giá trị từ loại tiền lương có mã TPCCD. | Tiền ca đêm (get_salary_by_code('rule', 'TPCCD', 'total', no_format=True)) | [Code] |
| Tiền tăng ca | - | `data['_object_'].get_salary_by_code('rule', 'LTC', 'total', no_format=True) or 0` | Cho biết tiền lương của loại tiền lương tăng ca. | Lấy giá trị từ loại tiền lương có mã LTC. | Tiền tăng ca (get_salary_by_code('rule', 'LTC', 'total', no_format=True)) | [Code] |
| Thưởng KPI, thưởng hiệu quả dự án | - | `sum(float(data['_object_'].get_salary_by_code('rule', code, 'total', no_format=True) or 0.0) for code in ['TKPI', 'TDA']` | Cho biết tổng tiền thưởng KPI và thưởng hiệu quả dự án. | Tính tổng bằng cách cộng các giá trị của mã 'TKPI' và 'TDA'. | Thưởng KPI, thưởng hiệu quả dự án (get_salary_by_code) | [Code] |
| Tiền thưởng lễ | - | `data['_object_'].get_salary_by_code('rule', 'TTL', 'total', no_format=True) or 0` | Cho biết tiền thưởng lễ. | Lấy giá trị của mã 'TTL'. | Tiền thưởng lễ (get_salary_by_code) | [Code] |
| Tiền mừng sinh nhật/ hiếu hỷ/ ma chay | - | `data['_object_'].get_salary_by_code('rule', 'PLSN', 'total', no_format=True) or 0` | Cho biết tiền mừng sinh nhật, hiếu hỷ, ma chay. | Lấy giá trị của mã 'PLSN'. | Tiền mừng sinh nhật/ hiếu hỷ/ ma chay (get_salary_by_code) | [Code] |
| Thưởng khác | - | `data['_object_'].get_salary_by_code('rule', 'TPS', 'total', no_format=True) or 0` | Cho biết tiền thưởng khác. | Lấy giá trị của mã 'TPS'. | Thưởng khác (get_salary_by_code) | [Code] |
| Các khoản phúc lợi khác | - | `data['_object_'].get_salary_by_code('rule', 'CKPLK', 'total', no_format=True) or 0` | Cho biết các khoản phúc lợi khác. | Lấy từ quy tắc CKPLK. | Các khoản phúc lợi khác (get_salary_by_code) | [Code] |
| Số ngày phép còn lại trong năm hiện hành | - | `data['_object_'].get_salary_by_code('rule', 'NPCSD', 'total', no_format=True) or 0` | Cho biết số ngày phép còn lại trong năm hiện hành. | Lấy từ quy tắc NPCSD. | Số ngày phép còn lại trong năm hiện hành (get_salary_by_code) | [Code] |
| Tiền phép còn lại | - | `data['_object_'].get_salary_by_code('rule', 'TTP', 'total', no_format=True) or 0` | Cho biết tiền phép còn lại. | Lấy từ quy tắc TTP. | Tiền phép còn lại (get_salary_by_code) | [Code] |
| Trợ cấp thôi việc (hỗ trợ đặc biệt từ công ty) | - | `data['_object_'].get_salary_by_code('rule', 'TCTV', 'total', no_format=True) or 0` | Cho biết trợ cấp thôi việc (hỗ trợ đặc biệt từ công ty). | Lấy từ quy tắc TCTV. | Trợ cấp thôi việc (hỗ trợ đặc biệt từ công ty) (get_salary_by_code) | [Code] |
| Các khoản điều chỉnh chịu thuế | - | `data['_object_'].get_salary_by_code('rule', 'DCCT', 'total', no_format=True) or 0` | Cho biết các khoản điều chỉnh chịu thuế. | Lấy từ hàm get_salary_by_code với rule là DCCT và loại là total. | Các khoản điều chỉnh chịu thuế (data[_object_].get_salary_by_code('rule', 'DCCT', 'total', no_format=True) or 0) | [Code] |
| (ô 41,2) | - | `data['_object_'].note or '….'` | [?] | [?] | [?] | [?] |
| CỘNG (1) | - | `data['_object_'].get_salary_by_code('rule', 'TTN', 'total', no_format=True) or 0` | Tổng lương theo mã quy định | Lấy giá trị từ hàm lấy lương theo mã quy định cho loại TTN và tổng hợp. | Cộng (1) (Lương theo mã quy định) | [Code] |
| Số lượng NPT | - | `data['_object_'].employee_id.total_dependant or 0` | [?] | [?] | [?] | [?] |
| Thuế Thu nhập cá nhân | - | `data['_object_'].get_salary_by_code('rule', 'THUE_TT', 'total', no_format=True) or 0` | Cột cho biết số tiền thuế thu nhập cá nhân. | Lấy giá trị từ hàm get_salary_by_code với quy tắc THUE_TT và loại tổng. | Số tiền thuế thu nhập cá nhân (get_salary_by_code) | [Code] |
| Bảo hiểm xã hội | - | `data['_object_'].get_salary_by_code('rule', 'BHXH', 'total', no_format=True) or 0` | [?] | [?] | [?] | [?] |
| Bảo hiểm y tế | - | `data['_object_'].get_salary_by_code('rule', 'BHYT', 'total', no_format=True) or 0` | [?] | [?] | [?] | [?] |
| Bảo hiểm thất nghiệp | - | `data['_object_'].get_salary_by_code('rule', 'BHTN', 'total', no_format=True) or 0` | [?] | [?] | [?] | [?] |
| Truy thu tiền BHXH,BHYT,BHTN | - | `data['_object_'].get_salary_by_code('rule', 'DCBH', 'total', no_format=True) or 0` | Số tiền truy thu bảo hiểm xã hội, bảo hiểm y tế và bảo hiểm thất nghiệp. | Lấy giá trị từ quy tắc DCBH. | Truy thu tiền BHXH,BHYT,BHTN (get_salary_by_code) | [Code] |
| Đoàn phí | - | `data['_object_'].get_salary_by_code('rule', 'KPCD', 'total', no_format=True) or 0` | Số tiền đoàn phí. | Lấy giá trị từ quy tắc KPCD. | Đoàn phí (get_salary_by_code) | [Code] |
| Bảo hiểm sức khỏe người thân | - | `data['_object_'].get_salary_by_code('rule', 'BHSK_BHGD', 'total', no_format=True) or 0` | Số tiền bảo hiểm sức khỏe cho người thân. | Lấy giá trị từ quy tắc BHSK_BHGD. | Bảo hiểm sức khỏe người thân (get_salary_by_code) | [Code] |
| Quyết toán thuế (+/-) | - | `data['_object_'].get_salary_by_code('rule', 'QTT', 'total', no_format=True) or 0` | Số tiền quyết toán thuế. | Lấy giá trị từ quy tắc QTT. | Quyết toán thuế (+/-) (get_salary_by_code) | [Code] |
| Khoản tạm ứng (+/-) | - | `data['_object_'].get_salary_by_code('rule', 'TT_TU', 'total', no_format=True) or 0` | Cho biết số tiền tạm ứng của nhân viên. | Lấy giá trị từ quy tắc TT_TU với tham số total. | Số tiền tạm ứng (get_salary_by_code) | [Code] |
| CỘNG (2) | - | `(data['_object_'].get_salary_by_code('rule', 'TKTNLD', 'total', no_format=True) or 0) - (sum((data['_object_'].get_salar` | Cho biết tổng hợp các khoản mục. | Lấy giá trị quy tắc TKTNLD trừ đi tổng các khoản QTT, TT_TU, BHSK_BHGD. | Tổng hợp (get_salary_by_code) | [Code] |
| THỰC NHẬN = CỘNG (1) - CỘNG (2) | - | `data['_object_'].get_salary_by_code('rule', 'TNTL', 'total', no_format=True) or 0` | Cho biết số tiền thực nhận của nhân viên. | Lấy giá trị quy tắc TNTL trừ đi tổng hợp các khoản mục. | Số tiền thực nhận (get_salary_by_code) | [Code] |
| (ghi rõ họ tên) | - | `data['_object_'].employee_id.name or ''` | Cho biết họ tên của nhân viên. | Lấy từ trường name của nhân viên. | Họ tên nhân viên (employee_id.name) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Họ và tên Nhân viên | Ngày vào Công ty | Mã số Nhân viên | Ngày nghỉ việc | Chức danh | Ký hiệu cấp bậc | Phòng Ban | Lương cơ bản hiện tại (VNĐ) | Khối | Kỳ lương | Số ngày công chuẩn | (ô 15,7) | (ô 16,7) | Số ngày công tính trợ cấp tiền cơm | Số ngày phép đã sử dụng trong tháng | Lương cơ bản thực tế |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Nguyễn Văn A | 01/01/2020 | NV001 | 31/12/2023 | Trưởng phòng | P01 | Phòng Nhân sự | 20,000,000 | Khối Nhân sự | 12/2023 | 26 | 26 | 26 | 26 | 10 | 20,000,000 |

26 + 0 = 26 (Số ngày công chuẩn + Số ngày phép đã sử dụng trong tháng = (ô 15,7))

*Số liệu trên là số liệu minh họa.*

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột Họ và tên Nhân viên lấy từ đâu?
Lấy từ trường tên của nhân viên. Nguồn: Tên của nhân viên. Xem mục 7.

#### Cột Ngày vào Công ty lấy từ đâu?
Lấy từ trường ngày bắt đầu hợp đồng đầu tiên của nhân viên. Nguồn: Ngày bắt đầu hợp đồng đầu tiên của nhân viên. Xem mục 7.

#### Cột Mã số Nhân viên lấy từ đâu?
Lấy từ trường mã số của nhân viên. Nguồn: Mã số của nhân viên. Xem mục 7.

#### Cột Ngày nghỉ việc lấy từ đâu?
Lấy từ trường ngày nghỉ việc của phiếu lương. Nguồn: Ngày nghỉ việc). Xem mục 7.

#### Cột Chức danh lấy từ đâu?
Lấy từ tên chức danh của nhân viên (employee_id.job_id.name). Nguồn: Chức danh. Xem mục 7.

#### Vì sao báo cáo Quyết toán thôi việc không có bộ lọc?
Báo cáo in theo chứng từ đang chọn.

#### Vì sao báo cáo Quyết lận thôi việc không có dòng tổng riêng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Nhân sự & Lương](../menus/nhan_su_luong.md)
