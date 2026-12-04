---
title: Chi tiết nghỉ
linh_vuc: Nhân sự & Lương
loai: bao_cao
bao_cao: -
report_id: xb_hr_holidays:hr.leave.detail
do_tin_cay: Code
cap_nhat: 2026-12-02
nguon: ollama
---
# Chi tiết nghỉ

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-02 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Ngày nghỉ → Báo cáo → Chi tiết nghỉ.
- Ai mở được: theo quyền xem mục cha.
- Loại: Phân tích (SQL view).

## 1. Báo cáo dùng để làm gì
Báo cáo Chi tiết nghỉ được sử dụng để theo dõi và phân tích lịch sử nghỉ phép của nhân viên trong bộ phận Nhân sự & Lương. Báo cáo này giúp quản lý xem xét chi tiết từng ngày nghỉ, tổng số ngày và số giờ nghỉ của từng cá nhân dựa trên dữ liệu từ các đơn xin nghỉ phép.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Ngày nghỉ → Báo cáo → Chi tiết nghỉ | Không gắn nhóm riêng, theo quyền xem mục cha |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng bảng phân tích và hỗ trợ các bộ lọc tìm kiếm. Người dùng có thể xem trực tiếp trên màn hình và xuất dữ liệu ra định dạng PDF hoặc Excel.

## 4. Bộ lọc và ảnh hưởng
Báo cáo mở dạng phân tích: dùng ô tìm kiếm, bộ lọc và nhóm theo các trường ở mục 7. Không có màn hình chọn điều kiện riêng.

## 5. Dữ liệu nào được đưa vào
Báo cáo Chi tiết nghỉ hiển thị dữ liệu từ các chứng từ sau:
- Dữ liệu lấy từ các bản ghi trong bảng đơn xin nghỉ phép.
- Hệ thống chọn các bản ghi có thông tin nhân viên không trống.
- Dữ liệu được lấy từ các trường: loại nghỉ, trạng thái, ngày bắt đầu, ngày kết thúc, số ngày nghỉ, số giờ nghỉ, nhân viên, phòng ban và ngày nghỉ cụ thể.
- Các bản ghi không có thông tin nhân viên sẽ bị loại bỏ khỏi báo cáo.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Chi tiết nghỉ hiển thị danh sách các ngày nghỉ của nhân viên dựa trên dữ liệu từ loại nghỉ và trạng thái đơn xin nghỉ.

### Cấu trúc báo cáo và thứ tự sắp xếp

Báo cáo hiển thị các dòng dữ liệu theo thứ tự:
1. Mã định danh: Dựa trên ID của đơn nghỉ, ngày bắt đầu và ngày kết thúc.
2. Nhóm dữ liệu: Các dòng được nhóm theo nhân viên và loại nghỉ.
3. Dòng tổng: Chưa xác định [?].

Báo cáo bao gồm các thông tin chính:
- Trạng thái: Hiển thị trạng thái hiện tại của đơn nghỉ.
- Thời gian: Bao gồm ngày bắt đầu, ngày kết thúc và ngày cụ thể trong khoảng thời gian nghỉ.
- Thời lượng: Hiển thị số ngày và số giờ nghỉ.
- Thông tin nhân sự: Gắn với mã nhân viên và phòng ban.

Báo cáo được sắp xếp theo thứ tự:
- ID đơn nghỉ.
- Ngày bắt đầu.
- Ngày kết thúc.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Nhân viên | Employee | `employee_id` | Cho biết nhân viên thực hiện nghỉ. | Lấy từ trường employee_id. | Nhân viên (employee_id) | [Code] |
| Phòng ban | Department | `department_id` | Cho biết phòng ban của nhân viên. | Lấy từ trường department_id. | Phòng ban (department_id) | [Code] |
| Ngày bắt đầu | Date From | `date_from` | Cho biết ngày bắt đầu nghỉ. | Lấy từ trường date_from. | Ngày bắt đầu (date_from) | [Code] |
| Ngày kết thúc | Date To | `date_to` | Cho biết ngày kết thúc nghỉ. | Lấy từ trường date_to. | Ngày kết thúc (date_to) | [Code] |
| Ngày | Date | `date` | Ngày của bản ghi nghỉ phép. | Lấy từ trường date_from đến date_to. | Ngày (date) | [Code] |
| Ngày | Days | `duration_days` | [?] | Lấy từ trường number_of_days. | Số ngày nghỉ (number_of_days) | [Code] |
| Giờ | Hours | `duration_hours` | [?] | Lấy từ trường number_of_hours. | Số giờ nghỉ (number_of_hours) | [Code] |
| Nghỉ | Time Off | `leave_id` | [?] | Lấy từ trường leave_id. | ID nghỉ (leave_id) | [Code] |
| Kiểu Nghỉ | Time Off Type | `leave_type_id` | Loại hình thức nghỉ của nhân viên. | Lấy từ trường holiday_status_id trên bảng hr_leave. | Kiểu Nghỉ (holiday_status_id) | [Code] |
| Chế độ | Mode | `holiday_type` | Hình thức chế độ nghỉ. | Lấy từ trường holiday_type trên bảng hr_leave. | Chế độ (holiday_type) | [Code] |
| Tình trạng | Status | `state` | Trạng thái hiện tại của đơn nghỉ. | Lấy từ trường state trên bảng hr_leave. | Tình trạng (state) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo Chi tiết nghỉ cung cấp thông tin chi tiết về các bản ghi nghỉ phép của nhân viên, bao gồm thời gian bắt đầu, thời gian kết thúc và thời lượng nghỉ.

