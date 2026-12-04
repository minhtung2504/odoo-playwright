---
title: In bảng tính chi phí làm thêm giờ
linh_vuc: Nhân sự & Lương
loai: bao_cao
bao_cao: -
report_id: cc1_hr_overtime:action_print_overtime_cost_sheet
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# In bảng tính chi phí làm thêm giờ

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo dùng để lập bảng tính chi phí làm thêm giờ cho nhân viên. Bộ phận nhân sự và quản lý sử dụng báo cáo này để theo dõi và tổng hợp số liệu làm thêm giờ dựa trên dữ liệu từ các kế hoạch làm việc ngoài giờ.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: Excel (.xlsx). Chọn nhiều chứng từ thì gộp vào một file, mỗi chứng từ một dòng/khối. Bố cục lấy từ file mẫu overtime_cost_sheet_template.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Báo cáo này được trích xuất từ dữ liệu kế hoạch làm thêm giờ.

*   Dữ liệu được lấy từ mẫu kế hoạch làm thêm giờ.
*   Hệ thống duyệt qua danh sách các bản ghi trong mẫu kế hoạch làm thêm giờ để sinh ra các dòng dữ liệu.
*   Các dòng con trong danh sách được lọc dựa trên tên quy định để tính toán số giờ làm việc thêm cho từng loại (ví dụ: TC 150%, TC 210%,...).
*   Báo cáo không có bộ lọc.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Tiêu đề báo cáo là OVERTIME_COST_SHEET. Các hàng tiêu đề cột bao gồm:
- STT
- Mã NV
- Họ tên
- Phòng ban
- Chức danh
- Ngày
- Thứ
- Giờ làm việc ngoài giờ (kế hoạch) / Từ
- Giờ làm việc ngoài giờ (kế hoạch) / Đến
- 150,00% / Làm việc thêm giờ vào ban ngày của các ngày trong tuần
- 210,00% / Làm việc thêm giờ vào ban đêm các ngày trong tuần mà CÓ làm thêm giờ vào ban ngày của ngày đó (Thời gian 22:00 đến 06:00)
- 200,00% / Làm việc thêm giờ vào ban ngày của các ngày nghỉ hàng tuần/ Làm việc thêm giờ vào ban đêm các ngày trong tuần mà KHÔNG làm thêm giờ vào ban ngày của ngày đó (Thời gian 22:00 đến 06:00)
- 270,00% / Làm việc thêm giờ vào ban đêm của các ngày nghỉ hàng tuần (Thời gian 22:00 đến 06:00)
- 300,00% / Làm việc thêm giờ vào ban ngày của các ngày nghỉ lễ có hưởng lương
- 390,00% / Làm việc thêm giờ vào ban đêm các ngày nghỉ lễ có hưởng lương (Thời gian 22:00 đến 06:00)
- Tổng tiền tăng ca thực tế

#### Phần thân
Hệ thống lặp qua danh sách các bản ghi trong báo cáo để sinh dòng dữ liệu. Thứ tự dòng hiển thị theo thứ tự chứng từ được chọn. Các cột dữ liệu bao gồm:

| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
|---|---|---|---|---|---|
| STT | | `idx+1` | Số thứ tự | Số thứ tự tăng dần | `idx+1` |
| Mã NV | | `doc.employee_ids.code` | Mã nhân viên | Lấy mã của nhân viên | Mã nhân viên (`doc.employee_ids.code`) |
| Họ tên | | `doc.employee_ids.name` | Họ và tên | Lấy tên của nhân viên | Họ tên (`doc.employee_ids.name`) |
| Phòng ban | | `doc.employee_ids.department_id.name` | Phòng ban | Lấy tên phòng ban của nhân viên | Phòng ban (`doc.employee_ids.department_id.name`) |
| Chức danh | | `doc.employee_ids.job_id.name` | Chức danh | Lấy tên chức danh của nhân viên | Chức danh (`doc.employee_ids.job_id.name`) |
| Ngày | | `data._tools_.format_date(doc.date)` | Ngày làm việc | Định dạng ngày của bản ghi | Ngày (`doc.date`) |
| Thứ | | `doc.date.weekday() == 6 and 'CN' or doc.date.weekday() + 2` | Thứ trong tuần | Xác định thứ trong tuần (CN là 6) | Ngày (`doc.date`) |
| Giờ làm việc ngoài giờ (kế hoạch) / Từ | | `data._tools_.format_duration(doc.time_start)` | Giờ bắt đầu | Định dạng thời gian bắt đầu | Thời gian bắt đầu (`doc.time_start`) |
| Giờ làm việc ngoài giờ (kế hoạch) / Đến | | `data._tools_.format_duration(doc.time_end)` | Giờ kết thúc | Định dạng thời gian kết thúc | Thời gian kết thúc (`doc.time_end`) |
| 150,00% / Làm việc thêm giờ vào ban ngày của các ngày trong tuần | | `sum([doc.line_ids.filtered(lambda x: x.rule_code_id.name == 'TC 150%').actual_hours])` | Tổng giờ làm thêm 150% | Tổng số giờ thực tế của các dòng có quy tắc 'TC 150%' | Số giờ thực tế (`actual_hours`) |
| 210,00% / Làm việc thêm giờ vào ban đêm các ngày trong tuần mà CÓ làm thêm giờ vào ban ngày của ngày đó (Thời gian 22:00 đến 06:00) | | `sum([doc.line_ids.filtered(lambda x: x.rule_code_id.name == 'TC 210%').actual_hours])` | Tổng giờ làm thêm 210% | Tổng số giờ thực tế của các dòng có quy tắc 'TC 210%' | Số giờ thực tế (`actual_hours`) |
| 200,00% / Làm việc thêm giờ vào ban ngày của các ngày nghỉ hàng tuần/ Làm việc thêm giờ vào ban đêm các ngày trong tuần mà KHÔNG làm thêm giờ vào ban ngày của ngày đó (Thời gian 22:00 đến 06:00) | | `sum([doc.line_ids.filtered(lambda x: x.rule_code_id.name == 'TC 200%').actual_hours])` | Tổng giờ làm thêm 200% | Tổng số giờ thực tế của các dòng có quy tắc 'TC 200%' | Số giờ thực tế (`actual_hours`) |
| 270,00% / Làm việc thêm giờ vào ban đêm của các ngày nghỉ hàng tuần (Thời gian 22:00 đến 06:00) | | `sum([doc.line_ids.filtered(lambda x: x.rule_code_id.name == 'TC 270%').actual_hours])` | Tổng giờ làm thêm 270% | Tổng số giờ thực tế của các dòng có quy tắc 'TC 270%' | Số giờ thực tế (`actual_hours`) |
| 300,00% / Làm việc thêm giờ vào ban ngày của các ngày nghỉ lễ có hưởng lương | | `sum([doc.line_ids.filtered(lambda x: x.rule_code_id.name == 'TC 300%').actual_hours])` | Tổng giờ làm thêm 300% | Tổng số giờ thực tế của các dòng có quy tắc 'TC 300%' | Số giờ thực tế (`actual_hours`) |
| 390,00% / Làm việc thêm giờ vào ban đêm các ngày nghỉ lễ có hưởng lương (Thời gian 22:00 đến 06:00) | | `sum([doc.line_ids.filtered(lambda x: x.rule_code_id.name == 'TC 390%').actual_hours])` | Tổng giờ làm thêm 390% | Tổng số giờ thực tế của các dòng có quy tắc 'TC 390%' | Số giờ thực tế (`actual_hours`) |
| Tổng tiền tăng ca thực tế | | `doc.actual_overtime_pay or 0` | Tổng tiền | Lấy giá trị tiền tăng ca thực tế | Tiền tăng ca thực tế (`actual_overtime_pay`) |

> **Lưu ý:** Hệ thống sẽ báo lỗi nếu một bản ghi có nhiều hơn một nhân viên hoặc nhiều hơn một phòng ban gắn kèm vì dữ liệu yêu cầu là giá trị đơn lẻ.

