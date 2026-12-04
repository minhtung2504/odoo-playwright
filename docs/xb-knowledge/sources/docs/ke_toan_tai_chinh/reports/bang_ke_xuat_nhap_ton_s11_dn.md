---
title: Bảng kê Xuất-Nhập-Tồn (S11-DN)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: S11-DN
report_id: l10n_vn_xb_stock_reports:wizard.l10n_vn.c200_s11dn
do_tin_cay: Code
cap_nhat: 2026-12-02
nguon: ollama
---
# Bảng kê Xuất-Nhập-Tồn (S11-DN)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-02 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.
> Phiên bản: hệ thống đang cài 17.0.2.0.10, source đọc được 17.0.2.0.8; số liệu và cảnh báo có thể khác, cần đối chiếu source mới.

## Thẻ tra cứu nhanh
- Mở ở: Tồn kho → Báo cáo luật định Việt Nam → Bảng kê Xuất-Nhập-Tồn (S11-DN).
- Ai mở được: Quản trị viên.
- Loại: Wizard (PDF/Excel).

## 1. Báo cáo dùng để làm gì
Báo cáo Bảng kê Xuất-Nhập-Tồn (S11-DN) được sử dụng để theo dõi biến động và số dư của hàng hóa trong kho theo từng loại mặt hàng. Bộ phận Kế toán và Quản trị kho sử dụng báo cáo này để đối soát số liệu tồn kho thực tế với sổ sách kế toán. Dữ liệu báo cáo được tổng hợp từ các chứng từ nhập kho và xuất kho của hệ thống.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Tồn kho → Báo cáo luật định Việt Nam → Bảng kê Xuất-Nhập-Tồn (S11-DN) | Quản trị viên |
| Kế toán → Báo cáo → Báo cáo tồn kho → Bảng kê Xuất-Nhập-Tồn (S11-DN) | Hiển thị đầy đủ tính năng kế toán |

## 3. Các cách xem và khác biệt
Mức tin cậy: [UI]

### Bảng kê Xuất-Nhập-Tồn (S11-DN)

Báo cáo Bảng kê Xuất-Nhập-Tồn (S11-DN) được sử dụng để thống kê tình hình xuất nhập tồn của hàng hóa trong kỳ báo cáo.

Đường dẫn menu:
*   Tồn kho → Báo cáo luật định Việt Nam → Bảng kê Xuất-Nhập-Tồn (S11-DN)
*   Kế toán → Báo cáo → Báo cáo tồn kho → Bảng kê Xuất-Nhập-Tồn (S11-DN)

Quyền truy cập:
*   Quản trị viên
*   Hiển thị đầy đủ tính năng kế toán

### Cách xem và khác biệt

| Cách xem | Nút | Kiểm tra trước khi chạy | Khác biệt |
| - | Print | Không kiểm tra | - |
| - | Export XLSX | Không kiểm tra | - |

> **Lưu ý:** Hệ thống không hỗ trợ xem trực tiếp báo cáo trên màn hình.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc | Mặc định | Hệ thống lọc thế nào | Ảnh hưởng |
|---|---|---|---|
| Từ ngày | [?] | [?] | [?] |
| Đến ngày | [?] | [?] | [?] |
| Kho hàng (ẩn theo điều kiện) | - | [?] | [?] |
| Địa điểm Kho (ẩn theo điều kiện) | - | [?] | [?] |
| Công ty (ẩn theo điều kiện) | Công ty đang chọn | [?] | [?] |
| Báo cáo có nhóm sản phẩm áp dụng phương pháp tính phí FIFO (ẩn theo điều kiện) | - | [?] | [?] |
| Nhóm Sản phẩm | - | [?] | [?] |

