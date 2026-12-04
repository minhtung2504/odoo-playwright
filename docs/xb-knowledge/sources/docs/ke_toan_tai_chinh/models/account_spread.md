---
title: Phân bổ tài khoản
linh_vuc: Kế toán – Tài chính – Phân bổ chi phí/doanh thu
loai: chung_tu
model: account.spread
do_tin_cay: Code+View
cap_nhat: 2026-11-26
---
# Phân bổ tài khoản

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-26 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): không có
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): không có
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Phân bổ tài khoản: Nút Undo spread có tác dụng gì?
Cách hỏi khác: Nút Undo spread làm gì; Cách hoàn tác phân bổ?
Nút này dùng để hoàn tác phân bổ khi không có Dòng phân bổ. Hệ thống sẽ xác định các dòng đã có bút toán liên quan, xóa bỏ các bút toán đó và xóa bỏ các dòng phân bổ đã có bút toán. Ví dụ số liệu minh họa: Phân bổ có 1 dòng đã tạo bút toán -> Nhấn Undo spread -> Dòng phân bổ bị xóa và bút toán liên quan bị xóa. Xem mục Undo spread.

#### Phân bổ tài khoản: Làm thế nào để tính toán lại các dòng chưa đăng ký?
Cách hỏi khác: Cách tính toán lại dòng chưa đăng ký; Nút Recalculate unposted lines dùng khi nào?
Nhấn nút Recalculate unposted lines khi không có Tài khoản nợ hoặc không hiển thị nút tính toán lại. Hệ thống sẽ kiểm tra các bản ghi có tổng số tiền và thực hiện tính toán bảng phân bổ cho các bản ghi thỏa mãn điều kiện. Xem mục Recalculate unposted lines.

#### Phân bổ tài khoản: Nút Unlink Invoice Line dùng để làm gì?
Cách hỏi khác: Cách gỡ bỏ dòng hóa đơn; Nút Unlink Invoice Line chức năng gì?
Nút này dùng để gỡ bỏ dòng hóa đơn khi không có Dòng hóa đơn. Hệ thống sẽ loại bỏ các bút toán đối chiếu từ các dòng hóa đơn liên quan, gửi thông báo về nhật ký hoạt động và xóa liên kết giữa dòng hóa đơn và bảng phân bổ. Xem mục Unlink Invoice Line.

#### Phân bổ tài khoản: Làm thế nào để tạo tất cả bút toán?
Cách hỏi khác: Cách tạo bút toán hàng loạt; Nút Create All Moves dùng khi nào?
Nhấn nút Create All Moves khi không hiển thị nút Create All Moves. Hệ thống sẽ duyệt qua các dòng trong danh sách dòng của Phân bổ tài khoản chưa có bút toán liên kết và tạo bút toán cho từng dòng đó. Xem mục Create All Moves.

#### Phân bổ tài khoản: Tại sao không thể lưu thay đổi Bút toán hoặc Invoice Type?
Cách hỏi khác: Lỗi không lưu được Bút toán; Tại sao báo lỗi Invoice Type?
Hệ thống báo lỗi "The Invoice Type does not correspond to the Invoice" khi bạn lưu thay đổi Bút toán hoặc Invoice Type. Cách xử lý chưa xác định [?]. Xem mục Quy tắc chặn.

#### Phân bổ tài khoản: Xóa dòng hóa đơn:
Cách hỏi khác: Gỡ bỏ dòng hóa đơn, Unlink Invoice Line
Xem mục Unlink Invoice Line.
Hệ thống loại bỏ các bút toán đối chiếu từ các dòng hóa đơn liên quan, gửi thông báo về nhật ký hoạt động và xóa liên kết giữa dòng hóa đơn và bảng phân bổ. Điều kiện trước là trạng thái của hóa đơn phải là Dự thảo.

#### Phân bổ tài khoản: Tạo tất cả bút toán:
Cách hỏi khác: Tạo bút toán hàng loạt, Create All Moves
Xem mục Create All Moves.
Hệ thống duyệt qua các dòng trong danh sách dòng của Phân bổ tài khoản chưa có bút toán liên kết và tạo bút toán cho từng dòng đó. Chưa đủ dữ liệu trong tài liệu.

