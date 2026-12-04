---
title: Yêu cầu tuyển dụng
linh_vuc: Nhân sự & Lương
loai: bao_cao
bao_cao: -
report_id: cc1_hcm_recruitment:action_print_yeu_cau_tuyen_dung
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Yêu cầu tuyển dụng

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.
> Phiên bản: hệ thống đang cài 17.0.7.10.38, source đọc được 17.0.7.10.37; số liệu và cảnh báo có thể khác, cần đối chiếu source mới.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Yêu cầu tuyển dụng được sử dụng để trình bày thông tin chi tiết về các tiêu chuẩn và yêu cầu đối với vị trí công việc cần tuyển dụng. Bộ phận Nhân sự sử dụng báo cáo này để quản lý quy trình tuyển dụng và lưu trữ thông tin yêu cầu từ các phòng ban. Dữ liệu báo cáo được lấy từ chứng từ Yêu cầu tuyển dụng.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu 001_CC1_YEU_CAU_TUYEN_DUNG.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Dữ liệu được đưa vào báo cáo bao gồm:

*   In từ chứng từ Yêu cầu tuyển dụng.
*   Mỗi chứng từ được chọn ra một dòng dữ liệu.
*   Các dòng con được lọc theo điều kiện:
    *   Dòng con tại vị trí Sheet1/18/11 được lọc theo điều kiện `data._object_.replace_recruitment` để hiển thị ký hiệu tương ứng.
    *   Dòng con tại vị trí Sheet1/19/12 được lọc theo điều kiện `data._object_.replacement_reason == 'transfer'` để hiển thị ký hiệu tương ứng.
    *   Dòng con tại vị trí Sheet1/19/23 được lọc theo điều kiện `data._object_.replace_recruitment == 'in_the_budget'` để hiển thị ký hiệu tương ứng.
    *   Dòng con tại vị trí Sheet1/19/26 được lọc theo điều kiện `data._object_.replace_recruitment == 'out_the_budget'` để hiển thị ký hiệu tương ứng.
    *   Dòng con tại vị trí Sheet1/21/11 được lọc theo điều kiện `data._object_.extra_recruitment` để hiển thị ký hiệu tương ứng.
    *   Dòng con tại vị trí Sheet1/21/23 được lọc theo điều kiện `data._object_.extra_recruitment == 'in_the_budget'` để hiển thị ký hiệu tương ứng.
    *   Dòng con tại vị trí Sheet1/21/26 được lọc theo điều kiện `data._object_.extra_recruitment == 'out_the_budget'` để hiển thị ký hiệu tương ứng.
    *   Dòng con tại vị trí Sheet1/23/11 được lọc theo điều kiện `data._object_.new_recruitment` để hiển thị ký hiệu tương ứng.
    *   Dòng con tại vị trí Sheet1/23/23 được lọc theo điều kiện `data._object_.new_recruitment == 'in_the_budget'` để hiển thị ký hiệu tương ứng.
    *   Dòng con tại vị trí Sheet1/23/26 được lọc theo điều kiện `data._object_.new_recruitment == 'out_the_budget'` để hiển thị ký hiệu tương ứng.
    *   Dòng con tại vị trí Sheet1/27/11 được lọc theo điều kiện `data._object_.with_context(bin_size=True).job_description_file` để hiển thị ký hiệu tương ứng.
    *   Dòng con tại vị trí Sheet1/35/18 được lọc theo điều kiện `data._object_.appearance_requirements` để hiển thị ký hiệu tương ứng.
    *   Dòng con tại vị trí Sheet1/35/20 được lọc theo điều kiện `data._object_.appearance_requirements` để hiển thị ký hiệu tương ứng.
    *   Dòng con tại vị trí Sheet1/35/23 được lọc theo điều kiện `data._object_.appearance_requirements` để hiển thị giá trị tương ứng.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Phần đầu của báo cáo bao gồm các hàng tiêu đề và các ô gộp để phân loại thông tin:
