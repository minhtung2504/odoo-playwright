# Chi tiết yêu cầu mua hàng

Lĩnh vực: - · Dùng khi: -
Ai dùng: -

Bản nháp do Ollama (xb-docs) sinh ngày 2026-11-23 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- Là chi tiết của yêu cầu mua hàng dùng để chọn sản phẩm và xác định số lượng cần mua
- Người dùng nội bộ có quyền xem, sửa, tạo và xóa các dòng trong Chi tiết yêu cầu mua hàng
- Vòng đời từ Dự thảo đến Đã xác nhận
- Tổng tiền (Total), Số lượng đã đặt (Ordered Quantity), Số lượng còn lại cần đặt (Order Remaining Quantity)
- Thêm từ danh mục
- Bắt buộc chọn ít nhất một trong các trường: Loại hiển thị (Display Type), Đơn vị tính (UOM) hoặc Loại yêu cầu (Requisition Type)
- Cần BA xác nhận
- Cần BA xác nhận (4 điểm còn mở)

## Hỏi đáp nhanh

Hỏi: Nút Thêm từ danh mục hiển thị trong điều kiện nào và hành động cụ thể của nó là gì?
Đáp: Hiện khi người dùng chọn sản phẩm từ danh mục. Hệ thống xác định yêu cầu mua hàng hiện tại và thực hiện hành động thêm từ danh mục. xem mục Nút bấm và hành động

Hỏi: Tổng tiền (Total) được tính thế nào?
Đáp: Tổng tiền được tính bằng cách nhân đơn giá với số lượng. xem mục Công thức và logic tính toán

Hỏi: Số lượng đã đặt (Ordered Quantity) được tính thế nào?
Đáp: Được tính bằng tổng số lượng của các dòng trong đơn mua hàng liên quan đến dòng này, với điều kiện đơn mua hàng không ở trạng thái hủy và có đơn vị tính sản phẩm. xem mục Công thức và logic tính toán

Hỏi: Số lượng còn lại cần đặt (Order Remaining Quantity) được tính thế nào?
Đáp: Được tính bằng cách lấy số lượng yêu cầu trừ đi số lượng đã đặt. xem mục Công thức và logic tính toán

Hỏi: Trạng thái quá hạn (Requisition Overdue) được xác định như thế nào?
Đáp: Trạng thái quá hạn được xác định dựa trên ngày kết thúc của yêu cầu và sự tồn tại của đơn mua hàng hoặc chuyển động kho. xem mục Công thức và logic tính toán

Hỏi: Sau khi xác nhận có sửa được các trường thông tin không?
Đáp: Người dùng có thể chỉnh sửa các trường thông tin tùy thuộc vào trạng thái của Chi tiết yêu cầu mua hàng. Các trường thuộc loại hiển thị hoặc các trường bắt buộc như Description (Mô tả) và Quantity (Số lượng) phải có dữ liệu trước khi lưu. xem mục Sửa được khi nào (theo trạng thái)

Hỏi: Sau khi xác nhận, người dùng còn được phép sửa, xóa hoặc hủy chứng từ này không?
Đáp: Chưa đủ dữ kiện, xem Cần BA xác nhận

Hỏi: Các dòng chi tiết có thể thêm hoặc xóa sau khi xác nhận không?
Đáp: Chưa đủ dữ kiện, xem Cần BA xác nhận

Hỏi: Chứng từ có thể xóa được ở trạng thái nào?
Đáp: Chưa đủ dữ kiện, xem Cần BA xác nhận

Hỏi: Có yêu cầu gửi email thông báo hoặc thực hiện hành động tự động nào khi tạo hoặc cập nhật Chi tiết yêu cầu mua hàng không?
Đáp: Hệ thống không có thiết lập tự động chạy hoặc thông báo cho Chi tiết yêu cầu mua hàng. xem mục Tự động chạy và thông báo

Hỏi: Khi tạo Chi tiết yêu cầu mua hàng, hệ thống có tự động tạo phiếu nhập kho hay bút toán kế toán nào không?
Đáp: Chưa đủ dữ kiện, xem Cần BA xác nhận

## Tóm tắt

-

## Vị trí trên menu và quyền

không có

Người dùng thuộc nhóm Người dùng nội bộ có quyền xem, sửa, tạo và xóa các dòng trong Chi tiết yêu cầu mua hàng.

Hệ thống áp dụng các quy tắc bảo mật sau:
- Dữ liệu hiển thị dựa trên công ty hiện tại của người dùng.
- Nhân viên chỉ có quyền xem các dòng yêu cầu mua hàng mà họ là người phụ trách.
- Các nhóm quyền bao gồm Người dùng yêu cầu mua hàng, Người dùng mua hàng và Người dùng yêu cầu mua hàng theo phòng ban có quyền truy cập toàn bộ dữ liệu dòng yêu cầu mua hàng.

Hỏi BA: Quy tắc bảo mật cho nhân viên chỉ cho phép xem dòng yêu cầu mua hàng của chính họ có bị xung đột với quyền truy cập toàn bộ của các nhóm chức năng khác không?

## Quy trình

Người dùng thực hiện yêu cầu mua hàng bằng cách chọn sản phẩm từ danh mục.

