---
title: Công ty
linh_vuc: Kế toán & Tài chính
loai: chung_tu
model: res.company
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# Công ty

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Hệ thống quản lý thông tin công ty và các cấu hình liên quan.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Chọn các phần tử con qua nút Branches và nhấn nút Apply để thực hiện áp dụng.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Nút Apply xác nhận bước Thuế bán hàng trong quá trình hướng dẫn sử dụng.
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Công ty: Khi nhấn nút Apply, hệ thống sẽ thực hiện những gì?
Cách hỏi khác: Nút Apply làm nhiệm vụ gì?; Bấm Apply thì hệ thống làm gì?
Hệ thống xác nhận bước Thuế bán hàng trong quá trình hướng dẫn sử dụng. Kết quả của nút này chưa xác định [?].
Xem mục Apply.

#### Công ty: Làm thế nào để xem danh sách các công ty con của công ty hiện tại?
Cách hỏi khác: Xem công ty con ở đâu?; Cách xem danh sách công ty con.
Nhấn nút Branches để hệ thống hiển thị danh sách các công ty có trường Công ty mẹ là công ty hiện tại.
Xem mục Branches.

#### Công ty: Tại sao không thể thay đổi loại tiền tệ của công ty?
Cách hỏi khác: Tại sao không đổi được loại tiền tệ?; Lỗi không cho đổi loại tiền tệ.
Hệ thống kiểm tra và ngăn chặn việc thay đổi loại tiền tệ nếu đã có bút toán kế toán tồn tại.
Xem mục Thêm/Sửa.

#### Công ty: Nếu nhập mã công ty đã tồn tại thì hệ thống xử lý thế nào?
Cách hỏi khác: Mã công ty trùng thì sao?; Lỗi trùng mã công ty.
Hệ thống kiểm tra tính duy nhất của mã công ty. Nếu mã đã tồn tại trong tất cả các công ty (bao gồm cả công ty đã lưu trữ), hệ thống sẽ báo lỗi.
Xem mục Thêm/Sửa.

#### Công ty: Hệ thống tự động thực hiện những gì khi tạo mới một công ty?
Cách hỏi khác: Tạo công ty mới thì hệ thống làm gì?; Các tác vụ tự động khi tạo công ty.
Hệ thống thực hiện các tác vụ tự động bao gồm: kiểm tra đối tác liên kết, sao chép dữ liệu từ công ty mẹ, gán quyền cho người dùng, khởi tạo lịch làm việc, thiết lập biểu mẫu kế toán, tạo vị trí kho và dự án nội bộ.
Xem mục Nút bấm và chức năng.

#### Công ty: Hệ thống tự động tạo gì khi tạo mới công ty?
Cách hỏi khác: Tạo công ty có liên kết với phân hệ nào?; Khi tạo công ty có gì tự động được tạo?
Hệ thống tự động tạo Kho hàng, Địa điểm kho, Dự án, Nguồn lực thời gian làm việc, Loại yêu cầu phê duyệt, Đánh giá nhân viên, Quy tắc Tăng ca, Hợp đồng, Phiếu lương, Bảng lương, Liên hệ và các chứng từ khác. Hệ thống cũng tự động tạo các vị trí kho, trình tự đơn hàng và loại phiếu xuất nhập kho.
Xem mục Liên kết phân hệ khác.

#### Công ty: Có thể sửa hoặc xóa công ty sau khi tạo không?
Cách hỏi khác: Công ty đã tạo có sửa được không?; Xóa công ty được không?
Công ty Property và Mặc định từ không cho sửa tay. Hệ thống kiểm tra tính duy nhất của mã công ty và ngăn chặn việc thay đổi cấu trúc phân cấp công ty hoặc loại tiền tệ nếu đã có bút toán. Không thể xóa công ty nếu công ty đó có liên kết với trang web.
Xem mục Sửa và xóa theo trạng thái.

#### Công ty: Hệ thống tự động tạo các loại báo cáo nào?
Cách hỏi khác: Có báo cáo nào cho công ty không?; Báo cáo công ty lấy từ đâu?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Báo cáo liên quan.

#### Công ty: Ai có quyền thực hiện các thao tác trên công ty?
Cách hỏi khác: Ai được phép tạo công ty?; Phân quyền cho công ty như thế nào?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Nút bấm và chức năng.

#### Công ty: Hệ thống có tự động chạy tác vụ gì định kỳ không?
Cách hỏi khác: Có tác vụ tự động nào cho công ty không?; Hệ thống chạy gì định kỳ?
Hệ thống chạy đánh giá nhân viên định kỳ 1 ngày một lần.
Xem mục Tự động chạy và thông báo.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập đường dẫn: Settings ‣ Users & Companies ‣ Companies.

Các danh mục cần khai báo trước bao gồm:
*   Công ty mẹ
*   Đối tác
*   Tiền tệ
*   Tỉnh/TP/Bang
*   Quốc gia
*   Company Property
*   Miền email
*   Người dùng liên công ty
*   Đường
*   Quận/Huyện
*   Phường/Xã
*   Style
*   Mẫu thư xác nhận đánh giá
*   Tài khoản chuyển tiền liên ngân hàng
*   Thuế bán hàng mặc định
*   Phòng quản lý nhân sự
*   Liên hệ bộ phận C&B
*   Đội hỗ trợ mặc định
*   Mẫu khảo sát đánh giá
*   Bank Journal Entry Sequence
*   Cash Journal Entry Sequence
*   Revenue Spread Account
*   Expense Spread Account
*   Revenue Spread Journal
*   Expense Spread Journal

Các tham số cần bật: không có.

Cách cấp số chứng từ: không có.

## Quy trình

Công ty không có trường trạng thái.

### Các bước chính của chức năng
1. Chọn các phần tử con thông qua nút Branches.
2. Nhấn nút Apply để thực hiện áp dụng.

Bảng chuyển trạng thái
| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| - | - | - | - | - |
| - | - | - | - | - |

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới

1. Chọn nút Branches.
2. Nhập các thông tin bắt buộc:
   - Tên công ty
   - Đối tác
   - Tiền tệ
3. Nhấn nút Apply.

Kết quả: Hệ thống ghi nhận thông tin công ty mới.

## Kịch bản minh họa

Mức tin cậy: [Code]

### Kịch bản tạo mới Công ty

Khi người dùng tạo mới một Công ty, hệ thống thực hiện các bước tự động sau:

1. Khởi tạo thông tin cơ bản: Hệ thống kiểm tra nếu tên công ty chưa có đối tác liên kết, hệ thống tự động tạo mới đối tác với các thông tin như tên, logo, email, điện thoại, mã số thuế và quốc gia.
2. Sao chép dữ liệu: Hệ thống sao chép các trường dữ liệu từ công ty mẹ sang các công ty con.
3. Thiết lập cấu hình hệ thống:
    *   Hệ thống tạo mới công ty và các cấu hình liên quan.
    *   Hệ thống tự động gán các quyền và cấu hình mặc định cho người dùng thuộc nhóm công ty vừa tạo.
    *   Hệ thống tạo mới các thuộc tính công ty và gán cho công ty mới.
    *   Hệ thống khởi tạo lịch làm việc cho công ty.
    *   Hệ thống kích hoạt các danh mục giá và cấu hình báo cáo.
    *   Hệ thống thực hiện các quy trình đảm bảo trình tự yêu cầu phê duyệt của Xboss.
    *   Hệ thống khởi tạo loại yêu cầu phê duyệt.
    *   Hệ thống thiết lập biểu mẫu kế toán cho công ty.
    *   Hệ thống tạo các vị trí kho, trình tự đơn hàng và loại phiếu xuất nhập kho cho công ty.
    *   Hệ thống tạo mới dự án nội bộ cho công ty.
    *   Hệ thống thiết lập biểu tượng Favicon mặc định cho công ty.
    *   Hệ thống gán kế hoạch phân tích cho phòng ban.
    *   Hệ thống tạo quy tắc làm thêm giờ.
    *   Hệ thống tạo cấu trúc lương và trình tự phiếu lương.
    *   Hệ thống thiết lập các dự án mặc định cho công ty.
4. Liên kết các phân hệ:
    *   Kho hàng và Địa điểm: Hệ thống tạo Kho hàng nếu chưa tồn tại. Hệ thống tạo Địa điểm kho cho các mục đích chuyển tiếp, thất thoát, sản xuất, thanh lý và tạo Dãy số cho việc thanh lý.
    *   Dự án: Hệ thống tạo Dự án và công việc dự án nội bộ.
    *   Nhân sự và Lương: Hệ thống tạo Nguồn lực thời gian làm việc, Loại yêu cầu phê duyệt, Đánh giá nhân viên, Quy tắc Tăng ca, Hợp đồng dựa trên quy tắc thuế cá nhân, Tạo phiếu lương cho tất cả nhân viên được chọn và Bảng lương.
    *   Kế toán: Hệ thống tạo bút toán hoặc hóa đơn nếu chưa tồn tại. Hệ thống tạo dòng bút toán để tự động cân bằng bút toán mở đầu. Hệ thống cập nhật bút toán hoặc hóa đơn. Hệ thống xác định Sổ nhật ký tự động. Hệ thống tạo chứng từ khác cho quy tắc chuyển khoản Việt Nam.
    *   Thông tin chung: Hệ thống tạo Liên hệ, tạo chứng từ khác và cập nhật Tài sản Công ty.
    *   Thương mại nước ngoài: Hệ thống kích hoạt tính năng thương mại nước ngoài, tạo trình tự tờ khai hải quan và cập nhật thuộc tính kho khách hàng.

Kết quả: Hệ thống sinh ra Công ty ở trạng thái chưa xác định [?]. Bút toán Nợ/Có được tạo dựa trên các trường cấu hình (số tài khoản chưa xác định [?]).

