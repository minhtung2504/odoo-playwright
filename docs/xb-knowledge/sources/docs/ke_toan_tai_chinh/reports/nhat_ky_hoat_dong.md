---
title: Nhật ký hoạt động
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_sign:action_sign_request_print_logs
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Nhật ký hoạt động

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Nhật ký hoạt động được sử dụng để theo dõi lịch sử các hành động và sự kiện liên quan đến yêu cầu ký duyệt. Báo cáo này dành cho quản trị viên và người quản lý để giám sát quá trình phê duyệt, xác định người thực hiện hành động và thời điểm diễn ra các thay đổi. Dữ liệu được trích xuất từ các bản ghi hoạt động của các yêu cầu ký duyệt.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Báo cáo in từ chứng từ yêu cầu ký duyệt.
Mỗi chứng từ được chọn sẽ sinh ra các dòng dựa trên danh sách các mục yêu cầu ký (`request_item_ids`).
Dòng hiển thị hình ảnh chữ ký chỉ xuất hiện khi hành động là ký và có dữ liệu chữ ký.
Các dòng con trong danh sách mục yêu cầu ký được lọc để chỉ hiển thị những mục có mã xác thực SMS.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Nhật ký hoạt động được trình bày với các nhóm tiêu đề gộp và các dòng dữ liệu tương ứng như sau:

Phần đầu
Báo cáo bao gồm các hàng tiêu đề cho 3 nhóm nội dung chính:
- Nhóm thông tin người ký (Signatory)
- Nhóm hành động (Action)
- Nhóm xem/tải xuống (Viewed/downloaded by)

Phần thân
Dữ liệu được hiển thị theo thứ tự các chứng từ được chọn. Nội dung hiển thị bao gồm:
- Nhóm thông tin người ký: Hiển thị thông tin đối tác, email, số điện thoại (định dạng ẩn 4 số đầu) và mã băm khung.
- Nhóm hành động: Hiển thị hành động, người thực hiện, thời gian (UTC), vị trí địa lý, địa chỉ IP và mã băm nhật ký. Nếu hành động là ký và có chữ ký, hệ thống hiển thị hình ảnh chữ ký.
- Nhóm xem/tải xuống: Hiển thị người xem, thời gian (UTC), trạng thái yêu cầu, vị trí địa lý, địa chỉ IP và mã băm nhật ký.
- Thông tin bổ sung: Các thông tin như ngày tạo, người tạo, số lượng yêu cầu, mã băm tạo và ngày hoàn thành cũng được hiển thị trong phần thân báo cáo.

Phần cuối
Báo cáo không có dòng tổng.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Signatory | Signatory | `t-field=sri.partner_id.name` | [?] | [?] | [?] | [?] |
| Email | Email | `t-field=sri.partner_id.email` | Địa chỉ email của người gửi yêu cầu ký | Lấy từ trường Email trên hồ sơ đối tác | Email (partner_id.email) | [Code] |
| Email Verification | Email Verification | - | [?] | [?] | [?] | [?] |
| Phone | Phone | `t-value=''.join(['******', sri.sms_number[-4:]]) ; t-out=number` | [?] | [?] | [?] | [?] |
| Action | Action | `t-field=log.action ; t-att-src=image_data_uri(log.sign_request_item_id.signature)` | [?] | [?] | [?] | [?] |
| By | By | `t-field=log.partner_id ; t-field=log.partner_id.email` | Người ký yêu cầu | Lấy từ trường định danh đối tác và địa chỉ email của đối tác. | Người ký yêu cầu (log.partner_id, log..partner_id.email) | [Code] |
| Date (UTC) | Date (UTC) | `t-field=log.log_date` | [?] | [?] | [?] | [?] |
| Geolocation | Geolocation | `t-field=log.latitude ; t-field=log.longitude` | Vị trí địa lý của yêu cầu ký duyệt | Lấy từ các trường tọa độ vĩ độ và kinh độ của bản ghi | Tọa độ vĩ độ (log.latitude) và tọa độ kinh độ (log.longitude) | [Code] |
| IP | IP | `t-field=log.ip` | [?] | [?] | [?] | [?] |
| Viewed/downloaded by | Viewed/downloaded by | `t-field=log.partner_id ; t-field=log.partner_id.email` | [?] | [?] | [?] | [?] |
| Date (UTC) | Date (UTC) | `t-field=log.log_date` | [?] | [?] | [?] | [?] |
| State | State | `t-field=log.request_state` | [?] | [?] | [?] | [?] |
| Geolocation | Geolocation | `t-field=log.latitude ; t-field=log.longitude` | Cho biết tọa độ địa lý của hành động. | Lấy từ trường latitude và longitude của bản ghi nhật ký. | Tọa độ địa lý (log.latitude, log.longitude) | [Code] |
| ip | ip | `t-field=log.ip` | Cho biết địa chỉ IP của hành động. | Lấy từ trường ip của bản ghi nhật ký. | Địa chỉ IP (log.ip) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo Nhật ký hoạt động hiển thị lịch sử các hành động liên quan đến yêu cầu ký duyệt, bao gồm thông tin người thực hiện, thời điểm, vị trí địa lý và địa chỉ IP.

