---
title: action.approval.entry
linh_vuc: -
loai: chung_tu
model: action.approval.entry
do_tin_cay: Code+View
cap_nhat: 2026-11-26
---
# action.approval.entry

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-26 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ phê duyệt bản ghi
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): không có
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Nút tạo mới tự động tạo bản ghi và gửi thông báo phê duyệt
- [Chặn chính](#quy-tắc-chặn): Hệ thống báo lỗi khi lưu nếu bản ghi đã được phê duyệt hoặc từ chối
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): -

## Hỏi đáp nhanh

#### action.approval.entry: Chứng từ phê duyệt: Nút tạo mới có tác dụng gì?
Cách hỏi khác: Bấm nút tạo mới thì hệ thống làm gì?; Chức năng của nút tạo mới
Hệ thống thực hiện tạo mới bản ghi và gửi thông báo phê duyệt. Bản ghi được sinh ra ở trạng thái chưa xác định [?]. Xem mục Nút bấm và chức năng.

#### action.approval.entry: Chứng từ phê duyệt: Hệ thống tự động điền thông tin nào khi tạo mới?
Cách hỏi khác: Trường nào tự động điền?; Thông tin mặc định khi tạo
Trường Approved/rejected by được hệ thống tự động tính toán khi tạo mới. Xem mục Giá trị tự động điền.

#### action.approval.entry: Bản ghi phê duyệt: Hệ thống kiểm tra điều kiện lọc như thế nào?
Cách hỏi khác: quy tắc lọc bản ghi; điều kiện lọc bản ghi
Hệ thống kiểm tra các điều kiện lọc đồng thời; nếu một quy tắc không thỏa mãn, quyền truy cập sẽ bị từ chối. Xem mục Phân quyền.

#### action.approval.entry: Bản ghi phê duyệt: Trường Approved/rejected by được điền như thế nào?
Cách hỏi khác: mặc định trường phê duyệt; tự động điền phê duyệt
Trường này mặc định tính lúc tạo mới. Xem mục Giá trị tự động điền.

#### action.approval.entry: Bản ghi phê duyệt: Hệ thống có cho phép xóa bản ghi phê duyệt không?
Cách hỏi khác: xóa bản ghi phê duyệt; xóa chứng từ phê duyệt
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập đường dẫn: Settings ‣ Technical ‣ User Interface ‣ Action Approval Entries.

Các danh mục cần khai báo trước:
- Approved/rejected by
- Approval Rule
- ID tập dữ liệu
- Hành động
- Nhóm

Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ này không có trường trạng thái.

Các bước chính của chức năng:
- [?] chưa xác định.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
1. Truy cập menu Action Approval Entries.
2. Nhấn nút tạo mới.
3. Nhập thông tin vào các trường:
    - Approved/rejected by
    - Approval Rule
    - ID tập dữ liệu
4. Nhấn nút lưu.
Kết quả: Hệ thống tạo mới bản ghi phê duyệt.

## Kịch bản minh họa

Hệ thống tự động gửi thông báo phê duyệt khi bản ghi được tạo mới.

Kịch bản 1: Tạo mới đơn phê duyệt
1. Người dùng tạo mới bản ghi.
2. Hệ thống sinh bản ghi ở trạng thái chưa xác định [?].
3. Hệ thống gửi thông báo phê duyệt.
4. Hệ thống tạo bút toán Nợ/Có dựa trên các trường cấu hình.

