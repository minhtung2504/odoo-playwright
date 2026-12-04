---
title: Tài liệu nhân viên
linh_vuc: Nhân sự & Lương
loai: chung_tu
model: employee.document
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# Tài liệu nhân viên

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Tài liệu nhân viên là các chứng từ quản lý tài liệu của nhân viên và ứng viên.
- [Ai thao tác](#phân-quyền): Bộ phận nhân sự quản lý tài liệu nhân viên.
- [Quy trình](#quy-trình): Nhân viên được tạo và quản lý bởi bộ phận nhân sự và có thể được trả lại cho chủ sở hữu.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Nút Return to owner cập nhật Được giữ bởi thành Nhân viên và Trả lại sau khi chấm dứt thành Sai.
- [Chặn chính](#quy-tắc-chặn): Hệ thống báo lỗi khi lưu thay đổi Ngày cấp trước Ngày hết hạn hoặc khi tài liệu chưa liên kết với Nhân viên hoặc Ứng viên.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Tài liệu nhân viên: Nút Return to owner hiển thị khi nào?
Cách hỏi khác: Điều kiện hiện nút Return to owner; Khi nào nút trả lại cho chủ sở hữu xuất hiện?
Nút này hiển thị khi trạng thái hiện tại là Không Trả lại sau khi chấm dứt hoặc Được giữ bởi là Nhân viên. Xem mục Chuyển đổi trạng thái.

#### Tài liệu nhân viên: Bấm nút Return to owner thì hệ thống thực hiện những gì?
Cách hỏi khác: Nút Return to owner làm gì?; Quy trình bấm nút Return to owner
Hệ thống cập nhật trường Được giữ bởi thành Nhân viên và cập nhật Trả lại sau khi chấm dúc thành Sai. Hệ thống kiểm tra nếu Được giữ bởi không phải là Công ty hoặc không Trả lại sau khi chấm dứt trước khi thực hiện. Xem mục Nút bấm và chức năng.

#### Tài liệu nhân viên: Tại sao hệ thống báo lỗi khi bấm nút Return to owner?
Cách hỏi khác: Lỗi khi bấm Return to owner; Tại sao không bấm được nút trả lại?
Hệ thống báo lỗi nếu tài liệu đã được giữ bởi nhân viên hoặc không cần trả lại cho nhân viên. Xem mục Quy tắc chặn.

#### Tài liệu nhân viên: Tại sao không thể lưu thay đổi cho trường Nhân viên hoặc Ứng viên?
Cách hỏi khác: Lỗi liên kết nhân viên; Tại sao không lưu được thông tin nhân viên?
Tài liệu phải được liên kết với ít nhất một đối tượng là Nhân viên hoặc Ứng viên. Xem mục Sửa và xóa theo trạng thái.

#### Tài liệu nhân viên: Làm thế nào để xử lý khi hệ thống báo lỗi số của tài liệu không duy nhất?
Cách hỏi khác: Lỗi trùng số tài liệu; Số tài liệu không duy nhất
Chưa xác định [?].
Xem mục Các trường.

#### Tài liệu nhân viên: Hệ thống có tự động gửi thông báo gì không?
Cách hỏi khác: Thông báo hết hạn tài liệu; Tự động gửi email khi nào?
Hệ thống tự động gửi email thông báo với tiêu đề Loại tài liệu 'Tên tài liệu' is about to expire đến người nhận. Tác vụ này chạy với tần suất 1 ngày một lần. Xem mục Tự động chạy và thông báo.

#### Tài liệu nhân viên: Trường Được giữ bởi tự động điền giá trị nào khi tạo mới?
Cách hỏi khác: Giá trị mặc định của Được giữ bởi; trường Được giữ bởi tự động điền gì
Hệ thống mặc định là Nhân viên. Giá trị này sẽ được điền khi đổi Loại tài liệu. Xem mục Giá trị tự động điền.

#### Tài liệu nhân viên: Trường Người quản lý tài liệu được lấy từ đâu?
Cách hỏi khác: Người quản lý tài liệu lấy từ đâu; trường Người quản lý tài liệu tự động điền
Hệ thống mặc định tính lúc tạo mới. Xem mục Giá trị tự động điền.

#### Tài liệu nhân viên: Trường Số ngày báo trước mặc định là bao nhiêu?
Cách hỏi khác: Số ngày báo trước mặc định; trường Số ngày báo trước tự động điền
Hệ thống mặc định là 0. Giá trị này sẽ được điền khi đổi Loại tài liệu. Xem mục Giá trị tự động điền.

#### Tài liệu nhân viên: Khi đổi Loại tài liệu, hệ thống tự động điền những trường nào?
Cách hỏi khác: Đổi Loại tài liệu thì gì tự điền; các trường tự điền khi đổi Loại tài liệu
Hệ thống điền các trường Được giữ bởi, Số ngày báo trước và Trả lại sau khi chấm dứt. Xem mục Giá trị tự động điền.

#### Tài liệu nhân viên: Khi đổi trường Cấp bởi, hệ thống điền gì?
Cách hỏi khác: Đổi Cấp bởi thì gì tự điền; trường Nơi cấp tự động điền khi nào
Hệ thống điền trường Nơi cấp. Xem mục Giá trị tự động điền.

#### Tài liệu nhân viên: Hệ thống có gửi thông báo gì khi tài liệu sắp hết hạn không?
Cách hỏi khác: Thông báo hết hạn tài liệu; gửi email khi tài liệu hết hạn
Hệ thống tự động chạy tác vụ Post Notif. of Expire HR Docs với tần suất 1 ngày một lần để gửi email thông báo với tiêu đề Loại tài liệu 'Tên tài liệu' is about to expire. Xem mục Tự động chạy và thông báo.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập menu: Employees ‣ Management ‣ Employee Documents.

Các danh mục cần khai báo trước:
- Người quản lý tài liệu
- Loại tài liệu
- Nhân viên
- Công ty
- Phòng ban
- Cấp bởi
- Ứng viên

Cách cấp số chứng từ: không có.

## Quy trình

Tài liệu nhân viên không có trường trạng thái.

### Quy trình xử lý
Các bước chính của chức năng:
1. Nhân viên được tạo và quản lý bởi bộ phận nhân sự.
2. Nhân viên có thể được trả lại cho chủ sở hữu khi thỏa mãn điều kiện cụ thể.

### Chuyển đổi trạng thái
| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Không Trả lại sau khi chấm dứt hoặc Được giữ bởi là Nhân viên | - | Return to owner | Officer: Manage all employees | Chưa xác định [?] |

> **Lưu ý:** Nút Return to owner chỉ hiển thị khi trạng thái hiện tại là Không Trả lại sau khi chấm dứt hoặc Được giữ bởi là Nhân viên.

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới tài liệu nhân viên
1. Truy cập menu Employee Documents.
2. Chọn tạo mới tài liệu.
3. Nhập các thông tin bắt buộc:
    - Số của tài liệu
    - Được giữ bởi
    - Người quản lý tài liệu
    - Loại tài liệu
    - Số ngày báo trước
4. Nhấn nút lưu để tạo mới tài liệu.

Kết quả: Hệ thống tạo mới tài liệu nhân viên với các thông tin đã nhập.

### Trả lại tài liệu cho nhân viên
1. Truy cập tài liệu nhân viên cần xử lý.
2. Kiểm tra điều kiện hiển thị: trạng thái tài liệu không phải là Trả lại sau khi chấm dứt hoặc trường Được giữ bởi đang là Nhân viên.
3. Nhấn nút Return to owner.
4. Hệ thống thực hiện trả lại tài liệu cho nhân viên.

> **Lưu ý:** Nút **Return to owner** chỉ hiển thị khi tài liệu thỏa mãn điều kiện về trạng thái và người giữ tài liệu.

## Kịch bản minh họa

Mức tin cậy: [UI]

### Kịch bản trả lại tài liệu cho nhân viên

Kịch bản này mô tả quy trình xử lý khi tài liệu nhân viên cần được chuyển về trạng thái được giữ bởi nhân viên.

1. Bộ phận nhân sự tạo tài liệu nhân viên với trạng thái Không Trả lại sau khi chấm dứt và trường Được giữ bởi là Công ty.
2. Người dùng có quyền Officer: Manage all employees nhấn nút Return to owner.
3. Hệ thống kiểm tra điều kiện:
   - Kiểm tra nếu Được giữ bởi không phải là Công ty.
   - Kiểm tra nếu không phải trạng thái Không Trả lại sau khi chấm dúc.
4. Hệ thống cập nhật:
   - Trường Được giữ bởi chuyển thành Nhân viên.
   - Trường Trả lại sau khi chấm dứt chuyển thành Sai.
5. Hệ thống ghi nhận bút toán Nợ/Có dựa trên các trường cấu hình.

Số liệu minh họa:
- Trạng thái ban đầu: Không Trả lại sau khi chấm dúc.
- Giá trị ban đầu của Được giữ bởi: Công ty.
- Giá trị sau khi thực hiện: Được giữ bởi là Nhân viên; Trả lại sau khi chấm dúc là Sai.

> **Lưu ý:** Nút **Return to owner** chỉ hiển thị khi trạng thái hiện tại là **Không Trả lại sau khi chấm dúc** hoặc **Được giữ bởi là Nhân viên**.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (20 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Số của tài liệu | Doc. Number | Số của tài liệu | Tùy chỉnh Xboss |
| Được giữ bởi | Being kept by | Được giữ bởi | Tùy chỉnh Xboss |
| Người quản lý tài liệu | Document Manager | Người quản lý tài liệu | Tùy chỉnh Xboss |
| Loại tài liệu | Document Type | Loại tài liệu | Tùy chỉnh Xboss |
| Nhân viên | Employee | Nhân viên | Tùy chỉnh Xboss |
| Công ty | Company Id | Công ty | Tùy chỉnh Xboss |
| Phòng ban | Department Id | Phòng ban | Tùy chỉnh Xboss |
| Ngày cấp | Issue Date | Ngày cấp | Tùy chỉnh Xboss |
| Ngày hết hạn | Expiration Date | Ngày hết hạn | Tùy chỉnh Xboss |
| Số ngày báo trước | Days to Notify | Số ngày báo trước | Tùy chỉnh Xboss |
| Ngày nhắc báo | Date to notify | Ngày nhắc báo | Tùy chỉnh Xboss |
| Cấp bởi | Issued By | Cấp bởi | Tùy chỉnh Xboss |
| Nơi cấp | Place of Issue | Nơi cấp | Tùy chỉnh Xboss |
| Ghi chú | Notes | Ghi chú | Tùy chỉnh Xboss |
| PDF | PDF | PDF | Tùy chỉnh Xboss |
| Hình 1 | Image 1 | Hình 1 | Tùy chỉnh Xboss |
| Hình 2 | Image 2 | Hình 2 | Tùy chỉnh Xboss |
| Trả lại sau khi chấm dứt | Return Upon Termination | Trả lại sau khi chấm dứt | Tùy chỉnh Xboss |
| Có bản quét đính kèm | Has Scanned Document attached | Có bản quét đính kèm | Tùy chỉnh Xboss |
| Ứng viên | Applicant | Ứng viên | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Số của tài liệu | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Được giữ bởi | Người dùng nhập | mặc định Nhân viên; điền khi đổi Loại tài liệu | Luôn bắt buộc | Khóa khi theo điều kiện trên màn hình |
| Người quản lý tài liệu | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Khóa khi theo điều kiện trên màn hình |
| Loại tài liệu | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Nhân viên | Người dùng nhập | mặc định theo màn hình hoặc nút mở chứng từ | Khi theo điều kiện trên màn hình | Khóa khi theo điều kiện trên màn hình |
| Công ty | Tự tính | tự tính từ Nhân viên, Ứng viên (có lưu) | - | Luôn sửa được |
| Phòng ban | Tự tính | tự tính từ Nhân viên, Ứng viên (có lưu) | - | Luôn sửa được |
| Ngày cấp | Người dùng nhập | - | - | Luôn sửa được |
| Ngày hết hạn | Người dùng nhập | - | - | Luôn sửa được |
| Số ngày báo trước | Người dùng nhập | mặc định 0; điền khi đổi Loại tài liệu | Luôn bắt buộc | Luôn sửa được |
| Ngày nhắc báo | Tự tính | tự tính từ Ngày hết hạn, Số ngày báo trước (có lưu) | - | Luôn sửa được |
| Cấp bởi | Người dùng nhập | - | - | Luôn sửa được |
| Nơi cấp | Người dùng nhập | điền khi đổi Cấp bởi | - | Luôn sửa được |
| Ghi chú | Người dùng nhập | - | - | Luôn sửa được |
| PDF | Người dùng nhập | - | - | Luôn sửa được |
| Hình 1 | Người dùng nhập | - | - | Luôn sửa được |
| Hình 2 | Người dùng nhập | - | - | Luôn sửa được |
| Trả lại sau khi chấm dứt | Người dùng nhập | điền khi đổi Được giữ bởi; điền khi đổi Loại tài liệu | - | Luôn sửa được |
| Có bản quét đính kèm | Tự tính | tự tính từ PDF, Hình 1, Hình 2 (có lưu) | - | Luôn sửa được |
| Ứng viên | Người dùng nhập | - | Khi theo điều kiện trên màn hình | Khóa khi theo điều kiện trên màn hình |

### Trường lựa chọn

Giá trị của Được giữ bởi:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Nhân viên | Được giữ bởi nhân viên |
| Công ty | Công ty giữ chứng từ |

## Giá trị tự động điền

Lúc tạo mới:
- Được giữ bởi: mặc định Nhân viên; điền khi đổi Loại tài liệu
- Người quản lý tài liệu: mặc định tính lúc tạo mới [Code]
- Số ngày báo trước: mặc định 0; điền khi đổi Loại tài liệu
- Nhân viên: mặc định theo màn hình hoặc nút mở chứng từ

Khi chọn hoặc đổi trường trên form:
- Khi đổi Loại tài liệu: hệ thống điền Được giữ bởi, Số ngày báo trước, Trả lại sau khi chấm dứt
- Khi đổi Được giữ bởi: hệ thống điền Trả lại sau khi chấm dứt
- Khi đổi Cấp bởi: hệ thống điền Nơi cấp

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Công ty, Phòng ban, Ngày nhắc báo, Có bản quét đính kèm

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Return to owner | ẩn khi không Trả lại sau khi chấm dứt hoặc Được giữ bởi là Nhân viên | Officer: Manage all employees | Tùy chỉnh Xboss | có |

#### Return to owner
- Kích hoạt: nút Return to owner trên Tài liệu nhân viên
- Ai được chạy: Officer: Manage all employees. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái không Trả lại sau khi chấm dứt hoặc Được giữ bởi là Nhân viên. Thiếu thì hệ thống báo "Invalid action. The document %s is already being kept by the employee" hoặc "The document %s cannot be set to be kept by Employee as there is no need return back to the employee"
- Các bước xử lý:
  1. Hệ thống kiểm tra nếu Được giữ bởi không phải là Công ty thì báo lỗi.
  2. Hệ thống kiểm tra nếu không Trả lại sau khi chấm dứt thì báo lỗi.
  3. Hệ thống cập nhật Được giữ bởi thành Nhân viên.
  4. Hệ thống cập nhật Trả lại sau khi chấm dứt thành Sai.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: Được giữ bởi đổi giá trị thành Nhân viên; Trả lại sau khi chấm dứt đổi giá trị thành Sai; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Ngày cấp, Ngày hết hạn | "Issue date must be before Expire date" | [?] |
| Lưu thay đổi Được giữ bởi, Trả lại sau khi chấm dứt | "Invalid action! This document %s cannot be returned to the owner while it is already being kept by the owner." | [?] |
| Lưu | "You cannot delete a document that is linked to a user or employee." | [?] |
| Lưu thay đổi Nhân viên, Ứng viên | "This document must be linked to at least one: an employee or an applicant." | [?] |
| Bấm nút Return to owner | "Invalid action. The document %s is already being kept by the employee" | [?] |
| Bấm nút Return to owner | "The document %s cannot be set to be kept by Employee as there is no need return back to the employee" | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "The document number must be unique per document type per employee!" | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "The document number must be unique per document type per applicant!" | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái |
| :--- | :--- |
| Được giữ bởi | Khóa khi theo điều kiện trên màn hình |
| Người quản lý tài liệu | Khóa khi theo điều kiện trên màn hình |
| Nhân viên | Khóa khi theo điều kiện trên màn hình |
| Ứng viên | Khóa khi theo điều kiện trên màn hình |

Thêm và sửa
Hệ thống kiểm tra các điều kiện sau khi lưu:
* Ngày phát hành phải trước Ngày hết hạn.
* Hành động không hợp lệ khi tài liệu đang được giữ bởi chủ sở hữu mà lại thực hiện trả về cho chủ sở hữu.
* Tài liệu phải được liên kết với ít nhất một đối tượng là Nhân viên hoặc Ứng viên.

Xóa
Chưa xác định [?].

> **Lưu ý:** Hệ thống yêu cầu tài liệu phải có liên kết với Nhân viên hoặc Ứng viên trước khi thực hiện các thay đổi liên quan đến thông tin nhân sự.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Mức tin cậy: [Code]

### Tự động chạy và thông báo

Hệ thống tự động chạy tác vụ Post Notif. of Expire HR Docs với tần suất 1 ngày một lần. Tác vụ này đang được kích hoạt. Cấu hình chạy theo cấu hình khi cài [?].

Hệ thống gửi email thông báo với tiêu đề {{object.type_id.name}} '{{object.name}}' is about to expire đến người nhận là {{object.user_id.partner_id.id}}.

Hệ thống ghi vết thay đổi cho các trường sau trên chứng từ:
- Số của tài liệu
- Được giữ bởi
- Người quản lý tài liệu
- Nhân viên
- Ngày cấp
- Ngày hết hạn
- Số ngày báo trước
- Ngày nhắc báo
- Cấp bởi
- Nơi cấp
- Trả lại sau khi chấm dứt
- Ứng viên

## Liên kết phân hệ khác

Không có phát sinh sang phân hệ khác trong dữ kiện.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| user | có | có | có | - |
| Officer: Manage all employees | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Nhân sự có quyền xem, tạo, sửa và xóa bản ghi, trong khi người dùng cơ bản chỉ có quyền xem, tạo và sửa.

Quy tắc lọc bản ghi áp dụng cho mọi người: chỉ thấy dữ liệu thuộc công ty đang chọn. Quy tắc lọc cho nhóm người dùng cơ bản: chỉ thấy bản ghi thuộc về chính người dùng đó. Quy tắc cho nhóm Nhân sự: xem được tất cả bản ghi. Hệ thống kiểm tra đồng thời các quy tắc toàn cục và quy tắc nhóm; người dùng cần thỏa mãn ít nhất một quy tắc nhóm để truy cập.

Mẫu dữ liệu có trường Công ty và có quy tắc lọc theo công ty. Các nút và menu được ẩn hoặc hiện dựa trên nhóm quyền của người dùng. Hệ thống có chức năng chạy quyền hệ thống để thực hiện các tác vụ vượt phân quyền.

Vai trò Nhân sự có quyền quản trị đầy đủ trên các bản ghi. Vai trò người dùng cơ bản có quyền hạn hạn chế [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-041 | Hệ thống sử dụng tham chiếu cứng đến mẫu email thông báo hết hạn tài liệu của nhân viên. Việc sử dụng tham chiếu cứng có thể gây khó khăn khi thay đổi hoặc xóa mẫu email này trong tương lai. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/employee_document.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi được thiết kế chủ đích cho chức năng thông báo hết hạn tài liệu. |
| HT-NS-042 | Trường Có tài liệu đã quét không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy trạng thái có tài liệu đã quét hay không. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/employee_document.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các logic xử lý nội bộ. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/employee_document.md](../../_tech/nhan_su_luong/employee_document.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