Số liệu minh họa:
*   Tên công ty: Công ty con A
*   Tên đối tác liên kết: Đối tác A
*   Bút toán: Nợ/Có theo trường cấu hình.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (235 trường); 122 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tên công ty | Company Name | Tên công ty | Chuẩn Odoo |
| Đang hoạt động | Active | Đang hoạt động | Chuẩn Odoo |
| Trình tự | Sequence | Trình tự | Chuẩn Odoo |
| Công ty mẹ | Parent Company | Công ty mẹ | Chuẩn Odoo |
| Chi nhánh | Branches | Chi nhánh | Chuẩn Odoo |
| Tất cả phần tử con | All Child Ids | Tất cả phần tử con | Chuẩn Odoo |
| Đối tác | Partner | Đối tác | Chuẩn Odoo |
| Logo Công ty | Company Logo | Logo Công ty | Chuẩn Odoo |
| Tiền tệ | Currency | Tiền tệ | Chuẩn Odoo |
| Đường | Street | Đường | Chuẩn Odoo |
| Đường2 | Street2 | Đường2 | Chuẩn Odoo |
| Mã bưu chính | Zip | Mã bưu chính | Chuẩn Odoo |
| Thành phố | City | Thành phố | Chuẩn Odoo |
| Tỉnh/TP/Bang | State/Province | Tỉnh/TP/Bang | Chuẩn bị ghi đè |
| Quốc gia | Country | Quốc gia | Chuẩn bị ghi đè |
| Email | Email | Email | Chuẩn Odoo |
| Điện thoại | Phone | Điện thoại | Chuẩn Odoo |
| Di động | Mobile | Di động | Chuẩn Odoo |
| Website Link | Website | Website Link | Chuẩn Odoo |
| Mã số thuế | Tax ID | Mã số thuế | Chuẩn Odoo |
| ID Công ty | Company ID | ID Công ty | Chuẩn Odoo |
| Font | Font | Font | Chuẩn bị ghi đè |
| Màu sắc | Color | Màu sắc | Chuẩn Odoo |
| Tài khoản Twitter | Twitter Account | Tài khoản Twitter | Chuẩn Odoo |
| Tài khoản Facebook | Facebook Account | Tài khoản Facebook | Chuẩn Odoo |
| Tài khoản Github | GitHub Account | Tài khoản Github | Chuẩn Odoo |
| Tài khoản LinkedIn | LinkedIn Account | Tài khoản LinkedIn | Chuẩn Odoo |
| Tài khoản Youtube | Youtube Account | Tài khoản Youtube | Chuẩn Odoo |
| Tài khoản Instagram | Instagram Account | Tài khoản Instagram | Chuẩn Odoo |
| Tài khoản TikTok | TikTok Account | Tài khoản TikTok | Chuẩn Odoo |
| Code | Code | Code | Tùy chỉnh Xboss |
| Company Property | Company Property | Company Property | Tùy chỉnh Xboss |
| Miền email | Email Domain | Miền email | Chuẩn Odoo |
| Trả về | Bounce | Trả về | Chuẩn Odoo |
| Nhận tất cả | Catchall | Nhận tất cả | Chuẩn Odoo |
| Mặc định từ | Default From | Mặc định từ | Chuẩn Odoo |
| Apps Menu Footer Image | Apps Menu Footer Image | Apps Menu Footer Image | Tùy chỉnh Xboss |
| Setup Inter-Company Base | Setup Inter-Company Base | Setup Inter-Company Base | Tùy chỉnh Xboss |
| Vòng đời Token Mặc định | Default Token Lifetime | Vòng đời Token Mặc định | Tùy chỉnh Xboss |
| Company Name Logo | Company Name Logo | Company Name Logo | Tùy chỉnh Xboss |
| Enable Menu Global Search | Enable Menu Global Search | Bật tính năng tìm kiếm toàn cục trên menu. | Tùy chỉnh Xboss |
| Enable Web Push Notification | Enable Web Push Notification | Bật thông báo đẩy trên trình duyệt web. | Tùy chỉnh Xboss |
| Api Key | Api Key | Mã khóa bảo mật cho kết nối API. | Tùy chỉnh Xboss |
| Vapid | Vapid | Mã định danh cho thông báo đẩy. | Tùy chỉnh Xboss |
| Config Details | Config Details | Chi tiết cấu hình hệ thống. | Tùy chỉnh Xboss |
| Người dùng liên công ty | Inter-Company User | Responsible user for creation of documents triggered by intercompany rules. The user should have full access rights to related document models (i.e. invoice, sales order, purchase order) of the current company. Otherwise, Odoo Bot will be used instead. | Tùy chỉnh Xboss |
| Inter-Company Purchase/Sale | Inter-Company Purchase/Sale | Kích hoạt giao dịch mua bán giữa các công ty. | Tùy chỉnh Xboss |
| Inter-Company Invoice | Inter-Company Invoice | Kích hoạt hóa đơn liên công ty. | Tùy chỉnh Xboss |
| Store Inter-Company Purchase/Sales Products | Store Inter-Company Purchase/Sales Products | Lưu trữ sản phẩm mua bán liên công ty. | Tùy chỉnh Xboss |
| Biểu tượng trang web | Company Favicon | Biểu tượng hiển thị trên trang web. | Tùy chỉnh Xboss |
| Apps Menu Background Image | Apps Menu Background Image | Hình nền cho menu ứng dụng. | Tùy chỉnh Xboss |
| Menu cài sẵn | Menus Preset | Danh sách menu cài đặt sẵn. | Tùy chỉnh Xboss |
| Đường | Street | Địa chỉ đường phố. | Tùy chỉnh Xboss |
| Quận/Huyện | District | Địa chỉ quận/huyện. | Tùy chỉnh Xboss |
| Phường/Xã | Ward | Địa chỉ phường/xã. | Tùy chỉnh Xboss |
| Không hiển thị địa chỉ | Not Display Address | - | Tùy chỉnh Xboss |
| Không hiển thị địa chỉ | Not Display Address | - | Tùy chỉnh Xboss |
| Style | Style | Chọn kiểu trình bày khi in báo cáo. | Tùy chỉnh Xboss |
| Watermark PDF | Watermark PDF | Hình mờ cho các trang báo cáo PDF. | Tùy chỉnh Xboss |
| Watermark Filename | Watermark Filename | Tên tệp hình mờ PDF. | Tùy chỉnh Xboss |
| Last Pages PDF | Last Pages PDF | Trang bổ sung nội dung cho báo cáo PDF. | Tùy chỉnh Xboss |
| Last Pages Filename | Last Pages Filename | Tên tệp trang bổ sung PDF. | Tùy chỉnh Xboss |
| ISO | ISO | - | Tùy chỉnh Xboss |
| Tên tài liệu duy nhất | Unique Document Name | Default value for new workspaces for document name unique violation checking | Tùy chỉnh Xboss |
| Tự động tạo đánh giá | Automatically Generate Appraisals | Tự động tạo kế hoạch đánh giá. | Tùy chỉnh Xboss |
| Ghi chú đánh giá | Assessment Note Ids | Danh sách các ghi chú đánh giá. | Tùy chỉnh Xboss |
| Mẫu phản hồi đánh giá nhân viên | Appraisal Employee Feedback Template | Mẫu phản hồi cho nhân viên. | Tùy chỉnh Xboss |
| Mẫu phản hồi quản lý đánh giá | Appraisal Manager Feedback Template | Mẫu phản hồi cho quản lý. | Tùy chỉnh Xboss |
| Mẫu thư xác nhận đánh giá | Appraisal Confirm Mail Template | Mẫu email xác nhận đánh giá. | Tùy chỉnh Xboss |
| Tạo đánh giá sau khi tuyển dụng | Create an Appraisal after recruitment | Thời gian tạo đánh giá sau khi tuyển dụng. | Tùy chỉnh Xboss |
| Tạo đánh giá đầu tiên sau | Create a first Appraisal after | Thời gian tạo đánh giá lần đầu. | Tùy chỉnh Xboss |
| Tạo đánh giá thứ hai sau | Create a second Appraisal after | Thời gian tạo đánh giá lần tiếp theo. | Tùy chỉnh Xboss |
| Trường bắt buộc | Field Required | - | Tùy chỉnh Xboss |
| Chữ ký Điều khoản và điều kiện mặc định | Sign Default Terms and Conditions | Nội dung điều khoản và điều kiện mặc định. | Tùy chỉnh Xboss |
| Chữ ký Định dạng điều khoản & điều kiện | Sign Terms & Conditions format | Chọn định dạng hiển thị điều khoản. | Tùy chỉnh Xboss |
| Chữ ký Điều khoản và điều kiện mặc định dưới dạng một trang web | Sign Default Terms and Conditions as a Web page | Nội dung điều khoản dưới dạng trang web. | Tùy chỉnh Xboss |
| Tài khoản chuyển tiền liên ngân hàng | Inter-Banks Transfer Account | Tài khoản trung gian chuyển tiền liên ngân hàng. | Chuẩn bị ghi đè |
| Thuế bán hàng mặc định | Default Sale Tax | Thuế bán hàng mặc định. | Chuẩn Odoo |
| Điều khoản và điều kiện mặc định dưới dạng một trang web | Default Terms and Conditions as a Web page | Nội dung điều khoản dưới dạng trang web. | Chuẩn Odoo |
| Mã quốc gia | Country Code | Mã quốc gia của đơn vị. | Chuẩn Odoo |
| quốc gia sử dụng l10n | l10n-used countries | Chọn các quốc gia sử dụng tính năng thuế. | Chuẩn Odoo |
| Phòng quản lý nhân sự | HR Management Department | Chọn bộ phận chịu trách nhiệm quản lý nhân sự. | Tùy chỉnh Xboss |
| Tên pháp lý được sử dụng trên báo cáo từ phòng quản lý nhân sự | HR Department Legal Name | Tên pháp lý của bộ phận quản lý nhân sự trên báo cáo. | Tùy chỉnh Xboss |
| Tên viết tắt của tên pháp lý phòng nhân sự | HR Department Legal Name Abbreviation | Tên viết tắt của bộ phận quản lý nhân sự. | Tùy chỉnh Xboss |
| Liên hệ bộ phận C&B | C&B Department Partner | Chọn liên hệ đại diện cho bộ phận C&B. | Tùy chỉnh Xboss |
| Sh Planned Table | Sh Planned Table | - | Tùy chỉnh Xboss |
| Sh All Table | Sh All Table | - | Tùy chỉnh Xboss |
| Sh Completed Table | Sh Completed Table | - | Tùy chỉnh Xboss |
| Sh Due Table | Sh Due Table | - | Tùy chỉnh Xboss |
| Sh Cancel Table | Sh Cancel Table | - | Tùy chỉnh Xboss |
| Sh Display Multi User | Sh Display Multi User | - | Tùy chỉnh Xboss |
| Sh Display All Activities Counter | Sh Display All Activities Counter | - | Tùy chỉnh Xboss |
| Sh Display Planned Activities Counter | Sh Display Planned Activities Counter | - | Tùy chỉnh Xboss |
| Sh Display Completed Activities Counter | Sh Display Completed Activities Counter | - | Tùy chỉnh Xboss |
| Sh Display Overdue Activities Counter | Sh Display Overdue Activities Counter | - | Tùy chỉnh Xboss |
| Sh Display Cancelled Activities Counter | Sh Display Cancelled Activities Counter | - | Tùy chỉnh Xboss |
| Sh Display All Activities Table | Sh Display All Activities Table | - | Tùy chỉnh Xboss |
| Sh Display Planned Activities Table | Sh Display Planned Activities Table | - | Tùy chỉnh Xboss |
| Sh Display Completed Activities Table | Sh Display Completed Activities Table | - | Tùy chỉnh Xboss |
| Sh Display Overdue Activities Table | Sh Display Overdue Activities Table | - | Tùy chỉnh Xboss |
| Sh Display Cancelled Activities Table | Sh Display Cancelled Activities Table | - | Tùy chỉnh Xboss |
| Định dạng dữ liệu của mã QR điều chuyển | Qr Tranfer Data Format | - | Tùy chỉnh Xboss |
| Đội hỗ trợ mặc định | Default Helpdesk Team | Chọn đội hỗ trợ mặc định cho công ty. | Tùy chỉnh Xboss |
| Loại yêu cầu hỗ trợ mặc định cho đội | Team Default Ticket Types | Chọn loại yêu cầu hỗ trợ mặc định cho đội. | Tùy chỉnh Xboss |
| Mẫu khảo sát đánh giá | Appraisal Survey Template Id | Chọn mẫu khảo sát đánh giá. | Tùy chỉnh Xboss |
| Đặt giá suất ăn nhân viên | Set Employee Price | - | Tùy chỉnh Xboss |
| Giá của nhân viên | Employee Price | - | Tùy chỉnh Xboss |
| Tốc độ tạo ca | Rate Of Shift Generation | - | Tùy chỉnh Xboss |
| Nhân viên có thể tự chỉ định không? | Can Employee Un-Assign Themselves? | - | Tùy chỉnh Xboss |
| Số ngày trước ca làm có thể bỏ phân ca | Days before shift for unassignment | Số ngày trước ca làm để nhân viên tự bỏ phân ca. | Tùy chỉnh Xboss |
| Bank Journal Entry Sequence | Bank Journal Entry Sequence | This sequence will be used as the default Entry Sequence when creating a new Journal of type Bank. | Tùy chỉnh Xboss |
| Cash Journal Entry Sequence | Cash Journal Entry Sequence | This field will be used as the default Entry Sequence when creating a new Journal of type Cash. | Tùy chỉnh Xboss |
| Revenue Spread Account | Revenue Spread Account | - | Tùy chỉnh Xboss |
| Expense Spread Account | Expense Spread Account | - | Tùy chỉnh Xboss |
| Revenue Spread Journal | Revenue Spread Journal | - | Tùy chỉnh Xboss |
| Expense Spread Journal | Expense Spread Journal | - | Tùy chỉnh Xboss |
| Cho phép lập bảng phân bổ trước khi hóa đơn xác nhận | Allow Spread Planning | Disable this option if you do not want to allow the spreading before the invoice is validated. | Tùy chỉnh Xboss |
| Auto-post spread lines | Auto-post spread lines | Enable this option if you want to post automatically the accounting moves of all the spreads. | Tùy chỉnh Xboss |
| Tự lưu trữ bảng đã ghi sổ hết | Auto-archive spread | Enable this option if you want the cron job to automatically archive the spreads when all lines are posted. | Tùy chỉnh Xboss |
| Sequence Number of Digits | Sequence Number of Digits | - | Tùy chỉnh Xboss |
| Projects Inherit Assignments | Projects Inherit Assignments | - | Tùy chỉnh Xboss |
| Limit Project Role to Assignments | Limit Project Role to Assignments | - | Tùy chỉnh Xboss |
| Đối ứng thuế GTGT | VAT Counterpart Account | - | Tùy chỉnh Xboss |
| Phải trả nhân viên | General Employee Payable Account | A payable account for encoding employee payable accounting entries (e.g. in payslip batch mode or in case no payable account specified for the related employee) | Tùy chỉnh Xboss |
| Tài khoản Tạm ứng | Employee Advance Account | If specified, this account will be used for employee advance operations instead of the default receivable account of the related partner specified by the private address. | Tùy chỉnh Xboss |
| Lãi từ quy đổi tiền tệ | Gain Currency Conversion Account | An account to record gained amount due to currency conversion during online payment transactions. It is usually an Other Income account. | Tùy chỉnh Xboss |
| Tài khoản lỗ từ quy đổi tiền tệ | Loss Currency Conversion Account | An account to record amount lost due to currency conversion during online payment transactions. It is usually an Other Expense account. | Tùy chỉnh Xboss |
| Đối ứng thuế GTGT Nhập khẩu | Importing VAT Counter Part Account | The counter account for Importing VAT | Tùy chỉnh Xboss |
| Đối ứng thuế GTGT Xuất khẩu | Exporting VAT Counter Part Account | The counter account for Exporting VAT | Tùy chỉnh Xboss |
| Tài Khoản Cho vay | Borrowing Loan Account | - | Tùy chỉnh Xboss |
| Tài khoản Đi vay | Lending Loan Account | - | Tùy chỉnh Xboss |
| Doanh thu chưa thực hiện | Deferred Revenue Account | - | Tùy chỉnh Xboss |
| Chi phí trả trước | Prepaid Expense Account | - | Tùy chỉnh Xboss |
| Is Required Journal | Is Required Journal | If enabled, the journal is required for the company. | Tùy chỉnh Xboss |
| Ngân hàng chính | Main Bank | The bank whose exchange rates are used for currency conversion when no specific bank is known. Leave this empty to disable this function to apply the latest rate to the transaction date no matter the bank is specified or not. | Tùy chỉnh Xboss |
| Mẫu CSV Mục Văn Phòng Phẩm | Material Items CSV Template | - | Tùy chỉnh Xboss |
| Bảng chấm công trên vấn đề | Timesheets On Issues | - | Tùy chỉnh Xboss |
| Kiểm tra ngày khóa theo công ty mẹ | Check lock date by parent company | If enabled, when checking the lock date for this company, also check that the lock dates of child (subsidiary) companies are based on the parent company's lock date. | Tùy chỉnh Xboss |
| Khung giờ làm việc không kiểm tra dữ liệu điểm danh | Working Schedules Without Attendance Check | - | Tùy chỉnh Xboss |
| Chỉ cho phép một thuế VAT | One VAT Tax Only | Avoid the selection of multiple VAT taxes. | Tùy chỉnh Xboss |
| Số thứ tự / Tham chiếu lệnh thanh toán. | Payment Order Seq No./Ref. | - | Tùy chỉnh Xboss |
| Sổ nhật ký chênh lệch khi quy đổi tiền tệ | Currency Conversion Difference Journal | - | Tùy chỉnh Xboss |
| Phòng ban - Kế hoạch quản trị | Department - Analytic Plan | - | Tùy chỉnh Xboss |
| Phân bổ nghỉ phép thêm trong chữ ký hợp đồng | Extra Time Off Allocation on contract signature | - | Tùy chỉnh Xboss |
| Loại Nghỉ phép | Time Off Type | - | Tùy chỉnh Xboss |
| Chế độ Nhận diện Giờ tăng ca | Overtime Recognition Mode | This indicates mode to recognize actual overtime against the plan: * By Plan: No recognition will be required. All the planned overtime duration will be considered as actual; * Attendance: Actual overtime will be calculated based on attendance entries that match the planned overtime; * Timesheet: Actual overtime will be calculated based on recorded timesheet entries that match the planned overtime; * Attendance or Timesheet: Actual overtime will be calculated based on EITHER attendance entries OR recorded timesheet entries that match the planned overtime. Attendance takes the priority; * Attendance and Timesheet: Actual overtime will be calculated based on BOTH attendance entries AND recorded timesheet entries that match the planned overtime. | Tùy chỉnh Xboss |
| Send mode on applicant attachments | Send mode on applicant attachments | - | Tùy chỉnh Xboss |
| Recruitment Extract Prompt | Recruitment Extract Prompt | - | Tùy chỉnh Xboss |
| Lịch làm việc | Resource Calendar | - | Tùy chỉnh Xboss |
| Manual Inventory Sequence | Manual Inventory Sequence | - | Tùy chỉnh Xboss |
| Circular Code | Circular Code | - | Tùy chỉnh Xboss |
| State of the Cash dashboard onboarding panel | State of the Cash dashboard onboarding panel | - | Tùy chỉnh Xboss |
| State of the onboarding Fiscal Year data step | State of the onboarding Fiscal Year data step | - | Tùy chỉnh Xboss |
| State of the onboarding Forecast Category data step | State of the onboarding Forecast Category data step | - | Tùy chỉnh Xboss |
| State of the onboarding Forecast Type data step | State of the onboarding Forecast Type data step | - | Tùy chỉnh Xboss |
| State of the onboarding Create Forecast data step | State of the onboarding Create Forecast data step | - | Tùy chỉnh Xboss |
| Chặn xác nhận sổ bút toán khi có ngày khóa sổ | _('Block post Journal Entry when have lock date') | _('If enabled, posting of journal entries will be blocked when there is a accounting date before lock date.') | Tùy chỉnh Xboss |
| Attendance Face Collection | Attendance Face Collection | AWS Rekognition collection holding the employees' faces used to check in / out. Leave empty to disable face attendance for this company. | Tùy chỉnh Xboss |
| Nhật ký chi phí có hóa đơn mặc định | Default Expense Bill Journal | The company's default journal used when an company expense is created. | Tùy chỉnh Xboss |
| Nhóm Quy tắc Lương cơ bản | Basic Wage Rule Category | The salary rule category that represents employee's basic wage | Tùy chỉnh Xboss |
| Quy tắc Lương Tổng | Gross Salary Rule Category | Xác định nhóm quy tắc tính lương tổng. | Tùy chỉnh Xboss |
| Quy tắc Cơ sở tính Thuế thu nhập cá nhân | Personal Tax Base Rule Category | Xác định nhóm quy tắc tính cơ sở thuế thu nhập cá nhân. | Tùy chỉnh Xboss |
| Nhóm Quy tắc lương thực lĩnh | Net Salary Rule Category | Xác định nhóm quy tắc tính lương thực lĩnh. | Tùy chỉnh Xboss |
| Tự động Tạo Phiếu lương | Payslips Auto-Generation | Bật hoặc tắt tính năng tự động tạo phiếu lương. | Tùy chỉnh Xboss |
| Chế độ tạo Phiếu lương | Payslip Generation Mode | Chọn chế độ tạo phiếu lương tự động. | Tùy chỉnh Xboss |
| Ngày tạo | Generation Day | Chọn ngày trong kỳ để hệ thống tự động tạo phiếu lương. | Tùy chỉnh Xboss |
| Ngôn ngữ | Language | Chọn ngôn ngữ hiển thị khi tạo phiếu lương tự động. | Tùy chỉnh Xboss |
| Chu kỳ lương | Salary Cycle | - | Tùy chỉnh Xboss |
| Sổ nhật ký Vay | Borrowing Journal | - | Tùy chỉnh Xboss |
| Sổ nhật ký cho vay | Lending Journal | - | Tùy chỉnh Xboss |
| Requisition Journal | Requisition Journal | - | Tùy chỉnh Xboss |
| Bật tự động thanh toán tạm ứng (Hợp đồng khung) | Enable Auto Paid Advance Payment (Blanket Order) | - | Tùy chỉnh Xboss |
| Group Purchase Sec Uom | Group Purchase Sec Uom | - | Tùy chỉnh Xboss |
| Group Invoice Sec Uom | Group Invoice Sec Uom | - | Tùy chỉnh Xboss |
| Group Stock Sec Uom | Group Stock Sec Uom | - | Tùy chỉnh Xboss |
| Group Sale Sec Uom | Group Sale Sec Uom | - | Tùy chỉnh Xboss |
| Print Purchase Sec Uom | Print Purchase Sec Uom | - | Tùy chỉnh Xboss |
| Print Invoice Sec Uom | Print Invoice Sec Uom | - | Tùy chỉnh Xboss |
| Print Stock Sec Uom | Print Stock Sec Uom | - | Tùy chỉnh Xboss |
| Print Sale Sec Uom | Print Sale Sec Uom | - | Tùy chỉnh Xboss |
| Enable Auto Paid Advance Payment (Sale) | Enable Auto Paid Advance Payment (Sale) | - | Tùy chỉnh Xboss |
| Enable Auto Paid Advance Payment (Purchase) | Enable Auto Paid Advance Payment (Purchase) | - | Tùy chỉnh Xboss |
| Prevent auto-post of asset depreciation lines | Prevent auto-post of asset depreciation lines | Ngăn chặn việc tự động ghi sổ cho các dòng khấu hao tài sản. | Tùy chỉnh Xboss |
| Default Job Cost Analytic Plan | Default Job Cost Analytic Plan | - | Tùy chỉnh Xboss |
| Default Job Cost Analytic Account | Default Job Cost Analytic Account | - | Tùy chỉnh Xboss |
| Job Cost Show Plan | Job Cost Show Plan | - | Tùy chỉnh Xboss |
| Ngày cấp MST | Tax ID Issue Date | - | Tùy chỉnh Xboss |
| Điều khoản thanh toán thuế nhập khẩu mặc định | Default Import Tax Payment Term | Thiết lập điều khoản thanh toán mặc định cho thuế nhập khẩu. | Tùy chỉnh Xboss |
| Điều khoản thanh toán thuế xuất khẩu mặc định | Default Export Tax Payment Term | Thiết lập điều khoản thanh toán mặc định cho thuế xuất khẩu. | Tùy chỉnh Xboss |
| Sổ Nhật ký thông quan mặc định | Default Customs Clearance Journal | Xác định sổ nhật ký mặc định cho các giao dịch thông quan. | Tùy chỉnh Xboss |
| Sổ nhật ký chi phí về kho | Landed Cost Journal | - | Tùy chỉnh Xboss |
| Bút toán cho Bảng lương | Payslip Batch Journal Entry | Chọn tạo một bút toán cho cả lô phiếu lương hoặc từng phiếu riêng lẻ. | Tùy chỉnh Xboss |
| Salary Journal | Salary Journal | - | Tùy chỉnh Xboss |
| Hệ số chi phí | General Overhead | - | Tùy chỉnh Xboss |
| Áp dụng cho | Applicable On | - | Tùy chỉnh Xboss |
| Tự động xác nhận đơn hàng | So Po Auto Validation | - | Tùy chỉnh Xboss |
| Inter-Company Sale Pricelist | Inter-Company Sale Pricelist | - | Tùy chỉnh Xboss |
| Auto-post payments from a bank debit advice | Auto-post payments from a bank debit advice | Tự động ghi sổ các khoản thanh toán từ thông báo nợ ngân hàng. | Tùy chỉnh Xboss |
| Tỷ giá đảo chiều thủ công | Manual Inverted Rate | - | Tùy chỉnh Xboss |
| Điều khoản thanh toán thuê bao mặc định | Default Payment Term For Subscription | Thiết lập điều khoản thanh toán mặc định cho gói thuê bao. | Tùy chỉnh Xboss |
| Thời gian đánh dấu cần gia hạn thuê bao | Days To Mark Renew Subscription | Thiết lập số ngày để đánh dấu cần gia hạn thuê bao. | Tùy chỉnh Xboss |
| Số ngày thông báo trước khi đóng thuê bao | Alert Days Before Close Subscription | Cấu hình số ngày gửi thông báo trước khi đóng thuê bao. | Tùy chỉnh Xboss |
| Inter-Warehouse Transfer | Inter-Warehouse Transfer | - | Tùy chỉnh Xboss |
| Sinh bút toán theo quy tắc lương | Generate Entries by Salary Rule | Bật/tắt việc tạo bút toán theo quy tắc lương. | Tùy chỉnh Xboss |
| Nhóm dòng bút toán theo | Group Journal Items By | Chọn cách nhóm các dòng bút toán lương. | Tùy chỉnh Xboss |
| Kho hàng | Warehouse | Kho hàng mặc định cho đơn hàng của công ty này. | Tùy chỉnh Xboss |
| Lịch dự án | Resource Calendar For Project | - | Tùy chỉnh Xboss |
| Nhà cung cấp AI | AI Provider | AI provider of the bank reconciliation (implemented by reconciliation.ai.provider; other providers can be added with selection_add and _ai_<provider>_* methods). | Tùy chỉnh Xboss |
| Mô hình AI đối soát | Reconciliation AI Model | Chọn mô hình ChatGPT dùng cho đối soát ngân hàng. | Tùy chỉnh Xboss |
| Ngưỡng khớp (%) | Match threshold (%) | Thiết lập ngưỡng phần trăm khớp để đối soát. | Tùy chỉnh Xboss |
| Thời gian chờ gọi AI (giây) | AI Request Timeout (seconds) | Giới hạn thời gian chờ phản hồi từ AI. | Tùy chỉnh Xboss |
| Ghi chú AI của công ty | AI Company Notes | Ghi chú riêng của công ty cho yêu cầu AI. | Tùy chỉnh Xboss |
| Last Birthday Notification Date | Last Birthday Notification Date | - | Tùy chỉnh Xboss |
| URL cơ sở tuyển dụng | Recruitment Base URL | - | Tùy chỉnh Xboss |
| Liên hệ tuyển dụng | Recruitment Contact | Liên hệ phụ trách bộ phận tuyển dụng. | Tùy chỉnh Xboss |
| Ràng buộc định biên | Staffing Plan Action | Cấu hình hành động khi vi phạm định biên nhân sự. | Tùy chỉnh Xboss |
| Khóa API kết quả KPI | Kpi Result Api Key | - | Tùy chỉnh Xboss |
| Đường dẫn API kết quả KPI | Kpi Result Api Url | - | Tùy chỉnh Xboss |
| Tạo thanh toán nhanh | Quick Create Payment | - | Tùy chỉnh Xboss |
| TK Tạm ứng nhân viên | Employee Advance Accounts | Danh sách tài khoản tạm ứng của nhân viên. | Tùy chỉnh Xboss |
| Tự tạo phiếu chi khi tạo giải ngân mới | Auto-create Outgoing Payment on new Disbursement | Tự động tạo phiếu chi khi thực hiện giải ngân. | Tùy chỉnh Xboss |
| Contract Applicable On | Contract Applicable On | - | Tùy chỉnh Xboss |
| Chế độ S-Curve | S-Curve Mode | Cấu hình cách hiển thị biểu đồ S-Curve. | Tùy chỉnh Xboss |
| Đơn vị hiển thị trên biểu đồ | Chart Amount Unit | Chọn đơn vị hiển thị trên biểu đồ. | Tùy chỉnh Xboss |
| Chính sách xử lý trùng số hóa đơn | Duplicate Reference Policy | - | Tùy chỉnh Xboss |
| Đơn vị tiền KPI Board | KPI Board Amount Unit | Chọn đơn vị tiền cho bảng điều khiển KPI. | Tùy chỉnh Xboss |
| Khoá mã số hoá đơn GTGT | Lock Legal Number | Khóa mã số hóa đơn sau khi phát hành. | Tùy chỉnh Xboss |
| Hoá đơn trước phát hành trước | Issue Earlier Invoice First | Ưu tiên phát hành hóa đơn có ngày sớm nhất. | Tùy chỉnh Xboss |
| Hiển thị cảnh báo khi Validate/Post Purchase | _('Show Warning Validate/Post Purchase') | Cảnh báo khi ngày hóa đơn/phiếu nhập khác ngày đơn mua. | Tùy chỉnh Xboss |
| Hiển thị cảnh báo khi Validate/Post Purchase | _('Show Warning Validate/Post Sale') | Cảnh báo khi ngày hóa đơn/phiếu nhập khác ngày đơn bán. | Tùy chỉnh Xboss |
| Period | Period | - | Tùy chỉnh Xboss |
| Manager | Manager | - | Tùy chỉnh Xboss |
| Chief Accountant | Chief Accountant | - | Tùy chỉnh Xboss |
| Treasurer | Treasurer | - | Tùy chỉnh Xboss |
| Receiver | Receiver | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tên công ty | Tự lấy | lấy từ Đối tác | Luôn bắt buộc | Luôn sửa được |
| Đang hoạt động | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Trình tự | Người dùng nhập | mặc định 10 | - | Luôn sửa được |
| Công ty mẹ | Người dùng nhập | - | - | Luôn sửa được |
| Chi nhánh | Người dùng nhập | - | - | Luôn sửa được |
| Tất cả phần tử con | Người dùng nhập | - | - | Luôn sửa được |
| Đối tác | Người dùng nhập | gán thêm khi lưu mới | Luôn bắt buộc | Khóa khi luôn khóa trên một số màn hình |
| Logo Công ty | Tự lấy | mặc định _get_logo; lấy từ Đối tác | - | Luôn sửa được |
| Tiền tệ | Người dùng nhập | mặc định tính lúc tạo mới [Code]; điền khi đổi Quốc gia | Luôn bắt buộc | Luôn sửa được |
| Đường | Tự tính | tự tính | - | Luôn sửa được |
| Đường2 | Tự tính | tự tính | - | Luôn sửa được |
| Mã bưu chính | Tự tính | tự tính | - | Luôn sửa được |
| Thành phố | Tự tính | tự tính | - | Luôn sửa được |
| Tỉnh/TP/Bang | Tự tính | tự tính | - | Luôn sửa được |
| Quốc gia | Tự tính | điền khi đổi Tỉnh/TP/Bang; tự tính | - | Luôn sửa được |
| Email | Tự lấy | lấy từ Đối tác | - | Luôn sửa được |
| Điện thoại | Tự lấy | lấy từ Đối tác | - | Luôn sửa được |
| Di động | Tự lấy | lấy từ Đối tác | - | Luôn sửa được |
| Website Link | Tự lấy | lấy từ Đối tác | - | Luôn sửa được |
| Mã số thuế | Tự lấy | lấy từ Đối tác | - | Luôn sửa được |
| ID Công ty | Tự lấy | lấy từ Đối tác | - | Luôn sửa được |
| Font | Người dùng nhập | mặc định Lato | - | Luôn sửa được |
| Màu sắc | Tự tính | tự tính từ Gốc | - | Luôn sửa được |
| Tài khoản Twitter | Người dùng nhập | - | - | Luôn sửa được |
| Tài khoản Facebook | Người dùng nhập | - | - | Luôn sửa được |
| Tài khoản Github | Người dùng nhập | - | - | Luôn sửa được |
| Tài khoản LinkedIn | Người dùng nhập | - | - | Luôn sửa được |
| Tài khoản Youtube | Người dùng nhập | - | - | Luôn sửa được |
| Tài khoản Instagram | Người dùng nhập | - | - | Luôn sửa được |
| Tài khoản TikTok | Người dùng nhập | - | - | Luôn sửa được |
| Code | Người dùng nhập | - | Luôn bắt buộc trên màn hình | Luôn sửa được |
| Company Property | Hệ thống điền | gán thêm khi lưu mới | Luôn bắt buộc | Không sửa tay |
| Miền email | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Trả về | Tự tính | tự tính từ Miền email, Tên công ty | - | Luôn sửa được |
| Nhận tất cả | Tự tính | tự tính từ Miền email, Tên công ty | - | Luôn sửa được |
| Mặc định từ | Tự lấy | lấy từ Miền email | - | Không sửa tay (tự tính hoặc tự lấy) |
| Apps Menu Footer Image | Người dùng nhập | - | - | Luôn sửa được |
| Setup Inter-Company Base | Người dùng nhập | - | - | Luôn sửa được |
| Vòng đời Token Mặc định | Người dùng nhập | mặc định 0.0 | - | Luôn sửa được |
| Company Name Logo | Người dùng nhập | - | - | Luôn sửa được |
| Enable Menu Global Search | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Enable Web Push Notification | Người dùng nhập | - | - | Luôn sửa được |
| Api Key | Người dùng nhập | - | - | Luôn sửa được |
| Vapid | Người dùng nhập | - | - | Luôn sửa được |
| Config Details | Người dùng nhập | - | - | Luôn sửa được |
| Người dùng liên công ty | Người dùng nhập | mặc định SUPERUSER_ID | - | Luôn sửa được |
| Inter-Company Purchase/Sale | Người dùng nhập | - | - | Luôn sửa được |
| Inter-Company Invoice | Người dùng nhập | - | - | Luôn sửa được |
| Store Inter-Company Purchase/Sales Products | Người dùng nhập | - | - | Luôn sửa được |
| Biểu tượng trang web | Người dùng nhập | mặc định _get_default_favicon; gán thêm khi lưu mới | - | Luôn sửa được |
| Apps Menu Background Image | Người dùng nhập | - | - | Luôn sửa được |
| Menu cài sẵn | Người dùng nhập | - | - | Luôn sửa được |
| Đường | Người dùng nhập | - | - | Luôn sửa được |
| Quận/Huyện | Người dùng nhập | - | - | Luôn sửa được |
| Phường/Xã | Người dùng nhập | - | - | Luôn sửa được |
| Không hiển thị địa chỉ | Tự lấy | lấy từ Quốc gia | - | Luôn sửa được |
| Không hiển thị địa chỉ | Tự lấy | lấy từ Quốc gia | - | Luôn sửa được |
| Style | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Watermark PDF | Người dùng nhập | - | - | Luôn sửa được |
| Watermark Filename | Người dùng nhập | - | - | Luôn sửa được |
| Last Pages PDF | Người dùng nhập | - | - | Luôn sửa được |
| Last Pages Filename | Người dùng nhập | - | - | Luôn sửa được |
| ISO | Người dùng nhập | - | - | Luôn sửa được |
| Tên tài liệu duy nhất | Người dùng nhập | - | - | Luôn sửa được |
| Tự động tạo đánh giá | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Ghi chú đánh giá | Người dùng nhập | gán thêm khi lưu mới | - | Luôn sửa được |
| Mẫu phản hồi đánh giá nhân viên | Người dùng nhập | gán thêm khi lưu mới | - | Luôn sửa được |
| Mẫu phản hồi quản lý đánh giá | Người dùng nhập | gán thêm khi lưu mới | - | Luôn sửa được |
| Mẫu thư xác nhận đánh giá | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Tạo đánh giá sau khi tuyển dụng | Người dùng nhập | mặc định 6 | - | Luôn sửa được |
| Tạo đánh giá đầu tiên sau | Người dùng nhập | mặc định 6 | - | Luôn sửa được |
| Tạo đánh giá thứ hai sau | Người dùng nhập | mặc định 12 | - | Luôn sửa được |
| Trường bắt buộc | Tự lấy | lấy từ Đối tác | - | Luôn sửa được |
| Chữ ký Điều khoản và điều kiện mặc định | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Chữ ký Định dạng điều khoản & điều kiện | Người dùng nhập | mặc định Điều khoản trong email | - | Luôn sửa được |
| Chữ ký Điều khoản và điều kiện mặc định dưới dạng một trang web | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Tài khoản chuyển tiền liên ngân hàng | Người dùng nhập | - | - | Luôn sửa được |
| Thuế bán hàng mặc định | Người dùng nhập | - | - | Luôn sửa được |
| Điều khoản và điều kiện mặc định dưới dạng một trang web | Tự tính | tự tính từ Định dạng điều khoản & điều kiện (có lưu) | - | Luôn sửa được |
| Mã quốc gia | Tự lấy | lấy từ Quốc gia | - | Luôn sửa được |
| quốc gia sử dụng l10n | Tự tính | tự tính từ Quốc gia tài chính | - | Luôn sửa được |
| Phòng quản lý nhân sự | Người dùng nhập | - | - | Luôn sửa được |
| Tên pháp lý được sử dụng trên báo cáo từ phòng quản lý nhân sự | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Tên viết tắt của tên pháp lý phòng nhân sự | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Liên hệ bộ phận C&B | Người dùng nhập | - | - | Luôn sửa được |
| Sh Planned Table | Người dùng nhập | mặc định 10 | - | Luôn sửa được |
| Sh All Table | Người dùng nhập | mặc định 10 | - | Luôn sửa được |
| Sh Completed Table | Người dùng nhập | mặc định 10 | - | Luôn sửa được |
| Sh Due Table | Người dùng nhập | mặc định 10 | - | Luôn sửa được |
| Sh Cancel Table | Người dùng nhập | mặc định 10 | - | Luôn sửa được |
| Sh Display Multi User | Người dùng nhập | - | - | Luôn sửa được |
| Sh Display All Activities Counter | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Sh Display Planned Activities Counter | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Sh Display Completed Activities Counter | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Sh Display Overdue Activities Counter | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Sh Display Cancelled Activities Counter | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Sh Display All Activities Table | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Sh Display Planned Activities Table | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Sh Display Completed Activities Table | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Sh Display Overdue Activities Table | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Sh Display Cancelled Activities Table | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Định dạng dữ liệu của mã QR điều chuyển | Người dùng nhập | mặc định QR_TRANFER_DATA_FORMAT | - | Luôn sửa được |
| Đội hỗ trợ mặc định | Người dùng nhập | - | - | Luôn sửa được |
| Loại yêu cầu hỗ trợ mặc định cho đội | Người dùng nhập | tự điền lúc tạo mới | - | Luôn sửa được |
| Mẫu khảo sát đánh giá | Người dùng nhập | - | - | Luôn sửa được |
| Đặt giá suất ăn nhân viên | Người dùng nhập | - | - | Luôn sửa được |
| Giá của nhân viên | Người dùng nhập | - | - | Luôn sửa được |
| Tốc độ tạo ca | Người dùng nhập | mặc định 6 | Luôn bắt buộc | Luôn sửa được |
| Nhân viên có thể tự chỉ định không? | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Số ngày trước ca làm có thể bỏ phân ca | Người dùng nhập | - | - | Luôn sửa được |
| Bank Journal Entry Sequence | Tự tính | tự tính từ Công ty mẹ, Công ty mẹ (có lưu) | - | Luôn sửa được |
| Cash Journal Entry Sequence | Tự tính | tự tính từ Công ty mẹ, Công ty mẹ (có lưu) | - | Luôn sửa được |
| Revenue Spread Account | Người dùng nhập | - | - | Luôn sửa được |
| Expense Spread Account | Người dùng nhập | - | - | Luôn sửa được |
| Revenue Spread Journal | Người dùng nhập | - | - | Luôn sửa được |
| Expense Spread Journal | Người dùng nhập | - | - | Luôn sửa được |
| Cho phép lập bảng phân bổ trước khi hóa đơn xác nhận | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Auto-post spread lines | Người dùng nhập | - | - | Luôn sửa được |
| Tự lưu trữ bảng đã ghi sổ hết | Người dùng nhập | - | - | Luôn sửa được |
| Sequence Number of Digits | Người dùng nhập | mặc định 7 | - | Luôn sửa được |
| Projects Inherit Assignments | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Limit Project Role to Assignments | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Đối ứng thuế GTGT | Người dùng nhập | - | - | Luôn sửa được |
| Phải trả nhân viên | Người dùng nhập | - | - | Luôn sửa được |
| Tài khoản Tạm ứng | Người dùng nhập | - | - | Luôn sửa được |
| Lãi từ quy đổi tiền tệ | Người dùng nhập | - | - | Luôn sửa được |
| Tài khoản lỗ từ quy đổi tiền tệ | Người dùng nhập | - | - | Luôn sửa được |
| Đối ứng thuế GTGT Nhập khẩu | Người dùng nhập | - | - | Luôn sửa được |
| Đối ứng thuế GTGT Xuất khẩu | Người dùng nhập | - | - | Luôn sửa được |
| Tài Khoản Cho vay | Người dùng nhập | - | - | Luôn sửa được |
| Tài khoản Đi vay | Người dùng nhập | - | - | Luôn sửa được |
| Doanh thu chưa thực hiện | Người dùng nhập | - | - | Luôn sửa được |
| Chi phí trả trước | Người dùng nhập | - | - | Luôn sửa được |
| Is Required Journal | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Ngân hàng chính | Người dùng nhập | - | - | Luôn sửa được |
| Mẫu CSV Mục Văn Phòng Phẩm | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Bảng chấm công trên vấn đề | Người dùng nhập | - | - | Luôn sửa được |
| Kiểm tra ngày khóa theo công ty mẹ | Người dùng nhập | - | - | Luôn sửa được |
| Khung giờ làm việc không kiểm tra dữ liệu điểm danh | Người dùng nhập | - | - | Luôn sửa được |
| Chỉ cho phép một thuế VAT | Người dùng nhập | - | - | Luôn sửa được |
| Số thứ tự / Tham chiếu lệnh thanh toán. | Người dùng nhập | - | - | Luôn sửa được |
| Sổ nhật ký chênh lệch khi quy đổi tiền tệ | Người dùng nhập | - | - | Luôn sửa được |
| Phòng ban - Kế hoạch quản trị | Người dùng nhập | gán thêm khi lưu mới | - | Luôn sửa được |
| Phân bổ nghỉ phép thêm trong chữ ký hợp đồng | Người dùng nhập | - | - | Luôn sửa được |
| Loại Nghỉ phép | Người dùng nhập | - | - | Luôn sửa được |
| Chế độ Nhận diện Giờ tăng ca | Người dùng nhập | mặc định none | Luôn bắt buộc | Luôn sửa được |
| Send mode on applicant attachments | Người dùng nhập | mặc định Digitize automatically | - | Luôn sửa được |
| Recruitment Extract Prompt | Người dùng nhập | mặc định prompt | - | Luôn sửa được |
| Lịch làm việc | Người dùng nhập | - | - | Luôn sửa được |
| Manual Inventory Sequence | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Circular Code | Người dùng nhập | - | - | Luôn sửa được |
| State of the Cash dashboard onboarding panel | Người dùng nhập | mặc định not_done | - | Luôn sửa được |
| State of the onboarding Fiscal Year data step | Người dùng nhập | mặc định not_done | - | Luôn sửa được |
| State of the onboarding Forecast Category data step | Người dùng nhập | mặc định not_done | - | Luôn sửa được |
| State of the onboarding Forecast Type data step | Người dùng nhập | mặc định not_done | - | Luôn sửa được |
| State of the onboarding Create Forecast data step | Người dùng nhập | mặc định not_done | - | Luôn sửa được |
| Chặn xác nhận sổ bút toán khi có ngày khóa sổ | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Attendance Face Collection | Người dùng nhập | - | - | Luôn sửa được |
| Nhật ký chi phí có hóa đơn mặc định | Người dùng nhập | - | - | Luôn sửa được |
| Nhóm Quy tắc Lương cơ bản | Người dùng nhập | - | - | Luôn sửa được |
| Quy tắc Lương Tổng | Người dùng nhập | - | - | Luôn sửa được |
| Quy tắc Cơ sở tính Thuế thu nhập cá nhân | Người dùng nhập | - | - | Luôn sửa được |
| Nhóm Quy tắc lương thực lĩnh | Người dùng nhập | - | - | Luôn sửa được |
| Tự động Tạo Phiếu lương | Người dùng nhập | - | - | Luôn sửa được |
| Chế độ tạo Phiếu lương | Người dùng nhập | mặc định Thời hạn Hợp đồng | Luôn bắt buộc | Luôn sửa được |
| Ngày tạo | Người dùng nhập | mặc định 1 | Luôn bắt buộc | Luôn sửa được |
| Ngôn ngữ | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Chu kỳ lương | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Sổ nhật ký Vay | Người dùng nhập | - | - | Luôn sửa được |
| Sổ nhật ký cho vay | Người dùng nhập | - | - | Luôn sửa được |
| Requisition Journal | Người dùng nhập | - | - | Luôn sửa được |
| Bật tự động thanh toán tạm ứng (Hợp đồng khung) | Người dùng nhập | - | - | Luôn sửa được |
| Group Purchase Sec Uom | Người dùng nhập | - | - | Luôn sửa được |
| Group Invoice Sec Uom | Người dùng nhập | - | - | Luôn sửa được |
| Group Stock Sec Uom | Người dùng nhập | - | - | Luôn sửa được |
| Group Sale Sec Uom | Người dùng nhập | - | - | Luôn sửa được |
| Print Purchase Sec Uom | Người dùng nhập | - | - | Luôn sửa được |
| Print Invoice Sec Uom | Người dùng nhập | - | - | Luôn sửa được |
| Print Stock Sec Uom | Người dùng nhập | - | - | Luôn sửa được |
| Print Sale Sec Uom | Người dùng nhập | - | - | Luôn sửa được |
| Enable Auto Paid Advance Payment (Sale) | Người dùng nhập | - | - | Luôn sửa được |
| Enable Auto Paid Advance Payment (Purchase) | Người dùng nhập | - | - | Luôn sửa được |
| Prevent auto-post of asset depreciation lines | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Default Job Cost Analytic Plan | Người dùng nhập | - | - | Luôn sửa được |
| Default Job Cost Analytic Account | Người dùng nhập | - | - | Luôn sửa được |
| Job Cost Show Plan | Người dùng nhập | - | - | Luôn sửa được |
| Ngày cấp MST | Tự lấy | lấy từ Đối tác | - | Luôn sửa được |
| Điều khoản thanh toán thuế nhập khẩu mặc định | Tự tính | tự tính từ Mẫu hệ thống tài khoản (có lưu) | - | Luôn sửa được |
| Điều khoản thanh toán thuế xuất khẩu mặc định | Tự tính | tự tính từ Mẫu hệ thống tài khoản (có lưu) | - | Luôn sửa được |
| Sổ Nhật ký thông quan mặc định | Người dùng nhập | - | - | Luôn sửa được |
| Sổ nhật ký chi phí về kho | Người dùng nhập | - | - | Luôn sửa được |
| Bút toán cho Bảng lương | Người dùng nhập | mặc định False; điền khi đổi Sinh bút toán theo quy tắc lương | - | Luôn sửa được |
| Salary Journal | Người dùng nhập | - | - | Luôn sửa được |
| Hệ số chi phí | Người dùng nhập | mặc định 1 | Luôn bắt buộc | Luôn sửa được |
| Áp dụng cho | Người dùng nhập | - | - | Luôn sửa được |
| Tự động xác nhận đơn hàng | Người dùng nhập | - | - | Luôn sửa được |
| Inter-Company Sale Pricelist | Người dùng nhập | - | - | Luôn sửa được |
| Auto-post payments from a bank debit advice | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Tỷ giá đảo chiều thủ công | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Điều khoản thanh toán thuê bao mặc định | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Thời gian đánh dấu cần gia hạn thuê bao | Người dùng nhập | mặc định 5 | - | Luôn sửa được |
| Số ngày thông báo trước khi đóng thuê bao | Người dùng nhập | mặc định 5,4,3,2,1 | - | Luôn sửa được |
| Inter-Warehouse Transfer | Người dùng nhập | mặc định int_one_step | - | Luôn sửa được |
| Sinh bút toán theo quy tắc lương | Người dùng nhập | điền khi đổi Bút toán cho Bảng lương | - | Luôn sửa được |
| Nhóm dòng bút toán theo | Người dùng nhập | mặc định Bộ phận | Luôn bắt buộc | Luôn sửa được |
| Kho hàng | Người dùng nhập | - | - | Luôn sửa được |
| Lịch dự án | Người dùng nhập | - | - | Luôn sửa được |
| Nhà cung cấp AI | Người dùng nhập | mặc định OpenAI | Luôn bắt buộc | Luôn sửa được |
| Mô hình AI đối soát | Người dùng nhập | - | - | Luôn sửa được |
| Ngưỡng khớp (%) | Người dùng nhập | mặc định 90.0 | - | Luôn sửa được |
| Thời gian chờ gọi AI (giây) | Người dùng nhập | mặc định 30 | - | Luôn sửa được |
| Ghi chú AI của công ty | Người dùng nhập | - | - | Luôn sửa được |
| Last Birthday Notification Date | Người dùng nhập | - | - | Luôn sửa được |
| URL cơ sở tuyển dụng | Người dùng nhập | - | - | Luôn sửa được |
| Liên hệ tuyển dụng | Người dùng nhập | - | - | Luôn sửa được |
| Ràng buộc định biên | Người dùng nhập | mặc định Cảnh báo | - | Luôn sửa được |
| Khóa API kết quả KPI | Người dùng nhập | - | - | Luôn sửa được |
| Đường dẫn API kết quả KPI | Người dùng nhập | - | - | Luôn sửa được |
| Tạo thanh toán nhanh | Người dùng nhập | mặc định False | - | Luôn sửa được |
| TK Tạm ứng nhân viên | Người dùng nhập | - | - | Luôn sửa được |
| Tự tạo phiếu chi khi tạo giải ngân mới | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Contract Applicable On | Người dùng nhập | - | - | Luôn sửa được |
| Chế độ S-Curve | Người dùng nhập | mặc định Tháng | - | Luôn sửa được |
| Đơn vị hiển thị trên biểu đồ | Người dùng nhập | mặc định Tỷ đồng | - | Luôn sửa được |
| Chính sách xử lý trùng số hóa đơn | Người dùng nhập | mặc định Cảnh báo | - | Luôn sửa được |
| Đơn vị tiền KPI Board | Người dùng nhập | mặc định Tỷ đồng | - | Luôn sửa được |
| Khoá mã số hoá đơn GTGT | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Hoá đơn trước phát hành trước | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Hiển thị cảnh báo khi Validate/Post Purchase | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Hiển thị cảnh báo khi Validate/Post Purchase | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Period | Người dùng nhập | mặc định Monthly | - | Luôn sửa được |
| Manager | Người dùng nhập | - | - | Luôn sửa được |
| Chief Accountant | Người dùng nhập | - | - | Luôn sửa được |
| Treasurer | Người dùng nhập | - | - | Luôn sửa được |
| Receiver | Người dùng nhập | - | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Font:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Lato | - |
| Roboto | - |
| Open Sans | - |
| Montserrat | - |
| Oswald | - |
| Raleway | - |
| Tajawal | - |
| Times New Roman | - |

