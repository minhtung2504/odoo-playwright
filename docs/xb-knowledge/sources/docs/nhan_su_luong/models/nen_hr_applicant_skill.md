---
title: Cấp độ kỹ năng cho ứng viên
linh_vuc: Nhân sự & Lương
loai: chung_tu
model: hr.applicant.skill
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# Cấp độ kỹ năng cho ứng viên

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chức năng quản lý cấp độ kỹ năng cho ứng viên
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Tạo mới cấp độ kỹ năng cho ứng viên và xác nhận thông tin
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): Hệ thống báo lỗi khi kỹ năng không khớp loại hoặc cấp độ không hợp lệ
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Cấp độ kỹ năng cho ứng viên: Tại sao không thể lưu hai cấp độ cho cùng một kỹ năng?
Cách hỏi khác: Lỗi trùng cấp độ kỹ năng; Tại sao không cho phép hai cấp độ?
Hệ thống không cho phép lưu hai cấp độ cho cùng một kỹ năng. Xem mục Quy tắc chặn.

#### Cấp độ kỹ năng cho ứng viên: Có thể sửa thông tin khi nào?
Cách hỏi khác: Khi nào được sửa kỹ năng; Điều kiện sửa dữ liệu?
Chưa đủ dữ liệu trong tài liệu. Xem mục Sửa và xóa theo trạng thái.

#### Cấp độ kỹ năng cho ứng viên: Có thể xóa dữ liệu khi nào?
Cách hỏi khác: Khi nào được xóa kỹ năng; Điều kiện xóa dữ liệu?
Chưa đủ dữ liệu trong tài liệu. Xem mục Sửa và xóa theo trạng thái.

#### Cấp độ kỹ năng cho ứng viên: Hệ thống có tự động điền thông tin nào khi lưu không?
Cách hỏi khác: Tự động điền kỹ năng; Trường tự động điền
Hệ thống tự động điền các trường Kỹ năng và Cấp độ kỹ năng khi lưu. Xem mục Giá trị tự động điền.

#### Cấp độ kỹ năng cho ứng viên: Tại sao không thể lưu thay đổi cho kỹ năng này?
Cách hỏi khác: Lỗi lưu kỹ năng; Không lưu được kỹ năng
Hệ thống báo lỗi nếu tên kỹ năng và loại kỹ năng không khớp hoặc nếu giá trị Cấp độ kỹ năng không hợp lệ cho loại kỹ năng tương ứng. Hệ thống cũng báo lỗi nếu có hai cấp độ cho cùng một kỹ năng. Xem mục Quy tắc chặn.

#### Cấp độ kỹ năng cho ứng viên: Có thể xóa bản ghi kỹ năng ứng viên không?
Cách hỏi khác: Xóa kỹ năng ứng viên; Cách xóa kỹ năng
Người dùng có thể xóa dữ liệu khi hệ thống cho phép. Việc xóa và sửa cụ thể tại các trạng thái nào chưa xác định [?]. Xem mục Sửa và xóa theo trạng thái.

## Cấu hình trước khi dùng

Mức tin cậy: [?]

### Cấu hình trước khi dùng

Không có.

Không có.

Không có.

## Quy trình

Chứng từ không có trường trạng thái.

Các bước chính của chức năng:
1. Tạo mới cấp độ kỹ năng cho ứng viên.
2. Lưu và xác nhận thông tin cấp độ kỹ năng.

## Hướng dẫn thao tác

1. Truy cập vào chức năng Cấp độ kỹ năng cho ứng viên.
2. Nhập các thông tin bắt buộc:
    - Ứng viên
    - Kỹ năng
    - Cấp độ kỹ năng
    - Loại kỹ năng
3. Nhấn nút lưu để hoàn tất.

Kết quả: Hệ thống lưu trữ thông tin cấp độ kỹ năng của ứng viên.

Lưu ý: Các trường Ứng viên, Kỹ năng, Cấp độ kỹ năng và Loại kỹ năng là bắt buộc.

## Kịch bản minh họa

Mức tin cậy: [UI]

### Kịch bản tạo mới cấp độ kỹ năng cho ứng viên

1. Người dùng chọn tạo mới cấp độ kỹ năng cho ứng viên.
2. Người dùng nhập thông tin cấp độ kỹ năng.
3. Người dùng nhấn Lưu để lưu thông tin.
4. Người dùng nhấn Xác nhận để hoàn tất việc xác nhận thông tin cấp độ kỹ năng.

Số liệu minh họa:
- Cấp độ kỹ năng: Cấp độ 1
- Số liệu minh họa: 80/100

Chứng từ được sinh:
- Hệ thống không sinh chứng từ.

