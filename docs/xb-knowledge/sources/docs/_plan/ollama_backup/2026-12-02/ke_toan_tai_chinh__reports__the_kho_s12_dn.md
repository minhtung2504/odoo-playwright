---
title: Thẻ Kho (S12-DN)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: S12-DN
report_id: l10n_vn_xb_stock_reports:wizard.l10n_vn.c200_s12dn
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Thẻ Kho (S12-DN)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Tồn kho → Báo cáo luật định Việt Nam → Thẻ Kho (S12-DN).
- Ai mở được: Quản trị viên.
- Loại: Wizard (PDF/Excel).

## 1. Báo cáo dùng để làm gì
Báo cáo Thẻ Kho (S12-DN) được sử dụng để theo dõi biến động nhập, xuất và tồn kho của sản phẩm tại các kho cụ thể trong một khoảng thời gian nhất định. Nhân viên kho và kế toán sử dụng báo cáo này để đối soát số liệu thực tế với sổ sách. Dữ liệu báo cáo được trích xuất từ lịch sử biến động kho của sản phẩm.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Tồn kho → Báo cáo luật định Việt Nam → Thẻ Kho (S12-DN) | Quản trị viên |
| Kế toán → Báo cáo → Báo cáo tồn kho → Thẻ Kho (S12-DN) | Hiển thị đầy đủ tính năng kế toán |

## 3. Các cách xem và khác biệt
Báo cáo Thẻ Kho (S12-DN) cung cấp thông tin chi tiết về biến động và tồn kho của sản phẩm tại các kho trong kỳ báo cáo. Người dùng có thể truy cập báo cáo qua các đường dẫn sau:
*   Tồn kho → Báo cáo luật định Việt Nam → Thẻ Kho (S12-DN)
*   Kế toán → Báo cáo → Báo cáo tồn kho → Thẻ Kho (S12-DN)

Quyền truy cập:
*   Quản trị viên
*   Hiển thị đầy đủ tính năng kế toán

### Cách xem và khác biệt

| Cách xem | Nút | Kiểm tra trước khi chạy | Khác biệt |
| :--- | :--- | :--- | :--- |
| In PDF | Print | Không kiểm tra | - |

> **Lưu ý:** Hệ thống hiện chưa hỗ trợ xuất Excel và xem trực tiếp trên màn hình cho báo cáo này.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc | Mặc định | Hệ thống lọc thế nào | Ảnh hưởng |
|---|---|---|---|
| Từ ngày | ... | Hệ thống lọc dữ liệu theo công ty, từ ngày, đến ngày và kho hàng. | Ảnh hưởng đến số dư đầu kỳ, dòng phát sinh và dòng tổng. |
| Đến ngày | [?] | [?] | [?] |
| Kho hàng (ẩn theo điều kiện) | - | [?] | [?] |
| Địa điểm Kho (ẩn theo điều kiện) | - | [?] | [?] |
| Công ty (ẩn theo điều kiện) | Công ty đang chọn | [?] | [?] |
| Báo cáo có nhóm sản phẩm áp dụng phương pháp tính phí FIFO (ẩn theo điều kiện) | - | [?] | [?] |
| Sản phẩm | - | [?] | [?] |
| Ngày mở sổ (ẩn theo điều kiện) | - | [?] | [?] |

### 4.1 Tổ hợp bộ lọc dễ nhầm
*   Từ ngày và Đến ngày: Hệ thống lọc dữ liệu theo công ty, từ ngày, đến ngày và kho hàng. Tổ hợp này ảnh hưởng đến số dư đầu kỳ, dòng phát sinh và dòng tổng. Để tránh sai lệch, cần đảm bảo khoảng thời gian chọn bao quát đủ các biến động kho cần kiểm tra.
*   Từ ngày và Sản phẩm: Hệ thống lọc dữ liệu theo công ty, từ ngày, đến ngày và kho hàng. Việc chọn sản phẩm đơn lẻ trong một khoảng thời gian cụ thể sẽ ảnh hưởng đến số dư đầu kỳ, dòng phát sinh và dòng tổng của sản phẩm đó. Cần kiểm tra kỹ sản phẩm có thuộc nhiều kho khác nhau hay không.
*   Từ ngày và Công ty: Hệ thống lọc dữ liệu theo công ty, từ ngày, đến ngày và kho hàng. Việc chọn công ty sẽ giới hạn dữ liệu trong phạm vi đơn vị đó, ảnh hưởng đến số dư đầu kỳ, dòng phát sinh và dòng tổng. Cần lưu ý khi kiểm tra hàng hóa luân chuyển giữa các công ty.

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ lịch sử biến động kho của sản phẩm được chọn trong khoảng thời gian từ ngày bắt đầu đến ngày kết thúc.
*   Hệ thống lọc dữ liệu theo công ty và các địa điểm kho được xác định từ điều kiện truy vấn.
*   Dữ liệu chỉ bao gồm các dòng biến động của sản phẩm cụ thể trong khoảng thời gian được chọn.
*   Các dòng dữ liệu không thuộc về sản phẩm hoặc địa điểm kho được chọn sẽ bị loại bỏ khỏi báo cáo.
*   Dữ liệu được lấy từ các bản ghi lịch sử tồn kho dựa trên mã sản phẩm, địa điểm và ngày kết thúc. [Code]

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Thẻ Kho (S12-DN) hiển thị thông tin biến động tồn kho của sản phẩm trong một khoảng thời gian xác định.

