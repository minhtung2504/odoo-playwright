---
title: Sổ chi tiết vật liệu, dụng cụ (S10-DN)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: S10-DN
report_id: l10n_vn_xb_stock_reports:wizard.l10n_vn.c200_s10dn
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Sổ chi tiết vật liệu, dụng cụ (S10-DN)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Tồn kho → Báo cáo luật định Việt Nam → Sổ chi tiết vật liệu, dụng cụ (S10-DN).
- Ai mở được: Quản trị viên.
- Loại: Wizard (PDF/Excel).

## 1. Báo cáo dùng để làm gì
Báo cáo Sổ chi tiết vật liệu, dụng cụ (S10-DN) được sử dụng để theo dõi biến động nhập, xuất và tồn kho của vật liệu, dụng cụ trong một khoảng thời gian nhất định. Báo cáo này phục vụ cho bộ phận kế toán và quản lý kho để kiểm soát số lượng và giá trị hàng hóa. Dữ liệu báo cáo được lấy từ các chứng từ giao dịch kho và dữ liệu tồn kho hiện tại.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Tồn kho → Báo cáo luật định Việt Nam → Sổ chi tiết vật liệu, dụng cụ (S10-DN) | Quản trị viên |
| Kế toán → Báo cáo → Báo cáo tồn kho → Sổ chi tiết vật liệu, dụng cụ (S10-DN) | Hiển thị đầy đủ tính năng kế toán |

## 3. Các cách xem và khác biệt
Báo cáo Sổ chi tiết vật liệu, dụng cụ (S10-DN) cung cấp thông tin chi tiết về biến động và tồn kho của vật liệu, dụng cụ trong kỳ báo cáo.

Đường dẫn menu:
*   Tồn kho → Báo cáo luật định Việt Nam → Sổ chi tiết vật liệu, dụng cụ (S10-DN)
*   Kế toán → Báo cáo → Báo cáo tồn kho → Sổ chi tiết vật liệu, dụng cụ (S10-DN)

Quyền truy cập:
*   Quản trị viên
*   Hiển thị đầy đủ tính năng kế toán

### Cách xem và khác biệt

| Cách xem | Nút | Kiểm tra trước khi chạy | Khác biệt |
| :--- | :--- | :--- | :--- |
| In PDF | Print | Không kiểm tra | Không có sự khác biệt vì hệ thống không hỗ trợ xem trực tiếp hoặc xuất Excel. |

> **Lưu ý:** Hệ thống sử dụng hai mẫu báo cáo khác nhau tùy thuộc vào cấu hình chọn tại giao diện:
> *   Mẫu `c99`: Sử dụng mẫu báo cáo `act_report_c99_s10dn`.
> *   Mẫu `c200`: Sử dụng mẫu báo cáo `act_report_c200_s10dn`.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc | Mặc định | Hệ thống lọc thế nào | Ảnh hưởng |
|---|---|---|---|
| Từ ngày | [?] | Lọc dữ liệu theo ngày bắt đầu | Ảnh hưởng đến số dư đầu kỳ và các dòng phát sinh trong khoảng thời gian từ ngày bắt đầu. |
| Đến ngày | [?] | Lọc dữ liệu đến ngày kết thúc | Ảnh hưởng đến số dư đầu kỳ và các dòng phát sinh trong khoảng thời gian đến ngày kết thúc. |
| Kho hàng (ẩn theo điều kiện) | - | Lọc dữ liệu theo Kho hàng | Ảnh hưởng đến số dư đầu kỳ và các dòng phát sinh tại Kho hàng được chọn. |
| Địa điểm Kho (ẩn theo điều kiện) | - | Lọc dữ liệu theo Địa điểm Kho | Ảnh hưởng đến số dư đầu kỳ và các dòng phát sinh tại Địa điểm Kho được chọn. |
| Công ty (ẩn theo điều kiện) | Công ty đang chọn | Lọc dữ liệu theo Công ty | Ảnh hưởng đến số dư đầu kỳ và các dòng phát sinh của Công ty được chọn. |
| Báo cáo có nhóm sản phẩm áp dụng phương pháp tính phí FIFO (ẩn theo điều kiện) | - | Không lọc thêm | Chỉ đổi cột hiển thị |
| Sản phẩm | - | Lọc dữ liệu theo Sản phẩm | Ảnh hưởng đến số dư đầu kỳ và các dòng phát sinh của Sản phẩm được chọn. |
| Mô tả Hàng hoá (khóa, không sửa được trên form; ẩn theo điều kiện) | - | Không lọc thêm | Chỉ đổi cột hiển thị |
| Đơn vị tính (khóa, không sửa được trên form; ẩn theo điều kiện) | - | Không lọc thêm | Chỉ đổi cột hiển thị |
| Mẫu báo cáo | c99 | Không lọc thêm | Chỉ đổi cột hiển thị |