Khi chọn sản phẩm từ danh mục, hệ thống xác định yêu cầu mua hàng hiện tại dựa trên ngữ cảnh hoặc từ bản ghi đang mở. Nếu hệ thống không thể xác định được yêu cầu mua hàng, thông báo lỗi sẽ hiển thị.

Hỏi BA: Quy trình các bước thực hiện yêu cầu mua hàng từ danh mục cụ thể là gì?

## Hướng dẫn thao tác

Để tạo mới một Chi tiết yêu cầu mua hàng, thực hiện các bước sau:

1. Chọn Sản phẩm cần yêu cầu và nhập Description để mô tả chi tiết nội dung.
2. Nhập Quantity để xác định số lượng cần mua và chọn Unit of Measure cho đơn vị tính.
3. Chọn Yêu cầu mua hàng hành động để xác định loại hành động cần thực hiện, ví dụ chọn Purchase Order để tạo đơn mua hàng.
4. Chọn Job Cost Center và Job Cost Line để phân bổ chi phí cho công trình hoặc dự án.
5. Điền các thông tin bổ sung như Vendors để chọn nhà cung cấp, Kế hoạch vật tư và các thông tin khác nếu cần thiết.
6. Kiểm tra các trường tự động tính toán như Đơn giá, Total, Cumulative Qty và các thông tin liên quan đến hợp đồng khung như Số lượng còn lại hợp đồng khung.

Hỏi BA: Hệ thống có nút bấm nào để xác nhận hoặc chuyển trạng thái cho Chi tiết yêu cầu mua hàng không?

Hỏi BA: Quy trình cấp số cho Chi tiết yêu cầu mua hàng được thực hiện như thế nào?

## Nút bấm và hành động

| Nút | Khi nào hiện | Bấm thì xảy ra gì | Hoàn tác |
| :--- | :--- | :--- | :--- |
| Thêm từ danh mục | Hiện khi người dùng chọn sản phẩm từ danh mục | Hệ thống xác định yêu cầu mua hàng hiện tại và thực hiện hành động thêm từ danh mục. | Cần BA xác nhận |

Hỏi BA: Nút Thêm từ danh mục hiển thị trong điều kiện nào và hành động cụ thể của nó là gì?

## Wizard (hộp thoại)

Không có wizard gắn với chứng từ này.

## Công thức và logic tính toán

Total
Tổng tiền được tính bằng cách nhân đơn giá với số lượng.
Công thức: Total = Đơn giá * Số lượng
Ví dụ minh họa (số liệu giả định): Đơn giá là 100.000, Số lượng là 5, Tổng là 500.000.

Ordered Quantity
Số lượng đã đặt được tính bằng tổng số lượng của các dòng trong đơn mua hàng liên quan đến dòng này, với điều kiện đơn mua hàng không ở trạng thái hủy và có đơn vị tính sản phẩm.
Công thức: Ordered Quantity = Tổng (Số lượng sản phẩm của các đơn mua hàng hợp lệ)
Ví dụ minh họa (số liệu giả định): Có 2 đơn mua hàng với số lượng lần lượt là 10 và 20, Ordered Quantity là 30.

Order Remaining Quantity
Số lượng còn lại cần đặt được tính bằng cách lấy số lượng yêu cầu trừ đi số lượng đã đặt.
Công thức: Order Remaining Quantity = Số lượng - Ordered Quantity
Ví dụ minh họa (số liệu giả định): Số lượng yêu cầu là 50, Ordered Quantity là 30, Order Remaining Quantity là 20.

Already Purchase Requested
Trạng thái này được xác định dựa trên số lượng còn lại cần đặt. Nếu Order Remaining Quantity lớn hơn 0 thì trạng thái là Sai, ngược lại là Đúng.
Ví dụ minh họa (số liệu giả định): Order Remaining Quantity là 0, Already Purchase Requested là Đúng.

Already Stock Requested
Trạng thái này được xác định dựa trên sự tồn tại của các chuyển động kho liên quan đến dòng yêu cầu. Nếu có chuyển động kho, trạng thái là Đúng, ngược lại là Sai.
Ví dụ minh họa (số liệu giả định): Có 1 chuyển động kho liên quan, Already Stock Requested là Đúng.

Purchase Order has state not draft
Trạng thái này được xác định dựa trên trạng thái của các đơn mua hàng liên quan. Nếu có bất kỳ đơn mua hàng nào không ở trạng thái Dự thảo thì trạng thái là Đúng.
Ví dụ minh họa (số liệu giả định): Có 1 đơn mua hàng ở trạng thái Đã xác nhận, Purchase Order has state not draft là Đúng.

Requisition Overdue
Trạng thái quá hạn được xác định dựa trên ngày kết thúc của yêu cầu và sự tồn tại của đơn mua hàng hoặc chuyển động kho.
- Nếu không có đơn mua hàng và không có chuyển động kho, đồng thời ngày kết thúc nhỏ hơn ngày hiện tại: Trạng thái là Quá hạn.
- Nếu không có đơn mua hàng và không có chuyển động kho, đồng thời ngày kết thúc bằng ngày hiện tại: Trạng thái là Sắp quá hạn.
- Các trường hợp khác: Trạng thái là Không.
Ví dụ minh họa (số liệu giả định): Ngày kết thúc là 01/01/2024, ngày hiện tại là 02/01/2024, không có đơn mua hàng nào, Requisition Overdue là Quá hạn.

