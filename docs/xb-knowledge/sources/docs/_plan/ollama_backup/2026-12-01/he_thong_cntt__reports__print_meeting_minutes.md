---
title: Print Meeting Minutes
linh_vuc: Hệ thống & CNTT
loai: bao_cao
bao_cao: -
report_id: print_meeting_minutes:report_meeting_minutes
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Print Meeting Minutes

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo dùng để in biên bản cuộc họp, phục vụ cho việc lưu trữ và theo dõi nội dung các buổi họp trong dự án. Người dùng sử dụng báo cáo này để xem lại các nội dung thảo luận, các mục cần thực hiện và danh sách thành viên tham dự. Dữ liệu được lấy từ các sự kiện lịch trình liên quan đến cuộc họp.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In trên chứng từ. Định dạng tải về: qweb-pdf (kiểu báo cáo qweb-pdf). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ các sự kiện lịch trình có liên quan đến cuộc họp.
*   Hệ thống lấy các trường thông tin bao gồm: Ngày họp, Địa điểm, Người trình bày, Người điều phối, Người ghi chép, Người giữ giờ, Chủ đề nghị sự, Nội dung thảo luận, Các mục hành động và Kết luận.
*   Dữ liệu về thành viên tham dự được lấy từ danh sách đối tác liên kết với sự kiện.
*   Đối với các sự kiện thuộc dự án, hệ thống lấy thêm thông tin về Dự án, Tài khoản phân tích, Lệnh sản xuất và Bảng kê chi phí.
*   Các dòng dữ liệu được chọn dựa trên sự kiện được chọn trong danh sách.
*   Chưa xác định [?] điều kiện loại bỏ dòng dữ liệu hoặc các bộ lọc về trạng thái, công ty và khoảng ngày.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo In biên bản họp hiển thị thông tin chi tiết về các cuộc họp được tổ chức. Nội dung báo cáo được chia thành các nhóm thông tin chính bao gồm: thông tin chung của cuộc họp, người trình bày, danh sách người tham dự, nội dung thảo luận và các mục hành động.

Các thông tin được sắp xếp theo thứ tự từ trên xuống dưới như sau:
1. Thông tin chung: Bao gồm Ngày họp, Địa điểm, Người trình bày, Người điều phối, Người ghi chép và Người giữ giờ.
2. Danh sách người tham dự: Hiển thị danh sách các đối tác tham gia cuộc họp.
3. Nội dung thảo luận: Bao gồm Chủ đề thảo luận, Nội dung thảo luận, Kết luận và các Mục hành động.
4. Thông tin dự án (nếu có): Bao gồm Dự án, Tài khoản phân tích, Lệnh sản xuất và Bảng chi phí công việc.

Các dòng tổng không xuất hiện trong báo cáo này.

> **Lưu ý:** Các thông tin về Dự án, Tài khoản phân tích, Lệnh sản xuất và Bảng chi phí công việc được hiển thị dựa trên cấu hình kế thừa từ mẫu báo cáo của dự án.

## 7. Các cột
Không có cột khai báo tĩnh [?]. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Nội dung cuộc họp (Content) | Thời gian (Time) | Số lượng người tham gia (Participants) | Tổng số phút (Total Minutes) |
| - | - | - | - |
| Thảo luận dự án A | 09:00 | 5 | 60 |
| Cập nhật tiến độ | 10:00 | 3 | 30 |
| **Tổng cộng** | - | **8** | **90** |

Phép tính kiểm tra:
30 + 60 = 90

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
