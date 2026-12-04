---
title: approval.support.change.data.wizard.line
linh_vuc: -
loai: wizard
model: approval.support.change.data.wizard.line
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# approval.support.change.data.wizard.line

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): không có
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Người dùng chọn các dòng dữ liệu cần thay đổi và nhấn nút để hệ thống cập nhật dữ liệu.
- [Trường và công thức chính](#công-thức-tính): Số tiền chênh lệch được tính bằng cách so sánh giá trị tuyệt đối của Số tiền ngoại tệ giữa dòng mới và dòng cũ.
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có quy tắc chặn riêng được khai báo bằng ràng buộc hay thông báo lỗi trong code.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### approval.support.change.data.wizard.line: Hệ thống xác định Tên chi phí dựa trên dữ liệu nào?
Cách hỏi khác: Tên chi phí lấy từ đâu?; Cách lấy tên chi phí?
Hệ thống lấy từ trường **Tên** của **Chi phí** hoặc **Tên** của **Dòng tạm ứng chi phí**. Nếu có **Chi phí**, hệ thống lấy **Tên** của **Chi phí**. Nếu không có **Chi phí** nhưng có **Dòng tạm ứng chi phí**, hệ thống lấy **Tên** của **Dòng tạm ứng chi phí**. Xem mục Công thức tính.

#### approval.support.change.data.wizard.line: Mã phiếu được lấy từ đâu?
Cách hỏi khác: Cách lấy mã phiếu?; Mã phiếu lấy từ đâu?
Hệ thống lấy từ trường **Mã** của **Phiếu** của **Chi phí** hoặc **Mã** của **Phiếu** của **Dòng tạm ứng chi phí**. Nếu có **Chi phí**, hệ thống lấy **Mã** của **Phiếu** của **Chi phí**. Nếu không có **Chi phí** nhưng có **Dòng tạm ứng chi phí**, hệ thống lấy **Mã** của **Phiếu** của **Dòng tạm ứng chi phí**. Xem mục Công thức tính.

#### approval.support.change.data.wizard.line: Hệ thống xác định cột Là bút toán Nợ như thế nào?
Cách hỏi khác: Cách xác định bút toán Nợ?; Cột Là bút toán Nợ tính thế nào?
Hệ thống xác định dựa trên thuộc tính của **Dòng cũ**. Ví dụ: **Dòng cũ** là bút toán Nợ, hệ thống xác định là Đúng. **Dòng cũ** là bút toán Có, hệ thống xác định là Sai. Xem mục Công thức tính.

#### approval.support.change.data.wizard.line: Tại sao không thể chỉnh sửa các trường như Tên chi phí hay Tài khoản?
Cách hỏi khác: Tại sao không sửa được tên chi phí?; Tại sao không sửa được tài khoản?
Các trường này không cho phép sửa tay vì hệ thống tự tính hoặc tự lấy dữ liệu. Xem mục Sửa và xóa theo trạng thái.

#### approval.support.change.data.wizard.line: Tại sao không thể thêm hoặc xóa dòng dữ liệu?
Cách hỏi khác: Tại sao không thêm được dòng?; Tại sao không xóa được dòng?
Chưa xác định [?].
Xem mục Các trường.

#### approval.support.change.data.wizard.line: Ví dụ về cách tính Số tiền chênh lệch là gì?
Cách hỏi khác: Cho ví dụ về Số tiền chênh lệch; Ví dụ tính chênh lệch
Dòng cũ có Số tiền ngoại tệ là 100, dòng mới có Số tiền ngoại tệ là 200 thì Số tiền chênh lệch là lớn hơn. Dòng cũ có Số tiền ngoại tệ là 500, dòng mới có Số tiền ngoại tệ là 300 thì Số tiền chênh lệch là nhỏ hơn. Dòng cũ có Số tiền ngoại tệ là 100, dòng mới có Số tiền ngoại tệ là 100 thì Số tiền chênh lệch là bằng.
Xem mục Công thức tính.

#### approval.support.change.data.wizard.line: Tên chi phí được lấy từ đâu?
Cách hỏi khác: Tên chi phí lấy từ đâu?; Tên chi phí tự động lấy từ đâu
Hệ thống lấy từ trường Tên của Chi phí hoặc Tên của Dòng tạm ứng chi phí. Nếu có Chi phí, hệ thống lấy Tên của Chi phí. Nếu không có Chi phí nhưng có Dòng tạm ứng chi phí, hệ thống lấy Tên của Dòng tạm ứng chi phí.
Xem mục Công thức tính.

#### approval.support.change.data.wizard.line: Mã phiếu được lấy từ đâu?
Cách hỏi khác: Mã phiếu lấy từ đâu?; Mã phiếu tự động lấy từ đâu
Hệ thống lấy từ trường Mã của Phiếu của Chi phí hoặc Mã của Phiếu của Dòng tạm ứng chi phí. Nếu có Chi phí, hệ thống lấy Mã của Phiếu của Chi phí. Nếu không có Chi phí nhưng có Dòng tạm ứng chi phí, hệ thống lấy Mã của Phiếu của Dòng tạm ứng chi phí.
Xem mục Công thức tính.

#### approval.support.change.data.wizard.line: Làm thế nào để xác định Là bút toán Nợ?
Cách hỏi khác: Xác định bút toán Nợ như thế nào?; Cách xác định Là bút toán Nợ
Hệ thống xác định dựa trên thuộc tính của Dòng cũ. Nếu Dòng cũ là bút toán Nợ, hệ thống xác định là Đúng. Nếu Dòng cũ là bút toán Có, hệ thống xác định là Sai.
Xem mục Công thức tính.

#### approval.support.change.data.wizard.line: Ai có quyền thực hiện các hành động trên dữ liệu?
Cách hỏi khác: Ai được quyền thực hiện?; Phân quyền như thế nào?
Nhóm người dùng có quyền Đọc, Ghi, Tạo, Xóa đối với các dòng dữ liệu trong cửa sổ hỗ trợ thay đổi dữ liệu phê duyệt. Các quyền khác và chức năng cụ thể của từng vai trò chưa xác định [?].
Xem mục Phân quyền.

## Cấu hình trước khi dùng

Không có.

## Quy trình

Chứng từ này không có trường trạng thái.

Các bước chính của chức năng:
1. Người dùng chọn các dòng dữ liệu cần thay đổi.
2. Người dùng nhấn nút để thực hiện thay đổi dữ liệu.
3. Hệ thống thực hiện cập nhật dữ liệu dựa trên các dòng đã chọn.

## Hướng dẫn thao tác

Chưa có dữ kiện về các nút, số chứng từ, trường bắt buộc hoặc đường dẫn menu để viết hướng dẫn thao tác cho chứng từ này. [?]

## Kịch bản minh họa

Mức tin cậy: [Code]

### Kịch bản thay đổi số tiền ngoại tệ lớn hơn
Người dùng chọn dòng dữ liệu có Số tiền ngoại tệ là 100 (số liệu minh họa) và thực hiện thay đổi thành 200 (số liệu minh họa).
Hệ thống xác định Số tiền chênh lệch là lớn hơn.
Hệ thống lấy Tên của Chi phí làm Tên chi phí.
Hệ thống lấy Mã của Phiếu của Chi phí làm Mã phiếu.
Hệ thống xác định Là bút toán Nợ dựa trên thuộc tính của Dòng cũ.
Hệ thống cập nhật dữ liệu dựa trên các dòng đã chọn.
Chứng từ không có trường trạng thái.
Bút toán Nợ/Có: Chưa xác định [?].

### Kịch bản thay đổi số tiền ngoại tệ nhỏ hơn
Người dùng chọn dòng dữ liệu có Số tiền ngoại tệ là 500 (số liệu minh họa) và thực hiện thay đổi thành 300 (số liệu minh họa).
Hệ thống xác định Số tiền chênh lệch là nhỏ hơn.
Hệ thống lấy Tên của Chi phí làm Tên chi phí.
Hệ thống lấy Mã của Phiếu của Chi phí làm Mã phiếu.
Hệ thống xác định Là bút toán Nợ dựa trên thuộc tính của Dòng cũ.
Hệ thống cập nhật dữ liệu dựa trên các dòng đã chọn.
Chứng từ không có trường trạng thái.
Bút toán Nợ/Có: Chưa xác định [?].

## Các trường

Chưa tìm thấy bản dịch tiếng Việt của module; hai cột nhãn dùng chuỗi gốc trong mã nguồn.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (17 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Wizard | Wizard | - | Tùy chỉnh Xboss |
| Expense | Expense | - | Tùy chỉnh Xboss |
| Expense Advance Line | Expense Advance Line | - | Tùy chỉnh Xboss |
| Expense Name | Expense Name | - | Tùy chỉnh Xboss |
| Sheet Code | Sheet Code | - | Tùy chỉnh Xboss |
| Move Line | Move Line | - | Tùy chỉnh Xboss |
| New Line | New Line | - | Tùy chỉnh Xboss |
| M2M Lines | M2M Lines | - | Tùy chỉnh Xboss |
| M2M New Lines | M2M New Lines | - | Tùy chỉnh Xboss |
| Partner | Partner | - | Tùy chỉnh Xboss |
| Account | Account | - | Tùy chỉnh Xboss |
| Currency | Currency | - | Tùy chỉnh Xboss |
| Company | Company | - | Tùy chỉnh Xboss |
| Date | Date | - | Tùy chỉnh Xboss |
| Phân bổ theo chiều phân tích | Analytic Distribution | - | Tùy chỉnh Xboss |
| Is Debit | Is Debit | - | Tùy chỉnh Xboss |
| Diff Amount | Diff Amount | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Wizard | Người dùng nhập | - | - | Luôn sửa được |
| Expense | Người dùng nhập | - | - | Luôn sửa được |
| Expense Advance Line | Người dùng nhập | - | - | Luôn sửa được |
| Expense Name | Tự tính | tự tính từ Expense, Expense Advance Line | - | Không sửa tay (tự tính hoặc tự lấy) |
| Sheet Code | Tự tính | tự tính từ Expense, Expense Advance Line | - | Không sửa tay (tự tính hoặc tự lấy) |
| Move Line | Người dùng nhập | - | - | Luôn sửa được |
| New Line | Người dùng nhập | - | - | Luôn sửa được |
| M2M Lines | Người dùng nhập | - | - | Luôn sửa được |
| M2M New Lines | Người dùng nhập | - | - | Luôn sửa được |
| Partner | Tự lấy | lấy từ Move Line | - | Không sửa tay (tự tính hoặc tự lấy) |
| Account | Tự lấy | lấy từ Move Line | - | Không sửa tay (tự tính hoặc tự lấy) |
| Currency | Tự lấy | lấy từ Move Line | - | Không sửa tay (tự tính hoặc tự lấy) |
| Company | Tự lấy | lấy từ Move Line | - | Không sửa tay (tự tính hoặc tự lấy) |
| Date | Tự lấy | lấy từ Move Line | - | Không sửa tay (tự tính hoặc tự lấy) |
| Phân bổ theo chiều phân tích | Tự lấy | lấy từ Move Line | - | Không sửa tay (tự tính hoặc tự lấy) |
| Is Debit | Tự tính | tự tính từ Move Line | - | Không sửa tay (tự tính hoặc tự lấy) |
| Diff Amount | Tự tính | tự tính từ Move Line, New Line | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Diff Amount:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Equal | Số tiền chênh lệch bằng nhau |
| Greater | Số tiền chênh lẹtch lớn hơn |
| Less | Số tiền chênh lệch nhỏ hơn |

## Giá trị tự động điền

Không có giá trị tự động điền ngoài giá trị người dùng nhập. [Code+View]

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|



## Công thức tính

Mức tin cậy: [Code]

### Công thức tính

Số tiền chênh lệch
Công thức: So sánh giá trị tuyệt đối của Số tiền ngoại tệ giữa dòng mới và dòng cũ.
- Nếu giá trị tuyệt đối của Số tiền ngoại tệ của dòng cũ nhỏ hơn giá trị tuyệt đối của Số tiền ngoại tệ của dòng mới: Số tiền chênh lệch là lớn hơn.
- Nếu giá trị tuyệt đối của Số tiền ngoại tệ của dòng cũ lớn hơn giá trị tuyệt đối của Số tiền ngoại tệ của dòng mới: Số tiền chênh lệch là nhỏ hơn.
- Nếu giá trị tuyệt đối của Số tiền ngoại tệ của dòng cũ bằng giá trị tuyệt đối của Số tiền ngoại tệ của dòng mới: Số tiền chênh lệch là bằng.
- Trường hợp dòng có nhiều dòng con (dòng con của dòng cũ và dòng con của dòng mới):
    - Nếu tổng giá trị tuyệt đối của Số tiền ngoại tệ của các dòng con cũ nhỏ hơn tổng giá trị tuyệt đối của Số tiền ngoại tệ của các dòng con mới: Số tiền chênh lệch là lớn hơn.
    - Nếu tổng giá trị tuyệt đối của Số tiền ngoại tệ của các dòng con cũ lớn hơn tổng giá trị tuyệt đối của Số tiền ngoại tệ của các dòng con mới: Số tiền chênh lệch là nhỏ hơn.
    - Nếu tổng giá trị tuyệt đối của Số tiền ngoại tệ của các dòng con cũ bằng tổng giá trị tuyệt đối của Số tiền ngoại tệ của các dòng con mới: Số tiền chênh lệch là bằng.
- Trường hợp không có dòng cũ hoặc không có dòng mới: Số tiền chênh lệch là trống.
Làm tròn: Chưa xác định [?].
Ngày: Chưa xác định [?].
Tỷ giá: Chưa xác định [?].
Ví dụ minh họa:
- Dòng cũ có Số tiền ngoại tệ là 100, dòng mới có Số tiền ngoại tệ là 200. Số tiền chênh lệch là lớn hơn.
- Dòng cũ có Số tiền ngoại tệ là 500, dòng mới có Số tiền ngoại tệ là 300. Số tiền chênh lệch là nhỏ hơn.
- Dòng cũ có Số tiền ngoại tệ là 100, dòng mới có Số tiền ngoại tệ là 100. Số tiền chênh lệch là bằng.

Tên chi phí
Công thức: Lấy từ trường Tên của Chi phí hoặc Tên của Dòng tạm ứng chi phí.
Trường hợp biên: Nếu có Chi phí, hệ thống lấy Tên của Chi phí. Nếu không có Chi phí nhưng có Dòng tạm ứng chi phí, hệ thống lấy Tên của Dòng tạm ứng chi phí.
Ví dụ minh họa:
- Chi phí là "Tiền điện", Dòng tạm ứng chi phí không có. Tên chi phí là Tiền điện.
- Chi phí không có, Dòng tạm ứng chi phí là "Tạm ứng đi công tác". Tên chi phí là Tạm ứng đi công tác.

Mã phiếu
Công thức: Lấy từ trường Mã của Phiếu của Chi phí hoặc Mã của Phiếu của Dòng tạm ứng chi phí.
Trường hợp biên: Nếu có Chi phí, hệ thống lấy Mã của Phiếu của Chi phí. Nếu không có Chi phí nhưng có Dòng tạm ứng chi phí, hệ thống lấy Mã của Phiếu của Dòng tạm ứng chi phí.
Ví dụ minh họa:
- Chi phí có Mã phiếu là "PC001". Mã phiếu là PC001.
- Chi phí không có, Dòng tạm ứng chi phí có Mã phiếu là "PP002". Mã phiếu là PP002.

Là bút toán Nợ
Công thức: Xác định dựa trên thuộc tính của Dòng cũ.
Ví dụ minh họa:
- Dòng cũ là bút toán Nợ, hệ thống xác định là Đúng.
- Dòng cũ là bút toán Có, hệ thống xác định là Sai.

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

Không có quy tắc chặn riêng được khai báo bằng ràng buộc hay thông báo lỗi trong code.

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Tên chi phí | Tất cả các trạng thái | Không sửa tay (tự tính hoặc tự lấy) |
| Mã chứng từ | Tất cả các trạng thái | Không sửa tay (tự tính hoặc tự lấy) |
| Đối tác | Tất cả các trạng thái | Không sửa tay (tự tính hoặc tự lấy) |
| Tài khoản | Tất cả các trạng thái | Không sửa tay (tự tính hoặc tự lấy) |
| Loại tiền tệ | Tất cả các trạng thái | Không sửa tay (tự tính hoặc tự lấy) |
| Công ty | Tất cả các trạng thái | Không sửa tay (tự tính hoặc tự lấy) |
| Ngày | Tất cả các trạng thái | Không sửa tay (tự tính hoặc tự lấy) |
| Phân bổ theo chiều phân tích | Tất cả các trạng thái | Không sửa tay (tự tính hoặc tự lấy) |
| Nợ | Tất cả các trạng thái | Không sửa tay (tự tính hoặc tự lấy) |

Chứng từ không thể thêm hoặc xóa khi ở bất kỳ trạng thái nào [?].
Chứng từ không thể xóa ở bất kỳ trạng thái nào [?].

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
| Approval Support Change Data | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn vì mẫu dữ liệu có trường Công ty và hệ thống áp dụng quy tắc lọc theo công ty.

Quyền truy cập được gộp từ quyền mẫu dữ liệu và quyền qua nhóm. Quy tắc toàn cục yêu cầu thỏa mãn đồng thời tất cả điều kiện, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện.

Các trường, nút và menu được ẩn hoặc hiển thị dựa trên nhóm người dùng. Các chức năng chạy quyền hệ thống cho phép thực hiện hành động vượt phân quyền.

Nhóm người dùng có quyền Đọc, Ghi, Tạo, Xóa đối với các dòng dữ liệu trong cửa sổ hỗ trợ thay đổi dữ liệu phê duyệt. Các quyền khác và chức năng cụ thể của từng vai trò chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-143 | Trường Dòng chi phí ứng trước không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/approval_support_change_data_wizard_line.md#trường) | Giữ nguyên vì trường này không có trên giao diện nhưng vẫn cần thiết cho các tính toán nội bộ. |
| HT-KT-144 | Trường Tên chi phí không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/approval_support_change_data_wizard_line.md#trường) | Giữ nguyên vì trường này có thể được sử dụng trong các logic xử lý ngầm hoặc tính toán. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/approval_support_change_data_wizard_line.md](../../_tech/ke_toan_tai_chinh/approval_support_change_data_wizard_line.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
