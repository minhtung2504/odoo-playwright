---
title: Mã công trình vụ việc
linh_vuc: Dự án & Thi công
loai: chung_tu
model: account.analytic.account
do_tin_cay: Code+View
cap_nhat: 2026-11-25
---
# Mã công trình vụ việc

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-25 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Mã công trình vụ việc
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): không có
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Mã công trình vụ việc: Bấm nút Xem hóa đơn mua hàng thì hệ thống làm gì?
Cách hỏi khác: Nút Xem hóa đơn mua hàng dùng để làm gì?; Xem hóa đơn mua hàng như thế nào?
Hệ thống tìm kiếm các bút toán có liên quan đến Mã công trình vụ việc dựa trên tài khoản phân tích, lấy danh sách các chứng từ kế toán từ các bút toán tìm được và mở cửa sổ hiển thị danh sách và biểu mẫu của các hóa đơn mua hàng liên quan. Điều kiện: Số hóa đơn mua hàng là 0. Xem mục Nút bấm và chức năng.

#### Mã công trình vụ việc: Tại sao không thể lưu thay đổi Công ty?
Cách hỏi khác: Tại sao không đổi công ty được?; Lỗi không cho đổi công ty là gì?
Hệ thống báo lỗi "You can't set a different company on your analytic account since there are some analytic items linked to it." khi bạn cố gắng thay đổi công ty trên tài khoản phân tích đã có các mục phân tích liên kết. Xem mục Quy tắc chặn.

#### Mã công trình vụ việc: Bấm nút Xem đơn mua hàng thì hệ thống làm gì?
Cách hỏi khác: Xem đơn mua hàng như thế nào?; Nút Xem đơn mua hàng dùng để làm gì?
Hệ thống tìm kiếm các đơn mua hàng có dòng hóa đơn với tài khoản phân tích trùng với ID của Mã công trình vụ việc và hiển thị danh sách đơn mua hàng tìm được. Nếu chỉ có duy nhất một đơn mua hàng thỏa mãn, hệ thống hiển thị trực tiếp đơn mua hàng đó ở chế độ biểu mẫu. Điều kiện: Số đơn mua hàng là 0. Xem mục Nút bấm và chức năng.

#### Mã công trình vụ việc: Tại sao không thể xóa tài khoản phân tích khi đang sử dụng trong đơn vay?
Cách hỏi khác: Tại sao không xóa được tài khoản phân tích?; Lỗi không xóa được tài khoản phân tích là gì?
Hệ thống báo lỗi "You cannot delete an analytic account that is used in a Loan Borrowing Order." khi bạn cố gắng xóa tài khoản phân tích đang được sử dụng trong đơn vay. Xem mục Quy tắc chặn.

#### Mã công trình vụ việc: Bấm nút Xem dự án thì hệ thống làm gì?
Cách hỏi khác: Xem dự án như thế nào?; Nút Xem dự án dùng để làm gì?
Hệ thống xác định ID của giao diện Kanban dự án và kiểm tra số lượng dự án liên kết. Nếu số lượng dự án liên kết bằng 1, hệ thống hiển thị giao diện biểu mẫu của dự án đó. Nếu số lượng dự án liên kết khác 1, hệ thống hiển thị danh sách dự án thuộc tài khoản phân tích tương ứng dưới dạng giao diện Kanban. Điều kiện: Đếm dự án là 0. Xem mục Nút bấm và chức năng.

#### Mã công trình vụ việc: Làm thế nào để xem hóa đơn?
Cách hỏi khác: Xem hóa đơn ở đâu?; Cách xem hóa đơn?
Hệ thống tìm kiếm các dòng bút toán có liên quan đến Mã công trình vụ việc dựa trên tài khoản phân tích, lấy danh sách các hóa đơn từ các dòng bút toán tìm được và mở cửa sổ hiển thị danh sách hóa đơn khách hàng. Điều kiện: Số hoá đơn là 0. Xem mục Nút bấm và chức năng.

#### Mã công trình vụ việc: Hệ thống tự động điền những thông tin nào khi tạo mới?
Cách hỏi khác: Các trường tự động điền khi tạo mới; thông tin mặc định khi tạo mới là gì?
Hệ thống mặc định Đang hoạt động là True, Công ty được tính lúc tạo mới và Giới hạn chuyển giao vấn đề theo cấp độ nhân viên mặc định là 1. Xem mục Giá trị tự động điền.

