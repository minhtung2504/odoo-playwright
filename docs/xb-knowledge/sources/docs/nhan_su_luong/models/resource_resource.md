---
title: Nhân viên
linh_vuc: Nhân sự & Lương
loai: chung_tu
model: resource.resource
do_tin_cay: Code+View
cap_nhat: 2026-11-26
---
# Nhân viên

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-26 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chức năng quản lý nhân viên trong hệ thống Planning.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Nhân viên không có trường trạng thái. Các bước chính gồm tạo mới và cập nhật thông tin nhân viên.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Nút tạo mới tự động lấy lịch làm việc từ công ty và múi giờ từ người dùng hoặc lịch làm việc.
- [Chặn chính](#quy-tắc-chặn): Hệ thống báo lỗi khi lưu nếu hệ số hiệu suất không dương.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Nhân viên: Nếu thay đổi Công ty trên màn hình thì điều gì xảy ra?
Cách hỏi khác: Đổi công ty thì hệ thống làm gì; thay đổi công ty tự động điền gì
Hệ thống tự động điền lại trường Thời gian làm việc khi thay đổi Công ty.
Xem mục Giá trị tự động điền.

#### Nhân viên: Nếu thay đổi Người dùng thì hệ thống cập nhật gì?
Cách hỏi khác: Đổi người dùng hệ thống làm gì; thay đổi người dùng tự động điền gì
Hệ thống tự động điền lại trường Múi giờ khi thay đổi Người dùng.
Xem mục Giá trị tự động điền.

#### Nhân viên: Nút Tạo mới nhân viên từ lập kế hoạch hoạt động như thế nào?
Cách hỏi khác: Tạo mới từ lập kế hoạch làm gì; nút tạo mới từ lập kế hoạch
Hệ thống lọc các bản ghi có loại tài nguyên là người dùng và tạo mới bản ghi Nhân viên tương ứng cho mỗi tài nguyên tìm thấy. Hệ thống lấy lịch làm việc từ công ty và múi giờ từ người dùng hoặc lịch làm việc nếu không có lựa chọn.
Xem mục Nút bấm và chức năng.

#### Nhân viên: Có thể xóa bản ghi Nhân viên không?
Cách hỏi khác: Cho phép xóa nhân viên không; xóa bản ghi nhân viên
Chưa xác định [?].
Xem mục Sửa và xóa theo trạng thái.

#### Nhân viên: Hệ thống lấy dữ liệu từ đâu để điền cho các trường khi tạo mới?
Cách hỏi khác: Các trường tự động điền lấy từ đâu?; Thông tin mặc định của Nhân viên lấy từ đâu?
Công ty và Thời gian làm việc mặc định tính lúc tạo mới. Múi giờ mặc định tính lúc tạo mới. Hệ thống lấy lịch làm việc từ công ty nếu không có lịch làm việc được chọn. Hệ thống lấy múi giờ từ người dùng hoặc từ lịch làm việc nếu không có múi giờ được chọn.
Xem mục Nút bấm và chức năng.

#### Nhân viên: Khi thay đổi Công ty trên form, hệ thống sẽ cập nhật gì?
Cách hỏi khác: Đổi Công ty thì hệ thống điền gì?; Thay đổi Công ty có tự động điền gì không?
Hệ thống tự động điền Thời gian làm việc khi đổi Công ty.
Xem mục Giá trị tự động điền.

#### Nhân viên: Khi thay đổi Người dùng trên form, hệ thống sẽ cập nhật gì?
Cách hỏi khác: Đổi Người dùng thì hệ thống điền gì?; Thay đổi Người dùng có tự động điền gì không?
Hệ thống tự động điền Múi giờ khi đổi Người dùng.
Xem mục Giá trị tự động điền.

#### Nhân viên: Ai có quyền xem, tạo, chỉnh sửa và xóa bản ghi Nhân viên?
Cách hỏi khác: Ai được phép quản lý Nhân viên?; Quyền hạn của nhóm Quản trị nhân sự là gì?
Nhóm Quản trị nhân sự có quyền xem, tạo, chỉnh sửa và xóa bản ghi.
Xem mục Phân quyền.

#### Nhân viên: Hệ thống có phát sinh bút toán hay phiếu kho nào khi tạo mới Nhân viên không?
Cách hỏi khác: Tạo Nhân viên có sang kế toán hay kho không?; Có bút toán nào khi tạo Nhân viên không?
Chưa xác định [?].
Xem mục Liên kết phân hệ khác.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập đường dẫn: Planning ‣ Configuration ‣ Materials.

Danh mục cần khai báo trước:
- Công ty
- Người dùng
- Thời gian làm việc
- Vai trò mặc định

Các trường bắt buộc khai báo:
- Tên
- Loại
- Hệ số Hiệu suất
- Múi giờ

Cách cấp số chứng từ: không có.

## Quy trình

Nhân viên không có trường trạng thái.

Các bước chính của chức năng:
- Tạo mới nhân viên.
- Lưu và cập nhật thông tin nhân viên.

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới
1. Truy cập menu Materials để chọn chức năng tạo mới Nhân viên.
2. Nhập các thông tin bắt buộc sau:
   - Tên
   - Loại
   - Hệ số Hiệu suất
   - Múi giờ
3. Nhấn nút lưu để hoàn tất tạo mới.
Kết quả: Hệ thống tạo mới bản ghi Nhân viên với các thông tin đã nhập.

## Kịch bản minh họa

Mức tin cậy: [?]

### Tạo mới nhân viên từ lập kế hoạch

Nhân viên thực hiện tạo lập kế hoạch để hệ thống tự động tạo mới bản ghi Nhân viên cho các tài nguyên thuộc loại người dùng.

Các bước thực hiện:
1. Nhân viên chọn các tài nguyên có loại tài nguyên là người dùng.
2. Hệ thống lọc các bản ghi có loại tài nguyên là người dùng.
3. Hệ thống tạo mới bản ghi Nhân viên tương ứng cho mỗi tài nguyên tìm thấy.

Số liệu minh họa:
- Tài nguyên: Nhân viên A, Nhân viên B.
- Kết quả: Hệ thống tạo mới 2 bản ghi Nhân viên tương ứng.

Thông tin hệ thống:
- Lịch làm việc: Hệ thống tự lấy từ công ty nếu không có lịch làm việc được chọn.
- Múi giờ: Hệ thống tự lấy từ người dùng hoặc từ lịch làm việc nếu không có múi giờ được chọn.
- Trạng thái: Bản ghi Nhân viên được tạo ở trạng thái chưa xác định [?].
- Chứng từ và bút toán: Chưa xác định [?] các chứng từ, bút toán hoặc phiếu kho cụ thể phát sinh từ hành động này. Bút toán Nợ/Có được ghi nhận theo trường cấu hình.

> **Lưu ý:** Hành động này không thể hoàn tác.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (12 trường); 1 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tên | Name | Tên tài nguyên | Chuẩn Odoo |
| Đang hoạt động | Active | Ẩn bản ghi mà không xóa | Chuẩn Odoo |
| Công ty | Company | Công ty quản lý | Chuẩn Odoo |
| Loại | Type | Loại tài nguyên | Chuẩn Odoo |
| Người dùng | User | Người dùng quản lý quyền truy cập | Chuẩn Odoo |
| Hệ số Hiệu suất | Efficiency Factor | Hệ số tính toán thời gian làm việc dự kiến | Chuẩn Odoo |
| Thời gian làm việc | Working Time | Lịch làm việc | Chuẩn Odoo |
| Múi giờ | Timezone | Múi giờ | Chuẩn Odoo |
| Màu sắc | Color | Màu sắc hiển thị | Tùy chỉnh Xboss |
| Hình đại diện 128 | Avatar 128 | Hình đại diện | Tùy chỉnh Xboss |
| Qui tắc | Roles | Các quy tắc vai trò | Tùy chỉnh Xboss |
| Vai trò mặc định | Default Role | Vai trò mặc định khi lập kế hoạch | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tên | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Đang hoạt động | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Công ty | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Loại | Người dùng nhập | mặc định Con người; mặc định theo màn hình hoặc nút mở chứng từ | Luôn bắt buộc | Luôn sửa được |
| Người dùng | Người dùng nhập | - | Khi Loại là Con người | Luôn sửa được |
| Hệ số Hiệu suất | Người dùng nhập | mặc định 100 | Luôn bắt buộc | Luôn sửa được |
| Thời gian làm việc | Người dùng nhập | mặc định tính lúc tạo mới [Code]; tự điền lúc tạo mới; gán thêm khi lưu mới; mặc định theo màn hình hoặc nút mở chứng từ; điền khi đổi Công ty | - | Luôn sửa được |
| Múi giờ | Người dùng nhập | mặc định tính lúc tạo mới [Code]; gán thêm khi lưu mới; điền khi đổi Người dùng | Luôn bắt buộc | Luôn sửa được |
| Màu sắc | Người dùng nhập | mặc định _default_color | - | Luôn sửa được |
| Hình đại diện 128 | Tự tính | tự tính từ Nhân viên | - | Luôn sửa được |
| Qui tắc | Tự tính | tự tính từ Vai trò mặc định (có lưu) | - | Luôn sửa được |
| Vai trò mặc định | Tự tính | tự tính từ Qui tắc (có lưu) | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Loại:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Con người | Đối tượng là con người |
| Nguyên liệu/Máy móc | Đối tượng là vật tư/thiết bị |

## Giá trị tự động điền

Lúc tạo mới:
- Đang hoạt động: mặc định True
- Công ty: mặc định tính lúc tạo mới [Code]
- Loại: mặc định Con người; mặc định theo màn hình hoặc nút mở chứng từ
- Hệ số Hiệu suất: mặc định 100
- Thời gian làm việc: mặc định tính lúc tạo mới [Code]; tự điền lúc tạo mới; gán thêm khi lưu mới; mặc định theo màn hình hoặc nút mở chứng từ; điền khi đổi Công ty
- Múi giờ: mặc định tính lúc tạo mới [Code]; gán thêm khi lưu mới; điền khi đổi Người dùng
- Màu sắc: mặc định _default_color

Khi chọn hoặc đổi trường trên form:
- Khi đổi Công ty: hệ thống điền Thời gian làm việc
- Khi đổi Người dùng: hệ thống điền Múi giờ

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Thời gian làm việc (gán thêm khi lưu mới), Múi giờ (gán thêm khi lưu mới), Qui tắc, Vai trò mặc định

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|

#### Tạo mới
- Kích hoạt: tự động khi tạo mới
- Ai được chạy: không có
- Điều kiện trước: không có
- Các bước xử lý:
  1. Hệ thống lấy lịch làm việc từ công ty nếu không có lịch làm việc được chọn.
  2. Hệ thống lấy múi giờ từ người dùng hoặc từ lịch làm việc nếu không có múi giờ được chọn.
  3. Hệ thống tạo bản ghi Nhân viên.
  4. Nếu hành động được thực hiện từ lập kế hoạch, hệ thống lọc các bản ghi có loại tài nguyên là người dùng.
  5. Hệ thống tạo mới bản ghi Nhân viên tương ứng cho mỗi tài nguyên tìm thấy.
- Dữ liệu tự lấy: lịch làm việc lấy từ công ty; múi giờ lấy từ người dùng hoặc lịch làm việc
- Kết quả: sinh Nhân viên ở trạng thái chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu (ràng buộc cơ sở dữ liệu) | "Time efficiency must be strictly positive" | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Cho phép sửa | Cho phép xóa |
| :--- | :--- | :--- | :--- |
| Nhân viên | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |

Chi tiết điều kiện:
- Cho phép thêm: Chưa xác định [?]
- Cho phép xóa: Chưa xác định [?]

Trạng thái cho phép xóa chứng từ:
- Chưa xác định [?]

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Mức tin cậy: [?]

### Liên kết phân hệ khác

Hệ thống cho phép tạo mới bản ghi Nhân viên khi thực hiện các thao tác liên quan đến việc tạo hoặc ghi dữ liệu.

Chưa xác định [?] các chứng từ, bút toán hoặc phiếu kho cụ thể phát sinh sang các phân hệ kế toán, kho, dự án, lương từ hành động này.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Settings | có | - | - | - |
| user | có | - | - | - |
| hr user | có | có | có | có |
| Administrator | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn nhờ quy tắc lọc đa công ty áp dụng cho mọi người. Quyền truy cập được gộp từ quyền mẫu dữ liệu và quyền qua nhóm; các quy tắc toàn cục phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần một quy tắc thỏa mãn. Các trường, nút và menu sẽ bị ẩn dựa trên nhóm người dùng. Hệ thống hỗ trợ các chức năng chạy vượt phân quyền cho các hành động tạo, lấy khoảng thời gian làm việc hợp lệ và lưu trữ.

Nhóm Quản trị nhân sự có quyền xem, tạo, chỉnh sửa và xóa bản ghi. Nhóm Quản trị hệ thống có quyền xem bản ghi. [?]

> **Lưu ý:** Quy tắc lọc đa công ty áp dụng cho các bản ghi có trường Công ty.

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Nhân viên | Danh sách dòng con của chứng từ | Nhân viên |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-019 | Hệ thống kiểm tra điều kiện từ ngữ cảnh từ kế hoạch để quyết định hiển thị giao diện mẫu tài nguyên có nhân viên. | Việc sử dụng tham chiếu cứng có thể gây khó khăn cho việc nâng cấp hoặc thay đổi cấu hình khi các view khác bị thay đổi. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/resource_resource.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi được thiết kế chủ đích để thay đổi giao diện dựa trên ngữ cảnh từ kế hoạch. |
| HT-NS-020 | Hệ thống tự động tạo nhân viên khi tạo tài nguyên loại người dùng từ kế hoạch. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/resource_resource.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi tùy chỉnh có mục đích. |
| HT-NS-021 | Hệ thống sử dụng quyền hệ thống để tìm kiếm và quản lý các khung giờ làm việc của tài nguyên loại vật tư trong quá trình lưu trữ tài nguyên. | Việc sử dụng quyền hệ thống đảm bảo việc truy cập dữ liệu của các ứng viên hoặc ứng viên đã lưu trữ được thực hiện đầy đủ. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/resource_resource.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi cần thiết để xử lý dữ liệu liên quan đến tài nguyên. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/resource_resource.md](../../_tech/nhan_su_luong/resource_resource.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