Product Category
Danh mục sản phẩm được tự động lấy từ sản phẩm được chọn.
Ví dụ minh họa (số liệu giả định): Chọn sản phẩm thuộc danh mục Nguyên liệu, Product Category sẽ là Nguyên liệu.

Internal Reference
Mã nội bộ được lấy từ mã nội bộ của sản phẩm.
Ví dụ minh họa (số liệu giả định): Sản phẩm có mã nội bộ là NV-001, Internal Reference sẽ là NV-001.

Thuộc hợp đồng khung?
Trường này hiện tại không có logic tính toán.
Hỏi BA: Cần xác định logic để xác định dòng này có thuộc hợp đồng khung hay không.

Số lượng trong hợp đồng khung
Trường này hiện tại không có logic tính toán.
Hỏi BA: Cần xác định cách lấy số lượng từ hợp đồng khung cho dòng này.

Số lượng đã đặt trong hợp đồng khung
Trường này hiện tại không có logic tính toán.
Hỏi BA: Cần xác định cách lấy số lượng đã đặt từ hợp đồng khung cho dòng này.

Lũy kế trong hợp đồng khung
Trường này hiện tại không có logic tính toán.
Hỏi BA: Cần xác định cách tính lũy kế từ hợp đồng khung cho dòng này.

Số lượng còn lại hợp đồng khung
Trường này hiện tại không có logic tính toán.
Hỏi BA: Cần xác định cách tính số lượng còn lại từ hợp đồng khung cho dòng này.

Ratio (Barem)
Tỷ lệ hiển thị dựa trên đơn vị đo lường phụ của thương hiệu.
Ví dụ minh họa (số liệu giả định): Nếu có thông tin chuyển đổi cho thương hiệu, hệ thống sẽ hiển thị chuỗi tỷ lệ kèm tên đơn vị.

Ratio (Manufacturer)
Tỷ lệ hiển thị dựa trên đơn vị đo lường phụ của nhà sản xuất.
Ví dụ minh họa (số liệu giả định): Nếu có thông tin chuyển đổi cho nhà sản xuất, hệ thống sẽ hiển thị chuỗi tỷ lệ kèm tên đơn vị.

Secondary UOM
Đơn vị đo lường phụ được xác định dựa trên việc chọn sử dụng đơn vị phụ. Nếu chọn sử dụng, hệ thống lấy đơn vị phụ của sản phẩm.
Ví dụ minh họa (số liệu giả định): Chọn sử dụng đơn vị phụ, Secondary UOM sẽ là đơn vị phụ của sản phẩm.

Secondary Qty
Số lượng phụ được tính toán dựa trên đơn vị đo lường phụ.
- Nếu chọn sử dụng đơn vị phụ và có đơn vị phụ:
    - Nếu có thương hiệu: Tính toán dựa trên tỷ lệ thương hiệu.
    - Nếu không có thương hàng: Nếu cùng loại đơn vị thì tính toán trực tiếp, nếu khác loại thì tính toán qua hệ số sản phẩm.
Ví dụ minh họa (số liệu giả định): Số lượng là 10, đơn vị là Cái, đơn vị phụ là Mét, hệ số chuyển đổi là 0.5, Secondary Qty sẽ là 5.

Barem Diff Qty
Số lượng chênh lệch Barem được tính khi có cả thương hiệu và nhà sản xuất khác nhau.
Công thức: Barem Diff Qty = Số lượng Barem - Số lượng Nhà sản xuất
Ví dụ minh họa (số liệu giả định): Số lượng Barem là 10, Số lượng Nhà sản xuất là 8, Barem Diff Qty là 2.

Highlight Color
Màu sắc làm nổi bật được tính toán dựa trên chính sách kiểm soát và chi phí.
- Nếu chính sách kiểm soát là Số lượng:
    - Nếu chi phí thực tế lớn hơn chi phí kế hoạch: Màu sắc là Đỏ.
    - Nếu chi phí kế hoạch lớn hơn 0 và tỷ lệ (Chi phí thực tế / Chi phí kế hoạch) lớn hơn hoặc bằng tỷ lệ cho phép: Màu sắc là Cam.
- Các trường hợp khác: Màu sắc là Không.
Ví dụ minh họa (số liệu giả định): Chi phí kế hoạch là 100, Chi phí thực tế là 120, Màu sắc là Đỏ.

Analytic Distribution
Phân bổ phân tích được lấy từ các dòng chi phí công việc liên quan.
Ví dụ minh họa (số liệu giả định): Nếu dòng có liên kết với chi phí công việc, hệ thống lấy tỷ lệ phân bổ từ cấu hình của chi phí công việc đó.

## Các ràng buộc

