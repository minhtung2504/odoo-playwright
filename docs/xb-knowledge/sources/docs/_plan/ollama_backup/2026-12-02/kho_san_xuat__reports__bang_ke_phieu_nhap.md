---
title: Bảng kê phiếu nhập
linh_vuc: Kho & Sản xuất
loai: bao_cao
bao_cao: -
report_id: cc1_stock_report:stock.receipt.register.wizard
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Bảng kê phiếu nhập

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo tồn kho → Bảng kê phiếu nhập.
- Ai mở được: Hiển thị đầy đủ tính năng kế toán.
- Loại: Wizard (PDF/Excel).

## 1. Báo cáo dùng để làm gì
Báo cáo Bảng kê phiếu nhập được sử dụng để tổng hợp và liệt kê chi tiết các phiếu nhập kho trong một khoảng thời gian hoặc theo điều kiện cụ thể. Nhân viên quản lý kho và kế toán sử dụng báo cáo này để đối soát số lượng hàng hóa thực nhập so với chứng từ. Dữ liệu báo cáo được trích xuất từ các chứng từ phiếu nhập kho.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo tồn kho → Bảng kê phiếu nhập | Hiển thị đầy đủ tính năng kế toán |
| Kế toán → Báo cáo → Báo cáo tồn kho → Bảng kê phiếu xuất | Hiển thị đầy đủ tính năng kế toán |

## 3. Các cách xem và khác biệt
Báo cáo Bảng kê phiếu nhập cung cấp danh sách chi tiết các phiếu nhập kho trong kỳ. Người dùng có thể xem báo cáo này tại đường dẫn: Kế toán → Báo cáo → Báo cáo tồn kho → Bảng kê phiếu nhập.

#### Cách xem và khác biệt

| Cách xem | Nút | Kiểm tra trước khi chạy | Khác biệt |
| - | Export PDF | Không kiểm tra | - |
| - | Export Excel | Không kiểm tra | - |

> **Lưu ý:** Hệ thống hiện chưa hỗ trợ xem trực tiếp báo cáo này trên màn hình.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc | Mặc định | Hệ thống lọc thế nào | Ảnh hưởng |
|---|---|---|---|
| Loại hoạt động (khóa, không sửa được trên form; ẩn theo điều kiện) | incoming | Lọc theo Loại hoạt động | Hiển thị các dòng phát sinh và dòng tổng của loại hoạt động được chọn. |
| Từ ngày | [?] | [?] | [?] |
| Đến ngày | Hôm nay | [?] | [?] |
| Công ty (ẩn theo điều kiện) | Công ty đang chọn | [?] | [?] |
| Kho | - | [?] | [?] |

### 4.1 Tổ hợp bộ lọc dễ nhầm
*   Lọc theo Loại hoạt động là "Nhập" và chọn "Từ ngày" là ngày bắt đầu của kỳ báo cáo: Hệ thống hiển thị các dòng phát sinh và dòng tổng của loại hoạt động "Nhập" trong khoảng thời gian từ ngày bắt đầu đến ngày hiện tại. Để tránh thiếu dữ liệu, cần kiểm tra xem có loại hoạt động nào khác cũng thuộc kỳ báo cáo này hay không.
*   Lọc theo Loại hoạt động là "Nhập" và chọn "Đến ngày" là ngày kết thúc của kỳ báo cáo: Hệ thống hiển thị các dòng phát sinh và dòng tổng của loại hoạt động "Nhập" từ ngày bắt đầu đến ngày kết thúc của kỳ báo cáo. Cần đảm bảo ngày bắt đầu được chọn đúng để không bỏ sót dữ liệu.
*   Lọc theo Công ty và Loại hoạt động: Hệ thống lọc dữ liệu theo công ty đang chọn và loại hoạt động "Nhập". Việc chọn sai công ty sẽ khiến dữ liệu hiển thị không đầy đủ hoặc sai lệch. Cần xác nhận đúng công ty trước khi chọn loại hoạt động.