#### Phân bổ tài khoản: Tính toán lại các dòng chưa đăng ký:
Cách hỏi khác: Recalculate unposted lines
Xem mục Recalculate unposted lines.
Hệ thống kiểm tra các bản ghi có tổng số tiền và thực hiện tính toán bảng phân bổ cho các bản ghi thỏa mãn điều kiện. Điều kiện trước là không có Tài khoản nợ hoặc không hiển thị Nút tính toán lại.

#### Phân bổ tài khoản: Tính toán lại toàn bộ phân bổ:
Cách hỏi khác: Recalculate entire spread
Xem mục Recalculate entire spread.
Hệ thống thực hiện tính toán lại bảng phân bổ. Điều kiện trước là không có Debit Account Id hoặc không Display Recompute Buttons.

#### Phân bổ tài khoản: Phân quyền xem và chỉnh sửa:
Cách hỏi khác: Ai được quyền sử dụng, Phân quyền cho người dùng
Xem mục Phân quyền.
Người dùng thuộc nhóm Quản lý báo cáo được quyền xem, tạo, sửa và xóa bản ghi. Người dùng thuộc nhóm Nhân viên báo cáo chỉ có quyền xem. Hệ thống ẩn các nút tính toán lại toàn bộ báo cáo, hoàn tác báo cáo, xóa dòng hóa đơn, tạo bút toán và xóa bút toán đối với những người dùng không thuộc nhóm Quản lý báo cáo.

#### Phân bổ tài khoản: Tự động điền thông tin:
Cách hỏi khác: Các trường tự động điền, Điền dữ liệu tự động
Xem mục Giá trị tự động điền.
Khi chọn hoặc đổi trường trên form, hệ thống tự điền các giá trị tương ứng. Ví dụ: khi đổi Mẫu phân bổ, hệ thống điền Số lần lặp lại, Loại kỳ, Tính theo ngày, Ngày bắt đầu, Debit Account Id, Invoice Type. Khi đổi Bút toán, hệ thống điền Số tiền ước tính.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập đường dẫn: Kế toán ‣ Cấu hình ‣ Thiết lập.

Các danh mục cần khai báo trước:
*   Mẫu phân bổ
*   Credit Account Id
*   Debit Account Id
*   Journal Id
*   Invoice line
*   Bút toán
*   Công ty
*   Currency Id

Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ không có trường trạng thái. Các bước chính của chức năng bao gồm:

1. Tính toán lại các dòng chưa đăng ký bằng nút Recalculate unposted lines.
2. Tính toán lại toàn bộ phân bổ bằng nút Recalculate entire spread.
3. Hoàn tác phân bổ bằng nút Undo spread.
4. Gỡ bỏ dòng hóa đơn bằng nút Unlink Invoice Line.
5. Xem các bút toán đã đăng ký qua nút Posted entries.
6. Tạo bút toán bằng nút Create Move.
7. Xem bút toán bằng nút View Move.
8. Xóa bút toán bằng nút Delete Move.
9. Tạo tất cả bút toán bằng nút Create All Moves.

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| - | - | **Recalculate unposted lines** | - | Không có Tài khoản nợ hoặc không Hiển thị nút tính toán lại |
| - | - | **Recalculate entire spread** | Billing Administrator | Không có Tài khoản nợ hoặc không Hiển thị nút tính toán lại |
| - | - | **Undo spread** | Billing Administrator | Không có Dòng phân bổ |
| - | - | **Unlink Invoice Line** | Billing Administrator | Không có Dòng hóa đơn |
| - | - | **Posted entries** | - | Luôn |
| - | - | **Create Move** | Billing Administrator | Theo điều kiện trên màn hình [?] |
| - | - | **View Move** | - | Theo điều kiện trên màn hình [?] |
| - | - | **Delete Move** | Billing Administrator | Theo điều kiện trên màn hình [?] |
| - | - | **Create All Moves** | - | Không Hiển thị Tạo tất cả bút toán |

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới
1. Chọn Công ty và Loại kỳ.
2. Nhập Tên, Số lần lặp lại và Loại.
3. Chọn Tài khoản tín dụng, Tài khoản nợ, Ngày bắt đầu và Nhật ký.
4. Chọn Đơn vị tiền tệ.
5. Nhấn Create Move để tạo bút toán.
Kết quả: Hệ thống tạo mới bút toán dựa trên các thông tin đã nhập.

