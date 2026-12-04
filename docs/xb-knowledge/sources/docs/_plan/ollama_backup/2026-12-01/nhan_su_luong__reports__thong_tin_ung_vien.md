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
Báo cáo Thông tin ứng viên được sử dụng để tổng hợp và trình bày chi tiết hồ sơ năng lực của ứng viên tham gia tuyển dụng. Bộ phận Nhân sự sử dụng báo cáo này để đánh giá năng lực, kinh nghiệm và các chứng chỉ liên quan của ứng viên dựa trên dữ liệu từ hồ sơ ứng viên.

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

*   Mỗi ứng viên được chọn sẽ sinh ra các dòng dữ liệu dựa trên các vòng lặp liên quan đến thông tin liên hệ, quá trình đào tạo, chứng chỉ, kỹ năng, kinh nghiệm làm việc và các dự án đã tham gia.
*   Mẫu in có các điều kiện ẩn/hiện hoặc lọc dữ liệu cho các dòng con như:
    *   Lọc các thông tin liên hệ có đánh dấu là liên hệ khẩn cấp (`is_emergency_contact`).
    *   Lọc các thông tin liên hệ có đánh dấu đã từng làm việc tại công ty (`worked_cc1`).
*   Các dòng con được lọc theo điều kiện cụ thể trong các vòng lặp tương ứng với từng loại thông tin (đào tạo, chứng chỉ, kỹ năng, kinh nghiệm, dự án, người liên hệ).

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Thông tin ứng viên được thiết kế với cấu trúc gồm phần đầu, phần thân và các nhóm thông tin chi tiết.

#### Phần đầu
Phần đầu của báo cáo hiển thị các hàng tiêu đề và các ô gộp để định danh thông tin chung của ứng viên. Các thông tin bao gồm:
- Tên công việc
- Mức lương mong muốn
- Mức lương kỳ vọng
- Tên đối tác
- Giới tính
- Ngày sinh
- Ảnh đại diện (chưa xác định [?])

#### Phần thân
Phần thân của báo cáo hiển thị các nhóm thông tin chi tiết được chia thành các nhóm sau:

Thông tin liên hệ khẩn cấp
Nhóm này hiển thị các thông tin liên hệ trong trường hợp khẩn cấp của ứng viên.
- Số lượng cột: 10
- Nhóm tiêu đề gộp: 1. Vietcombank: / 2. Viettinbank:

Thông tin liên hệ
Nhóm này hiển thị các thông tin cơ bản về người thân hoặc người liên hệ của ứng viên.
- Số lượng cột: 7
- Các cột bao gồm: Họ và tên, Ngày tháng năm sinh, Quan hệ, Nghề nghiệp, Địa chỉ thường trú.

Thông tin đào tạo
Nhóm này hiển thị lịch sử học vấn và đào tạo của ứng viên.
- Số lượng cột: 10
- Các cột bao gồm: Tên trường đào tạo, Thời gian / Từ(tháng, năm), Thời gian / Đến(tháng, năm), Chuyên ngành đào tạo, Loại Bằng cấp(chính quy,nghề,.).

Chứng chỉ
Nhóm này hiển thị các chứng chỉ và tín chỉ mà ứng viên đã đạt được.
- Số lượng cột: 10
- Các cột bao gồm: Tên Chứng chỉ/Tín chỉ(Lĩnh vực hành nghề), Thời hạn / Từ(tháng, năm), Thời hạn / Đến(tháng, năm), Đơn vị cấp, Hạng.

Kỹ năng máy tính
Nhóm này hiển thị các kỹ năng về máy tính của ứng viên.
- Số lượng cột: 9
- Các cột bao gồm: Vi tính, Tên các ứng dụng, Bằng cấp.

Kỹ năng ngoại ngữ
Nhóm này hiển thị trình độ và kỹ năng ngôn ngữ của ứng viên.
- Số lượng cột: 9
- Các cột bao gồm: Ngoại ngữ, Nghe, Nói, Đọc, Viết, Bằng cấp.

