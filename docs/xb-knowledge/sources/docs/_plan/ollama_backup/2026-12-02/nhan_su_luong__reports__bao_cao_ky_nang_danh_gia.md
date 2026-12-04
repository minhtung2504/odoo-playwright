---
title: Báo cáo kỹ năng đánh giá
linh_vuc: Nhân sự & Lương
loai: bao_cao
bao_cao: -
report_id: xb_hr_appraisal_skills:hr.appraisal.skill.report
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Báo cáo kỹ năng đánh giá

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Đánh giá → Báo cáo → Tiến triển kỹ năng.
- Ai mở được: theo quyền xem mục cha.
- Loại: Phân tích (SQL view).

## 1. Báo cáo dùng để làm gì
Báo cáo kỹ năng đánh giá giúp bộ phận nhân sự theo dõi sự thay đổi về trình độ kỹ năng của nhân viên sau mỗi kỳ đánh giá. Báo cáo này dành cho quản lý và nhân sự để so sánh mức độ tiến triển giữa kỳ hiện tại và kỳ trước đó. Dữ liệu được trích xuất từ các chứng từ đánh giá kỹ năng có trạng thái Đã hoàn thành.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Đánh giá → Báo cáo → Tiến triển kỹ năng | Không gắn nhóm riêng, theo quyền xem mục cha |

## 3. Các cách xem và khác biệt
Báo cáo mở dưới dạng bảng phân tích. Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
Báo cáo mở dạng phân tích: dùng ô tìm kiếm, bộ lọc và nhóm theo các trường ở mục 7. Không có màn hình chọn điều kiện riêng.

## 5. Dữ liệu nào được đưa vào
* Lấy dữ liệu từ các chứng từ Đánh giá kỹ năng của nhân viên.
* Chỉ lấy các dòng có trạng thái Đã hoàn thành.
* Chỉ lấy các dòng mà ID đánh giá cuối cùng của nhân viên trùng với ID của đánh giá đó.
* Dữ liệu bao gồm thông tin nhân viên, kỹ năng, loại kỹ năng, tiến độ cấp độ hiện tại và tiến độ cấp độ trước đó.
* Hệ thống tính toán sự tiến triển dựa trên so sánh giữa tiến độ cấp độ hiện tại và cấp độ trước đó.
* Các dòng không thỏa mãn điều kiện trạng thái Đã hoàn thành hoặc không phải là đánh giá cuối cùng của nhân viên sẽ bị loại bỏ.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị danh sách tiến triển kỹ năng của nhân viên dựa trên kết quả đánh giá cuối cùng. Dữ liệu được nhóm theo nhân viên và kỹ năng.

Báo cáo chia thành các khối thông tin chính:
*   Thông tin nhân viên: Mã nhân viên, Phòng ban.
*   Thông tin kỹ năng: Tên kỹ năng, Loại kỹ năng, Tiến độ hiện tại.
*   Trạng thái biến động: So sánh giữa mức độ kỹ năng hiện tại và mức độ kỹ năng trước đó.

Thứ tự sắp xếp mặc định dựa trên trình tự biến động (`evolution_sequence`):
1.  Cải thiện (improvement): Các kỹ năng có sự tiến bộ.
2.  Mới thêm (just_added): Các kỹ năng mới được bổ sung vào đánh giá.
3.  Giảm sút (decline): Các kỹ năng có sự sụt giảm.
4.  Giữ nguyên (same): Các kỹ năng không thay đổi.

Dòng tổng không có trong báo cáo này.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Nhân viên | Employee Id | `employee_id` | [?] | [?] | [?] | [?] |
| Công ty | Company Id | `company_id` | [?] | [?] | [?] | [?] |
| Phòng ban | Department Id | `department_id` | [?] | [?] | [?] | [?] |
| Kỹ năng | Skill Id | `skill_id` | [?] | [?] | [?] | [?] |
| Loại kỹ năng | Skill Type Id | `skill_type_id` | [?] | [?] | [?] | [?] |
| Cấp độ kỹ năng trước đó | Previous Skill Level | `previous_skill_level_id` | Cấp độ kỹ năng trước đó của nhân viên. | Lấy từ trường ID của cấp độ kỹ năng trước đó. | ID của cấp độ kỹ năng trước đó (previous_skill_level_id) | [Code] |
| Tiến độ kỹ năng trước đó | Previous Skill Progress | `previous_level_progress` | Tiến độ kỹ năng trước đó của nhân viên. | Lấy giá trị tiến độ từ cấp độ kỹ năng trước đó chia cho 100.0. | Tiến độ kỹ năng trước đó (previous_level_progress) | [Code] |
| Cấp độ kỹ năng hiện tại | Current Skill Level | `current_skill_level_id` | Cấp độ kỹ năng hiện tại của nhân viên. | Lấy từ trường ID của cấp độ kỹ năng hiện tại. | ID của cấp độ kỹ năng hiện tại (current_skill_level_id) | [Code] |
| Tiến độ kỹ năng hiện tại | Current Skill Progress | `current_level_progress` | Tiến độ kỹ năng hiện tại của nhân viên. | Lấy giá trị tiến độ từ cấp độ kỹ năng hiện tại chia cho 100.0. | Tiến độ kỹ năng hiện tại (current_level_progress) | [Code] |
| Xác minh | Justification | `justification` | Nội dung xác minh kỹ năng. | Lấy từ trường xác minh. | Xác minh (justification) | [Code] |
| Trình tự tiến triển | Evolution Sequence | `evolution_sequence` | Trình tự tiến triển | Lấy từ trường evolution_sequence trong view. Nếu level_progress của cấp độ kỹ năng hiện tại lớn nhất là 1, nhỏ hơn là 3, nếu cấp độ trước đó là NULL thì là 2, và nếu bằng nhau thì là 4. | Trình tự tiến triển (evolution_sequence) | [Code] |
| Tiến triển | Evolution | `evolution` | Tiến triển | Lấy từ trường evolution trong view. Nếu level_progress của cấp độ kỹ năng lừa lớn hơn cấp độ trước đó thì là 'improvement', nếu nhỏ hơn thì là 'decline', nếu cấp độ trước đó là NULL thì là 'just__added', | [?] | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Số dư đầu kỳ: Không có dòng tổng riêng.
Số dư cuối kỳ: Không có dòng tổng riêng.
Dòng tổng: Không có dòng tổng riêng.