### Tính toán lại
1. Nhấn Recalculate unposted lines khi không có Tài khoản nợ hoặc không hiển thị nút tính toán lại.
2. Nhấn Recalculate entire spread khi không có Tài khoản nợ hoặc không hiển thị nút tính toán lại.
Kết quả: Hệ thống cập nhật lại các dòng phân bổ.

### Đảo và điều chỉnh
1. Nhấn Undo spread khi không có Dòng phân bổ.
2. Nhấn Unlink Invoice Line khi không có Dòng hóa đơn.
Kết quả: Hệ thống hoàn tác hoặc hủy liên kết các dòng phân bổ/hóa đơn.

### Quản lý bút toán
1. Nhấn Create All Moves khi không hiển thị nút Create All Moves.
2. Nhấn View Move để xem chi tiết bút toán.
3. Nhấn Delete Move để xóa bút toán. Hệ thống sẽ hiển thị xác nhận xóa.
4. Nhấn Posted entries để xem các bút toán đã ghi sổ.
Kết quả: Hệ thống thực hiện các thao tác xem, tạo hoặc xóa bút toán theo điều kiện hiển thị trên màn hình.

## Kịch bản minh họa

Kịch bản này mô tả quy trình từ lúc hóa đơn ở trạng thái Dự thảo đến khi tạo bút toán cho các dòng phân bổ.

1. Người dùng tạo hóa đơn và các dòng hóa đơn liên quan trong trạng thái Dự thảo.
2. Người dùng chọn nút Recalculate unposted lines để hệ thống tính toán các dòng chưa đăng ký.
3. Người dùng chọn nút Recalculate entire spread để tính toán lại toàn bộ phân bổ.
4. Người dùng chọn nút Create All Moves để hệ thống duyệt qua các dòng trong danh sách dòng của Phân bổ tài khoản chưa có bút toán liên kết và tạo bút toán cho từng dòng đó.
5. Hệ thống cập nhật bút toán liên kết cho các dòng trong danh sách dòng.
6. Bút toán Nợ/Có được ghi nhận theo trường cấu hình.

Số liệu minh họa:
- Số lượng dòng hóa đơn: 1
- Số lượng dòng phân bổ: 1
- Số tiền phân bổ: 100.000
- Bút toán Nợ/Có: Ghi nhận theo trường cấu hình của dòng phân bổ.

### Kịch bản gỡ bỏ dòng hóa đơn và phân bổ lại

Kịch bản này mô tả việc loại bỏ một dòng hóa đơn khỏi bảng phân bổ khi hóa đơn vẫn đang ở trạng thái Dự thảo.

1. Người dùng kiểm tra hóa đơn đảm bảo đang ở trạng thái Dự thảo.
2. Người dùng chọn nút Unlink Invoice Line trên Phân bổ tài khoản.
3. Hệ thống loại bỏ các bút toán đối chiếu từ các dòng hóa đơn liên quan.
4. Hệ thống gửi thông báo về nhật ký hoạt động.
5. Hệ thống xóa liên kết giữa dòng hóa đơn và bảng phân bổ.
6. Các dòng hóa đơn bị xóa và không có chứng từ mới được sinh ra.

