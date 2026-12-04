---
title: Thẻ Kho (S12-DN)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: S12-DN
report_id: l10n_vn_xb_stock_reports:wizard.l10n_vn.c200_s12dn
do_tin_cay: Code
cap_nhat: 2026-12-02
nguon: ollama
---
# Thẻ Kho (S12-DN)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-02 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.
> Phiên bản: hệ thống đang cài 17.0.2.0.10, source đọc được 17.0.2.0.8; số liệu và cảnh báo có thể khác, cần đối chiếu source mới.

## Thẻ tra cứu nhanh
- Mở ở: Tồn kho → Báo cáo luật định Việt Nam → Thẻ Kho (S12-DN).
- Ai mở được: Quản trị viên.
- Loại: Wizard (PDF/Excel).

## 1. Báo cáo dùng để làm gì
Báo cáo Thẻ Kho (S12-DN) được sử dụng để theo dõi biến động nhập, xuất và tồn kho của mặt hàng trong một khoảng thời gian cụ thể. Nhân viên kho và kế toán sử dụng báo cáo này để kiểm soát số lượng hàng hóa tại các vị trí lưu trữ khác nhau. Dữ liệu báo cáo được trích xuất từ lịch sử biến động kho của sản phẩm dựa trên các điều kiện về thời gian, địa điểm và mã sản phẩm.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Tồn kho → Báo cáo luật định Việt Nam → Thẻ Kho (S12-DN) | Quản trị viên |
| Kế toán → Báo cáo → Báo cáo tồn kho → Thẻ Kho (S12-DN) | Hiển thị đầy đủ tính năng kế toán |

## 3. Các cách xem và khác biệt
Mức tin cậy: [UI]

### Thẻ Kho (S12-DN)

Báo cáo Thẻ Kho (S12-DN) cung cấp thông tin chi tiết về biến động và tồn kho của sản phẩm tại các kho hàng. Người dùng có thể truy cập báo cáo qua các đường dẫn sau:
*   Tồn kho → Báo cáo luật định Việt Nam → Thẻ Kho (S12-DN)
*   Kế toán → Báo cáo → Báo cáo tồn kho → Thẻ Kho (S12-DN)

#### Cách xem và khác biệt

| Cách xem | Nút | Kiểm tra trước khi chạy | Khác biệt |
| :--- | :--- | :--- | :--- |
| In PDF | Print | Không kiểm tra | - |

#### Cấu trúc báo cáo

Báo cáo hiển thị các thông tin về sản phẩm, đơn vị tính và vị trí kho. Các cột thông tin bao gồm:

| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Mã sản phẩm | product_code | `default_code` | Mã định danh sản phẩm | Lấy từ trường Mã sản phẩm (`default_code`) | Mã sản phẩm (`default_code`) |
| Tên sản phẩm | product_name | `description` | Tên gọi của sản phẩm | Lấy từ trường Mô tả (`description`) | Tên sản phẩm (`description`) |
| Đơn vị tính | uom_name | `uom_id` | Đơn vị đo lường | Lấy từ trường Đơn vị tính (`uom_id`) | Đơn vị tính (`uom_id`) |
| Kho | warehouse_name | Kho | Tên kho hàng | Lấy từ trường Kho | Kho |
| Vị trí | location_name | Vị trí | Tên vị trí | Lấy từ trường Vị trí | Vị trí |
| Ngày mở sổ | opening_date | Ngày mở sổ | Ngày bắt đầu ghi nhận | Lấy từ trường Ngày mở sổ | Ngày mở sổ |

> **Lưu ý:** Các trường thông tin được lấy trực tiếp từ dữ liệu cấu hình của sản phẩm và kho hàng tại thời điểm chạy báo cáo.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc | Mặc định | Hệ thống lọc thế nào | Ảnh hưởng |
|---|---|---|---|
| Từ ngày | ... | Lọc dữ liệu dựa trên ngày bắt đầu của báo cáo. | Ảnh hưởng đến dòng phát sinh và dòng tổng. |
| Đến ngày | [?] | [?] | [?] |
| Kho hàng (ẩn theo điều kiện) | - | [?] | [?] |
| Địa điểm Kho (ẩn theo điều kiện) | - | [?] | [?] |
| Công ty (ẩn theo điều kiện) | Công ty đang chọn | [?] | [?] |
| Báo cáo có nhóm sản phẩm áp dụng phương pháp tính phí FIFO (ẩn theo điều kiện) | - | [?] | [?] |
| Sản phẩm | - | [?] | [?] |
| Ngày mở sổ (ẩn theo điều kiện) | - | [?] | [?] |