Người thân làm việc tại CC1
Nhóm này hiển thị thông tin về người thân của ứng viên đang làm việc tại hệ thống.
- Số lượng cột: 8
- Các cột bao gồm: Họ và tên, Chức vụ, Quan hệ.

Kinh nghiệm làm việc
Nhóm này hiển thị lịch sử làm việc tại các công ty trước đó.
- Số lượng cột: 10
- Các cột bao gồm: Tên công ty, Thời gian làm việc / Từ(tháng, năm), Thời gian làm việc / Đến(tháng, năm), Vị trí đảm nhận cuối cùng tại Công ty, Lý do nghỉ việc.

Dự án
Nhóm này hiển thị các dự án mà ứng viên đã tham gia.
- Số lượng cột: 10
- Các cột bao gồm: Tên dự án, Vị trí đảm nhận, Thời gian làm việc / Từ(tháng, năm), Thời gian làm việc / Đến(tháng, năm), Lĩnh vực (DD, CN, GT, HTKT), Quy mô và Giá trị dự án, Hạng mục công trình (cấp 1,2,…), Loại dự án(Đầu tư công, Tư nhân, FDI, …).

Người tham chiếu
Nhóm này hiển thị thông tin về những người có thể xác nhận cho ứng viên.
- Số lượng cột: 10
- Các cột bao gồm: Người liên hệ, Chức vụ, Quan hệ, Công ty, Điện thoại.

