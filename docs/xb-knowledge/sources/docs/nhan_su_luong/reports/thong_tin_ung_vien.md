---
title: Thông tin ứng viên
linh_vuc: Nhân sự & Lương
loai: bao_cao
bao_cao: -
report_id: cc1_hcm_recruitment:action_print_thong_tin_ung_vien
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Thông tin ứng viên

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.
> Phiên bản: hệ thống đang cài 17.0.7.10.38, source đọc được 17.0.7.10.37; số liệu và cảnh báo có thể khác, cần đối chiếu source mới.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Thông tin ứng viên được sử dụng để tổng hợp và trình bày chi tiết hồ sơ năng lực của ứng viên trong quá trình tuyển dụng. Bộ phận Nhân sự sử dụng báo cáo này để đánh giá năng lực chuyên môn, kinh nghiệm làm việc và các chứng chỉ liên quan của ứng viên. Dữ liệu báo cáo được trích xuất từ hồ sơ ứng viên.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu 003_CC1_THONG_TIN_UNG_VIEN.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Báo cáo này được in từ mẫu ứng viên.

*   Mỗi ứng viên được chọn sẽ sinh ra các dòng dữ liệu dựa trên các vòng lặp thông tin liên hệ, quá trình đào tạo, chứng chỉ, kỹ năng, kinh nghiệm và dự án.
*   Mẫu in có các điều kiện ẩn/hiện hoặc lọc dữ liệu cho các dòng con như:
    *   Lọc các thông tin liên hệ có đánh dấu là liên hệ khẩn cấp (`is_emergency_contact`).
    *   Lọc các thông tin liên hệ có đánh dấu đã từng làm việc tại công ty (`worked_cc1`).
*   Các dòng con được lọc theo điều kiện cụ thể trong từng vòng lặp tương ứng (ví dụ: lọc theo loại quan hệ, loại dự án, hoặc các kỹ năng cụ thể).

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bao gồm các hàng tiêu đề và các ô gộp thông tin cơ bản của ứng viên.

#### Phần thân
Phần thân báo cáo hiển thị các nhóm thông tin sau:
- Thông tin liên hệ khẩn cấp: Hiển thị danh sách các liên hệ khẩn cấp.
- Thông tin người thân: Hiển thị danh sách người thân của ứng viên.
- Quá trình đào tạo: Hiển thị danh sách các trường đào tạo.
- Chứng chỉ: Hiển thị danh sách các chứng chỉ/tín chỉ.
- Kỹ năng máy tính: Hiển thị các kỹ năng về máy tính.
- Ngoại ngữ: Hiển thị trình độ các ngôn ngữ.
- Người thân làm việc tại CC1: Hiển thị danh sách người thân đang làm việc tại CC1.
- Kinh nghiệm làm việc: Hiển thị danh sách các công ty và vị trí đã làm việc.
- Dự án: Hiển thị danh sách các dự án đã tham gia.
- Người tham chiếu: Hiển thị danh sách người tham chiếu.

Các dòng trong báo cáo được sắp xếp theo thứ tự chứng từ được chọn.

