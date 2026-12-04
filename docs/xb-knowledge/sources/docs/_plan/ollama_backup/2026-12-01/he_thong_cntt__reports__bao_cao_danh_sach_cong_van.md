---
title: Báo cáo danh sách công văn
linh_vuc: Hệ thống & CNTT
loai: bao_cao
bao_cao: -
report_id: cc1_document:action_report_office_documentary_list
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Báo cáo danh sách công văn

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo danh sách công văn được sử dụng để quản lý và theo dõi toàn bộ danh mục công văn đến và đi trong hệ thống. Người quản lý hành chính hoặc nhân viên phụ trách văn thư sử dụng báo cáo này để kiểm soát tiến độ xử lý và nội dung tóm tắt của từng công văn. Dữ liệu báo cáo được lấy từ các chứng từ công văn trong hệ thống.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In trên chứng từ. Định dạng tải về: qweb-html (kiểu báo cáo qweb-html). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ các chứng từ công văn.
*   Hệ thống lọc các chứng từ dựa trên danh sách ID được chọn từ giao diện.
*   Các dòng dữ liệu bao gồm: mã nội bộ, ngày nhận, mã số, ngày phát hành, người gửi, tiêu đề, nội dung, người phụ trách và trạng thái công việc.
*   Dữ liệu hiển thị bao gồm thông tin từ các tác vụ liên kết với công văn như người thực hiện, người hỗ trợ, người báo cáo và giai đoạn hiện tại của tác vụ.
*   Các dòng không có ngày nhận hoặc ngày phát hành sẽ hiển thị trống.
*   Các dòng không có thông tin người gửi sẽ hiển thị trống.
*   Các dòng không có thông tin nội dung hoặc người phụ trách sẽ hiển thị trống.
*   Trạng thái và ngày kết thúc chỉ hiển thị nếu tác vụ có giai đoạn và ngày kết thúc.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị danh sách các công văn với các thông tin cơ bản bao gồm: Số CV đến Ngày nhận, Số phát hành Ngày phát hành, Trích yếu, Tóm tắt nội dung, Phụ trách, Tình trạng.

Báo cáo được trình bày theo dạng bảng với các cột thông tin sau:
- Số thứ tự: Hiển thị số thứ tự của công văn trong danh sách.
- Số CV đến Ngày nhận: Hiển thị mã nội bộ và ngày nhận công văn.
- Số phát hành Ngày phát hành: Hiển thị mã công văn, ngày phát hành và tên người gửi.
- Trích yếu: Hiển thị tên công văn.
- Tóm tắt nội dung: Hiển thị nội dung tóm tắt của công văn.
- Phụ trách: Hiển thị tên người dùng, người hỗ trợ, người tạo hoặc người báo cáo tùy theo cấu hình liên kết.
- Tình trạng: Hiển thị tên giai đoạn và ngày kết thúc của công việc liên quan đến công văn.

Dữ liệu được sắp xếp theo thứ tự xuất hiện trong danh sách công văn được chọn. Các dòng tổng không được xác định [?].

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| # | # | `t-out=acc` | [?] | [?] | [?] | [?] |
| Số CV đến Ngày nhận | Số CV đến Ngày nhận | `t-out=o.internal_code ; t-out=o.receipt_date and o.receipt_date.strftime('%d/%m/%Y') or ''` | [?] | [?] | [?] | [?] |
| Số phát hành Ngày phát hành | Số phát hành Ngày phát hành | `t-out=o.code ; t-out=o.date_issued and o.date_issued.strftime('%d/%m/%Y') or '' ; t-out=o.sender_id and o.sender_id.name` | [?] | [?] | [?] | [?] |
| Trích yếu | Trích yếu | `t-out=o.name or ''` | [?] | [?] | [?] | [?] |
| Tóm tắt nội dung | Tóm tắt nội dung | `t-out=o.content or ''` | [?] | [?] | [?] | [?] |
| Phụ trách | Phụ trách | `t-out=t_user.name ; t-out=t_supporter.name ; t-out=task.creator_id.name ; t-out=t_report_to.name` | [?] | [?] | [?] | [?] |
| Tình trạng | Tình trạng | `t-out=task.stage_id.name ; t-out=task.date_end.strftime('%d/%m/%Y') or ''` | [?] | [?] | [?] | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| # | Số CV đến Ngày nhận | Số phát hành Ngày phát hành | Trích yếu | Tóm tắt nội dung | Phụ trách | Tình trạng |
|---|---|---|---|---|---|---|
| 1 | CV-001 01/01/2024 | CV-001 01/01/2024 | Đề nghị thanh toán | Nội dung yêu cầu thanh toán | Nguyễn Văn A | Đang xử lý |
| 2 | CV-002 02/01/2024 | CV-002 02/01/2024 | Báo cáo định kỳ | Nội dung báo cáo tháng | Trần Thị B | Hoàn thành |
| 3 | CV-003 03/01/2024 | CV-003 03/01/2024 | Đơn xin nghỉ phép | Nội dung đơn xin nghỉ | Lê Văn C | Chưa xử lý |

Kiểm tra phép tính:
Số CV đến Ngày nhận (1) + Số phát hành Ngày phát hành (2) = Tổng số công văn (3)
*Số liệu minh họa: 1 + 2 = 3*

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Vì sao báo cáo không có bộ lọc?
Hệ thống hiển thị báo cáo theo chứng từ đang chọn.

#### Vì sao báo cáo không có dòng tổng riêng?
Hệ thống không hiển thị dòng tổng riêng cho báo cáo này.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Hệ thống & CNTT](../menus/he_thong_cntt.md)
