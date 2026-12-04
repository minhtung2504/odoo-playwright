---
title: Các khoản khấu trừ IPC
linh_vuc: Dự án & Thi công
loai: chung_tu
model: construction.ipc.deduction
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# Các khoản khấu trừ IPC

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): -
- [Ai thao tác](#phân-quyền): -
- [Quy trình](#quy-trình): -
- [Trường và công thức chính](#công-thức-tính): -
- [Nút chính](#nút-bấm-và-chức-năng): -
- [Chặn chính](#quy-tắc-chặn): -
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): -

## Hỏi đáp nhanh

#### Các khoản khấu trừ IPC: Cách tính giá trị giảm trừ lũy kế đến hiện tại
Cách hỏi khác: -
Cách tính lũy kế; Công thức tính lũy kế
Giá trị giảm trừ lũy kế đến hiện tại bằng Giá trị giảm trừ kỳ trước cộng Giá trị. Hệ thống tự động tính toán giá trị này. Ví dụ: Nếu Giá trị giảm trừ kỳ trước là 100.000 và Giá trị của kỳ hiện tại là 50.000 thì Giá trị giảm trừ lũy kế đến hiện tại là 150.000.
Xem mục Công thức tính.

#### Các khoản khấu trừ IPC: Các trường nào được tự động điền khi tạo mới?
Cách hỏi khác: Trường nào tự lấy giá trị?; Khi tạo mới có trường nào tự điền không?
Trường Thứ tự mặc định là 10 và trường Có thể xóa mặc định là True.
Xem mục Giá trị tự động điền.

#### Các khoản khấu trừ IPC: Ai có quyền thực hiện các thao tác trên dữ liệu trích khấu hao?
Cách hỏi khác: Vai trò nào được quyền chỉnh sửa dữ liệu trích khấu hao?; Ai được quyền quản lý trích khấu hao?
Người dùng thuộc nhóm Quản lý dự án có quyền Đọc, Ghi, Tạo và Xóa đối với dữ liệu trích khấu hao. Các quyền cụ thể khác của vai trò này chưa xác định [?].
Xem mục Phân quyền.

## Cấu hình trước khi dùng

Mở chứng từ tại: không có.
Các danh mục cần khai báo trước:
* Mã tham chiếu IPC
* Giảm trừ
* Hóa đơn
* Bút toán
* Sổ nhật ký
* Công ty
* Tiền tệ
Tham số cần bật: không có.
Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ không có trường trạng thái. Các bước chính của chức năng bao gồm:
1. Tạo mới khoản khấu trừ IPC.
2. Nhập các thông tin chi tiết của khoản khấu trừ.
3. Lưu và xác nhận dữ liệu.

## Hướng dẫn thao tác

Vì dữ kiện cung cấp cho chứng từ "Các khoản khấu trừ IPC" không chứa thông tin về các nút, số chứng từ, trường bắt buộc hoặc đường dẫn menu, nên các bước thao tác chưa xác định [?].

## Kịch bản minh họa

Người dùng tạo mới khoản khấu trừ IPC với các thông tin chi tiết. Hệ thống tự động tính toán Giá trị giảm trừ lũy kế đến hiện tại dựa trên Giá trị giảm trừ kỳ trước và Giá trị của kỳ hiện tại.

Số liệu minh họa:
- Giá trị giảm trừ kỳ trước: 100.000
- Giá trị của kỳ hiện tại: 50.000
- Giá trị giảm trừ lũy kế đến hiện tại: 150.000

Hệ thống tự điền trường Giá trị giảm trừ lũy kế đến hiện tại [Code].

Chứng từ được sinh sau khi lưu và xác nhận dữ liệu. Bút toán được ghi nhận như sau:
- Nợ: Tài khoản lấy từ trường cấu hình
- Có: Tài khoản lấy từ trường cấu hình

### Kịch bản 2: Khấu trừ IPC với giá trị giảm trừ kỳ trước bằng 0

Người dùng tạo mới khoản khấu trừ IPC khi chưa có dữ liệu giảm trừ từ kỳ trước. Hệ thống tính toán Giá trị giảm trừ lũy kế đến hiện tại bằng tổng của Giá trị giảm trừ kỳ trước và Giá trị của kỳ hiện tại.

Số liệu minh họa:
- Giá trị giảm trừ kỳ trước: 0
- Giá trị của kỳ hiện tại: 50.000
- Giá trị giảm trừ lũy kế đến hiện tại: 50.000

Hệ thống tự điền trường Giá trị giảm trừ lũy kế đến hiện tại [Code].

Chứng từ được sinh sau khi lưu và xác nhận dữ liệu. Bút toán được ghi nhận như sau:
- Nợ: Tài khoản lấy từ trường cấu hình
- Có: Tài khoản lấy từ trường cấu hình

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (15 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Mã tham chiếu IPC | IPC Reference | Liên kết với Phiếu giá IPC. | Tùy chỉnh Xboss |
| Giảm trừ | Deduction | Chọn sản phẩm dùng để giảm trừ. | Tùy chỉnh Xboss |
| Mô tả | Description | Nhập mô tả cho mục giảm trừ. | Tùy chỉnh Xboss |
| Giá trị | Amount | Nhập giá trị giảm trừ. | Tùy chỉnh Xboss |
| Hóa đơn | Bill/Invoice | Liên kết với Hóa đơn. | Tùy chỉnh Xboss |
| Bút toán | Journal Entry | Liên kết với Bút toán. | Tùy chỉnh Xboss |
| Phương thức | Method | Chọn phương thức thực hiện. | Tùy chỉnh Xboss |
| Thứ tự | Sequence | Nhập thứ tự của mục giảm trừ. | Tùy chỉnh Xboss |
| Sổ nhật ký | Journal | Lựa chọn Sổ nhật ký. | Tùy chỉnh Xboss |
| Công ty | Company | Nhập Công ty quản lý. | Tùy chỉnh Xboss |
| Tiền tệ | Currency | Lựa chọn loại Tiền tệ. | Tùy chỉnh Xboss |
| Giá trị giảm trừ kỳ trước | Previous Deduction Amount | Nhập giá trị giảm trừ của kỳ trước. | Tùy chỉnh Xboss |
| Giá trị giảm trừ lũy kế đến hiện tại | Cumulative Deduction Amount | Nhập giá trị giảm trừ lũy kế. | Tùy chỉnh Xboss |
| Có thể xóa | Can Delete | Xác định quyền xóa mục này. | Tùy chỉnh Xboss |
| Is Customer IPC | Is Customer IPC | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Mã tham chiếu IPC | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Giảm trừ | Người dùng nhập | - | - | Luôn sửa được |
| Mô tả | Người dùng nhập | - | - | Luôn sửa được |
| Giá trị | Người dùng nhập | - | - | Luôn sửa được |
| Hóa đơn | Người dùng nhập | - | - | Luôn sửa được |
| Bút toán | Người dùng nhập | - | - | Luôn sửa được |
| Phương thức | Người dùng nhập | - | - | Luôn sửa được |
| Thứ tự | Người dùng nhập | mặc định 10 | - | Luôn sửa được |
| Sổ nhật ký | Người dùng nhập | - | - | Luôn sửa được |
| Công ty | Tự lấy | lấy từ Mã tham chiếu IPC | - | Luôn sửa được |
| Tiền tệ | Tự lấy | lấy từ Mã tham chiếu IPC | - | Luôn sửa được |
| Giá trị giảm trừ kỳ trước | Người dùng nhập | - | - | Luôn sửa được |
| Giá trị giảm trừ lũy kế đến hiện tại | Tự tính | tự tính từ Giá trị giảm trừ kỳ trước, Giá trị | - | Luôn sửa được |
| Có thể xóa | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Is Customer IPC | Tự lấy | lấy từ Mã tham chiếu IPC | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Phương thức:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Hóa đơn NCC | Nhập hàng hóa/dịch vụ từ nhà cung cấp |
| Hóa đơn khách hàng | Nhập hàng hóa/dịch vụ cho khách hàng |
| Thủ công | Nhập liệu dữ liệu thủ công |

## Giá trị tự động điền

Lúc tạo mới:
- Thứ tự: mặc định 10
- Có thể xóa: mặc định True

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|



## Công thức tính

Mức tin cậy: [Code]

### Công thức tính

Giá trị giảm trừ lũy kế đến hiện tại
Công thức: Giá trị giảm trừ lũy kế đến hiện tại = Giá trị giảm trừ kỳ trước + Giá trị.
Hệ thống thực hiện tính toán dựa trên tổng giá trị của kỳ trước và giá trị của kỳ hiện tại.
Giá trị giảm trừ lũy kế đến hiện tại được tính toán tự động [Code].
Không có quy định về làm tròn, ngày tính toán hoặc tỷ giá trong dữ kiện.

Ví dụ minh họa:
Giả sử Giá trị giảm trừ kỳ trước là 100.000 và Giá trị của kỳ hiện tại là 50.000.
Giá trị giảm trừ lũy kế đến hiện tại sẽ là 150.000.

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu | "You cannot delete this deduction because it has been inherited by another record." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "Journal must be unique per deduction" | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [?]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Cho phép sửa | Cho phép xóa |
| :--- | :--- | :--- | :--- |
| - | - | - | - |

Chi tiết điều kiện chỉnh sửa và xóa

*   Thêm mới: Chưa xác định [?].
*   Xóa chứng từ: Chưa xác định [?].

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
| Administrator | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản lý dự án có quyền Đọc, Ghi, Tạo và Xóa đối với dữ liệu trích khấu hao. Quyền truy cập được gộp từ các nhóm kế thừa, trong đó người dùng chỉ cần thuộc một nhóm có quyền là có thể thực hiện tác vụ.

Quy tắc lọc bản ghi áp dụng cho mọi người để đảm bảo tính bảo mật dữ liệu. Hệ thống hỗ trợ đa công ty với trường Công ty trên mẫu dữ liệu và quy tắc lọc theo công ty. Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Một số chức năng hệ thống cho phép thực hiện vượt phân quyền để xử lý các tác vụ đặc thù.

Vai trò Quản lý dự án có quyền thực hiện các thao tác trên dữ liệu trích khấu hao [?]. Các quyền cụ thể khác của vai trò này chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-DA-021 | Trường Tham chiếu IPC không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/construction_ipc_deduction.md#trường) | cần hỏi khách |
| HT-DA-022 | Trường Khấu trừ không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/construction_ipc_deduction.md#trường) | Giữ nguyên vì trường này có thể được sử dụng trong các logic xử lý ngầm hoặc báo cáo. |
| HT-DA-023 | Trường Mô tả không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc nhập liệu cho trường Mô tả. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/construction_ipc_deduction.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho mục đích nội bộ hoặc ẩn trên giao diện. |
| HT-DA-024 | Trường Số tiền không xuất hiện trên các giao diện người dùng. | Người dùng không thể nhìn thấy hoặc nhập liệu trực tiếp trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/construction_ipc_deduction.md#trường) | cần hỏi khách |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/du_an_thi_cong/construction_ipc_deduction.md](../../_tech/du_an_thi_cong/construction_ipc_deduction.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