### 4.1 Tổ hợp bộ lọc dễ nhầm
*   Từ ngày và Đến ngày: Hệ thống lọc dữ liệu dựa trên ngày bắt đầu và ngày kết thúc của báo cáo để xác định các dòng phát sinh và dòng tổng. Chọn khoảng thời gian bao quát toàn bộ các giao dịch cần kiểm tra để tránh bỏ sót dữ liệu.
*   Từ ngày và Sản phẩm: Hệ thống lọc dữ liệu dựa trên ngày bắt đầu và sản phẩm được chọn. Kết quả chỉ hiển thị các biến động của sản phẩm đó trong khoảng thời gian đã chọn.
*   Từ ngày và Công ty: Hệ thống lọc dữ liệu dựa trên ngày bắt đầu và công ty đang chọn. Chọn đúng công ty quản lý kho để tránh hiển thị sai dữ liệu giữa các pháp nhân.

## 5. Dữ liệu nào được đưa vào
Mức tin cậy: [Code]

### Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ lịch sử tồn kho của sản phẩm dựa trên truy vấn `get_stock_history_query`.
*   Hệ thống lọc dòng dựa trên Công ty, Kho và Sản phẩm được chọn trong bộ lọc.
*   Khoảng thời gian hiển thị được giới hạn bởi ngày bắt đầu và ngày kết thúc.
*   Dữ liệu được lọc theo Sản phẩm cụ thể được chọn trong báo cáo.
*   Các dòng không thuộc về Công ty hoặc Kho được chọn sẽ bị loại bỏ khỏi báo cáo.
*   Các dòng không thuộc về Sản phẩm được chọn sẽ bị loại bỏ khỏi báo cáo.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Thẻ Kho (S12-DN) hiển thị lịch sử biến động của sản phẩm tại các kho trong khoảng thời gian được chọn.

Báo cáo được chia thành các khối nội dung sau:
*   Thông tin chung: Hiển thị đơn vị tính của sản phẩm.
*   Chi tiết biến động: Danh sách các dòng phát sinh biến động trong kỳ.
*   Tổng cộng: Dòng tổng kết cuối báo cáo.

Thứ tự sắp xếp các dòng dữ liệu dựa trên thời gian phát sinh biến động. Dòng tổng kết nằm ở cuối báo cáo, sau dòng phát sinh cuối cùng.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| # | # | - | [?] | [?] | [?] | [?] |
| Date | Date | - | [?] | [?] | [?] | [?] |
| Ref. | Ref. | - | [?] | [?] | [?] | [?] |
| Description | Description | - | [?] | [?] | [?] | [?] |
| Date of Operation | Date of Operation | - | Ngày thực hiện nghiệp vụ. | Lấy từ trường ngày của lịch sử kho. | Ngày của lịch sử kho (date_from/date_to) | [Code] |
| Quantity | Quantity | - | Số lượng thực hiện nghiệp vụ. | [?] | Số lượng của lịch sử kho (quantity) | [Code] |
| Accounting Dept. | Accounting Dept. | - | Bộ phận kế toán. | Chưa xác định [?] | Bộ phận kế toán (accounting_dept) | [?] |
| In | In | - | [?] | Lấy từ trường số lượng nhập của lịch sử cả độ. | Số lượng nhập (in_qty) | [Code] |
| Out | Out | - | Số lượng xuất. | Lấy từ dữ liệu lịch sử tồn kho. | Số lượng xuất (product_qty_out) | [Code] |
| Balance | Balance | - | Số dư tồn kho. | Lấy từ dữ liệu lịch sử tồn kho. | Số dư tồn kho (product_qty_balance) | [Code] |
| A | A | - | Số lượng nhập. | [?] | Số lượng nhập (product__qty_in) | [Code] |
| B | B | - | Số lượng xuất. | Lấy từ dữ liệu lịch sử tồn kho. | Số lượng xuất (product_qty_out) | [Code] |
| C | C | - | [?] | Lấy từ dữ liệu lịch sử tồn kho. | Số lượng tồn kho (product.product.qty_in) | [Code] |
| D | D | - | [?] | Lấy từ dữ liệu lịch sử tồn kho. | Số lượng tồn kho (product.product.qty_in) | [Code] |
| E | E | - | [?] | Lấy từ dữ liệu lịch sử tồn kho. | Số lượng tồn kho (product.product.qty_in) | [Code] |
| F | F | - | [?] | Lấy từ dữ liệu lịch sử tồn kho. | Số lượng tồn kho (product.product.qty_in) | [1?] |
| 1 | 1 | - | [?] | Số thứ tự tăng dần từ 1 | Số thứ tự (không có trường kỹ thuật) | [Code] |
| 2 | 2 | - | [?] | Lấy từ trường Ngày của dòng báo cáo (date_to) | Ngày của dòng báo cáo (date_to) | [Code] |
| 3 | 3 | - | [?] | Lấy từ trường Số lượng của dòng báo cáo (product_unit_of_measure) | Số lượng của dòng báo cáo (product_unit_of_measure) | [Code] |
| G | G | - | [?] | Lấy từ trường Ghi chú của dòng báo cáo (description) | Ghi trường Ghi chú của dòng báo cáo (description) | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Dòng tổng
Số lượng của dòng tổng được tính bằng tổng các giá trị của cột Số lượng trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc cho một sản phẩm cụ thể tại các kho được chọn.
Công thức: `Tổng = Tổng (Số lượng)`
Quy tắc làm tròn: Không có.
Quy tắc ngày: Tính dựa trên khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.

