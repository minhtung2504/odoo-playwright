---
title: Print Change Order
linh_vuc: Dự án & Thi công
loai: bao_cao
bao_cao: -
report_id: construction_contracting_change_order:construction_contract_change_report
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Print Change Order

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo này dùng để in lệnh thay đổi hợp đồng, phục vụ cho việc quản lý và lưu trữ hồ sơ dự án. Người quản lý dự án hoặc nhân viên phụ trách thi công sử dụng báo cáo này để xác nhận các thay đổi về khối lượng, đơn giá hoặc các điều khoản khác của hợp đồng. Dữ liệu báo cáo được lấy từ các chứng từ thay đổi hợp đồng đã được phê duyệt.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
*   In từ chứng từ thay đổi đơn hàng.
*   Mỗi chứng từ được chọn ra các dòng sản phẩm từ danh sách dòng đơn hàng.
*   Mẫu in hiển thị các thông tin về khách hàng, đơn vị bảo lãnh, dự án, tài khoản phân tích, lệnh làm việc, số lượng, đơn giá, tổng tiền, thuế và các thông tin phê duyệt.
*   Các dòng sản phẩm được in dựa trên danh sách dòng đơn hàng của chứng từ.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Mẫu in được chia thành các phần chính như sau:

Phần đầu:
Bao gồm các hàng tiêu đề và thông tin chung của chứng từ:
- Khách hàng, Ngày tạo
- Bảo lãnh một, Công ty
- Bảo lãnh hai, Đơn vị tiền tệ
- Dự án, Người chịu trách nhiệm / Cá nhân
- Hợp đồng/Tài khoản phân tích
- Lệnh làm việc
- Ngày hoàn thành gốc, Ngày hoàn thành ước tính mới

Phần thân:
Danh sách các sản phẩm và chi tiết đơn hàng:
- Sản phẩm, Mô tả, Số lượng, Đơn vị tính, Giá bán, Tổng phụ, Tổng cộng
- Số tiền chưa thuế
- Thuế
- Số tiền hợp đồng gốc
- Tổng cộng
- Tổng số tiền hợp đồng thay đổi của tất cả các lần thay đổi

Phần cuối:
Các thông tin bổ sung và chữ ký:
- Ghi chú lý do
- Ghi chú
- Điều khoản
- Chữ ký khách hàng, Chữ ký phê duyệt
- Chữ ký thực hiện