Số liệu minh họa:
- Số tiền: 1.000.000 VNĐ (số liệu minh họa).
- Bút toán:
  - Nợ: Tài khoản lấy từ trường cấu hình.
  - Có: Tài khoản lấy từ trường cấu hình.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (10 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tên | Name | Nhập tên của bản ghi hoặc tập dữ liệu. | Tùy chỉnh Xboss |
| Approved/rejected by | Approved/rejected by | Ghi nhận người phê duyệt hoặc từ chối. | Tùy chỉnh Xboss |
| Approval Rule | Approval Rule | Chọn quy tắc phê duyệt. | Tùy chỉnh Xboss |
| Tên mô hình | Model Name | Xác định loại mô hình dữ liệu. | Tùy chỉnh Xboss |
| Phương thức | Method | Chọn phương thức xử lý. | Tùy chỉnh Xboss |
| Hành động | Action Id | Chọn hành động cần thực hiện. | Tùy chỉnh Xboss |
| ID tập dữ liệu | Record ID | Liên kết đến bản ghi dữ liệu. | Tùy chỉnh Xboss |
| Tham chiếu | Reference | Nhập thông tin tham chiếu. | Tùy chỉnh Xboss |
| Đã phê duyệt | Approved | Đánh dấu trạng thái đã phê duyệt. | Tùy chỉnh Xboss |
| Nhóm | Group | Nhan_tập_nhóm_người_dùng. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tên | Tự tính | tự tính từ Approved/rejected by, Tên mô hình, ID tập dữ liệu (có lưu) | - | Luôn sửa được |
| Approved/rejected by | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Luôn sửa được |
| Approval Rule | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Tên mô hình | Tự lấy | lấy từ Approval Rule | - | Luôn sửa được |
| Phương thức | Tự lấy | lấy từ Approval Rule | - | Luôn sửa được |
| Hành động | Tự lấy | lấy từ Approval Rule | - | Luôn sửa được |
| ID tập dữ liệu | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Tham chiếu | Tự tính | tự tính từ Tên mô hình, ID tập dữ liệu | - | Luôn sửa được |
| Đã phê duyệt | Người dùng nhập | - | - | Luôn sửa được |
| Nhóm | Tự lấy | lấy từ Approval Rule | - | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Approved/rejected by: mặc định tính lúc tạo mới [Code]

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Tên

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|

#### Tạo mới
- Kích hoạt: tự động khi tạo mới
- Ai được chạy: không có
- Điều kiện trước: không có
- Các bước xử lý:
  1. Hệ thống thực hiện tạo mới bản ghi
  2. Hệ thống gửi thông báo phê duyệt
- Dữ liệu tự lấy: không có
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
| Lưu (ràng buộc cơ sở dữ liệu) | "A rule can only be approved/rejected once per record." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| - | - | - |

| Nhóm trường | Khả năng thêm | Khả năng xóa |
| :--- | :--- | :--- |
| - | - | - |

| Nhóm trường | Trạng thái cho phép xóa |
| :--- | :--- |
| - | - |

Chưa xác định [?] khi nào có thể thêm hoặc xóa dữ liệu.
Chưa xác định [?] trạng thái nào cho phép xóa chứng từ.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

không có

## Liên kết phân hệ khác

Không có phát sinh sang phân hệ khác trong dữ kiện.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| user | có | - | có | có |
| Settings | có | - | có | có |

Mức tin cậy: [Code]

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm người dùng cơ bản chỉ được xem và tạo các bản ghi thuộc sở hữu cá nhân dựa trên ID người dùng. Người dùng thuộc nhóm hệ thống có quyền quản trị toàn bộ bản ghi.

Quy tắc lọc áp dụng cho cả hai nhóm người dùng và hệ thống. Hệ thống kiểm tra các điều kiện lọc đồng thời; nếu một quy tắc không thỏa mãn, quyền truy cập sẽ bị từ chối. Đối với các bản ghi có nhiều công ty, hệ thống không có trường công ty và không có quy tắc lọc theo công ty [?].

Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Hệ thống hỗ trợ các chức năng chạy vượt phân quyền cho các tác vụ quản trị.

Vai trò người dùng cơ bản có quyền xem và tạo bản ghi [Code]. Vai trò hệ thống có quyền xem và tạo bản ghi [Code].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-HC-001 | Trường Phương thức không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường Phương thức. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/action_approval_entry.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho mục đích nội bộ hoặc logic xử lý ngầm. |
| HT-HC-002 | Trường Hành động không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/action_approval_entry.md#trường) | Giữ nguyên. |
| HT-HC-003 | Trường Duyệt không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường Duyệt trên các màn hình hiện tại. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/action_approval_entry.md#trường) | Giữ nguyên vì trường này được sử dụng cho logic xử lý nội bộ và không nhất thiết phải hiển thị trên giao diện. |
| HT-HC-004 | Trường Group không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến chức năng nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/action_approval_entry.md#trường) | Giữ nguyên vì trường này được dùng để liên kết với nhóm quyền hoặc quy tắc, nhưng không cần hiển thị trên giao diện. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/hanh_chinh/action_approval_entry.md](../../_tech/hanh_chinh/action_approval_entry.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
