---
title: Bộ phận
linh_vuc: Nhân sự & Lương
loai: chung_tu
model: hr.department
do_tin_cay: Code+View
cap_nhat: 2026-11-25
---
# Bộ phận

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-25 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ quản lý bộ phận
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Xem thông tin bộ phận, xem kế hoạch, xem cấp bậc, xem vai trò, xem điểm số, thực hiện hành động theo số lượng nhân viên từ bộ phận
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Xem vai trò, Xem thứ hạng, Xem cấp bậc, Kế hoạch hành động từ bộ phận, Tạo mới tự động
- [Chặn chính](#quy-tắc-chặn): Lưu thay đổi Tài khoản Quản trị, Lưu thay đổi Phòng/Ban cấp trên, Lưu (ràng buộc cơ sở dữ liệu)
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Bộ phận: Nút Xem cấp bậc trên Bộ phận có tác dụng gì?
Cách hỏi khác: Nút Xem cấp bậc làm gì?; Xem cấp bậc ở đâu?
Hệ thống mở cửa sổ danh sách cấp bậc với bộ lọc thuộc về bộ phận hiện tại. Nút này không làm thay đổi giá trị trường và không sinh chứng từ mới. Xem mục Nút bấm và chức năng.

#### Bộ phận: Nút Xem vai trò trên Bộ phận có tác dụng gì?
Cách hỏi khác: Nút Xem vai trò làm gì?; Xem vai trò ở đâu?
Hệ thống mở cửa sổ hành động hiển thị danh sách vai trò và lọc danh sách vai trò thuộc bộ phận hiện tại. Hệ thống thiết lập bộ phận mặc định cho các bản ghi mới là bộ phận hiện tại. Xem mục Nút bấm và chức năng.

#### Bộ phận: Nút Kế hoạch hành động từ bộ phận làm gì?
Cách hỏi khác: Nút Kế hoạch hành động làm gì?; Xem kế hoạch từ bộ phận?
Hệ thống điều hướng đến giao diện kế hoạch hoạt động và lọc dữ liệu hiển thị bao gồm các bản ghi không có bộ phận hoặc thuộc về bộ phận hiện tại. Nếu số lượng kế hoạch bằng 0, hệ thống hiển thị chế độ xem biểu mẫu. Xem mục Nút bấm và chức năng.

#### Bộ phận: Hệ thống tự động thực hiện gì khi tạo mới bộ phận?
Cách hỏi khác: Quy trình tạo mới bộ phận; Tự động tạo bộ phận?
Hệ thống xác định người quản lý bộ phận từ dữ liệu nhập vào và kiểm tra xem người quản lý có thuộc nhóm quản lý bộ phận hay không. Nếu thuộc nhóm này, hệ thống tự động thêm người quản lý vào nhóm, tạo mới bộ phận, xóa bộ nhớ đệm quy tắc bảo mật, đăng ký thông báo và tạo tài khoản phân tích cho bộ phận. Xem mục Nút bấm và chức năng.

#### Bộ phận: Tại sao không thể sửa trường Công ty hoặc Mô hình Phân bổ quản trị?
Cách hỏi khác: Tại sao trường Công ty bị khóa?; Không sửa được Mô hình Phân bổ quản trị?
Các trường này bị khóa khi luôn khóa trên một số màn hình. Xem mục Sửa và xóa theo trạng thái.

#### Bộ phận: Các trường nào được tự động điền khi tạo mới?
Cách hỏi khác: Các trường mặc định khi tạo mới; Giá trị mặc định của bộ phận
Xem mục Giá trị tự động điền
Trường Đang hoạt động mặc định là True, Công ty và Khảo sát đánh giá được tính lúc tạo mới, Mẫu đánh giá tuỳ chỉnh mặc định là False, Loại mặc định là Phòng ban và Sequence mặc định là 10.

#### Bộ phận: Ai có quyền quản lý và xem dữ liệu bộ phận?
Cách hỏi khác: Phân quyền bộ phận; Ai được phép xem bộ phận
Xem mục Phân quyền
Người dùng thuộc nhóm nhân sự có quyền đọc, ghi, tạo và xóa dữ liệu phòng ban. Người dùng cơ bản chỉ có quyền đọc.

#### Bộ phận: Làm thế nào để xem danh sách vai trò của bộ phận?
Cách hỏi khác: Xem vai trò bộ phận; Cách xem vai trò
Xem mục Nút bấm và chức năng
Nhấn nút Xem vai trò trên Bộ phận để hệ thống mở cửa sổ hành động hiển thị danh sách vai trò và lọc danh sách vai trò thuộc bộ phận hiện tại.

#### Bộ phận: Làm thế nào để xem cấp bậc của bộ phận?
Cách hỏi khác: Xem cấp bậc bộ phận; Cách xem cấp bậc
Xem mục Nút bấm và chức năng
Nhấn nút Xem cấp bậc trên Bộ phận để hệ thống mở cửa sổ danh sách cấp bậc với bộ lọc thuộc về bộ phận hiện tại.

#### Bộ phận: Làm thế nào để xem số lượng nhân viên của bộ phận?
Cách hỏi khác: Xem số lượng nhân viên; Cách xem nhân viên
Xem mục Xem thông tin bộ phận
Nhấn nút Số lượng nhân viên từ bộ phận để xem số lượng nhân viên.

#### Bộ phận: Làm thế nào để xem kế hoạch của bộ phận?
Cách hỏi khác: Xem kế hoạch bộ phận; Xem kế hoạch
Xem mục Xem thông tin bộ phận
Nhấn nút Lập kế hoạch từ bộ phận để xem kế hoạch liên quan đến bộ phận.

#### Bộ phận: Làm thế nào để xem điểm số của bộ phận?
Cách hỏi khác: Xem điểm số bộ phận; Xem điểm
Xem mục Xem thông tin bộ phận
Nhấn nút Xem điểm để xem thông tin về điểm.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập menu: Employees ‣ Departments.

Các danh mục cần khai báo trước:
*   Công ty
*   Phòng/Ban cấp trên
*   Quản lý
*   Chief Officer
*   Địa chỉ hoạt động
*   Vị trí
*   Khảo sát đánh giá
*   Destination Location
*   Tài khoản Chi phí
*   Tài khoản Quản trị
*   Đối tác lương
*   Đối tác phân bổ chi phí

Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ này không có trường trạng thái. Các bước chính của chức năng bao gồm:

1. Xem thông tin bộ phận bằng nút View.
2. Xem kế hoạch từ bộ phận bằng nút Xem kế hoạch từ bộ phận.
3. Xem các cấp bậc bằng nút Xem các cấp bậc.
4. Xem các vai trò bằng nút Xem các vai trò.
5. Xem điểm số bằng nút Xem điểm số.
6. Thực hiện hành động theo số lượng nhân viên từ bộ phận bằng nút Thực hiện hành động theo số lượng nhân viên từ bộ phận.
7. Thực hiện hành động theo số lượng nhân viên từ bộ phận bằng nút Thực hiện hành động theo số lượng nhân viên từ bộ phận.

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Xem thông tin bộ phận

1. Chọn nút View để xem thông tin chi tiết của bộ phận.
2. Nhấn nút Xem cấp bậc để xem thông tin về cấp bậc.
3. Nhấn nút Xem vai trò để xem thông tin về vai trò.
4. Nhấn nút Xem điểm để xem thông tin về điểm.
5. Nhấn nút Lập kế hoạch từ bộ phận để xem kế hoạch liên quan đến bộ phận.
6. Nhấn nút Số lượng nhân viên từ bộ phận để xem số lượng nhân viên.
7. Nhấn nút Số lượng nhân viên từ bộ phận (lần 2) để xem số lượng nhân viên.

Kết quả: Hệ thống hiển thị thông tin chi tiết và các dữ liệu liên quan đến bộ phận.

### Xem thông tin bổ sung

1. Nhấn nút Số lượng nhân viên từ bộ phận để xem số lượng nhân viên.
2. Nhấn nút Lập kế hoạch từ bộ phận để xem kế hoạch liên quan đến bộ phận.

Kết quả: Hệ thống hiển thị thông tin bổ sung về nhân sự và kế hoạch của bộ phận.

## Kịch bản minh họa

Người dùng thực hiện xem các cấp bậc của bộ phận để kiểm tra thông tin phân cấp.

1. Người dùng nhấn nút Xem cấp bậc trên bản ghi Bộ phận.
2. Hệ thống mở cửa sổ danh sách cấp bậc với bộ lọc thuộc về bộ phận hiện tại.
3. Hệ thống hiển thị danh sách cấp bậc.

Kết quả:
- Hệ thống không thay đổi giá trị trường nào.
- Hệ thống không sinh chứng từ mới.
- Bút toán Nợ/Có được ghi theo trường cấu hình, không tự điền số tài khoản.

### Xem thứ hạng của bộ phận

Người dùng thực hiện xem thứ hạng dựa trên bộ phận hiện tại.

1. Người dùng nhấn nút Xem thứ hạng trên bản ghi Bộ phận.
2. Hệ thống mở cửa sổ hành động hiển thị danh sách thứ hạng dựa trên bộ phận hiện tại.

Kết quả:
- Hệ thống mở giao diện danh sách thứ hạng.
- Các bước xử lý tiếp theo chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (41 trường); 7 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tên phòng/ban | Department Name | Tên phòng/ban dùng để định danh bộ phận. | Chuẩn Odoo |
| Đang hoạt động | Active | Trạng thái hoạt động của phòng/ban. | Chuẩn Odoo |
| Công ty | Company | Công ty chủ quản của phòng/ban. | Chuẩn Odoo |
| Phòng/Ban cấp trên | Parent Department | Phòng/Ban cấp trên trực tiếp. | Chuẩn Odoo |
| Phòng ban cấp dưới | Child Departments | Danh sách các phòng ban cấp dưới. | Chuẩn Odoo |
| Quản lý | Manager | Người quản lý trực tiếp của phòng/ban. | Chuẩn Odoo |
| Tổng số Nhân viên | Total Employee | Tổng số nhân viên thuộc phòng/ban. | Chuẩn Odoo |
| Số kế hoạch | Plans Count | Số lượng kế hoạch liên quan. | Chuẩn Odoo |
| Mã màu | Color Index | Mã màu hiển thị cho phòng/ban. | Chuẩn Odoo |
| Vắng mặt Hôm nay | Absence by Today | Số lượng nhân viên vắng mặt hôm nay. | Chuẩn Odoo |
| Đơn nghỉ phép cần phê duyệt | Time Off to Approve | Số lượng đơn nghỉ phép cần phê duyệt. | Chuẩn Odoo |
| Phân bổ cần phê duyệt | Allocation to Approve | Số lượng phân bổ cần phê duyệt. | Chuẩn Odoo |
| Đánh giá đang xử lý | Appraisals to Process | Số lượng đánh giá đang xử lý. | Tùy chỉnh Xboss |
| Mẫu phản hồi nhân viên | Employee Feedback Template | Mẫu phản hồi dành cho nhân viên. | Tùy chỉnh Xboss |
| Mẫu phản hồi của quản lý | Manager Feedback Template | Mẫu phản hồi dành cho quản lý. | Tùy chỉnh Xboss |
| Mẫu đánh giá tuỳ chỉnh | Custom Appraisal Templates | Cài đặt mẫu đánh giá tùy chỉnh. | Tùy chỉnh Xboss |
| Thuộc tính đánh giá | Appraisal Properties | Định nghĩa các thuộc tính đánh giá. | Tùy chỉnh Xboss |
| Cấp trên | Superiors | Danh sách các cấp trên quản lý. | Tùy chỉnh Xboss |
| Phòng/Ban cấp dưới | Recursive Child Departments | Danh sách các phòng/ban cấp dưới. | Tùy chỉnh Xboss |
| Chief Officer | Chief Officer | Người lãnh đạo cấp cao của phòng/ban. | Tùy chỉnh Xboss |
| Mã | Code | Mã định danh của phòng/ban. | Tùy chỉnh Xboss |
| Địa chỉ hoạt động | Operating Address | Địa chỉ hoạt động của phòng/ban. | Tùy chỉnh Xboss |
| Vị trí | Operating Address Location | Vị trí làm việc của phòng/ban. | Tùy chỉnh Xboss |
| Phó phòng | Sub Managers | Danh sách các phó phòng. | Tùy chỉnh Xboss |
| Cấp bậc | Grades | Danh sách các cấp bậc nhân viên. | Tùy chỉnh Xboss |
| SL Cấp bậc | Grades Count | Số lượng cấp bậc hiện có. | Tùy chỉnh Xboss |
| Vai trò | Roles | Danh sách các vai trò nhân sự. | Tùy chỉnh Xboss |
| SL Vai trò | Roles Count | Số lượng vai trò hiện có. | Tùy chỉnh Xboss |
| Loại | Type | Loại phòng/ban. | Tùy chỉnh Xboss |
| Sequence | Sequence | Thứ tự hiển thị của phòng/ban. | Tùy chỉnh Xboss |
| Khảo sát đánh giá | Appraisal Survey | Mẫu khảo sát đánh giá mặc định. | Tùy chỉnh Xboss |
| Chức danh | Ranks | Danh sách các chức danh. | Tùy chỉnh Xboss |
| SL Chức danh | Ranks Count | Số lượng chức danh hiện có. | Tùy chỉnh Xboss |
| Destination Location | Destination Location | Vị trí đến của phòng/ban. | Tùy chỉnh Xboss |
| Tài khoản Chi phí | Expense Account | Tài khoản chi phí mặc định. | Tùy chỉnh Xboss |
| Tài khoản Quản trị | Analytic Account | Tài khoản quản trị mặc định. | Tùy chỉnh Xboss |
| Mô hình Phân bổ quản trị | Analytic Distribution Models | Mô hình phân bổ quản trị. | Tùy chỉnh Xboss |
| Đối tác đăng ký theo phòng ban | Department Register Partner | Đối tác đăng ký theo phòng ban. | Tùy chỉnh Xboss |
| Phê duyệt Chấm công | Timesheet Approval | Cài đặt phê duyệt chấm công. | Tùy chỉnh Xboss |
| Đối tác lương | Payroll Partner | Đối tác nhận lương. | Tùy chỉnh Xboss |
| Đối tác phân bổ chi phí | Account Expense Partner | Chọn đối tác để phân bổ chi phí. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tên phòng/ban | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Đang hoạt động | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Công ty | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Khóa khi luôn khóa trên một số màn hình |
| Phòng/Ban cấp trên | Người dùng nhập | - | - | Luôn sửa được |
| Phòng ban cấp dưới | Người dùng nhập | - | - | Luôn sửa được |
| Quản lý | Người dùng nhập | - | - | Luôn sửa được |
| Tổng số Nhân viên | Tự tính | tự tính | - | Luôn sửa được |
| Số kế hoạch | Tự tính | tự tính | - | Luôn sửa được |
| Mã màu | Người dùng nhập | - | - | Luôn sửa được |
| Vắng mặt Hôm nay | Tự tính | tự tính | - | Luôn sửa được |
| Đơn nghỉ phép cần phê duyệt | Tự tính | tự tính | - | Luôn sửa được |
| Phân bổ cần phê duyệt | Tự tính | tự tính | - | Luôn sửa được |
| Đánh giá đang xử lý | Tự tính | tự tính | - | Luôn sửa được |
| Mẫu phản hồi nhân viên | Tự tính | tự tính từ Công ty (có lưu) | - | Luôn sửa được |
| Mẫu phản hồi của quản lý | Tự tính | tự tính từ Công ty (có lưu) | - | Luôn sửa được |
| Mẫu đánh giá tuỳ chỉnh | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Thuộc tính đánh giá | Người dùng nhập | - | - | Luôn sửa được |
| Cấp trên | Tự tính | tự tính từ Phòng/Ban cấp trên, Quản lý | - | Luôn sửa được |
| Phòng/Ban cấp dưới | Tự tính | tự tính từ Phòng ban cấp dưới | - | Luôn sửa được |
| Chief Officer | Người dùng nhập | - | - | Luôn sửa được |
| Mã | Người dùng nhập | - | - | Luôn sửa được |
| Địa chỉ hoạt động | Tự tính | tự tính từ Công ty (có lưu) | - | Luôn sửa được |
| Vị trí | Người dùng nhập | - | - | Luôn sửa được |
| Phó phòng | Người dùng nhập | - | - | Luôn sửa được |
| Cấp bậc | Người dùng nhập | - | - | Luôn sửa được |
| SL Cấp bậc | Tự tính | tự tính từ Cấp bậc | - | Luôn sửa được |
| Vai trò | Người dùng nhập | - | - | Luôn sửa được |
| SL Vai trò | Tự tính | tự tính từ Vai trò | - | Luôn sửa được |
| Loại | Người dùng nhập | mặc định Phòng ban | - | Luôn sửa được |
| Sequence | Người dùng nhập | mặc định 10 | - | Luôn sửa được |
| Khảo sát đánh giá | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Chức danh | Người dùng nhập | - | - | Luôn sửa được |
| SL Chức danh | Tự tính | tự tính | - | Luôn sửa được |
| Destination Location | Người dùng nhập | - | - | Luôn sửa được |
| Tài khoản Chi phí | Người dùng nhập | - | - | Luôn sửa được |
| Tài khoản Quản trị | Người dùng nhập | - | - | Luôn sửa được |
| Mô hình Phân bổ quản trị | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Đối tác đăng ký theo phòng ban | Người dùng nhập | - | - | Luôn sửa được |
| Phê duyệt Chấm công | Tự tính | tự tính từ Phòng/Ban cấp trên (có lưu) | - | Luôn sửa được |
| Đối tác lương | Người dùng nhập | - | - | Luôn sửa được |
| Đối tác phân bổ chi phí | Người dùng nhập | - | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Loại:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Khối chức năng | Chức năng nghiệp vụ của hệ thống |
| Phòng ban | Đơn vị hành chính quản lý |
| Ban điều hành | Đơn vị quản lý cấp cao |
| Bộ phận | Đơn vị thực thi công việc |

## Giá trị tự động điền

Lúc tạo mới:
- Đang hoạt động: mặc định True
- Công ty: mặc định tính lúc tạo mới [Code]
- Mẫu đánh giá tuỳ chỉnh: mặc định False
- Loại: mặc định Phòng ban
- Sequence: mặc định 10
- Khảo sát đánh giá: mặc định tính lúc tạo mới [Code]

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Tên Đầy đủ, Bộ phận chính, Mẫu phản hồi nhân viên, Mẫu phản hồi của quản lý, Địa chỉ hoạt động, Phê duyệt Chấm công

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| %(hr.act_employee_from_department)d | luôn hiện | - | - | có |
| action_plan_from_department | luôn hiện | - | Chuẩn Odoo | có |
| %(act_employee_from_department)d | luôn hiện | - | - | có |
| action_view_grades | luôn hiện | - | Tùy chỉnh Xboss | có |
| action_view_roles | luôn hiện | - | Tùy chỉnh Xboss | có |
| action_view_ranks | luôn hiện | - | Tùy chỉnh Xboss | có |
| View | luôn hiện | - | - | có |

- Kích hoạt: nút Xem vai trò trên Bộ phận
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống mở cửa sổ hành động hiển thị danh sách vai trò
  2. Hệ thống lọc danh sách vai trò thuộc bộ phận hiện tại
  3. Hệ thống thiết lập bộ phận mặc định cho các bản ghi mới là bộ phận hiện tại
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Xem thứ hạng trên Bộ phận
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống mở cửa sổ hành động hiển thị danh sách thứ hạng dựa trên bộ phận hiện tại.
- Dữ liệu tự lấy: bộ phận lấy từ Bộ phận
- Kết quả: mở giao diện danh sách thứ hạng; chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Xem cấp bậc trên Bộ phận
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống mở cửa sổ danh sách cấp bậc với bộ lọc thuộc về bộ phận hiện tại
- Dữ liệu tự lấy: bộ phận lấy từ bản ghi hiện tại
- Kết quả: không có thay đổi giá trị trường; không sinh chứng từ mới; bút toán Nợ/Có theo ghi theo trường cấu hình, không tự điền số tài khoản
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Tạo mới
- Kích hoạt: tự động khi tạo mới
- Ai được chạy: nhóm quản lý bộ phận. Chạy với quyền hệ thống (bỏ qua phân quyền): có
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống xác định người quản lý bộ phận từ dữ liệu nhập vào.
  2. Hệ thống kiểm tra xem người quản lý có thuộc nhóm quản lý bộ phận hay không.
  3. Nếu thuộc nhóm quản lý bộ phận, hệ thống tự động thêm người quản lý vào nhóm này.
  4. Hệ thống tạo mới bộ phận.
  5. Hệ thống xóa bộ nhớ đệm của quy tắc bảo mật để cập nhật cấu trúc phân cấp nhân viên mới.
  6. Hệ thống tạo mới bộ phận.
  7. Hệ thống đăng ký thông báo cho người quản lý bộ phận.
  8. Hệ thống tạo mới bộ phận.
  9. Hệ thống tạo tài khoản phân tích cho bộ phận.
  10. Hệ thống tạo mới bộ phận.
  11. Hệ thống đăng ký thông báo cho người quản lý bộ phận.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: sinh Bộ phận ở trạng thái mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: ghi chatter
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Kế hoạch hành động từ bộ phận trên Bộ phận
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống xác định hành động dựa trên ID của hành động kế hoạch hoạt động của nhân sự.
  2. Hệ thống thiết lập ngữ cảnh mặc định cho trường bộ phận là ID của bộ phận hiện tại.
  3. Hệ thống lọc dữ liệu hiển thị bao gồm các bản ghi không có bộ phận hoặc thuộc về bộ phận hiện tại.
  4. Nếu số lượng kế hoạch bằng 0, hệ thống hiển thị chế độ xem biểu mẫu.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: hệ thống điều hướng đến giao diện kế hoạch hoạt động; chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Tài khoản Quản trị | "You may not have a single analytic account that links to multiple HR departments." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "The department code must be unique per company!" | [?] |
| Lưu thay đổi Phòng/Ban cấp trên | "You cannot create recursive departments." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Công ty | Khóa khi luôn khóa trên một số màn hình | Không thể sửa |
| Mô hình Phân bổ quản trị | Khóa khi luôn khóa trên một số màn hình | Không thể sửa |

Chi tiết về việc thêm và xóa:

*   Thêm: Hệ thống kiểm tra để không cho phép tạo các bộ phận có cấu trúc phân cấp vòng lặp.
*   Xóa: Hệ thống kiểm tra và không cho phép một tài khoản phân tích liên kết với nhiều bộ phận nhân sự khác nhau.

Trạng thái xóa chứng từ:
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
| hr user | có | có | có | có |
| user | có | - | - | - |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm nhân sự có quyền đọc, ghi, tạo và xóa dữ liệu phòng ban. Người dùng cơ bản chỉ có quyền đọc.

Quy tắc lọc bản ghi áp dụng cho mọi người, chỉ cho phép xem dữ liệu thuộc công ty đang chọn hoặc không thuộc công ty nào. Hệ thống kiểm tra quyền dựa trên sự kết hợp của quyền mẫu dữ liệu và quy tắc lọc. Với dữ liệu đa công ty, hệ thống kiểm tra trường công ty và quy tắc lọc theo công ty.

Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Một số chức năng thực hiện vượt phân quyền để đảm bảo tính toàn vẹn dữ liệu.

Vai trò nhân sự có thể thực hiện các thao tác tạo, sửa và tính toán tổng nhân viên. Vai trò cơ bản chỉ có quyền xem. [?]

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Phòng ban cấp dưới | Danh sách dòng con của chứng từ | Bộ phận |
| Thành viên | Danh sách dòng con của chứng từ | Nhân viên |
| Tuyển dụng | Danh sách dòng con của chứng từ | Chức vụ |
| Kế hoạch | Danh sách dòng con của chứng từ | Kế hoạch hoạt động |
| Cấp bậc | Danh sách dòng con của chứng từ | Cấp bậc nhân viên |
| Vai trò | Danh sách dòng con của chứng từ | Vai trò NS |
| Chức danh | Danh sách dòng con của chứng từ | Chức danh NS |
| Đối tác đăng ký theo phòng ban | Danh sách dòng con của chứng từ | Khớp Phòng ban và Đối tác đăng ký đóng góp |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-001 | Hệ thống tự động gán quyền Quản lý phòng ban cho người quản lý mới khi cập nhật thông tin quản lý phòng ban. Hệ thống thực hiện việc làm sạch nhóm quyền quản lý cho các người quản lý cũ khi cập nhật. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_department.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là thay đổi hành vi chuẩn để đảm bảo quy trình nghiệp vụ. |
| HT-NS-002 | Hệ thống tự động thêm người quản lý vào nhóm quản trị bộ phận khi tạo mới bộ phận. | Người quản lý được cấp quyền truy cập vào nhóm quản trị bộ phận ngay khi bộ phận được tạo mới. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_department.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |
| HT-NS-003 | Hệ thống tự động gán quyền quản lý phòng ban cho người dùng mới khi cập nhật thông tin quản lý phòng ban. Quy trình này đảm bảo người dùng được cấp quyền quản lý phòng ban đúng theo cấu hình của hệ thống. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_department.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là nghiệp vụ cụ thể của hệ thống. |
| HT-NS-004 | Hệ thống tự động tạo hoặc gán tài khoản phân tích cho các phòng ban chưa có tài khoản phân tích. Quy trình này sử dụng quyền hệ thống để đảm bảo việc tìm kiếm và tạo mới tài khoản phân tích khi không có cấu hình sẵn cho các phòng ban cụ thể như hành chính, nghiên cứu, hoặc bán hàng. | Việc sử dụng quyền hệ thống ở đây là cần thiết để vượt qua các ràng buộc phân quyền của mô hình tài khoản phân tích, tránh việc hệ thống không thể tạo mới hoặc tìm kiếm tài khoản phân tích cho phòng ban. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_department.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi thay đổi logic chuẩn để đáp ứng yêu cầu nghiệp vụ cụ thể. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/hr_department.md](../../_tech/nhan_su_luong/hr_department.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
