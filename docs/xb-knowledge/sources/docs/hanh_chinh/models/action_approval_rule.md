---
title: action.approval.rule
linh_vuc: -
loai: chung_tu
model: action.approval.rule
do_tin_cay: Code+View
cap_nhat: 2026-11-26
---
# action.approval.rule

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-26 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Quy tắc phê duyệt
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Người dùng thực hiện các thao tác trên chứng từ và nhấn nút để thực hiện hành động
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Lưu thay đổi tự động cập nhật đăng ký sau khi thay đổi quy tắc phê duyệt thành công
- [Chặn chính](#quy-tắc-chặn): Hệ thống báo lỗi khi lưu thay đổi nếu quy tắc đã có dữ liệu hoặc không đúng quy định
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### action.approval.rule: các trường bắt buộc khi tạo mới quy tắc phê duyệt là gì:
Cách hỏi khác: -
Người dùng phải nhập thông tin vào các trường Allowed Group và Mô hình. Xem mục Tạo mới quy tắc phê duyệt.

#### action.approval.rule: hệ thống có tự động điền thông tin nào khi tạo mới không:
Cách hỏi khác: -
Hệ thống mặc định Đang hoạt động là True, Notification Order là 1 và Allowed Group được tính toán lúc tạo mới. Xem mục Giá trị tự động điền.

#### action.approval.rule: ai có quyền quản trị các bản ghi phê duyệt:
Cách hỏi khác: -
Người dùng thuộc nhóm Quản trị hệ thống có quyền Đọc, Ghi, Tạo và Xóa đối với các bản ghi phê duyệt. Xem mục Phân quyền.

#### action.approval.rule: hệ thống có tạo ra bút toán kế toán hay phiếu kho khi thực hiện phê duyệt không:
Cách hỏi khác: -
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### action.approval.rule: các quy tắc phê duyệt cho phương thức tạo và xóa có bị hạn chế không:
Cách hỏi khác: -
Quy tắc phê duyệt cho các phương thức tạo, ghi và xóa bị cấm để đảm bảo tính tương thích với hệ thống tự động hóa. Xem mục Sửa và xóa theo trạng thái.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập đường dẫn: Settings ‣ Technical ‣ User Interface ‣ Action Approval Rules.

Các danh mục cần khai báo trước:
- Allowed Group
- Mô hình
- Hành động
- Người phụ trách

Các trường bắt buộc khai báo:
- Allowed Group
- Mô hình

Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ này không có trường trạng thái.

Các bước chính của chức năng:
1. Người dùng thực hiện các thao tác trên chứng từ.
2. Người dùng nhấn nút [?] để thực hiện hành động.

> **Lưu ý:** Các bước thực hiện cụ thể và điều kiện đi kèm chưa xác định [?].

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới quy tắc phê duyệt
1. Truy cập menu Action Approval Rules.
2. Nhấn nút Tạo (hoặc nút tương ứng với hành động tạo mới).
3. Nhập thông tin vào các trường bắt buộc:
    - Allowed Group
    - Mô hình
4. Nhấn nút Lưu.
Kết quả: Hệ thống tạo mới quy tắc phê duyệt với các thông tin đã nhập.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản thiết lập quy tắc phê duyệt

Người dùng thực hiện các bước sau để thiết lập quy tắc phê duyệt:

1. Người dùng tạo mới quy tắc phê duyệt.
2. Người dùng nhập các thông tin quy tắc.
3. Người dùng nhấn nút [?] để lưu.

Hệ thống thực hiện các hành động sau:
- Hệ thống thực hiện tạo mới bản ghi quy tắc phê duyệt.
- Hệ thống cập nhật đăng ký sau khi thay đổi quy tắc phê duyệt.

> **Lưu ý:** Các bước thực hiện cụ thể và điều kiện đi kèm chưa xác định [?].

### Kịch bản cập nhật quy tắc phê duyệt

Người dùng thực hiện các bước sau để cập nhật quy tắc phê duyệt:

1. Người dùng chọn quy tắc phê duyệt cần chỉnh sửa.
2. Người dùng thay đổi các thông tin quy tắc.
3. Người dùng nhấn nút [?] để lưu.

Hệ thống kiểm tra và xử lý:
- Hệ thống kiểm tra nếu các trường nhóm, mô hình, phương thức hoặc hành động bị thay đổi khi quy tắc đã có dữ liệu trong Danh sách quy tắc phê duyệt.
- Hệ thống ngăn chặn việc lưu thay đổi và hiển thị thông báo lỗi nếu điều kiện trên thỏa mãn.
- Hệ thống thực hiện cập nhật đăng ký sau khi thay đổi quy tắc phê duyệt thành công.

> **Quan trọng:** Nếu quy tắc đã có dữ liệu trong Danh sách quy tắc phê duyệt, hệ thống báo "Rules with existing entries cannot be modified since it would break existing approval entries. You should archive the rule and create a new one instead."

Hệ thống thực hiện các hành động sau:
- Hệ thống cập nhật đăng ký sau khi thay đổi quy tắc phê duyệt.

Các hành vi cụ thể về việc phát sinh bút toán sang kế toán, phiếu kho, dự án hoặc lương chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (17 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Đang hoạt động | Active | Xác định trạng thái hoạt động của quy tắc. | Tùy chỉnh Xboss |
| Allowed Group | Allowed Group | Xác định nhóm quyền truy cập. | Tùy chỉnh Xboss |
| Mô hình | Model | Chọn mô hình nghiệp vụ. | Tùy chỉnh Xboss |
| Phương thức | Method | Chọn phương thức xử lý. | Tùy chỉnh Xboss |
| Hành động | Action | Chọn hành động thực thi. | Tùy chỉnh Xboss |
| Tên | Name | Đặt tên cho quy tắc. | Tùy chỉnh Xboss |
| Mô tả | Description | Hiển thị thông báo cho người dùng không thể tiếp tục. | Tùy chỉnh Xboss |
| Người phụ trách | Responsible | Chỉ định người phụ trách xử lý. | Tùy chỉnh Xboss |
| Users to notify | Users to notify | Chọn danh sách người dùng cần thông báo. | Tùy chỉnh Xboss |
| Notification Order | Notification Order | Thiết lập thứ tự xác nhận đa cấp. | Tùy chỉnh Xboss |
| Exclusive approval | Exclusive approval | Giới hạn quyền phê duyệt cho một bản ghi. | Tùy chỉnh Xboss |
| Tên mô hình | Model Name | - | Tùy chỉnh Xboss |
| Miền | Domain | Xác định phạm vi áp dụng của quy tắc. | Tùy chỉnh Xboss |
| Conditional Rule | Conditional Rule | Xác định quy tắc có điều kiện. | Tùy chỉnh Xboss |
| Can be approved | Can be approved | Xác định quyền phê duyệt của người dùng hiện tại. | Tùy chỉnh Xboss |
| Entries | Entries | - | Tùy chỉnh Xboss |
| Number of Entries | Number of Entries | Hiển thị số lượng mục nhập. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Đang hoạt động | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Allowed Group | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Luôn sửa được |
| Mô hình | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Phương thức | Người dùng nhập | - | Khi không Hành động | Khóa khi Hành động |
| Hành động | Người dùng nhập | - | Khi không Phương thức | Khóa khi Phương thức |
| Tên | Người dùng nhập | - | - | Luôn sửa được |
| Mô tả | Người dùng nhập | - | - | Luôn sửa được |
| Người phụ trách | Người dùng nhập | - | - | Luôn sửa được |
| Users to notify | Người dùng nhập | - | - | Luôn sửa được |
| Notification Order | Người dùng nhập | mặc định 1 | - | Luôn sửa được |
| Exclusive approval | Người dùng nhập | - | - | Luôn sửa được |
| Tên mô hình | Tự lấy | lấy từ Mô hình | - | Luôn sửa được |
| Miền | Người dùng nhập | - | - | Luôn sửa được |
| Conditional Rule | Tự tính | tự tính từ Miền | - | Luôn sửa được |
| Can be approved | Tự tính | tự tính từ Allowed Group, Uid | - | Luôn sửa được |
| Entries | Người dùng nhập | - | - | Luôn sửa được |
| Number of Entries | Tự tính | tự tính từ Entries | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Notification Order:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| 1 | Thông báo cho người quản lý |
| 2 | Thông báo cho nhân viên |
| 3 | - |

## Giá trị tự động điền

Lúc tạo mới:
- Đang hoạt động: mặc định True
- Allowed Group: mặc định tính lúc tạo mới [Code]
- Notification Order: mặc định 1

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| %(action_approval_entry_action)d | luôn hiện | - | - | có |

#### Lưu thay đổi
- Kích hoạt: tự động khi lưu thay đổi
- Ai được chạy: không có
- Điều kiện trước: Quy tắc có dữ liệu trong mục Danh sách quy tắc phê duyệt. Thiếu thì hệ thống báo "Rules with existing entries cannot be modified since it would break existing approval entries. You should archive the rule and create a new one instead."
- Các bước xử lý:
  1. Hệ thống kiểm tra nếu các trường nhóm, mô hình, phương thức hoặc hành động bị thay đổi khi quy tắc đã có dữ liệu trong Danh sách quy tắc phê duyệt.
  2. Hệ thống ngăn chặn việc lưu thay đổi và hiển thị thông báo lỗi.
  3. Hệ thống thực hiện cập nhật đăng ký sau khi thay đổi quy tắc phê duyệt thành công.
- Dữ liệu tự lấy: không có
- Kết quả: không có
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Tạo mới
- Kích hoạt: tự động khi tạo mới
- Ai được chạy: không có
- Điều kiện trước: không có
- Các bước xử lý:
  1. Hệ thống thực hiện tạo mới bản ghi
  2. Hệ thống cập nhật đăng ký sau khi thay đổi quy tắc phê duyệt
- Dữ liệu tự lấy: không có
- Kết quả: không có
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Allowed Group | "Groups used in approval rules must have an external identifier." | [?] |
| Lưu thay đổi Mô hình, Phương thức | "You just like to break things, don't you?" | [?] |
| Lưu thay đổi Mô hình, Phương thức | "Private methods cannot be restricted (since they cannot be called remotely, this would be useless)." | [?] |
| Lưu thay đổi Mô hình, Phương thức | "There is no method %s on the model %s (%s)" | [?] |
| Lưu thay đổi Mô hình, Phương thức | "For compatibility purpose with base_automation,approvals on 'create', 'write' and 'unlink' methods are forbidden." | [?] |
| Lưu thay đổi Người phụ trách, Allowed Group | "User is not a member of the selected group." | [?] |
| Lưu | "Rules with existing entries cannot be deleted since it would delete existing approval entries. You should archive the rule instead." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "A rule must apply to an action or a method (but not both)." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "A rule must apply to an action or a method." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái |
| :--- | :--- |
| Phương thức | Khóa khi Hành động |
| Hành động | Khóa khi Phương thức |

Thêm và xóa
Hệ thống kiểm tra các quy tắc phê duyệt dựa trên nhóm người dùng và phương thức thực thi.
- Nhóm người dùng trong quy tắc phê duyệt phải có định danh bên ngoài.
- Các phương thức riêng tư không thể bị hạn chế.
- Không có phương thức trên mô hình được chỉ định.
- Quy tắc phê duyệt cho các phương thức 'tạo', 'ghi' và 'xóa' bị cấm để đảm bảo tính tương thích với hệ thống tự động hóa.

Xóa chứng từ
Hệ thống không cho phép chỉnh sửa các quy tắc đã có mục nhập liệu hiện tại vì việc thay đổi sẽ làm hỏng các mục phê duyệt hiện có. Người dùng phải lưu trữ quy tắc cũ và tạo quy tắc mới thay thế.

> **Lưu ý:** Việc xóa hoặc chỉnh sửa tùy thuộc vào việc quy tắc đã có dữ liệu liên quan hay chưa.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

không có

## Liên kết phân hệ khác

Mức tin cậy: [?]

### Liên kết phân hệ khác

Hệ thống thực hiện các hành động liên kết với các loại chứng từ và dữ liệu sau:

Yêu cầu phê duyệt
Khi thực hiện các thao tác liên quan đến yêu cầu phê duyệt, hệ thống tạo hoặc ghi dữ liệu vào Yêu cầu phê duyệt.

Loại hoạt động
Hệ thống tự động lấy hoặc tạo mới Loại hoạt động khi cần thiết để phục vụ quy trình.

Chứng từ khác
Hệ thống thực hiện tạo hoặc ghi dữ liệu vào Chứng từ khác.

Các hành vi cụ thể về việc phát sinh bút toán sang kế toán, phiếu kho, dự án hoặc lương chưa xác định [?].

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Settings | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản trị hệ thống có quyền Đọc, Ghi, Tạo và Xóa đối với các bản ghi phê duyệt.

Quy tắc lọc bản ghi hiện chưa có quy định cụ thể [?]. Hệ thống kiểm tra quyền truy cập dựa trên các nhóm người dùng được gán. Người dùng thuộc nhóm Quản trị hệ thống có quyền truy cập vào các nhóm Quản trị ERP và Quản trị làm sạch dữ liệu.

Vì hệ thống không có trường Công ty trên mẫu dữ liệu và không có quy tắc lọc theo công ty, người dùng có thể thấy dữ liệu của tất cả các công ty. Các nút và menu không bị ẩn theo nhóm [?]. Một số chức năng như Xóa phê duyệt, Thiết lập phê duyệt, Lấy thông tin phê duyệt, Kiểm tra phê duyệt, Tạo yêu cầu và Lấy loại hoạt động được thực hiện vượt phân quyền.

Vai trò cụ thể của từng nhóm người dùng chưa được xác định [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Entries | Danh sách dòng con của chứng từ | - |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-HC-005 | Hệ thống tự động tìm kiếm loại hoạt động phê duyệt trong cấu hình hệ thống. Nếu không tìm thấy loại hoạt hiện có, hệ thống tự động tạo mới loại hoạt động với tên Grant Approval và biểu tượng dấu tích. | Việc tự động tạo mới đảm bảo quy trình phê duyệt luôn có loại hoạt động để sử dụng, tránh việc người dùng phải cấu hình thủ công. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/action_approval_rule.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là cơ chế fallback để đảm bảo tính ổn định của quy trình phê duyệt. |
| HT-HC-006 | Hệ thống sử dụng quyền quản trị để kiểm tra quyền ghi trên bản ghi gốc và thực hiện các bước kiểm tra điều kiện phê duyệt. Việc sử dụng quyền quản trị giúp hệ thống truy cập dữ liệu để thực hiện các kiểm tra logic nghiệp vụ mà người dùng thông thường không có quyền xem thấy. | Việc sử dụng quyền quản trị là cần thiết để thực hiện các bước kiểm tra logic nghiệp vụ mà người dùng không có quyền xem thấy. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/action_approval_rule.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên. |
| HT-HC-007 | Hệ thống sử dụng quyền hệ thống để kiểm tra quyền truy cập đọc của người dùng đối với mô hình dữ liệu yêu cầu. | Việc sử dụng quyền hệ thống đảm bảo người dùng chỉ xem được dữ liệu thuộc quyền hạn của họ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/action_approval_rule.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/hanh_chinh/action_approval_rule.md](../../_tech/hanh_chinh/action_approval_rule.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