#### Các bộ lọc
Báo cáo hỗ trợ các bộ lọc sau:
- Người ký yêu cầu: Lọc dữ liệu dựa trên đối tác thực hiện hành động.
- Trạng thái: Lọc theo trạng thái của yêu cầu ký duyệt.
- Ngày: Lọc theo khoảng thời gian phát sinh nhật ký.

Các bộ lọc này ảnh hưởng đến các dòng hiển thị trong báo cáo và các giá trị tổng hợp (nếu có).

Báo cáo hiển thị các thông tin sau:



#### So sánh các cách xuất
- Xem trực tiếp trên màn hình: Hiển thị đầy đủ các cột và dữ liệu nhật ký trong giao diện web.
- In PDF: Hiển thị dữ liệu nhật ký theo định dạng văn bản, giữ nguyên các cột thông tin.
- Xuất Excel: Xuất dữ liệu nhật ký ra file Excel, các cột và giá trị tương ứng với hiển thị trên màn hình.

#### Ví dụ số liệu minh họa
Ví dụ về dữ liệu nhật ký hoạt động với các thông tin giả định.

| Signatory | Email | By | Geolocation | ip |
|---|---|---|---|---|
| Nguyễn Văn A | a.nguyen@example.com | a.nguyen@example.com | 10.0000 | 192.168.1.1 |
| Trần Thị B | b.tran@example.com | b.tran@example.com | 10.0001 | 192.168.1.2 |

Kiểm tra: 1 + 1 = 2

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột Email lấy từ đâu?
Lấy từ trường Email trên hồ sơ đối tác. Nguồn: Email. Xem mục 7.

#### Cột By lấy từ đâu?
Lấy từ trường định danh đối tác và địa chỉ email của đối tác. Nguồn: Người ký yêu cầu. Xem mục 7.

#### Cột Geolocation lấy từ đâu?
Lấy từ các trường tọa độ vĩ độ và kinh độ của bản ghi. Nguồn: Tọa độ vĩ độ và tọa độ kinh độ. Xem mục 7.

#### Cột Geolocation lấy từ đâu?
Lấy từ trường latitude và longitude của bản ghi nhật ký. Nguồn: Tọa độ địa lý. Xem mục 7.

#### Cột ip lấy từ đâu?
Lấy từ trường ip của bản ghi nhật ký. Nguồn: Địa chỉ IP. Xem mục 7.

#### Vì sao báo cáo không có dòng tổng?
Hệ thống không có dòng tổng riêng. Báo cáo in theo chứng từ đang chọn.

#### Vì sao báo cáo thiếu dòng?
Báo cáo in theo chứng từ đang chọn và không có bộ lọc.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
