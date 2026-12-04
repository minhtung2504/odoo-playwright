---
title: Bảng kê Xuất-Nhập-Tồn (S11-DN)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: S11-DN
report_id: l10n_vn_xb_stock_reports:wizard.l10n_vn.c200_s11dn
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Bảng kê Xuất-Nhập-Tồn (S11-DN)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Tồn kho → Báo cáo luật định Việt Nam → Bảng kê Xuất-Nhập-Tồn (S11-DN).
- Ai mở được: Quản trị viên.
- Loại: Wizard (PDF/Excel).

## 1. Báo cáo dùng để làm gì
Báo cáo Bảng kê Xuất-Nhập-Tồn (S11-DN) dùng để theo dõi biến động và số dư của hàng hóa trong kho theo từng loại mặt hàng. Nhân viên kế toán và quản lý kho sử dụng báo cáo này để đối soát số liệu tồn kho thực tế với sổ sách kế toán. Báo cáo lấy số liệu từ các chứng từ nhập kho và xuất kho trong hệ thống.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Tồn kho → Báo cáo luật định Việt Nam → Bảng kê Xuất-Nhập-Tồn (S11-DN) | Quản trị viên |
| Kế toán → Báo cáo → Báo cáo tồn kho → Bảng kê Xuất-Nhập-Tồn (S11-DN) | Hiển thị đầy đủ tính năng kế toán |

## 3. Các cách xem và khác biệt
Báo cáo Bảng kê Xuất-Nhập-Tồn (S11-DN) cung cấp thông tin về biến động và tồn kho của hàng hóa. Người dùng có thể truy cập báo cáo qua các đường dẫn sau:
*   Tồn kho → Báo cáo luật định Việt Nam → Bảng kê Xuất-Nhập-Tồn (S11-DN)
*   Kế toán → Báo cáo → Báo cáo tồn kho → Bảng kê Xuất-Nhập-Tồn (S11-DN)

Các quyền truy cập yêu cầu:
*   Quản trị viên
*   Hiển thị đầy đủ tính năng kế toán

### Cách xem và khác biệt

| Cách xem | Nút | Kiểm tra trước khi chạy | Khác biệt |
| :--- | :--- | :--- | :--- |
| In PDF | Print | Không kiểm tra | - |
| Xuất Excel | Export XLSX | Không kiểm tra | - |
| Xem trực tiếp | - | - | - |

> **Lưu ý:** Hệ thống hiện chưa hỗ trợ xem trực tiếp báo cáo này trên màn hình.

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
*   Từ ngày và Đến ngày: Hệ thống lọc dữ liệu dựa trên khoảng thời gian lựa chọn. Nếu chọn khoảng thời gian không chứa ngày phát sinh của bút toán, số liệu sẽ không hiển thị. Cần kiểm tra kỹ khoảng thời gian bao gồm cả ngày bắt đầu và ngày kết thúc của kỳ báo cáo.
*   Công ty: Hệ thống lọc theo công ty đang chọn. Nếu chọn sai công ty, dữ liệu của công ty khác sẽ không xuất hiện hoặc dữ liệu của công ty hiện tại bị thiếu. Cần đảm bảo chọn đúng công ty quản lý kho hàng cần báo cáo.
*   Nhóm Sản phẩm: Hệ thống lọc theo nhóm sản phẩm được chọn. Nếu không chọn hoặc chọn sai nhóm, các sản phẩm thuộc nhóm khác sẽ bị loại bỏ khỏi báo cáo. Cần đối chiếu danh mục sản phẩm với nhóm sản phẩm quy định trong báo cáo.
*   Kho hàng và Địa điểm Kho: Hệ thống lọc theo kho hàng và địa điểm kho được chọn. Nếu chọn sai kho, số liệu tồn kho của các kho khác sẽ không hiển thị. Cần xác định chính xác kho hàng cần kiểm tra trước khi lọc.
*   Báo cáo có nhóm sản phẩm áp dụng phương pháp tính phí FIFO: Hệ thống lọc dựa trên điều kiện áp dụng phương pháp tính phí FIFO. Nếu chọn sai điều kiện này, báo cáo có thể hiển thị sai loại sản phẩm hoặc không hiển thị sản phẩm nào. Cần xác định rõ sản phẩm có áp dụng phương pháp FIFO hay không trước khi lọc.

## 5. Dữ liệu nào được đưa vào
Báo cáo cung cấp thông tin chi tiết về biến động nhập, xuất và tồn kho của hàng hóa trong một khoảng thời gian nhất định.

#### Dữ liệu nào được đưa vào
Báo cáo lấy dữ liệu từ các chứng từ sau:
*   Chứng từ nhập kho: Lấy từ các loại chứng từ có tác động tăng số lượng tồn kho.
*   Chứng từ xuất kho: Lấy từ các loại chứng từ có tác động giảm số lượng tồn kho.
*   Điều kiện chọn dòng:
    *   Công ty: Lọc theo công ty được chọn trên báo cáo.
    *   Kho: Lọc theo kho được chọn trên báo cáo.
    *   Khoảng ngày: Lọc theo ngày chứng từ trong khoảng thời gian chọn.
    *   Trạng thái: Chỉ lấy các chứng từ đã được xác nhận (Posted).
*   Loại trừ: Các chứng từ không thuộc loại nhập hoặc xuất kho hoặc các chứng từ đang ở trạng thái dự thảo (Draft) sẽ không được đưa vào báo cáo.
*   Dòng dữ liệu: Báo cáo lấy các dòng phát sinh từ các bút toán liên quan đến biến động hàng hóa. [Code]

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu bằng thông tin chung về đơn vị và kỳ báo cáo. Nội dung báo cáo được chia thành các khối dữ liệu theo loại mặt hàng và nhóm hàng hóa.

