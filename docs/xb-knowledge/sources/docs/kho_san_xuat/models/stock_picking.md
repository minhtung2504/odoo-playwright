---
title: Lệnh chuyển hàng
linh_vuc: Tồn kho & Sản xuất
loai: quy_trinh
model: stock.picking
do_tin_cay: Code+View
cap_nhat: 2026-11-24
---
# Lệnh chuyển hàng

Lệnh chuyển hàng là chứng từ dùng để điều chuyển nội bộ hoặc chuyển hàng cho khách hàng. Nhân viên kho và quản lý sản xuất sử dụng chứng từ này để quản lý việc di chuyển hàng hóa giữa các vị trí hoặc kho. Chứng từ này hỗ trợ quản lý các trạng thái từ Nháp đến Hoàn tất và các hoạt động như Đóng gói, Kiểm tra tình trạng còn hàng.

> **Lưu ý:** Bản nháp do Ollama (xb-docs) sinh ngày 2026-11-24 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ quản lý vận chuyển hàng hóa
- [Ai thao tác](#phân-quyền): Nhân viên kho, quản lý kho
- [Quy trình](#quy-trình): Nhập thông tin vận chuyển, xác nhận trạng thái
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Print
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Lệnh chuyển hàng: Bấm nút Validate thì hệ thống làm gì?
Cách hỏi khác: nút Validate có tác dụng gì; quy trình xác nhận lệnh chuyển hàng
Hệ thống kiểm tra các điều kiện nghiệp vụ như loại vị trí, số lượng tồn kho, loại tài sản và tính truy xuất sản phẩm. Sau đó, hệ thống thực hiện các bước chuẩn của hệ thống như xác nhận lệnh ở trạng thái Nháp, cập nhật số lượng và chạy các wizard trước khi xác nhận. Kết quả là trạng thái đổi thành Hoàn tất.
Xem mục Validate.

#### Lệnh chuyển hàng: Vì sao không tạo được lệnh chuyển hàng bổ sung?
Cách hỏi khác: tại sao báo lỗi khi tạo lệnh; lỗi Some pickings have already created second transfer
Hệ thống chặn nếu đơn hàng đã được tạo lệnh chuyển hàng bổ sung thứ hai. Ngoài ra, các đơn hàng chọn phải thuộc cùng một loại chuyển hàng.
Xem mục Tạo lệnh chuyển hàng.

#### Lệnh chuyển hàng: Lỡ bấm nút Hủy khi đang ở trạng thái Sẵn sàng thì xử lý thế nào?
Cách hỏi khác: tại sao không hủy được khi đang Sẵn sàng; lỗi khi bấm Hủy
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### Lệnh chuyển hàng: Bấm nút Reassign Location thì hệ thống làm gì?
Cách hỏi khác: nút Đổi vị trí có tác dụng gì; cách cập nhật vị trí nguồn
Hệ thống tìm kiếm các bản ghi tồn kho của sản phẩm trong Lệnh chuyển hàng thuộc vị trí con của vị trí hiện tại và có số lượng lớn hơn 0. Nếu tìm thấy, hệ thống cập nhật Vị trí nguồn của dòng hàng tương ứng với vị trí của bản ghi tồn kho đầu tiên tìm thấy.
Xem mục Reassign Location.

#### Lệnh chuyển hàng: Bấm nút Mark as Todo thì hệ thống làm gì?
Cách hỏi khác: nút Đánh dấu để thực hiện sau có tác dụng gì
Hệ thống kiểm tra nếu là chuyển hàng nội bộ thì yêu cầu phải nhập Kho đến. Hệ thống gọi hàm xác nhận chuẩn của Odoo để xử lý các lệnh đang ở trạng thái Nháp và thiết lập tự động lô hàng nếu có liên kết với đơn mua hoặc đơn bán hàng.
Xem mục Mark as Todo.

#### Lệnh chuyển hàng: Bấm nút Create Transfer thì hệ thống làm gì?
Cách hỏi khác: nút Tạo lệnh chuyển hàng dùng để làm gì
Hệ thống kiểm tra điều kiện đơn hàng đã có lệnh chuyển hàng bổ sung và tính đồng nhất của loại chuyển hàng. Sau đó, hệ thống xác định loại chuyển hàng đích từ cấu hình và mở cửa sổ tạo lệnh chuyển hàng với danh sách đơn hàng và loại chuyển hàng đích được chọn sẵn.
Xem mục Tạo lệnh chuyển hàng.

#### Lệnh chuyển hàng: Hệ thống tự lấy dữ liệu từ đâu?
Cách hỏi khác: các trường tự động điền lấy từ đâu
Chưa đủ dữ liệu trong tài liệu.
Xem mục Giá trị tự động điền.

#### Lệnh chuyển hàng: Bấm nút Validate thì hệ thống làm gì?
Cách hỏi khác: nút xác nhận làm gì
Hệ thống thiết lập lô tự động, thiết lập giá trị mặc định cho việc xác nhận và kiểm tra tính hợp lệ của dữ liệu (loại vị trí, số lượng tồn kho, loại tài sản, tính truy xuất sản phẩm, ngày dự kiến). Hệ thống kiểm tra điều kiện cho quy trình nhận hàng 2 bước, thực hiện các bước chuẩn của hệ thống và lập lịch hoạt động cho yêu cầu vật tư.
Xem mục Nút bấm và chức năng.

#### Lệnh chuyển hàng: Khi thực hiện lệnh chuyển hàng có tác động gì sang phân hệ khác?
Cách hỏi khác: có liên kết với kho không
Hệ thống tạo mới phiếu kho khi thực hiện các hành động liên quan đến việc chuyển hàng. Hệ thống tạo mới bản ghi trên Trình in phiếu kho để hiển thị các mẫu báo cáo liên quan. Hệ thống thực hiện các thao tác liên quan đến việc lấy dữ liệu từ mã vạch để cập nhật vào Chi tiết phiếu kho. Hệ thống thực hiện các thao tác liên quan đến việc đưa sản phẩm vào Kiện hàng và kiểm tra Điểm đến của kiện hàng.
Xem mục Liên kết phân hệ khác.

#### Lệnh chuyển hàng: Ai được phép bấm nút Validate?
Cách hỏi khác: quyền thực hiện xác nhận
Người dùng (User) được phép thực hiện.
Xem mục Nút bấm và chức năng.

#### Lệnh chuyển hàng: Số liệu trên báo cáo nào lấy từ đâu?
Cách hỏi khác: báo cáo nào có trong chứng từ
Chưa đủ dữ liệu trong tài liệu.
Xem mục Báo cáo liên quan.

## Cấu hình trước khi dùng

Đường dẫn menu: Kho ‣ Báo cáo ‣ Trả hàng, Kho ‣ Hoạt động ‣ Chuyển hàng ‣ Chuyển hàng tài sản.
Danh mục cần khai báo trước: chưa xác định [?].
Tham số cần bật: chưa xác định [?].
Cách cấp số chứng từ: không có.

## Quy trình

Nháp -> Đang chờ -> Sẵn sàng -> Hoàn tất / Đã hủy

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
|---|---|---|---|---|
| Nháp | Đang chờ | Validate | User | Trạng thái thuộc (Nháp, Đang chờ, Hoàn tất, Đã hủy) |
| Nháp | Đang chờ hoạt động khác | Mark as Todo | user | Trạng thái khác Nháp |
| Đang chờ | Sẵn sàng | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |
| Sẵn sàng | Hoàn tất | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |
| Bất kỳ | Đã hủy | Cancel | user | Trạng thái không thuộc (Sẵn sàng, Đang chờ, Nháp, Đang chờ hoạt động khác) |

## Hướng dẫn thao tác

1. Chọn Tạo lệnh chuyển hàng để bắt đầu tạo mới lệnh chuyển hàng.
2. Nhập các thông tin bắt buộc bao gồm: Chính sách vận chuyển, Vị trí nguồn, Vị trí đích và Loại hoạt động.
3. Hệ thống sẽ tạo mới bản ghi ở trạng thái Nháp.

### Xác nhận
1. Bấm nút Xác nhận khi chứng từ đang ở trạng thái Nháp, Đang chờ, Hoàn tất hoặc Đã hủy.
2. Hệ thống kiểm tra các điều kiện nghiệp vụ và chuyển trạng thái chứng từ.
3. Kết quả sau khi thực hiện là chứng từ được xác nhận và cập nhật trạng thái tương ứng.

### Hủy
1. Bấm nút Hủy khi chứng từ không ở trạng thái Sẵn sàng, Đang chờ, Nháp hoặc Đang chờ hoạt động khác.
2. Hệ thống hiển thị thông báo xác nhận: "Are you sure you want to cancel this transfer?".
3. Sau khi xác nhận, chứng từ sẽ được chuyển sang trạng thái Đã hủy.

### Đảo hoặc điều chỉnh
1. Bấm nút Đổi vị trí khi không có Sub Location Existent.
2. Hệ thống cho phép thay đổi Vị trí nguồn.
3. Kết quả là trường Vị trí nguồn được cập nhật giá trị mới.

### Các thao tác khác
- Kiểm tra khả năng đáp ứng: Kiểm tra khả năng đáp ứng của hàng hóa.
- Bỏ giữ hàng: Bỏ giữ hàng cho lệnh chuyển hàng này.
- Đánh dấu để thực hiện sau: Đánh dấu để thực hiện sau (hiện khi trạng thái khác Nháp).
- In: In chứng từ (hiện khi trạng thái khác Hoàn tất hoặc loại hoạt động khác incoming và không bị khóa).
- In nhãn: In nhãn cho lệnh chuyển hàng.
- Trả hàng: Thực hiện trả hàng (hiện khi trạng thái khác Hoàn tất).
- Tạo lệnh chuyển hàng: Tạo thêm lệnh chuyển hàng mới.
- Điền ngày di chuyển thực tế: Điền ngày di chuyển thực tế (hiện khi trạng thái không thuộc Sẵn sàng, partially_available).
- Đưa vào gói hàng: Đưa vào gói hàng (hiện khi trạng thái thuộc Nháp, Hoàn tất, Đã hủy).
- Bút toán: Xem các bút toán liên quan.
- Tài sản: Xem thông tin tài sản (hiện khi không là phân bổ tài sản).
- Phế phẩm: Xem phế phẩm (hiện khi không có dịch chuyển phế phẩm).
- Kiện hàng: Xem kiện hàng (hiện khi không có kiện hàng).
- Tạo yêu cầu thông quan: Tạo yêu cầu thông quan (hiện khi thỏa mãn điều kiện về số phiếu thông quan, yêu cầu tạo hồ sơ hoặc trạng thái và đơn mua hàng).
- Cập nhật phân bổ phân tích: Cập nhật phân bổ phân tích (hiện khi trạng thái thuộc Hoàn tất, Đã hủy).
- Xem trả hàng: Xem trả hàng (hiện khi số trả hàng là 0).
- Xem báo cáo tiếp nhận: Xem báo cáo tiếp nhận (hiện khi số phiếu giao nhận là 0).
- Xem cây di chuyển: Xem cây di chuyển (hiện khi bị khóa hoặc trạng thái là Hoàn tất).
- Xem các thao tác chi tiết: Xem các thao tác chi tiết.
- Gán số series: Gán số series (hiện theo điều kiện trên màn hình).
- Xem báo cáo dự báo sản phẩm: Xem báo cáo dự báo sản phẩm (hiện theo điều kiện trên màn hình).
- Xem các lớp định giá tồn kho: Xem các lớp định giá tồn kho (hiện khi trạng thái khác Hoàn tất).
- Xem thiết bị: Xem thiết bị (hiện khi số lượng thiết bị là 0).
- Mở lệnh chuyển hàng liên quan: Mở lệnh chuyển hàng liên quan (hiện khi Related Picking Count ≤ 0).
- Xem hóa đơn: Xem hóa đơn (hiện khi Invoice Count là 0).
- Thực hiện hành động tùy chỉnh: Thực hiện hành động tùy chỉnh (hiện khi không có số phiếu thông quan nhập khẩu).
- Thực hiện hành động báo cáo tồn kho: Thực hiện hành động báo cáo tồn kho (hiện khi trạng thái khác Hoàn tất hoặc không có theo dõi).
- Xem giao nhận vật tư: Xem giao nhận vật tư (hiện khi số phiếu giao nhận là 0).

## Kịch bản minh họa

Kịch bản này mô tả quy trình chuyển hàng nội bộ từ trạng thái Nháp sang Đang chờ bằng cách sử dụng nút Mark as Todo.

1. Người dùng tạo mới Lệnh chuyển hàng với trạng thái Nháp.
2. Người dùng nhấn nút Mark as Todo trên Lệnh chuyển hàng.
3. Hệ thống kiểm tra nếu là chuyển hàng nội bộ thì yêu cầu nhập Kho đến.
4. Hệ thống gọi hàm xác nhận chuẩn của Odoo để xử lý các lệnh chuyển hàng đang ở trạng trạng thái Nháp.
5. Hệ thống kiểm tra nếu lệnh chuyển hàng có liên kết với đơn mua hàng hoặc đơn bán hàng thì thực hiện thiết lập tự động lô hàng.
6. Hệ thống sinh Lệnh chuyển hàng ở trạng thái Đang chờ.
7. Hệ thống ghi nhận bút toán Nợ/Có theo trường cấu hình.

Kết quả: Lệnh chuyển hàng chuyển sang trạng thái Đang chờ.

### Kịch bản xác nhận Lệnh chuyển hàng

Kịch bản này mô tả quy trình xác nhận Lệnh chuyển hàng từ trạng thái Nháp sang Hoàn tất bằng nút Validate.

1. Người dùng tạo mới Lệnh chuyển hàng với trạng thái Nháp.
2. Người dùng nhấn nút Validate trên Lệnh chuyển hàng.
3. Hệ thống thiết lập lô tự động cho các dòng hàng và thiết lập các giá trị mặc định cho việc xác nhận.
4. Hệ thống kiểm tra tính hợp lệ của dữ liệu bao gồm: loại vị trí (Asset Allocation), số lượng tồn kho theo lô/số series, loại tài sản và phương pháp định giá, tính truy xuất sản phẩm và ngày dự kiến so với ngày nhập kho/mua hàng.
5. Hệ thống kiểm tra điều kiện cho quy trình nhận hàng 2 bước (2 step picking) và thực hiện các bước chuẩn của hệ thống như xác nhận các lệnh chuyển hàng ở trạng thái Nháp, cập nhật số lượng cho các dòng hàng có số lượng bằng 0 nhưng có số lượng dự kiến, thực hiện kiểm tra tính toàn vẹn dữ liệu (Sanity check).
6. Hệ thống thực hiện xử lý hoàn tất (Action Done) cho các lệnh không cần tạo đơn hàng bổ sung hoặc các lệnh cần tạo đơn hàng bổ sung.
7. Hệ thống thực hiện các hành động bổ sung sau khi xác nhận như gửi thông báo, báo cáo và lập lịch hoạt động cho yêu cầu vật tư đối với các lệnh đã hoàn tất.
8. Hệ thống cập nhật trạng thái thành Hoàn tất.
9. Hệ thống ghi nhận bút toán Nợ/Có theo trường cấu hình.
10. Hệ thống ghi chatter và gọi hệ thống ngoài.

Kết quả: Lệnh chuyển hàng chuyển sang trạng thái Hoàn tất.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (85 trường); 14 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Mã tham chiếu | Reference | Dùng để định danh và tham chiếu mã chứng từ. | Chuẩn Odoo |
| Chứng từ gốc | Source Document | Ghi lại thông tin chứng từ gốc. | Chuẩn Odoo |
| Ghi chú | Notes | Dùng để ghi chú thông tin bổ sung. | Chuẩn Odoo |
| Đơn hàng trậm trễ của | Back Order of | Liên kết với đơn hàng trậm trễ của lệnh chuyển hàng. | Chuẩn Odoo |
| # Trả hàng | # Returns | Số lượng sản phẩm bị trả lại. | Chuẩn Odoo |
| Chính sách vận chuyển | Shipping Policy | Xác định chính sách giao hàng một phần hay toàn bộ. | Chuẩn Odoo |
| Trạng thái | Status | Theo dõi trạng thái thực hiện của lệnh chuyển hàng. | Chuẩn Odoo |
| Nhóm thu mua | Procurement Group | Phân loại nhóm thu mua. | Chuẩn Odoo |
| Mức độ ưu tiên | Priority | Xác định thứ tự ưu tiên xuất/nhập kho. | Chuẩn Odoo |
| Ngày đã lên lịch | Scheduled Date | Ngày dự kiến bắt đầu xử lý đơn hàng. | Chuẩn Odoo |
| Thời hạn | Deadline | Thời hạn cam kết giao hàng cho khách hàng. | Chuẩn Odoo |
| Ngày tạo | Creation Date | Ngày tạo chứng từ. | Chuẩn Odoo |
| Ngày lệnh chuyển hàng | Date of Transfer | Ngày hoàn tất hoặc hủy lệnh chuyển hàng. | Chuẩn Odoo |
| Dữ liệu JSON cho tiện ích chú thích | JSON data for the popover widget | - | Chuẩn Odoo |
| Vị trí nguồn | Source Location | Xác định vị trí xuất hàng. | Chuẩn Odoo |
| Vị trí đích | Destination Location | Xác định vị trí nhập hàng. | Chuẩn Odoo |
| Dịch chuyển tồn kho | Stock move | Danh sách các dòng dịch chuyển tồn kho. | Chuẩn Odoo |
| Có dịch chuyển phế phẩm | Has Scrap Moves | Đánh dấu có dịch chuyển phế phẩm hay không. | Chuẩn Odoo |
| Loại hoạt động | Operation Type | Liên kết với loại hoạt động giao nhận. | Chuẩn Odoo |
| Loại hoạt động | Picking Type Code | - | Chuẩn Odoo |
| Dịch chuyển toàn bộ kiện hàng | Picking Type Entire Packs | Dùng để dịch chuyển toàn bộ kiện hàng. | Chuẩn Odoo |
| Tạo số lô/ sê-ri mới | Use Create Lots | Dùng để tạo số lô hoặc sê-ri mới. | Chuẩn Odoo |
| Ẩn kiểu lấy hàng | Hide Picking Type | Dùng để ẩn kiểu lấy hàng. | Chuẩn Odoo |
| Liên hệ | Contact | Chọn liên hệ cho chứng từ. | Chuẩn bị ghi đè |
| Công ty | Company | - | Chuẩn Odoo |
| Người phụ trách | Responsible | Chọn người phụ trách cho chứng từ. | Chuẩn Odoo |
| Hoạt động | Operations | Danh sách các hoạt động chuyển sản phẩm. | Chuẩn Odoo |
| Có hoạt động đóng gói | Has Pack Operations | Xác nhận có hoạt động đóng gói. | Chuẩn Odoo |
| Có kiện hàng | Has Packages | Xác nhận có kiện hàng. | Chuẩn Odoo |
| Hiển thị kiểm tra tình trạng còn hàng | Show Check Availability | Hiển thị nút kiểm tra tình trạng còn hàng. | Chuẩn Odoo |
| Hiển thị phân bổ | Show Allocation | Hiển thị nút phân bổ hàng. | Chuẩn Odoo |
| Chỉ định bên sở hữu | Assign Owner | Chỉ định bên sở hữu sản phẩm. | Chuẩn Odoo |
| Đã ký | Is Signed | Xác nhận chứng từ đã ký. | Chuẩn Odoo |
| Bị khóa | Is Locked | Xác nhận chứng từ bị khóa. | Chuẩn Odoo |
| Sản phẩm | Product | Chọn sản phẩm cần chuyển. | Chuẩn Odoo |
| Số lô/sê-ri | Lot/Serial Number | Chọn số lô hoặc sê-ri. | Chuẩn Odoo |
| Hiển thị hoạt động chi tiết | Show Operations | Hiển thị các hoạt động chi tiết. | Chuẩn Odoo |
| Điền trước hoạt động chi tiết | Show Reserved | Hiển thị việc điền trước hoạt động chi tiết. | Chuẩn Odoo |
| Hiển thị văn bản lô hàng | Show Lots Text | Hiển thị văn bản lô hàng. | Chuẩn Odoo |
| Có theo dõi | Has Tracking | Xác nhận có theo dõi sản phẩm. | Chuẩn Odoo |
| Mức độ đóng gói | Package Level Ids | Mức độ đóng gói của sản phẩm. | Chuẩn Odoo |
| Tình trạng còn hàng của sản phẩm | Product Availability | Tình trạng còn hàng của sản phẩm. | Chuẩn Odoo |
| Tình trạng còn hàng của sản phẩm | Products Availability State | Tình trạng còn hàng của sản phẩm. | Chuẩn Odoo |
| Thuộc tính | Properties | Các thuộc tính bổ sung của chứng từ. | Chuẩn Odoo |
| Mã quốc gia | Country Code | Mã quốc gia của sản phẩm. | Chuẩn Odoo |
| Đăng ký văn phòng phẩm | Material Requisition Id | Liên kết với Đăng ký văn phòng phẩm. | Tùy chỉnh Xboss |
| Lý do trả lại | Return Reasons | Các lý do trả lại sản phẩm. | Tùy chỉnh Xboss |
| Thiết bị | Equipments | Danh sách thiết bị liên quan. | Tùy chỉnh Xboss |
| SL thiết bị | Equipments Count | Số lượng thiết bị. | Tùy chỉnh Xboss |
| Yêu cầu mua hàng | Purchase Requisition | Liên kết với Yêu cầu mua hàng. | Tùy chỉnh Xboss |
| Đơn mua hàng | Purchase Orders | Liên kết với Đơn mua hàng. | Chuẩn Odoo |
| Phát sinh kế toán | Account Move Lines | Các dòng phát sinh kế toán. | Tùy chỉnh Xboss |
| Bút toán kế toán | Journal Entries | Các bút toán kế toán. | Tùy chỉnh Xboss |
| SL bút toán KT | Journal Entries Count | Số lượng bút toán kế toán. | Tùy chỉnh Xboss |
| Display Manufacturer | Display Manufacturer | Hiển thị thông tin nhà sản xuất. | Tùy chỉnh Xboss |
| Waste Material | Waste Material | Liên kết với Vật liệu phế thải. | Tùy chỉnh Xboss |
| Job Order | Job Order | Liên kết với Nhiệm vụ. | Tùy chỉnh Xboss |
| Display Secondary Uom | Display Secondary Uom | Hiển thị đơn vị tính phụ. | Tùy chỉnh Xboss |
| Dự án | Project | Liên kết với Dự án. | Tùy chỉnh Xboss |
| Job Order | Job Order | Liên kết với Nhiệm vụ. | Tùy chỉnh Xboss |
| Yêu cầu tạo hồ sơ thông quan | Customs Declaration Required | Xác định việc yêu cầu tạo hồ sơ thông quan. | Tùy chỉnh Xboss |
| Destination Warehouse | Destination Warehouse | Chọn kho hàng đích. | Tùy chỉnh Xboss |
| Is Inter Transfer | Is Inter Transfer | Xác định loại chuyển hàng nội bộ. | Tùy chỉnh Xboss |
| Domain Dest Wh | Domain Dest Wh | Dùng để lọc kho hàng đích. | Tùy chỉnh Xboss |
| Related Picking Count | Related Picking Count | Số lượng lệnh lấy hàng liên quan. | Tùy chỉnh Xboss |
| Invoices | Invoices | Danh sách các bút toán sổ nhật ký. | Tùy chỉnh Xboss |
| Invoice Count | Invoice Count | Số lượng bút toán sổ nhật ký. | Tùy chỉnh Xboss |
| Phiếu thông quan nhập khẩu | Customs Clearance Import Request | Danh sách phiếu thông quan nhập khẩu. | Tùy chỉnh Xboss |
| Số phiếu thông quan nhập khẩu | # of Customs Clearance Import Request | Số lượng phiếu thông quan nhập khẩu. | Tùy chỉnh Xboss |
| Số phiếu giao nhận | Material Delivery Count | Số lượng phiếu giao nhận. | Tùy chỉnh Xboss |
| Là phân bổ tài sản | Is Asset Allocation | Xác thiết lập phân bổ tài sản. | Tùy chỉnh Xboss |
| Is Transit Transfer | Is Transit Transfer | Xác định loại chuyển hàng quá cảnh. | Tùy chỉnh Xboss |
| Sub Location Existent | Sub Location Existent | - | Tùy chỉnh Xboss |
| Second Transfer Created | Second Transfer Created | - | Tùy chỉnh Xboss |
| Source Transfer Id | Source Transfer Id | Chọn lệnh chuyển hàng nguồn. | Tùy chỉnh Xboss |
| Destination Transfer Id | Destination Transfer Id | Chọn lệnh chuyển hàng đích. | Tùy chỉnh Xboss |
| Source Transfers | Source Transfers | Danh sách các lệnh chuyển hàng nguồn. | Tùy chỉnh Xboss |
| Create Second Transfer Automatically | Create Second Transfer Automatically | Tự động tạo lệnh chuyển hàng thứ hai. | Tùy chỉnh Xboss |
| Có thể phân công thiết bị | Can Assign Equipment | Xác định việc phân công thiết bị. | Tùy chỉnh Xboss |
| IPC | IPC | - | Tùy chỉnh Xboss |
| Returned IPC | Returned IPC | Dùng để chọn chứng từ IPC đã trả lại. | Tùy chỉnh Xboss |
| IPC Description | IPC Description | Dùng để mô tả nội dung IPC. | Tùy chỉnh Xboss |
| Is Subcontract Ref | Is Subcontract Ref | Dùng để xác định đơn mua hàng có phải là tham chiếu gia công. | Tùy chỉnh Xboss |
| Forced Effective Date | Forced Effective Date | Dùng để ghi nhận ngày thực tế của các hoạt động. | Tùy chỉnh Xboss |
| Hóa đơn đầu vào | Vendor Inbound Bills | Dùng để chọn các hóa đơn đầu vào. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Mã tham chiếu | Hệ thống điền | mặc định /; gán thêm khi lưu mới | - | Không sửa tay |
| Chứng từ gốc | Người dùng nhập | - | - | Khóa khi Trạng thái thuộc [Đã hủy, Hoàn tất] |
| Ghi chú | Người dùng nhập | - | - | Luôn sửa được |
| Đơn hàng trậm trễ của | Hệ thống điền | - | - | Không sửa tay |
| # Trả hàng | Tự tính | tự tính từ Trả hàng | - | Luôn sửa được |
| Chính sách vận chuyển | Người dùng nhập | mặc định Càng sớm càng tốt | Luôn bắt buộc | Khóa khi Trạng thái thuộc [Đã hủy, Hoàn tất] |
| Trạng thái | Tự tính | tự tính từ Chính sách vận chuyển (có lưu) | - | Không sửa tay (tự tính hoặc tự lấy) |
| Nhóm thu mua | Tự lấy | lấy từ Dịch chuyển tồn kho | - | Không sửa tay (tự tính hoặc tự lấy) |
| Mức độ ưu tiên | Người dùng nhập | mặc định 0 | - | Luôn sửa được |
| Ngày đã lên lịch | Tự tính | mặc định fields.Datetime.now; gán thêm khi lưu mới; tự tính từ Chính sách vận chuyển (có lưu) | Khi theo điều kiện trên màn hình | Khóa khi Trạng thái thuộc [Đã hủy, Hoàn tất] |
| Thời hạn | Tự tính | tự tính từ Chính sách vận chuyển (có lưu) | - | Luôn sửa được |
| Ngày tạo | Người dùng nhập | mặc định fields.Datetime.now | - | Luôn sửa được |
| Ngày lệnh chuyển hàng | Hệ thống điền | - | - | Không sửa tay |
| Dữ liệu JSON cho tiện ích chú thích | Tự tính | tự tính | - | Luôn sửa được |
| Vị trí nguồn | Tự tính | mặc định theo màn hình hoặc nút mở chứng từ; tự tính từ Loại hoạt động, Liên hệ, Destination Warehouse (có lưu) | Luôn bắt buộc | Khóa khi Trạng thái là Hoàn tất |
| Vị trí đích | Tự tính | mặc định theo màn hình hoặc nút mở chứng từ; tự tính từ Loại hoạt động, Liên hệ, Destination Warehouse (có lưu) | Luôn bắt buộc | Khóa khi Trạng thái là Hoàn tất |
| Dịch chuyển tồn kho | Người dùng nhập | - | - | Khóa khi Trạng thái là Hoàn tất và Bị khóa |
| Có dịch chuyển phế phẩm | Tự tính | tự tính | - | Luôn sửa được |
| Loại hoạt động | Người dùng nhập | mặc định _default_picking_type_id; mặc định theo màn hình hoặc nút mở chứng từ | Luôn bắt buộc | Khóa khi theo điều kiện trên màn hình |
| Loại hoạt động | Tự lấy | lấy từ Loại hoạt động | - | Không sửa tay (tự tính hoặc tự lấy) |
| Dịch chuyển toàn bộ kiện hàng | Tự lấy | lấy từ Loại hoạt động | - | Luôn sửa được |
| Tạo số lô/ sê-ri mới | Tự lấy | lấy từ Loại hoạt động | - | Luôn sửa được |
| Ẩn kiểu lấy hàng | Tự tính | tự tính từ Trạng thái | - | Luôn sửa được |
| Liên hệ | Người dùng nhập | điền khi đổi Loại hoạt động, Vị trí nguồn | - | Khóa khi Trạng thái thuộc [Đã hủy, Hoàn tất] hoặc Trạng thái là Hoàn tất |
| Công ty | Tự lấy | lấy từ Loại hoạt động; mặc định theo màn hình hoặc nút mở chứng từ | - | Không sửa tay (tự tính hoặc tự lấy) |
| Người phụ trách | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Khóa khi Trạng thái thuộc [Đã hủy, Hoàn tất] |
| Hoạt động | Người dùng nhập | - | - | Luôn sửa được |
| Có hoạt động đóng gói | Tự tính | tự tính | - | Luôn sửa được |
| Có kiện hàng | Tự tính | tự tính | - | Luôn sửa được |
| Hiển thị kiểm tra tình trạng còn hàng | Tự tính | tự tính từ Trạng thái, Loại hoạt động | - | Luôn sửa được |
| Hiển thị phân bổ | Tự tính | tự tính từ Trạng thái, Dịch chuyển tồn kho, Loại hoạt động | - | Luôn sửa được |
| Chỉ định bên sở hữu | Người dùng nhập | - | - | Khóa khi Trạng thái thuộc [Đã hủy, Hoàn tất] |
| Đã ký | Tự tính | tự tính từ Chữ ký | - | Luôn sửa được |
| Bị khóa | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Sản phẩm | Tự lấy | lấy từ Dịch chuyển tồn kho | Luôn bắt buộc trên màn hình | Không sửa tay (tự tính hoặc tự lấy) |
| Số lô/sê-ri | Tự lấy | lấy từ Hoạt động | - | Không sửa tay (tự tính hoặc tự lấy) |
| Hiển thị hoạt động chi tiết | Tự lấy | lấy từ Loại hoạt động | - | Khóa khi luôn khóa trên một số màn hình |
| Điền trước hoạt động chi tiết | Tự lấy | lấy từ Loại hoạt động | - | Khóa khi luôn khóa trên một số màn hình |
| Hiển thị văn bản lô hàng | Tự tính | tự tính từ Hoạt động, Trạng thái | - | Luôn sửa được |
| Có theo dõi | Tự tính | tự tính | - | Luôn sửa được |
| Mức độ đóng gói | Người dùng nhập | - | - | Khóa khi Trạng thái là Hoàn tất |
| Tình trạng còn hàng của sản phẩm | Tự tính | tự tính từ Trạng thái, Loại hoạt động, Ngày đã lên lịch, Dịch chuyển tồn kho | - | Luôn sửa được |
| Tình trạng còn hàng của sản phẩm | Tự tính | tự tính từ Trạng thái, Loại hoạt động, Ngày đã lên lịch, Dịch chuyển tồn kho | - | Luôn sửa được |
| Thuộc tính | Người dùng nhập | - | - | Luôn sửa được |
| Mã quốc gia | Tự lấy | lấy từ Công ty | - | Luôn sửa được |
| Đăng ký văn phòng phẩm | Người dùng nhập | - | - | Luôn sửa được |
| Lý do trả lại | Tự tính | tự tính từ Dịch chuyển tồn kho (có lưu) | - | Luôn sửa được |
| Thiết bị | Tự tính | tự tính | - | Luôn sửa được |
| SL thiết bị | Tự tính | tự tính | - | Luôn sửa được |
| Yêu cầu mua hàng | Hệ thống điền | - | - | Không sửa tay |
| Đơn mua hàng | Tự lấy | lấy từ Dịch chuyển tồn kho | - | Không sửa tay (tự tính hoặc tự lấy) |
| Phát sinh kế toán | Người dùng nhập | - | - | Luôn sửa được |
| Bút toán kế toán | Người dùng nhập | - | - | Luôn sửa được |
| SL bút toán KT | Tự tính | tự tính | - | Luôn sửa được |
| Display Manufacturer | Tự tính | tự tính từ Dịch chuyển tồn kho | - | Luôn sửa được |
| Waste Material | Hệ thống điền | - | - | Không sửa tay |
| Job Order | Hệ thống điền | - | - | Không sửa tay |
| Display Secondary Uom | Tự tính | tự tính từ Dịch chuyển tồn kho | - | Luôn sửa được |
| Dự án | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Job Order | Người dùng nhập | - | - | Luôn sửa được |
| Yêu cầu tạo hồ sơ thông quan | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Destination Warehouse | Người dùng nhập | điền khi đổi Loại hoạt động, Liên hệ | Khi Is Inter Transfer | Khóa khi Trạng thái khác Nháp |
| Is Inter Transfer | Tự tính | tự tính từ Loại hoạt động | - | Luôn sửa được |
| Domain Dest Wh | Tự tính | tự tính từ Loại hoạt động, Công ty | - | Luôn sửa được |
| Related Picking Count | Tự tính | tự tính | - | Luôn sửa được |
| Invoices | Hệ thống điền | - | - | Không sửa tay |
| Invoice Count | Tự tính | tự tính từ Invoices | - | Luôn sửa được |
| Phiếu thông quan nhập khẩu | Tự tính | tự tính | - | Không sửa tay (tự tính hoặc tự lấy) |
| Số phiếu thông quan nhập khẩu | Tự tính | tự tính | - | Luôn sửa được |
| Số phiếu giao nhận | Tự tính | tự tính | - | Luôn sửa được |
| Là phân bổ tài sản | Tự tính | tự tính từ Loại hoạt động | - | Luôn sửa được |
| Is Transit Transfer | Tự tính | điền khi đổi Loại hoạt động; tự tính | - | Luôn sửa được |
| Sub Location Existent | Tự tính | tự tính | - | Luôn sửa được |
| Second Transfer Created | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Source Transfer Id | Người dùng nhập | - | - | Luôn sửa được |
| Destination Transfer Id | Người dùng nhập | - | - | Luôn sửa được |
| Source Transfers | Người dùng nhập | - | - | Luôn sửa được |
| Create Second Transfer Automatically | Tự lấy | lấy từ Loại hoạt động | - | Luôn sửa được |
| Có thể phân công thiết bị | Tự tính | tự tính từ Loại hoạt động (có lưu) | - | Luôn sửa được |
| IPC | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Returned IPC | Người dùng nhập | - | - | Luôn sửa được |
| IPC Description | Người dùng nhập | - | - | Khóa khi Trạng thái thuộc [Đã hủy, Hoàn tất] |
| Is Subcontract Ref | Tự tính | tự tính từ Đơn mua hàng | - | Luôn sửa được |
| Forced Effective Date | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Hóa đơn đầu vào | Người dùng nhập | - | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Chính sách vận chuyển:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Càng sớm càng tốt | Giao hàng nhanh nhất có thể |
| Khi tất cả sản phẩm đã sẵn sàng | Chỉ giao khi đủ toàn bộ sản phẩm |

Giá trị của Trạng thái:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Nháp | Chứng từ đang soạn thảo |
| Đang chờ hoạt động khác | Đang chờ xử lý các bước khác |
| Đang chờ | Đanh chờ xác nhận hoặc xử lý |
| Sẵn sàng | Đã sẵn sàng để thực hiện |
| Hoàn tất | Đã hoàn thành việc vận chuyển |
| Đã hủy | Chứng từ đã bị hủy bỏ |

Giá trị của Tình trạng còn hàng của sản phẩm:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Có hàng | Sản phẩm hiện có sẵn |
| Dự kiến | Số lượng dự kiến có sẵn |
| Trễ | Sản phẩm hiện không có sẵn |

## Giá trị tự động điền

Lúc tạo mới:
- Mã tham chiếu: mặc định /; gán thêm khi lưu mới
- Chính sách vận chuyển: mặc định Càng sớm càng tốt
- Mức độ ưu tiên: mặc định 0
- Ngày đã lên lịch: mặc định fields.Datetime.now; gán thêm khi lưu mới; tự tính từ Chính sách vận chuyển (có lưu)
- Bị trễ: mặc định False; tự tính từ Thời hạn, Ngày đã lên lịch (có lưu)
- Ngày tạo: mặc định fields.Datetime.now
- Loại hoạt động: mặc định _default_picking_type_id; mặc định theo màn hình hoặc nút mở chứng từ
- Công ty: lấy từ Loại hoạt động; mặc định theo màn hình hoặc nút mở chứng từ
- Người phụ trách: mặc định tính lúc tạo mới [Code]
- Bị khóa: mặc định True
- Second Transfer Created: mặc định False
- Vị trí nguồn: mặc định theo màn hình hoặc nút mở chứng từ; tự tính từ Loại hoạt động, Liên hệ, Destination Warehouse (có lưu)
- Vị trí đích: mặc định theo màn hình hoặc nút mở chứng từ; tự tính từ Loại hoạt động, Liên hệ, Destination Warehouse (có lưu)

Khi chọn hoặc đổi trường trên form:
- Khi đổi Loại hoạt động, Liên hệ: hệ thống điền Destination Warehouse
- Khi đổi Loại hoạt động, Vị trí nguồn: hệ thống điền Liên hệ
- Khi đổi Loại hoạt động: hệ thống điền Is Transit Transfer

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Mã tham chiếu (gán thêm khi lưu mới), Ngày đã lên lịch (gán thêm khi lưu mới), Ngày đã lên lịch, Bị trễ, Vị trí nguồn, Vị trí đích, Trạng thái, Thời hạn, Lý do trả lại, Đơn bán hàng, Dự án, Yêu cầu tạo hồ sơ thông quan, Có thể phân công thiết bị, Forced Effective Date

Khi bấm nút:
- Reassign Location: ghi Vị trí nguồn

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Unreserve | luôn hiện | - | Chuẩn Odoo | chưa lập |
| Check Availability | luôn hiện | - | Chuẩn Odoo | chưa lập |
| Mark as Todo | ẩn khi Trạng thái khác Nháp | user | Chuẩn bị ghi đè | có |
| Validate | ẩn khi Trạng thái thuộc (Nháp, Đang chờ, Hoàn tất, Đã hủy) | User | Chuẩn bị ghi đè | có |
| Print | ẩn khi Trạng thái khác Sẵn sàng | User | Chuẩn Odoo | có |
| Print Labels | luôn hiện | - | Chuẩn Odoo | chưa lập |
| Print | ẩn khi Trạng thái khác Hoàn tất | user | - | có |
| Return | ẩn khi Trạng thái khác Hoàn tất | user | - | có |
| Cancel | ẩn khi Trạng thái không thuộc (Sẵn sàng, Đang chờ, Nháp, Đang chờ hoạt động khác) | user | Chuẩn Odoo | chưa lập |
| action_see_returns | ẩn khi # Trả hàng là 0 | - | Chuẩn Odoo | chưa lập |
| Scraps | ẩn khi không Có dịch chuyển phế phẩm | - | Chuẩn Odoo | chưa lập |
| Packages | ẩn khi không Có kiện hàng | - | Chuẩn Odoo | chưa lập |
| %(action_stock_report)d | ẩn khi Trạng thái khác Hoàn tất hoặc không Có theo dõi | production lot | - | có |
| action_view_reception_report | ẩn khi không Hiển thị phân bổ | reception report | Chuẩn Odoo | chưa lập |
| action_picking_move_tree | ẩn khi (Bị khóa hoặc Trạng thái là Hoàn tất) hoặc Trạng thái là Hoàn tất và Bị khóa | no one | Chuẩn Odoo | chưa lập |
| action_detailed_operations | luôn hiện | - | Chuẩn Odoo | chưa lập |
| action_assign_serial | ẩn khi theo điều kiện trên màn hình | - | - | có |
| action_product_forecast_report | ẩn khi theo điều kiện trên màn hình | - | - | có |
| Put in Pack | ẩn khi Trạng thái thuộc (Nháp, Hoàn tất, Đã hủy) | tracking lot | Chuẩn Odoo | có |
| action_view_stock_valuation_layers | ẩn khi Trạng thái khác Hoàn tất | no one | Chuẩn Odoo | chưa lập |
| action_view_equipments | ẩn khi SL thiết bị là 0 | equipment manager | Tùy chỉnh Xboss | có |
| Journal Entries | luôn hiện | account user | Tùy chỉnh Xboss | có |
| action_open_related_transfer | ẩn khi Related Picking Count ≤ 0 | - | Tùy chỉnh Xboss | có |
| action_view_invoices | ẩn khi Invoice Count là 0 | - | Tùy chỉnh Xboss | có |
| Print | ẩn khi Loại hoạt động khác incoming hoặc không Bị khóa | - | Tùy chỉnh Xboss | có |
| Create Customs Clearance Request | ẩn khi Số phiếu thông quan nhập khẩu hoặc không Yêu cầu tạo hồ sơ thông quan hoặc Trạng thái không thuộc (Sẵn sàng, Hoàn tất) hoặc không Đơn mua hàng | foreign trade user | - | có |
| %(action_custom_declaration_import_picking)d | ẩn khi không Số phiếu thông quan nhập khẩu | foreign trade user, User | - | có |
| action_view_material_deliveries | ẩn khi Số phiếu giao nhận là 0 | Site staff | Tùy chỉnh Xboss | có |
| update_analytic_distribution | ẩn khi Trạng thái thuộc [Hoàn tất, Đã hủy] | analytic accounting | Tùy chỉnh Xboss | có |
| Assets | ẩn khi không Là phân bổ tài sản | asset manager | Tùy chỉnh Xboss | có |
| Create Transfer | luôn hiện | - | Tùy chỉnh Xboss | có |
| Reassign Location | ẩn khi không Sub Location Existent | - | Tùy chỉnh Xboss | có |
| Fill Actual Movement Date | ẩn khi Trạng thái không thuộc (Sẵn sàng, partially_available) | - | - | có |

#### Validate
- Kích hoạt: nút Validate trên Lệnh chuyển hàng
- Ai được chạy: User. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái thuộc (Nháp, Đang chờ, Hoàn tất, Đã hủy). Thiếu thì hệ thống báo "Chưa đủ dữ liệu trong tài liệu"
- Các bước xử lý:
  1. Thiết lập lô tự động cho các dòng hàng
  2. Thiết lập các giá trị mặc định cho việc xác nhận
  3. Kiểm tra tính hợp lệ của dữ liệu:
    - Kiểm tra loại vị trí (Asset Allocation)
    - Kiểm tra số lượng tồn kho theo lô/số series
    - Kiểm tra loại tài sản và phương pháp định giá
    - Kiểm tra tính truy xuất sản phẩm
    - Kiểm tra ngày dự kiến so với ngày nhập kho/mua hàng
  4. Kiểm tra điều kiện cho quy trình nhận hàng 2 bước (2 step picking):
    - Kiểm tra đối tác nếu có cấu hình tự động tạo chuyển hàng thứ hai
    - Tìm kiếm kho và loại vận chuyển nội bộ phù hợp
    - Tạo wizard chuyển hàng tiếp theo nếu cần
  5. Thực hiện các bước chuẩn của hệ thống:
    - Xác nhận các lệnh chuyển hàng ở trạng thái Nháp
    - Cập nhật số lượng cho các dòng hàng có số lượng bằng 0 nhưng có số lượng dự kiến
    - Thực hiện kiểm tra tính toàn vẹn dữ liệu (Sanity check)
    - Chạy các wizard trước khi xác nhận
    - Thực hiện xử lý hoàn tất (Action Done) cho các lệnh không cần tạo đơn hàng bổ sung
    - Thực hiện xử lý hoàn tất cho các lệnh cần tạo đơn hàng bổ sung
    - Thực hiện các hành động bổ sung sau khi xác nhận (như gửi thông báo, báo cáo)
  6. Lập lịch hoạt động cho yêu cầu vật tư đối với các lệnh đã hoàn tất
- Dữ liệu tự lấy: Chưa xác định [?]
- Kết quả: Trạng thái đổi thành Hoàn tất; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: Ghi chatter; gọi hệ thống ngoài; lập lịch hoạt động cho yêu cầu vật tư
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Mark as Todo trên Lệnh chuyển hàng
- Ai được chạy: user. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái khác Nháp. Thiếu thì hệ thống báo "Chưa đủ dữ liệu trong tài liệu"
- Các bước xử lý:
  1. Hệ thống kiểm tra nếu là chuyển hàng nội bộ thì yêu cầu phải nhập Kho đến.
  2. Hệ thống gọi hàm xác nhận chuẩn của Odoo để xử lý các lệnh chuyển hàng đang ở trạng thái Nháp.
  3. Hệ thống kiểm tra nếu lệnh chuyển hàng có liên kết với đơn mua hàng hoặc đơn bán hàng thì thực hiện thiết lập tự động lô hàng.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]; sinh Lệnh chuyển hàng ở trạng thái Đang chờ; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Reassign Location
- Kích hoạt: nút Reassign Location trên Lệnh chuyển hàng
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: trạng thái không Sub Location Existent. Thiếu thì hệ thống báo chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống tìm kiếm các bản ghi tồn kho của sản phẩm trong Lệnh chuyển hàng thuộc vị trí con của vị trí hiện tại và có số lượng lớn hơn 0.
  2. Nếu tìm thấy bản ghi tồn kho, hệ thống cập nhật Vị trí nguồn của dòng hàng tương ứng với vị trí của bản ghi tồn kho đầu tiên tìm thấy.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: Vị trí nguồn đổi giá trị; chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được
- Ví dụ (số liệu minh họa): Sản phẩm A có tồn kho tại vị trí B (thuộc vị trí A). Khi bấm nút, hệ thống cập nhật Vị trí nguồn của dòng hàng sang vị trí B.

Mức tin cậy: [Code]

Lệnh chuyển hàng cho phép người dùng tạo nhiều lệnh chuyển hàng cùng lúc từ các đơn chọn sẵn.

> **Lưu ý:** Hệ thống yêu cầu các đơn chọn phải thuộc cùng một loại chuyển hàng.

> **Quan trọng:** Một đơn hàng chỉ được phép tham gia vào một lệnh chuyển hàng bổ sung.

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Create Transfer | Create Transfer | Nút để mở trình duyệt tạo lệnh chuyển hàng | Tùy chỉnh Xboss |

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Create Transfer | Người dùng | Không | Không | Không |

#### Tạo lệnh chuyển hàng
- Kích hoạt: nút Create Transfer trên Lệnh chuyển hàng
- Ai được chạy: Không xác định [?]
- Điều kiện trước: 
  - Đơn hàng chưa được tạo lệnh chuyển hàng bổ sung thứ hai. Thiếu thì hệ thống báo "Some pickings have already created second transfer."
  - Các đơn hàng chọn phải thuộc cùng một loại chuyển hàng. Thiếu thì hệ thống báo "There are multiple picking types. Please select pickings with the same picking type."
- Các bước xử lý:
  1. Kiểm tra điều kiện đơn hàng đã có lệnh chuyển hàng bổ sung.
  2. Kiểm tra tính đồng nhất của loại chuyển hàng.
  3. Xác định loại chuyển hàng đích từ cấu hình của loại chuyển hàng hiện tại.
  4. Mở cửa sổ tạo lệnh chuyển hàng với danh sách đơn hàng và loại chuyển hàng đích được chọn sẵn.
- Dữ liệu tự lấy: Danh sách đơn hàng lấy từ các bản ghi được chọn; Loại chuyển hàng đích lấy từ cấu hình của loại chuyển hàng.
- Kết quả: Mở cửa sổ tạo lệnh chuyển hàng ở trạng thái Nháp; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Mức tin cậy: [Code]

Lệnh chuyển hàng là chứng từ dùng để quản lý việc xuất hoặc nhập kho. Người dùng sử dụng chứng từ này để thực hiện các hoạt động vận chuyển hàng hóa, quản lý trạng thái hàng hóa và in ấn các báo cáo liên quan.

Tra cứu nhanh
- Là gì: Chứng từ quản lý vận chuyển hàng hóa
- Ai thao tác: Nhân viên kho, quản lý kho
- Quy trình: Nhập thông tin vận chuyển, xác nhận trạng thái
- Trường và công thức chính: Không có
- Nút chính: Print
- Chặn chính: Không có
- Sang phân hệ khác: Không có

Cấu hình trước khi dùng
- Không có

Quy trình
- Không có

Hướng dẫn thao tác
#### In báo cáo hợp nhất
- Kích hoạt: nút Print trên Lệnh chuyển hàng
- Ai được chạy: Không có. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Loại hoạt động khác incoming hoặc không Bị khóa. Thiếu thì hệ máy báo "Don't have a template. You need to add a template print in Stock Picking Type"
- Các bước xử lý:
  1. Hệ thống kiểm tra ID báo cáo từ ngữ cảnh (context) để xác định loại báo cáo (Picking hoặc Delivery) [Code]
  2. Nếu có mẫu báo cáo hợp nhất (union template), hệ thống kiểm tra số lượng mẫu:
     - Nếu chỉ có 1 mẫu, hệ thống thực thi hành động in ngay lập tức [Code]
     - Nếu có nhiều hơn 1 mẫu, hệ thống tạo mới một bản ghi trong Wizard báo cáo in, gán các dòng mẫu vào và mở cửa sổ hành động báo cáo [Code]
  3. Nếu không có mẫu báo cáo hợp nhất:
     - Nếu trạng thái là Hoàn tất hoặc Bị khóa, hệ thống thực thi hành động in báo cáo giao hàng chuẩn [Code]
     - Nếu trạng thái là Sẵn sàng hoặc đang có sẵn một phần, hệ thống thực thi hành động in báo cáo vận chuyển chuẩn [Code]
  4. Nếu không thỏa mãn các điều kiện trên, hệ thống báo lỗi "Don't have a template. You need to add a template print in Stock Picking Type" [Code]
- Dữ liệu tự lấy: Không có
- Kết quả: Không có
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Các trường
| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Nháp | Draft | Trạng thái ban đầu | Chuẩn Odoo |
| Đang chờ hoạt động khác | Waiting | Trạng thái chờ hoạt động | Chuẩn Odoo |
| Đang chờ | Confirmed | Trạng thái xác nhận | Chuẩn Odoo |
| Sẵn sàng | Assigned | Trạng thái sẵn sàng | Chuẩn Odoo |
| Hoàn tất | Done | Trạng thái hoàn tất | Chuẩn Odoo |
| Đã hủy | Cancel | Trạng thái đã hủy | Chuẩn Odoo |

Giá trị tự động điền
- Không có

Nút bấm và chức năng
#### In báo cáo hợp nhất
- Kích hoạt: nút Print trên Lệnh chuyển hàng
- Ai được chạy: Không có. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Loại hoạt động khác incoming hoặc không Bị khóa. Thiếu thì hệ thống báo "Don't have a template. You need to add a template print in Stock Picking Type"
- Các bước xử lý:
  1. Hệ thống kiểm tra ID báo cáo từ ngữ cảnh (context) để xác định loại báo cáo (Picking hoặc Delivery) [Code]
  2. Nếu có mẫu báo cáo hợp nhất (union template), hệ thống kiểm tra số lượng mẫu:
     - Nếu chỉ có 1 mẫu, hệ thống thực thi hành động in ngay lập tức [Code]
     - Nếu có nhiều hơn 1 mẫu, hệ thống tạo mới một bản ghi trong Wizard báo cáo in, gán các dòng mẫu vào và mở cửa sổ hành động báo cáo [Code]
  3. Nếu không có mẫu báo cáo hợp nhất:
     - Nếu trạng thái là Hoàn tất hoặc Bị khóa, hệ thống thực thi hành động in báo cáo giao hàng chuẩn [Code]
     - Nếu trạng thái là Sẵn sàng hoặc đang có sẵn một phần, hệ thống thực thi hành động in báo cáo vận chuyển chuẩn [Code]
  4. Nếu không thỏa mãn các điều kiện trên, hệ thống báo lỗi "Don't have a template. You need to add a template print in Stock Picking Type" [Code]
- Dữ liệu tự lấy: Không có
- Kết quả: Không có
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Quy tắc chặn
| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Không có | Không có | Không có |

Sửa và xóa theo trạng thái
| Nhóm trường | Trạng thái | Dòng chi tiết | Xóa chứng từ |
|---|---|---|---|
| Không có | Không có | Không có | Không có |

Tự động chạy và thông báo
không có

Liên kết phân hệ khác
không có

Báo cáo liên quan
không có

Phân quyền
không có

Các thành phần liên quan
không có

Đánh giá hiện trạng
| Mã | Phát hiện (lời nghiệp vụ) | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-WH-01 | Hệ thống báo lỗi nếu không có mẫu báo cáo hợp nhất trong cấu hình | Trung bình | Thấp | [Code] | Không có | Giữ nguyên |

- Kích hoạt: nút Cập nhật phân bổ phân tích trên Lệnh chuyển hàng
- Ai được chạy: analytic accounting. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái thuộc [Hoàn tất, Đã hủy]. Thiếu thì hệ thống báo "Chưa đủ dữ liệu trong tài liệu"
- Các bước xử lý:
  1. Kiểm tra nếu Lệnh chuyển hàng không có Phân bổ phân tích thì bỏ qua
  2. Duyệt qua các bút toán liên quan
  3. Gán giá trị Phân bổ phân tích của Lệnh chuyển hàng cho từng dòng của bút toán
- Dữ liệu tự lấy: Phân bổ phân tích lấy từ Lệnh chuyển hàng
- Kết quả: Phân bổ phân tích của các dòng bút toán thay đổi; không có thay đổi trạng thái; bút toán Nợ/Có theo ghi theo trường cấu hình, không tự điền số tài khoản
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Mức tin cậy: [UI]

Lệnh chuyển hàng là chứng từ dùng để quản lý việc giao nhận vật tư tại công trường. Chứng từ này giúp theo dõi các lô hàng đang trong quá trình vận chuyển và đảm bảo việc giao nhận đúng quy trình.

Tra cứu nhanh
Là gì: Lệnh chuyển hàng
Ai thao tác: Nhân viên hiện trường (Site staff)
Quy trình: Nháp -> Đang chờ hoạt động khác
Trường và công thức chính: Số phiếu giao nhận
Nút chính: Xem giao hàng tại hiện trường
Chặn chính: Không có
Sang phân hệ khác: Không có

Cấu hình trước khi dùng
Không có

Quy trình
Nhân viên hiện trường sử dụng lệnh chuyển hàng để theo dõi các giao dịch vận chuyển vật tư. Khi cần kiểm tra danh sách các giao hàng liên quan đến một lệnh cụ thể, nhân viên sử dụng nút xem giao hàng tại hiện trường.

Hướng dẫn thao tác
#### Xem giao hàng tại hiện trường
- Kích hoạt: nút Xem giao hàng tại hiện trường trên Lệnh chuyển hàng
- Ai được chạy: Site staff. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Số phiếu giao nhận là 0. Thiếu thì hệ thống báo "Chưa xác định" [?]
- Các bước xử lý:
  1. Hệ thống hiển thị danh sách các bản ghi giao nhận có mã liên kết với lệnh chuyển hàng hiện tại.
- Dữ liệu tự lấy: Không có
- Kết quả: Hiển thị danh sách giao hàng; không thay đổi giá trị trường; không sinh chứng từ mới; không có bút toán
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Các trường
| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Số phiếu giao nhận | Picking ID | Mã định danh của phiếu giao nhận | Chuẩn Odoo |

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Số phiếu giao nhận | Người dùng nhập | Không có | Không có | Không có |

Giá trị tự động điền
Không có

Nút bấm và chức năng
#### Xem giao hàng tại hiện trường
- Kích hoạt: nút Xem giao hàng tại hiện trường trên Lệnh chuyển hàng
- Ai được chạy: Site staff. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Số phiếu giao nhận là 0. Thiếu thì hệ thống báo "Chưa xác định" [?]
- Các bước xử lý:
  1. Hệ thống hiển thị danh sách các bản ghi giao nhận có mã liên kết với lệnh chuyển hàng hiện tại.
- Dữ liệu tự lấy: Không có
- Kết quả: Hiển thị danh sách giao hàng; không thay đổi giá trị trường; không sinh chứng từ mới; không có bút toán
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Đánh giá hiện trạng
| Mã | Phát hiện (lời nghiệp vụ) | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-VH-01 | Thông báo lỗi khi điều kiện không thỏa mãn chưa được xác định | Người dùng không biết lý do tại sao nút không hiển thị hoặc không hoạt động | Thấp | [Code] | `_tech/` | Cần hỏi khách |

Mức tin cậy: [Code]

Lệnh chuyển hàng cho phép người dùng xem danh sách các hóa đơn liên quan đến lệnh chuyển hàng hiện tại. Khi số lượng hóa đơn bằng 0, hệ thống hiển thị nút để người dùng truy cập nhanh vào các hóa đơn này.

Tra cứu nhanh
- Là gì: Xem hóa đơn liên quan
- Ai thao tác: Người dùng có quyền xem hóa đơn
- Quy trình: Xem hóa đơn từ Lệnh chuyển hàng
- Trường và công thức chính: Không có
- Nút chính: Xem hóa đơn
- Chặn chính: Không có
- Sang phân hệ khác: Không có

Cấu hình trước khi dùng
- Không có

Quy trình
- Xem hóa đơn từ Lệnh chuyển hàng

Hướng dẫn thao tác
#### Xem hóa đơn
- Kích hoạt: nút Xem hóa đơn trên Lệnh chuyển hàng
- Ai được chạy: Không có. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Số lượng hóa đơn bằng 0. Thiếu thì hệ thống báo "Chưa xác định [?]"
- Các bước xử lý:
  1. Hệ thống kiểm tra các hóa đơn liên kết với Lệnh chuyển hàng.
  2. Nếu tất cả hóa đơn là loại mua hàng, hệ thống chuẩn bị hành động xem hóa đơn mua hàng.
  3. Nếu có hóa đơn loại khác, hệ thống chuẩn bị hành động xem hóa đơn bán hàng.
  4. Hệ thống thiết lập ngữ cảnh để không cho phép tạo mới hóa đơn trong cửa sổ xem.
  5. Nếu chỉ có 1 hóa đơn, hệ thống mở trực tiếp giao diện biểu mẫu của hóa đơn đó.
  6. Nếu có nhiều hơn 1 hóa đơn, hệ thống hiển thị danh sách các hóa đơn được lọc theo ID của các hóa đơn liên kết.
- Dữ liệu tự lấy: Không có
- Kết quả: Mở cửa sổ hành động xem hóa đơn; không có
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Các trường
- Bảng ý nghĩa:
| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Nháp | Draft | Trạng thái ban đầu | Chuẩn Odoo |
| Đang chờ hoạt động khác | Waiting | Trạng thái chờ xử lý | Chuẩn Odoo |
| Đang chờ | Confirmed | Trạng thái xác nhận | Chuẩn Odoo |
| Sẵn sàng | Assigned | Trạng thái phân công | Chuẩn Odoo |
| Hoàn tất | Done | Trạng thái hoàn thành | Chuẩn Odoo |
| Đã hủy | Cancel | Trạng thái hủy bỏ | Chuẩn Odoo |

- Bảng nhập liệu:
| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Không có | - | - | - | - |

Giá trị tự động điền
- Không có

Nút bấm và chức năng
#### Xem hóa đơn
- Kích hoạt: nút Xem hóa đơn trên Lệnh chuyển hàng
- Ai được chạy: Không có. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Số lượng hóa đơn bằng 0. Thiếu thì hệ thống báo "Chưa xác định [?]"
- Các bước xử lý:
  1. Hệ thống kiểm tra các hóa đơn liên kết với Lệnh chuyển hàng.
  2. Nếu tất cả hóa đơn là loại mua hàng, hệ thống chuẩn bị hành động xem hóa đơn mua hàng.
  3. Nếu có hóa đơn loại khác, hệ thống chuẩn bị hành động xem hóa đơn bán hàng.
  4. Hệ thống thiết lập ngữ cảnh để không cho phép tạo mới hóa đơn trong cửa sổ xem.
  5. Nếu chỉ có 1 hóa đơn, hệ thống mở trực tiếp giao diện biểu mẫu của hóa đơn đó.
  6. Nếu có nhiều hơn 1 hóa đơn, hệ thống hiển thị danh sách các hóa đơn được lọc theo ID của các hóa đơn liên kết.
- Dữ liệu tự lấy: Không có
- Kết quả: Mở cửa sổ hành động xem hóa đơn; không có
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Quy tắc chặn
- Không có

Sửa và xóa theo trạng thái
- Không có

Tự động chạy và thông báo
- Không có

Liên kết phân hệ khác
- Không có

Báo cáo liên quan
- Không có

Phân quyền
- Không có

Các thành phần liên quan
- Không có

Đánh giá hiện trạng
- Không có

Xem thêm
- Tài liệu Odoo 17.0 cho phần chuẩn.

- Kích hoạt: nút Xem thiết bị trên Lệnh chuyển hàng
- Ai được chạy: equipment manager. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: SL thiết bị là 0. Thiếu thì hệ thống báo "Chưa xác định [?]"
- Các bước xử lý:
  1. Hệ thống gọi hành động xem thiết bị từ các bản ghi di chuyển liên quan
- Dữ liệu tự lấy: không có
- Kết quả: không có
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Mức tin cậy: [Code]

Lệnh chuyển hàng cho phép người dùng xem các bút toán liên quan đến lệnh chuyển hàng này. Khi bấm nút, hệ thống sẽ điều hướng người dùng đến danh sách hoặc chi tiết các bút toán tùy thuộc vào số lượng bản ghi liên quan.

Tra cứu nhanh
- Là gì: Xem bút toán liên quan
- Ai thao tác: Người dùng kế toán
- Quy trình: Xem bút toán
- Trường và công thức chính: Không có
- Nút chính: Journal Entries
- Chặn chính: Không có
- Sang phân hệ khác: Không có

Cấu hình trước khi dùng
- Không có

Quy trình
- Xem bút toán: Người dùng bấm nút Journal Entries để xem các bút toán liên quan đến Lệnh chuyển hàng.

Hướng dẫn thao tác
Xem bút toán
1. Nhấn nút Journal Entries trên chứng từ Lệnh chuyển hàng.
2. Hệ thống hiển thị danh sách hoặc chi tiết bút toán:
   - Nếu có nhiều hơn 1 bút toán: Hệ thống hiển thị danh sách các bút toán.
   - Nếu chỉ có 1 bút toán: Hệ thống hiển thị chi tiết của bút toán đó.
   - Nếu không có bút toán nào: Hệ thống đóng cửa sổ hiện tại.

Kịch bản minh họa đầu cuối
- Lệnh chuyển hàng có 2 bút toán liên quan: Nhấn nút Journal Entries $\rightarrow$ Hệ thống hiển thị danh sách 2 bút toán.
- Lệnh chuyển hàng có 1 bút toán liên quan: Nhấn nút Journal Entries $\rightarrow$ Hệ thống hiển thị chi tiết 1 bút toán.
- Lệnh chuyển hàng không có bút toán nào: Nhấn nút Journal Entries $\rightarrow$ Hệ thống đóng cửa sổ hiện tại.

Các trường
- Bảng ý nghĩa:
| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Nháp | Draft | Trạng thái nháp | Chuẩn Odoo |
| Đang chờ hoạt động khác | Waiting | Trạng thái chờ hoạt động khác | Chuẩn Odoo |
| Đang chờ | Confirmed | Trạng thái đang chờ | Chuẩn Odoo |
| Sẵn sàng | Assigned | Trạng thái sẵn sàng | Chuẩn Odoo |
| Hoàn tất | Done | Trạng thái hoàn tất | Chuẩn Odoo |
| Đã hủy | Cancel | Trạng thái đã hủy | Chuẩn Odoo |

- Bảng nhập liệu:
| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Nháp | Hệ thống | Không có | Không có | Không có |
| Đang chờ hoạt động khác | Hệ thống | Không có | Không có | Không có |
| Đang chờ | Hệ thống | Không có | Không có | Không có |
| Sẵn sàng | Hệ thống | Không có | Không có | Không có |
| Hoàn tất | Hệ thống | Không có | Không có | Không có |
| Đã hủy | Hệ thống | Không có | Không có | Không có |

Giá trị tự động điền
- Lúc tạo mới: Không có
- Khi chọn trường khác: Không có
- Khi lưu: Không có
- Khi bấm nút: Không có

Nút bấm và chức năng
#### Xem bút toán
- Kích hoạt: nút Journal Entries trên Lệnh chuyển hàng
- Ai được chạy: Người dùng kế toán. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Không có
- Các bước xử lý:
  1. Xác định danh sách bút toán liên quan đến Lệnh chuyển hàng.
  2. Nếu danh sách có nhiều hơn 1 bút toán, hệ thống thiết lập bộ lọc để hiển thị danh sách các bút toán này.
  3. Nếu danh sách có duy nhất 1 bút toán, hệ thống thiết lập hiển thị chi tiết của bút toán này.
  4. Nếu không có bút toán nào, hệ thống đóng cửa sổ hiện tại.
- Dữ liệu tự lấy: Không có
- Kết quả: Không có
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Đánh giá hiện trạng
| Mã | Phát hiện (lời nghiệp vụ) | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-01 | Nút Journal Entries hiển thị danh sách hoặc chi tiết tùy vào số lượng bản ghi liên quan | Không ảnh hưởng đến dữ liệu | Thấp | [Code] | Không có | Giữ nguyên |

Mức tin cậy: [Code]

Lệnh chuyển hàng là chứng từ dùng để quản lý việc luân chuyển tài sản giữa các đơn vị hoặc mục đích khác nhau. Chứng từ này cho phép người quản lý tài sản xem danh sách các tài sản liên quan đến các dòng chuyển hàng hiện có.

Tra cứu nhanh
Là gì: Xem danh sách tài sản liên quan đến dòng chuyển hàng
Ai thao tác: Quản lý tài sản
Quy trình: Xem danh sách tài sản
Trường và công thức chính: Không có
Nút chính: Assets
Chặn chính: Không có
Sang phân hệ khác: Không có

Cấu hình trước khi dùng
Không có

Quy trình
Xem danh sách tài sản liên quan đến các dòng chuyển hàng hiện có trong chứng từ.

Hướng dẫn thao tác
#### Xem danh sách tài sản
- Kích hoạt: nút Assets trên Lệnh chuyển hàng
- Ai được chạy: Quản lý tài sản. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái không là Phân bổ tài sản. Thiếu thì hệ thống báo "Chưa xác định [?]"
- Các bước xử lý:
  1. Hệ thống xác định danh sách các tài sản dựa trên các dòng chuyển hàng hiện có trong chứng từ.
  2. Hệ thống mở cửa sổ xem danh sách tài sản với bộ lọc lọc theo danh sách tài sản đã xác định.
- Dữ liệu tự lấy: Không có
- Kết quả: Mở cửa sổ xem danh sách tài sản; không có
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được
- Ví dụ (số liệu minh họa): Nhấn nút Assets khi chứng từ ở trạng thái Nháp -> Hệ thống hiển thị danh sách tài sản liên quan đến các dòng chuyển hàng.

Các trường
Bảng ý nghĩa
Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc
Lệnh chuyển hàng | Transfer Order | Chứng từ chuyển hàng | Chuẩn Odoo
Assets | Assets | Xem danh sách tài sản | Tùy chỉnh Xboss

Bảng nhập liệu
Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi
Lệnh chuyển hàng | Người dùng | Không có | Không có | Không có

Giá trị tự động điền
Không có

Nút bấm và chức năng
#### Xem danh sách tài sản
- Kích hoạt: nút Assets trên Lệnh chuyển hàng
- Ai được chạy: Quản lý tài sản. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái không là Phân bổ tài sản. Thiếu thì hệ thống báo "Chưa xác định [?]"
- Các bước xử lý:
  1. Hệ thống xác định danh sách các tài sản dựa trên các dòng chuyển hàng hiện có trong chứng từ.
  2. Hệ thống mở cửa sổ xem danh sách tài sản với bộ lọc lọc theo danh sách tài sản đã xác định.
- Dữ liệu tự lấy: Không có
- Kết quả: Mở cửa sổ xem danh sách tài sản; không có
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Đánh giá hiện trạng
| Mã | Phát hiện (lời nghiệp vụ) | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-VA-01 | Thông báo lỗi khi điều kiện không thỏa mãn chưa được xác định | Người dùng không biết lý do tại sao không bấm được nút | Thấp | [Code] | _tech_/Xem danh sách tài sản | Cần hỏi khách |

Mức tin cậy: [Code]

Lệnh chuyển hàng là chứng từ dùng để quản lý các hoạt động chuyển dịch hàng hóa giữa các vị trí hoặc kho. Chứng từ này cho phép người dùng xem và quản lý các lệnh chuyển hàng liên quan đến các dòng vận chuyển hiện tại.

Tra cứu nhanh
- Là gì: Chứng từ quản lý chuyển hàng
- Ai thao tác: Nhân viên kho, Quản lý kho
- Quy trình: Nháp -> Đang chờ -> Sẵn sàng -> Hoàn tất
- Trường và công thức chính: Số lượng hàng, Trạng thái
- Nút chính: Xem lệnh chuyển hàng liên quan
- Chặn chính: Không cho phép thực hiện khi số lượng lệnh chuyển hàng liên quan lớn hơn 0
- Sang phân hệ khác: Cập nhật tồn kho

Cấu hình trước khi dùng
- Danh mục cần khai báo trước: Danh mục sản phẩm, Danh mục kho

Quy trình
1. Tạo mới lệnh chuyển hàng.
2. Xác nhận lệnh chuyển hàng.
3. Xem các lệnh chuyển hàng liên quan.

Hướng dẫn thao tác
#### Xem lệnh chuyển hàng liên quan
- Kích hoạt: nút Xem lệnh chuyển hàng liên quan trên Lệnh chuyển hàng
- Ai được chạy: Không xác định [?]
- Điều kiện trước: Trạng thái Đang chờ hoạt động khác và Số lượng lệnh chuyển hàng liên quan ≤ 0. Thiếu thì hệ thống báo "không có"
- Các bước xử lý:
  1. Hệ thống lấy danh sách các lệnh chuyển hàng liên quan từ các dòng vận chuyển hiện tại.
  2. Nếu có nhóm hàng, hệ thống bổ sung các lệnh chuyển hàng thuộc cùng nhóm hàng đó.
  3. Loại bỏ chính bản ghi hiện tại khỏi danh sách.
  4. Hệ thống mở giao diện danh sách lệnh chuyển hàng với bộ lọc theo danh sách đã lấy.
- Dữ liệu tự lấy: Danh sách lệnh chuyển hàng liên quan lấy từ các dòng vận chuyển và nhóm hàng
- Kết quả: Mở giao diện danh sách lệnh chuyển hàng; không thay đổi giá trị trường; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Các trường
| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Số lượng lệnh chuyển hàng liên quan | Related Picking Count | Hiển thị số lượng lệnh chuyển hàng liên quan | Tùy chỉnh Xboss |
| Trạng thái | Status | Trạng thái của lệnh chuyển hàng | Chuẩn Odoo |

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Số lượng lệnh chuyển hàng liên quan | Tự tính | 0 | Không | Không |
| Trạng thái | Người dùng nhập | Nháp | Không | Nháp, Đang chờ hoạt động khác |

Trạng thái
| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Nháp | Trạng thái chuẩn bị |
| Đang chờ hoạt động khác | Đang chờ xử lý từ bộ phận khác |
| Đang chờ | Trạng thái chờ xác nhận |
| Sẵn sàng | Đã sẵn sàng để thực hiện |
| Hoàn tất | Đã hoàn thành |
| Đã hủy | Đã hủy bỏ |

Giá trị tự động điền
- Lúc tạo mới: Không có
- Khi chọn trường khác: Không có
- Khi lưu: Không có
- Khi bấm nút: Không có

Nút bấm và chức năng
#### Xem lệnh chuyển hàng liên quan
- Kích hoạt: nút Xem lệnh chuyển hàng liên quan trên Lệnh chuyển hàng
- Ai được chạy: Không xác định [?]
- Điều kiện trước: Trạng thái Đang chờ hoạt động khác và Số lượng lệnh chuyển hàng liên quan ≤ 0. Thiếu thì hệ thống báo "không có"
- Các bước xử lý:
  1. Hệ thống lấy danh sách các lệnh chuyển hàng liên quan từ các dòng vận chuyển hiện tại.
  2. Nếu có nhóm hàng, hệ thống bổ sung các lệnh chuyển hàng thuộc cùng nhóm hàng đó.
  3. Loại bỏ chính bản ghi hiện tại khỏi danh sách.
  4. Hệ thống mở giao diện danh sách lệnh chuyển hàng với bộ lọc theo danh sách đã lấy.
- Dữ liệu tự lấy: Danh sách lệnh chuyển hàng liên quan lấy từ các dòng vận chuyển và nhóm hàng
- Kết quả: Mở giao diện danh sách lệnh chuyển hàng; không thay đổi giá trị trường; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Đánh giá hiện trạng
| Mã | Phát hiện (lời nghiệp vụ) | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-WH-01 | Nút Xem lệnh chuyển hàng liên quan chỉ hiển thị khi Số lượng lệnh chuyển hàng liên quan ≤ 0 | Giới hạn quyền xem của người dùng | Thấp | [Code] | `_tech/` | Giữ nguyên |

#### Print
- Kích hoạt: nút Print trên Lệnh chuyển hàng
- Ai được chạy: User. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái khác Sẵn sàng. Thiếu thì hệ thống báo "The Picking Operations report has been deleted so you cannot print at this time unless the report is restored."
- Các bước xử lý:
  1. Kiểm tra sự tồn tại của báo cáo vận hành kho (Picking Operations report). Nếu không tìm thấy, hệ thống báo lỗi và dừng xử lý.
  2. Cập nhật trường Đã in thành True.
  3. Thực thi hành động báo cáo để hiển thị nội dung in.
- Dữ liệu tự lấy: không có
- Kết quả: trường Đã in đổi giá trị; sinh báo cáo ở trạng thái chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Put in Pack
- Kích hoạt: nút Put in Pack trên Lệnh chuyển hàng
- Ai được chạy: tracking lot. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái thuộc (Nháp, Hoàn tất, Đã hủy). Thiếu thì hệ thống báo "There is nothing eligible to put in a pack. Either there are no quantities to put in in a pack or all products are already in a pack."
- Các bước xử lý:
  1. Hệ thống kiểm tra loại vận chuyển (picking_type) của các dòng hàng. Nếu các dòng hàng thuộc các loại vận chuyển khác nhau, hệ thống báo "You cannot pack products into the same package when they are from different transfers with different operation types."
  2. Hệ thống lọc ra các dòng hàng có số lượng lớn hơn 0 và chưa được đóng gói.
  3. Hệ thống kiểm tra các dòng hàng đã được lấy hàng (picked).
  4. Nếu có các dòng hàng đủ điều kiện, hệ thống kiểm tra điểm đến của các dòng hàng này.
  5. Hệ thống tạo mới gói hàng (package) và gán loại gói hàng dựa trên cấu hình sản phẩm.
  6. Nếu chỉ có một dòng hàng, hệ thống xác định vị trí đích dựa trên chiến lược đặt hàng (putaway strategy).
  7. Hệ thống cập nhật ID gói hàng cho các dòng hàng tương ứng.
  8. Nếu chỉ có một dòng hàng, hệ thống tạo mới bản ghi cấp độ gói hàng (package level).
  9. Nếu cấu hình loại vận chuyển có tự động in nhãn gói hàng và loại nhãn là PDF hoặc ZPL, hệ thống sẽ kích hoạt hành động in nhãn.
- Dữ liệu tự lấy: Vị trí đích lấy từ chiến lược đặt hàng (putaway strategy)
- Kết quả: Vị trí đích đổi giá trị; sinh gói hàng ở trạng thái chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Các nút dưới đây chưa lập phiếu (vượt giới hạn số phiếu của lần chạy): Cancel, Check Availability, Packages, Print Labels, Scraps, Unreserve, action_detailed_operations, action_picking_move_tree, action_see_returns, action_view_reception_report, action_view_stock_valuation_layers.

## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Vị trí nguồn, Vị trí đích, Công ty | "Your company was config disallow "Transfer goods directly" !" | [?] |
| Bấm nút Mark as Todo | "You must input Destination Warehouse !" | [?] |
| Bấm nút Validate | "Source Location or Destination Location of the transfer with this operation type must be configured in Location Type 'Asset Allocation'." | [?] |
| Bấm nút Validate | "No quantity available in stock with Lots/Serial Numbers '%s'!" | [?] |
| Bấm nút Validate | "The following field on Product is invalid: Asset Type" | [?] |
| Bấm nút Validate | "Please enable Product Traceability on %s product!" | [?] |
| Bấm nút Validate | "The product '%(product)s' of the transfer '%(picking)s' must be configured in automated valuation method!" | [?] |
| Bấm nút Validate | "The Expected Date cannot be set before purchase date/stock input date!" | [?] |
| Bấm nút Validate | "You must set a partner before validating the picking when you are using 2 step picking with auto create on the second transfer." | [?] |
| Bấm nút Validate | "No warehouse found for partner %s" | [?] |
| Bấm nút Validate | "No 2 step reception found for warehouse %s" | [?] |
| Bấm nút Validate | "You cannot validate the picking because the product %s is not from the source picking" | [?] |
| Bấm nút Validate | "Tracking by a lot/serial number must be applied for product '%s' with specific identification costing method!" | [?] |
| Bấm nút Validate | "Please fill 'Actual Movement Date' before validating. Use the 'Fill Actual Movement Date' button to set the delivery date." | [?] |
| Bấm nút Print | "Don't have a template. You need to add a template print in Stock Picking Type" | [?] |
| Bấm nút Create Transfer | "Some pickings have already created second transfer." | [?] |
| Bấm nút Create Transfer | "There are multiple picking types. Please select pickings with the same picking type." | [?] |
| Bấm nút Check Availability | "Nothing to check the availability for." | [?] |
| Bấm nút Print | "The Picking Operations report has been deleted so you cannot print at this time unless the report is restored." | [?] |
| Bấm nút Put in Pack | "There is nothing eligible to put in a pack. Either there are no quantities to put in a pack or all products are already in a pack." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "Reference must be unique per company!" | [?] |

## Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
|---|---|---|
| Mã tham chiếu | Tất cả | Không sửa tay |
| Chứng từ | Đã hủy, Hoàn tất | Khóa |
| Đơn hàng trậm trễ của | Tất cả | Không sửa tay |
| Chính sách vận chuyển | Đã hủy, Hoàn tất | Khóa |
| Trạng thái | Tất cả | Không sửa tay (tự tính hoặc tự lấy) |
| Nhóm thu mua | Tất cả | Không sửa tay (tính hoặc tự lấy) |
| Ngày đã lên lịch | Đã hủy, Hoàn tất | Khóa |
| Ngày lệnh chuyển hàng | Tất cả | Không sửa tay |
| Vị trí nguồn | Hoàn tất | Khóa |
| Vị trí đích | Hoàn tất | Khóa |
| Dịch chuyển tồn kho | Hoàn tất và Bị khóa | Khóa |
| Loại hoạt động | Theo điều kiện trên màn hình | Khóa |
| Loại hoạt động | Tất cả | Không sửa tay (tự tính hoặc tự lấy) |
| Liên hệ | Đã hủy, Hoàn tất | Khóa |
| Công ty | Tất cả | Không sửa tay (tự tính hoặc tự lấy) |
| Người phụ trách | Đã hủy, Hoàn tất | Khóa |
| Chỉ định bên sở hữu | Đã hủy, Hoàn tất | Khóa |
| Sản phẩm | Tất cả | Không sửa tay (tự tính hoặc tự lấy) |
| Số lô/sê-ri | Tất cả | Không sửa tay (tự tính hoặc tự lấy) |
| Hiển thị hoạt động chi tiết | Luôn khóa trên một số màn hình | Khóa |
| Điền trước hoạt động chi tiết | Luôn khóa trên một số màn hình | Khóa |
| Mức độ đóng gói | Hoàn tất | Khóa |
| Yêu cầu mua hàng | Tất cả | Không sửa tay |
| Đơn mua hàng | Tất cả | Không sửa tay (tự tính hoặc tự lấy) |
| Waste Material | Tất cả | Không sửa tay |
| Job Order | Tất cả | Không sửa tay |
| Destination Warehouse | Khác Nháp | Khóa |
| Invoices | Tất cả | Không sửa tay |
| Phiếu thông quan nhập khẩu | Tất cả | Không sửa tay (tự tính hoặc tự lấy) |
| IPC | Luôn khóa trên một số màn hình | Khóa |
| IPC Description | Đã hủy, Hoàn tất | Khóa |

Chi tiết thêm/xóa:
- Không có dữ kiện về việc thêm hoặc xóa dòng mới trong chứng từ. [?]

Xóa chứng từ:
- Hệ thống kiểm tra nếu các bút toán liên quan chưa hoàn tất trước khi cho phép xóa.
- Khi xóa, hệ thống sẽ gọi hành động hủy cho các bút toán liên quan.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

không có

## Liên kết phân hệ khác

Khi thực hiện Lệnh chuyển hàng, hệ thống có các liên kết và tác động đến các phân hệ khác như sau:

Kho
- Phiếu kho: Hệ thống tạo mới phiếu kho khi thực hiện các hành động liên quan đến việc chuyển hàng.
- Trình in phiếu kho: Khi thực hiện hành động in báo cáo hợp nhất, hệ thống tạo mới bản ghi trên Trình in phiếu kho để hiển thị các mẫu báo cáo liên quan.
- Chuyển sản phẩm (Chi tiết phiếu kho): Hệ thống thực hiện các thao tác liên quan đến việc lấy dữ liệu từ mã vạch để cập nhật vào Chi tiết phiếu kho.
- Kiện hàng: Hệ thống thực hiện các thao tác liên quan đến việc đưa sản phẩm vào Kiện hàng.
- Điểm đến của kiện hàng: Hệ thống thực hiện các thao tác liên quan đến việc kiểm tra Điểm đến của kiện hàng.
- Chọn bố cục trang tính để in nhãn lô và Chọn bố cục trang tính để in nhãn: Hệ thống thực hiện các thao tác liên quan đến việc lấy dữ liệu báo cáo in nhãn.

Cảnh báo
- Cảnh báo: Hệ thống hiển thị các cửa sổ cảnh báo liên quan đến việc lệch ngày trên các chứng từ mua hàng hoặc bán hàng.

Chưa xác định [?] các tác động cụ thể sang phân hệ Kế toán và Lương từ dữ kiện được cung cấp.

## Báo cáo liên quan

Return slip
- Nơi mở: Trong chứng từ Lệnh chuyển hàng.
- Người xem: Chưa xác định [?].
- Tham số lọc: Chưa xác định [?].
- Nguồn dữ liệu và điều kiện chọn dòng: Chưa xác định [?].
- Định dạng: PDF.
- Khổ giấy: Chưa xác định [?].
- In nhiều bản ghi: Chưa xác định [?].
- Ngôn ngữ in: Chưa xác định [?].
- Lưu bản in thành tệp đính kèm: Chưa xác định [?].

Reception Report
- Nơi mở: Chưa xác định [?].
- Người xem: Chưa xác định [?].
- Tham số lọc: Chưa xác định [?].
- Nguồn dữ liệu và điều kiện chọn dòng: Chưa xác định [?].
- Định dạng: PDF.
- Khổ giấy: Chưa xác định [?].
- In nhiều bản ghi: Chưa xác định [?].
- Ngôn lượng in: Chưa xác định [?].
- Lưu bản in thành tệp đính kèm: Chưa xác định [?].

Picking Operations
- Nơi mở: Trong chứng từ Lệnh chuyển hàng.
- Người xem: Chưa xác định [?].
- Tham số lọc: Chưa xác định [?].
- Nguồn dữ liệu và điều kiện chọn dòng: Chưa xác định [?].
- Định dạng: PDF.
- Khổ giấy: Chưa xác định [?].
- In nhiều bản ghi: Chưa xác định [?].
- Ngôn lượng in: Chưa xác định [?].
- Lưu bản in thành tệp đính kèm: Chưa xác định [?].

Delivery Slip
- Nơi mở: Trong chứng từ Lệnh chuyển hàng.
- Người xem: Chưa xác định [?].
- Tham số lọc: Chưa xác định [?].
- Nguồn dữ liệu và điều kiện chọn dòng: Chưa xác định [?].
- Định dạng: PDF.
- Khổ giấy: Chưa xác định [?].
- In nhiều bản ghi: Chưa xác định [?].
- Ngôn lượng in: Chưa xác định [?].
- Lưu bản in thành tệp đính kèm: Chưa xác định [?].

Packages
- Nơi mở: Trong chứng từ Lệnh chuyển hàng.
- Người xem: Chưa xác định [?].
- Tham số lọc: Chưa xác định [?].
- Nguồn dữ liệu và điều kiện chọn dòng: Chưa xác định [?].
- Định dạng: PDF.
- Khổ giấy: Chưa xác định [?].
- In nhiều bản ghi: Chưa xác định [?].
- Ngôn lượng in: Chưa xác định [?].
- Lưu bản in thành tệp đính kèm: Chưa xác định [?].

Accounting Delivery Report (XLSX)
- Nơi mở: Trong chứng từ Lệnh chuyển hàng.
- Người xem: Chưa xác định [?].
- Tham số lọc: Chưa xác định [?].
- Nguồn dữ liệu và điều kiện chọn dòng: Chưa xác định [?].
- Định dạng: Excel (XLSX).
- Khổ giấy: Chưa xác định [?].
- In nhiều bản ghi: Chưa xác định [?].
- Ngôn lượng in: Chưa xác định [?].
- Lưu bản in thành tệp đính kèm: Chưa xác định [?].

Accounting Delivery Report (PDF)
- Nơi mở: Trong chứng từ Lệnh chuyển hàng.
- Người xem: Chưa xác định [?].
- Tham số lọc: Chưa xác định [?].
- Nguồn dữ liệu và điều kiện chọn dòng: Chưa xác định [?].
- Định dạng: PDF.
- Khổ giấy: Chưa xác định [?].
- In nhiều bản ghi: Chưa xác định [?].
- Ngôn lượng in: Chưa xác định [?].
- Lưu bản in thành tệp đính kèm: Chưa xác định [?].

CC1-KDVT-01-BM20_HANDOVER_AND_RECEIPT_OF_GOODS_REPORT
- Nơi mở: Chưa xác định [?].
- Người xem: Chưa xác định [?].
- Tham số lọc: Chưa xác định [?].
- Nguồn dữ liệu và điều kiện chọn dòng: Chưa xác định [?].
- Định dạng: PDF.
- Khổ giấy: Chưa xác định [?].
- In nhiều bản ghi: Chưa xác định [?].
- Ngôn lượng in: Chưa xác định [?].
- Lưu bản in thành tệp đính kèm: Chưa xác định [?].

[CC1-KDVT] BIEN BAN GIAO NHAN VAT TU KHAC - XLSX
- Nơi mở: Trong chứng từ Lệnh chuyển hàng.
- Người xem: Chưa xác định [?].
- Tham số lọc: Chưa xác định [?].
- Nguồn dữ liệu và điều kiện chọn dòng: Chưa xác định [?].
- Định dạng: Excel (XLSX).
- Khổ giấy: Chưa xác định [?].
- In nhiều bản ghi: Chưa xác định [?].
- Ngôn lượng in: Chưa xác định [?].
- Lưu bản in thành tệp đính kèm: Chưa xác định [?].

[CC1-KDVT] BIEN BAN GIAO NHAN VAT TU KHAC - PDF
- Nơi mở: Trong chứng từ Lệnh chuyển hàng.
- Người xem: Chưa xác định [?].
- Tham số lọc: Chưa xác định [?].
- Nguồn dữ liệu và điều kiện chọn dòng: Chưa xác định [?].
- Định dạng: PDF.
- Khổ giấy: Chưa xác định [?].
- In nhiều bản ghi: Chưa xác định [?].
- Ngôn lượng in: Chưa xác định [?].
- Lưu bản in thành tệp đính kèm: Chưa xác định [?].

[CC1-KDVT] BIEN BAN GIAO NHAN VAT TU THEP - XLSX
- Nơi mở: Trong chứng từ Lệnh chuyển hàng.
- Người xem: Chưa xác định [?].
- Tham số lọc: Chưa xác định [?].
- Nguồn dữ liệu và điều kiện chọn dòng: Chưa xác định [?].
- Định dạng: Excel (XLSX).
- Khổ giấy: Chưa xác định [?].
- In nhiều bản ghi: Chưa xác định [?].
- Ngôn lượng in: Chưa xác định [?].
- Lưu bản in thành tệp đính kèm: Chưa xác định [?].

[CC1-KDVT] BIEN BAN GIAO NHAN VAT TU THEP - PDF
- Nơi mở: Trong chứng từ Lệnh chuyển hàng.
- Người xem: Chưa xác định [?].
- Tham số lọc: Chưa xác định [?].
- Nguồn dữ liệu và điều kiện chọn dòng: Chưa xác định [?].
- Định dạng: PDF.
- Khổ giấy: Chưa xác định [?].
- In nhiều bản ghi: Chưa xác định [?].
- Ngôn lượng in: Chưa xác định [?].
- Lưu bản in thành tệp đính kèm: Chưa xác định [?].

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| User | có | có | có | có |
| Administrator | có | có | có | có |
| Show Accounting Features - Readonly | có | - | - | - |
| Billing | có | có | có | - |
| User | có | có | có | có |
| Administrator | có | có | có | có |
| User | có | có | có | có |
| User: Own Documents Only | có | có | có | - |
| Administrator | có | có | có | có |
| Portal | có | - | - | - |
| material delivery user | có | - | - | - |

Quyền truy cập và quy tắc lọc bản ghi được thiết lập dựa trên nhóm người dùng và quyền hạn của từng loại chứng từ. Hệ thống áp dụng quy tắc gộp: quyền truy cập mẫu (model) cộng gộp với quyền của nhóm; các quy tắc toàn cục phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện.

Đối với các dữ liệu đa công ty, hệ thống có trường Công ty và áp dụng quy tắc lọc theo công ty để đảm bảo người dùng chỉ thấy dữ liệu của công ty đang chọn. Các nhóm người dùng cụ thể như Nhân viên kho, Quản lý kho, Nhân viên mua hàng, Quản lý mua hàng, Nhân viên bán hàng, Quản lý bán hàng và Người dùng cổng thông tin được cấp quyền xem, tạo, chỉnh sửa hoặc xóa chứng từ tùy theo vai trò. Nhóm Người dùng giao hàng vật tư chỉ có quyền xem.

Một số nút chức năng như Đánh dấu là việc cần làm, Kiểm tra khả dụng, Xác nhận, In, Trả hàng, Hủy, Đưa vào gói và Bút toán được giới hạn cho các nhóm cụ thể. Các chức năng như Xác nhận, Xác nhận, Sao chép và các hàm tính toán vị trí được thực thi vượt phân quyền.

> **Lưu ý:** Quyền hạn cụ thể của từng vai trò đối với từng loại chứng từ chưa xác định [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Đơn hàng trậm trễ | Danh sách dòng con của chứng từ | Lệnh chuyển hàng |
| Trả hàng | Danh sách dòng con của chứng từ | Lệnh chuyển hàng |
| Dịch chuyển tồn kho | Danh sách dòng con của chứng từ | Dịch chuyển kho |
| Dịch chuyển tồn kho | Danh sách dòng con của chứng từ | Dịch chuyển kho |
| Hoạt động | Danh sách dòng con của chứng từ | Chuyển sản phẩm (Chi tiết phiếu kho) |
| Hoạt động không có đóng gói | Danh sách dòng con của chứng từ | Chuyển sản phẩm (Chi tiết phiếu kho) |
| Mức độ đóng gói | Danh sách dòng con của chứng từ | - |
| Chi tiết ID mức độ đóng gói | Danh sách dòng con của chứng từ | - |
| Thiết bị | Danh sách dòng con của chứng từ | Thiết bị bảo trì |
| Phát sinh kế toán | Danh sách dòng con của chứng từ | Phát sinh KT |
| Bút toán kế toán | Danh sách dòng con của chứng từ | Bút toán sổ nhật ký |
| Source Transfers | Danh sách dòng con của chứng từ | Lệnh chuyển hàng |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-S-039 | Hệ thống bỏ qua logic xử lý của các tầng trước khi thực hiện lập lịch hoạt động cho yêu cầu vật tư vì hàm ghi đè không gọi super(). | Có thể gây ra lỗi logic nghiệp vụ nếu các tầng trước có các ràng buộc hoặc kiểm tra dữ liệu bắt buộc. | Cao | Code | [Hồ sơ kỹ thuật](../../_tech/SCM/stock_picking.md#chuỗi-hàm-và-ghi-đè) | Sửa hoặc thay bằng chức năng chuẩn Odoo 17 nếu có thể. |
| HT-S-040 | Hệ thống sử dụng truy vấn SQL trực tiếp để đếm số lượng tờ khai nhập khẩu, bỏ qua cơ chế phân quyền và quy tắc bản ghi của Odoo. | Người dùng có thể nhìn thấy dữ liệu của các đơn hàng hoặc phiếu nhập kho khác mà họ không được phép truy cập. | Cao | Code | [Hồ sơ kỹ thuật](../../_tech/SCM/stock_picking.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |
| HT-S-041 | Hệ thống sử dụng tham chiếu cứng đến giao diện mẫu của Odoo chuẩn thay vì cấu hình qua hệ thống Action. Việc thay đổi cấu hình giao diện này gây khó khăn cho việc nâng cấp hệ thống. | Thay đổi hành vi chuẩn của Odoo gây khó hiện cho việc nâng cấp hệ thống. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/SCM/stock_picking.md#chuỗi-hàm-và-ghi-đè) | Sửa hoặc thay bằng chức năng chuẩn cấu hình qua hệ thống Action. |
| HT-S-042 | Hệ thống sử dụng tham chiếu cứng đến hành động xem danh sách phiếu nhập xuất tồn kho, không cho phép thay đổi hành động mặc định hoặc cấu hình hành động này từ giao diện. | Thay đổi hành vi chuẩn của ứng dụng làm khó nâng cấp hệ thống. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/SCM/stock_picking.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |
| HT-S-043 | Hệ thống sử dụng tham chiếu cứng đến báo cáo chuẩn của Odoo thay vì cấu hình mẫu báo cáo. Khi không có cấu hình mẫu báo cáo cho loại hàng hóa/chi tiết đơn hàng, hệ thống mặc định sử dụng `stock.action_report_picking`. | Thay đổi hành ứng vi của hành vi chuẩn của cấu trúc báo cáo và có thể gây khó khăn khi nâng cấp hệ thống. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/SCM/stock_picking.md#chuỗi-hàm-và-ghi-đè) | Sửa hoặc thay bằng chức năng chuẩn chuẩn Odoo 17: Sử dụng cấu hình mẫu báo cáo (Report Template) để quản lý báo cáo tùy chỉnh. |
| HT-S-044 | Hệ thống sử dụng tham chiếu cứng đến các hành động báo cáo của Odoo chuẩn và các hành động tùy chỉnh của hệ thống. Việc sử dụng tham chiếu cứng này có thể gây khó khăn khi nâng cấp hoặc thay đổi cấu hình báo cáo. | Thay đổi hành vi chuẩn của Odoo gây khó nâng cấp. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/SCM/stock_picking.md#chuỗi-hàm-và-ghi-đè) | Sửa hoặc thay bằng chức năng chuẩn Odoo 17. |
| HT-S-045 | Hệ thống thực hiện ghi đè chồng chéo nhiều tầng trên cùng một chức năng xử lý sau khi hoàn tất đơn hàng. Chỉ có logic của module cuối cùng và các tầng gọi đến hàm gốc của Odoo mới có hiệu ứng. | Gây khó khăn cho việc bảo trì và nâng cấp hệ thống do logic nghiệp vụ bị phân mảnh. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/SCM/stock_picking.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |
| HT-S-045 | Hệ thống có nhiều lớp ghi đè chồng chéo lên nhau trên cùng một chức năng tự động tạo lô hàng. Chỉ có lớp ghi đè cuối cùng và các tầng gọi đến hàm gốc của nó mới có hiệu trình lực. | Gây khó khăn cho việc bảo trì và nâng cấp hệ thống vì hành vi của các lớp trung gian bị bỏ qua. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/SCM/stock_picking.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |
| HT-S-046 | Nhiều module cùng ghi đè hàm xác nhận của phiếu xuất kho, dẫn đến việc chỉ có logic của module cuối cùng trong chuỗi ghi đè mới có hiệu ứng. | Có thể gây khó khăn cho việc bảo trì và nâng cấp hệ thống vì hành vi chuẩn của Odoo được thay đổi bởi nhiều lớp tùy chỉnh. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/SCM/stock_picking.md#chuỗi-hàm-và-ghi-đè) | Sửa hoặc thay bằng chức năng chuẩn Odoo 17 nếu có thể. |
| HT-S-048 | Hệ thống sử dụng quyền hệ thống để kiểm tra sự tồn tại của Kho đích trong quy trình xác nhận chuyển kho nội bộ. | Việc sử dụng quyền hệ thống ở đây là cần thiết để đảm bảo người dùng có quyền truy cập vào dữ liệu Kho đích, tránh lỗi khi người dùng không có quyền xem Warehouse. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/SCM/stock_picking.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |
| HT-S-049 | Hệ thống sử dụng quyền hệ thống để lọc các phiếu xuất kho đã hoàn thành nhằm mục đích lập kế hoạch cung ứng vật tư. | Đảm bảo quy trình lập kế hoạch cung ứng vật tư diễn ra trơn lỳ nếu người dùng không có quyền truy cập vào các phiếu xuất kho của các bộ phận khác. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/SCM/stock_picking.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên |
| HT-S-047 | Hệ thống sử dụng quyền hệ thống để kiểm tra và gục gán vị trí đích cho các chứng từ chuyển kho liên thông, đảm bảo dữ liệu từ kho khác công ty có thể được truy cập. | Dữ liệu từ kho khác công ty có thể được truy cập khi xử lý giao dịch giữa các công ty. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/SCM/stock_picking.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/SCM/stock_picking.md](../../_tech/SCM/stock_picking.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