| Khi làm | Hệ thống báo | Cách xử lý |
| :--- | :--- | :--- |
| Nhập dòng hàng mà không chọn loại hiển thị, không chọn đơn vị tính và không chọn loại yêu cầu | "Missing required fields on a requisition line." | Chọn ít nhất một trong các trường: Loại hiển thị (Display Type), Đơn vị tính (UOM) hoặc Loại yêu cầu (Requisition Type). |
| Nhập dòng hàng không thuộc loại hiển thị (Section) mà không chọn sản phẩm và không thỏa mãn điều kiện sản phẩm tùy chọn | "Product is required on requisition line [Mô tả dòng]." | Chọn sản phẩm cho dòng hàng này hoặc thiết lập dòng hàng là loại sản phẩm tùy chọn. |
| Chọn đơn vị tính có loại không khớp với loại của đơn vị tính mặc định trên sản phẩm | "The UOM category must be the same as the product UOM category." | Chọn đơn vị tính thuộc cùng loại với đơn vị tính của sản phẩm. |

Hỏi BA: Trường sản phẩm tùy chọn (Product Optional) được xác định dựa trên điều kiện nào trong hàm _is_product_optional()?

## Sửa được khi nào (theo trạng thái)

Người dùng có thể chỉnh sửa các trường thông tin tùy thuộc vào trạng thái của Chi tiết yêu cầu mua hàng. Các trường thuộc loại hiển thị hoặc các trường bắt buộc như Description (Mô tả) và Quantity (Số lượng) phải có dữ liệu trước khi lưu.

| Trường | Trạng thái Dự thảo | Trạng thái đã xác nhận |
| :--- | :--- | :--- |
| Requisitions | Sửa được | Sửa được |
| Sản phẩm | Sửa được | Sửa được |
| Description | Sửa được | Sửa được |
| Quantity | Sửa được | Sửa được |
| Unit of Measure | Sửa được | Sửa được |
| Vendors | Sửa được | Sửa được |
| Yêu cầu mua hàng hành động | Sửa được | Sửa được |
| Company | Sửa được | Sửa được |
| Job Cost Center | Sửa được | Sửa được |
| Job Cost Line | Sửa được | Sửa được |
| Analytic Distribution Add | Sửa được | Sửa được |
| Highlight Color | Sửa được | Sửa được |
| Thứ tự | Sửa được | Sửa được |
| Loại hiển thị | Sửa được | Sửa được |
| Ghi chú | Sửa được | Sửa được |
| Kế hoạch vật tư | Sửa được | Sửa được |
| Analytic Distribution | Sửa được | Sửa được |
| Currency | Sửa được | Sửa được |
| Đơn giá | Sửa được | Sửa được |
| Total | Sửa được | Sửa được |
| Cumulative Qty | Sửa được | Sửa được |
| Ordered Quantity | Sửa được | Sửa được |
| Order Remaining Quantity | Sửa được | Sửa được |
| Purchase Order Lines | Sửa được | Sửa được |
| Stock Moves | Sửa được | Sửa được |
| Already Purchase Requested | Sửa được | Sửa được |
| Already Stock Requested | Sửa được | Sửa được |
| Purchase Order has state not draft | Sửa được | Sửa được |
| Requisition Overdue | Sửa được | Sửa được |
| Product Category | Sửa được | Sửa được |
| Internal Reference | Sửa được | Sửa được |
| Thuộc hợp đồng khung? | Sửa được | Sửa được |
| Số lượng trong hợp đồng khung | Sửa được | Sửa được |
| Số lượng đã đặt trong hợp đồng khung | Sửa được | Sửa được |
| Lũy kế trong hợp đồng khung | Sửa được | Sửa được |
| Số lượng còn lại hợp đồng khung | Sửa được | Sửa được |
| Loại hình mua sắm phiếu yêu cầu mua hàng | Sửa được | Sửa được |
| Product Manufacturer Ids | Sửa được | Sửa được |
| Barem | Sửa được | Sửa được |
| Manufacturer | Sửa được | Sửa được |
| Ratio (Barem) | Sửa được | Sửa được |
| Ratio (Manufacturer) | Sửa được | Sửa được |
| Use Secondary Unit | Sửa được | Sửa được |
| Secondary UOM | Sửa được | Sửa được |
| Secondary Qty | Sửa được | Sửa được |
| Barem Diff Qty | Sửa được | Sửa được |

Suy ra từ code, chưa đối chiếu trên giao diện thật.

## Chứng từ sau khi xác nhận

Sau khi xác nhận, hệ thống kiểm soát việc chỉnh sửa và xóa dữ liệu dựa trên các quy tắc sau:

Hệ thống yêu cầu các trường bắt buộc khi tạo dòng chi tiết. Nếu dòng không phải là dòng hiển thị (section), người dùng phải chọn Sản phẩm (Product) hoặc hệ thống sẽ báo lỗi Sản phẩm là bắt buộc trên dòng yêu cầu.

Khi tạo dòng mới, nếu người dùng chọn loại dòng là dòng hiển thị (section), hệ thống sẽ tự động xóa bỏ giá trị của Sản phẩm (Product), Đơn vị tính (UOM) và Loại yêu cầu (Requisition Type), đồng thời đưa Số lượng (Qty) về 0.0.

Hệ thống kiểm tra tính đồng nhất của Đơn vị tính. Nếu Sản phẩm được chọn, Đơn vị tính của dòng phải cùng loại với Đơn vị tính của Sản phẩm. Nếu không khớp, hệ thống sẽ báo lỗi Đơn vị tính phải cùng loại với Đơn vị tính của Sản phẩm.

