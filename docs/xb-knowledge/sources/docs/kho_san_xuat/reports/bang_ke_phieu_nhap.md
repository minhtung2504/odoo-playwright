---
title: Bảng kê phiếu nhập
linh_vuc: Kho & Sản xuất
loai: bao_cao
bao_cao: -
report_id: cc1_stock_report:stock.receipt.register.wizard
do_tin_cay: Code
cap_nhat: 2026-12-02
nguon: ollama
---
# Bảng kê phiếu nhập

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-02 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo tồn kho → Bảng kê phiếu nhập.
- Ai mở được: Hiển thị đầy đủ tính năng kế toán.
- Loại: Wizard (PDF/Excel).

## 1. Báo cáo dùng để làm gì
Báo cáo Bảng kê phiếu nhập dùng để liệt kê chi tiết các phiếu nhập kho trong một khoảng thời gian cụ thể. Nhân viên kho và kế toán sử dụng báo cáo này để đối soát số lượng hàng hóa thực nhập với chứng từ trên hệ thống. Dữ liệu báo cáo được lấy từ các chứng từ phiếu nhập kho.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo tồn kho → Bảng kê phiếu nhập | Hiển thị đầy đủ tính năng kế toán |
| Kế toán → Báo cáo → Báo cáo tồn kho → Bảng kê phiếu xuất | Hiển thị đầy đủ tính năng kế toán |

## 3. Các cách xem và khác biệt
Mức tin cậy: [UI]

### Bảng kê phiếu nhập

Báo cáo Bảng kê phiếu nhập cung cấp danh sách chi tiết các phiếu nhập kho trong kỳ. Người dùng có thể xem báo cáo này tại đường dẫn: Kế toán → Báo cáo → Báo cáo tồn kho → Bảng kê phiếu nhập.

#### Cách xem và khác biệt

Báo cáo này hỗ trợ xuất file PDF và Excel. Hiện tại hệ thống không hỗ trợ xem trực tiếp trên màn hình.

| Cách xem | Nút | Kiểm tra trước khi chạy | Khác biệt |
| :--- | :--- | :--- | :--- |
| In PDF | Export PDF | Không kiểm tra | - |
| Xuất Excel | Export Excel | Không kiểm tra | - |

> **Lưu ý:** Hệ thống hiện chưa hỗ trợ xem trực tiếp báo cáo trên giao diện web.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc | Mặc định | Hệ thống lọc thế nào | Ảnh hưởng |
|---|---|---|---|
| Loại hoạt động (khóa, không sửa được trên form; ẩn theo điều kiện) | incoming | Lọc theo Loại hoạt động là Nhập | Hiển thị dòng phát sinh và dòng tổng của loại hoạt động Nhập. |
| Từ ngày | [?] | [?] | [?] |
| Đến ngày | Hôm nay | [?] | [?] |
| Công ty (ẩn theo điều kiện) | Công ty đang chọn | [?] | [?] |
| Kho | - | [?] | [?] |

### 4.1 Tổ hợp bộ lọc dễ nhầm
*   Loại hoạt động là Nhập và Từ ngày/Đến ngày: Hệ thống hiển thị dòng phát sinh và dòng tổng của loại hoạt động Nhập trong khoảng thời gian được chọn. Để tránh nhầm lẫn, cần kiểm tra kỹ loại hoạt động đang chọn trên form trước khi xem báo cáo.
*   Loại hoạt động là Nhập và Công ty: Hệ thống lọc theo loại hoạt động Nhập và lọc theo Công ty đang chọn. Cần đảm bảo dữ liệu của công ty mục tiêu có các phiếu nhập trong khoảng thời gian cần xem.
*   Loại hoạt động là Nhập và Kho: Hệ thống lọc theo loại hoạt động Nhập và lọc theo Kho đang chọn. Cần xác định rõ kho mục tiêu để tránh hiển thị dữ liệu của các kho khác không liên quan.

> **Lưu ý:** Các bộ lọc Từ ngày, Đến ngày, Công ty, và Kho hiện chưa xác định [?] cách hệ thống lọc và ảnh hưởng cụ thể đến báo cáo.

## 5. Dữ liệu nào được đưa vào
Dữ liệu được đưa vào báo cáo bao gồm:

*   Dữ liệu lấy từ các chứng từ nhập kho và xuất kho.
*   Các dòng dữ liệu được chọn dựa trên khoảng thời gian và công ty được chọn trong bộ lọc.
*   Dữ liệu được lọc theo loại tài khoản và trạng thái của chứng từ.
*   Các dòng không thuộc phạm vi báo cáo hoặc không thỏa mãn điều kiện lọc sẽ bị loại bỏ.
*   Dữ liệu được lấy từ các chứng từ có trạng thái đã xác nhận [?].

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Mức tin cậy: [UI]

### Cấu trúc báo cáo và thứ tự sắp xếp

Báo cáo Bảng kê phiếu nhập hiển thị danh sách các phiếu nhập kho trong kỳ. Báo cáo được chia thành các khối thông tin để quản lý dữ liệu theo từng loại sản phẩm hoặc đơn vị tính.

Thứ tự sắp xếp mặc định của báo cáo là theo ngày nhập hàng. Các dòng tổng được hiển thị sau mỗi nhóm sản phẩm để tổng hợp số lượng và giá trị của nhóm đó.

Báo cáo hỗ trợ xuất file qua các nút:
*   Export PDF
*   Export Excel

> **Lưu ý:** Hiện tại hệ thống chưa hỗ trợ xem trực tiếp báo cáo trên màn hình.

## 7. Các cột
Không có cột khai báo tĩnh [?]. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.
Không có số dư đầu kỳ.
Không có số dư cuối kỳ.

## 9. Ví dụ
Chưa lập ví dụ vì chưa trích được bảng cột [?]. Chạy report_template_extract.py --all-print rồi viết lại.

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo tồn kho → Bảng kê phiếu nhập | Hiển thị đầy đủ tính năng kế toán |
| Kế toán → Báo cáo → Báo cáo tồn kho → Bảng kê phiếu xuất | Hiển thị đầy đủ tính năng kế toán |

## 12. Hỏi đáp
#### Vì sao báo cáo hiển thị dòng tổng của loại hoạt động Nhập?
Hệ thống lọc theo Loại hoạt động là Nhập và hiển thị dòng phát sinh cùng dòng tổng của loại hoạt động này.

#### Vì sao báo cáo hiển thị dữ liệu của các kho khác không liên quan?
Người dùng cần xác định rõ kho mục tiêu để tránh hiển thị dữ liệu của các kho khác không liên quan.

#### Vì sao báo cáo thiếu dòng tổng và số dư?
Báo cáo không có dòng tổng riêng, không có số dư đầu kỳ và không có số dư cuối kỳ.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kho & Sản xuất](../menus/kho_san_xuat.md)
