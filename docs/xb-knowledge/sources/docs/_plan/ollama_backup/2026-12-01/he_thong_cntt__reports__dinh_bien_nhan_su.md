---
title: Định biên nhân sự
linh_vuc: Hệ thống & CNTT
loai: bao_cao
bao_cao: -
report_id: job_staffing_plan_manpower:staffing_plan_report_custom
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Định biên nhân sự

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Định biên nhân sự được sử dụng để lập kế hoạch và quản lý nguồn nhân lực theo vị trí công việc và cấp bậc trong các khoảng thời gian cụ thể. Bộ phận nhân sự và quản lý sử dụng báo cáo này để theo dõi số lượng nhân sự cần thiết cho từng vị trí, so sánh với số liệu thực tế và kế hoạch của năm trước. Dữ liệu báo cáo được lấy từ các chứng từ Định biên nhân sự.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In trên chứng từ. Định dạng tải về: qweb-pdf (kiểu báo cáo qweb-pdf). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Dữ liệu được đưa vào báo cáo bao gồm:

*   Dữ liệu lấy từ các chứng từ Định biên nhân sự.
*   Các dòng dữ liệu được chọn dựa trên các trường thông tin của chứng từ bao gồm: Tên kế hoạch, Ngày tạo, Từ ngày, Đến ngày, Bộ phận, Người phụ trách, Công ty, Năm, Vị trí công việc, Cấp bậc, Số lượng năm nay, Số lượng năm trước, Số lượng theo quý (Quý 1, 2, 3, 4) và Số lượng theo tháng (Tháng 1 đến tháng 12).
*   Dữ liệu chi tiết cho từng dòng được lấy từ các dòng định biên thuộc chứng từ.
*   Các thông tin bổ sung về trạng thái phê duyệt và thực hiện bao gồm: Người xác nhận, Ngày xác nhận, Người phê duyệt, Ngày phê duyệt, Người từ chối, Ngày từ chối, Người hoàn thành, Ngày hoàn thành, Người hủy, Ngày hủy và Ghi chú.
*   Các dòng dữ liệu không thỏa mãn điều kiện thuộc về chứng từ Định biên nhân sự sẽ bị loại bỏ.
*   Các dòng dữ liệu không thuộc về chứng từ Định biên nhân sự sẽ bị loại bỏ.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Định biên nhân sự hiển thị thông tin kế hoạch nhân sự theo từng giai đoạn và đơn vị. Báo cáo được chia thành các khối thông tin chính sau:

Thông tin chung
Khối này hiển thị các thông tin định danh của kế hoạch bao gồm:
*   Tên kế hoạch
*   Ngày tạo
*   Từ ngày
*   Đến ngày
*   Bộ phận
*   Người phụ trách
*   Công ty

Chi tiết định biên
Báo cáo liệt kê chi tiết các vị trí công việc và cấp bậc kèm theo số liệu định biên. Các cột hiển thị bao gồm:
*   Vị trí công việc
*   Cấp bậc
*   Số lượng năm nay
*   Số lượng năm trước
*   Số lượng theo từng Quý (Quý 1, Quý 2, Quý 3, Quý 4)
*   Số lượng theo từng Tháng (Từ tháng 1 đến tháng 12)

Thông tin phê duyệt và xử lý
Khối cuối cùng hiển thị lịch sử và trạng thái xử lý của kế hoạch với các thông tin:
*   Người xác nhận và Ngày xác nhận
*   Người phê duyệt và Ngày phê duyệt
*   Người từ chối và Ngày từ chối
*   Người hoàn thành và Ngày hoàn thành
*   Người hủy và Ngày hủy

Thứ tự sắp xếp
Dữ liệu trong báo cáo được sắp xếp theo thứ tự các dòng trong danh sách định biên của kế hoạch.

Dòng tổng
Báo cáo không hiển thị dòng tổng [?].

## 7. Các cột
Không có cột khai báo tĩnh [?]. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Nhân viên | Tổng số lượng (Số phát sinh) | Số lượng hiện có | Số lượng còn thiếu |
| - | - | - | - |
| Nguyễn Văn A | 10 | 8 | 2 |
| Trần Thị B | 5 | 5 | 0 |
| Lê Văn C | 15 | 12 | 3 |

Phép tính kiểm tra:
Số lượng hiện có (8) + Số lượng còn thiếu (2) = Tổng số lượng (10)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Vì sao báo cáo không có bộ lọc?
Báo cáo in theo chứng từ đang chọn.

#### Vì sao báo cáo không có dòng tổng riêng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Hệ thống & CNTT](../menus/he_thong_cntt.md)