- Tiêu đề báo cáo gồm các thông tin: PHIẾU YÊU CẦU TUYỂN DỤNG, Số hiệu: CC1-HR-01.F1, Lần ban hành.
- Các nhóm tiêu đề gộp bao gồm:
    - Vị trí tuyển dụng (gồm Chức danh, Báo cáo cho, Số lượng, Nơi làm việc).
    - Phòng/Ban.
    - Người đề nghị (gồm Người đề nghị, Chức vụ).
    - Lý do tuyển dụng (gồm Tuyển thay thế, Tuyển thêm, Tuyển vị trí mới).
    - Tài liệu đính kèm.
    - Yêu cầu về ứng viên (gồm Trình độ, Chuyên ngành, Kinh nghiệm, Lĩnh vực, Vi tính, Ngoại ngữ, Các yêu cầu khác).
    - Phần dành riêng cho các vị trí thuộc khối xây lắp.

Phần thân của báo cáo bao gồm 60 cột dữ liệu được hiển thị trong vòng lặp:
- Các cột thông tin về vị trí tuyển dụng và người đề nghị.
- Các cột về lý do tuyển dụng và trạng thái phê duyệt quy trình.
- Các cột về yêu cầu ứng viên (Trình độ, Chuyên ngành, Kinh nghiệm, Lĩnh vực, Vi tính, Ngoại ngữ, Các yêu cầu khác).
- Các cột về tài liệu đính kèm và các thông tin bổ sung khác.

Phần cuối của báo cáo không có dòng tổng.

