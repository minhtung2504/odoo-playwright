---
title: Cấu hình Mẫu Báo cáo
linh_vuc: Kế toán & Tài chính
loai: chung_tu
model: report.template.config
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# Cấu hình Mẫu Báo cáo

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Cấu hình mẫu báo cáo cho các loại báo cáo tương ứng.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Thiết lập thông tin cơ bản, cấu hình trường dữ liệu và định dạng hiển thị, lưu và sử dụng mẫu báo cáo.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): Lưu báo cáo khi trùng lặp dữ liệu báo lỗi Key must be unique.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Cấu hình Mẫu Báo cáo: Hệ thống tự động điền thông tin gì khi tạo mới?
Cách hỏi khác: Khi tạo mới có trường nào tự điền không?
Hệ thống mặc định Output type là docx và Use Python Docx là False. Xem mục Giá trị tự động điền.

#### Cấu hình Mẫu Báo cáo: Hệ thống tự động điền gì khi thay đổi trường Template File?
Cách hỏi khác: Đổi Template File thì hệ thống điền gì?
Hệ thống điền Template Name khi đổi trường Template File. Xem mục Giá trị tự động điền.

#### Cấu hình Mẫu Báo cáo: Hệ thống tự động điền gì khi thay đổi trường Template Name?
Cách hỏi khác: Đổi Template Name thì hệ thống điền gì?
Hệ thống điền Template Key khi đổi trường Template Name. Xem mục Giá trị tự động điền.

#### Tại sao không lưu được cấu hình mẫu báo cáo?
Cách hỏi khác: Lỗi Key must be unique là gì?
Hỗi xảy ra khi lưu do ràng buộc cơ sở dữ liệu với thông báo Key must be unique. Cách xử lý chưa xác định [?]. Xem mục Quy tắc chặn.

#### Cấu hình Mẫu Báo cáo: Khi thay đổi Template File thì trường nào tự cập nhật?
Cách hỏi khác: Đổi Template File thì gì tự điền?; Template File thay đổi thì hệ thống tự điền gì?
Khi đổi trường Template File, hệ thống tự điền Template Name. Xem mục Giá trị tự động điền.

#### Cấu hình Mẫu Báo cáo: Khi thay đổi Template Name thì trường nào tự cập nhật?
Cách hỏi khác: Đổi Template Name thì gì tự điền?; Template Name thay đổi thì hệ thống tự điền gì?
Khi đổi trường Template Name, hệ thống tự điền Template Key. Xem mục Giá trị tự động điền.

#### Ai có quyền thao tác trên cấu hình mẫu báo cáo?
Cách hỏi khác: Ai được phép tạo và sửa mẫu báo cáo?; Quyền hạn của người dùng cơ bản là gì?
Người dùng thuộc nhóm người dùng cơ bản có quyền đọc, ghi, tạo và xóa trên cấu hình mẫu báo cáo. Xem mục Phân quyền.

#### Cấu hình mẫu báo cáo có quy tắc lọc dữ liệu không?
Cách hỏi khác: Hệ thống lọc dữ liệu theo công ty như thế nào?; Quy tắc lọc bản ghi là gì?
Hệ thống chỉ cho phép xem dữ liệu thuộc công ty đang chọn hoặc không thuộc công ty nào. Xem mục Phân quyền.

#### Cấu hình Mẫu Báo cáo: Các danh mục cần khai báo trước khi dùng là gì?
Cách hỏi khác: Cần cấu hình những gì trước khi dùng?; Các danh mục bắt buộc là gì?
Các danh mục cần khai báo trước bao gồm Template, Company, Parameter, Style, Mẫu ký và Nhóm ký. Xem mục Cấu hình trước khi dùng.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập đường dẫn: Settings ‣ Report Template Config ‣ Config.

Các danh mục cần khai báo trước bao gồm:
* Template
* Company
* Parameter
* Style
* Mẫu ký
* Nhóm ký

Số chứng từ: không có.

## Quy trình

Chứng từ không có trường trạng thái.

Các bước chính của chức năng:
1. Thiết lập các thông tin cơ bản cho mẫu báo cáo.
2. Cấu hình các trường dữ liệu và định dạng hiển thị.
3. Lưu và sử dụng mẫu báo cáo cho các loại báo cáo tương ứng.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
1. Truy cập menu Config.
2. Thực hiện tạo mới mẫu báo cáo.
3. Nhập các thông tin cần thiết vào các trường bắt buộc.
4. Lưu thông tin.

Kết quả: Hệ thống tạo mới mẫu báo cáo thành công.

## Kịch bản minh họa

Người dùng thực hiện các bước sau để tạo mẫu báo cáo:

1. Thiết lập các thông tin cơ bản cho mẫu báo cáo.
2. Cấu hình các trường dữ liệu và định dạng hiển thị.
3. Lưu và sử dụng mẫu báo cáo cho các loại báo cáo tương ứng.

Kịch bản minh họa:
Người dùng tạo một mẫu báo cáo mới cho loại báo cáo A. Hệ thống tự điền các trường thông tin cơ bản dựa trên loại báo cáo được chọn. Người dùng chọn các trường dữ liệu cần hiển thị và định dạng hiển thị cho mẫu báo cáo này. Sau khi nhấn Lưu, hệ thống ghi nhận mẫu báo cáo.