### 4.1 Tổ hợp bộ lọc dễ nhầm
*   Từ ngày và Đến ngày: Hệ thống lọc dữ liệu dựa trên ngày bắt đầu và ngày kết thúc để xác định các dòng phát sinh trong khoảng thời gian được chọn. Tuy nhiên, cả hai bộ lọc này đều ảnh hưởng đến số dư đầu kỳ. Để tránh việc số dư đầu kỳ bị thay đổi ngoài ý muốn, chỉ nên sử dụng khi cần xem biến động trong một khoảng thời gian cụ thể.
*   Kho hàng và Địa điểm Kho: Cả hai bộ lọc đều lọc dữ liệu dựa trên vị trí lưu trữ và ảnh hưởng đến số dư đầu kỳ cũng như các dòng phát sinh tại vị trí được chọn. Cần xác định rõ loại vị trí cần lọc để tránh bỏ sót dữ liệu hoặc hiển thị thừa dữ liệu từ các kho không liên quan.
*   Công ty và Sản phẩm: Bộ lọc Công ty ảnh hưởng đến số dư đầu kỳ và các dòng phát sinh của Công ty được chọn, trong khi bộ lọc Sản phẩm ảnh hưởng đến số dư đầu kỳ và các dòng phát sinh của Sản phẩm được chọn. Việc kết hợp cả hai bộ lọc này sẽ lọc dữ liệu giao thoa giữa Công ty và Sản phẩm được chọn.

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ lịch sử tồn kho của sản phẩm trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc [Code].
*   Hệ thống lọc dữ liệu theo Công ty và Sản phẩm được chọn trên báo cáo [Code].
*   Dữ liệu chỉ bao gồm các dòng có Địa điểm đối ứng không nằm trong danh sách địa điểm loại trừ (được xác định dựa trên truy vấn của báo cáo) [Code].
*   Các dòng dữ liệu được lọc theo điều kiện ngày phát sinh từ Ngày bắt đầu đến trước Ngày kết thúc [Code].
*   Dòng dữ liệu bị loại nếu không khớp với Sản phẩm hoặc Công ty được chọn [Code].
*   Dữ liệu bao gồm số lượng nhập, số lượng xuất, giá trị nhập, giá trị xuất, số lượng tồn kho và giá trị tồn kho tính đến thời điểm phát sinh [Code].

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu bằng thông tin chung về công ty, địa chỉ, các mã định giá và năm báo cáo.

Báo cáo được chia thành các khối dữ liệu sau:
*   Số dư đầu kỳ: Hiển thị dòng dữ liệu đầu kỳ của sản phẩm.
*   Chi tiết biến động: Hiển thị các dòng phát sinh trong khoảng thời gian chọn.
*   Tổng cộng tháng: Hệ thống tự động nhóm và hiển thị dòng tổng cho mỗi tháng có phát sinh.

Thứ tự sắp xếp các dòng dữ liệu dựa trên ngày tháng tăng dần (`date ASC`).