Giá trị của Chữ ký Định dạng điều khoản & điều kiện:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Điều khoản trong email | - |
| Điều khoản dưới dạng trang web | - |

Giá trị của Bảng chấm công trên vấn đề:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Không theo dõi giờ làm việc trên các vấn đề | - |
| Kích hoạt bảng chấm công trên các vấn đề | - |

Giá trị của Chế độ Nhận diện Giờ tăng ca:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Có mặt hoặc Có chấm công | - |
| Có mặt và Có chấm công | - |

Giá trị của Send mode on applicant attachments:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Do not digitize | - |
| Digitize on demand only | - |
| Digitize automatically | - |

Giá trị của Chế độ tạo Phiếu lương:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Chu kỳ Bảng lương | - |
| Thời hạn Hợp đồng | - |

Giá trị của Áp dụng cho:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Đơn bán | - |
| Đơn mua | - |
| Đơn bán và đơn mua | - |

Giá trị của Tự động xác nhận đơn hàng:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Dự thảo | - |
| Xác nhận | - |

Giá trị của Nhóm dòng bút toán theo:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Công ty | - |
| Bộ phận | - |
| Nhân viên | - |
| Mặc định | - |

Giá trị của Nhà cung cấp AI:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| OpenAI | - |

Giá trị của Ràng buộc định biên:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Không | - |
| Cảnh báo | - |
| Chặn | - |