Chứng từ được sinh:
Mẫu báo cáo được tạo thành công.

Bút toán:
Không có bút toán phát sinh.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (18 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Template | Template | Chọn mẫu báo cáo. | Tùy chỉnh Xboss |
| Template File | Template File | Lưu trữ tệp mẫu. | Tùy chỉnh Xboss |
| Filename | Filename | Tên của tệp mẫu. | Tùy chỉnh Xboss |
| Template Key | Template Key | Mã định danh mẫu. | Tùy chỉnh Xboss |
| Template Name | Template Name | Tên mẫu báo cáo. | Tùy chỉnh Xboss |
| Category | Category | Phân loại mẫu báo cáo. | Tùy chỉnh Xboss |
| Company | Company | Chọn công ty. | Tùy chỉnh Xboss |
| Parameter | Parameter | - | Tùy chỉnh Xboss |
| Output type | Output type | - | Tùy chỉnh Xboss |
| Use Python Docx | Use Python Docx | - | Tùy chỉnh Xboss |
| Model | Model | - | Tùy chỉnh Xboss |
| Template File Cancel | Template File Cancel | - | Tùy chỉnh Xboss |
| Password | Password | Mật khẩu bảo mật. | Tùy chỉnh Xboss |
| Style | Style | - | Tùy chỉnh Xboss |
| Mẫu ký | Sign Template | Chọn mẫu ký. | Tùy chỉnh Xboss |
| Nhóm ký | Sign Group | Chọn nhóm ký. | Tùy chỉnh Xboss |
| Tên hiển thị trên báo cáo | Applicant Report Name | Tên hiển thị trên báo cáo. | Tùy chỉnh Xboss |
| Sử dụng mật khẩu trên tuyển dụng | Use Password on Applicant | Bật hoặc tắt sử dụng mật khẩu. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Template | Người dùng nhập | - | - | Luôn sửa được |
| Template File | Người dùng nhập | - | Luôn bắt buộc trên màn hình | Luôn sửa được |
| Filename | Người dùng nhập | - | - | Luôn sửa được |
| Template Key | Người dùng nhập | điền khi đổi Template Name | Luôn bắt buộc trên màn hình | Luôn sửa được |
| Template Name | Người dùng nhập | điền khi đổi Template File | Luôn bắt buộc trên màn hình | Luôn sửa được |
| Category | Người dùng nhập | - | - | Luôn sửa được |
| Company | Người dùng nhập | - | Luôn bắt buộc trên màn hình | Luôn sửa được |
| Parameter | Người dùng nhập | - | - | Luôn sửa được |
| Output type | Người dùng nhập | mặc định docx | Luôn bắt buộc trên màn hình | Luôn sửa được |
| Use Python Docx | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Model | Người dùng nhập | - | - | Luôn sửa được |
| Template File Cancel | Người dùng nhập | - | - | Luôn sửa được |
| Password | Người dùng nhập | - | - | Luôn sửa được |
| Style | Người dùng nhập | - | - | Luôn sửa được |
| Mẫu ký | Người dùng nhập | - | - | Luôn sửa được |
| Nhóm ký | Người dùng nhập | - | Khi theo điều kiện trên màn hình | Luôn sửa được |
| Tên hiển thị trên báo cáo | Người dùng nhập | - | - | Luôn sửa được |
| Sử dụng mật khẩu trên tuyển dụng | Người dùng nhập | - | - | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Output type: mặc định docx
- Use Python Docx: mặc định False

Khi chọn hoặc đổi trường trên form:
- Khi đổi Template File: hệ thống điền Template Name
- Khi đổi Template Name: hệ thống điền Template Key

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
| Lưu (ràng buộc cơ sở dữ liệu) | "Key must be unique" | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [?]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Cho phép sửa | Cho phép xóa |
| :--- | :--- | :--- | :--- |
| - | - | - | - |

Thêm và xóa chứng từ

*   Thêm: Chưa xác định [?].
*   Xóa: Chưa xác định [?].

Xóa chứng từ

*   Chứng từ chỉ có thể xóa được ở trạng thái chưa xác định [?].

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
| user | có | có | có | có |

Hệ thống áp dụng quyền truy cập dựa trên nhóm người dùng và quy tắc lọc bản ghi. Người dùng thuộc nhóm người dùng cơ bản có quyền đọc, ghi, tạo và xóa trên cấu hình mẫu báo cáo.

Quy tắc lọc bản ghi áp dụng cho mọi người dùng, chỉ cho phép xem dữ liệu thuộc công ty đang chọn hoặc không thuộc công ty nào. Model này có trường công ty và có quy tắc lọc theo công ty. Các trường, nút và menu không bị ẩn theo nhóm. Hệ thống không có chức năng chạy vượt phân quyền.

Vai trò người dùng cơ bản có quyền thực hiện các thao tác trên cấu hình mẫu báo cáo [Code]. Các quyền khác chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-CNTT-008 | Trường Parameter không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến chức năng nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/he_thong_cntt/report_template_config.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các logic xử lý nội bộ. |
| HT-CNTT-009 | Trường Style không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/he_thong_cntt/report_template_config.md#trường) | Giữ nguyên. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/he_thong_cntt/report_template_config.md](../../_tech/he_thong_cntt/report_template_config.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
