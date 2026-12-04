---
title: In bảng tính chi phí làm thêm giờ
linh_vuc: Nhân sự & Lương
loai: bao_cao
bao_cao: -
report_id: cc1_hr_overtime:action_print_overtime_cost_sheet
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# In bảng tính chi phí làm thêm giờ

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo dùng để lập bảng tính chi phí làm thêm giờ cho nhân viên. Bộ phận Nhân sự và Lương sử dụng báo cáo này để quản lý và chi trả lương tăng ca. Dữ liệu được trích xuất từ các bản ghi kế hoạch làm việc ngoài giờ của nhân viên.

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
*   Hệ thống sinh ra các dòng dựa trên danh sách nhân viên trong kế hoạch.
*   Các dòng con được lọc dựa trên tên quy tắc làm thêm giờ (ví dụ: TC 150%, TC 210%,...).
*   Báo cáo không có bộ lọc.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bao gồm tiêu đề và các hàng tiêu đề cột. Các ô gộp được thiết lập để nhóm các cột dữ liệu liên quan.

#### Phần thân
Phần thân báo cáo hiển thị các dòng dữ liệu dựa trên danh sách bản ghi được chọn. Thứ tự hiển thị tuân theo thứ tự của chứng từ được chọn. Báo cáo gồm 16 cột dữ liệu:
1. STT
2. Mã NV
3. Họ tên
4. Phòng ban
5. Chức danh
6. Ngày
7. Thứ
8. Giờ làm việc ngoài giờ (kế hoạch) / Từ
9. Giờ làm việc ngoài giờ (kế hoạch) / Đến
10. 150,00% / Làm việc thêm giờ vào ban ngày của các ngày trong tuần
11. 210,00% / Làm việc thêm giờ vào ban đêm các ngày trong tuần mà CÓ làm thêm giờ vào ban ngày của ngày đó (Thời gian 22:00 đến 06:00)
12. 200,00% / Làm việc thêm giờ vào ban ngày của các ngày nghỉ hàng tuần/ Làm việc thêm giờ vào ban đêm các ngày trong tuần mà KHÔNG làm thêm giờ vào ban ngày của ngày đó (Thời gian 22:00 đến 06:00)
13. 270,00% / Làm việc thêm giờ vào ban đêm của các ngày nghỉ hàng tuần (Thời gian 22:00 đến 06:00)
14. 300,00% / Làm việc thêm giờ vào ban ngày của các ngày nghỉ lễ có hưởng lương
15. 390,00% / Làm việc thêm giờ vào ban đêm các ngày nghỉ lễ có hưởng lương (Thời gian 22:00 đến 06:00)
16. Tổng tiền tăng ca thực tế

> **Lưu ý:** Các trường Mã NV, Họ tên, Phòng ban và Chức danh được lấy từ danh sách nhân viên liên kết với bản ghi. Nếu một bản ghi có nhiều hơn một nhân viên, hệ thống sẽ báo lỗi hoặc không hiển thị dữ liệu.

