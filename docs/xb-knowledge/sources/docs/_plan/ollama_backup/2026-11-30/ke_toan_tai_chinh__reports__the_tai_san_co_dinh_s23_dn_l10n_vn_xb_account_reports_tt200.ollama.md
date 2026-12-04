---
title: Thẻ Tài sản cố định (S23-DN)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: S23-DN
report_id: l10n_vn_xb_account_reports_tt200:l10n_vn.s23dn.fixed.asset.card
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Thẻ Tài sản cố định (S23-DN)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo TSCĐ và CCCD → Thẻ Tài sản cố định (S23-DN).
- Ai mở được: Hiển thị đầy đủ tính năng kế toán; Quản trị viên thanh toán.
- Loại: Wizard (PDF/Excel).

## 1. Báo cáo dùng để làm gì
Báo cáo Thẻ Tài sản cố định (S23-DN) dùng để quản lý và theo dõi thông tin chi tiết của từng tài sản cố định trong danh mục tài sản của doanh nghiệp. Bộ phận kế toán và quản lý tài sản sử dụng báo cáo này để kiểm tra tình trạng, giá trị và thông tin định danh của tài sản. Dữ liệu báo cáo được tổng hợp từ các chứng từ liên quan đến tài sản cố định.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo TSCĐ và CCCD → Thẻ Tài sản cố định (S23-DN) | Hiển thị đầy đủ tính năng kế toán; Quản trị viên thanh toán |

## 3. Các cách xem và khác biệt
| Cách xem | Nút | Kiểm tra trước khi chạy | Khác biệt |
| :--- | :--- | :--- | :--- |
| In PDF | Print Pdf | Không kiểm tra | - |
| Xuất Excel | Print Excel | Không kiểm tra | Hệ thống báo lỗi vì chức năng xuất Excel chưa được cài đặt. |

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc | Mặc định | Hệ thống lọc thế nào | Ảnh hưởng |
|---|---|---|---|
| Từ ngày | 01/01 của năm khi hệ thống khởi động lần cuối | Lọc theo ngày Từ ngày | Ảnh hưởng đến dòng phát sinh và dòng tổng. |
| Đến ngày | Hôm nay | Lọc theo ngày Đến ngày | Ảnh hưởng đến dòng phát sinh và dòng tổng. |
| Tài sản | - | Lọc theo trạng thái Tài sản trong danh sách ['open', 'book', 'normal', 'stock__in'] | Ảnh hưởng đến dòng phát sinh và dòng tổng. |
| Công ty | Công ty đang chọn | Lọc theo Công ty trong danh sách allowed_company_ids | Ảnh hưởng đến dòng phát sinh và dòng tổng. |

### 4.1 Tổ hợp bộ lọc dễ nhầm
*   Từ ngày và Đến ngày cùng chọn ngày hiện tại: Hệ thống lọc các dòng phát sinh và dòng tổng trong phạm vi một ngày duy nhất. Để xem dữ liệu lịch sử, cần mở rộng khoảng thời gian của bộ lọc Từ ngày.
*   Từ ngày và Đến ngày cùng chọn ngày 01/01 của năm khi hệ thống khởi động lần cuối: Hệ thống lọc các dòng phát sinh và dòng tổng từ đầu năm đến nay. Cần kiểm tra lại nếu muốn xem dữ liệu của các năm trước đó.
*   Tài sản chọn trạng thái không mong muốn: Hệ thống lọc theo trạng thái Tài sản trong danh sách ['open', 'book', 'normal', 'stock__in']. Kiểm tra kỹ trạng thái của tài sản để đảm bảo không bỏ sót dữ liệu.
*   Công ty chọn sai đơn vị: Hệ thống lọc theo Công ty trong danh sách `allowed_company_ids`. Đảm bảo chọn đúng công ty quản lý tài sản để hiển thị đầy đủ dòng phát sinh và dòng tổng.

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ các chứng từ tài sản cố định và các bút toán liên quan.
*   Hệ thống lọc các dòng dựa trên điều kiện thuộc về công ty hiện tại.
*   Dữ liệu được lọc theo khoảng thời gian báo cáo.
*   Hệ thống lọc theo loại tài khoản.
*   Các dòng không thuộc trạng thái hợp lệ hoặc không thuộc phạm vi báo cáo sẽ bị loại bỏ.
*   Điều kiện lọc cụ thể cho từng loại chứng từ chưa xác định [?].

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu bằng phần tiêu đề và thông tin chung về tài sản. Nội dung báo cáo được chia thành các khối thông tin chi tiết về đặc điểm kỹ thuật và tình trạng sử dụng của tài sản cố định.

