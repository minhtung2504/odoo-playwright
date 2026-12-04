---
title: Kỷ luật
linh_vuc: Nhân sự & Lương
loai: chung_tu
model: hr.discipline
do_tin_cay: Code+View
cap_nhat: 2026-11-26
---
# Kỷ luật

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-26 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ Kỷ luật dùng để quản lý các vi phạm và hình thức kỷ luật của nhân viên.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Người dùng tạo bản ghi Kỷ luật, nhấn Submit để gửi duyệt, sau đó thực hiện xác nhận và phê duyệt.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Nút Submit chuyển trạng thái sang chờ xác nhận và cập nhật hoạt động cho quản lý.
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Kỷ luật: Tại sao không thể xóa bản ghi Kỷ luật này?
Cách hỏi khác: Lỗi xóa kỷ luật; Không xóa được
Hệ thống chỉ cho phép xóa bản ghi Kỷ luật khi bản ghi đang ở trạng thái Dự thảo. Nếu trạng thái khác với dự thảo, hệ thống báo lỗi "Cannot delete descipline not in draft". Xem mục Xóa.

#### Kỷ luật: Nút Confirm có tác dụng gì?
Cách hỏi khác: Nút xác nhận; Confirm làm gì
Nút Confirm dùng để xác nhận nội dung Kỷ luật và chuyển trạng thái bản ghi sang trạng thái chờ phê duyệt. Điều kiện là trạng thái hiện tại của bản ghi không thuộc trạng thái chờ phê duyệt. Xem mục Confirm.

#### Kỷ luật: Làm thế nào để hủy bỏ một bản ghi Kỷ luật?
Cách hỏi khác: Hủy kỷ luật; Nút Cancel
Người dùng nhấn nút Cancel để chuyển trạng thái bản ghi sang trạng thái hủy. Điều kiện là bản ghi hiện tại không thuộc các trạng thái chờ xác nhận, chờ phê duyệt hoặc đã xác thực. Xem mục Cancel.

#### Kỷ luật: Tại sao hệ thống báo lỗi khi tạo mới bản ghi?
Cách hỏi khác: Lỗi tạo mới; Không tạo được
Hệ thống ngăn chặn việc tạo mới nếu bản ghi đang ở trạng thái xác nhận. Hệ thống báo lỗi "Cannot create a discipline with validated status. A discipline need confirm to become validate". Xem mục Tạo mới.

#### Kỷ luật: Nút Approve dùng để làm gì?
Cách hỏi khác: Nút phê duyệt; Approve
Nút Approve dùng để phê duyệt Kỷ luật và chuyển trạng thái bản ghi sang trạng thái phê duyệt. Điều kiện là trạng thái hiện tại của bản ghi không thuộc trạng thái chờ phê duyệt. Xem mục Approve.

#### Kỷ luật: Làm thế nào để xác nhận bản ghi Kỷ luật?
Cách hỏi khác: Cách xác nhận kỷ luật; xác nhận chứng từ kỷ luật
Người dùng mở bản ghi Kỷ luật cần xác nhận và nhấn nút Confirm. Hệ thống sẽ chuyển trạng thái bản ghi sang trạng thái xác nhận.
Xem mục Xác nhận

#### Kỷ luật: Làm thế nào để phê duyệt bản ghi Kỷ luật?
Cách hỏi khác: Cách phê duyệt kỷ luật; phê duyệt chứng từ kỷ luật
Người dùng mở bản ghi Kỷ luật cần phê duyệt và nhấn nút Approve. Hệ thống sẽ chuyển trạng thái bản ghi sang trạng thái phê duyệt.
Xem mục Phê duyệt

#### Kỷ luật: Làm thế nào để hủy bỏ một bản ghi Kỷ luật?
Cách hỏi khác: Cách hủy kỷ luật; hủy bỏ chứng từ kỷ luật
Người dùng mở bản ghi Kỷ luật cần hủy và nhấn nút Cancel. Hệ thống sẽ chuyển trạng thái bản ghi sang trạng thái hủy.
Xem mục Hủy

