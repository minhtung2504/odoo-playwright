---
title: Phiếu lương
linh_vuc: Nhân sự & Lương
loai: bao_cao
bao_cao: -
report_id: cc1_hcm_payslip_report:action_report_template_payslip_report
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Phiếu lương

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Phiếu lương được sử dụng để tổng hợp và hiển thị chi tiết các khoản lương, phụ cấp và các thành phần thu nhập khác của nhân viên trong kỳ tính lương. Bộ phận Nhân sự và Kế toán sử dụng báo cáo này để kiểm tra tính chính xác của dữ liệu trước khi chi trả lương. Báo cáo lấy số liệu từ các chứng từ Phiếu lương trong hệ thống.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu payslip_report.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Báo cáo này được in từ chứng từ Phiếu lương.
- Hệ thống sử dụng mẫu in từ chứng từ Phiếu lương để sinh dữ liệu.
- Mỗi chứng từ được chọn sẽ sinh ra các dòng dữ liệu tương ứng với các thành phần trong mẫu in.
- Các dòng con được lọc dựa trên các điều kiện trong mẫu in để hiển thị thông tin lương, phụ cấp và các khoản trích trừ.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Phần đầu của báo cáo bao gồm tiêu đề và các hàng tiêu đề cột, các ô gộp.

Phần thân của báo cáo bao gồm các dòng dữ liệu được sinh ra từ vòng lặp. Thứ tự các dòng này được sắp xếp theo thứ tự chứng từ được chọn.

Phần cuối của báo cáo bao gồm các dòng tổng.