Thứ tự sắp xếp các dòng dữ liệu dựa trên mã hàng hóa và tên hàng hóa. Các dòng tổng được hiển thị sau mỗi nhóm hàng hóa hoặc cuối mỗi loại mặt hàng tùy theo cấu hình hiển thị.

Báo cáo hiển thị các cột sau:

| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Mã hàng | `product_ref` | `product_ref` | Mã định danh hàng hóa | Lấy từ thông tin sản phẩm | Mã của sản phẩm (`product_ref`) |
| Tên hàng | `name` | `name` | Tên gọi của hàng hóa | Lấy từ thông tin sản phẩm | Tên của sản phẩm (`name`) |
| Đơn vị tính | `uom` | `uom` | Đơn vị đo lường | Lấy từ thông tin sản phẩm | Đơn vị tính của sản phẩm (`uom`) |
| Số lượng tồn đầu | `initial_qty` | `initial_qty` | Số lượng hàng tồn tại thời điểm bắt đầu kỳ | Tổng số lượng tồn từ các bút toán nhập trước kỳ | Số lượng tồn đầu (`initial_qty`) |
| Số lượng nhập | `in_qty` | `in_qty` | Số lượng hàng nhập trong kỳ | Tổng số lượng từ các bút toán nhập trong kỳ | Số lượng nhập (`in_qty`) |
| Số lượng xuất | `out_qty` | `out_qty` | Số lượng hàng xuất trong kỳ | Tổng số lượng từ các bút toán xuất trong kỳ | Số lượng xuất (`out_qty`) |
| Số lượng tồn cuối | `final_qty` | `final_qty` | Số lượng hàng tồn tại thời điểm kết thúc kỳ | Tính bằng: Tồn đầu + Nhập - Xuất | Số lượng tồn cuối (`final_qty`) |
| Đơn giá | `price` | `price` | Giá trị của hàng hóa | Lấy từ đơn giá sản phẩm | Đơn giá (`price`) |
| Thành tiền | `amount` | `amount` | Tổng giá trị hàng hóa | Tính bằng: Số lượng * Đơn giá | Thành tiền (`amount`) |
| Tồn đầu (không hiện) | `initial_qty` | `initial_qty` | Số lượng tồn đầu | Chưa xác định [?] | Số lượng tồn đầu (`initial_qty`) |

## 7. Các cột
Không có cột khai báo tĩnh [?]. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Báo cáo cung cấp thông tin về biến động nhập, xuất và tồn kho của hàng hóa trong kỳ. Người dùng có thể xem báo cáo này qua các đường dẫn:
*   Tồn kho → Báo cáo luật định Việt Nam → Bảng kê Xuất-Nhập-Tồn (S11-DN)
*   Kế toán → Báo cáo → Báo cáo tồn kho → Bảng kê Xuất-Nhập-Tồn (S11-DN)

Người dùng sử dụng nút Print để xuất báo cáo định dạng PDF và nút Export XLSX để xuất báo cáo định dạng Excel.

#### Dòng tổng, số dư đầu kỳ và cuối kỳ

Không có dòng tổng riêng.

Số dư đầu kỳ và cuối kỳ chưa xác định [?].

## 9. Ví dụ
| Tên hàng hóa | Đơn vị tính | Số lượng tồn đầu kỳ | Số lượng nhập trong kỳ | Số lượng xuất trong kỳ | Số lượng tồn cuối kỳ |
| - | - | - | - | - | - |
| Sản phẩm A | Cái | 100 | 50 | 30 | 120 |
| Sản phẩm B | Cái | 200 | 100 | 50 | 250 |
| Sản phẩm C | Cái | 50 | 20 | 10 | 60 |

Phép tính kiểm tra:
Số lượng tồn đầu kỳ (100) + Số lượng nhập trong kỳ (50) - Số lượng xuất trong kỳ (30) = Số lượng tồn cuối kỳ (120).

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Tồn kho → Báo cáo luật định Việt Nam → Bảng kê Xuất-Nhập-Tồn (S11-DN) | Quản trị viên |
| Kế toán → Báo cáo → Báo cáo tồn kho → Bảng kê Xuất-Nhập-Tồn (S11-DN) | Hiển thị đầy đủ tính năng kế toán |

## 12. Hỏi đáp
#### Vì sao báo cáo thiếu dữ liệu khi chọn khoảng thời gian?
Hệ thống lọc dữ liệu dựa trên khoảng thời gian lựa chọn. Nếu chọn khoảng thời gian không chứa ngày phát sinh của bút toán, số liệu sẽ không hiển thị.

#### Vì sao báo cáo không hiển thị dữ liệu của công ty khác?
Hệ thống lọc theo công ty đang chọn. Nếu chọn sai công ty, dữ liệu của công ty khác sẽ không xuất hiện.

#### Vì sao báo cáo thiếu sản phẩm thuộc các nhóm khác?
Hệ thống lọc theo nhóm sản phẩm được chọn. Nếu không chọn hoặc chọn sai nhóm, các sản phẩm thuộc nhóm khác sẽ bị loại bỏ khỏi báo cáo.

#### Vì sao báo cáo không hiển thị số liệu của các kho khác?
Hệ thống lọc theo kho hàng và địa điểm kho được chọn. Nếu chọn sai kho, số liệu tồn kho của các kho khác sẽ không hiển thị.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
