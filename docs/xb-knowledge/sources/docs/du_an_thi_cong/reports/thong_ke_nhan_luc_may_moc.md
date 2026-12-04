---
title: Thống kê nhân lực/máy móc
linh_vuc: Dự án & Thi công
loai: bao_cao
bao_cao: -
report_id: xb_project_daily_log_dashboard:action_daily_log_dashboard
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Thống kê nhân lực/máy móc

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Nhật ký thi công → Thống kê nhân lực/máy móc.
- Ai mở được: theo quyền xem mục cha.
- Loại: Màn hình JS (client action).

## 1. Báo cáo dùng để làm gì
Báo cáo Thống kê nhân lực/máy móc được sử dụng để theo dõi và phân tích hiệu suất sử dụng nhân sự và thiết bị tại công trường. Quản lý dự án và giám sát thi công sử dụng báo cáo này để kiểm soát khối lượng công việc thực tế dựa trên dữ liệu từ các Nhật ký thi công. Báo cáo tổng hợp số liệu từ các dòng nhật ký thi công thuộc loại nhân sự và thiết bị trong khoảng thời gian được chọn.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nhật ký thi công → Thống kê nhân lực/máy móc | Không gắn nhóm riêng, theo quyền xem mục cha |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng màn hình Dashboard (client action). Hệ thống không hỗ trợ xuất file PDF hoặc Excel cho báo cáo này.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc | Mặc định | Hệ thống lọc thế nào | Ảnh hưởng |
| :--- | :--- | :--- | :--- |
| Loại thống kê | Nhân sự | Lấy từ `stat_type` trong bộ lọc. Nếu không có hoặc không hợp lệ, mặc định là Nhân sự. | Thay đổi loại dữ liệu hiển thị giữa Nhân sự và Máy móc. |
| Dự án | Tất cả | Lấy từ `project_ids` trong bộ lọc. | Lọc dữ liệu theo danh sách dự án được chọn. |
| Loại | Tất cả | Lấy từ `type_keys` trong bộ lọc. Nếu không có, lấy tất cả các loại hiện có. | Lọc các loại cụ thể trong danh sách loại của loại thống kê đang chọn. |
| Từ ngày | [?] | Lấy từ `date_from` trong bộ lọc. | Xác định điểm bắt đầu của khoảng thời gian thống kê. |
| Đến ngày | [?] | Lấy từ `date_to` trong bộ lọc. | Xác định điểm kết thúc của khoảng thời gian thống kê. |
| **Lưu ý:** | Các bộ lọc Dự án, Loại, Từ ngày và Đến ngày không được áp dụng cho việc xuất file. | - | - |

### 4.1 Tổ hợp bộ lọc dễ nhầm
*   Chọn Loại khi chưa chọn Dự án: Hệ thống lọc các loại cụ thể trong danh sách loại của loại thống kê đang chọn trên toàn bộ dự án. Để tránh hiển thị sai dữ liệu, cần chọn Dự án trước khi chọn Loại.
*   Chọn Loại khi Loại thống kê là Máy móc: Hệ thống lọc các loại cụ thể trong danh sách loại của Máy móc. Cần lưu ý loại dữ liệu hiển thị sẽ thay đổi giữa Nhân sự và Máy móc tùy theo lựa chọn tại Loại thống kê.
*   Chọn Từ ngày và Đến ngày khi xuất file: Các bộ lọc Dự án, Loại, Từ ngày và Đến ngày không được áp dụng cho việc xuất file. Người dùng cần kiểm tra kỹ dữ liệu trên màn hình trước khi xuất để đảm bảo dữ liệu xuất ra đúng yêu cầu.

## 5. Dữ liệu nào được đưa vào
Dữ liệu được sử dụng để hiển thị trên màn hình Thống kê nhân lực/máy móc bao gồm:

*   Dữ liệu được lấy từ các dòng nhật ký thi công thuộc loại nhân sự (`project.daily.log.personnel.line`) hoặc loại máy móc (`project.daily.log.equipment.line`) tùy thuộc vào loại thống kê được chọn.
*   Các dòng dữ liệu được lọc dựa trên khoảng ngày từ `date_from` đến `date_to` và các điều kiện bổ sung trong miền truy vấn `_line_domain`.
*   Hệ thống chỉ lấy các dòng nhật ký có trạng thái khác với Hủy (`log_status` khác `cancelled`).
*   Dữ liệu hiển thị bao gồm số lượng (`quantity`) của từng loại nhân sự hoặc máy móc tại các ngày cụ thể trong khoảng thời gian được chọn.
*   Các dòng không có ngày nhật ký thi công (`daily_log_date`) sẽ không được đưa vào ma trận tính toán giá trị theo ngày.
*   Dữ liệu thời tiết được lấy từ phương thức `_get_weather_data` dựa trên khoảng thời gian được chọn.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Thống kê nhân lực/máy móc hiển thị dữ liệu thống kê theo loại và thời gian. Báo cáo được chia thành các khối chính bao gồm:
*   Biểu đồ và dữ liệu thống kê: Hiển thị số lượng theo loại (Nhân lực hoặc Máy móc) dựa trên bộ lọc loại và dự án.
*   Dữ liệu thời tiết: Hiển thị thông tin thời tiết liên quan đến nhật ký thi công.

Dữ liệu được sắp xếp theo thứ tự:
1.  Loại: Các dòng dữ liệu được nhóm theo loại (ví dụ: loại nhân sự, loại máy móc).
2.  Số lượng: Trong cùng một loại, các dòng được sắp xếp theo số lượng giảm dần. Nếu số lượng bằng nhau, hệ thống sắp xếp theo tên loại.

Dòng tổng của mỗi loại nằm ở cuối nhóm của loại đó.

> **Lưu ý:** Hệ thống mặc định hiển thị thống kê về Nhân lực nếu không có lựa chọn nào khác.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Equipment type Personnel type | Equipment type Personnel type | - | Phân loại loại máy móc hoặc nhân sự trong báo cáo. | Lấy từ loại máy móc hoặc loại nhân sự tùy thuộc vào loại thống kê được chọn. | Loại máy móc hoặc loại nhân sự (type.name) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Equipment type Personnel type | Equipment type Personnel type | - | Phân loại loại máy móc hoặc nhân sự trong báo cáo. | Lấy từ loại máy móc hoặc loại nhân sự tùy thuộc vào loại thống kê được chọn. | Loại máy móc hoặc loại nhân sự (type.name) |
|---|---|---|---|---|---|
| Máy xúc | Máy xúc | - | Phân loại loại máy móc hoặc nhân sự trong báo cáo. | Lấy từ loại máy móc hoặc loại nhân sự tùy thuộc vào loại thống kê được chọn. | Máy xúc (type.name) |
| Công nhân | Công nhân | - | Phân loại loại máy móc hoặc nhân sự trong báo cáo. | Lấy từ loại máy móc hoặc loại nhân sự tùy thuộc vào loại thống kê được chọn. | Công nhân (type.name) |
| Xe tải | Xe tải | - | Phân loại loại máy móc hoặc nhân sự trong báo cáo. | Lấy từ loại máy móc hoặc loại nhân sự tùy thuộc vào loại thống kê được chọn. | Xe tải (type.name) |

Kiểm tra phép tính:
Số lượng máy xúc (1) + Số lượng công nhân (1) = Tổng cộng (2)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nhật ký thi công → Thống kê nhân lực/máy móc | Không gắn nhóm riêng, theo quyền xem mục cha |

## 12. Hỏi đáp
#### Cột Equipment type Personnel type lấy từ đâu?
Lấy từ loại máy móc hoặc loại nhân sự tùy thuộc vào loại thống kê được chọn. Nguồn: Loại máy móc hoặc loại nhân sự. Xem mục 7.

#### Vì sao báo cáo thiếu dòng khi chọn Loại khi chưa chọn Dự án?
Hệ thống lọc các loại cụ thể trong danh sách loại của loại thống kê đang chọn trên toàn bộ dự án. Người dùng cần chọn Dự án trước khi chọn Loại để tránh hiển thị sai dữ liệu.

#### Vì sao báo cáo hiển thị dữ liệu khác nhau khi thay đổi Loại thống kê?
Loại thống kê thay đổi loại dữ liệu hiển thị giữa Nhân sự và Máy móc dựa trên trường stat_type trong bộ lọc.

#### Vì sao dữ liệu xuất file không khớp với dữ liệu trên màn hình?
Các bộ lọc Dự án, Loại, Từ ngày và ngày kết thúc không được áp dụng cho việc xuất file. Người dùng cần kiểm tra kỹ dữ liệu trên màn hình trước khi xuất file.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Dự án & Thi công](../menus/du_an_thi_cong.md)