Báo cáo này hiển thị 52 cột dữ liệu.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Họ và tên Nhân viên | - | `data['_object_'].employee_id.name or ''` | Cho biết họ tên của nhân viên. | Lấy từ trường tên nhân viên (employee_id.name). | Họ và tên nhân viên (employee_id.name) | [Code] |
| Ngày vào Công ty | - | `data['_tools_'].format_date(data['_object_'].employee_id.first_contract_date) or ''` | Cho biết ngày nhân viên bắt đầu làm việc tại công ty. | Lấy từ trường ngày hợp đồng đầu tiên (employee_id.first_contract_date). | Ngày vào Công ty (employee_id.first_contract_date) | [Code] |
| Mã số Nhân viên | - | `data['_object_'].employee_id.code or ''` | Cho biết mã số định danh của nhân viên. | Lấy từ trường mã nhân viên (employee_id.code). | Mã số Nhân viên (employee_id.code) | [Code] |
| Chức danh | - | `data['_object_'].employee_id.job_id.name or ''` | Cho biết chức danh công việc của nhân viên. | Lấy từ trường tên chức danh (employee_id.job_id.name). | Chức danh (employee_id.job_id.name) | [Code] |
| Ký hiệu cấp bậc | - | `data['_object_'].employee_id.grade_id.code or ''` | Cho biết ký hiệu cấp bậc của nhân viên. | Lấy từ trường cấp bậc của nhân viên. | Ký hiệu cấp bậc (employee_id.grade_id.code) | [Code] |
| Phòng Ban | - | `data['_object_'].department_id.name or ''` | Cho biết phòng ban của nhân viên. | Lấy từ trường phòng ban của nhân viên. | Phòng Ban (department_id.name) | [Code] |
| Lương cơ bản hiện tại (VNĐ) | - | `data['_tools_'].formatLang(data['_object_'].contract_ids and data['_object_'].contract_ids.sorted(lambda x: x.date_start` | Cho biết mức lương cơ bản hiện tại của nhân viên. | Lấy từ trường lương của hợp đồng có ngày bắt đầu gần nhất. | Lương cơ bản hiện tại (VNĐ) (contract_ids.wage) | [Code] |
| Khối | - | `data['_object_'].department_id.parent_id.name or ''` | Cho biết khối của nhân viên. | Lấy từ trường tên của khối cha của phòng ban. | Khối (department_id.parent_id.name) | [Code] |
| Kỳ lương | - | `data['_object_'].date_from and data['_object_'].date_from.strftime('%m/%Y') or ''` | Cho biết kỳ lương của phiếu lương. | Lấy giá trị từ trường date_from và định dạng thành MM/YYYY. | Ngày bắt đầu (date_from) | [Code] |
| (ô 13,1) | - | `data['_object_'].date_from and data['_object_'].date_from.strftime('%m/%Y') or ''` | Cho biết thông tin ngày làm việc. | Lấy giá trị từ trường date_from và định dạng thành MM/YYYY. | Ngày bắt đầu (date_from) | [Code] |
| Số ngày công chuẩn | - | `data['_object_'].calendar_working_days or 0` | Cho biết số ngày công chuẩn của kỳ lương. | Lấy giá trị từ trường calendar_working_days. | Số ngày công chuẩn (calendar_working_days) | [Code] |
| (ô 15,7) | - | `data['_object_'].get_work_days_for_salary_calculation('old')` | Cho biết số ngày công áp dụng tính lương và các khoản phụ cấp/trợ cấp khác theo mức lương thử việc/ cũ. | Gọi hàm get_work_days_for_salary_calculation với tham số 'old'. | Số ngày công áp dụng tính lương và các khoản phụ cấp/trợ cấp khác theo mức lương thử việc/ cũ (get_work_days_for_salary_calculation) | [Code] |
| (ô 16,7) | - | `data['_object_'].get_work_days_for_salary_calculation()` | Số ngày công áp dụng tính lương và các khoản phụ cấp/trợ cấp khác theo mức lương thử việc/ cũ | Lấy giá trị từ hàm get_work_days_for_salary_calculation() | Số ngày công (hr.payslip) | [Code] |
| Số ngày công tính trợ cấp tiền cơm | - | `data['_object_'].get_salary_by_code('rule', 'NCTTTC', 'quantity', no_format=True) or 0` | Số ngày công tính trợ cấp tiền cơm | Lấy giá trị từ hàm get_salary_by_code('rule', 'NCTTTC', 'quantity', no_format=True) hoặc 0 | Số ngày công tính trợ cấp tiền cơm (hr.payslip) | [Code] |
| Số ngày phép đã sử dụng trong tháng | - | `sum(data['_object_'].worked_days_line_ids.filtered(lambda r: r.code == 'LEAVE').mapped('number_of_days')) or 0` | Số ngày phép đã sử dụng trong tháng | [?] | Số ngày phép đã sử dụng trong tháng (hr.payslip) | [Code] |
| Lương cơ bản thực tế | - | `data['salary_old']` | Lương cơ bản thực tế | Lấy giá trị từ trường salary_old | Lương cơ bản thực tế (hr.payslip) | [Code] |
| (ô 21,5) | - | `data['salary_current']` | Cho biết lương hiện tại. | Lấy từ dữ liệu salary_current. | Lương hiện tại (salary_current) | [Code] |
| (ô 21,7) | - | `data['_object_'].get_salary_by_code('rule', 'LTNC', 'total', no_format=True) or 0` | Cho biết lương cơ bản hiện tại. | [?] | Lương cơ bản hiện tại (get_salary_by_code) | [Code] |
| Trợ cấp nhà ở | - | `data['advantage_amounts'].get('HTNO_OLD', 0)` | Cho biết mức trợ cấp nhà ở cũ. | Lấy từ dữ liệu advantage_amounts với khóa HTNO_OLD. | Trợ cấp nhà ở (advantage_amounts) | [Code] |
| (ô 22,5) | - | `data['advantage_amounts'].get('HTNO_CURRENT', 0)` | Cho biết lương hiện tại. | Lấy từ dữ liệu advantage_amounts với khóa HTNO_CURRENT. | Lương hiện tại (advantage_amounts) | [Code] |
| (ô 22,7) | - | `data['_object_'].get_salary_by_code('rule', 'TCNO_TT', 'total', no_format=True) or 0` | Cho biết tổng tiền lương cơ bản hiện tại. | Lấy từ hàm get_salary_by_code với quy tắc TCNO_TT và tổng số tiền. | Tổng tiền lương cơ bản hiện tại (get_salary_by_code) | [Code] |
| Phụ cấp trách nhiệm | - | `data['advantage_amounts'].get('PCTN_OLD', 0)` | Cho biết số tiền phụ cấp trách nhiệm cũ. | Lấy từ từ điển advantage_amounts với khóa PCTN_OLD. | Phụ cấp trách nhiệm cũ (advantage_amounts) | [Code] |
| (ô 23,5) | - | `data['advantage_amounts'].get('PCTN_CURRENT', 0)` | Cho biết số tiền phụ cấp trách nhiệm hiện tại. | Lấy từ từ điển advantage_amounts với khóa PCTN_CURRENT. | Phụ cấp trách nhiệm hiện tại (advantage_amounts) | [Code] |
| (ô 23,7) | - | `data['_object_'].get_salary_by_code('rule', 'PCTN_TT', 'total', no_format=True) or 0` | Cho biết tổng tiền lương cơ bản hiện tại. | Lấy từ hàm get_salary_by_code với quy tắc PCTN_TT và tổng số tiền. | Tổng tiền lương cơ bản hiện tại (get_salary_by_code) | [Code] |
| Phụ cấp kiêm nhiệm | - | `data['advantage_amounts'].get('PCKN_OLD', 0)` | Cho biết mức phụ cấp kiêm nhiệm của nhân viên. | Lấy từ dữ liệu advantage_amounts với khóa PCKN_OLD. | Phụ cấp kiêm nhiệm (advantage_amounts) | [Code] |
| (ô 24,5) | - | `data['advantage_amounts'].get('PCKN_CURRENT', 0)` | Cho biết mức phụ cấp kiêm nhiệm hiện tại. | Lấy từ dữ liệu advantage_amounts với khóa PCKN_CURRENT. | (ô 24,5) (advantage_amounts) | [Code] |
| (ô 24,7) | - | `data['_object_'].get_salary_by_code('rule', 'PCKN_TT', 'total', no_format=True) or 0` | Cho biết tổng tiền phụ cấp kiêm nhiệm. | Tính bằng cách gọi hàm get_salary_by_code với quy tắc PCKN_TT. | (ô 24,7) (get_salary_by_code) | [Code] |
| Trợ cấp Hồ sơ năng lực | - | `data['advantage_amounts'].get('HSNL_OLD', 0)` | Cho biết mức trợ cấp hồ sơ năng lực. | Lấy từ dữ liệu advantage_amounts với khóa HSNL_OLD. | Trợ cấp Hồ sơ năng lực (advantage__amounts) | [Code] |
| (ô 25,5) | - | `data['advantage_amounts'].get('HSNL_CURRENT', 0)` | Cho biết mức lương hiện tại của nhân viên. | Lấy giá trị từ trường advantage_amounts với khóa HSNL_CURRENT. | Mức lương hiện tại (advantage_amounts) | [Code] |
| (ô 25,7) | - | `data['_object_'].get_salary_by_code('rule', 'TCHSNL_TT', 'total', no_format=True) or 0` | Cho biết tổng tiền lương hiện tại của nhân viên. | Gọi hàm get_salary_by_code với quy tắc TCHSNL_TT và tổng tiền. | Tổng tiền lương hiện tại (get_salary_by_code) | [Code] |
| Trợ cấp Công trình | - | `data['advantage_amounts'].get('PCCT_OLD', 0)` | Cho biết mức trợ cấp công trình. | Lấy giá trị từ trường advantage_amounts với khóa PCCT_OLD. | Trợ cấp Công trình (advantage_amounts) | [Code] |
| (ô 26,5) | - | `data['advantage_amounts'].get('PCCT_CURRENT', 0)` | Cho biết mức lương hiện tại của nhân viên. | Lấy giá trị từ trường advantage_amounts với khóa PCCT_CURRENT. | Mức lương hiện tại (advantage_amounts) | [Code] |
| (ô 26,7) | - | `data['_object_'].get_salary_by_code('rule', 'TCCT_TT', 'total', no_format=True) or 0` | Cho biết tổng tiền lương của khoản TCCT. | Lấy giá trị từ hàm get_salary_by_code với quy tắc TCCT_TT và tổng loại. | Tổng tiền lương của khoản TCCT (get_salary_by_code) | [Code] |
| Trợ cấp cơm | - | `data['advantage_amounts'].get('HTC_OLD', 0)` | Cho biết số tiền trợ cấp cơm cũ. | Lấy giá trị từ advantage_amounts với khóa HTC_OLD. | Trợ cấp cơm (advantage_amounts) | [Code] |
| (ô 27,5) | - | `data['advantage_amounts'].get('HTC_CURRENT', 0)` | Cho biết số tiền trợ cấp cơm hiện tại. | Lấy giá trị từ advantage_amounts với khóa HTC_CURRENT. | Trợ cấp cơm (advantage_amounts) | [Code] |
| (ô 27,7) | - | `data['_object_'].get_salary_by_code('rule', 'TCCOM_TT', 'total', no_format=True) or 0` | Cho biết tổng tiền lương của khoản TCCOM_TT. | Lấy giá trị từ hàm get_salary_by_code với quy tắc TCCOM_TT và tổng loại. | Tổng tiền lương của khoản TCCOM_TT (get_salary_by_code) | [Code] |
| Trợ cấp điện thoại | - | `data['advantage_amounts'].get('HTDT_OLD', 0)` | Cho biết mức trợ cấp điện thoại cũ. | Lấy từ dữ liệu advantage_amounts với khóa HTDT_OLD. | Mức trợ cấp điện thoại cũ (advantage_amounts) | [Code] |
| (ô 28,5) | - | `data['advantage_amounts'].get('HTDT_CURRENT', 0)` | Cho biết mức trợ cấp điện thoại hiện tại. | Lấy từ dữ liệu advantage_amounts với khóa HTDT_CURRENT. | Mức trợ cấp điện thoại hiện tại (advantage_amounts) | [Code] |
| (ô 28,7) | - | `data['_object_'].get_salary_by_code('rule', 'TCDT_TT', 'total', no_format=True) or 0` | Cho biết tổng tiền trợ cấp điện thoại. | Gọi hàm get_salary_by_code với quy tắc TCDT_TT và tổng loại total. | Tổng tiền trợ cấp điện thoại (get_salary_by_code) | [Code] |
| Trợ cấp xăng xe/ đi lại/ Trợ cấp khác | - | `data['advantage_amounts'].get('HTXX_OLD', 0)` | Cho biết mức trợ cấp xăng xe/ đi lại/ Trợ cấp khác cũ. | Lấy từ dữ liệu advantage_amounts với khóa HTXX_OLD. | Mức trợ cấp xăng xe/ đi lại/ Trợ cấp khác cũ (advantage_amounts) | [Code] |
| (ô 29,5) | - | `data['advantage_amounts'].get('HTXX_CURRENT', 0)` | Cho biết số tiền hỗ trợ khác hiện tại. | Lấy giá trị từ trường HTXX_CURRENT trong dữ liệu advantage_amounts. | Số của bút toán (advantage_amounts.get('HTXX_CURRENT')) | [Code] |
| (ô 29,7) | - | `sum(float(data['_object_'].get_salary_by_code('rule', code, 'total', no_format=True) or 0.0) for code in ['TCXX_TT', 'TC` | Cho biết tổng tiền lương và các khoản phụ cấp/trợ cấp khác. | Tính tổng bằng cách cộng các giá trị từ các quy tắc TCXX_TT và TCK_TT. | Số của bút toán (sum(float(data['_object_'].get_salary_by_code('rule', code, 'total', no_format=True) or 0.0) for code in ['TCXX_TT', 'TCK_TT'])) | [Code] |
| Tiền ca đêm | - | `data['_object_'].get_salary_by_code('rule', 'TPCCD', 'total', no_format=True) or 0` | Cho biết số tiền lương ca đêm. | Lấy giá trị từ quy tắc TPCCD. | Số của bút toán (data['_object_'].get_salary_by_code('rule', 'TPCCD', 'total', no_format=True) or 0) | [Code] |
| Tiền tăng ca | - | `data['_object_'].get_salary_by_code('rule', 'LTC', 'total', no_format=True) or 0` | Cho biết số tiền lương tăng ca. | Lấy giá trị từ quy tắc LTC. | Số của bút toán (data['_object_'].get_salary_by_code('rule', 'LTC', 'total', no_format=True) or 0) | [Code] |
| Thưởng KPI, thưởng hiệu quả dự án | - | `sum(float(data['_object_'].get_salary_by_code('rule', code, 'total', no_format=True) or 0.0) for code in ['TKPI', 'TDA']` | Cho biết tổng tiền thưởng KPI và thưởng hiệu quả dự án. | Tính tổng bằng cách lấy tổng của các mã thưởng TKPI và TDA. | Tổng tiền thưởng KPI và thưởng hiệu quả dự án (get_salary_by_code) | [Code] |
| Tiền thưởng lễ | - | `data['_object_'].get_salary_by_code('rule', 'TTL', 'total', no_format=True) or 0` | Cho biết tiền thưởng lễ. | Lấy giá trị của mã thưởng TTL. | Tiền thưởng lễ (get_salary_by_code) | [Code] |
| Tiền mừng sinh nhật/ hiếu hỷ/ ma chay | - | `data['_object_'].get_salary_by_code('rule', 'PLSN', 'total', no_format=True) or 0` | Cho biết tiền mừng sinh nhật, hiếu hỷ và ma chay. | Lấy giá trị của mã thưởng PLSN. | Tiền mừng sinh nhật/ hiếu hỷ/ ma chay (get_salary_by_code) | [Code] |
| Thưởng khác | - | `data['_object_'].get_salary_by_code('rule', 'TPS', 'total', no_format=True) or 0` | Cho biết tiền thưởng khác. | Lấy giá trị của mã thưởng TPS. | Thưởng khác (get_salary_by_code) | [Code] |
| Các khoản phúc lợi khác | - | `data['_object_'].get_salary_by_code('rule', 'CKPLK', 'total', no_format=True) or 0` | Cho biết các khoản phúc lợi khác. | Lấy giá trị từ quy tắc CKPLK. | Các khoản phúc lợi khác (get_salary_by_code) | [Code] |
| Trợ cấp thôi việc (hỗ trợ đặc biệt từ công ty) | - | `data['_object_'].get_salary_by_code('rule', 'TCTV', 'total', no_format=True) or 0` | Cho biết trợ cấp thôi việc. | Lấy giá trị từ quy tắc TCTV. | Trợ cấp thôi việc (hỗ trợ đặc biệt từ công ty) (get_salary_by__code) | [Code] |
| Các khoản điều chỉnh chịu thuế | - | `data['_object_'].get_salary_by_code('rule', 'DCCT', 'total', no_format=True) or 0` | Cho biết các khoản điều chỉnh chịu thuế. | Lấy giá trị từ quy tắc DCCT. | Các khoản điều chỉnh chịu thuế (get_salary_by_code) | [Code] |
| (ô 39,2) | - | `data['_object_'].note or '….'` | Cho biết ghi chú. | Lấy giá trị từ trường note hoặc mặc định là '….'. | (ô 39,2) (note) | [Code] |
| CỘNG (1) | - | `data['_object_'].get_salary_by_code('rule', 'TTN', 'total', no_format=True) or 0` | Tổng cộng các khoản lương. | Lấy giá trị từ hàm get_salary_by_code với rule là 'TTN'. | Tổng cộng (hr.payslip.get_salary_by_code) | [Code] |
| Số lượng NPT | - | `data['_object_'].employee_id.total_dependant or 0` | Số lượng người phụ thuộc. | Lấy từ trường total_dependant của employee_id. | Số lượng NPT (hr.payslip.employee_id.total_dependant) | [Code] |
| Thuế Thu nhập cá nhân | - | `data['_object_'].get_salary_by_code('rule', 'THUE_TT', 'total', no_format=True) or 0` | Số tiền thuế thu nhập cá nhân. | Lấy giá trị từ hàm get_salary_by_code với rule là 'THUE_TT'. | Thuế Thu nhập cá nhân (hr.payslip.get_salary_by_code) | [Code] |
| Bảo hiểm xã hội | - | `data['_object_'].get_salary_by_code('rule', 'BHXH', 'total', no_format=True) or 0` | Số tiền bảo hiểm xã hội. | Lấy giá trị từ hàm get_salary_by_code với rule là 'BHXH'. | Bảo hiểm xã hội (hr.payslip.get_salary_by_code) | [Code] |
| Bảo hiểm y tế | - | `data['_object_'].get_salary_by_code('rule', 'BHYT', 'total', no_format=True) or 0` | Cho biết số tiền bảo hiểm y tế. | Lấy từ hàm get_salary_by_code với rule là BHYT và loại là total. | Số tiền bảo hiểm y tế (hr.payslip) | [Code] |
| Bảo hiểm thất nghiệp | - | `data['_object_'].get_salary_by_code('rule', 'BHTN', 'total', no_format=True) or 0` | Cho biết số tiền bảo hiểm thất nghiệp. | Lấy từ hàm get_salary_by_code với rule là BHTN và loại là total. | Số tiền bảo hiểm thất nghiệp (hr.payslip) | [Code] |
| Truy thu tiền BHXH,BHYT,BHTN | - | `data['_object_'].get_salary_by_code('rule', 'DCBH', 'total', no_format=True) or 0` | Cho biết số tiền truy thu bảo hiểm. | Lấy từ hàm get_salary_by_code với rule là DCBH và loại là total. | Số tiền truy thu bảo hiểm (hr.payslip) | [Code] |
| Đoàn phí | - | `data['_object_'].get_salary_by_code('rule', 'KPCD', 'total', no_format=True) or 0` | Cho biết số tiền đoàn phí. | Lấy từ hàm get_salary_by_code với rule là KPCD và loại là total. | Số tiền đoàn phí (hr.payslip) | [Code] |
| Bảo hiểm sức khỏe người thân | - | `data['_object_'].get_salary_by_code('rule', 'BHSK_BHGD', 'total', no_format=True) or 0` | Cho biết số tiền bảo hiểm sức khỏe cho người thân. | Lấy giá trị từ quy tắc BHSK_BHGD với loại tổng. | Số tiền bảo hiểm sức khỏe người thân (get_salary_by_code) | [Code] |
| Quyết toán thuế (+/-) | - | `data['_object_'].get_salary_by_code('rule', 'QTT', 'total', no_format=True) or 0` | Cho biết số tiền quyết toán thuế. | Lấy giá trị từ quy tắc QTT với loại tổng. | Số tiền quyết toán thuế (get_salary_by_code) | [Code] |
| Khoản tạm ứng (+/-) | - | `data['_object_'].get_salary_by_code('rule', 'TT_TU', 'total', no_format=True) or 0` | Cho biết số tiền khoản tạm ứng. | Lấy giá trị từ quy tắc TT_TU với loại tổng. | Số tiền khoản tạm ứng (get_salary_by_code) | [Code] |
| CỘNG (2) | - | `(data['_object_'].get_salary_by_code('rule', 'TKTNLD', 'total', no_format=True) or 0) - (sum((data['_object_'].get_salar` | Cho biết tổng cộng (2). | Lấy giá trị từ quy tắc TKTNLD trừ đi tổng của các quy tắc QTT, TT_TU, BHSK_BHGD. | Số tiền cộng (2) (get_salary_by_code) | [Code] |
| THỰC NHẬN = CỘNG (1) - CỘNG (2) | - | `data['_object_'].get_salary_by_code('rule', 'TNTL', 'total', no_format=True) or 0` | Cho biết số tiền thực nhận của nhân viên. | Tính bằng tổng (1) trừ đi tổng (2). | Số thực nhận (get_salary_by_code) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Họ và tên Nhân viên | Ngày vào Công ty | Mã số Nhân viên | Chức danh | Ký hiệu cấp bậc | Phòng Ban | Lương cơ bản hiện tại (VNĐ) | Khối | Kỳ lương | (ô 13,1) | Số ngày công chuẩn | (ô 15,7) | (ô 16,7) | Số ngày công tính trợ cấp tiền cơm | Số ngày phép đã sử dụng trong tháng | Lương cơ bản thực tế |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Nguyễn Văn A | 01/01/2020 | NV001 | Nhân viên | A | Phòng Nhân sự | 10,000,000 | Khối 1 | 01/2024 | 01/2024 | 22 | 22 | 22 | 22 | 0 | 10,000,000 |
| Trần Thị B | 15/03/2021 | NV002 | Quản lý | B | Phòng Kinh doanh | 15,000,000 | Khối 2 | 01/2024 | 01/2024 | 22 | 20 | 20 | 20 | 2 | 15,000,000 |
| Lê Văn C | 10/05/2022 | NV003 | Nhân viên | A | Phòng Kỹ thuật | 8,000,000 | Khối 3 | 01/2024 | 01/2024 | 22 | 22 | 22 | 22 | 5 | 8,000,000 |

Phép tính kiểm tra:
10,000,000 + 15,000,000 = 25,000,000

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột Họ và tên Nhân viên lấy từ đâu?
Lấy từ trường tên nhân viên (employee_id.name). Nguồn: Họ và tên nhân viên. Xem mục 7.

#### Cột Ngày vào Công ty lấy từ đâu?
Lấy từ trường ngày hợp đồng đầu tiên (employee_id.first_contract_date). Nguồn: Ngày vào Công ty. Xem mục 7.

#### Cột Mã số Nhân viên lấy từ đâu?
Lấy từ trường mã nhân viên (employee_id.code). Nguồn: Mã số Nhân viên. Xem mục 7.

#### Cột Chức danh lấy từ đâu?
Lấy từ trường tên chức danh (employee_id.job_id.name). Nguồn: Chức danh. Xem mục 7.

#### Cột Ký hiệu cấp bậc lấy từ đâu?
Lấy từ trường cấp bậc của nhân viên. Nguồn: Ký hiệu cấp bậc. Xem mục 7.

#### Vì sao báo cáo không có bộ lọc?
Báo cáo in theo chứng từ đang chọn.

#### Vì sao báo cáo không có dòng tổng riêng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Nhân sự & Lương](../menus/nhan_su_luong.md)
