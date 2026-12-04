---
title: Phân tích tài sản
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_account_asset:asset.asset.report
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Phân tích tài sản

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo phân tích → Tài sản.
- Ai mở được: theo quyền xem mục cha.
- Loại: Phân tích (SQL view).

## 1. Báo cáo dùng để làm gì
Báo cáo Phân tích tài sản được sử dụng để theo dõi và quản lý tình trạng khấu hao của tài sản cố định. Bộ phận kế toán và quản lý tài sản sử dụng báo cáo này để kiểm tra giá trị tài sản, số tiền khấu hao và các khoản đã ghi sổ từ dữ liệu của các dòng khấu hao tài sản.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo phân tích → Tài sản | Không gắn nhóm riêng, theo quyền xem mục cha |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng bảng phân tích và biểu đồ. Người dùng có thể xem báo cáo trực tiếp trên màn hình, xem dưới dạng bảng xoay (Pivot) hoặc biểu đồ (Graph). Báo cáo hỗ trợ xuất ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
Báo cáo mở dạng phân tích: dùng ô tìm kiếm, bộ lọc và nhóm theo các trường ở mục 7. Không có màn hình chọn điều kiện riêng.

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ các dòng chi tiết khấu hao tài sản (`account_asset_depreciation_line`) và thông tin tài sản (`account_asset_asset`).
*   Hệ thống lấy các thông tin bao gồm: ngày khấu hao, giá trị gộp (chỉ lấy giá trị tại dòng đầu tiên của mỗi tài sản), giá trị khấu hao, giá trị trả góp, giá trị đã ghi sổ (nếu đã kiểm tra bút toán và trạng thái bút toán là Đã ghi sổ), giá trị chưa ghi sổ, số lượng kỳ trả góp, số kỳ khấu hao, và thông tin định danh tài sản (loại tài sản, đối tác, trạng thái).
*   Dữ liệu được lọc theo công ty và các thông tin định danh của tài sản.
*   Dòng dữ liệu được nhóm theo: số tiền, ID tài sản, ngày khấu hao, tên dòng, ngày ghi nhận, kiểm tra bút toán, trạng thái bút toán, trạng thái tài sản, loại tài sản, đối tác, công ty, giá trị tài sản, ID tài sản, giá trị thanh lý và ID dòng đầu tiên.
*   Hệ thống kết nối với dữ liệu lô sản xuất (`stock_lot`) và dữ liệu thiết bị bảo trì (`maintenance_equipment`) để bổ sung thông tin lô sản xuất, phòng ban và nhân viên phụ trách thiết bị.
*   Các dòng dữ liệu không thuộc công ty đang chọn hoặc không thỏa mãn các điều kiện nhóm sẽ bị loại bỏ khỏi báo cáo.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Phân tích tài sản hiển thị danh sách các dòng khấu hao tài sản dựa trên các tiêu chí phân loại từ tài sản, loại tài sản, đối tác và ngày khấu hao.

Báo cáo được chia thành các nhóm dữ liệu dựa trên các trường:
*   Nhóm định danh: Tên tài sản, Ngày khấu hao, Loại tài sản, Đối tác.
*   Nhóm giá trị: Giá trị gộp, Giá trị khấu hao, Giá trị trả góp, Giá trị đã ghi sổ, Giá trị chưa ghi sổ.
*   Nhóm định lượng: Số lượng trả góp, Số lượng khấu hao.

Thứ tự sắp xếp mặc định của báo cáo dựa trên các trường:
1.  Số lượng trả góp
2.  Số lượng khấu hao
3.  Ngày khấu hao
4.  Tên tài sản

