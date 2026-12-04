---
title: Loại yêu cầu phê duyệt
linh_vuc: Tồn kho & Sản xuất
loai: chung_tu
model: approval.request.type
do_tin_cay: Code+View
cap_nhat: 2026-11-26
---
# Loại yêu cầu phê duyệt

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-26 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): -
- [Ai thao tác](#phân-quyền): -
- [Quy trình](#quy-trình): -
- [Trường và công thức chính](#công-thức-tính): -
- [Nút chính](#nút-bấm-và-chức-năng): -
- [Chặn chính](#quy-tắc-chặn): -
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): -

## Hỏi đáp nhanh

#### Loại yêu cầu phê duyệt: Nút Cấu hình dùng để làm gì?
Cách hỏi khác: Nút Cấu hình có tác dụng gì?; Bấm nút Cấu hình hệ thống làm gì?
Hệ thống kiểm tra trường trạng thái, xóa các trường cấu hình cũ không phải là thủ công trên mô hình hiện tại, tạo các trường mới gồm Trạng thái phê duyệt, Có yêu cầu phê duyệt, Loại yêu cầu phê duyệt tiềm năng, trường tính toán Yêu cầu phê duyệt và các view mở rộng. Hệ thống cập nhật trạng thái Đã cấu hình.
Điều kiện trước: trạng thái không Có hiệu lực hoặc Configured? hoặc không Apply for Model?
Xem mục Nút bấm và chức năng.

#### Loại yêu cầu phê duyệt: Tại sao không thể lưu thay đổi khi một người dùng xuất hiện nhiều lần trong danh sách phê duyệt?
Cách hỏi khác: Tại sao hệ thống báo lỗi khi lưu danh sách phê duyệt?; Lỗi khi có người phê duyệt trùng lặp?
Hệ thống không cho phép người dùng xuất hiện trong danh sách phê duyệt nhiều lần.
Xem mục Sửa và xóa theo trạng thái.

#### Loại yêu cầu phê duyệt: Tại sao không thể lưu thay đổi khi số lượt phê duyệt tối thiểu nhỏ hơn tổng số người phê duyệt yêu cầu?
Cách hỏi khác: Tại sao báo lỗi số lượt phê duyệt?; Lỗi khi số lượt phê duyệt không đủ?
Số lượng phê duyệt tối thiểu phải bằng hoặc lớn hơn tổng số người phê duyệt yêu cầu.
Ví dụ: Nếu danh sách người phê duyệt có 3 người, số lượt phê duyệt tối thiểu phải từ 3 trở lên.
Xem mục Sửa và xóa theo trạng thái.

#### Loại yêu cầu phê duyệt: Tại sao không thể lưu thay đổi khi chọn Duyệt theo trình tự cho loại yêu cầu có phê duyệt quản lý tùy chọn?
Cách hỏi khác: Tại sao không cho phép duyệt tuần tự?; Lỗi khi chọn Duyệt theo trình tự?
Hệ thống không cho phép phê duyệt tuần tự đối với loại yêu cầu có phê duyệt quản lý tùy chọn, phê duyệt quản lý bộ phận tùy chọn, phê duyệt sĩ quan trưởng tùy chọn hoặc phê duyệt người phê duyệt tùy chọn.
Xem mục Sửa và xóa theo trạng thái.

#### Loại yêu cầu phê duyệt: Nút Phiếu yêu cầu phê duyệt làm gì?
Cách hỏi khác: Nút Phiếu yêu cầu phê duyệt có tác dụng gì?; Bấm nút Phiếu yêu cầu phê duyệt hệ thống làm gì?
Hệ thống mở cửa sổ mới cho loại chứng từ yêu cầu phê duyệt và thiết lập giá trị mặc định cho trường Loại phê duyệt lấy từ ID của Loại yêu cầu phê duyệt hiện tại.
Xem mục Nút bấm và chức năng.

#### Loại yêu cầu phê duyệt: Tại sao không thể lưu khi nhập cú pháp Python không hợp lệ vào trường Approved Action hoặc Refused Action?
Cách hỏi khác: Tại sao báo lỗi Invalid python syntax?; Lỗi khi nhập lệnh phê duyệt?
Hệ thống kiểm tra cú pháp Python và báo lỗi nếu cú pháp không hợp lệ.
Xem mục Sửa và xóa theo trạng thái.

#### Loại yêu cầu phê duyệt: tự động điền
Cách hỏi khác: khi đổi Loại thì hệ thống điền gì; trường nào tự cập nhật khi đổi Loại
Khi đổi Loại, hệ thống tự điền các trường Có số lượng, Mô tả đề nghị và Có sản phẩm.
Xem mục Giá trị tự động điền.

#### Loại yêu cầu phê duyệt: tự động điền
Cách hỏi khác: khi bấm nút Configure thì gì thay đổi; nút Configure cập nhật gì
Khi bấm nút Configure, hệ thống ghi giá trị vào trường Configured?.
Xem mục Nút bấm và chức năng.

#### Loại yêu cầu phê duyệt: tự động điền
Cách hỏi khác: khi lưu thay đổi thì trường nào tự cập nhật; hệ thống tự điền gì khi lưu
Khi lưu thay đổi, hệ thống kiểm tra nếu có giá trị trong trường Mã số thứ tự để cập nhật thông tin cho Mã số thứ tự bao gồm: Tên (lấy từ chuỗi "Sequence" kết hợp với Mã số thứ tự), Đệm (5) và Tiền tố (Mã số thứ tự). Nếu Loại yêu cầu phê duyệt đã có Mã số thứ tự, hệ thống cập nhật Mã số thứ tự hiện tại với thông tin mới; nếu chưa có, hệ thống tạo mới Mã số thứ tự với thông tin mới và gán cho Loại yêu cầu phê duyệt. Nếu có thay đổi về Công ty, hệ thống cập nhật Công ty cho Mã số thứ tự hiện tại.
Xem mục Nút bấm và chức năng.

#### Loại yêu cầu phê duyệt: phân quyền
Cách hỏi khác: ai có quyền chỉnh sửa loại yêu cầu phê duyệt; quyền xem loại yêu cầu phê duyệt của ai
Nhóm quản trị phê duyệt có quyền xem, tạo, chỉnh sửa và xóa loại yêu cầu phê duyệt. Nhóm người dùng cơ bản và Nhóm nhân viên phê duyệt có quyền xem loại yêu cầu phê duyệt.
Xem mục Phân quyền.

#### Loại yêu cầu phê duyệt: phân quyền
Cách hỏi khác: ai không được xem bảng chấm công; quyền xem của nhóm người dùng cơ bản
Nhóm người dùng cơ bày không được xem loại yêu cầu phê duyệt có loại là bảng chấm công.
Xem mục Phân quyền.

#### Loại yêu cầu phê duyệt: phân quyền
Cách hỏi khác: ai được xóa loại yêu cầu phê duyệt; quy định xóa loại yêu cầu phê duyệt
Chỉ xóa được loại yêu cầu phê duyệt khi chưa được cấu hình.
Xem mục Phân quyền.

#### Loại yêu cầu phê duyệt: Loại yêu quy trình: liên kết phân hệ khác
Cách hỏi khác: hệ thống có ghi dữ liệu sang phân hệ nào không; liên kết với các loại chứng từ khác
Khi tạo hoặc cập nhật chuỗi số, hệ thống thực hiện tạo hoặc ghi dữ liệu vào Chuỗi số. Khi thực hiện hành động liên quan đến hiển thị, hệ thống thực hiện tạo hoặc ghi dữ liệu vào Dữ liệu mô hình.
Xem mục Liên kết phân hệ khác.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập vào menu Approval ‣ Configuration ‣ Approval Types để thiết lập các loại yêu cầu phê duyệt.

Người dùng cần khai báo các danh mục sau:
* Danh mục
* Công ty

Hệ thống yêu cầu các trường sau phải có dữ liệu:
* Tiêu đề
* Loại
* Công ty
* Có ngày
* Có khoảng thời gian
* Có số lượng
* Có số tiền
* Có số thứ tự/vị trí
* Có số lượng (số đếm)
* Có tham chiếu
* Có liên hệ
* Có thanh toán
* Có địa điểm
* Có điểm đến
* Tài liệu
* Mô tả đề nghị
* Có sản phẩm
* Phê duyệt của Quản lý trực tiếp
* Phê duyệt của Trưởng phòng ban
* Phê duyệt của Giám đốc điều hành
* Số lượt phê duyệt tối thiểu
* Số ngày để Duyệt
* Có chi phí đi công tác

Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ không có trường trạng thái.

### Quy trình thực hiện
1. Tạo yêu cầu phê duyệt: Người dùng nhấn nút Tạo yêu cầu để khởi tạo dữ liệu.
2. Cấu hình: Người dùng nhấn nút Cấu hình khi chứng từ ở trạng thái không có hiệu lực hoặc chưa được cấu hình hoặc chưa được áp dụng cho mô hình để cập nhật trường Cấu hình?

> **Lưu ý:** Điều kiện hiển thị của nút **Cấu hình** phụ thuộc vào trạng thái của trường Cấu hình? và trường Áp dụng cho mô hình [?].

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới yêu cầu phê duyệt

1. Chọn New Request từ menu.
2. Nhập các thông tin bắt buộc sau:
   - Tiêu đề
   - Loại
   - Công ty
   - Có ngày
   - Có khoảng thời gian
   - Có số lượng
   - Có số tiền
   - Có số thứ tự/vị trí
   - Có số lượng (số đếm)
   - Có tham chiếu
   - Có liên hệ
   - Có thanh toán
   - Có địa điểm
   - Có điểm đến
   - Tài liệu
   - Mô tả đề nghị
   - Có sản phẩm
   - Phê duyệt của Quản lý trực tiếp
   - Phê duyệt của Trưởng phòng ban
   - Phê duyệt của Giám đốc điều hành
   - Số lượt phê duyệt tối thiểu
   - Số ngày để Duyệt
   - Có chi phí đi công tác
3. Nhấn nút Tạo yêu cầu để lưu yêu cầu.

Kết quả: Hệ thống tạo mới yêu cầu phê duyệt với các thông tin đã nhập.

### Cấu hình loại phê duyệt

1. Chọn Approval Types từ menu.
2. Nhấn nút Configure khi trạng thái là không Có hiệu lực hoặc Configured? hoặc không Apply for Model?.
3. Hệ thống cập nhật trường Configured?.

Kết quả: Cấu hình loại phê duyệt được cập nhật.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản tạo mới Loại yêu cầu phê duyệt

Người dùng tạo mới một bản ghi Loại yêu cầu phê duyệt. Hệ thống tự động thực hiện các bước sau:

1. Hệ thống lấy giá trị từ trường Mã loại.
2. Hệ thống tạo mới bản ghi số thứ tự dựa trên Mã loại và Công ty.
3. Hệ thống tạo mới bản ghi Loại yêu cầu phê duyệt.
4. Hệ thống sinh bản ghi Loại yêu cầu phê duyệt ở trạng thái mới.
5. Hệ thống ghi nhận bút toán Nợ/Có theo trường cấu hình.

Số liệu minh họa:
- Mã loại: Loại 01
- Công ty: Công ty A
- Kết quả: Hệ thống sinh bản ghi Loại yêu cầu phê duyệt với mã loại tương ứng và ghi nhận bút toán dựa trên các trường cấu hình của hệ thống.

### Kịch bản tạo yêu cầu phê duyệt

Người dùng nhấn nút Phiếu yêu cầu phê duyệt trên chứng từ Loại yêu cầu phê duyệt. Hệ thống thực hiện các bước sau:

1. Hệ thống mở cửa sổ mới cho loại chứng từ yêu cầu phê duyệt.
2. Hệ thống tự động thiết lập giá trị mặc định cho trường Loại phê duyệt lấy từ ID của Loại yêu cầu phê duyệt hiện tại.
3. Hệ thống mở chứng từ yêu cầu phê duyệt ở trạng thái chưa xác định [?].

> **Lưu ý:** Các loại chứng từ cụ thể và trạng thái phát sinh chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (58 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tiêu đề | Title | - | Tùy chỉnh Xboss |
| Danh mục | Category | - | Tùy chỉnh Xboss |
| Loại | Type | - | Tùy chỉnh Xboss |
| Mô tả | Description | - | Tùy chỉnh Xboss |
| Công ty | Company | - | Tùy chỉnh Xboss |
| Có hiệu lực | Active | - | Tùy chỉnh Xboss |
| Thứ tự | Sequence | - | Tùy chỉnh Xboss |
| Ảnh | Image | - | Tùy chỉnh Xboss |
| Có ngày | Has Date | - | Tùy chỉnh Xboss |
| Có khoảng thời gian | Has Period | - | Tùy chỉnh Xboss |
| Có số lượng | Has Quantity | - | Tùy chỉnh Xboss |
| Có số tiền | Has Amount | - | Tùy chỉnh Xboss |
| Có số thứ tự/vị trí | Has Number | - | Tùy chỉnh Xboss |
| Có số lượng (số đếm) | Has Count | - | Tùy chỉnh Xboss |
| Có tham chiếu | Has Reference | An additional reference that should be specified on the request. | Tùy chỉnh Xboss |
| Có liên hệ | Has Contact | - | Tùy chỉnh Xboss |
| Có thanh toán | Has Payment | - | Tùy chỉnh Xboss |
| Có địa điểm | Has Location | - | Tùy chỉnh Xboss |
| Có điểm đến | Has To Location | - | Tùy chỉnh Xboss |
| Tài liệu | Documents | - | Tùy chỉnh Xboss |
| Mô tả đề nghị | Request Description | - | Tùy chỉnh Xboss |
| Có sản phẩm | Has Product | Additional products that should be specified on the request. | Tùy chỉnh Xboss |
| Phê duyệt của Quản lý trực tiếp | Manager Approval | Control how the manager of the employee get involved in approval process of the requests of this type. * None: The manager will not involve. * Optional: The manager will be one of the approvers but he is not required to approve; The request still can get approved if all the required approvers approve it and the minimum approvals condition is met. * Required: The manager will be one of the required approvers of the request. It means that the request will not be able to get approved without the manager's approval. NOTE: An employee manager here mentioned here is a user who belongs to the group `Team Approver` and links to an employee that is either direct or indirect manager of the current employee. A manager that is not a member of Team Approver will not be able to approve requests. | Tùy chỉnh Xboss |
| Phê duyệt của Trưởng phòng ban | Department Manager Approval | - | Tùy chỉnh Xboss |
| Phê duyệt của Giám đốc điều hành | Chief Officer Approval | - | Tùy chỉnh Xboss |
| Danh sách người phê duyệt | Type Approvers | Specify approvers for requests of this type. | Tùy chỉnh Xboss |
| Số lượt phê duyệt tối thiểu | Minimum Approvals | Minimum number of people authorized to approve. If the Creator Approval having Manager Required value is: * Required: minimum number of approvers plus one. * None or Optional : the number of approvers remains the same. NOTE: Minimum number of approvers must be greater than or equal to the total number of required approvers. | Tùy chỉnh Xboss |
| Cảnh báo vượt quá Số lượt phê duyệt tối thiểu | Minimum Approvals Exceed Warning | - | Tùy chỉnh Xboss |
| Duyệt theo trình tự | Sequential Approvals | If enabled, approvers will be suggested to approve the requests of this type sequentially. | Tùy chỉnh Xboss |
| Mã | Code | - | Tùy chỉnh Xboss |
| Reference Sequence | Reference Sequence | - | Tùy chỉnh Xboss |
| Đề nghị phê duyệt | Approval Request | - | Tùy chỉnh Xboss |
| Số lượng đề nghị cần xem xét | Number of requests to validate | - | Tùy chỉnh Xboss |
| Số lượng đề nghị đã duyệt | Number of requests validated | - | Tùy chỉnh Xboss |
| SL Đề nghị | Requests Count | - | Tùy chỉnh Xboss |
| Đề nghị chờ duyệt | Waiting Approval Requests | - | Tùy chỉnh Xboss |
| Đề nghị được duyệt | Approved Requests | - | Tùy chỉnh Xboss |
| Số ngày để Duyệt | Days to Approve | The required number of days for approvers to approve the requests of this type. In other words, this number will be used to calculate approval deadline for the requests of this type. | Tùy chỉnh Xboss |
| Apply for Model? | Apply for Model? | - | Tùy chỉnh Xboss |
| Configured? | Configured? | - | Tùy chỉnh Xboss |
| Approved Action | Approved Action | - | Tùy chỉnh Xboss |
| Refused Action | Refused Action | - | Tùy chỉnh Xboss |
| Pending Action | Pending Action | Lưu hành động đang chờ xử lý. | Tùy chỉnh Xboss |
| Cancel Action | Cancel Action | - | Tùy chỉnh Xboss |
| Domain | Domain | Thiết lập điều kiện lọc dữ liệu. | Tùy chỉnh Xboss |
| Model | Model | Chọn loại mẫu dữ liệu. | Tùy chỉnh Xboss |
| Free Create? | Free Create? | Cho phép tạo nhiều yêu cầu cho cùng một chứng từ. | Tùy chỉnh Xboss |
| Hide Buttons from Model View? | Hide Buttons from Model View? | Ẩn nút bấm trên giao diện. | Tùy chỉnh Xboss |
| State / Stage Field | State / Stage Field | Chọn trường trạng thái của chứng từ. | Tùy chỉnh Xboss |
| Constraint Fields | Constraint Fields | Chọn các trường bị ràng buộc. | Tùy chỉnh Xboss |
| Constraint Field Names | Constraint Field Names | Danh sách tên các trường bị ràng buộc. | Tùy chỉnh Xboss |
| Groups | Groups | Chỉ định nhóm người dùng có quyền truy cập. | Tùy chỉnh Xboss |
| Is Global | Is Global | Áp dụng quy định cho toàn bộ hệ thống. | Tùy chỉnh Xboss |
| Next Move Ids | Next Move Ids | Danh sách các bước xử lý tiếp theo. | Tùy chỉnh Xboss |
| Next Move Policy | Next Move Policy | Chính sách xử lý bước tiếp theo. | Tùy chỉnh Xboss |
| Show Request After Create? | Show Request After Create? | Hiển thị chi tiết yêu cầu sau khi tạo. | Tùy chỉnh Xboss |
| Request Tmpl | Request Tmpl | Lưu mẫu nội dung yêu cầu. | Tùy chỉnh Xboss |
| Có chi phí đi công tác | Has Business Trip Expense | Xác định xem có chi phí đi công tác hay không. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tiêu đề | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Danh mục | Người dùng nhập | - | Luôn bắt buộc trên màn hình | Luôn sửa được |
| Loại | Người dùng nhập | mặc định Chung | Luôn bắt buộc | Khóa khi luôn khóa trên một số màn hình |
| Mô tả | Người dùng nhập | - | - | Luôn sửa được |
| Công ty | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Luôn sửa được |
| Có hiệu lực | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Thứ tự | Người dùng nhập | - | - | Luôn sửa được |
| Ảnh | Người dùng nhập | mặc định _get_default_image | - | Luôn sửa được |
| Có ngày | Người dùng nhập | mặc định no; điền khi đổi Apply for Model? | Luôn bắt buộc | Luôn sửa được |
| Có khoảng thời gian | Người dùng nhập | mặc định no; điền khi đổi Apply for Model? | Luôn bắt buộc | Luôn sửa được |
| Có số lượng | Người dùng nhập | mặc định no; điền khi đổi Apply for Model?; điền khi đổi Loại | Luôn bắt buộc | Luôn sửa được |
| Có số tiền | Người dùng nhập | mặc định no; điền khi đổi Apply for Model? | Luôn bắt buộc | Luôn sửa được |
| Có số thứ tự/vị trí | Người dùng nhập | mặc định no; điền khi đổi Apply for Model? | Luôn bắt buộc | Luôn sửa được |
| Có số lượng (số đếm) | Người dùng nhập | mặc định no; điền khi đổi Apply for Model? | Luôn bắt buộc | Luôn sửa được |
| Có tham chiếu | Người dùng nhập | mặc định no; điền khi đổi Apply for Model? | Luôn bắt buộc | Luôn sửa được |
| Có liên hệ | Người dùng nhập | mặc định no; điền khi đổi Apply for Model? | Luôn bắt buộc | Luôn sửa được |
| Có thanh toán | Người dùng nhập | mặc định no; điền khi đổi Apply for Model? | Luôn bắt buộc | Luôn sửa được |
| Có địa điểm | Người dùng nhập | mặc định no; điền khi đổi Apply for Model? | Luôn bắt buộc | Luôn sửa được |
| Có điểm đến | Người dùng nhập | mặc định no; điền khi đổi Apply for Model? | Luôn bắt buộc | Luôn sửa được |
| Tài liệu | Người dùng nhập | mặc định Tuỳ chọn; điền khi đổi Apply for Model? | Luôn bắt buộc | Luôn sửa được |
| Mô tả đề nghị | Người dùng nhập | mặc định Tuỳ chọn; điền khi đổi Apply for Model?; điền khi đổi Loại | Luôn bắt buộc | Luôn sửa được |
| Có sản phẩm | Người dùng nhập | mặc định no; điền khi đổi Apply for Model?; điền khi đổi Loại | Luôn bắt buộc | Luôn sửa được |
| Phê duyệt của Quản lý trực tiếp | Người dùng nhập | mặc định required | Luôn bắt buộc | Luôn sửa được |
| Phê duyệt của Trưởng phòng ban | Người dùng nhập | mặc định no | Luôn bắt buộc | Luôn sửa được |
| Phê duyệt của Giám đốc điều hành | Người dùng nhập | mặc định no | Luôn bắt buộc | Luôn sửa được |
| Danh sách người phê duyệt | Người dùng nhập | - | - | Luôn sửa được |
| Số lượt phê duyệt tối thiểu | Người dùng nhập | mặc định 1 | Luôn bắt buộc | Luôn sửa được |
| Cảnh báo vượt quá Số lượt phê duyệt tối thiểu | Tự tính | tự tính từ Lang, Số lượt phê duyệt tối thiểu, Danh sách người phê duyệt, Phê duyệt của Quản lý trực tiếp | - | Luôn sửa được |
| Duyệt theo trình tự | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Mã | Người dùng nhập | - | Luôn bắt buộc trên màn hình | Luôn sửa được |
| Reference Sequence | Người dùng nhập | gán thêm khi lưu mới | - | Luôn sửa được |
| Đề nghị phê duyệt | Hệ thống điền | - | - | Không sửa tay |
| Số lượng đề nghị cần xem xét | Tự tính | tự tính | - | Luôn sửa được |
| Số lượng đề nghị đã duyệt | Tự tính | tự tính | - | Luôn sửa được |
| SL Đề nghị | Tự tính | tự tính | - | Luôn sửa được |
| Đề nghị chờ duyệt | Tự tính | tự tính | - | Luôn sửa được |
| Đề nghị được duyệt | Tự tính | tự tính | - | Luôn sửa được |
| Số ngày để Duyệt | Người dùng nhập | mặc định 1 | Luôn bắt buộc | Luôn sửa được |
| Apply for Model? | Người dùng nhập | - | - | Khóa khi Configured? |
| Configured? | Người dùng nhập | - | - | Luôn sửa được |
| Approved Action | Người dùng nhập | - | - | Luôn sửa được |
| Refused Action | Người dùng nhập | - | - | Luôn sửa được |
| Pending Action | Người dùng nhập | - | - | Luôn sửa được |
| Cancel Action | Người dùng nhập | - | - | Luôn sửa được |
| Domain | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Khi Apply for Model? | Khóa khi Configured? |
| Model | Người dùng nhập | - | Khi Apply for Model? | Khóa khi Configured? |
| Free Create? | Người dùng nhập | - | - | Luôn sửa được |
| Hide Buttons from Model View? | Người dùng nhập | - | - | Luôn sửa được |
| State / Stage Field | Người dùng nhập | - | Luôn bắt buộc trên màn hình | Luôn sửa được |
| Constraint Fields | Người dùng nhập | - | - | Luôn sửa được |
| Constraint Field Names | Tự tính | tự tính từ State / Stage Field, Constraint Fields (có lưu) | - | Luôn sửa được |
| Groups | Người dùng nhập | - | - | Luôn sửa được |
| Is Global | Tự tính | tự tính từ Groups (có lưu) | - | Luôn sửa được |
| Next Move Ids | Người dùng nhập | - | - | Luôn sửa được |
| Next Move Policy | Người dùng nhập | mặc định Automatically | - | Luôn sửa được |
| Show Request After Create? | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Request Tmpl | Người dùng nhập | mặc định _get_default_description | - | Luôn sửa được |
| Có chi phí đi công tác | Người dùng nhập | mặc định no | Luôn bắt buộc | Luôn sửa được |

### Trường lựa chọn

Giá trị của Loại:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Chung | Loại yêu cầu bổ sung chấm công theo lịch phân ca. |
| Yêu cầu bổ sung chấm công theo lịch phân ca | Loại yêu cầu bổ sung chấm công theo lịch phân ca. |

Giá trị của Tài liệu:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Bắt buộc | Yên cầu bổ sung chấm công bị yêu cầu bắt buộc. |
| Tuỳ chọn | Yên cầu bổ sung chấm công bị yêu cầu tuỳ chọn. |

Giá trị của Mô tả đề nghị:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Bắt buộc | Mô tả đề nghị yêu cầu bổ sung chấm công bị yêu cầu bắt buộc. |
| Tuỳ chọn | Mô tảúc đề nghị yêu cầu bổ sung chiếm chiếm chiếm chiếm chiếm chiếm chiếm chiếm chiếm chiếm chiếm chiếm chiếm chiếm chiếm chiếm chiếm chiếm chiếm chiếm chiếm chiếm chiếm chiếm chiếm chiếm chiếm chiếm chiếm chiếm chiếm chiếm chiếm chiếm chiếm chiếm chiếm chiếm chiếm loại tuỳ chọn. |

Giá trị của Next Move Policy:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Automatically | Chính sách chuyển đổi chuyển đổi chuyển đổi chuyển đổi chuyển đổi chuyển đổi chuyển đổi chuyển đổi chuyển đổi chuyển đổi chuyển đổi chuyển đổi chuyển đổi chuyển đổi chuyển đổi chuyển đổi chuyển đổi chuyển đổi chuyển đổi chuyển đổi chuyển đổi chuyển đổi chuyển đổi chuyển đổi chuyển lường tự động. |
| Manually | Chường chính sách chuyển đổi chuyển đổi chuyển đổi bước chuyển đổi chuyển lường tự động. |

## Giá trị tự động điền

Lúc tạo mới:
- Loại: mặc định Chung
- Công ty: mặc định tính lúc tạo mới [Code]
- Có hiệu lực: mặc định True
- Ảnh: mặc định _get_default_image
- Có ngày: mặc định no; điền khi đổi Apply for Model?
- Có khoảng thời gian: mặc định no; điền khi đổi Apply for Model?
- Có số lượng: mặc định no; điền khi đổi Apply for Model?; điền khi đổi Loại
- Có số tiền: mặc định no; điền khi đổi Apply for Model?
- Có số thứ tự/vị trí: mặc định no; điền khi đổi Apply for Model?
- Có số lượng (số đếm): mặc định no; điền khi đổi Apply for Model?
- Có tham chiếu: mặc định no; điền khi đổi Apply for Model?
- Có liên hệ: mặc định no; điền khi đổi Apply for Model?
- Có thanh toán: mặc định no; điền khi đổi Apply for Model?
- Có địa điểm: mặc định no; điền khi đổi Apply for Model?
- Có điểm đến: mặc định no; điền khi đổi Apply for Model?
- Tài liệu: mặc định Tuỳ chọn; điền khi đổi Apply for Model?
- Mô tả đề nghị: mặc định Tuỳ chọn; điền khi đổi Apply for Model?; điền khi đổi Loại
- Có sản phẩm: mặc định no; điền khi đổi Apply for Model?; điền khi đổi Loại
- Phê duyệt của Quản lý trực tiếp: mặc định required
- Phê duyệt của Trưởng phòng ban: mặc định no
- Phê duyệt của Giám đốc điều hành: mặc định no
- Số lượt phê duyệt tối thiểu: mặc định 1
- Duyệt theo trình tự: mặc định False
- Số ngày để Duyệt: mặc định 1
- Domain: mặc định tính lúc tạo mới [Code]
- Next Move Policy: mặc định Automatically
- Show Request After Create?: mặc định True
- Request Tmpl: mặc định _get_default_description
- Có chi phí đi công tác: mặc định no

Khi chọn hoặc đổi trường trên form:
- Khi đổi Apply for Model?: hệ thống điền Có ngày, Có khoảng thời gian, Có số lượng, Có số tiền, Có số thứ tự/vị trí, Có số lượng (số đếm), Có tham chiếu, Có liên hệ, Có thanh toán, Có địa điểm, Có điểm đến, Tài liệu, Mô tả đề nghị, Có sản phẩm
- Khi đổi Loại: hệ thống điền Có số lượng, Mô tả đề nghị, Có sản phẩm

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Reference Sequence (gán thêm khi lưu mới), Constraint Field Names, Is Global

Khi bấm nút:
- Configure: ghi Configured?

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| create_request | luôn hiện | - | Tùy chỉnh Xboss | có |
| Configure | ẩn khi không Có hiệu lực hoặc Configured? hoặc không Apply for Model? | - | Tùy chỉnh Xboss | có |

- Kích hoạt: nút Configure trên Loại yêu cầu phê duyệt
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: trạng thái không Có hiệu lực hoặc Configured? hoặc không Apply for Model?
- Các bước xử lý:
  1. Hệ thống kiểm tra trường trạng thái. Nếu chưa có trường trạng thái, hệ thống yêu cầu chọn trường trạng thái từ danh sách các trường tiềm năng (state, state_id, stage, stage_id, status, status_id). Nếu không có trường nào trong danh sách này, hệ thống báo "Domain is required !"
  2. Hệ thống xóa các trường cấu hình cũ nếu chúng đang ở trạng thái không phải là thủ công trên mô hình hiện tại.
  3. Hệ thống tạo các trường mới: Trạng thái phê duyệt (kiểu ký tự), Có yêu cầu phê duyệt (kiểu logic) và Loại yêu cầu phê duyệt tiềm năng (kiểu số nguyên).
  4. Hệ thống tạo trường tính toán Yêu cầu phê duyệt.
  5. Hệ thống tạo các view mở rộng cho các trường mới.
  6. Hệ thống cập nhật trạng thái Đã cấu hình.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trường Đã cấu hình đổi giá trị; sinh chứng từ ở trạng thái chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Phiếu yêu cầu phê duyệt trên Loại yêu cầu phê duyệt
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống mở cửa sổ mới cho loại chứng từ yêu cầu phê duyệt
  2. Hệ thống thiết lập giá trị mặc định cho trường Loại phê duyệt lấy từ ID của Loại yêu cầu phê duyệt hiện tại
- Dữ liệu tự lấy: Loại phê duyệt lấy từ Loại yêu cầu phê duyệt
- Kết quả: mở chứng từ yêu cầu phê duyệt ở trạng thái chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Tạo mới
- Kích hoạt: tự động khi tạo mới
- Ai được chạy: không xác định [?]
- Điều kiện trước: không xác định [?]
- Các bước xử lý:
  1. Hệ thống lấy mã loại từ trường Mã loại
  2. Hệ thống tạo mới bản ghi số thứ tự dựa trên Mã loại và Công ty
  3. Hệ thống thực hiện tạo bản ghi Loại yêu cầu phê duyệt
- Dữ liệu tự lấy: Mã loại lấy từ trường Mã loại
- Kết quả: sinh Loại yêu cầu phê duyệt ở trạng thái mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Lưu thay đổi
- Kích hoạt: tự động khi lưu thay đổi
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống kiểm tra nếu có giá trị trong trường Mã số thứ tự
  2. Hệ thống cập nhật thông tin cho Mã số thứ tự bao gồm:
     - Tên: lấy từ chuỗi "Sequence" kết hợp với Mã số thứ tự
     - Đệm: 5
     - Tiền tố: Mã số thứ tự
  3. Nếu Loại yêu cầu phê duyệt đã có Mã số thứ tự: hệ thống cập nhật Mã số thứ tự hiện tại với thông tin mới
  4. Nếu Loại yêu cầu phê duyệt chưa có Mã số thứ tự: hệ thống tạo mới Mã số thứ tự với thông tin mới và gán cho Loại yêu cầu phê duyệt
  5. Nếu có thay đổi về Công ty: hệ thống cập nhật Công ty cho Mã số thứ tự hiện tại
- Dữ liệu tự lấy: Mã số thứ tự lấy từ giá trị nhập vào
- Kết quả: Mã số thứ tự được cập nhật; sinh Mã số thứ tự ở trạng thái mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Danh sách người phê duyệt | "An user may not be in the approver list multiple times." | [?] |
| Lưu thay đổi Số lượt phê duyệt tối thiểu, Danh sách người phê duyệt, Phê duyệt của Quản lý trực tiếp, Phê duyệt của Trưởng phòng ban | "Minimum Approval must be equal or superior to the sum of required Approvers." | [?] |
| Lưu thay đổi Duyệt theo trình tự | "Sequential approvals is not allowed for the request type that has optional manager approval." | [?] |
| Lưu thay đổi Duyệt theo trình tự | "Sequential approvals is not allowed for the request type that has optional department manager approval." | [?] |
| Lưu thay đổi Duyệt theo trình tự | "Sequential approvals is not allowed for the request type that has optional chief officer approval." | [?] |
| Lưu thay đổi Duyệt theo trình tự | "Sequential approvals is not allowed for the request type that has optional approvers." | [?] |
| Lưu thay đổi Approved Action, Refused Action | "Invalid python syntax" | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "Minimum approvals must be greater than zero" | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Loại | Khóa khi luôn khóa trên một số màn hình | Không |
| Đề nghị phê duyệt | Không sửa tay | Không |
| Apply for Model? | Khóa khi Configured? | Không |
| Điều kiện lọc | Khóa khi Configured? | Không |
| Model | Khóa khi Configured? | Không |

Thêm và xóa dữ liệu
Người dùng có thể thêm hoặc xóa dữ liệu khi hệ thống không thực hiện chặn hành vi này. Hệ thống kiểm tra các điều kiện sau khi thực hiện thay đổi:
- Người dùng không được xuất hiện trong danh sách phê duyệt nhiều lần.
- Số lượng phê duyệt tối thiểu phải bằng hoặc lớn hơn tổng số người phê duyệt yêu cầu.
- Không cho phép phê duyệt tuần tự đối với loại yêu cầu có phê duyệt quản lý tùy chọn, phê duyệt quản lý bộ phận tùy chọn, phê duyệt sĩ quan trưởng tùy chọn hoặc phê duyệt người phê duyệt tùy chọn.
- Hệ thống kiểm tra cú pháp Python và báo lỗi nếu cú pháp không hợp lệ.

Xóa chứng từ
Hệ thống cho phép xóa chứng từ thông qua phương thức xóa chuẩn của hệ thống.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Mức tin cậy: [?]

### Tự động chạy và thông báo

Hệ thống không có cấu hình chạy tự động cho Loại yêu cầu phê duyệt.

Hệ thống không có hành động tự động cho Loại yêu cầu phê duyệt.

Hệ thống không có gửi email cho Loại yêu cầu phê duyệt.

Hệ thống không có tác động phụ cho Loại yêu cầu phê duyệt.

Hệ thống theo dõi thay đổi cho các trường sau:
- Số lượt phê duyệt tối thiểu
- Duyệt theo trình tự
- Số ngày để Duyệt

## Liên kết phân hệ khác

Mức tin cậy: [?]

### Liên kết phân hệ khác

Hệ thống thực hiện các hành động liên kết với các loại chứng từ khác khi thực hiện các thao tác sau:

Tạo hoặc cập nhật chuỗi số
Khi tạo hoặc chỉnh sửa chứng từ, hệ thống thực hiện tạo hoặc ghi dữ liệu vào Chuỗi số.

Cập nhật dữ liệu mô hình
Khi thực hiện hành động liên quan đến hiển thị, hệ thống thực hiện tạo hoặc ghi dữ liệu vào Dữ liệu mô hình.

> **Lưu ý:** Các loại chứng từ cụ thể và trạng thái phát sinh chưa xác định [?].

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| user | có | - | - | - |
| approval officer | có | - | - | - |
| approval admin | có | có | có | có |

Mức tin cậy: [UI]

Hệ thống áp dụng quyền truy cập dựa trên nhóm người dùng và quy tắc lọc bản ghi. Quyền truy cập được gộp từ quyền của nhóm và các quy tắc bổ sung; các quy tắc toàn cục phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần một quy tắc thỏa mãn.
Hệ thống hỗ trợ đa công ty với trường Công ty trên loại yêu cầu phê duyệt và quy tắc lọc theo công ty đang chọn.
Nhóm người dùng được phân quyền cụ thể:
- Nhóm người dùng cơ bản: Có quyền xem loại yêu cầu phê duyệt.
- Nhóm nhân viên phê duyệt: Có quyền xem loại yêu cầu phê duyệt.
- Nhóm quản trị phê duyệt: Có quyền xem, tạo, chỉnh sửa và xóa loại yêu cầu phê duyệt.
Quy tắc lọc bản ghi áp dụng cho mọi người dùng:
- Chỉ xem loại yêu cầu phê duyệt thuộc công ty đang chọn.
- Chỉ xóa được loại yêu cầu phê duyệt khi chưa được cấu hình.
Quy tắc lọc theo nhóm:
- Nhóm người dùng cơ bản không được xem loại yêu cầu phê duyệt có loại là bảng chấm công.
- Nhóm người dùng bảng chấm công có quyền xem tất cả loại yêu cầu phê duyệt.
Hệ thống hỗ trợ các chức năng vượt phân quyền như tạo, chỉnh sửa, lưu trữ và cấu hình.
Các chức năng khác như tính toán nhu cầu phê duyệt và cập nhật trường tùy chỉnh chưa xác định [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Danh sách người phê duyệt | Danh sách dòng con của chứng từ | Loại phê duyệt: người phê duyệt |
| Đề nghị phê duyệt | Danh sách dòng con của chứng từ | Yêu cầu phê duyệt |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-HC-010 | Hệ thống kiểm tra sự tồn tại của giao diện xem xét duyệt dựa trên tên định danh của giao diện. Nếu không tìm thấy giao diện theo tên định danh, hệ thống sẽ tìm kiếm giao diện có tên chứa chuỗi 'approval_view_' để hỗ trợ các phiên bản cũ hơn 17.0. | Việc giữ lại logic này đảm bảo tính tương thích với các phiên bản cũ và tránh lỗi khi không tìm thị mục. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/approval_request_type.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/hanh_chinh/approval_request_type.md](../../_tech/hanh_chinh/approval_request_type.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