Giá trị của Contract Applicable On:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Sale Contract | - |
| Purchase Contract | - |
| Sale and Purchase Contract | - |

Giá trị của Chế độ S-Curve:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Tháng | - |
| Tuần | - |

Giá trị của Đơn vị hiển thị trên biểu đồ:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| VND | - |
| Triệu đồng | - |
| Tỷ đồng | - |

Giá trị của Chính sách xử lý trùng số hóa đơn:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Cảnh báo | - |
| Chặn ở hóa đơn mua hàng | - |
| Chặn ở hóa đơn mua hàng và chí phí | - |
| Chặn ở hóa đơn mua hàng và thanh toán | - |
| Chặn ở hóa đơn mua hàng, chi phí và thanh toán | - |

Giá trị của Đơn vị tiền KPI Board:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Triệu đồng | - |
| Tỷ đồng | - |

Giá trị của Period:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Monthly | - |
| Quarterly | - |

## Giá trị tự động điền

Lúc tạo mới:
- Đang hoạt động: mặc định True
- Trình tự: mặc định 10
- Logo Công ty: mặc định _get_logo; lấy từ Đối tác
- Tiền tệ: mặc định tính lúc tạo mới [Code]; điền khi đổi Quốc gia
- Định dạng trang giấy: mặc định tính lúc tạo mới [Code]
- Font: mặc định Lato
- Bố cục Background: mặc định Blank
- Danh pháp: mặc định _get_default_nomenclature
- Miền email: mặc định tính lúc tạo mới [Code]
- Vòng đời Token Mặc định: mặc định 0.0
- Enable Menu Global Search: mặc định True
- Người dùng liên công ty: mặc định SUPERUSER_ID
- Biểu tượng trang web: mặc định _get_default_favicon; gán thêm khi lưu mới
- Style: mặc định tính lúc tạo mới [Code]
- Thời gian dung sai có lợi cho công ty: mặc định 0
- Thời gian dung sai có lợi cho nhân viên: mặc định 0
- Chế độ chấm công: mặc định Mã vạch/RFID và Chọn thủ công
- Nguồn mã vạch: mặc định Camera trước
- Attendance Kiosk Delay: mặc định 10
- Attendance Kiosk Key: mặc định tính lúc tạo mới [Code]
- Attendance From Systray: mặc định True
- Giai đoạn thông báo hết hạn hợp đồng: mặc định 7
- Giai đoạn thông báo hết hạn giấy phép làm việc: mặc định 60
- Tự động tạo đánh giá: mặc định False
- Mẫu thư xác nhận đánh giá: mặc định tính lúc tạo mới [Code]
- Tạo đánh giá sau khi tuyển dụng: mặc định 6
- Tạo đánh giá đầu tiên sau: mặc định 6
- Tạo đánh giá thứ hai sau: mặc định 12
- Chữ ký Điều khoản và điều kiện mặc định: mặc định tính lúc tạo mới [Code]
- Chữ ký Định dạng điều khoản & điều kiện: mặc định Điều khoản trong email
- Chữ ký Điều khoản và điều kiện mặc định dưới dạng một trang web: mặc định tính lúc tạo mới [Code]
- Ngày kết thúc năm tài chính: mặc định 31
- Tháng kết thúc năm tài chính: mặc định 12
- Dự kiến một hệ thống tài khoản: mặc định True
- Phương pháp làm tròn thuế: mặc định Làm tròn từng dòng
- Email mặc định: mặc định True
- Tải xuống theo mặc định: mặc định True
- Bút toán đầu kỳ: mặc định tính lúc tạo mới [Code]
- Định dạng điều khoản & điều kiện: mặc định Thêm ghi chú
- Tên pháp lý được sử dụng trên báo cáo từ phòng quản lý nhân sự: mặc định tính lúc tạo mới [Code]
- Tên viết tắt của tên pháp lý phòng nhân sự: mặc định tính lúc tạo mới [Code]
- Sh Planned Table: mặc định 10
- Sh All Table: mặc định 10
- Sh Completed Table: mặc định 10
- Sh Due Table: mặc định 10
- Sh Cancel Table: mặc định 10
- Sh Display All Activities Counter: mặc định True
- Sh Display Planned Activities Counter: mặc định True
- Sh Display Completed Activities Counter: mặc định True
- Sh Display Overdue Activities Counter: mặc định True
- Sh Display Cancelled Activities Counter: mặc định True
- Sh Display All Activities Table: mặc định True
- Sh Display Planned Activities Table: mặc định True
- Sh Display Completed Activities Table: mặc định True
- Sh Display Overdue Activities Table: mặc định True
- Sh Display Cancelled Activities Table: mặc định True
- Email xác nhận phiếu xuất kho: mặc định False
- Mẫu email xác nhận phiếu xuất kho: mặc định tính lúc tạo mới [Code]
- Tháng kiểm kho hàng năm: mặc định Tháng 12
- Ngày trong tháng: mặc định 31
- Định dạng dữ liệu của mã QR điều chuyển: mặc định QR_TRANFER_DATA_FORMAT
- Tốc độ tạo ca: mặc định 6
- Nhân viên có thể tự chỉ định không?: mặc định False
- Cho phép lập bảng phân bổ trước khi hóa đơn xác nhận: mặc định True
- Đơn vị thời gian dự án: mặc định _default_project_time_mode_id
- Đơn vị nhập bảng chấm công: mặc định tính lúc tạo mới [Code]
- Sequence Number of Digits: mặc định 7
- Projects Inherit Assignments: mặc định True
- Limit Project Role to Assignments: mặc định False
- Thời gian hoàn thành: mặc định 0.0
- Chỉnh sửa đơn mua hàng: mặc định Cho phép sửa đơn mua hàng
- Các cấp phê duyệt: mặc định Xác nhận đơn mua hàng bằng một bước
- Giá trị xác minh hai lần: mặc định 5000
- Is Required Journal: mặc định False
- Chữ ký online: mặc định True
- Tỷ lệ thanh toán trước: mặc định 1.0
- Hiệu lực báo giá mặc định: mặc định 30
- Chế độ Nhận diện Giờ tăng ca: mặc định none
- Send mode on applicant attachments: mặc định Digitize automatically
- Recruitment Extract Prompt: mặc định prompt
- Manual Inventory Sequence: mặc định False
- Ngày bán an toàn: mặc định 0.0
- State of the Cash dashboard onboarding panel: mặc định not_done
- State of the onboarding Fiscal Year data step: mặc định not_done
- State of the onboarding Forecast Category data step: mặc định not_done
- State of the onboarding Forecast Type data step: mặc định not_done
- State of the onboarding Create Forecast data step: mặc định not_done
- Chặn xác nhận sổ bút toán khi có ngày khóa sổ: mặc định False
- Chế độ tạo Phiếu lương: mặc định Thời hạn Hợp đồng
- Ngày tạo: mặc định 1
- Ngôn ngữ: mặc định tính lúc tạo mới [Code]
- Chu kỳ lương: mặc định tính lúc tạo mới [Code]
- Prevent auto-post of asset depreciation lines: mặc định False
- Bút toán cho Bảng lương: mặc định False; điền khi đổi Sinh bút toán theo quy tắc lương
- Hệ số chi phí: mặc định 1
- Auto-post payments from a bank debit advice: mặc định False
- Tỷ giá đảo chiều thủ công: mặc định True
- Điều khoản thanh toán thuê bao mặc định: mặc định tính lúc tạo mới [Code]
- Thời gian đánh dấu cần gia hạn thuê bao: mặc định 5
- Số ngày thông báo trước khi đóng thuê bao: mặc định 5,4,3,2,1
- Inter-Warehouse Transfer: mặc định int_one_step
- Nhóm dòng bút toán theo: mặc định Bộ phận
- Nhà cung cấp AI: mặc định OpenAI
- Ngưỡng khớp (%): mặc định 90.0
- Thời gian chờ gọi AI (giây): mặc định 30
- Ràng buộc định biên: mặc định Cảnh báo
- Tạo thanh toán nhanh: mặc định False
- Tự tạo phiếu chi khi tạo giải ngân mới: mặc định True
- Chế độ S-Curve: mặc định Tháng
- Đơn vị hiển thị trên biểu đồ: mặc định Tỷ đồng
- Chính sách xử lý trùng số hóa đơn: mặc định Cảnh báo
- Đơn vị tiền KPI Board: mặc định Tỷ đồng
- Khoá mã số hoá đơn GTGT: mặc định True
- Hoá đơn trước phát hành trước: mặc định True
- Hiển thị cảnh báo khi Validate/Post Purchase: mặc định False
- Period: mặc định Monthly
- Loại yêu cầu hỗ trợ mặc định cho đội: tự điền lúc tạo mới

