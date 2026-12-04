---
title: Thẻ Tài sản cố định (S23-DN)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: S23-DN
report_id: l10n_vn_xb_account_reports_tt200:s23dn_report
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Thẻ Tài sản cố định (S23-DN)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo TSCĐ và CCCD → Thẻ Tài sản cố định (S23-DN).
- Ai mở được: Hiển thị đầy đủ tính năng kế toán.
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Thẻ Tài sản cố định (S23-DN) được sử dụng để quản lý và theo dõi thông tin chi tiết của từng tài sản cố định trong danh mục tài sản của doanh nghiệp. Nhân viên kế toán và quản lý tài sản sử dụng báo cáo này để kiểm tra ngày bắt đầu tính khấu hao, số kỳ khấu hao và các tài khoản liên quan. Dữ liệu báo cáo được lấy từ các bản ghi tài sản cố định trong hệ thống.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo TSCĐ và CCCD → Thẻ Tài sản cố định (S23-DN) | Hiển thị đầy đủ tính năng kế toán |

## 3. Các cách xem và khác biệt
Báo cáo mở dưới dạng màn hình báo cáo. Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc trên màn hình | Bật |
|---|---|
| Khoảng ngày | có |
| Sổ nhật ký | không |
| Mở rộng tất cả | không |
| So sánh kỳ | không |

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ các bản ghi trong danh mục Tài sản cố định.
*   Hệ thống lọc các bản ghi có ngày (`date`) nhỏ hơn hoặc bằng ngày kết thúc trong bộ lọc, có trạng thái thuộc nhóm `open`, `book`, `normal`, `stock_in` và thuộc công ty đang đăng nhập.
*   Nếu có chọn Loại tài sản, hệ thống lọc các bản ghi có Loại tài sản tương ứng.
*   Nếu có chọn Danh sách tài sản, hệ thống lọc các bản ghi có ID nằm trong danh sách được chọn.
*   Các bản ghi không thỏa mãn điều kiện trạng thái hoặc nằm ngoài phạm vi ngày được chọn sẽ bị loại bỏ khỏi báo cáo.
*   Các bản ghi có trường Loại tài sản nhưng giá trị là trống sẽ bị loại bỏ [?].

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu bằng các thông tin định danh và thông tin cơ bản của tài sản. Nội dung báo cáo được chia thành các nhóm thông tin chính bao gồm: thông tin ngày tháng, thông tin kỳ hạn khấu hao, và thông tin tài khoản kế toán.

Thứ tự sắp xếp các dòng dữ liệu dựa trên Ngày và Mã tài sản.

Dòng tổng không được xác định [?].

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Số thẻ tài sản | Số thẻ tài sản | `code` | Số định danh của thẻ tài sản. | Lấy từ trường mã tài sản. | Mã của tài sản (account.asset.asset.code) | [?] |
| Tên tài sản | Tên tài sản | `name` | Tên gọi của tài sản. | Lấy từ trường tên tài sản. | Tên của tài sản (account.asset.asset.name) | [?] |
| Ngày tăng | Ngày tăng | `date` | Ngày tài sản được đưa vào sử dụng. | Lấy từ trường ngày. | Ngày của tài sản (account.asset.asset.date) | [?] |
| Ngày tính khấu hao | Ngày tính khấu hao | `depreciation_start_date` | Ngày bắt đầu tính khấu hao của tài sản. | Lấy từ trường phương thức khấu hao (method_start) nếu có, nếu không có lấy từ trường ngày. | Ngày tính khấu hao (account.asset.asset.depreciation_start_date) | [?] |
| Số kỳ khấu hao | Số kỳ khấu hao | `number_of_periods` | Số kỳ khấu hao của tài sản. | Lấy từ trường tổng số tháng của tài l sản. Nếu không có giá trị thì trả về 0. | Số kỳ khấu hao (method_number) | [Code] |
| TK khấu hao | TK khấu hao | `depreciation_account_code` | Mã tài khoản khấu hao của tài sản. | Lấy từ tài khoản khấu hao (account_depreciation_id) hoặc tài khoản khấu hao tài sản (account_dep_asset_id). | TK khấu hao (account_dep_id, account_dep_asset_id) | [Code] |
| Tài khoản chi phí | Tài khoản chi phí | `expense_account_code` | Mã tài khoản chi phí của tài sản. | Lấy từ tài khoản chi phí khấu hao (account_dep_expense_id) hoặc tài khoản chi phí tài sản (account_asset_id). | Tài khoản chi phí (account_dep_expense_id, account_asset_id) | [Code] |
| Bộ phận sử dụng | Bộ phận sử dụng | `department_name` | Tên bộ phận sử dụng tài sản. | Lấy từ tài khoản phân tích (analytic_account_id) hoặc bộ phận (department_id). Nếu không có, lấy từ các thẻ phân tích (analytic_tag_ids). | Bộ phận sử dụng (analytic_account_id, department_id, analytic_tag_ids) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Truy cập báo cáo tại: Kế toán → Báo cáo → Báo cáo TSCĐ và CCCD → Thẻ Tài sản cố định (S23-DN).

