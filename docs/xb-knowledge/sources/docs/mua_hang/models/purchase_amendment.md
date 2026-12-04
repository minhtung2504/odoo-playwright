---
title: purchase.amendment
linh_vuc: Mua hàng
loai: chung_tu
model: purchase.amendment
do_tin_cay: Code+View
cap_nhat: 2026-11-26
---
# purchase.amendment

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-26 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ điều chỉnh đơn hàng mua hàng
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Nhập dòng sản phẩm, xác nhận điều chỉnh, xem phiếu nhập kho, in chứng từ điều chỉnh, đưa về bản thảo, hủy chứng từ
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Confirm Amendment, Cancel, Reset to Draft, Import lines, Xem phiếu nhập kho, Print Amendment
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### purchase.amendment: Đơn hàng điều chỉnh: Làm thế nào để đưa chứng từ về trạng thái bản thảo?
Cách hỏi khác: Đưa về bản thảo; đưa về nháp
Nhấn nút Reset to Draft trên chứng từ cần chỉnh sửa. Xem mục Đưa về bản thảo.

#### purchase.amendment: Đơn hàng điều chỉnh: Làm thế nào để nhập thêm các dòng sản phẩm?
Cách hỏi khác: Nhập dòng sản phẩm; bổ sung dòng sản phẩm
Nhấn nút Import lines trên chứng từ cần bổ sung dòng. Xem mục Nhập dòng.

#### purchase.amendment: Đơn hàng điều chỉnh: Làm thế nào để xem các phiếu nhập kho liên quan?
Cách hỏi khác: Xem phiếu nhập kho; kiểm tra phiếu nhập kho
Nhấn nút Xem phiếu nhập kho trên chứng từ cần kiểm tra. Xem mục Xem phiếu nhập kho.

#### purchase.amendment: Đơn hàng điều chỉnh: Làm thế nào để in chứng từ điều chỉnh?
Cách hỏi khác: In chứng từ điều chỉnh; xuất file điều chỉnh
Nhấn nút Print Amendment trên chứng từ cần in. Xem mục In chứng từ điều chỉnh.

#### purchase.amendment: Đơn hàng điều chỉnh: Tại sao không thể chỉnh sửa các dòng thay đổi (Change Lines)?
Cách hỏi khác: Tại sao không sửa được dòng; lỗi không sửa được dòng
Hệ thống khóa chỉnh sửa khi thỏa mãn điều kiện trên màn hình. Xem mục Sửa và xóa theo trạng thái.

#### purchase.amendment: Đơn hàng điều chỉnh: Tại sao không thể chỉnh sửa thủ công các phiếu chuyển kho liên quan (Related stock transfers)?
Cách hỏi khác: Tại sao không sửa được phiếu chuyển kho; lỗi không sửa được phiếu chuyển kho
Hệ thống không cho phép chỉnh sửa thủ công các trường này. Xem mục Sửa và xóa theo trạng thái.

#### purchase.amendment: Chứng từ bổ sung đơn hàng: Ai có quyền xem và tạo bản ghi chỉnh sửa đơn hàng?
Cách hỏi khác: Ai được quyền tạo chứng từ này; Quyền hạn của nhân viên mua hàng là gì?
Người dùng thuộc nhóm Nhân viên mua hàng có quyền xem và tạo bản ghi nhưng không có quyền sửa hoặc xóa. Người dùng thuộc nhóm Quản lý mua hàng có đầy đủ quyền xem, tạo, sửa và xóa bản ghi.
Xem mục Phân quyền trong tài liệu.

#### purchase.amendment: Chứng từ bổ sung đơn hàng: Các trường nào không cho phép sửa thủ công?
Cách hỏi khác: Trường nào bị khóa sửa?
Trường Related stock transfers không cho phép chỉnh sửa thủ công.
Xem mục Sửa và xóa theo trạng thái trong tài liệu.

#### purchase.amendment: Chứng từ bổ sung đơn hàng: Làm thế nào để nhập các dòng sản phẩm bổ sung?
Cách hỏi khác: Cách nhập dòng sản phẩm; Nhấn nút nào để thêm dòng?
Người dùng chọn chứng từ cần bổ sung dòng và nhấn nút Import lines. Hệ thống sẽ cho phép nhập các dòng sản phẩm.
Xem mục Nhập dòng trong tài liệu.

#### purchase.amendment: Chứng từ bổ sung đơn hàng: Làm thế nào để đồng bộ hóa các phiếu nhập kho?
Cách hỏi khác: Cách cập nhật đơn mua hàng gốc và đồng bộ phiếu nhập; Nhấn nút nào để đồng bộ?
Người dùng chọn chứng từ cần điều chỉnh và nhấn nút Confirm Amendment. Hệ thống sẽ cập nhật Đơn mua hàng gốc và đồng bộ hóa các phiếu nhập kho.
Xem mục Xác nhận điều chỉnh trong tài liệu.

