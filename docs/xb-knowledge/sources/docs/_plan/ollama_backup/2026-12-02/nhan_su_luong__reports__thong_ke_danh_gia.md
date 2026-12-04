---
title: Thống kê đánh giá
linh_vuc: Nhân sự & Lương
loai: bao_cao
bao_cao: -
report_id: xb_hr_appraisal:hr.appraisal.report
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Thống kê đánh giá

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Đánh giá → Báo cáo → Phân tích Đánh giá.
- Ai mở được: theo quyền xem mục cha.
- Loại: Phân tích (SQL view).

## 1. Báo cáo dùng để làm gì
Báo cáo Thống kê đánh giá dùng để phân tích tình trạng đánh giá nhân sự theo thời gian và bộ phận. Bộ phận nhân sự sử dụng báo cáo này để theo dõi tiến độ và thời hạn hoàn thành đánh giá. Dữ liệu báo cáo được tổng hợp từ các bản ghi đánh giá nhân sự.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Đánh giá → Báo cáo → Phân tích Đánh giá | Không gắn nhóm riêng, theo quyền xem mục cha |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng bảng phân tích và hỗ trợ xem dưới dạng biểu đồ, bảng xoay. Người dùng có thể xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
Báo cáo mở dạng phân tích: dùng ô tìm kiếm, bộ lọc và nhóm theo các trường ở mục 7. Không có màn hình chọn điều kiện riêng.

## 5. Dữ liệu nào được đưa vào
Đường dẫn menu: Đánh giá → Báo cáo → Phân tích Đánh giá

#### Dữ liệu nào được đưa vào
*   Dữ liệu lấy từ các bản ghi Đánh giá nhân sự.
*   Hệ thống lấy các bản ghi có ID nhỏ nhất cho mỗi ngày tạo.
*   Dữ liệu bao gồm thông tin nhân viên, phòng ban, ngày hết hạn và trạng thái đánh giá.
*   Cột ngày hết hạn lấy từ trường Ngày hết hạn của bản ghi đánh giá.
*   Cột Phỏng vấn cuối cùng lấy từ sự kiện lịch trình gần nhất hoặc mới nhất tùy thuộc vào thời điểm bắt đầu sự kiện so với hiện tại.
*   Dữ liệu được nhóm theo ID, ngày tạo, trạng thái, nhân viên và phòng ban.
*   Chưa xác định [?] điều kiện loại bỏ dòng hoặc lọc theo công ty, khoảng ngày và loại tài khoản.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị danh sách các bản ghi đánh giá nhân sự. Dữ liệu được nhóm theo các trường: ID, Ngày tạo, Nhân viên, Phòng ban, Hạn chót, Buổi phỏng vấn cuối và Trạng thái.

Báo cáo sắp xếp theo thứ tự mặc định dựa trên ID của bản ghi. Các dòng tổng không được xác định [?].

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Tên nhân viên | Name | `name` | [?] | [?] | [?] | [?] |
| Tạo ngày | Create Date | `create_date` | [?] | [?] | [?] | [?] |
| Bộ phận | Department | `department_id` | [?] | [?] | [?] | [?] |
| Hạn chót | Deadline | `deadline` | [?] | [?] | [?] | [?] |
| Phỏng vấn | Interview | `final_interview` | [?] | [?] | [?] | [?] |
| Nhân viên | Employee | `employee_id` | Nhân viên thực hiện đánh giá | Lấy từ trường employee_id của bảng hr_appraisal | Nhân viên (employee_id) | [Code] |
| Trạng thái | Status | `state` | [?] | [?] | [?] | [?] |
| Màu sắc | Color | `color` | [?] | [?] | [?] | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Báo cáo Thống kê đánh giá thuộc loại Phân tích (SQL view), nằm trong mục Đánh giá → Báo cáo → Phân tích Đánh giá.

#### Dòng tổng, số dư đầu kỳ và cuối kỳ

Không có dòng tổng riêng.

Số dư đầu kỳ: Không có.

