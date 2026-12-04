# compute.cost.price

Lĩnh vực: Kho · Dùng khi: Khi cần tính toán lại giá thành sản phẩm dựa trên dữ liệu tồn kho và chi phí.
Ai dùng: Nhân viên quản lý kho hoặc kế toán kho.

Bản nháp do Ollama (xb-docs) sinh ngày 2026-11-23 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

Thẻ tra cứu nhanh
* Là công cụ tính toán và cập nhật giá thành sản phẩm dựa trên dữ liệu hiện có trong giai đoạn được chọn
* Người dùng thực hiện tính toán thông qua nút Tính toán (Compute)
* Chứng từ không cho phép chỉnh sửa hoặc xóa sau khi xác nhận
* Các thông tin chính gồm Công ty, Đơn vị tiền tệ, Chu kỳ, Danh mục, Danh sách sản phẩm, Kho, Địa điểm loại trừ, Chế độ, Từ ngày và Đến ngày
* Nút chính là Tính toán (Compute) để hệ thống thực hiện việc tính toán giá thành
* Chặn chính: Cần BA xác nhận (Hiện tại dữ liệu JSON không cung cấp bất kỳ thông tin nào về các ràng buộc, thông báo lỗi hoặc quy tắc nghiệp vụ cho trường Giá tính toán (Compute Cost Price))
* Sang phân hệ khác: Cập nhật bút toán giá vốn, xử lý chênh lệch giá, xác nhận bút toán xuất kho, xử lý chi phí gộp (Kế toán); cập nhật lịch sử giá trung bình, cập nhật lớp giá trị và tính toán đa kho (Kho)
* Cần BA xác nhận: Hệ thống lấy dữ liệu từ đâu để tính toán giá vốn khi người dùng bấm nút Tính toán (Compute)?; Sau khi nhấn nút Tính toán (Compute), hệ thống sẽ hiển thị kết quả ở đâu và có cập nhật vào trường nào không?; Hệ thống tính toán cho toàn bộ kho dựa trên tiêu chí nào?; Các bút toán được tính toán sẽ được cập nhật vào các trường nào trong hệ thống?; Hệ thống có cho phép hủy bỏ thao tác sau khi bấm xác nhận không?; Trường Period, Category, Product Ids, Company, Currency Id, Warehouse, Excluded Location, Mode, Date From và Date To có thể chỉnh sửa ở trạng thái nào?; Chứng từ có thể hủy được ở trạng thái nào?; Các dòng chi tiết có được phép thêm hoặc xóa sau khi xác nhận không?; Hệ thống tự động tính toán giá vốn dựa trên dữ liệu nào và khi nào hành động này được kích hoạt?; Hệ thống có tự động tạo bút toán cho các sản phẩm có phương pháp tính giá là Bình quân gia quyền (Average) và không phải thời gian thực (Real-time) khi phát sinh giá vốn trong giai đoạn không?

## Hỏi đáp nhanh

### Hỏi đáp nhanh

Hỏi: Khi nào chứng từ chuyển sang trạng thái đã xác nhận?
Đáp: Chưa đủ dữ kiện, xem Cần BA xác nhận.

Hỏi: Bấm nút Tính toán (Compute) thì điều gì xảy ra?
Đáp: Hệ thống kiểm tra danh sách kho. Nếu không chọn kho nào, hệ thống tính toán cho toàn bộ kho. Nếu có chọn kho, hệ thống tính toán cho từng kho được chọn và điều hướng người dùng đến giao diện chi tiết các dòng bút toán vừa tính toán. xem mục Nút bấm và hành động

Hỏi: Vì sao không thể hoàn tác sau khi bấm nút Tính toán (Compute)?
Đáp: Hệ thống không hỗ trợ hoàn tác cho hành động này. xem mục Nút bấm và hành động

Hỏi: Hệ thống lấy dữ liệu từ đâu để tính toán giá vốn khi người dùng bấm nút Tính toán (Compute)?
Đáp: Chưa đủ dữ kiện, xem Cần BA xác nhận.

Hỏi: Sau khi nhấn nút Tính toán (Compute), hệ thống sẽ hiển thị kết quả ở đâu và có cập nhật vào trường nào không?
Đáp: Hệ thống hiển thị danh sách các dòng bút toán thuộc các bút toán vừa được cập nhật. Các bút toán được tính toán sẽ được cập nhật vào các trường nào trong hệ thống? Chưa đủ dữ kiện, xem Cần BA xác nhận.