Thứ tự các dòng trong báo cáo được sắp xếp theo thứ tự chứng từ được chọn.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Chức danh | - | `data._object_.job_id.name or ''` | Cho biết chức danh của vị trí tuyển dụng. | Lấy từ trường Chức danh (job_id.name). | Chức danh (job_id.name) | [Code] |
| (ô 8,21) | - | `data._object_.level_id.name or ''` | Cho biết cấp bậc của vị trí tuyển dụng. | Lấy từ trường Cấp bậc (level_id.name). | Cấp bậc (level_id.name) | [Code] |
| Báo cáo cho | - | `data._object_.report_for_user_id.name or ''` | Cho biết người nhận báo cáo. | Lấy từ trường Báo cáo cho (report_for_user_id.name). | Báo cáo cho (report_for_user_id.name) | [Code] |
| Số lượng | - | `data._object_.expected_employees or ''` | Cho biết số lượng nhân sự cần tuyển. | Lấy từ trường Số lượng (expected_employees). | Số lượng (expected_employees) | [Code] |
| Nơi làm việc | - | `data._object_.work_location_id.name or ''` | Cho biết địa điểm làm việc của vị trí tuyển dụng. | Lấy giá trị từ trường Nơi làm việc (work_location_id.name). | Nơi làm việc (work_location_id.name) | [Code] |
| Phòng/Ban | - | `data._object_.department_id.name or ''` | Cho biết phòng ban quản lý vị trí tuyển dụng. | Lấy giá trị từ trường Phòng/Ban (department_id.name). | Phòng/Ban (department_id.name) | [Code] |
| Người đề nghị | - | `data._object_.user_id.name or ''` | Cho biết người thực hiện yêu cầu tuyển dụng. | Lấy giá trị từ trường Người đề nghị (user_id.name). | Người đề nghị (user_id.name) | [Code] |
| Chức vụ | - | `data._object_.user_id.employee_id.job_id.name or ''` | Cho biết chức vụ của người đề nghị. | Lấy giá trị từ trường Chức vụ (user_id.employee_id.job_id.name). | Chức vụ (user_id.employee_id.job_id.name) | [Code] |
| 4.1. | - | `data._object_.replace_recruitment and '' or ''` | Cột cho biết loại hình tuyển dụng thay thế. | Lấy giá trị từ trường replace_recruitment (hr.recruitment.request). | Loại tuyển dụng thay thế (replace_recruitment) | [Code] |
| Ngoài Ngân sách | - | `data._object_.replacement_reason == 'transfer' and '' or ''` | Cột cho biết lý do tuyển dụng ngoài ngân sách. | Kiểm tra điều kiện replacement_reason == 'transfer'. Nếu đúng thì hiển thị 'Ngoài Ngân sách'. | Lý do tuyển dụng (replacement_reason) | [Code] |
| (ô 19,15) | - | `data._object_.replacement_reason == 'resignation' and '' or '' ; data._object_.date_end_replace and data._tools_.forma` | Cột cho biết lý do nghỉ việc và ngày kết thúc thay thế. | Kiểm tra điều kiện replacement_reason == 'resignation'. Nếu đúng thì hiển thị giá trị từ trường date_end_replace (hr.recruitment.request). | Lý do nghỉ việc và ngày kết thúc (replacement_reason, date_end_replace) | [Code] |
| (ô 19,23) | - | `data._object_.replace_recruitment == 'in_the_budget' and '' or ''` | Cột cho biết loại hình tuyển dụng trong ngân sách. | Kiểm tra điều kiện replace_recruitment == 'in_the_budget'. Nếu đúng thì hiển thị 'Thuộc Ngân Sách'. | Loại tuyển dụng trong ngân sách (replace_recruitment) | [Code] |
| (ô 19,26) | - | `data._object_.replace_recruitment == 'out_the_budget' and '' or ''` | Cho biết trạng thái tuyển dụng ngoài ngân sách. | [Code] | Trạng thái tuyển dụng ngoài ngân sách (replace_recruitment) | [Code] |
| 4.2. | - | `data._object_.extra_recruitment and '' or ''` | Trạng thái tuyển dụng | Hiển thị ký hiệu  nếu có dữ liệu tại trường extra_recruitment, nếu không có dữ liệu thì hiển thị ký hiệu . | Trạng thái tuyển dụng (extra_recruitment) | [Code] |
| Tuyển thêm | - | `data._object_.extra_recruitment == 'in_the_budget' and '' or ''` | Trạng thái tuyển dụng bổ sung | Hiển thị 'Tuyển thêm' nếu yêu cầu tuyển dụng có trạng thái trong ngân sách và có giá trị 1. Nếu không thỏa mãn, hiển thị 'Tuyển thêm' nếu có giá trị 2. | Trạng thái tuyển dụng bổ sung (extra_recruitment) | [Code] |
| (ô 21,26) | - | `data._object_.extra_recruitment == 'out_the_budget' and '' or ''` | Trạng thái tuyển dụng ngoài ngân sách | Hiển thị '' nếu thuộc tính extra_recruitment là 'out_the_budget' và hiển thị '' nếu không phải. | Trạng thái tuyển dụng ngoài ngân sách (extra_recruitment) | [Code] |
| 4.3. | - | `data._object_.new_recruitment and '' or ''` | Cho biết loại hình tuyển dụng là tuyển vị trí mới. | Kiểm tra trường new_recruitment (hr.recruitment.request). Nếu giá trị là 'in_the_budget' hoặc 'out_the_budget' thì hiển thị nội dung. | Loại hình tuyển dụng mới (new_recruitment) | [Code] |
| Tuyển vị trí mới (kèm theo Mô tả ) | - | `data._object_.new_recruitment == 'in_the_budget' and '' or ''` | Cho biết loại hình tuyển dụng là tuyển vị trí mới. | Kiểm tra trường new_recruitment (hr.recruitment.request). Nếu giá trị là 'in_the_budget' hoặc 'out_the_budget' thì hiển thị nội dung. | Loại hình tuyển dụng mới (new_recruitment) | [Code] |
| (ô 23,26) | - | `data._object_.new_recruitment == 'out_the_budget' and '' or ''` | Cho biết loại hình tuyển dụng là ngoài ngân sách. | Kiểm tra trường new_recruitment (hr.recruitment.request). Nếu giá trị là 'out_the_budget' thì hiển thị nội dung. | Loại hình tuyển dụng mới (new_recruitment) | [Code] |
| 5.2. | - | `data._object_.with_context(bin_size=True).job_description_file and '' or ''` | Cho biết có tài liệu mô tả công việc được duyệt. | Kiểm tra trường job_description_file (hr.recruitment.request). Nếu có giá trị thì hiển thị nội dung. | Tài liệu mô tả công việc (job_description_file) | [Code] |
| Trình độ | - | `data._object_.degree_id and data._object_.degree_id.name or ''` | Trình độ học vấn của ứng viên hoặc yêu cầu tuyển dụng | Lấy giá trị từ trường Trình độ (degree_id) trên yêu cầu tuyển dụng. | Trình độ (degree_id) | [Code] |
| Chuyên ngành | - | `data._object_.major_id and data._object_.major_id.name or ''` | Chuyên ngành của yêu cầu tuyển dụng | Lấy giá trị từ trường Chuyên ngành của đối tượng. | Chuyên ngành (major_id) | [Code] |
| Số năm | - | `data._object_.experience_years or ''` | Số năm kinh nghiệm của ứng viên | Lấy giá trị từ trường Số năm kinh nghiệm | Số năm kinh nghiệm (experience_years) | [Code] |
| Chi tiết | - | `data._object_.experience_details or ''` | Chi tiết kinh nghiệm | Lấy giá trị từ trường Chi tiết kinh nghiệm. | Chi tiết kinh nghiệm (experience_details) | [Code] |
| Lĩnh vực | - | `data._object_.area_id and data._object_.area_id.name or ''` | Lĩnh vực của yêu cầu tuyển dụng | Lấy tên của lĩnh vực được chọn trong yêu cầu tuyển dụng. Nếu không có dữ liệu thì trả về chuỗi trống. | Lấy từ trường Lĩnh vực (area_id) trong yêu cầu tuyển dụng | [Code] |
| Vi tính | - | `data._object_.computer_exp or ''` | Kinh nghiệm máy tính | Lấy giá trị từ trường Kinh nghiệm máy tính. | Kinh nghiệm máy tính (computer_exp) | [Code] |
| Ngoại ngữ | - | `data._object_.foreign or ''` | Trình độ ngoại ngữ của ứng viên | Lấy giá trị từ trường Ngoại ngữ trên yêu cầu tuyển dụng | Trình độ ngoại ngữ (Ngoại ngữ) | [Code] |
| Ngoại hình | - | `data._object_.appearance_requirements and '' or ''` | Yêu cầu về ngoại hình của ứng viên | Hệ thống kiểm tra sự hiện diện của dữ liệu trong trường Yêu cầu ngoại hình. Nếu có dữ liệu thì hiển thị ký hiệu , nếu không có dữ liệu thì hiển thị ký mã  | Yêu cầu ngoại hình (appearance_requirements) | [Code] |
| (ô 35,20) | - | `data._object_.appearance_requirements and '' or ''` | Cho biết yêu cầu về ngoại hình. | Lấy giá trị từ trường yêu cầu ngoại hình (appearance_requirements). | Yêu cầu ngoại hình (appearance_requirements) | [Code] |
| (ô 35,23) | - | `data._object_.appearance_requirements or ''` | Cho biết yêu cầu về ngoại hình. | Lấy giá trị từ trường yêu cầu ngoại hình (appearance_requirements). | Yêu cầu ngoại hình (appearance_requirements) | [Code] |
| Chứng chỉ | - | `data._object_.certificate_requirements or ''` | Cho biết các chứng chỉ yêu cầu. | Lấy giá trị từ trường yêu cầu chứng chỉ (certificate_requirements). | Yêu cầu chứng chỉ (certificate_requirements) | [Code] |
| (ô 36,21) | - | `data._object_.get_soft_skills_str()` | Cho biết các kỹ năng mềm. | Lấy giá trị từ hàm lấy chuỗi kỹ năng mềm (get_soft_skills_str). | Kỹ năng mềm (get_soft_skills_str) | [Code] |
| Hồ sơ năng lực | - | `data._object_.qualificate_profile or ''` | Nội dung hồ sơ năng lực của ứng viên | Lấy giá trị từ trường Hồ sơ năng lực trên mẫu yêu cầu tuyển dụng | Hồ sơ năng lực (qualificate_profile) | [Code] |
| Loại/quy mô dự án | - | `data._object_.project_type or ''` | Loại hoặc quy mô của dự án | Lấy giá trị từ trường Loại/quy mô dự án trên bản ghi yêu cầu tuyển dụng | Loại/quy mô dự án (nhan) | [Code] |
| Chứng chỉ | - | `data._object_.certificate or ''` | Nội dung chứng chỉ của ứng viên | Lấy giá trị từ trường Chứng chỉ trên yêu cầu tuyển dụng | Trường Chứng chỉ (certificate) | [Code] |
| Loại hợp đồng | - | `data._object_.contract_type_id and data._object_.contract_type_id.name or ''` | Loại hợp đồng của yêu cầu tuyển dụng | Lấy giá trị từ trường Loại hợp đồng trên yêu cầu tuyển dụng | Loại hợp đồng (contract_type_id) | [Code] |
| Thời gian hợp đồng | - | `data._object_.contract_duration or ''` | Cho biết thời gian của hợp đồng. | Lấy giá trị từ trường contract_duration. | Thời gian hợp đồng (contract_duration) | [Code] |
| 8.3. | - | `data._object_.resource_calendar_id.name or ''` | Cho biết loại hình thời gian hợp đồng. | Lấy giá trị từ trường resource_calendar_id.name. | 8.3. (resource_calendar_id.name) | [Code] |
| Ngày bắt đầu dự kiến | - | `data._tools_.format_date(data._object_.date_expected or '')` | Cho biết ngày bắt đầu làm việc dự kiến. | Lấy giá trị từ trường date_expected và định dạng lại thành ngày. | Ngày bắt đầu dự kiến (date_expected) | [Code] |
| GĐ Khối/ Phó TGĐ Chức năng | - | `data.hr_department_legal_name or 'N/A'` | Cho biết chức danh của người quản lý khối/phó tổng giám đốc. | Lấy giá trị từ trường hr_department_legal_name. | GĐ Khối/ Phó TGĐ Chức năng (hr_department_legal_name) | [Code] |
| (ô 49,17) | - | `data.company.hr_department_id.sudo().manager_id.job_id.name or 'N/A'` | Cho biết tên công việc của quản lý phòng ban nhân sự. | Lấy tên công việc của quản lý phòng ban nhân sự từ dữ liệu công ty. Nếu không có dữ liệu thì hiển thị N/A. | Tên công việc của quản lý phòng ban nhân sự (data.company.hr_department_id.sudo().manager_id.job_id.name) | [Code] |
| Tổng Giám đốc | - | `data._object_.get_workflow_signing_data('TPB').get('status', '') or ''` | Cho biết trạng thái phê duyệt của Tổng Giám đốc. | Lấy trạng thái từ dữ liệu phê duyệt của Tổng Giám đốc. Nếu không có dữ liệu thì hiển thị trống. | Trạng thái phê duyệt của Tổng Giám đốc (data._object_.get_workflow_signing_data('TPB').get('status', '')) | [Code] |
| (ô 52,9) | - | `data._object_.get_workflow_signing_data('GDK_PTGDCN').get('status', '') or ''` | Cho biết trạng thái phê duyệt của GĐ Khối/Phó TGĐ Chức năng. | Lấy trạng thái từ dữ liệu phê duyệt của GĐ Khối/Phó TGĐ Chức năng. Nếu không có dữ liệu thì hiển thị trống. | Trạng thái phê duyệt của GĐ Khối/Phó TGĐ Chức năng (data._object_.get_workflow_signing_data('GDK_PTGDCN').get('status', '')) | [Code] |
| (ô 52,13) | - | `data._object_.get_workflow_signing_data('PHCNS').get('status', '') or ''` | Cho biết trạng thái phê duyệt của Phòng Nhân sự. | Lấy trạng thái từ dữ liệu phê duyệt của Phòng Nhân sự. Nếu không có dữ liệu thì hiển thị trống. | Trạng thái phê duyệt của Phòng Nhân sự (data._object_.get_workflow_signing_data('PHCNS').get('status', '')) | [Code] |
| (ô 52,17) | - | `data._object_.get_workflow_signing_data('GDKHCNS').get('status', '') or ''` | Cho biết trạng thái phê duyệt của Giám đốc Khối/Phó Tổng Giám đốc Chức năng. | Lấy trạng thái từ dữ liệu quy trình phê duyệt của Giám đốc Khối/Phó Tổng Giám đốc Chức năng (GDKHCNS). | Trạng thái phê duyệt của Giám đốc Khối/Phó Tổng Giám đốc Chức năng (GDKHCNS) | [Code] |
| (ô 52,24) | - | `data._object_.get_workflow_signing_data('TGD').get('status', '') or ''` | Trạng thái phê duyệt của Tổng Giám đốc | Lấy giá trị từ trường trạng thái trong dữ liệu phê duyệt của Tổng Giám đốc. | Trạng thái phê duyệt của Tổng Giám đốc (status) | [?] |
| (ô 55,5) | - | `data._object_.get_workflow_signing_data('TPB').get('user', '') or ''` | Người ký duyệt quy trình tuyển dụng | Lấy giá trị từ dữ liệu ký duyệt quy trình của loại tuyển dụng TPB. Nếu không có giá trị, trả về chuỗi rỗng. | Người ký duyệt quy trình tuyển dụng (user) | [?] |
| (ô 55,9) | - | `data._object_.get_workflow_signing_data('GDK_PTGDCN').get('user', '') or ''` | Người ký duyệt quy trình tuyển dụng | Lấy giá trị từ dữ liệu ký duyệt của quy trình tuyển dụng loại GDK_PTGDCN. | Người ký duyệt quy trình tuyển dụng (user) | [?] |
| (ô 55,13) | - | `data._object_.get_workflow_signing_data('PHCNS').get('user', '') or ''` | Cho biết người phê duyệt tại bước Phê duyệt của Nhân sự. | Lấy dữ liệu từ trường người phê duyệt của bước Phê duyệt của Nhân sự. | Người phê duyệt của bước Phê duyệt của Nhân sự (user) | [Code] |
| (ô 55,17) | - | `data._object_.get_workflow_signing_data('GDKHCNS').get('user', '') or ''` | Cho biết người phê duyệt tại bước Giao dịch của Nhân sự. | Lấy dữ liệu từ trường người phê duyệt của bước Giao dịch của Nhân sự. | Người phê duyệt của bước Giao dịch của Nhân sự (user) | [Code] |
| (ô 55,24) | - | `data._object_.get_workflow_signing_data('TGD').get('user', '') or ''` | Cho biết người phê duyệt tại bước Tổng Giám đốc. | [?] | Người phê duyệt của bước Tổng Giám đốc (user) | [Code] |
| (ô 56,5) | - | `data._object_.get_workflow_signing_data('TPB').get('date', '') or '……………….'` | Cho biết ngày phê duyệt tại bước Trưởng Phòng/Ban. | Lấy dữ liệu từ trường ngày phê duyệt của bước Trưởng Phòng/Ban. | Ngày phê duyệt của bước Trưởng Phòng/Ban (date) | [Code] |
| (ô 56,9) | - | `data._object_.get_workflow_signing_data('GDK_PTGDCN').get('date', '') or '……………….'` | Cho biết ngày phê duyệt của Giám đốc Phát triển Công nghệ. | Lấy ngày từ dữ liệu quy trình phê duyệt của Giám đốc Phát triển Công nghệ (GDK_PTGDCN). Nếu không có dữ liệu thì hiển thị '……………….' | Ngày phê duyệt của Giám đốc Phát triển Công nghệ (get_workflow_signing_data) | [Code] |
| (ô 56,13) | - | `data._object_.get_workflow_signing_data('PHCNS').get('date', '') or '……………….'` | Cho biết ngày phê duyệt của Phòng Chức năng. | Lấy ngày từ dữ liệu quy trình phê duyệt của Phòng Chức năng (PHCNS). Nếu không có dữ liệu thì hiển thị '……………….' | Ngày phê duyệt của Phòng Chức năng (get_workflow_signing_data) | [Code] |
| (ô 56,18) | - | `data._object_.get_workflow_signing_data('GDKHCNS').get('date', '') or '……………….'` | Cho biết ngày phê duyệt của Giám đốc Khối/Phó Tổng Giám đốc Chức năng. | Lấy ngày từ dữ liệu quy trình phê duyệt của Giám đốc Khối/Phó Tổng Giám đốc Chức năng (GDKHCNS). Nếu không có dữ liệu thì hiển thị '……………….' | Ngày phê duyệt của Giám đốc Khối/Phó Tổng Giám đốc Chức năng (get_workflow_signing_data) | [Code] |
| (ô 56,24) | - | `data._object_.get_workflow_signing_data('TGD').get('date', '') or '……………….'` | Cho biết ngày phê duyệt của Tổng Giám đốc. | Lấy ngày từ dữ liệu quy trình phê duyệt của Tổng Giám đốc (TGD). Nếu không có dữ liệu thì hiển thị '……………….' | Ngày phê duyệt của Tổng Giám đốc (get_workflow_signing_data) | [Code] |
| (Phòng/Ban vui lòng không điền thông tin vào phần này) | - | `data._object_.job_id and data._tools_.formatLang(data._object_.job_id.wage)[:-3] or 0` | Cột này dùng để hiển thị thông tin lương của vị trí tuyển dụng. | Lấy giá trị từ trường lương của công việc và loại bỏ 3 ký tự cuối. Nếu không có dữ liệu thì hiển thị 0. | Mức lương của công việc (job_id.wage) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo Yêu cầu tuyển dụng cung cấp thông tin chi tiết về các vị trí cần tuyển dụng, bao gồm chức danh, cấp bậc, số lượng và địa điểm làm việc. Báo cáo cho phép quản lý theo dõi trạng thái tuyển dụng trong và ngoài ngân sách, cũng như lý do tuyển dụng thay thế.

