---
title: Yêu cầu mua hàng
linh_vuc: Dự án & Thi công
loai: chung_tu
model: material.purchase.requisition
do_tin_cay: Code+View
cap_nhat: 2026-11-23
---
# Yêu cầu mua hàng

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs) sinh ngày 2026-11-23 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ yêu cầu mua hàng
- [Ai thao tác](#phân-quyền): Nhân viên yêu cầu, Bộ phận phê duyệt
- [Quy trình](#quy-trình): Tạo mới -> Phê duyệt -> Nhận hàng
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Reset to Draft
- [Chặn chính](#quy-tắc-chặn): Không cho phép Reset to Draft khi ở trạng thái Đã hủy, Rejected, Đã giải ngân
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): Liên kết với đơn mua hàng và phiếu nhập kho

## Hỏi đáp nhanh

#### Yêu cầu mua hàng: Bấm nút Approve thì hệ thống làm gì?
Cách hỏi khác: nút Approve có tác dụng gì; khi bấm Approve hệ thống cập nhật gì
Hệ thống tự động lấy ngày hiện tại gán vào trường Ngày phê duyệt và tìm kiếm nhân viên tương ứng với người dùng đang thực hiện để gán vào trường Người phê duyệt. Sau đó, hệ thống cập nhật trạng thái sang Approved và cập nhật số lượng sản phẩm trên các bản kế hoạch vật tư liên quan.
Xem mục Phê duyệt.

#### Yêu cầu mua hàng: Tại sao không thể bấm nút Create Picking và PO khi trạng thái không phải là Approved?
Cách hỏi khác: vì sao báo lỗi khi tạo đơn mua; điều kiện để bấm nút Create Picking and PO
Hệ thống yêu cầu trạng thái chứng từ phải khác Approved để thực hiện thao tác này. Nếu không thỏa mãn, hệ thống sẽ báo "Please create some requisition lines."
Xem mục Create Picking and PO.

#### Yêu cầu mua hàng: Yép cầu mua hàng: Bấm nút Reset to Draft thì hệ thống làm gì?
Cách hỏi khác: nút Đặt lại thành bản thảo làm gì; khi bấm Reset to Draft hệ thống cập nhật gì
Hệ thống cập nhật trạng thái chứng từ về bản thảo.
Xem mục Đặt lại thành bản thảo.

#### Yêu cầu mua hàng: Tại sao không thể bấm nút Reset to Draft khi ở trạng thái Đã hủy, Rejected hoặc Đã giải ngân?
Cách hỏi khác: tại sao không cho Reset to Draft ở trạng thái Đã hủy; nút Reset to Draft bị khóa khi nào
Hệ thống chặn thao tác này khi chứng từ đang ở các trạng thái Đã hủy, Rejected hoặc Đã giải ngân.
Xem mục Quy trình.

#### Yêu cầu mua hàng: Lỡ thao tác sai thì xử lý thế nào?
Cách hỏi khác: nếu bấm nhầm nút thì làm sao; làm sao để đưa chứng từ về trạng thái ban đầu
Nếu chứng từ ở trạng thái Đã hủy, Rejected hoặc Đã giải ngân, người dùng có thể nhấn nút Đặt lại thành bản thảo để đưa chứng từ về trạng thái ban đầu.
Xem mục Đặt lại thành bản thảo.

#### Yêu cầu mua hàng: Khi bấm nút Approve thì hệ thống làm gì?
Cách hỏi khác: bấm nút Approve thì hệ thống làm gì; phê duyệt yêu cầu mua hàng như thế nào
Hệ thống tự động lấy ngày hiện tại gán vào trường Ngày phê duyệt và tìm kiếm nhân viên tương ứng với người dùng đang thực hiện thao tác để gán vào trường Người phê duyệt. Trạng thái của Yêu cầu mua hàng chuyển sang Approved và hệ thống cập nhật số lượng sản phẩm trên các bản kế hoạch vật tư liên quan.
Ví dụ: Người dùng bấm nút Approve khi Yêu cầu mua hàng đang ở trạng trạng thái Waiting Department Approval -> Hệ thống cập nhật Ngày phê duyệt là ngày hiện tại, Người phê duyệt là người đang thao tác, trạng thái chuyển sang Approved và cập nhật số lượng trên bản kế hoạch vật tư.
Xem mục Nút bấm và chức năng.

#### Yêu cầu mua hàng: Trạng thái New được tự động điền như thế nào?
Cách hỏi khác: trạng thái New tự lấy từ đâu; sửa được không
Trạng thái lấy giá trị New lúc tạo mới. Trường này không cho phép sửa khi trạng thái khác New.
Ví dụ: Khi người dùng tạo mới chứng từ, hệ thống tự động gán giá trị New cho trường Trạng thái.
Xem mục Giá trị tự động điền.

#### Yêu cầu mua hàng: Khi bấm nút Create Picking and PO thì hệ thống làm gì?
Cách hỏi khác: nút Create Picking and PO làm gì; tạo phiếu xuất và đơn mua như thế nào
Hệ thống kiểm tra các dòng yêu cầu mua hàng và kiểm tra các điều kiện về vị trí nguồn, loại phiếu xuất kho và vị trí đích nếu là loại nội bộ. Hệ thống tạo phiếu xuất kho mới và đơn mua hàng dựa trên các dòng yêu cầu mua hàng, sau đó cập nhật trạng thái thành Picking / Purchase Created.
Xem mục Nút bấm và chức năng.

#### Yêu cầu mua hàng: Ai được quyền bấm nút Approve?
Cách hỏi khác: ai được phê duyệt yêu cầu mua hàng; quyền bấm nút Approve là gì
Người dùng thuộc nhóm Material Purchase Requisition User được quyền thực hiện.
Xem mục Nút bấm và chức năng.

#### Yêu cầu mua hàng: Khi bấm nút Confirm thì hệ thống làm gì?
Cách hỏi khác: nút Confirm làm gì; xác nhận yêu cầu mua hàng như thế nào
Hệ thống kiểm tra số lượng kế hoạch vật tư, cập nhật thông tin xác nhận (Người xác nhận, Ngày xác nhận), cập nhật ngày gửi và cập nhật số lượng lũy kế cho các dòng yêu cầu. Trạng thái chuyển sang Waiting Department Approval.
Xem mục Nút bấm và chức năng.

#### Yêu cầu mua hàng: Khi bấm nút Nhận hàng thì hệ thống làm gì?
Cách hỏi khác: nút Nhận hàng làm gì; nhận hàng như thế nào
Hệ thống cập nhật các trường Ngày nhận và Trạng thái. Chứng từ chuyển sang trạng thái đã nhận.
Xem mục Hướng dẫn thao tác.

## Cấu hình trước khi dùng

Đường dẫn menu:
- Requisitions ‣ Purchase Requisition ‣ Purchase Requisitions
- Jobs ‣ Materials / BOQ ‣ Material Requisitions/ BOQ

Danh mục cần khai báo trước:
- Phòng ban
- Nhân viên
- Quản lý phòng ban
- Người phê duyệt
- Người từ chối
- Công ty
- Đơn vị tiền tệ
- Kho nguồn
- Tài khoản phân tích
- Kho đích
- Lấy hàng nội bộ
- Người chịu trách nhiệm yêu cầu
- Người xác nhận
- Loại lấy hàng
- Yêu cầu bảo trì
- Lệnh sản xuất / Đơn hàng
- Người dùng lệnh sản xuất / Đơn hàng
- Dự án
- Đơn mua hàng (viết tắt: đơn mua)
- Khách hàng
- Bảng chi phí công việc
- Nhà thầu phụ
- Hợp đồng thầu phụ

Tham số cần bật: không có

Cách cấp số chứng từ: Hệ thống tự động cấp số theo chuỗi định danh với tiền tố EPR và độ dài 5 ký tự.

## Quy trình

New -> Waiting Department Approval -> Waiting IR Approval -> Approved -> Picking / Purchase Created -> Đã giải ngân / Rejected / Đã hủy

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
|---|---|---|---|---|
| New | Waiting Department Approval | Confirm | user | Trạng thái khác New |
| Waiting Department Approval | Waiting IR Approval | Department Approve | Material Purchase Requistion Department Manager | Trạng thái khác Waiting Department Approval |
| Waiting IR Approval | Approved | Approve | Material Purchase Requisition User | Trạng thái khác Waiting IR Approval |
| Approved | Picking / Purchase Created | Create Picking and PO | Material Purchase Requisition User | Trạng thái khác Approved |
| Picking / Purchase Created | Đã giải ngân | Received | - | Chưa xác định [?] |
| Waiting Department Approval, Approved, Waiting IR Approval | Rejected | Reject | Material Purchase Requistion Department Manager, Material Purchase Requisition User, purchase requisition manager | Trạng thái không thuộc (Waiting Department Approval, Approved, Waiting IR Approval) |
| New | Đã hủy | Cancel | user | Trạng thái khác New |
| Đã hủy, Rejected, Đã giải ngân | New | Reset to Draft | - | Trạng thái không thuộc (Đã hủy, Rejected, Đã giải ngân) |

## Hướng dẫn thao tác

1. Nhấn nút Confirm.
2. Hệ thống cập nhật các trường: Ngày xác nhận, Người xác nhận, Trạng thái và Ngày gửi.
3. Chứng từ chuyển sang trạng thái đã xác nhận.

### Phê duyệt bộ phận
1. Nhấn nút Phê duyệt bộ phận.
2. Hệ thống cập nhật các trường: Ngày phê duyệt bộ phận, Quản lý bộ phận và Trạng thái.
3. Chứng từ chuyển sang trạng thái đã phê duyệt bộ phận.

### Phê duyệt
1. Nhấn nút Phê duyệt.
2. Hệ thống cập nhật các trường: Ngày phê duyệt, Người phê duyệt và Trạng thái.
3. Chứng từ chuyển sang trạng thái đã phê duyệt.

### Tạo lệnh lấy hàng và đơn mua
1. Nhấn nút Tạo lệnh lấy hàng và đơn mua.
2. Hệ thống cập nhật trạng thái chứng từ.

### Nhận hàng
1. Nhấn nút Nhận hàng.
2. Hệ thống cập nhật các trường: Ngày nhận và Trạng thái.
3. Chứng từ chuyển sang trạng thái đã nhận.

### Từ chối
1. Nhấn nút Từ chối.
2. Hệ thống cập nhật các trường: Ngày từ chối, Người từ chối và Trạng thái.
3. Chứng từ chuyển sang trạng thái đã từ chối.

### Hủy
1. Nhấn nút Hủy.
2. Hệ thống cập nhật trạng thái chứng từ.
3. Chứng từ chuyển sang trạng thái đã hủy.

### Đặt lại thành bản thảo
1. Nhấn nút Đặt lại thành bản thảo.
2. Hệ thống cập nhật trạng thái chứng từ về bản thảo.

### Cập nhật nhà cung cấp cho các dòng
1. Nhấn nút Cập nhật nhà cung cấp cho các dòng.
2. Hệ thống hiển thị thông báo xác nhận: Bạn có chắc chắn muốn cập nhật nhà cung cấp cho tất cả các dòng không?
3. Hệ thống cập nhật thông tin nhà cung cấp cho các dòng sản phẩm.

### Yêu cầu tạm ứng nhân viên
1. Nhấn nút Yêu cầu tạm ứng nhân viên.
2. Hệ thống cập nhật trạng thái chứng từ.

### Xem tạm ứng nhân viên
1. Nhấn nút Xem tạm ứng nhân viên.
2. Hệ thống hiển thị thông tin tạm ứng nhân viên khi số lượng tạm ứng nhân viên bằng 0.

### Các tác vụ khác
- Cập nhật bảng giá thành công việc: Nhấn nút cập nhật bảng giá thành công việc.
- Cập nhật phân bổ phân tích: Nhấn nút cập nhật phân bổ phân tích.
- Tạo lệnh lấy hàng: Nhấn nút Tạo lệnh lấy hàng.
- Tạo đơn mua: Nhấn nút Tạo đơn mua.
- So sánh: Nhấn nút So sánh.
- Dòng giá thành công việc: Nhấn nút Dòng giá thành công việc.
- Chứng từ: Nhấn nút Chứng từ.
- Danh mục: Nhấn nút Danh mục.
- Lấy hàng nội bộ: Nhấn nút Lấy hàng nội bộ.
- Đơn mua: Nhấn nút Đơn mua.

## Kịch bản minh họa

Kịch bản này mô tả quy trình từ khi tạo yêu cầu đến khi hoàn tất việc tạo phiếu xuất kho và đơn mua hàng cho các mặt hàng nội bộ.

1. Người dùng tạo mới Yêu cầu mua hàng với các dòng sản phẩm thuộc loại nội bộ (internal).
2. Người dùng bấm nút Xác nhận (Confirm). Hệ thống tự động lấy Ngày xác nhận và Ngày gửi là thời gian hiện tại, gán Người xác nhận từ nhân viên thực hiện và chuyển trạng thái sang Chờ phê duyệt bộ phận (Waiting Department Approval).
3. Quản lý bộ phận thực hiện thao tác Phê duyệt bộ phận (Department Approve) để chuyển trạng thái sang Chờ phê duyệt IR (Waiting IR Approval).
4. Người dùng thực hiện thao tác Phê duyệt (Approve). Hệ thống tự động lấy Ngày phê duyệt là ngày hiện tại, Người phê duyệt là người đang thao tác, chuyển trạng trạng thái sang Đã phê duyệt (Approved) và cập nhật số lượng trên bản kế hoạch vật tư.
5. Người dùng bấm nút Tạo phiếu xuất kho và đơn mua hàng (Create Picking and PO). Hệ thống kiểm tra các dòng yêu cầu:
   - Đối tác lấy từ Người dùng yêu cầu.
   - Vị trí nguồn lấy từ Vị trí yêu cầu.
   - Vị trí đích lấy từ Vị trí đích yêu cầu.
   - Loại phiếu xuất kho lấy từ Loại phiếu xuất kho tùy chỉnh.
   - Ghi chú lấy từ Lý do yêu cầu.
   - Sản phẩm lấy từ Sản phẩm trên dòng yêu cầu.
   - Số lượng lấy từ Số lượng trên dòng yêu cầu.
   - Đơn vị tính lấy từ Đơn vị tính trên dòng yêu cầu.
6. Hệ thống chuyển trạng thái thành Picking / Purchase Created, đồng thời sinh ra phiếu xuất kho và đơn mua hàng. Bút toán Nợ/Có được ghi nhận theo trường cấu hình.

### Kịch bản phê duyệt và từ chối
Kịch bản này mô tả quy trình xử lý khi yêu cầu mua hàng không được phê duyệt ở các bước trung gian.

1. Người dùng tạo mới Yêu cầu mua hàng và bấm nút Xác nhận (Confirm) để chuyển sang trạng thái Chờ phê duyệt bộ phận (Waiting Department Approval).
2. Quản lý bộ phận kiểm tra yêu cầu và thực hiện thao tác Phê duyệt bộ phận (Department Approve) để chuyển sang trạng thái Chờ phê duyệt IR (Waiting IR Approval).
3. Người dùng thực hiện thao tác Phê duyệt (Approve) để chuyển trạng thái sang Đã phê duyệt (Approved).
4. Tại trạng thái Đã phê duyệt (Approved), Quản lý bộ phận hoặc Người dùng thực hiện thao tác Từ chối (Reject) do yêu cầu không đủ điều kiện hoặc sai quy định.
5. Hệ thống chuyển trạng thái sang Bị từ chối (Rejected).
6. Người dùng thực hiện thao tác Đặt lại bản thảo (Reset to Draft) để đưa yêu cầu về trạng thái Mới (New) và tiếp tục quy trình từ bước Xác nhận.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (68 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Number | Number | Số thứ tự của yêu cầu mua hàng. | Tùy chỉnh Xboss |
| State | State | Trạng thái hiện tại của yêu cầu mua hàng. | Tùy chỉnh Xboss |
| Requisition Date | Requisition Date | Ngày yêu cầu mua hàng. | Tùy chỉnh Xboss |
| Department | Department | Bộ phận yêu cầu mua hàng. | Tùy chỉnh Xboss |
| Employee | Employee | Nhân viên yêu cầu mua hàng. | Tùy chỉnh Xboss |
| Department Manager | Department Manager | Quản lý bộ phận phê duyệt. | Tùy chỉnh Xboss |
| Department Manager Reject | Department Manager Reject | Department Manager Reject | Tùy chỉnh Xboss |
| Approved by | Approved by | - | Tùy chỉnh Xboss |
| Rejected by | Rejected by | Nhân viên thực hiện từ chối. | Tùy chỉnh Xboss |
| Company | Company | Công ty quản lý yêu cầu. | Tùy chỉnh Xboss |
| Currency | Currency | Đơn vị tiền tệ của yêu cầu. | Tùy chỉnh Xboss |
| Source Location | Source Location | Địa điểm nguồn của yêu cầu. | Tùy chỉnh Xboss |
| Purchase Requisitions Line | Purchase Requisitions Line | Danh sách chi tiết yêu cầu mua hàng. | Tùy chỉnh Xboss |
| Requisition Deadline | Requisition Deadline | Hạn chót cần sản phẩm. | Tùy chỉnh Xboss |
| Date Done | Date Done | Ngày hoàn thành yêu cầu mua hàng. | Tùy chỉnh Xboss |
| Department Approval Date | Department Approval Date | Ngày quản lý bộ phận phê duyệt. | Tùy chỉnh Xboss |
| Department Manager Reject Date | Department Manager Reject Date | Ngày quản lý bộ phận từ chối. | Tùy chỉnh Xboss |
| Rejected Date | Rejected Date | Ngày người dùng từ chối. | Tùy chỉnh Xboss |
| Approved Date | Approved Date | Ngày người dùng phê duyệt. | Tùy chỉnh Xboss |
| Received Date | Received Date | - | Tùy chỉnh Xboss |
| Reason for Requisitions | Reason for Requisitions | Lý do yêu cầu mua hàng. | Tùy chỉnh Xboss |
| Analytic Account | Analytic Account | Tài khoản phân tích. | Tùy chỉnh Xboss |
| Destination Location | Destination Location | Địa điểm đến của hàng hóa. | Tùy chỉnh Xboss |
| Internal Picking | Internal Picking | Phiếu xuất kho nội bộ. | Tùy chỉnh Xboss |
| Requisition Responsible | Requisition Responsible | Người chịu trách nhiệm yêu cầu. | Tùy chỉnh Xboss |
| Confirmed by | Confirmed by | - | Tùy chỉnh Xboss |
| Confirmed Date | Confirmed Date | Ngày xác nhận yêu cầu. | Tùy chỉnh Xboss |
| Purchase Orders | Purchase Orders | Danh sách đơn mua hàng. | Tùy chỉnh Xboss |
| Picking Type | Picking Type | Loại phiếu xuất kho. | Tùy chỉnh Xboss |
| Maintenance Request | Maintenance Request | Yêu cầu bảo trì. | Tùy chỉnh Xboss |
| Task / Job Order | Task / Job Order | Nhiệm vụ hoặc đơn hàng sản xuất. | Tùy chỉnh Xboss |
| Task / Job Order User | Task / Job Order User | Người thực hiện nhiệm vụ. | Tùy chỉnh Xboss |
| Dự án | Project | Dự án liên quan. | Tùy chỉnh Xboss |
| Đơn mua hàng (viết tắt: đơn mua) | Purchase Order | Đơn mua hàng liên kết. | Tùy chỉnh Xboss |
| Equipment / Machinery Cost | Equipment / Machinery Cost | Chi phí máy móc thiết bị. | Tùy chỉnh Xboss |
| Worker / Resource Cost | Worker / Resource Cost | Chi phí nhân công và nguồn lực. | Tùy chỉnh Xboss |
| Work Cost Package | Work Cost Package | Chi phí gói công việc. | Tùy chỉnh Xboss |
| Subcontract Cost | Subcontract Cost | Chi phí gia công ngoài. | Tùy chỉnh Xboss |
| Khách hàng | Customer | Khách hàng liên quan. | Tùy chỉnh Xboss |
| Create From JCS | Create From JCS | Đánh dấu tạo từ hệ thống JCS. | Tùy chỉnh Xboss |
| Loại hình dịch vụ | Business Type | Xác định loại hình dịch vụ của đơn hàng. | Tùy chỉnh Xboss |
| Source Document | Source Document | - | Tùy chỉnh Xboss |
| Request Classification | Request Classification | - | Tùy chỉnh Xboss |
| Mô tả | Description | Ghi chú bổ sung cho yêu cầu. | Tùy chỉnh Xboss |
| Picking Count | Picking Count | - | Tùy chỉnh Xboss |
| PO Count | PO Count | - | Tùy chỉnh Xboss |
| Total | Total | Tổng giá trị của đơn hàng. | Tùy chỉnh Xboss |
| Submission Date | Submission Date | Ngày và giờ gửi yêu cầu. | Tùy chỉnh Xboss |
| Job Cost Sheet Count | Job Cost Sheet Count | - | Tùy chỉnh Xboss |
| Job Cost Line Count | Job Cost Line Count | - | Tùy chỉnh Xboss |
| Receipt PO Count | Receipt PO Count | - | Tùy chỉnh Xboss |
| Responsible Users | Responsible Users | Danh sách người chịu trách nhiệm. | Tùy chỉnh Xboss |
| Already Purchase Requested | Already Purchase Requested | Đánh dấu yêu cầu mua hàng đã gửi. | Tùy chỉnh Xboss |
| Already Stock Requested | Already Stock Requested | Đánh dấu yêu cầu nhập kho đã gửi. | Tùy chỉnh Xboss |
| Job Cost Sheet | Job Cost Sheet | Liên kết với bản dự toán chi phí. | Tùy chỉnh Xboss |
| Requisition Overdue | Requisition Overdue | Xác định yêu cầu đã quá hạn. | Tùy chỉnh Xboss |
| Nhà cung cấp | Vendors | Danh sách nhà cung cấp cập nhật. | Tùy chỉnh Xboss |
| Nhà thầu phụ | Subcontractor | Chọn nhà thầu phụ thực hiện. | Tùy chỉnh Xboss |
| Hợp đồng thầu phụ | Subcontractor Contract | Liên kết với hợp đồng thầu phụ. | Tùy chỉnh Xboss |
| Trạng thái cung ứng | Procurement Status | Trạng thái hiện tại của quá trình cung ứng. | Tùy chỉnh Xboss |
| Received User | Received User | - | Tùy chỉnh Xboss |
| Work Item | Work Item | - | Tùy chỉnh Xboss |
| Attention | Attention | - | Tùy chỉnh Xboss |
| Loại hình mua sắm | Procurement Type | - | Tùy chỉnh Xboss |
| Display Manufacturer | Display Manufacturer | - | Tùy chỉnh Xboss |
| Display Secondary Uom | Display Secondary Uom | - | Tùy chỉnh Xboss |
| SL Tạm ứng nhân viên | Employee Advance Count | - | Tùy chỉnh Xboss |
| Đề nghị tạm ứng | Employee Advance | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Number | Hệ thống điền | gán thêm khi lưu mới | - | Không sửa tay |
| State | Người dùng nhập | mặc định New | - | Luôn sửa được |
| Requisition Date | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Khóa khi State khác New |
| Department | Người dùng nhập | điền khi đổi Employee | Luôn bắt buộc | Khóa khi State khác New |
| Employee | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Khóa khi State khác New |
| Department Manager | Hệ thống điền | - | - | Không sửa tay |
| Department Manager Reject | Hệ thống điền | - | - | Không sửa tay |
| Approved by | Hệ thống điền | - | - | Không sửa tay |
| Rejected by | Hệ thống điền | - | - | Không sửa tay |
| Company | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Khóa khi State khác New |
| Currency | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Khóa khi State khác New |
| Source Location | Người dùng nhập | - | - | Khóa khi State thuộc [Rejected, Đã hủy, Đã giải ngân] |
| Purchase Requisitions Line | Người dùng nhập | - | Khi theo điều kiện trên màn hình | Khóa khi State thuộc [Đã hủy, Đã giải ngân] |
| Requisition Deadline | Hệ thống điền | - | Luôn bắt buộc trên màn hình | Không sửa tay |
| Date Done | Hệ thống điền | - | - | Không sửa tay |
| Department Approval Date | Hệ thống điền | - | - | Không sửa tay |
| Department Manager Reject Date | Hệ thống điền | - | - | Không sửa tay |
| Rejected Date | Hệ thống điền | - | - | Không sửa tay |
| Approved Date | Hệ thống điền | - | - | Không sửa tay |
| Received Date | Hệ thống điền | - | - | Không sửa tay |
| Reason for Requisitions | Người dùng nhập | - | - | Khóa khi State thuộc [Rejected, Đã hủy, Đã giải ngân] |
| Analytic Account | Người dùng nhập | điền khi đổi Task / Job Order | - | Khóa khi State thuộc [Rejected, Đã hủy, Đã giải ngân] |
| Destination Location | Người dùng nhập | điền khi đổi Employee | - | Khóa khi State thuộc [Rejected, Đã hủy, Đã giải ngân] |
| Internal Picking | Hệ thống điền | - | - | Không sửa tay |
| Requisition Responsible | Người dùng nhập | - | - | Khóa khi State khác New |
| Confirmed by | Hệ thống điền | - | - | Không sửa tay |
| Confirmed Date | Hệ thống điền | - | - | Không sửa tay |
| Purchase Orders | Người dùng nhập | - | - | Luôn sửa được |
| Picking Type | Người dùng nhập | - | - | Khóa khi State thuộc [Rejected, Đã hủy, Đã giải ngân] |
| Maintenance Request | Hệ thống điền | - | - | Không sửa tay |
| Task / Job Order | Người dùng nhập | - | - | Khóa khi State thuộc [Rejected, Đã hủy, Đã giải ngân] |
| Task / Job Order User | Người dùng nhập | điền khi đổi Task / Job Order | - | Khóa khi State thuộc [Rejected, Đã hủy, Đã giải ngân] |
| Dự án | Người dùng nhập | điền khi đổi Task / Job Order; điền khi đổi Job Cost Sheet | - | Khóa khi State thuộc [Rejected, Đã hủy, Đã giải ngân] hoặc State không thuộc [New, Waiting Department Approval, Waiting IR Approval] |
| Đơn mua hàng (viết tắt: đơn mua) | Người dùng nhập | - | - | Luôn sửa được |
| Equipment / Machinery Cost | Tự tính | tự tính từ Purchase Requisitions Line (có lưu) | - | Luôn sửa được |
| Worker / Resource Cost | Tự tính | tự tính từ Purchase Requisitions Line (có lưu) | - | Luôn sửa được |
| Work Cost Package | Tự tính | tự tính từ Purchase Requisitions Line (có lưu) | - | Luôn sửa được |
| Subcontract Cost | Tự tính | tự tính từ Purchase Requisitions Line (có lưu) | - | Luôn sửa được |
| Khách hàng | Người dùng nhập | - | - | Khóa khi theo điều kiện trên màn hình hoặc Create From JCS hoặc State khác New |
| Create From JCS | Hệ thống điền | mặc định False | - | Không sửa tay |
| Loại hình dịch vụ | Người dùng nhập | mặc định Xây lắp | - | Khóa khi Create From JCS hoặc State khác New |
| Source Document | Người dùng nhập | - | - | Luôn sửa được |
| Request Classification | Người dùng nhập | mặc định In Plan | Luôn bắt buộc | Khóa khi State không thuộc [New, Waiting Department Approval, Waiting IR Approval] |
| Mô tả | Tự tính | tự tính (có lưu) | - | Khóa khi State không thuộc [New, Waiting Department Approval, Waiting IR Approval] |
| Picking Count | Tự tính | tự tính | - | Luôn sửa được |
| PO Count | Tự tính | tự tính | - | Luôn sửa được |
| Total | Tự tính | tự tính | - | Luôn sửa được |
| Submission Date | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Job Cost Sheet Count | Tự tính | tự tính từ Purchase Requisitions Line | - | Luôn sửa được |
| Job Cost Line Count | Tự tính | tự tính từ Purchase Requisitions Line | - | Luôn sửa được |
| Receipt PO Count | Tự tính | tự tính từ Purchase Requisitions Line | - | Luôn sửa được |
| Responsible Users | Người dùng nhập | - | Luôn bắt buộc trên màn hình | Luôn sửa được |
| Already Purchase Requested | Tự tính | tự tính từ Purchase Requisitions Line (có lưu) | - | Luôn sửa được |
| Already Stock Requested | Tự tính | tự tính từ Purchase Requisitions Line (có lưu) | - | Luôn sửa được |
| Job Cost Sheet | Tự tính | tự tính (có lưu) | - | Khóa khi State khác New |
| Requisition Overdue | Tự tính | tự tính từ State | - | Luôn sửa được |
| Nhà cung cấp | Người dùng nhập | - | - | Khóa khi State không thuộc [New, Approved, Picking / Purchase Created] |
| Nhà thầu phụ | Tự tính | tự tính từ Task / Job Order (có lưu) | - | Luôn sửa được |
| Hợp đồng thầu phụ | Tự tính | tự tính từ Task / Job Order, Nhà thầu phụ (có lưu) | - | Luôn sửa được |
| Trạng thái cung ứng | Người dùng nhập | - | - | Luôn sửa được |
| Received User | Người dùng nhập | - | - | Luôn sửa được |
| Work Item | Người dùng nhập | - | - | Luôn sửa được |
| Attention | Người dùng nhập | - | - | Luôn sửa được |
| Loại hình mua sắm | Người dùng nhập | mặc định Hàng hóa/Vật liệu | Luôn bắt buộc | Khóa khi State không thuộc [New, Waiting Department Approval, Waiting IR Approval] |
| Display Manufacturer | Tự tính | tự tính từ Purchase Requisitions Line | - | Luôn sửa được |
| Display Secondary Uom | Tự tính | tự tính từ Purchase Requisitions Line | - | Luôn sửa được |
| SL Tạm ứng nhân viên | Tự tính | tự tính từ Đề nghị tạm ứng (có lưu) | - | Luôn sửa được |
| Đề nghị tạm ứng | Người dùng nhập | - | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của State:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| New | Chứng từ mới tạo |
| Waiting Department Approval | Đang chờ duyệt của bộ phận |
| Waiting IR Approval | Đanh chờ duyệt của IR |
| Approved | Đã duyệt |
| Picking / Purchase Created | Đã tạo phiếu lấy hàng/đơn hàng |
| Đã giải ngân | - |
| Đã hủy | Đã hủy |
| Rejected | Đã bị từ chối |

Giá trị của Loại hình dịch vụ:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Thương mại | - |
| Xây lắp | - |
| Văn phòng | - |

Giá trị của Request Classification:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| In Plan | - |
| Unplanned | - |
| Emergency | - |

Giá trị của Requisition Overdue:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| None | - |
| Overdue | - |
| Nearly Overdue | - |

Giá trị của Trạng thái cung ứng:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Đang đặt hàng | - |
| Đã đặt hàng | - |
| Đã nhập kho | - |
| Đã cấp một phần | - |
| Đã cấp đúng hạn | - |
| Đã cấp trễ hạn | - |

Giá trị của Loại hình mua sắm:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Hàng hóa/Vật liệu | - |
| Tài sản/Công cụ | - |
| Services | - |

## Giá trị tự động điền

Lúc tạo mới:
- State: mặc định New
- Requisition Date: mặc định tính lúc tạo mới [Code]
- Employee: mặc định tính lúc tạo mới [Code]
- Company: mặc định tính lúc tạo mới [Code]
- Currency: mặc định tính lúc tạo mới [Code]
- Create From JCS: mặc định False
- Loại hình dịch vụ: mặc định Xây lắp
- Request Classification: mặc định In Plan
- Loại hình mua sắm: mặc định Hàng hóa/Vật liệu

Khi chọn hoặc đổi trường trên form:
- Khi đổi Employee: hệ thống điền Department, Destination Location
- Khi đổi Task / Job Order: hệ thống điền Analytic Account, Dự án, Task / Job Order User
- Khi đổi Job Cost Sheet: hệ thống điền Dự án

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Number (gán thêm khi lưu mới), Equipment / Machinery Cost, Worker / Resource Cost, Work Cost Package, Subcontract Cost, Mô tả, Already Purchase Requested, Already Stock Requested, Job Cost Sheet, Nhà thầu phụ, Hợp đồng thầu phụ, SL Tạm ứng nhân viên

Khi bấm nút:
- Confirm: ghi Confirmed Date, Confirmed by, State, Submission Date
- Department Approve: ghi Department Manager, Department Approval Date, State
- Approve: ghi Approved by, State, Approved Date
- Create Picking and PO: ghi State
- Received: ghi Received Date, State
- Reject: ghi Rejected by, State, Rejected Date
- Cancel: ghi State
- Reset to Draft: ghi State

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Confirm | ẩn khi State khác New | user | Tùy chỉnh Xboss | có |
| Department Approve | ẩn khi State khác Waiting Department Approval | Material Purchase Requistion Department Manager | Tùy chỉnh Xboss | có |
| Approve | ẩn khi State khác Waiting IR Approval | Material Purchase Requisition User | Tùy chỉnh Xboss | có |
| Create Picking and PO | ẩn khi State khác Approved | Material Purchase Requisition User | Tùy chỉnh Xboss | có |
| Received | ẩn khi State khác Picking / Purchase Created | - | Tùy chỉnh Xboss | có |
| Reject | ẩn khi State không thuộc (Waiting Department Approval, Approved, Waiting IR Approval) | Material Purchase Requistion Department Manager, Material Purchase Requisition User, purchase requisition manager | Tùy chỉnh Xboss | có |
| Cancel | ẩn khi State khác New | user | Tùy chỉnh Xboss | có |
| Reset to Draft | ẩn khi State không thuộc (Đã hủy, Rejected, Đã giải ngân) | - | Tùy chỉnh Xboss | có |
| Internal Picking | luôn hiện | user | Tùy chỉnh Xboss | có |
| Purchase Order | luôn hiện | - | Tùy chỉnh Xboss | có |
| update_job_cost_sheet | ẩn khi State khác New | - | Tùy chỉnh Xboss | có |
| Create Picking | ẩn khi State khác Approved hoặc Already Stock Requested | Material Purchase Requisition User | Tùy chỉnh Xboss | có |
| Create PO | ẩn khi State khác Approved hoặc Already Purchase Requested | Material Purchase Requisition User | Tùy chỉnh Xboss | có |
| Compare | ẩn khi State khác Approved | Material Purchase Requisition User | Tùy chỉnh Xboss | có |
| Job Cost Lines | luôn hiện | - | Tùy chỉnh Xboss | chưa lập |
| Receipts | luôn hiện | - | Tùy chỉnh Xboss | chưa lập |
| update_analytic_distribution | ẩn khi State khác New | analytic accounting | Tùy chỉnh Xboss | có |
| Catalog | luôn hiện | - | - | có |
| update_vendors_into_lines | ẩn khi State không thuộc [New, Approved, Picking / Purchase Created] | - | Tùy chỉnh Xboss | có |
| Request Employee Advance | ẩn khi State khác Approved | - | Tùy chỉnh Xboss | chưa lập |
| action_view_employee_advance | ẩn khi SL Tạm ứng nhân viên là 0 | - | Tùy chỉnh Xboss | chưa lập |

#### Create Picking and PO
- Kích hoạt: nút Create Picking and PO trên Yêu cầu mua hàng
- Ai được chạy: Material Purchase Requisition User. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái khác Approved. Thiếu thì hệ thống báo "Please create some requisition lines."
- Các bước xử lý:
  1. Kiểm tra nếu không có dòng yêu cầu mua hàng, hệ thống báo "Please create some requisition lines."
  2. Kiểm tra nếu có dòng yêu cầu mua hàng thuộc loại nội bộ (internal):
     - Kiểm tra vị trí nguồn, nếu không có báo "Select Source location under the picking details."
     - Kiểm tra loại phiếu xuất kho tùy chỉnh, nếu không có báo "Select Picking Type under the picking details."
     - Kiểm tra vị trí đích, nếu không có báo "Select Destination location under the picking details."
  3. Xác định thông tin phiếu xuất kho:
     - Đối tác lấy từ người dùng yêu cầu.
     - Vị trí nguồn lấy từ vị trí yêu cầu.
     - Vị trí đích lấy từ vị trí đích yêu cầu, nếu không có thì lấy từ vị trí đích của nhân viên, nếu không có nữa thì lấy từ vị trí đích của phòng ban.
     - Loại phiếu xuất kho lấy từ loại phiếu xuất kho tùy chỉnh.
     - Ghi chú lấy từ lý do yêu cầu.
     - Liên kết yêu cầu lấy từ ID của yêu cầu hiện tại.
     - Nguồn gốc lấy từ tên yêu cầu.
     - Công ty lấy từ công ty của yêu cầu.
  4. Tạo phiếu xuất kho mới với các thông tin trên.
  5. Chuẩn bị dữ liệu cho các dòng sản phẩm trong phiếu xuất kho:
     - Sản phẩm lấy từ sản phẩm trên dòng yêu cầu.
     - Số lượng lấy từ số lượng trên dòng yêu cầu.
     - Đơn vị tính lấy từ đơn vị tính trên dòng yêu cầu.
     - Vị trí lấy từ vị trí yêu cầu.
     - Vị trí đích lấy từ vị trí đích yêu cầu.
     - Tên lấy từ tên sản phẩm.
     - Loại phiếu xuất kho lấy từ loại phiếu xuất kho tùy chỉnh.
     - Liên kết phiếu xuất kho lấy từ ID của phiếu xuất kho vừa tạo.
     - Liên kết dòng yêu cầu lấy từ ID của dòng yêu cầu.
     - Công ty lấy từ công ty của yêu cầu.
     - Nếu dòng yêu cầu có thông tin phân bổ chi phí hoặc mô tả, hệ thống sẽ cập nhật vào dữ liệu sản phẩm.
  6. Tạo đơn mua hàng dựa trên các dòng yêu cầu mua hàng (loại purchase) và cập nhật loại kinh doanh từ yêu cầu.
- Dữ liệu tự lấy:
  - Đối tác lấy từ Người dùng yêu cầu
  - Vị trí lấy từ Vị trí yêu cầu
  - Vị trí đích lấy từ Vị trí đích yêu cầu
  - Loại phiếu xuất kho lấy từ Loại phiếu xuất kho tùy chỉnh
  - Ghi chú lấy từ Lý do yêu cầu
  - Liên kết yêu cầu lấy từ ID yêu cầu
  - Nguồn gốc lấy từ Tên yêu cầu
  - Công ty lấy từ Công ty yêu cầu
  - Sản phẩm lấy từ Sản phẩm trên dòng yêu cầu
  - Số lượng lấy từ Số lượng trên dòng yêu cầu
  - Đơn vị tính lấy từ Đơn vị tính trên dòng yêu cầu
  - Tên lấy từ Tên sản phẩm
  - Liên kết phiếu xuất kho lấy từ ID phiếu xuất kho
  - Liên kết dòng yêu cầu lấy từ ID dòng yêu cầu
  - Công ty lấy từ Công ty yêu cầu
- Kết quả: Trạng thái đổi thành Picking / Purchase Created; sinh phiếu xuất kho và đơn mua hàng; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Confirm
- Kích hoạt: nút Confirm trên Yêu cầu mua hàng
- Ai được chạy: user. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái khác New. Thiếu thì hệ thống báo "chưa xác định [?]"
- Các bước xử lý:
  1. Kiểm tra số lượng kế hoạch vật tư: Hệ thống kiểm tra các dòng yêu cầu có kế hoạch vật tư. Nếu ngày yêu cầu nhỏ hơn hoặc bằng ngày mở kế hoạch thì bỏ qua. Tổng hợp số lượng yêu cầu theo kế hoạch vật tư và so sánh với số lượng còn lại trong kế hoạch.
  2. Cập nhật thông tin xác nhận:
     - Gán người xác nhận từ nhân viên thực hiện.
     - Thiết lập ngày xác nhận là ngày hiện tại.
     - Chuyển trạng thái sang Waiting Department Approval.
  3. Cập nhật ngày gửi: Ghi nhận thời điểm gửi hiện tại.
  4. Cập nhật số lượng lũy kế: Cập nhật số lượng lũy kế cho các dòng yêu cầu.
- Dữ liệu tự lấy: Ngày xác nhận lấy từ ngày hiện tại; Ngày gửi lấy từ thời gian hiện tại; Người xác nhận lấy từ nhân viên thực hiện
- Kết quả: Ngày xác nhận, Người xác nhận, Trạng thái, Ngày gửi thay đổi giá trị; sinh chứng từ ở trạng thái Waiting Department Approval; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Approve
- Kích hoạt: nút Approve trên Yêu cầu mua hàng
- Ai được chạy: Material Purchase Requisition User. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái khác Waiting IR Approval. Thiếu thì hệ thống báo "Chưa đủ dữ liệu trong tài liệu"
- Các bước xử lý:
  1. Hệ thống tự động lấy ngày hiện tại gán vào trường Ngày phê duyệt.
  2. Hệ thống tự động tìm kiếm nhân viên tương ứng với người dùng đang thực hiện thao tác và gán vào trường Người phê duyệt.
  3. Hệ thống cập nhật trạng thái của Yêu cầu mua hàng sang Approved.
  4. Hệ thống cập nhật số lượng sản phẩm trên các bản kế hoạch vật tư liên quan dựa trên số lượng của dòng yêu cầu mua hàng.
- Dữ liệu tự lấy: Ngày phê duyệt lấy từ ngày hiện tại; Người phê duyệt lấy từ nhân viên tương ứng với người dùng hiện tại.
- Kết quả: Trạng thái đổi thành Approved; bút toán Nợ/Có theo trường cấu hình.
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được
- Ví dụ (số liệu minh họa): Người dùng bấm nút Approve khi Yêu cầu mua hàng đang ở trạng thái Waiting Department Approval -> Hệ thống cập nhật Ngày phê duyệt là ngày hiện tại, Người phê duyệt là người đang thao tác, trạng thái chuyển sang Approved và cập nhật số lượng trên bản kế hoạch vật tư.

Mức tin cậy: [Code]

Yêu cầu mua hàng là chứng từ dùng để yêu cầu mua hàng nội bộ. Khi người dùng nhấn nút Internal Picking, hệ thống sẽ hiển thị danh sách các phiếu nhập kho liên quan đến yêu cầu mua hàng này.

Tra cứu nhanh
- Là gì: Chứng từ yêu cầu mua hàng nội bộ
- Ai thao tác: Người dùng
- Quy trình: Tạo yêu cầu -> Nhấn Internal Picking để xem phiếu nhập
- Trường và công thức chính: Không có
- Nút chính: Internal Picking
- Chặn chính: Không có
- Sang phân hệ khác: Không có

Cấu hình trước khi dùng
- Không có

Quy trình
1. Tạo mới yêu cầu mua hàng.
2. Nhấn nút Internal Picking để xem danh sách phiếu nhập kho.

Hướng dẫn thao tác
#### Internal Picking
- Kích hoạt: nút Internal Picking trên Yêu cầu mua hàng
- Ai được chạy: user. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Không có
- Các bước xử lý:
  1. Hệ thống lấy danh sách các phiếu nhập kho có trường ID yêu cầu mua hàng khớp với ID của yêu cầu mua hàng hiện tại.
  2. Hệ thống mở cửa sổ danh sách phiếu nhập với bộ lọc đã được áp dụng.
  3. Hệ thống thiết lập ngữ cảnh để không cho phép tạo mới khi mở danh sách này.
- Dữ liệu tự lấy: Không có
- Kết quả: Hiển thị danh sách phiếu nhập; không có thay đổi giá trị trường; không sinh chứng từ mới; không có bút toán
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Các trường
| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Internal Picking | Internal Picking | Xem danh sách phiếu nhập liên quan | Tùy chỉnh Xboss |

Giá trị tự động điền
- Không có

Nút bấm và chức năng
#### Internal Picking
- Kích hoạt: nút Internal Picking trên Yêu cầu mua hàng
- Ai được chạy: user. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Không có
- Các bước xử lý:
  1. Hệ thống xác định danh sách phiếu nhập có `custom_requisition_id` bằng với ID của yêu cầu mua hàng hiện tại.
  2. Hệ thống mở hành động cửa sổ danh sách phiếu nhập (`stock.action_picking_tree_all`) với bộ lọc đã xác định.
  3. Hệ thống cập nhật ngữ cảnh để tắt chức năng tạo mới (`create: False`).
- Dữ liệu tự lấy: Không có
- Kết quả: Hiển thị danh sách phiếu nhập; không có thay đổi giá trị trường; không sinh chứng từ mới; không có bút toán
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Đánh giá hiện trạng
| Mã | Phát hiện (lời nghiệp vụ) | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-MU-01 | Nút Internal Picking hiển thị danh sách phiếu nhập nhưng không cho phép tạo mới trong danh sách đó | Không ảnh hưởng đến dữ liệu | Thấp | [Code] | `_tech/` | Giữ nguyên |

Mức tin cậy: [Code]

Yêu cầu mua hàng là chứng từ dùng để quản lý các yêu cầu mua hàng từ các bộ phận. Người dùng sử dụng chứng từ này để gửi yêu cầu phê duyệt trước khi thực hiện mua hàng chính thức.

Tra cứu nhanh
- Là gì: Chứng từ yêu cầu mua hàng
- Ai thao tác: Nhân viên yêu cầu, Bộ phận phê duyệt
- Quy trình: Tạo yêu cầu -> Phê duyệt -> Xem đơn mua hàng
- Trường và công thức chính: Không có
- Nút chính: Purchase Order
- Chặn chính: Không có
- Sang phân hệ khác: Không có

Cấu hình trước khi dùng
- Danh mục cần khai báo trước: Không có

#### Xem đơn mua hàng
- Kích hoạt: nút Purchase Order trên Yêu cầu mua hàng
- Ai được chạy: Không có. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Không có
- Các bước xử lý:
  1. Hệ thống xác định hành động hiển thị cửa sổ đơn mua hàng.
  2. Hệ thống lọc danh sách đơn mua hàng dựa trên trường ID yêu cầu tùy chỉnh của chứng từ hiện tại.
  3. Hệ thống mở giao diện đơn mua hàng với cấu hình không cho phép tạo mới trong ngữ cảnh hiện tại.
- Dữ liệu tự lấy: Không có
- Kết quả: Chuyển hướng người dùng đến danh sách đơn mua hàng; lọc theo ID yêu cầu tùy chỉnh
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Các trường
| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Trạng thái | Status | Hiển thị trạng thái hiện tại của yêu cầu | Chuẩn |
| New | New | Trạng thái mới tạo | Chuẩn |
| Waiting Department Approval | Waiting Department Approval | Đang chờ bộ phận phê duyệt | Chuẩn |
| Waiting IR Approval | Waiting IR Approval | Đang chờ phê duyệt IR | Chuẩn |
| Approved | Approved | Đã phê duyệt | Chuẩn |
| Picking / Purchase Created | Picking / Purchase Created | Đã tạo đơn mua | Chuẩn |
| Đã giải ngân | Đã giải ngân | Đã giải ngân | Chuẩn |
| Đã hủy | Đã hủy | Đã hủy | Chuẩn |
| Rejected | Rejected | Đã bị từ chối | Chuẩn |

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Trạng thái | Hệ thống | New | Luôn luôn | Không |

Giá trị tự động điền
- Lúc tạo mới: Trạng thái lấy giá trị New.
- Khi lưu: Không có.
- Khi bấm nút: Không có.

Nút bấm và chức năng
#### Xem đơn mua hàng
- Kích hoạt: nút Purchase Order trên Yêu cầu mua hàng
- Ai được chạy: Không có. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Không có
- Các bước xử lý:
  1. Hệ thống xác định hành động hiển thị cửa sổ đơn mua hàng.
  2. Hệ thống lọc danh sách đơn mua hàng dựa trên trường ID yêu cầu tùy chỉnh của chứng từ hiện tại.
  3. Hệ thống mở giao diện đơn mua hàng với cấu hình không cho phép tạo mới trong ngữ cảnh hiện tại.
- Dữ liệu tự lấy: Không có
- Kết quả: Chuyển hướng người dùng đến danh sách đơn mua hàng; lọc theo ID yêu cầu tùy chỉnh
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

Đánh giá hiện trạng
| Mã | Phát hiện (lời nghiệp vụ) | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-MU-01 | Nút Purchase Order không có phân quyền cụ thể | Người dùng không thể xác định ai được quyền bấm nút | Trung bình | [Code] | Không có | Cần hỏi khách |

#### Create Picking
- Kích hoạt: nút Create Picking trên Yêu cầu mua hàng
- Ai được chạy: Material Purchase Requisition User. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái khác Approved hoặc Already Stock Requested. Thiếu thì hệ thống báo "Please select a Product before creating a Stock Picking." hoặc "Please select a Product before creating a Purchase Order."
- Các bước xử lý:
  1. Kiểm tra sản phẩm trước khi tạo phiếu lấy hàng hoặc đơn mua hàng dựa trên loại yêu cầu (nội bộ hoặc mua hàng)
  2. Mở cửa sổ wizard để chọn các dòng yêu cầu cần chuyển đổi thành phiếu lấy hàng/đơn mua hàng
- Dữ liệu tự lấy: mpr_id lấy từ ID của Yêu cầu mua hàng hiện tại
- Kết quả: mở cửa sổ wizard; chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Mức tin cậy: [Code]

Yêu cầu mua hàng là chứng từ dùng để yêu cầu mua hàng hóa hoặc dịch vụ từ nhà cung cấp. Chứng từ này được sử dụng bởi bộ phận yêu cầu để bắt đầu quy trình mua hàng.

Tra cứu nhanh
Là gì: Yêu cầu mua hàng
Ai thao tác: Nhân viên yêu cầu, bộ phận phê duyệt
Quy trình: Tạo mới -> Phê duyệt -> Nhận hàng
Trường và công thức chính: Trạng thái
Nút chính: Reset to Draft
Chặn chính: Không cho phép Reset to Draft khi ở trạng thái Đã hủy, Rejected, Đã giải ngân
Sang phân hệ khác: Liên kết với đơn mua hàng và phiếu nhập kho

Hỏi đáp nhanh
#### Yêu cầu mua hàng: Khi nào có thể bấm nút Reset to Draft?
Cách hỏi khác: nút Reset to Draft hiện khi nào; trạng thái nào không bấm được Reset to Draft
Nút Reset to Draft chỉ hiển thị khi trạng thái của chứng từ không thuộc các trạng thái: Đã hủy, Rejected, Đã giải ngân.
Xem mục Quy tắc chặn.

#### Yêu cầu mua hàng: Bấm nút Reset to Draft thì hệ thống làm gì?
Cách hỏi khác: nút Reset to Draft có tác dụng gì
Hệ thống sẽ chuyển trạng thái của chứng từ về trạng thái New.
Xem mục Nút bấm và chức năng.

#### Yêu cầu mua hàng: Vì sao không bấm được nút Reset to Draft khi ở trạng thái Đã hủy?
Cách hỏi khác: tại sao trạng thái Đã hủy không cho Reset to Draft
Hệ thống không cho phép thực hiện hành động này khi chứng từ đang ở trạng thái Đã hủy, Rejected hoặc Đã giải ngân.
Xem mục Quy tắc chặn.

Cấu hình trước khi dùng
Đường dẫn menu: Chưa xác định [?]
Tham số cần bật: Chưa xác định [?]
Danh mục cần khai báo trước: Chưa xác định [?]

Quy trình
1. Tạo mới yêu cầu mua hàng
2. Phê duyệt yêu cầu
3. Nhận hàng
4. Hủy yêu cầu (nếu cần)

Hướng dẫn thao tác
#### Tạo mới
1. Chọn loại yêu cầu mua hàng
2. Nhập thông tin sản phẩm và số lượng
3. Lưu chứng từ để chuyển sang trạng thái Waiting Department Approval hoặc Waiting IR Approval tùy theo quy trình.

#### Reset to Draft
1. Chọn chứng từ đang ở trạng thái chưa hoàn tất (không phải Đã hủy, Rejected, Đã giải ngân).
2. Bấm nút Reset to Draft.
3. Hệ thống chuyển trạng thái về New.

Kịch bản minh họa đầu cuối
Nhân viên tạo yêu cầu mua hàng với trạng thái Waiting Department Approval, sau đó bấm nút Reset to Draft để chỉnh sửa thông tin. Chứng từ sẽ quay về trạng thái New.

Các trường
| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Trạng thái | State | Xác định trạng thái hiện tại của yêu cầu mua hàng | Chuẩn Odoo |

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Trạng thái | Hệ thống | New | Luôn luôn | Khi bấm nút Reset to Draft |

Giá trị tự động điền
Lúc tạo mới: Trạng thái lấy giá trị mặc định là New.
Khi bấm nút Reset to Draft: Trạng thái được gán lại thành New.

Nút bấm và chức năng
#### Reset to Draft
- Kích hoạt: nút Reset to Draft trên Yêu cầu mua hàng
- Ai được chạy: Chưa xác định [?]. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái không thuộc (Đã hủy, Rejected, Đã giải ngân). Thiếu thì hệ thống báo "Chưa xác định [?]"
- Các bước xử lý:
  1. Chuyển trạng thái của chứng từ về New.
- Dữ liệu tự lấy: Không có
- Kết quả: Trạng thái đổi giá trị; sinh chứng từ ở trạng thái New; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Quy tắc chặn
| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Reset to Draft khi trạng thái là Đã hủy | Chưa xác định [?] | Không thực hiện |
| Reset to Draft khi trạng thái là Rejected | Chưa xác định [?] | Không thực hiện |
| Reset to Draft khi trạng thái là Đã giải ngân | Chưa xác định [?] | Không thực hiện |

Sửa và xóa theo trạng thái
| Nhóm trường | Trạng thái | Dòng chi tiết | Xóa chứng từ |
|---|---|---|---|
| Trạng thái | New | Có thể sửa | Có |
| Trạng thái | Approved | Không | Có |
| Trạng thái | Đã hủy | Không | Không |

Tự động chạy và thông báo
không có

Liên kết phân hệ khác
không có

Đánh giá hiện trạng
| Mã | Phát hiện (lời nghiệp vụ) | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-PUR-01 | Nút Reset to Draft không có nhóm quyền cụ thể | Có thể bất kỳ ai cũng bấm được | Trung bình | [Code] | Chưa xác định [?] | Cần hỏi khách |

#### Reject
- Kích hoạt: nút Reject trên Yêu cầu mua hàng
- Ai được chạy: Material Purchase Requistion Department Manager, Material Purchase Requisition User, purchase requisition manager. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái không thuộc (Waiting Department Approval, Approved, Waiting IR Approval). Thiếu thì hệ thống báo "chưa xác định [?]"
- Các bước xử lý:
  1. Cập nhật trạng thái thành Rejected
  2. Gán người từ chối là nhân viên đang đăng nhập
  3. Gán ngày từ chối là ngày hiện tại
- Dữ liệu tự lấy: Rejected by lấy từ người dùng hiện tại; Rejected Date lấy từ ngày hiện tại
- Kết quả: State đổi giá trị; sinh Yêu cầu mua hàng ở trạng thái Rejected; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Department Approve
- Kích hoạt: nút Department Approve trên Yêu cầu mua hàng
- Ai được chạy: Material Purchase Requistion Department Manager. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái khác Waiting Department Approval. Thiếu thì hệ thống báo "Chưa đủ dữ liệu trong tài liệu"
- Các bước xử lý:
  1. Gán Ngày phê duyệt bộ phận là ngày hiện tại
  2. Gán Quản lý phê duyệt là nhân viên tương ứng với người dùng hiện tại
  3. Chuyển trạng thái sang Waiting IR Approval
- Dữ liệu tự lấy: Ngày phê duyệt bộ phận lấy từ ngày hiện tại; Quản lý phê duyệt lấy từ nhân viên tương ứng với người dùng hiện tại
- Kết quả: Trạng thái đổi giá trị; sinh chứng từ ở trạng thái Waiting IR Approval; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Mức tin cậy: [UI]

Yêu cầu mua hàng là chứng từ dùng để xác nhận việc hàng hóa đã được nhận từ nhà cung cấp. Chứng từ này được sử dụng bởi bộ phận mua hàng và kho để cập nhật trạng thái đơn hàng và ghi nhận ngày nhận hàng vào hệ thống.

Tra cứu nhanh
Là gì: Xác nhận nhận hàng
Ai thao tác: Nhân viên kho, Nhân viên mua hàng
Quy trình: Tạo yêu cầu mua hàng -> Nhận hàng
Trường và công thức chính: Ngày nhận hàng, Trạng thái
Nút chính: Received
Chặn chính: Không cho phép nhận hàng khi ở trạng thái Picking hoặc Purchase Created
Sang phân hệ khác: Cập nhật trạng thái đơn hàng

Hỏi đáp nhanh
#### Yêu cầu mua hàng: Bấm nút Received thì hệ thống làm gì?
Cách hỏi khác: nút Received có tác dụng gì; khi bấm Received thì hiện tại gì
Hệ thống tự động cập nhật Ngày nhận hàng thành ngày hiện tại và chuyển trạng thái chứng từ sang Đã giải ngân.
Xem mục Nút bấm và chức năng.

#### Yêu cầu mua hàng: Tại sao không thực hiện được khi ở trạng thái Picking?
Cách hỏi khác: vì sao không bấm được Received khi đang ở Picking
Hệ thống không cho phép thực hiện hành động này khi chứng từ đang ở trạng thái Picking hoặc Purchase Created.
Chưa đủ dữ liệu trong tài liệu.

#### Yêu cầu mua hàng: Ngày nhận hàng tự lấy từ đâu? Sửa lại được không?
Cách hỏi khác: Ngày nhận hàng tự điền từ đâu; có sửa được Ngày nhận hàng không
Ngày nhận hàng tự lấy giá trị ngày hiện tại khi bấm nút Received. Người dùng có thể sửa lại sau khi hệ thống tự điền.
Xem mục Giá trị tự động điền.

Cấu hình trước khi dùng
Đường dẫn menu: Chưa xác định [?]
Tham số cần bật: Chưa xác định [?]
Danh mục cần khai báo trước: Chưa xác định [?]

Quy trình
1. Tạo yêu cầu mua hàng
2. Nhấn nút Received để xác nhận nhận hàng

Hướng dẫn thao tác
#### Xác nhận nhận hàng
1. Mở chứng từ Yêu cầu mua hàng ở trạng thái New, Waiting Department Approval, Waiting IR Approval, Approved, Đã hủy hoặc Rejected.
2. Nhấn nút Received.
3. Hệ thống cập nhật Ngày nhận hàng và chuyển trạng thái sang Đã giải ngân.

Kịch bản minh họa đầu cuối
Nhân viên kho kiểm tra hàng về và mở chứng từ Yêu cầu mua hàng đang ở trạng thái Approved. Nhân viên nhấn nút Received. Hệ thống tự động điền Ngày nhận hàng là ngày hôm nay và chuyển trạng trạng thái chứng từ sang Đã giải ngân.

Các trường
| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Ngày nhận hàng | Received Date | Ghi lại ngày hàng về | Tùy chỉnh Xboss |
| Trạng thái | State | Trạng thái của yêu cầu mua hàng | Chuẩn Odoo |

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Ngày nhận hàng | Tự tính | Ngày hiện tại khi bấm nút Received | Không | Có |
| Trạng thái | Tự tính | Đã giải ngân khi bấm nút Received | Không | Không |

Nút bấm và chức năng
#### Xác nhận nhận hàng
- Kích hoạt: nút Received trên Yêu cầu mua hàng
- Ai được chạy: Chưa xác định [?]
- Điều kiện trước: Trạng thái khác Picking / Purchase Created. Thiếu thì hệ thống báo "Chưa đủ dữ liệu trong tài liệu"
- Các bước xử lý:
  1. Cập nhật Ngày nhận hàng thành ngày hiện tại
  2. Cập nhật Trạng thái thành Đã giải ngân
- Dữ liệu tự lấy: Ngày nhận hàng lấy từ ngày hiện tại
- Kết quả: Trạng thái đổi giá trị; sinh chứng từ ở trạng thái Đã giải ngân; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Giá trị tự động điền
- Lúc bấm nút Received: Ngày nhận hàng lấy ngày hiện tại, Trạng thái lấy giá trị Đã giải ngân.

Quy tắc chặn
| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Nhấn Received khi ở trạng thái Picking | Chưa đủ dữ liệu trong tài liệu | Chưa đủ dữ liệu trong tài liệu |
| Nhấn Received khi ở trạng thái Purchase Created | Chưa đủ dữ liệu trong tài liệu | Chưa đủ dữ liệu trong tài liệu |

Sửa và xóa theo trạng thái
| Nhóm trường | Trạng thái | Dòng chi tiết | Xóa chứng từ |
|---|---|---|---|
| Ngày nhận hàng | Đã giải ngân | Không | Không |
| Trạng thái | Đã giải ngân | Không | Không |

Tự động chạy và thông báo
không có

Liên kết phân hệ khác
không có

Đánh giá hiện trạng
| Mã | Phát hiện (lời nghiệp vụ) | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-Mua-01 | Nút Received không có nhóm quyền cụ thể | Có thể bất kỳ ai cũng bấm được | Trung bình | [Code] | Chưa xác định [?] | Cần hỏi khách |

Mức tin cậy: [UI]

Yêu cầu mua hàng là chứng từ dùng để đề xuất mua hàng hóa hoặc dịch vụ. Chứng từ này được sử dụng bởi bộ phận yêu cầu để gửi cho bộ phận mua hàng phê duyệt và thực hiện mua hàng.

Tra cứu nhanh
Là gì: Yêu cầu mua hàng
Ai thao tác: Người dùng, Bộ phận mua hàng
Quy trình: Tạo mới -> Chờ phê duyệt -> Đã giải ngân/Đã hủy
Trường và công thức chính: Trạng thái
Nút chính: Cancel
Chặn chính: Không cho phép hủy khi ở trạng thái New
Sang phân hệ khác: Liên kết với đơn hàng mua
Báo cáo liên quan: Báo cáo yêu cầu mua hàng

Hỏi đáp nhanh
#### Yêu cầu mua hàng: Khi nào chứng từ chuyển sang Đã hủy?
Cách hỏi khác: Làm sao để hủy yêu cầu mua hàng
Khi bấm nút Cancel, trạng thái của chứng từ sẽ chuyển sang Đã hủy.
Xem mục Nút bấm và chức năng.

#### Yêu cầu mua hàng: Bấm nút Cancel thì hệ thống làm gì?
Cách hỏi khác: Nút Cancel có tác dụng gì
Hệ thống chuyển trạng thái của chứng từ sang Đã hủy.
Xem mục Nút bấm và chức năng.

#### Yêu cầu mua hàng: Vì sao không hủy được khi ở trạng thái New?
Cách hỏi khác: Tại sao không bấm được Cancel khi mới tạo
Nút Cancel chỉ hiển thị khi chứng từ ở trạng thái khác New.
Xem mục Quy tắc chặn.

Cấu hình trước khi dùng
Đường dẫn menu: Mua hàng ‣ Yêu cầu mua hàng
Danh mục cần khai báo trước: Danh mục sản phẩm, Danh mục nhà cung cấp

Quy trình
1. Tạo mới yêu cầu mua hàng
2. Chờ phê duyệt từ bộ phận và bộ phận mua hàng
3. Thực hiện mua hàng và giải ngân
4. Hủy yêu cầu (nếu cần thiết)

Hướng dẫn thao tác
#### Tạo mới
1. Chọn sản phẩm và số lượng cần mua
2. Chọn ngày yêu cầu
3. Lưu để gửi yêu cầu phê duyệt

#### Hủy
1. Chọn chứng từ ở trạng thái khác New
2. Bấm nút Cancel
3. Hệ thống chuyển trạng thái sang Đã hủy

Kịch bản minh họa đầu cuối
Người dùng tạo yêu cầu mua hàng với trạng thái New. Sau khi được phê duyệt và chuyển sang trạng thái Đã giải ngân, người dùng phát hiện sai sót và cần hủy. Người dùng chọn chứng từ, bấm nút Cancel, hệ thống chuyển trạng thái sang Đã hủy.

Các trường
| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Trạng thái | State | Xác định trạng thái hiện tại của yêu cầu | Chuẩn Odoo |

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|
| Trạng thái | Hệ thống | New | Luôn luôn | Khi chưa xác định [?] |

Giá trị tự động điền
- Lúc tạo mới: Trạng thái mặc định là New.
- Khi lưu: Trạng thái được cập nhật dựa trên quy trình phê duyệt.

Nút bấm và chức năng
#### Hủy
- Kích hoạt: nút Cancel trên Yêu cầu mua hàng
- Ai được chạy: user. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái khác New.
- Các bước xử lý:
  1. Cập nhật trạng thái của chứng từ thành Đã hủy.
- Dữ liệu tự lấy: không có
- Kết quả: Trạng thái đổi giá trị; sinh chứng từ ở trạng thái Đã hủy; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Quy tắc chặn
| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Hủy khi trạng thái là New | Nút Cancel không hiển thị | Không thực hiện thao tác hủy |

Sửa và xóa theo trạng thái
| Nhóm trường | Trạng thái | Dòng chi tiết | Xóa chứng từ |
|---|---|---|---|
| Trạng thái | New | Không cho phép hủy | Không |
| Trạng thái | Đã giải ngân | Cho phép hủy | Không |

Tự động chạy và thông báo
không có

Liên kết phân hệ khác
Phát sinh đơn hàng mua và cập nhật tồn kho khi thực hiện mua hàng.

Đánh giá hiện trạng
| Mã | Phát hiện (lời nghiệp vụ) | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-MU-01 | Nút Cancel không hiển thị khi ở trạng thái New | Đúng quy trình nghiệp vụ | Thấp | [UI] | | Giữ nguyên |

Mức tin cậy: [Code]

Yêu cầu mua hàng là chứng từ dùng để yêu cầu mua hàng hóa hoặc dịch vụ từ nhà cung cấp. Chứng từ này giúp quản lý quy trình phê duyệt và theo dõi các mặt hàng cần nhập kho.

Tra cứu nhanh
Là gì: Yêu cầu mua hàng
Ai thao tác: Nhân viên mua hàng, Quản lý bộ phận
Quy trình: Tạo mới -> Phê duyệt bộ phận -> Phê duyệt IR -> Phê duyệt -> Nhận hàng
Trường và công thức chính: Không có
Nút chính: Cập nhật nhà cung cấp cho tất cả dòng
Chặn chính: Không có
Sang phân hệ khác: Không có

Cấu hình trước khi dùng
Không có

Quy trình
Không có

Hướng dẫn thao tác
#### Cập nhật nhà cung cấp cho tất cả dòng
- Kích hoạt: nút Cập nhật nhà cung cấp cho tất cả dòng trên Yêu cầu mua hàng
- Ai được chạy: Không có. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái không thuộc [New, Approved, Picking / Purchase Created]. Thiếu thì hệ thống báo "Are you sure you want to update the vendors for all lines?"
- Các bước xử lý:
  1. Hệ thống duyệt qua các dòng sản phẩm trong yêu cầu mua hàng.
  2. Gán nhà cung cấp cho mỗi dòng sản phẩm dựa trên danh sách nhà cung cấp được chọn trong trường Nhà cung cấp cập nhật.
- Dữ liệu tự lấy: Không có
- Kết quả: Trường Nhà cung cấp của các dòng sản phẩm thay đổi; không sinh chứng từ mới; không có bút toán
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được
- Ví dụ (số liệu minh họa): Chọn danh sách nhà cung cấp A và B trong trường Nhà cung cấp cập nhật -> Hệ thống cập nhật nhà cung cấp A và B cho tất cả các dòng sản phẩm trong yêu cầu mua hàng.

Các trường
Bảng ý nghĩa
Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc
Cập nhật nhà cung cấp cho tất cả dòng | Cập nhật nhà cung cấp cho tất cả dòng | Cập nhật nhà cung cấp cho tất cả dòng | Tùy chỉnh Xboss
Nhà cung cấp cập nhật | Danh sách nhà cung cấp được chọn để cập nhật | Danh sách nhà cung cấp được chọn để cập nhật | Tùy chỉnh Xboss

Bảng nhập liệu
Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi
Cập nhật nhà cung cấp cho tất cả dòng | Nhân viên mua hàng | Không có | Không có | Khi trạng thái không thuộc [New, Approved, Picking / Purchase Created]
Nhà cung cấp cập nhật | Nhân viên mua hàng | Không có | Không có | Không có

Giá trị tự động điền
Không có

Nút bấm và chức năng
#### Cập nhật nhà cung cấp cho tất cả dòng
- Kích hoạt: nút Cập nhật nhà cung cấp cho tất cả dòng trên Yêu cầu mua hàng
- Ai được chạy: Không có. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái không thuộc [New, Approved, Picking / Purchase Created]. Thiếu thì hệ thống báo "Are you sure you want to update the vendors for all lines?"
- Các bước xử lý:
  1. Hệ thống duyệt qua các dòng sản phẩm trong yêu cầu mua hàng.
  2. Gán nhà cung cấp cho mỗi dòng sản phẩm dựa trên danh sách nhà cung cấp được chọn trong trường Nhà cung cấp cập nhật.
- Dữ liệu tự lấy: Không có
- Kết quả: Trường Nhà cung cấp của các dòng sản phẩm thay đổi; không sinh chứng từ mới; không có bút toán
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Quy tắc chặn
Không có

Sửa và xóa theo trạng thái
Không có

Tự động chạy và thông báo
Không có

Liên kết phân hệ khác
Không có

Báo cáo liên quan
Không có

Phân quyền
Không có

Các thành phần liên quan
Không có

Đánh giá hiện trạng
Không có

- Kích hoạt: nút Cập nhật bảng chi phí công việc trên Yêu cầu mua hàng
- Ai được chạy: không có. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái khác New. Thiếu thì hệ thống báo "Chưa đủ dữ liệu trong tài liệu"
- Các bước xử lý:
  1. Kiểm tra nếu bản ghi có Bảng chi phí công việc
  2. Duyệt qua các dòng trong Danh sách yêu cầu mua hàng
  3. Nếu dòng nào có ID chi phí công việc tùy chỉnh khác với Bảng chi phí công việc của đơn hàng thì xóa ID chi phí công việc tùy chỉnh của dòng đó
  4. Cập nhật lại trường ID chi phí công việc tùy chỉnh cho tất cả các dòng trong Danh sách yêu cầu mua hàng theo Bảng chi phí công việc của đơn hàng
- Dữ liệu tự lấy: Bảng chi phí công việc lấy từ trường Bảng chi phí công việc
- Kết quả: trường ID chi phí công việc tùy chỉnh của các dòng trong Danh sách yêu cầu mua hàng thay đổi; không có chứng từ nào được sinh; bút toán Nợ/Có theo ghi theo trường cấu hình, không tự điền số tài khoản
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Cập nhật phân bổ phân tích trên Yêu cầu mua hàng
- Ai được chạy: analytic accounting. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái khác New. Thiếu thì hệ thống báo "Chưa đủ dữ liệu trong tài liệu"
- Các bước xử lý:
  1. Hệ thống kiểm tra trường Phân bổ phân tích trên chứng từ.
  2. Nếu trường Phân bổ phân tích trống, hệ thống bỏ qua.
  3. Nếu có các dòng yêu cầu, hệ thống gán giá trị từ trường Phân bổ phân tích của chứng từ cho tất cả các dòng yêu cầu.
- Dữ liệu tự lấy: Phân bổ phân tích lấy từ Phân bổ phân tích
- Kết quả: Phân bổ phân tích của các dòng yêu cầu thay đổi; không có thay đổi trạng thái; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Các nút dưới đây chưa lập phiếu (vượt giới hạn số phiếu của lần chạy): Job Cost Lines, Receipts, Request Employee Advance, action_view_employee_advance.

## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Loại hình mua sắm | "Product is required when the Procurement type is not Assets/Tools." | [?] |
| Bấm nút Create Picking and PO | "Please create some requisition lines." | [?] |
| Bấm nút Create Picking and PO | "Select Source location under the picking details." | [?] |
| Bấm nút Create Picking and PO | "Select Picking Type under the picking details." | [?] |
| Bấm nút Create Picking and PO | "Select Destination location under the picking details." | [?] |
| Bấm nút Create Picking and PO | "Please enter atleast one vendor on Requisition Lines for Requisition Action Purchase" | [?] |

## Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
|---|---|---|
| Number | Tất cả | Không sửa tay |
| Requisition Date | Khác New | Khóa |
| Department | Khác New | Khóa |
| Employee | Khác New | Khóa |
| Department Manager | Tất cả | Không sửa tay |
| Department Manager Reject | Tất cả | Không sửa tay |
| Approved by | Tất cả | Không sửa tay |
| Rejected by | Tất cả | Không sửa tay |
| Company | Khác New | Khóa |
| Currency | Khác New | Khóa |
| Source Location | Đã hủy, Đã giải ngân, Rejected | Khóa |
| Purchase Requisitions Line | Đã hủy, Đã giải ngân | Khóa |
| Requisition Deadline | Tất cả | Không sửa tay |
| Date Done | Tất cả | Không sửa tay |
| Department Approval Date | Tất cả | Không sửa tay |
| Department Manager Reject Date | Tất cả | Không sửa tay |
| Rejected Date | Tất cả | Không sửa tay |
| Approved Date | Tất cả | Không sửa tay |
| Received Date | Tất cả | Không sửa tay |
| Reason for Requisitions | Đã hủy, Đã giải ngân, Rejected | Khóa |
| Analytic Account | Đã hủy, Đã giải ngân, Rejected | Khóa |
| Destination Location | Đã hủy, Đã giải ngân, Rejected | Khóa |
| Internal Picking | Tất cả | Không sửa tay |
| Requisition Responsible | Khác New | Khóa |
| Confirmed by | Tất cả | Không sửa tay |
| Confirmed Date | Tất cả | Không sửa tay |
| Picking Type | Đã hủy, Đã giải ngân, Rejected | Khóa |
| Maintenance Request | Tất cả | Không sửa tay |
| Task / Job Order | Đã hủy, Đã giải ngân, Rejected | Khóa |
| Task / Job Order User | Đã hủy, Đã giải ngân, Rejected | Khóa |
| Dự án | Đã hủy, Đã giải ngân, Rejected hoặc không thuộc [New, Waiting Department Approval, Waiting IR Approval] | Khóa |
| Khách hàng | Theo điều kiện trên màn hình hoặc Create From JCS hoặc Khác New | Khóa |
| Create From JCS | Tất cả | Không sửa tay |
| Loại hình dịch vụ | Create From JCS hoặc Khác New | Khóa |
| Request Classification | Không thuộc [New, Waiting Department Approval, Waiting IR Approval] | Khóa |
| Mô tả | Không thuộc [New, Waiting Department Approval, Waiting IR Approval] | Khóa |
| Submission Date | Luôn khóa trên một số màn hình [?] | Khóa |
| Job Cost Sheet | Khác New | Khóa |
| Nhà cung cấp | Không thuộc [New, Approved, Picking / Purchase Created] | Khóa |
| Loại hình mua sắm | Không thuộc [New, Waiting Department Approval, Waiting IR Approval] | Khóa |

Chi tiết thêm/xóa:
- Hệ thống yêu cầu sản phẩm là bắt buộc khi loại mua sắm không phải là Tài sản/Công cụ.

Xóa chứng từ:
- Chứng từ chỉ có thể xóa khi ở trạng thái New, Đã hủy hoặc Rejected.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

không có

## Liên kết phân hệ khác

Khi thực hiện các thao tác trên Yêu cầu mua hàng, hệ thống có liên kết đến các chứng từ và nghiệp vụ sau:

Đề nghị tạm ứng
- Khi bấm nút Tạm ứng trên Yêu cầu mua hàng, hệ thống tạo mới chứng từ Đề nghị tạm ứng.
- Trạng thái của Đề nghị tạm ứng sau khi tạo là Nháp.
- Các thông tin khác của Đề nghị tạm ứng chưa xác định [?].

Chi tiết yêu cầu mua hàng
- Hệ thống cập nhật thông tin cho Chi tiết yêu cầu mua hàng khi có thay đổi trên Yêu cầu mua hàng.
- Trạng thái và nội dung cập nhật cụ thể chưa xác định [?].

## Báo cáo liên quan

Yêu cầu mua hàng

Purchase Requisition
- Mở từ: Danh sách Yêu cầu mua hàng
- Ai xem được: Chưa xác định [?]
- Tham số lọc: Chưa xác định [?]
- Nguồn dữ liệu và điều kiện chọn dòng: Chưa xác định [?]
- Định dạng: PDF
- Khổ giấy: Chưa xác định [?]
- In nhiều bản ghi: Chưa xác định [?]
- Ngôn ngữ in: Chưa xác định [?]
- Lưu bản in thành tệp đính kèm: Chưa xác định [?]

Purchase Requisition PDF
- Mở từ: Danh sách Yêu cầu mua hàng
- Ai xem được: Chưa xác định [?]
- Tham số lọc: Chưa xác định [?]
- Nguồn dữ liệu và điều kiện chọn dòng: Chưa xác định [?]
- Định dạng: PDF
- Khổ giấy: Chưa xác định [?]
- In nhiều bản ghi: Chưa xác định [?]
- Ngôn ngữ in: Chưa xác định [?]
- Lưu bản in thành tệp đính kèm: Chưa xác định [?]

CC1-CU & CT-30-01-PURCHASE REQUISITION
- Mở từ: Danh sách Yêu cầu mua hàng
- Ai xem được: Chưa xác định [?]
- Tham số lọc: Chưa xác định [?]
- Nguồn dữ liệu và điều kiện chọn dòng: Chưa xác định [?]
- Định dạng: PDF
- Khổ giấy: Chưa xác định [?]
- In nhiều bản ghi: Chưa xác định [?]
- Ngôn ngữ in: Chưa xác định [?]
- Lưu bản in thành tệp đính kèm: Chưa xác định [?]

Bảng đánh giá & chấp thuận chọn NCC
- Mở từ: Danh sách Yêu cầu mua hàng
- Ai xem được: Chưa xác định [?]
- Tham số lọc: Chưa xác định [?]
- Nguồn dữ liệu và điều kiện chọn dòng: Chưa xác định [?]
- Định dạng: PDF
- Khổ giấy: Chưa xác định [?]
- In nhiều bản ghi: Chưa xác định [?]
- Ngôn ngữ in: Chưa xác định [?]
- Lưu bản in thành tệp đính kèm: Chưa xác định [?]

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Portal | có | có | - | - |

Hệ thống áp dụng quy tắc lọc bản ghi để đảm bảo tính bảo mật dữ liệu giữa các công ty và giữa các nhân viên. Bản ghi yêu cầu mua vật tư được lọc theo công ty hiện tại đang chọn cho mọi người dùng. Đối với nhóm người dùng thông thường, hệ thống chỉ cho phép xem các bản ghi thuộc quyền sở hữu của chính họ. Các nhóm quản lý và nhân viên mua hàng được quyền xem toàn bộ bản ghi trong hệ thống.

Đối với người dùng cổng thông tin (Portal), hệ thống chỉ cho phép xem các bản ghi thuộc nhà thầu phụ của họ. Các quyền truy cập được gộp từ quyền trên model và quy tắc lọc dữ liệu; quy tắc toàn cục và quy tắc nhóm phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần một trong các điều kiện đúng. Hệ thống có trường Công ty để phân loại dữ liệu và áp dụng quy tắc lọc theo công ty.

Một số nút chức năng như Xác nhận, Phê duyệt bộ phận, Phê duyệt, Tạo đơn hàng và chọn đơn hàng, Từ chối, Hủy, Lấy hàng nội bộ, Tạo đơn hàng và So sánh bị giới hạn quyền theo nhóm. Các chức năng như chuẩn bị dòng đơn hàng, yêu cầu tồn kho, thiết lập bộ phận, yêu cầu chuyển kho, yêu cầu mua hàng và tạo yêu cầu thanh toán trước được thực thi vượt phân quyền.

Vai trò cụ thể của từng nhóm người dùng chưa xác định [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Purchase Requisitions Line | Danh sách dòng con của chứng từ | Chi tiết yêu cầu mua hàng |
| Đề nghị tạm ứng | Danh sách dòng con của chứng từ | Đề nghị tạm ứng |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-P-001 | Hệ thống bỏ qua logic kiểm tra quyền và điều kiện lọc của các tầng trước khi hiển thị danh sách đơn hàng lấy hàng. | Người dùng có thể thấy được các đơn hàng không thuộc quyền quản lý của mình. | Cao | Code | [Hồ sơ kỹ thuật](../../_tech/PMS/material_purchase_requisition.md#chuỗi-hàm-và-ghi-đè) | Sửa hoặc thay bằng chức năng chuẩn Odoo 17. |
| HT-P-002 | Hệ thống bỏ qua logic xử lý của các tầng trước khi thực hiện hành động hiển thị đơn hàng mua, dẫn đến việc bỏ qua các ràng buộc hoặc kiểm tra dữ liệu của hệ thống chuẩn. | Có thể gây ra lỗi dữ liệu hoặc bỏ qua các quy trình kiểm tra chuẩn của Odoo. | Cao | Code | [Hồ sơ kỹ thuật](../../_tech/PMS/material_purchase_requisition.md#chuỗi-hàm-và-ghi-đè) | Sửa hoặc thay bằng chức năng chuẩn Odoo 17. |
| HT-P-003 | Hệ thống bỏ qua logic xử lý của các tầng trước khi thực hiện yêu cầu mua hàng vì không gọi hàm super(). | Có thể làm mất dữ liệu hoặc bỏ qua các bước kiểm tra nghiệp vụ quan trọng của hệ thống. | Cao | Code | [Hồ sơ kỹ thuật](../../_tech/PMS/material_purchase_requisition.md#chuỗi-hàm-và-ghi-đè) | Sửa để gọi hàm super() nhằm đảm bảo tính toàn vẹn của dữ liệu và quy trình. |
| HT-P-004 | Hệ thống bỏ qua logic kiểm tra của các tầng trước khi thực hiện hành động chuyển đổi dòng sản phẩm thành yêu cầu mua hàng. | Có thể gây ra sai lệch dữ liệu hoặc bỏ qua các ràng buộc nghiệp vụ quan trọng của hệ thống. | Cao | Code | [Hồ sơ kỹ thuật](../../_tech/PMS/material_purchase_requisition.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |
| HT-P-005 | Hệ thống sử dụng tham chiếu cứng cho báo cáo Bảng đánh giá và chấp thuận chọn nhà cung cấp. Việc thay đổi cấu hình báo cáo hoặc đổi tên báo cáo trong hệ thống sẽ khiến chức năng này không hoạt động. | Gây khó khăn cho việc nâng cấp hoặc thay đổi cấu hình báo trình báo cáo. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/PMS/material_purchase_requisition.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |
| HT-P-006 | Hệ thống sử dụng tham chiếu cứng đến giao diện của đơn hàng nhập kho từ module chuẩn của Odoo. Việc thay đổi giao diện này trong các phiên bản Odoo tương lai có thể gây lỗi hiển thị hoặc không tìm thấy giao diện. | Thay đổi hành vi chuẩn của O lục làm khó nâng cấp hệ thống. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/PMS/material_purchase_requisition.md#chuỗi-hàm-và-ghi-đè) | Thay bằng chức năng chuẩn Odoo 17 bằng cách sử dụng `ir.actions.actions` với `xml_id` của hành động thay vì tham chiếu trực tiếp đến view. |
| HT-P-007 | Hệ thống sử dụng quyền hệ thống để truy cập tài khoản phân tích khi tạo dòng sản phẩm trên đơn hàng mua. | Đảm bảo hệ thống có quyền đọc dữ liệu phân tích ngay cả khi người dùng không có quyền truy cập trực tiếp vào tài khoản phân tích. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/PMS/material_purchase_requisition.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên |
| HT-P-008 | Hệ thống sử dụng quyền hệ thống để tạo phiếu xuất kho khi thực hiện yêu cầu cấp phát vật tư. Việc này có thể gây rủi ro nếu dữ liệu không được kiểm soát chặt chẽ trước khi tạo phiếu. | Có thể làm lộ dữ liệu hoặc bỏ qua các ràng buộc bảo mật của hệ thống khi tạo phiếu xuất kho. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/PMS/material_purchase_requisition.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là logic nghiệp vụ cần thiết để thực hiện việc cấp phát vật tư từ kho. |
| HT-P-009 | Hệ thống sử dụng quyền hệ thống để truy cập thông tin phòng ban và địa điểm đến của nhân viên, đảm bảo dữ liệu được lấy đúng khi nhân viên đó thuộc các phòng ban khác hoặc có quyền hạn hạn chế. | Đảm bảo tính toàn vẹn của dữ liệu khi truy cập thông tin nhân sự. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/PMS/material_purchase_requisition.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên |
| HT-P-010 | Hệ thống sử dụng quyền hệ thống để tạo phiếu xuất kho và lệnh chuyển kho cho các dòng yêu cầu vật tư nội bộ. Việc sử dụng quyền hệ thống ở đây là cần thiết để đảm bảo quy trình luân chuyển vật tư giữa các bộ phận hoặc kho nội bộ diễn ra trơn tru, tránh bị chặn bởi các quy định phân quyền của kho. | Không có ảnh hưởng tiêu cực đến dữ liệu kế toán hoặc công nợ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/PMS/material_purchase_requisition.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/PMS/material_purchase_requisition.md](../../_tech/PMS/material_purchase_requisition.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