#### Kỷ luật: Làm thế nào để đưa bản ghi Kỷ luật về trạng thái dự thảo?
Cách hỏi khác: Đưa kỷ luật về bản nháp; đưa bản ghi về dự thảo
Người dùng mở bản ghi Kỷ luật cần đưa về dự thảo và nhấn nút Set to Draft. Hệ thống sẽ chuyển trạng thái bản ghi về trạng thái dự thảo.
Xem mục Đưa về dự thảo

#### Kỷ luật: Những trường nào tự động điền khi tạo mới?
Cách hỏi khác: Trường nào tự động điền khi tạo mới kỷ luật?
Các trường tự động điền bao gồm: Các tiểu bang mặc định là draft, Công ty và Ngày vi phạm được tính lúc tạo mới, Phán quyết mặc định là guilty, Tùy chọn mặc định là fix_amount và điền khi đổi Hình thức kỷ luật.
Xem mục Giá trị tự động điền

#### Kỷ luật: Những trường nào tự động cập nhật khi thay đổi thông tin?
Cách hỏi khác: Thay đổi thông tin thì trường nào tự cập nhật?
Khi đổi Hình thức kỷ luật, hệ thống điền Trừ lương, Tùy chọn, Số tiền, Dựa trên, Ngày. Khi đổi Công ty, hệ thống điền Bộ phận, Nhân viên, Chức vụ. Khi đổi Nhân viên, hệ thống điền Bộ phận, Chức vụ, Quản lý.
Xem mục Giá trị tự động điền

#### Kỷ luật: Ai có quyền thực hiện các thao tác trên hệ thống?
Cách hỏi khác: Ai được phép làm kỷ luật?; phân quyền kỷ luật
Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Người dùng cơ bản chỉ có quyền xem và chỉnh sửa các bản ghi mà họ là chủ sở hữu hoặc có quan hệ quản lý trực tiếp. Nhóm Người dùng kỷ luật có quyền xem, tạo, chỉnh sửa và xóa bản ghi nhưng bị giới hạn bởi các quy tắc lọc cụ thể.
Xem mục Phân quyền

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập menu Nhân viên ‣ Kỷ luật để thực hiện các thiết lập ban đầu.

Các danh mục cần khai báo trước bao gồm:
*   Nhân viên
*   Công ty
*   Bộ phận
*   Chức vụ
*   Quản lý
*   Loại vi phạm
*   Hình thức kỷ luật
*   Hành động
*   Quyết định
*   Người phê duyệt

Các tham số cần bật: không có.

Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ Kỷ luật không có trường trạng thái. Các bước chính của chức năng bao gồm:

1. Tạo mới và gửi duyệt: Người dùng tạo bản ghi Kỷ luật và nhấn nút Submit để chuyển sang trạng thái chờ xác nhận.
2. Xác nhận: Người dùng nhấn nút Confirm để xác nhận nội dung Kỷ luật.
3. Phê duyệt: Người dùng nhấn nút Approve để phê duyệt Kỷ luật.
4. Hủy bỏ: Người dùng nhấn nút Cancel để hủy bỏ bản ghi Kỷ luật khi bản ghi chưa được xác nhận, phê duyệt hoặc xác thực.
5. Đưa về bản nháp: Người dùng nhấn nút Set to Draft để đưa bản ghi về trạng thái nháp khi bản ghi chưa được xác nhận hoặc hủy.

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| - | - | **Submit** | - | Các tiểu bang không thuộc [draft] |
| - | - | **Confirm** | - | Các tiểu bang không thuộc [to_confirm] |
| - | - | **Approve** | - | Các tiểu bang không thuộc [to_approve] |
| - | - | **Cancel** | - | Các tiểu bang không thuộc [to_confirm, to_approve, validate] |
| - | - | **Set to Draft** | - | Các tiểu bang không thuộc [to_confirm, cancel] |

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới
1. Truy cập menu Disciplines.
2. Chọn tạo mới chứng từ Kỷ luật.
3. Nhập các thông tin bắt buộc:
    - Mô tả
    - Nhân viên
    - Ngày vi phạm
    - Tùy chọn
4. Nhấn nút Submit để lưu bản ghi.
Kết quả: Hệ thống tạo mới bản ghi Kỷ luật ở trạng thái dự thảo.

### Xác nhận
1. Mở bản ghi Kỷ luật cần xác nhận.
2. Nhấn nút Confirm.
Kết quả: Hệ thống chuyển trạng thái bản ghi sang trạng thái xác nhận.

