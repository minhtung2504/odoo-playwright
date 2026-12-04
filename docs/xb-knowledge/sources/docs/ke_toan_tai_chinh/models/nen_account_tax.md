---
title: Thuế
linh_vuc: Kế toán & Tài chính
loai: chung_tu
model: account.tax
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# Thuế

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ Thuế
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): không có
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Kích hoạt tự động khi tạo mới
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Thuế: Tại sao hệ thống báo lỗi "Nested group of taxes are not allowed."?
Cách hỏi khác: Lỗi nhóm thuế lồng nhau; không cho phép nhóm thuế lồng nhau
Hệ thống báo lỗi khi lưu thay đổi Thuế phụ hoặc Loại thuế. Cách xử lý chưa xác định [?].
Xem mục Quy tắc chặn.

#### Thuế: Làm thế nào để xóa một chứng từ Thuế?
Cách hỏi khác: Cách xóa chứng từ thuế; xóa chứng từ thuế
Hệ thống cho phép xóa chứng từ Thuế khi không có các bút toán nhật ký liên kết. Việc xóa được thực hiện thông qua phương thức chuẩn của hệ thống và các tùy chỉnh bổ sung để xóa bộ nhớ đệm.
Xem mục Sửa và xóa theo trạng thái.

#### Thuế: Khi nhấn nút tạo mới, hệ thống tự động thực hiện những gì?
Cách hỏi khác: Nút tạo mới làm gì; chức năng nút tạo mới
Hệ thống thực hiện chuẩn hóa các giá trị nhập vào và thực thi tạo mới bản ghi. Cụ thể, nếu có trường Dòng phân bổ và đồng thời có trường Dòng phân bổ hóa đơn hoặc Dòng phân bổ hoàn tiền, hệ thống sẽ xóa trường Dòng phân bổ. Với mỗi loại chứng từ là invoice hoặc refund, hệ thống kiểm tra trường có tên [loại chứng từ]_repartition_line_ids, nếu tồn tại, hệ thống sẽ đưa dữ liệu vào trường Dòng phân bổ và gán loại chứng từ tương ứng, sau đó xóa dữ liệu ở trường gốc.
Xem mục Nút bấm và chức năng.

#### Thuế: Tại sao hệ thống báo lỗi "The tax group must have the same country_id as the tax using it."?
Cách hỏi khác: Lỗi quốc gia nhóm thuế; lỗi quốc gia nhóm thuế
Hệ thống báo lỗi khi lưu thay đổi Nhóm thuế. Cách xử lý chưa xác định [?].
Xem mục Quy tắc chặn.

#### Thuế: Các trường nào tự động điền khi tạo mới chứng từ?
Cách hỏi khác: Các trường mặc định khi tạo mới; Trường nào tự điền khi tạo mới
Hệ thống tự điền các giá trị sau: Loại thuế mặc định là sale, Cách tính thuế mặc định là Phần trăm giá, Đang hoạt động mặc định là True, Số thứ tự mặc định là 1, Số tiền mặc định là 0.0, Bao gồm trong giá mặc định là False, Ảnh hưởng cơ sở tính thuế kế tiếp mặc định là False, Cơ sở bị ảnh hưởng bởi các loại thuế trước đó mặc định là True và Miễn thuế mặc định là Dựa trên hoá đơn. Xem mục Giá trị tự động điền.

#### Thuế: Khi chọn hoặc đổi các trường trên form thì hệ thống tự điền gì?
Cách hỏi khác: Đổi trường nào thì tự điền gì; Hệ thống tự điền gì khi đổi trường
Khi đổi Bao gồm trong giá, hệ thống điền Ảnh hưởng cơ sở tính thuế kế tiếp. Khi đổi Số tiền, hệ thống điền Nhãn thuế trên hóa đơn. Khi đổi Cách tính thuế, hệ thống điền Nhãn thuế trên hóa đơn và Thuế phụ. Xem mục Giá trị tự động điền.

#### Thuế: Ai có quyền quản lý và xem dữ liệu chứng từ Thuế?
Cách hỏi khác: Ai được quyền xem và sửa thuế; Phân quyền cho chứng từ Thuế
Vai trò Quản lý kế toán có quyền đọc, ghi, tạo và xóa dữ liệu. Các vai trò Nhân viên bán hàng, Nhân viên mua hàng, Quản lý mua hàng và Chỉ đọc kế toán có quyền đọc dữ liệu. Xem mục Phân quyền.

