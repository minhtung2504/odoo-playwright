---
title: Cấp độ kỹ năng cho một nhân viên
linh_vuc: Nhân sự & Lương
loai: chung_tu
model: hr.employee.skill
do_tin_cay: Code+View
cap_nhat: 2026-11-26
---
# Cấp độ kỹ năng cho một nhân viên

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-26 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Cấp độ kỹ năng cho nhân viên
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Tạo mới và lưu thông tin cấp độ kỹ năng cho nhân viên
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): Hệ thống báo lỗi khi kỹ năng không khớp loại hoặc cấp độ không hợp lệ
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): Hường hệ thống ghi lại lịch sử khi thực hiện các thao tác trên chứng từ

## Hỏi đáp nhanh

#### Cấp độ kỹ năng cho một nhân viên: Tại sao không thể lưu khi có hai cấp độ cho cùng một kỹ năng?
Cách hỏi khác: Lỗi trùng cấp độ; Tại sao không lưu được?
Hệ thống báo lỗi "Two levels for the same skill is not allowed". Xem mục Quy tắc chặn.

#### Cấp độ kỹ năng cho một nhân viên: Hệ thống có tự động điền loại kỹ năng khi tạo mới không?
Cách hỏi khác: Loại kỹ năng mặc định; Tự động điền loại kỹ năng?
Hệ thống mặc định tính loại kỹ năng lúc tạo mới. Xem mục Giá trị tự động điền.

#### Cấp độ kỹ năng cho một nhân viên: Có thể xóa thông tin khi nào?
Cách hỏi khác: Cách xóa thông tin; Khi nào được xóa?
Người dùng có thể xóa thông tin khi hệ thống không khóa trạng thái. Hệ thống khóa khi không có Kỹ năng. Xem mục Sửa và xóa theo trạng thái.

#### Cấp độ kỹ năng cho một nhân viên: Hệ thống có lưu lại lịch sử khi thay đổi thông tin không?
Cách hỏi khác: Xem lịch sử thay đổi; Có lưu lịch sử không?
Hệ thống ghi lại lịch sử khi thực hiện các thao tác trên chứng từ và tạo bản ghi vào Lịch sử kỹ năng khi phát sinh thay đổi. Xem mục Liên kết phân hệ khác.

#### Cấp độ kỹ năng cho một nhân viên: trường Loại kỹ năng được lấy từ đâu?
Cách hỏi khác: loại kỹ năng tự động điền thế nào?; hệ thống tự điền loại kỹ năng không?
Trường Loại kỹ năng mặc định tính lúc tạo mới. Xem mục Giá trị tự động điền.

#### Cấp độ kỹ năng cho một nhân viên: có thể xóa chứng từ này không?
Cách hỏi khác: xóa dữ liệu kỹ năng; xóa bản ghi kỹ năng?
Người dùng có thể xóa chứng từ khi hệ thống không khóa trạng thái. Việc xóa chỉ thực hiện được khi không có Kỹ năng. Xem mục Sửa và xóa theo trạng thái.

#### Cấp độ kỹ năng cho một nhân viên: hệ thống có ghi lại lịch sử thay đổi không?
Cách hỏi khác: lịch sử thay đổi kỹ năng; xem lịch sử cập nhật?
Hệ thống ghi lại lịch sử khi thực hiện các thao tác trên chứng từ Cấp độ kỹ năng cho một nhân viên. Khi phát sinh thay đổi, hệ thống tạo bản ghi vào Lịch sử kỹ năng. Xem mục Liên kết phân hệ khác.

#### Cấp độ kỹ năng cho một nhân viên: hệ thống có báo lỗi gì khi lưu?
Cách hỏi khác: lỗi khi lưu kỹ năng; thông báo lỗi khi lưu?
Hệ thống báo lỗi nếu tên kỹ năng và loại kỹ năng không khớp hoặc Cấp độ kỹ năng không hợp lệ với loại kỹ năng. Hệ thống cũng báo lỗi nếu tồn tại hai cấp độ cho cùng một kỹ năng. Xem mục Quy tắc chặn.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Không có.

Các danh mục cần khai báo trước:
*   Nhân viên
*   Kỹ năng
*   Cấp độ kỹ năng
*   Loại kỹ năng
*   Công ty

Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ không có trường trạng thái.

Các bước chính của chức năng:
1. Tạo mới cấp độ kỹ năng cho nhân viên.
2. Lưu thông tin cấp độ kỹ năng.

## Hướng dẫn thao tác

1. Chọn Nhân viên từ danh sách.
2. Nhập thông tin vào các trường: Kỹ năng, Cấp độ kỹ năng, Loại kỹ năng.
3. Lưu thông tin.

Kết quả: Hệ thống ghi nhận dữ liệu kỹ năng cho nhân viên.

> **Lưu ý:** Các trường **Kỹ năng**, **Cấp độ kỹ năng**, **Loại kỹ năng** là các trường bắt buộc.

## Kịch bản minh họa

Nhân viên thực hiện các bước sau để thiết lập cấp độ kỹ năng:

1. Chọn menu Cấp độ kỹ năng cho một nhân viên.
2. Nhấn Tạo để khởi tạo chứng từ mới.
3. Nhập thông tin cấp độ kỹ năng cho nhân viên.
4. Nhấn Lưu để hoàn tất.

Hệ thống ghi lại lịch sử khi thực hiện các thao tác trên chứng từ Cấp độ kỹ năng cho một nhân viên. Khi phát sinh thay đổi, hệ thống tạo bản ghi vào Lịch sử kỹ năng.

