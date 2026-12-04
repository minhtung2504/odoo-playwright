---
title: company.property
linh_vuc: Dự án & Thi công
loai: chung_tu
model: company.property
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# company.property

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Cấu hình các thuộc tính của công ty và các thông số cấu hình liên quan đến tài sản hoặc đặc tính doanh nghiệp.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Thiết lập các thuộc tính của công ty và quản lý các thông số cấu hình liên quan đến tài sản hoặc đặc tính doanh nghiệp.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### company.property: Khi tạo mới chứng từ, các trường nào được hệ thống tự động điền giá trị mặc định?
Cách hỏi khác: Những trường nào tự động điền khi tạo mới; Các trường mặc định khi tạo mới
Hệ thống tự động điền các trường sau: Thông báo sinh nhật nhân viên (False), Action Report Assess Applicant Result (tính lúc tạo mới), Blanket Order Agreement Type (tính lúc tạo mới), Cho phép cập nhật kế hoạch cũ (False) và Deliverable Dashboard Validation Percentage (90). Xem mục Giá trị tự động điền.

#### company.property: Tôi có thể xóa chứng từ này ở trạng thái nào?
Cách hỏi khác: Xóa chứng từ này khi nào; Điều kiện xóa chứng từ
Chưa xác định [?]. Xem mục Sửa và xóa theo trạng thái.

#### company.property: Thuộc tính công ty: Các trường nào tự động điền giá trị mặc định khi tạo mới?
Cách hỏi khác: giá trị mặc định khi tạo mới; trường tự động điền
Hệ thống tự động điền các trường sau: Thông báo sinh nhật nhân viên mặc định là False, Cho phép cập nhật kế hoạch cũ mặc định là False, Deliverable Dashboard Validation Percentage mặc định là 90. Các trường Action Report Assess Applicant Result và Blanket Order Agreement Type được tính lúc tạo mới. Xem mục Giá trị tự động điền.

#### company.property: Thuộc tính công ty: Trường Deliverable Dashboard Validation Percentage mặc định là bao nhiêu?
Cách hỏi khác: giá trị mặc định của Deliverable Dashboard Validation Percentage
Trường này mặc định là 90 khi tạo mới. Xem mục Giá trị tự động điền.

#### company.property: Thuộc tính công ty: Trường Thông báo sinh nhật nhân viên mặc định là gì?
Cách hỏi khác: mặc định của Thông báo sinh nhật nhân viên
Trường này mặc định là False khi tạo mới. Xem mục Giá trị tự động điền.

#### company.property: Thuộc tính công ty: Các trường nào được hệ thống tự động tính toán khi tạo mới?
Cách hỏi khác: trường tự động tính toán; tính toán lúc tạo mới
Hệ thống tự động tính các trường Action Report Assess Applicant Result và Blanket Order Agreement Type lúc tạo mới. Xem mục Giá trị tự động điền.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập đường dẫn: Cài đặt ‣ Kỹ thuật ‣ Tham số ‣ Thuộc tính Công ty.

Người dùng cần khai báo các danh mục sau:
* Công ty
* Incoming Workspace
* Outgoing Workspace
* Internal Workspace
* Chairman Outgoing Workspace
* Company Outgoing Workspace
* Sent Task Project
* Sent Task Creator
* Action Report Assess Applicant Result
* Blanket Order Agreement Type
* Blanket Order Operation Type
* Deliverable Dashboard Default Project

Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ này không có trường trạng thái.

Các bước chính của chức năng:
- Thiết lập các thuộc tính của công ty.
- Quản lý các thông số cấu hình liên quan đến tài sản hoặc đặc tính doanh nghiệp.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
1. Truy cập menu Company Properties.
2. Thực hiện tạo mới chứng từ.
3. Nhập các thông tin cần thiết vào các trường bắt buộc.
4. Lưu chứng từ.

Kết quả: Hệ thống tạo mới chứng từ thành công.

## Kịch bản minh họa

Người dùng thực hiện thiết lập các thuộc tính của công ty để quản lý các thông số cấu hình liên quan đến tài sản hoặc đặc tính doanh nghiệp.

1. Người dùng nhập các thông tin thuộc tính của công ty vào hệ thống.
2. Hệ thống lưu trữ các thông số cấu hình.

Số liệu minh họa:
- Tên thuộc tính: Tài sản cố định [?]
- Giá trị thuộc tính: [?]