## 9. Ví dụ
| Nhân viên | Công ty | Phòng ban | Kỹ năng | Loại kỹ năng | Cấp độ kỹ năng trước đó | Tiến độ kỹ năng trước đó | Cấp độ kỹ năng hiện tại | Tiến độ kỹ năng hiện tại | Xác minh | Trình tự tiến triển | Tiến triển |
|---|---|---|---|---|---|---|---|---|---|---|---|
| NV001 | CO01 | Phòng IT | Kỹ năng A | Kỹ năng cứng | L1 | 0.5 | L2 | 0.8 | Đã hoàn thành | 1 | improvement |
| NV002 | CO01 | Phòng HR | Kỹ năng B | Kỹ năng mềm | L1 | 0.5 | L1 | 0.5 | Đang thực hiện | 4 | - |
| NV003 | CO01 | Phòng Sale | Kỹ năng C | Kỹ năng cứng | NULL | - | L1 | 0.3 | Mới bắt đầu | 2 | just__added |
| NV004 | CO01 | Phòng IT | Kỹ năng A | Kỹ năng cứng | L2 | 0.8 | L1 | 0.2 | Cần đào tạo lại | 3 | decline |

Kiểm tra phép tính:
0.5 (Tiến độ kỹ năng trước đó) + 0.3 (Tiến độ kỹ năng hiện tại) = 0.8 (Tổng tiến độ)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Đánh giá → Báo cáo → Tiến triển kỹ năng | Không gắn nhóm riêng, theo quyền xem mục cha |

Báo cáo đọc dữ liệu bằng truy vấn trực tiếp; quyền xem từng bản ghi không được kiểm tra lại. [Code]

## 12. Hỏi đáp
#### Cột Tiến độ kỹ năng trước đó lấy từ đâu?
Lấy giá trị tiến độ từ cấp độ kỹ năng trước đó chia cho 100.0. Nguồn: Tiến độ kỹ năng trước đó. Xem mục 7.

#### Cột Tiến độ kỹ năng hiện tại lấy từ đâu?
Lấy giá trị tiến độ từ cấp độ kỹ năng hiện tại chia cho 100.0. Nguồn: Tiến độ kỹ năng hiện tại. Xem mục 7.

#### Cột Trình tự tiến triển lấy từ đâu?
Lấy từ trường evolution_sequence trong view. Nếu level_progress của cấp độ kỹ năng hiện tại lớn nhất là 1, nhỏ hơn là 3, nếu cấp độ trước đó là NULL thì là 2, và nếu bằng nhau thì là 4. Nguồn: Trình tự tiến triển. Xem mục 7.

#### Cột Cấp độ kỹ năng trước đó lấy từ đâu?
Lấy từ trường ID của cấp độ kỹ năng trước đó. Nguồn: ID của cấp độ kỹ năng trước đó. Xem mục 7.

#### Cột Cấp độ kỹ năng hiện tại lấy từ đâu?
Lấy từ trường ID của cấp độ kỹ năng hiện tại. Nguồn: ID của cấp độ kỹ năng hiện tại. Xem mục 7.

#### Vì sao báo cáo thiếu dòng tổng và số dư cuối kỳ?
Báo cáo không có dòng tổng riêng cho số dư đầu kỳ, số dư cuối kỳ và dòng tổng. Người dùng cần sử dụng bộ lọc và nhóm theo các trường ở mục 7 để phân tích dữ liệu.

#### Vì sao báo cáo không có màn hình chọn điều kiện riêng?
Báo cáo mở dạng phân tích, sử dụng ô tìm kiếm, bộ lọc và nhóm theo các trường ở mục 7.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Nhân sự & Lương](../menus/nhan_su_luong.md)