Hỏi: Hệ thống tính toán cho toàn bộ kho dựa trên tiêu chí nào?
Đáp: Chưa đủ dữ kiện, xem Cần BA xác nhận.

Hỏi: Hệ thống có cho phép hủy bỏ thao tác sau khi bấm xác nhận không?
Đáp: Chứng từ không cho phép chỉnh sửa hoặc xóa sau khi xác nhận. xem mục Chứng từ sau khi xác nhận

Hỏi: Chứng từ có thể hủy được ở trạng thái nào?
Đáp: Chưa đủ dữ kiện, xem Cần BA xác nhận.

Hỏi: Các dòng chi tiết có được phép thêm hoặc xóa sau khi xác nhận không?
Đáp: Chưa đủ dữ kiện, xem Cần BA xác nhận.

Hỏi: Hệ thống tự động tính toán giá vốn dựa trên dữ liệu nào và khi nào hành động này được kích hoạt?
Đáp: Chưa đủ dữ kiện, xem Cần BA xác nhận.

Hỏi: Chứng từ có ghi sổ sang kế toán, kho hay lương không?
Đáp: Hệ thống tự động cập nhật các bút toán liên quan đến giá vốn và chênh lệch giá cho kế toán. Hệ thống cập nhật dữ liệu lịch sử và giá trị tồn kho cho kho. xem mục Liên kết với phân hệ khác

## Tóm tắt

Chứng từ dùng để tính toán và cập nhật giá thành sản phẩm trong một khoảng thời gian cụ thể. Người dùng chọn loại sản phẩm hoặc danh mục sản phẩm cần tính toán và chọn kho liên quan. Hệ thống sẽ tính toán lại giá trị tồn kho và cập nhật vào dữ liệu sản phẩm. Chứng từ này giúp đảm bảo giá trị tồn kho luôn chính xác với thực tế biến động của chi phí.

## Vị trí trên menu và quyền

Chứng từ nằm trong menu Invoicing (Hóa đơn) > Accounting (Kế toán) > COGS Computation (Tính toán giá vốn) > Product Costing (Tính giá sản phẩm).

Không có nhóm quyền nào được quy định để xem, sửa, tạo hoặc xóa chứng từ này.

Không có quy tắc bảo mật dữ liệu (Record Rule).

## Quy trình

Quy trình tính toán giá vốn

Tính toán giá vốn (Compute)

Người dùng thực hiện tính toán giá vốn thông qua nút Tính toán (Compute).

Khi bấm nút Tính toán (Compute), hệ thống thực hiện các bước sau:
Nếu không chọn kho hàng nào, hệ thống sẽ tính toán và cập nhật cho tất cả các bút toán.
Nếu có chọn kho hàng, hệ thống sẽ tính toán và cập nhật cho từng kho hàng được chọn.
Sau khi hoàn tất tính toán, hệ thống hiển thị danh sách các dòng bút toán thuộc các bút toán vừa được cập nhật.

Hỏi BA: Hệ thống lấy dữ liệu từ đâu để tính toán giá vốn khi người dùng bấm nút Tính toán (Compute)?

## Hướng dẫn thao tác

Để thực hiện tính toán giá thành sản phẩm, người dùng thực hiện các bước sau:

1. Chọn Công ty (Company) và loại tiền tệ (Currency Id) từ danh sách có sẵn.
2. Chọn Kỳ (Period) là hàng tháng (Monthly) hoặc hàng quý (Quarterly).
3. Chọn Danh mục (Category) và Danh sách sản phẩm (Product Ids) cần tính toán.
4. Chọn Kho (Warehouse) và các Vị trí loại trừ (Excluded Location) nếu cần thiết.
5. Chọn Chế độ (Mode) tính toán là Tất cả sản phẩm (All Products), Sản phẩm cụ thể (Specific Products) hoặc Danh mục cụ thể (Specific Categories).
6. Chọn Ngày bắt đầu (Date From) và Ngày kết thúc (Date To) cho kỳ tính toán.
7. Nhấn nút Tính toán (Compute) để hệ thống thực hiện việc tính toán giá thành.

Hỏi BA: Sau khi nhấn nút Tính toán (Compute), hệ thống sẽ hiển thị kết quả ở đâu và có cập nhật vào trường nào không?

## Nút bấm và hành động

### Nút bấm và hành động