## 5. Dữ liệu nào được đưa vào
Dữ liệu được lấy từ các chứng từ sau:
*   Dữ liệu lấy từ các phiếu nhập kho có trạng thái đã xác nhận.
*   Dữ liệu được lọc theo Công ty, Khoảng thời gian, và Loại sản phẩm.
*   Dữ liệu lấy từ các dòng sản phẩm thuộc về phiếu nhập kho đã chọn.
*   Các dòng sản phẩm không thuộc về phiếu nhập kho hoặc có trạng thái không phải là đã xác nhận sẽ bị loại bỏ.
*   Dữ liệu được lọc theo Loại sản phẩm để đảm bảo chỉ hiển thị các mặt hàng phù hợp.
*   Dữ liệu lấy từ các phiếu nhập kho có mã định danh sản phẩm và số lượng thực tế nhập kho.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị danh sách các phiếu nhập kho. Nội dung báo cáo được chia thành các khối thông tin và sắp xếp theo thứ tự thời gian. Các dòng tổng được hiển thị tại cuối mỗi nhóm hoặc cuối báo cáo tùy theo cấu hình.

### Cấu trúc báo cáo và thứ tự sắp xếp

Báo cáo bao gồm các thông tin chính sau:
*   Danh sách phiếu nhập: Hiển thị chi tiết các phiếu nhập kho dựa trên các tiêu chí lọc.
*   Nhóm dữ liệu: Các phiếu nhập được nhóm theo [?].
*   Thứ tự sắp xếp: Các dòng được sắp xếp theo [?].
*   Dòng tổng: Dòng tổng nằm ở [?].

## 7. Các cột
Không có cột khai báo tĩnh [?]. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.
Không có số dư đầu kỳ.
Không có số dư cuối kỳ.

## 9. Ví dụ
Báo cáo Bảng kê phiếu nhập cung cấp danh sách chi tiết các phiếu nhập kho dựa trên các tiêu chí lọc từ người dùng. Hệ thống cho phép xem báo cáo dưới dạng PDF và Excel.

#### Cách xem báo cáo
Truy cập theo đường dẫn: Kế toán → Báo cáo → Báo cáo tồn kho → Bảng kê phiếu nhập.

#### Các nút chức năng
- Export PDF: Xuất báo cáo ra định dạng PDF.
- Export Excel: Xuất báo cáo ra định dạng Excel.

#### Các loại báo cáo
Hệ thống hỗ trợ hai loại báo cáo liên quan đến phiếu nhập và phiếu xuất:
- Bảng kê phiếu nhập: Hiển thị chi tiết các phiếu nhập.
- Bảng kê phiếu xuất: Hiển thị chi tiết các phiếu xuất.

#### Bảng cột
Báo cáo không có cột khai báo tĩnh [?]. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

#### Ví dụ số liệu minh họa
Ví dụ số liệu minh họa cho báo cáo Bảng kê phiếu nhập:

| Số phiếu (Số phiếu) | Ngày nhập (Ngày nhập) | Số lượng (Số lượng) | Đơn giá (Đơn giá) | Thành tiền (Thành tiền) |
| :--- | :--- | :--- | :--- | :--- |
| IN001 | 01/01/2024 | 10 | 100.000 | 1.000.000 |
| IN002 | 02/01/2024 | 5 | 200.000 | 1.000.000 |
| IN003 | 03/01/2024 | 20 | 50.000 | 1.000.000 |

Kiểm tra phép tính:
1.000.000 + 1.000.000 = 2.000.000 (Tổng thành tiền của IN001 và IN002)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo tồn kho → Bảng kê phiếu nhập | Hiển thị đầy đủ tính năng kế toán |
| Kế toán → Báo cáo → Báo cáo tồn kho → Bảng kê phiếu xuất | Hiển thị đầy đủ tính năng kế toán |

## 12. Hỏi đáp
#### Vì sao báo cáo thiếu dữ liệu khi lọc theo Loại hoạt động là Nhập và chọn Từ ngày là ngày bắt đầu kỳ báo cáo?
Hệ thống hiển thị các dòng phát sinh và dòng tổng của loại hoạt động Nhập trong khoảng thời gian từ ngày bắt đầu đến ngày hiện tại. Người dùng cần kiểm tra xem có loại hoạt động nào khác thuộc kỳ báo cáo này hay không.

#### Vì sao báo cáo hiển thị sai lệch khi lọc theo Công ty và Loại hoạt động?
Việc chọn sai công ty sẽ khiến dữ liệu hiển thị không đầy đủ hoặc sai lệch. Người dùng cần xác nhận đúng công ty trước khi chọn loại hoạt động.

#### Vì sao báo cáo không hiển thị số dư đầu kỳ và số dư cuối kỳ?
Báo cáo Bảng kê phiếu nhập không có số dư đầu kỳ và không có số dư cuối đợi.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kho & Sản xuất](../menus/kho_san_xuat.md)
