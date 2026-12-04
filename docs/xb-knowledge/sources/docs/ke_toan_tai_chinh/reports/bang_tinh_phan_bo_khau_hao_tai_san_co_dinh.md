---
title: Bảng tính phân bổ khấu hao tài sản cố định
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: l10n_vn_xb_account_reports_tt200:bang_tinh_phan_bo_khau_hao_tai_san_co_dinh_report
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Bảng tính phân bổ khấu hao tài sản cố định

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo TSCĐ và CCCD → Bảng tính phân bổ khấu hao tài sản cố định.
- Ai mở được: Hiển thị đầy đủ tính năng kế toán.
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo dùng để tính toán và theo dõi quá trình phân bổ khấu hao của tài sản cố định trong một khoảng thời gian xác định. Bộ phận kế toán sử dụng báo cáo này để kiểm soát giá trị còn lại và số khấu hao lũy kế của tài sản. Dữ liệu được trích xuất từ các tài sản cố định có trạng thái hoạt động và thuộc các tài khoản được chọn trong cấu hình.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo TSCĐ và CCCD → Bảng tính phân bổ khấu hao tài sản cố định | Hiển thị đầy đủ tính năng kế toán |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng bảng phân tích. Người dùng có thể xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc trên màn hình | Bật |
|---|---|
| Khoảng ngày | có |
| Tài khoản | có |
| So sánh tăng trưởng | không |
| So sánh kỳ | không |
| Chỉ bút toán đã vào sổ / Bao gồm bút toán chưa vào sổ | không |

## 5. Dữ liệu nào được đưa vào
Dữ liệu được đưa vào báo cáo bao gồm:
- Dữ liệu lấy từ danh mục Tài sản cố định.
- Các dòng dữ liệu thỏa mãn điều kiện thuộc về công ty hiện tại, có trạng thái không phải là Dự thảo, Đã hủy hoặc Hủy.
- Dữ liệu nằm trong khoảng ngày từ ngày bắt đầu đến ngày kết thúc của bộ lọc.
- Dữ liệu thuộc các loại tài khoản được chọn trong bộ lọc hoặc thuộc danh mục tài khoản được định nghĩa cho báo cáo này.
- Các dòng dữ liệu thuộc các tài sản cụ thể được chọn trong bộ lọc (nếu có).
- Các dòng dữ liệu không thỏa mãn điều kiện về trạng thái hoặc không thuộc loại tài khoản quy định sẽ bị loại bỏ khỏi báo cáo.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị danh sách tài sản cố định dựa trên các loại tài khoản được chọn trong bộ lọc. Dữ liệu được nhóm theo từng tài sản, hiển thị các thông tin về giá trị gốc, giá trị khấu hao trong kỳ và giá trị còn lại.

Thứ tự sắp xếp mặc định của báo cáo là theo Ngày và ID của tài sản.

Dòng tổng không được xác định [?].

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Tên tài sản | Tên tài sản | `name` | Tên của tài sản cố định. | Lấy từ trường Tên tài sản (name). | Tên tài sản (name) | [Code] |
| Mã tài sản | Mã tài sản | `code` | Mã định danh của tài sản cố định. | Lấy từ trường Mã tài sản (code). | Mã tài sản (code) | [Code] |
| Ngày tính | Ngày tính | `date` | Ngày của tài sản cố định. | Lấy từ trường Ngày tính (date). | Ngày tính (date) | [Code] |
| Số kỳ | Số kỳ | `method_number` | Số kỳ hạn của tài sản cố định. | Lấy từ trường Số kỳ (method_number). | Số kỳ (method_number) | [Code] |
| Nguyên giá | Nguyên giá | `value` | Giá trị ban đầu của tài sản. | Lấy từ trường Giá trị (value). | Giá trị của tài sản (value) | [Code] |
| Giá trị khấu hao trong kỳ | Giá trị khấu hao trong kỳ | `depreciation_in_period` | Giá trị khấu hao tính toán cho khoảng thời gian từ ngày bắt đầu đến ngày kết thúc. | Tính bằng cách gọi hàm lấy giá trị khấu hao cho tài sản. | Giá trị khấu hao trong kỳ (depreciation_in_period) | [Code] |
| Giá trị đã khấu hao | Giá trị đã khấu hao | `accumulated_depreciation` | Tổng giá trị đã khấu hao tính đến ngày kết thúc. | Tính bằng cách gọi hàm lấy giá trị khấu hao cho tài sản với ngày bắt đầu là None. | Giá trị đã khấu hao (accumulated_depreciation) | [Code] |
| Giá trị còn lại | Giá trị còn lại | `net_book_value` | Giá trị còn lại của tài sản sau khi trừ đi giá trị đã khấu hao. | Tính bằng cách lấy Giá trị (value) trừ đi Giá trị đã khấu hao (accumulated_depreciation). | Giá trị còn lại (net_book_value) | [Code] |
| Tài khoản nguyên giá | Tài khoản nguyên giá | `asset_account_id` | Cho biết tài khoản kế toán của loại tài sản. | Lấy tên hiển thị của tài khoản nguyên giá trên Loại tài sản. | Tài khoản nguyên giá (asset_account_id) | [Code] |
| Tài khoản khấu hao | Tài khoản khấu hao | `depreciation_account_id` | Cho biết tài khoản kế toán của loại tài sản. | Lấy tên hiển thị của tài khoản khấu hao trên Loại tài sản. | Tài khoản khấu hao (depreciation_account_id) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

Số dư đầu kỳ:
Số dư đầu kỳ được tính dựa trên giá trị khấu hao lũy kế tính đến ngày bắt đầu của khoảng thời gian lọc.
Công thức: Giá trị khấu hao lũy kế (tính đến ngày bắt đầu).
Quy tắc ngày: Sử dụng ngày bắt đầu của khoảng thời gian chọn trong bộ lọc.
Quy tắc làm tròn: Chưa xác định [?].