> **Quan trọng:** Hành động này không thể hoàn tác.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (33 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tên | Name | Tên của bản ghi. | Tùy chỉnh Xboss |
| Mẫu phân bổ | Spread Template | Chọn mẫu phân bổ để áp dụng cho bản ghi. | Tùy chỉnh Xboss |
| Invoice Type | Invoice Type | Chọn loại hóa đơn. | Tùy chỉnh Xboss |
| Spread Type | Spread Type | Chọn loại hình phân bổ. | Tùy chỉnh Xboss |
| Số lần lặp lại | Number of Repetitions | Số lần lặp lại của các dòng phân bổ. | Tùy chỉnh Xboss |
| Loại kỳ | Period Type | Chọn loại kỳ cho các bút toán. | Tùy chỉnh Xboss |
| Tính theo ngày | Calculate by days | Đánh dấu để tính toán dựa trên số ngày. | Tùy chỉnh Xboss |
| Use Invoice Line Account | Use Invoice Line Account | Chọn sử dụng tài khoản dòng hóa đơn. | Tùy chỉnh Xboss |
| Credit Account Id | Credit Account Id | Chọn tài khoản bên Có. | Tùy chỉnh Xboss |
| Debit Account Id | Debit Account Id | Chọn tài khoản bên Nợ. | Tùy chỉnh Xboss |
| Is Credit Account Deprecated | Is Credit Account Deprecated | Đánh dấu tài khoản bên Có đã lỗi thời. | Tùy chỉnh Xboss |
| Is Debit Account Deprecated | Is Debit Account Deprecated | Đánh dấu tài khoản bên Nợ đã lỗi thời. | Tùy chỉnh Xboss |
| Unspread Amount | Unspread Amount | Số tiền chưa phân bổ. | Tùy chỉnh Xboss |
| Unposted Amount | Unposted Amount | Số tiền chưa ghi sổ. | Tùy chỉnh Xboss |
| Posted Amount | Posted Amount | Số tiền đã ghi sổ. | Tùy chỉnh Xboss |
| Total Amount | Total Amount | Tổng số tiền của bản ghi. | Tùy chỉnh Xboss |
| All Posted | All Posted | Đánh dấu khi tất cả đã ghi sổ. | Tùy chỉnh Xboss |
| Dòng phân bổ | Spread Lines | Danh sách các dòng phân bổ. | Tùy chỉnh Xboss |
| Ngày bắt đầu | Start Date | Ngày bắt đầu phân bổ. | Tùy chỉnh Xboss |
| Journal Id | Journal Id | Chọn sổ nhật ký. | Tùy chỉnh Xboss |
| Suitable Journal Ids | Suitable Journal Ids | Danh sách các sổ nhật ký phù hợp. | Tùy chỉnh Xboss |
| Invoice Lines | Invoice Lines | Danh sách các dòng hóa đơn. | Tùy chỉnh Xboss |
| Invoice line | Invoice line | Chọn dòng hóa đơn. | Tùy chỉnh Xboss |
| Bút toán | Invoice Id | Chọn bút toán. | Tùy chỉnh Xboss |
| Số tiền ước tính | Estimated Amount | Số tiền ước tính. | Tùy chỉnh Xboss |
| Công ty | Company Id | Chọn công ty. | Tùy chỉnh Xboss |
| Currency Id | Currency Id | Chọn loại tiền tệ. | Tùy chỉnh Xboss |
| Tự động ghi sổ dòng phân bổ | Auto-post lines | - | Tùy chỉnh Xboss |
| Display Create All Moves | Display Create All Moves | Đánh dấu để hiển thị nút tạo tất cả bút toán. | Tùy chỉnh Xboss |
| Display Recompute Buttons | Display Recompute Buttons | Đánh dấu để hiển thị nút tính toán lại. | Tùy chỉnh Xboss |
| Display Button Auto-post lines | Display Button Auto-post lines | Đánh dấu để hiển thị nút tự động ghi sổ dòng. | Tùy chỉnh Xboss |
| Kích hoạt | Active | Đánh dấu để kích hoạt bản ghi. | Tùy chỉnh Xboss |
| Số dòng là số lần lập | Keep Number of Lines | Đánh dấu để giữ nguyên số dòng bằng với số lần lặp. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tên | Người dùng nhập | - | Luôn bắt buộc | Khóa khi luôn khóa trên một số màn hình |
| Mẫu phân bổ | Người dùng nhập | - | - | Luôn sửa được |
| Invoice Type | Người dùng nhập | điền khi đổi Mẫu phân bổ | Luôn bắt buộc | Khóa khi Invoice line |
| Spread Type | Tự tính | tự tính từ Invoice Type | Luôn bắt buộc | Luôn sửa được |
| Số lần lặp lại | Người dùng nhập | mặc định 12; điền khi đổi Mẫu phân bổ | Luôn bắt buộc | Luôn sửa được |
| Loại kỳ | Người dùng nhập | mặc định Tháng; điền khi đổi Mẫu phân bổ | Luôn bắt buộc | Luôn sửa được |
| Tính theo ngày | Người dùng nhập | mặc định False; điền khi đổi Mẫu phân bổ | - | Luôn sửa được |
| Use Invoice Line Account | Người dùng nhập | - | - | Luôn sửa được |
| Credit Account Id | Tự tính | tự tính từ Invoice Type, Công ty (có lưu) | Luôn bắt buộc | Khóa khi Invoice line |
| Debit Account Id | Tự tính | điền khi đổi Mẫu phân bổ; tự tính từ Invoice Type, Công ty (có lưu) | Luôn bắt buộc | Khóa khi Invoice line |
| Is Credit Account Deprecated | Tự tính | tự tính | - | Luôn sửa được |
| Is Debit Account Deprecated | Tự tính | tự tính | - | Luôn sửa được |
| Unspread Amount | Tự tính | tự tính từ Số tiền ước tính, Currency Id, Công ty | - | Luôn sửa được |
| Unposted Amount | Tự tính | tự tính từ Số tiền ước tính, Currency Id, Công ty | - | Luôn sửa được |
| Posted Amount | Tự tính | tự tính từ Số tiền ước tính, Currency Id, Công ty | - | Luôn sửa được |
| Total Amount | Tự tính | tự tính từ Số tiền ước tính, Currency Id, Công ty | - | Luôn sửa được |
| All Posted | Tự tính | tự tính từ Unposted Amount (có lưu) | - | Luôn sửa được |
| Dòng phân bổ | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Ngày bắt đầu | Người dùng nhập | mặc định tính lúc tạo mới [Code]; điền khi đổi Mẫu phân bổ | Luôn bắt buộc | Luôn sửa được |
| Journal Id | Tự tính | tự điền lúc tạo mới; tự tính từ Invoice Type, Công ty (có lưu) | Luôn bắt buộc | Luôn sửa được |
| Suitable Journal Ids | Tự tính | tự tính từ Công ty | - | Luôn sửa được |
| Invoice Lines | Người dùng nhập | - | - | Luôn sửa được |
| Invoice line | Tự tính | tự tính từ Invoice Lines (có lưu) | - | Khóa khi luôn khóa trên một số màn hình |
| Bút toán | Tự lấy | lấy từ Invoice line | - | Khóa khi luôn khóa trên một số màn hình |
| Số tiền ước tính | Người dùng nhập | điền khi đổi Bút toán | - | Khóa khi Invoice line |
| Công ty | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Luôn sửa được |
| Currency Id | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Luôn sửa được |
| Tự động ghi sổ dòng phân bổ | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Display Create All Moves | Tự tính | tự tính | - | Luôn sửa được |
| Display Recompute Buttons | Tự tính | tự tính | - | Luôn sửa được |
| Display Button Auto-post lines | Tự tính | tự tính | - | Luôn sửa được |
| Kích hoạt | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Số dòng là số lần lập | Tự tính | tự tính từ Mẫu phân bổ (có lưu) | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Invoice Type:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Hóa đơn khách hàng | Hóa đơn bán hàng |
| Hóa đơn nhà cung cấp | Hóa đơn mua hàng |
| Hoàn trả hóa đơn bán | Hần trả hóa đơn bán hàng |
| Vendor Credit Note | Hóa đơn giảm giá cho nhà cung cấp |

Giá trị của Spread Type:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Khách hàng | Phân bổ cho khách hàng |
| Nhà cung cấp | Phần bổ cho nhà cung cấp |

Giá trị của Loại kỳ:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Tháng | Kỳ tính toán tháng |
| Quý | Năm kỳ tính toán quý |
| Năm | Kỳ tính toán năm |

## Giá trị tự động điền

Lúc tạo mới:
- Số lần lặp lại: mặc định 12; điền khi đổi Mẫu phân bổ
- Loại kỳ: mặc định Tháng; điền khi đổi Mẫu phân bổ
- Tính theo ngày: mặc định False; điền khi đổi Mẫu phân bổ
- Ngày bắt đầu: mặc định tính lúc tạo mới [Code]; điền khi đổi Mẫu phân bổ
- Công ty: mặc định tính lúc tạo mới [Code]
- Currency Id: mặc định tính lúc tạo mới [Code]
- Tự động ghi sổ dòng phân bổ: mặc định False
- Kích hoạt: mặc định True
- Journal Id: tự điền lúc tạo mới; tự tính từ Invoice Type, Công ty (có lưu)

Khi chọn hoặc đổi trường trên form:
- Khi đổi Mẫu phân bổ: hệ thống điền Số lần lặp lại, Loại kỳ, Tính theo ngày, Ngày bắt đầu, Debit Account Id, Invoice Type
- Khi đổi Bút toán: hệ thống điền Số tiền ước tính

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Journal Id, Debit Account Id, Credit Account Id, All Posted, Invoice line, Số dòng là số lần lập

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Recalculate unposted lines | ẩn khi không Debit Account Id hoặc không Display Recompute Buttons | - | Tùy chỉnh Xboss | có |
| Recalculate entire spread | ẩn khi không Debit Account Id hoặc không Display Recompute Buttons | Billing Administrator | Tùy chỉnh Xboss | có |
| Undo spread | ẩn khi không Dòng phân bổ | Billing Administrator | Tùy chỉnh Xboss | có |
| Unlink Invoice Line | ẩn khi không Invoice line | Billing Administrator | Tùy chỉnh Xboss | có |
| Posted entries | luôn hiện | - | Tùy chỉnh Xboss | có |
| Create Move | ẩn khi theo điều kiện trên màn hình | Billing Administrator | - | có |
| View Move | ẩn khi theo điều kiện trên màn hình | - | - | có |
| Delete Move | ẩn khi theo điều kiện trên màn hình | Billing Administrator | - | có |
| Create All Moves | ẩn khi không Display Create All Moves | - | Tùy chỉnh Xboss | có |

- Kích hoạt: nút Unlink Invoice Line trên Phân bổ tài khoản
- Ai được chạy: Billing Administrator. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái của hóa đơn phải là Dự thảo. Nếu không hệ thống báo "Cannot unlink invoice lines if the invoice is validated"
- Các bước xử lý:
  1. Hệ thống loại bỏ các bút toán đối chiếu từ các dòng hóa đơn liên quan
  2. Hệ thống gửi thông báo về nhật ký hoạt động
  3. Hệ thống xóa liên kết giữa dòng hóa đơn và bảng phân bổ
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: các dòng hóa đơn bị xóa; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: ghi chatter
- Hoàn tác: không hoàn tác được

#### Posted entries
- Kích hoạt: nút Posted entries trên Phân bổ tài khoản
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống xác định danh sách các dòng bút toán từ các dòng phân bổ hiện có.
  2. Nếu ngữ cảnh yêu cầu chỉ hiển thị các bút toán đã đối chiếu, hệ thống lọc danh sách này.
  3. Hệ thống mở giao diện danh sách bút toán với bộ lọc bao gồm các bút toán đã xác định và dòng hóa đơn hiện tại.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: mở giao diện danh sách bút toán; chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Create All Moves
- Kích hoạt: nút Create All Moves trên Phân bổ tài khoản
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống duyệt qua các dòng trong danh sách dòng của Phân bổ tài khoản chưa có bút toán liên kết.
  2. Hệ thống tạo bút toán cho từng dòng đó.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: các dòng trong danh sách dòng được cập nhật bút toán liên kết; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Recalculate unposted lines
- Kích hoạt: nút Recalculate unposted lines trên Phân bổ tài khoản
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: không có Tài khoản nợ hoặc không hiển thị Nút tính toán lại
- Các bước xử lý:
  1. Hệ thống kiểm tra các bản ghi có tổng số tiền
  2. Hệ thống thực hiện tính toán bảng phân bổ cho các bản ghi thỏa mãn điều kiện
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]; chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Undo spread
- Kích hoạt: nút Undo spread trên Phân bổ tài khoản
- Ai được chạy: Billing Administrator. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: không Dòng phân bổ.
- Các bước xử lý:
  1. Hệ thống xác định các dòng đã có bút toán liên quan.
  2. Hệ thống xóa bỏ các bút toán đó.
  3. Hệ thống xóa bỏ các dòng phân bổ đã có bút toán.
