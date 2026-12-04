---
title: Phân tích tài sản
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_account_asset:asset.asset.report
do_tin_cay: Code
cap_nhat: 2026-12-02
nguon: ollama
---
# Phân tích tài sản

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-02 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo phân tích → Tài sản.
- Ai mở được: theo quyền xem mục cha.
- Loại: Phân tích (SQL view).

## 1. Báo cáo dùng để làm gì
Báo cáo Phân tích tài sản được sử dụng để theo dõi và phân tích tình trạng khấu hao, giá trị tài sản và thông tin liên quan đến thiết bị của doanh nghiệp. Bộ phận Kế toán và Quản lý tài sản sử dụng báo cáo này để kiểm soát số liệu từ các dòng chi tiết khấu hao tài sản (`account_asset_depreciation_line`) và thông tin tài sản (`account_asset_asset`).

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo phân tích → Tài sản | Không gắn nhóm riêng, theo quyền xem mục cha |

## 3. Các cách xem và khác biệt
Báo cáo mở dưới dạng bảng phân tích (Pivot) và đồ thị (Graph). Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
Báo cáo mở dạng phân tích: dùng ô tìm kiếm, bộ lọc và nhóm theo các trường ở mục 7. Không có màn hình chọn điều kiện riêng.

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ các dòng chi tiết khấu hao tài sản (`account_asset_depreciation_line`) và thông tin tài sản (`account_asset_asset`).
*   Hệ thống kết nối với các bút toán liên quan (`account_move`) để kiểm tra trạng thái ghi sổ và các thông tin bổ sung như lô sản xuất (`stock_lot`), thiết bị bảo trì (`maintenance_equipment`).
*   Dòng dữ liệu được chọn dựa trên các trường thông tin bao gồm: ngày khấu hao, tên dòng, giá trị khấu hao, giá trị trả góp, giá trị đã ghi sổ, và các thông tin định danh tài sản như loại tài sản, đối tác, trạng thái và công ty.
*   Hệ thống lọc và nhóm dữ liệu theo các tiêu chí: số tiền, ID tài sản, ngày khấu hao, tên dòng, ngày ghi nhận, kiểm tra bút toán, trạng thái bút toán, trạng thái tài sản, loại tài sản, đối tác, công ty, giá trị tài sản, ID tài sản, giá trị thanh lý và ID dòng tối thiểu của mỗi tài sản.
*   Dòng dữ liệu được giữ lại nếu thỏa mãn điều kiện thuộc về tài sản đang hoạt động (`active`).
*   Dòng dữ liệu được tính toán dựa trên các điều kiện:
    *   Giá trị gộp: Chỉ lấy giá trị của dòng có ID nhỏ nhất cho mỗi tài sản.
    *   Giá trị đã ghi sổ: Chỉ lấy khi dòng có đánh dấu kiểm tra bút toán và bút toán có trạng thái đã ghi sổ.
    *   Giá trị chưa ghi sổ: Lấy khi dòng không có đánh dấu kiểm tra bút toán hoặc bút toán không ở trạng thái đã ghi sổ.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Phân tích tài sản hiển thị thông tin chi tiết về các dòng khấu hao tài sản, bao gồm giá trị gốc, giá trị khấu hao, giá trị đã ghi sổ và giá trị chưa ghi sổ.

Báo cáo được nhóm và sắp xếp theo các tiêu chí sau:
*   Nhóm theo: Số tiền khấu hao (`dl.amount`), Mã tài sản (`dl.asset_id`), Ngày khấu hao (`dl.depreciation_date`), Tên (`dl.name`), Ngày (`a.date`), Kiểm tra bút toán (`dl.move_check`), Trạng thái bút toán (`move.state`), Trạng thái tài sản (`a.state`), Loại tài sản (`a.category_id`), Đối tác (`a.partner_id`), Công ty (`a.company_id`), Giá trị (`a.value`), Mã tài sản (`a.id`), Giá trị thanh lý (`a.salvage_value`) và ID dòng tối thiểu (`dlmin.id`).
*   Thứ tự sắp xếp: Dựa trên các trường nhóm nêu trên.

