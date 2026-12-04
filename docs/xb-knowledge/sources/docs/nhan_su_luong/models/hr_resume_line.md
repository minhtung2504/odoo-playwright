---
title: Dòng CV của một nhân viên
linh_vuc: Nhân sự & Lương
loai: chung_tu
model: hr.resume.line
do_tin_cay: Code+View
cap_nhat: 2026-11-25
---
# Dòng CV của một nhân viên

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-25 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ này dùng để quản lý các dòng CV của nhân viên.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Người dùng tạo mới và cập nhật thông tin dòng CV cho nhân viên.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): Hệ thống báo lỗi khi lưu nếu ngày bắt đầu không trước ngày kết thúc.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Dòng CV của một nhân viên: Tôi cần nhập những thông tin bắt buộc nào khi tạo mới?
Cách hỏi khác: Các trường bắt buộc; Thông tin cần nhập?
Các trường Nhân viên, Tên và Ngày bắt đầu là bắt buộc. Hệ thống yêu cầu các thông tin này trước khi lưu. Xem mục Hướng dẫn thao tác.

#### Dòng CV của một nhân viên: Khi tạo mới, hệ thống tự động điền thông tin gì?
Cách hỏi khác: Giá trị mặc định; Tự động điền gì?
Hệ thống mặc định trường Loại hiển thị là Cổ điển. Xem mục Giá trị tự động điền.

#### Dòng CV của một nhân viên: Tôi có quyền gì đối với các dòng hồ sơ này?
Cách hỏi khác: Quyền truy cập; Tôi có quyền gì?
Người dùng thuộc nhóm Nhân sự và nhóm Người dùng cơ bản có quyền Đọc, Ghi, Tạo và Xóa trên các dòng hồ sơ. Xem mục Phân quyền.

#### Dòng CV của một nhân viên: Tôi có thể xóa dòng CV này không?
Cách hỏi khác: Cho phép xóa không?; Xóa được không?
Chưa xác định [?].
Xem mục Các trường.

#### Dòng CV của một nhân viên: Trường Loại hiển thị mặc định là gì khi tạo mới?
Cách hỏi khác: Khi tạo mới dòng CV thì loại mặc định là gì?; Giá trị mặc định của Loại hiển thị?
Trường Loại hiển thị mặc định là Cổ điển. Xem mục Giá trị tự động điền.

#### Dòng CV của một nhân viên: Các trường nào bắt buộc phải nhập khi tạo mới dòng CV?
Cách hỏi khác: Cần nhập những thông tin gì khi tạo dòng CV?; Các trường bắt buộc?
Người dùng phải nhập các trường Nhân viên, Tên, và Ngày bắt đầu. Xem mục Hướng dẫn thao tác.

#### Dòng CV của một nhân viên: Hệ thống có cho phép sửa hoặc xóa dòng CV khi ở trạng thái nào không?
Cách hỏi khác: Có thể xóa dòng CV không?; Điều kiện sửa dòng CV?
Chưa đủ dữ liệu trong tài liệu. Xem mục Sửa và xóa theo trạng thái.

#### Dòng CV của một nhân viên: Hệ thống có gửi dữ liệu sang phân hệ khác khi lưu dòng CV không?
Cách hỏi khác: Lưu dòng CV có sang kế toán hay kho không?
Chưa đủ dữ liệu trong tài liệu. Xem mục Liên kết phân hệ khác.

#### Dòng CV của một nhân viên: Các trường nào được tự động cập nhật khi lưu dòng CV?
Cách hỏi khác: Hệ thống tự điền trường nào khi lưu?
Hệ thống tự điền các trường Tên, Res Model, và Mã số thuế đối tác khi lưu. Xem mục Giá trị tự động điền.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập đường dẫn: Employees ‣ Learning ‣ Training Attendances.

Các danh mục cần khai báo trước:
- Nhân viên
- Loại
- Công ty
- Đối tác
- Trường/Tổ Chức
- Ngành
- Bằng cấp

Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ này không có trường trạng thái.

Các bước chính của chức năng:
- Tạo mới dòng CV của nhân viên.
- Lưu và cập nhật thông tin dòng CV.

## Hướng dẫn thao tác

1. Chọn mục Nhân viên
2. Nhập các thông tin bắt buộc:
   - Nhân viên
   - Tên
   - Ngày bắt đầu
3. Nhấn nút để lưu.

Kết quả: Hệ thống tạo mới dòng CV cho nhân viên.

Lưu ý: Các trường Nhân viên, Tên, và Ngày bắt đầu là bắt buộc phải nhập.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản tạo mới và cập nhật dòng CV của nhân viên

1. Tạo mới dòng CV của nhân viên.
2. Lưu thông tin dòng CV.
3. Cập nhật thông tin dòng CV.

Hệ thống tự điền các trường sau khi lưu:
- Chưa xác định [?]