#### purchase.amendment: Chứng từ bổ sung đơn hàng: Làm thế nào để xem các phiếu nhập kho liên quan?
Cách hỏi khác: Xem phiếu nhập kho ở đâu?
Người dùng chọn chứng từ cần kiểm tra và nhấn nút Xem phiếu nhập kho. Hệ thống sẽ hiển thị các phiếu nhập kho liên quan.
Xem mục Xem phiếu nhập kho trong tài liệu.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Đường dẫn menu: Purchase Amendment
Danh mục cần khai báo trước:
- Đơn hàng gốc
- Tiền tệ
Tham số cần bật: không có
Cách cấp số chứng từ: không có

## Quy trình

Chứng từ này không có trường trạng thái. Các bước chính của chức năng bao gồm:

1. Nhấn nút Import lines để nhập các dòng sản phẩm.
2. Nhấn nút Confirm Amendment để cập nhật đơn mua hàng gốc và đồng bộ các phiếu nhập kho.
3. Nhấn nút Xem phiếu nhập kho để xem các phiếu nhập kho.
4. Nhấn nút Print Amendment để in chứng từ điều chỉnh.
5. Nhấn nút Reset to Draft để đưa chứng từ về trạng thái nháp.
6. Nhấn nút Cancel để hủy chứng từ.

Các nút bấm và hành động:

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| - | - | **Confirm Amendment** | - | Theo điều kiện trên màn hình |
| - | - | **Cancel** | - | Theo điều kiện trên màn hình |
| - | - | **Reset to Draft** | - | Theo điều kiện trên màn hình |
| - | - | **Import lines** | - | Theo điều kiện trên màn hình |
| - | - | **Xem phiếu nhập kho** | - | Theo điều kiện trên màn hình |
| - | - | **Print Amendment** | - | Luôn |

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Xác nhận điều chỉnh
1. Chọn chứng từ cần điều chỉnh.
2. Nhấn nút Confirm Amendment.
3. Hệ thống hiển thị thông báo xác nhận việc cập nhật Đơn mua hàng gốc và đồng bộ hóa các phiếu nhập kho.
4. Nhấn xác nhận để hoàn tất.
Kết quả: Hệ thống cập nhật Đơn mua hàng gốc và đồng bộ hóa các phiếu nhập kho.

### Hủy điều chỉnh
1. Chọn chứng từ cần hủy.
2. Nhấn nút Cancel.
Kết quả: Chứng từ chuyển sang trạng thái hủy.

### Đưa về bản thảo
1. Chọn chứng từ cần chỉnh sửa.
2. Nhấn nút Reset to Draft.
Kết quả: Chứng từ chuyển về trạng thái bản thảo.

### Nhập dòng
1. Chọn chứng từ cần bổ sung dòng.
2. Nhấn nút Import lines.
Kết quả: Hệ thống cho phép nhập các dòng sản phẩm.

### Xem phiếu nhập kho
1. Chọn chứng từ cần kiểm tra.
2. Nhấn nút Xem phiếu nhập kho.
Kết quả: Hệ thống hiển thị các phiếu nhập kho liên quan.

### In chứng từ điều chỉnh
1. Chọn chứng từ cần in.
2. Nhấn nút Print Amendment.
Kết quả: Hệ thống xuất file chứng từ điều chỉnh.

## Kịch bản minh họa

Kịch bản này mô tả việc cập nhật số lượng sản phẩm trên đơn mua hàng gốc và đồng bộ hóa các phiếu nhập kho liên quan.

1. Người dùng nhấn nút Import lines để nhập các dòng sản phẩm mới hoặc cập nhật số lượng.
2. Người dùng nhấn nút Confirm Amendment. Hệ thống cập nhật đơn mua hàng gốc và đồng bộ các phiếu nhập kho.
3. Người dùng nhấn nút Xem phiếu nhập kho để kiểm tra các phiếu nhập kho đã được cập nhật.
4. Người dùng nhấn nút Print Amendment để in chứng từ điều chỉnh.

Số liệu minh họa:
- Số lượng cũ: 10
- Số lượng mới: 15
- Đơn giá: 100
- Tổng tiền: 1500

Trạng thái và chứng từ:
- Chứng từ này không có trường trạng thái.
- Hệ thống sinh báo cáo chỉnh sửa đơn hàng sau khi nhấn nút Print Amendment.

Bút toán:
- Hệ thống ghi nhận bút toán dựa trên các trường cấu hình của đơn hàng.
- Tài khoản ghi sổ lấy từ trường cấu hình của đơn hàng.

> **Lưu ý:** Người dùng có thể nhấn nút **Reset to Draft** để đưa chứng từ về trạng thái nháp hoặc nhấn nút **Cancel** để hủy chứng từ.