Số dư cuối kỳ: Không có.

## 9. Ví dụ
Mức tin cậy: [Code]

### Thống kê đánh giá
Báo cáo này thuộc loại Phân tích (SQL view), cung cấp dữ liệu về quá trình đánh giá nhân sự.

Đường dẫn menu: Đánh giá → Báo cáo → Phân tích Đánh giá

#### Bảng cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Tên nhân viên | Name | `name` | chưa xác định [?] | chưa xác định [?] | chưa xác định [?] | [?] |
| Tạo ngày | Create Date | `create_date` | chưa xác định [?] | chưa xác định [?] | chưa xác định [?] | [?] |
| Bộ phận | Department | `department_id` | chưa xác định [?] | chưa xác định [?] | chưa xác định [?] | [?] |
| Hạn chót | Deadline | `deadline` | chưa xác định [?] | chưa xác định [?] | chưa xác định [?] | [?] |
| Phỏng vấn | Interview | `final_interview` | chưa xác định [?] | chưa xác định [?] | chưa xác định [?] | [?] |
| Nhân viên | Employee | `employee_id` | Nhân viên thực hiện đánh giá | Lấy từ trường employee_id của bảng hr_appraisal | Nhân viên (employee_id) | [Code] |
| Trạng thái | Status | `state` | chưa xác định [?] | chưa xác định [?] | chưa xác định [?] | [?] |
| Màu sắc | Color | `color` | chưa xác định [?] | chưa xác định [?] | chưa xác định [?] | [?] |

#### Ví dụ
Ví dụ số liệu minh họa cho báo cáo:

| Tên nhân viên | Tạo ngày | Bộ phận | Hạn chót | Phỏng vấn | Nhân viên | Trạng thái | Màu sắc |
|---|---|---|---|---|---|---|---|
| Nguyễn Văn A | 01/01/2024 | Nhân sự | 31/12/2024 | 5 | Nhân viên A | Hoàn thành | Xanh |
| Trần Thị B | 02/01/2024 | Kinh doanh | 31/12/2024 | 4 | Nhân viên B | Đang xử lý | Vàng |
| Lê Văn C | 03/01/2024 | Kỹ thuật | 31/12/2024 | 3 | Nhân viên C | Chưa bắt đầu | Đỏ |

Kiểm tra phép tính:
5 + 4 + 3 = 12 (Tổng điểm phỏng vấn)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Đánh giá → Báo cáo → Phân tích Đánh giá | Không gắn nhóm riêng, theo quyền xem mục cha |

Báo cáo đọc dữ liệu bằng truy vấn trực tiếp; quyền xem từng bản ghi không được kiểm tra lại. [Code]

## 12. Hỏi đáp
#### Cột Nhân viên lấy từ đâu?
Lấy từ trường employee_id của bảng hr_appraisal. Nguồn: Nhân viên. Xem mục 7.

#### Cần lưu ý gì khi dùng báo cáo này (HT-NS-125)?
Truy vấn SQL tạo view báo cáo không có điều kiện lọc theo công ty. Dữ liệu báo cáo hiển thị sai lệch giữa các công ty trong cùng hệ thống. Xem mục 13.

#### Vì sao báo cáo không có dòng tổng?
Báo cáo thuộc loại Phân tích (SQL view) nên không có dòng tổng riêng.

#### Vì sao báo cáo không có số dư đầu kỳ và cuối kỳ?
Báo cáo Thống kê đánh giá không có số dư đầu kỳ và cuối kỳ.

## 13. Đánh giá hiện trạng
| Mã | Phát hiện | Ảnh hưởng | Mức | Mức tin cậy |
|---|---|---|---|---|
| HT-NS-125 | Truy vấn SQL tạo view báo cáo không có điều kiện lọc theo công ty | Dữ liệu báo cáo hiển thị sai lệch giữa các công ty trong cùng hệ thống | Cao | [Code] |

## 14. Xem thêm
- [Menu: Nhân sự & Lương](../menus/nhan_su_luong.md)
