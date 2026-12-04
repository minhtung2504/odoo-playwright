---
title: Mã QR báo cáo tài liệu
linh_vuc: Hệ thống & CNTT
loai: bao_cao
bao_cao: -
report_id: xb_document_base:action_report_document_document_qr_code
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Mã QR báo cáo tài liệu

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Mã QR báo cáo tài liệu được sử dụng để hiển thị mã QR của tài liệu, giúp người dùng truy cập nhanh thông tin tài liệu từ thiết bị di động. Người quản trị hoặc nhân viên nghiệp vụ sử dụng báo cáo này để kiểm tra và đối chiếu dữ liệu tài liệu. Báo cáo lấy dữ liệu từ tài liệu tương ứng.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: [?]. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Mức tin cậy: [Code]

### Mã QR báo cáo tài liệu

Báo cáo này được sử dụng để in mã QR cho tài liệu.

#### Thông tin in ấn
- In từ model Tài liệu.
- Vòng lặp qua danh sách tài liệu được chọn để sinh dòng.
- Hiển thị mã QR dựa trên giá trị từ hàm lấy mã QR của tài liệu.
- Hiển thị tên của tài liệu.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Mức tin cậy: [UI]

### Cấu trúc báo cáo và thứ tự sắp xếp

Báo cáo Mã QR báo cáo tài liệu hiển thị thông tin định danh của tài liệu dưới dạng mã QR và tên tài liệu.

Phần đầu
Báo cáo bao gồm các hàng tiêu đề cột và ô gộp để định dạng khung hiển thị.

Phần thân
Báo cáo hiển thị danh sách các tài liệu được chọn. Mỗi tài liệu bao gồm:
- Mã QR của tài liệu.
- Tên tài liệu.

Thứ tự hiển thị các dòng dựa trên thứ tự chứng từ được chọn.

Phần cuối
Báo cáo không có dòng tổng.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| (trường) | - | `o.name` | Cột cho biết tên của tài liệu. | Lấy từ trường tên tài liệu (o.name). | Tên tài liệu (o.name) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Mức tin cậy: [Code]

### Mã QR báo cáo tài liệu

Báo cáo này hiển thị mã QR cho từng tài liệu trong danh sách được chọn.

#### Xem trực tiếp trên màn hình
Hệ thống hiển thị danh sách tài liệu kèm mã QR và tên tài liệu.

#### In PDF
Báo cáo hiển thị mã QR và tên tài liệu cho mỗi bản ghi.

#### Xuất Excel
Báo cáo hiển thị mã QR và tên tài liệu cho mỗi bản ghi.

#### Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Mức tin cậy: [Code]

### Mã QR báo cáo tài liệu

Báo cáo này cung cấp mã QR để truy cập nhanh vào tài liệu liên quan đến chứng từ.

#### Cách xem báo cáo
Người dùng có thể xem báo cáo trực tiếp trên màn hình hoặc xuất ra định dạng PDF và Excel.

Xem trực tiếp trên màn hình:
Hiển thị danh sách tài liệu kèm mã QR.

Xuất PDF/Excel:
Báo cáo hiển thị danh sách tài liệu. Các cột và điều kiện kiểm tra tương đồng với màn hình.

#### Cấu trúc báo cáo
Báo cáo hiển thị các thông tin sau:



#### Ví dụ số liệu minh họa
Ví dụ số liệu minh họa cho báo cáo:

| (trường) |
|---|
| Tài liệu A |

Kiểm tra: Tài liệu A = Tài liệu A

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột (trường) lấy từ đâu?
Lấy từ trường tên tài liệu (o.name). Nguồn: Tên tài liệu. Xem mục 7.

#### Vì sao báo cáo không có dòng tổng?
Báo cáo không có dòng tổng riêng vì hệ thống hiển thị mã QR cho từng tài liệu trong danh sách được chọn.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Hệ thống & CNTT](../menus/he_thong_cntt.md)