## Các trường

Chưa tìm thấy bản dịch tiếng Việt của module; hai cột nhãn dùng chuỗi gốc trong mã nguồn.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (5 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Root Purchase Order | Root Purchase Order | Chọn đơn mua gốc. | Tùy chỉnh Xboss |
| Change Lines | Change Lines | Thay đổi các dòng hàng. | Tùy chỉnh Xboss |
| Related stock transfers | Related stock transfers | Các phiếu kho liên quan. | Tùy chỉnh Xboss |
| Currency | Currency | Chọn loại tiền tệ. | Tùy chỉnh Xboss |
| Root Contract | Root Contract | Số hợp đồng gốc. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Root Purchase Order | Người dùng nhập | - | Luôn bắt buộc | Khóa khi luôn khóa trên một số màn hình |
| Change Lines | Người dùng nhập | - | - | Khóa khi theo điều kiện trên màn hình |
| Related stock transfers | Hệ thống điền | - | - | Không sửa tay |
| Currency | Tự lấy | lấy từ Root Purchase Order | - | Luôn sửa được |
| Root Contract | Tự lấy | lấy từ Root Purchase Order | - | Luôn sửa được |



## Giá trị tự động điền

Không có giá trị tự động điền ngoài giá trị người dùng nhập. [Code+View]

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Confirm Amendment | ẩn khi theo điều kiện trên màn hình | - | - | có |
| Cancel | ẩn khi theo điều kiện trên màn hình | - | - | có |
| Reset to Draft | ẩn khi theo điều kiện trên màn hình | - | - | có |
| Import lines | ẩn khi theo điều kiện trên màn hình | - | - | có |
| Print Amendment | luôn hiện | - | Tùy chỉnh Xboss | có |
| action_view_pickings | ẩn khi theo điều kiện trên màn hình | - | - | có |

#### Print Amendment
- Kích hoạt: nút Print Amendment trên phiếu chỉnh sửa đơn hàng
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống thực thi hành động in báo cáo chỉnh sửa đơn hàng
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: sinh báo cáo chỉnh sửa đơn hàng
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

Không có công thức tính riêng.

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

Không có quy tắc chặn riêng được khai báo bằng ràng buộc hay thông báo lỗi trong code.

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái |
| :--- | :--- |
| Root Purchase Order | Khóa khi luôn khóa trên một số màn hình |
| Change Lines | Khóa khi theo điều kiện trên màn hình |
| Related stock transfers | Không sửa tay |

Chi tiết điều kiện:
- Root Purchase Order: Không thể chỉnh sửa khi hệ thống khóa trên một số màn hình nhất định.
- Change Lines: Không thể chỉnh sửa khi thỏa mãn điều kiện trên màn hình.
- Related stock transfers: Không cho phép chỉnh sửa thủ công.

Xóa chứng từ:
Chưa xác định [?].

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Không có phát sinh sang phân hệ khác trong dữ kiện.

## Báo cáo liên quan

Mức tin cậy: [UI]

### Purchase addendum

Đường dẫn truy cập
Người dùng mở báo cáo từ danh sách các chứng từ bổ sung đơn hàng.

Quyền truy cập
Chưa xác định [?].

Tham số lọc
Chưa xác định [?].

Nguồn dữ liệu và điều kiện chọn dòng
Báo cáo lấy dữ liệu từ các chứng từ bổ sung đơn hàng. Người dùng chọn các chứng từ cần in từ danh sách để xuất báo cáo.

Định dạng và khổ giấy
Báo cáo sử dụng định dạng PDF với khổ giấy Euro.

Cách thức in
Hệ thống in nhiều bản ghi ra một tài liệu.

Ngôn ngữ in
Chưa xác định [?].

Lưu bản in thành tệp đính kèm
Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| User | có | có | có | - |
| Administrator | có | có | có | có |

Hệ thống phân quyền dựa trên nhóm người dùng và quy tắc lọc bản ghi. Quyền truy cập được gộp từ quyền của nhóm và các nhóm kế thừa. Quy tắc lọc toàn cục yêu cầu thỏa mãn đồng thời tất cả điều kiện, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện.

Hệ thống không có quy tắc lọc theo công ty và không có trường công ty trên bản ghi. Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Một số chức năng được thực hiện vượt phân quyền để đảm bảo vận hành hệ thống.

Người dùng thuộc nhóm Nhân viên mua hàng có quyền xem và tạo bản ghi nhưng không có quyền sửa hoặc xóa [Code]. Người dùng thuộc nhóm Quản lý mua hàng có đầy đủ quyền xem, tạo, sửa và xóa bản ghi. Các quyền cụ thể cho các vai trò khác chưa xác định [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Change Lines | Danh sách dòng con của chứng từ | - |

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/mua_hang/purchase_amendment.md](../../_tech/mua_hang/purchase_amendment.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