### 4.1 Tổ hợp bộ lọc dễ nhầm
*   Chọn Công ty và Nhóm Sản phẩm: Hệ thống lọc theo Công ty đang chọn và Nhóm Sản phẩm được chọn. Nếu chọn sai Nhóm Sản phẩm, số liệu tồn kho của các nhóm khác sẽ không hiển thị. Cần kiểm tra kỹ Nhóm Sản phẩm trước khi xem báo cáo.
*   Chọn Từ ngày và Đến ngày: Hệ thống lọc dựa trên khoảng thời gian từ ngày đến ngày được chọn. Nếu chọn khoảng thời gian quá ngắn hoặc không bao gồm ngày phát sinh giao dịch, báo cáo sẽ không hiển thị dòng phát sinh. Cần đảm bảo khoảng thời gian bao phủ đầy đủ các giao dịch cần kiểm tra.
*   Chọn Kho hàng và Địa điểm Kho: Hệ thống lọc theo Kho hàng và Địa điểm Kho được chọn. Nếu các trường này bị ẩn hoặc không được chọn đúng, báo cáo có thể không hiển thị dữ liệu của các kho khác. Cần xác định rõ kho và địa điểm cần kiểm tra trước khi lọc.
*   Chọn Báo cáo có nhóm sản phẩm áp dụng phương pháp tính phí FIFO: Hệ thống lọc các nhóm sản phẩm áp dụng phương pháp tính phí FIFO. Nếu không chọn đúng nhóm sản phẩm này, báo cáo sẽ không hiển thị dữ liệu cho các nhóm sản phẩm có phương pháp tính phí này. Cần kiểm tra xem sản phẩm có thuộc nhóm áp dụng FIFO hay không.

## 5. Dữ liệu nào được đưa vào
Mức tin cậy: [Code]

### Bảng kê Xuất-Nhập-Tồn (S11-DN)

Báo cáo cung cấp danh sách các nghiệp vụ xuất và nhập kho trong một khoảng thời gian nhất định, tổng hợp theo loại tài khoản và các điều kiện lọc của người dùng.

#### Dữ liệu nào được đưa vào

*   Dữ liệu được lấy từ các chứng từ kho có trạng thái đã ghi sổ.
*   Hệ thống lọc các chứng từ thuộc công ty được chọn và nằm trong khoảng ngày từ ngày bắt đầu đến ngày kết thúc.
*   Các dòng dữ liệu được chọn dựa trên loại tài khoản của chứng từ.
*   Dữ liệu chỉ bao gồm các chứng từ có liên quan đến nghiệp vụ nhập và xuất kho.
*   Các chứng từ chưa được ghi sổ hoặc không thuộc phạm vi báo cáo sẽ bị loại bỏ.
*   Dữ liệu được nhóm theo loại tài khoản và các thông tin định danh của chứng từ. [?]

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu bằng thông tin chung về đơn vị và kỳ báo cáo. Nội dung báo cáo được chia thành các nhóm hàng hóa và các loại mặt hàng khác nhau.

Thứ tự sắp xếp dữ liệu dựa trên tên mặt hàng. Các dòng tổng được hiển thị sau mỗi nhóm mặt hàng.

## 7. Các cột
Không có cột khai báo tĩnh [?]. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.
Số dư đầu kỳ: Không có.
Số dư cuối kỳ: Không có.

## 9. Ví dụ
Chưa lập ví dụ vì chưa trích được bảng cột [?]. Chạy report_template_extract.py --all-print rồi viết lại.

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Tồn kho → Báo cáo luật định Việt Nam → Bảng kê Xuất-Nhập-Tồn (S11-DN) | Quản trị viên |
| Kế toán → Báo cáo → Báo cáo tồn kho → Bảng kê Xuất-Nhập-Tồn (S11-DN) | Hiển thị đầy đủ tính năng kế toán |

## 12. Hỏi đáp
#### Vì sao báo cáo thiếu dòng phát sinh giao dịch?
Hệ thống lọc dựa trên khoảng thời gian Từ ngày và Đến ngày. Nếu chọn khoảng thời gian quá ngắn hoặc không bao gồm ngày phát sinh giao dịch, báo cáo sẽ không hiển thị dòng phát sinh.

#### Vì sao báo cáo không hiển thị dữ liệu của các kho khác?
Hệ thống lọc theo Kho hàng và Địa điểm Kho được chọn. Nếu các trường này bị ẩn hoặc không được chọn đúng, báo cáo sẽ không hiển thị dữ liệu của các kho khác.

#### Vì sao báo cáo không hiển thị dữ liệu cho các nhóm sản phẩm có phương pháp tính phí FIFO?
Hệ thống lọc các nhóm sản phẩm áp dụng phương pháp tính phí FIFO. Nếu không chọn đúng nhóm sản phẩm này, báo cáo sẽ không hiển thị dữ liệu cho các nhóm sản phẩm có phương pháp tính phí FIFO.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
