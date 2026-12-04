---
title: Sổ chi tiết vật liệu, dụng cụ (S10-DN)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: S10-DN
report_id: l10n_vn_xb_stock_reports:wizard.l10n_vn.c200_s10dn
do_tin_cay: Code
cap_nhat: 2026-12-02
nguon: ollama
---
# Sổ chi tiết vật liệu, dụng cụ (S10-DN)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-02 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.
> Phiên bản: hệ thống đang cài 17.0.2.0.10, source đọc được 17.0.2.0.8; số liệu và cảnh báo có thể khác, cần đối chiếu source mới.

## Thẻ tra cứu nhanh
- Mở ở: Tồn kho → Báo cáo luật định Việt Nam → Sổ chi tiết vật liệu, dụng cụ (S10-DN).
- Ai mở được: Quản trị viên.
- Loại: Wizard (PDF/Excel).

## 1. Báo cáo dùng để làm gì
Báo cáo Sổ chi tiết vật liệu, dụng cụ (S10-DN) được sử dụng để theo dõi biến động nhập, xuất và tồn kho của vật liệu, dụng cụ trong kỳ báo cáo. Báo cáo này dành cho kế toán kho và quản lý kho để kiểm soát số lượng và giá trị hàng hóa. Dữ liệu được lấy từ các chứng từ giao dịch kho và số dư tồn kho của sản phẩm.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Tồn kho → Báo cáo luật định Việt Nam → Sổ chi tiết vật liệu, dụng cụ (S10-DN) | Quản trị viên |
| Kế toán → Báo cáo → Báo cáo tồn kho → Sổ chi tiết vật liệu, dụng cụ (S10-DN) | Hiển thị đầy đủ tính năng kế toán |

## 3. Các cách xem và khác biệt
| Cách xem | Nút | Kiểm tra trước khi chạy | Khác biệt |
| - | Print | Không kiểm tra | - |

Lưu ý: Hệ thống hỗ trợ xuất báo cáo dưới dạng PDF thông qua nút Print. Việc lựa chọn mẫu báo cáo phụ thuộc vào cấu hình của báo cáo.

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
*   Từ ngày và Đến ngày: Hệ thống lọc dữ liệu dựa trên ngày bắt đầu và ngày kết thúc. Tổ hợp này ảnh hưởng đến cả số dư đầu kỳ và các dòng phát sinh trong khoảng thời gian được chọn. Để tránh sai lệch, cần đảm bảo khoảng thời gian chọn bao quát đầy đủ các nghiệp vụ cần kiểm tra.
*   Kho hàng và Địa điểm Kho: Hệ thống lọc dữ liệu theo Kho hàng và Địa điểm Kho được chọn. Tổ hợp này ảnh hưởng đến số dư đầu kỳ và các dòng phát sinh tại các vị trí cụ thể. Cần kiểm tra kỹ sự khác biệt giữa Kho hàng và Địa điểm Kho để tránh bỏ sót dữ liệu.
*   Công ty và Sản phẩm: Hệ thống lọc dữ liệu theo Công ty và Sản phẩm được chọn. Tổ hợp này ảnh hưởng đến số dư đầu kỳ và các dòng phát sinh của Sản phẩm thuộc Công ty đó. Cần đảm bảo Sản phẩm được chọn thuộc về Công ty đang lọc để kết quả chính xác.

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ lịch sử tồn kho của sản phẩm dựa trên các điều kiện: công ty, sản phẩm và các địa điểm lưu trữ được chọn trong báo cáo.
*   Hệ thống lọc các dòng dữ liệu dựa trên khoảng thời gian từ ngày bắt đầu đến trước ngày kết thúc, và chỉ bao gồm các dòng có sản phẩm khớp với sản phẩm được chọn.
*   Các dòng dữ liệu có địa điểm lưu trữ nằm trong danh sách loại trừ (counter_location_id) sẽ bị loại bỏ khỏi báo cáo.
*   Dữ liệu bao gồm số lượng nhập, số lượng xuất, tổng giá trị nhập, tổng giá trị xuất, số lượng tồn kho lũy kế và tổng giá trị tồn kho lũy kế.
*   Báo cáo bao gồm dòng số dư đầu kỳ được tính toán dựa trên dữ liệu tồn kho tại thời điểm bắt đầu.
*   Dữ liệu được nhóm và hiển thị theo thứ tự thời gian tăng dần.
*   Đối với báo cáo loại C99, hệ thống loại bỏ dòng cuối cùng của báo cáo gốc trước khi thực hiện các xử lý bổ sung về tài khoản và nhóm tài khoản.
*   Báo cáo loại C99 thực hiện gộp nhóm dữ liệu theo tháng và hiển thị dòng tổng cho mỗi tháng.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Sổ chi tiết vật liệu, dụng cụ (S10-DN) hiển thị thông tin tồn kho của sản phẩm trong một khoảng thời gian xác định.

