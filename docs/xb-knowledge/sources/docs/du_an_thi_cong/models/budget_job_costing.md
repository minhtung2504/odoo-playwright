---
title: Ngân sách
linh_vuc: Dự án & Thi công
loai: chung_tu
model: crossovered.budget
do_tin_cay: Code+View
cap_nhat: 2026-11-26
---
# Ngân sách

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-26 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Quản lý ngân sách
- [Ai thao tác](#phân-quyền): Người dùng quản lý ngân sách
- [Quy trình](#quy-trình): Dự thảo đến Đã xác nhận đến Đã duyệt đến Revised hoặc Hoàn thành hoặc Đễ hủy
- [Trường và công thức chính](#công-thức-tính): Giá trị kế hoạch là tổng của trường Giá trị kế hoạch từ các dòng ngân sách thuộc ngân sách này
- [Nút chính](#nút-bấm-và-chức-năng): Nút Approve kiểm tra bản ghi cấp trên và bản ghi con để chuyển trạng thái sang Revised hoặc Đã duyệt
- [Chặn chính](#quy-tắc-chặn): Hệ thống báo lỗi khi lưu nếu trạng thái không phải Dự thảo hoặc khi tạo phiên bản sửa đổi đệ quy
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Ngân sách: Làm thế nào để chuyển ngân sách sang trạng thái Đã duyệt?
Cách hỏi khác: Cách duyệt ngân sách; Làm sao để duyệt bản ghi
Trạng thái của bản ghi chuyển thành Đã duyệt khi nhấn nút Approve. Điều kiện là bản ghi phải có trạng thái khác Đã xác nhận.
Xem mục Duyệt.

#### Ngân sách: Làm thế nào để chuyển ngân sách sang trạng thái Hoàn thành?
Cách hỏi khác: Cách hoàn thành ngân sách; Làm sao để hoàn thành bản ghi
Bản ghi được chuyển sang trạng thái Hoàn thành khi nhấn nút Done. Điều kiện là bản ghi phải có trạng thái khác Đã duyệt.
Xem mục Hoàn thành.

#### Ngân sách: Làm thế nào để đưa ngân sách về trạng thái Dự thảo từ trạng thái Đã hủy?
Cách hỏi khác: Cách khôi phục dự thảo; Làm sao để đưa về dự thảo
Bản ghi được đưa về trạng thái Dự thảo khi nhấn nút Reset to Draft. Điều kiện là bản ghi phải có trạng thái khác Đã hủy.
Xem mục Khôi phục dự thảo.

#### Ngân sách: Bấm nút Revise thì hệ thống làm gì?
Cách hỏi khác: Nút Revise có tác dụng gì; Chức năng của nút Revise
Hệ thống tạo bản sao của Ngân sách hiện tại với tên mới theo định dạng "REV [Tên ngân sách]", thiết lập trường Liên kết ngân sách là ID của ngân sách hiện tại, thiết lập Loại ngân sách của bản sao bằng với Loại ngân sách của ngân sách hiện tại, thêm bản ghi mới vào danh sách ngân sách và gửi thông báo vào nhật ký hoạt động. Kết quả là sinh Ngân sách ở trạng thái Dự thảo và có bút toán Nợ/Có theo trường cấu hình. Điều kiện là trạng thái khác Đã duyệt.
Xem mục Revise.

#### Ngân sách: Tại sao không thể xóa ngân sách khi nó không ở trạng thái Dự thảo?
Cách hỏi khác: Lỗi không xóa được ngân sách; Tại sao không xóa được bản ghi
Hệ thống báo "You may not be able to delete a budget when its status is not Draft." khi người dùng cố gắng xóa ngân sách không thuộc trạng thái Dự thảo.
Xem mục Quy tắc chặn.

#### Ngân sách: Tại sao không thể tạo phiên bản sửa đổi đệ quy của ngân sách?
Cách hỏi khác: Lỗi tạo phiên bản sửa đổi; Tại sao không tạo được revision
Hệ thống báo "You cannot create recursive revision of budget." khi người dùng lưu thay đổi trường Revision Of.
Xem mục Quy tắc chặn.

#### Ngân sách: Làm thế nào để xem danh sách các dòng ngân sách?
Cách hỏi khác: Xem chi tiết dòng ngân sách; Xem danh sách dòng
Hệ thống mở giao diện danh sách, bảng xoay và biểu đồ của các dòng ngân sách thuộc ngân sách hiện tại khi nhấn nút Budget Lines.
Xem mục Budget Lines.

#### Ngân sách: Giá trị thực tế được tính như thế nào?
Cách hỏi khác: Cách tính tổng giá trị thực tế; Công thức tính giá trị thực tế
Giá trị thực tế là tổng của trường Giá trị thực tế từ các dòng ngân sách thuộc ngân sách này.
Ví dụ số liệu minh họa:
- Dòng 1: Giá trị thực tế = 50
- Dòng 2: Giá trị thực tế = 100
Kết quả hiển thị trên ngân sách: Giá trị thực tế: 150.
Xem mục Công thức tính.

#### Ngân sách: % Thực tế / Kế hoạch được tính như thế nào?
Cách hỏi khác: Cách tính tỷ lệ thực tế trên kế hoạch; Công thức tính % thực tế
% Thực tế / Kế hoạch là trung bình của trường % Thực tế / Kế hoạch từ các dòng ngân sách thuộc ngân sách này.
Ví dụ số liệu minh họa:
- Dòng 1: % Thực tế / Kế hoạch = 50%
- Dòng 2: % Thực tế / Kế hoạch = 50%
Kết quả hiển thị trên ngân sách: % Thực tế / Kế hoạch: 50%.
Xem mục Công thức tính.

#### Ngân sách: Giá trị lý thuyết được tính như thế nào?
Cách hỏi khác: Cách tính tổng giá trị lý thuyết; Công thức tính giá trị lý thuyết
Giá trị lý thuyết là tổng của trường Giá trị lý thuyết từ các dòng ngân sách thuộc ngân sách này.
Ví dụ số liệu minh họa:
- Dòng 1: Giá trị lý thuyết = 100
- Dòng 2: Giá trị lý thuyết = 200
Kết quả hiển thị trên ngân sách: Giá trị lý thuyết: 300.
Xem mục Công thức tính.

#### Ngân sách: Các trường nào tự động điền khi tạo mới?
Cách hỏi khác: Trường nào tự lấy giá trị khi tạo mới; Các trường mặc định khi tạo mới
Người phụ trách mặc định tính lúc tạo mới.
Trạng thái mặc định là Dự thảo.
Công ty mặc định tính lúc tạo mới.
Budget Type mặc định là Expense.
Alert Threshold (%) mặc định là 0.9.
Xem mục Giá trị tự động điền.

#### Ngân sách: Ai có quyền quản trị ngân sách?
Cách hỏi khác: Ai được quyền đầy đủ trên dữ liệu ngân sách; Phân quyền quản trị ngân sách
Vai trò Quản trị ngân sách có quyền đầy đủ trên dữ liệu ngân sách.
Vai trò Quản lý kế toán có quyền đầy đủ trên dữ liệu ngân sách.
Xem mục Phân quyền.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập vào các đường dẫn sau để quản lý ngân sách:
- Invoicing ‣ Budgets ‣ Budgets
- Jobs ‣ Projects ‣ Project Budgets

Các danh mục cần khai báo trước:
- Người phụ trách
- Công ty
- Tiền tệ
- Revision Of
- Job Cost Sheet

Các tham số cần bật:
- chưa xác định [?]

Cách cấp số chứng từ:
- không có

## Quy trình

Dự thảo -> Đã xác nhận -> Revised -> Đã duyệt -> Hoàn thành / Đã hủy

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Dự thảo | Đã xác nhận | Confirm | Chưa xác định [?] | Trạng thái khác Dự thảo |
| Đã xác nhận | Đã duyệt | Approve | Chưa xác định [?] | Trạng thái khác Đã xác nhận |
| Đã duyệt | Revised | Revise | Chưa xác định [?] | Trạng thái khác Đã duyệt |
| Đã duyệt | Hoàn thành | Done | Chưa xác định [?] | Trạng thái khác Đã duyệt |
| Đã hủy | Dự thảo | Reset to Draft | Chưa xác định [?] | Trạng thái khác Đã hủy |
| Không thuộc (Đã xác nhận, Đã duyệt, Hoàn thành) | Đã hủy | Cancel Budget | Chưa xác định [?] | Chưa xác định [?] |

> **Lưu ý:** Khi thực hiện hành động duyệt, hệ thống sẽ chuyển trạng thái sang Revised nếu ngân sách có các bản ghi con, ngược lại sẽ chuyển sang Đã duyệt.

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới
1. Truy cập menu Project Budgets.
2. Chọn tạo mới để nhập các thông tin bắt buộc:
   - Tên ngân sách
   - Ngày bắt đầu
   - Ngày kết thúc
   - Trạng thái
   - Công ty
   - Budget Type
3. Nhấn nút Generate để khởi tạo dữ liệu.
Kết quả: Hệ thống tạo mới bản ghi ngân sách với các thông tin cơ bản.

### Xác nhận
1. Chọn bản ghi ngân sách có trạng thái khác Dự thảo.
2. Nhấn nút Confirm.
Kết quả: Bản ghi được chuyển sang trạng thái xác nhận.

### Duyệt
1. Chọn bản ghi ngân sách có trạng thái khác Đã xác nhận.
2. Nhấn nút Approve.
Kết quả: Trạng thái của bản ghi chuyển thành Đã duyệt.

### Hoàn thành
1. Chọn bản ghi ngân sách có trạng thái khác Đã duyệt.
2. Nhấn nút Done.
Kết quả: Bản ghi được chuyển sang trạng thái Hoàn thành.

### Hủy
1. Chọn bản ghi ngân sách có trạng thái không thuộc (Đã xác nhận, Đã duyệt, Hoàn thành).
2. Nhấn nút Cancel Budget.
Kết quả: Bản ghi ngân sách bị hủy.

### Điều chỉnh
1. Chọn bản ghi ngân sách có trạng thái khác Đã duyệt.
2. Nhấn nút Revise.
Kết quả: Bản ghi được đưa về trạng thái cho phép chỉnh sửa.

### Khôi phục dự thảo
1. Chọn bản ghi ngân sách có trạng thái khác Đã hủy.
2. Nhấn nút Reset to Draft.
Kết quả: Bản ghi được đưa về trạng thái Dự thảo.

### Xem chi tiết dòng ngân sách
1. Nhấn nút Budget Lines để xem danh sách các dòng ngân sách.
2. Nhấn nút Cost Sheet để xem bảng chi phí.
3. Nhấn nút Cost Sheet Lines để xem chi tiết các dòng trong bảng chi phí.
4. Nhấn nút Entries... để xem các bút toán liên quan.
Kết quả: Hệ thống hiển thị thông tin chi tiết tương ứng với nút được chọn.

## Kịch bản minh họa

Người dùng tạo mới một bản ghi ngân sách với trạng thái Dự thảo.
Người dùng nhập các dòng ngân sách với số liệu minh họa sau:
- Dòng 1: Giá trị kế hoạch = 100, Giá trị thực tế = 50, % Thực tế / Kế hoạch = 50%, % Thực tế / Lý thuyết = 40%, Giá trị lý thuyết = 100.
- Dòng 2: Giá trị kế hoạch = 200, Giá trị thực tế = 100, % Thực tế / Kế hoạch = 50%, % Thực tế / Lý thuyết = 33.33%, Giá trị lý thuyết = 200.

Hệ thống tự động tính toán và hiển thị các giá trị sau trên bản ghi:
- Giá trị kế hoạch: 300
- Giá trị thực tế: 150
- % Thực tế / Kế hoạch: 50%
- % Thực tế / Lý thuyết: 36.67%
- Giá trị lý thuyết: 300

Người dùng nhấn nút Confirm để chuyển trạng thái sang Đã xác nhận.
Người dùng nhấn nút Approve để thực hiện phê duyệt. Vì bản ghi hiện tại không có các bản ghi con, hệ thống chuyển trạng thái sang Đã duyệt.

### Kịch bản phê duyệt ngân sách có bản ghi con

Người dùng tạo mới một bản ghi ngân sách với trạng thái Dự thảo.
Người dùng nhập các dòng ngân sách với số liệu minh họa sau:
- Dòng 1: Giá trị kế hoạch = 100, Giá trị thực tế = 50, % Thực tế / Kế hoạch = 50%, % Thực tế / Lý thuyết = 40%, Giá trị lý thuyết = 100.
- Dòng 2: Giá trị kế hoạch = 200, Giá trị thực tế = 100, % Thực tế / Kế hoạch = 50%, % Thực tế / Lý thuyết = 33.33%, Giá trị lý thuyết = 200.

Hệ thống tự động tính toán và hiển thị các giá trị sau trên bản ghi:
- Giá trị kế hoạch: 300
- Giá trị thực tế: 150
- % Thực tế / Kế hoạch: 50%
- % Thực tế / Lý thuyết: 36.67%
- Giá trị lý thuyết: 300

Người dùng nhấn nút Confirm để chuyển trạng thái sang Đã xác nhận.
Người dùng nhấn nút Approve để thực hiện phê duyệt. Vì bản ghi hiện tại có các bản ghi con, hệ thống chuyển trạng thái sang Revised.

> **Lưu ý:** Khi thực hiện hành động duyệt, hệ thống sẽ chuyển trạng thái sang Revised nếu ngân sách có các bản ghi con, ngược lại sẽ chuyển sang Đã duyệt.

Chứng từ được sinh:
Chưa xác định [?]

Bút toán Nợ/Có:
Chưa xác định [?]

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (19 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tên ngân sách | Budget Name | Đặt tên cho ngân sách. | Tùy chỉnh Xboss |
| Người phụ trách | Responsible | Chỉ định người phụ trách quản lý ngân sách. | Tùy chỉnh Xboss |
| Ngày bắt đầu | Start Date | Xác định ngày bắt đầu của ngân sách. | Tùy chỉnh Xboss |
| Ngày kết thúc | End Date | Xác định ngày kết thúc của ngân sách. | Tùy chỉnh Xboss |
| Trạng thái | Status | Theo dõi trạng thái hiện tại của ngân sách. | Tùy chỉnh Xboss |
| Hạng mục ngân sách | Budget Lines | Quản lý các hạng mục ngân sách. | Tùy chỉnh Xboss |
| Công ty | Company | Chọn công ty quản lý ngân sách. | Tùy chỉnh Xboss |
| Tiền tệ | Currency Id | Chọn loại tiền tệ sử dụng. | Tùy chỉnh Xboss |
| Chỉ các phát sinh đã vào sổ | Posted Journal Items Only | Chỉ tính toán dựa trên các bút toán đã vào sổ. | Tùy chỉnh Xboss |
| Giá trị kế hoạch | Planned Amount | Xác định số tiền dự kiến thu hoặc chi. | Tùy chỉnh Xboss |
| Giá trị thực tế | Actual Amount | Xác định số tiền thực tế đã thu hoặc chi. | Tùy chỉnh Xboss |
| Giá trị lý thuyết | Theoretical Amount | Xác định số tiền dự kiến phải đạt được tại thời điểm này. | Tùy chỉnh Xboss |
| % Thực tế / Kế hoạch | Actual vs Planned % | Theo dõi tỷ lệ phần trăm thực tế so với kế hoạch. | Tùy chỉnh Xboss |
| % Thực tế / Lý thuyết | Actual vs Theoretical % | Theo dõi tỷ lệ phần trăm thực tế so với lý thuyết. | Tùy chỉnh Xboss |
| Budget Type | Budget Type | - | Tùy chỉnh Xboss |
| Revision Of | Revision Of | Liên kết với bản ngân sách gốc. | Tùy chỉnh Xboss |
| Revisions | Revisions | Quản lý các bản ngân sách sửa đổi. | Tùy chỉnh Xboss |
| Alert Threshold (%) | Alert Threshold (%) | Thiết lập ngưỡng cảnh báo ngân sách. | Tùy chỉnh Xboss |
| Job Cost Sheet | Job Cost Sheet | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tên ngân sách | Người dùng nhập | - | Luôn bắt buộc | Khóa khi Trạng thái khác Dự thảo hoặc Trạng thái là Hoàn thành |
| Người phụ trách | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Khóa khi Trạng thái khác Dự thảo |
| Ngày bắt đầu | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Ngày kết thúc | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Trạng thái | Hệ thống điền | mặc định Dự thảo | Luôn bắt buộc | Không sửa tay |
| Hạng mục ngân sách | Người dùng nhập | - | - | Khóa khi Trạng thái khác Dự thảo |
| Công ty | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Luôn sửa được |
| Tiền tệ | Tự lấy | lấy từ Công ty | - | Luôn sửa được |
| Chỉ các phát sinh đã vào sổ | Người dùng nhập | - | - | Luôn sửa được |
| Giá trị kế hoạch | Tự tính | tự tính | - | Luôn sửa được |
| Giá trị thực tế | Tự tính | tự tính | - | Luôn sửa được |
| Giá trị lý thuyết | Tự tính | tự tính | - | Luôn sửa được |
| % Thực tế / Kế hoạch | Tự tính | tự tính | - | Luôn sửa được |
| % Thực tế / Lý thuyết | Tự tính | tự tính | - | Luôn sửa được |
| Budget Type | Người dùng nhập | mặc định Expense | Luôn bắt buộc | Khóa khi Trạng thái khác Dự thảo |
| Revision Of | Người dùng nhập | - | - | Khóa khi Trạng thái khác Dự thảo |
| Revisions | Người dùng nhập | - | - | Luôn sửa được |
| Alert Threshold (%) | Người dùng nhập | mặc định 0.9 | - | Khóa khi Trạng thái khác Dự thảo |
| Job Cost Sheet | Hệ thống điền | - | - | Không sửa tay |

### Trường lựa chọn

Giá trị của Trạng thái:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Dự thảo | Chứng từ đang trong quá trình soạn thảo |
| Đã xác nhận | Chứng từ đã được xác nhận |
| Revised | Chứng từ đã được chỉnh sửa |
| Đã duyệt | Đã duyệt chứng từ |
| Hoàn thành | Chứng từ đã hoàn thành |
| Đã hủy | Chứng từ đã bị hủy |

Giá trị của Budget Type:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Revenue | - |
| Expense | - |
| Both | - |

## Giá trị tự động điền

Lúc tạo mới:
- Người phụ trách: mặc định tính lúc tạo mới [Code]
- Trạng thái: mặc định Dự thảo
- Công ty: mặc định tính lúc tạo mới [Code]
- Budget Type: mặc định Expense
- Alert Threshold (%): mặc định 0.9

Khi bấm nút:
- Approve: ghi Trạng thái

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Confirm | ẩn khi Trạng thái khác Dự thảo | - | Tùy chỉnh Xboss | có |
| Approve | ẩn khi Trạng thái khác Đã xác nhận | - | Tùy chỉnh Xboss | có |
| Revise | ẩn khi Trạng thái khác Đã duyệt | - | Tùy chỉnh Xboss | có |
| Done | ẩn khi Trạng thái khác Đã duyệt | - | Tùy chỉnh Xboss | có |
| Reset to Draft | ẩn khi Trạng thái khác Đã hủy | - | Tùy chỉnh Xboss | có |
| Cancel Budget | ẩn khi Trạng thái không thuộc (Đã xác nhận, Đã duyệt, Hoàn thành) | - | Tùy chỉnh Xboss | chưa lập |
| Entries... | luôn hiện | - | - | có |
| Generate | luôn hiện | - | - | có |
| Budget Lines | luôn hiện | analytic accounting | Tùy chỉnh Xboss | có |
| Cost Sheet | luôn hiện | - | Tùy chỉnh Xboss | có |
| Cost Sheet Lines | luôn hiện | - | Tùy chỉnh Xboss | có |

#### Approve
- Kích hoạt: nút Approve trên Ngân sách
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái khác Đã xác nhận
- Các bước xử lý:
  1. Hệ thống kiểm tra các bản ghi Ngân sách cấp trên có trạng thái là Đã duyệt hay không.
  2. Nếu có, hệ thống chuyển trạng thái các bản ghi đó sang Revised.
  3. Hệ thống kiểm tra các bản ghi Ngân sách hiện tại.
  4. Nếu bản ghi hiện tại có các bản ghi con, hệ thống chuyển trạng thái sang Revised.
  5. Nếu bản ghi hiện tại không có bản ghi con, hệ thống chuyển trạng thái sang Đã duyệt.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: Trạng thái thay đổi; chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Cost Sheet Lines
- Kích hoạt: nút Cost Sheet Lines trên Ngân sách
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống lấy danh sách các dòng từ trường Dòng ngân sách giao thoa
  2. Hệ thống lọc danh sách dòng chi phí tương ứng với các dòng ngân sách giao thoa
  3. Hệ thống hiển thị cửa sổ danh sách dòng chi phí dựa trên danh sách đã lọc
- Dữ liệu tự lấy: danh sách dòng chi phí lấy từ Dòng ngân sách giao thoa
- Kết quả: hiển thị danh sách dòng chi phí; chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Cost Sheet
- Kích hoạt: nút Cost Sheet trên Ngân sách
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống xác định danh sách các phiếu chi phí dựa trên các dòng ngân sách có liên kết với phiếu chi phí.
  2. Hệ thống mở cửa sổ hiển thị danh sách các phiếu chi phí này.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Revise
- Kích hoạt: nút Revise trên Ngân sách
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái khác Đã duyệt
- Các bước xử lý:
  1. Hệ thống tạo bản sao của Ngân sách hiện tại với tên mới theo định dạng "REV [Tên ngân sách]"
  2. Hệ thống thiết lập trường Liên kết ngân sách là ID của ngân sách hiện tại
  3. Hệ thống thiết lập Loại ngân sách của bản sao bằng với Loại ngân sách của ngân sách hiện tại
  4. Hệ thống thêm bản ghi mới vào danh sách ngân sách
  5. Hệ thống gửi thông báo vào nhật ký hoạt động với nội dung "New revision" kèm liên kết đến bản ghi mới
  6. Hệ thống chuyển hướng người dùng đến danh sách ngân sách chứa bản ghi mới
- Dữ liệu tự lấy: Tên ngân sách, Liên kết ngân sách, Loại ngân sách
- Kết quả: sinh Ngân sách ở trạng thái Dự thảo; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: ghi nhật ký hoạt động
- Hoàn tác: không hoàn tác được

#### Budget Lines
- Kích hoạt: nút Budget Lines trên Ngân sách
- Ai được chạy: analytic accounting. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống mở giao diện danh sách, bảng xoay và biểu đồ của các dòng ngân sách thuộc ngân sách hiện tại.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Reset to Draft
- Kích hoạt: nút Reset to Draft trên Ngân sách
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái khác Đã hủy
- Các bước xử lý:
  1. Chuyển trạng thái của Ngân sách về Dự thảo
- Dữ liệu tự lấy: không có
- Kết quả: Trạng thái đổi thành Dự thảo; không sinh chứng từ; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Done
- Kích hoạt: nút Done trên Ngân sách
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái khác Hoàn thành
- Các bước xử lý:
  1. Hệ thống cập nhật trạng thái thành Hoàn thành
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trạng thái đổi thành Hoàn thành; không sinh chứng từ; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Confirm
- Kích hoạt: nút Confirm trên Ngân sách
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái khác Dự thảo.
- Các bước xử lý:
  1. Hệ thống cập nhật trạng thái thành Đã xác nhận.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trạng thái đổi thành Đã xác nhận; chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Các nút dưới đây chưa lập phiếu (vượt giới hạn số phiếu của lần chạy): Cancel Budget.

## Công thức tính

Mức tin cậy: [Code]

### Công thức tính

Giá trị kế hoạch
Công thức: Tổng của trường Giá trị kế hoạch từ các dòng ngân sách thuộc ngân sách này. [Code]

Giá trị thực tế
Công thức: Tổng của trường Giá trị thực tế từ các dòng ngân sách thuộc ngân sách này. [Code]

% Thực tế / Kế hoạch
Công thức: Trung bình của trường % Thực tế / Kế hoạch từ các dòng ngân sách thuộc ngân sách này. [Code]

% Thực tế / Lý thuyết
Công thức: Trung bình của trường % Thực tế / Lý thuyết từ các dòng ngân sách thuộc ngân sách này. [Code]

Giá trị lý thuyết
Công thức: Tổng của trường Giá trị lý thuyết từ các dòng ngân sách thuộc ngân sách này. [Code]

Ví dụ minh họa
Giả sử ngân sách có các dòng sau:
- Dòng 1: Giá trị kế hoạch = 100, Giá trị thực tế = 50, % Thực tế / Kế hoạch = 50%, % Thực tế / Lý thuyết = 40%, Giá trị lý thuyết = 100.
- Dòng 2: Giá trị kế hoạch = 200, Giá trị thực tế = 100, % Thực tế / Kế hoạch = 50%, % Thực tế / Lý thuyết = 33.33%, Giá trị lý thuyết = 200.

Kết quả hiển thị trên ngân sách:
- Giá trị kế hoạch: 300
- Giá trị thực tế: 150
- % Thực tế / Kế hoạch: 50%
- % Thực tế / Lý thuyết: 36.67%
- Giá trị lý thuyết: 300

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu | "You may not be able to delete a budget when its status is not Draft." | [?] |
| Lưu thay đổi Revision Of | "You cannot create recursive revision of budget." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Tên ngân sách | Dự thảo | Cho phép sửa |
| Tên ngân sách | Khác Dự thảo hoặc Hoàn thành | Khóa |
| Người phụ trách | Dự thảo | Cho phép sửa |
| Người phụ trách | Khác Dự thảo | Khóa |
| Trạng thái | - | Không sửa tay |
| Hạng mục ngân sách | Dự thảo | Cho phép sửa |
| Hạng mục ngân sách | Khác Dự thảo | Khóa |
| Budget Type | Dự thảo | Cho phép sửa |
| Budget Type | Khác Dự thảo | Khóa |
| Revision Of | Dự thảo | Cho phép sửa |
| Revision Of | Khác Dự thảo | Khóa |
| Alert Threshold (%) | Dự thảo | Cho phép sửa |
| Alert Threshold (%) | Khác Dự thảo | Khóa |
| Job Cost Sheet | - | Không sửa tay |

Chi tiết điều kiện thêm và xóa:

*   Thêm: Hệ thống kiểm tra để không cho phép tạo phiên bản sửa đổi đệ quy của ngân sách.
*   Xóa: Chưa xác định [?].

> **Lưu ý:** Trường Trạng thái và Job Cost Sheet không cho phép chỉnh sửa trực tiếp.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Mức tin cậy: [?]

### Tự động chạy và thông báo

Hệ thống không có cấu hình chạy tự động cho nghiệp vụ này.

Hệ thống không có hành động tự động.

Hệ thống không gửi email tự động.

Hệ thống không có việc cần làm.

Hệ thống không ghi theo dõi thay đổi trên chứng từ.

Hệ thống thực hiện tác động phụ khi tạo ngân sách: gửi thông báo tin nhắn.

## Liên kết phân hệ khác

Không có phát sinh sang phân hệ khác trong dữ kiện.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Show Accounting Features - Readonly | có | - | - | - |
| budget user own | có | có | có | có |
| budget admin | có | có | có | có |
| Billing Administrator | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn do hệ thống áp dụng quy tắc lọc đa công ty cho mọi người. Quy tắc lọc cá nhân chỉ áp dụng cho nhóm người dùng sở hữu ngân sách cá nhân.

Quyền truy cập được gộp từ các nhóm người dùng. Quy tắc toàn cục yêu cầu thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các nhóm. Các trường và nút liên quan đến Dòng ngân sách bị ẩn đối với nhóm người dùng chỉ có quyền xem. Hệ thống thực hiện tính toán các giá trị kế hoạch và thực tế bằng cách vượt phân quyền để đảm bảo tính chính xác của dữ liệu.

Vai trò Quản trị ngân sách có quyền đầy đủ trên dữ liệu ngân sách. Vai trò Người dùng ngân sách cá nhân chỉ có quyền trên dữ liệu của chính họ. Vai trò Người dùng chỉ xem có quyền xem trên toàn bộ dữ liệu ngân sách. Vai trò Quản lý kế toán có quyền đầy đủ trên dữ liệu ngân sách.

> **Lưu ý:** Các quyền hạn cụ thể của vai trò Người dùng thông thường chưa xác định [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Hạng mục ngân sách | Danh sách dòng con của chứng từ | Hạng mục ngân sách |
| Revisions | Danh sách dòng con của chứng từ | Ngân sách |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-DA-010 | Hệ thống sử dụng quyền hệ thống để tính toán tổng số tiền dự kiến trên các dòng ngân sách. | Việc sử dụng quyền hệ thống đảm bảo tính toán chính xác khi người dùng không có quyền truy cập vào các dòng ngân sách liên quan. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/crossovered_budget.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là xử lý logic nghiệp vụ cần thiết. |
| HT-DA-011 | Hệ thống sử dụng quyền hệ thống để tính toán và tổng hợp số liệu thực tế từ các dòng ngân sách. | Việc sử dụng quyền hệ thống đảm bảo dữ liệu được truy cập và tính toán chính xác khi người dùng có quyền hạn hạn chế. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/crossovered_budget.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi cần thiết để truy cập dữ liệu tổng hợp. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/du_an_thi_cong/crossovered_budget.md](../../_tech/du_an_thi_cong/crossovered_budget.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
