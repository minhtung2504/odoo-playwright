---
title: Sổ tài sản cố định (S21-DN)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: S21-DN
report_id: l10n_vn_xb_account_reports_tt200:s21dn_report
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Sổ tài sản cố định (S21-DN)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo TSCĐ và CCCD → Sổ tài sản cố định (S21-DN).
- Ai mở được: Hiển thị đầy đủ tính năng kế toán.
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Sổ tài sản cố định (S21-DN) được sử dụng để theo dõi biến động và tình trạng của tài sản cố định trong kỳ kế toán. Nhân viên kế toán sử dụng báo cáo này để kiểm tra danh mục tài sản, đối chiếu số liệu giữa các loại tài sản và quản lý các dòng phát sinh liên quan đến tài sản cố định. Dữ liệu của báo cáo được lấy từ các chứng từ tài sản cố định có trạng thái đang mở, đang ghi sổ, bình thường hoặc nhập kho.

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
*   Dữ liệu được lấy từ các tài sản cố định trong hệ thống.
*   Hệ thống lọc các tài sản có ngày (`date`) nhỏ hơn hoặc bằng ngày chọn trong bộ lọc.
*   Chỉ bao gồm các tài sản có trạng thái (`state`) thuộc các loại: mở, sổ sách, bình thường, nhập kho.
*   Chỉ bao gồm các tài sản thuộc loại tài sản mua (`category_id.type` là purchase).
*   Dữ liệu được lọc theo công ty hiện tại của người dùng.
*   Nếu có chọn loại tài sản, hệ thống lọc theo danh sách loại tài sản được chọn.
*   Nếu có chọn tài sản cụ thể, hệ thống lọc theo danh sách ID tài sản được chọn.
*   Dữ liệu được lọc theo trường loại tài sản (`type_id`) nếu trường này tồn tại trên model tài sản.
*   Dòng dữ liệu bị loại nếu không thỏa mãn các điều kiện về trạng thái, loại tài sản hoặc phạm vi công ty.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Sổ tài sản cố định (S21-DN) hiển thị danh sách các tài sản cố định dựa trên các điều kiện lọc về ngày tháng, loại tài sản và danh mục tài sản.

Báo cáo được sắp xếp theo thứ tự:
1. Ngày (date)
2. ID tài sản (id)

Dữ liệu hiển thị bao gồm:
- Số thứ tự: Số thứ tự của tài sản trong danh sách kết quả.
- Ngày: Ngày ghi nhận tài sản (định dạng tháng/năm).
- Tên tài sản: Tên của tài sản cố định.
- Số dư/Số phát sinh: Các thông tin liên quan đến bút toán gốc và các dòng đánh giá lại giá trị tài sản.

Các dòng dữ liệu được nhóm và hiển thị dựa trên các trường thông tin sau:
- Bút toán gốc: Hiển thị tên bút toán và ngày của các bút toán liên quan đến tài sản.
- Dòng đánh giá lại: Hiển thị số hiệu bút toán, ngày đánh giá lại và lý do đánh giá lại đối với các dòng có phương thức giảm giá trị.

