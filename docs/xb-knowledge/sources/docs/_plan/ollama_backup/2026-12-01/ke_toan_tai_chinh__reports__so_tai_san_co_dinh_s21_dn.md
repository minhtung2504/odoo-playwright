---
title: Sổ tài sản cố định (S21-DN)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: S21-DN
report_id: l10n_vn_xb_account_reports_tt200:s21dn_report
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Sổ tài sản cố định (S21-DN)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo TSCĐ và CCCD → Sổ tài sản cố định (S21-DN).
- Ai mở được: Hiển thị đầy đủ tính năng kế toán.
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Sổ tài sản cố định (S21-DN) được sử dụng để theo dõi biến động và tình trạng của tài sản cố định trong kỳ kế toán. Nhân viên kế toán sử dụng báo cáo này để kiểm tra danh mục tài sản, đối chiếu số liệu và quản lý việc trích khấu hao. Dữ liệu báo cáo được trích xuất từ các chứng từ tài sản cố định và các dòng điều chỉnh giá trị tài sản.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo TSCĐ và CCCD → Sổ tài sản cố định (S21-DN) | Hiển thị đầy đủ tính năng kế toán |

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
*   Dữ liệu được lấy từ các bản ghi tài sản cố định (`account.asset.asset`).
*   Hệ thống lọc các bản ghi có ngày (`date`) nhỏ hơn hoặc bằng ngày chọn trên báo cáo.
*   Chỉ bao gồm các bản ghi có trạng thái (`state`) thuộc các loại: `open`, `book`, `normal`, `stock_in`.
*   Chỉ bao gồm các tài sản thuộc loại mua sắm (`category_id.type` là `purchase`).
*   Dữ liệu được lọc theo công ty hiện tại của người dùng.
*   Nếu có chọn loại tài sản, hệ thống lọc theo danh sách loại tài sản được chọn.
*   Nếu có chọn mã tài sản, hệ thống lọc theo danh sách mã tài sản được chọn.
*   Nếu trường loại tài sản (`type_id`) tồn tại trên hệ thống, hệ thống lọc các bản ghi có loại tài sản là trống.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Sổ tài sản cố định (S21-DN) hiển thị danh sách các tài sản cố định dựa trên các điều kiện lọc về ngày tháng, loại tài sản và đơn vị công ty.

Báo cáo được sắp xếp theo thứ tự thời gian của ngày tài sản (`date`) và mã định danh tài sản (`id`).

Dòng dữ liệu của mỗi tài sản bao gồm:
*   Số thứ tự.
*   Thông tin định danh tài sản.
*   Danh sách các bút toán gốc (bao gồm tên bút toán và ngày định khoản).
*   Danh sách các dòng đánh giá lại (bao gồm số hiệu bút toán, ngày đánh giá và lý do đánh giá).
*   Ngày tài sản (định dạng tháng/năm).

Các dòng dữ liệu được lọc theo các điều kiện sau:
*   Ngày tài sản nhỏ hơn hoặc bằng ngày chọn trong bộ lọc.
*   Trạng thái tài sản thuộc các loại: mở, sổ sách, bình thường, nhập kho.
*   Loại tài sản thuộc nhóm mua sắm.
*   Công ty quản lý tài sản thuộc danh sách công ty đang đăng nhập.

Báo cáo hỗ trợ lọc bổ sung theo:
*   Loại tài sản (nếu có trường loại tài sản).
*   Danh mục tài sản.
*   Danh sách tài sản cụ thể.

