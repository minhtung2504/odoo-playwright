---
title: Yêu cầu đánh giá
linh_vuc: Nhân sự & Lương
loai: wizard
model: request.appraisal
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Yêu cầu đánh giá

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ Yêu cầu đánh giá dùng để gửi yêu cầu đánh giá.
- [Ai thao tác](#phân-quyền): Người dùng nội bộ có quyền xem, tạo và chỉnh sửa bản ghi đánh giá.
- [Quy trình](#quy-trình): Người dùng tạo yêu cầu đánh giá mới và nhấn nút Send để gửi yêu cầu.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Nút Send lấy nội dung và tiêu đề từ chứng từ đánh giá liên quan để gửi thông báo qua email và ghi nhật ký hoạt động.
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Yêu cầu đánh giá: Nút Send có tác dụng gì?
Cách hỏi khác: Bấm nút Send thì hệ thống làm gì?; Chức năng của nút Send là gì?
Hệ thống lấy nội dung và tiêu đề từ chứng từ đánh giá liên quan để gửi thông báo qua email cho các đối tác nhận được. Hệ thống ghi lại nội dung thông báo vào nhật ký hoạt động và hiển thị lại giao diện chứng từ đánh giá.
Xem mục Nút bấm và chức năng.

#### Yêu cầu đánh giá: Tại sao không gửi được yêu cầu đánh giá?
Cách hỏi khác: Tại sao không gửi được?; Tại sao hệ thống không cho gửi?
Hệ thống yêu cầu nhập các trường bắt buộc là Tác giả và Người nhận trước khi gửi.
Xem mục Gửi yêu cầu.

#### Yêu cầu đánh giá: Hệ thống có cho phép sửa hoặc xóa chứng từ ở trạng thái nào không?
Cách hỏi khác: Có thể sửa hoặc xóa chứng từ không?; Cho phép xóa ở trạng thái nào?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Sửa và xóa theo trạng thái.

#### Yêu cầu đánh giá: Sau khi nhấn nút Send, hệ thống có thay đổi giá trị trường nào không?
Cách hỏi khác: Nút Send có thay đổi giá trị trường nào không?; Có thay đổi dữ liệu nào khi gửi không?
Hệ thống không thay đổi giá trị trường nào. Hệ thống sinh thông báo ở trạng thái đã gửi và ghi nhật ký hoạt động.
Xem mục Nút bấm và chức năng.

#### Yêu cầu đánh giá: Người dùng nội bộ có quyền gì đối với bản ghi đánh giá?
Cách hỏi khác: Người dùng nội bộ được làm gì?; Quyền của người dùng nội bộ là gì?
Người dùng nội bộ có quyền xem, tạo và chỉnh sửa các bản ghi đánh giá.
Xem mục Phân quyền.

#### Yêu cầu đánh giá: Các trường nào được hệ thống tự động điền khi tạo mới?
Cách hỏi khác: Những trường nào tự động điền?; Hệ thống tự điền những gì khi tạo mới?
Hệ thống tự điền các trường Tác giả, Đánh giá, Nhân viên đánh giá và Người nhận. Xem mục Giá trị tự động điền.

#### Yêu cầu đánh giá: Nút Send thực hiện những hành động gì?
Cách hỏi khác: Nút Send có tác dụng gì?; Khi nhấn Send thì hệ thống làm gì?
Hệ thống lấy nội dung và tiêu đề từ chứng từ đánh giá liên quan để gửi thông báo qua email cho các đối tác nhận được. Hệ thống ghi lại nội dung thông báo vào nhật ký hoạt động và hiển thị lại giao diện chứng từ đánh giá. Xem mục Nút bấm và chức năng.

#### Yêu cầu đánh giá: Ai có quyền tạo và chỉnh sửa bản ghi đánh giá?
Cách hỏi khác: Ai được phép tạo và sửa đánh giá?; Quyền hạn của người dùng nội bộ là gì?
Người dùng thuộc nhóm Người dùng nội bộ có quyền xem, tạo và chỉnh sửa các bản ghi đánh giá. Xem mục Phân quyền.

#### Yêu cầu đánh giá: Dữ liệu của nút Send được lấy từ đâu?
Cách hỏi khác: Nội dung và tiêu đề của thông báo lấy từ đâu?; Nút Send lấy dữ liệu từ đâu?
Nội dung và tiêu đề được lấy từ chứng từ đánh giá. Xem mục Nút bấm và chức năng.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng
Không có.

### Yêu cầu đánh giá
Để tạo chứng từ Yêu cầu đánh giá, người dùng cần khai báo các danh mục sau:
*   Đánh giá
*   Tác giả
*   Nhân viên đánh giá

Các trường bắt buộc phải nhập khi tạo chứng từ:
*   Tác giả
*   Người nhận

## Quy trình

Chứng từ không có trường trạng thái.

Các bước chính của chức năng:
1. Tạo yêu cầu đánh giá mới.
2. Nhấn nút Send để gửi yêu cầu.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Gửi yêu cầu
1. Nhấn nút Send.
2. Hệ thống yêu cầu nhập các trường bắt buộc sau:
   - Tác giả
   - Người nhận
3. Sau khi hoàn tất, hệ thống gửi yêu cầu.

> **Lưu ý:** Các trường **Tác giả** và **Người nhận** là bắt buộc phải nhập trước khi gửi.

Kết quả: Yêu cầu được gửi đi.

## Kịch bản minh họa

Người dùng tạo một Yêu cầu đánh giá mới với các thông tin cần thiết. Sau đó, người dùng nhấn nút Send để gửi yêu cầu.

Hệ thống thực hiện các bước sau:
1. Hệ thống lấy nội dung và tiêu đề từ chứng từ đánh giá liên quan.
2. Hệ thống gửi thông báo qua email cho các đối tác nhận được.
3. Hệ thống ghi lại nội dung thông báo vào nhật ký hoạt động.
4. Hệ thống hiển thị lại giao diện chứng từ đánh giá.

Kết quả:
- Hệ thống sinh thông báo ở trạng thái đã gửi.
- Hệ thống ghi nhật ký hoạt động.
- Hệ thống gửi email thông báo.
- Bút toán Nợ/Có được ghi nhận theo trường cấu hình.

Ví dụ minh họa:
Người dùng tạo yêu cầu đánh giá với tiêu đề "Đánh giá chất lượng sản phẩm A" và nội dung "Yêu cầu đối tác kiểm tra độ bền sản phẩm". Khi nhấn nút Send, hệ thống lấy tiêu đề và nội dung này để gửi email cho đối tác. Hệ thống ghi lại nội dung thông báo vào nhật ký hoạt động và tạo thông báo với trạng thái đã gửi. Bút toán được ghi nhận dựa trên các tài khoản được thiết lập trong cấu hình.

> **Lưu ý:** Hành động này không thể hoàn tác.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (5 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Đánh giá | Appraisal Id | Chọn đánh giá cho nội dung này. | Tùy chỉnh Xboss |
| Nội dung người dùng | User Contents | Nhập nội dung đánh giá chi tiết. | Tùy chỉnh Xboss |
| Tác giả | Author | Chọn tác giả viết nội dung. | Tùy chỉnh Xboss |
| Nhân viên đánh giá | Appraisal Employee | Nhân viên đánh giá được chọn. | Tùy chỉnh Xboss |
| Người nhận | Recipients | Chọn danh sách người nhận. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Đánh giá | Người dùng nhập | tự điền lúc tạo mới | Luôn bắt buộc | Luôn sửa được |
| Nội dung người dùng | Người dùng nhập | - | - | Luôn sửa được |
| Tác giả | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Luôn sửa được |
| Nhân viên đánh giá | Người dùng nhập | tự điền lúc tạo mới | - | Luôn sửa được |
| Người nhận | Người dùng nhập | tự điền lúc tạo mới | Luôn bắt buộc | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Tác giả: mặc định tính lúc tạo mới [Code]
- Đánh giá: tự điền lúc tạo mới
- Nhân viên đánh giá: tự điền lúc tạo mới
- Người nhận: tự điền lúc tạo mới

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Send | luôn hiện | - | Tùy chỉnh Xboss | có |

#### Send
- Kích hoạt: nút Send trên Yêu cầu đánh giá
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống lấy nội dung và tiêu đề từ chứng từ đánh giá liên quan.
  2. Hệ thống gửi thông báo qua email cho các đối tác nhận được.
  3. Hệ thống ghi lại nội dung thông báo vào nhật ký hoạt động.
  4. Hệ thống hiển thị lại giao diện chứng từ đánh giá.
- Dữ liệu tự lấy: nội dung và tiêu đề lấy từ chứng từ đánh giá
- Kết quả: không có thay đổi giá trị trường; sinh thông báo ở trạng thái đã gửi; bút toán Nợ/Có theo ghi theo trường cấu hình, không tự điền số tài khoản
- Tác động phụ: ghi nhật ký hoạt động; gửi email thông báo
- Hoàn tác: không hoàn tác được

## Công thức tính

Không có công thức tính riêng.

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

Không có quy tắc chặn riêng được khai báo bằng ràng buộc hay thông báo lỗi trong code.

## Sửa và xóa theo trạng thái

Mức tin cậy: [?]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Cho phép sửa | Cho phép xóa |
| :--- | :--- | :--- | :--- |
| - | - | - | - |

Chi tiết điều kiện:
- Chưa xác định [?] khi nào có thể thêm hoặc xóa.
- Chưa xác định [?] chứng từ được xóa ở trạng thái nào.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

không có

## Liên kết phân hệ khác

Không có phát sinh sang phân hệ khác trong dữ kiện.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| user | có | có | có | - |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Người dùng nội bộ có quyền xem, tạo và chỉnh sửa các bản ghi đánh giá.

Quy tắc lọc bản ghi hiện chưa có quy định cụ thể [?]. Hệ thống kiểm tra quyền truy cập dựa trên nhóm người dùng và các quyền được gán cho nhóm đó. Đối với dữ liệu đa công ty, hệ thống không có trường công ty trên mẫu dữ liệu và chưa có quy tắc lọc theo công ty [?].

Các nút chức năng và menu không bị ẩn theo nhóm [?]. Một số chức năng được thực thi vượt phân quyền bao gồm: lấy người nhận, tính toán tiêu đề và tính toán nội dung.

Vai trò Người dùng nội bộ có quyền xem, tạo và chỉnh sửa bản ghi đánh giá. Các quyền khác chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-115 | Hệ thống tự động gán mẫu thư gửi yêu cầu đánh giá dựa trên mối quan hệ giữa người quản lý và nhân viên. | Hệ thống sử dụng tham chiếu cứng để gán mẫu thư theo vai trò người gửi và người nhận trong quy trình đánh giá. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/request_appraisal.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |
| HT-NS-116 | Hệ thống sử dụng quyền hệ thống để tìm hoặc tạo mới đối tác khi địa chỉ email công việc của nhân viên không có trong hệ thống. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/request_appraisal.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là cấu hình hệ thống cần thiết cho quy trình tạo đối tác tự động. |
| HT-NS-117 | Hệ thống sử dụng quyền hệ thống để lấy dữ liệu từ mẫu đánh giá và hiển thị nội dung cho người dùng. | Việc sử dụng quyền hệ thống đảm bảo người dùng có thể xem được nội dung mẫu đánh giá dù không có quyền truy cập trực tiếp vào các trường dữ liệu. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/request_appraisal.md#chuỗi-hàm-và-ghi-đè) | giữ nguyên |
| HT-NS-118 | Hệ thống sử dụng quyền hệ thống để hiển thị nội dung mẫu của yêu cầu đánh giá. | Việc sử dụng quyền hệ thống là cần thiết để truy cập dữ liệu của người dùng khác khi gửi yêu cầu đánh giá. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/request_appraisal.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi chuẩn để đảm bảo người gửi yêu cầu có thể truy cập dữ liệu cần thiết. |
| HT-NS-119 | Trường Đánh giá không xuất hiện trên giao diện người dùng. | Việc thiếu hiển thị này có thể do trường này chỉ dùng cho mục đích xử lý nội bộ hoặc chưa được đưa vào giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/request_appraisal.md#trường) | cần hỏi khách |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/request_appraisal.md](../../_tech/nhan_su_luong/request_appraisal.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
