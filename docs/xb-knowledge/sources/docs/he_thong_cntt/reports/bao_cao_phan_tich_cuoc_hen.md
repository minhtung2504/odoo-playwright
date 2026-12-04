---
title: Báo cáo phân tích cuộc hẹn
linh_vuc: Hệ thống & CNTT
loai: bao_cao
bao_cao: -
report_id: xb_appointment:appointment.report
do_tin_cay: Code
cap_nhat: 2026-12-02
nguon: ollama
---
# Báo cáo phân tích cuộc hẹn

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-02 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Cuộc hẹn → Báo cáo.
- Ai mở được: theo quyền xem mục cha.
- Loại: Phân tích (SQL view).

## 1. Báo cáo dùng để làm gì
Báo cáo phân tích cuộc hẹn được sử dụng để thống kê và đánh giá hoạt động của các cuộc hẹn trong hệ thống. Bộ phận quản lý và nhân viên phụ trách sử dụng báo cáo này để theo dõi số lượng, trạng thái và các thông tin liên quan đến cuộc hẹn từ dữ liệu của các chứng từ cuộc hẹn.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Cuộc hẹn → Báo cáo | Không gắn nhóm riêng, theo quyền xem mục cha |

## 3. Các cách xem và khác biệt
Báo cáo mở dưới dạng bảng phân tích và đồ thị. Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
Báo cáo mở dạng phân tích: dùng ô tìm kiếm, bộ lọc và nhóm theo các trường ở mục 7. Không có màn hình chọn điều kiện riêng.

## 5. Dữ liệu nào được đưa vào
Mức tin cậy: [Code]

### Dữ liệu nào được đưa vào

*   Dữ liệu lấy từ các cuộc hẹn trong hệ thống.
*   Lấy các trường bổ sung được định nghĩa trong báo cáo.
*   Dữ liệu được nhóm theo các tiêu chí chọn từ bộ lọc của báo cáo.
*   Dữ liệu được lọc dựa trên điều kiện từ báo cáo (chưa xác định [?]).
*   Dữ liệu được lọc dựa trên khoảng ngày (chưa xác định [?]).
*   Dữ liệu được lọc dựa trên công ty (chưa xác định [?]).

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Mức tin cậy: [Code]

### Cấu trúc báo cáo và thứ tự sắp xếp

Báo cáo hiển thị các thông tin phân tích về cuộc hẹn. Dữ liệu được nhóm và sắp xếp theo các tiêu chí sau:

Phân bổ khối dữ liệu
Báo cáo hiển thị các dòng dữ liệu dựa trên các trường được định nghĩa trong truy vấn SQL view. Các dòng này được nhóm theo các trường định danh và thuộc tính của cuộc hẹn.

Thứ tự sắp xếp
Dữ liệu được sắp xếp dựa trên các trường nhóm (`groupby`) được thiết lập trong cấu hình báo cáo.

Vị trí dòng tổng
Dòng tổng nằm ở cuối mỗi nhóm dữ liệu hoặc cuối báo cáo tùy thuộc vào cấu hình nhóm của báo cáo.

Lưu ý:
> **Lưu ý:** Các trường hiển thị cụ thể và logic nhóm chi tiết chưa xác định [?].

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Tên | Name | `name` | Tên của cuộc hẹn. | Lấy từ trường Tên (name). | Tên của cuộc hẹn (name) | [Code] |
| Thời gian Bắt đầu | Start Time | `start_time` | Thời gian bắt đầu của cuộc hẹn. | Lấy từ trường Thời gian Bắt đầu (start_time). | Thời gian Bắt đầu (start_time) | [Code] |
| Thời gian Kết thúc | End Time | `end_time` | Số liệu cho biết thời gian kết thúc của cuộc hẹn. | Lấy từ trường Thời gian Kết thúc (end_time). | Thời gian Kết thúc (end_time) | [Code] |
| Người dùng | User | `user_id` | Người dùng thực hiện cuộc hẹn. | Lấy từ trường Người dùng (user_id). | Người dùng (user_id) | [Code] |
| Đối tác | Partner | `partner_id` | Cho biết đối tác tham gia cuộc hẹn. | Lấy từ trường Đối tác (partner_id). | Đối tác (partner_id) | [Code] |
| Loại Cuộc hẹn | Appointment Type | `appointment_type_id` | Cho biết loại cuộc hẹn. | Lấy từ trường Loại Cuộc hẹn (appointment_type_id). | Loại Cuộc hẹn (appointment_type_id) | [Code] |
| Trạng thái | Status | `state` | Cho biết trạng thái của cuộc hẹn. | Lấy từ trường Trạng thái (state). | Trạng thái (state) | [Code] |
| Thời lượng(Giờ) | Duration(Hour) | `duration` | Cho biết thời lượng cuộc hẹn tính bằng giờ. | Lấy từ trường Thời lượng(Giờ) (duration). | Thời lượng(Giờ) (duration) | [Code] |
| Công ty | Company | `company_id` | Cho biết công ty quản lý cuộc hẹn. | Lấy từ trường Công ty (company_id). | Công ty (company_id) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Tên | Thời gian Bắt đầu | Thời gian Kết thúc | Người dùng | Đối tác | Loại Cuộc hẹn | Trạng thái | Thời lượng(Giờ) | Công ty |
|---|---|---|---|---|---|---|---|---|
| Cuộc hẹn 1 | 08:00 | 09:00 | 1 | 10 | 1 | Đang thực hiện | 1 | 1 |
| Cuộc hẹn 2 | 09:00 | 10:00 | 1 | 10 | 2 | Đã hoàn thành | 1 | 1 |
| Cuộc hẹn 3 | 10:00 | 11:00 | 2 | 11 | 1 | Đã hoàn thành | 1 | 1 |

Kiểm tra phép tính:
Thời lượng(Giờ) = (Thời gian Kết thúc - Thời gian Bắt đầu) / 60 phút (số liệu minh họa).

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Cuộc hẹn → Báo cáo | Không gắn nhóm riêng, theo quyền xem mục cha |

Báo cáo đọc dữ liệu bằng truy vấn trực tiếp; quyền xem từng bản ghi không được kiểm tra lại. [Code]

## 12. Hỏi đáp
#### Cột Thời lượng(Giờ) lấy từ đâu?
Lấy từ trường Thời lượng(Giờ) (duration). Nguồn: Thời lượng(Giờ) (duration). Xem mục 7.

#### Cột Tên lấy từ đâu?
Lấy từ trường Tên (name). Nguồn: Tên của cuộc hẹn (name). Xem mục 7.

#### Cột Thời gian Bắt đầu lấy từ đâu?
Lấy từ trường Thời gian Bắt đầu (start_time). Nguồn: Thời gian Bắt đầu. Xem mục 7.

#### Cột Thời gian Kết thúc lấy từ đâu?
Lấy từ trường Thời gian Kết thúc (end_time). Nguồn: Thời gian Kết thúc. Xem mục 7.

#### Cột Người dùng lấy từ đâu?
Lấy từ trường Người dùng (user_id). Nguồn: Người dùng. Xem mục 7.

#### Vì sao báo cáo thiếu dòng tổng?
Báo cáo không có dòng tổng riêng. Người dùng sử dụng ô tìm kiếm, bộ lọc và nhóm theo các trường ở mục 7.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Hệ thống & CNTT](../menus/he_thong_cntt.md)
