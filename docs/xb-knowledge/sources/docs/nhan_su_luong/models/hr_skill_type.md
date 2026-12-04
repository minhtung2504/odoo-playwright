---
title: Nhóm năng lực
linh_vuc: Nhân sự & Lương
loai: chung_tu
model: hr.skill.type
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Nhóm năng lực

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Danh mục loại kỹ năng
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Xem danh sách và chi tiết các mục năng lực
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Xem mô tả kỹ năng và xem kỹ năng đã lưu trữ
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): Đồng bộ mô tả hành vi khi có dữ liệu liên quan đến Nhóm năng lực

## Hỏi đáp nhanh

#### Nhóm năng lực: Bấm nút Xem kỹ năng đã lưu trữ trên Kỹ năng hệ thống hiển thị gì?
Cách hỏi khác: Xem kỹ năng đã lưu trữ nút này làm gì?; Xem kỹ năng đã lưu trữ hiển thị cái gì?
Hệ thống hiển thị danh sách kỹ năng đã lưu trữ bằng cách lọc danh sách kỹ năng có trạng thái không hoạt động và thuộc loại kỹ năng của bản ghi hiện tại. Xem mục Nút bấm và chức năng.

#### Nhóm năng lực: Khi tạo mới bản ghi hệ thống tự động thực hiện gì?
Cách hỏi khác: Tạo mới bản ghi có tự động gì không?; Hệ thống tự động làm gì khi tạo mới?
Hệ thống thực hiện tạo mới bản ghi và đồng bộ mô tả. Xem mục Nút bấm và chức năng.

#### Nhóm năng lực: Tại sao không thể thực hiện các quy tắc chặn?
Cách hỏi khác: Có quy tắc chặn nào không?; Tại sao không có quy tắc chặn?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### Nhóm năng lực: Làm thế nào để xem chi tiết các mục năng lực?
Cách hỏi khác: Xem chi tiết năng lực ở đâu?; Cách xem chi tiết các mục năng lực?
Truy cập menu Skills, chọn bản ghi cần xem và xem thông tin chi tiết tại các nút Xem các loại kỹ năng và Xem các mục mô tả. Xem mục Hướng dẫn thao tác.

#### Nhóm năng lực: Làm thế nào để tạo mới bản ghi?
Cách hỏi khác: Cách tạo mới bản ghi?; Làm sao để tạo mới?
Truy cập menu Skills, nhấn nút Tạo, nhập thông tin vào các trường Tên và Nhóm, sau đó nhấn nút Lưu. Xem mục Hướng dẫn thao tác.

#### Nhóm năng lực: Các trường nào được tự động điền khi tạo mới?
Cách hỏi khác: Trường nào tự động điền; Giá trị mặc định khi tạo mới
Khi tạo mới, hệ thống tự động điền trường Hiệu Lực là True và Nhóm là Khác.
Xem mục Giá trị tự động điền.

#### Nhóm năng lực: Ai có quyền tạo và sửa đổi dữ liệu kỹ năng?
Cách hỏi khác: Phân quyền kỹ năng; Ai được quyền sửa?
Nhóm Cán bộ kỹ năng và Nhân viên nhân sự có quyền đầy đủ bao gồm xem, tạo, sửa và xóa. Người dùng thuộc nhóm Nhân viên có quyền xem mẫu dữ liệu kỹ năng.
Xem mục Phân quyền.

#### Nhóm năng lực: Hệ thống có đồng bộ dữ liệu sang phân hệ khác không?
Cách hỏi khác: Đồng bộ sang kế toán; Liên kết phân hệ
Hệ thống thực hiện đồng bộ mô tả hành vi khi có dữ liệu liên quan đến Nhóm năng lực. Các thông tin về bút toán Nợ/Có, phiếu kho hoặc các tác động cụ thể sang phân hệ kế toán, kho, dự án, lương chưa được xác định [?].
Xem mục Liên kết phân hệ khác.