#### Thứ tự sắp xếp
Các dòng trong báo cáo được hiển thị theo thứ tự của chứng từ được chọn.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Customer | - | `doc.partner_id.name` | Cho biết khách hàng của đơn hàng. | Lấy từ trường partner_id. | Khách hàng (doc.partner_id.name) | [Code] |
| Create Date | - | `doc.date` | Cho biết ngày tạo đơn hàng. | Lấy từ trường date. | Ngày tạo (doc.date) | [Code] |
| Guarantor One | - | `doc.guarantor_1.name` | Cho biết người bảo lãnh thứ nhất. | Lấy từ trường guarantor_1. | Người bảo lãnh một (doc.guarantor_1.name) | [Code] |
| Company | - | `doc.company_id.name` | Cho biết công ty. | Lấy từ trường company_id. | Công ty (doc.company_id.name) | [Code] |
| Guarantor Two | - | `doc.guarantor_2.name` | [?] | [?] | [?] | [?] |
| Currency | - | `doc.currency_id.name` | [?] | [?] | [?] | [?] |
| Project | - | `doc.project_id.name` | [?] | [?] | [?] | [?] |
| Responsible User / Person | - | `doc.user_id.name` | [?] | [?] | [?] | [?] |
| Contract/Analytic Account | - | `doc.analytic_account_id.name` | Cho biết tài khoản phân tích của hợp đồng. | Lấy từ trường analytic_account_id.name. | Tài khoản phân tích của hợp đồng (analytic_account_id.name) | [Code] |
| Job Order | - | `doc.task_id.name` | Cho biết đơn hàng công việc. | Lấy từ trường task_id.name. | Đơn hàng công việc (task_id.name) | [Code] |
| (trường) | - | `line.product_id.name` | Cho biết tên sản phẩm. | Lấy từ trường product_id.name. | Tên sản phẩm (product_id.name) | [Code] |
| (trường) | - | `line.description` | Cho biết mô tả sản phẩm. | Lấy từ trường description. | Mô tả sản phẩm (description) | [Code] |
| (trường) | - | `line.quantity` | [?] | [?] | [?] | [?] |
| (trường) | - | `line.uom_id` | [?] | [?] | [?] | [?] |
| (trường) | - | `line.sale_price` | [?] | [?] | [?] | [?] |
| (trường) | - | `line.subtotal` | [?] | [?] | [?] | [?] |
| (trường) | - | `line.price_total` | Cho biết tổng giá trị của dòng sản phẩm. | Lấy từ trường price_total của dòng sản phẩm. | Tổng giá trị dòng sản phẩm (line.price_total) | [Code] |
| Untaxed Amount | - | `doc.amount_untaxed` | Cho biết số tiền chưa thuế. | Lấy từ trường amount_untaxed của chứng từ. | Số tiền chưa thuế (doc.amount_untaxed) | [Code] |
| Taxes | - | `doc.amount_tax` | Cho biết số tiền thuế. | Lấy từ trường amount_tax của chứng từ. | Số tiền thuế (doc.amount_tax) | [Code] |
| Original Contract Amount | - | `doc.original_contract_amount` | Cho biết số tiền hợp đồng gốc. | Lấy từ trường original_contract_amount của chứng từ. | Số tiền hợp đồng gốc (doc.original_contract_amount) | [Code] |
| Total | - | `doc.total` | Cho biết tổng số tiền của đơn hàng. | Lấy từ trường tổng tiền (doc.total). | Tổng tiền (doc.total) | [Code] |
| (trường) | - | `doc.reason_note` | Cho biết ghi chú lý do. | Lấy từ trường ghi chú lý do (doc.reason_note). | Ghi chú lý do (doc.reason_note) | [Code] |
| (trường) | - | `doc.note` | Cho biết ghi chú. | Lấy từ trường ghi chú (doc.note). | Ghi chú (doc.note) | [Code] |
| (trường) | - | `doc.term` | Cho biết điều khoản. | Lấy từ trường điều khoản (doc.term). | Điều khoản (doc.term) | [Code] |
| (trường) | - | `doc.partner_id.name` | [?] | [?] | [?] | [?] |
| (trường) | - | `doc.company_id.name ; doc.user_id.name ; doc.user_id.email ; doc.user_id.phone` | [?] | [?] | [?] | [?] |
| (trường) | - | `doc.partner_id` | [?] | [?] | [?] | [?] |
| (trường) | - | `doc.name` | Số hiệu đơn hàng thay đổi | [?] | Số hiệu đơn hàng thay đổi (doc.name) | [Code] |
| (trường) | - | `doc.original_job_completion_date` | [?] | [?] | [?] | [?] |
| (trường) | - | `doc.new_estimation_completion_date` | [?] | [?] | [?] | [?] |
| (trường) | - | `doc.total_contract_amount_all_change` | [?] | [?] | [?] | [?] |
| (trường) | - | `doc.confirm_by.name` | [?] | [?] | [?] | [?] |
| (trường) | - | `doc.confirm_date` | Cho biết ngày xác nhận. | Lấy từ trường confirm_date. | Ngày xác nhận (doc.confirm_date) | [Code] |
| (trường) | - | `doc.approve_by.name` | Cho biết người phê duyệt. | Lấy từ trường approve_by.name. | Người phê duyệt (doc.approve_by.name) | [Code] |
| (trường) | - | `doc.approve_date` | Cho biết ngày phê duyệt. | Lấy từ trường approve_date. | Ngày phê duyệt (doc.approve_date) | [Code] |
| (trường) | - | `doc.customer_approve.name` | Cho biết người phê duyệt của khách hàng. | Lấy từ trường customer_approve.name. | Người phê duyệt của khách hàng (doc.customer_approve.name) | [Code] |
| (trường) | - | `doc.customer_approve_date` | Cho biết ngày khách hàng phê duyệt. | Lấy từ trường ngày khách hàng phê duyệt (doc.customer_approve_date). | Ngày khách hàng phê duyệt (doc.customer_approve_date) | [Code] |
| (trường) | - | `doc.done_by.name` | Cho biết người hoàn thành. | Lấy từ trường tên người hoàn thành (doc.done_by.name). | Người hoàn thành (doc.done_by.name) | [Code] |
| (trường) | - | `doc.done_date` | Cho biết ngày hoàn thành. | Lấy từ trường ngày hoàn thành (doc.done_date). | Ngày hoàn thành (doc.done_date) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Customer | Create Date | Guarantor One | Company | Contract/Analytic Account | Job Order | Tổng giá trị dòng sản phẩm | Số tiền chưa thuế | Số tiền thuế | Số tiền hợp đồng gốc | Tổng tiền | Số hiệu đơn hàng thay đổi | Ngày xác nhận |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Khách hàng A | 2023-10-01 | Bảo lãnh X | Công ty Y | 1001 | JOB-001 | 1000 | 800 | 200 | 5000 | 1000 | CH-001 | 2023-10-02 |

800 + 200 = 1000

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột Customer lấy từ đâu?
Lấy từ trường partner_id. Nguồn: Khách hàng. Xem mục 7.

#### Cột Create Date lấy từ đâu?
Lấy từ trường date. Nguồn: Ngày tạo. Xem mục 7.

#### Cột Guarantor One lấy từ đâu?
Lấy từ trường guarantor_1. Nguồn: Người bảo lãnh một. Xem mục 7.

#### Cột Company lấy từ đâu?
Lấy từ trường company_id. Nguồn: Công ty. Xem mục 7.

#### Cột Contract/Analytic Account lấy từ đâu?
Lấy từ trường analytic_account_id.name. Nguồn: Tài khoản phân tích của hợp đồng. Xem mục 7.

#### Vì sao báo cáo không có bộ lọc?
Báo cáo in theo chứng từ đang chọn.

#### Vì sao báo cáo không có dòng tổng riêng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Dự án & Thi công](../menus/du_an_thi_cong.md)
