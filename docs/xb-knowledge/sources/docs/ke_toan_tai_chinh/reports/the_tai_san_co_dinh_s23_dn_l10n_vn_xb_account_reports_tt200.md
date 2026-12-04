---
title: Thẻ Tài sản cố định (S23-DN)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: S23-DN
report_id: l10n_vn_xb_account_reports_tt200:s23dn_report
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Thẻ Tài sản cố định (S23-DN)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo TSCĐ và CCCD → Thẻ Tài sản cố định (S23-DN).
- Ai mở được: Hiển thị đầy đủ tính năng kế toán.
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Thẻ Tài sản cố định (S23-DN) được sử dụng để theo dõi và quản lý danh mục tài sản cố định của doanh nghiệp. Bộ phận kế toán sử dụng báo cáo này để kiểm tra thông tin về ngày tăng tài sản, số kỳ khấu hao và các tài khoản liên quan. Dữ liệu báo cáo được trích xuất từ các chứng từ tài sản cố định trong hệ thống.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo TSCĐ và CCCD → Thẻ Tài sản cố định (S23-DN) | Hiển thị đầy đủ tính năng kế toán |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng bảng phân tích. Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc trên màn hình | Bật |
|---|---|
| Khoảng ngày | có |
| Sổ nhật ký | không |
| Mở rộng tất cả | không |
| So sánh kỳ | không |

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ danh mục Tài sản cố định.
*   Hệ thống lọc các tài sản có ngày ghi nhận nhỏ hơn hoặc bằng ngày kết thúc của bộ lọc thời gian.
*   Chỉ bao gồm các tài sản có trạng thái là Mở, Đã ghi sổ, Bình thường hoặc Nhập kho.
*   Dữ liệu được lọc theo công ty hiện tại của người dùng.
*   Nếu có chọn Loại tài sản, hệ thống chỉ lấy các tài sản thuộc loại đó.
*   Nếu có chọn Danh sách tài sản, hệ thống chỉ lấy các tài sản trong danh sách được chọn.
*   Các tài sản không thỏa mãn điều kiện về trạng thái hoặc ngày ghi nhận sẽ bị loại bỏ khỏi báo cáo.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu bằng các thông tin định danh và thông tin cơ bản của tài sản. Nội dung báo cáo được chia thành các nhóm thông tin chính bao gồm: thông tin định danh tài sản, thông tin về thời điểm và kỳ hạn khấu hao, và thông tin về tài khoản kế toán liên quan.

Các dòng dữ liệu được sắp xếp theo thứ tự: Ngày, Mã tài sản, và ID tài sản.

Dòng tổng không được xác định [?].

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Số thẻ tài sản | Số thẻ tài sản | `code` | Số thẻ tài sản | Lấy từ trường mã tài sản. | Mã tài sản (code) | [Code] |
| Tên tài sản | Tên tài sản | `name` | Tên tài sản | Lấy từ trường tên tài sản. | Tên tài sản (name) | [Code] |
| Ngày tăng | Ngày tăng | `date` | Ngày tăng | Lấy từ trường ngày tăng. | Ngày tăng (date) | [Code] |
| Ngày tính khấu hao | Ngày tính khấu hao | `depreciation_start_date` | Ngày tính khấu hao | Lấy từ trường ngày bắt đầu phương pháp khấu hao (method_start) nếu có, nếu không có lấy từ trường ngày tăng (date). | Ngày tính khấu hao (depreciation_start_date) | [Code] |
| Số kỳ khấu hao | Số kỳ khấu hao | `number_of_periods` | Số kỳ khấu hao | Lấy từ trường tổng số tháng (method_number). Nếu không có giá trị thì lấy bằng 0. | Số kỳ khấu hao (number_of_periods) | [Code] |
| TK khấu hao | TK khấu hao | `depreciation_account_code` | Mã tài khoản dùng để trích khấu hao. | Lấy từ trường tài khoản khấu hao (account_depreciation_id) hoặc tài khoản khấu hao tài sản (account_depreciation_asset_id). | Mã tài khoản khấu hao (account_depreciation_id) | [Code] |
| Tài khoản chi phí | Tài khoản chi phí | `expense_account_code` | Mã tài khoản dùng để ghi nhận chi phí. | Lấy từ trường tài khoản chi phí (account_depreciation_expense_id) hoặc tài khoản tài sản (account_asset_id). | Mã tài khoản chi phí (account_depreciation_expense_id) | [Code] |
| Bộ phận sử dụng | Bộ phận sử dụng | `department_name` | Tên bộ phận sử dụng tài sản. | Lấy từ tài khoản phân tích (analytic_account_id) hoặc bộ phận (department_id). Nếu không có, lấy từ các thẻ phân tích (analytic_tag_ids). | Tên bộ phận sử dụng (analytic_account_id) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Số thẻ tài sản | Tên tài sản | Ngày tăng | Ngày tính khấu hao | Số kỳ khấu hao | TK khấu hao | Tài khoản chi phí | Bộ phận sử dụng |
|---|---|---|---|---|---|---|---|
| TS001 | Máy tính xách tay | 01/01/2023 | 01/01/2023 | 36 | 152 | 641 | Phòng IT |
| TS002 | Bàn làm việc | 01/01/2023 | 01/01/2023 | 12 | 152 | 641 | Phòng Hành chính |
| TS003 | Xe ô tô | 01/01/2023 | 01/01/2023 | 60 | 152 | 641 | Phòng Kinh doanh |

Kiểm tra phép tính:
Số kỳ khấu hao (36) = 36 (Số liệu minh họa)

> **Lưu ý:** Các giá trị trong bảng trên là số liệu minh họa để mô tả cách hiển thị của báo cáo.

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo TSCĐ và CCCD → Thẻ Tài sản cố định (S23-DN) | Hiển thị đầy đủ tính năng kế toán |

## 12. Hỏi đáp
#### Cột Số kỳ khấu hao lấy từ đâu?
Lấy từ trường tổng số tháng (method_number). Nếu không có giá trị thì lấy bằng 0. Nguồn: Số kỳ khấu hao. Xem mục 7.

#### Cột Số thẻ tài sản lấy từ đâu?
Lấy từ trường mã tài sản. Nguồn: Mã tài sản (code). Xem mục 7.

#### Cột Tên tài sản lấy từ đâu?
Lấy từ trường tên tài sản. Nguồn: Tên tài sản (name). Xem mục 7.

#### Cột Ngày tăng lấy từ đâu?
Lấy từ trường ngày tăng. Nguồn: Ngày tăng (date). Xem mục 7.

#### Cột Ngày tính khấu hao lấy từ đâu?
Lấy từ trường ngày bắt đầu phương pháp khấu hao (method_start) nếu có, nếu không có lấy từ trường ngày tăng (date). Nguồn: Ngày tính khấu hao. Xem mục 7.

#### Vì sao báo cáo Thẻ Tài sản cố định (S23-DN) không có dòng tổng riêng?
Báo cáo không có dòng tổng riêng.

#### Vì sao báo cáo Thẻ Tài sản cố định (S2 đáp dụng) khác với báo cáo khi bật bộ lọc So sánh kỳ?
Báo cáo không có bộ lọc So sánh kỳ.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