Trạng thái:
Chứng từ này không có trường trạng thái.

Chứng từ được sinh:
Không có chứng từ được sinh.

Bút toán:
Không có bút toán phát sinh.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (28 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Công ty | Company | Chọn công ty quản lý dữ liệu. | Tùy chỉnh Xboss |
| Không nhận thông báo thí nghiệm vật liệu | Disable material test notifications | Tắt thông báo thí nghiệm vật liệu. | Tùy chỉnh Xboss |
| Các dự án ngoại lệ (vẫn nhận thông báo thí nghiệm vật liệu) | Material test notification exception projects | Chọn các dự án ngoại lệ vẫn nhận thông báo thí nghiệm vật liệu. | Tùy chỉnh Xboss |
| Không nhận thông báo thí nghiệm công việc | Disable work test notifications | - | Tùy chỉnh Xboss |
| Các dự án ngoại lệ (vẫn nhận thông báo thí nghiệm công việc) | Work test notification exception projects | Chọn các dự án ngoại lệ vẫn nhận thông báo thí nghiệm công việc. | Tùy chỉnh Xboss |
| Thông báo sinh nhật nhân viên | Notify Employee Birthday | Gửi thông báo sinh nhật nhân viên cho quản lý nhân sự. | Tùy chỉnh Xboss |
| HR Managers | HR Managers | Chọn danh sách quản lý nhân sự. | Tùy chỉnh Xboss |
| MySign Group Name | MySign Group Name | - | Tùy chỉnh Xboss |
| MySign Group ID | MySign Group ID | - | Tùy chỉnh Xboss |
| MySign Group ISDN | MySign Group ISDN | - | Tùy chỉnh Xboss |
| MySign Group Tax Code | MySign Group Tax Code | - | Tùy chỉnh Xboss |
| Root Workspace Data | Root Workspace Data | - | Tùy chỉnh Xboss |
| Incoming Workspace | Incoming Workspace | - | Tùy chỉnh Xboss |
| Outgoing Workspace | Outgoing Workspace | - | Tùy chỉnh Xboss |
| Internal Workspace | Internal Workspace | - | Tùy chỉnh Xboss |
| Chairman Outgoing Workspace | Chairman Outgoing Workspace | - | Tùy chỉnh Xboss |
| Company Outgoing Workspace | Company Outgoing Workspace | - | Tùy chỉnh Xboss |
| Documentary Sent Task Data | Documentary Sent Task Data | - | Tùy chỉnh Xboss |
| Sent Task Project | Sent Task Project | - | Tùy chỉnh Xboss |
| Sent Task Creator | Sent Task Creator | - | Tùy chỉnh Xboss |
| Sent Task Report To | Sent Task Report To | - | Tùy chỉnh Xboss |
| Action Report Assess Applicant Result | Action Report Assess Applicant Result | - | Tùy chỉnh Xboss |
| Blanket Order Agreement Type | Blanket Order Agreement Type | - | Tùy chỉnh Xboss |
| Blanket Order Operation Type | Blanket Order Operation Type | - | Tùy chỉnh Xboss |
| CDI Clearing Accounts | CDI Clearing Accounts | Chọn các tài khoản đối ứng để giữ giá trị hóa đơn trước khi chuyển. | Tùy chỉnh Xboss |
| Cho phép cập nhật kế hoạch cũ | Allow Updating Past Plan | Cho phép cập nhật kế hoạch kiểm toán cũ. | Tùy chỉnh Xboss |
| Deliverable Dashboard Default Project | Deliverable Dashboard Default Project | Chọn dự án mặc định khi mở báo cáo S-Curve. | Tùy chỉnh Xboss |
| Deliverable Dashboard Validation Percentage | Deliverable Dashboard Validation Percentage | Thiết lập ngưỡng cảnh báo tiến độ báo cáo S-Curve. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Công ty | Hệ thống điền | - | - | Không sửa tay |
| Không nhận thông báo thí nghiệm vật liệu | Người dùng nhập | - | - | Luôn sửa được |
| Các dự án ngoại lệ (vẫn nhận thông báo thí nghiệm vật liệu) | Người dùng nhập | - | - | Luôn sửa được |
| Không nhận thông báo thí nghiệm công việc | Người dùng nhập | - | - | Luôn sửa được |
| Các dự án ngoại lệ (vẫn nhận thông báo thí nghiệm công việc) | Người dùng nhập | - | - | Luôn sửa được |
| Thông báo sinh nhật nhân viên | Người dùng nhập | mặc định False | - | Luôn sửa được |
| HR Managers | Người dùng nhập | - | - | Luôn sửa được |
| MySign Group Name | Người dùng nhập | - | - | Luôn sửa được |
| MySign Group ID | Người dùng nhập | - | - | Luôn sửa được |
| MySign Group ISDN | Người dùng nhập | - | - | Luôn sửa được |
| MySign Group Tax Code | Người dùng nhập | - | - | Luôn sửa được |
| Root Workspace Data | Người dùng nhập | - | - | Luôn sửa được |
| Incoming Workspace | Người dùng nhập | - | - | Luôn sửa được |
| Outgoing Workspace | Người dùng nhập | - | - | Luôn sửa được |
| Internal Workspace | Người dùng nhập | - | - | Luôn sửa được |
| Chairman Outgoing Workspace | Người dùng nhập | - | - | Luôn sửa được |
| Company Outgoing Workspace | Người dùng nhập | - | - | Luôn sửa được |
| Documentary Sent Task Data | Người dùng nhập | - | - | Luôn sửa được |
| Sent Task Project | Người dùng nhập | - | - | Luôn sửa được |
| Sent Task Creator | Người dùng nhập | - | - | Luôn sửa được |
| Sent Task Report To | Người dùng nhập | - | - | Luôn sửa được |
| Action Report Assess Applicant Result | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Blanket Order Agreement Type | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Blanket Order Operation Type | Người dùng nhập | - | - | Luôn sửa được |
| CDI Clearing Accounts | Người dùng nhập | - | - | Luôn sửa được |
| Cho phép cập nhật kế hoạch cũ | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Deliverable Dashboard Default Project | Người dùng nhập | - | - | Luôn sửa được |
| Deliverable Dashboard Validation Percentage | Người dùng nhập | mặc định 90 | - | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Thông báo sinh nhật nhân viên: mặc định False
- Action Report Assess Applicant Result: mặc định tính lúc tạo mới [Code]
- Blanket Order Agreement Type: mặc định tính lúc tạo mới [Code]
- Cho phép cập nhật kế hoạch cũ: mặc định False
- Deliverable Dashboard Validation Percentage: mặc định 90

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
| Công ty | - | Không sửa tay |

Chi tiết điều kiện:
- Không có dữ kiện về việc thêm hoặc xóa được khi nào. [?]
- Không có dữ kiện về việc xóa chứng từ được ở trạng thái nào. [?]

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
| Access Rights | có | có | - | - |
| - | có | - | - | - |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn nếu mẫu dữ liệu có trường Công ty và hệ thống áp dụng quy tắc lọc theo công ty. Quyền truy cập được gộp từ quyền mẫu dữ liệu và quyền nhóm; các quy tắc toàn cục phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện. Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Hệ thống có chức năng chạy quyền hệ thống để thực hiện các tác vụ vượt phân quyền. Vai trò Quản trị viên ERP có quyền Đọc và Ghi đối với thuộc tính công ty [Code]. Người dùng thông thường có quyền Đọc đối với thuộc tính công ty [Code]. Các quy tắc lọc bản ghi cụ thể chưa xác định [?]. Các nút giới hạn nhóm chưa xác định [?]. Các chức năng chạy quyền hệ thống chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-MD-001 | Trường Thông báo sinh nhật nhân viên không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến chức năng nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/master_data/company_property.md#trường) | Giữ nguyên vì trường này không có trên view nào. |
| HT-MD-002 | Trường Quản lý nhân sự không xuất hiện trên bất kỳ giao diện nào. | - | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/master_data/company_property.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các logic xử lý ngầm hoặc báo cáo. |
| HT-MD-003 | Trường Dữ liệu không gian làm việc gốc không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/master_data/company_property.md#trường) | Giữ nguyên vì trường này được định nghĩa để phục vụ các trường liên quan đến không gian làm việc nhưng không hiển thị trên giao diện. |
| HT-MD-004 | Trường Loại đơn hàng khung được định nghĩa nhưng không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ vì trường này không được hiển thị. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/master_data/company_property.md#trường) | Giữ nguyên vì trường này không có trên view nào. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/master_data/company_property.md](../../_tech/master_data/company_property.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
