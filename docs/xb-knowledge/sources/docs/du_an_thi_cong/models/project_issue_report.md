---
title: Thống kê vấn đề dự án
linh_vuc: Dự án & Thi công
loai: chung_tu
model: project.issue.report
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# Thống kê vấn đề dự án

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ này dùng để thống kê vấn đề dự án.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Nhập thông tin thống kê vấn đề dự án và lưu quản lý dữ liệu.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Thống kê vấn đề dự án: Tại sao không thể sửa số lượng vấn đề?
Cách hỏi khác: Không sửa được SL vấn đề; Tại sao không cho sửa số lượng?
Hệ thống không cho phép chỉnh sửa trường SL vấn đề. Trường này thuộc nhóm không sửa tay.
Xem mục Sửa và xóa theo trạng thái.

#### Thống kê vấn đề dự án: Tại sao không thể sửa dự án hoặc người được phân công?
Cách hỏi khác: Không sửa được dự án; Không sửa được người phân công?
Hệ thống không cho phép chỉnh sửa các trường Dự án và Phân công cho. Các trường này thuộc nhóm không sửa tay.
Xem mục Sửa và xóa theo trạng thái.

#### Thống kê vấn đề dự án: Tại sao không thể sửa các thông tin trung bình về thời gian?
Cách hỏi khác: Không sửa được thời gian trì hoãn; Không sửa được số giờ làm việc?
Hệ thống không cho phép chỉnh sửa các trường trung bình về số giờ làm việc và thời gian trì hoãn. Các trường này thuộc nhóm không sửa tay.
Xem mục Sửa và xóa theo trạng thái.

#### Thống kê vấn đề dự án: Tại sao không thể sửa số lượng email?
Cách hỏi khác: Không sửa được số email?
Hệ thống không cho phép chỉnh sửa trường # Emails. Trường này thuộc nhóm không sửa tay.
Xem mục Sửa và xóa theo trạng thái.

#### Thống kê vấn đề dự án: Tại sao không thể xóa hoặc thêm dữ liệu?
Cách hỏi khác: Làm sao để xóa chứng từ; Cách thêm dữ liệu?
Chưa đủ dữ liệu trong tài liệu [?].
Xem mục Sửa và xóa theo trạng thái.

#### Thống kê vấn đề dự án: Trường Dự án có tự động điền không?
Cách hỏi khác: Dự án tự lấy từ đâu?; Dự án có mặc định không?
Trường Dự án mặc định theo màn hình hoặc nút mở chứng từ.
Xem mục Giá trị tự động điền.

## Cấu hình trước khi dùng

Mở menu tại Project ‣ Reporting ‣ Issues Analysis.

Không có danh mục cần khai báo trước.

Không có tham số cần bật.

Không có cách cấp số chứng từ.

## Quy trình

Chứng từ này không có trường trạng thái.

Các bước chính của chức năng:
- Nhập thông tin thống kê vấn đề dự án.
- Lưu và quản lý dữ liệu thống kê.

## Hướng dẫn thao tác

Chưa xác định [?] các bước thực hiện và các trường bắt buộc cho tác vụ này do dữ kiện không cung cấp thông tin về nút, số chứng từ, trường bắt buộc và menu.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản thống kê vấn đề dự án cơ bản

1. Nhập thông tin thống kê vấn đề dự án.
2. Lưu và quản lý dữ liệu thống kê.