#### Các bộ lọc
*   Đầu kỳ: Lọc các yêu cầu tuyển dụng phát sinh trước thời điểm chọn.
*   Dòng phát sinh: Hiển thị các yêu cầu tuyển dụng mới được tạo hoặc cập nhật trong khoảng thời gian chọn.
*   Dòng tổng: Tổng hợp số lượng nhân sự cần tuyển theo từng chức danh hoặc phòng/ban.
*   Cuối kỳ: Lọc các yêu cầu tuyển dụng còn đang mở hoặc đã hoàn thành tại thời điểm chọn.
*   Cột hiển thị: Hiển thị các thông tin về người đề nghị, chức vụ và trạng thái tuyển dụng bổ sung.

#### So sánh các hình thức xuất báo cáo
*   Xem trực tiếp trên màn hình: Hiển thị đầy đủ các cột thông tin cơ bản và trạng thái tuyển dụng.
*   In PDF: Giữ nguyên các cột hiển thị trên màn hình, định dạng số âm và các ký hiệu trạng thái (, ) được giữ nguyên.
*   Xuất Excel: Các cột hiển thị tương tự PDF, nhưng các ký hiệu trạng thái sẽ được hiển thị dưới dạng văn bản hoặc giá trị tương ứng tùy theo cấu hình hệ thống.