Số dư cuối kỳ:
Số dư cuối kỳ được tính dựa trên giá trị khấu hao lũy kế tính đến ngày kết thúc của khoảng thời gian lọc.
Công thức: Giá trị khấu hao lũy kế (tính đến ngày kết thúc).
Quy tắc ngày: Sử dụng ngày kết thúc của khoảng thời gian chọn trong bộ lọc.
Quy tắc làm tròn: Chưa xác định [?].

## 9. Ví dụ
Báo cáo này hiển thị chi tiết việc phân bổ khấu hao của tài sản cố định dựa trên các thông số cấu hình và ngày tính toán cụ thể.

#### Cấu trúc báo cáo
Báo cáo bao gồm các thông tin sau:
- Tên tài sản: Tên của tài sản cố định.
- Mã tài sản: Mã định danh của tài sản cố định.
- Ngày tính: Ngày của tài sản cố định.
- Số kỳ: Số kỳ hạn của tài sản cố định.
- Nguyên giá: Giá trị ban đầu của tài sản.
- Giá trị khấu hao trong kỳ: Giá trị khấu hao tính toán cho khoảng thời gian từ ngày bắt đầu đến ngày kết thúc.
- Giá trị đã khấu hao: Tổng giá trị đã khấu hao tính đến ngày kết thúc.
- Giá trị còn lại: Giá trị còn lại của tài sản sau khi trừ đi Giá trị đã khấu hao.
- Tài khoản nguyên giá: Cho biết tài khoản kế toán của loại tài sản.
- Tài khoản khấu hao: Cho biết tài khoản kế tính của loại tài sản.

#### Bảng cột


#### Ví dụ số liệu minh họa
Ví dụ về cách tính toán giá trị còn lại của tài sản.

| Tên tài sản | Mã tài sản | Ngày tính | Số kỳ | Nguyên giá | Giá trị khấu hao trong kỳ | Giá trị đã khấu hao | Giá trị còn lại | Tài khoản nguyên giá | Tài khoản khấu hao |
|---|---|---|---|---|---|---|---|---|---|
| Máy tính | MT001 | 01/01/2023 | 5 | 10,000,000 | 2,000,000 | 2,000,000 | 8,000,000 | 111 | 153 |
| Bàn ghế | BG001 | 01/01/2023 | 10 | 5,000,000 | 500,000 | 500,000 | 4,500,000 | 111 | 153 |
| Xe máy | XM001 | 01/01/2023 | 3 | 30,000,000 | 10,000,000 | 10,000,000 | 20,000,000 | 111 | 153 |

Kiểm tra phép tính:
10,000,000 (Nguyên giá) - 2,000,000 (Giá trị đã khấu hao) = 8,000,000 (Giá trị còn lại)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo TSCĐ và CCCD → Bảng tính phân bổ khấu hao tài sản cố định | Hiển thị đầy đủ tính năng kế toán |

## 12. Hỏi đáp
#### Cột Số kỳ lấy từ đâu?
Lấy từ trường Số kỳ (method_number). Nguồn: Số kỳ. Xem mục 7.

#### Cột Nguyên giá lấy từ đâu?
Lấy từ trường Giá trị (value). Nguồn: Giá trị của tài sản (value). Xem mục 7.

#### Cột Giá trị khấu hao trong kỳ lấy từ đâu?
Tính bằng cách gọi hàm lấy giá trị khấu hao cho tài sản. Nguồn: Giá trị khấu hao trong kỳ. Xem mục 7.

#### Cột Giá trị đã khấu hao lấy từ đâu?
Tính bằng cách gọi hàm lấy giá trị khấu hao cho tài sản với ngày bắt đầu là None. Nguồn: Giá trị đã khấu hao. Xem mục 7.

#### Cột Giá trị còn lại lấy từ đâu?
Tính bằng cách lấy Giá trị (value) trừ đi Giá trị đã khấu hao (accumulated_depreciation). Nguồn: Giá trị còn lại. Xem mục 7.

#### Cần lưu ý gì khi dùng báo cáo này (HT-KT-241)?
Mã tài khoản được viết cứng trong mã nguồn thay vì cấu hình linh hoạt. Người dùng không thể thay đổi danh mục tài khoản tài sản cố định nếu không can thiệp vào mã nguồn. Xem mục 13.

#### Vì sao số dư đầu kỳ khác với giá trị khấu hao lũ kỳ kế hiện tại?
Số dư đầu kỳ được tính dựa trên giá trị khấu hao lũy kế tính đến ngày bắt đầu của khoảng thời gian lọc.

#### Vì sao số dư cuối kỳ khác với giá trị khấu hao góp tích lũy?
Số dư cuối kỳ được tính dựa trên giá trị khấu hao lũy kế tính đến ngày kết thúc của khoảng thời gian lọc.

#### Vì sao báo cáo không hiển thị dòng tổng?
Hệ thống không có dòng tổng riêng.

#### Vì sao báo cáo không hiển thị các bút toán chưa vào sổ?
Bộ lọc Chỉ bút toán đã vào sổ / Bao gồm bút toán chưa vào sổ không được bật mặc định.

## 13. Đánh giá hiện trạng
| Mã | Phát hiện | Ảnh hưởng | Mức | Mức tin cậy |
|---|---|---|---|---|
| HT-KT-241 | Mã tài khoản được viết cứng trong mã nguồn thay vì cấu hình linh hoạt. | Người dùng không thể thay đổi danh mục tài khoản tài sản cố định nếu không can thiệp vào mã nguồn. | Cao | [Code] |

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