Bút toán:
- Hệ thống không phát sinh bút toán.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (13 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Ứng viên | Applicant Id | Chọn ứng viên cho hồ sơ. | Chuẩn Odoo |
| Kỹ năng | Skill Id | Chọn kỹ năng cần đánh giá. | Chuẩn Odoo |
| Cấp độ kỹ năng | Skill Level Id | Chọn cấp độ kỹ năng của ứng viên. | Chuẩn Odoo |
| Loại kỹ năng | Skill Type Id | Chọn loại kỹ năng. | Chuẩn Odoo |
| Tiến độ | Level Progress | Ghi lại tiến độ đạt được. | Chuẩn Odoo |
| Mô Tả Kỹ Năng | Skill Description | Mô tả chi tiết nội dung kỹ năng. | Tùy chỉnh Xboss |
| Nhóm | Skill Type Group | Chọn nhóm kỹ năng. | Tùy chỉnh Xboss |
| Nghe | Listen | Ghi lại khả năng nghe. | Tùy chỉnh Xboss |
| Nói | Speak | Tình trạng nghe/nói/đọc/viết của ứng viên. | Tùy chỉnh Xboss |
| Đọc | Read | Ghi lại khả năng đọc. | Tùy chỉnh Xboss |
| Viết | Write | G.hi lại khả năng viết. | Tùy chỉnh Xboss |
| Bằng cấp | Degree | Ghi lại bằng cấp đạt được. | Tùy chỉnh Xboss |
| Ghi chú | Notes | Ghi lại các thông tin bổ sung. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Ứng viên | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Kỹ năng | Tự tính | tự tính từ Loại kỹ năng (có lưu) | Luôn bắt buộc | Luôn sửa được |
| Cấp độ kỹ năng | Tự tính | tự tính từ Kỹ năng (có lưu) | Luôn bắt buộc | Khóa khi không Kỹ năng |
| Loại kỹ năng | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Tiến độ | Tự lấy | lấy từ Cấp độ kỹ năng | - | Luôn sửa được |
| Mô Tả Kỹ Năng | Tự tính | tự tính từ Loại kỹ năng, Kỹ năng, Cấp độ kỹ năng | - | Luôn sửa được |
| Nhóm | Tự lấy | lấy từ Loại kỹ năng | - | Luôn sửa được |
| Nghe | Người dùng nhập | - | - | Luôn sửa được |
| Nói | Người dùng nhập | - | - | Luôn sửa được |
| Đọc | Người dùng nhập | - | - | Luôn sửa được |
| Viết | Người dùng nhập | - | - | Luôn sửa được |
| Bằng cấp | Người dùng nhập | - | - | Luôn sửa được |
| Ghi chú | Người dùng nhập | - | - | Luôn sửa được |



## Giá trị tự động điền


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

Mức độ tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Cấp độ kỹ năng | Khóa khi không Kỹ năng | Không thể sửa |
| - | - | - |

Cấp độ kỹ năng
Người dùng có thể thêm hoặc xóa dữ liệu khi hệ thống cho phép. Việc xóa chứng từ chỉ thực hiện được ở các trạng thái nhất định.

> **Lưu ý:** Hệ thống kiểm tra sự phù hợp giữa tên kỹ năng và loại kỹ năng. Nếu không khớp, hệ thống hiển thị thông báo lỗi.

> **Lưu ý:** Hệ thống kiểm tra giá trị của Cấp độ kỹ năng. Nếu giá trị không hợp lệ cho loại kỹ năng tương ứng, hệ thống sẽ báo lỗi.

Việc xóa và sửa cụ thể tại các trạng thái nào chưa xác định [?].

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
| Interviewer | có | có | có | có |
| user | có | - | - | - |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Phỏng vấn viên có quyền Đọc, Ghi, Tạo và Xóa đối với Kỹ năng ứng viên [Code]. Người dùng thuộc nhóm Người dùng yêu cầu tuyển dụng chỉ có quyền Đọc [Code].

Quy tắc lọc bản ghi áp dụng cho nhóm Phỏng vấn viên cho phép xem các bản ghi mà người dùng hiện tại tham gia vào danh sách người phỏng vấn của công việc hoặc danh sách người phỏng vấn của ứng viên. Quy tắc cho nhóm Người dùng tuyển dụng cho phép xem tất cả bản ghi.

Hệ thống kiểm tra quyền truy cập theo cơ chế gộp: quyền truy cập mẫu dữ liệu được gộp qua các nhóm, trong khi quy tắc lọc toàn cục yêu cầu thỏa mãn đồng thời, còn quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện.

Đối với đa công ty, hệ thống không có trường công ty trên mẫu dữ liệu và không có quy tắc lọc theo công ty [?]. Các trường, nút và menu được ẩn hoặc hiển thị dựa trên nhóm người dùng. Hệ thống hỗ trợ chức năng vượt phân quyền cho các tác vụ quản trị.

Vai trò Phỏng vấn viên có quyền thực hiện các thao tác trên Kỹ năng ứng viên [?].
Vai trò Người dùng yêu cầu tuyển dụng có quyền xem Kỹ năng ứng viên [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/hr_applicant_skill.md](../../_tech/nhan_su_luong/hr_applicant_skill.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