#### Cấu trúc nội dung
Báo cáo được chia thành các khối dữ liệu sau:
*   Số dư đầu kỳ: Hiển thị số lượng và giá trị tồn kho tại thời điểm bắt đầu của khoảng thời gian báo cáo.
*   Dòng phát sinh: Hiển thị các nghiệp vụ nhập và xuất trong kỳ.
*   Dòng tổng: Hiển thị tổng cộng cho từng tháng hoặc tổng cộng cuối báo cáo.

#### Thứ tự sắp xếp
Dữ liệu trong báo cáo được sắp xếp theo thứ tự thời gian tăng dần (`date` ASC).

#### Vị trí dòng tổng
Dòng tổng được hiển thị tại các vị trí sau:
*   Tổng cộng theo tháng: Xuất hiện sau mỗi nhóm dữ liệu phát sinh của tháng đó.
*   Tổng cộng cuối báo cáo: Xuất hiện ở dòng cuối cùng của báo cáo.

> **Lưu ý:** Báo cáo này được thiết kế để hiển thị chi tiết biến động của từng sản phẩm dựa trên lịch sử tồn kho.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Documents | Documents | - | Chứng từ liên quan đến nghiệp vụ. | Lấy từ dữ liệu chứng từ. | Chứng từ (stock_history.name) | [?] |
| Description | Description | - | [?] | [?] | [?] | [?] |
| Lot/Serial Number | Lot/Serial Number | - | [?] | [?] | [?] | [?] |
| Unit Price | Unit Price | - | [?] | [?] | [?] | [?] |
| In | In | - | Số lượng nhập. | Lấy từ trường quantity khi operation_type là in. | Số lượng nhập (in_qty) | [Code] |
| Out | Out | - | Số lượng xuất. | Lấy từ trường quantity khi operation_type là out và nhân với -1. | Số lượng xuất (out_qty) | [Code] |
| Balance | Balance | - | Số dư. | Lấy từ trường commulative_qty. | Số dư (inv_qty) | [Code] |
| Ref. | Ref. | - | Chứng từ. | Chưa xác định [?] | Chứng từ (Ref.) | [?] |
| Date | Date | - | [?] | [?] | [?] | [?] |
| Quantity | Quantity | - | [?] | [?] | [?] | [?] |
| Value | Value | - | [?] | [?] | [?] | [?] |
| A | A | - | [?] | [?] | [?] | [?] |
| B | B | - | Số lượng nhập, cho biết tổng lượng hàng nhập vào kho. | Lấy giá trị quantity từ loại giao dịch in. | Số lượng nhập (in_qty) | [Code] |
| C | C | - | [?] | Tính bằng cách lấy -1 * quantity từ loại giao dịch out. | Số lượng xuất (out_qty) | [Code] |
| D | D | - | Tổng giá trị nhập, cho biết tổng giá trị hàng nhập vào kho. | Tính bằng cách lấy quantity * price_unit từ loại giao dịch in. | Tổng giá trị nhập (in_total) | [Code] |
| 1 | 1 | - | Tổng giá trị xuất, cho biết tổng giá trị hàng xuất ra khỏi kho. | Tính bằng cách lấy -1 * quantity * price_unit từ loại giao dịch out. | Tổng giá trị xuất (out_total) | [Code] |
| 2 | 2 | - | Số lượng nhập. | Lấy giá trị từ trường quantity khi operation_type là in. | Số lượng nhập (in_qty) | [Code] |
| 3 = 1x2 | 3 = 1x2 | - | Giá trị nhập. | Tính bằng cách nhân quantity với price_unit khi operation_type là in. | Giá trị nhập (in_total) | [Code] |
| 4 | 4 | - | Số lượng xuất. | Lấy giá trị từ trường quantity khi operation_type là out. | Số lượng xuất (out_qty) | [Code] |
| 5 = 1x4 | 5 = 1x4 | - | Giá trị xuất. | Tính bằng cách nhân quantity với price_unit khi operation_type là out. | Giá trị xuất (out_total) | [Code] |
| 6 | 6 | - | Số lượng nhập. | Lấy giá trị từ trường quantity của loại giao dịch in. Nếu loại giao dịch không phải in, giá trị bằng 0.0. | Số lượng nhập (quantity) | [Code] |
| 7 | 7 | - | Số lượng xuất. | Lấy giá trị từ trường quantity của loại giao dịch out. Nếu loại giao dịch không phải out, giá trị bằng 0.0. | Số lượng xuất (quantity) | [Code] |
| Explanation | Explanation | - | Diễn giải. | Chưa xác định [?] | Chưa xác định [?] | [?] |
| Counterpart Account | Counterpart Account | - | Tài khoản đối ứng. | Lấy từ tài khoản đối ứng của bút toán. | Tài khoản đối ứng (counterpart_account) | [Code] |
| Notes | Notes | - | Ghi chú cho dòng báo cáo. | Lấy từ trường ghi chú của báo cáo. | Ghi chú (report.notes) | [?] |
| Day, month | Day, month | - | Thời gian phát sinh nghiệp vụ. | Lấy từ trường ngày của báo cáo. | Ngày (report.date) | [?] |
| 3=1x2 | 3=1x2 | - | Giá trị tính toán dựa trên tích của cột 1 và cột 2. | Tính bằng cách nhân giá trị cột 1 với giá trị cột 2. | Giá trị tính toán (report.value_3) | [?] |
| 5=(1x4) | 5=(1x4) | - | Giá trị tính hóa dựa trên tích của cột 1 và giá trị cột 4. | Tính bằng cách nhân giá trị cột 1 với giá trị cột 4. | Giá trị tính toán (report.value_5) | [?] |
| 7=(1x6) | 7=(1x6) | - | Số lượng nhập | Lấy giá trị từ trường quantity khi operation_type là in. Nếu không phải là in thì bằng 0.0. | Số lượng nhập (in_qty) | [?] |
| 8 | 8 | - | [?] | Lấy giá trị từ trường quantity khi operation_type là out. Nếu không phải là out thì bằng -1 * sh.quantity. | Số lượng xuất (out_qty) | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Số dư đầu kỳ
Số dư đầu kỳ được lấy từ hàm chuẩn của hệ thống dựa trên sản phẩm, công ty và các địa điểm kho được chọn trong khoảng thời gian báo cáo.

