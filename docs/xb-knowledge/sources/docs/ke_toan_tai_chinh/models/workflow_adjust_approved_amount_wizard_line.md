---
title: Dòng hướng dẫn điều chỉnh số tiền đã phê duyệt
linh_vuc: Kế toán & Tài chính
loai: wizard
model: workflow.adjust.approved.amount.wizard.line
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Dòng hướng dẫn điều chỉnh số tiền đã phê duyệt

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chức năng điều chỉnh số tiền đã phê duyệt
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Người dùng thực hiện điều chỉnh số tiền đã phê duyệt và hệ thống xử lý dựa trên dữ kiện chưa xác định
- [Trường và công thức chính](#công-thức-tính): Tổng số tiền được duyệt bằng 0.0 nếu trạng thái là Bị từ chối và bằng Số tiền nếu không phải Bị từ chối
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Dòng hướng dẫn điều chỉnh số tiền đã phê duyệt: Hệ thống tính toán Tổng số tiền được duyệt như thế nào?
Cách hỏi khác: Công thức tính Tổng số tiền được duyệt
Nếu trạng thái là Bị từ chối thì Tổng số tiền được duyệt bằng 0.0. Nếu không phải Bị từ chối thì Tổng số tiền được duyệt bằng Số tiền. Ví dụ: Nếu dòng bị từ chối, hệ thống gán giá trị 0.0 cho trường Tổng số tiền được duyệt.
Xem mục Công thức tính.

#### Dòng hướng dẫn điều chỉnh số tiền đã phê duyệt: trường Tổng số tiền được duyệt tính như thế nào?
Cách hỏi khác: công thức tính Tổng số tiền được duyệt; cách tính Tổng số tiền được duyệt
Nếu trạng thái là Bị từ chối thì Tổng số tiền được duyệt bằng 0.0. Nếu không phải Bị từ chối thì Tổng số tiền được duyệt bằng Số tiền. Ví dụ: nếu Số tiền là 100.0 và trạng thái là Bị từ chối, Tổng số tiền được duyệt là 0.0.
Xem mục Công thức tính.

#### Dòng hướng dẫn điều chỉnh số tiền đã phê duyệt: trường Số tiền được duyệt chỉ đọc có thể sửa được không?
Cách hỏi khác: trường Số tiền được duyệt chỉ đọc có cho phép chỉnh sửa không; khi nào trường Số tiền được duyệt chỉ đọc không cho sửa
Trường này là chỉ đọc nếu trạng thái là Bị từ chối. Trường này cũng là chỉ đọc nếu loại phiếu là thanh toán hoặc hoàn tiền và đang ở trong phiếu yêu cầu thanh toán/hoàn tiền, trừ khi trạng thái là Hóa đơn không hợp lệ.
Xem mục Công thức tính.

#### Dòng hướng dẫn điều chỉnh số tiền đã phê duyệt: hệ thống tự động điền trường nào khi đổi trạng thái?
Cách hỏi khác: khi đổi trạng thái hệ thống điền gì; trường nào tự động cập nhật khi đổi trạng thái
Hệ thống tự điền trường Tổng số tiền được duyệt khi người dùng đổi trạng thái thành Bị từ chối hoặc đổi trạng thái Hóa đơn không hợp lệ.
Xem mục Giá trị tự động điền.

#### Dòng hướng dẫn điều chỉnh số tiền đã phê duyệt: ai có quyền thực hiện các thao tác trên yêu cầu tạm ứng của nhân viên?
Cách hỏi khác: quyền hạn đối với yêu cầu tạm ứng của nhân viên; ai được quyền xem sửa yêu cầu tạm ứng
Nhóm người dùng có quyền xem, tạo, sửa và xóa đối với các dòng trong yêu cầu tạm ứng của nhân viên. Vai trò người dùng thông thường có quyền RWCD đối với mẫu dữ liệu yêu cầu tạm ứng của nhân viên.
Xem mục Phân quyền.

## Cấu hình trước khi dùng

Mở menu tại Kế toán ‣ Cấu hình ‣ Thiết lập.

Các danh mục cần khai báo trước gồm:
* Trình
* Nhà cung cấp
* Tiền tệ

Không có tham số cần bật.

Không có cách cấp số chứng từ.

Dòng hướng dẫn điều chỉnh số tiền đã phê duyệt chưa xác định [?].

## Quy trình

Chứng từ không có trường trạng thái.

Các bước chính của chức năng:
1. Người dùng thực hiện điều chỉnh số tiền đã phê duyệt.
2. Hệ thống thực hiện các bước xử lý dựa trên dữ kiện chưa xác định [?].

## Hướng dẫn thao tác

Chưa có dữ kiện về các nút, số chứng từ, trường bắt buộc hoặc đường dẫn menu để viết hướng dẫn thao tác cho việc điều chỉnh số tiền đã phê duyệt. [?]

## Kịch bản minh họa

Mức tin cậy: [Code]

### Kịch bản điều chỉnh số tiền đã phê duyệt

Người dùng thực hiện điều chỉnh số tiền đã phê duyệt. Hệ thống thực hiện các bước xử lý dựa trên dữ kiện chưa xác định [?].

Số liệu minh họa:
- Số tiền: 1.000.000
- Trạng thái: Đã duyệt

Các bước thực hiện:
1. Người dùng chọn dòng cần điều chỉnh.
2. Hệ thống kiểm tra trạng thái của dòng. Vì trạng thái không phải là Bị từ chối, hệ thống xác định Tổng số tiền được duyệt bằng Số tiền là 1.000.000.
3. Hệ thống cập nhật dữ liệu dựa trên dữ kiện chưa xác định [?].

Trạng thái hệ thống:
- Tổng số tiền được duyệt: 1.000.000
- Số tiền được duyệt chỉ đọc: Trường này là chỉ đọc vì loại phiếu là thanh toán hoặc hoàn tiền và đang ở trong phiếu yêu cầu thanh toán/hoàn tiền, đồng thời trạng thái không phải là Hóa đơn không hợp lệ.

Chứng từ và bút toán:
- Chứng từ được sinh: Chưa xác định [?].
- Bút toán Nợ/Có: Chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (14 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Trình | Wizard | Chọn trình điều chỉnh số tiền đã phê duyệt. | Tùy chỉnh Xboss |
| Tên | Name | Nhập tên hóa đơn. | Tùy chỉnh Xboss |
| Tham chiếu | Reference | Nhập mã tham chiếu. | Tùy chỉnh Xboss |
| Nhà cung cấp | Vendor | Chọn nhà cung cấp. | Tùy chỉnh Xboss |
| Tổng số tiền | Total Amount | Nhập tổng số tiền. | Tùy chỉnh Xboss |
| Bị từ chối | Is Refused | Đánh dấu hóa đơn bị từ chối. | Tùy chỉnh Xboss |
| Tổng số tiền được duyệt | Total Amount Approved | Nhập tổng số tiền được duyệt. | Tùy chỉnh Xboss |
| Ghi chú | Remarks | Nhập nội dung ghi chú. | Tùy chỉnh Xboss |
| Số tiền chưa thuế | Untaxed Amount | Nhập số tiền chưa thuế. | Tùy chỉnh Xboss |
| Tiền tệ | Currency | Chọn loại tiền tệ. | Tùy chỉnh Xboss |
| ID nguồn | Res ID | - | Tùy chỉnh Xboss |
| Đối tượng nguồn | Res Model | Chọn đối tượng nguồn. | Tùy chỉnh Xboss |
| Hóa đơn không hợp lệ ? | Is Invalid ? | - | Tùy chỉnh Xboss |
| Số tiền được duyệt chỉ đọc | Is Readonly Approved Amount | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Trình | Người dùng nhập | - | - | Luôn sửa được |
| Tên | Người dùng nhập | - | - | Luôn sửa được |
| Tham chiếu | Người dùng nhập | - | - | Luôn sửa được |
| Nhà cung cấp | Người dùng nhập | - | - | Luôn sửa được |
| Tổng số tiền | Người dùng nhập | - | - | Luôn sửa được |
| Bị từ chối | Người dùng nhập | - | - | Luôn sửa được |
| Tổng số tiền được duyệt | Tự tính | điền khi đổi Bị từ chối; điền khi đổi Hóa đơn không hợp lệ ?; tự tính từ Bị từ chối (có lưu) | - | Luôn sửa được |
| Ghi chú | Người dùng nhập | - | - | Luôn sửa được |
| Số tiền chưa thuế | Người dùng nhập | - | - | Luôn sửa được |
| Tiền tệ | Người dùng nhập | - | - | Luôn sửa được |
| ID nguồn | Người dùng nhập | - | - | Luôn sửa được |
| Đối tượng nguồn | Người dùng nhập | - | - | Luôn sửa được |
| Hóa đơn không hợp lệ ? | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Số tiền được duyệt chỉ đọc | Tự tính | tự tính từ Hóa đơn không hợp lệ ?, Bị từ chối, Đối tượng nguồn, Hóa đơn không hợp lệ ? | - | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Hóa đơn không hợp lệ ?: mặc định False

Khi chọn hoặc đổi trường trên form:
- Khi đổi Bị từ chối: hệ thống điền Tổng số tiền được duyệt
- Khi đổi Hóa đơn không hợp lệ ?: hệ thống điền Tổng số tiền được duyệt

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Tổng số tiền được duyệt

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|



## Công thức tính

Mức tin cậy: [Code]

### Công thức tính

Tổng số tiền được duyệt
Công thức: Nếu trạng thái là Bị từ chối thì Tổng số tiền được duyệt bằng 0.0. Nếu không phải Bị từ chối thì Tổng số tiền được duyệt bằng Số tiền.
Làm tròn: Không có.
Ngày: Không có.
Tỷ giá: Không có.
Trường hợp biên: Nếu dòng bị từ chối, hệ thống gán giá trị 0.0 cho trường Tổng số tiền được duyệt.

Số tiền được duyệt chỉ đọc
Công thức: Không có.
Làm tròn: Không có.
Ngày: Không có.
Tỷ giá: Không có.
Trường hợp biên:
- Nếu trạng thái là Bị từ chối, trường Số tiền được duyệt chỉ đọc là chỉ đọc.
- Nếu loại phiếu là thanh toán hoặc hoàn tiền và đang ở trong phiếu yêu cầu thanh toán/hoàn tiền, trường Số tiền được duyệt chỉ đọc là chỉ đọc, trừ khi trạng thái là Hóa đơn không hợp lệ.
- Trường hợp khác, trường Số tiền được duyệt chỉ đọc không phải là chỉ đọc.

> **Lưu ý:** Trạng thái chỉ đọc của trường Số tiền được duyệt chỉ đọc phụ thuộc vào loại phiếu và trạng thái của dòng.

Dòng hướng dẫn điều chỉnh số tiền đã phê duyệt
Chưa xác định [?].

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

Không có quy tắc chặn riêng được khai báo bằng ràng buộc hay thông báo lỗi trong code.

## Sửa và xóa theo trạng thái

Mức tin cậy: [?]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| - | - | - |

| Nhóm trường | Khả năng thêm/xóa |
| :--- | :--- |
| - | - |

| Nhóm trường | Khả năng xóa chứng từ |
| :--- | :--- |
| - | - |

Hướng dẫn điều chỉnh số tiền đã phê duyệt

Chưa xác định [?]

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
| user | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn nếu hệ thống có quy tắc lọc theo công ty và trường công ty trên mẫu dữ liệu. Quy tắc lọc toàn cục yêu cầu thỏa mãn đồng thời tất cả điều kiện, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện.

Nhóm người dùng có quyền xem, tạo, sửa và xóa đối với các dòng trong yêu cầu tạm ứng của nhân viên. Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Hệ thống có chức năng chạy vượt phân quyền cho các tác vụ quản trị.

Vai trò người dùng thông thường có quyền RWCD đối với mẫu dữ liệu yêu cầu tạm ứng của nhân viên [Code]. Các quyền khác chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-209 | Trường Mã tham chiếu không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc nhập liệu cho trường Mã tham chiếu. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/workflow_adjust_approved_amount_wizard_line.md#trường) | Giữ nguyên vì trường này có thể được sử dụng trong logic xử lý dữ liệu ngầm. |
| HT-KT-210 | Trường Nhà cung cấp không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/workflow_adjust_approved_amount_wizard_line.md#trường) | Giữ nguyên vì trường này có thể được sử dụng trong các logic xử lý ngầm hoặc trên các view khác chưa được quét. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/workflow_adjust_approved_amount_wizard_line.md](../../_tech/ke_toan_tai_chinh/workflow_adjust_approved_amount_wizard_line.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