#### Thuế: Hệ thống kiểm tra gì khi thêm mới chứng từ Thuế?
Cách hỏi khác: Kiểm tra khi thêm thuế; Lỗi khi thêm chứng từ Thuế
Hệ thống kiểm tra và thông báo nếu phát hiện lỗi đệ quy cho thuế, Phạm vi ứng dụng của các thuế trong một nhóm phải trùng với nhóm hoặc để trống, và Nhóm thuế lồng nhau. Xem mục Sửa và xóa theo trạng thái.

## Cấu hình trước khi dùng

Mở menu theo đường dẫn: Invoicing ‣ Configuration ‣ Accounting ‣ Taxes.

Các danh mục cần khai báo trước bao gồm:
* Công ty
* Nhóm thuế
* Quốc gia
* Sản phẩm thuế nhập khẩu

Các trường bắt buộc phải nhập khi tạo chứng từ:
* Tên thuế
* Loại thuế
* Cách tính thuế
* Công ty
* Số thứ tự
* Số tiền
* Nhóm thuế
* Quốc gia

Các trường chọn từ danh mục:
* Công ty
* Nhóm thuế
* Tài khoản chuyển thuế cơ sở dòng tiền
* Quốc gia
* Sản phẩm thuế nhập khẩu

Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ Thuế không có trường trạng thái.

Các bước chính của chức năng:
- [?] chưa xác định.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
1. Chọn menu Thuế.
2. Nhấn nút tạo mới.
3. Nhập các thông tin bắt buộc:
   - Tên thuế
   - Loại thuế
   - Cách tính thuế
   - Công ty
   - Số thứ tự
   - Số tiền
   - Nhóm thuế
   - Quốc gia
4. Nhấn nút lưu.
Kết quả: Hệ thống tạo mới chứng từ Thuế với các thông tin đã nhập.

## Kịch bản minh họa

Người dùng thực hiện tạo mới chứng từ Thuế với các thông tin đầu vào. Hệ thống tự động thực hiện chuẩn hóa dữ liệu dựa trên loại chứng từ và các trường phân bổ.

Các bước thực hiện:
1. Người dùng nhập liệu vào chứng từ.
2. Hệ thống kiểm tra các trường phân bổ:
   - Nếu chứng từ có trường Dòng phân bổ và đồng thời có trường Dòng phân bổ hóa đơn hoặc Dòng phân bổ hoàn tiền, hệ thống xóa trường Dòng phân bổ.
   - Với loại chứng từ là hóa đơn hoặc hoàn tiền, nếu tồn tại dữ liệu tại trường phân bổ tương ứng của loại chứng từ đó, hệ thống chuyển dữ liệu vào trường Dòng phân bổ, gán loại chứng từ tương ứng và xóa dữ liệu tại trường gốc.
3. Hệ thống tạo mới bản ghi chứng từ.
4. Hệ thống xóa bộ nhớ đệm của registry.

Kết quả:
- Chứng từ được sinh ra ở trạng thái chưa xác định [?].
- Hệ thống ghi nhận bút toán Nợ/Có dựa trên các trường cấu hình.

Số liệu minh họa:
- Giả sử người dùng nhập dữ liệu cho một hóa đơn. Hệ thống sẽ thực hiện chuẩn hóa các trường phân bổ trước khi lưu trữ.