#### Phần cuối
Báo cáo không có dòng tổng.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| 1. Vietcombank: / 2. Viettinbank: | - | `str(i)` | Số thứ tự của người liên hệ khẩn cấp. | Lấy giá trị từ biến đếm trong vòng lặp. | Số thứ tự (str(i)) | [Code] |
| 2. Viettinbank: (đoán: ô gộp) | - | `relative.contact_name or ''` | Họ và tên người liên hệ khẩn cấp. | Lấy giá trị từ trường tên liên hệ (relative.contact_name). | Họ và tên (relative.contact_name) | [Code] |
| 2. Viettinbank: (đoán: ô gộp) | - | `relative.relative_mobile or ''` | Số điện thoại của người liên hệ khẩn cấp. | Lấy giá trị từ trường số điện thoại (relative.relative_mobile). | Số điện thoại (relative.relative_mobile) | [Code] |
| 4. SHB: (đoán: ô gộp) | - | `relative.type and dict(relative._fields['type']._description_selection(data._object_.env)).get(relative.type) or ''` | Loại quan hệ của người liên hệ khẩn cấp. | Lấy giá trị từ trường loại quan hệ (relative.type) và chuyển đổi thành nhãn hiển thị. | Loại quan hệ (relative.type) | [Code] |
| Họ và tên | - | `relative.contact_name or ''` | Cho biết tên của người thân. | Lấy từ trường contact_name của đối tượng relative. | Họ và tên (relative.contact_name) | [Code] |
| Ngày tháng năm sinh | - | `relative.relative_birthday and data._tools_.format_date(relative.relative_birthday) or ''` | Cho biết ngày sinh của người thân. | Lấy từ trường relative_birthday của đối tượng relative và định dạng ngày tháng. | Ngày tháng năm sinh (relative.relative_birthday) | [Code] |
| Quan hệ | - | `relative.type and dict(relative._fields['type']._description_selection(data._object_.env)).get(relative.type) or ''` | Cho biết loại quan hệ với người thân. | Lấy từ trường type của đối tượng relative và lấy mô tả của lựa chọn. | Quan hệ (relative.type) | [Code] |
| Nghề nghiệp | - | `relative.relative_function or ''` | Cho biết nghề nghiệp của người thân. | Lấy từ trường relative_function của đối tượng relative. | Nghề nghiệp (relative.relative_function) | [Code] |
| Địa chỉ thường trú | - | `relative.contact_address_text or ''` | Cho biết địa chỉ thường trú của người thân. | Lấy từ trường contact_address_text của đối tượng liên quan. | Địa chỉ thường trú (relative.contact_address_text) | [Code] |
| Tên trường đào tạo | - | `education.name or ''` | Cho biết tên trường đào tạo của ứng viên. | Lấy từ trường name của đối tượng giáo dục. | Tên trường đào tạo (education.name) | [Code] |
| Thời gian / Từ(tháng, năm) | - | `data._tools_.format_date(education.date_start or '')` | Cho biết thời gian bắt đầu đào tạo. | Lấy từ trường date_start của đối tượng giáo dục và định dạng ngày tháng. | Thời gian / Từ(tháng, năm) (education.date_start) | [Code] |
| Thời gian / Đến(tháng, năm) | - | `data._tools_.format_date(education.date_end or '')` | Cho biết thời gian kết thúc đào tạo. | Lấy từ trường date_end của đối tượng giáo dục và định dạng ngày tháng. | Thời gian / Đến(tháng, năm) (education.date_end) | [Code] |
| Chuyên ngành đào tạo | - | `education.major_id and education.major_id.name or ''` | Cho biết chuyên ngành đào tạo của ứng viên. | Lấy từ trường Chuyên ngành đào tạo (education.major_id) nếu có. | Chuyên ngành đào tạo (education.major__id) | [Code] |
| Loại Bằng cấp(chính quy,nghề,.) | - | `education.degree_id and education.degree_id.name or ''` | Cho biết loại bằng cấp của ứng viên. | Lấy từ trường Loại Bằng cấp(chính quy,nghề,.) (education.degree_id) nếu có. | Loại Bằng cấp(chính quy,nghề,.) (education.degree_id) | [Code] |
| Tên Chứng chỉ/Tín chỉ(Lĩnh vực hành nghề) | - | `certificate.name or ''` | Cho biết tên chứng chỉ hoặc tín chỉ của ứng viên. | Lấy từ trường Tên Chứng chỉ/Tín chỉ(Lĩnh vực hành nghề) (certificate.name) nếu có. | Tên Chứng chỉ/Tín chỉ(Lĩnh vực hành nghề) (certificate.name) | [Code] |
| Thời hạn / Từ(tháng, năm) | - | `data._tools_.format_date(certificate.date_start or '')` | Cho biết thời hạn bắt đầu của chứng chỉ. | Định dạng ngày từ trường Thời hạn / Từ(tháng, năm) (certificate.date_start) nếu có. | Thời hạn / Từ(tháng, năm) (certificate.date_start) | [Code] |
| Thời hạn / Đến(tháng, năm) | - | `data._tools_.format_date(certificate.date_end or '')` | Cho biết thời hạn đến của chứng chỉ. | Lấy giá trị từ trường date_end của chứng chỉ và định dạng ngày tháng. | Thời hạn / Đến(tháng, năm) (certificate.date_end) | [Code] |
| Đơn vị cấp | - | `certificate.university_id and certificate.university_id.name or ''` | Cho biết đơn vị cấp chứng chỉ. | Lấy tên của đơn vị cấp chứng chỉ từ trường university_id. | Đơn vị cấp (certificate.university_id) | [Code] |
| Hạng | - | `certificate.ranking or ''` | Cho biết hạng của chứng chỉ. | Lấy giá trị từ trường ranking của chứng chỉ. | Hạng (certificate.ranking) | [Code] |
| Vi tính | - | `skill.skill_id and skill.skill_id.name or ''` | Cho biết kỹ năng vi tính. | Lấy tên của kỹ năng vi tính từ trường skill_id của kỹ năng. | Vi tính (skill.skill_id) | [Code] |
| Tên các ứng dụng | - | `skill.notes or ''` | Cho biết tên các ứng dụng. | Lấy từ trường skill.notes. | Tên các ứng dụng (skill.notes) | [Code] |
| Bằng cấp | - | `skill.degree or ''` | Thể hiện trình độ học vấn của ứng viên. | Lấy giá trị từ trường Bằng cấp. | Bằng cấp (Bằng cấp) | [Code] |
| Ngoại ngữ | - | `skill.skill_id and skill.skill_id.name or ''` | Tên của kỹ năng ngoại ngữ | Lấy từ trường tên của kỹ năng được liên kết với ứng viên. | Tên của kỹ năng ngoại ứng viên (skill_id) | [Code] |
| Nghe | - | `skill.languages_listen or ''` | [?] | Lấy từ trường skill.languages_listen. | Nghe (skill.languages_listen) | [Code] |
| Nói | - | `skill.languages_speak or ''` | Cho biết kỹ năng nói của ứng viên. | Lấy giá trị từ trường kỹ năng ngôn ngữ. | Kỹ năng nói (skill.languages_speak) | [Code] |
| Đọc | - | `skill.languages_read or ''` | Cho biết kỹ năng đọc của ứng viên. | Lấy giá trị từ trường kỹ năng ngôn ngữ. | Kỹ năng đọc (skill.languages_read) | [Code] |
| Viết | - | `skill.languages_write or ''` | Cho biết kỹ năng viết của ứng viên. | Lấy giá trị từ trường kỹ năng ngôn ngữ. | Kỹ năng viết (skill.languages_write) | [Code] |
| Bằng cấp | - | `skill.degree or ''` | Cho biết bằng cấp của ứng viên trong phần kỹ năng máy tính. | Lấy giá trị từ trường bằng cấp trong kỹ năng máy tính. | Bằng cấp (skill.degree) | [Code] |
| Họ và tên | - | `relative.contact_name or ''` | Cho biết họ và tên của người thân. | Lấy từ trường contact_name của đối tượng relative. | Họ và tên (relative.contact_name) | [Code] |
| Chức vụ | - | `relative.relative_function or ''` | Cho biết chức vụ của người thân. | Lấy từ trường relative_function của đối tượng relative. | Chức vụ (relative.relative_function) | [Code] |
| Quan hệ | - | `relative.type and dict(relative._fields['type']._description_selection(data._object_.env)).get(relative.type) or ''` | Cho biết mối quan hệ với ứng viên. | Lấy từ trường type của đối tượng relative và chuyển đổi thành nhãn hiển thị. | Quan hệ (relative.type) | [Code] |
| Tên công ty | - | `experience.name or ''` | Cho biết tên công ty nơi ứng viên từng làm việc. | Lấy từ trường name của đối tượng experience. | Tên công ty (experience.name) | [Code] |
| Thời gian làm việc / Từ(tháng, năm) | - | `data._tools_.format_date(experience.date_start or '')` | Cho biết thời điểm bắt đầu làm việc tại công ty. | Lấy giá trị từ trường ngày bắt đầu làm việc (experience.date_start) và định dạng theo tháng, năm. | Thời gian làm việc / Từ(tháng, năm) (experience.date_start) | [Code] |
| Thời gian làm việc / Đến(tháng, năm) | - | `data._tools_.format_date(experience.date_end or '')` | Cho biết thời điểm kết thúc làm việc tại công ty. | Lấy giá trị từ trường ngày kết thúc làm việc (experience.date_end) và định dạng theo tháng, năm. | Thời gian làm việc / Đến(tháng, năm) (experience.date_end) | [Code] |
| Vị trí đảm nhận cuối cùng tại Công ty | - | `experience.position or ''` | Cho biết vị trí công việc cuối cùng tại công ty. | Lấy giá trị từ trường vị trí (experience.position) | Vị trí đảm nhận cuối cùng tại Công ty (experience.position) | [Code] |
| Lý do nghỉ việc | - | `experience.reason_leaving or ''` | Cho biết lý do nghỉ việc tại công ty. | Lấy giá trị từ trường lý do nghỉ việc (experience.reason_leaving) | Lý do nghỉ việc (experience.reason_leaving) | [Code] |
| Tên dự án | - | `project.name or ''` | Cho biết tên của dự án. | Lấy từ trường Tên dự án (project.name). | Tên dự án (project.name) | [Code] |
| Vị trí đảm nhận | - | `project.position or ''` | Cho biết vị trí đảm nhận của dự án. | Lấy từ trường Vị trí đảm nhận (project.position). | Vị trí đảm nhận (project.position) | [Code] |
| Thời gian làm việc / Từ(tháng, năm) | - | `data._tools_.format_date(project.date_start or '')` | Cho biết thời gian bắt đầu làm việc của dự án. | Định dạng ngày tháng từ trường Thời gian làm việc / Từ(tháng, năm) (project.date_start). | Thời gian làm việc / Từ(tháng, năm) (project.date_start) | [Code] |
| Thời gian làm việc / Đến(tháng, năm) | - | `data._tools_.format_date(project.date_end or '')` | Cho biết thời gian kết thúc làm việc của dự án. | Định dạng ngày tháng từ trường Thời gian làm việc / Đến(tháng, năm) (project.date_end). | Thời gian làm việc / Đến(tháng, năm) (project.date_end) | [Code] |
| Lĩnh vực (DD, CN, GT, HTKT) | - | `project.project_type or ''` | Cho biết lĩnh vực của dự án. | Lấy từ trường project_type của đối tượng dự án. | Lĩnh vực (DD, CN, GT, HTKT) (project.project_type) | [Code] |
| Quy mô và Giá trị dự án | - | `project.project_scale or ''` | Cho biết quy mô và giá trị của dự án. | Lấy từ trường project_scale của đối tượng dự án. | Quy mô và Giá trị dự án (project.project_scale) | [Code] |
| Hạng mục công trình (cấp 1,2,…) | - | `project.project_category_level or ''` | Cho biết hạng mục công trình của dự án. | Lấy từ trường project_category_level của đối tượng dự án. | Hạng mục công trình (cấp 1,2,…) (project.project_category_level) | [Code] |
| Loại dự án(Đầu tư công, Tư nhân, FDI, …) | - | `project.project_funding_type or ''` | Cho biết loại dự án. | Lấy từ trường project_funding_type của đối tượng dự án. | Loại dự án(Đầu tư công, Tư nhân, FDI, …) (project.project_funding_type) | [Code] |
| Người liên hệ | - | `reference.partner_name or ''` | Cho biết người liên hệ của ứng viên. | Lấy từ trường partner_name của đối tượng reference. | Người liên hệ (reference.partner_name) | [Code] |
| Chức vụ | - | `reference.function or ''` | Cho biết chức vụ của người liên hệ. | Lấy từ trường function của đối tượng reference. | Chức vụ (reference.function) | [Code] |
| Quan hệ | - | `reference.relation or ''` | Cho biết quan hệ của người liên hệ. | Lấy từ trường relation của đối tượng reference. | Quan hệ (reference.relation) | [Code] |
| Công ty | - | `reference.company_name or ''` | Cho biết công ty của người liên hệ. | Lấy từ trường company_name của đối tượng reference. | Công ty (reference.company_name) | [Code] |
| Điện thoại | - | `reference.mobile or ''` | Số điện thoại liên hệ của người tham chiếu. | Lấy từ trường mobile của đối tượng reference. | Số điện thoại (reference.mobile) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Báo cáo này được sử dụng để in thông tin chi tiết về ứng viên, bao gồm các thông tin cá nhân, quá trình đào tạo, chứng chỉ, kỹ năng và kinh nghiệm làm việc.

#### Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

#### Bảng cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
|---|---|---|---|---|---|
| **Vị trí tuyển dụng** | `Job` | `job_id` | Tên vị trí ứng tuyển | Lấy từ trường Vị trí tuyển dụng (`job_id`) | Chuẩn Odoo |
| **Mức lương mong muốn** | `Salary Acceptable` | `salary_acceptable_expected` | Mức lương ứng viên chấp nhận được | Lấy từ trường Mức lương mong muốn (`salary_acceptable_expected`) | Tùy chỉnh Xboss |
| **Mức lương kỳ vọng** | `Salary Expected` | `salary_expected` | Mức lương ứng viên kỳ vọng | Lấy từ trường Mức lương kỳ vọng (`salary_expected`) | Tùy chỉnh Xboss |
| **Tên đối tác** | `Partner Name` | `partner_name` | Tên ứng viên | Lấy từ trường Tên đối tác (`partner_name`) | Chuẩn Odoo |
| **Giới tính** | `Gender` | `gender` | Giới tính của ứng viên | Lấy từ trường Giới tính (`gender`) | Chuẩn Odoo |
| **Ngày sinh** | `Birth Date` | `birth_date` | Ngày sinh của ứng viên | Lấy từ trường Ngày sinh (`birth_date`) | Chuẩn Odoo |
| **Nơi sinh** | `Place of Birth` | `place_of_birth` | Nơi sinh của ứng viên | Lấy từ trường Nơi sinh (`place_of_birth`) | Chuẩn Odoo |
| **Số CMND/CCCD** | `Identity Card` | `identity_card` | Số CMND/CCCD của ứng viên | Lấy từ trường Số CMND/CCCD (`identity_card`) | Chuẩn Odoo |
| **Ngày cấp CMND/CCCD** | `Identity Card Date` | `identity_card_date` | Ngày cấp CMND/CCCD | Lấy từ trường Ngày cấp CMND/CCCD (`identity_card_date`) | Chuẩn Odoo |
| **Nơi cấp CMND/CCCD** | `Identity Card Place` | `identity_card_place` | Nơi cấp CMND/CCCD | Lấy từ trường Nơi cấp CMND/CCCD (`identity_card_place`) | Chuẩn Odoo |
| **Số định danh** | `Identification ID` | `identification_id` | Số định danh cá nhân | Lấy từ trường Số định danh (`identification_id`) | Chuẩn Odoo |
| **Ngày cấp định danh** | `Identification Date` | `identification_date` | Ngày cấp định danh | Lấy từ trường Ngày cấp định danh (`identification_date`) | Chuẩn Odoo |
| **Ngày hết hạn định danh** | `Identification Expire Date` | `identification_expire_date` | Ngày hết hạn định danh | Lấy từ trường Ngày hết hạn định danh (`identification_expire_date`) | Chuẩn Odoo |
| **Nơi cấp định danh** | `Identification Place` | `identification_place` | Nơi cấp định danh | Lấy từ trường Nơi cấp định danh (`identification_place`) | Chuẩn Odoo |
| **Tình trạng hôn nhân** | `Marital` | `marital` | Tình trạng hôn nhân | Lấy từ trường Tình trạng hôn nhân (`marital`) | Chuẩn Odoo |
| **Số SIN** | `SIN ID` | `sinid` | Số SIN | Lấy từ trường Số SIN (`sinid`) | Chuẩn Odoo |
| **Mã bệnh viện** | `Hospital ID` | `hospital_id` | Mã bệnh viện | Lấy từ trường Mã bệnh viện (`hospital_id`) | Chuẩn Odoo |
| **Cân nặng** | `Weight` | `weight` | Cân nặng của ứng viên | Lấy từ trường Cân nặng (`weight`) | Chuẩn Odoo |
| **Chiều cao** | `Height` | `height` | Chiều cao của ứng viên | Lấy từ trường Chiều cao (`height`) | Chuẩn Odoo |
| **Thuế thu nhập** | `Emp Tax` | `emp_tax` | Thuế thu nhập của ứng viên | Lấy từ trường Thuế thu nhập (`emp_tax`) | Chuẩn Odoo |
| **Quốc gia** | `Country` | `country_id` | Quốc gia của ứng viên | Lấy từ trường Quốc gia (`country_id`) | Chuẩn Odoo |

