---
title: project.role
linh_vuc: Dự án & Thi công
loai: chung_tu
model: project.role
do_tin_cay: Code+View
cap_nhat: 2026-11-26
---
# project.role

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-26 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): -
- [Ai thao tác](#phân-quyền): -
- [Quy trình](#quy-trình): -
- [Trường và công thức chính](#công-thức-tính): -
- [Nút chính](#nút-bấm-và-chức-năng): -
- [Chặn chính](#quy-tắc-chặn): -
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): -

## Hỏi đáp nhanh

#### project.role: Vai trò dự án: Tại sao hệ thống báo lỗi khi kích hoạt vai trò?
Cách hỏi khác: Lỗi kích hoạt vai trò; Tại sao không kích hoạt được?
Hệ thống báo lỗi "Please activate first parent role %s" khi vai trò cha chưa được kích hoạt. Xem mục Quy tắc chặn.

#### project.role: Vai trò dự án: Hệ thống có cho phép xóa vai trò dự án không?
Cách hỏi khác: Có xóa được vai trò không?; Xóa vai trò như thế nào?
Chưa đủ dữ liệu trong tài liệu [?].
Xem mục Các trường.

#### project.role: Vai trò dự án: Khi tạo mới vai trò, trường nào là bắt buộc?
Cách hỏi khác: Trường nào cần nhập bắt buộc?; Tạo mới cần điền gì?
Trường Tên là trường bắt buộc phải nhập khi tạo mới hoặc chỉnh sửa bản ghi. Xem mục Cấu hình trước khi dùng.

#### project.role: Vai trò dự án: Hệ thống tự động điền thông tin gì khi tạo mới vai trò?
Cách hỏi khác: Các trường tự động điền; Tạo mới tự điền gì?
Hệ thống mặc định trường Active là True và trường Company được tính toán lúc tạo mới. Xem mục Giá trị tự động điền.

#### project.role: Vai trò dự án: Người dùng nội bộ có quyền gì đối với vai trò dự án?
Cách hỏi khác: Nhóm người dùng nội bộ được làm gì?; Quyền của người dùng nội bộ?
Nhóm Người dùng nội bộ chỉ có quyền Đọc. Xem mục Phân quyền.

#### project.role: project.manager: Hệ thống phân quyền cho vai trò dự án như thế nào?
Cách hỏi khác: quy tắc phân quyền vai trò dự án; phân quyền vai trò dự án?
Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Dữ liệu được phân tách theo đơn vị tổ chức dựa trên trường Công ty. Người dùng cần thỏa mãn đồng thời các quy tắc toàn cục và ít nhất một quy tắc nhóm. Xem mục Phân quyền.

#### project.role: project.manager: Trường Active có tự động điền không?
Cách hỏi khác: trường Active mặc định là gì?; khi tạo mới trường Active có giá trị gì?
Trường Active mặc định là True khi tạo mới. Xem mục Giá trị tự động điền.

#### project.role: project.manager: Trường Company được lấy từ đâu khi tạo mới?
Cách hỏi khác: trường Company tự động điền từ đâu?; khi tạo mới Company lấy từ đâu?
Trường Company mặc định tính lúc tạo mới. Xem mục Giá trị tự động điền.

#### project.role: project.manager: Làm thế nào để tạo mới vai trò dự án?
Cách hỏi khác: các bước tạo mới vai trò dự án; cách tạo vai trò dự án?
Chọn chức năng tạo mới trong menu, nhập thông tin vào trường Tên và nhấn nút Lưu. Xem mục Tạo mới.

#### project.role: project.manager: Hệ thống báo lỗi gì khi tên vai trò bị trùng?
Cách hỏi khác: lỗi trùng tên vai trò; báo lỗi gì khi trùng tên?
Hệ thống báo lỗi "Role %s conflicts with another role due to same name." khi lưu thay đổi Name. Xem mục Quy tắc chặn.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập vào menu Project ‣ Configuration ‣ Project Roles để thiết lập các quyền hạn và vai trò trong dự án.

Người dùng cần khai báo các danh mục sau:
- Vai trò cha (Parent Role)
- Công ty (Company)

Trường Tên (Name) là trường bắt buộc phải nhập khi tạo mới hoặc chỉnh sửa bản ghi.

Không có thông tin về tham số cần bật hoặc cách cấp số chứng từ.

## Quy trình

Chứng từ không có trường trạng thái.

Các bước chính của chức năng:
- Chưa xác định [?]

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
1. Chọn chức năng tạo mới trong menu.
2. Nhập thông tin vào trường Tên.
3. Nhấn nút Lưu.

Kết quả: Hệ thống tạo mới bản ghi với thông tin đã nhập.

## Kịch bản minh họa

Chưa xác định [?]

## Các trường

Chưa tìm thấy bản dịch tiếng Việt của module; hai cột nhãn dùng chuỗi gốc trong mã nguồn.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (8 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Active | Active | Kích hoạt hoặc vô hiệu hóa bản ghi. | Tùy chỉnh Xboss |
| Parent Path | Parent Path | Đường dẫn phân cấp của vai trò. | Tùy chỉnh Xboss |
| Parent Role | Parent Role | Vai trò cấp trên. | Tùy chỉnh Xboss |
| Child Roles | Child Roles | Danh sách các vai trò con. | Tùy chỉnh Xboss |
| Complete Name | Complete Name | Tên đầy đủ của vai trò. | Tùy chỉnh Xboss |
| Name | Name | Tên vai trò. | Tùy chỉnh Xboss |
| Description | Description | Mô tả chi tiết về vai trò. | Tùy chỉnh Xboss |
| Company | Company | Công ty quản lý vai trò. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Active | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Parent Path | Người dùng nhập | - | - | Luôn sửa được |
| Parent Role | Người dùng nhập | - | - | Luôn sửa được |
| Child Roles | Người dùng nhập | - | - | Luôn sửa được |
| Complete Name | Tự tính | tự tính từ Name (có lưu) | - | Luôn sửa được |
| Name | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Description | Người dùng nhập | - | - | Luôn sửa được |
| Company | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Active: mặc định True
- Company: mặc định tính lúc tạo mới [Code]

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Complete Name

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|



## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Name | "Role "%s" conflicts with another role due to same name." | [?] |
| Lưu thay đổi Active | "Please activate first parent role %s" | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "Role with such name already exists in the company!" | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "Shared role with such name already exists!" | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Cho phép sửa | Cho phép xóa |
| :--- | :--- | :--- | :--- |
| Tất cả các trường | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |

Thêm và xóa chứng từ
Hệ thống chưa xác định [?] điều kiện để thêm hoặc xóa chứng từ.

Xóa chứng từ
Hệ thống chưa xác định [?] trạng thái cho phép xóa chứng từ.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Không có phát sinh sang phân hệ khác trong dữ kiện.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| user | có | - | - | - |
| User | có | - | - | - |
| Settings | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Người dùng hệ thống có quyền Đọc, Ghi, Tạo và Xóa trên dữ liệu Vai trò dự án. Nhóm Người dùng dự án và Người dùng nội bộ chỉ có quyền Đọc.

Quy tắc lọc bản ghi áp dụng cho mọi người, cho phép xem dữ liệu của công ty hiện tại hoặc các công ty con của công ty hiện tại. Vì mẫu dữ liệu có trường Công ty và có quy tắc lọc theo công ty, dữ liệu được phân tách theo đơn vị tổ chức. Các quyền truy cập được gộp theo nhóm: người dùng cần thỏa mãn đồng thời các quy tắc toàn cục và ít nhất một quy tắc nhóm.

Các trường, nút và menu được ẩn hoặc hiển thị dựa trên nhóm người dùng. Hệ thống hỗ trợ chức năng vượt phân quyền cho các tác vụ quản trị. Vai trò cụ thể của từng nhóm người dùng chưa xác định [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Child Roles | Danh sách dòng con của chứng từ | - |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-DA-019 | Trường Đường dẫn cấp trên không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/project_role.md#trường) | Giữ nguyên. |
| HT-DA-020 | Trường Vai trò con không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/project_role.md#trường) | Giữ nguyên. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/du_an_thi_cong/project_role.md](../../_tech/du_an_thi_cong/project_role.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
