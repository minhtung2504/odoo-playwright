---
title: Báo cáo Tuổi tồn kho
linh_vuc: Kho & Sản xuất
loai: bao_cao
bao_cao: -
report_id: xb_stock_age_report:action_stock_age_report
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Báo cáo Tuổi tồn kho

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Tồn kho → Báo cáo → Báo cáo Tuổi tồn kho.
- Ai mở được: theo quyền xem mục cha.
- Loại: Màn hình JS (client action).

## 1. Báo cáo dùng để làm gì
Báo cáo Tuổi tồn kho được sử dụng để theo dõi thời gian lưu kho của hàng hóa, giúp bộ phận Kho và Sản xuất quản lý hàng tồn dư hoặc hàng chậm luân chuyển. Báo cáo này lấy dữ liệu từ các chứng từ và thông tin sản phẩm hiện có trong hệ thống.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Tồn kho → Báo cáo → Báo cáo Tuổi tồn kho | Không gắn nhóm riêng, theo quyền xem mục cha |

## 3. Các cách xem và khác biệt
Báo cáo mở dưới dạng màn hình báo cáo. Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc | Mặc định | Hệ thống lọc thế nào | Ảnh hưởng |
| :--- | :--- | :--- | :--- |
| Danh mục sản phẩm | Tất cả | Lọc theo danh mục sản phẩm được chọn | Lọc dòng sản phẩm thuộc danh mục |
| Kho | Tất cả | Lọc theo kho được chọn | Lọc dòng sản phẩm thuộc kho |
| Địa điểm | Tất cả | Lọc theo địa điểm được chọn | Lọc dòng sản phẩm thuộc địa điểm |
| Số kỳ | 1 | Lọc theo số kỳ được chọn | Lọc dòng sản phẩm theo số kỳ |
| Độ dài kỳ | 1 | Lọc theo độ dài kỳ được chọn | Lọc dòng sản phẩm theo độ dài kỳ |
| Công ty | Tất cả | Lọc theo công ty được chọn | Lọc dòng sản phẩm thuộc công ty |
| Mã sản phẩm | - | Chưa xác định [?] | Chưa xác định [?] |
| Mã kho | - | Chưa xác định [?] | Chưa xác định [?] |

### 4.1 Tổ hợp bộ lọc dễ nhầm
*   Lọc theo Danh mục sản phẩm và Kho: Hệ thống lọc đồng thời sản phẩm thuộc danh mục được chọn và thuộc kho được chọn. Kiểm tra xem sản phẩm có tồn tại ở nhiều kho khác nhau nhưng chỉ thuộc một danh mục hay không để tránh bỏ sót dữ liệu.
*   Lọc theo Địa điểm và Số kỳ: Hệ thống lọc sản phẩm tại địa điểm được chọn và thuộc số kỳ được chọn. Một sản phẩm có thể xuất hiện ở nhiều địa điểm khác nhau, việc lọc đồng thời có thể làm giảm số lượng dòng hiển thị nếu sản phẩm không nằm ở địa điểm đó trong kỳ được chọn.
*   Lọc theo Công ty và Danh mục sản phẩm: Hệ thống lọc sản phẩm thuộc công ty được chọn và thuộc danh mục được chọn. Kiểm tra danh mục sản phẩm được chọn có tồn tại và chứa sản phẩm thuộc công ty đó để tránh kết quả trống.

## 5. Dữ liệu nào được đưa vào
Dữ liệu được đưa vào báo cáo bao gồm:
*   Dữ liệu được lấy từ các sản phẩm trong hệ thống thông qua phương thức `search_read` trên sản phẩm.
*   Dòng dữ liệu được lọc dựa trên các tùy chọn từ giao diện bao gồm: Danh mục sản phẩm, Kho hàng, Vị trí và Công ty.
*   Dữ liệu được lọc theo khoảng thời gian và độ dài kỳ dựa trên các tham số `number_of_period` và `period_length`.
*   Dữ liệu được lọc qua hàm `apply_period_filter` và các điều kiện trong `get_options`.
*   Các dòng không thuộc danh mục, kho hoặc công ty được chọn sẽ bị loại bỏ khỏi báo cáo.
*   Dữ liệu cuối cùng được trích xuất từ phương thức `get_lines` với các tham số cấu hình từ người dùng.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị các thông tin cơ bản bao gồm: Tên sản phẩm, Danh mục sản phẩm, Số lượng tồn kho và Giá trị tồn kho.