### Phê duyệt
1. Mở bản ghi Kỷ luật cần phê duyệt.
2. Nhấn nút Approve.
Kết quả: Hệ thống chuyển trạng thái bản ghi sang trạng thái phê duyệt.

### Hủy
1. Mở bản ghi Kỷ luật cần hủy.
2. Nhấn nút Cancel.
Kết quả: Hệ thống chuyển trạng thái bản ghi sang trạng thái hủy.

### Đưa về dự thảo
1. Mở bản ghi Kỷ luật cần đưa về dự thảo.
2. Nhấn nút Set to Draft.
Kết quả: Hệ thống chuyển trạng thái bản ghi về trạng thái dự thảo.

## Kịch bản minh họa

Người dùng tạo bản ghi Kỷ luật và nhấn nút Submit để chuyển sang trạng thái chờ xác nhận. Hệ thống tự động chuyển trạng thái sang chờ xác nhận, tạo hoạt động cho quản lý và ghi nhận bút toán Nợ/Có theo trường cấu hình.

Người dùng nhấn nút Confirm để xác nhận nội dung. Hệ thống chuyển trạng thái sang chờ phê duyệt, tạo hoạt động cho quản lý và ghi nhận bút toán Nợ/Có theo trường cấu hình.

Người dùng nhấn nút Approve để phê duyệt bản ghi.

Số liệu minh họa:
- Nội dung kỷ luật: Vi phạm quy định giờ giấc làm việc.
- Hình thức kỷ luật: Nhắc nhở.
- Bút toán Nợ/Có: Hệ thống ghi nhận theo trường cấu hình tại thời điểm thực hiện.

### Kịch bản đưa về bản thảo khi chưa xác nhận

Người dùng tạo bản ghi Kỷ luật và nhấn nút Submit để chuyển sang trạng thái chờ xác nhận. Hệ thống chuyển trạng thái sang chờ xác nhận, tạo hoạt động cho quản lý và ghi nhận bút toán Nợ/Có theo trường cấu hình.

Người dùng nhấn nút Set to Draft để đưa bản ghi về trạng thái bản thảo. Hệ thống chuyển trạng thái sang bản thảo và cập nhật hoạt động.