#### Phần cuối
Mẫu in không có dòng tổng.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| STT | - | `idx+1` | [?] | [?] | [?] | [?] |
| Mã NV | - | `doc.employee_ids.code` | [?] | [?] | [?] | [?] |
| Họ tên | - | `doc.employee_ids.name` | [?] | [?] | [?] | [?] |
| Phòng ban | - | `doc.employee_ids.department_id.name` | [?] | [?] | [?] | [?] |
| Chức danh | - | `doc.employee_ids.job_id.name` | [?] | [?] | [?] | [?] |
| Ngày | - | `data._tools_.format_date(doc.date)` | Ngày thực hiện làm việc ngoài giờ. | Lấy từ trường ngày của bản ghi. | Ngày (doc.date) | [Code] |
| Thứ | - | `doc.date.weekday() == 6 and 'CN' or doc.date.weekday() + 2` | Thứ trong tuần của ngày làm việc ngoài giờ. | Kiểm tra nếu là Chủ Nhật thì trả về CN, nếu không thì cộng 2 vào số thứ. | Thứ (doc.date.weekday()) | [Code] |
| Giờ làm việc ngoài giờ (kế hoạch) / Từ | - | `data._tools_.format_duration(doc.time_start)` | Thời điểm bắt đầu làm việc ngoài giờ. | Lấy từ trường thời gian bắt đầu. | Giờ làm việc ngoài giờ (kế hoạch) / Từ (doc.time__start) | [Code] |
| Giờ làm việc ngoài giờ (kế hoạch) / Đến | - | `data._tools_.format_duration(doc.time_end)` | Thời điểm kết thúc làm việc ngoài giờ. | Lấy từ trường thời gian kết thúc. | Giờ làm việc ngoài giờ (kế hoạch) / Đến (doc.time_end) | [Code] |
| 150,00% / Làm việc thêm giờ vào ban ngày của các ngày trong tuần | - | `sum([doc.line_ids.filtered(lambda x: x.rule_code_id.name == 'TC 150%').actual_hours])` | Tổng số giờ làm việc thêm vào ban ngày của các ngày trong tuần. | Tính tổng số giờ thực tế từ các dòng có mã quy định là TC 150%. | 150,00% / Làm việc thêm giờ vào ban ngày của các ngày trong tuần (doc.line_ids.actual_hours) | [Code] |
| 210,00% / Làm việc thêm giờ vào ban đêm các ngày trong tuần mà CÓ làm thêm giờ vào ban ngày của ngày đó (Thời gian 22:00 đến 06:00) | - | `sum([doc.line_ids.filtered(lambda x: x.rule_code_id.name == 'TC 210%').actual_hours])` | [?] | [?] | [?] | [?] |
| 200,00% / Làm việc thêm giờ vào ban ngày của các ngày nghỉ hàng tuần/ Làm việc thêm giờ vào ban đêm các ngày trong tuần mà KHÔNG làm thêm giờ vào ban ngày của ngày đó (Thời gian 22:00 đến 06:00) | - | `sum([doc.line_ids.filtered(lambda x: x.rule_code_id.name == 'TC 200%').actual_hours])` | [?] | [?] | [?] | [?] |
| 270,00% / Làm việc thêm giờ vào ban đêm của các ngày nghỉ hàng tuần (Thời gian 22:00 đến 06:00) | - | `sum([doc.line_ids.filtered(lambda x: x.rule_code_id.name == 'TC 270%').actual_hours])` | [?] | [?] | [?] | [?] |
| 300,00% / Làm việc thêm giờ vào ban ngày của các ngày nghỉ lễ có hưởng lương | - | `sum([doc.line_ids.filtered(lambda x: x.rule_code_id.name == 'TC 300%').actual_hours])` | [?] | [?] | [?] | [?] |
| 390,00% / Làm việc thêm giờ vào ban đêm các ngày nghỉ lễ có hưởng lương (Thời gian 22:00 đến 06:00) | - | `sum([doc.line_ids.filtered(lambda x: x.rule_code_id.name == 'TC 390%').actual_hours])` | [?] | [?] | [?] | [?] |
| Tổng tiền tăng ca thực tế | - | `doc.actual_overtime_pay or 0` | Cột cho biết tổng tiền tăng ca thực tế. | Lấy giá trị từ trường thực tế hoặc trả về 0 nếu rỗng. | Tổng tiền tăng ca thực tế (actual_overtime_pay) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| STT | Mã NV | Họ tên | Phòng ban | Chức danh | Ngày | Thứ | Giờ làm việc ngoài giờ (kế hoạch) / Từ | Giờ làm việc ngoài giờ (kế hoạch) / Đến | 150,00% / Làm việc thêm giờ vào ban ngày của các ngày trong tuần | 210,00% / Làm việc thêm giờ vào ban đêm các ngày trong tuần mà CÓ làm thêm giờ vào ban ngày của ngày đó (Thời gian 22:00 đến 06:00) | 200,00% / Làm việc thêm giờ vào ban ngày của các ngày nghỉ hàng tuần/ Làm việc thêm giờ vào ban đêm các ngày trong tuần mà KHÔNG làm thêm giờ vào ban ngày của ngày đó (Thời gian 22:00 đến 06:00) | 270,00% / Làm việc thêm giờ vào ban đêm của các ngày nghỉ hàng tuần (Thời gian 22:00 đến 06:00) | 300,00% / Làm việc thêm giờ vào ban ngày của các ngày nghỉ lễ có hưởng lương | 390,00% / Làm việc thêm giờ vào ban đêm các ngày nghỉ lễ có hưởng lương (Thời gian 22:00 đến 06:00) | Tổng tiền tăng ca thực tế |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | NV001 | Nguyễn Văn A | Nhân sự | Nhân viên | 2023-10-25 | Tư | 18:00 | 20:00 | 2.0 | - | - | - | - | - | - | 100,000 |
| 2 | NV002 | Trần Thị B | Sản xuất | Công nhân | 2023-10-26 | Năm | 19:00 | 21:00 | 2.0 | - | - | - | - | - | - | 100,000 |
| 3 | NV003 | Lê Văn C | Kinh doanh | Đại diện | 2023-10-27 | Sáu | 18:00 | 20:00 | 2.0 | - | - | - | - | - | - | 100,000 |