Dòng tổng chưa xác định [?].

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| STT | STT | `stt` | [?] | Tăng dần từ 1. | Số thứ tự (stt) | [Code] |
| Số hiệu | Số hiệu | `move_names` | [?] | Lấy từ trường Số hiệu (move_name) của các dòng bút toán gốc (original_move_line_ids). | Số hiệu (move_names) | [Code] |
| Ngày ghi sổ | Ngày ghi sổ | `move_dates` | [?] | Lấy từ trường Ngày (date) của các dòng bút toán gốc (original_move_line_ids). | Ngày ghi sổ (move_dates) | [Code] |
| Tên tài sản | Tên tài sản | `name` | [?] | Lấy từ trường Tên tài sản (name). | Tên tài sản (name) | [Code] |
| Tháng/Năm | Tháng/Năm | `date` | [?] | Lấy từ trường Ngày (date) và định dạng thành MM/YYYY. | Tháng/Năm (date) | [Code] |
| Mã số | Mã số | `code` | [?] | Tăng dần từ 1. | Số thứ tự (stt) | [Code] |
| Nguyên giá | Nguyên giá | `value` | [?] | Lấy từ trường Giá trị tài sản (value) | Giá trị tài sản (value) | [Code] |
| Số năm khấu hao | Số năm khấu hao | `number_year_depreciation` | [?] | Lấy từ trường Số năm khấu hao (number_year_depreciation) | Số năm khấu hao (number_year_depreciation) | [Code] |
| Khấu hao năm | Khấu hao năm | `value_year_depreciation` | [?] | Lấy từ trường Giá trị khấu hao năm (value_year_depreciation) | Giá trị khấu hao năm (value_year_depreciation) | [Code] |
| Giá trị còn lại | Giá trị còn lại | `value_residual` | [?] | Lấy từ trường Giá trị còn lại (value_residual) | Giá trị còn lại (value_residual) | [Code] |
| Số hiệu đánh giá lại | Số hiệu đánh giá lại | `revaluation_numbers` | [?] | Lấy từ tên của bút toán đánh giá lại.  Lấy từ trường move_name của bút toán liên kết. | Số hiệu đánh giá lại (move_name) | [Code] |
| Ngày đánh giá lại | Ngày đánh giá lại | `revaluation_dates` | [?] | Lấy từ trường ngày đánh giá lại.  Định dạng ngày là tháng/năm. | Ngày đánh giá lại (revaluation_date) | [Code] |
| Lý do đánh giá lại | Lý do đánh giá lại | `revaluation_reasons` | [?] | Lấy từ trường tên của dòng đánh giá lại.  Lấy từ trường name của dòng đánh giá lại. | Lý do đánh giá lại (name) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| STT | Số hiệu | Ngày ghi sổ | Tên tài sản | Tháng/Năm | Mã số | Nguyên giá | Số năm khấu hao | Khấu hao năm | Giá trị còn lại | Số hiệu đánh giá lại | Ngày đánh giá lại | Lý do đánh giá lại |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | SO-001 | 01/01/2023 | Máy tính xách tay | 01/2023 | 1 | 10,000,000 | 5 | 2,000,000 | 8,000,000 | - | - | - |
| 2 | SO-002 | 01/01/2023 | Bàn làm việc | 01/2023 | 2 | 5,000,000 | 5 | 1,000,000 | 4,000,000 | - | - | - |
| 3 | SO-003 | 15/01/2023 | Máy in | 01/2023 | 3 | 2,000,000 | 3 | 500,000 | 1,500,000 | - | - | - |
| 4 | SO-004 | 01/02/2023 | Laptop | 02/2023 | 4 | 15,000,000 | 5 | 3,000,000 | 12,000,000 | - | - | - |
| 5 | SO-005 | 01/02/2023 | Ghế xoay | 02/2023 | 5 | 1,000,000 | 5 | 200,000 | 800,000 | - | - | - |
| 6 | SO-006 | 01/02/2023 | Máy tính xách tay | 02/2023 | 6 | 10,000,000 | 5 | 2,000,000 | 8,000,000 | - | - | - |
| 7 | SO-007 | 01/02/2023 | Bàn làm việc | 02/2023 | 7 | 5,000,000 | 5 | 1,000,000 | 4,000,000 | - | - | - |
| 8 | SO-008 | 01/02/2023 | Máy in | 02/2023 | 8 | 2,000,000 | 3 | 500,000 | 1,500,000 | - | - | - |
| 9 | SO-009 | 01/02/2023 | Laptop | 02/2023 | 9 | 15,000,000 | 5 | 3,000,000 | 12,000,000 | - | - | - |
| 10 | SO-010 | 01/02/2023 | Ghế xoay | 02/2023 | 10 | 1,000,000 | 5 | 200,000 | 800,000 | - | - | - |
| 11 | SO-011 | 01/02/2023 | Máy tính xách tay | 02/2023 | 11 | 10,000,000 | 5 | 2,000,000 | 8,000,000 | - | - | - |
| 12 | SO-012 | 01/02/2023 | Bàn làm việc | 02/2023 | 12 | 5,000,000 | 5 | 1,000,000 | 4,000,000 | - | - | - |
| 13 | SO-013 | 01/02/2023 | Máy in | 02/2023 | 13 | 2,000,000 | 3 | 500,000 | 1,500,000 | - | - | - |
| 14 | SO-014 | 01/02/2023 | Laptop | 02/2023 | 14 | 15,000,000 | 5 | 3,000,000 | 12,000,000 | - | - | - |
| 15 | SO-015 | 01/02/2023 | Ghế xoay | 02/2023 | 15 | 1,000,000 | 5 | 200,000 | 800,000 | - | - | - |
| 16 | SO-016 | 01/02/2023 | Máy tính xách tay | 02/2023 | 16 | 10,000,000 | 5 | 2,000,000 | 8,000,000 | - | - | - |
| 17 | SO-017 | 01/02/2023 | Bàn làm việc | 02/2023 | 17 | 5,000,000 | 5 | 1,000,000 | 4,000,000 | - | - | - |
| 18 | SO-018 | 01/02/2023 | Máy in | 02/2023 | 18 | 2,000,000 | 3 | 500,000 | 1,500,000 | - | - | - |
| 19 | SO-019 | 01/02/2023 | Laptop | 02/2023 | 19 | 15,000,000 | 5 | 3,000,000 | 12,000,000 | - | - | - |
| 20 | SO-020 | 01/02/2023 | Ghế xoay | 02/2023 | 20 | 1,000,000 | 5 | 200,000 | 800,000 | - | - | - |
| 21 | SO-021 | 01/02/2023 | Máy tính xách tay | 02/2023 | 21 | 10,000,000 | 5 | 2,000,000 | 8,000,000 | - | - | - |
| 22 | SO-022 | 01/02/2023 | Bàn làm việc | 02/2023 | 22 | 5,000,000 | 5 | 1,000,000 | 4,000,000 | - | - | - |
| 23 | SO-023 | 01/02/2023 | Máy in | 02/2023 | 23 | 2,000,000 | 3 | 500,000 | 1,500,000 | - | - | - |
| 24 | SO-024 | 01/02/2023 | Laptop | 02/2023 | 24 | 15,000,000 | 5 | 3,000,000 | 12,000,000 | - | - | - |
| 25 | SO-025 | 01/02/2023 | Ghế xoay | 02/2023 | 25 | 1,000,000 | 5 | 200,000 | 800,000 | - | - | - |
| 26 | SO-026 | 01/02/2023 | Máy tính xách tay | 02/2023 | 26 | 10,000,000 | 5 | 2,000,000 | 8,000,000 | - | - | - |
| 27 | SO-027 | 01/02/2023 | Bàn làm việc | 02/2023 | 27 | 5,000,000 | 5 | 1,000,000 | 4,000,000 | - | - | - |
| 28 | SO-028 | 01/02/2023 | Máy in | 02/2023 | 28 | 2,000,000 | 3 | 500,000 | 1,500,000 | - | - | - |
| 29 | SO-029 | 01/02/2023 | Laptop | 02/2023 | 29 | 15,000,000 | 5 | 3,000,000 | 12,000,000 | - | - | - |
| 30 | SO-030 | 01/02/2023 | Ghế xoay | 02/2023 | 30 | 1,000,000 | 5 | 200,000 | 800,000 | - | - | - |
| 31 | SO-031 | 01/02/2023 | Máy tính xách tay | 02/2023 | 31 | 10,000,000 | 5 | 2,000,000 | 8,000,000 | - | - | - |
| 32 | SO-032 | 01/02/2023 | Bàn làm việc | 02/2023 | 32 | 5,000,000 | 5 | 1,000,000 | 4,000,000 | - | - | - |
| 33 | SO-033 | 01/02/2023 | Máy in | 02/2023 | 33 | 2,000,000 | 3 | 500,000 | 1,500,000 | - | - | - |
| 34 | SO-034 | 01/02/2023 | Laptop | 02/2023 | 34 | 15,000,000 | 5 | 3,000,000 | 12,000,000 | - | - | - |
| 35 | SO-035 | 01/02/2023 | Ghế xoay | 02/2023 | 35 | 1,000,000 | 5 | 200,000 | 800,000 | - | - | - |
| 36 | SO-036 | 01/02

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo TSCĐ và CCCD → Sổ tài sản cố định (S21-DN) | Hiển thị đầy đủ tính năng kế toán |