| Nút | Khi nào hiện | Bấm thì xảy ra gì | Hoàn tác |
| :--- | :--- | :--- | :--- |
| Tính toán (Compute) | Luôn hiển thị | Hệ thống kiểm tra danh sách kho. Nếu không chọn kho nào, hệ thống tính toán cho toàn bộ kho. Nếu có chọn kho, hệ thống tính toán cho từng kho được chọn. Sau đó, hệ thống điều hướng người dùng đến giao diện chi tiết các dòng bút toán thuộc danh sách vừa tính toán. | Không |

Hỏi BA: Hệ thống tính toán cho toàn bộ kho dựa trên tiêu chí nào?
Hỏi BA: Các bút toán được tính toán sẽ được cập nhật vào các trường nào trong hệ thống?

## Wizard (hộp thoại)

Người dùng mở hộp thoại tính toán giá thành sản phẩm từ menu chức năng. Trước khi mở, hệ thống không yêu cầu chọn bản ghi nào trước.

Trong hộp thoại, người dùng nhập các thông tin sau:
- Period (Chu kỳ): mặc định là chu kỳ của công ty hiện tại. Các lựa chọn gồm Monthly (Hàng tháng) và Quarterly (Hàng quý).
- Category (Danh mục): chọn danh mục sản phẩm.
- Product Ids (Danh sách sản phẩm): chọn các sản phẩm cần tính toán.
- Company (Công ty): mặc định là công ty hiện tại.
- Currency Id (Đơn vị tiền tệ): tự động lấy theo công ty hiện tại và chỉ cho phép xem.
- Warehouse (Kho): chọn các kho cần tính toán.
- Excluded Location (Địa điểm loại trừ): các địa điểm này sẽ không được bao gồm trong tính toán giá thành, chỉ có tác dụng ở lớp định giá tồn kho.
- Mode (Chế độ): bắt buộc nhập, mặc định là All Products (Tất cả sản phẩm). Các lựa chọn gồm All Products (Tất cả sản phẩm), Specific Products (Sản phẩm cụ thể) và Specific Categories (Danh mục cụ thể).
- Date From (Từ ngày): bắt buộc nhập.
- Date To (Đến ngày): bắt buộc nhập.

Khi bấm xác nhận, hệ thống thực hiện tính toán và cập nhật dữ liệu. Sau đó, hệ thống hiển thị danh sách các dòng bút toán có giá trị thay đổi dựa trên kết quả tính toán.

Hỏi BA: Hệ thống có cho phép hủy bỏ thao tác sau khi bấm xác nhận không?

## Công thức và logic tính toán

không có

## Các ràng buộc

Cần BA xác nhận: Hiện tại dữ liệu JSON không cung cấp bất kỳ thông tin nào về các ràng buộc, thông báo lỗi hoặc quy tắc nghiệp vụ cho trường Giá tính toán (Compute Cost Price). Bạn có thể cung cấp thêm thông tin về các điều kiện kiểm tra hoặc thông báo lỗi cụ thể không?

## Sửa được khi nào (theo trạng thái)

Hỏi BA: Trường Period, Category, Product Ids, Company, Warehouse, Excluded Location, Mode, Date From và Date To có thể chỉnh sửa ở trạng thái nào?

| Trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Period | Cần BA xác nhận | Cần BA xác nhận |
| Category | Cần BA xác nhận | Cần BA xác nhận |
| Product Ids | Cần BA xác nhận | Cần BA xác nhận |
| Company | Cần BA xác nhận | Cần BA xác nhận |
| Currency Id | Cần BA xác nhận | Cần BA xác nhận |
| Warehouse | Cần BA xác nhận | Cần BA xác nhận |
| Excluded Location | Cần BA xác nhận | Cần BA xác nhận |
| Mode | Cần BA xác nhận | Cần BA xác nhận |
| Date From | Cần BA xác nhận | Cần BA xác nhận |
| Date To | Cần BA xác nhận | Cần BA xác nhận |

Suy ra từ code, chưa đối chiếu trên giao diện thật.

## Chứng từ sau khi xác nhận

Sau khi xác nhận, chứng từ không cho phép chỉnh sửa hoặc xóa.

Hỏi BA: Chứng từ có thể hủy được ở trạng thái nào?
Hỏi BA: Các dòng chi tiết có được phép thêm hoặc xóa sau khi xác nhận không?

Nút bấm:
Tính toán
Tính toán lại giá trị dựa trên dữ liệu hiện tại.

Tham chiếu kỹ thuật
- action_compute_all_and_update (file:dòng)

