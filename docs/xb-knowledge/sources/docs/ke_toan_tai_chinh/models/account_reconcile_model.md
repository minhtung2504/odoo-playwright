---
title: Thiết lập sẵn để tạo bút toán trong quá trình khớp hóa đơn và thanh toán
linh_vuc: Kế toán & Tài chính
loai: chung_tu
model: account.reconcile.model
do_tin_cay: Code+View
cap_nhat: 2026-11-25
---
# Thiết lập sẵn để tạo bút toán trong quá trình khớp hóa đơn và thanh toán

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-25 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ được thiết lập sẵn để tạo bút toán trong quá trình khớp hóa đơn và thanh toán
- [Ai thao tác](#phân-quyền): chưa xác định [?]
- [Quy trình](#quy-trình): Chọn chứng từ cần khớp hóa đơn và thanh toán rồi nhấn nút Khớp hóa đơn và thanh toán
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Xem thống kê khớp hóa trên chứng từ
- [Chặn chính](#quy-tắc-chặn): A payment tolerance defined as a percentage should always be between 0 and 100
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Thiết lập sẵn để tạo bút toán trong quá trình khớp hóa đơn và thanh toán: Tại sao không lưu được thay đổi cho Hạn độ thanh toán nếu nhập tỷ lệ phần trăm ngoài khoảng 0 đến 100?
Cách hỏi khác: Tại sao báo lỗi khi nhập tỷ lệ phần trăm hạn độ thanh toán; Lỗi khi lưu Hạn độ thanh toán là gì
Hệ thống báo lỗi "A payment tolerance defined as a percentage should always be between 0 and 100". Lưu ý rằng dung sai định nghĩa theo tỷ lệ phần trăm phải nằm trong khoảng từ 0 đến 100.
Xem mục Quy tắc chặn.

#### Thiết lập sẵn để tạo bút toán trong quá trình khớp hóa đơn và thanh toán: Tại sao không lưu được thay đổi cho Hạn độ thanh toán nếu nhập số tiền bằng 0?
Cách hỏi khác: Tại sao báo lỗi khi nhập số tiền hạn độ thanh toán bằng 0; Lỗi khi nhập số tiền hạn độ thanh toán là gì
Hệ thống báo lỗi "A payment tolerance defined as an amount should always be higher than 0". Lưu ý rằng dung sai định nghĩa theo số tiền phải lớn hơn 0.
Xem mục Quy tắc chặn.

#### Thiết lập sẵn để tạo bút toán trong quá trình khớp hóa đơn và thanh toán: Tại sao không lưu được khi đặt tên mô hình khớp hóa trùng với tên đã tồn tại?
Cách hỏi khác: Tại sao báo lỗi khi đặt tên trùng; Lỗi khi lưu tên mô hình khớp hóa là gì
Hệ thống báo lỗi "A reconciliation model already bears this name." do ràng buộc cơ sở dữ liệu.
Xem mục Quy tắc chặn.

#### Thiết lập sẵn để tạo bút toán trong quá trình khớp hóa đơn và thanh toán: Các trường nào mặc định là True khi tạo mới chứng từ?
Cách hỏi khác: Những trường nào mặc định True khi tạo mới; Các trường mặc định True là gì
Các trường mặc định True gồm: Đang hoạt động, Khớp văn bản nhãn vị trí, Cùng tiền tệ, Hạn độ thanh toán và Phương thức đối soát (Tiêu chuẩn (Thủ công)).
Xem mục Giá trị tự động điền.

#### Thiết lập sẵn để tạo bút toán trong quá trình khớp hóa đơn và thanh toán: Hệ thống hiển thị gì khi nhấn nút Xem thống kê khớp hóa?
Cách hỏi khác: Nút Xem thống kê khớp hóa hiển thị gì; Bấm nút Xem thống kê khớp hóa thì thấy gì
Hệ thống truy vấn danh sách các bút toán liên quan đến mô hình khớp hóa hiện tại và hiển thị danh sách các bút toán này trong giao diện khớp hóa.
Xem mục Nút bấm và chức năng.

#### Thiết lập sẵn để tạo bút toán trong quá trình khớp hóa đơn và thanh toán: Các trường nào được tự động điền khi tạo mới chứng từ?
Cách hỏi khác: Những trường nào có giá trị mặc định khi tạo mới?; Các trường tự động điền là gì?
Các trường bao gồm: Đang hoạt động mặc định True, Số thứ tự mặc định 10, Công ty mặc định tính lúc tạo mới, Loại mặc định Nút để tạo bút toán đối ứng, Cần kiểm tra mặc định False, Thứ tự khớp mặc định Cũ nhất trước tiên, Khớp văn bản nhãn vị trí mặc định True, Khớp văn bản ghi chú vị trí mặc định False, Khớp văn bản tham chiếu vị trí mặc định False, Loại giao dịch mặc định Đã thanh toán/Đã nhận, Cùng tiền tệ mặc định True, Hạn độ thanh toán mặc định True, Loại hạn độ thanh toán mặc định theo phần trăm, Giới hạn tháng tìm kiếm mặc định 18, Dấu thập phân mặc định tính lúc tạo mới, Phương thức đối soát mặc định Tiêu chuẩn (Thủ công). Xem mục Giá trị tự động điền.

#### Thiết lập sẵn để tạo bút toán trong quá trình khớp hóa đơn và thanh toán: Ai có quyền thực hiện các thao tác trên hệ thống?
Cách hỏi khác: Phân quyền cho chức năng này như thế nào?; Ai được phép sử dụng?
Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn nhờ quy tắc lọc toàn cục áp dụng cho mọi người. Các nhóm người dùng được phân quyền cụ thể gồm: Nhóm chỉ xem được quyền đọc, Nhóm hóa đơn được quyền đọc và tạo, Nhóm người dùng được quyền đọc, ghi, tạo và xóa. Xem mục Phân quyền.

#### Thiết lập sẵn để tạo bút toán trong quá trình khớp hóa đơn và thanh toán: Hệ thống có kiểm tra điều kiện gì cho tham số dung sai thanh toán?
Cách hỏi khác: Quy định về dung sai thanh toán là gì?; Kiểm tra dung sai như thế nào?
Hệ thống kiểm tra tham số dung sai thanh toán. Dung sai định nghĩa theo tỷ lệ phần trăm phải nằm trong khoảng từ 0 đến 100. Dung sai định nghĩa theo số tiền phải lớn hơn 0. Xem mục Sửa và xóa theo trạng thái.

## Cấu hình trước khi dùng

Đường dẫn menu: không có.
Danh mục cần khai báo trước: Công ty.
Tham số cần bật: không có.
Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ không có trường trạng thái.

Các bước chính của chức năng:
1. Thiết lập sẵn để tạo bút toán trong quá trình khớp hóa đơn và thanh toán.
2. Thực hiện khớp hóa đơn và thanh toán thông qua nút Khớp hóa đơn.

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Khớp hóa đơn và thanh toán

1. Chọn chứng từ cần khớp hóa đơn và thanh toán.
2. Nhấn nút Khớp hóa đơn và thanh toán.
3. Hệ thống thực hiện thiết lập sẵn để tạo bút toán trong quá trình khớp hóa đơn và thanh toán.

Kết quả: Hệ thống tạo bút toán dựa trên thiết lập sẵn của chứng từ.

## Kịch bản minh họa

Người dùng thực hiện khớp hóa đơn và thanh toán thông qua nút Khớp hóa đơn. Hệ thống dựa trên Thiết lập sẵn để tạo bút toán trong quá trình khớp hóa đơn và thanh toán để xác định các bút toán cần tạo.

1. Người dùng chọn chứng từ và nhấn nút Khớp hóa đơn.
2. Hệ thống truy vấn danh sách các bút toán liên quan đến mô hình khớp hóa hiện tại.
3. Hệ thống hiển thị danh sách các bút toán này trong giao diện khớp hóa.
4. Người dùng thực hiện các bước khớp hóa dựa trên danh sách hiển thị.

Số liệu minh họa:
- Chứng từ mẫu: 100.000.000 VNĐ.
- Bút toán Nợ/Có: Hệ thống ghi nhận dựa trên các trường cấu hình trong Thiết lập sẵn để tạo bút toán trong quá trình khớp hóa đơn và thanh toán.

Trạng thái hệ thống:
- Chứng từ không có trường trạng thái.

Kết quả:
- Hệ thống hiển thị danh sách bút toán.
- Chứng từ được sinh ra sau khi thực hiện khớp hóa.

> **Lưu ý:** Ai được chạy và Điều kiện trước của chức năng này chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (37 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Đang hoạt động | Active | Kích hoạt hoặc vô hiệu hóa quy tắc. | Chuẩn Odoo |
| Tên | Name | Đặt tên cho quy tắc đối chiếu. | Chuẩn Odoo |
| Số thứ tự | Sequence | Xác định thứ tự ưu tiên của quy tắc. | Chuẩn Odoo |
| Công ty | Company | Chọn công ty áp dụng quy tắc. | Chuẩn Odoo |
| Loại | Type | - | Chuẩn Odoo |
| Tự động xác thực | Auto-validate | Tự động xác thực dòng lệnh dựa trên quy tắc. | Chuẩn Odoo |
| Cần kiểm tra | To Check | Đánh dấu quy tắc cần kiểm tra khi thông tin đối tác chưa rõ. | Chuẩn Odoo |
| Thứ tự khớp | Matching Order | - | Chuẩn Odoo |
| Khớp văn bản nhãn vị trí | Match Text Location Label | Tìm kiếm tham chiếu trong Nhãn của bản đối soát. | Chuẩn Odoo |
| Khớp văn bản ghi chú vị trí | Match Text Location Note | Tìm kiếm tham chiếu trong Ghi chú của bản đối soát. | Chuẩn Odoo |
| Khớp văn bản tham chiếu vị trí | Match Text Location Reference | Tìm kiếm tham chiếu trong Tham chiếu của bản đối soát. | Chuẩn Odoo |
| Sổ nhật ký khả dụng | Journals Availability | Giới hạn mô hình đối chiếu cho các sổ nhật ký được chọn. | Chuẩn Odoo |
| Loại giao dịch | Amount Type | Áp dụng mô hình đối chiếu cho loại giao dịch được chọn. | Chuẩn Odoo |
| Điều kiện số tiền | Amount Condition | Áp dụng mô hình đối chiếu khi số tiền nằm trong khoảng quy định. | Chuẩn Odoo |
| Tham số số tiền tối thiểu | Amount Min Parameter | Số tiền tối thiểu để áp dụng quy tắc. | Chuẩn Odoo |
| Tham số số tiền tối đa | Amount Max Parameter | Số tiền tối đa để áp dụng quy tắc. | Chuẩn Odoo |
| Nhãn | Label | Áp dụng mô hình đối chiếu dựa trên nội dung Nhãn. | Chuẩn Odoo |
| Tham số nhãn | Label Parameter | Giá trị tham số cho điều kiện Nhãn. | Chuẩn Odoo |
| Ghi chú | Note | Áp dụng mô hình đối chiếu dựa trên nội dung Ghi chú. | Chuẩn Odoo |
| Tham số ghi chú | Note Parameter | Giá trị tham số cho điều kiện Ghi chú. | Chuẩn Odoo |
| Loại giao dịch | Transaction Type | Áp dụng mô hình đối chiếu dựa trên loại giao dịch. | Chuẩn Odoo |
| Tham số loại giao dịch | Transaction Type Parameter | Giá trị tham số cho điều kiện loại giao dịch. | Chuẩn Odoo |
| Cùng tiền tệ | Same Currency | Giới hạn đối chiếu cho các dòng có cùng loại tiền tệ. | Chuẩn Odoo |
| Hạn độ thanh toán | Payment Tolerance | Cho phép sai số trong trường hợp thanh toán thiếu. | Chuẩn Odoo |
| Chênh lệch | Gap | Số tiền hoặc tỷ lệ phần trăm chênh lệch cho phép. | Chuẩn Odoo |
| Loại hạn độ thanh toán | Payment Tolerance Type | Chọn loại chênh lệch cho phép giữa số dư và số tiền bản đối soát. | Chuẩn Odoo |
| Đối tác đã được thiết lập | Partner is Set | Áp dụng mô hình đối chiếu khi có thiết lập khách hàng/nhà cung cấp. | Chuẩn Odoo |
| Đối tác khớp | Matching partners | Giới hạn mô hình đối chiếu cho các khách hàng/nhà cung cấp được chọn. | Chuẩn Odoo |
| Danh mục đối tác khớp | Matching categories | Giới hạn mô hình đối chiếu cho các danh mục khách hàng/nhà cung cấp. | Chuẩn Odoo |
| Dòng | Line Ids | - | Chuẩn Odoo |
| Dòng mapping đối tác | Partner Mapping Lines | Sử dụng biểu thức chính quy để khớp nối đối tác. | Chuẩn Odoo |
| Giới hạn tháng tìm kiếm | Search Months Limit | Giới hạn số tháng tìm kiếm trong quá khứ. | Chuẩn Odoo |
| Dấu thập phân | Decimal Separator | Xác định ký tự dấu thập phân. | Chuẩn Odoo |
| Hiển thị dấu thập phân | Show Decimal Separator | - | Chuẩn Odoo |
| Số bút toán liên quan đến mô hình này | Number of entries related to this model | - | Chuẩn Odoo |
| Phương thức đối soát | Matching Mode | Chọn phương thức đối soát bằng AI. | Tùy chỉnh Xboss |
| Quy tắc đối chiếu nghiệp vụ | Business Matching Rules | Thiết lập quy tắc nghiệp vụ và tiêu chí đối chiếu cho AI. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Đang hoạt động | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Tên | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Số thứ tự | Người dùng nhập | mặc định 10 | Luôn bắt buộc | Luôn sửa được |
| Công ty | Hệ thống điền | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Không sửa tay |
| Loại | Người dùng nhập | mặc định Nút để tạo bút toán đối ứng | Luôn bắt buộc | Luôn sửa được |
| Tự động xác thực | Người dùng nhập | - | - | Luôn sửa được |
| Cần kiểm tra | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Thứ tự khớp | Người dùng nhập | mặc định Cũ nhất trước tiên | Luôn bắt buộc | Luôn sửa được |
| Khớp văn bản nhãn vị trí | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Khớp văn bản ghi chú vị trí | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Khớp văn bản tham chiếu vị trí | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Sổ nhật ký khả dụng | Người dùng nhập | - | - | Luôn sửa được |
| Loại giao dịch | Người dùng nhập | mặc định Đã thanh toán/Đã nhận | Luôn bắt buộc | Luôn sửa được |
| Điều kiện số tiền | Người dùng nhập | - | - | Luôn sửa được |
| Tham số số tiền tối thiểu | Người dùng nhập | - | Khi Điều kiện số tiền | Luôn sửa được |
| Tham số số tiền tối đa | Người dùng nhập | - | Khi Điều kiện số tiền là Trong khoảng | Luôn sửa được |
| Nhãn | Người dùng nhập | - | - | Luôn sửa được |
| Tham số nhãn | Người dùng nhập | - | Khi Nhãn | Luôn sửa được |
| Ghi chú | Người dùng nhập | - | - | Luôn sửa được |
| Tham số ghi chú | Người dùng nhập | - | Khi Ghi chú | Luôn sửa được |
| Loại giao dịch | Người dùng nhập | - | - | Luôn sửa được |
| Tham số loại giao dịch | Người dùng nhập | - | Khi Loại giao dịch | Luôn sửa được |
| Cùng tiền tệ | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Hạn độ thanh toán | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Chênh lệch | Tự tính | tự tính từ Chênh lệch, Loại hạn độ thanh toán (có lưu) | - | Luôn sửa được |
| Loại hạn độ thanh toán | Người dùng nhập | mặc định theo phần trăm | Luôn bắt buộc | Luôn sửa được |
| Đối tác đã được thiết lập | Người dùng nhập | - | - | Luôn sửa được |
| Đối tác khớp | Người dùng nhập | - | - | Luôn sửa được |
| Danh mục đối tác khớp | Người dùng nhập | - | - | Luôn sửa được |
| Dòng | Người dùng nhập | - | - | Luôn sửa được |
| Dòng mapping đối tác | Người dùng nhập | - | - | Luôn sửa được |
| Giới hạn tháng tìm kiếm | Người dùng nhập | mặc định 18 | - | Luôn sửa được |
| Dấu thập phân | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Hiển thị dấu thập phân | Tự tính | tự tính | - | Luôn sửa được |
| Số bút toán liên quan đến mô hình này | Tự tính | tự tính | - | Luôn sửa được |
| Phương thức đối soát | Người dùng nhập | mặc định Tiêu chuẩn (Thủ công) | Luôn bắt buộc | Luôn sửa được |
| Quy tắc đối chiếu nghiệp vụ | Người dùng nhập | - | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Loại:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Nút để tạo bút toán đối ứng | - |
| Quy tắc đề xuất bút toán đối ứng | - |
| Quy tắc khớp hóa đơn | - |

Giá trị của Thứ tự khớp:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Cũ nhất trước tiên | - |
| Mới nhất trước tiên | - |

Giá trị của Loại giao dịch:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Đã nhận | - |
| Đã thanh toán | - |
| Đã thanh toán/Đã nhận | - |

Giá trị của Điều kiện số tiền:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Nhỏ hơn | - |
| Lớn hơn | - |
| Trong khoảng | - |

Giá trị của Nhãn:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Chứa | - |
| Không chứa | - |
| Khớp Regex | - |

Giá trị của Ghi chú:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Chứa | - |
| Không chứa | - |
| Khớp Regex | - |

Giá trị của Loại giao dịch:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Chứa | - |
| Không chứa | - |
| Khớp Regex | - |

Giá trị của Loại hạn độ thanh toán:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| theo phần trăm | - |
| theo số tiền | - |

Giá trị của Phương thức đối soát:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Tiêu chuẩn (Thủ công) | - |
| Trí tuệ nhân tạo (AI) | - |

## Giá trị tự động điền

Lúc tạo mới:
- Đang hoạt động: mặc định True
- Số thứ tự: mặc định 10
- Công ty: mặc định tính lúc tạo mới [Code]
- Loại: mặc định Nút để tạo bút toán đối ứng
- Cần kiểm tra: mặc định False
- Thứ tự khớp: mặc định Cũ nhất trước tiên
- Khớp văn bản nhãn vị trí: mặc định True
- Khớp văn bản ghi chú vị trí: mặc định False
- Khớp văn bản tham chiếu vị trí: mặc định False
- Loại giao dịch: mặc định Đã thanh toán/Đã nhận
- Cùng tiền tệ: mặc định True
- Hạn độ thanh toán: mặc định True
- Loại hạn độ thanh toán: mặc định theo phần trăm
- Giới hạn tháng tìm kiếm: mặc định 18
- Dấu thập phân: mặc định tính lúc tạo mới [Code]
- Phương thức đối soát: mặc định Tiêu chuẩn (Thủ công)

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Chênh lệch

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| action_reconcile_stat | luôn hiện | - | Chuẩn Odoo | có |

- Kích hoạt: nút Xem thống kê khớp hóa trên chứng từ
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống truy vấn danh sách các bút toán liên quan đến mô hình khớp hóa hiện tại.
  2. Hệ thống hiển thị danh sách các bút toán này trong giao diện khớp hóa.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: hiển thị danh sách bút toán; chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Hạn độ thanh toán, Chênh lệch, Loại hạn độ thanh toán | "A payment tolerance defined as a percentage should always be between 0 and 100" | [?] |
| Lưu thay đổi Hạn độ thanh toán, Chênh lệch, Loại hạn độ thanh toán | "A payment tolerance defined as an amount should always be higher than 0" | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "A reconciliation model already bears this name." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Công ty | Không sửa tay | Không |

Chi tiết điều kiện chỉnh sửa và xóa

*   Thêm mới: Chưa xác định [?].
*   Xóa: Chưa xác định [?].
*   Xóa chứng từ: Chưa xác định [?].

> **Lưu ý:** Hệ thống kiểm tra tham số dung sai thanh toán. Dung sai định nghĩa theo tỷ lệ phần trăm phải nằm trong khoảng từ 0 đến 100. Dung sai định nghĩa theo số tiền phải lớn hơn 0.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Mức tin cậy: [?]

### Tự động chạy và thông báo

Hệ thống không có cấu hình Cron để chạy tự động theo tần suất định sẵn.

Hệ thống không có hành động tự động hoặc gửi email tự động.

Hệ thống không có các việc cần làm tự động.

Hệ thống không có các tác động phụ.

Hệ thống ghi theo dõi các thay đổi sau trên chứng từ:
- Loại
- Tự động xác thực
- Thứ tự khớp
- Khớp văn bản nhãn vị trí
- Khớp văn bản ghi chú vị trí
- Khớp văn bản tham chiếu vị trí
- Loại giao dịch
- Điều kiện số tiền
- Tham số số tiền tối thiểu
- Tham số số tiền tối đa
- Nhãn
- Tham số nhãn
- Ghi chú
- Tham số ghi chú
- Loại giao dịch
- Tham số loại giao dịch
- Cùng tiền tệ
- Hạn độ thanh toán
- Chênh lệch
- Loại hạn độ thanh toán
- Đối tác đã được thiết lập
- Giới hạn tháng tìm kiếm
- Dấu thập phân

Chứng từ được thiết lập sẵn để tạo bút toán trong quá trình khớp hóa đơn và thanh toán.

## Liên kết phân hệ khác

Không có phát sinh sang phân hệ khác trong dữ kiện.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Show Accounting Features - Readonly | có | - | - | - |
| Billing | có | - | có | - |
| Show Full Accounting Features | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn nhờ quy tắc lọc toàn cục áp dụng cho mọi người. Quyền truy cập được gộp từ các nhóm người dùng; người dùng cần thỏa mãn đồng thời các quy tắc toàn cục nhưng chỉ cần một trong các quy tắc nhóm để có quyền truy cập.

Mẫu dữ liệu có trường công ty và áp dụng quy tắc lọc theo công ty. Các nhóm người dùng được phân quyền cụ thể:
- Nhóm chỉ xem được quyền đọc.
- Nhóm hóa đơn được quyền đọc và tạo.
- Nhóm người dùng được quyền đọc, ghi, tạo và xóa.

Hệ thống ẩn các trường, nút và menu dựa trên nhóm người dùng. Các chức năng chạy quyền hệ thống cho phép thực hiện hành động vượt phân quyền. Vai trò cụ thể của từng nhóm người dùng chưa xác định [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Dòng | Danh sách dòng con của chứng từ | Các quy tắc đối chiếu dữ liệu |
| Dòng mapping đối tác | Danh sách dòng con của chứng từ | Mapping đối tác cho mẫu đối chiếu |

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/account_reconcile_model.md](../../_tech/ke_toan_tai_chinh/account_reconcile_model.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