> **Lưu ý:** Hệ thống không sinh chứng từ mới và không ghi nhận bút toán Nợ/Có khi thực hiện hành động đưa về bản thảo.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (29 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Các tiểu bang | States | Xác định trạng thái hiện tại của hồ sơ. | Tùy chỉnh Xboss |
| Mô tả | Description | Mô tả nội dung hồ sơ. | Tùy chỉnh Xboss |
| Chỉ số màu | Color Index | Hiển thị màu sắc trên giao diện Kanban. | Tùy chỉnh Xboss |
| Nhân viên | Employee | Chọn nhân viên vi phạm. | Tùy chỉnh Xboss |
| Công ty | Company | Chọn công ty quản lý. | Tùy chỉnh Xboss |
| Bộ phận | Department | Chọn bộ phận làm việc. | Tùy chỉnh Xboss |
| Chức vụ | Job | Chọn chức vụ của nhân viên. | Tùy chỉnh Xboss |
| Quản lý | Manager | Chọn quản lý trực tiếp của nhân viên. | Tùy chỉnh Xboss |
| Quyết định số | Decision No | Nhập số quyết định hành chính. | Tùy chỉnh Xboss |
| Ngày vi phạm | Violation Date | Ghi lại ngày xảy ra vi phạm. | Tùy chỉnh Xboss |
| Ngày có hiệu lực | Effective Date | Ghi lại ngày bắt đầu có hiệu lực. | Tùy chỉnh Xboss |
| Ngày hết hạn | Expired Date | Ghi lại ngày hết hạn của quyết định. | Tùy chỉnh Xboss |
| Loại vi phạm | Violation Type | Chọn loại vi phạm đã xảy ra. | Tùy chỉnh Xboss |
| Hình thức kỷ luật | Corrective Action | Chọn hình thức kỷ luật áp dụng. | Tùy chỉnh Xboss |
| Phán quyết | Verdict | Ghi lại kết quả phán quyết. | Tùy chỉnh Xboss |
| Bình luận của người quản lý | Manager Comments | Nhập bình luận của người quản lý. | Tùy chỉnh Xboss |
| Xác nhận của nhân viên | Employee Statement | Ghi lại xác nhận của nhân viên. | Tùy chỉnh Xboss |
| Khiếu nại của nhân viên | Employee Appeal | Ghi lại nội dung khiếu nại của nhân viên. | Tùy chỉnh Xboss |
| Đính kèm | Attachments | Đính kèm tài liệu chứng minh. | Tùy chỉnh Xboss |
| Trừ lương | Salary Adjustment | Chọn hình thức trừ lương. | Tùy chỉnh Xboss |
| Tùy chọn | Salary Deduction | Chọn phương thức tính toán. | Tùy chỉnh Xboss |
| Ngày | Days | Nhập số ngày bị trừ lương. | Tùy chỉnh Xboss |
| Số tiền | Amount | Nhập số tiền bị trừ lương. | Tùy chỉnh Xboss |
| Dựa trên | Based On | Chọn căn cứ tính toán. | Tùy chỉnh Xboss |
| Hành động | Action | - | Tùy chỉnh Xboss |
| Đã báo cáo trong phiếu lương gần đây nhất | Reported in last payslips | Xác nhận việc cập nhật vào phiếu lương. | Tùy chỉnh Xboss |
| Quyết định | Decision | Liên kết với quyết định hành chính. | Tùy chỉnh Xboss |
| Mã NV | Code | Nhập mã nhân viên. | Tùy chỉnh Xboss |
| Người phê duyệt | Approver | Chọn người phê duyệt hồ sơ. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Các tiểu bang | Hệ thống điền | mặc định draft | - | Không sửa tay |
| Mô tả | Người dùng nhập | - | Luôn bắt buộc | Khóa khi Các tiểu bang khác draft |
| Chỉ số màu | Người dùng nhập | - | - | Luôn sửa được |
| Nhân viên | Người dùng nhập | điền khi đổi Công ty | Luôn bắt buộc | Khóa khi Các tiểu bang khác draft |
| Công ty | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc trên màn hình | Khóa khi Các tiểu bang khác draft |
| Bộ phận | Người dùng nhập | điền khi đổi Công ty; điền khi đổi Nhân viên | - | Khóa khi Các tiểu bang khác draft |
| Chức vụ | Người dùng nhập | điền khi đổi Công ty; điền khi đổi Nhân viên | - | Khóa khi Các tiểu bang khác draft |
| Quản lý | Người dùng nhập | điền khi đổi Nhân viên | - | Khóa khi Các tiểu bang khác draft |
| Quyết định số | Người dùng nhập | - | - | Khóa khi Các tiểu bang khác draft |
| Ngày vi phạm | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Khóa khi Các tiểu bang khác draft |
| Ngày có hiệu lực | Người dùng nhập | - | - | Khóa khi Các tiểu bang khác draft |
| Ngày hết hạn | Người dùng nhập | - | - | Khóa khi Các tiểu bang khác draft |
| Loại vi phạm | Người dùng nhập | - | Luôn bắt buộc trên màn hình | Khóa khi Các tiểu bang khác draft |
| Hình thức kỷ luật | Người dùng nhập | - | - | Khóa khi Các tiểu bang khác draft |
| Phán quyết | Người dùng nhập | mặc định guilty | - | Khóa khi Các tiểu bang khác draft |
| Bình luận của người quản lý | Người dùng nhập | - | - | Khóa khi Các tiểu bang khác draft |
| Xác nhận của nhân viên | Người dùng nhập | - | - | Khóa khi Các tiểu bang khác draft |
| Khiếu nại của nhân viên | Người dùng nhập | - | - | Khóa khi Các tiểu bang khác draft |
| Đính kèm | Người dùng nhập | - | - | Khóa khi Các tiểu bang là action |
| Trừ lương | Tự lấy | lấy từ Hình thức kỷ luật; điền khi đổi Hình thức kỷ luật | - | Luôn sửa được |
| Tùy chọn | Người dùng nhập | mặc định fix_amount; điền khi đổi Hình thức kỷ luật | Luôn bắt buộc | Khóa khi Các tiểu bang khác draft |
| Ngày | Người dùng nhập | điền khi đổi Hình thức kỷ luật | Khi Tùy chọn là salary_day | Khóa khi Các tiểu bang khác draft |
| Số tiền | Người dùng nhập | điền khi đổi Hình thức kỷ luật | Khi Tùy chọn là fix_amount | Khóa khi Các tiểu bang khác draft |
| Dựa trên | Người dùng nhập | điền khi đổi Hình thức kỷ luật | Khi Tùy chọn là salary_day | Khóa khi Các tiểu bang khác draft |
| Hành động | Tự lấy | lấy từ Hình thức kỷ luật | - | Không sửa tay (tự tính hoặc tự lấy) |
| Đã báo cáo trong phiếu lương gần đây nhất | Người dùng nhập | - | - | Luôn sửa được |
| Quyết định | Người dùng nhập | - | - | Khóa khi Các tiểu bang khác draft |
| Mã NV | Tự lấy | lấy từ Nhân viên | - | Luôn sửa được |
| Người phê duyệt | Người dùng nhập | - | - | Khóa khi Các tiểu bang khác draft |

### Trường lựa chọn

Giá trị của Dựa trên:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Lương cơ bản | - |
| Lương tổng | - |

## Giá trị tự động điền

Lúc tạo mới:
- Các tiểu bang: mặc định draft
- Công ty: mặc định tính lúc tạo mới [Code]
- Ngày vi phạm: mặc định tính lúc tạo mới [Code]
- Phán quyết: mặc định guilty
- Tùy chọn: mặc định fix_amount; điền khi đổi Hình thức kỷ luật

Khi chọn hoặc đổi trường trên form:
- Khi đổi Hình thức kỷ luật: hệ thống điền Trừ lương, Tùy chọn, Số tiền, Dựa trên, Ngày
- Khi đổi Công ty: hệ thống điền Bộ phận, Nhân viên, Chức vụ
- Khi đổi Nhân viên: hệ thống điền Bộ phận, Chức vụ, Quản lý

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Submit | ẩn khi Các tiểu bang không thuộc [draft] | - | Tùy chỉnh Xboss | có |
| Confirm | ẩn khi Các tiểu bang không thuộc [to_confirm] | - | Tùy chỉnh Xboss | có |
| Approve | ẩn khi Các tiểu bang không thuộc [to_approve] | - | Tùy chỉnh Xboss | có |
| Cancel | ẩn khi Các tiểu bang không thuộc [to_confirm, to_approve, validate] | - | Tùy chỉnh Xboss | có |
| Set to Draft | ẩn khi Các tiểu bang không thuộc [to_confirm, cancel] | - | Tùy chỉnh Xboss | có |

- Kích hoạt: nút Submit trên Kỷ luật
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: trạng thái không thuộc [draft].
- Các bước xử lý:
  1. Kiểm tra quyền thay đổi trạng thái sang `to_confirm`.
  2. Nếu có quyết định, hệ thống thực hiện chuyển đổi trạng thái và cập nhật hoạt động.
  3. Nếu không có quyết định, hệ thống gọi hàm mặc định để xử lý chuyển đổi trạng thái.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trạng thái thay đổi thành `to_confirm`; sinh hoạt động (activity) cho quản lý; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: tạo hoạt động cho quản lý
- Hoàn tác: không hoàn tác được

#### Set to Draft
- Kích hoạt: nút Set to Draft trên Kỷ luật
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Các tiểu bang không thuộc [to_confirm, cancel]. Thiếu thì hệ thống báo "Cannot set draft desciplines, you are not allow to do this action"
- Các bước xử lý:
  1. Kiểm tra quyền thay đổi trạng thái sang bản thảo
  2. Kiểm tra điều kiện thay đổi trạng thái
  3. Chuyển đổi trạng thái sang bản thảo
  4. Cập nhật hoạt động
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trạng thái đổi thành bản thảo; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: cập nhật hoạt động
- Hoàn tác: không hoàn tác được

#### Confirm
- Kích hoạt: nút Confirm trên Kỷ luật
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: trạng thái không thuộc [to_confirm]
- Các bước xử lý:
  1. Hệ thống kiểm tra quyền thực hiện hành động xác nhận.
  2. Hệ thống kiểm tra xem trạng thái mới có thể chuyển đổi được không.
  3. Hệ thống chuyển trạng thái sang chờ phê duyệt.
  4. Hệ thống cập nhật hoạt động.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trạng thái đổi thành chờ phê duyệt; không sinh chứng từ; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: tạo hoạt động cho quản lý
- Hoàn tác: không hoàn tác được

#### Cancel
- Kích hoạt: nút Cancel trên Kỷ luật
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Các tiểu bang không thuộc [to_confirm, to_approve, validate]. Thiếu thì hệ thống báo "Cannot cancel disciplines, you are not allow to do this action"
- Các bước xử lý:
  1. Hệ thống kiểm tra điều kiện thay đổi trạng thái
  2. Hệ thống chuyển trạng thái sang hủy
  3. Hệ thống cập nhật hoạt động
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trạng thái thay đổi; sinh không có; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: ghi chatter
- Hoàn tác: không hoàn tác được

#### Approve
- Kích hoạt: nút Approve trên Kỷ luật
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Các tiểu bang không thuộc [to_approve]
- Các bước xử lý:
  1. Hệ thống kiểm tra quyền thực hiện hành động phê duyệt.
  2. Nếu không có quyền, hệ thống báo lỗi "Cannot approve disciplines, you are not allow to do this action".
  3. Nếu có quyền, hệ thống kiểm tra xem trạng thái mới có thể chuyển đổi được không.
  4. Hệ thống chuyển trạng thái sang phê duyệt và cập nhật hoạt động.
  5. Hệ thống thực thi hành động máy chủ nếu có cấu hình.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trạng thái thay đổi; chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Lưu thay đổi
- Kích hoạt: tự động khi lưu thay đổi
- Ai được chạy: người dùng có quyền quản trị nhân sự (dựa trên test). Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: trạng thái hiện tại của Kỷ luật phải nằm trong danh sách trạng thái cho phép chuyển đổi tùy theo trạng thái mới. Thiếu thì hệ thống báo "Cannot change state of some discipline."
- Các bước xử lý:
  1. Kiểm tra trạng thái mới của Kỷ luật có hợp lệ hay không dựa trên quy trình nghiệp vụ.
  2. Nếu không hợp lệ, hệ thống chặn hành động và hiển thị thông báo lỗi.
  3. Nếu hợp lệ, hệ thống thực hiện cập nhật trạng thái.
- Dữ liệu tự lấy: -
- Kết quả: trạng thái Kỷ luật thay đổi; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Xóa
- Kích hoạt: tự động khi xóa
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: trạng thái phải là Dự thảo. Thiếu thì hệ thống báo "Cannot delete descipline not in draft"
- Các bước xử lý:
  1. Kiểm tra trạng thái của Kỷ luật
  2. Thực hiện xóa
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: xóa Kỷ luật; không có chứng từ nào được sinh; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Tạo mới
- Kích hoạt: tự động khi tạo mới
- Ai được chạy: người dùng có quyền quản trị (duser). Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: trạng thái không được là xác nhận. Thiếu thì hệ thống báo "Cannot create a discipline with validated status. A discipline need confirm to become validate"
- Các bước xử lý:
  1. Kiểm tra trạng thái của kỷ luật.
  2. Nếu trạng thái là xác nhận, hệ thống dừng xử lý và báo lỗi.
  3. Nếu hợp lệ, hệ thống thực hiện tạo mới kỷ luật.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: sinh chứng từ Kỷ luật ở trạng thái dự thảo; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

Không có công thức tính riêng.

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

Không có quy tắc chặn riêng được khai báo bằng ràng buộc hay thông báo lỗi trong code.

## Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Các tiểu bang | - | Không sửa tay |
| Mô tả | Khác draft | Khóa |
| Nhân viên | Khác draft | Khóa |
| Công ty | Khác draft | Khóa |
| Bộ phận | Khác draft | Khóa |
| Chức vụ | Khác draft | Khóa |
| Quản lý | Khác draft | Khóa |
| Quyết định số | Khác draft | Khóa |
| Ngày vi phạm | Khác draft | Khóa |
| Ngày có hiệu lực | Khác draft | Khóa |
| Ngày hết hạn | Khác draft | Khóa |
| Loại vi phạm | Khác draft | Khóa |
| Hình thức kỷ luật | Khác draft | Khóa |
| Phán quyết | Khác draft | Khóa |
| Bình luận của người quản lý | Khác draft | Khóa |
| Xác nhận của nhân viên | Khác draft | Khóa |
| Khiếu nại của nhân viên | Khác draft | Khóa |
| Đính kèm | Khác action | Khóa |
| Tùy chọn | Khác draft | Khóa |
| Ngày | Khác draft | Khóa |
| Số tiền | Khác draft | Khóa |
| Dựa trên | Khác draft | Khóa |
| Hành động | - | Không sửa tay (tự tính hoặc tự lấy) |
| Quyết định | Khác draft | Khóa |
| Người phê duyệt | Khác draft | Khóa |

Chứng từ chỉ được thêm khi ở trạng thái dự thảo.
Chứng từ chỉ được xóa khi ở trạng thái dự thảo.

> **Lưu ý:** Hệ thống không cho phép xóa chứng từ nếu trạng thái khác với dự thảo.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Mức tin cậy: [?]

### Tự động chạy và thông báo

Không có cấu hình Cron để chạy tự động cho nghiệp vụ này.

Hệ thống không thực hiện hành động tự động nào khác ngoài việc cập nhật hoạt động.

Hệ thống không gửi email tự động.

Hệ thống không thực hiện các việc cần làm tự động.

Hệ thống ghi theo dõi các thay đổi sau trên chứng từ Kỷ luật:
- Các tiểu bang
- Nhân viên
- Ngày vi phạm
- Loại vi phạm
- Hình thức kỷ luật
- Phán quyết
- Bình luận của người quản lý
- Tùy chọn
- Ngày
- Số tiền
- Dựa trên

Hệ thống cập nhật các loại hoạt động sau:
- Phản hồi hoạt động
- Lập lịch hoạt động
- Xóa hoạt động

## Liên kết phân hệ khác

Không có phát sinh sang phân hệ khác trong dữ kiện.

## Báo cáo liên quan

*   Đường dẫn truy cập: Không có.
*   Quyền xem: Không có.
*   Tham số lọc: Không có.
*   Nguồn dữ liệu và điều kiện chọn dòng: Không có.
*   Định dạng: Không có.
*   Khổ giấy: Không có.
*   Gộp bản ghi: Không có.
*   Ngôn ngữ in: Không có.
*   Lưu bản in thành tệp đính kèm: Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| user | có | có | - | - |
| Hr Discipline User | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Người dùng cơ bản chỉ có quyền xem và chỉnh sửa các bản ghi mà họ là chủ sở hữu hoặc có quan hệ quản lý trực tiếp. Nhóm Người dùng kỷ luật có quyền xem, tạo, chỉnh sửa và xóa bản ghi nhưng bị giới hạn bởi các quy tắc lọc cụ thể.

Quy tắc lọc bản ghi áp dụng cho mọi người trong nhóm. Hệ thống gộp quyền truy cập mẫu dữ liệu từ các nhóm người dùng; các quy tắc toàn cục phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần một quy tắc thỏa mãn. Bản ghi có trường Công ty và hệ thống áp dụng quy tắc lọc theo công ty để đảm bảo dữ liệu đa công ty. Các trường, nút và menu được ẩn dựa trên nhóm người dùng. Chức năng cập nhật hoạt động chạy vượt phân quyền.

Vai trò Quản trị viên kỷ luật có quyền đầy đủ trên mẫu dữ liệu [?]. Người dùng cơ bản có quyền xem và chỉnh sửa [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-032 | Hệ thống sử dụng quyền hệ thống để lấy thông tin người duyệt và người phê duyệt từ các bản ghi kỷ luật, sau đó thực hiện việc lập lịch hoạt động cho người phụ trách. | Việc sử dụng quyền hệ thống đảm bảo hệ thống có thể truy cập và thực hiện hành động trên bản ghi khi người dùng hiện tại không có quyền trực tiếp. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_discipline.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi được thiết kế để xử lý quy trình phê duyệt và hoạt động. |
| HT-NS-033 | Trường Đã báo cáo trong phiếu lương gần nhất chưa xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc cập nhật trạng thái này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_discipline.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho logic xử lý nội bộ hoặc các quy trình tự động. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/hr_discipline.md](../../_tech/nhan_su_luong/hr_discipline.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