> **Lưu ý:** Chứng từ Thuế không có trường trạng thái.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (29 trường); 6 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tên thuế | Tax Name | Nhập tên của loại thuế. | Chuẩn Odoo |
| Cho phép tìm theo tên | Name Searchable | Dùng để tìm kiếm loại thuế theo tên. | Chuẩn Odoo |
| Loại thuế | Tax Type | Xác định vị trí và cách thức sử dụng loại thuế. | Chuẩn Odoo |
| Phạm vi thuế | Tax Scope | Xác định phạm vi áp dụng của loại thuế. | Chuẩn Odoo |
| Cách tính thuế | Tax Computation | Chọn cách tính toán số tiền thuế. | Chuẩn Odoo |
| Đang hoạt động | Active | Bật hoặc tắt trạng thái hoạt động của loại thuế. | Chuẩn Odoo |
| Công ty | Company | - | Chuẩn Odoo |
| Thuế phụ | Children Taxes | Chọn các loại thuế phụ liên quan. | Chuẩn Odoo |
| Số thứ tự | Sequence | Xác định thứ tự áp dụng các loại thuế. | Chuẩn Odoo |
| Số tiền | Amount | Nhập số tiền thuế cố định. | Chuẩn Odoo |
| Diễn giải | Description | Nhập mô tả chi tiết về loại thuế. | Chuẩn Odoo |
| Nhãn thuế trên hóa đơn | Label on Invoices | Nhập nhãn hiển thị trên hóa đơn. | Chuẩn Odoo |
| Bao gồm trong giá | Included in Price | Xác định giá sản phẩm đã bao gồm thuế. | Chuẩn Odoo |
| Ảnh hưởng cơ sở tính thuế kế tiếp | Affect Base of Subsequent Taxes | Xác định ảnh hưởng đến cơ sở tính thuế kế tiếp. | Chuẩn Odoo |
| Cơ sở bị ảnh hưởng bởi các loại thuế trước đó | Base Affected by Previous Taxes | Xác định cơ sở bị ảnh hưởng bởi các loại thuế trước. | Chuẩn Odoo |
| Bao gồm trong giá vốn phân tích | Include in Analytic Cost | Gán số tiền thuế vào tài khoản phân tích. | Chuẩn Odoo |
| Nhóm thuế | Tax Group | Chọn nhóm thuế liên quan. | Chuẩn Odoo |
| Ẩn tuỳ chọn sử dụng cơ sở dòng tiền | Hide Use Cash Basis Option | Ẩn tùy chọn sử dụng cơ sở dòng tiền. | Chuẩn Odoo |
| Miễn thuế | Tax Exigibility | Xác định thời điểm phát sinh nghĩa vụ thuế. | Chuẩn Odoo |
| Tài khoản chuyển thuế cơ sở dòng tiền | Cash Basis Transition Account | Chọn tài khoản chuyển đổi cho thuế cơ sở dòng tiền. | Chuẩn Odoo |
| Phân bổ cho hóa đơn | Distribution for Invoices | Xác định cách phân bổ cho hóa đơn. | Chuẩn Odoo |
| Phân bổ cho hóa đơn hoàn tiền | Distribution for Refund Invoices | Xác định cách phân bổ cho hóa đơn hoàn tiền. | Chuẩn Odoo |
| Quốc gia | Country | Chọn quốc gia áp dụng loại thuế. | Chuẩn Odoo |
| Mã quốc gia | Country Code | Nhập mã quốc gia. | Chuẩn Odoo |
| Thuế đã sử dụng | Tax used | Xác định loại thuế đã từng được sử dụng. | Chuẩn Odoo |
| Là thuế VAT | Is VAT | Xác định loại thuế có phải là thuế VAT. | Tùy chỉnh Xboss |
| Sản phẩm thuế nhập khẩu | Import Tax Cost Product | Chọn sản phẩm dùng để tính thuế nhập khẩu. | Tùy chỉnh Xboss |
| Is Tax Exemption | Is Tax Exemption | Xác định loại thuế có thuộc diện miễn thuế. | Tùy chỉnh Xboss |
| Is Non Taxable | Is Non Taxable | Xác định loại thuế có thuộc diện không chịu thuế. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tên thuế | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Cho phép tìm theo tên | Người dùng nhập | - | - | Luôn sửa được |
| Loại thuế | Người dùng nhập | mặc định sale | Luôn bắt buộc | Luôn sửa được |
| Phạm vi thuế | Người dùng nhập | - | - | Luôn sửa được |
| Cách tính thuế | Người dùng nhập | mặc định Phần trăm giá | Luôn bắt buộc | Luôn sửa được |
| Đang hoạt động | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Công ty | Hệ thống điền | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Không sửa tay |
| Thuế phụ | Người dùng nhập | điền khi đổi Cách tính thuế | - | Luôn sửa được |
| Số thứ tự | Người dùng nhập | mặc định 1 | Luôn bắt buộc | Luôn sửa được |
| Số tiền | Người dùng nhập | mặc định 0.0 | Luôn bắt buộc | Luôn sửa được |
| Diễn giải | Người dùng nhập | - | - | Luôn sửa được |
| Nhãn thuế trên hóa đơn | Người dùng nhập | điền khi đổi Số tiền; điền khi đổi Cách tính thuế | - | Luôn sửa được |
| Bao gồm trong giá | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Ảnh hưởng cơ sở tính thuế kế tiếp | Người dùng nhập | mặc định False; điền khi đổi Bao gồm trong giá | - | Luôn sửa được |
| Cơ sở bị ảnh hưởng bởi các loại thuế trước đó | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Bao gồm trong giá vốn phân tích | Người dùng nhập | - | - | Luôn sửa được |
| Nhóm thuế | Tự tính | tự tính từ Công ty, Quốc gia (có lưu) | Luôn bắt buộc | Luôn sửa được |
| Ẩn tuỳ chọn sử dụng cơ sở dòng tiền | Tự lấy | lấy từ Công ty | - | Không sửa tay (tự tính hoặc tự lấy) |
| Miễn thuế | Người dùng nhập | mặc định Dựa trên hoá đơn | - | Luôn sửa được |
| Tài khoản chuyển thuế cơ sở dòng tiền | Người dùng nhập | - | Khi Miễn thuế là Dựa trên thanh toán | Luôn sửa được |
| Phân bổ cho hóa đơn | Tự tính | tự tính từ Công ty (có lưu) | - | Luôn sửa được |
| Phân bổ cho hóa đơn hoàn tiền | Tự tính | tự tính từ Công ty (có lưu) | - | Luôn sửa được |
| Quốc gia | Tự tính | tự tính từ Công ty (có lưu) | Luôn bắt buộc | Luôn sửa được |
| Mã quốc gia | Tự lấy | lấy từ Quốc gia | - | Không sửa tay (tự tính hoặc tự lấy) |
| Thuế đã sử dụng | Tự tính | tự tính từ Dòng bút toán kế toán, Account Reconcile Model Line Ids, Hr Expense Ids, Dòng đơn mua hàng | - | Luôn sửa được |
| Là thuế VAT | Tự lấy | lấy từ Nhóm thuế | - | Luôn sửa được |
| Sản phẩm thuế nhập khẩu | Tự tính | tự tính từ Loại thuế | - | Luôn sửa được |
| Is Tax Exemption | Tự lấy | lấy từ Nhóm thuế | - | Không sửa tay (tự tính hoặc tự lấy) |
| Is Non Taxable | Tự lấy | lấy từ Nhóm thuế | - | Không sửa tay (tự tính hoặc tự lấy) |

