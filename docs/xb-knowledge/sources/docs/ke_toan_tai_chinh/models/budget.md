---
title: Ngân sách
linh_vuc: Dự án & Thi công
loai: chung_tu
model: crossovered.budget
do_tin_cay: Code+View
cap_nhat: 2026-11-24
---
# Ngân sách

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-24 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Quản lý ngân sách
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Dự thảo đến Đã xác nhận đến Đã duyệt đến Revised hoặc Hoàn thành hoặc Đã hủy
- [Trường và công thức chính](#công-thức-tính): Giá trị kế hoạch bằng tổng Giá trị kế hoạch của các dòng ngân sách thuộc ngân sách này
- [Nút chính](#nút-bấm-và-chức-năng): Approve, Confirm, Done, Revise, Budget Lines, Reset to Draft, Cost Sheet, Cost Sheet Lines
- [Chặn chính](#quy-tắc-chặn): Không cho phép tạo phiên bản sửa đổi đệ quy của ngân sách
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Ngân sách: Làm thế nào để đưa một ngân sách từ trạng thái Đã hủy trở lại Dự thảo?
Cách hỏi khác: Khôi phục bản thảo từ Đã hủy; đưa về dự thảo từ đã hủy
Nhấn nút **Reset to Draft** khi chọn bản ghi ngân sách ở trạng thái khác Đã hủy. Bản ghi được đưa trở lại trạng thái Dự thảo.
Xem mục Khôi phục bản thảo

#### Ngân sách: Nút Approve có tác dụng gì và khi nào trạng thái chuyển thành Revised?
Cách hỏi khác: Nút Approve làm gì; điều kiện chuyển sang Revised
Nút **Approve** cập nhật trạng thái của bản ghi. Nếu ngân sách có các bản ghi con, trạng thái chuyển thành Revised; nếu không có bản ghi con, trạng thái chuyển thành Đã duyệt.
Xem mục Duyệt

#### Ngân sách: Làm thế nào để tạo một bản sao ngân sách với tên mới theo định dạng "REV [Tên ngân sách]"?
Cách hỏi khác: Cách tạo bản sửa đổi ngân sách; nút Revise làm gì
Nhấn nút **Revise** khi bản ghi ở trạng thái khác Đã duyệt. Hệ thống tạo bản sao với tên mới, thiết lập ID cha và loại ngân sách bằng với bản ghi hiện tại, sau đó gửi thông báo vào nhật ký hoạt động.
Xem mục Điều chỉnh

#### Ngân sách: Tại sao không thể tạo phiên bản sửa đổi đệ quy của ngân sách?
Cách hỏi khác: Lỗi tạo phiên bản sửa đổi đệ quy; không cho tạo revision đệ quy
Hệ thống không cho phép tạo phiên bản sửa đổi đệ quy của ngân sách. Cách xử lý chưa xác định [?].
Xem mục Sửa và xóa theo trạng thái

#### Ngân sách: Làm thế nào để xem danh sách các dòng ngân sách thuộc ngân sách hiện tại?
Cách hỏi khác: Xem dòng ngân sách; nút Budget Lines
Nhấn nút **Budget Lines** trên bản ghi ngân sách. Hệ thống mở giao diện danh sách, bảng xoay và biểu đồ cho các dòng ngân sách thuộc ngân sách hiện tại.
Xem mục Nút bấm và chức năng

#### Ngân sách: Giá trị thực tế và Giá trị kế hoạch được tính toán như thế nào?
Cách hỏi khác: Công thức tính giá trị thực tế; cách tính giá trị kế hoạch
Giá trị kế hoạch bằng tổng Giá trị kế hoạch của các dòng ngân sách thuộc ngân sách này. Giá trị thực tế bằng tổng Giá trị thực tế của các dòng ngân sách thuộc ngân sách này.
Ví dụ: Nếu ngân sách có 2 dòng với Giá trị kế hoạch lần lượt là 100 và 200, Giá trị kế hoạch hiển thị sẽ là 300 (số liệu minh họa).
Xem mục Công thức tính

#### Ngân sách: Các trường nào tự động điền khi tạo mới?
Cách hỏi khác: Trường nào tự lấy dữ liệu khi tạo mới; Tự động điền khi tạo mới
Người phụ trách mặc định tính lúc tạo mới. Trạng thái mặc định là Dự thảo. Công ty mặc định tính lúc tạo mới. Budget Type mặc định là Expense. Alert Threshold (%) mặc định là 0.9.
Xem mục Giá trị tự động điền.

#### Ngân sách: Khi bấm nút Approve, hệ thống tự động cập nhật gì?
Cách hỏi khác: Nút Approve tự động điền gì; Cập nhật gì khi duyệt
Hệ thống cập nhật trường Trạng thái.
Lưu ý: Khi thực hiện nút Approve, nếu ngân sách có các bản ghi con, trạng thái sẽ chuyển thành Revised; nếu không có bản ghi con, trạng thái chuyển thành Đã duyệt.
Xem mục Quy trình.

#### Ngân sách: Ai có quyền quản lý ngân sách?
Cách hỏi khác: Phân quyền ngân sách; Ai được xem ngân sách
Nhóm Quản trị ngân sách và Quản lý kế toán có quyền đầy đủ trên dữ liệu. Nhóm Người dùng ngân sách cá nhân chỉ thấy dữ liệu của chính mình. Nhóm Chỉ đọc chỉ có quyền xem.
Xem mục Phân quyền.

#### Ngân sách: Làm thế nào để tạo bản sao ngân sách với tên mới?
Cách hỏi khác: Cách tạo phiên bản sửa đổi; Nút Revise làm gì
Nhấn nút Revise khi ngân sách ở trạng thái khác Đã duyệt. Hệ thống tạo bản sao của Ngân sách với tên mới theo định dạng "REV [Tên ngân sách]", thiết lập trường ID cha là Ngân sách hiện tại và loại ngân sách bằng với Ngân sách hiện tại.
Xem mục Nút bấm và chức năng.

#### Ngân sách: Làm thế nào để khôi phục ngân sách từ trạng thái Đã hủy?
Cách hỏi khác: Cách Reset to Draft; Khôi phục bản thảo
Chọn bản ghi ngân sách ở trạng thái khác Đã hủy và nhấn nút Reset to Draft. Kết quả là bản ghi được đưa trở lại trạng thái Dự thảo.
Xem mục Khôi phục bản thảo.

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

Các trường bắt buộc nhập khi tạo mới:
- Tên ngân sách
- Ngày bắt đầu
- Ngày kết thúc
- Trạng thái
- Công ty
- Budget Type

Cách cấp số chứng từ: không có.

## Quy trình

Dự thảo -> Đã xác nhận -> Revised -> Đã duyệt -> Hoàn thành / Đã hủy

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Dự thảo | Đã xác nhận | Confirm | Chưa xác định [?] | Trạng thái khác Dự thảo |
| Đã xác nhận | Đã duyệt | Approve | Chưa xác định [?] | Trạng thái khác Đã xác nhận |
| Đã duyệt | Revised | Revise | Chưa xác định [?] | Trạng thái khác Đã duyệt |
| Đã duyệt | Hoàn thành | Done | Chưa xác định [?] | Trạng thái khác Đã duyệt |
| Đã hủy | Dự thảo | Reset to Draft | Chưa xác định [?] | Trạng thái khác Đã hủy |
| Dự thảo, Đã xác nhận, Đã duyệt, Hoàn thành | Đã hủy | Cancel Budget | Chưa xác định [?] | Trạng thái không thuộc (Đã xác nhận, Đã duyệt, Hoàn thành) |

> **Lưu ý:** Khi thực hiện nút Approve, hệ thống cập nhật trường Trạng thái.

Khi thực hiện nút Approve, nếu ngân sách có các bản ghi con, trạng thái sẽ chuyển thành Revised; nếu không có bản ghi con, trạng thái chuyển thành Đã duyệt [Code].

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới
1. Truy cập menu Project Budgets trong mục Budgets.
2. Chọn tạo mới để nhập các thông tin bắt buộc: Tên ngân sách, Ngày bắt đầu, Ngày kết thúc, Trạng thái, Công ty, và Budget Type.
3. Nhấn nút Generate để khởi tạo dữ liệu.
4. Nhấn nút Budget Lines để nhập các dòng ngân sách.
5. Nhấn nút Cost Sheet và Cost Sheet Lines để thiết lập bảng chi phí.
Kết quả: Hệ thống tạo mới bản ghi ngân sách với các thông tin cơ bản và các dòng chi tiết liên quan.

### Xác nhận
1. Chọn bản ghi ngân sách ở trạng thái khác Dự thảo.
2. Nhấn nút Confirm.
Kết quả: Bản ghi chuyển sang trạng thái Đã xác nhận.

### Duyệt
1. Chọn bản ghi ngân sách ở trạng thái khác Đã xác nhận.
2. Nhấn nút Approve.
Kết quả: Trạng thái của bản ghi chuyển thành Đã duyệt.

### Hoàn thành
1. Chọn bản ghi ngân sách ở trạng thái khác Đã duyệt.
2. Nhấn nút Done.
Kết quả: Bản ghi chuyển sang trạng thái Hoàn thành.

### Điều chỉnh
1. Chọn bản ghi ngân sách ở trạng thái khác Đã duyệt.
2. Nhấn nút Revise.
Kết quả: Bản ghi được đưa về trạng thái cho phép chỉnh sửa.

### Hủy
1. Chọn bản ghi ngân sách có trạng thái không thuộc Đã xác nhận, Đã duyệt, hoặc Hoàn thành.
2. Nhấn nút Cancel Budget.
Kết quả: Bản ghi ngân sách bị hủy.

### Khôi phục bản thảo
1. Chọn bản ghi ngân sách ở trạng thái khác Đã hủy.
2. Nhấn nút Reset to Draft.
Kết quả: Bản ghi được đưa trở lại trạng thái Dự thảo.

## Kịch bản minh họa

Kịch bản này mô tả quy trình phê duyệt một ngân sách đơn giản không chứa các dòng ngân sách con.

1. Người dùng tạo mới ngân sách với trạng thái Dự thảo.
2. Người dùng nhập các dòng ngân sách với dữ liệu sau (số liệu minh họa):
   - Dòng 1: Giá trị kế hoạch = 100, Giá trị thực tế = 50, Giá trị lý thuyết = 80.
3. Người dùng nhấn nút Confirm để chuyển trạng thái sang Đã xác nhận.
4. Người dùng nhấn nút Approve. Hệ thống kiểm tra và xác định ngân sách hiện tại không có bản ghi con.
5. Hệ thống tự động cập nhật trạng thái sang Đã duyệt.
6. Các giá trị hiển thị trên ngân sách được hệ thống tự động tính toán:
   - Giá trị kế hoạch: 100
   - Giá trị thực tế: 50
   - Giá trị lý thuyết: 80
   - % Thực tế / Kế hoạch: 50%
   - % Thực tế / Lý thuyết: 62.5%

### Duyệt ngân sách có bản ghi con

Kịch bản này mô tả quy trình phê duyệt ngân sách khi có sự hiện diện của các bản ghi con.

1. Người dùng tạo mới ngân sách với trạng thái Dự thảo.
2. Người dùng nhập các dòng ngân sách với dữ liệu sau (số liệu minh họa):
   - Dòng 1: Giá trị kế hoạch = 100, Giá trị thực tế = 50, Giá trị lý thuyết = 80, % Thực tế / Kế hoạch = 50%, % Thực tế / Lý thuyết = 62.5%.
   - Dòng 2: Giá trị kế hoạch = 200, Giá trị thực tế = 100, Giá trị lý thuyết = 150, % Thực tế / Kế hoạch = 50%, % Thực tế / Lý thuyết = 66.6%.
3. Người dùng nhấn nút Confirm để chuyển trạng thái sang Đã xác nhận.
4. Người dùng nhấn nút Approve. Hệ thống kiểm tra và xác định ngân sách hiện tại có các bản ghi con.
5. Hệ thống cập nhật trạng thái sang Revised.
6. Các giá trị hiển thị trên ngân sách được hệ thống tự động tính toán:
   - Giá trị kế hoạch: 300
   - Giá trị thực tế: 150
   - Giá trị lý thuyết: 230
   - % Thực tế / Kế hoạch: 50%
   - % Thực tế / Lý thuyết: 64.55%

> **Lưu ý:** Hệ thống chưa xác định [?] các bút toán Nợ/Có phát sinh từ các bước trên.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (19 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tên ngân sách | Budget Name | Dùng để đặt tên cho ngân sách. | Tùy chỉnh Xboss |
| Người phụ trách | Responsible | Xác định người chịu trách nhiệm quản lý ngân sách. | Tùy chỉnh Xboss |
| Ngày bắt đầu | Start Date | Xác định thời điểm bắt đầu của ngân sách. | Tùy chỉnh Xboss |
| Ngày kết thúc | End Date | Xác định thời điểm kết thúc của ngân sách. | Tùy chỉnh Xboss |
| Trạng thái | Status | Theo dõi trạng thái hiện tại của ngân sách. | Tùy chỉnh Xboss |
| Hạng mục ngân sách | Budget Lines | Quản lý các hạng mục ngân sách chi tiết. | Tùy chỉnh Xboss |
| Công ty | Company | Chọn công ty quản lý ngân sách. | Tùy chỉnh Xboss |
| Tiền tệ | Currency Id | Chọn loại tiền tệ sử dụng cho ngân sách. | Tùy chỉnh Xboss |
| Chỉ các phát sinh đã vào sổ | Posted Journal Items Only | Chỉ tính toán dựa trên các bút toán đã vào sổ. | Tùy chỉnh Xboss |
| Giá trị kế hoạch | Planned Amount | Xác định số tiền dự kiến thu hoặc chi. | Tùy chỉnh Xboss |
| Giá trị thực tế | Actual Amount | Xác định số tiền thực tế đã thu hoặc chi. | Tùy chỉnh Xboss |
| Giá trị lý thuyết | Theoretical Amount | Xác định số tiền dự kiến phải đạt được tại thời điểm hiện tại. | Tùy chỉnh Xboss |
| % Thực tế / Kế hoạch | Actual vs Planned % | Theo dõi tỷ lệ phần trăm thực tế so với kế hoạch. | Tùy chỉnh Xboss |
| % Thực tế / Lý thuyết | Actual vs Theoretical % | Theo dõi tỷ lệ phần trăm thực tế so với lý thuyết. | Tùy chỉnh Xboss |
| Budget Type | Budget Type | - | Tùy chỉnh Xboss |
| Revision Of | Revision Of | Xác định bản sửa đổi của ngân sách. | Tùy chỉnh Xboss |
| Revisions | Revisions | Quản lý các bản sửa đổi của ngân sách. | Tùy chỉnh Xboss |
| Alert Threshold (%) | Alert Threshold (%) | Thiết lập ngưỡng phần trăm để kích hoạt cảnh báo. | Tùy chỉnh Xboss |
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
| Đã xác nhận | Chứng từ đã được kiểm tra và xác nhận |
| Revised | Chứng từ đã được chỉnh sửa |
| Đã duyệt | Đã được phê duyệt |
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
  1. Hệ thống kiểm tra các bản ghi ngân sách cha có trạng thái Đã duyệt hay không.
  2. Hệ thống cập nhật trạng thái của các bản ghi ngân sách cha đó thành Revised.
  3. Hệ thống kiểm tra các bản ghi ngân sách hiện tại.
  4. Nếu bản ghi ngân sách hiện tại có các bản ghi con, hệ thống cập nhật trạng thái thành Revised.
  5. Nếu bản ghi ngân sách hiện tại không có bản ghi con, hệ thống cập nhật trạng thái thành Đã duyệt.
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
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Cost Sheet
- Kích hoạt: nút Cost Sheet trên Ngân sách
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống tìm các dòng ngân sách có liên kết với Cost Sheet.
  2. Hệ thống mở cửa sổ hiển thị danh sách Cost Sheet tương ứng với các dòng ngân sách đó.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Revise
- Kích hoạt: nút Revise trên Ngân sách
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái khác Đã duyệt
- Các bước xử lý:
  1. Hệ thống tạo bản sao của Ngân sách với tên mới theo định dạng "REV [Tên ngân sách]"
  2. Hệ thống thiết lập trường ID cha là Ngân sách hiện tại
  3. Hệ thống thiết lập loại ngân sách bằng với Ngân sách hiện tại
  4. Hệ thống thêm bản ghi mới vào danh sách
  5. Hệ thống gửi thông báo vào nhật ký hoạt động với nội dung "New revision" kèm liên kết đến bản ghi mới
  6. Hệ thống chuyển hướng người dùng đến danh sách các bản ghi mới
- Dữ liệu tự lấy: Tên ngân sách, ID ngân sách, loại ngân sách lấy từ Ngân sách hiện tại
- Kết quả: sinh Ngân sách mới ở trạng thái Dự thảo; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: ghi nhật ký hoạt động
- Hoàn tác: không hoàn tác được

#### Budget Lines
- Kích hoạt: nút Budget Lines trên Ngân sách
- Ai được chạy: analytic accounting. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống mở giao diện danh sách, bảng xoay và biểu đồ cho các dòng ngân sách thuộc ngân sách hiện tại.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Reset to Draft
- Kích hoạt: nút Reset to Draft trên Ngân sách
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái khác Đã hủy
- Các bước xử lý:
  1. Chuyển trạng thái sang Dự thảo
- Dữ liệu tự lấy: không có
- Kết quả: trạng thái đổi thành Dự thảo; không sinh chứng từ; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Done
- Kích hoạt: nút Done trên Ngân sách
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái khác Hoàn thành
- Các bước xử lý:
  1. Cập nhật trạng thái thành Hoàn thành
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
Giá trị kế hoạch bằng tổng Giá trị kế hoạch của các dòng ngân sách thuộc ngân sách này.

Giá trị thực tế
Giá trị thực tế bằng tổng Giá trị thực tế của các dòng ngân sách thuộc ngân sách này.

Giá trị lý thuyết
Giá trị lý thuyết bằng tổng Giá trị lý thuyết của các dòng ngân sách thuộc ngân sách này.

% Thực tế / Kế hoạch
% Thực tế / Kế hoạch bằng giá trị trung bình của % Thực tế / Kế hoạch của các dòng ngân sách thuộc ngân sách này.

% Thực tế / Lý thuyết
% Thực tế / Lý thuyết bằng giá trị trung bình của % Thực tế / Lý thuyết của các dòng ngân sách thuộc ngân sách này.

Làm tròn
Chưa xác định [?].

Ngày
Chưa xác định [?].

Tỷ giá
Chưa xác định [?].

Trường hợp biên
Nếu ngân sách không có dòng ngân sách nào, các giá trị sẽ hiển thị là 0.

Ví dụ minh họa
Giả sử một ngân sách có 2 dòng ngân sách với dữ liệu sau:
- Dòng 1: Giá trị kế hoạch = 100, Giá trị thực tế = 50, Giá trị lý thuyết = 80, % Thực tế / Kế hoạch = 50%, % Thực tế / Lý thuyết = 62.5%.
- Dòng 2: Giá trị kế hoạch = 200, Giá trị thực tế = 100, Giá trị lý thuyết = 150, % Thực tế / Kế hoạch = 50%, % Thực tế / Lý thuyết = 66.6%.

Kết quả hiển thị trên ngân sách:
- Giá trị kế hoạch: 300
- Giá trị thực tế: 150
- Giá trị lý thuyết: 230
- % Thực tế / Kế hoạch: 50%
- % Thực tế / Lý thuyết: 64.55%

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

Chi tiết điều kiện thêm/xóa:
- Hệ thống không cho phép tạo phiên bản sửa đổi đệ quy của ngân sách.
- Việc xóa chứng từ chưa xác định [?].

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Mức tin cậy: [?]

### Tự động chạy và thông báo

Hệ thống không có cấu hình chạy tự động cho nghiệp vụ này.

Hành động tự động
Không có.

Thông báo qua email
Không có.

Việc cần làm
Không có.

Ghi theo dõi trên chứng từ
Hệ thống ghi theo dõi thay đổi cho trường Trạng thái.

Tác động phụ
Hệ thống thực hiện hành động gửi thông báo khi có thay đổi.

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

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn do hệ thống có trường công ty và quy tắc lọc theo công ty. Quy tắc lọc toàn cục áp dụng cho mọi người, trong khi quy tắc nhóm chỉ áp dụng cho các thành viên thuộc nhóm cụ thể.

Nhóm Quản trị ngân sách và Quản lý kế toán có quyền đầy đủ trên dữ liệu. Nhóm Người dùng ngân sách cá nhân chỉ thấy dữ liệu của chính mình. Nhóm Chỉ đọc chỉ có quyền xem. Các nút như Dòng ngân sách bị ẩn đối với các nhóm không có quyền tương ứng. Hệ thống thực hiện tính toán các trường như Số tiền kế hoạch, Số tiền thực tế, Số tiền lý thuyết và Tỷ lệ phần trăm thực tế/kế hoạch bằng cách vượt phân quyền.

> **Lưu ý:** Các quyền cụ thể của từng vai trò chưa xác định [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Hạng mục ngân sách | Danh sách dòng con của chứng từ | Hạng mục ngân sách |
| Revisions | Danh sách dòng con của chứng từ | Ngân sách |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-DA-010 | Hệ thống sử dụng quyền hệ thống để tính toán tổng số tiền dự kiến trên các dòng ngân sách của loại ngân sách chéo. | Việc sử dụng quyền hệ thống đảm bảo dữ liệu tính toán được lấy đầy đủ từ các dòng ngân sách chéo, tránh trường hợp người dùng không có quyền truy cập vào các dòng ngân sách đó. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/crossovered_budget.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |
| HT-DA-011 | Hệ thống sử dụng quyền hệ thống để tính toán và tổng hợp số liệu thực tế từ các dòng ngân sách. | Việc sử dụng quyền hệ thống đảm bảo dữ liệu được truy cập và tính toán chính xác khi người dùng có quyền hạn hạn chế. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/crossovered_budget.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi thay đổi logic chuẩn để phục vụ yêu cầu nghiệp vụ. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/du_an_thi_cong/crossovered_budget.md](../../_tech/du_an_thi_cong/crossovered_budget.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