#### So sánh các cách xuất
- Xem trực tiếp trên màn hình: Hiển thị các thông tin cơ bản của ứng viên dựa trên các trường đã cấu hình.
- In PDF: Hiển thị đầy đủ các thông tin cá nhân, quá trình đào tạo, chứng chỉ, kỹ năng và kinh nghiệm làm việc theo mẫu in đã định nghĩa.
- Xuất Excel: Hiển thị dữ liệu tương tự như bản in PDF nhưng định dạng theo các ô của bảng tính.

> **Lưu ý:** Các trường như Mức lương mong muốn và Mức lương kỳ vọng được định dạng bỏ đi 3 ký tự cuối bằng cách sử dụng hàm xử lý chuỗi.

## 9. Ví dụ
Báo cáo Thông tin ứng viên cung cấp chi tiết về thông tin liên hệ khẩn cấp, thông tin người thân và quá trình đào tạo, chứng chỉ của ứng viên.



#### Ví dụ số liệu minh họa
| 1. Vietcombank: / 2. Viettinbank: | 2. Viettinbank: (đoán: ô gộp) | 2. Viettinbank: (đoán: ô gộp) | 4. SHB: (đoán: ô gộp) | Họ và tên | Ngày tháng năm sinh | Quan hệ | Nghề nghiệp | Địa chỉ thường trú | Tên trường đào tạo | Thời gian / Từ(tháng, năm) | Thời gian / Đến(tháng, năm) | Chuyên ngành đào tạo | Loại Bằng cấp(chính quy,nghề,.) | Tên Chứng chỉ/Tín chỉ(Lĩnh vực hành nghề) | Thời hạn / Từ(tháng, năm) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Nguyễn Văn A | 0901234567 | Anh/Em | Trần Văn B | 01/01/1990 | Anh/Em | Kỹ sư | Hà Nội | 123 Lê Lợi | 01/2020 | 12/2021 | Công nghệ thông tin | Cử nhân | Chứng chỉ lập trình | 01/2022 |
| 2 | Lê Văn C | 0988888888 | Bạn | Nguyễn Thị D | 02/02/1992 | Bạn | Giáo viên | TP.HCM | Đại học X | 01/2021 | 06/2022 | Ngoại ngữ | Cao đẳng | Chứng chỉ tiếng Anh | 01/2023 |