Dòng tổng không được xác định [?].

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| STT | STT | `stt` | Số thứ tự của dòng trong báo cáo. | Tăng dần từ 1. | Số thứ tự (stt) | [Code] |
| Số hiệu | Số hiệu | `move_names` | Số hiệu của bút toán liên quan đến tài sản. | Lấy từ trường move_name của các dòng original_move_line_ids. | Số hiệu của bút toán (move_names) | [Code] |
| Ngày ghi sổ | Ngày ghi sổ | `move_dates` | Ngày ghi sổ của tài sản. | Lấy từ trường date của các dòng original_move_line_ids. | Ngày ghi sổ (move_dates) | [Code] |
| Tên tài sản | Tên tài sản | `name` | Tên của tài sản cố định. | Lấy từ trường name của tài sản. | Tên tài sản (name) | [Code] |
| Tháng/Năm | Tháng/Năm | `date` | Thời điểm phát sinh nghiệp vụ của tài sản cố định. | Lấy từ trường ngày của tài sản cố định (asset.date). Định dạng hiển thị là MM/YYYY. | Ngày của tài sản cố định (asset.date) | [Code] |
| Mã số | Mã số | `code` | Mã định danh của tài sản cố định. | Lấy từ trường mã của tài sản cố định (asset.code). | Mã của tài sản cố định (asset.code) | [Code] |
| Nguyên giá | Nguyên giá | `value` | Giá trị ban đầu của tài sản cố định. | Chưa xác định [?] | Chưa xác định [?] | [?] |
| Số năm khấu hao | Số năm khấu hao | `number_year_depreciation` | Thời gian trích khấu hao của tài sản cố định. | Chưa xác định [?] | Chưa xác định [?] | [?] |
| Khấu hao năm | Khấu hao năm | `value_year_depreciation` | Giá trị khấu hao của tài sản cố định trong năm. | Lấy từ trường giá trị khấu hao năm của tài sản. | Giá trị khấu hao năm (value_year_depreciation) | [Code] |
| Giá trị còn lại | Giá trị còn lại | `value_residual` | Giá trị còn lại của tài sản cố định. | Lấy từ trường giá trị còn lại của tài sản. | Giá trị còn lại (value_residual) | [Code] |
| Số hiệu đánh giá lại | Số hiệu đánh giá lại | `revaluation_numbers` | Số hiệu của các bút toán đánh giá lại tài sản. | Lấy từ tên của bút toán đánh giá lại. | Số hiệu đánh giá lại (revaluation_numbers) | [Code] |
| Ngày đánh giá lại | Ngày đánh giá lại | `revaluation_dates` | Ngày thực hiện đánh giá lại tài sản. | Lấy từ ngày đánh giá lại của bút toán đánh giá lại. | Ngày đánh giá lại (revaluation_dates) | [Code] |
| Lý do đánh giá lại | Lý do đánh giá lại | `revaluation_reasons` | Cho biết lý do của việc đánh giá lại tài sản. | Lấy từ trường name của các dòng đánh giá lại có phương thức decrease. | Lý do đánh giá lại (revaluation_line_ids.name) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo Sổ tài sản cố định (S21-DN) hiển thị danh sách chi tiết các tài sản cố định và các nghiệp vụ phát sinh liên quan đến tài sản.

Đường dẫn menu: Kế toán → Báo cáo → Báo cáo TSCĐ và CCCD → Sổ tài sản cố định (S21-DN)



#### Ví dụ

Ví dụ số liệu minh họa cho báo cáo.

| STT | Số hiệu | Ngày ghi sổ | Tên tài sản | Tháng/Năm | Mã số | Nguyên giá | Số năm khấu hao | Khấu hao năm | Giá trị còn lại | Số hiệu đánh giá lại | Ngày đánh giá lại | Lý do đánh giá lại |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | JV/001 | 01/01/2023 | Máy tính xách tay | 01/2023 | ASSET001 | 20,000,000 | 5 | 4,000,000 | 16,000,000 | - | - | - |
| 2 | JV/002 | 15/01/2023 | Bàn làm việc | 01/2023 | ASSET002 | 5,000,000 | 10 | 500,000 | 4,500,000 | - | - | - |
| 3 | JV/003 | 01/02/2023 | Máy tính xách tay | 02/2023 | ASSET001 | 20,000,000 | 5 | 4,000,000 | 16,000,000 | JV/004 | 01/02/2023 | Thay đổi cấu hình |

Kiểm tra phép tính:
Giá trị còn lại (16,000,000) = Nguyên giá (20,000,000) - Khấu hao năm (4,000,000)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo TSCĐ và CCCD → Sổ tài sản cố định (S21-DN) | Hiển thị đầy đủ tính năng kế toán |

## 12. Hỏi đáp
#### Cột Khấu hao năm lấy từ đâu?
Lấy từ trường giá trị khấu hao năm của tài sản. Nguồn: Giá trị khấu hao năm. Xem mục 7.

#### Cột Giá trị còn lại lấy từ đâu?
Lấy từ trường giá trị còn lại của tài sản. Nguồn: Giá trị còn lại. Xem mục 7.

#### Cột STT lấy từ đâu?
Tăng dần từ 1. Nguồn: Số thứ tự (stt). Xem mục 7.

#### Cột Số hiệu lấy từ đâu?
Lấy từ trường move_name của các dòng original_move_line_ids. Nguồn: Số hiệu của bút toán. Xem mục 7.

#### Cột Ngày ghi sổ lấy từ đâu?
Lấy từ trường date của các dòng original_move_line_ids. Nguồn: Ngày ghi sổ. Xem mục 7.

#### Vì sao báo cáo Sổ tài sản cố định (S21-DN) không có dòng tổng riêng?
Báo cáo không có dòng tổng riêng.

#### Vì sao báo cáo Sổ tài sản cố định (S21-DN) thiếu dòng tổng?
Hệ thống không thiết lập dòng tổng riêng cho báo cáo này.

#### Vì sao báo cáo Sổ tài sản cố định (S21-DN) chỉ hiển thị kết quả dựa trên Khoảng ngày?
Báo cáo lọc theo Khoảng ngày và không bật bộ lọc Sổ nhật ký, Mở rộng tất cả, hoặc So sánh kỳ.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