Khi chọn hoặc đổi trường trên form:
- Khi đổi Quốc gia: hệ thống điền Tiền tệ
- Khi đổi Sinh bút toán theo quy tắc lương: hệ thống điền Bút toán cho Bảng lương
- Khi đổi Tỉnh/TP/Bang: hệ thống điền Quốc gia
- Khi đổi Bút toán cho Bảng lương: hệ thống điền Sinh bút toán theo quy tắc lương

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Biểu tượng trang web (gán thêm khi lưu mới), Đối tác (gán thêm khi lưu mới), Company Property (gán thêm khi lưu mới), Mẫu phản hồi đánh giá nhân viên (gán thêm khi lưu mới), Mẫu phản hồi quản lý đánh giá (gán thêm khi lưu mới), Ghi chú đánh giá (gán thêm khi lưu mới), Phòng ban - Kế hoạch quản trị (gán thêm khi lưu mới), Biểu tượng Web, Sử dụng logo mặc định, Màu đầu trang email, Email Màu nút, Điều khoản và điều kiện mặc định dưới dạng một trang web, Quốc gia tài chính, Trang web, Bank Journal Entry Sequence, Cash Journal Entry Sequence, Điều khoản thanh toán thuế nhập khẩu mặc định, Điều khoản thanh toán thuế xuất khẩu mặc định

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Branches | ẩn khi không Tất cả phần tử con | - | Chuẩn Odoo | có |
| Apply | luôn hiện | - | Chuẩn Odoo | có |