Dòng tổng cộng tháng nằm ở cuối mỗi tháng có phát sinh. Dòng tổng cuối cùng của báo cáo được hiển thị ở cuối danh sách dữ liệu.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Documents | Documents | - | Danh sách các chứng từ liên quan. | Lấy từ dữ liệu lịch sử tồn kho. | Số của chứng từ (stock.move.name) | [?] |
| Description | Description | - | Mô tả nội dung nghiệp vụ. | Lấy từ trường mô tả của chứng từ. | Mô tả (stock.move.description) | [?] |
| Lot/Serial Number | Lot/Serial Number | - | Số lô hoặc số series. | Lấy từ dữ liệu lịch sử tồn kho. | Số lô/series (stock.move.lot_id/serial_id) | [?] |
| Unit Price | Unit Price | - | Đơn giá của vật liệu. | Lấy từ giá đơn vị của chứng từ. | Giá đơn vị (stock.move.price_unit) | [?] |
| In | In | - | Số lượng nhập. | Tính bằng cách lấy số lượng nếu loại nghiệp vụ là nhập. | Số lượng nhập (stock.move.quantity) | [Code] |
| Out | Out | - | Số lượng xuất | Lấy từ trường quantity của loại giao dịch out. Tính bằng -1 * quantity. | Số lượng của loại giao dịch (out_qty) | [Code] |
| Balance | Balance | - | Số dư | Lấy từ trường commulative_qty của lịch sử tồn kho. | Số lượng lũy kế (commulative_qty) | [Code] |
| Ref. | Ref. | - | Số tham chiếu | Chưa xác định [?] | Số tham chiếu (ref_id) | [?] |
| Date | Date | - | Ngày | Lấy từ trường date của lịch sử tồn kho. | Ngày của loại giao dịch (date) | [Code] |
| Quantity | Quantity | - | Số lượng | Lấy từ trường quantity của lịch sử tồn kho. | Số lượng của loại giao dịch (quantity) | [Code] |
| Value | Value | - | Giá trị của cột Value | Chưa xác định [?] | Chưa xác định [?] | [?] |
| A | A | - | [?] | [?] | [?] | [?] |
| B | B | - | [?] | [?] | [?] | [?] |
| C | C | - | [?] | [?] | [?] | [?] |
| D | D | - | [?] | [?] | [?] | [?] |
| 1 | 1 | - | [?] | Lấy từ trường quantity khi operation_type là 'in'. | Số lượng nhập (in_qty) | [Code] |
| 2 | 2 | - | [?] | Lấy từ trường quantity khi operation_type là 'out'. Tính bằng -1 * quantity. | Số lượng xuất (out_qty) | [Code] |
| 3 = 1x2 | 3 = 1x2 | - | [?] | Tính bằng 1 * 2. | Số lượng tồn (inv_qty) | [Code] |
| 4 | 4 | - | [?] | [?] | Giá trị nhập (in_total) | [Code] |
| 5 = 1x4 | 5 = 1x4 | - | [?] | Tính bằng 1 * 4. | Tổng giá trị (inv_total) | [Code] |
| 6 | 6 | - | Số lượng nhập | Lấy giá trị từ trường quantity của bản ghi stock_history khi operation_type là 'in'. Nếu là loại khác, giá trị bằng 0.0. | Số lượng nhập (quantity) | [Code] |
| 7 | 7 | - | Số lượng xuất | Lấy giá trị từ trường quantity của bản ghi stock_history khi operation_type là 'out'. Nếu là loại khác, giá trị bằng 0.0. | Số lượng xuất (quantity) | [Code] |
| Explanation | Explanation | - | Diễn giải | Lấy từ trường description của bản ghi stock_history. | Diễn giải (description) | [?] |
| Counterpart Account | Counterpart Account | - | Tài khoản đối ứng | Lấy từ hàm _set_counterpart_accounts dựa trên tài khoản định giá. | Tài khoản đối ứng (counterpart_account) | [Code] |
| Notes | Notes | - | Ghi chú | Lấy từ trường note của bản ghi stock_history. | Ghi chú (note) | [?] |
| Day, month | Day, month | - | [?] | [?] | [?] | [?] |
| 3=1x2 | 3=1x2 | - | [?] | [?] | [?] | [?] |
| 5=(1x4) | 5=(1x4) | - | [?] | [?] | [?] | [?] |
| 7=(1x6) | 7=(1x6) | - | [?] | [?] | [?] | [?] |
| 8 | 8 | - | [?] | [?] | [?] | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Số dư đầu kỳ
Số dư đầu kỳ được lấy từ hàm `_prepare_opening_balance_line` dựa trên sản phẩm, công ty, ngày bắt đầu và các địa điểm kho. [Code]

Dòng tổng
Hệ thống tính toán dòng tổng theo quy tắc sau:
- Dòng tổng hàng tháng: Nếu dòng tổng trước đó có tháng khác với dòng hiện tại, hệ thống sẽ chèn dòng tổng của tháng trước vào báo cáo.
- Dòng tổng cuối cùng: Nếu có dòng tổng của tháng hiện tại, hệ thống sẽ thêm vào cuối báo cáo.
- Cách tính: Dòng tổng được tính bằng cách cộng dồn các giá trị từ hàm `_prepare_month_sum_line`.

Quy tắc làm tròn
Số thập phân được lấy từ cấu hình của loại tiền tệ của công ty (trường `decimal_places` của `currency_id`). [Code]