Số dư đầu kỳ
Không có dòng tổng riêng.

Số dư cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo Thẻ Kho (S12-DN) cung cấp thông tin chi tiết về lịch sử biến động và tồn kho của sản phẩm. Người dùng có thể xem báo cáo này qua các đường dẫn:
*   Tồn kho → Báo cáo luật định Việt Nam → Thẻ Kho (S12-DN)
*   Kế toán → Báo cáo → Báo cáo tồn kho → Thẻ Kho (S12-DN)

Người dùng có quyền Quản trị viên hoặc Hiển thị đầy đủ tính năng kế toán mới có quyền truy cập báo cáo này.

#### Cách thức xem báo cáo
Báo cáo này được hiển thị dưới dạng PDF. Người dùng thực hiện các bước sau:
1. Truy cập vào menu báo cáo tương ứng.
2. Nhấn nút Print để xuất báo cáo.

#### Bảng cột


#### Ví dụ
Ví dụ số liệu minh họa cho báo cáo:

| # | Date | Ref. | Description | Date of Operation | Quantity | Accounting Dept. | In | Out | Balance | A | B | C | D | E | F | 1 | 2 | 3 | G |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2023-10-01 | REF001 | Nhập kho | 2023-10-01 | 10 | Phòng A | 10 | 0 | 10 | 10 | 0 | 10 | 10 | 10 | 10 | 2023-10-01 | 10 | Nhập hàng |
| 2 | 2023-10-02 | REF002 | Xuất bán | 2023-10-02 | 5 | Phòng A | 0 | 5 | 5 | 0 | 5 | 5 | 5 | 5 | 5 | 2023-10-02 | 5 | Xuất bán |

Kiểm tra phép tính: 10 + 0 = 10

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Tồn kho → Báo cáo luật định Việt Nam → Thẻ Kho (S12-DN) | Quản trị viên |
| Kế toán → Báo cáo → Báo cáo tồn kho → Thẻ Kho (S12-DN) | Hiển thị đầy đủ tính năng kế toán |

## 12. Hỏi đáp
#### Cột Date of Operation lấy từ đâu?
Lấy từ trường ngày của lịch sử kho. Nguồn: Ngày của lịch sử kho. Xem mục 7.

#### Cột In lấy từ đâu?
Lấy từ trường số lượng nhập của lịch sử cả độ. Nguồn: Số lượng nhập. Xem mục 7.

#### Cột Out lấy từ đâu?
Lấy từ dữ liệu lịch sử tồn kho. Nguồn: Số lượng xuất. Xem mục 7.

#### Cột Balance lấy từ đâu?
Lấy từ dữ liệu lịch sử tồn kho. Nguồn: Số dư tồn kho. Xem mục 7.

#### Cột B lấy từ đâu?
Lấy từ dữ liệu lịch sử tồn kho. Nguồn: Số lượng xuất. Xem mục 7.

#### Bộ lọc Từ ngày ảnh hưởng gì đến số liệu?
Ảnh hưởng đến dòng phát sinh và dòng tổng. Mặc định: .... Xem mục 4.

#### Vì sao báo cáo thiếu dòng phát sinh trong khoảng thời gian chọn?
Hệ thống lọc dữ liệu dựa trên ngày bắt đầu và ngày kết thúc của báo cáo để xác định các dòng phát sinh và dòng tổng. Người dùng cần chọn khoảng thời gian bao quát toàn bộ các giao dịch cần kiểm tra.

#### Vì sao báo cáo chỉ hiển thị biến động của một sản phẩm cụ thể?
Hệ thống lọc dữ liệu dựa trên ngày bắt đầu và sản phẩm được chọn. Kết quả chỉ hiển thị các biến động của sản phẩm đó trong khoảng thời gian đã chọn.

#### Vì sao báo cáo hiển thị sai dữ liệu giữa các pháp nhân?
Hệ thống lọc dữ liệu dựa trên ngày bắt đầu và công ty đang chọn. Người dùng cần chọn đúng công ty quản lý kho để tránh hiển thị sai dữ liệu giữa các pháp nhân.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
