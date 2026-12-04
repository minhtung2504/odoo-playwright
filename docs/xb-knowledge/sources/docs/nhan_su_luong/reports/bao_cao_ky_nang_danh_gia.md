---
title: Báo cáo kỹ năng đánh giá
linh_vuc: Nhân sự & Lương
loai: bao_cao
bao_cao: -
report_id: xb_hr_appraisal_skills:hr.appraisal.skill.report
do_tin_cay: Code
cap_nhat: 2026-12-02
nguon: ollama
---
# Báo cáo kỹ năng đánh giá

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-02 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Đánh giá → Báo cáo → Tiến triển kỹ năng.
- Ai mở được: theo quyền xem mục cha.
- Loại: Phân tích (SQL view).

## 1. Báo cáo dùng để làm gì
Báo cáo kỹ năng đánh giá được sử dụng để theo dõi sự thay đổi về trình độ kỹ năng của nhân viên sau mỗi kỳ đánh giá. Bộ phận Nhân sự sử dụng báo cáo này để so sánh mức độ tiến triển giữa các kỳ đánh giá hiện tại và trước đó. Dữ liệu được trích xuất từ các chứng từ đánh giá kỹ năng có trạng thái Đã hoàn thành.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Đánh giá → Báo cáo → Tiến triển kỹ năng | Không gắn nhóm riêng, theo quyền xem mục cha |

## 3. Các cách xem và khác biệt
Báo cáo mở dưới dạng bảng phân tích. Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
Báo cáo mở dạng phân tích: dùng ô tìm kiếm, bộ lọc và nhóm theo các trường ở mục 7. Không có màn hình chọn điều kiện riêng.

## 5. Dữ liệu nào được đưa vào
* Lấy dữ liệu từ các bản ghi đánh giá kỹ năng của nhân viên.
* Chỉ lấy các bản ghi có trạng thái Đã hoàn thành.
* Chỉ lấy các bản ghi mà bản ghi đánh giá này là bản đánh giá gần nhất của nhân viên (dựa trên trường Bản đánh giá cuối cùng của nhân viên).
* Dữ liệu bao gồm thông tin nhân viên, kỹ năng, loại kỹ năng, tiến độ cấp độ hiện tại và tiến độ cấp độ trước đó.
* Hệ thống phân loại sự thay đổi của kỹ năng thành: Cải thiện, Giảm sút, Mới thêm, hoặc Giữ nguyên.
* Các bản ghi không thỏa mãn điều kiện trạng thái Đã hoàn thành hoặc không phải là bản đánh giá gần nhất sẽ bị loại bỏ.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị danh sách tiến triển kỹ năng của nhân viên dựa trên kết quả đánh giá cuối cùng. Báo cáo được chia thành các khối thông tin chính bao gồm: thông tin nhân viên, thông tin kỹ năng, tiến độ hiện tại và trạng thái biến động.

Thứ tự sắp xếp mặc định của báo cáo dựa trên trường Thứ tự biến động (`evolution_sequence`). Các dòng dữ liệu được nhóm và sắp xếp theo thứ tự:
1. Cải thiện (Improvement)
2. Mới thêm (Just added)
3. Giảm sút (Decline)
4. Giữ nguyên (Same)

Dòng tổng không được xác định [?].

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Nhân viên | Employee Id | `employee_id` | Cho biết nhân viên nào thực hiện đánh giá kỹ năng. | Lấy từ trường Nhân viên (employee_id). | Nhân viên (employee_id) | [Code] |
| Công ty | Company Id | `company_id` | Cho biết công ty nào thực hiện đánh giá kỹ năng. | Lấy từ trường Công ty (company_id). | Công ty (company_id) | [Code] |
| Phòng ban | Department Id | `department_id` | Cho biết phòng ban nào thực hiện đánh giá kỹ năng. | Lấy từ trường Phòng ban (department_id). | Phòng ban (department_id) | [Code] |
| Kỹ năng | Skill Id | `skill_id` | Cho biết kỹ năng nào được đánh giá. | Lấy từ trường Kỹ năng (skill_id). | Kỹ năng (skill_id) | [Code] |
| Loại kỹ năng | Skill Type Id | `skill_type_id` | Cho biết loại kỹ năng của nhân viên. | Lấy từ trường skill_type_id trên bản ghi skill_level. | Loại kỹ năng (skill_type_id) | [Code] |
| Cấp độ kỹ năng trước đó | Previous Skill Level | `previous_skill_level_id` | [?] | Lấy từ trường id trên bản ghi previous_skill_level_id. | Cấp độ kỹ năng trước đó (previous_skill_level_id) | [Code] |
| Tiến độ kỹ năng trước đó | Previous Skill Progress | `previous_level_progress` | Cho biết tiến độ kỹ năng trước đó của nhân viên. | Lấy giá trị level_progress từ bản ghi previous_skill_level_id và chia cho 100.0. | Tiến độ kỹ năng trước đó (previous_level_progress) | [Code] |
| Cấp độ kỹ năng hiện tại | Current Skill Level | `current_skill_level_id` | Cho biết cấp độ kỹ năng hiện tại của nhân viên. | Lấy từ trường id trên bản ghi current_skill_level_id. | Cấp độ kỹ năng hiện tại (current_skill_level_id) | [Code] |
| Tiến độ kỹ năng hiện tại | Current Skill Progress | `current_level_progress` | Cho biết tỷ lệ phần trăm tiến độ của kỹ năng hiện tại. | Lấy giá trị từ trường level_progress của kỹ năng hiện tại và chia cho 100.0. | Tiến độ kỹ năng hiện tại (skill_level.level_progress) | [Code] |
| Xác minh | Justification | `justification` | Cho biết lý do hoặc nội dung xác minh của kỹ năng. | Lấy giá trị từ trường justification của kỹ năng. | Xác minh (hr_appraisal_skill.justification) | [Code] |
| Trình tự tiến triển | Evolution Sequence | `evolution_sequence` | Cho biết thứ tự ưu tiên của sự thay đổi kỹ năng. | Tính dựa trên so sánh tiến độ giữa kỹ năng hiện tại và trước đó. Gán giá trị 1 nếu tiến triển tốt hơn, 3 nếu kém hơn, 2 nếu mới thêm, 4 nếu giữ nguyên. | Trình tự tiến triển (evolution_sequence) | [Code] |
| Tiến triển | Evolution | `evolution` | Cho biết trạng thái thay đổi của kỹ năng. | Tính dựa trên so sánh tiến độ giữa kỹ năng hiện tại và trước đó. Gán giá trị 'improvement' nếu tốt hơn, 'decline' nếu kém hơn, 'just_added' nếu mới thêm, 'same' nếu giữ nguyên. | Tiến triển (evolution) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo này hiển thị tiến triển kỹ năng của nhân viên qua các kỳ đánh giá. Hệ thống so sánh giữa cấp độ kỹ năng hiện tại và trước đó để xác định trạng thái thay đổi.

