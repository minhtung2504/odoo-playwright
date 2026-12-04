---
title: Mẫu mã QR cho Thông tin Ứng viên
linh_vuc: Nhân sự & Lương
loai: bao_cao
bao_cao: -
report_id: cc1_hcm_recruitment:action_report_form_applicant_info_qr_code
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Mẫu mã QR cho Thông tin Ứng viên

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.
> Phiên bản: hệ thống đang cài 17.0.7.10.38, source đọc được 17.0.7.10.37; số liệu và cảnh báo có thể khác, cần đối chiếu source mới.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Mẫu mã QR cho Thông tin Ứng viên được sử dụng để tạo mã QR chứa thông tin cá nhân của ứng viên. Bộ phận Nhân sự sử dụng báo cáo này để in và dán lên hồ sơ hoặc thẻ thông tin của ứng viên. Dữ liệu hiển thị được lấy từ các trường thông tin trên chứng từ Ứng viên.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: [?]. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Mẫu in này được thiết lập để in từ đối tượng Ứng viên.

- Hệ thống lấy dữ liệu từ mẫu Ứng viên.
- Vòng lặp `o in docs` cho phép in thông tin cho từng ứng viên được chọn.
- Hệ thống hiển thị mã QR dựa trên giá trị từ hàm lấy thông tin ứng viên.
- Các dòng dữ liệu không bị lọc bởi điều kiện nào trong mẫu in này.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Mẫu mã QR cho Thông tin Ứng viên

### Cấu trúc báo cáo và thứ tự sắp xếp

Phần đầu
Bao gồm các hàng tiêu đề cột và các ô gộp.

Phần thân
Báo cáo hiển thị danh sách các ứng viên dựa trên thứ tự chứng từ được chọn. Mỗi ứng viên hiển thị một mã QR chứa thông tin ứng viên.

Phần cuối
Chưa xác định [?].

## 7. Các cột
Không có cột khai báo tĩnh [?]. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Mức tin cậy: [UI]

### Mẫu mã QR cho Thông tin Ứng viên

Báo cáo này hiển thị mã QR chứa thông tin ứng viên để phục vụ việc tra cứu hoặc quản lý thông tin ứng viên trong quy trình tuyển dụng.

#### Xem trực tiếp trên màn hình
Hệ thống hiển thị mã QR dựa trên dữ liệu của ứng viên. Mã QR được tạo từ hàm lấy giá trị thông tin ứng viên.

#### In PDF
Mẫu in hiển thị mã QR với tiêu đề là Thông tin ứng viên - [Tên đối tác].

#### Xuất Excel
Không có tùy chọn xuất Excel cho mẫu này.

#### Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Chưa lập ví dụ vì chưa trích được bảng cột [?]. Chạy report_template_extract.py --all-print rồi viết lại.

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Vì sao báo cáo không có dòng tổng riêng?
Báo cáo không có dòng tổng riêng vì hệ thống không thiết lập dòng tổng cho mẫu này.

#### Vì sao báo cáo không có tùy chọn xuất Excel?
Hệ thống không cung cấp tùy chọn xuất Excel cho mẫu mã QR cho Thông tin Ứng viên.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Nhân sự & Lương](../menus/nhan_su_luong.md)