Chứng từ được sinh:
- Chưa xác định [?]

Bút toán Nợ/Có:
- Chưa xác định [?]

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (38 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Nhân viên | Employee Id | Chọn nhân viên ứng tuyển. | Chuẩn Odoo |
| Tên | Name | Nhập tên ứng viên. | Chuẩn bị ghi đè |
| Ngày bắt đầu | Date Start | Chọn ngày bắt đầu. | Chuẩn Odoo |
| Ngày kết thúc | Date End | Chọn ngày kết thúc. | Chuẩn Odoo |
| Mô tả | Description | Mô tả thông tin bổ sung. | Chuẩn Odoo |
| Loại | Type | Chọn loại dòng CV. | Chuẩn Odoo |
| Loại hiển thị | Display Type | Chọn loại hiển thị. | Chuẩn Odoo |
| Res ID | Res ID | - | Tùy chỉnh Xboss |
| Res Model | Res Model | - | Tùy chỉnh Xboss |
| Reclassify Department | Reclassify Department | - | Tùy chỉnh Xboss |
| Reclassify Position | Reclassify Position | - | Tùy chỉnh Xboss |
| Công ty | Company | Chọn công ty. | Tùy chỉnh Xboss |
| Nhóm | Line Type Group | - | Tùy chỉnh Xboss |
| Đối tác | Partner | Chọn đối tác. | Tùy chỉnh Xboss |
| Mã số thuế đối tác | Partner Tax ID | Nhập mã số thuế đối tác. | Tùy chỉnh Xboss |
| Tên người tham khảo | Reference Name | Nhập tên người tham khảo. | Tùy chỉnh Xboss |
| Điện thoại người tham khảo | Reference Phone | - | Tùy chỉnh Xboss |
| Các thành tựu nổi bật | Key Achievements | Mô tả các thành tựu nổi bật. | Tùy chỉnh Xboss |
| Kỹ năng phát triển | Skills Developed | Mô tả kỹ năng phát triển. | Tùy chỉnh Xboss |
| Trường/Tổ Chức | University | Chọn trường đại học hoặc tổ chức. | Tùy chỉnh Xboss |
| Ngành | Major | Chọn ngành học. | Tùy chỉnh Xboss |
| Bằng cấp | Degree | Chọn bằng cấp. | Tùy chỉnh Xboss |
| Hệ đào tạo | Education System | Nhập hệ đào tạo. | Tùy chỉnh Xboss |
| Vị trí công việc | Position | Nhập vị trí công việc. | Tùy chỉnh Xboss |
| Điểm/Xếp loại | Ranking | Nhập điểm hoặc xếp loại. | Tùy chỉnh Xboss |
| Liên kết kiểm tra | Verification Link | Nhập liên kết kiểm tra. | Tùy chỉnh Xboss |
| Loại hình dự án (DD, CN, GT - HTKT) | Project Type | Nhập loại hình dự án. | Tùy chỉnh Xboss |
| Quy mô và Giá trị dự án | Project Scale | - | Tùy chỉnh Xboss |
| Hạng mục công trình (cấp 1,2,...) | Project Category Level | Nhập hạng mục công trình. | Tùy chỉnh Xboss |
| Loại dự án (Đầu tư công, Tư nhân, FDI,...) | Project Funding Type | Nhập loại dự án. | Tùy chỉnh Xboss |
| Quy mô đội ngũ | Team Size | Nhập quy mô đội ngũ. | Tùy chỉnh Xboss |
| Nhiệm vụ chính | Project Responsibilities | Mô tả nhiệm vụ chính. | Tùy chỉnh Xboss |
| Vị trí đảm nhận trong dự án | Project Role | Nhập vị trí đảm nhận trong dự án. | Tùy chỉnh Xboss |
| Là dự án thành công | Is Successful Project | Xác nhận dự án thành công. | Tùy chỉnh Xboss |
| Thách thức và cách khắc phục | Challenges and Solutions | Mô tả thách thức và cách khắc phục. | Tùy chỉnh Xboss |
| Tệp đính kèm | Attachments | Đính kèm tệp tin. | Tùy chỉnh Xboss |
| Lý do nghỉ việc | Reason Leaving | Nhập lý do nghỉ việc. | Tùy chỉnh Xboss |
| Chủ đầu tư | Investor | Nhập tên chủ đầu tư. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Nhân viên | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Tên | Tự tính | tự tính từ Loại, Trường/Tổ Chức, Đối tác (có lưu) | Luôn bắt buộc | Luôn sửa được |
| Ngày bắt đầu | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Ngày kết thúc | Người dùng nhập | - | - | Luôn sửa được |
| Mô tả | Người dùng nhập | - | - | Luôn sửa được |
| Loại | Người dùng nhập | - | - | Luôn sửa được |
| Loại hiển thị | Người dùng nhập | mặc định Cổ điển | Luôn bắt buộc trên màn hình | Luôn sửa được |
| Res ID | Người dùng nhập | - | - | Luôn sửa được |
| Res Model | Tự tính | tự tính từ Loại (có lưu) | - | Luôn sửa được |
| Reclassify Department | Người dùng nhập | - | - | Luôn sửa được |
| Reclassify Position | Người dùng nhập | - | - | Luôn sửa được |
| Công ty | Tự lấy | lấy từ Nhân viên | - | Luôn sửa được |
| Nhóm | Tự lấy | lấy từ Loại | - | Luôn sửa được |
| Đối tác | Người dùng nhập | - | Khi Nhóm thuộc (experience, project) | Luôn sửa được |
| Mã số thuế đối tác | Tự tính | tự tính từ Đối tác (có lưu) | - | Luôn sửa được |
| Tên người tham khảo | Người dùng nhập | - | - | Luôn sửa được |
| Điện thoại người tham khảo | Người dùng nhập | - | - | Luôn sửa được |
| Các thành tựu nổi bật | Người dùng nhập | - | - | Luôn sửa được |
| Kỹ năng phát triển | Người dùng nhập | - | - | Luôn sửa được |
| Trường/Tổ Chức | Người dùng nhập | - | Khi Nhóm là education hoặc Nhóm là certificate | Luôn sửa được |
| Ngành | Người dùng nhập | - | - | Luôn sửa được |
| Bằng cấp | Người dùng nhập | - | - | Luôn sửa được |
| Hệ đào tạo | Người dùng nhập | - | - | Luôn sửa được |
| Vị trí công việc | Người dùng nhập | - | - | Luôn sửa được |
| Điểm/Xếp loại | Người dùng nhập | - | - | Luôn sửa được |
| Liên kết kiểm tra | Người dùng nhập | - | - | Luôn sửa được |
| Loại hình dự án (DD, CN, GT - HTKT) | Người dùng nhập | - | - | Luôn sửa được |
| Quy mô và Giá trị dự án | Người dùng nhập | - | - | Luôn sửa được |
| Hạng mục công trình (cấp 1,2,...) | Người dùng nhập | - | - | Luôn sửa được |
| Loại dự án (Đầu tư công, Tư nhân, FDI,...) | Người dùng nhập | - | - | Luôn sửa được |
| Quy mô đội ngũ | Người dùng nhập | - | - | Luôn sửa được |
| Nhiệm vụ chính | Người dùng nhập | - | - | Luôn sửa được |
| Vị trí đảm nhận trong dự án | Người dùng nhập | - | - | Luôn sửa được |
| Là dự án thành công | Người dùng nhập | - | - | Luôn sửa được |
| Thách thức và cách khắc phục | Người dùng nhập | - | - | Luôn sửa được |
| Tệp đính kèm | Người dùng nhập | - | - | Luôn sửa được |
| Lý do nghỉ việc | Người dùng nhập | - | - | Luôn sửa được |
| Chủ đầu tư | Người dùng nhập | - | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Loại hiển thị:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Cổ điển | Hiển thị theo giao diện truyền thống. |

## Giá trị tự động điền

Lúc tạo mới:
- Loại hiển thị: mặc định Cổ điển

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Tên, Res Model, Mã số thuế đối tác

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
| Lưu (ràng buộc cơ sở dữ liệu) | "The start date must be anterior to the end date." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [?]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Cho phép sửa | Cho phép xóa |
| :--- | :--- | :--- | :--- |
| - | - | - | - |

Chi tiết điều kiện

*   Thêm mới: Chưa xác định [?].
*   Xóa chứng từ: Chưa xác định [?].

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
| user | có | có | có | có |

Mức tin cậy: [UI]

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Nhân sự và nhóm Người dùng cơ bản đều có quyền Đọc, Ghi, Tạo và Xóa trên các dòng hồ sơ.

Quy tắc lọc bản ghi áp dụng cho mọi người và nhóm. Hệ thống gộp quyền truy cập mẫu dữ liệu từ các nhóm và quy tắc lọc bản ghi. Các quy tắc toàn cục phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong số đó.

Đối với đa công ty, hệ thống có trường Công ty và áp dụng quy tắc lọc theo công ty để đảm bảo người dùng chỉ thấy dữ liệu của công ty đang chọn. Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng.

Hệ thống hỗ trợ chức năng chạy vượt phân quyền cho các tác vụ hệ thống. Vai trò Nhân sự có quyền truy cập đầy đủ các chức năng [?]. Vai trò Người dùng cơ bản có quyền truy cập các chức năng [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-016 | Trường Công ty không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_resume_line.md#trường) | cần hỏi khách |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/hr_resume_line.md](../../_tech/nhan_su_luong/hr_resume_line.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
