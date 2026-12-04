---
title: In Phiếu Đề Xuất Công Tác
linh_vuc: Hệ thống & CNTT
loai: bao_cao
bao_cao: -
report_id: xb_business_trip_approval:business_trip_request_report
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# In Phiếu Đề Xuất Công Tác

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.
> Phiên bản: hệ thống đang cài 17.0.1.2.6, source đọc được 17.0.1.2.5; số liệu và cảnh báo có thể khác, cần đối chiếu source mới.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo dùng để in Phiếu Đề Xuất Công Tác nhằm phục vụ việc phê duyệt và quản lý các chuyến công tác của nhân viên. Bộ phận hành chính hoặc quản lý trực tiếp sử dụng báo cáo này để kiểm tra thông tin chi tiết về lịch trình, phương thức di chuyển và nơi lưu trú. Dữ liệu được trích xuất từ các chứng từ Đề xuất Công tác.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
In Phiếu Đề Xuất Công Tác

- In từ mẫu chứng từ Đề xuất công tác.
- Vòng lặp qua các dòng trong Đề xuất công tác để sinh dòng hiển thị trên báo cáo.
- Các dòng con được lọc theo các trường: Phòng ban, Phương thức di chuyển, Phương thức lưu trú, Ngày đi và Ngày về.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Phần đầu của báo cáo bao gồm các thông tin định danh và tiêu đề:
- Mã yêu cầu (lấy từ hàm `_get_trip_approval_request_id()`)
- Số hiệu
- Tên phòng ban
- Mô tả
- Địa điểm
- Địa điểm đến

Các hàng tiêu đề cột bao gồm:
- Số thứ tự
- Nhân viên
- Bộ phận chi trả
- Phương thức
- Lưu trú
- Đi / Về

Phần thân của báo cáo hiển thị danh sách các dòng chi tiết trong yêu cầu công tác. Các dòng này được hiển thị theo thứ tự của chứng từ được chọn. Mỗi dòng bao gồm các thông tin:
- Số thứ tự
- Nhân viên
- Bộ phận
- Phương thức di chuyển
- Phương thức lưu trú
- Ngày bắt đầu
- Ngày kết thúc

Phần cuối của báo cáo hiển thị các thông tin phê duyệt và xác nhận:
- Phê duyệt bởi (Giám đốc/Trưởng phòng)
- Xác nhận chia sẻ chi phí (Trưởng phòng ban)
- Xem xét bởi (Trưởng phòng ban)
- Người yêu cầu

Các thông tin về ngày tháng tại các cột phê duyệt và xác nhận được hiển thị theo định dạng Ngày: .../.../.....

> **Lưu ý:** Trường Địa điểm (`location`) không có trong nguồn dữ liệu của mô hình yêu cầu công tác [?].

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| No. | No. | `t-out=line_index + 1` | Số thứ tự của dòng. | Lấy chỉ số của dòng trong vòng lặp cộng 1. | Số thứ tự (line_index) | [Code] |
| Employee | Employee | `t-field=line.employee_id ; t-out=line.employee_id.department_id.name` | Tên phòng ban của nhân viên. | Lấy tên phòng ban của nhân viên. | Tên phòng ban của nhân viên (employee_id.department_id.name) | [Code] |
| Paid by department | Paid by department | `t-field=line.department_id` | Phòng ban chi trả. | Lấy giá trị của trường Phòng ban chi trả. | Phòng ban chi trả (department_id) | [Code] |
| Method | Method | `t-field=line.trip_travel_method_id` | Phương thức di chuyển. | Lấy giá trị của trường Phương thức di chuyển. | Phương thức di chuyển (trip_travel_method_id) | [Code] |
| Stay | Stay | `t-field=line.trip_stay_method_id` | Cho biết phương thức lưu trú. | Lấy giá trị từ trường trip_stay_method_id. | Phương thức lưu trú (trip_stay_method_id) | [Code] |
| Travel / Return | Travel / Return | `t-field=line.date_from ; t-field=line.date_to` | [?] | [?] | [?] | [?] |
| Approved by(Director/Chief) | Approved by(Director/Chief) | - | [?] | [?] | [?] | [?] |
| Confirm expense-sharing(Department Manager) | Confirm expense-sharing(Department Manager) | - | [?] | [?] | [?] | [?] |
| Review by(Department Manager) | Review by(Department Manager) | - | Người duyệt cho biết thông tin người soát xét. | Lấy từ trường tên của người soát xét. | Người soát xét (department_manager_id) | [Code] |
| Requester | Requester | - | Người yêu cầu cho biết thông tin người yêu cầu. | Lấy từ trường tên của người yêu cầu. | Người yêu cầu (user_id) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| No. | Employee | Paid by department | Method | Stay | Travel / Return | Approved by(Director/Chief) | Confirm expense-sharing(Department Manager) | Review by(Department Manager) | Requester |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Phòng Hành chính | Phòng Hành chính | Máy bay | Khách sạn | - | - | - | Phòng Nhân sự | Nhân viên A |
| 2 | Phòng Kinh doanh | Phòng Kinh doanh | Ô tô | Nhà trọ | - | - | - | Phòng Kinh doanh | Nhân viên B |
| 3 | Phòng Kỹ thuật | Phòng Kỹ thuật | Xe máy | Căn hộ | - | - | - | Phòng Kỹ thuật | Nhân viên C |

Phép tính kiểm tra:
1 + 1 = 2 (Số thứ tự dòng 1 và 2)

> **Lưu ý:** Các cột Travel / Return, Approved by(Director/Chief), và Confirm expense-sharing(Department Manager) hiện chưa xác định [?] về ý nghĩa, cách tính và nguồn dữ liệu.

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột No. lấy từ đâu?
Lấy chỉ số của dòng trong vòng lặp cộng 1. Nguồn: Số thứ tự. Xem mục 7.

#### Cột Employee lấy từ đâu?
Lấy tên phòng ban của nhân viên. Nguồn: Tên phòng ban của nhân viên. Xem mục 7.

#### Cột Paid by department lấy từ đâu?
Lấy giá trị của trường Phòng ban chi trả. Nguồn: Phòng ban chi trả. Xem mục 7.

#### Cột Method lấy từ đâu?
Lấy giá trị của trường Phương thức di chuyển. Nguồn: Phương thức di chuyển. Xem mục 7.

#### Cột Stay lấy từ đâu?
Lấy giá trị từ trường trip_stay_method_id. Nguồn: Phương thức lưu trú. Xem mục 7.

#### Cần lưu ý gì khi dùng báo cáo này (HT-CNTT-011)?
Mẫu in dùng trường không có trong source (doc.location). In bị lỗi hoặc ô để trống. Xem mục 13.

#### Vì sao báo cáo không có bộ lọc?
Báo cáo in theo chứng từ đang chọn.

#### Vì sao báo cáo không có dòng tổng riêng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
| Mã | Phát hiện | Ảnh hưởng | Mức | Mức tin cậy |
|---|---|---|---|---|
| HT-CNTT-011 | Mẫu in dùng trường không có trong source (doc.location) | In bị lỗi hoặc ô để trống | Cao | [Code] |

## 14. Xem thêm
- [Menu: Hệ thống & CNTT](../menus/he_thong_cntt.md)