Hỏi BA: Sau khi xác nhận, người dùng còn được phép sửa, xóa hoặc hủy chứng từ này không?
Hỏi BA: Các dòng chi tiết có thể thêm hoặc xóa sau khi xác nhận không?
Hỏi BA: Chứng từ có thể xóa được ở trạng thái nào?

## Tự động chạy và thông báo

Hệ thống không có thiết lập tự động chạy hoặc thông báo cho Chi tiết yêu cầu mua hàng.

Hỏi BA: Có yêu cầu gửi email thông báo hoặc thực hiện hành động tự động nào khi tạo hoặc cập nhật Chi tiết yêu cầu mua hàng không?

## Liên kết với phân hệ khác

Hỏi BA: Khi tạo Chi tiết yêu cầu mua hàng, hệ thống có tự động tạo phiếu nhập kho hay bút toán kế toán nào không?

## Báo cáo liên quan

không có

## Các trường theo nhóm trên màn hình

Nhãn tiếng Việt lấy từ bản dịch của module; cột có hai nhãn giống nhau là trường chưa có bản dịch.

| Nhãn tiếng Anh | Nhãn tiếng Việt | Dùng để làm gì | Ai nhập / tự tính | Bắt buộc khi nào | Giá trị cho phép |
|---|---|---|---|---|---|
| Requisitions | Requisitions | Chọn yêu cầu mua hàng liên quan. | Người dùng nhập | - | - |
| Product | Sản phẩm | Chọn sản phẩm cần mua. | Người dùng nhập | - | - |
| Description | Description | Mô tả chi tiết về sản phẩm. | Người dùng nhập | Luôn bắt buộc | - |
| Quantity | Quantity | Số lượng cần mua. | Người dùng nhập | Luôn bắt buộc | - |
| Unit of Measure | Unit of Measure | Đơn vị tính của sản phẩm. | Người dùng nhập | - | - |
| Vendors | Vendors | Danh sách nhà cung cấp. | Người dùng nhập | - | - |
| Requisition Action | Yêu cầu mua hàng hành động | Chọn loại yêu cầu mua hàng. | Người dùng nhập | - | internal = Internal Picking; purchase = Purchase Order |
| Company | Company | Chọn công ty quản lý. | Tự lấy | - | - |
| Job Cost Center | Job Cost Center | Chọn trung tâm chi phí công việc. | Người dùng nhập | - | - |
| Job Cost Line | Job Cost Line | Chọn dòng chi phí công việc. | Người dùng nhập | - | - |
| Analytic Distribution Add | Analytic Distribution Add | Phân bổ phân tích bổ sung. | Người dùng nhập | - | - |
| Highlight Color | Highlight Color | Màu sắc làm nổi bật. | Tự tính | - | none = None; orange = Orange; red = Red |
| Sequence | Thứ tự | Thứ tự hiển thị. | Người dùng nhập | - | - |
| Display Type | Loại hiển thị | Loại hiển thị. | Người dùng nhập | - | line_section = Hạng mục; line_note = Ghi chú |
| Notes | Ghi chú | Ghi chú bổ sung. | Người dùng nhập | - | - |
| Material Plan | Kế hoạch vật tư | Chọn kế hoạch vật tư. | Người dùng nhập | - | - |
| Analytic Distribution | Analytic Distribution | Phân bổ phân tích. | Tự tính | - | - |
| Currency | Currency | Chọn loại tiền tệ. | Tự lấy | - | - |
| Unit Price | Đơn giá | Đơn giá của sản phẩm. | Người dùng nhập | - | - |
| Total | Total | Tổng giá trị sản phẩm. | Tự tính | - | - |
| Cumulative Qty | Cumulative Qty | - | Người dùng nhập (chỉ đọc) | - | - |
| Ordered Quantity | Ordered Quantity | Tổng số lượng đặt hàng từ các đơn mua. | Tự tính | - | - |
| Order Remaining Quantity | Order Remaining Quantity | Số lượng còn lại cần đặt hàng từ các đơn mua. | Tự tính | - | - |
| Purchase Order Lines | Purchase Order Lines | Danh sách các dòng sản phẩm trong đơn mua. | Người dùng nhập | - | - |
| Stock Moves | Stock Moves | Danh sách các chuyển động kho liên quan. | Người dùng nhập | - | - |
| Already Purchase Requested | Already Purchase Requested | - | Tự tính | - | - |
| Already Stock Requested | Already Stock Requested | - | Tự tính | - | - |
| Purchase Order has state not draft | Purchase Order has state not draft | Đánh dấu đơn mua không còn ở trạng thái nháp. | Tự tính | - | - |
| Requisition Overdue | Requisition Overdue | Trạng thái quá hạn của phiếu yêu cầu mua hàng. | Tự tính | - | none = None; overdue = Overdue; nearly_overdue = Nearly Overdue |
| Product Category | Product Category | Danh mục sản phẩm. | Tự tính | - | - |
| Internal Reference | Internal Reference | Mã tham chiếu nội bộ. | Tự tính | - | - |
| Is in BO? | Thuộc hợp đồng khung? | Xác định sản phẩm có thuộc hợp đồng khung hay không. | Tự tính | - | - |
| Blanket Order Qty | Số lượng trong hợp đồng khung | Số lượng quy định trong hợp đồng khung. | Tự tính | - | - |
| Blanket Order Qty Ordered | Số lượng đã đặt trong hợp đồng khung | Số lượng đã đặt hàng từ hợp đồng khung. | Tự tính | - | - |
| Blanket Order Accumulated Qty | Lũy kế trong hợp đồng khung | Số lượng tích lũy trong hợp đồng khung. | Tự tính | - | - |
| Blanket Order Remaining Qty | Số lượng còn lại hợp đồng khung | Số lượng còn lại trong hợp đồng khung. | Tự tính | - | - |
| Purchase Requisition Procurement Type | Loại hình mua sắm phiếu yêu cầu mua hàng | Loại hình mua sắm của phiếu yêu cầu mua hàng. | Tự lấy (chỉ đọc) | - | - |
| Product Manufacturer Ids | Product Manufacturer Ids | Danh sách nhà sản xuất sản phẩm. | Tự lấy | - | - |
| Barem | Barem | Nhãn hiệu sản phẩm. | Người dùng nhập | - | - |
| Manufacturer | Manufacturer | Nhà sản xuất sản phẩm. | Người dùng nhập | - | - |
| Ratio (Barem) | Ratio (Barem) | Ratio (Barem) | Tự tính | - | - |
| Ratio (Manufacturer) | Ratio (Manufacturer) | Ratio (Manufacturer) | Tự tính | - | - |
| Use Secondary Unit | Use Secondary Unit | Dùng đơn vị phụ | Tự lấy | - | - |
| Secondary UOM | Secondary UOM | Đơn vị phụ | Tự tính | - | - |
| Secondary Qty | Secondary Qty | Số lượng đơn vị phụ | Tự tính | - | - |
| Barem Diff Qty | Barem Diff Qty | - | Tự tính | - | - |

