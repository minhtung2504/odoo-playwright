---
title: Loại của một dòng CV
linh_vuc: Nhân sự & Lương
loai: chung_tu
model: hr.resume.line.type
do_tin_cay: Code+View
cap_nhat: 2026-11-25
---
# Loại của một dòng CV

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-25 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Loại dòng hồ sơ là loại dòng trong CV trước khi sử dụng.
- [Ai thao tác](#phân-quyền): Người dùng cần khai báo các loại dòng trong CV trước khi sử dụng.
- [Quy trình](#quy-trình): Người dùng tạo mới loại dòng CV và lưu thông tin.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): Hệ thống báo lỗi khi lưu thay đổi nếu loại dòng hồ sơ đã tồn tại.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Loại của một dòng CV: Hệ thống có quy định về cách cấp số chứng từ không?
Cách hỏi khác: Số chứng từ được cấp như thế nào?
Hệ thống không có quy định về cách cấp số chứng từ. Xem mục Cấu hình trước khi dùng.

#### Loại của một dòng CV: Khi tạo mới, các trường Trình tự và Nhóm có giá trị mặc định không?
Cách hỏi khác: Giá trị mặc định của Trình tự và Nhóm là gì?
**Trình tự** mặc định là 10 và **Nhóm** mặc định là Khác. Xem mục Giá trị tự động điền.

#### Loại của một dòng CV: Tại sao không thể lưu thay đổi cho Model?
Cách hỏi khác: Lỗi khi lưu Model là gì?
Hệ thống báo lỗi "The resume line type for %s model already exists." khi người dùng lưu thay đổi **Model**. Xem mục Quy tắc chặn.

#### Loại của một dòng CV: Làm thế nào để chỉnh sửa hoặc xóa loại dòng CV?
Cách hỏi khác: Chỉnh sửa loại dòng CV ở trạng thái nào?
Chưa xác định [?].
Xem mục Các trường.

#### Loại của một dòng CV: Phân quyền: Ai có quyền xem mẫu loại dòng hồ sơ?
Cách hỏi khác: Nhóm người dùng nào được xem mẫu loại dòng hồ sơ?
Nhóm Người dùng có quyền Xem mẫu loại dòng hồ sơ [?]. Vai trò Nhân viên có quyền Đọc, Ghi, Tạo, Xóa mẫu loại dòng hồ sơ [?]. Xem mục Phân quyền.

#### Loại của một dòng CV: Tự điền: Trường Model lấy dữ liệu từ đâu?
Cách hỏi khác: Trường Model chọn từ đâu?
Trường Model yêu cầu chọn danh mục từ danh sách có sẵn. Xem mục Cấu hình trước khi dùng.

#### Loại của một dòng CV: Tự điền: Các trường bắt buộc khi khai báo loại dòng CV là gì?
Cách hỏi khác: Cần nhập những thông tin gì khi tạo loại dòng CV?
Người dùng cần khai báo các trường Tên và Nhóm. Xem mục Cấu hình trước khi dùng.

#### Loại của một dòng CV: Phân quyền: Hệ thống phân quyền dựa trên cơ chế nào?
Cách hỏi khác: Quy định phân quyền cho mẫu loại dòng hồ sơ như thế nào?
Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng cần thỏa mãn đồng thời các quy tắc toàn cục và ít nhất một quy tắc nhóm. Xem mục Phân quyền.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập đường dẫn: Employees ‣ Configuration ‣ Resume ‣ Sections.

Người dùng cần khai báo các loại dòng trong CV trước khi sử dụng. Các trường bắt buộc khi khai báo bao gồm:
* Tên
* Nhóm

Trường Model yêu cầu chọn danh mục từ danh sách có sẵn.

Hệ thống không có quy định về cách cấp số chứng từ.

## Quy trình

Chứng từ không có trường trạng thái. Các bước chính của chức năng bao gồm:
- Tạo mới dòng chứng từ.
- Lưu và xác nhận thông tin.
- Thực hiện các nghiệp vụ liên quan đến loại dòng chứng từ.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
1. Truy cập menu Line Types.
2. Nhấn nút tạo mới.
3. Nhập thông tin vào các trường:
   - Tên
   - Nhóm
4. Nhấn nút lưu.
Kết quả: Hệ thống tạo mới một loại của một dòng CV.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản tạo mới dòng chứng từ
1. Tạo mới dòng chứng từ.
2. Lưu và xác nhận thông tin.
3. Thực hiện các nghiệp vụ liên quan đến loại dòng chứng từ.

Hệ thống tự điền các trường sau:
- Chưa xác định [?]

Chứng từ được sinh:
- Chưa xác định [?]

Bút toán Nợ/Có:
- Chưa xác định [?]

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (4 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tên | Name | Tên của chứng từ hoặc đối tượng. | Chuẩn bị ghi đè |
| Trình tự | Sequence | Số thứ tự hiển thị trên danh sách. | Chuẩn Odoo |
| Model | Model | Loại mẫu chứng từ. | Tùy chỉnh Xboss |
| Nhóm | Group | Nhóm loại dòng cho chứng từ. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tên | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Trình tự | Người dùng nhập | mặc định 10 | - | Luôn sửa được |
| Model | Người dùng nhập | - | - | Luôn sửa được |
| Nhóm | Người dùng nhập | mặc định Khác | Luôn bắt buộc | Luôn sửa được |

### Trường lựa chọn

Giá trị của Nhóm:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Dự án | Dự án |
| Kinh nghiệm | Kinh nghiệm |
| Giáo dục | Giáo dục |
| Chứng chỉ | Chứng chỉ |
| Khác | Khác |

## Giá trị tự động điền

Lúc tạo mới:
- Trình tự: mặc định 10
- Nhóm: mặc định Khác

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|



## Công thức tính

Không có công thức tính riêng.

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Model | "The resume line type for %s model already exists." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Loại của một dòng CV | Chưa xác định [?] | Chưa xác định [?] |

Thêm và xóa dòng
Chưa xác định [?] khi nào có thể thêm hoặc xóa dòng.

Xóa chứng từ
Chưa xác định [?] chứng từ được xóa ở trạng thái nào.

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
| Officer: Manage all employees | có | có | có | có |
| user | có | - | - | - |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Nhân viên có quyền Xem mẫu loại dòng hồ sơ, trong khi nhóm Người dùng chỉ có quyền Xem.

Quy tắc lọc bản ghi áp dụng cho mọi người và không có quy tắc lọc theo công ty vì mẫu dữ liệu không có trường công ty. Các quyền truy cập được gộp theo nhóm: người dùng cần thỏa mãn đồng thời các quy tắc toàn cục và ít nhất một quy tắc nhóm.

Hệ thống ẩn các trường, nút và menu dựa trên nhóm người dùng. Các chức năng chạy quyền hệ thống cho phép thực hiện hành động vượt phân quyền.

Vai trò Người dùng có quyền Xem mẫu loại dòng hồ sơ [?].
Vai trò Nhân viên có quyền Đọc, Ghi, Tạo, Xóa mẫu loại dòng hồ sơ [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-017 | Hệ thống sử dụng quyền hệ thống để truy vấn danh sách các loại mẫu hồ sơ ứng viên và lấy danh sách các mô hình dữ liệu liên quan đến nhân viên. | Việc sử dụng quyền hệ thống đảm bảo hệ thống có thể truy cập được dữ liệu cấu hình của hệ thống. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_resume_line_type.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là cấu hình hệ thống. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/hr_resume_line_type.md](../../_tech/nhan_su_luong/hr_resume_line_type.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
