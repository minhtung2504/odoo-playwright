---
title: Đối soát hóa đơn đầu vào
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: l10n_vn_xb_einvoice_sync_base:action_einvoice_board
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Đối soát hóa đơn đầu vào

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.
> Phiên bản: hệ thống đang cài 17.0.1.1.1, source đọc được 17.0.1.0.0; số liệu và cảnh báo có thể khác, cần đối chiếu source mới.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Nhà cung cấp → Đối soát hóa đơn đầu vào.
- Ai mở được: Quản trị viên thanh toán.
- Loại: Màn hình JS (client action).

## 1. Báo cáo dùng để làm gì
Báo cáo Đối soát hóa đơn đầu vào được sử dụng để đối chiếu dữ liệu giữa hóa đơn điện tử và dữ liệu nhập liệu trên hệ thống. Nhân viên kế toán sử dụng báo cáo này để kiểm tra tính chính xác của các thông tin như mã sản phẩm, số lượng, đơn giá và thuế suất. Dữ liệu của báo cáo được lấy từ các chứng từ hóa đơn đầu vào.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Nhà cung cấp → Đối soát hóa đơn đầu vào | Quản trị viên thanh toán |
| Mua hàng → Control → Đối soát hóa đơn đầu vào | Hiển thị đầy đủ tính năng kế toán |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng màn hình JS (client action). Người dùng có thể xem trực tiếp trên màn hình và xuất ra định dạng PDF hoặc Excel.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc | Mặc định | Hệ thống lọc thế nào | Ảnh hưởng |
| :--- | :--- | :--- | :--- |
| Bản chất hóa đơn | [?] | Chưa xác định | Chưa xác định |
| Trạng thái đối soát | [?] | Chưa xác định | Chưa xác định |
| Ngày hóa đơn | [?] | Chưa xác định | Chưa xác định |
| Số tiền chiết khấu | [?] | Chưa xác định | Chưa xác định |
| Số tiền chưa thuế | [?] | Chưa xác định | Chưa xác định |
| Số tiền thuế | [?] | Chưa xác định | Chưa xác định |
| Số tiền tổng cộng | [?] | Chưa xác định | Chưa xác định |
| Số lượng | [?] | Chưa xác định | Chưa xác định |
| Đơn giá | [?] | Chưa xác định | Chưa xác định |
| Mã sản phẩm | [?] | Chưa xác định | Chưa xác định |
| Tên hàng hóa / Dịch vụ | [?] | Chưa xác định | Chưa xác định |
| Đơn vị tính | [?] | Chưa xác định | Chưa xác định |
| Tỷ lệ thuế | [?] | Chưa xác định | Chưa xác định |
| Số tiền phụ phí | [?] | Chưa xác định | Chưa xác định |
| Số tiền tổng phụ phí | [?] | Chưa xác định | Chưa xác định |
| Số dòng | [?] | Chưa xác định | Chưa xác định |
| Tên dòng | [?] | Chưa xác định | Chưa xác định |
| Số hiệu pháp lý | [?] | Chưa xác định | Chưa xác định |
| Nhãn cảnh báo | [?] | Chưa xác định | Chưa xác định |
| Tên loại hóa đơn | [?] | Chưa xác định | Chưa xác định |
| Tham chiếu gốc | [?] | Chưa xác định | Chưa xác định |
| Nhãn kiểm tra | [?] | Chưa xác định | Chưa xác định |
| Số tiền kiểm tra | [?] | Chưa xác định | Chưa xác định |
| Tên chi phí | [?] | Chưa xác định | Chưa xác định |
| Số lượng chi phí ẩn | [?] | Chưa xác định | Chưa xác định |
| Nhãn tờ trình | [?] | Chưa xác định | Chưa xác định |
| Số lượng tờ trình ẩn | [?] | Chưa xác định | Chưa xác định |
| Nhãn đã đặt bút | [?] | Chưa xác định | Chưa xác định |
| Số tiền đã đặt bút | [?] | Chưa xác định | Chưa xác định |
| Nhãn kiểm tra | [?] | Chưa xác định | Chưa xác định |
| Chỉ số dòng | [?] | Chưa xác định | Chưa xác định |
| Tên dòng | [?] | Chưa xác định | Chưa xác định |
| Mã sản phẩm | [?] | Chưa xác định | Chưa xác định |
| Tên hàng hóa / Dịch vụ | [?] | Chưa xác định | Chưa xác định |
| Đơn vị tính | [?] | Chưa xác định | Chưa xác định |
| Số lượng | [?] | Chưa xác định | Chưa xác định |
| Đơn giá | [?] | Chưa xác định | Chưa xác định |
| Nhãn thuế | [?] | Chưa xác định | Chưa xác định |
| Số tiền phụ phí | [?] | Chưa xác định | Chưa xác định |
| Số lượng tổng | [?] | Chưa xác định | Chưa xác định |
| Số tiền tổng | [?] | Chưa xác định | Chưa xác định |

### 4.1 Tổ hợp bộ lọc dễ nhầm
*   Bản chất hóa đơn và Trạng thái đối soát: Chưa xác định [?] hệ quả lên số liệu và cách tránh.
*   Ngày hóa đơn và Số tiền chiết khấu: Chưa xác định [?] hệ quả lên số liệu và cách tránh.
*   Số tiền chưa thuế và Số tiền thuế: Chưa xác định [?] hệ quả lên số liệu và cách tránh.

## 5. Dữ liệu nào được đưa vào
Dữ liệu được đưa vào báo cáo Đối soát hóa đơn đầu vào bao gồm:

*   Dữ liệu được lấy từ các chứng từ hóa đơn điện tử đầu vào (Vendor Inbound Bills).
*   Các dòng dữ liệu được chọn dựa trên trạng thái phê duyệt hoặc xác nhận của hóa đơn (OCR status).
*   Dữ liệu được lọc theo loại hóa đơn (Invoice Nature) hỗ trợ bao gồm: bình thường (normal), điều chỉnh (adjusted) và bổ sung (adjustment).
*   Dữ liệu được lọc theo khoảng ngày và công ty quản lý.
*   Các dòng dữ liệu bị loại bỏ nếu đã được nhập thành hóa đơn (đã có `move_id`), nếu đã được ghi nhận vào các khoản chi phí (có `expense_ids`), hoặc nếu loại hóa đơn không nằm trong danh sách hỗ trợ.
*   Đối với loại hóa đơn bổ sung (adjustment), hệ thống yêu cầu phải tìm thấy và đối chiếu với hóa đơn gốc đã được ghi sổ (posted).

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Đối soát hóa đơn đầu vào hiển thị danh sách các hóa đơn từ nhà cung cấp cần đối soát. Báo cáo được chia thành các khối thông tin chính bao gồm:

*   Thông tin định danh: Số hóa đơn, trạng thái đối soát, tên nhà cung cấp và mã số thuế.
*   Thông tin thời gian và chiết khấu: Ngày hóa đơn và số tiền chiết khấu.
*   Thông tin số lượng và đơn giá: Số lượng, đơn giá, thuế suất và tổng tiền chưa thuế.
*   Thông tin tổng cộng: Tổng tiền thuế và tổng tiền thanh toán.

Các dòng dữ liệu được sắp xếp theo thứ tự mặc định của hệ thống [?]. Dòng tổng nằm ở cuối mỗi nhóm dữ liệu hoặc cuối báo cáo tùy thuộc vào cấu hình hiển thị.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| No. | No. | - | Số thứ tự của dòng trong báo cáo. | Tính dựa trên chỉ số dòng trong danh sách. | Số thứ tự dòng (line_index + 1) | [Code] |
| Product Code | Product Code | - | Mã sản phẩm của dòng hàng. | Lấy từ trường mã sản phẩm. | Mã sản phẩm (line.product_code) | [Code] |
| Goods / Service Name | Goods / Service Name | - | Tên hàng hóa hoặc dịch vụ. | Lấy từ trường tên hàng hóa. | Tên hàng hóa (line.name) | [Code] |
| UoM | UoM | - | Đơn vị tính của dòng hàng. | Lấy từ trường đơn vị tính. | Đơn vị tính (line.product_uom_name) | [Code] |
| Quantity | Quantity | - | Số lượng của dòng hàng. | Tính dựa trên hàm lấy số lượng. | Số lượng (qty(line.quantity)) | [Code] |
| Unit Price | Unit Price | - | Đơn giá của mặt hàng. | Lấy từ trường price_unit của dòng sản phẩm. | Đơn giá (line.price_unit) | [Code+View] |
| Tax Rate | Tax Rate | - | Thuế suất. | Lấy từ trường tax_rate của dòng sản phẩm. | Thuế suất (taxLabel(line)) | [Code+View] |
| Subtotal | Subtotal | - | Thành tiền chưa thuế. | Lấy từ trường price_subtotal của dòng sản phẩm. | Thành tiền (amount(line.price_subtotal, selected)) | [Code+View] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| No. | Product Code | Goods / Service Name | UoM | Quantity | Unit Price | Tax Rate | Subtotal |
|---|---|---|---|---|---|---|---|
| 1 | SP001 | Laptop Dell | Cái | 10 | 10,000,000 | 10% | 100,000,000 |
| 2 | SP002 | Chuột máy tính | Cái | 5 | 500,000 | 10% | 2,500,000 |
| 3 | SP003 | Bàn phím | Cái | 2 | 1,000,000 | 10% | 2,000,000 |

Phép tính kiểm tra:
10,000,000 (Đơn giá) * 10 (Số lượng) = 100,000,000 (Thành tiền chưa thuế)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Nhà cung cấp → Đối soát hóa đơn đầu vào | Quản trị viên thanh toán |
| Mua hàng → Control → Đối soát hóa đơn đầu vào | Hiển thị đầy đủ tính năng kế toán |

## 12. Hỏi đáp
#### Cột No. lấy từ đâu?
Tính dựa trên chỉ số dòng trong danh sách. Nguồn: Số thứ tự dòng. Xem mục 7.

#### Cột Product Code lấy từ đâu?
Lấy từ trường mã sản phẩm. Nguồn: Mã sản phẩm. Xem mục 7.

#### Cột Goods / Service Name lấy từ đâu?
Lấy từ trường tên hàng hóa. Nguồn: Tên hàng hóa. Xem mục 7.

#### Cột UoM lấy từ đâu?
Lấy từ trường đơn vị tính. Nguồn: Đơn vị tính. Xem mục 7.

#### Cột Quantity lấy từ đâu?
Tính dựa trên hàm lấy số lượng. Nguồn: Số lượng). Xem mục 7.

#### Vì sao số tiền chưa thuế và số tiền thuế khác nhau?
Hệ quả lên số liệu và cách tránh chưa xác định [?].

#### Vì sao báo cáo thiếu dòng?
Bản chất hóa đơn và trạng thái đối soát chưa xác định [?].

#### Vì sao số tiền chiết khấu khác với số tiền tổng cộng?
Hệ quả lên số liệu và cách tránh chưa xác định [?].

#### Vì sao báo cáo thiếu dòng?
Không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