## Nút bấm (danh sách)

Không có nút bấm trên màn hình của model này.

## Cần BA xác nhận

- Quy tắc bảo mật cho nhân viên chỉ cho phép xem dòng yêu cầu mua hàng của chính họ có bị xung đột với quyền truy cập toàn bộ của các nhóm chức năng khác không?
- Quy trình các bước thực hiện yêu cầu mua hàng từ danh mục cụ thể là gì?
- Hệ thống có nút bấm nào để xác nhận hoặc chuyển trạng thái cho Chi tiết yêu cầu mua hàng không?
- Quy trình cấp số cho Chi tiết yêu cầu mua hàng được thực hiện như thế nào?
- Nút Thêm từ danh mục hiển thị trong điều kiện nào và hành động cụ thể của nó là gì?
- Cần xác định logic để xác định dòng này có thuộc hợp đồng khung hay không.
- Cần xác định cách lấy số lượng từ hợp đồng khung cho dòng này.
- Cần xác định cách lấy số lượng đã đặt từ hợp đồng khung cho dòng này.
- Cần xác định cách tính lũy kế từ hợp đồng khung cho dòng này.
- Cần xác định cách tính số lượng còn lại từ hợp đồng khung cho dòng này.
- Trường sản phẩm tùy chọn (Product Optional) được xác định dựa trên điều kiện nào trong hàm _is_product_optional()?
- Sau khi xác nhận, người dùng còn được phép sửa, xóa hoặc hủy chứng từ này không?
- Các dòng chi tiết có thể thêm hoặc xóa sau khi xác nhận không?
- Chứng từ có thể xóa được ở trạng thái nào?
- Có yêu cầu gửi email thông báo hoặc thực hiện hành động tự động nào khi tạo hoặc cập nhật Chi tiết yêu cầu mua hàng không?
- Khi tạo Chi tiết yêu cầu mua hàng, hệ thống có tự động tạo phiếu nhập kho hay bút toán kế toán nào không?

## Tham chiếu kỹ thuật

Dành cho BA và dev đối chiếu. Tên kỹ thuật chỉ xuất hiện ở phần này.

Model: `material.purchase.requisition.line`
Kế thừa: `analytic.mixin`

### Danh sách trường