- Dữ liệu tự lấy: -
- Kết quả: các dòng phân bổ có bút toán bị xóa; số tiền chưa phân bổ và số tiền chưa ghi sổ được cập nhật lại [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được
- Ví dụ (số liệu minh họa): Phân bổ có 1 dòng đã tạo bút toán -> Nhấn Undo spread -> Dòng phân bổ bị xóa và bút toán liên quan bị xóa.

#### Recalculate entire spread
- Kích hoạt: nút Recalculate entire spread trên Phân bổ tài khoản
- Ai được chạy: Billing Administrator. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: không có Debit Account Id hoặc không Display Recompute Buttons.
- Các bước xử lý:
  1. Hệ thống thực hiện tính toán lại bảng phân bổ.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]; chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Xóa
- Kích hoạt: tự động khi xóa
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Kiểm tra các bút toán liên quan đến việc phân bổ có đang ở trạng thái Đã ghi sổ hay không.
  2. Nếu có bút toán Đã ghi sổ, hệ thống báo lỗi "Cannot delete spread(s): there are posted Journal Entries." và dừng xử lý.
  3. Nếu không có bút toán Đã ghi sổ, hệ thống thực hiện xóa.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: xóa chứng từ; không có chứng từ nào được sinh ra; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Tạo mới