#### Mã công trình vụ việc: Có thể thay đổi tên tài khoản khi đã đóng không?
Cách hỏi khác: Chỉnh sửa tên tài khoản khi đóng; thay đổi tên tài khoản khi liên kết với bộ phận nhân sự?
Không thể thay đổi tên tài khoản nếu tài khoản đó liên kết với bộ phận nhân sự. Xem mục Sửa và xóa theo trạng thái.

#### Mã công trình vụ việc: Nút Xem đơn mua hàng hiển thị thông tin gì?
Cách hỏi khác: Xem đơn mua hàng hiển thị gì; nút Xem đơn mua hàng hoạt động thế nào?
Hệ thống tìm kiếm các đơn mua hàng có dòng hóa đơn với tài khoản phân tích trùng với ID của Mã công trình vụ việc và hiển thị danh sách đơn mua hàng tìm được. Nếu chỉ có duy nhất một đơn mua hàng thỏa mãn, hệ thống hiển thị trực tiếp đơn mua hàng đó ở chế độ biểu mẫu. Xem mục Nút bấm và chức năng.

#### Mã công trình vụ việc: Nút Xem hóa đơn mua hàng lấy dữ liệu từ đâu?
Cách hỏi khác: Xem hóa đơn mua hàng lấy dữ liệu từ đâu; nút Xem hóa đơn mua hàng lấy thông tin từ đâu?
Hệ thống tìm kiếm các bút toán có liên quan đến Mã công trình vụ việc dựa trên tài khoản phân tích và lấy danh sách các chứng từ kế toán từ các bút toán tìm được. Hệ thống mở cửa sổ hiển thị danh sách và biểu mẫu của các hóa đơn mua hàng liên quan. Xem mục Nút bấm và chức năng.

#### Mã công trình vụ việc: Hệ thống có liên kết với các phân hệ khác không?
Cách hỏi khác: Liên kết với kho, kế toán; hệ thống có gửi dữ liệu sang phân hệ khác không?
Hệ thống thực hiện tìm kiếm hoặc tạo mới Kế hoạch Phân tích khi thực hiện các thao tác liên quan đến Mã công trình vụ việc. Chưa xác định các chứng từ cụ thể, trạng thái hoặc bút toán phát sinh sang kế toán, kho, dự án và lương từ dữ kiện được cung cấp. Xem mục Liên kết phân hệ khác.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập đường dẫn: Invoicing ‣ Configuration ‣ Analytic Accounting ‣ Analytic Accounts.

Các danh mục cần khai báo trước bao gồm:
*   Kế hoạch
*   Công ty
*   Khách hàng
*   Tiền tệ
*   Phòng/Ban (NS)
*   Replacement Analytic Plan
*   Job Cost Group

Các trường bắt buộc phải nhập khi tạo mới:
*   Tài khoản phân tích
*   Kế hoạch

Cách cấp số chứng từ: không có.

## Quy trình

Mã công trình vụ việc không có trường trạng thái.

Các bước chính của chức năng:
1. Xem hóa đơn: Thực hiện khi Số hóa đơn mua hàng là 0.
2. Xem đơn mua hàng: Thực hiện khi Số đơn mua hàng là 0. Người dùng thuộc nhóm quyền người dùng mua hàng có thể thực hiện.
3. Xem dự án: Thực hiện khi Đếm dự án là 0.
4. Xem các dòng phân tích: Thực hiện khi Số dòng phân tích là 0.
5. Xem ngân sách: Thực hiện khi Số dòng ngân sách là 0.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Xem hóa đơn
1. Chọn nút Xem hóa đơn khi Số hóa đơn là 0.
2. Hệ thống hiển thị thông tin hóa đơn.

### Xem hóa đơn mua hàng
1. Chọn nút Xem hóa đơn mua hàng khi Số hóa đơn mua hàng là 0.
2. Hệ thống hiển thị thông tin hóa đơn mua hàng.

### Xem dự án
1. Chọn nút Xem dự án khi Đếm dự án là 0.
2. Hệ thống hiển thị thông tin dự án.

### Xem đơn mua hàng
1. Chọn nút Xem đơn mua hàng khi Số đơn mua hàng là 0.
2. Hệ thống hiển thị thông tin đơn mua hàng.

