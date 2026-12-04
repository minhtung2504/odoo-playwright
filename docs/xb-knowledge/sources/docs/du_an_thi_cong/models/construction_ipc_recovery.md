---
title: Khoản thu hồi trên IPC
linh_vuc: Dự án & Thi công
loai: chung_tu
model: construction.ipc.recovery
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# Khoản thu hồi trên IPC

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Khoản thu hồi trên IPC
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Tạo mới cập nhật và xóa khoản thu hồi trên IPC
- [Trường và công thức chính](#công-thức-tính): Giá trị thu hồi luỹ kế đến hiện tại bằng Giá trị thu hồi kỳ trước cộng Giá trị thu hồi đợt này
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): Lưu báo lỗi không thể xóa vì bị kế thừa bởi bản ghi khác hoặc báo lỗi trùng số nhật ký
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Tại sao không thể lưu khoản thu hồi trên IPC?
Cách hỏi khác: Lỗi khi lưu khoản thu hồi; Tại sao báo lỗi Journal must be unique?
Hệ thống báo lỗi "Journal must be unique per recovery" do ràng buộc cơ sở dữ liệu. Cách xử lý chưa xác định [?].
Xem mục Quy tắc chặn.

#### Khoản thu hồi trên IPC: Giá trị thu hồi luỹ kế đến hiện tại được tính như thế nào?
Cách hỏi khác: Công thức tính giá trị luỹ kế; Cách tính tổng thu hồi?
Giá trị thu hồi luỹ kế đến hiện tại bằng Giá trị thu hồi kỳ trước cộng Giá trị thu hồi đợt này. Ví dụ: Nếu Giá trị thu hồi kỳ trước là 100.000.000 và Giá trị thu hồi đợt này là 50.000.000 thì Giá trị thu hồi luỹ kế đến hiện tại là 150.000.000.
Xem mục Công thức tính.

#### Khoản thu hồi trên IPC: Các trường dữ liệu có cho phép chỉnh sửa sau khi lưu không?
Cách hỏi khác: Có sửa được các trường sau khi lưu không; Chỉnh sửa dữ liệu sau khi lưu
Các trường Mô tả, Bút toán, Giá trị thu hồi kỳ trước, Giá trị thu hồi đợt này và Giá trị thu hồi luỹ kế đến hiện tại đều không thể sửa khi hệ thống luôn khóa trên một số màn hình [?].
Xem mục Sửa và xóa theo trạng thái.

#### Khoản thu hồi trên IPC: Ai có quyền thực hiện các thao tác với dữ liệu Phục hồi IPC?
Cách hỏi khác: Phân quyền cho loại Phục hồi IPC; Ai được quyền tạo xóa Phục hồi IPC
Người dùng thuộc nhóm Người dùng nội bộ có quyền Đọc, Ghi, Tạo và Xóa đối với dữ liệu thuộc loại Phục hồi IPC. Hệ thống kiểm tra quyền dựa trên sự kết hợp giữa quyền mẫu dữ liệu và các quy tắc lọc.
Xem mục Phân quyền.

#### Khoản thu hồi trên IPC: Các giá trị nào được tự động điền khi tạo mới?
Cách hỏi khác: Trường nào tự động điền khi tạo mới; Giá trị mặc định khi tạo mới
Thứ tự mặc định là 10 và Có thể xóa mặc định là True.
Xem mục Giá trị tự động điền.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Không có.

Các danh mục cần khai báo trước:
*   Sổ nhật ký
*   Tiền tệ
*   Công ty
*   Mã hợp đồng IPC
*   Bút toán

Cách cấp số chứng từ: không có.

## Quy trình

Khoản thu hồi trên IPC không có trường trạng thái.

Các bước chính của chức năng:
- Tạo mới khoản thu hồi trên IPC.
- Cập nhật thông tin khoản thu hồi trên IPC.
- Xóa khoản thu hồi trên IPC.

## Hướng dẫn thao tác

Vì dữ kiện cung cấp cho chứng từ Khoản thu hồi trên IPC không chứa thông tin về các nút, số chứng từ, trường bắt buộc hoặc đường dẫn menu, các nội dung hướng dẫn thao tác chưa xác định [?].

## Kịch bản minh họa

Người dùng tạo mới khoản thu hồi trên IPC với các thông tin sau:
- Giá trị thu hồi kỳ trước: 100.000.000
- Giá trị thu hồi đợt này: 50.000.000

Hệ thống tự động tính toán và điền vào trường Giá trị thu hồi luỹ kế đến hiện tại là 150.000.000.

Chứng từ được sinh ra là khoản thu hồi trên IPC.
Bút toán kế toán:
- Nợ: Tài khoản lấy từ trường cấu hình
- Có: Tài khoản lấy từ trường cấu hình