| Nhãn | Tên kỹ thuật | Kiểu | Bắt buộc | Chỉ đọc | Nguồn | Giá trị chọn / model liên quan |
|---|---|---|---|---|---|---|
| Requisitions | `requisition_id` | Many2one |  |  | `models/material_purchase_requisition_line.py:7` | material.purchase.requisition |
| Sản phẩm | `product_id` | Many2one |  |  | `models/material_purchase_requisition_line.py:9` | product.product |
| Description | `description` | Char | Có |  | `models/purchase_requisition_line.py:24` |  |
| Quantity | `qty` | Float | Có |  | `models/purchase_requisition_line.py:28` |  |
| Unit of Measure | `uom` | Many2one |  |  | `models/material_purchase_requisition_line.py:31` | uom.uom |
| Vendors | `partner_id` | Many2many |  |  | `models/purchase_requisition_line.py:39` | res.partner |
| Yêu cầu mua hàng hành động | `requisition_type` | Selection |  |  | `models/material_purchase_requisition.py:81` | `internal`; `purchase` |
| Company | `company_id` | Many2one |  |  | `models/purchase_requisition_line.py:52` | res.company |
| Job Cost Center | `custom_job_costing_id` | Many2one |  |  | `models/material_purchase_requisition_line.py:9` | job.costing |
| Job Cost Line | `custom_job_costing_line_id` | Many2one |  |  | `models/material_purchase_requisition_line.py:13` | job.cost.line |
| Analytic Distribution Add | `custom_analytic_distribution` | Json |  |  | `models/purchase_requisition_line.py:10` |  |
| Highlight Color | `highlight_color` | Selection |  |  | `models/material_purchase_requisition_line.py:9` | `none`; `orange`; `red` tính bằng `_compute_highlight_color_requisition` |
| Thứ tự | `sequence` | Integer |  |  | `models/material_purchase_requisition_line.py:23` |  |
| Loại hiển thị | `display_type` | Selection |  |  | `models/material_purchase_requisition_line.py:24` | `line_section`; `line_note` |
| Ghi chú | `note` | Char |  |  | `models/material_purchase_requisition_line.py:27` |  |
| Kế hoạch vật tư | `material_plan_id` | Many2one |  |  | `models/material_purchase_requisition_line.py:28` | material.plan |
| Analytic Distribution | `analytic_distribution` | Json |  |  | `models/material_purchase_requisition_line.py:34` | tính bằng `_compute_analytic_distribution` |
| Currency | `currency_id` | Many2one |  |  | `models/material_purchase_requisition_line.py:37` | res.currency |
| Đơn giá | `price_unit` | Float |  |  | `models/material_purchase_requisition_line.py:38` |  |
| Total | `price_total` | Monetary |  |  | `models/material_purchase_requisition_line.py:42` | tính bằng `_compute_totals` |
| Cumulative Qty | `cumulative_qty` | Float |  | Có | `models/material_purchase_requisition_line.py:48` |  |
| Ordered Quantity | `ordered_qty` | Float |  | Có | `models/material_purchase_requisition_line.py:50` | tính bằng `_compute_ordered_remaining_qty` |
| Order Remaining Quantity | `order_remaining_qty` | Float |  | Có | `models/material_purchase_requisition_line.py:58` | tính bằng `_compute_ordered_remaining_qty` |
| Purchase Order Lines | `purchase_line_ids` | One2many |  |  | `models/material_purchase_requisition_line.py:67` | purchase.order.line |
| Stock Moves | `stock_move_ids` | One2many |  |  | `models/material_purchase_requisition_line.py:68` | stock.move |
| Already Purchase Requested | `already_purchase_requested` | Boolean |  |  | `models/material_purchase_requisition_line.py:70` | tính bằng `_compute_already_purchase_requested` |
| Already Stock Requested | `already_stock_requested` | Boolean |  |  | `models/material_purchase_requisition_line.py:71` | tính bằng `_compute_already_stock_requested` |
| Purchase Order has state not draft | `state_purchase_order_not_draft` | Boolean |  |  | `models/material_purchase_requisition_line.py:72` | tính bằng `_compute_check_state_not_draft` |
| Requisition Overdue | `requisition_overdue` | Selection |  |  | `models/material_purchase_requisition_line.py:74` | `none`; `overdue`; `nearly_overdue` tính bằng `_compute_requisition_overdue` |
| Product Category | `product_categ_id` | Many2one |  |  | `models/material_purchase_requisition_line.py:79` | product.category tính bằng `_compute_product_categ_id` |
| Internal Reference | `default_code` | Char |  |  | `models/material_purchase_requisition_line.py:6` | tính bằng `_compute_default_code` |
| Thuộc hợp đồng khung? | `is_in_blanket_order` | Boolean |  |  | `models/material_purchase_requisition_line.py:87` | tính bằng `_compute_blanket_order_preview` |
| Số lượng trong hợp đồng khung | `blanket_order_qty` | Float |  |  | `models/material_purchase_requisition_line.py:92` | tính bằng `_compute_blanket_order_preview` |
| Số lượng đã đặt trong hợp đồng khung | `blanket_order_qty_ordered` | Float |  |  | `models/material_purchase_requisition_line.py:93` | tính bằng `_compute_blanket_order_preview` |
| Lũy kế trong hợp đồng khung | `blanket_order_accumulated_qty` | Float |  |  | `models/material_purchase_requisition_line.py:94` | tính bằng `_compute_blanket_order_preview` |
| Số lượng còn lại hợp đồng khung | `blanket_order_remaining_qty` | Float |  |  | `models/material_purchase_requisition_line.py:95` | tính bằng `_compute_blanket_order_preview` |
| Loại hình mua sắm phiếu yêu cầu mua hàng | `purchase_requisition_procurement_type` | Selection |  | Có | `models/material_purchase_requisition_line.py:12` |  |
| Product Manufacturer Ids | `product_manufacturer_ids` | Many2many |  |  | `models/material_purchase_requisition_line.py:7` | product.manufacturer |
| Barem | `brand_id` | Many2one |  |  | `models/material_purchase_requisition_line.py:8` | product.manufacturer |
| Manufacturer | `manufacturere_id` | Many2one |  |  | `models/material_purchase_requisition_line.py:9` | product.manufacturer |
| Ratio (Barem) | `factor_secondary2uom_brand_display` | Char |  |  | `models/material_purchase_requisition_line.py:10` | tính bằng `_compute_factor_secondary2uom_brand_display` |
| Ratio (Manufacturer) | `factor_secondary2uom_manufacturere_display` | Char |  |  | `models/material_purchase_requisition_line.py:11` | tính bằng `_compute_factor_secondary2uom_manufacturere_display` |
| Use Secondary Unit | `use_secondary_unit` | Boolean |  |  | `models/material_purchase_requisition_line.py:13` |  |
| Secondary UOM | `secondary_uom_id` | Many2one |  |  | `models/material_purchase_requisition_line.py:14` | uom.uom tính bằng `_compute_secondary_uom_id` |
| Secondary Qty | `product_secondary_qty` | Float |  |  | `models/material_purchase_requisition_line.py:15` | tính bằng `_compute_product_secondary_qty` |
| Barem Diff Qty | `barem_diff_qty` | Float |  |  | `models/material_purchase_requisition_line.py:17` | tính bằng `_compute_barem_diff_qty` |

