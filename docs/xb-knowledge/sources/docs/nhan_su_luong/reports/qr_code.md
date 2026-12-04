---
title: QR Code
linh_vuc: Nhân sự & Lương
loai: bao_cao
bao_cao: -
report_id: xb_hr_maintenance:action_report_maintenance_equipment_qr_code
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# QR Code

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo QR Code được sử dụng để tạo mã QR cho thiết bị bảo trì, phục vụ cho bộ phận quản lý tài sản và nhân sự. Báo cáo lấy dữ liệu từ danh mục Thiết bị bảo trì để hiển thị tên thiết bị và mã QR tương ứng trên mẫu in.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Mã QR của thiết bị được in từ danh sách thiết bị được chọn.
- Hệ thống duyệt qua danh sách thiết bị được chọn để in.
- Mỗi thiết bị được chọn sẽ sinh ra một dòng hiển thị trên báo cáo.
- Hệ thống hiển thị mã QR và tên hiển thị của thiết bị.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Mức tin cậy: [UI]

### Cấu trúc báo cáo và thứ tự sắp xếp

Báo cáo QR Code hiển thị mã QR và tên thiết bị cho từng thiết bị được chọn.

Phần đầu
Báo cáo hiển thị tiêu đề Equipment QR Code.

Phần thân
Báo cáo hiển thị danh sách các thiết bị dựa trên thứ tự chứng từ được chọn. Mỗi dòng bao gồm:
- Hình ảnh mã QR.
- Tên hiển thị của thiết bị.

Phần cuối
- Chưa xác định [?].

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| (trường) | - | `o.display_name` | Cho biết tên hiển thị của thiết bị. | Lấy từ trường hiển thị (display_name). | Tên hiển thị (display_name) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Mức tin cậy: [UI]

### Báo cáo QR Code

Báo cáo này hiển thị mã QR cho thiết bị bảo trì.

#### Xem trực tiếp trên màn hình
Hệ thống hiển thị danh sách thiết bị kèm mã QR và tên hiển thị.

#### In PDF
Mẫu in hiển thị mã QR và tên hiển thị của thiết bị.

Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo QR Code hiển thị thông tin về các thiết bị trong hệ thống.

#### Xem trực tiếp trên màn hình
Báo cáo hiển thị danh sách các thiết bị với tên hiển thị.

#### Xuất Excel và In PDF
Báo cáo xuất ra các cột tương tự như trên màn hình.

#### Bảng cột


#### Ví dụ
Ví dụ số liệu minh họa cho báo cáo.

| (trường) |
|---|
| Máy quét 01 |

Kiểm tra: Máy quét 01 = Máy quét 01

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột (trường) lấy từ đâu?
Lấy từ trường hiển thị (display_name). Nguồn: Tên hiển thị. Xem mục 7.

#### Vì sao báo cáo thiếu dòng tổng?
Báo cáo không có dòng tổng riêng vì hệ thống hiển thị danh sách thiết bị kèm mã QR và tên hiển thị.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Nhân sự & Lương](../menus/nhan_su_luong.md)