- Kích hoạt: tự động khi tạo mới
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống thực hiện tạo bản ghi
  2. Hệ thống tính toán ngày cắt phân bổ cho từng bản ghi phân bổ
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: sinh bản ghi ở trạng thái chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Bút toán, Invoice Type | "The Invoice Type does not correspond to the Invoice" | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái |
| :--- | :--- |
| Tên | Khóa khi luôn khóa trên một số màn hình [?] |
| Invoice Type | Khóa khi Invoice line |
| Credit Account Id | Khóa khi Invoice line |
| Debit Account Id | Khóa khi Invoice line |
| Dòng phân bổ | Khóa khi luôn khóa trên một số màn hình [?] |
| Invoice line | Khóa khi luôn khóa trên một số màn hình [?] |
| Bút toán | Khóa khi luôn khóa trên một số màn hình [?] |
| Số tiền ước tính | Khóa khi Invoice line |

Chi tiết điều kiện:
- Thêm: Chưa xác định [?].
- Xóa: Hệ thống không cho phép xóa chứng từ nếu các bút toán liên quan đã ở trạng thái Đã ghi sổ.

> **Lưu ý:** Hệ thống kiểm tra sự tương ứng giữa Loại hóa đơn và Hóa đơn khi thực hiện thay đổi.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Mức tin cậy: [?]

### Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Không có phát sinh sang phân hệ khác trong dữ kiện.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Billing Administrator | có | có | có | có |
| Billing | có | - | - | - |

Mức tin cậy: [Code]

Hệ thống áp dụng quyền truy cập dựa trên nhóm người dùng và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản lý báo cáo được quyền xem, tạo, sửa và xóa bản ghi. Người dùng thuộc nhóm Nhân viên báo cáo chỉ có quyền xem.

Quy tắc lọc bản ghi áp dụng cho mọi người dùng để đảm bảo dữ liệu đa công ty. Hệ thống lọc bản ghi dựa trên trường Công ty để chỉ hiển thị dữ liệu của công ty đang chọn.

Hệ thống ẩn các nút tính toán lại toàn bộ báo cáo, hoàn tác báo cáo, xóa dòng hóa đơn, tạo bút toán và xóa bút toán đối với những người dùng không thuộc nhóm Quản lý báo cáo.

Các chức năng chạy quyền hệ thống chưa xác định [?].

Vai trò của các nhóm được phân cấp như sau:
- Nhóm Quản lý báo cáo kế thừa quyền của nhóm Nhân viên báo cáo.
- Nhóm Nhân viên báo cáo kế thừa quyền của nhóm Người dùng cơ bản.

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Dòng phân bổ | Danh sách dòng con của chứng từ | - |
| Invoice Lines | Danh sách dòng con của chứng từ | Hạng mục bút toán |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-062 | Trường Loại phân bổ không xuất hiện trên bất kỳ giao diện người dùng nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_spread.md#trường) | Giữ nguyên. |
| HT-KT-063 | Trường Dòng hóa đơn không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_spread.md#trường) | Giữ nguyên. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/account_spread.md](../../_tech/ke_toan_tai_chinh/account_spread.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