- Kích hoạt: tự động khi tạo mới
- Ai được chạy: không có
- Điều kiện trước: không có
- Các bước xử lý:
  1. Hệ thống kiểm tra nếu tên công ty chưa có đối tác liên kết, hệ thống tự động tạo mới đối tác với các thông tin cơ bản như tên, logo, email, điện thoại, mã số thuế và quốc gia.
  2. Hệ thống sao chép các trường dữ liệu từ công ty mẹ sang các công ty con (nếu có).
  3. Hệ thống thực hiện tạo mới công ty và các cấu hình liên quan.
  4. Hệ thống tự động gán các quyền và cấu hình mặc định cho người dùng thuộc nhóm công ty vừa tạo.
  5. Hệ thống tạo mới các thuộc tính công ty và gán cho công ty mới.
  6. Hệ thống khởi tạo lịch làm việc cho công ty.
  7. Hệ thống kích hoạt các danh mục giá và cấu hình báo cáo.
  8. Hệ thống thực hiện các quy trình đảm bảo trình tự yêu cầu phê duyệt của Xboss.
  9. Hệ thống khởi tạo loại yêu cầu phê duyệt.
  10. Hệ thống thiết lập biểu mẫu kế toán cho công ty.
  11. Hệ thống tạo các vị trí kho, trình tự đơn hàng và loại phiếu xuất nhập kho cho công ty.
  12. Hệ thống kiểm tra và tạo mới đội nhóm hỗ trợ nếu chưa tồn tại.
  13. Hệ thống tạo mới dự án nội bộ cho công ty.
  14. Hệ thống thiết lập biểu tượng Favicon mặc định cho công ty.
  15. Hệ thống gán kế hoạch phân tích cho phòng ban.
  16. Hệ thống tạo quy tắc làm thêm giờ.
  17. Hệ thống tạo cấu trúc lương và trình tự phiếu lương.
  18. Hệ thống kích hoạt tính năng thương mại nước ngoài, tạo trình tự tờ khai hải quan và cập nhật thuộc tính kho khách hàng.
  19. Hệ thống thiết lập các dự án mặc định cho công ty.