Báo cáo này hiển thị thông tin chi tiết về các thẻ tài sản cố định, bao gồm thông tin định danh, ngày bắt đầu sử dụng, các thông số về kỳ khấu hao và tài khoản kế toán liên quan.

#### Bảng cột



#### Ví dụ số liệu minh họa

| Số thẻ tài sản | Tên tài sản | Ngày tăng | Ngày tính khấu hao | Số kỳ khấu hao | TK khấu hao | Tài khoản chi phí | Bộ phận sử dụng |
|---|---|---|---|---|---|---|---|
| ASSET001 | Máy tính xách tay | 01/01/2023 | 01/01/2023 | 36 | 153 | 642 | Phòng IT |
| ASSET002 | Bàn làm việc | 01/02/2023 | 01/02/2023 | 12 | 153 | 642 | Phòng Hành chính |
| ASSET003 | Xe ô tô | 01/03/2023 | 01/03/2023 | 60 | 153 | 642 | Phòng Kinh doanh |

Kiểm tra phép tính:
Số kỳ khấu hao (36) + Số kỳ khấu hao (12) = 48 (Số kỳ khấu hao tổng cộng của 2 tài sản đầu tiên).

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo TSCĐ và CCCD → Thẻ Tài sản cố định (S23-DN) | Hiển thị đầy đủ tính năng kế toán |

## 12. Hỏi đáp
#### Cột Số kỳ khấu hao lấy từ đâu?
Lấy từ trường tổng số tháng của tài l sản. Nếu không có giá trị thì trả về 0. Nguồn: Số kỳ khấu hao. Xem mục 7.

#### Cột Số thẻ tài sản lấy từ đâu?
Lấy từ trường mã tài sản. Nguồn: Mã của tài sản. Xem mục 7.

#### Cột Tên tài sản lấy từ đâu?
Lấy từ trường tên tài sản. Nguồn: Tên của tài sản. Xem mục 7.

#### Cột Ngày tăng lấy từ đâu?
Lấy từ trường ngày. Nguồn: Ngày của tài sản. Xem mục 7.

#### Cột Ngày tính khấu hao lấy từ đâu?
Lấy từ trường phương thức khấu hao (method_start) nếu có, nếu không có lấy từ trường ngày. Nguồn: Ngày tính khấu hao. Xem mục 7.

#### Vì sao báo cáo Thẻ Tài sản cố định (S23-DN) không có dòng tổng riêng?
Báo cáo không có dòng tổng riêng.

#### Vì sao báo cáo Thẻ Tài sản cố định (S2 đáp dụng) khác với báo cáo khi bật bộ lọc Khoảng ngày?
Báo cáo thay đổi dựa trên bộ lọc Khoảng ngày.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
