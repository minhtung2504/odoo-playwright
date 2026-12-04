---
title: Phiếu duyệt lương
linh_vuc: Nhân sự & Lương
loai: bao_cao
bao_cao: -
report_id: cc1_hcm_recruitment:action_print_phieu_duyet_luong
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Phiếu duyệt lương

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.
> Phiên bản: hệ thống đang cài 17.0.7.10.38, source đọc được 17.0.7.10.37; số liệu và cảnh báo có thể khác, cần đối chiếu source mới.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Phiếu duyệt lương được sử dụng để phê duyệt các thông tin liên quan đến việc tuyển dụng và đề xuất lương cho ứng viên. Bộ phận Nhân sự sử dụng báo cáo này để quản lý quy trình phê duyệt nội bộ. Dữ liệu của báo cáo được lấy từ chứng từ Ứng viên.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu CC1_PHIEU_DUYET_LUONG.odt (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
*   Báo cáo được in từ chứng từ Ứng viên.
*   Mỗi chứng từ được chọn sẽ sinh ra các dòng dữ liệu tương ứng với các thông tin về vị trí dự tuyển, bộ phận, ngày phỏng vấn, tên người phỏng vấn và chức vụ.
*   Hệ thống ẩn hoặc hiển thị các dòng dựa trên điều kiện loại hợp đồng lao động và sự tồn tại của lý do đề xuất lương lại.
*   Các dòng con được lọc dựa trên điều kiện có loại hợp đồng và giá trị thời hạn hợp đồng lớn hơn 0.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Phần đầu
Báo cáo bao gồm tiêu đề và các hàng tiêu đề cột. Các thông tin hiển thị bao gồm:
*   PHIẾU DUYỆT TUYỂN DỤNG
*   Số hiệu
*   Ngày hiệu lực
*   Lần ban hành: 01
*   Trang: 1/1
*   Tên ứng viên
*   Vị trí dự tuyển
*   Bộ phận
*   Ngày phỏng vấn
*   Tên người phỏng vấn
*   Chức vụ
*   Loại Hợp đồng Lao động
*   Phúc lợi khác: Theo chính sách công ty
*   Tổng Giám Đốc
*   Chủ Tịch

Phần thân
Phần thân báo cáo hiển thị dữ liệu dựa trên danh sách các ứng viên được chọn. Thứ tự hiển thị tuân theo thứ tự của chứng từ được chọn. Các nhóm thông tin bao gồm:
*   Thông tin ứng viên: Bao gồm Tên ứng viên, Vị trí dự tuyển, Bộ phận, Ngày phỏng vấn, Tên người phỏng vấn và Chức vụ.
*   Thông tin hợp đồng: Bao gồm Loại Hợp đồng Lao động (HĐLĐ Không xác định thời hạn, HĐLĐ Xác định thời hạn), Phúc lợi khác và các thông tin liên quan đến thời hạn hợp đồng.
*   Thông tin lương và phê duyệt: Bao gồm các thông tin về lương đề xuất, lý do đề xuất lại lương và các dữ liệu liên quan đến quy trình phê duyệt.
*   Thông tin phê duyệt: Bao gồm các trạng thái và thông tin người phê duyệt cho các bước: PHCNS, GDKHCNS, TGD, CT.

Phần cuối
Báo cáo không có dòng tổng.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Tên ứng viên | - | `data._object_.partner_name or ''` | [?] | [?] | [?] | [?] |
| Vị trí dự tuyển | - | `data._object_.job_id.name or ''` | [?] | [?] | [?] | [?] |
| Bộ phận | - | `data._object_.department_id.name or ''` | [?] | [?] | [?] | [?] |
| Ngày phỏng vấn | - | `data._tools_.format_date(data._object_.interview_round_2)` | [?] | [?] | [?] | [?] |
| Tên người phỏng vấn | - | `data._object_.user_id.employee_id.name or ''` | Cho biết tên người thực hiện phỏng vấn. | Lấy từ trường tên nhân viên (employee_id.name). | Tên người phỏng vấn (user_id.employee_id.name) | [Code] |
| Chức vụ | - | `data._object_.user_id.employee_id.job_id.name or ''` | Cho biết chức vụ của người phỏng vấn. | Lấy từ trường tên chức vụ (job_id.name). | Chức vụ (user_id.employee_id.job_id.name) | [Code] |
| (ô 1,1) | - | `data.hr_department_legal_name or 'N/A'` | Cho biết tên bộ phận pháp lý. | Lấy từ trường tên bộ phận pháp lý (hr_department_legal_name). | Tên bộ phận pháp lý (hr_department_legal_name) | [Code] |
| (ô 2,1) | - | `data._object_.job_id.name or ''` | Cho biết tên vị trí dự tuyển. | Lấy từ trường tên vị trí (job_id.name). | Vị trí dự tuyển (job_id.name) | [Code] |
| (ô 2,4) | - | `data._object_.level_id.name or ''` | [?] | [?] | [?] | [?] |
| (ô 3,1) | - | `data._tools_.format_date(data._object_.date_receive_job or '')` | [?] | [?] | [?] | [?] |
| (ô 3,4) | - | `data._object_._get_applicant_probation_info().get('number_of_days', 0)` | [?] | [?] | [?] | [?] |
| Loại Hợp đồng Lao động | - | `data._object_.contract_type_id.value_duration ; data._object_.contract_type_id.contract_duration_unit == 'months' and 't` | [?] | [?] | [?] | [?] |
| /if | - | `data._tools_.formatLang(sum([data._object_.salary_proposed, data._object_._get_advatage_amount_by_contract_type('HTNO')]` | [?] | [?] | [?] | [?] |
| if="data._object_.reason_propose_salary_again" | - | `data._object_.reason_propose_salary_again or ''` | [?] | [?] | [?] | [?] |
| /if | - | `data.hr_department_legal_name or 'N/A'` | [?] | [?] | [?] | [?] |
| (ô 1,2) | - | `data.company.hr_department_id.sudo().manager_id.job_id.name or 'N/A'` | [?] | [?] | [?] | [?] |
| Chủ Tịch | - | `data._object_.get_workflow_signing_data('PHCNS').get('status', '') or '' ; data._object_.get_workflow_signing_data('PHCN` | [?] | [?] | [?] | [?] |
| (ô 2,2) | - | `data._object_.get_workflow_signing_data('GDKHCNS').get('status', '') or '' ; data._object_.get_workflow_signing_data('GD` | [?] | [?] | [?] | [?] |
| (ô 2,3) | - | `data._object_.get_workflow_signing_data('TGD').get('status', '') or '' ; data._object_.get_workflow_signing_data('TGD').` | [?] | [?] | [?] | [?] |
| (ô 2,4) | - | `data._object_.get_workflow_signing_data('CT').get('status', '') or '' ; data._object_.get_workflow_signing_data('CT').ge` | [?] | [?] | [?] | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Hệ thống hiển thị thông tin chi tiết về việc duyệt lương của ứng viên. Người dùng có thể xem các thông tin về vị trí dự tuyển, bộ phận, ngày phỏng vấn và thông tin người phỏng vấn.

#### Xuất Excel
Khi xuất file Excel, hệ thống trích xuất các cột dữ liệu tương ứng với các trường thông tin trên phiếu duyệt lương.

#### In PDF
Khi in file PDF, hệ thống trình bày các thông tin theo mẫu phiếu duyệt lương, bao gồm các thông tin về vị trí dự tuyển, bộ phận và các trạng thái phê duyệt của các cấp quản lý.

#### Bảng cột


#### Ví dụ
Ví dụ số liệu minh họa cho các trường thông tin trên phiếu duyệt lương.

| Tên ứng viên | Vị trí dự tuyển | Bộ phận | Ngày phỏng vấn | Tên người phỏng vấn | Chức vụ |
|---|---|---|---|---|---|
| Nguyễn Văn A | Nhân viên kinh doanh | Phòng Kinh doanh | 01/01/2024 | Trần Thị B | Trưởng phòng |

Kiểm tra:
Tên người phỏng vấn (Trần Thị B) + Chức vụ (Trưởng phòng) = Tên người phỏng vấn và Chức vụ.

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột Tên người phỏng vấn lấy từ đâu?
Lấy từ trường tên nhân viên (employee_id.name). Nguồn: Tên người phỏng vấn. Xem mục 7.

#### Cột Chức vụ lấy từ đâu?
Lấy từ trường tên chức vụ (job_id.name). Nguồn: Chức vụ. Xem mục 7.

#### Cột (ô 1,1) lấy từ đâu?
Lấy từ trường tên bộ phận pháp lý (hr_department_legal_name). Nguồn: Tên bộ phận pháp lý. Xem mục 7.

#### Cột (ô 2,1) lấy từ đâu?
Lấy từ trường tên vị trí (job_id.name). Nguồn: Vị trí dự tuyển. Xem mục 7.

#### Vì sao báo cáo không có bộ lọc?
Báo cáo in theo chứng từ đang chọn.

#### Vì sao báo cáo không có dòng tổng riêng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Nhân sự & Lương](../menus/nhan_su_luong.md)
