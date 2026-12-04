---
title: Phân bổ thời gian nghỉ
linh_vuc: Nhân sự & Lương
loai: chung_tu
model: hr.leave.allocation
do_tin_cay: Code+View
cap_nhat: 2026-11-25
---
# Phân bổ thời gian nghỉ

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-25 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Quản lý các phân bổ thời gian nghỉ
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Người quản lý thực hiện phê duyệt hoặc từ chối yêu cầu phân bổ thời gian nghỉ
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Nút Refuse cập nhật trạng thái thành Bị từ chối và gán người phê duyệt là nhân viên hiện tại
- [Chặn chính](#quy-tắc-chặn): Hệ thống báo lỗi khi lưu thay đổi ngày bắt đầu tích lũy lớn hơn ngày kết thúc tích lũy
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Phân bổ thời gian nghỉ: Nhấn nút Từ chối thì hệ thống làm gì?
Cách hỏi khác: Nút Từ chối có tác dụng gì?; Bấm Từ chối thì hệ thống xử lý thế nào?
Hệ thống cập nhật Trạng thái thành Bị từ chối và gán Người phê duyệt là nhân viên hiện tại. Hệ thống tìm các yêu cầu liên kết và thực hiện hành động từ chối cho các yêu cầu đó. Hệ thống cập nhật hoạt động (activity). Xem mục nút bấm và chức năng Refuse.

#### Phân bổ thời gian nghỉ: Tại sao không thể bấm nút Từ chối?
Cách hỏi khác: Tại sao nút Từ chối không hoạt động?; Vì sao không bấm được nút Từ chối?
Hệ thống yêu cầu trạng thái phải là Cần phê duyệt hoặc Đã phê duyệt để thực hiện hành động từ chối. Nếu không thỏa mãn điều kiện này, hệ thống báo lỗi "Allocation request must be confirmed or validated in order to refuse it." Xem mục nút bấm và chức năng Refuse.

#### Phân bổ thời gian nghỉ: Làm thế nào để sửa đổi Ngày bắt đầu và Ngày kết thúc?
Cách hỏi khác: Tại sao không sửa được Ngày bắt đầu?; Làm sao để chỉnh sửa Ngày kết thúc?
Hệ thống khóa chỉnh sửa các trường này khi trạng thái khác Cần phê duyệt hoặc khi Loại phân bổ là Accrual Allocation. Xem mục Sửa và xóa theo trạng thái.

#### Làm thế nào để xóa một bản ghi Phân bổ thời gian nghỉ?
Cách hỏi khác: Làm sao để xóa chứng từ?; Tại sao không xóa được bản ghi?
Hệ thống không cho phép lưu trữ (archive) nếu chứng từ đang ở trạng thái Cần phê duyệt hoặc Đã phê duyệt. Xem mục Sửa và xóa theo trạng thái.

#### Phân bổ thời gian nghỉ: Làm thế nào để sửa đổi Loại ngày nghỉ?
Cách hỏi khác: Tại sao không sửa được Loại ngày nghỉ?; Làm sao để thay đổi Loại ngày nghỉ?
Hệ thống khóa chỉnh sửa trường này khi bản ghi ở trạng thái Đã phê duyệt hoặc Bị từ chối. Xem mục Sửa và xóa theo trạng thái.

#### Phân bổ thời gian nghỉ: Làm thế nào để sửa đổi Nhân viên?
Cách hỏi khác: Tại sao không sửa được Nhân viên?; Làm sao để thay đổi Nhân viên?
Hệ thống khóa chỉnh sửa trường này khi bản ghi ở trạng thái Bị từ chối hoặc Đã phê duyệt. Xem mục Sửa và xóa theo trạng trị.

#### Phân bổ thời gian nghỉ: Trường Mô tả phân bổ được lấy từ đâu?
Cách hỏi khác: Mô tả phân bổ tự động điền từ đâu?; Mô tả phân bổ lấy từ đâu?
Trường này mặc định tính lúc tạo mới.
Xem mục Tự động điền.

#### Phân bổ thời gian nghỉ: Trường Số ngày được lấy từ đâu?
Cách hỏi khác: Số ngày tự động điền từ đâu?; Số ngày lấy từ đâu?
Trường này mặc định là 1 và tự tính từ Loại ngày nghỉ, Loại phân bổ, Khoảng thời gian (giờ), Khoảng thời gian (ngày).
Ví dụ: Nếu hệ thống quy định Loại ngày nghỉ là 2 ngày, Số ngày sẽ được tự động điền là 2.
Xem mục Tự động điền.

#### Phân bổ thời gian nghỉ: Trường Loại ngày nghỉ được lấy từ đâu?
Cách hỏi khác: Loại ngày nghỉ tự động điền từ đâu?; Loại ngày nghỉ lấy từ đâu?
Trường này mặc định lấy từ Trạng thái nghỉ mặc định và tự tính từ Kế hoạch tích lũy (có lưu).
Xem mục Tự động điền.

#### Phân bổ thời gian nghỉ: Trường Ngày bắt đầu được lấy từ đâu?
Cách hỏi khác: Ngày bắt đầu tự động điền từ đâu?; Ngày bắt đầu lấy từ đâu?
Trường này mặc định lấy từ ngày hiện tại (fields.Date.context_today).
Xem mục Tự động điền.

#### Phân bổ thời gian nghỉ: Trường Ngày bắt đầu tích lũy được lấy từ đâu?
Cách hỏi khác: Ngày bắt đầu tích lũy tự động điền từ đâu?; Ngày bắt đầu tích lũy lấy từ đâu?
Trường này mặc định lấy từ ngày hiện tại (fields.Date.context_today).
Xem mục Tự động điền.

#### Phân bổ thời gian nghỉ: Ai có quyền thực hiện các thao tác trên hệ thống?
Cách hỏi khác: Ai được phép làm các thao tác này?; Quyền hạn thực hiện như thế nào?
Nhóm Quản trị viên có quyền xem toàn bộ dữ liệu không giới hạn. Nhóm Người dùng có quyền xem và chỉnh sửa dữ liệu của chính họ hoặc các bản ghi thuộc quyền quản lý của họ. Nhóm Người dùng cơ bản có quyền xem và thực hiện một số thao tác nhất định trên bản ghi của chính họ.
Xem mục Phân quyền.

## Cấu hình trước khi dùng

Truy cập đường dẫn Time Off ‣ Management ‣ Allocations để quản lý các phân bổ thời gian nghỉ.

Các danh mục cần khai báo trước bao gồm:
* Loại ngày nghỉ
* Nhân viên
* Company Mode
* Bộ phận
* Từ khóa nhân sự
* Kế hoạch tích lũy

Các tham số cần bật:
* Time Off Packages yêu cầu cấu hình mặc định cho Loại phân bổ là accrual và Loại ngày nghỉ là category.

Cách cấp số chứng từ: không có.

## Quy trình

Cần phê duyệt -> Đã phê duyệt / Bị từ chối

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Cần phê duyệt | Đã phê duyệt | Xác nhận | - | - |
| Cần phê duyệt | Bị từ chối | Từ chối | - | Trạng thái không thuộc (Cần phê duyệt, Đã phê duyệt) |
| - | - | Xác nhận | - | luôn |
| - | - | Từ chối | - | luôn |

Các bước chính của chức năng:
1. Tạo và gửi yêu cầu Phân bổ thời gian nghỉ với trạng thái Cần phê duyệt.
2. Người quản lý thực hiện phê duyệt hoặc từ chối yêu cầu.
3. Hệ thống cập nhật trạng thái tương ứng sau khi thực hiện hành động.

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới Phân bổ thời gian nghỉ
1. Truy cập menu Allocations hoặc My Allocations.
2. Chọn tạo mới chứng từ Phân bổ thời gian nghỉ.
3. Nhập các thông tin bắt buộc:
    - Ngày bắt đầu
    - Loại ngày nghỉ
    - Phương thức phân bổ
    - Loại phân bổ
4. Nhấn nút Xác nhận để lưu bản ghi.
5. Nhấn nút Từ chối để từ chối bản ghi.
Kết quả: Hệ thống tạo mới bản ghi Phân bổ thời gian nghỉ với các thông tin cơ bản.

### Xác nhận Phân bổ thời gian nghỉ
1. Chọn bản ghi cần xác nhận.
2. Nhấn nút Xác nhận.
Kết quả: Trạng thái bản ghi chuyển sang Đã phê duyệt.

### Từ chối Phân bổ thời gian nghỉ
1. Chọn bản ghi cần từ chối.
2. Nhấn nút Từ chối.
Kết quả: Bản ghi được chuyển sang trạng thái từ chối.

> **Lưu ý:** Nút **Từ chối** chỉ hiển thị khi trạng thái bản ghi không thuộc **Cần phê duyệt** hoặc **Đã phê duyệt**.

## Kịch bản minh họa

Mức tin cậy: [Code]

### Kịch bản từ chối yêu cầu phân bổ thời gian nghỉ

Người dùng tạo yêu cầu Phân bổ thời gian nghỉ với trạng thái Cần phê duyệt. Người quản lý thực hiện nhấn nút Từ chối.

Hệ thống kiểm tra trạng thái hiện tại của chứng từ. Nếu trạng thái không phải là Cần phê duyệt hoặc Đã phê duyệt, hệ thống báo lỗi "Allocation request must be confirmed or validated in order to refuse it."

Khi nút Từ chối được kích hoạt:
1. Hệ thống cập nhật Trạng thái thành Bị từ chối.
2. Hệ thống tự động gán Người phê duyệt là nhân viên hiện tại.
3. Hệ thống tìm các yêu cầu liên kết và thực hiện hành động từ chối cho các yêu cầu đó.
4. Hệ thống cập nhật hoạt động.

Kết quả: Trạng thái chứng từ chuyển sang Bị từ chối. Hệ thống ghi nhận bút toán Nợ/Có dựa trên các trường cấu hình.

> **Lưu ý:** Hành động này không thể hoàn tác.

### Kịch bản phê duyệt yêu cầu phân bổ thời gian nghỉ

Người dùng tạo yêu cầu Phân bổ thời gian nghỉ với trạng thái Cần phê duyệt. Người quản lý thực hiện nhấn nút Xác nhận.

Khi nút Xác nhận được kích hoạt:
1. Hệ thống cập nhật trạng thái thành Đã phê duyệt.
2. Hệ thống cập nhật Người phê duyệt là nhân viên của người dùng hiện tại.
3. Hệ thống thực hiện tạo các phiếu con.
4. Hệ thống cập nhật hoạt động.

Kết quả: Trạng thái chứng từ chuyển sang Đã phê duyệt. Hệ thống sinh các phiếu con và ghi nhận bút toán Nợ/Có dựa trên các trường cấu hình.

> **Lưu ý:** Hành động này không thể hoàn tác.

Số liệu minh họa:
- Trạng thái ban đầu: Cần phê duyệt.
- Người phê duyệt: Nhân viên hiện tại.
- Bút toán: Ghi nhận theo các trường cấu hình trên hệ thống.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (40 trường); 7 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Mô tả | Description | Mô tả | Chuẩn Odoo |
| Mô tả kèm hiệu lực | Description with validity | - | Chuẩn Odoo |
| Mô tả phân bổ | Allocation Description | - | Chuẩn bị ghi đè |
| Trạng thái | Status | The status is set to 'To Submit', when an allocation request is created. The status is 'To Approve', when an allocation request is confirmed by user. The status is 'Rejected', when an allocation request is rejected by manager. The status is 'Approved', when an allocation request is approved by manager. | Chuẩn bị ghi đè |
| Ngày bắt đầu | Start Date | The Start Date for the effective allocation period. | Chuẩn bị ghi đè |
| Ngày kết thúc | End Date | The End Date for the effective allocation period. | Chuẩn bị ghi đè |
| Loại ngày nghỉ | Time Off Type | - | Chuẩn Odoo |
| Nhân viên | Employee | - | Chuẩn Odoo |
| Nhân viên đang hoạt động | Active Employee | - | Chuẩn Odoo |
| Lý do | Reasons | - | Chuẩn Odoo |
| Số ngày | Number of Days | Duration in days. Reference field to use when necessary. | Chuẩn Odoo |
| Khoảng thời gian (ngày) | Duration (days) | For an Accrual Allocation, this field contains the theorical amount of time given to the employee, due to a previous start date, on the first run of the plan. This can be manually edited. | Chuẩn Odoo |
| Khoảng thời gian (giờ) | Duration (hours) | For an Accrual Allocation, this field contains the theorical amount of time given to the employee, due to a previous start date, on the first run of the plan. This can be manually edited. | Chuẩn Odoo |
| Phân bổ (ngày/giờ) | Allocated (Days/Hours) | Field allowing to see the allocation duration in days or hours depending on the type_request_unit | Chuẩn Odoo |
| Có thể phê duyệt | Can Approve | - | Chuẩn Odoo |
| Type Request Unit | Type Request Unit | - | Chuẩn Odoo |
| Phương thức phân bổ | Allocation Mode | Allow to create requests in batchs: - By Employee: for a specific employee - By Company: all employees of the specified company - By Department: all employees of the specified department - By Employee Tag: all employees of the specific employee group category | Chuẩn bị ghi đè |
| Nhân viên | Employees | - | Chuẩn Odoo |
| Nhiều nhân viên | Multi Employee | Holds whether this allocation concerns more than 1 employee | Chuẩn Odoo |
| Company Mode | Company Mode | - | Chuẩn Odoo |
| Bộ phận | Department | - | Chuẩn Odoo |
| Từ khóa nhân sự | Time Off Group | - | Chuẩn bị ghi đè |
| Ngày phân bổ tích lũy cuối cùng | Date of the last accrual allocation | - | Chuẩn Odoo |
| Ngày phân bổ cộng dồn tiếp theo | Date of the next accrual allocation | - | Chuẩn Odoo |
| Đã tích lũy | Already Accrued | - | Chuẩn Odoo |
| Loại phân bổ | Allocation Type | - | Chuẩn Odoo |
| Là Người phụ trách | Is Officer | - | Chuẩn Odoo |
| Kế hoạch tích lũy | Accrual Plan Id | - | Chuẩn Odoo |
| Max Leaves | Max Leaves | - | Chuẩn Odoo |
| Đơn nghỉ phép đã nhận | Time off Taken | - | Chuẩn Odoo |
| Kế hoạch tích lũy hiện có | Accrual Plan Available | - | Chuẩn Odoo |
| Ngày bắt đầu tích lũy | Accrual Date Start | The date start for the auto-allocation period. | Tùy chỉnh Xboss |
| Ngày kết thúc tích lũy | Accrual Date End | The date end for the auto-allocation period. | Tùy chỉnh Xboss |
| Vượt qua thử việc | Passed Probation | - | Tùy chỉnh Xboss |
| Tích lũy cuối | Actual Lastcall | - | Tùy chỉnh Xboss |
| Ngày chuyển cuối cùng | Last Executed Carryover Date | - | Tùy chỉnh Xboss |
| Ngày phép chuyển sang | Expiring Carryover Days | - | Tùy chỉnh Xboss |
| Ngày hết hạn chuyển tiếp | Carried over days expiration date | - | Tùy chỉnh Xboss |
| Số ngày phép tích lũy hàng năm | Yearly Accrued Amount | - | Tùy chỉnh Xboss |
| Allocation Code | Allocation Code | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Mô tả | Tự tính | tự tính từ Uid, Loại ngày nghỉ | - | Khóa khi luôn khóa trên một số màn hình |
| Mô tả kèm hiệu lực | Tự tính | tự tính từ Mô tả, Ngày bắt đầu, Ngày kết thúc | - | Luôn sửa được |
| Mô tả phân bổ | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc trên màn hình | Khóa khi Trạng thái khác Cần phê duyệt |
| Trạng thái | Hệ thống điền | mặc định Cần phê duyệt | - | Không sửa tay |
| Ngày bắt đầu | Người dùng nhập | mặc định fields.Date.context_today | Luôn bắt buộc | Khóa khi luôn khóa trên một số màn hình hoặc Loại phân bổ là Accrual Allocation và Trạng thái khác Cần phê duyệt |
| Ngày kết thúc | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình hoặc Loại phân bổ là Accrual Allocation và Trạng thái khác Cần phê duyệt |
| Loại ngày nghỉ | Tự tính | mặc định _default_holiday_status_id; tự tính từ Kế hoạch tích lũy (có lưu) | Luôn bắt buộc | Khóa khi Trạng thái là Đã phê duyệt hoặc Trạng thái thuộc [Bị từ chối, Đã phê duyệt, validate1] |
| Nhân viên | Tự tính | gán thêm khi lưu mới; tự tính từ Nhân viên, Loại phân bổ, Kế hoạch tích lũy, Nhân viên (có lưu) | - | Khóa khi Trạng thái thuộc [Bị từ chối, Đã phê duyệt] hoặc luôn khóa trên một số màn hình |
| Nhân viên đang hoạt động | Tự lấy | lấy từ Nhân viên | - | Không sửa tay (tự tính hoặc tự lấy) |
| Lý do | Người dùng nhập | - | - | Khóa khi Trạng thái không thuộc [Cần phê duyệt] |
| Số ngày | Tự tính | mặc định 1; tự tính từ Loại ngày nghỉ, Loại phân bổ, Khoảng thời gian (giờ), Khoảng thời gian (ngày) (có lưu) | - | Luôn sửa được |
| Khoảng thời gian (ngày) | Tự tính | tự tính từ Số ngày | - | Khóa khi Là Người phụ trách khác đúng và Trạng thái không thuộc (draft, Cần phê duyệt) hoặc Trạng thái thuộc [Đã phê duyệt, Bị từ chối] |
| Khoảng thời gian (giờ) | Tự tính | tự tính từ Số ngày, Loại ngày nghỉ, Nhân viên, Phương thức phân bổ | - | Khóa khi Là Người phụ trách khác đúng và Trạng thái không thuộc (draft, Cần phê duyệt) hoặc Trạng thái thuộc [Đã phê duyệt, Bị từ chối] |
| Phân bổ (ngày/giờ) | Tự tính | tự tính từ Khoảng thời gian (giờ), Khoảng thời gian (ngày) | - | Luôn sửa được |
| Có thể phê duyệt | Tự tính | tự tính từ Trạng thái, Nhân viên, Bộ phận | - | Luôn sửa được |
| Type Request Unit | Tự tính | tự tính từ Loại phân bổ, Loại ngày nghỉ, Kế hoạch tích lũy | - | Luôn sửa được |
| Phương thức phân bổ | Người dùng nhập | mặc định Theo nhân viên; mặc định theo màn hình hoặc nút mở chứng từ; điền khi đổi Loại phân bổ | Luôn bắt buộc | Khóa khi Trạng thái không thuộc [Cần phê duyệt] |
| Nhân viên | Tự tính | tự tính từ Phương thức phân bổ (có lưu) | Khi Phương thức phân bổ là Theo nhân viên và Trạng thái là Cần phê duyệt | Khóa khi Trạng thái thuộc [Bị từ chối, Đã phê duyệt] |
| Nhiều nhân viên | Tự tính | tự tính từ Nhân viên, Loại phân bổ, Kế hoạch tích lũy, Nhân viên (có lưu) | - | Luôn sửa được |
| Company Mode | Tự tính | tự tính từ Phương thức phân bổ (có lưu) | Khi Phương thức phân bổ là Bởi công ty | Khóa khi Trạng thái thuộc [Bị từ chối, Đã phê duyệt] |
| Bộ phận | Tự tính | gán thêm khi lưu mới; tự tính từ Phương thức phân bổ, Nhân viên (có lưu) | Khi Phương thức phân bổ là Theo Phòng/Ban | Khóa khi Trạng thái không thuộc [Cần phê duyệt] |
| Từ khóa nhân sự | Tự tính | tự tính từ Phương thức phân bổ (có lưu) | Khi Phương thức phân bổ là Theo Tag Nhân viên | Khóa khi Trạng thái thuộc [Bị từ chối, Đã phê duyệt] |
| Ngày phân bổ tích lũy cuối cùng | Hệ thống điền | - | - | Không sửa tay |
| Ngày phân bổ cộng dồn tiếp theo | Hệ thống điền | mặc định False | - | Không sửa tay |
| Đã tích lũy | Người dùng nhập | điền khi đổi Ngày bắt đầu, Kế hoạch tích lũy, Ngày kết thúc | - | Luôn sửa được |
| Loại phân bổ | Hệ thống điền | mặc định Regular Allocation; mặc định theo màn hình hoặc nút mở chứng từ | Luôn bắt buộc | Không sửa tay |
| Là Người phụ trách | Tự tính | tự tính từ Uid, Loại phân bổ | - | Luôn sửa được |
| Kế hoạch tích lũy | Tự tính | tự tính từ Loại ngày nghỉ, Loại phân bổ, Khoảng thời gian (giờ), Khoảng thời gian (ngày) (có lưu) | Khi Loại phân bổ là Accrual Allocation | Khóa khi không Là Người phụ trách hoặc Trạng thái là Đã phê duyệt hoặc Trạng thái thuộc [Đã phê duyệt, Bị từ chối] |
| Max Leaves | Tự tính | tự tính từ Nhân viên, Loại ngày nghỉ | - | Luôn sửa được |
| Đơn nghỉ phép đã nhận | Tự tính | tự tính từ Nhân viên, Loại ngày nghỉ | - | Luôn sửa được |
| Kế hoạch tích lũy hiện có | Tự tính | tự tính từ Kế hoạch tích lũy | - | Luôn sửa được |
| Ngày bắt đầu tích lũy | Người dùng nhập | mặc định fields.Date.context_today | - | Luôn sửa được |
| Ngày kết thúc tích lũy | Người dùng nhập | - | - | Luôn sửa được |
| Vượt qua thử việc | Người dùng nhập | mặc định False | - | Khóa khi Trạng thái thuộc [Đã phê duyệt, Bị từ chối] |
| Tích lũy cuối | Người dùng nhập | - | - | Luôn sửa được |
| Ngày chuyển cuối cùng | Người dùng nhập | - | - | Luôn sửa được |
| Ngày phép chuyển sang | Người dùng nhập | điền khi đổi Ngày bắt đầu, Kế hoạch tích lũy, Ngày kết thúc | - | Luôn sửa được |
| Ngày hết hạn chuyển tiếp | Người dùng nhập | điền khi đổi Ngày bắt đầu, Kế hoạch tích lũy, Ngày kết thúc | - | Luôn sửa được |
| Số ngày phép tích lũy hàng năm | Người dùng nhập | - | - | Luôn sửa được |
| Allocation Code | Người dùng nhập | - | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Trạng thái:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Cần phê duyệt | - |
| Bị từ chối | - |
| Đã phê duyệt | - |

Giá trị của Type Request Unit:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Giờ | - |
| Nửa ngày | - |
| Ngày | - |

Giá trị của Phương thức phân bổ:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Theo nhân viên | - |
| Bởi công ty | - |
| Theo Phòng/Ban | - |
| Theo Tag Nhân viên | - |

Giá trị của Loại phân bổ:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Regular Allocation | - |
| Accrual Allocation | - |

## Giá trị tự động điền

Lúc tạo mới:
- Đang hoạt động: mặc định True
- Mô tả phân bổ: mặc định tính lúc tạo mới [Code]
- Trạng thái: mặc định Cần phê duyệt
- Ngày bắt đầu: mặc định fields.Date.context_today
- Loại ngày nghỉ: mặc định _default_holiday_status_id; tự tính từ Kế hoạch tích lũy (có lưu)
- Số ngày: mặc định 1; tự tính từ Loại ngày nghỉ, Loại phân bổ, Khoảng thời gian (giờ), Khoảng thời gian (ngày) (có lưu)
- Phương thức phân bổ: mặc định Theo nhân viên; mặc định theo màn hình hoặc nút mở chứng từ; điền khi đổi Loại phân bổ
- Ngày phân bổ cộng dồn tiếp theo: mặc định False
- Loại phân bổ: mặc định Regular Allocation; mặc định theo màn hình hoặc nút mở chứng từ
- Ngày bắt đầu tích lũy: mặc định fields.Date.context_today
- Vượt qua thử việc: mặc định False

Khi chọn hoặc đổi trường trên form:
- Khi đổi Loại phân bổ: hệ thống điền Phương thức phân bổ
- Khi đổi Ngày bắt đầu, Kế hoạch tích lũy, Ngày kết thúc, Nhân viên: hệ thống điền Đã tích lũy, Ngày hết hạn chuyển tiếp, Ngày phép chuyển sang

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Loại ngày nghỉ, Số ngày, Bộ phận (gán thêm khi lưu mới), Bộ phận, Nhân viên (gán thêm khi lưu mới), Nhân viên, Quản lý, Nhiều nhân viên, Company Mode, Từ khóa nhân sự, Kế hoạch tích lũy

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Validate | ẩn khi Trạng thái là Đã phê duyệt | - | Chuẩn Odoo | có |
| Refuse | ẩn khi không Có thể phê duyệt hoặc Trạng thái không thuộc (Cần phê duyệt, Đã phê duyệt) | - | Chuẩn Odoo | có |
| action_validate | luôn hiện | - | Chuẩn Odoo | có |
| action_refuse | luôn hiện | - | Chuẩn Odoo | có |

#### Refuse
- Kích hoạt: nút Refuse trên Phân bổ thời gian nghỉ
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái phải là Cần phê duyệt hoặc Đã phê duyệt. Thiếu thì hệ thống báo "Allocation request must be confirmed or validated in order to refuse it."
- Các bước xử lý:
  1. Hệ thống cập nhật Trạng thái thành Bị từ chối và gán Người phê duyệt là nhân viên hiện tại.
  2. Hệ thống tìm các yêu cầu liên kết và thực hiện hành động từ chối cho các yêu cầu đó.
  3. Hệ thống cập nhật hoạt động (activity).
- Dữ liệu tự lấy: Người phê duyệt lấy từ nhân viên hiện tại
- Kết quả: Trạng thái đổi thành Bị từ chối; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: cập nhật hoạt động (activity)
- Hoàn tác: không hoàn tác được

#### Validate
- Kích hoạt: nút Validate trên Phân bổ thời gian nghỉ
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái là Đã phê duyệt.
- Các bước xử lý:
  1. Cập nhật trạng thái thành Đã phê duyệt
  2. Cập nhật người phê duyệt là nhân viên của người dùng hiện tại
  3. Thực hiện tạo các phiếu con
  4. Cập nhật hoạt động
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trạng thái đổi thành Đã phê duyệt; sinh các phiếu con; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Ngày bắt đầu tích lũy, Ngày kết thúc tích lũy | "Accrual Date Start must be smaller than Accrual Date End" | [?] |
| Lưu thay đổi Ngày bắt đầu, Ngày kết thúc | "Start Date must be smaller than End Date" | [?] |
| Lưu thay đổi Ngày bắt đầu, Ngày kết thúc | "The Start Date of the Validity Period must be anterior to the End Date." | [?] |
| Lưu | "You cannot delete an allocation request which is in %s state." | [?] |
| Lưu | "You cannot delete an allocation request which has some validated leaves." | [?] |
| Bấm nút Refuse | "Allocation request must be confirmed or validated in order to refuse it." | [?] |
| Bấm nút action_refuse | "Allocation request must be confirmed or validated in order to refuse it." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "The employee, department, company or employee category of this request is missing. Please make sure that your user login is linked to an employee." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "The duration must be greater than 0." | [?] |

## Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Mô tả | Khóa khi luôn khóa trên một số màn hình | - |
| Mô tả phân bổ | Khác Cần phê duyệt | Khóa |
| Trạng thái | - | Không sửa tay |
| Ngày bắt đầu | Khác Cần phê duyệt hoặc Loại phân bổ là Accrual Allocation và luôn khóa trên một số màn hình | Khóa |
| Ngày kết thúc | Khác Cần phê duyệt hoặc Loại phân bổ là Accrual Allocation và luôn khóa trên một số màn hình | Khóa |
| Loại ngày nghỉ | Đã phê duyệt hoặc Bị từ chối | Khóa |
| Nhân viên | Bị từ chối, Đã phê duyệt hoặc luôn khóa trên một số màn hình | Khóa |
| Nhân viên đang hoạt động | - | Không sửa tay (tự tính hoặc tự lấy) |
| Lý do | Khác Cần phê duyệt | Khóa |
| Khoảng thời gian (ngày) | Là Người phụ trách khác đúng và không thuộc (draft, Cần phê duyệt) hoặc thuộc [Đã phê duyệt, Bị từ chối] | Khóa |
| Khoảng thời gian (giờ) | Là Người phụ trách khác đúng và không thuộc (draft, Cần phê duyệt) hoặc thuộc [Đã phê duyệt, Bị từ chối] | Khóa |
| Phương thức phân bổ | Khác Cần phê duyệt | Khóa |
| Nhân viên | Bị từ chối, Đã phê duyệt | Khóa |
| Company Mode | Bị từ chối, Đã phê duyệt | Khóa |
| Bộ phận | Khác Cần phê duyệt | Khóa |
| Từ khóa nhân sự | Bị từ chối, Đã phê duyệt | Khóa |
| Ngày phân bổ tích lũy cuối cùng | - | Không sửa tay |
| Ngày phân bổ cộng dồn tiếp theo | - | Không sửa tay |
| Loại phân bổ | - | Không sửa tay |
| Kế hoạch tích lũy | Không Là Người phụ trách hoặc Đã phê duyệt hoặc thuộc [Đã phê duyệt, Bị từ chối] | Khóa |
| Vượt qua thử việc | Đã phê duyệt, Bị từ chối | Khóa |

Thông tin thêm và xóa:
*   Thêm mới: Chưa xác định [?]
*   Xóa chứng từ: Không được phép lưu trữ (archive) nếu chứng từ đang ở trạng thái Cần phê duyệt hoặc Đã phê duyệt.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Mức tin cậy: [Code]

### Tự động chạy và thông báo

Hệ thống thực hiện cập nhật số lượng thời gian nghỉ thông qua tác vụ tự động định kỳ.

Cấu hình chạy tự động
- Tên nghiệp vụ: Accrual Time Off: Updates the number of time off.
- Tần suất: 1 ngày.
- Trạng thái hoạt động: theo cấu hình khi cài [?].
- Bản ghi tác động: không có.
- Hành động: Cập nhật số lượng thời gian nghỉ.
- Xử lý lỗi: không có.

Hành động tự động
Hệ thống có hành động phê duyệt phân bổ. Hành động này thực thi khi có bản ghi được chọn.

Theo dõi thay đổi
Hệ thống ghi lại lịch sử thay đổi cho các trường sau:
- Trạng thái
- Ngày bắt đầu
- Ngày kết thúc
- Nhân viên
- Số ngày
- Kế hoạch tích lũy
- Ngày bắt đầu tích lũy
- Ngày kết thúc tích lũy

## Liên kết phân hệ khác

Khi thực hiện hành động trên chứng từ Phân bổ thời gian nghỉ, hệ thống thực hiện các liên kết sau:

### Liên kết với Việc cần làm
Hệ thống cập nhật Việc cần làm khi có sự thay đổi liên quan đến hoạt động.

### Liên kết với Phân bổ thời gian nghỉ
Hệ thống tạo hoặc ghi dữ liệu vào Phân bổ thời gian nghỉ khi thực hiện hành động xác thực tạo các mục con.

Chưa xác định [?] các chứng từ phát sinh sang kế toán, kho, dự án hoặc lương từ dữ kiện được cung cấp.

## Báo cáo liên quan

Mức tin cậy: [?]

### Báo cáo liên quan

#### Tổng hợp thời gian nghỉ
*   Đường dẫn truy cập: Không có.
*   Quyền xem: Không có.
*   Tham số lọc: Không có.
*   Nguồn dữ liệu và điều kiện chọn dòng: Không có.
*   Định dạng: PDF.
*   Khổ giấy: Không có.
*   In nhiều bản ghi: Không có.
*   Ngôn ngữ in: Không có.
*   Lưu bản in thành tệp đính kèm: Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Administrator | có | có | có | có |
| Officer: Manage all requests | có | có | có | có |
| user | có | có | có | có |
| user | có | - | - | - |

Hệ thống áp dụng quy tắc lọc bản ghi để đảm bảo người dùng chỉ thấy dữ liệu thuộc quyền hạn của mình. Quy tắc này áp dụng cho mọi người dựa trên nhóm quyền hạn được gán. Hệ thống gộp quyền truy cập từ các nhóm và quy tắc lọc dữ liệu: các quy tắc toàn cục phải thỏa mãn đồng thời, trong khi các quy tắc nhóm chỉ cần thỏa mãn một trong số đó. Đối với dữ liệu đa công ty, hệ thống kiểm tra các trường liên quan đến công ty và áp dụng quy tắc lọc để giới hạn dữ liệu theo công ty đang chọn. Các trường, nút và menu sẽ bị ẩn hoặc hiển thị dựa trên nhóm quyền hạn của người dùng. Hệ thống có các chức năng chạy quyền hệ thống để thực hiện các tác vụ vượt phân quyền.

Nhóm Quản trị viên có quyền xem toàn bộ dữ liệu không giới hạn. Nhóm Người dùng có quyền xem và chỉnh sửa dữ liệu của chính họ hoặc các bản ghi thuộc quyền quản lý của họ. Nhóm Người dùng cơ bản có quyền xem và thực hiện một số thao tác nhất định trên bản ghi của chính họ.

> **Lưu ý:** Các chức năng chạy quyền hệ thống bao gồm tính toán mô tả, cập nhật hoạt động và đăng ký tin nhắn.

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Đơn liên kết | Danh sách dòng con của chứng từ | Phân bổ thời gian nghỉ |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-H-009 | Trường Mã phân bổ không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/HCM/hr_leave_allocation.md#trường) | Giữ nguyên. |
| HT-H-010 | Hệ thống có chứa các dòng chú thích TODO hoặc FIXME và lệnh in dữ liệu trong mã nguồn. | Việc tồn tại các dòng chú thích này không ảnh hưởng đến nghiệp vụ và tính năng của hệ thống. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/HCM/hr_leave_allocation.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là các ghi chú của lập trình viên. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/HCM/hr_leave_allocation.md](../../_tech/HCM/hr_leave_allocation.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