Chứng từ này không có trường trạng thái. Hệ thống không tự động điền trường nào. Không có chứng từ được sinh ra từ quy trình này. Không có bút toán Nợ/Có phát sinh.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (15 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Công ty | Company | Chọn công ty quản lý. | Tùy chỉnh Xboss |
| Ngày mở | Date of Opening | Ghi nhận ngày mở yêu cầu. | Tùy chỉnh Xboss |
| Ngày đóng | Date of Closing | Ghi nhận ngày đóng yêu cầu. | Tùy chỉnh Xboss |
| Cập nhật giai đoạn lần cuối | Last Stage Update | - | Tùy chỉnh Xboss |
| Giai đoạn | Stage | Chọn giai đoạn xử lý hiện tại. | Tùy chỉnh Xboss |
| SL vấn đề | # of Issues | Số lượng vấn đề phát hiện. | Tùy chỉnh Xboss |
| Trung bình số giờ làm việc để mở | Avg. Working Hours to Open | Trung bình số giờ làm việc để mở. | Tùy chỉnh Xboss |
| Trung bình số giờ làm việc để đóng | Avg. Working Hours to Close | Trung bình số giờ làm việc để đóng. | Tùy chỉnh Xboss |
| Trung bình thời gian trì hoãn để mở | Avg. Delay to Open | Trung bình số ngày trì hoãn để mở. | Tùy chỉnh Xboss |
| Trung bình thời gian trì hoãn để đóng | Avg. Delay to Close | Trung bình số ngày trì hoãn để đóng. | Tùy chỉnh Xboss |
| Mức độ ưu tiên | Priority | Chọn mức độ ưu tiên. | Tùy chỉnh Xboss |
| Dự án | Project | Chọn dự án liên quan. | Tùy chỉnh Xboss |
| Phân công cho | Assigned to | Người phụ trách xử lý. | Tùy chỉnh Xboss |
| Liên hệ | Contact | Liên hệ liên quan. | Tùy chỉnh Xboss |
| # Emails | # Emails | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Công ty | Hệ thống điền | - | - | Không sửa tay |
| Ngày mở | Hệ thống điền | - | - | Không sửa tay |
| Ngày đóng | Hệ thống điền | - | - | Không sửa tay |
| Cập nhật giai đoạn lần cuối | Hệ thống điền | - | - | Không sửa tay |
| Giai đoạn | Người dùng nhập | - | - | Luôn sửa được |
| SL vấn đề | Hệ thống điền | - | - | Không sửa tay |
| Trung bình số giờ làm việc để mở | Hệ thống điền | - | - | Không sửa tay |
| Trung bình số giờ làm việc để đóng | Hệ thống điền | - | - | Không sửa tay |
| Trung bình thời gian trì hoãn để mở | Hệ thống điền | - | - | Không sửa tay |
| Trung bình thời gian trì hoãn để đóng | Hệ thống điền | - | - | Không sửa tay |
| Mức độ ưu tiên | Người dùng nhập | - | - | Luôn sửa được |
| Dự án | Hệ thống điền | mặc định theo màn hình hoặc nút mở chứng từ | - | Không sửa tay |
| Phân công cho | Hệ thống điền | - | - | Không sửa tay |
| Liên hệ | Người dùng nhập | - | - | Luôn sửa được |
| # Emails | Hệ thống điền | - | - | Không sửa tay |

### Trường lựa chọn

Giá trị của Mức độ ưu tiên:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Thấp | Ưu tiên thấp |
| Bình thường | Bình thường |
| Cao | Ưu tiên cao |

## Giá trị tự động điền

Lúc tạo mới:
- Dự án: mặc định theo màn hình hoặc nút mở chứng từ

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|



## Công thức tính

Không có công thức tính riêng.

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

Không có quy tắc chặn riêng được khai báo bằng ràng buộc hay thông báo lỗi trong code.

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Công ty | Không sửa tay | Không |
| Ngày mở | Không sửa tay | Không |
| Ngày đóng | Không sửa tay | Không |
| Cập nhật giai đoạn lần cuối | Không sửa tay | Không |
| SL vấn đề | Không sửa tay | Không |
| Trung bình số giờ làm việc để mở | Không sửa tay | Không |
| Trung bình số giờ làm việc để đóng | Không sửa tay | Không |
| Trung bình thời gian trì hoãn để mở | Không sửa tay | Không |
| Trung bình thời gian trì hoãn để đóng | Không sửa tay | Không |
| Dự án | Không sửa tay | Không |
| Phân công cho | Không sửa tay | Không |
| # Emails | Không sửa tay | Không |

Thêm và xóa
Chưa xác định [?]

Xóa chứng từ
Chưa xác định [?]

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Không có phát sinh sang phân hệ khác trong dữ kiện.

## Báo cáo liên quan

Mở tại: không có
Ai xem được: không có
Tham số lọc: không có
Nguồn dữ liệu và điều kiện chọn dòng: không có
Định dạng: không có
Khổ giấy: không có
In nhiều bản ghi ra một tài liệu hay gộp: không có
Ngôn ngữ in: không có
Có lưu bản in thành tệp đính kèm không: không có

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Administrator | có | có | có | có |
| User | có | - | - | - |

Mức tin cậy: [Code]

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản lý dự án có quyền Đọc, Ghi, Tạo và Xóa bản ghi báo cáo lỗi dự án. Người dùng thuộc nhóm Người dùng dự án chỉ có quyền Đọc bản ghi báo cáo lỗi dự án.

Quy tắc lọc bản ghi áp dụng cho mọi người [?]. Hệ thống hỗ trợ đa công ty vì mẫu dữ liệu có trường công ty và có quy tắc lọc theo công ty. Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Chức năng chạy quyền hệ thống cho phép thực hiện các hành động vượt phân quyền.

Vai trò Quản lý dự án có quyền quản trị báo cáo lỗi dự án. Vai trò Người dùng dự án có quyền xem báo cáo lỗi dự án. Các quyền khác chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-DA-041 | Trường Ngày mở không xuất hiện trên bất kỳ giao diện nào. | Việc thiếu hiển thị không ảnh hưởng đến tính toán và dữ liệu hệ thống. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/project_issue_report.md#trường) | Giữ nguyên vì trường này được định nghĩa trong báo cáo và có thể được sử dụng cho mục đích nội bộ hoặc ẩn trong giao diện. |
| HT-DA-042 | Trường Cập nhật Giai đoạn cuối cùng không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy thông tin này trên báo cáo. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/project_issue_report.md#trường) | Giữ nguyên vì trường này được định nghĩa trong SQL View để phục vụ việc tính toán hoặc lọc dữ liệu. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/du_an_thi_cong/project_issue_report.md](../../_tech/du_an_thi_cong/project_issue_report.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
