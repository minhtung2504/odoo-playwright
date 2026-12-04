---
title: Báo cáo phân tích cuộc hẹn
linh_vuc: Hệ thống & CNTT
loai: bao_cao
bao_cao: -
report_id: xb_appointment:appointment.report
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Báo cáo phân tích cuộc hẹn

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Cuộc hẹn → Báo cáo.
- Ai mở được: theo quyền xem mục cha.
- Loại: Phân tích (SQL view).

## 1. Báo cáo dùng để làm gì
Báo cáo phân tích cuộc hẹn được sử dụng để thống kê và đánh giá hoạt động của các cuộc hẹn trong hệ thống. Bộ phận quản lý và nhân viên phụ trách lịch hẹn sử dụng báo cáo này để theo dõi số lượng, trạng thái và các thông tin liên quan đến cuộc hẹn. Dữ liệu báo cáo được tổng hợp từ các chứng từ Cuộc hẹn.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Cuộc hẹn → Báo cáo | Không gắn nhóm riêng, theo quyền xem mục cha |

## 3. Các cách xem và khác biệt
Báo cáo mở dưới dạng bảng phân tích và đồ thị. Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
Báo cáo mở dạng phân tích: dùng ô tìm kiếm, bộ lọc và nhóm theo các trường ở mục 7. Không có màn hình chọn điều kiện riêng.

## 5. Dữ liệu nào được đưa vào
Dữ liệu được đưa vào báo cáo bao gồm:
- Dữ liệu lấy từ các Cuộc hẹn.
- Các dòng dữ liệu được chọn dựa trên điều kiện từ báo cáo Cuộc hẹn.
- Dữ liệu được nhóm theo các trường quy định trong báo cáo.
- Dữ liệu được lọc theo khoảng thời gian và các điều kiện khác từ báo cáo Cuộc hẹn.
- Dữ liệu được lấy từ các trường bổ sung được chọn trong báo cáo.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Mức tin cậy: [Code]

### Cấu trúc báo cáo và thứ tự sắp xếp

Báo cáo hiển thị các thông tin phân tích về cuộc hẹn. Dữ liệu được nhóm và sắp xếp để phục vụ việc theo dõi các chỉ số liên quan đến cuộc hẹn.

Báo cáo chia thành các khối nội dung dựa trên các trường dữ liệu được chọn từ hệ thống. Thứ tự sắp xếp của các dòng và cột được xác định bởi các nhóm cột trong cấu hình báo cáo.

Các dòng tổng nằm ở cuối mỗi nhóm hoặc cuối báo cáo tùy thuộc vào cấu hình nhóm của báo cáo. [?]

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Tên | Name | `name` | Tên của cuộc hẹn. | Lấy từ trường Tên (name). | Tên của cuộc hẹn (name) | [Code] |
| Thời gian Bắt đầu | Start Time | `start_time` | [?] | [?] | [?] | [?] |
| Thời gian Kết thúc | End Time | `end_time` | [?] | [?] | [?] | [?] |
| Người dùng | User | `user_id` | [?] | [?] | [?] | [?] |
| Đối tác | Partner | `partner_id` | [?] | [?] | [?] | [?] |
| Loại Cuộc hẹn | Appointment Type | `appointment_type_id` | Loại cuộc hẹn được thiết lập cho mỗi cuộc hẹn. | Lấy từ trường Loại Cuộc hẹn (appointment_type_id). | Loại Cuộc hẹn (appointment_type_id) | [Code] |
| Trạng thái | Status | `state` | Trạng thái hiện tại của cuộc hẹn. | Lấy từ trường Trạng thái (state). | Trạng thái (state) | [Code] |
| Thời lượng(Giờ) | Duration(Hour) | `duration` | Thời lượng cuộc hẹn tính bằng giờ. | Lấy từ trường Thời lượng(Giờ) (duration). | Thời lượng(Giờ) (duration) | [Code] |
| Công ty | Company | `company_id` | Công ty quản lý cuộc hẹn. | Lấy từ trường Công ty (company_id). | Công ty (company_id) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Mức tin cậy: `[Code]`

### Dòng tổng, số dư đầu kỳ và cuối kỳ

Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo này cung cấp thông tin chi tiết về các cuộc hẹn, bao gồm thời gian, người tham gia và trạng thái hiện tại. Người dùng có thể xem báo cáo tại menu Cuộc hẹn → Báo cáo.

#### Bảng cột

| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Tên | Name | `name` | Tên của cuộc hẹn. | Lấy từ trường Tên (name). | Tên của cuộc hẹn (name) | [Code] |
| Thời gian Bắt đầu | Start Time | `start_time` | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] | [?] |
| Thời gian Kết thúc | End Time | `end_time` | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] | [?] |
| Người dùng | User | `user_id` | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] | [?] |
| Đối tác | Partner | `partner_id` | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] | [?] |
| Loại Cuộc hẹn | Appointment Type | `appointment_type_id` | Loại cuộc hẹn được thiết lập cho mỗi cuộc hẹn. | Lấy từ trường Loại Cuộc hẹn (appointment_type_id). | Loại Cuộc hẹn (appointment_type_id) | [Code] |
| Trạng thái | Status | `state` | Trạng thái hiện tại của cuộc hẹn. | Lấy từ trường Trạng thái (state). | Trạng thái (state) | [Code] |
| Thời lượng(Giờ) | Duration(Hour) | `duration` | Thời lượng cuộc hẹn tính bằng giờ. | Lấy từ trường Thời lượng(Giờ) (duration). | Thời lượng(Giờ) (duration) | [Code] |
| Công ty | Company | `company_id` | Công ty quản lý cuộc hẹn. | Lấy từ trường Công ty (company_id). | Công ty (company_id) | [Code] |

#### Ví dụ

Ví dụ số liệu minh họa cho báo cáo:

| Tên | Loại Cuộc hẹn | Trạng thái | Thời lượng(Giờ) |
|---|---|---|---|
| Họp nội bộ | Lên lịch | Đã hoàn thành | 1.5 |
| Gặp khách hàng | Tư vấn | Đang diễn ra | 2.0 |
| Đào tạo | Đào tạo | Đã hoàn thành | 3.0 |
| **Tổng cộng** | | | **6.5** |

Phép tính kiểm tra:
1.5 + 2.0 + 3.0 = 6.5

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

#### Cột Loại Cuộc hẹn lấy từ đâu?
Lấy từ trường Loại Cuộc hẹn (appointment_type_id). Nguồn: Loại Cuộc hẹn. Xem mục 7.

#### Cột Trạng thái lấy từ đâu?
Lấy từ trường Trạng thái (state). Nguồn: Trạng thái (state). Xem mục 7.

#### Cột Công ty lấy từ đâu?
Lấy từ trường Công ty (company_id). Nguồn: Công ty. Xem mục 7.

#### Vì sao báo cáo không có dòng tổng riêng?
Hệ thống không thiết lập dòng tổng riêng cho báo cáo này. Người dùng sử dụng ô tìm kiếm, bộ lọc và nhóm theo các trường ở mục 7.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Hệ thống & CNTT](../menus/he_thong_cntt.md)
