---
title: extract.mixin
linh_vuc: -
loai: chung_tu
model: extract.mixin
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# extract.mixin

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): không có
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): No extract requested sang Waiting extraction, Waiting extraction sang An error occurred, An error occurred sang Completed flow
- [Trường và công thức chính](#công-thức-tính): Trạng thái xử lý trích xuất bằng Trạng thái trích xuất là đang chờ trích xuất; Hiển thị nút gửi bằng Có tệp đính kèm chính và Trạng thái trích xuất là không yêu cầu trích xuất và Trạng thái có thể trích xuất
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### extract.mixin: Trích xuất: Trạng thái xử lý trích xuất được xác định như thế nào?
Cách hỏi khác: Cách tính trạng thái xử lý trích xuất; Trạng thái xử lý trích xuất là gì?
Trạng thái xử lý trích xuất là True khi Trạng thái trích xuất là 'đang chờ trích xuất'. Ví dụ: Trạng thái trích xuất là 'đang chờ trích xuất' thì Trạng thái xử lý trích xuất là True. Xem mục Công thức tính.

#### extract.mixin: Trích xuất: Khi nào nút gửi được hiển thị?
Cách hỏi khác: Điều kiện hiện nút gửi; Làm sao để hiện nút gửi?
Nút gửi hiển thị khi có tệp đính kèm chính, Trạng thái trích xuất là 'không yêu cầu trích xuất' và Trạng thái có thể trích xuất là True. Ví dụ: Có tệp đính kèm chính, Trạng thái trích xuất là 'không yêu cầu trích xuất' và Trạng thái có thể trích xuất là True thì Hiển thị nút gửi là True. Xem mục Công thức tính.

#### extract.mixin: Trích xuất: Có thể sửa bản ghi ở trạng thái nào?
Cách hỏi khác: Sửa được ở trạng thái nào?; Cho phép sửa khi nào?
Người dùng có thể sửa bản ghi ở mọi trạng thái. Xem mục Sửa và xóa theo trạng thái.

#### extract.mixin: Trích xuất: Giá trị mặc định của Extract state khi tạo mới là gì?
Cách hỏi khác: Extract state mặc định là gì?; Khi tạo mới Extract state là gì?
Giá trị mặc định là No extract requested. Xem mục Giá trị tự động điền.

#### extract.mixin: Nút gửi hiển thị dựa trên điều kiện nào?
Cách hỏi khác: Khi nào hiện nút gửi; Điều kiện hiển thị nút gửi
Nút gửi hiển thị khi có tệp đính kèm chính, Trạng thái trích xuất là 'không yêu cầu trích xuất' và Trạng thái có thể trích xuất.
Ví dụ số liệu minh họa:
- Có tệp đính kèm chính, Trạng thái trích xuất là 'không yêu cầu trích xuất' và Trạng thái có thể trích xuất là True: Hiển thị nút gửi là True.
- Không có tệp đính kèm chính: Hiển thị nút gửi là False.
- Trạng thái trích xuất là 'đã trích xuất': Hiển thị nút gửi là False.
Xem mục Công thức tính.

#### extract.mixin: Có thể xóa chứng từ ở trạng thái nào?
Cách hỏi khác: Xóa được ở trạng thái nào; Cho phép xóa khi nào
Người dùng có thể xóa được ở mọi trạng thái.
Xem mục Sửa và xóa theo trạng thái.

#### extract.mixin: Trường Trạng thái trích xuất mặc định là gì khi tạo mới?
Cách hỏi khác: Giá trị mặc định của Trạng thái trích xuất; Khi tạo mới Trạng thái trích xuất là gì
Trường Trạng thái trích xuất mặc định là No extract requested.
Xem mục Giá trị tự động điền.

#### extract.mixin: Ai có quyền truy cập vào các bản ghi này?
Cách hỏi khác: Quy định phân quyền; Ai được xem dữ liệu
Hệ thống áp dụng quyền truy cập dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng phải thỏa mãn đồng thời các quy tắc toàn cục và ít nhất một quy tắc nhóm để truy cập bản ghi.
Xem mục Phân quyền.

## Cấu hình trước khi dùng

không có

## Quy trình

No extract requested -> Waiting extraction -> An error occurred -> Completed flow

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| No extract requested | Waiting extraction | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |
| Waiting extraction | An error occurred | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |
| An error occurred | Completed flow | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
Chưa xác định [?]

## Kịch bản minh họa

Mức tin cậy: [Code]

### Kịch bản trích xuất lỗi

Kịch bản này mô tả quy trình khi hệ thống chuyển từ trạng thái không yêu cầu trích xuất sang đang chờ trích xuất và gặp lỗi trong quá trình xử lý.

1. Người dùng chọn trạng thái không yêu cầu trích xuất và tải lên tệp đính kèm chính.
2. Hệ thống xác định trạng thái đang chờ trích xuất dựa trên trạng thái trích xuất là 'đang chờ trích xuất'.
3. Hệ thống chuyển sang trạng thái đã xảy ra lỗi.
4. Hệ thống chuyển sang trạng thái hoàn tất.

Các trường hệ thống tự điền:
- Trạng thái xử lý trích xuất: True (khi trạng thái trích xuất là 'đang chờ trích xuất').

Chứng từ được sinh:
- Chưa xác định [?].

Bút toán Nợ/Có:
- Chưa xác định [?].

> **Lưu ý:** Các bước chuyển đổi giữa trạng thái **đang chờ trích xuất**, **đã xảy ra lỗi** và **hoàn tất** hiện chưa xác định [?].

## Các trường

Chưa tìm thấy bản dịch tiếng Việt của module; hai cột nhãn dùng chuỗi gốc trong mã nguồn.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (5 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Extract state | Extract state | Trạng thái trích xuất. | Tùy chỉnh Xboss |
| Extract status | Extract status | Trạng thái trích xuất chi tiết. | Tùy chỉnh Xboss |
| Can show the  send button | Can show the  send button | Cho phép hiển thị nút gửi. | Tùy chỉnh Xboss |
| Is In Extractable State | Is In Extractable State | Kiểm tra trạng thái có thể trích xuất. | Tùy chỉnh Xboss |
| Extract State Processed | Extract State Processed | Đã xử lý trạng thái trích xuất. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Extract state | Người dùng nhập | mặc định No extract requested | Luôn bắt buộc | Luôn sửa được |
| Extract status | Người dùng nhập | - | - | Luôn sửa được |
| Can show the  send button | Tự tính | tự tính từ Is In Extractable State, Extract state, Message main attachment id | - | Luôn sửa được |
| Is In Extractable State | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Extract State Processed | Tự tính | tự tính từ Extract state (có lưu) | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Extract state:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| No extract requested | - |
| Waiting extraction | - |
| An error occurred | - |
| Completed flow | - |

## Giá trị tự động điền

Lúc tạo mới:
- Extract state: mặc định No extract requested

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Is In Extractable State, Extract State Processed

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|



## Công thức tính

Mức tin cậy: [Code]

### Công thức tính

Trạng thái xử lý trích xuất
Công thức: Trạng thái xử lý trích xuất = Trạng thái trích xuất là 'đang chờ trích xuất'
Làm tròn: Không
Ngày: Không
Tỷ giá: Không
Trường hợp biên: Chưa xác định [?]
Ví dụ:
- Trạng thái trích xuất là 'đang chờ trích xuất': Trạng thái xử lý trích xuất là True.
- Trạng thái trích xuất là 'đã trích xuất': Trạng thái xử lý trích xuất là False.

Trạng thái có thể trích xuất
Công thức: Chưa xác định [?]
Làm tròn: Không
Ngày: Không
Tỷ giá: Không
Trường hợp biên: Chưa xác định [?]
Ví dụ: Không có

Hiển thị nút gửi
Công thức: Hiển thị nút gửi = Có tệp đính kèm chính và Trạng thái trích xuất là 'không yêu cầu trích xuất' và Trạng thái có thể trích xuất
Làm tròn: Không
Ngày: Không
Tỷ giá: Không
Trường hợp biên: Chưa xác định [?]
Ví dụ:
- Có tệp đính kèm chính, Trạng thái trích xuất là 'không yêu cầu trích xuất' và Trạng thái có thể trích xuất là True: Hiển thị nút gửi là True.
- Không có tệp đính kèm chính: Hiển thị nút gửi là False.
- Trạng thái trích xuất là 'đã trích xuất': Hiển thị nút gửi là False.

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

Không có quy tắc chặn riêng được khai báo bằng ràng buộc hay thông báo lỗi trong code.

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | No extract requested | Waiting extraction | An error occurred | Completed flow |
| - | Sửa được | Sửa được | Sửa được | Sửa được |
| **Trạng thái xóa** | Xóa được | Xóa được | Xóa được | Xóa được |

Chi tiết điều kiện:
- Thêm mới được ở mọi trạng thái.
- Xóa được ở mọi trạng thái.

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

Mức tin cậy: [?]

Hệ thống áp dụng quyền truy cập dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Quy tắc lọc bản ghi áp dụng cho mọi người hoặc cho nhóm cụ thể. Để truy cập được bản ghi, người dùng phải thỏa mãn đồng thời các quy tắc toàn cục và ít nhất một quy tắc nhóm.

Đối với dữ liệu đa công ty, hệ thống không có trường công ty trên mẫu dữ liệu và không có quy tắc lọc theo công ty [?]. Các trường, nút và menu được ẩn hoặc hiển thị dựa trên nhóm người dùng. Một số chức năng được thực thi với quyền hệ thống để vượt phân quyền.

Vai trò cụ thể có thể thực hiện các hành động nào chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-CNTT-005 | Hệ thống sử dụng quyền hệ thống để truy cập cấu hình API Key và Model ID của dịch vụ ChatGPT. | Việc sử dụng quyền hệ thống là cần thiết để bảo vệ cấu hình hệ thống và đảm bảo quyền truy cập đến dịch vụ bên ngoài. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/he_thong_cntt/extract_mixin.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi chuẩn để bảo vệ cấu hình hệ thống. |
| HT-CNTT-006 | Trường Trạng thái trích xuất không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ vì trường này không hiển thị trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/he_thong_cntt/extract_mixin.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho logic xử lý nội bộ. |
| HT-CNTT-007 | Trường Có thể hiển thị nút gửi không xuất hiện trên bất kỳ giao diện nào. | Trường này không ảnh hưởng đến dữ liệu hoặc quy trình nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/he_thong_cntt/extract_mixin.md#trường) | Giữ nguyên vì trường này được tính toán dựa trên trạng thái trích xuất và có thể được sử dụng để ẩn hiện nút gửi trong các giao diện tùy chỉnh sau này. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/he_thong_cntt/extract_mixin.md](../../_tech/he_thong_cntt/extract_mixin.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