## Tự động chạy và thông báo

Hệ thống tự động tính toán giá vốn cho chứng từ.

Hành động tự động:
Hệ thống thực hiện tính toán giá vốn dựa trên dữ liệu hiện có.

Điều kiện kích hoạt:
không có

Bản ghi bị tác động:
không có

Người nhận:
không có

Hỏi BA: Hệ thống tự động tính toán giá vốn dựa trên dữ liệu nào và khi nào hành động này được kích hoạt?

## Liên kết với phân hệ khác

Hệ thống thực hiện cập nhật giá vốn và đồng bộ dữ liệu sang các phân hệ liên quan như sau:

### Kế toán
Hệ thống tự động cập nhật các bút toán liên quan đến giá vốn và chênh lệch giá:
*   Cập nhật bút toán giá vốn: Khi thực hiện tính toán, hệ thống kiểm tra các bút toán có liên quan đến sản phẩm trong giai đoạn được chọn. Nếu phát hiện bút toán đang ở trạng thái Đã xác nhận (Posted), hệ thống sẽ tự động hủy bút toán đó và ghi đè dữ liệu mới dựa trên giá trị tính toán được.
*   Xử lý chênh lệch giá: Hệ thống kiểm tra các bút toán chênh lệch giá chưa được phân bổ. Nếu phát hiện, hệ thống sẽ hiển thị cảnh báo và yêu cầu người dùng thực hiện phân bổ trước khi tiếp tục.
*   Xác nhận bút toán xuất kho: Hệ thống thực hiện kiểm tra và tạo bút toán cho các lớp giá trị (valuation layers) phát sinh từ hoạt động xuất kho trong giai đoạn được chọn.
*   Xử lý chi phí gộp: Hệ thống tự động kiểm tra và thực hiện hành động xác nhận cho các lớp giá trị có liên quan đến chi phí gộp (Landed Cost) nếu chưa có bút toán đi kèm.

### Kho
Hệ thống cập nhật dữ liệu lịch sử và giá trị tồn kho:
*   Cập nhật lịch sử giá trung bình: Hệ thống kiểm tra sự tồn tại của bản ghi lịch sử trong giai đoạn. Nếu đã tồn tại, hệ thống cập nhật giá trị đơn vị và tổng giá trị. Nếu chưa có, hệ thống tạo mới bản ghi lịch sử với ngày, sản phẩm, số lượng và giá trị mới.
*   Cập nhật lớp giá trị: Hệ thống cập nhật giá trị cho các lớp giá trị hiện tại. Trong trường hợp số lượng tồn kho bằng 0 nhưng giá trị vẫn khác 0, hệ thống sẽ tìm lớp giá trị cuối cùng và thực hiện điều chỉnh bút toán giá trị để đảm bảo tính chính xác.
*   Tính toán đa kho: Hệ thống hỗ trợ tính toán và cập nhật giá vốn cho nhiều kho cùng lúc nếu người dùng chọn nhiều kho trong danh sách chọn.

Cần BA xác nhận: Hệ thống có tự động tạo bút toán cho các sản phẩm có phương pháp tính giá là Bình quân gia quyền (Average) và không phải thời gian thực (Real-time) khi phát sinh giá vốn trong giai đoạn không?

## Báo cáo liên quan

không có

## Các trường theo nhóm trên màn hình

Nhãn tiếng Việt lấy từ bản dịch của module; cột có hai nhãn giống nhau là trường chưa có bản dịch.

| Nhãn tiếng Anh | Nhãn tiếng Việt | Dùng để làm gì | Ai nhập / tự tính | Bắt buộc khi nào | Giá trị cho phép |
|---|---|---|---|---|---|
| Period | Period | Chọn giai đoạn thời gian. | Người dùng nhập | - | monthly = Monthly; quarterly = Quarterly |
| Category | Category | Chọn danh mục sản phẩm. | Người dùng nhập | - | - |
| Product Ids | Product Ids | Chọn danh sách sản phẩm. | Người dùng nhập | - | - |
| Company | Company | Chọn công ty quản lý. | Người dùng nhập | - | - |
| Currency Id | Currency Id | Chọn đơn vị tiền tệ. | Tự lấy (chỉ đọc) | - | - |
| Warehouse | Warehouse | Chọn kho hàng. | Người dùng nhập | - | - |
| Excluded Location | Excluded Location | Loại trừ vị trí không tính vào giá vốn. | Người dùng nhập | - | - |
| Mode | Mode | Chọn chế độ hoạt động. | Người dùng nhập | Luôn bắt buộc | all = All Products; products = Specific Products; categories = Specific Categories |
| Date From | Date From | - | Người dùng nhập | Luôn bắt buộc | - |
| Date To | Date To | Chọn ngày kết thúc. | Người dùng nhập | Luôn bắt buộc | - |