#### Thứ tự sắp xếp
Các dòng trong báo cáo được hiển thị theo thứ tự chứng từ được chọn.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| 1. Vietcombank: / 2. Viettinbank: | - | `str(i)` | Số thứ tự của người liên hệ khẩn cấp. | Lấy giá trị từ biến đếm trong vòng lặp. | Số thứ tự (str(i)) | [Code] |
| 2. Viettinbank: (đoán: ô gộp) | - | `relative.contact_name or ''` | Họ và tên của người liên hệ khẩn cấp. | Lấy giá trị từ trường tên liên hệ (relative.contact_name). | Họ và tên (relative.contact_name) | [Code] |
| 2. Viettinbank: (đoán: ô gộp) | - | `relative.relative_mobile or ''` | Số điện thoại của người liên hệ khẩn cấp. | Lấy giá trị từ trường số điện thoại (relative.relative_mobile). | Số điện thoại (relative.relative_mobile) | [Code] |
| 4. SHB: (đoán: ô gộp) | - | `relative.type and dict(relative._fields['type']._description_selection(data._object_.env)).get(relative.type) or ''` | Loại quan hệ của người liên hệ khẩn cấp. | Lấy giá trị từ trường loại (relative.type) và chuyển đổi thành nhãn hiển thị. | Loại quan hệ (relative.type) | [Code] |
| Họ và tên | - | `relative.contact_name or ''` | Cho biết tên của người thân. | Lấy từ trường contact_name của đối tượng relative. | Họ và tên (relative.contact_name) | [Code] |
| Ngày tháng năm sinh | - | `relative.relative_birthday and data._tools_.format_date(relative.relative_birthday) or ''` | Cho biết ngày sinh của người thân. | Lấy từ trường relative_birthday của đối tượng relative và định dạng lại ngày. | Ngày tháng năm sinh (relative.relative_birthday) | [Code] |
| Quan hệ | - | `relative.type and dict(relative._fields['type']._description_selection(data._object_.env)).get(relative.type) or ''` | Cho biết loại quan hệ với người thân. | Lấy từ trường type của đối tượng relative và lấy mô tả của lựa chọn. | Quan hệ (relative.type) | [Code] |
| Nghề nghiệp | - | `relative.relative_function or ''` | Cho biết nghề nghiệp của người thân. | Lấy từ trường relative_function của đối tượng relative. | Nghề nghiệp (relative.relative_function) | [Code] |
| Địa chỉ thường trú | - | `relative.contact_address_text or ''` | Cho biết địa chỉ thường trú của người thân. | Lấy từ trường contact_address_text của đối tượng relative. | Địa chỉ thường trú (relative.contact_address_text) | [Code] |
| Tên trường đào tạo | - | `education.name or ''` | Cho biết tên trường đào tạo của ứng viên. | Lấy từ trường name của đối tượng education. | Tên trường đào tạo (education.name) | [Code] |
| Thời gian / Từ(tháng, năm) | - | `data._tools_.format_date(education.date_start or '')` | Cho biết thời gian bắt đầu đào tạo. | Lấy từ trường date_start của đối tượng education và định dạng ngày tháng. | Thời gian / Từ(tháng, năm) (education.date_start) | [Code] |
| Thời gian / Đến(tháng, năm) | - | `data._tools_.format_date(education.date_end or '')` | Cho biết thời gian kết thúc đào tạo. | Lấy từ trường date_end của đối tượng education và định dạng ngày tháng. | Thời gian / Đến(tháng, năm) (education.date_end) | [Code] |
| Chuyên ngành đào tạo | - | `education.major_id and education.major_id.name or ''` | Cho biết chuyên ngành đào tạo của ứng viên. | Lấy từ trường Chuyên ngành đào tạo (education.major_id.name). | Chuyên ngành đào tạo (education.major__id) | [Code] |
| Loại Bằng cấp(chính quy,nghề,.) | - | `education.degree_id and education.degree_id.name or ''` | Cho biết loại bằng cấp của ứng viên. | Lấy từ trường Loại Bằng cấp(chính quy,nghề,.) (education.degree_id.name). | Loại Bằng cấp(chính quy,nghề,.) (education.degree_id) | [Code] |
| Tên Chứng chỉ/Tín chỉ(Lĩnh vực hành nghề) | - | `certificate.name or ''` | Cho biết tên chứng chỉ hoặc tín chỉ của ứng viên. | Lấy từ trường Tên Chứng chỉ/Tín chỉ(Lĩnh vực hành nghề) (certificate.name). | Tên Chứng chỉ/Tín chỉ(Lĩnh vực hành nghề) (certificate.name) | [Code] |
| Thời hạn / Từ(tháng, năm) | - | `data._tools_.format_date(certificate.date_start or '')` | Cho biết thời hạn bắt đầu của chứng chỉ. | Định dạng ngày từ trường Thời hạn / Từ(tháng, năm) (certificate.date_start). | Thời hạn / Từ(tháng, năm) (certificate.date_start) | [Code] |
| Thời hạn / Đến(tháng, năm) | - | `data._tools_.format_date(certificate.date_end or '')` | Cho biết thời hạn đến của chứng chỉ. | Lấy giá trị từ trường date_end của chứng chỉ và định dạng ngày tháng. | Thời hạn / Đến(tháng, năm) (certificate.date_end) | [Code] |
| Đơn vị cấp | - | `certificate.university_id and certificate.university_id.name or ''` | Cho biết đơn vị cấp chứng chỉ. | Lấy tên của đơn vị cấp từ trường university_id của chứng chỉ. | Đơn vị cấp (certificate.university_id) | [Code] |
| Hạng | - | `certificate.ranking or ''` | Cho biết hạng của chứng chỉ. | Lấy giá trị từ trường ranking của chứng chỉ. | Hạng (certificate.ranking) | [Code] |
| Vi tính | - | `skill.skill_id and skill.skill_id.name or ''` | Cho biết kỹ năng vi tính. | Lấy tên của kỹ năng từ trường skill_id của kỹ năng. | Vi tính (skill.skill_id) | [Code] |
| Tên các ứng dụng | - | `skill.notes or ''` | Cho biết tên các ứng dụng của kỹ năng vi tính. | Lấy từ trường notes của kỹ năng vi tính. | Tên các ứng dụng (skill.notes) | [Code] |
| Bằng cấp | - | `skill.degree or ''` | Cho biết bằng cấp của kỹ năng vi tính. | Lấy từ trường degree của kỹ năng vi tính. | Bằng cấp (skill.degree) | [Code] |
| Ngoại ngữ | - | `skill.skill_id and skill.skill_id.name or ''` | Cho biết tên loại ngoại ngữ. | Lấy từ trường skill_id của kỹ năng ngôn ngữ. | Ngoại ngữ (skill.skill_id) | [Code] |
| Nghe | - | `skill.languages_listen or ''` | Cho biết kỹ năng nghe. | Lấy từ trường languages_listen của kỹ năng ngôn ngữ. | Nghe (skill.languages_listen) | [Code] |
| Nói | - | `skill.languages_speak or ''` | Cho biết khả năng nói của ứng viên. | Lấy giá trị từ trường kỹ thuật. | Khả năng nói (skill.languages_speak) | [Code] |
| Đọc | - | `skill.languages_read or ''` | Cho biết khả năng đọc của ứng viên. | Lấy giá trị từ trường kỹ thuật. | Khả năng đọc (skill.languages_read) | [Code] |
| Viết | - | `skill.languages_write or ''` | Cho biết khả năng viết của ứng viên. | Lấy giá trị từ trường kỹ thuật. | Khả năng viết (skill.languages_write) | [Code] |
| Bằng cấp | - | `skill.degree or ''` | Cho biết bằng cấp của ứng viên. | Lấy giá trị từ trường kỹ thuật. | Bằng cấp (skill.degree) | [Code] |
| Họ và tên | - | `relative.contact_name or ''` | Cho biết họ và tên của người thân. | Lấy từ trường contact_name của đối tượng relative. | Họ và tên (relative.contact_name) | [Code] |
| Chức vụ | - | `relative.relative_function or ''` | Cho biết chức vụ của người thân. | Lấy từ trường relative_function của đối tượng relative. | Chức vụ (relative.relative_function) | [Code] |
| Quan hệ | - | `relative.type and dict(relative._fields['type']._description_selection(data._object_.env)).get(relative.type) or ''` | Cho biết mối quan hệ với ứng viên. | Lấy từ trường type của đối tượng relative và chuyển đổi thành nhãn hiển thị. | Quan hệ (relative.type) | [Code] |
| Tên công ty | - | `experience.name or ''` | Cho biết tên công ty nơi ứng viên từng làm việc. | Lấy từ trường name của đối tượng experience. | Tên công ty (experience.name) | [Code] |
| Thời gian làm việc / Từ(tháng, năm) | - | `data._tools_.format_date(experience.date_start or '')` | Cho biết thời điểm bắt đầu làm việc tại công ty. | Lấy từ trường ngày bắt đầu làm việc (experience.date_start). | Thời gian làm việc / Từ(tháng, năm) (experience.date_start) | [Code] |
| Thời gian làm việc / Đến(tháng, năm) | - | `data._tools_.format_date(experience.date_end or '')` | Cho biết thời điểm kết thúc làm việc tại công ty. | Lấy từ trường ngày kết thúc làm việc (experience.date_end). | Thời gian làm việc / Đến(tháng, năm) (experience.date_end) | [Code] |
| Vị trí đảm nhận cuối cùng tại Công ty | - | `experience.position or ''` | Cho biết vị trí công việc cuối cùng tại công ty. | Lấy từ trường vị trí (experience.position). | Vị trí đảm nhận cuối cùng tại Công ty (experience.position) | [Code] |
| Lý do nghỉ việc | - | `experience.reason_leaving or ''` | Cho biết lý do nghỉ việc tại công ty. | Lấy từ trường lý do nghỉ việc (experience.reason_leaving). | Lý do nghỉ việc (experience.reason_leaving) | [Code] |
| Tên dự án | - | `project.name or ''` | Cho biết tên của dự án. | Lấy từ trường Tên dự án (project.name). | Tên dự án (project.name) | [Code] |
| Vị trí đảm nhận | - | `project.position or ''` | Cho biết vị trí đảm nhận của dự án. | Lấy từ trường Vị trí đảm nhận (project.position). | Vị trí đảm nhận (project.position) | [Code] |
| Thời gian làm việc / Từ(tháng, năm) | - | `data._tools_.format_date(project.date_start or '')` | Cho biết thời gian bắt đầu làm việc của dự án. | Định dạng ngày tháng từ trường Thời gian làm việc / Từ(tháng, năm) (project.date_start). | Thời gian làm việc / Từ(tháng, năm) (project.date_start) | [Code] |
| Thời gian làm việc / Đến(tháng, năm) | - | `data._tools_.format_date(project.date_end or '')` | Cho biết thời gian kết thúc làm việc của dự án. | Định dạng ngày tháng từ trường Thời gian làm việc / Đến(tháng, năm) (project.date_end). | Thời gian làm việc / Đến(tháng, năm) (project.date_end) | [Code] |
| Lĩnh vực (DD, CN, GT, HTKT) | - | `project.project_type or ''` | Cho biết lĩnh vực của dự án. | Lấy từ trường project_type của đối tượng dự án. | Lĩnh vực (DD, CN, GT, HTKT) (project.project_type) | [Code] |
| Quy mô và Giá trị dự án | - | `project.project_scale or ''` | Cho biết quy mô và giá trị của dự án. | Lấy từ trường project_scale của đối tượng dự án. | Quy mô và Giá trị dự án (project.project_scale) | [Code] |
| Hạng mục công trình (cấp 1,2,…) | - | `project.project_category_level or ''` | Cho biết hạng mục công trình của dự án. | Lấy từ trường project_category_level của đối tượng dự án. | Hạng mục công trình (cấp 1,2,…) (project.project_category_level) | [Code] |
| Loại dự án(Đầu tư công, Tư nhân, FDI, …) | - | `project.project_funding_type or ''` | Cho biết loại dự án. | Lấy từ trường project_funding_type của đối tượng dự án. | Loại dự án(Đầu tư công, Tư nhân, FDI, …) (project.project_funding_type) | [Code] |
| Người liên hệ | - | `reference.partner_name or ''` | [?] | [?] | [?] | [?] |
| Chức vụ | - | `reference.function or ''` | Thể hiện chức vụ của ứng viên. | Lấy giá trị từ trường Chức vụ. | Chức vụ (Chức vụ) | [Code] |
| Quan hệ | - | `reference.relation or ''` | [?] | [?] | [?] | [?] |
| Công ty | - | `reference.company_name or ''` | Tên công ty | Lấy từ trường Tên công ty trên hồ sơ ứng viên. | Tên công ty (company_name) | [Code] |
| Điện thoại | - | `reference.mobile or ''` | Số điện thoại liên hệ của người giới thiệu. | Lấy từ trường mobile của đối tượng reference. | Số điện thoại của người giới thiệu (reference.mobile) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Báo cáo này được sử dụng để in thông tin chi tiết về ứng viên, bao gồm thông tin cá nhân, quá trình đào tạo, chứng chỉ, kỹ năng và kinh nghiệm làm việc.

#### Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

#### Bảng cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
|---|---|---|---|---|---|
| **Vị trí tuyển dụng** | `Job` | `job_id` | Tên vị trí ứng tuyển | Lấy từ trường Vị trí tuyển dụng (`job_id`) | Chuẩn Odoo |
| **Mức lương mong muốn** | `Salary Acceptable Expected` | `salary_acceptable_expected` | Mức lương ứng viên mong muốn | Lấy từ trường Mức lương mong muốn (`salary_acceptable_expected`) | Chuẩn Odoo |
| **Mức lương kỳ vọng** | `Salary Expected` | `salary_expected` | Mức lương kỳ vọng của ứng viên | Lấy từ trường Mức lương kỳ vọng (`salary_expected`) | Chuẩn Odoo |
| **Họ và tên** | `Name` | `partner_name` | Tên của ứng viên | Lấy từ trường Họ và tên (`partner_name`) | Chuẩn Odoo |
| **Giới tính** | `Gender` | `gender` | Giới tính của ứng viên | Lấy từ trường Giới tính (`gender`) | Chuẩn Odoo |
| **Ngày sinh** | `Birth Date` | `birth_date` | Ngày sinh của ứng viên | Lấy từ trường Ngày sinh (`birth_date`) | Chuẩn Odoo |
| **Nơi sinh** | `Place of Birth` | `place_of_birth` | Nơi sinh của ứng viên | Lấy từ trường Nơi sinh (`place_of_birth`) | Chuẩn Odoo |
| **Số CMND/CCCD** | `Identity Card` | `identity_card` | Số CMND/CCCD của ứng viên | Lấy từ trường Số CMND/CCCD (`identity_card`) | Chuẩn Odoo |
| **Ngày cấp CMND/CCCD** | `Identity Card Date` | `identity_card_date` | Ngày cấp CMND/CCCD (`identity_card_date`) | Lấy từ trường Ngày cấp CMND/CCCD (`identity_card_date`) | Chuẩn Oodoo |
| **Nơi cấp CMND/CCCD** | `Identity Card Place` | `identity_card_place` | Nơi cấp CMND/CCCD (`identity_card_place`) | Lấy từ trường Nơi cấp CMND/CCCD (`identity_card_place`) | Chuẩn Odoo |
| **Số định danh** | `Identification ID` | `identification_id` | Số định danh cá nhân (`identification_id`) | Lấy từ trường Số định danh (`identification_id`) | Chuẩn Odoo |
| **Ngày cấp định danh** | `Identification Date` | `identification_date` | Ngày cấp định danh (`identification_date`) | Lấy từ trường Ngày cấp định danh (`identification_date`) | Chuẩn Odoo |
| **Ngày hết hạn định danh** | `Identification Expire Date` | `identification_expire_date` | Ngày hết hạn định danh (`identification_expire_date`) | Lấy từ trường Ngày hết hạn định danh (`identification_expire_date`) | Chuẩn Odoo |
| **Nơi cấp định danh** | `Identification Place` | `identification_place` | Nơi cấp định danh (`identification_place`) | Lấy từ trường Nơi cấp định danh (`identification_place`) | Chuẩn Odoo |
| **Tình trạng hôn nhân** | `Marital` | `marital` | Tình trạng hôn nhân (`marital`) | Lấy từ trường Tình trạng hôn nhân (`marital`) | Chuẩn Odoo |
| **Số SIN** | `SIN` | `sinid` | Số SIN (`sinid`) | Lấy từ trường Số SIN (`sinid`) | Chuẩn Odoo |
| **Mã bệnh viện** | `Hospital ID` | `hospital_id` | Mã bệnh viện (`hospital_id`) | Lấy từ trường Mã bệnh viện (`hospital_id`) | Chuẩn Odoo |
| **Cân nặng** | `Weight` | `weight` | Cân nặng của ứng viên (`weight`) | Lấy từ trường Cân nặng (`weight`) | Chuẩn Odoo |
| **Chiều cao** | `Height` | `height` | Chiều cao của ứng viên (`height`) | Lấy từ trường Chiều cao (`height`) | Chuẩn Odoo |
| **Thuế thu nhập** | `Emp Tax` | `emp_tax` | Thuế thu nhập (`emp_tax`) | Lấy từ trường Thuế thu nhập (`emp_tax`) | Chuẩn Odoo |
| **Quốc gia** | `Country` | `country_id` | Quốc gia (`country_id`) | Lấy từ trường Quốc gia (`country_id`) | Chuẩn Odoo |
| **Họ và tên (Liên hệ)** | `Name` | `contact_name` | Tên của người liên hệ (`contact_name`) | Lấy từ trường Họ và tên (`contact_name`) | Tùy chỉnh Xboss |
| **Chức vụ (Liên hệ)** | `Function` | `function` | Chức vụ của người liên hệ (`function`) | Lấy từ trường Chức vụ (`function`) | Tùy chỉnh Xboss |
| **Quan hệ (Liên hệ)** | `Relation` | `relation` | Quan hệ của người liên hệ (`relation`) | Lấy từ trường Quan hệ (`relation`) | Tùy chỉnh Xboss |
| **Công ty (Liên hệ)** | `Company` | `company_name` | Công ty của người liên hệ (`company_name`) | Lấy từ trường Công ty (`company_name`) | Tùy chỉnh Xboss |
| **Điện thoại (Liên hệ)** | `Mobile` | `mobile` | Số điện thoại của người liên hệ (`mobile`) | Lấy từ trường Điện thoại (`mobile`) | Tùy chỉnh Xboss |
| **Tên trường đào tạo** | `School Name` | `name` | Tên trường đào tạo (`name`) | Lấy từ trường Tên trường đào tạo (`name`) | Tùy chỉnh Xboss |
| **Thời gian / Từ** | `Time / From` | `date_start` | Thời gian bắt đầu đào tạo (`date_start`) | Lấy từ trường Thời gian / Từ (`date_start`) | Tùy chỉnh Xboss |
| **Thời gian / Đến** | `Time / To` | `date_end` | Thời gian kết thúc đào tạo (`date_end`) | Lấy từ trường Thời gian / Đến (`date_end`) | Tùy chỉnh Xboss |
| **Chuyên ngành đào tạo** | `Major` | `major_id` | Chuyên ngành đào tạo (`major_id`) | Lấy từ trường Chuyên ngành đào tạo (`major_id`) | Tùy chỉnh Xboss |
| **Loại Bằng cấp** | `Degree Type` | `degree_id` | Loại Bằng cấp (`degree_id`) | Lấy từ trường Loại Bằng cấp (`degree_id`) | Tùy chỉnh Xboss |
| **Tên Chứng chỉ** | `Certificate Name` | `name` | Tên Chứng chỉ/Tín chỉ (`name`) | Lấy từ trường Tên Chứng chỉ/Tín chỉ (`name`) | Tùy chỉnh Xboss |
| **Thời hạn / Từ** | `Period / From` | `date_start` | Thời hạn bắt đầu (`date_start`) | Lấy từ trường Thời hạn / Từ (`date_start`) | Tùy chỉnh Xboss |
| **Thời hạn / Đến** | `Period / To` | `date_end` | Thời hạn kết thúc (`date_end`) | Lấy từ trường Thời hạn / Đến (`date_end`) | Tùy chỉnh Xboss |
| **Đơn vị cấp** | `Issuer` | `university_id` | Đơn vị cấp (`university_id`) | Lấy từ trường Đơn vị cấp (`university_id`) | Tùy chỉnh Xboss |
| **Hạng** | `Rank` | `ranking` | Hạng (`ranking`) | Lấy từ trường Hạng (`ranking`) | Tùy chỉnh Xboss |
| **Vi tính** | `Computer` | `skill_id` | Kỹ năng vi tính (`skill_id`) | Lấy từ trường Vi tính (`skill_id`) | Tùy chỉnh Xboss |
| **Tên các ứng dụng** | `App Names` | `notes` | Tên các ứng dụng (`notes`) | Lấy từ trường Tên các ứng dụng (`notes`) | Tùy chỉnh Xboss |
| **Bằng cấp (Vi tính)** | `Degree` | `degree` | Bằng cấp (`degree`) | Lấy từ trường Bằng cấp (`degree`) | Tùy chỉnh Xboss |
| **Ngoại ngữ** | `Language` | `skill_id` | Kỹ năng ngoại ngữ (`skill_id`) | Lấy từ trường Ngoại ngữ (`skill_id`) | Tùy chỉnh Xboss |
| **Nghe** | `Listen` | `languages_listen` | Kỹ năng nghe (`languages_listen`) | Lấy từ trường Nghe (`languages_listen`) | Tùy chỉnh Xboss |
| **Nói** | `Speak` | `languages_speak` | Kỹ năng nói (`languages_speak`) | Lấy từ trường Nói (`languages_speak`) | Tùy chỉnh Xboss |
| **Đọc** | `Read` | `languages_read` | Kỹ năng đọc (`languages_read`) | Lấy từ trường Đọc (`languages_read`) | Tùy chỉnh Xboss |
| **Viết** | `Write` | `languages_write` | Kỹ năng viết (`languages_write`) | Lấy từ trường Viết (`languages_write`) | Tùy chỉnh Xboss |
| **Bằng cấp (Ngoại ngữ)** | `Degree` | `degree` | Bằng cấp (`degree`) | Lấy từ trường Bằng cấp (`degree`) | Tùy chỉnh Xboss |
| **Tên công ty** | `Company Name` | `name` | Tên công ty (`name`) | Lấy từ trường Tên công ty (`name`) | Tùy chỉnh Xboss |
| **Thời gian làm việc / Từ** | `Work Time / From` | `date_start` | Thời gian bắt đầu làm việc (`date_start`) | Lấy từ trường Thời gian làm việc / Từ (`date_start`) | Tùy chỉnh Xboss |
| **Thời gian làm việc / Đến** | `Work Time / To` | `date_end` | Thời gian kết thúc làm việc (`date_end`) | Lấy từ trường Thời gian làm việc / Đến (`date_end`) | Tùy chỉnh Xboss |
| **Vị trí đảm nhận cuối cùng** | `Last Position` | `position` | Vị trí đảm nhận cuối cùng (`position`) | Lấy từ trường Vị trí đảm nhận cuối cùng tại Công ty (`position`) | Tùy chỉnh Xboss |
| **Lý do nghỉ việc** | `Reason Leaving` | `reason_leaving` | Lý do nghỉ việc (`reason_leaving`) | Lấy từ trường Lý do nghỉ việc (`reason_leaving`) | Tùy chỉnh Xboss |
| **Tên dự án** | `Project Name` | `name` | Tên dự án (`name`) | Lấy từ trường Tên dự án (`name`) | Tùy chỉnh Xboss |
| **Vị trí đảm nhận** | `Position` | `position` | Vị trí đảm nhận (`position`) | Lấy từ trường Vị trí đảm nhận (`position`) | Tùy chỉnh Xboss |
| **Thời gian làm việc / Từ** | `Work Time / From` | `date_start` | Thời gian bắt đầu làm việc (`date_start`) | Lấy từ trường Thời gian làm việc / Từ (`date_start`) | Tùy chỉnh Xboss |
| **Thời gian làm việc / Đến** | `Work Time / To` | `date_end` | Thời gian kết thúc làm việc (`date_end`) | Lấy từ trường Thời gian làm việc / Đến (`date_end`) | Tùy chỉnh Xboss |
| **Lĩnh vực** | `Field` | `project_type` | Lĩnh vực (`project_type`) | Lấy từ trường Lĩnh vực (`project_type`) | Tùy chỉnh Xboss |
| **Quy mô và Giá trị dự án** | `Scale & Value` | `project_scale` | Quy mô và Giá trị dự án (`project_scale`) | Lấy từ trường Quy mô và Giá trị dự án (`project_scale`) | Tùy chỉnh Xboss |
| **Hạng mục công trình** | `Category Level` | `project_category_level` | Hạng mục công trình (`project_category_level`) | Lấy từ trường Hạng mục công trình (`project_category_level`) | Tùy chỉnh Xboss |
| **Loại dự án** | `Project Funding` | `project_funding_type` | Loại dự án (`project_funding_type`) | Lấy từ trường Loại dự án