### Xem tài khoản phân tích
1. Chọn nút Tài khoản phân tích.
2. Hệ thống hiển thị thông tin tài khoản phân tích.

### Xem kế hoạch ngân sách
1. Chọn nút Xem kế hoạch ngân sách.
2. Hệ thống hiển thị thông tin kế hoạch ngân sách.

### Xem phân tích chi tiết
1. Chọn nút Phân tích chi tiết.
2. Hệ thống hiển thị thông tin phân tích chi tiết.

Kết quả: Các nút trên cho phép xem thông tin liên quan đến hóa đơn, đơn mua hàng, dự án và tài khoản phân tích tùy theo điều kiện hiển thị của hệ thống.

## Kịch bản minh họa

Mức tin cậy: [?]

### Xem hóa đơn mua hàng liên quan
Kịch bản này mô tả cách hệ thống hiển thị các hóa đơn mua hàng dựa trên tài khoản phân tích của Mã công trình vụ việc.

1. Người dùng kiểm tra Mã công trình vụ việc có Số hóa đơn mua hàng bằng 0.
2. Người dùng nhấn nút Xem hóa đơn.
3. Hệ thống tìm kiếm các bút toán có liên quan đến Mã công trình vụ việc dựa trên tài khoản phân tích [Code].
4. Hệ thống lấy danh sách các chứng từ kế toán từ các bút toán tìm được.
5. Hệ thống mở cửa sổ hiển thị danh sách và biểu mẫu của các hóa đơn mua hàng liên quan.

Kết quả:
- Hệ thống hiển thị danh sách hóa đơn mua hàng.
- Hệ thống không sinh chứng từ mới.
- Bút toán Nợ/Có được xác định theo trường cấu hình.

### Xem đơn mua hàng liên quan
Kịch bản này mô tả cách hệ thống hiển thị đơn mua hàng khi người dùng thuộc nhóm quyền người dùng mua hàng.

1. Người dùng kiểm tra Mã công trình vụ việc có Số đơn mua hàng bằng 0.
2. Người dùng nhấn nút Xem đơn mua hàng.
3. Hệ thống tìm kiếm các đơn mua hàng có dòng hóa đơn với tài khoản phân tích trùng với ID của Mã công trình vụ việc.
4. Hệ thống hiển thị danh sách đơn mua hàng tìm được.
5. Nếu chỉ có duy nhất một đơn mua hàng thỏa mãn, hệ thống hiển thị trực tiếp đơn mua hàng đó ở chế độ biểu mẫu.