Dòng tổng
Hệ thống tính toán dòng tổng dựa trên các quy tắc sau:
*   Dòng tổng cuối cùng: Được tạo ra khi xử lý dòng cuối cùng của danh sách kết quả.
*   Dòng tổng theo tháng: Đối với báo cáo có phân loại tài khoản, hệ thống tự động chèn dòng tổng khi phát hiện sự thay đổi về tháng giữa các dòng liên tiếp.
*   Cách tính: Dòng tổng được tính bằng cách cộng dồn các giá trị từ các dòng phát sinh trong cùng một nhóm (tháng hoặc cuối danh sách).

Quy tắc làm tròn
Số thập phân được lấy từ cấu hình của đơn vị tiền tệ tương ứng với công ty được chọn trên báo cáo.

Quy tắc ngày
*   Ngày bắt đầu: Được mặc định là ngày 01 tháng 01 của năm bắt đầu.
*   Thời gian in: Được chuyển đổi từ giờ UTC sang giờ địa phương của người dùng hiện tại.

## 9. Ví dụ
Báo cáo Sổ chi tiết vật liệu, dụng cụ (S10-DN) cung cấp thông tin chi tiết về biến động nhập, xuất và tồn kho của vật liệu, dụng cụ trong kỳ báo cáo.

Đường dẫn menu:
*   Tồn kho → Báo cáo luật định Việt Nam → Sổ chi tiết vật liệu, dụng cụ (S10-DN)
*   Kế toán → Báo cáo → Báo cáo tồn kho → Sổ chi tiết vật liệu, dụng cụ (S10-DN)

