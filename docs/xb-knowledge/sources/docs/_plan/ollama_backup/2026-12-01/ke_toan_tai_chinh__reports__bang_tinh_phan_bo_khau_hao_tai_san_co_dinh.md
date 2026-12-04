---
title: Bảng tính phân bổ khấu hao tài sản cố định
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: l10n_vn_xb_account_reports_tt200:bang_tinh_phan_bo_khau_hao_tai_san_co_dinh_report
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Bảng tính phân bổ khấu hao tài sản cố định

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo TSCĐ và CCCD → Bảng tính phân bổ khấu hao tài sản cố định.
- Ai mở được: Hiển thị đầy đủ tính năng kế toán.
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Bảng tính phân bổ khấu hao tài sản cố định giúp kế toán theo dõi và kiểm soát quá trình trích khấu hao tài sản trong kỳ. Người dùng sử dụng báo cáo này để đối chiếu số liệu giữa giá trị tài sản, số khấu hao lũy kế và giá trị còn lại của từng tài sản cố định. Dữ liệu báo cáo được trích xuất từ các tài sản cố định có trạng thái hoạt động và thuộc các tài khoản được chọn trong cấu hình.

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
*   Hệ thống lấy dữ liệu từ các tài sản cố định thuộc loại tài sản có tài khoản kế toán thuộc danh sách tài khoản được chọn trong bộ lọc.
*   Hệ thống chỉ lấy các tài sản có trạng thái không phải là Dự thảo, Đã hủy hoặc Hủy.
*   Dữ liệu được lọc theo khoảng ngày từ ngày bắt đầu đến ngày kết thúc trong bộ lọc, với điều kiện ngày của tài sản phải nhỏ hơn hoặc bằng ngày kết thúc.
*   Hệ thống lọc theo danh sách tài sản cụ thể nếu người dùng chọn tài sản trong bộ lọc.
*   Dữ liệu bao gồm các thông tin: Tên tài sản, Mã tài sản, Ngày, Số thứ tự phương pháp, Giá trị gốc, Giá trị khấu hao trong kỳ, Khấu hao lũy kế và Giá trị còn lại.
*   Hệ thống lấy thông tin tài khoản kế toán tài sản và tài khoản kế toán khấu hao từ danh mục loại tài sản của từng tài sản.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị danh sách tài sản cố định kèm thông tin phân bổ khấu hao trong khoảng thời gian được chọn. Dữ liệu được nhóm theo từng tài sản.

Thứ tự sắp xếp mặc định theo Ngày (`date`) và ID của tài sản.

Dòng tổng không được xác định [?].

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Tên tài sản | Tên tài sản | `name` | [?] | Lấy từ trường Tên tài sản (account.asset.asset.name). | Tên tài sản (account.asset.asset.name) | [Code] |
| Mã tài sản | Mã tài sản | `code` | [?] | Lấy từ trường Mã tài sản (account.asset.asset.code) | Mã tài sản (account.asset.asset.code) | [Code] |
| Ngày tính | Ngày tính | `date` | [?] | Lấy từ trường Ngày tính (account.asset.asset.date) | Ngày tính (account.asset.asset.date) | [Code] |
| Số kỳ | Số kỳ | `method_number` | [?] | Lấy từ trường Số kỳ (account.asset.asset.method_number) | Số kỳ (account.asset.asset.method_number) | [Code] |
| Nguyên giá | Nguyên giá | `value` | [?] | Lấy từ trường Nguyên giá (account.asset.asset.value) | Nguyên giá (account.asset.asset.value) | [Code] |
| Giá trị khấu hao trong kỳ | Giá trị khấu hao trong kỳ | `depreciation_in_period` | [?] | Lấy từ hàm tính toán giá trị khấu hao dựa trên tài sản, ngày bắt đầu và ngày kết thúc. | Giá trị khấu hao trong kỳ (depreciation_in_period) | [Code] |
| Giá trị đã khấu hao | Giá trị đã khấu hao | `accumulated_depreciation` | [?] | Lấy từ hàm tính toán giá trị khấu hao dựa trên tài sản và ngày kết thúc. | Giá trị đã khấu hao (accumulated_depreciation) | [Code] |
| Giá trị còn lại | Giá trị còn lại | `net_book_value` | [?] | Lấy giá trị gốc trừ đi giá trị đã khấu hao. | Giá trị còn lại (net_book_value) | [Code] |
| Tài khoản nguyên giá | Tài khoản nguyên giá | `asset_account_id` | [?] | Lấy từ tên hiển thị của tài khoản nguyên giá trên loại tài sản. | Tài khoản nguyên giá (asset_account_id) | [Code] |
| Tài khoản khấu hao | Tài khoản khấu hao | `depreciation_account_id` | [?] | Lấy từ tên hiển thị của tài khoản khoản khấu hao trên loại tài sản. | Tài khoản khấu hao (depreciation_account_id) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Số dư đầu kỳ
Không có dòng tổng riêng.