#### Phần cuối
Báo cáo không có dòng tổng.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| STT | - | `idx+1` | Số thứ tự của bản ghi. | Lấy từ chỉ số của vòng lặp cộng 1. | Số thứ tự (idx+1) | [Code] |
| Mã NV | - | `doc.employee_ids.code` | Mã nhân viên. | Lấy từ trường Mã nhân viên (employee_ids.code) của bản ghi. | Mã nhân viên (employee_ids.code) | [Code] |
| Họ tên | - | `doc.employee_ids.name` | Họ tên của nhân viên. | Lấy từ trường Họ tên (employee_ids.name) của bản ghi. | Họ tên (employee_ids.name) | [Code] |
| Phòng ban | - | `doc.employee_ids.department_id.name` | Phòng ban của nhân viên. | Lấy từ trường Phòng ban (employee_ids.department_id.name) của bản ghi. | Phòng ban (employee_ids.department_id.name) | [Code] |
| Chức danh | - | `doc.employee_ids.job_id.name` | Hiển thị chức danh của nhân viên. | Lấy từ tên của công việc liên kết với danh sách nhân viên. | Chức danh (doc.employee_ids.job_id.name) | [Code] |
| Ngày | - | `data._tools_.format_date(doc.date)` | Ngày lập kế hoạch làm thêm giờ | Lấy từ trường Ngày của bản ghi | Ngày (doc.date) | [Code] |
| Thứ | - | `doc.date.weekday() == 6 and 'CN' or doc.date.weekday() + 2` | Hiển thị ngày trong tuần của ngày làm thêm giờ. | Nếu ngày làm thêm giờ là Chủ Nhật, hệ thống hiển thị 'CN'. Nếu là ngày thường, hệ thống cộng thêm 2 đơn vị để quy đổi thành thứ trong tuần. | Ngày làm thêm giờ (doc.date.weekday() == 6 and 'CN' or doc.date.weekday() + 2) | [Code] |
| Giờ làm việc ngoài giờ (kế hoạch) / Từ | - | `data._tools_.format_duration(doc.time_start)` | [?] | [?] | [?] | [?] |
| Giờ làm việc ngoài giờ (kế hoạch) / Đến | - | `data._tools_.format_duration(doc.time_end)` | Cho biết thời điểm kết thúc của kế hoạch làm việc ngoài giờ. | Lấy giá trị từ trường time_end và định dạng theo kiểu duration. | Giờ làm việc ngoài giờ (kế hoạch) / Đến (time_end) | [Code] |
| 150,00% / Làm việc thêm giờ vào ban ngày của các ngày trong tuần | - | `sum([doc.line_ids.filtered(lambda x: x.rule_code_id.name == 'TC 150%').actual_hours])` | Cho biết tổng số giờ làm thêm vào ban ngày trong tuần. | Lọc các dòng có rule_code_id.name là 'TC 150%' và tính tổng actual_hours. | Làm việc thêm giờ vào ban ngày của các ngày trong tuần (actual_hours) | [Code] |
| 210,00% / Làm việc thêm giờ vào ban đêm các ngày trong tuần mà CÓ làm thêm giờ vào ban ngày của ngày đó (Thời gian 22:00 đến 06:00) | - | `sum([doc.line_ids.filtered(lambda x: x.rule_code_id.name == 'TC 210%').actual_hours])` | Cho biết tổng số giờ làm thêm vào ban đêm trong tuần khi có làm thêm giờ vào ban ngày. | Lọc các dòng có rule_code_id.name là 'TC 210%' và tính tổng actual_hours. | Làm việc thêm giờ vào ban đêm các ngày trong tuần mà CÓ làm thêm giờ vào ban ngày của ngày đó (Thời gian 22:00 đến 06:00) (actual_hours) | [Code] |
| 200,00% / Làm việc thêm giờ vào ban ngày của các ngày nghỉ hàng tuần/ Làm việc thêm giờ vào ban đêm các ngày trong tuần mà KHÔNG làm thêm giờ vào ban ngày của ngày đó (Thời gian 22:00 đến 06:00) | - | `sum([doc.line_ids.filtered(lambda x: x.rule_code_id.name == 'TC 200%').actual_hours])` | Cho biết tổng số giờ làm thêm vào ban ngày của ngày nghỉ hoặc ban đêm khi không có làm thêm vào ban ngày. | Lọc các dòng có rule_code_id.name là 'TC 200%' và tính tổng actual_hours. | Làm việc thêm giờ vào ban ngày của các ngày nghỉ hàng tuần/ Làm việc thêm giờ vào ban đêm các ngày trong tuần mà KHÔNG làm thêm giờ vào ban ngày của ngày đó (Thời gian 22:00 đến 06:00) (actual_hours) | [Code] |
| 270,00% / Làm việc thêm giờ vào ban đêm của các ngày nghỉ hàng tuần (Thời gian 22:00 đến 06:00) | - | `sum([doc.line_ids.filtered(lambda x: x.rule_code_id.name == 'TC 270%').actual_hours])` | Cột cho biết số giờ làm việc thêm giờ vào ban đêm của các ngày nghỉ hàng tuần. | Tính tổng số giờ thực tế từ các dòng dữ liệu có tên quy định là 'TC 270%'. | Số giờ làm việc thêm giờ vào ban đêm của các ngày nghỉ hàng tuần (actual_hours) | [Code] |
| 300,00% / Làm việc thêm giờ vào ban ngày của các ngày nghỉ lễ có hưởng lương | - | `sum([doc.line_ids.filtered(lambda x: x.rule_code_id.name == 'TC 300%').actual_hours])` | Cột cho biết số giờ làm việc thêm giờ vào ban ngày của các ngày nghỉ lễ có hưởng lương. | Tính tổng số giờ thực tế từ các dòng dữ liệu có tên quy định là 'TC 300%'. | Số giờ làm việc thêm giờ vào ban ngày của các ngày nghỉ lễ có hưởng lương (actual_hours) | [Code] |
| 390,00% / Làm việc thêm giờ vào ban đêm các ngày nghỉ lễ có hưởng lương (Thời gian 22:00 đến 06:00) | - | `sum([doc.line_ids.filtered(lambda x: x.rule_code_id.name == 'TC 390%').actual_hours])` | Cột cho biết số giờ làm việc thêm giờ vào ban đêm các ngày nghỉ lễ có hưởng lương. | Tính tổng số giờ thực tế từ các dòng dữ liệu có tên quy định là 'TC 390%'. | Số giờ làm việc thêm giờ vào ban đêm các ngày nghỉ lễ có hưởng lương (actual__hours) | [Code] |
| Tổng tiền tăng ca thực tế | - | `doc.actual_overtime_pay or 0` | Cột cho biết tổng tiền tăng ca thực tế. | Lấy giá trị từ trường tiền tăng ca thực tế. | Tổng tiền tăng ca thực tế (actual_overtime_pay) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| STT | Mã NV | Họ tên | Phòng ban | Chức danh | Ngày | Thứ | Giờ làm việc ngoài giờ (kế hoạch) / Từ | Giờ làm việc ngoài giờ (kế hoạch) / Đến | 150,00% | 210,00% | 200,00% | 270,00% |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | NV001 | Nguyễn Văn A | Nhân sự | Nhân viên | 2023-10-25 | 4 | 08:00 | 10:00 | 2 | 0 | 0 | 0 |
| 2 | NV002 | Trần Thị B | Sản xuất | Kỹ thuật viên | 2023-10-28 | CN | 18:00 | 21:00 | 0 | 0 | 3 | 0 |
| 3 | NV003 | Lê Văn C | Kinh doanh | Đại diện | 2023-10-29 | 2 | 20:00 | 23:00 | 0 | 0 | 0 | 3 |