Kết quả:
- Hệ thống hiển thị danh sách đơn mua hàng.
- Hệ thống không sinh chứng từ mới.
- Bút toán Nợ/Có được xác định theo trường cấu hình.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (28 trường); 4 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tài khoản phân tích | Analytic Account | - | Chuẩn Odoo |
| Tham chiếu | Reference | - | Chuẩn Odoo |
| Đang hoạt động | Active | Deactivate the account. | Chuẩn Odoo |
| Kế hoạch | Plan | - | Chuẩn Odoo |
| Công ty | Company | - | Chuẩn Odoo |
| Khách hàng | Customer | - | Chuẩn Odoo |
| Số dư | Balance | - | Chuẩn Odoo |
| Nợ | Debit | - | Chuẩn Odoo |
| Có | Credit | - | Chuẩn Odoo |
| Tiền tệ | Currency | - | Chuẩn Odoo |
| Số hoá đơn | Invoice Count | - | Chuẩn Odoo |
| Số hóa đơn mua hàng | Vendor Bill Count | - | Chuẩn Odoo |
| Đếm dự án | Project Count | - | Chuẩn Odoo |
| Total Progress Billing | Total Progress Billing | - | Tùy chỉnh Xboss |
| Số đơn mua hàng | Purchase Order Count | - | Chuẩn Odoo |
| Hạng mục ngân sách | Budget Lines | - | Tùy chỉnh Xboss |
| Giá trị Ngân sách Kế hoạch | Budget Planned Amount | - | Tùy chỉnh Xboss |
| Giá trị Ngân sách Thực tế | Budget Practical Amount | - | Tùy chỉnh Xboss |
| Phòng ban (NS) | HR Departments | Technical field to link analytic account to HR departments. | Tùy chỉnh Xboss |
| Phòng/Ban (NS) | HR Department | - | Tùy chỉnh Xboss |
| Replacement Analytic Plan | Replacement Analytic Plan | Specifies the analytic plan that will replace the current plan of this analytic account. | Tùy chỉnh Xboss |
| Giới hạn chuyển giao vấn đề theo cấp độ nhân viên | Issue Transfer Limit Employee Level | - | Tùy chỉnh Xboss |
| Timesheet Custom | Timesheet Custom | - | Tùy chỉnh Xboss |
| Prepaid Hours | Prepaid Hours | - | Tùy chỉnh Xboss |
| Total Purchase Hours | Total Purchase Hours | - | Tùy chỉnh Xboss |
| Total Consumed Hours | Total Consumed Hours | - | Tùy chỉnh Xboss |
| Remaining Hours | Remaining Hours | - | Tùy chỉnh Xboss |
| Job Cost Group | Job Cost Group | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tài khoản phân tích | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Tham chiếu | Người dùng nhập | - | - | Luôn sửa được |
| Đang hoạt động | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Kế hoạch | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Công ty | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Khách hàng | Người dùng nhập | - | - | Luôn sửa được |
| Số dư | Tự tính | tự tính | - | Luôn sửa được |
| Nợ | Tự tính | tự tính | - | Luôn sửa được |
| Có | Tự tính | tự tính | - | Luôn sửa được |
| Tiền tệ | Tự lấy | lấy từ Công ty | - | Luôn sửa được |
| Số hoá đơn | Tự tính | tự tính từ Dòng phân tích | - | Luôn sửa được |
| Số hóa đơn mua hàng | Tự tính | tự tính từ Dòng phân tích | - | Luôn sửa được |
| Đếm dự án | Tự tính | tự tính từ Dự án | - | Luôn sửa được |
| Total Progress Billing | Người dùng nhập | - | - | Luôn sửa được |
| Số đơn mua hàng | Tự tính | tự tính từ Dòng phân tích | - | Luôn sửa được |
| Hạng mục ngân sách | Tự tính | tự tính | - | Luôn sửa được |
| Giá trị Ngân sách Kế hoạch | Tự tính | tự tính | - | Luôn sửa được |
| Giá trị Ngân sách Thực tế | Tự tính | tự tính | - | Luôn sửa được |
| Phòng ban (NS) | Người dùng nhập | - | - | Luôn sửa được |
| Phòng/Ban (NS) | Tự tính | tự tính từ Phòng ban (NS) (có lưu) | - | Luôn sửa được |
| Replacement Analytic Plan | Người dùng nhập | - | - | Luôn sửa được |
| Giới hạn chuyển giao vấn đề theo cấp độ nhân viên | Người dùng nhập | mặc định 1 | - | Luôn sửa được |
| Timesheet Custom | Người dùng nhập | - | - | Luôn sửa được |
| Prepaid Hours | Người dùng nhập | - | - | Luôn sửa được |
| Total Purchase Hours | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Total Consumed Hours | Tự tính | tự tính từ Dòng phân tích (có lưu) | - | Luôn sửa được |
| Remaining Hours | Tự tính | tự tính từ Total Purchase Hours, Total Consumed Hours (có lưu) | - | Luôn sửa được |
| Job Cost Group | Người dùng nhập | - | - | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Đang hoạt động: mặc định True
- Công ty: mặc định tính lúc tạo mới [Code]
- Giới hạn chuyển giao vấn đề theo cấp độ nhân viên: mặc định 1

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Phòng/Ban (NS), Total Purchase Hours, Total Consumed Hours, Remaining Hours

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| %(account_analytic_line_action)d | luôn hiện | - | - | có |
| action_view_invoice | ẩn khi Số hoá đơn là 0 | - | Chuẩn Odoo | có |
| action_view_vendor_bill | ẩn khi Số hóa đơn mua hàng là 0 | - | Chuẩn Odoo | có |
| action_view_projects | ẩn khi Đếm dự án là 0 | - | Chuẩn Odoo | có |
| action_view_purchase_orders | ẩn khi Số đơn mua hàng là 0 | purchase user | Chuẩn Odoo | có |
| %(action_account_analytic_account_crossovered_budget_line)d | luôn hiện | - | - | có |