#### Ví dụ số liệu minh họa
Ví dụ về dữ liệu báo cáo với các điều kiện lọc khác nhau:

| Chức danh | (ô 8,21) | Báo cáo cho | Số lượng | Nơi làm việc | Phòng/Ban | Người đề nghị | Chức vụ | 4.1. | Ngoài Ngân sách | (ô 19,15) | (ô 19,23) | (ô 19,26) | 4.2. | Tuyển thêm | (ô 21,26) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Nhân viên kinh doanh | Cấp 1 | Phòng Nhân sự | 5 | TP.HCM | Phòng Kinh doanh | Nguyễn Văn A | Trưởng phòng |  |  | - | - | - |  | - | - |
| Lập trình viên | Cấp 2 | Phòng Nhân sự | 2 | Hà Nội | Phòng IT | Trần Thị B | Chuyên viên |  |  | 30/12/2023 |  |  |  |  |  |
| Quản lý dự án | Cấp 3 | Phòng Nhân sự | 1 | TP.HCM | Phòng Dự án | Lê Văn C | Quản lý |  |  | - |  |  |  |  |  |

Kiểm tra phép tính:
5 + 2 + 1 = 8 (Số lượng tổng cộng)

> **Lưu ý:** Cột (ô 19,26) chưa xác định [?].

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột Chức danh lấy từ đâu?
Lấy từ trường Chức danh (job_id.name). Nguồn: Chức danh. Xem mục 7.

#### Cột (ô 8,21) lấy từ đâu?
Lấy từ trường Cấp bậc (level_id.name). Nguồn: Cấp bậc. Xem mục 7.

#### Cột Báo cáo cho lấy từ đâu?
Lấy từ trường Báo cáo cho (report_for_user_id.name). Nguồn: Báo cáo cho. Xem mục 7.

#### Cột Số lượng lấy từ đâu?
Lấy từ trường Số lượng (expected_employees). Nguồn: Số lượng. Xem mục 7.

#### Cột Nơi làm việc lấy từ đâu?
Lấy giá trị từ trường Nơi làm việc (work_location_id.name). Nguồn: Nơi làm việc. Xem mục 7.

#### Vì sao báo cáo không có bộ lọc?
Báo cáo in theo chứng từ đang chọn.

#### Vì sao báo cáo không có dòng tổng riêng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Nhân sự & Lương](../menus/nhan_su_luong.md)
