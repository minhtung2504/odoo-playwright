---
title: job.cost.group
linh_vuc: Dự án & Thi công
loai: chung_tu
model: job.cost.group
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# job.cost.group

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Nhóm chi phí công việc là danh mục để thiết lập thông tin chi phí.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): không có
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### job.cost.group: Nhóm chi phí công việc: Người dùng thuộc nhóm Kế toán phân tích có quyền gì?
Cách hỏi khác: Quyền của kế toán phân tích; Quyền hạn nhóm kế toán
Người dùng thuộc nhóm Kế toán phân tích có quyền xem, tạo, sửa và xóa dữ liệu nhóm chi phí công việc. Xem mục Phân quyền.

#### job.cost.group: Nhóm chi phí công việc: Người dùng cơ bản có quyền gì đối với nhóm chi phí công việc?
Cách hỏi khác: Quyền của người dùng cơ bản; Người dùng cơ bản xem được gì
Người dùng cơ bản chỉ có quyền xem. Xem mục Phân quyền.

#### job.cost.group: Nhóm chi phí công việc: Trường Active có tự động điền giá trị không?
Cách hỏi khác: Giá trị mặc định của Active; Active tự điền gì
Trường Active mặc định là True khi tạo mới. Xem mục Giá trị tự động điền.

#### job.cost.group: Nhóm chi phí công việc: Tại sao không thể chỉnh sửa trường Reference?
Cách hỏi khác: Khóa trường Reference; Không sửa được Reference
Chưa xác định [?].
Xem mục Các trường.

#### job.cost.group.auto_fill: Trường Active tự động điền giá trị gì khi tạo mới?
Cách hỏi khác: giá trị mặc định của Active; trường Active tự động điền gì?
Trường Active mặc định là True khi tạo mới. Xem mục Giá trị tự động điền.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập đường dẫn Invoicing ‣ Configuration ‣ Analytic Accounting ‣ Job Cost Groups để thiết lập các thông tin cần thiết.

Người dùng cần khai báo các thông tin sau:
*   Reference
*   Name
*   Company (chọn từ danh mục có sẵn)

Hệ thống không có cấu hình tham số cần bật trước khi sử dụng.
Hệ thống không có quy định về cách cấp số chứng từ.

## Quy trình

Chứng từ không có trường trạng thái.

Các bước chính của chức năng:
- [?] chưa xác định.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
1. Truy cập menu Job Cost Groups.
2. Nhấn nút tạo mới.
3. Nhập thông tin vào các trường Reference và Name.
4. Nhấn nút lưu.
Kết quả: Hệ thống tạo mới bản ghi trong danh sách.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản 1
Chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (5 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Active | Active | Kích hoạt hoặc vô hiệu hóa bản ghi. | Tùy chỉnh Xboss |
| Reference | Reference | Mã tham chiếu của bản ghi. | Tùy chỉnh Xboss |
| Name | Name | Tên của bản ghi. | Tùy chỉnh Xboss |
| Cost Items | Cost Items | Danh sách các hạng mục chi phí. | Tùy chỉnh Xboss |
| Company | Company | Chọn công ty quản lý bản ghi. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Active | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Reference | Người dùng nhập | - | Luôn bắt buộc | Khóa khi luôn khóa trên một số màn hình |
| Name | Người dùng nhập | - | Luôn bắt buộc | Khóa khi luôn khóa trên một số màn hình |
| Cost Items | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Company | Người dùng nhập | - | - | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Active: mặc định True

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
| Reference | Khóa khi luôn khóa trên một số màn hình | - |
| Name | Khóa khi luôn khóa trên một số màn hình | - |
| Cost Items | Khóa khi luôn khóa trên một số màn hình | - |

Chi tiết điều kiện:
- Việc thêm hoặc xóa dữ liệu chưa xác định [?].
- Việc xóa chứng từ chưa xác định [?].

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
| Analytic Accounting | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Kế toán phân tích có quyền xem, tạo, sửa và xóa dữ liệu nhóm chi phí công việc. Người dùng cơ bản chỉ có quyền xem.

Quy tắc lọc bản ghi áp dụng cho mọi người dựa trên cấu hình đa công ty vì mẫu dữ liệu có trường công ty và hệ thống có quy tắc lọc theo công ty. Các quyền truy cập mẫu dữ liệu được gộp theo nhóm; người dùng cần thỏa mãn đồng thời các quy tắc toàn cục và ít nhất một quy tắc nhóm.

Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Hệ thống có chức năng chạy quyền hệ thống để vượt phân quyền khi cần thiết. Vai trò cụ thể của từng nhóm người dùng chưa xác định [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Cost Items | Danh sách dòng con của chứng từ | - |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-DA-036 | Trường Công ty không xuất hiện trên bất kỳ giao diện nào. | - | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/job_cost_group.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho lọc dữ liệu hoặc xử lý nội bộ. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/du_an_thi_cong/job_cost_group.md](../../_tech/du_an_thi_cong/job_cost_group.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
