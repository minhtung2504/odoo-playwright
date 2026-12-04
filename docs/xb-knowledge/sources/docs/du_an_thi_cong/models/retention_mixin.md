---
title: retention.mixin
linh_vuc: Dự án & Thi công
loai: chung_tu
model: retention.mixin
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# retention.mixin

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): không có
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): không có
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): Lưu chứng từ khi có thông báo lỗi hệ thống báo rằng không thể xóa vì đã bị kế thừa bởi bản ghi khác
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### retention.mixin: Chứng từ giữ lại: Khi tạo mới hệ thống tự điền những gì?
Cách hỏi khác: Giá trị mặc định khi tạo mới; các trường tự động điền
Hệ thống tự động điền các giá trị sau: Loại là Tỷ lệ, Thứ tự là 10 và Có thể xóa là True.
Xem mục Giá trị tự động điền.

#### retention.mixin: Retention: Các trường nào được tự động điền khi tạo mới?
Cách hỏi khác: Các trường mặc định khi tạo mới là gì?; Hệ thống tự điền gì khi tạo mới?
Hệ thống tự điền Loại là Tỷ lệ, Thứ tự là 10 và Có thể xóa là True. Xem mục Giá trị tự động điền.

## Cấu hình trước khi dùng

Mức tin cậy: [?]

### Cấu hình trước khi dùng

Không có.

## Quy trình

Chứng từ không có trường trạng thái.

Các bước chính của chức năng:
- [?] chưa xác định.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
Chưa xác định [?]

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản 1
Chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (13 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Sản phẩm | Product | Chọn sản phẩm. | Tùy chỉnh Xboss |
| Tỷ lệ | Percentage | Nhập tỷ lệ. | Tùy chỉnh Xboss |
| Loại | Type | Chọn loại. | Tùy chỉnh Xboss |
| Thứ tự | Sequence | Nhập thứ tự. | Tùy chỉnh Xboss |
| Mô tả | Description | Nhập mô tả. | Tùy chỉnh Xboss |
| Tiền tệ | Currency Id | Chọn tiền tệ. | Tùy chỉnh Xboss |
| Công ty | Company Id | Chọn công ty. | Tùy chỉnh Xboss |
| Sổ nhật ký | Journal Id | Chọn sổ nhật ký. | Tùy chỉnh Xboss |
| Giá trị kế hoạch | Planned Amount | Nhập giá trị kế hoạch. | Tùy chỉnh Xboss |
| Tổng giá trị | Amount Total | Nhập tổng giá trị. | Tùy chỉnh Xboss |
| Giá trị giữ thực tế | Actual Amount | Nhập giá trị thực tế. | Tùy chỉnh Xboss |
| Giá trị đã thanh toán | Amount Paid | Nhập giá trị đã thanh toán. | Tùy chỉnh Xboss |
| Có thể xóa | Can Delete | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Sản phẩm | Người dùng nhập | - | - | Luôn sửa được |
| Tỷ lệ | Người dùng nhập | - | - | Luôn sửa được |
| Loại | Người dùng nhập | mặc định Tỷ lệ | - | Luôn sửa được |
| Thứ tự | Người dùng nhập | mặc định 10 | - | Luôn sửa được |
| Mô tả | Tự tính | tự tính từ Sổ nhật ký (có lưu) | - | Luôn sửa được |
| Tiền tệ | Người dùng nhập | - | - | Luôn sửa được |
| Công ty | Người dùng nhập | - | - | Luôn sửa được |
| Sổ nhật ký | Người dùng nhập | - | Luôn bắt buộc trên màn hình | Luôn sửa được |
| Giá trị kế hoạch | Người dùng nhập | - | - | Luôn sửa được |
| Tổng giá trị | Người dùng nhập | - | - | Luôn sửa được |
| Giá trị giữ thực tế | Người dùng nhập | - | - | Luôn sửa được |
| Giá trị đã thanh toán | Người dùng nhập | - | - | Luôn sửa được |
| Có thể xóa | Người dùng nhập | mặc định True | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Loại:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Tỷ lệ | Tính toán dựa trên tỷ lệ phần trăm |
| Giá trị cố định | Tính toán dựa trên giá trị cố định |

## Giá trị tự động điền

Lúc tạo mới:
- Loại: mặc định Tỷ lệ
- Thứ tự: mặc định 10
- Có thể xóa: mặc định True

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Mô tả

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
| Lưu | "You cannot delete this retention because it has been inherited by another record." | [?] |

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
| (không có dòng quyền riêng cho model này) | - | - | - | - |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn vì hệ thống có trường Công ty và quy tắc lọc theo công ty. Quyền truy cập được gộp từ quyền mẫu dữ liệu và quyền của nhóm. Quy tắc toàn cục yêu cầu thỏa mãn đồng thời tất cả điều kiện, trong khi quy tắc nhóm chỉ cần thỏa mãn một điều kiện. Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Hệ thống có chức năng chạy vượt phân quyền cho các tác vụ hệ thống. [?] Vai trò cụ thể của từng người dùng chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-DA-049 | Trường Sản phẩm chưa được hiển thị trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc nhập liệu cho trường Sản phẩm. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/retention_mixin.md#trường) | Giữ nguyên vì trường này có thể được sử dụng trong các view tùy chỉnh hoặc báo cáo. |
| HT-DA-050 | Trường Có thể xóa không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/retention_mixin.md#trường) | Giữ nguyên vì trường này chỉ dùng cho logic xử lý nội bộ. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/du_an_thi_cong/retention_mixin.md](../../_tech/du_an_thi_cong/retention_mixin.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
