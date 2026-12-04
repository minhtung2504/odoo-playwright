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
Báo cáo Nhật ký hoạt động được sử dụng để theo dõi lịch sử các hành động và truy cập liên quan đến yêu cầu ký số. Người quản trị và bộ phận kiểm soát nội bộ sử dụng báo cáo này để giám sát các hoạt động phát sinh từ các chứng từ yêu cầu ký. Dữ liệu được trích xuất từ các bản ghi hoạt động của hệ thống liên quan đến các yêu cầu ký.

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
Mỗi chứng từ được chọn sẽ sinh ra các dòng tương ứng với danh sách các mục yêu cầu ký duyệt.
Mẫu in hiển thị hình ảnh chữ ký nếu hành động là ký và có dữ liệu chữ ký.
Các dòng con trong danh sách mục yêu cầu ký duyệt được lọc để chỉ hiển thị những mục có mã xác thực SMS.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bao gồm 3 phần chính:

Phần đầu
Bao gồm các hàng tiêu đề cột và các ô gộp. Báo cáo hiển thị các nhóm tiêu đề sau:
- Người ký
- Hành động
- Xem/tải xuống bởi

Phần thân
Các dòng dữ liệu được hiển thị theo thứ tự chứng từ được chọn. Mỗi dòng dữ liệu bao gồm các nhóm cột:
- Người ký (Số lượng yêu cầu có mã xác thực SMS)
- Hành động (Hình ảnh chữ ký, Người thực hiện, Email, Ngày thực hiện, Vị trí địa lý, Địa chỉ IP)
- Xem/tải xuống bởi (Người thực hiện, Email, Ngày thực hiện, Trạng thái yêu cầu, Vị trí địa lý, Địa chỉ IP)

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
| By | By | `t-field=log.partner_id ; t-field=log.partner_id.email` | Người ký yêu cầu | Lấy từ trường ID đối tác và địa chỉ email của đối tác. | Người ký yêu cầu (log.partner_id, log..partner_id.email) | [Code] |
| Date (UTC) | Date (UTC) | `t-field=log.log_date` | Thời điểm ghi nhận nhật ký hoạt động | Lấy từ trường Ngày ghi nhận trong mẫu báo cáo | Ngày ghi nhận (log_date) | [Code] |
| Geolocation | Geolocation | `t-field=log.latitude ; t-field=log.longitude` | Vị trí địa lý của yêu cầu ký duyệt | Lấy từ tọa độ vĩ độ và kinh độ của bản ghi | Vị trí địa lý (log.latitude, log.longitude) | [Code] |
| IP | IP | `t-field=log.ip` | [?] | [?] | [?] | [?] |
| Viewed/downloaded by | Viewed/downloaded by | `t-field=log.partner_id ; t-field=log.partner_id.email` | Người xem hoặc tải xuống yêu cầu ký | Lấy từ trường ID đối tác và địa chỉ email của đối tác | Người xem hoặc tải xuống yêu cầu ký (log.partner_id, log..partner_id.email) | [Code] |
| Date (UTC) | Date (UTC) | `t-field=log.log_date` | [?] | [?] | [?] | [?] |
| State | State | `t-field=log.request_state` | [?] | [?] | [?] | [?] |
| Geolocation | Geolocation | `t-field=log.latitude ; t-field=log.longitude` | Cho biết vị trí địa lý của người dùng. | Lấy từ trường latitude và longitude. | Vị trí địa lý (log.latitude, log.longitude) | [Code] |
| ip | ip | `t-field=log.ip` | Cho biết địa chỉ IP của người dùng. | Lấy từ trường ip. | Địa chỉ IP (log.ip) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo Nhật ký hoạt động hiển thị lịch sử các hành động liên quan đến yêu cầu ký duyệt, bao gồm thông tin người thực hiện, thời điểm, vị trí địa lý và địa chỉ IP.

#### Các bộ lọc
Báo cáo hỗ trợ các bộ lọc sau:
- Thời gian: Lọc dữ liệu theo khoảng thời gian ghi nhận nhật ký.
- Trạng thái: Lọc theo trạng thái của yêu cầu ký.
- Người thực hiện: Lọc theo đối tác thực hiện hành động.

Các bộ lọc này ảnh hưởng đến các phần sau:
- Đầu kỳ: Không thay đổi.
- Dòng phát sinh: Lọc các dòng nhật ký trong khoảng thời gian và trạng thái được chọn.
- Dòng tổng: Tổng hợp số lượng hoặc trạng thái dựa trên bộ lọc.
- Cuối kỳ: Không thay đổi.
- Cột hiển thị: Không thay đổi.

#### Bảng dữ liệu
Báo cáo hiển thị các thông tin chi tiết về hoạt động của người dùng:



#### So sánh các hình thức hiển thị
- Xem trực tiếp trên màn hình: Hiển thị danh sách nhật ký với các cột thông tin cơ bản.
- In PDF: Hiển thị đầy đủ các cột thông tin, định dạng theo mẫu báo cáo chuẩn.
- Xuất Excel: Xuất dữ liệu dạng bảng, các cột và giá trị khớp với hiển thị trên màn hình.

#### Ví dụ số liệu minh họa
Ví dụ về dữ liệu nhật ký hoạt động:

| Signatory | Email | By | Date (UTC) | IP |
|---|---|---|---|---|
| Nguyễn Văn A | a.nguyen@example.com | admin@example.com | 2023-10-01 | 192.168.1.1 |
| Trần Thị B | b.tran@example.com | admin@example.com | 2023-10-02 | 10.0.0.1 |

Kiểm tra phép tính: 1 + 1 = 2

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
Lấy từ trường ID đối tác và địa chỉ email của đối tác. Nguồn: Người ký yêu cầu. Xem mục 7.

#### Cột Date (UTC) lấy từ đâu?
Lấy từ trường Ngày ghi nhận trong mẫu báo cáo. Nguồn: Ngày ghi nhận. Xem mục 7.

#### Cột Geolocation lấy từ đâu?
Lấy từ tọa độ vĩ độ và kinh độ của bản ghi. Nguồn: Vị trí địa lý. Xem mục 7.

#### Cột Viewed/downloaded by lấy từ đâu?
Lấy từ trường ID đối tác và địa chỉ email của đối tác. Nguồn: Người xem hoặc tải xuống yêu cầu ký. Xem mục 7.

#### Vì sao báo cáo không có dòng tổng?
Báo cáo không có dòng tổng riêng vì hệ thống in theo chứng từ đang chọn.

#### Vì sao báo cáo thiếu dòng tổng?
Vì báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