### Trường lựa chọn

Giá trị của Phạm vi thuế:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Dịch vụ | Cung cấp dịch vụ |
| Hàng hóa | Cung cấp hàng hóa |

Giá trị của Cách tính thuế:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Nhóm thuế | - |
| Cố định | - |
| Phần trăm giá | - |
| Phần trăm giá đã bao gồm thuế | - |

Giá trị của Miễn thuế:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Dựa trên hoá đơn | - |
| Dựa trên thanh toán | - |

## Giá trị tự động điền

Lúc tạo mới:
- Loại thuế: mặc định sale
- Cách tính thuế: mặc định Phần trăm giá
- Đang hoạt động: mặc định True
- Công ty: mặc định tính lúc tạo mới [Code]
- Số thứ tự: mặc định 1
- Số tiền: mặc định 0.0
- Bao gồm trong giá: mặc định False
- Ảnh hưởng cơ sở tính thuế kế tiếp: mặc định False; điền khi đổi Bao gồm trong giá
- Cơ sở bị ảnh hưởng bởi các loại thuế trước đó: mặc định True
- Miễn thuế: mặc định Dựa trên hoá đơn

Khi chọn hoặc đổi trường trên form:
- Khi đổi Bao gồm trong giá: hệ thống điền Ảnh hưởng cơ sở tính thuế kế tiếp
- Khi đổi Số tiền: hệ thống điền Nhãn thuế trên hóa đơn
- Khi đổi Cách tính thuế: hệ thống điền Nhãn thuế trên hóa đơn, Thuế phụ

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Nhóm thuế, Phân bổ cho hóa đơn, Phân bổ cho hóa đơn hoàn tiền, Quốc gia

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|

- Kích hoạt: tự động khi tạo mới
- Ai được chạy: không có
- Điều kiện trước: không có
- Các bước xử lý:
  1. Hệ thống thực hiện chuẩn hóa các giá trị nhập vào:
     - Nếu có trường **Dòng phân bổ** và đồng thời có trường **Dòng phân bổ hóa đơn** hoặc **Dòng phân bổ hoàn tiền**, hệ thống sẽ xóa trường **Dòng phân bổ**.
     - Với mỗi loại chứng từ là `invoice` hoặc `refund`, hệ thống kiểm tra trường có tên `[loại chứng từ]_repartition_line_ids`. Nếu tồn tại, hệ thống sẽ đưa dữ liệu vào trường **Dòng phân bổ** và gán loại chứng từ tương ứng, sau đó xóa dữ liệu ở trường gốc.
  2. Hệ thống thực thi tạo mới bản ghi.
  3. Hệ thống xóa bộ nhớ đệm của registry.