> **Lưu ý:** Hệ thống tính toán giá trị dựa trên tổng cộng của hai trường **Giá trị thu hồi kỳ trước** và **Giá trị thu hồi đợt này**. Quy định về làm tròn, ngày tính toán hoặc tỷ giá chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (12 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Thứ tự | Sequence | Số thứ tự của chứng từ. | Tùy chỉnh Xboss |
| Sổ nhật ký | Journal | Sổ nhật ký kế toán sử dụng. | Tùy chỉnh Xboss |
| Mô tả | Description | Mô tả nội dung chứng từ. | Tùy chỉnh Xboss |
| Tiền tệ | Currency Id | Đơn vị tiền tệ sử dụng. | Tùy chỉnh Xboss |
| Công ty | Company Id | Công ty quản lý. | Tùy chỉnh Xboss |
| Có thể xóa | Can Delete | Cho phép xóa chứng từ. | Tùy chỉnh Xboss |
| Mã hợp đồng IPC | Construction IPC | Mã hợp đồng IPC liên kết. | Tùy chỉnh Xboss |
| Bút toán | Journal Entry | Bút toán kế toán liên kết. | Tùy chỉnh Xboss |
| Giá trị thu hồi kỳ trước | Previous Recovery Amount | Giá trị thu hồi của kỳ trước. | Tùy chỉnh Xboss |
| Giá trị thu hồi đợt này | Current Recovery Amount | Giá trị thu hồi của đợt này. | Tùy chỉnh Xboss |
| Giá trị thu hồi luỹ kế đến hiện tại | Cumulative Recovery Amount | Giá trị thu hồi lũy kế đến hiện tại. | Tùy chỉnh Xboss |
| Is Customer IPC | Is Customer IPC | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Thứ tự | Người dùng nhập | mặc định 10 | - | Luôn sửa được |
| Sổ nhật ký | Người dùng nhập | - | Luôn bắt buộc trên màn hình | Luôn sửa được |
| Mô tả | Tự tính | tự tính từ Sổ nhật ký (có lưu) | - | Khóa khi luôn khóa trên một số màn hình |
| Tiền tệ | Tự lấy | lấy từ Mã hợp đồng IPC | - | Luôn sửa được |
| Công ty | Tự lấy | lấy từ Mã hợp đồng IPC | - | Luôn sửa được |
| Có thể xóa | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Mã hợp đồng IPC | Người dùng nhập | - | - | Luôn sửa được |
| Bút toán | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Giá trị thu hồi kỳ trước | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Giá trị thu hồi đợt này | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Giá trị thu hồi luỹ kế đến hiện tại | Tự tính | tự tính từ Giá trị thu hồi kỳ trước, Giá trị thu hồi đợt này | - | Khóa khi luôn khóa trên một số màn hình |
| Is Customer IPC | Tự lấy | lấy từ Mã hợp đồng IPC | - | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Thứ tự: mặc định 10
- Có thể xóa: mặc định True

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Mô tả

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|



## Công thức tính

Mức tin cậy: [Code]

### Công thức tính

Giá trị thu hồi luỹ kế đến hiện tại
Công thức: Giá trị thu hồi luỹ kế đến hiện tại = Giá trị thu hồi kỳ trước + Giá trị thu hồi đợt này.
Hệ thống tính toán giá trị này dựa trên tổng cộng của hai trường dữ liệu nêu trên.
Không có quy định về làm tròn, ngày tính toán hoặc tỷ giá trong dữ kiện.
Trường hợp biên: chưa xác định [?].

Mô tả
không có.

Ví dụ minh họa
Giả sử một khoản thu hồi có các thông tin sau:
- Giá trị thu hồi kỳ trước: 100.000.000
- Giá trị thu hồi đợt này: 50.000.000
Giá trị thu hồi luỹ kế đến hiện tại sẽ là 150.000.000.

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu | "You cannot delete this recovery because it has been inherited by another record." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "Journal must be unique per recovery" | [?] |

## Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Mô tả | Khóa khi luôn khóa trên một số màn hình | Không thể sửa |
| Bút toán | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình | Không thể sửa |
| Giá trị thu hồi kỳ trước | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình | Không thể sửa |
| Giá trị thu hồi đợt này | Khóa khi luôn khóa trên một số màn hình | Không thể sửa |
| Giá trị thu hồi luỹ kế đến hiện tại | Khóa khi luôn khóa trên một số màn hình | Không thể sửa |

Các trường trên đều bị khóa khi hệ thống luôn khóa trên một số màn hình [?].

Chưa xác định khả năng thêm hoặc xóa dữ liệu [?].

Chưa xác định trạng thái cho phép xóa chứng từ [?].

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

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Người dùng nội bộ có quyền Đọc, Ghi, Tạo và Xóa đối với dữ liệu thuộc loại Phục hồi IPC.

Quy tắc lọc bản ghi hiện chưa có quy định cụ thể [?]. Hệ thống kiểm tra quyền truy cập dựa trên sự kết hợp giữa quyền mẫu dữ liệu và các quy tắc lọc. Đối với dữ liệu đa công ty, hệ thống có trường Công ty và áp dụng quy tắc lọc theo công ty.

Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Các chức năng chạy quyền hệ thống cho phép thực hiện hành động vượt phân quyền khi cần thiết. Vai trò cụ thể của từng nhóm người dùng chưa được xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-DA-027 | Trường Có thể xóa không xuất hiện trên giao diện người dùng. | Việc thiếu hiển thị này không ảnh hưởng đến tính năng nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/construction_ipc_recovery.md#trường) | Giữ nguyên vì trường này được sử dụng trong logic xử lý xóa và kiểm tra điều kiện. |
| HT-DA-028 | Trường Construction IPC không xuất hiện trên bất kỳ giao diện người dùng nào. | Việc thiếu hiển thị không ảnh hưởng đến tính toán và nghiệp vụ của hệ thống. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/construction_ipc_recovery.md#trường) | Giữ nguyên vì trường này có thể được sử dụng trong các logic xử lý ngầm hoặc các giao diện chưa được quét. |
| HT-DA-029 | Trường Is Customer IPC không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/construction_ipc_recovery.md#trường) | Giữ nguyên vì trường này chỉ dùng cho logic xử lý nội bộ. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/du_an_thi_cong/construction_ipc_recovery.md](../../_tech/du_an_thi_cong/construction_ipc_recovery.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
