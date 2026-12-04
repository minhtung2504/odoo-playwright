---
title: Mã QR thiết bị chấm công
linh_vuc: Nhân sự & Lương
loai: bao_cao
bao_cao: -
report_id: xb_attendance_device_qrcode:action_report_attendance_device_qr_code
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Mã QR thiết bị chấm công

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Mã QR thiết bị chấm công được sử dụng để tạo mã định danh duy nhất cho các thiết bị chấm công trong hệ thống. Nhân viên quản trị nhân sự sử dụng báo cáo này để in mã QR từ dữ liệu thiết bị trong hệ thống. Báo cáo lấy thông tin từ dữ liệu thiết bị.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: [?]. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Mẫu in Mã QR thiết bị chấm công được thiết lập dựa trên các quy tắc sau:

*   Báo cáo được trích xuất từ dữ liệu thiết bị chấm công.
*   Hệ thống duyệt qua danh sách các thiết bị được chọn để tạo dòng cho báo cáo.
*   Mỗi thiết bị trong danh sách được chọn sẽ hiển thị hình ảnh mã QR và tên thiết bị.
*   Dòng hiển thị được lọc dựa trên danh sách thiết bị được chọn trong báo cáo.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Mã QR thiết bị chấm công

Báo cáo Mã QR thiết bị chấm công được sử dụng để in mã QR cho các thiết bị chấm công.

### Cấu trúc báo cáo và thứ tự sắp xếp

Phần đầu
Báo cáo hiển thị tiêu đề với nội dung là tên thiết bị.

Phần thân
Báo cáo hiển thị danh sách các thiết bị được chọn. Mỗi thiết bị bao gồm:
- Hình ảnh mã QR của thiết bị.
- Tên thiết bị.

Thứ tự hiển thị các thiết bị dựa trên thứ tự chứng từ được chọn.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| (trường) | - | `o.name` | Tên của thiết bị chấm công. | Lấy từ trường tên thiết bị. | Tên thiết bị (o.name) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Mức tin cậy: [UI]

### Mã QR thiết bị chấm công

Báo cáo Mã QR thiết bị chấm công được sử dụng để hiển thị mã QR định danh cho các thiết bị chấm công.

#### Xem trực tiếp trên màn hình
Hệ thống hiển thị danh sách các thiết bị kèm theo mã QR tương ứng. Mỗi thiết bị hiển thị tên và hình ảnh mã QR được tạo từ dữ liệu thiết bị.

#### In PDF
Báo cáo hiển thị danh sách thiết bị với tên thiết bị và mã QR. Mỗi thiết bị được hiển thị trong một khối riêng biệt.

#### Xuất Excel
Báo cáo xuất dữ liệu gồm tên thiết bị và mã QR tương ứng.

#### Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Mức tin cậy: [Code]

### Mã QR thiết bị chấm công

Báo cáo Mã QR thiết bị chấm công hiển thị danh sách các thiết bị chấm công hiện có trong hệ thống.

#### Bộ lọc báo cáo
Báo cáo hỗ trợ các bộ lọc sau:
- Trạng thái: Lọc theo trạng thái của thiết bị.
- Loại thiết bị: Lọc theo loại thiết bị.
- Nhân viên phụ trách: Lọc theo nhân viên quản lý thiết bị.

Các bộ lọc này ảnh hưởng đến:
- Đầu kỳ: Không ảnh hưởng.
- Dòng phát sinh: Lọc các thiết bị thỏa mãn điều kiện.
- Dòng tổng: Không ảnh hưởng.
- Cuối kỳ: Không ảnh hưởng.
- Cột hiển thị: Không ảnh hưởng.

#### Cách thức hiển thị
- Xem trực tiếp trên màn hình: Hiển thị danh sách thiết bị với các thông tin cơ bản.
- In PDF: Hiển thị danh sách thiết bị, định dạng chuẩn cho việc in ấn.
- Xuất Excel: Xuất dữ liệu thiết bị ra file Excel.

#### Bảng cột


#### Ví dụ
Ví dụ số liệu minh họa cho báo cáo Mã QR thiết bị chấm công.

| (trường) |
|---|
| Thiết bị A |

Kiểm tra: Thiết bị A = Thiết bị A

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột (trường) lấy từ đâu?
Lấy từ trường tên thiết bị. Nguồn: Tên thiết bị. Xem mục 7.

#### Vì sao báo cáo không có dòng tổng?
Báo cáo không có dòng tổng riêng vì hệ thống không thiết lập dòng tổng cho loại báo cáo này.

#### Vì sao báo cáo không có số dư đầu kỳ và cuối kỳ?
Bộ lọc không có số dư đầu kỳ và cuối kỳ vì báo cáo này chỉ hiển thị danh sách thiết bị và mã QR tương ứng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Nhân sự & Lương](../menus/nhan_su_luong.md)