- Dữ liệu tự lấy: không có
- Kết quả: sinh chứng từ ở trạng thái chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Công ty, Tên thuế, Loại thuế, Phạm vi thuế | "Tax names must be unique!" | [?] |
| Lưu thay đổi Nhóm thuế | "The tax group must have the same country_id as the tax using it." | [?] |
| Lưu thay đổi Phân bổ cho hóa đơn, Phân bổ cho hóa đơn hoàn tiền, Phân bổ | "Invoice and credit note distribution should have the same number of lines." | [?] |
| Lưu thay đổi Phân bổ cho hóa đơn, Phân bổ cho hóa đơn hoàn tiền, Phân bổ | "Invoice and credit note repartition should have at least one tax repartition line." | [?] |
| Lưu thay đổi Phân bổ cho hóa đơn, Phân bổ cho hóa đơn hoàn tiền, Phân bổ | "Invoice and credit note distribution should match (same percentages, in the same order)." | [?] |
| Lưu thay đổi Thuế phụ, Loại thuế | "Recursion found for tax %r." | [?] |
| Lưu thay đổi Thuế phụ, Loại thuế | "The application scope of taxes in a group must be either the same as the group or left empty." | [?] |
| Lưu thay đổi Thuế phụ, Loại thuế | "Nested group of taxes are not allowed." | [?] |
| Lưu thay đổi Công ty | "You can't change the company of your tax since there are some journal items linked to it." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái |
| :--- | :--- |
| Công ty | Không sửa tay |
| Ẩn tuỳ chọn sử dụng cơ sở dòng tiền | Không sửa tay (tự tính hoặc tự lấy) |
| Mã quốc gia | Không sửa tay (tự tính hoặc tự lấy) |
| Is Tax Exemption | Không sửa tay (tự tính hoặc tự lấy) |
| Is Non Taxable | Không sửa tay (tự tính hoặc tự lấy) |

Thêm và xóa chứng từ

Chứng từ Thuế được thêm khi chưa có sự tồn tại của các nhóm thuế lồng nhau hoặc các lỗi về phạm vi ứng dụng của nhóm thuế. Hệ thống kiểm tra và thông báo nếu phát hiện:
- Lỗi đệ quy cho thuế.
- Phạm vi ứng dụng của các thuế trong một nhóm phải trùng với nhóm hoặc để trống.
- Nhóm thuế lồng nhau.

Chứng từ Thuế không được thay đổi Công ty khi đã có các bút toán nhật ký liên kết với nó.

Xóa chứng từ

Hệ thống cho phép xóa chứng từ Thuế khi không có các bút toán nhật ký liên kết. Việc xóa được thực hiện thông qua phương thức chuẩn của hệ thống và các tùy chỉnh bổ sung để xóa bộ nhớ đệm.

> **Lưu ý:** Việc thay đổi Công ty của thuế bị hạn chế khi có dữ liệu liên quan.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Không có phát sinh sang phân hệ khác trong dữ kiện.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| user | có | - | - | - |
| Show Accounting Features - Readonly | có | - | - | - |
| Billing | có | - | - | - |
| Billing Administrator | có | có | có | có |
| purchase user | có | - | - | - |
| purchase manager | có | - | - | - |
| User: Own Documents Only | có | - | - | - |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn do quy tắc lọc áp dụng cho mọi người. Quyền truy cập mẫu dữ liệu được gộp từ các nhóm quyền; các quy tắc toàn cục phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần một quy tắc thỏa mãn. Model có trường công ty và có quy tắc lọc theo công ty. Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm quyền của người dùng. Hệ thống có các chức năng chạy quyền hệ thống để vượt phân quyền khi cần thiết. Vai trò Quản lý kế toán có quyền đọc, ghi, tạo và xóa dữ liệu [Code]. Vai trò Nhân viên bán hàng có quyền đọc dữ liệu [Code]. Vai trò Nhân viên mua hàng có quyền đọc dữ liệu [Code]. Vai trò Quản lý mua hàng có quyền đọc dữ liệu [Code]. Vai trò Chỉ đọc kế toán có quyền đọc dữ liệu [Code].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Phân bổ cho hóa đơn | Danh sách dòng con của chứng từ | Chi tiết phân bổ thuế |
| Phân bổ cho hóa đơn hoàn tiền | Danh sách dòng con của chứng từ | Chi tiết phân bổ thuế |
| Phân bổ | Danh sách dòng con của chứng từ | Chi tiết phân bổ thuế |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-071 | Trường Miễn thuế không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_tax.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các logic xử lý nội bộ. |
| HT-KT-072 | Trường Không thể tính thuế không xuất hiện trên giao diện người dùng. | - | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_tax.md#trường) | Giữ nguyên vì trường này chỉ dùng cho mục đích nội bộ hoặc tính toán ngầm. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/account_tax.md](../../_tech/ke_toan_tai_chinh/account_tax.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
