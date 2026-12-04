---
title: Khoản giữ lại trên IPC
linh_vuc: Dự án & Thi công
loai: chung_tu
model: construction.ipc.retention
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# Khoản giữ lại trên IPC

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Khoản giữ lại trên IPC
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Nhập thông tin khoản giữ lại trên IPC và thực hiện các thao tác nghiệp vụ liên quan
- [Trường và công thức chính](#công-thức-tính): Giá trị giữ lại lũy kế đến hiện tại bằng Giá trị giữ lại kỳ trước cộng Planned amount
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): Hệ thống báo Product must be unique per retention khi lưu
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Khoản giữ lại trên IPC: Giá trị giữ lại lũy kế đến hiện tại được tính như thế nào?
Cách hỏi khác: Công thức tính giá trị giữ lại lũy kế; Cách tính lũy kế giữ lại?
Giá trị giữ lại lũy kế đến hiện tại bằng Giá trị giữ lại kỳ trước cộng với Planned amount.
Ví dụ: Nếu Giá trị giữ lại kỳ trước là 100.000.000 và Planned amount là 50.000.000 thì Giá trị giữ lại lũy kế đến hiện tại là 150.000.000.
Xem mục Công thức tính

#### Khoản giữ lại trên IPC: Ai có quyền thực hiện các thao tác trên dữ liệu giữ lại IPC?
Cách hỏi khác: Phân quyền giữ lại IPC; Ai được làm giữ lại IPC
Người dùng thuộc nhóm Người dùng nội bộ có quyền Xem, Tạo, Sửa và Xóa đối với dữ liệu giữ lại IPC.
Vai trò Người dùng nội bộ có quyền thực hiện các thao tác trên dữ liệu giữ lại IPC [?].
Xem mục Phân quyền.

## Cấu hình trước khi dùng

Mức tin cậy: [?]

### Cấu hình trước khi dùng

Không có.

## Quy trình

Chứng từ không có trường trạng thái.

Các bước chính của chức năng:
- Nhập thông tin khoản giữ lại trên IPC.
- Thực hiện các thao tác nghiệp vụ liên quan đến khoản giữ lại trên IPC.

## Hướng dẫn thao tác

Vì dữ kiện cung cấp cho chứng từ Khoản giữ lại trên IPC không chứa thông tin về các nút, số chứng từ, trường bắt buộc, menu hoặc các bước thao tác cụ thể, các nội dung dưới đây chưa xác định [?].

### Tạo mới
1. Chưa xác định [?] các bước thực hiện và các trường cần nhập.
2. Chưa xác định [?] kết quả sau khi tạo mới.

### Xác nhận
1. Chưa xác định [?] các bước thực hiện và nút cần bấm.
2. Chưa xác định [?] kết quả sau khi xác nhận.

### Hủy
1. Chưa xác định [?] các bước thực hiện và nút cần bấm.
2. Chưa xác định [?] kết quả sau khi hủy.

## Kịch bản minh họa

Người dùng nhập thông tin khoản giữ lại trên IPC với các thông tin sau:
- Giá trị giữ lại kỳ trước: 100.000.000
- Planned amount: 50.000.000

Hệ thống tự động tính toán và điền vào trường Giá trị giữ lại lũy kế đến hiện tại là 150.000.000.

Chứng từ được sinh ra sau khi nhập thông tin.

Bút toán kế toán:
- Nợ: Tài khoản lấy từ trường cấu hình
- Có: Tài khoản lấy từ trường cấu hình