## 9. Ví dụ
Báo cáo Thông tin ứng viên hiển thị chi tiết về thông tin cá nhân, người thân và quá trình đào tạo của ứng viên.

#### Các bộ lọc
*   Đầu kỳ: Không có dữ kiện về bộ lọc đầu kỳ. [?]
*   Dòng phát sinh: Không có dữ kiện về bộ lọc dòng phát sinh. [?]
*   Dòng tổng: Không có dữ kiện về bộ lọc dòng tổng. [?]
*   Cuối kỳ: Không có dữ kiện về bộ lọc cuối kỳ. [?]
*   Cột hiển thị: Không có dữ kiện về bộ lọc cột hiển thị. [?]

#### Bảng cột


#### Ví dụ
Ví dụ số liệu minh họa cho báo cáo Thông tin ứng viên.

| Họ và tên | Ngày tháng năm sinh | Quan hệ | Nghề nghiệp |
|---|---|---|---|
| Nguyễn Văn A | 01/01/1990 | Anh/Chị/Em | Kỹ sư |
| Trần Thị B | 02/02/1992 | Vợ/Chồng | Giáo viên |

Kiểm tra: Nguyễn Văn A + Trần Thị B = 2 dòng dữ liệu.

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
Lấy giá trị từ trường loại (relative.type) và chuyển đổi thành nhãn hiển thị. Nguồn: Loại quan hệ. Xem mục 7.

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