Cách xem báo cáo:
Người dùng có thể xem báo cáo thông qua nút Print để xuất file PDF.

### Bảng cột



### Ví dụ

Số liệu minh họa:

| Documents | Description | Lot/Serial Number | Unit Price | In | Out | Balance | Ref. | Date | Quantity | Value | A | B | C | D | 1 | 2 | 3 = 1x2 | 4 | 5 = 1x4 | 6 | 7 | Explanation | Counterpart Account | Notes | Day, month | 3=1x2 | 5=(1x4) | 7=(1x6) | 8 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| INV/001 | Nhập kho | LOT01 | 100 | 10 | 0 | 100 | - | 2023-10-01 | 10 | 1000 | - | 10 | - | 1000 | - | 10 | - | 0 | 1000 | 10 | 0 | Nhập hàng | 111 | - | 2023-10-01 | 10 | 1000 | 10 | 0 |
| INV/002 | Xuất bán | LOT01 | 100 | 0 | -5 | 95 | - | 2023-10-02 | 0 | -50 | - | 0 | -5 | -50 | 50 | -5 | -250 | -5 | -250 | 0 | -5 | Bán hàng | 111 | - | 2023-10-02 | -5 | -250 | -5 | -5 |

Kiểm tra phép tính:
10 + 0 = 10 (Cột B + Cột C = Cột D)
10 * 100 = 1000 (Cột B * Unit Price = Cột D)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Tồn kho → Báo cáo luật định Việt Nam → Sổ chi tiết vật liệu, dụng cụ (S10-DN) | Quản trị viên |
| Kế toán → Báo cáo → Báo cáo tồn kho → Sổ chi tiết vật liệu, dụng cụ (S10-DN) | Hiển thị đầy đủ tính năng kế toán |

## 12. Hỏi đáp
#### Cột Documents lấy từ đâu?
Lấy từ dữ liệu chứng từ. Nguồn: Chứng từ. Xem mục 7.

#### Cột In lấy từ đâu?
Lấy từ trường quantity khi operation_type là in. Nguồn: Số lượng nhập. Xem mục 7.

#### Cột Out lấy từ đâu?
Lấy từ trường quantity khi operation_type là out và nhân với -1. Nguồn: Số lượng xuất. Xem mục 7.

#### Cột Balance lấy từ đâu?
Lấy từ trường commulative_qty. Nguồn: Số dư. Xem mục 7.

#### Cột B lấy từ đâu?
Lấy giá trị quantity từ loại giao dịch in. Nguồn: Số lượng nhập. Xem mục 7.

#### Bộ lọc Từ ngày ảnh hưởng gì đến số liệu?
Ảnh hưởng đến số dư đầu kỳ và các dòng phát sinh trong khoảng thời gian từ ngày bắt đầu. Xem mục 4.

#### Bộ lọc Đến ngày ảnh hưởng gì đến số liệu?
Ảnh hưởng đến số dư đầu kỳ và các dòng phát sinh trong khoảng thời gian đến ngày kết thúc. Xem mục 4.

#### Bộ lọc Kho hàng ảnh hưởng gì đến số liệu?
Ảnh hưởng đến số dư đầu kỳ và các dòng phát sinh tại Kho hàng được chọn. Xem mục 4.

#### Vì sao số dư đầu kỳ của sản phẩm A không khớp với báo cáo?
Do bộ lọc Từ ngày và Đến ngày ảnh hưởng đến số dư đầu kỳ và các dòng phát sinh trong khoảng thời gian được chọn.

#### Vì sao báo cáo thiếu dòng dữ liệu của một số sản phẩm?
Do bộ lọc Kho hàng và Địa điểm Kho ảnh hưởng đến số dư đầu kỳ và các dòng phát sinh tại các vị trí cụ thể.

#### Vì sao dòng tổng của báo cáo có sự thay đổi giữa các tháng?
Do hệ thống tự động chèn dòng tổng khi phát hiện sự thay đổi về tháng giữa các dòng liên tiếp.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