Dòng tổng được hiển thị ở cuối mỗi nhóm dữ liệu dựa trên sự kết hợp của các trường: Loại tài sản, Đối tác, Ngày khấu hao và Tên tài sản.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Year | Year | `name` | [?] | [?] | [?] | [?] |
| Ngày | Date | `date` | Ngày của tài sản. | Lấy từ trường date của bảng account_asset_asset. | Ngày của tài sản (date) | [Code] |
| Depreciation Date | Depreciation Date | `depreciation_date` | Ngày trần khai khấu hao. | Lấy từ trường depreciation_date của bảng account_asset_depreciation_line. | Ngày trần khai khấu hao (depreciation_date) | [Code] |
| Tài sản | Asset | `asset_id` | Thông tin tài sản. | Lấy từ trường asset_id của bảng account_asset_depreciation_line. | Tài sản (asset_id) | [Code] |
| Nhóm tài sản | Asset category | `asset_category_id` | Thông tin nhóm tài sản. | Lấy từ trường category_id của bảng account_asset_asset. | Nhóm tài sản (asset_category_id) | [Code] |
| Đối tác | Partner | `partner_id` | Đối tác liên quan đến tài sản. | Lấy từ trường partner_id trên model account_asset_asset. | Đối tác (partner_id) | [Code] |
| Tình trạng | Status | `state` | Tình trạng của tài sản. | Lấy từ trường state trên model account_asset_asset. | Tình trạng (state) | [Code] |
| Amount of Depreciation Lines | Amount of Depreciation Lines | `depreciation_value` | Giá trị khấu hao. | Lấy từ trường amount trên model account_asset_depreciation_line. | Giá trị khấu hao (depreciation_value) | [Code] |
| Amount of Installment Lines | Amount of Installment Lines | `installment_value` | Giá trị kỳ thanh toán. | Lấy từ trường amount trên model account_asset_depreciation_line. | Giá trị kỳ thanh toán (installment_value) | [Code] |
| Đã vào sổ | Posted | `move_check` | Trạng thái đã vào sổ của bút toán. | Lấy từ trường move_check trên model account_asset_depreciation_line. | Đã vào sổ (move_check) | [Code] |
| Installment Count | Installment Count | `installment_nbr` | Số lượng kỳ thanh toán | Đếm số dòng của bảng chi tiết khấu hao tài sản. | Số lượng kỳ thanh toán (installment_nbr) | [Code] |
| Depreciation Count | Depreciation Count | `depreciation_nbr` | Số lượng kỳ khấu hao | Đếm số dòng của bảng chi tiết khấu hao tài sản. | Số lượng kỳ khấu hao (depreciation_nbr) | [Code] |
| Gross Amount | Gross Amount | `gross_value` | Giá trị gộp | Lấy giá trị của tài sản nếu ID của dòng chi tiết khớp với ID nhỏ nhất của tài sản đó. | Giá trị gộp (gross_value) | [Code] |
| Posted Amount | Posted Amount | `posted_value` | Giá trị đã ghi sổ | Lấy giá trị của dòng chi tiết nếu đã được đánh dấu kiểm tra bút toán và trạng thái bút toán là đã ghi sổ. | Giá trị đã ghi sổ (posted_value) | [Code] |
| Unposted Amount | Unposted Amount | `unposted_value` | Giá trị chưa ghi sổ | Lấy giá trị của dòng chi tiết nếu chưa được đánh dấu kiểm tra bút toán hoặc trạng thái bút toán khác với đã ghi sổ. | Giá trị chưa ghi sổ (unposted_value) | [Code] |
| Công ty | Company | `company_id` | Công ty quản lý tài sản. | Lấy từ trường Công ty (company_id). | Công ty (company_id) | [Code] |
| Đang sử dụng | Active | `active` | Trạng thái hoạt động của tài sản. | Lấy từ trường Đang sử dụng (active). | Đang sử dụng (active) | [Code] |
| Số lô/sê-ri | Lot/Seria Number | `lot_id` | Số lô hoặc số sê-ri của tài sản. | Lấy từ trường Số lô/sê-ri (lot_id). | Số lô/sê-ri (lot_id) | [Code] |
| Thiết bị | Equipment | `equipment_id` | Thiết bị gắn với tài sản. | Lấy từ trường Thiết bị (equipment_id). | Thiết bị (equipment_id) | [Code] |
| Nhân viên | Employee | `employee_id` | [?] | Lấy từ trường Nhân viên (employee_id). | Nhân viên (employee_id) | [Code] |
| Phòng/ban | Department | `department_id` | Phòng/ban quản lý thiết bị. | Lấy từ trường department_id của bảng maintenance_equipment. | Phòng/ban của thiết bị (department_id) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Year | Ngày | Depreciation Date | Tài sản | Nhóm tài sản | Đối tác | Tình trạng | Amount of Depreciation Lines | Amount of Installment Lines | Đã vào sổ | Installment Count | Depreciation Count | Gross Amount | Posted Amount | Unposted Amount | Công ty | Đang sử dụng | Số lô/sê-ri | Thiết bị | Nhân viên | Phòng/ban |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2023 | 01/01/2023 | 01/01/2023 | Máy tính A | Thiết bị văn phòng | Công ty X | Đã ghi sổ | 1000.00 | 1000.00 | Có | 1 | 1 | 1000.00 | 1000.00 | 0.00 | Công ty A | Có | Lot001 | Equip01 | NV01 | Phòng IT |
| 2023 | 01/01/2023 | 01/01/2023 | Máy in B | Thiết bị văn phòng | Công ty X | Đã ghi sổ | 500.00 | 500.00 | Có | 1 | 1 | 500.00 | 500.00 | 0.00 | Công ty A | Có | Lot002 | Equip02 | NV02 | Phòng Hành chính |
| 2023 | 01/01/2023 | 01/01/2023 | Bàn làm việc | Nội thất | Công ty X | Chưa ghi sổ | 200.00 | 200.00 | Không | 1 | 1 | 200.00 | 0.00 | 200.00 | Công ty A | Có | - | - | - | - |

Kiểm tra phép tính:
1000.00 (Posted Amount) + 0.00 (Unposted Amount) = 1000.00 (Gross Amount)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo phân tích → Tài sản | Không gắn nhóm riêng, theo quyền xem mục cha |

Báo cáo đọc dữ liệu bằng truy vấn trực tiếp; quyền xem từng bản ghi không được kiểm tra lại. [Code]

## 12. Hỏi đáp
#### Cột Amount of Depreciation Lines lấy từ đâu?
Lấy từ trường amount trên model account_asset_depreciation_line. Nguồn: Giá trị khấu hao. Xem mục 7.

#### Cột Amount of Installment Lines lấy từ đâu?
Lấy từ trường amount trên model account_asset_depreciation_line. Nguồn: Giá trị kỳ thanh toán. Xem mục 7.

#### Cột Installment Count lấy từ đâu?
Đếm số dòng của bảng chi tiết khấu hao tài sản. Nguồn: Số lượng kỳ thanh toán. Xem mục 7.

#### Cột Depreciation Count lấy từ đâu?
Đếm số dòng của bảng chi tiết khấu hao tài sản. Nguồn: Số lượng kỳ khấu hao. Xem mục 7.

#### Cột Gross Amount lấy từ đâu?
Lấy giá trị của tài sản nếu ID của dòng chi tiết khớp với ID nhỏ nhất của tài sản đó. Nguồn: Giá trị gộp. Xem mục 7.

#### Vì sao báo cáo Phân tích tài sản thiếu dòng tổng?
Hệ thống không có dòng tổng riêng cho báo cáo này.

#### Vì sao báo cáo Phân tích tài sản có thể hiển thị kết quả khác nhau giữa các bộ lọc?
Kết quả thay đổi dựa trên các trường tại mục 7 và các điều kiện lọc tại ô tìm kiếm.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