## Nút bấm (danh sách)

| Nhãn nút | Điều kiện ẩn (invisible) |
|---|---|
| Compute | luôn hiện |

## Cần BA xác nhận

Cần BA xác nhận
* Hệ thống lấy dữ liệu từ đâu để tính toán giá vốn khi người dùng bấm nút Tính toán (Compute)?
* Sau khi nhấn nút Tính toán (Compute), hệ thống sẽ hiển thị kết quả ở đâu và có cập nhật vào trường nào không?
* Hệ thống tính toán cho toàn bộ kho dựa trên tiêu chí nào?
* Các bút toán được tính toán sẽ được cập nhật vào các trường nào trong hệ thống?
* Hệ thống có cho phép hủy bỏ thao tác sau khi bấm xác nhận không?
* Các trường Period, Category, Product Ids, Company, Warehouse, Excluded Location, Mode, Date From và Date To có thể chỉnh sửa ở trạng thái nào?
* Chứng từ có thể hủy được ở trạng thái nào?
* Các dòng chi tiết có được phép thêm hoặc xóa sau khi xác nhận không?
* Hệ thống tự động tính toán giá vốn dựa trên dữ liệu nào và khi nào hành động này được kích hoạt?
* Hệ thống có tự động tạo bút toán cho các sản phẩm có phương pháp tính giá là Bình quân gia quyền (Average) và không phải thời gian thực (Real-time) khi phát sinh giá vốn trong giai đoạn không?
* Cung cấp thêm thông tin về các điều kiện kiểm tra hoặc thông báo lỗi cụ thể cho trường Giá tính toán (Compute Cost Price).

## Tham chiếu kỹ thuật

Dành cho BA và dev đối chiếu. Tên kỹ thuật chỉ xuất hiện ở phần này.

Model: `compute.cost.price` (wizard)
Kế thừa: `stock.average.cost.price`

### Danh sách trường

| Nhãn | Tên kỹ thuật | Kiểu | Bắt buộc | Chỉ đọc | Nguồn | Giá trị chọn / model liên quan |
|---|---|---|---|---|---|---|
| Period | `period` | Selection |  |  | `wizard/compute_cost_price_wizard.py:32` | `monthly`; `quarterly` |
| Category | `category_ids` | Many2many |  |  | `wizard/compute_cost_price_wizard.py:33` | product.category |
| Product Ids | `product_ids` | Many2many |  |  | `wizard/compute_cost_price_wizard.py:10` | product.product |
| Company | `company_id` | Many2one |  |  | `wizard/compute_cost_price_wizard.py:36` | res.company |
| Currency Id | `currency_id` | Many2one |  | Có | `wizard/compute_cost_price_wizard.py:37` | res.currency |
| Warehouse | `warehouse_ids` | Many2many |  |  | `wizard/compute_cost_price_wizard.py:38` | stock.warehouse |
| Excluded Location | `excluded_location_ids` | Many2many |  |  | `wizard/compute_cost_price_wizard.py:39` | stock.location |
| Mode | `mode` | Selection | Có |  | `wizard/compute_cost_price_wizard.py:41` | `all`; `products`; `categories` |
| Date From | `date_from` | Date | Có |  | `wizard/compute_cost_price_wizard.py:42` |  |
| Date To | `date_to` | Date | Có |  | `wizard/compute_cost_price_wizard.py:43` |  |

### Hàm nghiệp vụ

| Hàm | Decorator | Nguồn |
|---|---|---|
| `default_get` | api.model | `wizard/compute_cost_price_wizard.py:19` |
| `onchange_company_id` | api.onchange('company_id') | `wizard/compute_cost_price_wizard.py:46` |
| `onchange_date_from` | api.onchange('date_from') | `wizard/compute_cost_price_wizard.py:54` |
| `onchange_date_to` | api.onchange('date_to') | `wizard/compute_cost_price_wizard.py:63` |
| `action_compute_all_and_update` |  | `wizard/compute_cost_price_wizard.py:328` |

### Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) |
|---|---|
| (không có dòng quyền riêng) | - |