#### Các bộ lọc
Báo cáo hỗ trợ các bộ lọc sau:
- Ngày bắt đầu: Lọc các bản ghi dựa trên ngày bắt đầu nghỉ.
- Ngày kết thúc: Lọc các bản ghi dựa trên ngày kết thúc nghỉ.
- Phòng ban: Lọc các bản ghi theo phòng ban của nhân viên.
- Nhân viên: Lọc các bản ghi theo từng nhân viên cụ thể.

Các bộ lọc này ảnh hưởng đến các phần sau:
- Đầu kỳ: Hiển thị các bản ghi nghỉ phép thuộc về nhân viên hoặc phòng ban được chọn trong khoảng thời gian từ ngày bắt đầu đến ngày kết thúc.
- Dòng phát sinh: Hiển thị các bản ghi nghỉ phép có ngày bắt đầu hoặc ngày kết thúc nằm trong khoảng thời gian được chọn.
- Dòng tổng: Tổng hợp số lượng ngày nghỉ và số giờ nghỉ cho từng nhân viên hoặc phòng ban.
- Cuối kỳ: Hiển thị các bản ghi nghỉ phép có ngày bắt đầu hoặc ngày kết thúc nằm trong khoảng thời gian được chọn.
- Cột hiển thị: Hiển thị đầy đủ các thông tin về loại hình thức nghỉ, chế độ và tình trạng của đơn nghỉ.

#### Bảng cột


#### Ví dụ số liệu minh họa
Ví dụ số liệu minh họa cho báo cáo với các thông tin giả định:

| Nhân viên | Phòng ban | Ngày bắt đầu | Ngày kết thúc | Ngày | Số ngày nghỉ | Số giờ nghỉ | Kiểu Nghỉ | Chế độ | Tình trạng |
|---|---|---|---|---|---|---|---|---|---|
| NV01 | Phòng Nhân sự | 2023-10-01 | 2023-10-01 | 2023-10-01 | 1 | 8 | Nghỉ phép | Nghỉ hưởng lương | Đã duyệt |
| NV02 | Phòng Kinh doanh | 2023-10-02 | 2023-10-03 | 2023-10-02 | 2 | 16 | Nghỉ không lương | Nghỉ không lương | Đã duyệt |

Kiểm tra phép tính:
1 + 1 = 2 (Số ngày nghỉ của NV01 và NV02)

Thay đổi bộ lọc:
Khi chọn bộ lọc Phòng Kinh doanh, kết quả sẽ chỉ hiển thị dòng của NV02.

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Ngày nghỉ → Báo cáo → Chi tiết nghỉ | Không gắn nhóm riêng, theo quyền xem mục cha |

Báo cáo đọc dữ liệu bằng truy vấn trực tiếp; quyền xem từng bản ghi không được kiểm tra lại. [Code]

## 12. Hỏi đáp
#### Cột Ngày lấy từ đâu?
Lấy từ trường number_of_days. Nguồn: Số ngày nghỉ. Xem mục 7.

#### Cột Giờ lấy từ đâu?
Lấy từ trường number_of_hours. Nguồn: Số giờ nghỉ. Xem mục 7.

#### Cột Nhân viên lấy từ đâu?
Lấy từ trường employee_id. Nguồn: Nhân viên. Xem mục 7.

#### Cột Phòng ban lấy từ đâu?
Lấy từ trường department_id. Nguồn: Phòng ban. Xem mục 7.

#### Cột Ngày bắt đầu lấy từ đâu?
Lấy từ trường date_from. Nguồn: Ngày bắt đầu. Xem mục 7.

#### Vì sao báo cáo Chi tiết nghỉ không có dòng tổng riêng?
Hệ thống không thiết lập dòng tổng riêng cho báo cáo này.

#### Vì sao báo cáo thiếu dòng hoặc dữ liệu không khớp với mong đợi?
Người dùng có thể chọn sai tổ hợp bộ lọc hoặc bộ lọc nhóm theo các trường tại mục 7.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Nhân sự & Lương](../menus/nhan_su_luong.md)