Phép tính kiểm tra:
0 + 3 = 3

> **Lưu ý:**
> Các giá trị trong cột 150,00%, 210,00%, 200,00% và 270,00% là tổng số giờ thực tế (actual_hours) dựa trên quy tắc loại hình làm thêm giờ tương ứng.
> Các giá trị trong cột Giờ làm việc ngoài giờ (kế hoạch) / Từ và Đến được định dạng theo kiểu thời lượng (duration).
> Giá trị tại cột Thứ hiển thị 'CN' cho ngày Chủ Nhật và số thứ tự quy đổi cho các ngày khác.

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột STT lấy từ đâu?
Lấy từ chỉ số của vòng lặp cộng 1. Nguồn: Số thứ tự (idx+1). Xem mục 7.

#### Cột Mã NV lấy từ đâu?
Lấy từ trường Mã nhân viên (employee_ids.code) của bản ghi. Nguồn: Mã nhân viên. Xem mục 7.

#### Cột Họ tên lấy từ đâu?
Lấy từ trường Họ tên (employee_ids.name) của bản ghi. Nguồn: Họ tên. Xem mục 7.

#### Cột Phòng ban lấy từ đâu?
Lấy từ trường Phòng ban (employee_ids.department_id.name) của bản ghi. Nguồn: Phòng ban. Xem mục 7.

#### Cột Chức danh lấy từ đâu?
Lấy từ tên của công việc liên kết với danh sách nhân viên. Nguồn: Chức danh. Xem mục 7.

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
