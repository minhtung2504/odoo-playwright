---
title: job.cost.summary
linh_vuc: Dự án & Thi công
loai: chung_tu
model: job.cost.summary
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# job.cost.summary

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ tổng hợp chi phí công việc
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Xem tổng hợp chi phí công việc, xem danh sách loại chi phí và xem chi tiết từng khoản mục chi phí
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### job.cost.summary: Tổng hợp chi phí công việc: Trường Loại hiển thị được lấy từ đâu?
Cách hỏi khác: loại hiển thị tự động điền từ đâu?; trường loại hiển thị có sửa được không?
Trường Loại hiển thị mặc định tính lúc tạo mới.
Xem mục Giá trị tự động điền.

## Cấu hình trước khi dùng

Mở chứng từ tại: không có.
Danh mục cần khai báo trước: Job Cost Sheet.
Tham số cần bật: không có.
Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ không có trường trạng thái.

Các bước chính của chức năng:
- Xem tổng hợp chi phí của công việc.
- Xem danh sách các loại chi phí và số tiền tương ứng.
- Xem chi tiết từng khoản mục chi phí trong công việc.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
Chưa xác định [?]

## Kịch bản minh họa

Người dùng xem tổng hợp chi phí của công việc để nắm bắt các loại chi phí và số tiền tương ứng.

1. Truy cập vào công việc để xem tổng hợp chi phí.
2. Hệ thống hiển thị danh sách các loại chi phí và số tiền tương ứng.
3. Người dùng xem chi tiết từng khoản mục chi phí trong công việc.

Số liệu minh họa:
- Tổng chi phí: 1.000.000 VNĐ.
- Loại chi phí A: 600.000 VNĐ.
- Loại chi phí B: 400.000 VNĐ.

Hệ thống tự điền các trường liên quan đến tổng chi phí và danh sách loại chi phí dựa trên các khoản mục chi phí có trong công việc.

Chứng từ được sinh: Chưa xác định [?].
Bút toán Nợ/Có: Chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (5 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Loại hiển thị | Display Type | - | Tùy chỉnh Xboss |
| Job Cost Sheet | Job Cost Sheet | Chọn bảng tính giá thành cho công việc. | Tùy chỉnh Xboss |
| Mô tả | Description | Nhập mô tả cho mục này. | Tùy chỉnh Xboss |
| Total Cost | Total Cost | Xem tổng chi phí của mục này. | Tùy chỉnh Xboss |
| Section Total | Section Total | Xem tổng chi phí của phần này. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Loại hiển thị | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Job Cost Sheet | Người dùng nhập | - | - | Luôn sửa được |
| Mô tả | Người dùng nhập | - | - | Luôn sửa được |
| Total Cost | Người dùng nhập | - | - | Luôn sửa được |
| Section Total | Người dùng nhập | - | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Loại hiển thị:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Line Note | Ghi chú dòng |
| Line Section | Phần dòng |

## Giá trị tự động điền

Lúc tạo mới:
- Loại hiển thị: mặc định tính lúc tạo mới [Code]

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

Mức tin cậy: [?]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Cho phép sửa | Cho phép xóa |
| :--- | :--- | :--- | :--- |
| - | - | - | - |

Thêm và xóa chứng từ
Chưa xác định [?] khi nào có thể thêm hoặc xóa chứng từ.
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
| user | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Người dùng nội bộ có quyền Xem, Tạo, Sửa và Xóa đối với bản ghi Tổng hợp chi phí công việc.

Quy tắc lọc bản ghi hiện chưa có quy định cụ thể [?]. Hệ thống kiểm tra quyền truy cập dựa trên sự kết hợp giữa quyền của mẫu dữ liệu và các quy tắc lọc. Trong trường hợp có nhiều công ty, hệ thống không có trường Công ty trên mẫu dữ liệu và chưa có quy tắc lọc theo công ty [?].

Các nút và menu không bị ẩn theo nhóm. Hệ thống không có chức năng chạy vượt phân quyền [?]. Vai trò của người dùng thuộc nhóm Người dùng nội bộ chưa được xác định cụ thể [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-DA-037 | Trường Loại hiển thị không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/job_cost_summary.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các chức năng bổ sung trong tương lai. |
| HT-DA-038 | Trường Job Cost Sheet không xuất hiện trên giao diện người dùng. | - | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/job_cost_summary.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho mục đích nội bộ hoặc chưa được gán vào giao diện. |
| HT-DA-039 | Trường Mô tả không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/job_cost_summary.md#trường) | Giữ nguyên. |
| HT-DA-040 | Trường Tổng chi phí không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/job_cost_summary.md#trường) | cần hỏi khách |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/du_an_thi_cong/job_cost_summary.md](../../_tech/du_an_thi_cong/job_cost_summary.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