Chưa xác định [?] các bút toán hoặc phiếu kho phát sinh từ chứng từ này.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (14 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Nhân viên | Employee Id | Chọn nhân viên sở hữu kỹ năng. | Chuẩn Odoo |
| Kỹ năng | Skill Id | Chọn kỹ năng cụ thể. | Chuẩn Odoo |
| Cấp độ kỹ năng | Skill Level Id | Chọn cấp độ kỹ năng đạt được. | Chuẩn Odoo |
| Loại kỹ năng | Skill Type Id | Chọn loại kỹ năng. | Chuẩn Odoo |
| Tiến độ | Level Progress | Theo dõi tiến độ đạt được. | Chuẩn Odoo |
| Mô tả Kỹ năng | Skill Description | Mô tả chi tiết về kỹ năng. | Tùy chỉnh Xboss |
| Công ty | Company | Chọn công ty quản lý. | Tùy chỉnh Xboss |
| Nhóm | Skill Type Group | Phân loại nhóm kỹ năng. | Tùy chỉnh Xboss |
| Nghe | Listen | Mô tả khả năng nghe. | Tùy chỉnh Xboss |
| Nói | Speak | - | Tùy chỉnh Xboss |
| Đọc | Read | - | Tùy chỉnh Xboss |
| Viết | Write | - | Tùy chỉnh Xboss |
| Bằng cấp | Degree | - | Tùy chỉnh Xboss |
| Ghi chú | Notes | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Nhân viên | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Kỹ năng | Tự tính | tự tính từ Loại kỹ năng (có lưu) | Luôn bắt buộc | Luôn sửa được |
| Cấp độ kỹ năng | Tự tính | tự tính từ Kỹ năng (có lưu) | Luôn bắt buộc | Khóa khi không Kỹ năng |
| Loại kỹ năng | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Luôn sửa được |
| Tiến độ | Tự lấy | lấy từ Cấp độ kỹ năng | - | Luôn sửa được |
| Mô tả Kỹ năng | Tự tính | tự tính từ Loại kỹ năng, Kỹ năng, Cấp độ kỹ năng | - | Luôn sửa được |
| Công ty | Tự lấy | lấy từ Nhân viên | - | Luôn sửa được |
| Nhóm | Tự lấy | lấy từ Loại kỹ năng | - | Luôn sửa được |
| Nghe | Người dùng nhập | - | - | Luôn sửa được |
| Nói | Người dùng nhập | - | - | Luôn sửa được |
| Đọc | Người dùng nhập | - | - | Luôn sửa được |
| Viết | Người dùng nhập | - | - | Luôn sửa được |
| Bằng cấp | Người dùng nhập | - | - | Luôn sửa được |
| Ghi chú | Người dùng nhập | - | - | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Loại kỹ năng: mặc định tính lúc tạo mới [Code]

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Kỹ năng, Cấp độ kỹ năng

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
| Lưu thay đổi Kỹ năng, Loại kỹ năng | "The skill %(name)s and skill type %(type)s doesn't match" | [?] |
| Lưu thay đổi Loại kỹ năng, Cấp độ kỹ năng | "The skill level %(level)s is not valid for skill type: %(type)s" | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "Two levels for the same skill is not allowed" | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Cấp độ kỹ năng | Khóa khi không Kỹ năng | Không thể chỉnh sửa |

Cấp độ kỹ năng
Người dùng có thể thêm hoặc xóa thông tin khi hệ thống cho phép. Việc xóa chứng từ chỉ thực hiện được khi hệ thống không khóa trạng thái.

> **Lưu ý:** Hệ thống kiểm tra sự phù hợp giữa tên kỹ năng và loại kỹ năng.

> **Lưu ý:** Hệ thống kiểm tra tính hợp lệ của Cấp độ kỹ năng đối với loại kỹ năng.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Mức tin cậy: [?]

### Liên kết phân hệ khác

Hệ thống ghi lại lịch sử khi thực hiện các thao tác trên chứng từ Cấp độ kỹ năng cho một nhân viên.

Khi phát sinh thay đổi, hệ thống tạo bản ghi vào Lịch sử kỹ năng.

Chưa xác định [?] các bút toán hoặc phiếu kho phát sinh từ chứng từ này.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Officer: Manage all employees | có | có | có | có |
| user | có | có | có | có |

Mức tin cậy: [UI]

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Nhân sự và nhóm Người dùng cơ bản đều có quyền Đọc, Ghi, Tạo và Xóa trên dữ liệu Kỹ năng nhân viên.

Quy tắc lọc bản ghi áp dụng cho mọi người trong hệ thống. Đối với nhóm Người dùng cơ bản, quy tắc cho phép xem toàn bộ dữ liệu nhưng chỉ cho phép tạo, ghi, xóa đối với bản ghi thuộc sở hữu cá nhân. Đối với nhóm Nhân sự, quy tắc cho phép xem toàn bộ dữ liệu.

Hệ thống áp dụng quy tắc đa công ty cho dữ liệu Kỹ năng nhân viên. Bản ghi hiển thị dựa trên danh sách công ty mà người dùng đang chọn.

Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Hệ thống hỗ trợ các chức năng chạy vượt phân quyền cho các tác vụ quản trị.

Vai trò Nhân sự có quyền quản trị kỹ năng nhân viên [?].
Vai trò Người dùng cơ bản có quyền quản trị kỹ năng nhân viên [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-022 | Trường Công ty không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_employee_skill.md#trường) | Giữ nguyên vì trường này là trường liên quan và không cần hiển thị trên giao diện. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/hr_employee_skill.md](../../_tech/nhan_su_luong/hr_employee_skill.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