- Dữ liệu tự lấy: tên lấy từ dữ liệu nhập vào
- Kết quả: sinh Công ty ở trạng thái chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Apply
- Kích hoạt: nút Apply trên Công ty
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống xác nhận bước Thuế bán hàng trong quá trình hướng dẫn sử dụng.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]; chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình, không tự điền số tài khoản
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Branches
- Kích hoạt: nút Branches trên Công ty
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống hiển thị danh sách các công ty có trường Công ty mẹ là công ty hiện tại.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

không có

## Wizard

Mở từ nút Thiết lập tài khoản ngân hàng.
Cần chọn bản ghi trước khi mở.
Các trường nhập và mặc định:
* Sổ nhật ký: mặc định lấy từ Journal id.
* Bic: mặc định lấy từ chứng từ liên quan.
* Số bút toán không có tài khoản: mặc định tính lúc tạo mới [Code].
* Công ty: Luôn bắt buộc.
Kết quả: Hệ thống thực hiện hành động xác thực và thiết lập nguồn báo cáo ngân hàng là 'file_import' nếu số lượng sổ nhật ký không có tài khoản bằng 0 hoặc nguồn báo cáo hiện tại chưa xác định.
Hủy được không: Chưa xác định [?].
Giới hạn số bản ghi khi xử lý hàng loạt: Chưa xác định [?].

### (chưa có tên Việt)
Mở từ nút Thiết lập dự báo tiền mặt.
Cần chọn bản ghi trước khi mở.
Các trường nhập và mặc định:
* Phạm vi kỳ: mặc định tự tính từ Calculate.
* Kỳ tài chính: Bắt buộc khi Calculate là Forecast Value.
* Calculate: Luôn bắt buộc trên màn hình.
* Loại dự báo: Không bắt buộc.
* Help: mặc định tính lúc tạo mới [Code].
* Company: Luôn bắt buộc trên màn hình, mặc định tính lúc tạo mới [Code].
Kết quả: Hệ thống tính toán giá trị dự báo tiền mặt dựa trên loại tính toán được chọn.
Hủy được không: Chưa xác định [?].
Giới hạn số bản ghi khi xử lý hàng loạt: Chưa xác định [?].

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Code | "The code must be unique. Please check across all companies, including archived companies." | [?] |
| Lưu thay đổi Vòng đời Token Mặc định | "Default Token Life must be greater than or equal to zero" | [?] |
| Lưu thay đổi Số ngày thông báo trước khi đóng thuê bao | "The Alert Days Before Close Subscription value must be a comma-separated days. Example: 5,4,3,2,1" | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "Company Property must be unique!" | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "The duration time must be bigger or equal to 1 month." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "The amount of days before unassignment must be positive or equal to zero." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "A Time Off Type is required once the Extra Time Off automatic allocation is set." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "Generation Day must be greater than or equal to 1" | [?] |
| Lưu | "Companies that have associated branches cannot be deleted. Consider archiving them instead." | [?] |
| Lưu thay đổi Đang hoạt động | "The company %(company_name)r cannot be archived because it has a linked website %(website_name)r. Change that website's company first." | [?] |
| Lưu thay đổi Lambda self: self. get company root delegated field names() + ['parent id'] | "The %s of a subsidiary must be the same as it's root company." | [?] |
| Lưu thay đổi Bút toán đầu kỳ, Ngày kết thúc năm tài chính, Tháng kết thúc năm tài chính | "Invalid fiscal year last day" | [?] |
| Lưu thay đổi Dự án nội bộ | "The Internal Project of a company should be in that company." | [?] |
| Lưu thay đổi Tỷ lệ thanh toán trước | "Prepayment percentage must be a valid percentage." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "The company name must be unique!" | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "You cannot set a negative number for the default quotation validity. Leave empty (or 0) to disable the automatic expiration of quotations." | [?] |

## Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái |
| :--- | :--- |
| Đối tác | Khóa khi luôn khóa trên một số màn hình |
| Company Property | Không sửa tay |
| Mặc định từ | Không sửa tay (tự tính hoặc tự lấy) |
| Mẫu CSV Mục Văn Phòng Phẩm | Khóa khi luôn khóa trên một số màn hình |

Chi tiết thay đổi và xóa:

*   Thêm/Sửa:
    *   Hệ thống kiểm tra tính duy nhất của mã công ty. Nếu mã đã tồn tại trong tất cả các công ty (bao gồm cả công ty đã lưu trữ), hệ thống sẽ báo lỗi.
    *   Hệ thống kiểm tra tính hợp lệ của ngày cuối cùng trong năm tài chính.
    *   Hệ thống kiểm tra tính hợp lệ của tỷ lệ phần trăm thanh toán trước.
    *   Hệ thống kiểm tra giá trị thời hạn token mặc định phải lớn hơn hoặc bằng 0.
    *   Hệ thống kiểm tra dự án nội bộ của công ty phải thuộc về chính công ty đó.
    *   Hệ thống kiểm tra giá trị ngày thông báo trước khi đóng đăng ký phải là các ngày cách nhau bởi dấu phẩy.
    *   Hệ thống kiểm tra các trường được ủy quyền của công ty con phải trùng với công ty gốc.
    *   Hệ thống kiểm tra và ngăn chặn việc thay đổi cấu trúc phân cấp công ty.
    *   Hệ thống kiểm tra và ngăn chặn việc thay đổi loại tiền tệ nếu đã có bút toán kế toán tồn tại.
    *   Hệ thống kiểm tra và ngăn chặn việc đóng năm tài chính nếu vẫn còn các bút toán chưa đăng ký.
    *   Hệ thống kiểm tra và thực hiện các logic liên quan đến tính toán lương, cập nhật thuộc tính kho, và cập nhật các bước nội bộ của kho khi có thay đổi dữ liệu.
    *   Hệ thống yêu cầu phê duyệt trình tự khi có thay đổi các trường mã công ty.

*   Xóa:
    *   Không thể lưu trữ công ty nếu công ty đó có liên kết với trang web. Cần thay đổi công ty của trang web đó trước.
    *   Việc xóa công ty sẽ thực hiện xóa các công ty con và xóa bộ nhớ đệm để đảm bảo danh sách công ty hiện hành không chứa các công ty đã bị xóa.

> **Quan trọng:** Các hành vi kiểm tra và ràng buộc dữ liệu được thực hiện tự động khi người dùng thực hiện thao tác lưu hoặc cập nhật thông tin công ty.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Mức tin cậy: [Code]

### Tự động chạy và thông báo

Hệ thống thực hiện các tác vụ tự động định kỳ và hành động hệ thống sau:

#### Công việc tự động định kỳ
Hệ thống chạy các tác vụ sau theo cấu hình khi cài [?]:
*   Đánh giá: Chạy đánh giá nhân viên: Chạy định kỳ 1 ngày một lần.
*   Tạo phiếu lương: Không có.

#### Hành động hệ thống
Hệ thống hỗ trợ các hành động sau:
*   Mở URL Kiosk: Liên quan đến chấm công.
*   Kiểm tra tính toàn vẹn dữ liệu: Liên quan đến bút toán.
*   Thêm tài khoản ngân hàng: Liên quan đến thiết lập tài khoản ngân hàng.

#### Thông báo qua email
Hệ thống gửi thông báo qua email với các thông tin sau:
*   Tên thông báo: S-Invoice: Alert Unsuccessful E-Invoices
*   Tiêu đề: [Cảnh báo E-Invoice] Phát hiện hóa đơn chưa phát hành thành công
*   Người nhận: Chưa xác định [?]

#### Theo dõi thay đổi
Hệ thống ghi vết các thay đổi sau trên chứng từ:
*   Ngày khóa bút toán
*   Ngày khóa sổ tất cả người dùng
*   Ngày khoá khai thuế
*   Sinh bút toán theo quy tắc lương
*   Nhóm dòng bút toán theo

## Liên kết phân hệ khác

Mức tin cậy: [Code]

### Liên kết phân hệ khác

Khi tạo Công ty, hệ thống thực hiện các hành động sau:

Liên kết với Kho hàng và Địa điểm
*   Hệ thống tạo Kho hàng nếu chưa tồn tại.
*   Hệ thống tạo Địa điểm kho cho các mục đích:
    *   Địa điểm kho chuyển tiếp.
    *   Địa điểm kho thất thoát.
    *   Địa điểm sản xuất.
    *   Địa điểm thanh lý.
*   Hệ thống tạo Dãy số cho việc thanh lý.

Liên kết với Dự án
*   Hệ thống tạo Dự án và công việc dự án nội bộ.

Liên kết với Nhân sự và Lương
*   Hệ thống tạo Nguồn lực thời gian làm việc.
*   Hệ thống tạo Loại yêu cầu phê duyệt.
*   Hệ thống tạo Đánh giá nhân viên.
*   Hệ thống tạo Quy tắc Tăng ca.
*   Hệ thống tạo Hợp đồng dựa trên quy tắc thuế cá nhân.
*   Hệ thống tạo Tạo phiếu lương cho tất cả nhân viên được chọn và Bảng lương.

Liên kết với Kế toán
*   Hệ thống tạo bút toán hoặc hóa đơn nếu chưa tồn tại.
*   Hệ thống tạo dòng bút toán để tự động cân bằng bút toán mở đầu.
*   Hệ thống cập nhật bút toán hoặc hóa đơn.
*   Hệ thống xác định Sổ nhật ký tự động.
*   Hệ thống tạo chứng từ khác cho quy tắc chuyển khoản Việt Nam.

Liên kết với Thông tin chung
*   Hệ thống tạo Liên hệ.
*   Hệ thống tạo chứng từ khác.
*   Hệ thống cập nhật Tài sản Công ty.

> **Lưu ý:** Các hành động tạo hoặc cập nhật trên được thực hiện tự động khi tạo **Công ty**. Các thông tin về tài khoản Nợ/Có hoặc số liệu cụ thể chưa xác định [?].

## Báo cáo liên quan

Mức tin cậy: [UI]

### Báo cáo liên quan

#### Xem trước Báo cáo Nội bộ
*   Đường dẫn mở báo cáo: Menu Công ty.
*   Người xem: Chưa xác định [?].
*   Tham số lọc: Chưa xác định [?].
*   Nguồn dữ liệu và điều kiện chọn dòng: Chưa xác định [?].
*   Định dạng: PDF.
*   Khổ giấy: Chưa xác định [?].
*   In nhiều bản ghi: Chưa xác định [?].
*   Ngôn ngữ in: Chưa xác định [?].
*   Lưu bản in thành tệp đính kèm: Chưa xác định [?].

#### Xem trước Báo cáo Bên ngoài
*   Đường dẫn mở báo cáo: Menu Công ty.
*   Người xem: Chưa xác định [?].
*   Tham số lọc: Chưa xác định [?].
*   Nguồn dữ liệu và điều kiện chọn dòng: Chưa xác định [?].
*   Định dạng: PDF.
*   Khổ giấy: Chưa xác định [?].
*   In nhiều bản ghi: Chưa xác định [?].
*   Ngôn ngữ in: Chưa xác định [?].
*   Lưu bản in thành tệp đính kèm: Chưa xác định [?].

#### Xem trước Bố cục Báo cáo
*   Đường dẫn mở báo cáo: Menu Công ty.
*   Người xem: Chưa xác định [?].
*   Tham số lọc: Chưa xác định [?].
*   Nguồn dữ liệu và điều kiện chọn dòng: Chưa xác định [?].
*   Định dạng: PDF.
*   Khổ giấy: Chưa xác định [?].
*   In nhiều bản ghi: Chưa xác định [?].
*   Ngôn ngữ in: Chưa xác định [?].
*   Lưu bản in thành tệp đính kèm: Chưa xác định [?].

#### Kết quả kiểm tra tính toàn vẹn Hash
*   Đường dẫn mở báo cáo: Không có.
*   Người xem: Chưa xác định [?].
*   Tham số lọc: Chưa xác định [?].
*   Nguồn dữ liệu và điều kiện chọn dòng: Chưa xác định [?].
*   Định dạng: PDF.
*   Khổ giấy: Chưa xác định [?].
*   In nhiều bản ghi: Chưa xác định [?].
*   Ngôn ngữ in: Chưa xác định [?].
*   Lưu bản in thành tệp đính kèm: Chưa xác định [?].

#### Xem trước Báo cáo Kế toán Bên ngoài chuẩn Thông tư Việt Nam
*   Đường dẫn mở báo cáo: Menu Công ty.
*   Người xem: Chưa xác định [?].
*   Tham số lọc: Chưa xác định [?].
*   Nguồn dữ liệu và điều kiện chọn dòng: Chưa xác định [?].
*   Định dạng: PDF.
*   Khổ giấy: Chưa xác định [?].
*   In nhiều bản ghi: Chưa xác định [?].
*   Ngôn ngữ in: Chưa xác định [?].
*   Lưu bản in thành tệp đính kèm: Chưa xác định [?].

#### Xem trước Báo cáo Kế toán Bên ngoài chuẩn Việt Nam
*   Đường dẫn mở báo cáo: Menu Công ty.
*   Người xem: Chưa xác định [?].
*   Tham số lọc: Chưa xác định [?].
*   Nguồn dữ liệu và điều kiện chọn dòng: Chưa xác định [?].
*   Định dạng: PDF.
*   Khổ giấy: Chưa xác định [?].
*   In nhiều bản ghi: Chưa xác định [?].
*   Ngôn ngữ in: Chưa xác định [?].
*   Lưu bản in thành tệp đính kèm: Chưa xác định [?].

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| erp manager | có | có | có | có |
| Public | có | - | - | - |
| Portal | có | - | - | - |
| user | có | - | - | - |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Người dùng nội bộ và Người dùng cổng thông tin chỉ thấy dữ liệu thuộc công ty đang chọn. Nhóm Người dùng công cộng cũng bị giới hạn bởi quy tắc tương tự. Nhóm Quản trị viên ERP không bị giới hạn bởi quy tắc lọc bản ghi.

Quyền truy cập được gộp từ quyền của mẫu dữ liệu và các nhóm quyền mà người dùng sở hữu. Quy tắc toàn cục yêu cầu thỏa mãn đồng thời tất cả điều kiện, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện.

Mẫu dữ liệu Công ty có trường Công ty nhưng không có quy tắc lọc theo công ty riêng biệt cho mẫu này. Các nút và menu được ẩn hoặc hiện dựa trên nhóm quyền của người dùng. Một số chức năng được thực thi vượt phân quyền để đảm bảo hoạt động hệ thống.

Vai trò Quản trị viên ERP có quyền Đọc, Ghi, Tạo và Xóa trên mẫu dữ liệu Công ty. Vai trò Người dùng nội bộ, Người dùng cổng thông tin và Người dùng công cộng chỉ có quyền Đọc.

> **Lưu ý:** Các chức năng như tạo, sửa, xóa và các hàm tính toán liên quan đến địa chỉ hoặc danh sách chi nhánh được thực thi vượt phân quyền.

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Chi nhánh | Danh sách dòng con của chứng từ | Công ty |
| Tất cả phần tử con | Danh sách dòng con của chứng từ | Công ty |
| Ngân hàng | Danh sách dòng con của chứng từ | - |
| Giờ làm việc | Danh sách dòng con của chứng từ | Nguồn lực thời gian làm việc |
| Ghi chú đánh giá | Danh sách dòng con của chứng từ | Ghi chú đánh giá |
| Sổ nhật kí ngân hàng | Danh sách dòng con của chứng từ | Sổ nhật ký |
| Vị trí tài chính | Danh sách dòng con của chứng từ | Vị trí tài chính |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-HC-033 | Hệ thống thực hiện kiểm tra và sửa lỗi chuỗi số tự động của PostgreSQL khi phát hiện chuỗi số không tồn tại trong cơ sở dữ liệu. | Việc bỏ qua phân quyền và record rule trong truy vấn SQL trực tiếp là cần thiết để hệ thống tự động sửa lỗi cấu trúc dữ liệu cơ sở dữ liệu. | Cao | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/res_company.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là cấu trúc hệ thống. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/hanh_chinh/res_company.md](../../_tech/hanh_chinh/res_company.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