Số dư cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Tên tài sản | Mã tài sản | Ngày tính | Số kỳ | Nguyên giá | Giá trị khấu hao trong kỳ | Giá trị đã khấu hao | Giá trị còn lại | Tài khoản nguyên giá | Tài khoản khấu hao |
|---|---|---|---|---|---|---|---|---|---|
| Máy tính xách tay | MT001 | 31/12/2023 | 1 | 10,000,000 | 1,000,000 | 1,000,000 | 9,000,000 | Tài khoản A | Tài khoản B |
| Bàn làm việc | BV002 | 31/12/2023 | 1 | 5,000,000 | 500,000 | 500,000 | 4,500,000 | Tài khoản A | Tài khoản B |
| Xe ô tô | XO003 | 31/12/2023 | 1 | 100,000,000 | 10,000,000 | 10,000,000 | 90,000,000 | Tài khoản A | Tài khoản B |
| **Kiểm tra:** | | | | | | | | | |
| 10,000,000 - 1,000,000 = 9,000,000 | | | | | | | | | |

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo TSCĐ và CCCD → Bảng tính phân bổ khấu hao tài sản cố định | Hiển thị đầy đủ tính năng kế toán |

## 12. Hỏi đáp
#### Cột Số kỳ lấy từ đâu?
Lấy từ trường Số kỳ (account.asset.asset.method_number). Nguồn: Số kỳ. Xem mục 7.

#### Cột Nguyên giá lấy từ đâu?
Lấy từ trường Nguyên giá (account.asset.asset.value). Nguồn: Nguyên giá. Xem mục 7.

#### Cột Giá trị khấu hao trong kỳ lấy từ đâu?
Lấy từ hàm tính toán giá trị khấu hao dựa trên tài sản, ngày bắt đầu và ngày kết thúc. Nguồn: Giá trị khấu hao trong kỳ. Xem mục 7.

#### Cột Giá trị đã khấu hao lấy từ đâu?
Lấy từ hàm tính toán giá trị khấu hao dựa trên tài sản và ngày kết thúc. Nguồn: Giá trị đã khấu hao. Xem mục 7.

#### Cột Giá trị còn lại lấy từ đâu?
Lấy giá trị gốc trừ đi giá trị đã khấu hao. Nguồn: Giá trị còn lại. Xem mục 7.

#### Cần lưu ý gì khi dùng báo cáo này (HT-KT-241)?
Mã tài khoản tài sản cố định bị viết cứng trong mã nguồn thay vì cấu hình linh hoạt. Người dùng không thể thay đổi danh mục tài khoản tài sản cố định nếu không can thiệp vào mã nguồn. Xem mục 13.

## 13. Đánh giá hiện trạng
| Mã | Phát hiện | Ảnh hưởng | Mức | Mức tin cậy |
|---|---|---|---|---|
| HT-KT-241 | Mã tài khoản tài sản cố định bị viết cứng trong mã nguồn thay vì cấu hình linh hoạt. | Người dùng không thể thay đổi danh mục tài khoản tài sản cố định nếu không can thiệp vào mã nguồn. | Cao | [Code] |

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
