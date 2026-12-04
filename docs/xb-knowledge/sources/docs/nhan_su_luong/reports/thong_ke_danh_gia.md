---
title: Thống kê đánh giá
linh_vuc: Nhân sự & Lương
loai: bao_cao
bao_cao: -
report_id: xb_hr_appraisal:hr.appraisal.report
do_tin_cay: Code
cap_nhat: 2026-12-02
nguon: ollama
---
# Thống kê đánh giá

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-02 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Đánh giá → Báo cáo → Phân tích Đánh giá.
- Ai mở được: theo quyền xem mục cha.
- Loại: Phân tích (SQL view).

## 1. Báo cáo dùng để làm gì
Báo cáo Thống kê đánh giá được sử dụng bởi bộ phận Nhân sự để theo dõi tiến độ và trạng thái của các kỳ đánh giá nhân sự. Báo cáo tổng hợp dữ liệu từ các chứng từ Đánh giá nhân sự, cho phép quản lý nắm bắt thời hạn hoàn thành và các sự kiện phỏng vấn cuối cùng.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Đánh giá → Báo cáo → Phân tích Đánh giá | Không gắn nhóm riêng, theo quyền xem mục cha |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng bảng phân tích và hỗ trợ xem dưới dạng biểu đồ. Hệ thống cho phép xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
Báo cáo mở dạng phân tích: dùng ô tìm kiếm, bộ lọc và nhóm theo các trường ở mục 7. Không có màn hình chọn điều kiện riêng.

## 5. Dữ liệu nào được đưa vào
Mức tin cậy: [Code]

### Thống kê đánh giá

Báo cáo này cung cấp cái nhìn tổng quan về tình trạng đánh giá nhân sự dựa trên dữ liệu từ các bản ghi đánh giá.

#### Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ các bản ghi đánh giá nhân sự (`hr.appraisal`).
*   Hệ thống lấy ngày tạo của bản ghi đánh giá để làm mốc thời gian.
*   Dữ liệu bao gồm thông tin nhân viên và phòng ban của nhân viên đó.
*   Thời hạn đánh giá được lấy từ trường Ngày đóng của bản ghi đánh giá.
*   Ngày phỏng vấn cuối cùng được xác định dựa trên sự kiện lịch: nếu sự kiện bắt đầu sau thời điểm hiện tại thì lấy ngày bắt đầu, ngược lại lấy ngày kết thúc.
*   Báo cáo hiển thị trạng thái hiện tại của bản ghi đánh giá.
*   Dữ liệu được nhóm theo ID bản ghi, ngày tạo, trạng thái, nhân viên và ngày đóng.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Mức tin cậy: [Code]

### Cấu trúc báo cáo và thứ tự sắp xếp

Báo cáo hiển thị danh sách các bản ghi đánh giá nhân sự. Dữ liệu được nhóm và sắp xếp theo các tiêu chí sau:

Nhóm dữ liệu
Báo cáo hiển thị các thông tin bao gồm:
*   Ngày tạo: Ngày ghi nhận bản ghi đánh giá.
*   Nhân viên: Liên kết đến thông tin nhân viên thực hiện đánh giá.
*   Phòng ban: Liên kết đến phòng ban của nhân viên.
*   Hạn chót: Ngày kết thúc đánh giá.
*   Phỏng vấn cuối: Ngày phỏng vấn cuối cùng dựa trên sự kiện lịch trình (nếu sự kiện bắt đầu sau thời điểm hiện tại thì lấy ngày bắt đầu, ngược lại lấy ngày kết thúc).
*   Trạng thái: Trạng thái hiện tại của bản ghi đánh giá.

Thứ tự sắp xếp
Dữ liệu được sắp xếp theo thứ tự mặc định của hệ thống dựa trên các trường:
1.  Ngày tạo
2.  Nhân viên
3.  Phòng ban
4.  Hạn chót
5 tin cậy thấp: [?]
5.  Phỏng vấn cuối
6.  Trạng thái