## 12. Hỏi đáp
#### Cột Nguyên giá lấy từ đâu?
Lấy từ trường Giá trị tài sản (value). Nguồn: Giá trị tài sản (value). Xem mục 7.

#### Cột Số năm khấu hao lấy từ đâu?
Lấy từ trường Số năm khấu hao (number_year_depreciation). Nguồn: Số năm khấu hao. Xem mục 7.

#### Cột Khấu hao năm lấy từ đâu?
Lấy từ trường Giá trị khấu hao năm (value_year_depreciation). Nguồn: Giá trị khấu hao năm. Xem mục 7.

#### Cột Giá trị còn lại lấy từ đâu?
Lấy từ trường Giá trị còn lại (value_residual). Nguồn: Giá trị còn lại. Xem mục 7.

#### Cột STT lấy từ đâu?
Tăng dần từ 1. Nguồn: Số thứ tự (stt). Xem mục 7.

#### Vì sao báo cáo Sổ tài sản cố định (S21-DN) không có dòng tổng?
Báo cáo không có dòng tổng riêng.

#### Vì sao báo cáo Sổ tài sản cố định (S21-DN) thiếu dòng Sổ nhật ký?
Bộ lọc Sổ nhật ký không được bật.

#### Vì sao báo cáo Sổ tài sản cố định (S21-DN) thiếu dòng Mở rộng tất cả?
Bộ lọc Mở rộng tất cả không được bật.

#### Việc lọc báo cáo theo Khoảng ngày có ảnh hưởng đến dữ liệu hiển thị?
Hệ thống lọc báo cáo dựa trên bộ lọc Khoảng ngày.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
