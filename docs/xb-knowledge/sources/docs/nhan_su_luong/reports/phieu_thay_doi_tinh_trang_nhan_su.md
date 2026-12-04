---
title: Phiếu thay đổi tình trạng nhân sự
linh_vuc: Nhân sự & Lương
loai: bao_cao
bao_cao: -
report_id: cc1_hcm_recruitment:action_print_cc1_thay_doi_tinh_trang_nhan_su
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Phiếu thay đổi tình trạng nhân sự

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.
> Phiên bản: hệ thống đang cài 17.0.7.10.38, source đọc được 17.0.7.10.37; số liệu và cảnh báo có thể khác, cần đối chiếu source mới.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Phiếu thay đổi tình trạng nhân sự được sử dụng để ghi nhận và theo dõi các biến động về trạng thái công việc, mức lương hoặc vị trí của nhân viên trong quá trình làm việc. Bộ phận Nhân sự và Quản lý trực tiếp sử dụng báo cáo này để quản lý hồ sơ nhân sự và làm căn cứ cho các quyết định điều động. Dữ liệu báo cáo được trích xuất từ các chứng từ thay đổi tình trạng nhân sự và các yêu cầu điều chỉnh lương liên quan.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu CC1_PHIEU_THAY_DOI_TINH_TRANG_NHAN_SU.odt (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
*   In từ mẫu Ứng viên.
*   Mỗi chứng từ được chọn ra một dòng dữ liệu.
*   Mẫu in không có điều kiện ẩn/hiện hoặc lọc dòng con.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Phần đầu
Báo cáo bao gồm các hàng tiêu đề và các ô gộp để phân loại thông tin nhân sự và nội dung thay đổi.

Phần thân
Báo cáo hiển thị danh sách các dòng dữ liệu dựa trên thứ tự chứng từ được chọn. Các nhóm tiêu đề gộp bao gồm:
- Thông tin nhân sự và trạng thái thay đổi.
- Chi tiết các loại phụ cấp và mức lương đề xuất.
- Thông tin về thời gian và mức lương thực tế.
- Thông tin về bậc lương và khung lương.
- Thông tin về thời gian thử việc và mức lương thử việc.
- Ý kiến của quản lý và lịch sử phê duyệt.

Phần cuối
Báo cáo không có dòng tổng.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| (ô 1,1) | - | `data._object_.emp_id.name and data._object_.emp_id.name.upper() or ''` | Tên nhân viên | Lấy tên nhân viên từ trường tên của đối tượng nhân viên. | Tên nhân viên (nhân) | [Code] |
| (ô 1,2) | - | `data._object_.emp_id.code or ''` | Mã nhân viên | Lấy giá trị từ trường Mã nhân viên của đối tượng. | Mã nhân viên (emp_id.code) | [Code] |
| (ô 2,2) | - | `data._tools_.format_date(data._object_.emp_id.first_contract_date)` | Ngày ký hợp đồng đầu tiên của nhân viên | Lấy từ trường Ngày ký hợp đồng đầu tiên của nhân viên (emp_id.first_contract_date). | Ngày ký hợp đồng đầu tiên của nhân viên (emp_id.first_contract_date) | [Code] |
| Tình trạng thay đổi/Status for this change | - | `data._object_.status_change == 'promotion' and '' or ''` | Trạng thái thay đổi nhân sự | Hệ thống kiểm tra điều kiện trạng thái thay đổi là promotion. Nếu thỏa mãn thì hiển thị giá trị , nếu không thì hiển thị giá trị  | Trạng thái thay đổi/Status for this change (nhan) | [Code] |
| (ô 2,2) | - | `data._object_.status_change == 'transfer' and '' or ''` | Trạng thái thay đổi nhân sự | Hiển thị trạng thái chuyển đổi nếu điều kiện chuyển đổi được thỏa mãn, nếu không thì hiển thị trạng thái khác. | Trạng thái thay đổi nhân sự (status_change) | [?] |
| (ô 2,3) | - | `data._object_.status_change == 'salary_adjustment' and '' or ''` | Cho biết loại hình thay đổi tình trạng nhân sự là điều chỉnh lương. | Kiểm tra trạng thái thay đổi (status_change). Nếu là 'salary_adjustment' thì hiển thị '', ngược lại hiển thị ''. | Trạng thái thay đổi (status_change) | [Code] |
| Phòng ban/Department | - | `data.contract.department_id.name or ''` | Tên phòng ban của ứng viên | Lấy từ tên của trường Phòng ban/Department trên hợp đồng của ứng viên. | Tên phòng ban (data.contract.department_id.name) | [Code] |
| (ô 2,6) | - | `data._object_.department_id.name or ''` | Cho biết tên phòng ban của nhân viên. | Lấy tên phòng ban từ trường department_id.name của đối tượng. | Phòng ban (department_id.name) | [Code] |
| Chức vụ/Position | - | `data.contract.job_id.name or ''` | Tên chức vụ/vị trí công việc | Lấy từ tên của chức vụ được gán cho ứng viên. | Tên chức vụ (job_id) | [Code] |
| (ô 3,6) | - | `data._object_.job_id.name or ''` | [?] | [?] | [?] | [?] |
| Cấp bậc/Level | - | `data.contract.job_level_id.code or ''` | [?] | [?] | [?] | [?] |
| (ô 4,6) | - | `data._object_.level_id.code or ''` | Mã cấp bậc của ứng viên | Lấy từ mã cấp bậc của ứng viên. | Mã cấp bậc (level_id.code) | [Code] |
| Mức lương/Salary | - | `data._tools_.format_amount(data.contract.wage, data.company.currency_id)` | [?] | [?] | [?] | [?] |
| (ô 5,6) | - | `data._tools_.format_amount(data._object_.salary_proposed, data.company.currency_id)` | Lương đề xuất | Giá trị lương đề xuất được định dạng theo đơn vị tiền tệ của công ty. | Lương đề xuất (salary_proposed) | [Code] |
| Trợ cấp nhà ở/House Allowance | - | `data._tools_.format_amount(data.contract and data.contract._get_advatage_amount_by_field('HTNO', in_contract=True) or 0,` | [?] | [?] | [?] | [?] |
| (ô 6,6) | - | `data._tools_.format_amount(data._object_._get_advatage_amount_by_contract_type('HTNO', in_contract=True), data.company.c` | [?] | [?] | [?] | [?] |
| (ô 7,2) | - | `data._tools_.format_amount(data.contract and data.contract._get_advatage_amount_by_field('PCCT', in_contract=True) or 0,` | [?] | [?] | [?] | [?] |
| (ô 7,6) | - | `data._tools_.format_amount(data._object_._get_advatage_amount_by_contract_type('PCCT', in_contract=True), data.company.c` | [?] | [?] | [?] | [?] |
| Trợ cấp hồ sơ năng lực/Competency profile allowance | - | `data._tools_.format_amount(data.contract and data.contract._get_advatage_amount_by_field('HSNL', in_contract=True) or 0,` | Số tiền trợ cấp hồ sơ năng lực | Lấy giá trị từ trường trợ cấp hồ sơ năng lực trên hợp đồng nếu có, nếu không có thì lấy giá trị 0. | Trợ cấp hồ sơ năng lực/Competency profile allowance (nhan) | [Code] |
| (ô 8,6) | - | `data._tools_.format_amount(data._object_._get_advatage_amount_by_contract_type('HSNL', in_contract=True), data.company.c` | [?] | [?] | [?] | [?] |
| Phụ cấp trách nhiệm/Responsibility Allowance | - | `data._tools_.format_amount(data.contract and data.contract._get_advatage_amount_by_field('PCTN', in_contract=True) or 0,` | [?] | [?] | [?] | [?] |
| (ô 9,6) | - | `data._tools_.format_amount(data._object_._get_advatage_amount_by_contract_type('PCTN', in_contract=True), data.company.c` | [?] | [?] | [?] | [?] |
| Phụ cấp kiêm nhiệm/Incharge Allowance | - | `data._tools_.format_amount(data.contract and data.contract._get_advatage_amount_by_field('PCKN', in_contract=True) or 0,` | [?] | [?] | [?] | [?] |
| (ô 10,6) | - | `data._tools_.format_amount(data._object_._get_advatage_amount_by_contract_type('PCKN', in_contract=True), data.company.c` | [?] | [?] | [?] | [?] |
| Hiệu lực từ/Effected from date | - | `data._tools_.format_date(data.contract.date_start)` | Cho biết ngày bắt đầu có hiệu lực của thay đổi. | Lấy từ trường ngày bắt đầu hợp đồng (contract.date_start). | Ngày bắt đầu hợp đồng (contract.date__start) | [Code] |
| (ô 11,6) | - | `data._tools_.format_date(data._object_.availability)` | Cho biết ngày có hiệu lực của thay đổi. | Lấy từ trường ngày có hiệu lực (availability). | Ngày có hiệu lực (availability) | [Code] |
| % | - | `data._tools_.format_amount(data.salary_gap.get('total_current', 0), data.company.currency_id)` | Cho biết tỷ lệ phần trăm của mức lương hiện tại. | Lấy từ trường tổng lương hiện tại (salary_gap.total_current) và định dạng theo đơn vị tiền tệ của công ty. | Tổng lương hiện tại (salary_gap.total_current) | [Code] |
| (ô 13,2) | - | `data._tools_.format_amount(data.salary_gap.get('total_new', 0), data.company.currency_id)` | Cho biết tỷ lệ phần trăm của mức lương mới. | Lấy từ trường tổng lương mới (salary_gap.total_new) và định dạng theo đơn diện tiền tệ của công ty. | Tổng lương mới (salary_gap.total_new) | [Code] |
| (ô 13,6) | - | `data._tools_.format_amount(data.salary_gap.get('gap', 0), data.company.currency_id)` | Cho biết mức chênh lệch lương. | Lấy giá trị từ trường gap trong dữ liệu salary_gap. | Mức chênh lệch lương (salary__gap.get('gap')) | [Code] |
| (ô 13,9) | - | `data.salary_gap.get('gap_rate', 0.0)` | Cho biết tỷ lệ chênh lệch lương. | Lấy giá trị từ trường gap_rate trong dữ liệu salary_gap. | Tỷ lệ chênh lệch lương (salary_gap.get('gap_rate')) | [Code] |
| Khung lương của công ty | - | `data._tools_.format_amount(data._object_.request_id.min_salary, data.company.currency_id)` | Cho biết khung lương của công ty. | Lấy giá trị từ trường min_salary của yêu cầu lương. | Khung lương của công ty (request_id.min_salary) | [Code] |
| (ô 14,4) | - | `data._tools_.format_amount(data._object_.request_id.mid_salary, data.company.currency_id)` | Cho biết mức lương trung bình. | Lấy giá trị từ trường mid_salary của yêu cầu lương. | Mức lương trung bình (request_id.mid_salary) | [Code] |
| (ô 14,8) | - | `data._tools_.format_amount(data._object_.request_id.max_salary, data.company.currency_id)` | Cho biết mức lương tối đa. | Lấy từ trường max_salary của request_id và định dạng theo đơn vị tiền tệ của công ty. | Mức lương tối đa (request_id.max_salary) | [Code] |
| Khung lương Thực tế theo cấp bậc | - | `data._tools_.format_amount(data._object_.request_id.min_salary_level, data.company.currency_id)` | Cho biết khung lương thực tế theo cấp bậc. | Lấy từ trường min_salary_level của request_id và định dạng theo đơn vị tiền tệ của công ty. | Khung lương thực tế theo cấp bậc (request_id.min_salary_level) | [Code] |
| (ô 15,4) | - | `data._tools_.format_amount(data._object_.request_id.mid_salary_level, data.company.currency_id)` | Cho biết mức lương trung bình. | Lấy từ trường mid_salary_level của request_id và định dạng theo đơn vị tính chất của công ty. | Mức lương trung bình (request_id.mid_salary_level) | [Code] |
| (ô 15,8) | - | `data._tools_.format_amount(data._object_.request_id.max_salary_level, data.company.currency_id)` | Cho biết mức lương tối đa theo cấp bậc. | Lấy từ trường max_salary_level của request_id và định dạng theo đơn vị tiền tệ của công ty. | Mức lương tối đa theo cấp bậc (request_id.max_salary_level) | [Code] |
| So sánh Lương mới/Khung lương Công ty | - | `data.salary_bracket.get('rate_min_company', 0.0)` | [?] | [?] | [?] | [?] |
| (ô 16,4) | - | `data.salary_bracket.get('rate_mid_company', 0.0)` | [?] | [?] | [?] | [?] |
| (ô 16,8) | - | `data.salary_bracket.get('rate_max_company', 0.0)` | [?] | [?] | [?] | [?] |
| So sánh Lương mới/Lương thực tế theo cấp bậc | - | `data.salary_bracket.get('rate_min_level', 0.0)` | [?] | [?] | [?] | [?] |
| (ô 17,4) | - | `data.salary_bracket.get('rate_mid_level', 0.0)` | Cho biết mức lương trung bình của bậc lương. | Lấy giá trị từ trường rate_mid_level trong dữ liệu salary_bracket. | Mức lương trung bình (salary_bracket.rate_mid_level) | [Code] |
| (ô 17,8) | - | `data.salary_bracket.get('rate_max_level', 0.0)` | Cho biết mức lương tối đa của bậc lương. | Lấy giá trị từ trường rate_max_level trong dữ liệu salary_bracket. | Mức lương tối đa (salary_bracket.rate_max_level) | [Code] |
| Áp dụng thời gian thử việc/Probation Applying | - | `data._object_.contract_type_probation_id and '' or ''` | Cho biết trạng thái áp dụng thời duyên thử việc. | Kiểm tra sự hiện diện của contract_type_probation_id. Nếu có giá trị thì hiển thị , ngược lại hiển thị . | Áp dụng thời gian thử việc (contract_type_probation_id) | [Code] |
| (ô 18,3) | - | `not data._object_.contract_type_probation_id and '' or ''` | Cho biết trạng thái không áp dụng thời gian thử việc. | Kiểm tra sự vắng mặt của contract_type_probation_id. Nếu không có giá trị thì hiển thị , ngược lại hiển thị . | (ô 18,3) | [Code] |
| Từ/from | - | `data._tools_.format_date(data.probation.get('start_date'), date_format='MM/yyyy')` | [?] | [?] | [?] | [?] |
| Đến/to | - | `data._tools_.format_date(data.probation.get('end_date'), date_format='MM/yyyy')` | Thời điểm kết thúc thời gian thử việc | Hệ thống lấy giá trị từ trường Ngày kết thúc thử việc và định dạng theo tháng/năm. | Ngày kết thúc thử việc (probation.end_date) | [Code] |
| Lương thử việc/Probation salary | - | `data._tools_.format_amount(data.probation.get('probation_salary', 0), data.company.currency_id)` | Số tiền lương thử việc của ứng viên. | Lấy giá trị từ trường Lương thử việc/Probation salary và định dạng theo đơn vị tiền tệ của công ty. | Lương thử việc/Probation salary (nhan) | [Code] |
| Trợ cấp nhà ở/House Allowance | - | `data._tools_.format_amount(data._object_._get_advatage_amount_by_contract_type('HTNO', 'probation', in_contract=True), d` | [?] | [?] | [?] | [?] |
| (ô 1,1) | - | `data._object_.comment_manager or ''` | Ý nghĩa của nội dung ghi chú của người quản lý | Lấy giá trị từ trường Ghi chú của người quản lý | Ghi chú của người quản lý (comment_manager) | [Code] |
| Trưởng Phòng QTNNL/HRM | - | `data._object_.emp_id.name and data._object_.emp_id.name.upper() or ''` | Tên nhân viên thuộc quản lý của Trưởng Phòng QTNNL/HRM. | Lấy giá trị từ trường Tên nhân viên (emp_id.name) nếu có, nếu không có thì trả về chuỗi trống. | Tên nhân viên (emp_id.name) | [Code] |
| (ô 3,2) | - | `data._object_.get_workflow_signing_data('TPB').get('status', '') or '' ; data._object_.get_workflow_signing_data('TPB').` | Trạng thái phê duyệt của phiếu thay đổi tình trạng nhân sự. | Lấy giá trị từ dữ liệu phê duyệt của loại phiếu TPB. | Trạng thái (status) | [?] |
| (ô 3,3) | - | `data._object_.get_workflow_signing_data('GDK_PTGDCN').get('status', '') or '' ; data._object_.get_workflow_signing_data(` | Trạng thái ký duyệt của phiếu thay đổi tình trạng nhân sự. | Lấy giá trị từ dữ liệu ký duyệt của loại phiếu GDK_PTGDCN. | Trạng thái ký duyệt (status) | [?] |
| (ô 3,4) | - | `data._object_.get_workflow_signing_data('PHCNS').get('status', '') or '' ; data._object_.get_workflow_signing_data('PHCN` | [?] | [?] | [?] | [?] |
| (ô 1,1) | - | `data.hr_department_legal_name or 'N/A'` | Tên phòng ban pháp lý | Lấy giá trị từ trường Tên phòng ban pháp lý (hr_department_legal_name). Nếu không có giá trị thì hiển thị N/A. | Tên phòng ban pháp lý (hr_department_legal_name) | [Code] |
| (ô 1,2) | - | `data.company.hr_department_id.sudo().manager_id.job_id.name or 'N/A'` | Tên chức danh của quản lý bộ phận | Lấy tên chức danh từ ID công việc của quản diện quản lý bộ phận. Nếu không có dữ liệu thì hiển thị N/A. | Tên chức danh (hr_department_id.manager_id.job_id.name) | [Code] |
| (ô 2,1) | - | `data._object_.comment_hr or ''` | Ý nghĩa của nội dung ghi chú về nhân sự | Lấy giá trị từ trường Ghi chú nhân sự (comment_hr). | Ghi chú nhân sự (comment_hr) | [Code] |
| (ô 2,2) | - | `data._object_.get_workflow_signing_data('GDKHCNS').get('status', '') or '' ; data._object_.get_workflow_signing_data('GD` | [?] | [?] | [?] | [?] |
| (ô 1,1) | - | `data._object_.comment_bom or ''` | Ý nghĩa của nội dung bình luận bổ sung | Lấy giá trị từ trường Bình luận bổ sung. | Bình luận bổ sung (comment_bom) | [Code] |
| (ô 1,2) | - | `data._object_.get_workflow_signing_data('TGD').get('status', '') or '' ; data._object_.get_workflow_signing_data('TGD').` | [?] | [?] | [?] | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Tên nhân viên | Mã nhân viên | Ngày ký hợp đồng đầu tiên của nhân viên | Trạng thái thay đổi nhân sự | Cho biết loại hình thay đổi tình trạng nhân sự là điều chỉnh lương. | Tên phòng ban | Tên chức vụ | Mã cấp bậc | Lương đề xuất |
|---|---|---|---|---|---|---|---|---|
| Nguyễn Văn A | NV001 | 01/01/2023 |  |  | Phòng Nhân sự | Chuyên viên | L01 | 10,000,000 |
| Trần Thị B | NV002 | 15/02/2023 |  |  | Phòng Kinh doanh | Nhân viên | L02 | 8,000,000 |
| Lê Văn C | NV003 | 10/03/2023 |  |  | Phòng Kỹ thuật | Kỹ thuật viên | L01 | 12,000,000 |

Phép tính kiểm tra:
10,000,000 + 8,000,000 = 18,000,000 (Số liệu minh họa)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột (ô 1,1) lấy từ đâu?
Lấy tên nhân viên từ trường tên của đối tượng nhân viên. Nguồn: Tên nhân viên (nhân). Xem mục 7.

#### Cột (ô 1,2) lấy từ đâu?
Lấy giá trị từ trường Mã nhân viên của đối tượng. Nguồn: Mã nhân viên. Xem mục 7.

#### Cột (ô 2,2) lấy từ đâu?
Lấy từ trường Ngày ký hợp đồng đầu tiên của nhân viên (emp_id.first_contract_date). Nguồn: Ngày ký hợp đồng đầu tiên của nhân viên. Xem mục 7.

#### Cột Tình trạng thay đổi/Status for this change lấy từ đâu?
Hệ thống kiểm tra điều kiện trạng thái thay đổi là promotion. Nếu thỏa mãn thì hiển thị giá trị , nếu không thì hiển thị giá trị . Nguồn: Trạng thái thay đổi/Status for this change (nhan). Xem mục 7.

#### Cột (ô 2,2) lấy từ đâu?
Hiển thị trạng thái chuyển đổi nếu điều kiện chuyển đổi được thỏa mãn, nếu không thì hiển thị trạng thái khác. Nguồn: Trạng thái thay đổi nhân sự. Xem mục 7.

#### Vì sao báo cáo không có bộ lọc?
Báo cáo in theo chứng từ đang chọn.

#### Vì sao báo cáo không có dòng tổng riêng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Nhân sự & Lương](../menus/nhan_su_luong.md)