Báo cáo được chia thành các khối dữ liệu sau:
*   Thông tin chung: Hiển thị đơn vị tính của sản phẩm.
*   Chi tiết biến động: Hiển thị danh sách các dòng phát sinh trong khoảng thời gian từ ngày bắt đầu đến ngày kết thúc.
*   Tổng cộng: Dòng tổng nằm ở cuối báo cáo, hiển thị tổng hợp dữ liệu của các dòng phát sinh.

Thứ tự sắp xếp các dòng dữ liệu dựa trên lịch sử tồn kho của sản phẩm tại các địa điểm được chọn.

Dòng tổng được hệ thống tự động tính toán và chèn vào vị trí cuối cùng của báo cáo sau khi duyệt qua toàn bộ danh sách biến động.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| # | # | - | [?] | [?] | [?] | [?] |
| Date | Date | - | [?] | [?] | [?] | [?] |
| Ref. | Ref. | - | [?] | [?] | [?] | [?] |
| Description | Description | - | [?] | [?] | [?] | [?] |
| Date of Operation | Date of Operation | - | [?] | [?] | [?] | [?] |
| Quantity | Quantity | - | [?] | [?] | [?] | [?] |
| Accounting Dept. | Accounting Dept. | - | [?] | [?] | [?] | [?] |
| In | In | - | [?] | [?] | [?] | [?] |
| Out | Out | - | [?] | [?] | [?] | [?] |
| Balance | Balance | - | [?] | [?] | [?] | [?] |
| A | A | - | [?] | Lấy từ dữ liệu báo cáo. | Thông tin A (A) | [Code] |
| B | B | - | [?] | [?] | [?] | [?] |
| C | C | - | [?] | [?] | [?] | [?] |
| D | D | - | [?] | [?] | [?] | [?] |
| E | E | - | [?] | [?] | [?] | [?] |
| F | F | - | Số thứ tự của dòng báo cáo | Số thứ tự tăng dần từ 1 | Số thứ tự (F) | [Code] |
| 1 | 1 | - | Số lượng tồn kho | Lấy từ dữ liệu lịch sử tồn kho | Số lượng (1) | [Code] |
| 2 | 2 | - | Số lượng tồn kho tại thời điểm | Lấy từ dữ liệu lịch sử tồn kho | Số lượng tồn kho tại thời điểm (2) | [Code] |
| 3 | 3 | - | Số lượng tồn kho tại thời điểm | Lấy từ đơn vị tính của sản phẩm | Đơn vị tính (3) | [Code] |
| G | G | - | Ghi chú | Lấy từ dữ liệu lịch sử tồn kho | Ghi chú (G) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Dòng tổng
Công thức: Tổng cộng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Quy tắc làm tròn: Không có.
Quy tắc ngày: Tính toán dựa trên dữ liệu trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.

Số dư đầu kỳ
Không có dòng tổng riêng.

Số dư cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo Thẻ Kho (S12-DN) cung cấp thông tin chi tiết về biến động tồn kho của sản phẩm. Người dùng có thể xem báo cáo này qua các đường dẫn:
*   Tồn kho → Báo cáo luật định Việt Nam → Thẻ Kho (S12-DN)
*   Kế toán → Báo cáo → Báo cáo tồn kho → Thẻ Kho (S12-DN)

Người dùng sử dụng nút Print để xuất báo cáo dưới định dạng PDF.

#### Bảng cột

| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| # | # | - | [?] | [?] | [?] | [?] |
| Date | Date | - | [?] | [?] | [?] | [?] |
| Ref. | Ref. | - | [?] | [?] | [?] | [?] |
| Description | Description | - | [?] | [?] | [?] | [?] |
| Date of Operation | Date of Operation | - | [?] | [?] | [?] | [?] |
| Quantity | Quantity | - | [?] | [?] | [?] | [?] |
| Accounting Dept. | Accounting Dept. | - | [?] | [?] | [?] | [?] |
| In | In | - | [?] | [?] | [?] | [?] |
| Out | Out | - | [?] | [?] | [?] | [?] |
| Balance | Balance | - | [?] | [?] | [?] | [?] |
| A | A | - | [?] | Lấy từ dữ liệu báo cáo. | Thông tin A (`A`) | [Code] |
| B | B | - | [?] | [?] | [?] | [?] |
| C | C | - | [?] | [?] | [?] | [?] |
| D | D | - | [?] | [?] | [?] | [?] |
| E | E | - | [?] | [?] | [?] | [?] |
| F | F | - | Số thứ tự của dòng báo cáo | Số thứ tự tăng dần từ 1 | Số thứ tự (`F`) | [Code] |
| 1 | 1 | - | Số lượng tồn kho | Lấy từ dữ liệu lịch sử tồn kho | Số lượng (`1`) | [Code] |
| 2 | 2 | - | Số lượng tồn kho tại thời điểm | Lấy từ dữ liệu lịch sử tồn kho | Số lượng tồn kho tại thời điểm (`2`) | [Code] |
| 3 | 3 | - | Số lượng tồn kho tại thời điểm | Lấy từ đơn vị tính của sản phẩm | Đơn vị tính (`3`) | [Code] |
| G | G | - | Ghi chú | Lấy từ dữ liệu lịch sử tồn kho | Ghi chú (`G`) | [Code] |

#### Ví dụ

Ví dụ số liệu minh họa cho báo cáo Thẻ Kho (S12-DN).

| F | 1 | 2 | 3 | G |
|---|---|---|---|---|
| 1 | 10 | 10 | Cái | Đã nhập kho |
| 2 | 10 | 15 | Cái | Nhập thêm 5 |
| 3 | 15 | 15 | Cái | Đã xuất bán |

Kiểm tra phép tính:
10 + 5 = 15

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Tồn kho → Báo cáo luật định Việt Nam → Thẻ Kho (S12-DN) | Quản trị viên |
| Kế toán → Báo cáo → Báo cáo tồn kho → Thẻ Kho (S12-DN) | Hiển thị đầy đủ tính năng kế toán |

## 12. Hỏi đáp
#### Cột A lấy từ đâu?
Lấy từ dữ liệu báo cáo. Nguồn: Thông tin A (A). Xem mục 7.

#### Cột F lấy từ đâu?
Số thứ tự tăng dần từ 1. Nguồn: Số thứ tự (F). Xem mục 7.

#### Cột 1 lấy từ đâu?
Lấy từ dữ liệu lịch sử tồn kho. Nguồn: Số lượng (1). Xem mục 7.

#### Cột 2 lấy từ đâu?
Lấy từ dữ liệu lịch sử tồn kho. Nguồn: Số lượng tồn kho tại thời điểm (2). Xem mục 7.

#### Cột 3 lấy từ đâu?
Lấy từ đơn vị tính của sản phẩm. Nguồn: Đơn vị tính (3). Xem mục 7.

#### Bộ lọc Từ ngày ảnh hưởng gì đến số liệu?
Ảnh hưởng đến số dư đầu kỳ, dòng phát sinh và dòng tổng. Mặc định: .... Xem mục 4.

#### Vì sao số dư đầu kỳ và cuối kỳ không có dòng tổng riêng?
Hệ thống không thiết lập dòng tổng riêng cho số dư đầu kỳ và số dư cuối kỳ.

#### Vì sao báo cáo có sự khác biệt giữa các dòng phát sinh và dòng tổng?
Dòng tổng được tính toán dựa trên dữ liệu trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.

#### Vì sao việc chọn Sản phẩm ảnh hưởng đến số dư đầu kỳ và dòng phát sinh?
Việc chọn sản phẩm đơn lẻ trong một khoảng thời gian cụ thể sẽ ảnh hưởng đến số dư đầu kỳ, dòng phát sinh và dòng tổng của sản phẩm đó.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