Dòng tổng nằm ở cuối mỗi nhóm dữ liệu.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Year | Year | `name` | Năm của dòng chi tiết khấu hao. | Lấy từ trường name của bảng account_asset_depreciation_line. | Tên của dòng chi tiết khấu hao (name) | [Code] |
| Ngày | Date | `date` | Ngày của tài sản. | Lấy từ trường date của bảng account_asset_asset. | Ngày của tài sản (date) | [Code] |
| Depreciation Date | Depreciation Date | `depreciation_date` | Ngày khấu hao. | Lấy từ trường depreciation_date của bảng account_asset_depreciation_line. | Ngày khấu hao (depreciation_date) | [Code] |
| Tài sản | Asset | `asset_id` | Thông tin tài sản liên kết. | Lấy từ trường asset_id của bảng account_asset_depreciation_line. | Tài sản (asset_id) | [Code] |
| Nhóm tài sản | Asset category | `asset_category_id` | Nhóm phân loại của tài sản. | Lấy từ trường category_id của tài sản. | Nhóm tài sản (asset_category_id) | [Code] |
| Đối tác | Partner | `partner_id` | Đối tác liên quan đến tài sản. | Lấy từ trường partner_id của tài sản. | Đối tác (partner_id) | [Code] |
| Tình trạng | Status | `state` | Trạng thái hiện tại của tài sản. | Lấy từ trường state của tài sản. | Tình trạng (state) | [Code] |
| Amount of Depreciation Lines | Amount of Depreciation Lines | `depreciation_value` | Số tiền trên các dòng khấu hao. | Lấy từ trường amount của dòng khấu hao. | Amount of Depreciation Lines (depreciation_value) | [Code] |
| Amount of Installment Lines | Amount of Installment Lines | `installment_value` | Số tiền của các dòng phân bổ | Lấy từ trường amount của bảng account_asset_depreciation_line | Số tiền của dòng phân bổ (installment_value) | [Code] |
| Đã vào sổ | Posted | `move_check` | Trạng thái đã vào sổ của dòng phân bổ | Lấy từ trường move_check của bảng account_asset_depreciation_line | Đã vào sổ (move_check) | [Code] |
| Installment Count | Installment Count | `installment_nbr` | Số lượng dòng phân bổ | Đếm số lượng dòng trong bảng account_asset_depreciation_line | Số lượng dòng phân bổ (installment_nbr) | [Code] |
| Depreciation Count | Depreciation Count | `depreciation_nbr` | Số lượng dòng khấu hao | Đếm số lượng dòng trong bảng account_asset_depreciation_line | Số lượng dòng khấu hao (depreciation_nbr) | [Code] |
| Gross Amount | Gross Amount | `gross_value` | Giá trị gộp của tài sản. | Lấy giá trị (value) của tài sản khi ID của dòng khấu hao là ID nhỏ nhất của tài sản đó. | Giá trị (value) | [Code] |
| Posted Amount | Posted Amount | `posted_value` | Số tiền đã ghi sổ. | Lấy số tiền (amount) của dòng khấu hao khi có đánh dấu kiểm tra bút toán (move_check) và trạng thái bút toán là đã ghi sổ (posted). | Số tiền (amount) | [Code] |
| Unposted Amount | Unposted Amount | `unposted_value` | Số tiền chưa ghi sổ. | Lấy số tiền (amount) của dòng khấu hao khi không có đánh dấu kiểm tra bút toán hoặc trạng thái bút toán khác với đã ghi sổ. | Số tiền (amount) | [Code] |
| Công ty | Company | `company_id` | Công ty quản lý tài sản. | Lấy từ trường Công ty (company_id) của tài sản. | Công ty (company_id) | [Code] |
| Đang sử dụng | Active | `active` | Trạng thái hoạt động của tài sản. | Lấy từ trường active của tài sản. | Trạng thái hoạt động (active) | [Code] |
| Số lô/sê-ri | Lot/Seria Number | `lot_id` | Số lô hoặc số sê-ri của tài sản. | Lấy từ trường production_lot_id của tài sản. | Số lô/sê-ri (production_lot_id) | [Code] |
| Thiết bị | Equipment | `equipment_id` | Thông tin thiết bị liên quan đến tài sản. | Lấy từ trường equipment_id của tài sản. | Thiết bị (equipment_id) | [Code] |
| Nhân viên | Employee | `employee_id` | Thông tin nhân viên quản lý hoặc sử dụng thiết bị. | Lấy từ trường employee_id của thiết bị. | Nhân viên (employee_id) | [Code] |
| Phòng/ban | Department | `department_id` | Phòng/ban quản lý tài sản. | Lấy từ trường department_id của thiết bị. | Phòng/ban của thiết bị (department_id) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo này cung cấp thông tin chi tiết về việc phân bổ và khấu hao tài sản, cho phép theo dõi giá trị gộp, số tiền đã ghi sổ và số tiền chưa ghi sổ của từng tài sản theo năm và các tiêu chí khác.



