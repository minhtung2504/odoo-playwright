---
title: Chi tiết nghỉ
linh_vuc: Nhân sự & Lương
loai: bao_cao
bao_cao: -
report_id: xb_hr_holidays:hr.leave.detail
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Chi tiết nghỉ

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Ngày nghỉ → Báo cáo → Chi tiết nghỉ.
- Ai mở được: theo quyền xem mục cha.
- Loại: Phân tích (SQL view).

## 1. Báo cáo dùng để làm gì
Báo cáo Chi tiết nghỉ giúp bộ phận Nhân sự theo dõi lịch sử nghỉ phép của nhân viên theo từng ngày. Báo cáo lấy dữ liệu từ các bản ghi trong hệ thống nghỉ phép của nhân viên.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Ngày nghỉ → Báo cáo → Chi tiết nghỉ | Không gắn nhóm riêng, theo quyền xem mục cha |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng bảng phân tích và hỗ trợ các bộ lọc tìm kiếm. Người dùng có thể xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
Báo cáo mở dạng phân tích: dùng ô tìm kiếm, bộ lọc và nhóm theo các trường ở mục 7. Không có màn hình chọn điều kiện riêng.

## 5. Dữ liệu nào được đưa vào
Dữ liệu được đưa vào báo cáo bao gồm:
- Dữ liệu lấy từ các bản ghi trong danh mục Nghỉ phép.
- Các bản ghi phải có thông tin Nhân viên được gán đầy đủ.
- Hệ thống lấy dữ liệu từ các trường: Loại nghỉ, Trạng thái, Ngày bắt đầu, Ngày kết thúc, Số ngày, Số giờ, Nhân viên, Phòng ban và Ngày cụ thể.
- Dữ liệu được phân tách theo từng ngày trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc của mỗi bản ghi nghỉ phép.
- Các bản ghi không có Nhân viên sẽ bị loại bỏ khỏi báo cáo.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Chi tiết nghỉ hiển thị danh sách các ngày nghỉ của nhân viên dựa trên dữ liệu từ loại nghỉ và trạng thái nghỉ.

Báo cáo được chia thành các cột thông tin bao gồm:
*   Số thứ tự: Định danh dòng trong báo cáo.
*   ID đơn nghỉ: Liên kết đến đơn nghỉ cụ thể.
*   Loại nghỉ: Loại hình nghỉ phép.
*   Trạng thái: Tình trạng phê duyệt của đơn nghỉ.
*   Từ ngày: Ngày bắt đầu nghỉ.
*   Đến ngày: Ngày kết thúc nghỉ.
*   Số ngày: Tổng số ngày nghỉ.
*   Số giờ: Tổng số giờ nghỉ.
*   Nhân viên: Người đăng ký nghỉ.
*   Bộ phận: Đơn vị công tác của nhân viên.
*   Ngày: Ngày phát sinh trong khoảng thời gian nghỉ.

Dữ liệu được sắp xếp theo thứ tự: ID đơn nghỉ, sau đó đến Từ ngày và Đến ngày.

Báo cáo không có dòng tổng.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Nhân viên | Employee | `employee_id` | [?] | [?] | [?] | [?] |
| Phòng ban | Department | `department_id` | [?] | [?] | [?] | [?] |
| Ngày bắt đầu | Date From | `date_from` | [?] | [?] | [?] | [?] |
| Ngày kết thúc | Date To | `date_to` | [?] | [?] | [?] | [?] |
| Ngày | Date | `date` | [?] | [?] | [?] | [?] |
| Ngày | Days | `duration_days` | [?] | Lấy từ trường number_of_days của bản ghi nghỉ | Số ngày nghỉ (number_of_days) | [Code] |
| Giờ | Hours | `duration_hours` | [?] | [?] | Số giờ nghỉ (number_of_hours) | [Code] |
| Nghỉ | Time Off | `leave_id` | [?] | Lấy từ trường id của bản ghi nghỉ | ID của đơn nghỉ (id) | [Code] |
| Kiểu Nghỉ | Time Off Type | `leave_type_id` | [?] | Lấy từ trường holiday_status_id của bản ghi nghỉ | Loại hình thức nghỉ (holiday_status_id) | [Code] |
| Chế độ | Mode | `holiday_type` | [?] | Lấy từ trường holiday_type của bản ghi nghỉ | Chế độ nghỉ (holiday_type) | [Code] |
| Tình trạng | Status | `state` | Cho biết tình trạng của đơn nghỉ phép. | Lấy từ trường state của bản ghi. | Tình trạng (state) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Mức tin cậy: [Code]

### Chi tiết nghỉ

Báo cáo Chi tiết nghỉ cung cấp thông tin chi tiết về các đơn nghỉ phép của nhân viên trong một khoảng thời gian cụ thể. Báo cáo hiển thị các thông tin như nhân viên, phòng ban, ngày bắt đầu, ngày kết thúc, số ngày nghỉ và số giờ nghỉ.

Đường dẫn menu: Ngày nghỉ → Báo cáo → Chi tiết nghỉ

#### Các cột hiển thị

| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Nhân viên | Employee | `employee_id` | chưa xác định [?] | chưa xác định [?] | chưa xác định [?] | chưa xác định [?] |
| Phòng ban | Department | `department_id` | chưa xác định [?] | chưa xác định [?] | chưa xác định [?] | chưa xác định [?] |
| Ngày bắt đầu | Date From | `date_from` | chưa xác định [?] | chưa xác định [?] | chưa xác định [?] | chưa xác định [?] |
| Ngày kết thúc | Date To | `date_to` | chưa xác định [?] | chưa xác định [?] | chưa xác định [?] | chưa xác định [?] |
| Ngày | Date | `date` | chưa xác định [?] | chưa xác định [?] | chưa xác định [?] | chưa xác định [?] |
| Ngày | Days | `duration_days` | Số ngày nghỉ (number_of_days) | Lấy từ trường number_of_days của bản ghi nghỉ | Số ngày nghỉ (number_of_days) | [Code] |
| Giờ | Hours | `duration_hours` | chưa xác định [?] | chưa xác định [?] | Số giờ nghỉ (number_of_hours) | [Code] |
| Nghỉ | Time Off | `leave_id` | chưa xác định [?] | Lấy từ trường id của bản ghi nghỉ | ID của đơn nghỉ (id) | [Code] |
| Kiểu Nghỉ | Time Off Type | `leave_type_id` | chưa xác định [?] | Lấy từ trường holiday_status_id của bản ghi nghỉ | Loại hình thức nghỉ (holiday_status_id) | [Code] |
| Chế độ | Mode | `holiday_type` | chưa xác định [?] | Lấy từ trường holiday_type của bản ghi nghỉ | Chế độ nghỉ (holiday_type) | [Code] |
| Tình trạng | Status | `state` | Cho biết tình trạng của đơn nghỉ phép. | Lấy từ trường state của bản ghi. | Tình trạng (state) | [Code] |

#### Ví dụ

Ví dụ số liệu minh họa cho báo cáo Chi tiết nghỉ.

Dữ liệu gốc:
| Nhân viên | Ngày | Ngày | Kiểu Nghỉ | Chế độ | Tình trạng |
|---|---|---|---|---|---|
| Nguyễn Văn A | 01/01/2024 | 01/01/2024 | Nghỉ lễ | Trả lương | Đã duyệt |
| Trần Thị B | 02/01/2024 | 02/01/2024 | Nghỉ phép | Không lương | Đã duyệt |
| Lê Văn C | 03/01/2024 | 03/01/2024 | Nghỉ phép | Trả lương | Đã duyệt |

Kết quả thay đổi theo bộ lọc:

| Bộ lọc (Ngày bắt đầu - Ngày kết thúc) | Nhân viên | Ngày | Ngày | Kiểu Nghỉ | Chế độ | Tình trạng |
|---|---|---|---|---|---|---|
| 01/01/2024 - 01/01/2024 | Nguyễn Văn A | 01/01/2024 | 01/01/2024 | Nghỉ lễ | Trả lương | Đã duyệt |
| 01/01/2024 - 03/01/2024 | Nguyễn Văn A | 01/01/2024 | 01/01/2024 | Nghỉ lễ | Trả lương | Đã duyệt |
| | Trần Thị B | 02/01/2024 | 02/01/2024 | Nghỉ phép | Không lương | Đã duyệt |
| | Lê Văn C | 03/01/2024 | 03/01/2024 | Nghỉ phép | Trả lương | Đã duyệt |

Kiểm tra phép tính:
1 + 1 = 2 (Số ngày nghỉ của Nguyễn Văn A là 1 ngày)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Ngày nghỉ → Báo cáo → Chi tiết nghỉ | Không gắn nhóm riêng, theo quyền xem mục cha |

Báo cáo đọc dữ liệu bằng truy vấn trực tiếp; quyền xem từng bản ghi không được kiểm tra lại. [Code]

## 12. Hỏi đáp
#### Cột Ngày lấy từ đâu?
Lấy từ trường number_of_days của bản ghi nghỉ. Nguồn: Số ngày nghỉ. Xem mục 7.

#### Cột Nghỉ lấy từ đâu?
Lấy từ trường id của bản ghi nghỉ. Nguồn: ID của đơn nghỉ (id). Xem mục 7.

#### Cột Kiểu Nghỉ lấy từ đâu?
Lấy từ trường holiday_status_id của bản ghi nghỉ. Nguồn: Loại hình thức nghỉ. Xem mục 7.

#### Cột Chế độ lấy từ đâu?
Lấy từ trường holiday_type của bản ghi nghỉ. Nguồn: Chế độ nghỉ. Xem mục 7.

#### Cột Tình trạng lấy từ đâu?
Lấy từ trường state của bản ghi. Nguồn: Tình trạng (state). Xem mục 7.

#### Cần lưu ý gì khi dùng báo cáo này (HT-NS-126)?
Truy vấn báo cáo không lọc theo công ty. Dữ liệu báo cáo hiển thị sai công ty hoặc trùng lặp dữ liệu giữa các công ty. Xem mục 13.

#### Vì sao báo cáo Chi tiết nghỉ không có dòng tổng riêng?
Hệ thống không thiết lập dòng tổng riêng cho báo cáo này.

#### Vì sao báo cáo hiển thị các dòng dữ liệu khác nhau khi thay đổi bộ lọc?
Báo cáo sử dụng ô tìm kiếm, bộ lọc và nhóm theo các trường tại mục 7 để hiển thị dữ liệu.

## 13. Đánh giá hiện trạng
| Mã | Phát hiện | Ảnh hưởng | Mức | Mức tin cậy |
|---|---|---|---|---|
| HT-NS-126 | Truy vấn báo cáo không lọc theo công ty | Dữ liệu báo cáo hiển thị sai công ty hoặc trùng lặp dữ liệu giữa các công ty | Cao | [Code] |

## 14. Xem thêm
- [Menu: Nhân sự & Lương](../menus/nhan_su_luong.md)