#### Các bộ lọc
*   Nhân viên: Lọc dữ liệu theo nhân viên cụ thể.
*   Phòng ban: Lọc dữ liệu theo phòng ban.
*   Kỹ năng: Lọc dữ liệu theo kỹ năng cụ thể.
*   Loại kỹ năng: Lọc dữ liệu theo loại kỹ năng.

Các bộ lọc này ảnh hưởng đến toàn bộ dữ liệu hiển thị trong báo cáo, bao gồm các dòng phát sinh, dòng tổng và các cột hiển thị.

#### Bảng cột


#### Ví dụ
Ví dụ số liệu minh họa cho báo cáo kỹ năng đánh giá.

| Nhân viên | Công ty | Phòng ban | Kỹ năng | Loại kỹ năng | Cấp độ kỹ năng trước đó | Tiến độ kỹ năng trước đó | Cấp độ kỹ năng hiện tại | Tiến độ kỹ năng hiện tại | Xác minh | Trình tự tiến triển | Tiến triển |
|---|---|---|---|---|---|---|---|---|---|---|---|
| NV01 | Công ty A | Phòng IT | Lập trình | Kỹ thuật | 2 | 0.5 | 3 | 0.8 | Đã hoàn thành | 1 | improvement |
| NV02 | Công ty A | Phòng HR | Giao tiếp | Kỹ năng mềm | 1 | 0.3 | 1 | 0.3 | Giữ nguyên | 4 | same |
| NV03 | Công ty A | Phòng Sale | Đàm phán | Kỹ năng mềm | - | - | 2 | 0.6 | Mới thêm | 2 | just_added |

0.5 + 0.3 = 0.8 (Số liệu minh họa)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Đánh giá → Báo cáo → Tiến triển kỹ năng | Không gắn nhóm riêng, theo quyền xem mục cha |

Báo cáo đọc dữ liệu bằng truy vấn trực tiếp; quyền xem từng bản ghi không được kiểm tra lại. [Code]

## 12. Hỏi đáp
#### Cột Tiến độ kỹ năng trước đó lấy từ đâu?
Lấy giá trị level_progress từ bản ghi previous_skill_level_id và chia cho 100.0. Nguồn: Tiến độ kỹ năng trước đó. Xem mục 7.

#### Cột Tiến độ kỹ năng hiện tại lấy từ đâu?
Lấy giá trị từ trường level_progress của kỹ năng hiện tại và chia cho 100.0. Nguồn: Tiến độ kỹ năng hiện tại. Xem mục 7.

#### Cột Trình tự tiến triển lấy từ đâu?
Tính dựa trên so sánh tiến độ giữa kỹ năng hiện tại và trước đó. Gán giá trị 1 nếu tiến triển tốt hơn, 3 nếu kém hơn, 2 nếu mới thêm, 4 nếu giữ nguyên. Nguồn: Trình tự tiến triển. Xem mục 7.

#### Cột Nhân viên lấy từ đâu?
Lấy từ trường Nhân viên (employee_id). Nguồn: Nhân viên. Xem mục 7.

#### Cột Công ty lấy từ đâu?
Lấy từ trường Công ty (company_id). Nguồn: Công ty. Xem mục 7.

#### Vì sao báo cáo không có dòng tổng riêng?
Hệ thống không thiết lập dòng tổng riêng cho báo cáo này. Người dùng sử dụng bộ lọc và nhóm theo các trường tại mục 7 để phân tích dữ liệu.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Nhân sự & Lương](../menus/nhan_su_luong.md)
