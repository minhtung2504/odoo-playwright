---
title: sale.amendment
linh_vuc: Bán hàng & Kinh doanh (CRM)
loai: chung_tu
model: sale.amendment
do_tin_cay: Code+View
cap_nhat: 2026-11-26
---
# sale.amendment

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-26 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ điều chỉnh đơn hàng
- [Ai thao tác](#phân-quyền): Nhân viên bán hàng và Quản lý bán hàng
- [Quy trình](#quy-trình): Nhập dòng sản phẩm, xác nhận điều chỉnh, hủy hoặc đưa về bản thảo, in chứng từ và xem lệnh lấy hàng
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Confirm Amendment, Cancel, Reset to Draft, Import lines, Print Amendment, Xem lệnh lấy hàng
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): Kho

## Hỏi đáp nhanh

#### sale.amendment: Đơn điều chỉnh: Làm thế nào để đưa chứng từ về trạng thái bản thảo?
Cách hỏi khác: Đưa đơn điều chỉnh về bản thảo; Reset đơn hàng về nháp
Nhấn nút Reset to Draft để đưa chứng từ trở về trạng thái bản thảo. Xem mục Đưa về bản thảo.

#### sale.amendment: Đơn điều chỉnh: Làm thế nào để hủy chứng từ điều chỉnh?
Cách hỏi khác: Hủy bỏ chứng từ điều chỉnh; Hủy đơn điều chỉnh
Nhấn nút Cancel để chuyển trạng thái điều chỉnh sang bị hủy. Xem mục Hủy điều chỉnh.

#### sale.amendment: Đơn điều chỉnh: Nhấn nút Import lines có tác dụng gì?
Cách hỏi khác: Nhập dòng sản phẩm; Thêm dòng sản phẩm bằng nút Import lines
Hệ thống thực hiện nhập các dòng dữ liệu. Xem mục Nhập dòng.

#### sale.amendment: Đơn điều chỉnh: Làm thế nào để in chứng từ điều chỉnh?
Cách hỏi khác: In phiếu chỉnh sửa đơn hàng; Xuất file điều chỉnh
Nhấn nút 🖨️ Print Amendment để hệ thống xuất file điều chỉnh. Xem mục In điều chỉnh.

#### sale.amendment: Đơn điều chỉnh: Làm thế nào để xem danh sách các lệnh lấy hàng?
Cách hỏi khác: Xem lệnh lấy hàng; Xem các lệnh chuyển kho
Nhấn nút Xem lệnh lấy hàng để hệ thống hiển thị danh sách các lệnh lấy hàng. Xem mục Xem lệnh lấy hàng.

#### sale.amendment: Chứng từ điều chỉnh đơn hàng: Đưa chứng từ điều chỉnh về trạng thái nháp?
Cách hỏi khác: Làm sao để đưa về bản thảo?; Cách đưa về trạng thái nháp?
Nhấn nút Reset to Draft để đưa chứng từ điều chỉnh trở về trạng thái bản thảo. Xem mục Đưa về bản thảo.

#### sale.amendment: Chứng từ điều chỉnh đơn hàng: Hệ thống có tự động tạo phiếu kho hay chứng từ nào khác không?
Cách hỏi khác: Liên kết với phân hệ kho?; Tạo phiếu kho khi điều chỉnh?
Hệ thống tạo hoặc ghi phiếu kho và các chứng từ khác khi thực hiện các thao tác liên quan đến việc tạo phiếu bổ sung hoặc phiếu trả hàng. Xem mục Liên kết phân hệ khác.

#### sale.amendment: Chứng từ điều chỉnh đơn hàng: Ai có quyền thực hiện các thao tác trên chứng từ điều chỉnh đơn hàng?
Cách hỏi khác: Phân quyền cho chứng từ điều chỉnh?; Ai được quyền chỉnh sửa?
Nhóm Nhân viên bán hàng được quyền xem, tạo và chỉnh sửa bản ghi. Nhóm Quản lý bán hàng có quyền đầy đủ bao gồm xem, tạo, chỉnh sửa, xóa và tạo bản ghi. Xem mục Phân quyền.

#### sale.amendment: Chứng từ điều chỉnh đơn hàng: Báo cáo điều chỉnh hợp đồng lấy dữ liệu từ đâu?
Cách hỏi khác: Nguồn dữ liệu báo cáo?
Báo cáo lấy dữ liệu từ các chứng từ sửa đổi hợp đồng. Xem mục Contract Amendment.

#### sale.amendment: Chứng từ điều chỉnh đơn hàng: Nhập thêm các dòng sản phẩm vào chứng từ?
Cách hỏi khác: Cách thêm dòng sản phẩm?; Nhập dòng sản phẩm?
Nhấn nút Import lines để thực hiện nhập các dòng dữ liệu. Xem mục Nhập dòng.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập vào menu Contract Amendment để thực hiện các thiết lập ban đầu.

Các danh mục cần khai báo trước:
* Root Sale Order
* Currency

Các tham số cần bật:
không có

Cách cấp số chứng từ:
không có

## Quy trình

Chứng từ không có trường trạng thái. Các bước chính của chức năng bao gồm:

1. Nhấn nút Import lines để thêm các dòng sản phẩm.
2. Nhấn nút Confirm Amendment để cập nhật đơn hàng gốc và tạo các lệnh chuyển kho. Hệ thống hiển thị thông báo xác nhận trước khi thực hiện.
3. Nhấn nút Reset to Draft để đưa chứng từ về trạng thái nháp.
4. Nhấn nút Cancel để hủy chứng từ.
5. Nhấn nút 🖨️ Print Amendment để in chứng từ.
6. Nhấn nút Xem các lệnh chuyển kho để xem các lệnh chuyển kho.

> **Lưu ý:** Các nút **Confirm Amendment**, **Cancel**, **Reset to Draft**, **Import lines** và **Xem các lệnh chuyển kho** chỉ hiển thị dựa trên điều kiện trên màn hình [?].

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Xác nhận điều chỉnh
1. Nhấn nút Confirm Amendment.
2. Hệ thống hiển thị thông báo xác nhận: "Confirming will update the root Sale Order and create stock transfers. Are you sure?".
3. Xác nhận để cập nhật Đơn bán gốc và tạo các lệnh chuyển kho.
Kết quả: Đơn bán gốc được cập nhật và các lệnh chuyển kho được khởi tạo.

### Hủy điều chỉnh
1. Nhấn nút Cancel.
Kết quả: Trạng thái điều chỉnh bị hủy.

### Đưa về bản thảo
1. Nhấn nút Reset to Draft.
Kết quả: Đơn điều chỉnh trở về trạng thái bản thảo.

### Nhập dòng
1. Nhấn nút Import lines.
Kết quả: Hệ thống thực hiện nhập các dòng dữ liệu.

### In điều chỉnh
1. Nhấn nút 🖨️ Print Amendment.
Kết quả: Hệ thống xuất file điều chỉnh.

### Xem lệnh lấy hàng
1. Nhấn nút Xem lệnh lấy hàng.
Kết quả: Hệ thống hiển thị danh sách các lệnh lấy hàng.

## Kịch bản minh họa

Kịch bản này mô tả việc bổ sung sản phẩm cho đơn hàng hiện có.

1. Người dùng nhấn nút Import lines để thêm dòng sản phẩm mới vào chứng từ.
2. Người dùng nhấn nút Confirm Amendment. Hệ thống hiển thị thông báo xác nhận trước khi thực hiện.
3. Hệ thống cập nhật đơn hàng gốc và tạo các lệnh chuyển kho.
4. Hệ thống tạo hoặc ghi phiếu kho và chứng từ khác tùy thuộc vào việc tạo phiếu bổ sung hoặc phiếu trả hàng.

Số liệu minh họa:
*   Số lượng bổ sung: 10
*   Đơn giá: 100.000
*   Thành tiền: 1.000.000

Bút toán:
*   Nợ: Tài khoản lấy từ trường cấu hình
*   Có: Tài khoản lấy từ trường cấu hình

> **Lưu ý:** Các trạng thái và điều kiện cụ thể cho việc tạo hoặc ghi phiếu kho và chứng từ khác chưa xác định [?].

## Các trường

Chưa tìm thấy bản dịch tiếng Việt của module; hai cột nhãn dùng chuỗi gốc trong mã nguồn.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (5 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Root Sale Order | Root Sale Order | Liên kết với đơn bán. | Tùy chỉnh Xboss |
| Change Lines | Change Lines | Thay đổi các dòng hàng. | Tùy chỉnh Xboss |
| Related stock transfers | Related stock transfers | Các phiếu kho liên quan. | Tùy chỉnh Xboss |
| Currency | Currency | Chọn loại tiền tệ. | Tùy chỉnh Xboss |
| Root Contract | Root Contract | Số hợp đồng gốc. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Root Sale Order | Người dùng nhập | - | Luôn bắt buộc | Khóa khi luôn khóa trên một số màn hình |
| Change Lines | Người dùng nhập | - | - | Khóa khi theo điều kiện trên màn hình |
| Related stock transfers | Hệ thống điền | - | - | Không sửa tay |
| Currency | Tự lấy | lấy từ Root Sale Order | - | Luôn sửa được |
| Root Contract | Tự lấy | lấy từ Root Sale Order | - | Luôn sửa được |



## Giá trị tự động điền

Không có giá trị tự động điền ngoài giá trị người dùng nhập. [Code+View]

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Confirm Amendment | ẩn khi theo điều kiện trên màn hình | - | - | có |
| Cancel | ẩn khi theo điều kiện trên màn hình | - | - | có |
| Reset to Draft | ẩn khi theo điều kiện trên màn hình | - | - | có |
| Import lines | ẩn khi theo điều kiện trên màn hình | - | - | có |
| 🖨️ Print Amendment | luôn hiện | - | Tùy chỉnh Xboss | có |
| action_view_pickings | ẩn khi theo điều kiện trên màn hình | - | - | có |

#### 🖨️ Print Amendment
- Kích hoạt: nút 🖨️ Print Amendment trên phiếu chỉnh sửa đơn hàng
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống thực hiện lệnh in báo cáo chỉnh sửa đơn hàng
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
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
| Root Sale Order | Khóa khi luôn khóa trên một số màn hình |
| Change Lines | Khóa khi theo điều kiện trên màn hình |
| Related stock transfers | Không sửa tay |

Chi tiết điều kiện:
*   Root Sale Order: Khóa khi luôn khóa trên một số màn hình [?].
*   Change Lines: Khóa khi theo điều kiện trên màn hình [?].
*   Related stock transfers: Không sửa tay.

Xóa chứng từ:
*   Chưa xác định [?].

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Mức tin cậy: [?]

### Liên kết phân hệ khác

Khi thực hiện các thao tác trên chứng từ Điều chỉnh đơn hàng, hệ thống thực hiện các liên kết sau:

Kho
*   Phiếu kho: Hệ thống tạo hoặc ghi phiếu kho khi thực hiện các thao tác liên quan đến việc tạo phiếu bổ sung.
*   Chứng từ khác: Hệ thống tạo hoặc ghi chứng từ khác khi thực hiện các thao tác liên quan đến việc tạo phiếu trả hàng.

Các trạng thái và điều kiện cụ thể cho việc tạo hoặc ghi các chứng từ này chưa xác định [?].

## Báo cáo liên quan

Mức tin cậy: [UI]

### Contract Amendment

Vị trí mở báo cáo
Người dùng mở báo cáo từ danh sách các chứng từ sửa đổi hợp đồng.

Quyền xem
Chưa xác định [?].

Tham số lọc
Chưa xác định [?].

Nguồn dữ liệu và điều kiện chọn dòng
Báo cáo lấy dữ liệu từ các chứng từ sửa đổi hợp đồng.

Định dạng và khổ giấy
Báo cáo sử dụng định dạng PDF với khổ giấy Euro.

In nhiều bản ghi
Chưa xác định [?].

Ngôn ngữ in
Chưa xác định [?].

Lưu bản in thành tệp đính kèm
Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| User: Own Documents Only | có | có | có | - |
| Administrator | có | có | có | có |

Mức tin cậy: [Code]

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Nhân viên bán hàng được quyền xem, tạo và chỉnh sửa bản ghi chỉnh sửa đơn hàng. Người dùng thuộc nhóm Quản lý bán hàng có quyền đầy đủ bao gồm xem, tạo, chỉnh sửa, xóa và tạo bản ghi chỉnh sửa đơn hàng.

Quy tắc lọc bản ghi chưa được thiết lập [?]. Hệ thống không có quy tắc lọc theo công ty vì mẫu dữ liệu không có trường công ty [?]. Các trường, nút và menu không bị ẩn theo nhóm. Hệ thống không có chức năng chạy quyền hệ thống để vượt phân quyền.

Nhóm Nhân viên bán hàng kế thừa quyền từ nhóm Người dùng. Nhóm Quản lý bán hàng kế thừa quyền từ nhóm Nhân viên bán hàng và các nhóm liên quan khác.

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Change Lines | Danh sách dòng con của chứng từ | - |

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ban_hang/sale_amendment.md](../../_tech/ban_hang/sale_amendment.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
