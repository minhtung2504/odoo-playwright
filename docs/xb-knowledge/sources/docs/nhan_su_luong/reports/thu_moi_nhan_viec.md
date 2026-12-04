---
title: Thư mời nhận việc
linh_vuc: Nhân sự & Lương
loai: bao_cao
bao_cao: -
report_id: cc1_hcm_recruitment:action_print_cc1_thu_moi_nhan_viec
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Thư mời nhận việc

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.
> Phiên bản: hệ thống đang cài 17.0.7.10.38, source đọc được 17.0.7.10.37; số liệu và cảnh báo có thể khác, cần đối chiếu source mới.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Thư mời nhận việc được sử dụng để gửi cho ứng viên sau khi trúng tuyển nhằm thông báo các điều khoản làm việc, quyền lợi và nghĩa vụ của nhân viên mới. Bộ phận Nhân sự sử dụng báo cáo này để chuẩn bị hồ sơ tuyển dụng. Dữ liệu được lấy từ hồ sơ ứng viên trong hệ thống.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu 007_CC1_THU_MOI_NHAN_VIEC.odt (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
- In từ mẫu Ứng viên
- Vòng lặp sinh dòng từ mỗi chứng từ được chọn ra 1 dòng
- Điều kiện `if` trong mẫu không có
- Dòng con không có điều kiện lọc (filtered)

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Thư mời nhận việc bao gồm các phần sau:

Phần đầu
Bao gồm các hàng tiêu đề cột và các ô gộp.

Phần thân
Phần này chứa các dòng nội dung được sinh ra từ vòng lặp. Thứ tự các dòng được sắp xếp theo thứ tự chứng từ được chọn. Báo cáo hiển thị các nhóm tiêu đề gộp và các dòng nội dung tương ứng bao gồm:
- Chức danh
- Phòng ban làm việc
- Báo cáo trực tiếp cho
- Thời gian thử việc
- Mức lương thử việc
- Trợ cấp nhà ở, Phụ cấp Công trường, Theo chính sách Công ty
- Mức lương chính thức
- Trợ cấp nhà ở, Trợ cấp đi cấp Công trường, Theo chính sách công ty
- Các khoản trợ cấp: Trợ cấp hồ sơ năng lực, Trợ cấp điện thoại, Theo chính sách công ty, Trợ cấp đi lại (nếu có), Theo chính sách công ty, Tiền ăn giữa ca, Theo chính sách công ty
- Hình thức trả lương
- Địa điểm làm việc
- Thời gian làm việc
- Nội dung công việc
- Lương tháng 13
- Thưởng theo thành tích
- Bảo hiểm sức khỏe/Bảo hiểm tai nạn
- Nghĩa vụ đối với BHXH, BHYT, BHTN
- Thuế Thu nhập cá nhân
- Phép năm
- Thuyên chuyển
- Giao ước về Bảo mật
- Xung đột về Quyền lợi
- Kiểm tra sức khỏe tuyển dụng và nhân thân
- Các thoả thuận khác

Phần cuối
Báo cáo không có dòng tổng.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Chức danh | - | `data._object_.job_id.name or ''` | [?] | [?] | [?] | [?] |
| (ô 1,4) | - | `data._object_.level_id.sudo().name or ''` | [?] | [?] | [?] | [?] |
| Phòng ban làm việc | - | `data._object_.department_id.name or ''` | [?] | [?] | [?] | [?] |
| Báo cáo trực tiếp cho | - | `data.management_info.get('job_title', '')` | [?] | [?] | [?] | [?] |
| Thời gian thử việc | - | `data.probation_info.get('number_of_days', '--') ; data.probation_info.get('start_date_formatted', '--/--/----') ; data.p` | [?] | [?] | [?] | [?] |
| Mức lương thử việc | - | `data.probation_info.get('probation_salary_formatted', '0,00')[:-3]` | [?] | [?] | [?] | [?] |
| Trợ cấp nhà ở | - | `data._tools_.formatLang(data._object_._get_advatage_amount_by_contract_type('HTNO', 'probation'))[:-3]` | [?] | [?] | [?] | [?] |
| Mức lương chính thức | - | `data.probation_info.get('official_salary_formatted', '0,00')[:-3]` | [?] | [?] | [?] | [?] |
| Trợ cấp nhà ở | - | `data._tools_.formatLang(data._object_._get_advatage_amount_by_contract_type('HTNO'))[:-3]` | [?] | [?] | [?] | [?] |
| Trợ cấp hồ sơ năng lực | - | `data._tools_.formatLang(data._object_._get_advatage_amount_by_contract_type('HSNL'))[:-3]` | [?] | [?] | [?] | [?] |
| Địa điểm làm việc | - | `data._object_.work_location_id.sudo().name or ''` | [?] | [?] | [?] | [?] |
| Thưởng theo thành tích | - | `data._object_.get_applicant_gender()` | [?] | [?] | [?] | [?] |
| Nghĩa vụ đối với BHXH, BHYT, BHTN | - | `data._object_.get_applicant_gender()` | [?] | [?] | [?] | [?] |
| Thuế Thu nhập cá nhân | - | `data._object_.get_applicant_gender()` | [?] | [?] | [?] | [?] |
| Thuyên chuyển | - | `data._object_.get_applicant_gender() ; data.company_contact.short_code or 'Công ty'` | [?] | [?] | [?] | [?] |
| Giao ước về Bảo mật | - | `data._object_.get_applicant_gender()` | [?] | [?] | [?] | [?] |
| Xung đột về Quyền lợi | - | `data._object_.get_applicant_gender() ; data.company.name or 'N/A' ; data._object_.get_applicant_gender() ; data.hr_depar` | [?] | [?] | [?] | [?] |
| Kiểm tra sức khỏe tuyển dụng và nhân thân | - | `data._object_.get_applicant_gender() ; data._object_.get_applicant_gender() ; data._object_.get_applicant_gender() ; dat` | [?] | [?] | [?] | [?] |
| Các thoả thuận khác | - | `data._object_.get_applicant_gender() ; data._object_.get_applicant_gender()` | [?] | [?] | [?] | [?] |
| (ô 2,1) | - | `data.company.hr_department_id.sudo().manager_id.name or '…………………………………………..' ; data.company.hr_department_id.sudo().mana` | [?] | [?] | [?] | [?] |
| Thư riêng tư, yêu cầu bảo mật thông tin | - | `data._object_.get_applicant_gender() ; data._object_.partner_name or 'Ứng viên'` | [?] | [?] | [?] | [?] |
| THƯ MỜI NHẬN VIỆC | - | `data._object_.get_applicant_gender() ; data._object_.partner_name or 'Ứng viên'` | Hiển thị giới tính và tên ứng viên. | Kết hợp giới tính của ứng viên và tên đối tác từ đối tượng ứng viên. | Giới tính ứng viên (get_applicant_gender) và tên đối tác (partner_name) | [?] |
| (ô 5,0) | - | `data._object_.get_applicant_gender() ; data._object_.job_id.name or 'N/A' ; data.company.name or 'N/A' ; data._object_.g` | [?] | [?] | [?] | [?] |
| (ô 6,0) | - | `data._object_.get_applicant_gender() ; data.company_contact.short_code or 'Công ty' ; data._object_.get_applicant_gender` | [?] | [?] | [?] | [?] |
| (ô 7,0) | - | `data.hr_department_legal_name` | [?] | [?] | [?] | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Chức danh | (ô 1,4) | Phòng ban làm việc | Báo cáo trực tiếp cho | Thời gian thử việc | Mức lương thử việc | Trợ cấp nhà ở | Mức lương chính thức | Trợ cấp nhà ở | Trợ cấp hồ sơ năng lực | Địa điểm làm việc | Thưởng theo thành tích | Nghĩa vụ đối với BHXH, BHYT, BHTN | Thuế Thu nhập cá nhân | Thuyên chuyển | Giao ước về Bảo mật | Xung đột về Quyền lợi | Kiểm tra sức khỏe tuyển dụng và nhân thân | Các thoả thuận khác | (ô 2,1) | Thư riêng tư, yêu cầu bảo mật thông tin | THƯ MỜI NHẬN VIỆC | (ô 5,0) | (ô 6,0) | (ô 7,0) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Nhân viên | Quản lý | Phòng Nhân sự | Trưởng phòng | 2 tháng | 10,000,000 | 1,000,000 | 15,000,000 | 1,000,000 | 500,000 | Văn phòng | 2,000,000 | 1,000,000 | 500,000 | Công ty A | Bảo mật | Không | Đã hoàn thành | Đã ký | Nguyễn Văn A | Ứng viên B | Nam | Nhân viên | Công ty | Luật |
| 10,000,000 + 500,000 = 10,500,000 |

> **Lưu ý:** Các giá trị trong bảng trên là số liệu minh họa.

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột THƯ MỜI NHẬN VIỆC lấy từ đâu?
Kết hợp giới tính của ứng viên và tên đối tác từ đối tượng ứng viên. Nguồn: Giới tính ứng viên và tên đối tác. Xem mục 7.

#### Vì sao báo cáo không có bộ lọc?
Báo cáo in theo chứng từ đang chọn.

#### Vì sao báo cáo không có dòng tổng riêng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Nhân sự & Lương](../menus/nhan_su_luong.md)
