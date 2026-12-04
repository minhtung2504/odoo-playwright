---
title: Đăng ký văn phòng phẩm
linh_vuc: -
loai: chung_tu
model: material.requisition
do_tin_cay: Code+View
cap_nhat: 2026-11-26
---
# Đăng ký văn phòng phẩm

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-26 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Đăng ký văn phòng phẩm là chức năng cho phép người dùng tạo yêu cầu cấp phát vật tư.
- [Ai thao tác](#phân-quyền): Người dùng thuộc nhóm Nhân viên được quyền xem và tạo yêu cầu cấp phát vật tư.
- [Quy trình](#quy-trình): Mới -> Đã gửi -> Đã duyệt -> Đang Tiến Hành -> Hoàn thành
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Import Material Items, Create Transfer, Xem phiếu chuyển, Xem dòng đăng ký văn phòng phẩm
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): Hệ thống hỗ trợ các hành động chuyển kho và nhập dữ liệu từ tệp CSV.

## Hỏi đáp nhanh

#### Đăng ký văn phòng phẩm: Nút Create Transfer làm gì?
Cách hỏi khác: Nút tạo phiếu chuyển có tác dụng gì?; Bấm Create Transfer thì hệ thống làm gì?
Hệ thống kiểm tra tính hợp lệ của các dòng vật tư và tạo mới bản ghi chuyển đổi với các dòng vật tư, công ty và địa điểm đến từ Đăng ký văn phòng phẩm. Hệ thống đồng thời tạo các dòng bút toán cho bản ghi chuyển đổi và sinh chứng từ ở trạng thái mới.
Xem mục nút Create Transfer trên Đăng ký văn phòng phẩm.

#### Đăng ký văn phòng phẩm: Tại sao không thể nhập dữ liệu từ file khi trạng thái là Mới?
Cách hỏi khác: Tại sao nút Import Material Items bị khóa khi trạng thái là Mới?; Tại sao không cho nhập file khi đang ở trạng thái Mới?
Hệ thống chỉ cho phép thực hiện nhập dữ liệu vật tư từ file khi trạng thái của Đăng ký văn phòng phẩm không thuộc [Mới, Đã gửi].
Xem mục nút Import Material Items trên Đăng ký văn phòng phẩm.

#### Đăng ký văn phòng phẩm: Nút Xem phiếu chuyển hiển thị gì?
Cách hỏi khác: Làm sao để xem danh sách phiếu chuyển?; Nút Xem phiếu chuyển dùng để làm gì?
Hệ thống hiển thị danh sách các phiếu chuyển có mã yêu cầu tương ứng với Đăng ký văn phòng phẩm hiện tại. Điều kiện để sử dụng nút này là Số lượng phiếu chuyển phải bằng 0.
Xem mục nút Xem phiếu chuyển trên Đăng ký văn phòng phẩm.

#### Làm thế nào để xem danh sách dòng đăng ký văn phòng phẩm?
Cách hỏi khác: Xem các dòng đăng ký văn phòng phẩm ở đâu?; Cách xem dòng đăng ký văn phòng phẩm?
Người dùng nhấn nút Xem dòng đăng ký văn phòng phẩm khi bản ghi chưa có dòng đăng ký văn phòng phẩm. Hệ thống sẽ mở cửa sổ hiển thị danh sách các dòng đăng ký văn phòng phẩm có cùng ID với dòng hiện tại.
Xem mục Xem danh sách dòng đăng ký.

#### Đăng ký văn phòng phẩm: Làm thế nào để nhập văn phòng phẩm từ tệp CSV?
Cách hỏi khác: Cách nhập dữ liệu từ file CSV?; Làm sao để dùng tệp CSV nhập dữ liệu?
Người dùng nhấn nút Import để mở cửa sổ nhập văn phòng phẩm tệp CSV. Hệ thống sẽ đọc và xử lý dữ liệu từ tệp CSV đã tải lên để cập nhật hoặc tạo mới các dòng sản phẩm trong Đăng ký văn phòng phẩm.
Xem mục Nhập dữ liệu từ file.

#### Đăng ký văn phòng phẩm: trường Dòng đăng ký văn phòng phẩm có thể sửa khi nào?
Cách hỏi khác: khi nào được sửa dòng đăng ký; điều kiện chỉnh sửa dòng đăng ký
Người dùng chỉ có thể chỉnh sửa khi trạng thái của chứng từ là Mới hoặc Đã gửi.
Xem mục Sửa và xóa theo trạng thái.

#### Đăng ký văn phòng phẩm: nút Create Transfer làm gì?
Cách hỏi khác: nút tạo phiếu chuyển có tác dụng gì; chức năng của nút Create Transfer
Hệ thống kiểm tra tính hợp lệ của các dòng vật tư, sau đó tạo mới bản ghi chuyển đổi với các dòng vật tư, công ty và địa điểm đến từ Đăng ký văn phòng phẩm. Hệ thống đồng thời tạo các dòng bút toán cho bản ghi chuyển đổi và sinh chứng từ ở trạng thái mới.
Xem mục Nút bấm và chức năng.

#### Đăng ký văn phòng phẩm: hệ thống có liên kết với phân hệ nào không?
Cách hỏi khác: chức năng này có kết nối với phần nào khác không; các hành động liên kết
Hệ thống hỗ trợ thực hiện Chuyển Kho cho các Dòng ĐKVPP và Nhập văn phòng phẩm tệp CSV.
Xem mục Liên kết phân hệ khác.

#### Đăng ký văn phòng phẩm: ai có quyền thực hiện các thao tác trên hệ thống?
Cách hỏi khác: quyền hạn của nhóm nhân viên và cán bộ là gì; phân quyền cho chức năng này
Nhóm Nhân viên được quyền xem và tạo yêu cầu cấp phát vật tư. Nhóm Cán bộ cấp phát vật tư có quyền đầy đủ bao gồm xem, tạo, chỉnh sửa và xóa.
Xem mục Phân quyền.

#### Đăng ký văn phòng phẩm: dữ liệu từ nút Create Transfer lấy từ đâu?
Cách hỏi khác: các thông tin trong phiếu chuyển lấy từ đâu; nguồn dữ liệu của nút Create Transfer
Các dòng vật tư, Công ty và Địa điểm đến được lấy từ Đăng ký văn phòng phẩm.
Xem mục Nút bấm và chức năng.

#### Đăng ký văn phòng phẩm: nút Xem phiếu chuyển hiển thị gì?
Cách hỏi khác: xem phiếu chuyển ở đâu; chức năng nút xem phiếu chuyển
Hệ thống hiển thị danh sách các phiếu chuyển có mã yêu cầu tương ứng với Đăng ký văn phòng phẩm hiện tại khi Số lượng phiếu chuyển là 0.
Xem mục Nút bấm và chức năng.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập đường dẫn: Material Requisition ‣ Material Requisition ‣ Material Requisitions.

Các danh mục cần khai báo trước:
- Yêu cầu bởi
- Vị trí đích
- Công ty
- Đề nghị phê duyệt

Các tham số cần bật: không có.

Cách cấp số chứng từ: không có.

## Quy trình

Mới -> Đã gửi -> Đã duyệt -> Đang Tiến Hành -> Hoàn thành

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| - | - | - | - | - |

### Các bước chính của chức năng

1. Đăng ký văn phòng phẩm: Người dùng tạo yêu cầu mới với trạng thái Mới.
2. Nhập mặt hàng: Người dùng nhấn nút Import Material Items khi trạng thái không thuộc Mới và Đã gửi.
3. Tạo phiếu chuyển: Người dùng nhấn nút Create Transfer khi trạng thái khác Đang Tiến Hành.
4. Xem dòng đăng ký: Người dùng nhấn nút Xem dòng đăng ký văn phòng phẩm khi không có Dòng đăng ký văn phòng phẩm.
5. Xem phiếu chuyển: Người dùng nhấn nút Xem phiếu chuyển khi Số lượng phiếu chuyển là 0.

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới Đăng ký văn phòng phẩm
1. Truy cập menu Material Requisitions.
2. Chọn chức năng tạo mới Đăng ký văn phòng phẩm.
3. Nhập thông tin vào trường Công ty.
4. Nhấn nút Create Transfer để tạo phiếu chuyển.
Kết quả: Hệ thống tạo mới bản ghi Đăng ký văn phòng phẩm với trạng thái ban đầu.

### Xem danh sách dòng đăng ký
1. Tại bản ghi Đăng ký văn phòng phẩm chưa có dòng đăng ký văn phòng phẩm, nhấn nút Xem dòng đăng ký văn phòng phẩm.
Kết quả: Hệ thống hiển thị danh sách các dòng đăng ký văn phòng phẩm.

### Xem danh sách phiếu chuyển
1. Tại bản ghi Đăng ký văn phòng phẩm có Số lượng phiếu chuyển là 0, nhấn nút Xem phiếu chuyển.
Kết quả: Hệ thống hiển thị danh sách các phiếu chuyển.

### Nhập dữ liệu từ file
1. Tại bản ghi Đăng ký văn phòng phẩm có trạng thái không thuộc [Mới, Đã gửi], nhấn nút Import Material Items.
Kết quả: Hệ thống thực hiện nhập dữ liệu vật tư từ file.

### Tạo phiếu chuyển
1. Tại bản ghi Đăng ký văn phòng phẩm có trạng thái khác Đang Tiến Hành, nhấn nút Create Transfer.
Kết quả: Hệ thống tạo phiếu chuyển cho bản ghi.

## Kịch bản minh họa

Người dùng tạo yêu cầu Đăng ký văn phòng phẩm với trạng thái Mới. Người dùng nhấn nút Create Transfer để hệ thống kiểm tra tính hợp lệ của các dòng vật tư. Hệ thống tự động lấy các thông tin từ Đăng ký văn phòng phẩm gồm: Các dòng vật tư, Công ty và Địa điểm đến để tạo mới bản ghi chuyển đổi. Hệ thống sinh chứng từ ở trạng thái mới và tạo các dòng bút toán cho bản ghi chuyển đổi với tài khoản Nợ/Có theo trường cấu hình.

Số liệu minh họa:
- Số lượng yêu cầu: 1
- Số lượng dòng vật tư: 1
- Số lượng phiếu chuyển: 1

Các trạng thái:
- Mới
- Đã gửi
- Đã duyệt
- Đang Tiến Hành
- Hoàn thành

Chứng từ được sinh:
- Bản ghi chuyển đổi (phiếu chuyển)

Bút toán:
- Nợ: [?]
- Có: [?]
(Tài khoản lấy từ trường cấu hình)

> **Lưu ý:** Nút Create Transfer chỉ khả dụng khi trạng thái của Đăng ký văn phòng phẩm khác Đang Tiến Hành.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (11 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tên | Name | Tên của yêu cầu hoặc đơn hàng. | Tùy chỉnh Xboss |
| Yêu cầu bởi | Request by | Người yêu cầu đơn hàng. | Tùy chỉnh Xboss |
| Vị trí đích | Destination Location Id | Vị trí nhận hàng dự kiến. | Tùy chỉnh Xboss |
| Vị trí nguồn | Source Locations | Các vị trí nguồn chứa vật tư. | Tùy chỉnh Xboss |
| Có thể thay đổi các vị trí | Can Edit Locations | Cho phép thay đổi vị trí nguồn. | Tùy chỉnh Xboss |
| Trạng thái | Status | Trạng thái hiện tại của yêu cầu. | Tùy chỉnh Xboss |
| Dòng đăng ký văn phòng phẩm | Material Requisition Lines | Danh sách các mặt hàng đăng ký. | Tùy chỉnh Xboss |
| Số lượng dòng | Lines Count | Tổng số lượng dòng đăng ký. | Tùy chỉnh Xboss |
| Số lượng phiếu chuyển | Transfer Count | Số lượng phiếu chuyển hàng đã tạo. | Tùy chỉnh Xboss |
| Công ty | Company Id | Công ty quản lý đơn hàng. | Tùy chỉnh Xboss |
| Đề nghị phê duyệt | Approval Request | Đề nghị phê duyệt liên quan. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tên | Hệ thống điền | mặc định /; gán thêm khi lưu mới | - | Không sửa tay |
| Yêu cầu bởi | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Vị trí đích | Người dùng nhập | - | - | Luôn sửa được |
| Vị trí nguồn | Người dùng nhập | - | - | Khóa khi Có thể thay đổi các vị trí là sai |
| Có thể thay đổi các vị trí | Tự tính | tự tính từ Yêu cầu bởi | - | Luôn sửa được |
| Trạng thái | Người dùng nhập | mặc định Mới; gán thêm khi lưu mới | - | Luôn sửa được |
| Dòng đăng ký văn phòng phẩm | Người dùng nhập | - | - | Khóa khi Trạng thái không thuộc [Mới, Đã gửi] |
| Số lượng dòng | Tự tính | tự tính | - | Luôn sửa được |
| Số lượng phiếu chuyển | Tự tính | tự tính | - | Luôn sửa được |
| Công ty | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Luôn sửa được |
| Đề nghị phê duyệt | Hệ thống điền | - | - | Không sửa tay |

### Trường lựa chọn

Giá trị của Trạng thái:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Mới | Chứng từ mới tạo |
| Đã gửi | Chứng từ đã gửi đi |
| Đã duyệt | Chứng từ đã được phê duyệt |
| Đang Tiến Hành | Chứng từ đang trong quá trình xử lý |
| Hoàn thành | Chứng từ đã hoàn thành |

## Giá trị tự động điền

Lúc tạo mới:
- Tên: mặc định /; gán thêm khi lưu mới
- Yêu cầu bởi: mặc định tính lúc tạo mới [Code]
- Trạng thái: mặc định Mới; gán thêm khi lưu mới
- Công ty: mặc định tính lúc tạo mới [Code]

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Tên (gán thêm khi lưu mới), Trạng thái (gán thêm khi lưu mới)

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Import Material Items | ẩn khi Trạng thái không thuộc [Mới, Đã gửi] | - | Tùy chỉnh Xboss | có |
| Create Transfer | ẩn khi Trạng thái khác Đang Tiến Hành | - | Tùy chỉnh Xboss | có |
| action_view_material_lines | ẩn khi không Dòng đăng ký văn phòng phẩm | - | Tùy chỉnh Xboss | có |
| action_view_transfers | ẩn khi Số lượng phiếu chuyển là 0 | - | Tùy chỉnh Xboss | có |

#### Import Material Items
- Kích hoạt: nút Import Material Items trên Đăng ký văn phòng phẩm
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái không thuộc [Mới, Đã gửi]
- Các bước xử lý:
  1. Hệ thống mở cửa sổ đăng ký nhập hàng hóa từ tệp CSV
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Create Transfer trên Đăng ký văn phòng phẩm
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái khác Đang Tiến Hành
- Các bước xử lý:
  1. Hệ thống kiểm tra tính hợp lệ của các dòng vật tư
  2. Hệ thống tạo mới bản ghi chuyển đổi với các dòng vật tư, công ty và địa điểm đến từ Đăng ký văn phòng phẩm
  3. Hệ thống tạo các dòng bút toán cho bản ghi chuyển đổi
- Dữ liệu tự lấy: Các dòng vật tư, Công ty, Địa điểm đến lấy từ Đăng ký văn phòng phẩm
- Kết quả: sinh chứng từ ở trạng thái mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Xem phiếu chuyển trên Đăng ký văn phòng phẩm
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Số lượng phiếu chuyển là 0
- Các bước xử lý:
  1. Hệ thống hiển thị danh sách các phiếu chuyển có mã yêu cầu tương ứng với Đăng ký văn phòng phẩm hiện tại
- Dữ liệu tự lấy: không có
- Kết quả: không có
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Xem dòng đăng ký văn phòng phẩm trên Đăng ký văn phòng phẩm
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống mở cửa sổ hiển thị danh sách các dòng đăng ký văn phòng phẩm có cùng ID với dòng hiện tại.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Tạo mới
- Kích hoạt: tự động khi tạo mới
- Ai được chạy: không có
- Điều kiện trước: không có
- Các bước xử lý:
  1. Hệ thống kiểm tra nếu trường Mã không có trong dữ liệu hoặc có giá trị là "/" thì lấy số tiếp theo từ dãy số Đăng ký văn phòng phẩm
  2. Hệ thống tạo mới bản ghi Đăng ký văn phòng phẩm
  3. Hệ thống kiểm tra các bản ghi mới có ID phê duyệt ở trạng thái Đã duyệt
  4. Hệ thống cập nhật trạng thái của các bản ghi đó thành Đã duyệt
- Dữ liệu tự lấy: Mã lấy từ dãy số Đăng ký văn phòng phẩm
- Kết quả: Mã được gán giá trị; sinh Đăng ký văn phòng phẩm ở trạng thái Mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

không có

## Wizard

Mức tin cậy: [UI]

### Thực hiện Chuyển Kho cho các Dòng ĐKVPP
Mở từ nút Create Transfer.
Người dùng cần chọn bản ghi trước khi thực hiện.
Các trường nhập và mặc định:
* Loại hoạt động: Luôn bắt buộc trên màn hình.
* Công ty: Không bắt buộc.
* Vị trí đích: Không bắt buộc.
* Dòng: Không bắt buộc.
* create_moves_for_material_lines: Không bắt buộc.

Kết quả: Hệ thống tạo một phiếu chuyển kho nội bộ để di chuyển các dòng vật tư được chọn từ vị trí kho hiện có đến vị trí đích của dự án liên quan đến Đăng ký văn phòng phẩm.

### Nhập văn phòng phẩm tệp CSV
Mở từ nút Import.
Người dùng cần chọn bản ghi trước khi thực hiện.
Các trường nhập và mặc định:
* Đăng ký văn phòng phẩm: Không bắt buộc.
* Tập tin CSV: Luôn bắt buộc.
* Số lượng Dòng Tập Tin: Không bắt buộc.
* Số lượng dòng đã nhập: Không bắt buộc.
* Số lượng dòng đã cập nhật: Không bắt buộc.
* Số lượng sản phẩm không tìm thấy: Không bắt buộc.

Kết quả: Hệ thống thực hiện đọc và xử lý dữ liệu từ tệp CSV đã tải lên để cập nhật hoặc tạo mới các dòng sản phẩm trong Đăng ký văn phòng phẩm. Các trường Số lượng Dòng Tập Tin, Số lượng dòng đã cập nhật, Số lượng dòng đã nhập và Số lượng sản phẩm không tìm thấy sẽ được cập nhật sau khi thực hiện.

Mở từ nút Download Template.
Người dùng cần chọn bản ghi trước khi thực hiện.
Các trường nhập và mặc định:
* Đăng ký văn phòng phẩm: Không bắt buộc.
* Tập tin CSV: Luôn bắt buộc.
* Số lượng Dòng Tập Tin: Không bắt buộc.
* Số lượng dòng đã nhập: Không bắt buộc.
* Số lượng dòng đã cập nhật: Không bắt buộc.
* Số lượng sản phẩm không tìm thấy: Không bắt buộc.

Kết quả: Hệ thống cung cấp đường dẫn để tải xuống mẫu tệp CSV chuẩn.

> **Lưu ý:** Hệ thống yêu cầu tệp CSV tải lên phải có đầy đủ các cột: Product Code, Description, Quantity, Product UOM. Nếu thiếu bất kỳ cột nào hoặc mã sản phẩm bị trống, hệ thống sẽ báo lỗi.

Hệ thống không cho phép hủy các thao tác này sau khi đã thực hiện thành công.
Giới hạn số bản ghi khi xử lý hàng loạt chưa xác định [?].

## Quy tắc chặn

Không có quy tắc chặn riêng được khai báo bằng ràng buộc hay thông báo lỗi trong code.

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Tên | Mọi trạng thái | Không sửa tay |
| Vị trí nguồn | Mọi trạng thái | Khóa khi Có thể thay đổi các vị trí là sai |
| Dòng đăng ký văn phòng phẩm | Mới, Đã gửi | Cho phép chỉnh sửa |
| Dòng đăng ký văn phòng phẩm | Đã duyệt, Đang Tiến Hành, Hoàn thành | Khóa chỉnh sửa |
| Đề nghị phê duyệt | Mọi trạng thái | Không sửa tay |

Chi tiết điều kiện:
*   Dòng đăng ký văn phòng phẩm: Người dùng chỉ có thể chỉnh sửa khi trạng thái của chứng từ là Mới hoặc Đã gửi.
*   Xóa chứng từ: Chưa xác định [?].

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Mức tin cậy: [Code]

### Liên kết phân hệ khác

Khi thực hiện Đăng ký văn phòng phẩm, hệ thống hỗ trợ các hành động sau:

Thực hiện Chuyển Kho cho các Dòng ĐKVPP
Hệ thống tạo một cửa sổ mới để thực hiện việc chuyển kho dựa trên các dòng trong Đăng ký văn phòng phẩm.
- Chứng từ phát sinh: Cửa sổ tạo chuyển kho cho các dòng ĐKVPP.
- Điều kiện: Hệ thống thực hiện kiểm tra tính hợp lệ của các dòng trước khi tạo.
- Hành động: Hệ thống tạo mới bản ghi trong danh sách chuyển kho với thông tin từ Đăng ký văn phòng phẩm bao gồm:
    - Danh sách dòng.
    - Công ty.
    - Kho đến.
- Trạng thái: Cửa sổ hiện lên với mục tiêu là tạo mới.

Nhập văn phòng phẩm tệp CSV
Hệ thống cho phép nhập dữ liệu văn phòng phẩm từ tệp CSV.
- Chứng từ phát sinh: Cửa sổ nhập văn phòng phẩm tệp CSV.
- Hành động: Hệ thống tạo mới bản ghi nhập liệu với thông tin từ Đăng ký văn phòng phẩm.
- Trạng thái: Cửa sổ hiện lên với mục tiêu là tạo mới.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| user | có | có | có | - |
| Procurement Officer | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Nhân viên được quyền xem và tạo yêu cầu cấp phát vật tư. Nhóm Cán bộ cấp phát vật tư có quyền đầy đủ bao gồm xem, tạo, chỉnh sửa và xóa.

Quy tắc lọc bản ghi áp dụng cho mọi người, chỉ cho phép xem dữ liệu thuộc công ty đang chọn. Vì mẫu dữ liệu có trường công ty và có quy tắc lọc theo công ty, dữ liệu được bảo vệ chặt chẽ giữa các đơn vị. Các quyền truy cập được gộp theo nhóm kế thừa, trong đó quyền của nhóm Cán bộ cấp phát vật tư bao gồm cả quyền của nhóm Nhân viên.

Hệ thống ẩn các trường, nút và menu dựa trên nhóm người dùng. Các chức năng chạy quyền hệ thống cho phép thực hiện hành động vượt phân quyền khi cần thiết. Vai trò cụ thể của từng nhóm người dùng chưa xác định [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Dòng đăng ký văn phòng phẩm | Danh sách dòng con của chứng từ | Dòng đăng ký văn phòng phẩm |

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/mua_hang/material_requisition.md](../../_tech/mua_hang/material_requisition.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