Quy tắc ngày
- Ngày bắt đầu: Được xác định từ trường Ngày bắt đầu trên báo cáo.
- Ngày kết thúc: Được xác định từ trường Ngày kết thúc trên báo cáo.
- Năm báo cáo: Hệ thống quy đổi giờ UTC sang giờ địa phương của người dùng để xác định năm. Nếu năm bắt đầu và năm kết thúc trùng nhau, hệ thống hiển thị một năm, nếu khác nhau sẽ hiển thị dạng `YYYY - YYYY`. [Code]

## 9. Ví dụ
| Documents | Description | Lot/Serial Number | Unit Price | In | Out | Balance | Date | Quantity | Value |
|---|---|---|---|---|---|---|---|---|---|
| DOC001 | Nguyên liệu A | Lot01 | 100 | 10 | 0 | 10 | 2023-10-01 | 10 | 1000 |
| DOC002 | Nguyên liệu A | Lot01 | 100 | 0 | 5 | 5 | 2023-10-02 | 5 | 500 |
| DOC003 | Nguyên liệu A | Lot01 | 100 | 0 | 2 | 3 | 2023-10-03 | 2 | 200 |

Kiểm tra phép tính:
10 (In) + 0 (Out) = 10 (Balance)
0 (In) + (-5) (Out) = -5 (Số lượng xuất thực tế) -> 5 (Balance)
0 (In) + (-2) (Out) = -2 (Số lượng xuất thực tế) -> 3 (Balance)

> **Lưu ý:** Số liệu trên là số liệu minh họa. Cột Out được tính bằng -1 * quantity của loại giao dịch xuất để phản ánh đúng số lượng giảm trong tồn kho.

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Tồn kho → Báo cáo luật định Việt Nam → Sổ chi tiết vật liệu, dụng cụ (S10-DN) | Quản trị viên |
| Kế toán → Báo cáo → Báo cáo tồn kho → Sổ chi tiết vật liệu, dụng cụ (S10-DN) | Hiển thị đầy đủ tính năng kế toán |

## 12. Hỏi đáp
#### Cột Documents lấy từ đâu?
Lấy từ dữ liệu lịch sử tồn kho. Nguồn: Số của chứng từ. Xem mục 7.

#### Cột Description lấy từ đâu?
Lấy từ trường mô tả của chứng từ. Nguồn: Mô tả. Xem mục 7.

#### Cột Lot/Serial Number lấy từ đâu?
Lấy từ dữ liệu lịch sử tồn kho. Nguồn: Số lô/series. Xem mục 7.

#### Cột Unit Price lấy từ đâu?
Lấy từ giá đơn vị của chứng từ. Nguồn: Giá đơn vị. Xem mục 7.

#### Cột In lấy từ đâu?
Tính bằng cách lấy số lượng nếu loại nghiệp vụ là nhập. Nguồn: Số lượng nhập. Xem mục 7.

#### Bộ lọc Từ ngày ảnh hưởng gì đến số liệu?
Ảnh hưởng đến số dư đầu kỳ và các dòng phát sinh trong khoảng thời gian từ ngày bắt đầu. Xem mục 4.

#### Bộ lọc Đến ngày ảnh hưởng gì đến số liệu?
Ảnh hưởng đến số dư đầu kỳ và các dòng phát sinh trong khoảng thời gian đến ngày kết thúc. Xem mục 4.

#### Bộ lọc Kho hàng ảnh hưởng gì đến số liệu?
Ảnh hưởng đến số dư đầu kỳ và các dòng phát sinh tại Kho hàng được chọn. Xem mục 4.

#### Vì sao số dư đầu kỳ của báo cáo thay đổi khi thay đổi ngày bắt đầu?
Bộ lọc Từ ngày và Đến ngày đều ảnh hưởng đến số dư đầu kỳ. Hệ thống lọc dữ liệu dựa trên ngày bắt đầu và ngày kết thúc để xác định các dòng phát sinh trong khoảng thời gian được chọn.

#### Vì sao báo cáo hiển thị thừa dữ liệu từ các kho không liên quan?
Người dùng cần xác định rõ loại vị trí cần lọc giữa bộ lọc Kho hàng và Địa điểm Kho để tránh hiển thị thừa dữ liệu từ các kho không liên quan.

#### Vì sao báo cáo hiển thị các dòng phát sinh của Sản phẩm được chọn nhưng ở các Công ty khác?
Việc kết hợp bộ lọc Công ty và Sản phẩm sẽ lọc dữ liệu giao thoa giữa Công ty và Sản phẩm được chọn.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