#### Ví dụ

Bảng sau là ví dụ số liệu minh họa cho báo cáo Phân tích tài sản.

| Year | Ngày | Tài sản | Nhóm tài sản | Tình trạng | Amount of Depreciation Lines | Amount of Installment Lines | Đã vào sổ | Installment Count | Depreciation Count | Gross Amount | Posted Amount | Unposted Amount |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2023 | 01/01/2023 | Laptop 01 | Thiết bị | Đang sử dụng | 1,000,000 | 500,000 | Có | 1 | 1 | 1,000,000 | 500,000 | 500,000 |
| 2023 | 01/01/2023 | Máy in 02 | Thiết bị | Đang sử dụng | 2,000,000 | 1,000,000 | Có | 1 | 1 | 2,000,000 | 1,000,000 | 1,000,000 |
| 2023 | 01/01/2023 | Bàn làm việc | Nội thất | Đang sử dụng | 500,000 | 500,000 | Có | 1 | 1 | 500,000 | 500,000 | 0 |

Kiểm tra phép tính:
500,000 + 500,000 = 1,000,000

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo phân tích → Tài sản | Không gắn nhóm riêng, theo quyền xem mục cha |

Báo cáo đọc dữ liệu bằng truy vấn trực tiếp; quyền xem từng bản ghi không được kiểm tra lại. [Code]

## 12. Hỏi đáp
#### Cột Amount of Depreciation Lines lấy từ đâu?
Lấy từ trường amount của dòng khấu hao. Nguồn: Amount of Depreciation Lines. Xem mục 7.

#### Cột Amount of Installment Lines lấy từ đâu?
Lấy từ trường amount của bảng account_asset_depreciation_line. Nguồn: Số tiền của dòng phân bổ. Xem mục 7.

#### Cột Installment Count lấy từ đâu?
Đếm số lượng dòng trong bảng account_asset_depreciation_line. Nguồn: Số lượng dòng phân bổ. Xem mục 7.

#### Cột Depreciation Count lấy từ đâu?
Đếm số lượng dòng trong bảng account_asset_depreciation_line. Nguồn: Số lượng dòng khấu hao. Xem mục 7.

#### Cột Gross Amount lấy từ đâu?
Lấy giá trị (value) của tài sản khi ID của dòng khấu hao là ID nhỏ nhất của tài sản đó. Nguồn: Giá trị (value). Xem mục 7.

#### Vì sao báo cáo Phân tích tài sản thiếu dòng tổng?
Hệ thống không có dòng tổng riêng cho báo cáo này.

#### Vì sao báo cáo Phân tích tài sản có thể hiển thị kết quả khác nhau giữa các bộ lọc?
Kết quả thay đổi dựa trên các trường tại mục 7 và các điều kiện lọc được chọn tại ô tìm kiếm và bộ lọc.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