Dòng tổng
Báo cáo không hiển thị dòng tổng.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Tên nhân viên | Name | `name` | Tên của nhân viên được đánh giá. | Lấy từ trường employee_id. | Tên nhân viên (employee_id) | [Code] |
| Tạo ngày | Create Date | `create_date` | Ngày tạo bản ghi đánh giá. | Lấy từ trường create_date. | Ngày tạo (create_date) | [Code] |
| Bộ phận | Department | `department_id` | Bộ phận của nhân viên. | Lấy từ trường department_id. | Bộ phận (department_id) | [Code] |
| Hạn chót | Deadline | `deadline` | Ngày hết hạn của bản ghi đánh giá. | Lấy từ trường date_close. | Hạn chót (date_close) | [Code] |
| Phỏng vấn | Interview | `final_interview` | [?] | [?] | [?] | [?] |
| Nhân viên | Employee | `employee_id` | Người thực hiện đánh giá | Lấy từ trường Nhân viên | Nhân viên (employee_id) | [Code] |
| Trạng thái | Status | `state` | [?] | [?] | [?] | [?] |
| Màu sắc | Color | `color` | [?] | [?] | [?] | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Báo cáo Thống kê đánh giá cung cấp cái nhìn tổng quan về các đánh giá nhân sự dựa trên dữ liệu từ hệ thống.

#### Dòng tổng, số dư đầu kỳ và cuối kỳ

Số dư đầu kỳ
Không có dòng tổng riêng.

Số dư cuối kỳ
Không có dòng tổng riêng.

Dòng tổng
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo Thống kê đánh giá cung cấp dữ liệu phân tích về các bản ghi đánh giá nhân sự. Người dùng có thể xem báo cáo này tại đường dẫn: Đánh giá → Báo cáo → Phân tích Đánh giá.

#### Bộ lọc báo cáo
Báo cáo hỗ trợ các bộ lọc sau:
- Đầu kỳ: [?]
- Dòng phát sinh: [?]
- Dòng tổng: [?]
- Cuối kỳ: [?]
- Cột hiển thị: [?]

#### Cột báo cáo


#### Ví dụ số liệu minh họa
Bảng sau hiển thị dữ liệu giả định trên báo cáo:

| Tên nhân viên | Tạo ngày | Bộ phận | Hạn chót | Phỏng vấn | Nhân viên | Trạng thái | Màu sắc |
|---|---|---|---|---|---|---|---|
| Nguyễn Văn A | 2023-01-01 | Nhân sự | 2023-12-31 | 5 | 1 | Đã xong | Xanh |
| Trần Thị B | 2023-02-15 | Kế toán | 2024-01-15 | 4 | 2 | Đang chờ | Đỏ |
| Lê Văn C | 2023-03-10 | Sản xuất | 2023-12-31 | 3 | 3 | Đã xong | Vàng |

Kiểm tra phép tính:
5 + 4 = 9 (Số liệu minh họa)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Đánh giá → Báo cáo → Phân tích Đánh giá | Không gắn nhóm riêng, theo quyền xem mục cha |

Báo cáo đọc dữ liệu bằng truy vấn trực tiếp; quyền xem từng bản ghi không được kiểm tra lại. [Code]

## 12. Hỏi đáp
#### Cột Tên nhân viên lấy từ đâu?
Lấy từ trường employee_id. Nguồn: Tên nhân viên. Xem mục 7.

#### Cột Tạo ngày lấy từ đâu?
Lấy từ trường create_date. Nguồn: Ngày tạo. Xem mục 7.

#### Cột Bộ phận lấy từ đâu?
Lấy từ trường department_id. Nguồn: Bộ phận. Xem mục 7.

#### Cột Hạn chót lấy từ đâu?
Lấy từ trường date_close. Nguồn: Hạn chót. Xem mục 7.

#### Cột Nhân viên lấy từ đâu?
Lấy từ trường Nhân viên. Nguồn: Nhân viên. Xem mục 7.

#### Cần lưu ý gì khi dùng báo cáo này (HT-NS-125)?
Truy vấn SQL tạo view báo cáo không có điều kiện lọc theo công ty. Dữ liệu báo cáo hiển thị sai lệch giữa các công ty trong cùng hệ thống. Xem mục 13.

#### Vì sao báo cáo Thống kê đánh giá không có dòng tổng?
Báo cáo này không có dòng tổng riêng cho số dư đầu kỳ, cuối kỳ và tổng cộng.

#### Vì sao báo cáo Thống kê đánh giá thiếu dòng tổng?
Hệ thống không thiết lập dòng tổng riêng cho các chỉ số trong báo cáo này.

## 13. Đánh giá hiện trạng
| Mã | Phát hiện | Ảnh hưởng | Mức | Mức tin cậy |
|---|---|---|---|---|
| HT-NS-125 | Truy vấn SQL tạo view báo cáo không có điều kiện lọc theo công ty | Dữ liệu báo cáo hiển thị sai lệch giữa các công ty trong cùng hệ thống | Cao | [Code] |

## 14. Xem thêm
- [Menu: Nhân sự & Lương](../menus/nhan_su_luong.md)