### Hàm nghiệp vụ

| Hàm | Decorator | Nguồn |
|---|---|---|
| `onchange_product_id` | api.onchange('product_id') | `models/material_purchase_requisition_line.py:30` |
| `_compute_highlight_color_requisition` | api.depends('custom_job_costing_line_id.control_policy', 'custom_job_costing_id.allow_validation_percentage', 'custom_job_costing_line_id.total_cost', 'qty', 'price_total') | `models/material_purchase_requisition_line.py:203` |
| `_sql_constraints` |  | `models/material_purchase_requisition_line.py:17` |
| `_compute_blanket_order_preview` | api.depends('product_id') | `models/material_purchase_requisition_line.py:98` |
| `_compute_ordered_remaining_qty` | api.depends('qty', 'uom', 'purchase_line_ids', 'purchase_line_ids.product_qty', 'purchase_line_ids.product_uom', 'purchase_line_ids.order_id.state') | `models/material_purchase_requisition_line.py:136` |
| `_compute_check_state_not_draft` | api.depends('purchase_line_ids.state') | `models/material_purchase_requisition_line.py:150` |
| `_compute_already_purchase_requested` | api.depends('order_remaining_qty') | `models/material_purchase_requisition_line.py:157` |
| `_compute_already_stock_requested` | api.depends('stock_move_ids', 'stock_move_ids.picking_id') | `models/material_purchase_requisition_line.py:166` |
| `_compute_requisition_overdue` | api.depends('purchase_line_ids', 'stock_move_ids') | `models/material_purchase_requisition_line.py:174` |
| `_compute_totals` | api.depends('price_unit', 'qty') | `models/material_purchase_requisition_line.py:184` |
| `_compute_default_code` | api.depends('product_id', 'product_id.default_code') | `models/material_purchase_requisition_line.py:9` |
| `_compute_analytic_distribution` | api.depends('custom_job_costing_id', 'custom_job_costing_line_id') | `models/material_purchase_requisition_line.py:222` |
| `_onchange_product_categ_id` | api.onchange('product_categ_id') | `models/material_purchase_requisition_line.py:229` |
| `_compute_product_categ_id` | api.depends('product_id.categ_id') | `models/material_purchase_requisition_line.py:236` |
| `_onchange_default_code` | api.onchange('default_code') | `models/material_purchase_requisition_line.py:243` |
| `_check_product_required` | api.constrains('product_id', 'display_type') | `models/material_purchase_requisition_line.py:248` |
| `create` | api.model_create_multi | `models/material_purchase_requisition_line.py:260` |
| `_to_plan_uom` | api.model | `models/material_purchase_requisition_line.py:271` |
| `_get_plan_requested_qty` | api.model | `models/material_purchase_requisition_line.py:278` |
| `_get_plan_previous_qty` | api.model | `models/material_purchase_requisition_line.py:293` |
| `_check_plan_qty` | api.model | `models/material_purchase_requisition_line.py:300` |
| `action_add_from_catalog` |  | `models/material_purchase_requisition_line.py:375` |
| `_check_uom_category` | api.constrains('product_id', 'uom') | `models/material_purchase_requisition_line.py:23` |
| `_compute_factor_secondary2uom_brand_display` | api.depends('product_id', 'brand_id') | `models/material_purchase_requisition_line.py:20` |
| `_compute_factor_secondary2uom_manufacturere_display` | api.depends('product_id', 'manufacturere_id') | `models/material_purchase_requisition_line.py:35` |
| `_compute_secondary_uom_id` | api.depends('product_id') | `models/material_purchase_requisition_line.py:50` |
| `_compute_product_secondary_qty` | api.depends('uom', 'secondary_uom_id', 'qty') | `models/material_purchase_requisition_line.py:58` |
| `_compute_barem_diff_qty` | api.depends('product_id', 'brand_id', 'manufacturere_id', 'product_secondary_qty') | `models/material_purchase_requisition_line.py:79` |

### Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) |
|---|---|
| `base.group_user` | RWCD |