#### Nhóm năng lực: Nút Xem mô tả kỹ năng trên chứng từ hoạt động như thế nào?
Cách hỏi khác: Cách xem mô tả kỹ năng; Nút xem mô tả
Hệ thống mở cửa sổ hành động mô tả kỹ năng và thiết lập bộ lọc hiển thị các kỹ năng thuộc loại của bản ghi hiện tại. Hệ thống thiết lập giá trị mặc định cho loại kỹ năng là loại của bản ghi hiện tại.
Xem mục Nút bấm và chức năng.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập vào menu: Skills Framework ‣ Skills ‣ Skill Types.

Danh mục cần khai báo trước:
- Tên
- Nhóm

Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ này không có trường trạng thái.

### Các bước chính của chức năng

1. Xem danh sách các mục trong nhóm năng lực.
2. Xem chi tiết các mục năng lực.
3. Xem danh sách các mục mô tả năng lực.

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| - | - | - | - | - |

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới

1. Truy cập menu Skills.
2. Nhấn nút Tạo (chưa xác định [?]).
3. Nhập thông tin vào các trường:
   - Tên
   - Nhóm
4. Nhấn nút Lưu.

Kết quả: Hệ thống tạo mới bản ghi trong danh sách.

### Xem chi tiết

1. Truy cập menu Skills.
2. Chọn bản ghi cần xem.
3. Xem thông tin chi tiết tại các nút:
   - Xem các loại kỹ năng
   - Xem các mục mô tả

Kết quả: Hệ thống hiển thị thông tin chi tiết của bản ghi.

## Kịch bản minh họa

Người dùng thực hiện tạo mới bản ghi Nhóm năng lực. Hệ thống tự động thực hiện đồng bộ mô tả hành vi khi dữ liệu được tạo.

Các bước thực hiện:
1. Người dùng tạo mới bản ghi Nhóm năng lực.
2. Hệ thống thực hiện đồng bộ mô tả hành vi.

Trạng thái hệ thống:
- Trạng thái của Nhóm năng lực: Chưa xác định [?].
- Bút toán: Chưa xác định [?].

Chứng từ được sinh:
- Nhóm năng lực.