Các dòng dữ liệu được sắp xếp theo thứ tự mặc định của hệ thống. Dòng tổng nằm ở cuối mỗi nhóm hoặc cuối báo cáo tùy thuộc vào cấu hình hiển thị của từng loại tài sản.

## 7. Các cột
Không có cột khai báo tĩnh [?]. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Đường dẫn menu: Kế toán → Báo cáo → Báo cáo TSCĐ và CCCD → Thẻ Tài sản cố định (S23-DN)

Quyền truy cập: Hiển thị đầy đủ tính năng kế toán; Quản trị viên thanh toán

Các nút chức năng:
*   Print Pdf: Xuất báo cáo định dạng PDF.
*   Print Excel: Xuất báo cáo định dạng Excel.

#### Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Đường dẫn menu: Kế toán → Báo cáo → Báo cáo TSCĐ và CCCD → Thẻ Tài sản cố định (S23-DN)

Quyền truy cập: Hiển thị đầy đủ tính năng kế toán; Quản trị viên thanh toán

#### Cách sử dụng
Người dùng thực hiện xem báo cáo thông qua các nút chức năng trên giao diện.

1. Chọn nút Print Pdf để xuất báo cáo định dạng PDF.
2. Chọn nút Print Excel để xuất báo cáo định dạng Excel.

#### Xem báo cáo
Hệ thống hỗ trợ xuất báo cáo dưới dạng PDF và Excel.

Xuất PDF
Hệ thống hiển thị dữ liệu dựa trên mẫu in đã thiết lập.

Xuất Excel
Hệ thống xuất dữ liệu ra file Excel.

Xem trực tiếp trên màn hình
Chưa xác định [?].

#### Bảng cột
Không có cột khai báo tĩnh [?]. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

#### Ví dụ
Số liệu minh họa cho báo cáo:

| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Cột 1 | Column 1 | field_1 | Ý nghĩa 1 | Công thức 1 | Dữ liệu 1 |
| Cột 2 | Column 2 | field_2 | Ý nghĩa 2 | Công thức 2 | Dữ liệu 2 |
| Cột 3 | Column 3 | field_3 | Ý nghĩa 3 | Công thức 3 | Dữ liệu 3 |

Kiểm tra phép tính:
Công thức 1 + Công thức 2 = Công thức 3

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo TSCĐ và CCCD → Thẻ Tài sản cố định (S23-DN) | Hiển thị đầy đủ tính năng kế toán; Quản trị viên thanh toán |

## 12. Hỏi đáp
#### Bộ lọc Từ ngày ảnh hưởng gì đến số liệu?
Ảnh hưởng đến dòng phát sinh và dòng tổng. Mặc định: 01/01 của năm khi hệ thống khởi động lần cuối. Xem mục 4.

#### Bộ lọc Đến ngày ảnh hưởng gì đến số liệu?
Ảnh hưởng đến dòng phát sinh và dòng tổng. Mặc định: Hôm nay. Xem mục 4.

#### Bộ lọc Tài sản ảnh hưởng gì đến số liệu?
Ảnh hưởng đến dòng phát sinh và dòng tổng. Xem mục 4.

#### Vì sao báo cáo thiếu dòng?
Hệ thống lọc theo trạng thái Tài sản trong danh sách ['open', 'book', 'normal', 'stock__in']. Kiểm tra trạng thái của tài sản để đảm bảo không bỏ sót dữ liệu.

#### Vì sao số tổng phát sinh và tổng số dư khác nhau?
Hệ thống lọc theo ngày Từ ngày và Đến ngày. Nếu chọn Từ ngày và Đến ngày cùng là ngày hiện tại, hệ thống chỉ hiển thị các dòng phát sinh trong phạm vi một ngày duy nhất.

#### Vì sao báo cáo thiếu dòng?
Hệ thống lọc theo Công ty trong danh sách allowed_company_ids. Đảm bảo chọn đúng công ty quản lý tài sản để hiển thị đầy đủ dòng phát sinh và dòng tổng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