Phép tính kiểm tra:
2.0 (Giờ làm việc ngoài giờ 150,00%) + 0.0 (Giờ làm việc ngoài giờ 210,00%) = 2.0 (Tổng số giờ làm việc thực tế của dòng 1).

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột Ngày lấy từ đâu?
Lấy từ trường ngày của bản ghi. Nguồn: Ngày. Xem mục 7.

#### Cột Thứ lấy từ đâu?
Kiểm tra nếu là Chủ Nhật thì trả về CN, nếu không thì cộng 2 vào số thứ. Nguồn: Thứ). Xem mục 7.

#### Cột Giờ làm việc ngoài giờ (kế hoạch) / Từ lấy từ đâu?
Lấy từ trường thời gian bắt đầu. Nguồn: Giờ làm việc ngoài giờ (kế hoạch) / Từ. Xem mục 7.

#### Cột Giờ làm việc ngoài giờ (kế hoạch) / Đến lấy từ đâu?
Lấy từ trường thời gian kết thúc. Nguồn: Giờ làm việc ngoài giờ (kế hoạch) / Đến. Xem mục 7.

#### Cột 150,00% / Làm việc thêm giờ vào ban ngày của các ngày trong tuần lấy từ đâu?
Tính tổng số giờ thực tế từ các dòng có mã quy định là TC 150%. Nguồn: 150,00% / Làm việc thêm giờ vào ban ngày của các ngày trong tuần. Xem mục 7.

#### Cần lưu ý gì khi dùng báo cáo này (HT-?)?
Mẫu in đọc thẳng giá trị trên danh sách có thể gồm nhiều bản ghi (10 ô). Chứng từ có từ 2 bản ghi con trở lên (ví dụ nhiều nhân viên, nhiều dòng) thì in bị lỗi; không có bản ghi con thì ô để trống. Xem mục 13.

#### Cần lưu ý gì khi dùng báo cáo này (HT-?)?
Mẫu in chọn dữ liệu theo tên viết cứng: TC 150%, TC 200%, TC 210%, TC 270%, TC 300%, TC 390%. Đổi tên danh mục (hoặc tên khác ngôn ngữ) thì cột tương ứng ra 0 mà không báo lỗi. Xem mục 13.

#### Vì sao báo cáo không có bộ lọc?
Báo cáo in theo chứng từ đang chọn.

#### Vì sao báo cáo không có dòng tổng riêng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
| Mã | Phát hiện | Ảnh hưởng | Mức | Mức tin cậy |
|---|---|---|---|---|
| HT-? | Mẫu in đọc thẳng giá trị trên danh sách có thể gồm nhiều bản ghi (10 ô) | Chứng từ có từ 2 bản ghi con trở lên (ví dụ nhiều nhân viên, nhiều dòng) thì in bị lỗi; không có bản ghi con thì ô để trống | Cao | [Code] |
| HT-? | Mẫu in chọn dữ liệu theo tên viết cứng: TC 150%, TC 200%, TC 210%, TC 270%, TC 300%, TC 390% | Đổi tên danh mục (hoặc tên khác ngôn ngữ) thì cột tương ứng ra 0 mà không báo lỗi | Trung bình | [Code] |

## 14. Xem thêm
- [Menu: Nhân sự & Lương](../menus/nhan_su_luong.md)