Chưa xác định [?] các bước nghiệp vụ liên quan đến khoản giữ lại trên IPC sau khi nhập thông tin.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (9 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Mã hợp đồng IPC | Construction IPC | Chọn mã hợp đồng IPC. | Tùy chỉnh Xboss |
| Tiền tệ | Currency | Chọn loại tiền tệ. | Tùy chỉnh Xboss |
| Công ty | Company | Chọn công ty. | Tùy chỉnh Xboss |
| Bút toán | Journal Entry | Chọn bút toán. | Tùy chỉnh Xboss |
| Sale Retention | Sale Retention | - | Tùy chỉnh Xboss |
| Giữ lại theo hợp đồng | Purchase Retention | - | Tùy chỉnh Xboss |
| Giá trị giữ lại kỳ trước | Previous Retention Amount | Ghi nhận giá trị giữ lại kỳ trước. | Tùy chỉnh Xboss |
| Giá trị giữ lại lũy kế đến hiện tại | Cumulative Retention Amount | Ghi nhận giá trị giữ lại lũy kế. | Tùy chỉnh Xboss |
| Is Customer IPC | Is Customer IPC | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Mã hợp đồng IPC | Người dùng nhập | - | - | Luôn sửa được |
| Tiền tệ | Tự lấy | lấy từ Mã hợp đồng IPC | - | Luôn sửa được |
| Công ty | Tự lấy | lấy từ Mã hợp đồng IPC | - | Luôn sửa được |
| Bút toán | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Sale Retention | Người dùng nhập | - | - | Luôn sửa được |
| Giữ lại theo hợp đồng | Người dùng nhập | - | - | Luôn sửa được |
| Giá trị giữ lại kỳ trước | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Giá trị giữ lại lũy kế đến hiện tại | Tự tính | tự tính từ Giá trị giữ lại kỳ trước, Planned amount | - | Luôn sửa được |
| Is Customer IPC | Tự lấy | lấy từ Mã hợp đồng IPC | - | Luôn sửa được |



## Giá trị tự động điền

Không có giá trị tự động điền ngoài giá trị người dùng nhập. [Code+View]

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|



## Công thức tính

Mức tin cậy: [Code]

### Công thức tính

Giá trị giữ lại lũy kế đến hiện tại

Công thức tính: Giá trị giữ lại lũy kế đến hiện tại = Giá trị giữ lại kỳ trước + Planned amount.

Hệ thống thực hiện tính toán dựa trên giá trị của trường Giá trị giữ lại kỳ trước và trường Planned amount.

Ví dụ minh họa:
Số liệu minh họa:
- Giá trị giữ lại kỳ trước: 100.000.000
- Planned amount: 50.000.000
- Giá trị giữ lại lũy kế đến hiện tại: 150.000.000

Không có.

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu (ràng buộc cơ sở dữ liệu) | "Product must be unique per retention" | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Bút toán | Khóa khi luôn khóa trên một số màn hình | Không thể sửa |
| Giá trị giữ lại kỳ trước | Khóa khi luôn khóa trên một số màn hình | Không thể sửa |

Chi tiết điều kiện:
- Bút toán: Không thể chỉnh sửa khi trạng thái của chứng từ rơi vào các màn hình bị khóa.
- Giá trị giữ lại kỳ trước: Không thể chỉnh sửa khi trạng thái của chứng từ rơi vào các màn hình bị khóa.
- Xóa chứng từ: Chưa xác định [?].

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

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Người dùng nội bộ có quyền Xem, Tạo, Sửa và Xóa đối với dữ liệu giữ lại IPC.

Quy tắc lọc bản ghi hiện chưa có quy định cụ thể [?]. Hệ thống áp dụng cơ chế gộp quyền: quyền truy cập mẫu dữ liệu được gộp qua các nhóm, trong đó các quy tắc toàn cục phải thỏa mãn đồng thời, còn quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện.

Đối với dữ liệu đa công ty, hệ thống có trường Công ty và áp dụng quy tắc lọc theo Công ty. Các trường, nút và menu được ẩn hoặc hiển thị dựa trên nhóm người dùng. Hệ thống hỗ trợ các chức năng chạy quyền hệ thống để vượt phân quyền khi cần thiết.

Vai trò Người dùng nội bộ có quyền thực hiện các thao tác trên dữ liệu giữ lại IPC [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-DA-030 | Trường Tiền tệ không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ vì trường này không được hiển thị. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/construction_ipc_retention.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các tính toán nội bộ hoặc các view khác chưa được quét. |
| HT-DA-031 | Trường Công ty không xuất hiện trên giao diện người dùng. | Người dùng không thể thấy hoặc chọn Công ty trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/construction_ipc_retention.md#trường) | Giữ nguyên vì trường này được sử dụng để tính toán và xử lý logic nghiệp vụ nội bộ. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/du_an_thi_cong/construction_ipc_retention.md](../../_tech/du_an_thi_cong/construction_ipc_retention.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
