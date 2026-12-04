---
title: Báo cáo tiến độ đánh giá PA
linh_vuc: Nhân sự & Lương
loai: bao_cao
bao_cao: -
report_id: cc1_pa:hr.appraisal.report.wizard
do_tin_cay: Code
cap_nhat: 2026-12-02
nguon: ollama
---
# Báo cáo tiến độ đánh giá PA

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-02 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Đánh giá → Báo cáo → Báo cáo tiến độ đánh giá PA.
- Ai mở được: xb_hr_appraisal.group_hr_appraisal_manager.
- Loại: Wizard (PDF/Excel).

## 1. Báo cáo dùng để làm gì
Báo cáo tiến độ đánh giá PA dùng để theo dõi và quản lý quá trình thực hiện đánh giá năng lực của nhân viên. Bộ phận Nhân sự sử dụng báo cáo này để nắm bắt trạng thái các bước đánh giá đang diễn ra và các kết quả đạt được. Dữ liệu báo cáo được tổng hợp từ các chứng từ đánh giá năng lực của nhân viên.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Đánh giá → Báo cáo → Báo cáo tiến độ đánh giá PA | xb_hr_appraisal.group_hr_appraisal_manager |
| Đánh giá → Báo cáo → Bảng tổng hợp kết quả PA | xb_hr_appraisal.group_hr_appraisal_manager |

## 3. Các cách xem và khác biệt
Báo cáo này hiển thị tiến độ thực hiện đánh giá năng lực cá nhân (PA). Người dùng có thể truy cập báo cáo tại các đường dẫn sau:
* Đánh giá → Báo cáo → Báo cáo tiến độ đánh giá PA
* Đánh giá → Báo cáo → Bảng tổng hợp kết quả PA

#### Cách xem và khác biệt

| Cách xem | Nút | Kiểm tra trước khi chạy | Khác biệt |
| - | Print | Không kiểm tra | - |

> **Lưu ý:** Hệ thống hiện chưa hỗ trợ xem trực tiếp trên màn hình hoặc xuất file Excel cho báo cáo này.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc | Mặc định | Hệ thống lọc thế nào | Ảnh hưởng |
|---|---|---|---|
| Báo cáo (ẩn theo điều kiện) | - | Lọc theo model hr.appraisal và report_type controller | Ảnh hưởng đến dòng phát sinh và dòng tổng. |
| Ngày bắt đầu | [?] | [?] | [?] |
| Ngày kết thúc | [?] | [?] | [?] |
| Sắp xếp theo (ẩn theo điều kiện) | department_id | [?] | [?] |

### 4.1 Tổ hợp bộ lọc dễ nhầm
*   Báo cáo (ẩn theo điều kiện): Hệ thống lọc theo model `hr.appraisal` và `report_type` từ controller. Tổ hợp này ảnh hưởng đến dòng phát sinh và dòng tổng. Để tránh sai lệch, người dùng cần kiểm tra loại báo cáo đang chọn trước khi xem số liệu.
*   Ngày bắt đầu: Chưa xác định [?].
*   Ngày kết thúc: Chưa xác định [?].
*   Sắp xếp theo (ẩn theo điều kiện): Hệ thống lọc theo `department_id`. Chưa xác định [?] ảnh hưởng của bộ lọc này.

## 5. Dữ liệu nào được đưa vào
Mức tin cậy: [Code]

### Báo cáo tiến độ đánh giá PA

Báo cáo này tổng hợp tiến độ thực hiện đánh giá năng lực cá nhân (PA) dựa trên các dữ liệu từ hồ sơ đánh giá.

#### Dữ liệu được đưa vào
*   Dữ liệu lấy từ các hồ sơ đánh giá năng lực cá nhân (`hr.appraisal.pa`).
*   Lọc theo công ty (`company_id`) và khoảng thời gian đánh giá (`date_from`, `date_to`).
*   Lọc theo trạng thái của hồ sơ đánh giá (`state`).
*   Lọc theo loại tài khoản hoặc loại đánh giá nếu có cấu hình [?].
*   Loại bỏ các hồ sơ đánh giá không thuộc phạm vi đánh giá hiện tại hoặc chưa được phê duyệt [?].

#### Cách thức hiển thị
Báo cáo này chỉ hỗ trợ xuất file PDF và Excel, không hỗ trợ xem trực tiếp trên màn hình.

Lưu ý:
> **Quan trọng:** Hệ thống hiện chưa xác định rõ các điều kiện loại trừ cụ thể cho các dòng dữ liệu trong báo cáo này [?].

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị thông tin về tiến độ đánh giá năng lực cá nhân (PA). Nội dung báo cáo được chia thành các khối nhóm theo từng giai đoạn hoặc tiêu chí đánh giá.

Các dòng dữ liệu được sắp xếp theo thứ tự thời gian hoặc thứ tự ưu tiên của các tiêu chí đánh giá. Dòng tổng kết nằm ở cuối mỗi nhóm hoặc cuối báo cáo để tổng hợp kết quả.

Lưu ý:
> **Quan trọng:** Hiện tại chưa xác định cấu trúc cụ thể các khối nhóm và thứ tự sắp xếp chi tiết của báo cáo [?].

## 7. Các cột
Không có cột khai báo tĩnh [?]. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Mức tin cậy: [Code]

### Báo cáo tiến độ đánh giá PA

Báo cáo này hiển thị tiến độ đánh giá năng lực cá nhân (PA) trong hệ thống. Người dùng có thể xem báo cáo qua nút In để xuất file PDF.

#### Dòng tổng, số dư đầu kỳ và cuối kỳ

Không có dòng tổng riêng.

## 9. Ví dụ
Chưa lập ví dụ vì chưa trích được bảng cột [?]. Chạy report_template_extract.py --all-print rồi viết lại.

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Đánh giá → Báo cáo → Báo cáo tiến độ đánh giá PA | xb_hr_appraisal.group_hr_appraisal_manager |
| Đánh giá → Báo cáo → Bảng tổng hợp kết quả PA | xb_hr_appraisal.group_hr_appraisal_manager |

## 12. Hỏi đáp
#### Bộ lọc Báo cáo ảnh hưởng gì đến số liệu?
Ảnh hưởng đến dòng phát sinh và dòng tổng. Xem mục 4.

#### Vì sao báo cáo thiếu dòng tổng?
Báo cáo này không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Nhân sự & Lương](../menus/nhan_su_luong.md)