Số liệu minh họa:
- Các thông tin về bút toán Nợ/Có, phiếu kho hoặc các tác động cụ thể sang phân hệ kế toán, kho, dự án, lương chưa được xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (8 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tên | Name | Tên kỹ năng | Chuẩn bị ghi đè |
| Kỹ năng | Skills | Chọn các kỹ năng cần thiết. | Chuẩn Odoo |
| Cấp độ | Levels | Chọn các cấp độ kỹ năng. | Chuẩn Odoo |
| Bản ghi mô tả | Description Entries | Chọn các bản ghi mô tả. | Tùy chỉnh Xboss |
| SL Bản ghi mô tả | Description Entries Count | Số lượng bản ghi mô tả. | Tùy chỉnh Xboss |
| Hiệu Lực | Active | Kích hoạt hoặc vô hiệu hóa kỹ năng. | Tùy chỉnh Xboss |
| SL Kỹ Năng Đã Lưu Trữ | Archived Skill Count | Số lượng kỹ năng đã lưu trữ. | Tùy chỉnh Xboss |
| Nhóm | Group | Chọn nhóm kỹ năng. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tên | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Kỹ năng | Người dùng nhập | - | - | Luôn sửa được |
| Cấp độ | Người dùng nhập | - | - | Luôn sửa được |
| Bản ghi mô tả | Người dùng nhập | - | - | Luôn sửa được |
| SL Bản ghi mô tả | Tự tính | tự tính từ Bản ghi mô tả | - | Luôn sửa được |
| Hiệu Lực | Người dùng nhập | mặc định True | - | Luôn sửa được |
| SL Kỹ Năng Đã Lưu Trữ | Tự tính | tự tính từ Kỹ năng | - | Luôn sửa được |
| Nhóm | Người dùng nhập | mặc định Khác | Luôn bắt buộc | Luôn sửa được |

### Trường lựa chọn

Giá trị của Nhóm:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Vi tính | Nhóm kỹ năng kỹ thuật máy tính |
| Ngoại ngữ | Nhóm kỹ năng ngôn ngữ |
| Khác | Nhóm kỹ năng khác |
| Năng lực | Nhóm kỹ năng mềm |

## Giá trị tự động điền

Lúc tạo mới:
- Hiệu Lực: mặc định True
- Nhóm: mặc định Khác

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| action_view_archive_skills | luôn hiện | - | Tùy chỉnh Xboss | có |
| action_view_description_entries | luôn hiện | - | Tùy chỉnh Xboss | có |

- Kích hoạt: nút Xem mô tả kỹ năng trên chứng từ
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống mở cửa sổ hành động mô tả kỹ năng
  2. Hệ thống thiết lập bộ lọc hiển thị các kỹ năng thuộc loại của bản ghi hiện tại
  3. Hệ thống thiết lập giá trị mặc định cho loại kỹ năng là loại của bản ghi hiện tại
- Dữ liệu tự lấy: loại kỹ năng lấy từ bản ghi hiện tại
- Kết quả: mở giao diện mô tả kỹ năng; chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Xem kỹ năng đã lưu trữ trên Kỹ năng
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống lọc danh sách kỹ năng có trạng thái không hoạt động và thuộc loại kỹ năng của bản ghi hiện tại.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: hiển thị danh sách kỹ năng đã lưu trữ
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Tạo mới
- Kích hoạt: tự động khi tạo mới
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống thực hiện tạo mới bản ghi
  2. Hệ thống đồng bộ mô tả
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

Không có quy tắc chặn riêng được khai báo bằng ràng buộc hay thông báo lỗi trong code.

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Cho phép sửa | Cho phép xóa |
| :--- | :--- | :--- | :--- |
| - | - | - | - |

Thêm và xóa
Chưa xác định [?].

Xóa chứng từ
Chưa xác định [?].

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Mức tin cậy: [?]

### Liên kết phân hệ khác

Hệ thống thực hiện đồng bộ mô tả hành vi khi có dữ liệu liên quan đến Nhóm năng lực.

Đồng bộ mô tả hành vi
Khi tạo hoặc ghi dữ liệu cho Nhóm năng lực, hệ thống thực hiện đồng bộ mô tả hành vi.
*   Thời điểm: Khi tạo hoặc ghi dữ liệu.
*   Chứng từ: Nhóm năng lực.
*   Trạng thái: Chưa xác định [?].
*   Bút toán: Chưa xác định [?].

> **Lưu ý:** Các thông tin về bút toán Nợ/Có, phiếu kho hoặc các tác động cụ thể sang phân hệ kế toán, kho, dự án, lương chưa được xác định [?].

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Officer: Manage all employees | có | có | có | có |
| user | có | - | - | - |
| Officer Settings Skill Framework | có | có | có | có |

Mức tin cậy: [UI]

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Nhân viên có quyền xem mẫu dữ liệu kỹ năng. Nhóm Cán bộ kỹ năng và Nhân viên nhân sự có quyền đầy đủ bao gồm xem, tạo, sửa và xóa.

Quy tắc lọc bản ghi chưa được thiết lập nên chưa xác định [?] cách hệ thống lọc dữ liệu cho từng người dùng. Hệ thống không có trường công ty trên mẫu dữ liệu kỹ năng và không có quy tắc lọc theo công ty. Các trường, nút và menu không bị ẩn theo nhóm. Các chức năng chạy quyền hệ thống chưa được xác định [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Kỹ năng | Danh sách dòng con của chứng từ | Năng lực |
| Cấp độ | Danh sách dòng con của chứng từ | Cấp độ kỹ năng |
| Bản ghi mô tả | Danh sách dòng con của chứng từ | Hành vi |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-062 | Trường Mô tả chi tiết không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc nhập liệu trực tiếp cho trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_skill_type.md#trường) | Giữ nguyên vì trường này được sử dụng để tính toán và xử lý logic nội bộ. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/hr_skill_type.md](../../_tech/nhan_su_luong/hr_skill_type.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