Báo cáo được chia thành các khối dữ liệu dựa trên Danh mục sản phẩm. Các sản phẩm thuộc cùng một danh mục sẽ được nhóm lại với nhau.

Thứ tự sắp xếp mặc định của báo cáo là theo Danh mục sản phẩm và Tên sản phẩm.

Dòng tổng của mỗi nhóm danh mục nằm ở cuối mỗi nhóm sản phẩm tương ứng.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Product Name | Product Name | - | Tên sản phẩm | Lấy từ tên hiển thị của sản phẩm | Tên hiển thị của sản phẩm (product.display_name) | [Code] |
| Product Category | Product Category | - | Danh mục sản phẩm | Lấy từ tên danh mục sản phẩm | Tên danh mục sản phẩm (product.category.name) | [Code] |
| Q'ty On Hand | Q'ty On Hand | - | Số lượng tồn kho hiện tại | Lấy từ số lượng tồn kho hiện tại | Số lượng tồn kho hiện tại (stock.quantity) | [?] |
| Valuation | Valuation | - | Giá trị tồn kho | Lấy từ giá trị tồn kho | Giá trị tồn kho (stock.value) | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Product Name | Product Category | Q'ty On Hand | Valuation |
|---|---|---|---|
| Sản phẩm A | Danh mục A | 10 | 1,000,000 |
| Sản phẩm B | Danh mục B | 5 | 500,000 |
| Sản phẩm C | Danh mục A | 2 | 200,000 |

Kiểm tra phép tính:
10 + 5 + 2 = 17 (Tổng số lượng tồn kho)
1,000,000 + 500,000 + 200,000 = 1,700,000 (Tổng giá trị tồn kho)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Tồn kho → Báo cáo → Báo cáo Tuổi tồn kho | Không gắn nhóm riêng, theo quyền xem mục cha |

## 12. Hỏi đáp
#### Cột Product Name lấy từ đâu?
Lấy từ tên hiển thị của sản phẩm. Nguồn: Tên hiển thị của sản phẩm. Xem mục 7.

#### Cột Product Category lấy từ đâu?
Lấy từ tên danh mục sản phẩm. Nguồn: Tên danh mục sản phẩm. Xem mục 7.

#### Cột Q'ty On Hand lấy từ đâu?
Lấy từ số lượng tồn kho hiện tại. Nguồn: Số lượng tồn kho hiện tại. Xem mục 7.

#### Cột Valuation lấy từ đâu?
Lấy từ giá trị tồn kho. Nguồn: Giá trị tồn kho. Xem mục 7.

#### Vì sao báo cáo thiếu dòng khi lọc theo Danh mục sản phẩm và Kho?
Hệ thống lọc đồng thời sản phẩm thuộc danh mục được chọn và thuộc kho được chọn. Kiểm tra xem sản phẩm có tồn tại ở nhiều kho khác nhau nhưng chỉ thuộc một danh mục hay không để tránh bỏ sót dữ liệu.

#### Vì sao báo cáo thiếu dòng khi lọc theo Địa điểm và Số kỳ?
Hệ thống lọc sản phẩm tại địa điểm được chọn và thuộc số kỳ được chọn. Một sản phẩm có thể xuất hiện ở nhiều địa điểm khác nhau, việc lọc đồng thời có thể làm giảm số lượng dòng hiển thị nếu sản phẩm không nằm ở địa điểm đó trong kỳ được chọn.

#### Vì sao báo cáo thiếu dòng khi lọc theo Công ty và Danh mục sản phẩm?
Hệ thống lọc sản phẩm thuộc công ty được chọn và thuộc danh mục được chọn. Kiểm tra xem danh mục sản phẩm được chọn có tồn tại và chứa sản phẩm thuộc công ty đó để tránh kết quả trống.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kho & Sản xuất](../menus/kho_san_xuat.md)
