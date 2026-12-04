---
title: Loại hoạt động
linh_vuc: Kế toán & Tài chính
loai: chung_tu
model: mail.activity.type
do_tin_cay: Code+View
cap_nhat: 2026-11-30
---
# Loại hoạt động

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-30 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): -
- [Ai thao tác](#phân-quyền): -
- [Quy trình](#quy-trình): -
- [Trường và công thức chính](#công-thức-tính): -
- [Nút chính](#nút-bấm-và-chức-năng): -
- [Chặn chính](#quy-tắc-chặn): -
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): -

## Hỏi đáp nhanh

#### Loại hoạt động: Hệ thống tự động điền những thông tin nào khi tạo mới?
Cách hỏi khác: Các giá trị mặc định khi tạo mới; Thông tin tự động điền
Hệ thống mặc định các giá trị sau: Trình tự là 10, Đang hoạt động là True, Lịch trình là 0, Đơn vị trễ là ngày, Loại trễ là sau thời hạn hoạt động trước, Loại chuỗi là Gợi ý hoạt động kế tiếp, Hành động là Không, Đối tượng đã đổi là False và Mô hình mặc định theo màn hình hoặc nút mở chứng từ.
Xem mục Giá trị tự động điền.

#### Loại hoạt động: Khi thay đổi trường Mô hình thì hệ thống làm gì?
Cách hỏi khác: Đổi mô hình thì hiện gì; Thay đổi mô hình tự động điền gì
Hệ thống tự động điền trường Đối tượng đã đổi và Mẫu Email.
Xem mục Giá trị tự động điền.

#### Loại hoạt động: Bấm nút Lưu khi tạo mới có tác dụng gì?
Cách hỏi khác: Lưu bản ghi mới; Nút lưu làm gì
Hệ thống tạo mới bản ghi Loại hoạt động với các thông tin đã nhập.
Xem mục Hướng dẫn thao tác.

#### Loại hoạt động: Các trường nào là bắt buộc khi tạo mới?
Cách hỏi khác: Những thông tin nào cần nhập khi tạo loại hoạt động?
Người dùng phải nhập Tên, Đơn vị trễ, Loại trễ và Loại chuỗi.
Xem mục Cấu hình trước khi dùng.

#### Loại hoạt động: Các trường nào tự động điền khi tạo mới?
Cách hỏi khác: Hệ thống tự điền gì khi tạo mới?
Hệ thống tự điền Trình tự là 10, Đang hoạt động là True, Lịch trình là 0, Đơn vị trễ là ngày, Loại trễ là sau thời hạn hoạt động trước, Loại chuỗi là Gợi ý hoạt động kế tiếp, Hành động là Không, Đối tượng đã đổi là False và Mô hình theo màn hình hoặc nút mở chứng từ.
Xem mục Giá trị tự động điền.

#### Loại hoạt động: Khi đổi Mô hình thì hệ thống tự điền gì?
Cách hỏi khác: Đổi Mô hình thì trường nào thay đổi?
Hệ thống tự điền Đối tượng đã đổi và Mẫu Email khi người dùng đổi trường Mô hình.
Xem mục Giá trị tự động điền.

#### Loại hoạt động: Ai có quyền quản lý loại hoạt động?
Cách hỏi khác: Ai được quyền tạo và xóa loại hoạt động?
Vai trò Quản lý dự án có quyền đọc, ghi, tạo và xóa trên mẫu dữ liệu loại hoạt động.
Xem mục Phân quyền.

#### Loại hoạt động: Người dùng bình thường có quyền gì với loại hoạt động?
Cách hỏi khác: Nhân viên có được xem loại hoạt động không?
Vai trò Người dùng có quyền đọc mẫu dữ liệu loại hoạt động.
Xem mục Phân quyền.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập đường dẫn: Settings ‣ Technical ‣ Activities ‣ Activity Types.

Các danh mục cần khai báo trước:
*   Bộ khởi động
*   Người dùng mặc định
*   Thư mục

Các trường bắt buộc nhập:
*   Tên
*   Đơn vị trễ
*   Loại trễ
*   Loại chuỗi

Cách cấp số chứng từ: không có.

## Quy trình

Loại hoạt động không có trường trạng thái.

Các bước chính của chức năng:
- [?] chưa xác định.

## Hướng dẫn thao tác

1. Truy cập menu Activity Types.
2. Nhấn nút tạo mới.
3. Nhập các thông tin bắt buộc:
    - Tên
    - Đơn vị trễ
    - Loại trễ
    - Loại chuỗi
4. Nhấn nút lưu.

Kết quả: Hệ thống tạo mới bản ghi Loại hoạt động với các thông tin đã nhập.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản loại hoạt động
Do dữ kiện chưa xác định các bước chính của chức năng và không có công thức tính, kịch bản cho Loại hoạt động chưa được xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (22 trường); 1 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tên | Name | Tên hoạt động | Chuẩn Odoo |
| Tóm tắt mặc định | Default Summary | Tóm tắt nội dung hoạt động | Chuẩn Odoo |
| Trình tự | Sequence | Thứ tự hiển thị hoạt động | Chuẩn Odoo |
| Đang hoạt động | Active | Trạng thái hoạt động | Chuẩn Odoo |
| Lịch trình | Schedule | Số ngày hoặc đơn vị thời gian trễ | Chuẩn Odoo |
| Đơn vị trễ | Delay units | Đơn vị tính thời gian trễ | Chuẩn Odoo |
| Delay Label | Delay Label | Nhãn cho thời gian trễ | Chuẩn Odoo |
| Loại trễ | Delay Type | Loại hình thức trễ | Chuẩn Odoo |
| Biểu tượng | Icon | Biểu tượng hiển thị | Chuẩn Odoo |
| Loại | Decoration Type | Màu nền cho hoạt động | Chuẩn Odoo |
| Mô hình | Model | Mô hình dữ liệu liên quan | Chuẩn Odoo |
| Bộ khởi động | Trigger | Hoạt động tự động kích hoạt tiếp theo | Chuẩn Odoo |
| Loại chuỗi | Chaining Type | Loại chuỗi hoạt động | Chuẩn Odoo |
| Gợi ý | Suggest | Các hoạt động gợi ý tiếp theo | Chuẩn Odoo |
| Hành động | Action | Hành động cụ thể của hoạt động | Chuẩn bị ghi đè |
| Mẫu Email | Email templates | Các mẫu email liên quan | Chuẩn Odoo |
| Người dùng mặc định | Default User | Người dùng mặc định cho hoạt động | Chuẩn Odoo |
| Ghi chú mặc định | Default Note | Nội dung ghi chú mặc định | Chuẩn Odoo |
| Giữ hoạt động hoàn tất | Keep Done | Giữ hoạt động đã hoàn tất trong danh sách | Chuẩn Odoo |
| Đối tượng ban đầu | Initial model | - | Chuẩn Odoo |
| Đối tượng đã đổi | Model has change | - | Chuẩn Odoo |
| Thư mục | Workspace Id | Thư mục lưu trữ tài liệu | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tên | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Tóm tắt mặc định | Người dùng nhập | - | - | Luôn sửa được |
| Trình tự | Người dùng nhập | mặc định 10 | - | Luôn sửa được |
| Đang hoạt động | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Lịch trình | Người dùng nhập | mặc định 0 | - | Luôn sửa được |
| Đơn vị trễ | Người dùng nhập | mặc định ngày | Luôn bắt buộc | Luôn sửa được |
| Delay Label | Tự tính | tự tính từ Đơn vị trễ, Lịch trình | - | Luôn sửa được |
| Loại trễ | Người dùng nhập | mặc định sau thời hạn hoạt động trước | Luôn bắt buộc | Luôn sửa được |
| Biểu tượng | Người dùng nhập | - | - | Luôn sửa được |
| Loại | Người dùng nhập | - | - | Luôn sửa được |
| Mô hình | Người dùng nhập | mặc định theo màn hình hoặc nút mở chứng từ | - | Luôn sửa được |
| Bộ khởi động | Tự tính | tự tính từ Loại chuỗi (có lưu) | Khi Loại chuỗi là Điều kiện cho tác vụ kế tiếp và Hành động khác Tải lên | Luôn sửa được |
| Loại chuỗi | Người dùng nhập | mặc định Gợi ý hoạt động kế tiếp | Luôn bắt buộc | Luôn sửa được |
| Gợi ý | Tự tính | tự tính từ Loại chuỗi (có lưu) | - | Luôn sửa được |
| Hành động | Người dùng nhập | mặc định Không | - | Luôn sửa được |
| Mẫu Email | Người dùng nhập | điền khi đổi Mô hình | - | Luôn sửa được |
| Người dùng mặc định | Người dùng nhập | - | - | Luôn sửa được |
| Ghi chú mặc định | Người dùng nhập | - | - | Luôn sửa được |
| Giữ hoạt động hoàn tất | Người dùng nhập | - | - | Luôn sửa được |
| Đối tượng ban đầu | Tự tính | tự tính | - | Luôn sửa được |
| Đối tượng đã đổi | Người dùng nhập | mặc định False; điền khi đổi Mô hình | - | Luôn sửa được |
| Thư mục | Người dùng nhập | - | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Đơn vị trễ:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| ngày | - |
| tuần | - |
| tháng | - |

Giá trị của Loại trễ:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| sau ngày xác nhận | - |
| sau thời hạn hoạt động trước | - |

Giá trị của Loại:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Cảnh báo | - |
| Lỗi | - |

Giá trị của Loại chuỗi:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Gợi ý hoạt động kế tiếp | - |
| Điều kiện cho tác vụ kế tiếp | - |

Giá trị của Hành động:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Không | - |
| Tải lên | - |
| Cuộc gọi điện thoại | - |
| Cấp quyền truy cập | - |

## Giá trị tự động điền

Lúc tạo mới:
- Trình tự: mặc định 10
- Đang hoạt động: mặc định True
- Lịch trình: mặc định 0
- Đơn vị trễ: mặc định ngày
- Loại trễ: mặc định sau thời hạn hoạt động trước
- Loại chuỗi: mặc định Gợi ý hoạt động kế tiếp
- Hành động: mặc định Không
- Đối tượng đã đổi: mặc định False; điền khi đổi Mô hình
- Mô hình: mặc định theo màn hình hoặc nút mở chứng từ

Khi chọn hoặc đổi trường trên form:
- Khi đổi Mô hình: hệ thống điền Đối tượng đã đổi, Mẫu Email

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Bộ khởi động, Gợi ý

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|



## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu | "You cannot delete %(activity_names)s as it is required in various apps." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Loại hoạt động | Chưa xác định [?] | Chưa xác định [?] |

Chứng từ được thêm khi ở trạng thái chưa xác định [?].
Chứng từ được xóa khi ở trạng thái chưa xác định [?].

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
| Settings | có | có | có | có |
| Administrator | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ có quyền truy cập khi thỏa mãn quyền của mẫu dữ liệu và quy tắc lọc bản ghi. Trong trường hợp nhiều công ty, hệ thống không có trường công ty trên mẫu dữ liệu và không có quy tắc lọc theo công ty [?].

Quyền truy cập mẫu dữ liệu được gộp từ quyền của nhóm người dùng. Quy tắc lọc bản ghi toàn cục yêu cầu thỏa mãn đồng thời tất cả các điều kiện, trong khi quy tắc lọc của nhóm chỉ cần thỏa mãn một trong các điều kiện. Các trường, nút và menu được ẩn dựa trên nhóm người dùng.

Hệ thống hỗ trợ các chức năng chạy quyền hệ thống để thực hiện các tác vụ vượt phân quyền. Vai trò Quản trị viên hệ thống có quyền đầy đủ trên các mẫu dữ liệu. Vai trò Quản lý dự án có quyền đọc, ghi, tạo và xóa trên mẫu dữ liệu loại hoạt động. Vai trò Người dùng có quyền đọc mẫu dữ liệu loại hoạt động.

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-CNTT-010 | Trường Không gian làm việc không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến chức năng nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/he_thong_cntt/mail_activity_type.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các logic xử lý ngầm. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/he_thong_cntt/mail_activity_type.md](../../_tech/he_thong_cntt/mail_activity_type.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
