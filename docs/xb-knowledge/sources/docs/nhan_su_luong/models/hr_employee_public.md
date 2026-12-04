---
title: Nhân viên Công khai
linh_vuc: Nhân sự & Lương
loai: chung_tu
model: hr.employee.public
do_tin_cay: Code+View
cap_nhat: 2026-11-25
---
# Nhân viên Công khai

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-25 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Nhân viên Công khai không có trường trạng thái.
- [Ai thao tác](#phân-quyền): Người dùng có quyền hr appraisal user
- [Quy trình](#quy-trình): Người dùng chọn nhân viên cần đánh giá và nhấn nút Request Appraisal để gửi yêu cầu đánh giá.
- [Trường và công thức chính](#công-thức-tính): Hệ thống hiển thị thông tin ngày sinh dựa trên quyền hạn của người dùng và thiết lập của nhân viên.
- [Nút chính](#nút-bấm-và-chức-năng): Request Appraisal
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Nhân viên Công khai: Hệ thống hiển thị thông tin ngày sinh như thế nào khi người dùng thuộc nhóm quản trị nhân sự?
Cách hỏi khác: Quản trị nhân sự xem ngày sinh thế nào?; Cách hiển thị ngày sinh cho quản trị.
Hệ thống hiển thị Ngày sinh, Ngày sinh (Ngày trong tháng), Tháng sinh và Năm sinh. Ví dụ: Nhân viên A có ngày sinh là 15/04/1990, khi người dùng C thuộc nhóm quản trị nhân sự xem hồ sơ, hệ thống hiển thị Ngày sinh là 15/04/1990, Ngày sinh (Ngày trong tháng) là 15, Tháng sinh là 4, Năm sinh là 1990. Xem mục Công thức tính.

#### Nhân viên Công khai: Kết quả sau khi nhấn nút Request Appraisal là gì?
Cách hỏi khác: Bấm Request Appraisal thì sao?; Nhấn nút yêu cầu đánh giá thì hệ thống làm gì?
Hệ thống ghi nhận yêu cầu đánh giá cho Nhân viên Công khai. Xem mục Request Appraisal.

#### Nhân viên Công khai: Tại sao không thể chỉnh sửa các trường như Tên, Bộ phận hoặc Ngày sinh?
Cách hỏi khác: Tại sao không sửa được thông tin nhân viên?; Không cho sửa tên và bộ phận.
Các trường này thuộc nhóm không sửa tay và không cho phép chỉnh sửa. Xem mục Sửa và xóa theo trạng thái.

#### Nhân viên Công khai: Hệ thống lọc danh sách nhân viên theo tháng sinh như thế nào đối với người dùng thông thường?
Cách hỏi khác: Người dùng thường lọc tháng sinh thế nào?; Cách lọc nhân viên theo tháng sinh.
Hệ thống chỉ trả về nhân viên có tháng sinh khớp với điều kiện lọc. Ví dụ: Người dùng D là người dùng thông thường lọc tháng sinh là 4, hệ thống chỉ trả về nhân viên 1 và nhân viên 2 có tháng sinh là 4. Xem mục Công thức tính.

#### Nhân viên Công khai: Có thể tự sửa ngày sinh hay các thông tin cá nhân khác không?
Cách hỏi khác: Có được sửa ngày sinh không; chỉnh sửa thông tin nhân viên
Các trường Tên, Bộ phận, Vị trí công việc, Chức danh công việc, Công ty, Địa chỉ làm việc, Di động, Điện thoại công ty, Email công việc, Vị trí làm việc, Người dùng, Quản lý, Người huấn luyện, Đánh giá cuối cùng, Code, Department Sequence, Job Sequence và các trường Ngày sinh đều không cho phép sửa tay.
Xem mục Sửa và xóa theo trạng thái.

#### Nhân viên Công khai: Ai có quyền thực hiện các chức năng liên quan đến ngày đánh giá?
Cách hỏi khác: Ai được quyền đánh giá; quyền quản trị viên là gì
Vai trò quản trị viên có quyền thực hiện các chức năng liên quan đến ngày đánh giá và thông tin cá nhân [?].
Xem mục Phân quyền.

#### Nhân viên Công khai: Làm thế nào để gửi yêu cầu đánh giá cho nhân viên?
Cách hỏi khác: Cách gửi yêu cầu đánh giá; nút Request Appraisal
Người dùng chọn nhân viên cần đánh giá và nhấn nút Request Appraisal để gửi yêu cầu. Hệ thống ghi nhận yêu cầu đánh giá cho Nhân viên Công khai.
Xem mục Quy trình thực hiện.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập đường dẫn: Nhân viên ‣ Directory.

Các danh mục cần khai báo trước:
- Bộ phận
- Vị trí công việc
- Công ty
- Địa chỉ làm việc
- Người dùng
- Quản lý
- Người huấn luyện
- Đối tác người dùng
- Đánh giá cuối cùng

Tham số cần bật: không có.

Cách cấp số chứng từ: không có.

## Quy trình

Nhân viên Công khai không có trường trạng thái.

### Quy trình thực hiện
1. Người dùng chọn nhân viên cần đánh giá.
2. Nhấn nút Request Appraisal để gửi yêu cầu đánh giá.

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| - | - | Request Appraisal | Người dùng có quyền hr appraisal user | Theo điều kiện trên màn hình [?] |

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Request Appraisal
1. Truy cập menu Directory.
2. Nhấn nút Request Appraisal.
3. Hệ thống thực hiện yêu cầu đánh giá.

Kết quả: Hệ thống ghi nhận yêu cầu đánh giá cho Nhân viên Công khai.

## Kịch bản minh họa

Mức tin cậy: [UI]

### Gửi yêu cầu đánh giá cho nhân viên

Người dùng thực hiện quy trình gửi yêu cầu đánh giá cho nhân viên với các bước sau:

1. Người dùng chọn nhân viên cần đánh giá.
2. Người dùng nhấn nút Request Appraisal để gửi yêu cầu đánh giá.

Số liệu minh họa:
- Nhân viên A có ngày sinh là 15/04/1990.
- Người dùng B không có quyền quản trị và nhân viên A không bật công khai ngày sinh.
- Khi người dùng B xem hồ sơ nhân viên A, các trường Ngày sinh, Ngày sinh (Ngày trong tháng), Tháng sinh, Năm sinh không hiển thị.
- Người dùng C thuộc nhóm quản trị nhân sự.
- Khi người dùng C xem hồ sơ nhân viên A, hệ thống hiển thị Ngày sinh là 15/04/1990, Ngày sinh (Ngày trong tháng) là 15, Tháng sinh là 4, Năm sinh là 1990.

Trạng thái hệ thống:
- Hệ thống xác định trạng thái quản lý dựa trên danh sách nhân viên thuộc quyền quản lý của nhân viên tương ứng với người dùng hiện tại. [Code]
- Hệ thống tự động hiển thị các trường Ngày sinh, Ngày sinh (Ngày trong tháng), Tháng sinh, Năm sinh nếu người dùng thỏa mãn điều kiện quyền hạn hoặc là chính chủ của nhân viên. [Code]

Chứng từ và bút toán:
- Hệ thống không phát sinh chứng từ và bút toán trong quy trình này.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (33 trường); 12 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tên | Name | Hiển thị tên nhân viên. | Chuẩn Odoo |
| Đang hoạt động | Active | Xác định trạng thái hoạt động của hồ sơ. | Chuẩn Odoo |
| Bộ phận | Department Id | Gán bộ phận quản lý nhân viên. | Chuẩn Odoo |
| Vị trí công việc | Job Id | Gán vị trí công việc cho nhân viên. | Chuẩn Odoo |
| Chức danh công việc | Job Title | Hiển thị chức danh công việc. | Chuẩn Odoo |
| Công ty | Company Id | Gán công ty quản lý nhân viên. | Chuẩn Odoo |
| Địa chỉ làm việc | Address Id | Gán địa chỉ làm việc của nhân viên. | Chuẩn Odoo |
| Di động | Mobile Phone | Lưu số điện thoại di động cá nhân. | Chuẩn Odoo |
| Điện thoại công ty | Work Phone | Lưu số điện thoại tại nơi làm việc. | Chuẩn Odoo |
| Email công việc | Work Email | Lưu địa chỉ email công việc. | Chuẩn Odoo |
| Vị trí làm việc | Work Location Id | Gán vị trí làm việc cụ thể. | Chuẩn Odoo |
| Người dùng | User Id | Liên kết với tài khoản người dùng. | Chuẩn Odoo |
| Là quản lý | Is Manager | Xác định nhân viên có vai trò quản lý. | Chuẩn Odoo |
| Hình ảnh 1024 | Image 1024 | Lưu hình ảnh kích thước 1024. | Chuẩn Odoo |
| Hình ảnh 128 | Image 128 | Lưu hình ảnh kích thước 128. | Chuẩn Odoo |
| Ảnh đại diện | Avatar | Lưu ảnh đại diện kích thước 1920. | Chuẩn Odoo |
| Hình đại diện 128 | Avatar 128 | Lưu ảnh đại diện kích thước 128. | Chuẩn Odoo |
| Quản lý | Manager | Xác định người quản lý trực tiếp. | Chuẩn Odoo |
| Người huấn luyện | Coach | Xác định người huấn luyện trực tiếp. | Chuẩn Odoo |
| Đối tác người dùng | User's partner | Liên kết với hồ sơ đối tác. | Chuẩn Odoo |
| Số đánh giá đang diễn ra | Ongoing Appraisal Count | Hiển thị số lượng đánh giá đang diễn ra. | Tùy chỉnh Xboss |
| Đánh giá cuối cùng | Last Appraisal Id | Liên kết với bản ghi đánh giá cuối cùng. | Tùy chỉnh Xboss |
| Ngày đánh giá kế tiếp | Next Appraisal Date | - | Tùy chỉnh Xboss |
| Code | Code | Mã định danh nhân viên. | Tùy chỉnh Xboss |
| Cấp trên | Superiors | Danh sách các cấp trên trực tiếp và gián tiếp. | Tùy chỉnh Xboss |
| Những người Huấn luyện | Coaches | Danh sách các người huấn luyện. | Tùy chỉnh Xboss |
| Joining Date | Joining Date | Xác định ngày bắt đầu làm việc. | Tùy chỉnh Xboss |
| Department Sequence | Department Sequence | Sắp xếp thứ tự bộ phận. | Tùy chỉnh Xboss |
| Job Sequence | Job Sequence | Sắp xếp thứ tự vị trí công việc. | Tùy chỉnh Xboss |
| Ngày sinh | Date of Birth | Xác định ngày sinh của nhân viên. | Tùy chỉnh Xboss |
| Ngày sinh (Ngày trong tháng) | Day of Birth | Lưu ngày sinh trong tháng. | Tùy chỉnh Xboss |
| Tháng sinh | Month of Birth | Lưu tháng sinh của nhân viên. | Tùy chỉnh Xboss |
| Năm sinh | Year of Birth | Lưu năm sinh của nhân viên. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tên | Hệ thống điền | - | Luôn bắt buộc trên màn hình | Không sửa tay |
| Đang hoạt động | Hệ thống điền | - | - | Không sửa tay |
| Bộ phận | Hệ thống điền | - | - | Không sửa tay |
| Vị trí công việc | Hệ thống điền | - | - | Không sửa tay |
| Chức danh công việc | Hệ thống điền | - | - | Không sửa tay |
| Công ty | Hệ thống điền | - | - | Không sửa tay |
| Địa chỉ làm việc | Hệ thống điền | - | - | Không sửa tay |
| Di động | Hệ thống điền | - | - | Không sửa tay |
| Điện thoại công ty | Hệ thống điền | - | - | Không sửa tay |
| Email công việc | Hệ thống điền | - | - | Không sửa tay |
| Vị trí làm việc | Hệ thống điền | - | - | Không sửa tay |
| Người dùng | Hệ thống điền | - | - | Không sửa tay |
| Là quản lý | Tự tính | tự tính từ Uid, Quản lý | - | Luôn sửa được |
| Hình ảnh 1024 | Tự lấy | lấy từ Nhân viên | - | Luôn sửa được |
| Hình ảnh 128 | Tự lấy | lấy từ Nhân viên | - | Luôn sửa được |
| Ảnh đại diện | Tự lấy | lấy từ Nhân viên | - | Luôn sửa được |
| Hình đại diện 128 | Tự lấy | lấy từ Nhân viên | - | Luôn sửa được |
| Quản lý | Hệ thống điền | - | - | Không sửa tay |
| Người huấn luyện | Hệ thống điền | - | - | Không sửa tay |
| Đối tác người dùng | Tự lấy | lấy từ Người dùng | - | Luôn sửa được |
| Số đánh giá đang diễn ra | Người dùng nhập | - | - | Luôn sửa được |
| Đánh giá cuối cùng | Hệ thống điền | - | - | Không sửa tay |
| Ngày đánh giá kế tiếp | Tự tính | tự tính từ Uid | - | Luôn sửa được |
| Code | Hệ thống điền | - | - | Không sửa tay |
| Cấp trên | Tự tính | - | - | Luôn sửa được |
| Những người Huấn luyện | Tự tính | - | - | Luôn sửa được |
| Joining Date | Tự lấy | lấy từ Nhân viên | - | Luôn sửa được |
| Department Sequence | Hệ thống điền | - | - | Không sửa tay |
| Job Sequence | Hệ thống điền | - | - | Không sửa tay |
| Ngày sinh | Tự tính | tự tính từ Ngày sinh | - | Không sửa tay (tự tính hoặc tự lấy) |
| Ngày sinh (Ngày trong tháng) | Tự tính | tự tính từ Ngày sinh | - | Không sửa tay (tự tính hoặc tự lấy) |
| Tháng sinh | Tự tính | tự tính từ Ngày sinh | - | Không sửa tay (tự tính hoặc tự lấy) |
| Năm sinh | Tự tính | tự tính từ Ngày sinh | - | Không sửa tay (tự tính hoặc tự lấy) |



## Giá trị tự động điền

Không có giá trị tự động điền ngoài giá trị người dùng nhập. [Code+View]

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Request Appraisal | ẩn khi theo điều kiện trên màn hình | hr appraisal user | - | có |



## Công thức tính

Mức tin cậy: [UI]

### Công thức tính

Ngày sinh
Hệ thống hiển thị thông tin ngày sinh dựa trên quyền hạn của người dùng và thiết lập của nhân viên.
- Nếu nhân viên có ngày sinh và người dùng thỏa mãn một trong các điều kiện sau:
    - Nhân viên có thiết lập cho phép công khai ngày sinh.
    - Người dùng đang xem là chính chủ của nhân viên đó.
    - Người dùng thuộc nhóm quản trị nhân sự.
  Thì hệ thống hiển thị:
  - Ngày sinh
  - Ngày sinh (Ngày trong tháng)
  - Tháng sinh
  - Năm sinh
- Nếu không thỏa mãn các điều kiện trên, các trường Ngày sinh, Ngày sinh (Ngày trong tháng), Tháng sinh, Năm sinh sẽ không hiển thị. [Code]

Là quản lý
Hệ thống xác định trạng thái quản lý dựa trên danh sách nhân viên thuộc quyền quản lý của nhân viên tương ứng với người dùng hiện tại. [Code]

Ngày đánh giá kế tiếp
Chưa xác định [?].

Ví dụ minh họa
Số liệu minh họa:
- Nhân viên A có ngày sinh là 15/04/1990.
- Người dùng B không có quyền quản trị và nhân viên A không bật công khai ngày sinh.
- Kết quả: Khi người dùng B xem hồ sơ nhân viên A, các trường Ngày sinh, Ngày sinh (Ngày trong tháng), Tháng sinh, Năm sinh đều không hiển thị.

Số liệu minh họa:
- Nhân viên A có ngày sinh là 15/04/1990.
- Người dùng C thuộc nhóm quản trị nhân sự.
- Kết quả: Khi người dùng C xem hồ sơ nhân viên A, hệ thống hiển thị Ngày sinh là 15/04/1990, Ngày sinh (Ngày trong tháng) là 15, Tháng sinh là 4, Năm sinh là 1990.

Ví dụ biên
Số liệu minh họa:
- Người dùng D lọc danh sách nhân viên có tháng sinh là 4.
- Nhân viên 1 có tháng sinh là 4.
- Nhân viên 2 có tháng sinh là 4.
- Người dùng D là người dùng thông thường (không phải HR).
- Kết quả: Hệ thống chỉ trả về nhân viên 1. [Test]

Số liệu minh họa:
- Người dùng E có quyền quản trị nhân sự (HR).
- Người dùng E lọc danh sách nhân viên có tháng sinh là 4.
- Nhân viên 1 có tháng sinh là 4.
- Nhân viên 2 có tháng sinh là 4.
- Kết quả: Hệ thống trả về cả nhân viên 1 và nhân viên 2. [Test]

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

Không có quy tắc chặn riêng được khai báo bằng ràng buộc hay thông báo lỗi trong code.

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Tên | Không sửa tay | Không |
| Đang hoạt động | Không sửa tay | Không |
| Bộ phận | Không sửa tay | Không |
| Vị trí công việc | Không sửa tay | Không |
| Chức danh công việc | Không sửa tay | Không |
| Công ty | Không sửa tay | Không |
| Địa chỉ làm việc | Không sửa tay | Không |
| Di động | Không sửa tay | Không |
| Điện thoại công ty | Không sửa tay | Không |
| Email công việc | Không sửa tay | Không |
| Vị trí làm việc | Không sửa tay | Không |
| Người dùng | Không sửa tay | Không |
| Quản lý | Không sửa tay | Không |
| Người huấn luyện | Không sửa tay | Không |
| Đánh giá cuối cùng | Không sửa tay | Không |
| Code | Không sửa tay | Không |
| Department Sequence | Không sửa tay | Không |
| Job Sequence | Không sửa tay | Không |
| Ngày sinh | Không sửa tay (tự tính hoặc tự lấy) | Không |
| Ngày sinh (Ngày trong tháng) | Không sửa tay (tự tính hoặc tự lấy) | Không |
| Tháng sinh | Không sửa tay (tự tính hoặc tự lấy) | Không |
| Năm sinh | Không sửa tay (tự tính hoặc tự lấy) | Không |

Chi tiết thêm/xóa:
- Chưa xác định [?]
- Chưa xác định [?]

Xóa chứng từ:
- Chưa xác định [?]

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

Mức tin cậy: [Code]

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn dựa trên quy tắc lọc công ty. Quy tắc lọc này áp dụng cho mọi người vì không thuộc nhóm cụ thể nào. Hệ thống gộp quyền truy cập mẫu dữ liệu từ các nhóm và quy tắc lọc bản ghi. Quy tắc lọc toàn cục yêu cầu thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện. Các mẫu dữ liệu có trường công ty và có quy tắc lọc theo công ty. Một số nút và menu bị ẩn dựa trên nhóm người dùng. Hệ thống có các chức năng chạy quyền hệ thống để vượt phân quyền. Vai trò người dùng cơ bản có quyền xem mẫu dữ liệu nhân viên công cộng [Code]. Vai trò quản trị viên có quyền thực hiện các chức năng liên quan đến ngày đánh giá và thông tin cá nhân [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Cấp dưới trực tiếp | Danh sách dòng con của chứng từ | Nhân viên Công khai |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-005 | Hệ thống sử dụng quyền hệ thống để truy vấn danh sách nhân viên có ngày đánh giá tiếp theo là một giá trị cụ thể dựa trên cấu trúc cây thư mục của tổ chức. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_employee_public.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì chức năng này cần truy vấn dữ liệu theo cấu trúc cây thư mục của tổ chức. |
| HT-NS-006 | Hệ thống sử dụng quyền hệ thống để truy cập thông tin nhân viên khi tính toán giá trị cho các trường Ngày sinh, Ngày đi làm, Ngày sinh nhật, và Năm sinh. | Việc sử dụng quyền hệ thống đảm bảo dữ liệu nhân viên được truy cập đúng cách khi thực hiện các phép tính toán tự động. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_employee_public.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi được thiết kế để đảm bảo quyền truy cập dữ liệu nhân viên. |
| HT-NS-007 | Hệ thống sử dụng quyền hệ thống để truy vấn danh sách nhân viên có ngày sinh nhật trong phạm vi điều kiện lọc của người dùng công cộng. | Việc sử dụng quyền hệ thống đảm bảo dữ liệu nhân viên được truy vấn đúng với điều kiện lọc, nhưng có thể ảnh hưởng đến quyền riêng tư nếu không có điều ý kiện lọc bổ sung. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_employee_public.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì chức năng này phục vụ việc hiển thị thông tin công cộng và quyền hệ thống cần thiết để thực hiện truy vấn. |
| HT-NS-008 | Hệ thống sử dụng quyền hệ thống để truy vấn danh sách nhân viên có ngày sinh nhật trong phạm vi điều kiện công khai. | Việc sử dụng quyền hệ thống đảm bảo truy vấn được dữ liệu nhân viên dù không có quyền truy cập trực thể tiếp. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_employee_public.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |
| HT-NS-009 | Trường Đánh giá gần nhất chưa được hiển thị trên giao diện người dùng. | Người dùng không thể nhìn thấy trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_employee_public.md#trường) | Giữ nguyên vì trường này được định nghĩa để phục vụ mục đích tìm kiếm và tính toán. |
| HT-NS-010 | Trường Mã nhân viên không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_employee_public.md#trường) | Giữ nguyên vì trường này phục vụ mục đích kỹ thuật hoặc hiển thị tên hiển thị. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/hr_employee_public.md](../../_tech/nhan_su_luong/hr_employee_public.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