Kiểm tra phép tính:
1 + 1 = 2

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột 1. Vietcombank: / 2. Viettinbank: lấy từ đâu?
Lấy giá trị từ biến đếm trong vòng lặp. Nguồn: Số thứ tự (str(i)). Xem mục 7.

#### Cột 2. Viettinbank: (đoán: ô gộp) lấy từ đâu?
Lấy giá trị từ trường tên liên hệ (relative.contact_name). Nguồn: Họ và tên. Xem mục 7.

#### Cột 2. Viettinbank: (đoán: ô gộp) lấy từ đâu?
Lấy giá trị từ trường số điện thoại (relative.relative_mobile). Nguồn: Số điện thoại. Xem mục 7.

#### Cột 4. SHB: (đoán: ô gộp) lấy từ đâu?
Lấy giá trị từ trường loại quan hệ (relative.type) và chuyển đổi thành nhãn hiển thị. Nguồn: Loại quan hệ. Xem mục 7.

#### Cột Họ và tên lấy từ đâu?
Lấy từ trường contact_name của đối tượng relative. Nguồn: Họ và tên. Xem mục 7.

#### Vì sao báo cáo thiếu dòng tổng?
Báo cáo này không có dòng tổng riêng.

#### Vì sao báo cáo chỉ hiển thị thông tin của một ứng viên?
Báo cáo không có bộ lọc và in theo chứng từ đang chọn.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Nhân sự & Lương](../menus/nhan_su_luong.md)