- Kích hoạt: tự động khi lưu thay đổi
- Ai được chạy: không có
- Điều kiện trước: không có
- Các bước xử lý:
  1. Kiểm tra nếu người dùng thay đổi tên tài khoản khi tài khoản đó đang liên kết với bộ phận nhân sự.
  2. Nếu có liên kết, hệ thống dừng xử lý và báo lỗi: "You may not be able to change the name of the account '[?]' while it links to the HR department '[?]'"
  3. Nếu không có liên kết hoặc không thay đổi tên, hệ thống tiếp tục thực hiện cập nhật.
  4. Kiểm tra nếu kế hoạch phân tích mới có tên khác với tên hiện tại.
  5. Nếu tên khác nhau, hệ thống kiểm tra xem có dữ liệu hiện tại nào đang sử dụng tên cũ hay không.
  6. Nếu có dữ liệu hiện tại, hệ thống hiển thị cảnh báo và yêu cầu người dùng xem dữ liệu trước khi thực hiện thay đổi để tránh mất dữ liệu.
  7. Nếu không có dữ liệu hiện tại, hệ thống cập nhật tên mới cho các dòng phân tích và xóa tên cũ.
- Dữ liệu tự lấy: không có
- Kết quả: cập nhật thông tin tài khoản; không có
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Xem hóa đơn mua hàng trên Mã công trình vụ việc
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Số hóa đơn mua hàng là 0
- Các bước xử lý:
  1. Hệ thống tìm kiếm các bút toán có liên quan đến Mã công trình vụ việc dựa trên tài khoản phân tích [Code]
  2. Hệ thống lấy danh sách các chứng từ kế toán từ các bút toán tìm được
  3. Hệ thống mở cửa sổ hiển thị danh sách và biểu mẫu của các hóa đơn mua hàng liên quan
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: mở danh sách hóa đơn mua hàng; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Xem đơn mua hàng trên Mã công trình vụ việc
- Ai được chạy: purchase user. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Số đơn mua hàng là 0.
- Các bước xử lý:
  1. Hệ thống tìm kiếm các đơn mua hàng có dòng hóa đơn với tài khoản phân tích trùng với ID của Mã công trình vụ việc.
  2. Hệ thống hiển thị danh sách đơn mua hàng tìm được.
  3. Nếu chỉ có duy nhất một đơn mua hàng thỏa mãn, hệ thống hiển thị trực tiếp đơn mua hàng đó ở chế độ biểu mẫu.
- Dữ liệu tự lấy: không có
- Kết quả: hiển thị danh sách đơn mua hàng; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Xem dự án trên Mã công trình vụ việc
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Đếm dự án là 0
- Các bước xử lý:
  1. Hệ thống xác định ID của giao diện Kanban dự án.
  2. Hệ thống kiểm tra số lượng dự án liên kết.
  3. Nếu số lượng dự án liên kết bằng 1, hệ thống hiển thị giao diện biểu mẫu của dự án đó.
  4. Nếu số lượng dự án liên kết khác 1, hệ thống hiển thị danh sách dự án thuộc tài khoản phân tích tương ứng dưới dạng giao diện Kanban.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: hiển thị danh sách dự án; chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Xem hóa đơn trên Mã công trình vụ việc
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Số hoá đơn là 0
- Các bước xử lý:
  1. Hệ thống tìm kiếm các dòng bút toán có liên quan đến Mã công trình vụ việc dựa trên tài khoản phân tích [Code]
  2. Hệ thống lấy danh sách các hóa đơn từ các dòng bút toán tìm được
  3. Hệ thống mở cửa sổ hiển thị danh sách hóa đơn khách hàng
- Dữ liệu tự lấy: không có
- Kết quả: hiển thị danh sách hóa đơn ở trạng thái mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu | "You cannot delete an analytic account that is used in a Loan Borrowing Order." | [?] |
| Lưu | "You cannot delete an analytic account that is used in a Loan Lending Order." | [?] |
| Lưu thay đổi Công ty | "You can't set a different company on your analytic account since there are some analytic items linked to it." | [?] |
| Lưu | "Please remove existing tasks in the project linked to the accounts you want to delete." | [?] |
| Lưu | "You cannot delete an analytic account that is used in an expense." | [?] |

## Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Tên tài khoản | Đã đóng | Không thể thay đổi tên tài khoản nếu tài khoản đó liên kết với bộ phận nhân sự [?] |
| Kế hoạch phân tích | Đã đóng | Không thể thay đổi [?] |
| Công ty | Đã đóng | Không thể thay đổi [?] |

Chi tiết thay đổi:
- Hệ thống ngăn chặn việc thay đổi tên tài khoản khi tài khoản đó đang liên kết với bộ phận nhân sự.
- Việc thay đổi kế hoạch phân tích sẽ kích hoạt cập nhật các dòng phân tích liên quan đến kế hoạch mới.

Xóa chứng từ:
- Việc xóa Mã công trình vụ việc không được quy định trong dữ kiện hiện tại [?].

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Hệ thống không có cấu hình tự động chạy và thông báo cho Mã công trình vụ việc.

## Liên kết phân hệ khác

Mức tin cậy: [?]

### Liên kết phân hệ khác

Hệ thống thực hiện tìm kiếm hoặc tạo mới Kế hoạch Phân tích khi thực hiện các thao tác liên quan đến Mã công trình vụ việc.

Chưa xác định [?] các chứng từ cụ thể, trạng thái hoặc bút toán phát sinh sang kế toán, kho, dự án và lương từ dữ kiện được cung cấp.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| analytic accounting | có | có | có | có |
| user | có | - | - | - |
| Show Full Accounting Features | có | có | có | có |
| User | có | - | - | - |
| Administrator | có | có | có | có |
| User: own timesheets only | có | có | - | - |
| User: Own Documents Only | có | có | có | - |

Mức tin cậy: [UI]

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn dựa trên quy tắc lọc đa công ty. Quy tắc này áp dụng cho mọi người vì không gán cho nhóm cụ thể.
Quyền truy cập được gộp từ các nhóm người dùng; các quy tắc toàn cục phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần một quy tắc thỏa mãn.
Mẫu dữ liệu có trường công ty và có quy tắc lọc theo công ty. Hệ thống ẩn các trường, nút và menu dựa trên nhóm người dùng.
Hệ thống có các chức năng chạy vượt phân quyền để kiểm tra tính nhất quán của công ty và cập nhật dòng phân tích.
Vai trò Quản trị viên dự án có quyền Đọc, Ghi, Tạo và Xóa trên tài khoản phân tích.
Vai trò Nhân viên bán hàng có quyền Đọc, Ghi và Tạo trên tài khoản phân tích.
Vai trò Nhân viên chấm công có quyền Đọc và Ghi trên tài khoản phân tích.
Vai trò Người dùng kế toán có quyền Đọc, Ghi, Tạo và Xóa trên tài khoản phân tích.
Vai trò Người dùng dự án có quyền Đọc trên tài khoản phân tích.
Vai trò Người dùng cơ bản có quyền Đọc trên tài khoản phân tích.
Vai trò Quản trị kế toán có quyền Đọc, Ghi, Tạo và Xóa trên tài khoản phân tích.
Vai trò Người dùng hệ thống có quyền Đọc trên tài khoản phân tích.

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Dòng phân tích | Danh sách dòng con của chứng từ | Phát sinh KT Quản trị |
| Dự án | Danh sách dòng con của chứng từ | Dự án |
| Phòng ban (NS) | Danh sách dòng con của chứng từ | Phòng/Ban |
| Timesheet Custom | Danh sách dòng con của chứng từ | Phát sinh KT Quản trị |
| Prepaid Hours | Danh sách dòng con của chứng từ | - |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-040 | Trường Dòng ngân sách giao thoa không xuất hiện trên bất kỳ giao diện nào trong phạm vi quét. | Không ảnh hưởng đến nghiệp vụ vì trường này chỉ phục vụ việc tính toán và tìm kiếm. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_analytic_account.md#trường) | Giữ nguyên vì trường này được sử dụng để tính toán và tìm kiếm dữ liệu ngân sách. |
| HT-KT-041 | Trường Giới hạn mức độ nhân viên chuyển đổi phát hiện chưa được hiển thị trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_analytic_account.md#trường) | cần hỏi khách |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/account_analytic_account.md](../../_tech/ke_toan_tai_chinh/account_analytic_account.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
