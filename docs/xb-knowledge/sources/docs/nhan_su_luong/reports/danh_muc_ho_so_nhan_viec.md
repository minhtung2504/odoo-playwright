---
title: Danh mục hồ sơ nhận việc
linh_vuc: Nhân sự & Lương
loai: bao_cao
bao_cao: -
report_id: cc1_hcm_recruitment:action_print_cc1_danh_muc_ho_so_nhan_viec
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Danh mục hồ sơ nhận việc

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.
> Phiên bản: hệ thống đang cài 17.0.7.10.38, source đọc được 17.0.7.10.37; số liệu và cảnh báo có thể khác, cần đối chiếu source mới.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Danh mục hồ sơ nhận việc được sử dụng để liệt kê các loại giấy tờ và hồ sơ cần thiết mà ứng viên phải hoàn tất khi bắt đầu làm việc. Bộ phận Nhân sự sử dụng báo cáo này để kiểm soát việc nộp hồ sơ của nhân viên mới. Dữ liệu được lấy từ các bản ghi hồ sơ ứng viên.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu 008_CC1_DANH_MUC_HO_SO_NHAN_VIEC.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Danh mục hồ sơ nhận việc

### Dữ liệu nào được đưa vào
* In từ mẫu ứng viên.
* Vòng lặp sinh dòng dựa trên danh mục hồ sơ của ứng viên.
* Các dòng con được lọc theo điều kiện chưa xác định [?].

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Phần đầu của báo cáo hiển thị tiêu đề Danh mục hồ sơ nhận việc và các hàng tiêu đề cột bao gồm: Giấy tờ, Loại giấy tờ, Số lượng, Ghi chú và STT. Các nhóm tiêu đề gộp bao gồm: Thông tin ứng viên, Sơ yếu lý lịch (có dán ảnh phông trắng/xanh cỡ 4x6 cm), Giấy khám sức khỏe, CCCD/ Hộ chiếu, Bằng cấp/ Chứng chỉ, Hình ảnh cá nhân, Giấy đăng ký kết hôn, Lý lịch tư pháp, Giấy phép lái xe và Thông tin tín dụng khách hàng vay cá nhân (CIC).

Phần thân của báo cáo hiển thị danh sách các loại giấy tờ kèm theo thông tin chi tiết. Thứ tự dòng được sắp xếp theo thứ tự chứng từ được chọn.

Phần cuối của báo cáo không có dòng tổng.

## 7. Các cột
Không có cột khai báo tĩnh [?]. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Báo cáo này hiển thị danh mục các loại giấy tờ và hồ sơ mà ứng viên cần hoàn tất trong vòng 1 tuần kể từ ngày nhận việc.

#### Xem trực tiếp trên màn hình
Báo cáo hiển thị danh sách các loại giấy tờ, đối tượng áp dụng, loại giấy tờ, số lượng và ghi chú.

#### Xuất Excel
Báo cáo hiển thị danh sách các loại giấy tờ, đối tượng áp dụng, loại giấy tờ, số lượng và ghi chú.

#### In PDF
Báo cáo hiển thị danh sách các loại giấy tờ, đối tượng áp dụng, loại giấy tờ, số lượng và ghi chú.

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
#### Vì sao báo cáo không có dòng tổng?
Báo cáo không có dòng tổng riêng vì báo cáo này hiển thị danh mục các loại giấy tờ và hồ sơ mà ứng viên cần hoàn tất trong vòng 1 tuần kể từ ngày nhận việc.

#### Vì sao báo cáo hiển thị danh sách các loại giấy tờ?
Báo cáo hiển thị danh sách các loại giấy tờ, đối tượng áp dụng, loại giấy tờ, số lượng và ghi chú dựa trên chứng từ đang chọn.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Nhân sự & Lương](../menus/nhan_su_luong.md)
