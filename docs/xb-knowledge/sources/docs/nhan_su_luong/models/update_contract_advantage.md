---
title: Cập nhật Phụ cấp hợp đồng
linh_vuc: Nhân sự & Lương
loai: wizard
model: update.contract.advantage
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Cập nhật Phụ cấp hợp đồng

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Cập nhật Phụ cấp hợp đồng
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Chọn chứng từ cần cập nhật, nhập Phúc lợi, Hợp đồng và Số tiền, sau đó nhấn nút Confirm.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Nút Confirm cập nhật Số lượng của các bản ghi hiện có và tạo mới các bản ghi cho các hợp đồng chưa có phụ cấp.
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): Cập nhật và tạo mới dữ liệu tại phân hệ Nhân sự.

## Hỏi đáp nhanh

#### Cập nhật Phụ cấp hợp đồng: Hệ thống cập nhật dữ liệu cho các hợp đồng nào khi xác nhận?
Cách hỏi khác: Cập nhật cho những hợp đồng nào?; Điều kiện cập nhật là gì?
Hệ thống cập nhật cho các bản ghi có cùng Mẫu phúc lợi với bản ghi hiện tại. Các bản ghi thuộc mẫu khác không bị ảnh hưởng.
Xem mục Liên kết phân hệ khác.

#### Cập nhật Phụ cấp hợp đồng: Hệ thống tạo mới bản ghi cho hợp đồng nào?
Cách hỏi khác: Khi nào hệ thống tạo mới bản ghi?; Điều kiện tạo mới là gì?
Hệ thống tạo mới các bản ghi cho các hợp đồng chưa có bản ghi phúc lợi tương ứng dựa trên Hợp đồng, Mẫu phúc lợi và Số tiền từ bản ghi hiện tại.
Xem mục Liên kết phân hệ khác.

#### Cập nhật Phụ cấp hợp đồng: Tại sao không thể sửa trường Phúc lợi?
Cách hỏi khác: Tại sao không cho chỉnh sửa Phúc lợi?; Có sửa được Phúc lợi không?
Trường Phúc lợi không cho phép chỉnh sửa tay.
Xem mục Sửa và xóa theo trạng thái.

#### Cập nhật Phụ cấp hợp đồng: Hệ thống lấy dữ liệu nào để tạo mới bản ghi phụ cấp?
Cách hỏi khác: Số lượng lấy từ đâu?; Dữ liệu tạo mới lấy từ đâu?
Hệ thống lấy Số lượng từ phiếu hiện tại để tạo mới các bản ghi phụ cấp hợp đồng cho các hợp đồng chưa có bản ghi phụ cấp thuộc loại mẫu này.
Xem mục Nút bấm và chức năng.

#### Cập nhật Phụ cấp hợp đồng: Công ty được điền tự động khi nào?
Cách hỏi khác: Trường Công ty tự động điền thế nào?; Khi nào Công ty được điền?
Trường Công ty mặc định tính lúc tạo mới.
Xem mục Giá trị tự động điền.

#### Cập nhật Phụ cấp hợp đồng cho các bản ghi hiện có
Cách hỏi khác: Cập nhật cho bản ghi hiện có; Cập nhật số tiền cho bản ghi hiện có
Hệ thống cập nhật số tiền cho các Phúc lợi của nhân viên trên hợp đồng hiện có. Hệ thống lọc các bản ghi có cùng Mẫu phúc lợi với bản ghi hiện tại và cập nhật trường Số tiền. Xem mục Liên kết phân hệ khác.

#### Cập nhật Phụ cấp hợp đồng tự động lấy dữ liệu nào
Cách hỏi khác: Dữ liệu tự lấy từ đâu; Các trường tự động điền
Khi tạo mới, trường Công ty được mặc định tính lúc tạo mới. Số lượng lấy từ phiếu hiện tại. Xem mục Giá trị tự động điền và Nút bấm và chức năng.

#### Cập nhật Phụ cấp hợp đồng cho các mẫu phúc lợi khác nhau
Cách hỏi khác: Cập nhật cho mẫu phúc lợi khác; Ảnh hưởng đến mẫu phúc lộc khác không
Hệ thống chỉ cập nhật và tạo mới dựa trên các bản ghi có cùng Mẫu phúc lợi. Các bản ghi thuộc mẫu khác không bị ảnh hưởng. Xem mục Liên kết phân hệ khác.

#### Cập nhật Phụ cấp hợp đồng cho ai
Cách hỏi khác: Ai được quyền cập nhật; Ai được quyền xem và chỉnh sửa
Người dùng thuộc nhóm Nhân viên lương được quyền xem, tạo và chỉnh sửa các bản ghi liên quan đến quyền lợi hợp đồng. Xem mục Phân quyền.

#### Cập nhật Phụ cấp hợp đồng liên kết với phân hệ nào
Cách hỏi khác: Liên kết với phân hệ nào; Ghi sang phân hệ nào
Khi xác nhận Phụ cấp hợp đồng, hệ thống thực hiện cập nhật và tạo mới dữ liệu tại phân hệ Nhân sự. Xem mục Liên kết phân hệ khác.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Đường dẫn menu: không có.

Danh mục cần khai báo trước:
- Phúc lợi
- Tiền tệ
- Công ty

Tham số cần bật: không có.

Cách cấp số chứng từ: không có.

## Quy trình

Cập nhật Phụ cấp hợp đồng không có trường trạng thái.

### Các bước thực hiện
1. Chọn bản ghi cần cập nhật.
2. Nhấn nút Confirm.
3. Hệ thống thực hiện xử lý sau khi nhấn nút.
4. Kết quả xử lý sau khi nhấn nút chưa xác định [?].

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Cập nhật Phụ cấp hợp đồng

1. Chọn chứng từ cần cập nhật.
2. Nhập các thông tin bắt buộc gồm: Phúc lợi, Hợp đồng và Số tiền.
3. Nhấn nút Confirm.

Kết quả: Hệ thống ghi nhận thông tin cập nhật cho Phụ cấp hợp đồng.

## Kịch bản minh họa

Mức tin cậy: [Code]

### Cập nhật và bổ sung phụ cấp cho nhân viên

Kịch bản này mô tả việc cập nhật số lượng cho các bản ghi phụ cấp hiện có và tạo mới bản ghi cho các hợp đồng chưa có phụ cấp dựa trên mẫu phúc lợi hiện tại.

Số liệu minh họa:
- Mẫu phúc lộc: "Trợ cấp ăn trưa"
- Số lượng trên phiếu hiện tại: 10
- Các hợp đồng hiện có: Hợp đồng A (đã có phụ cấp "Trợ cấp ăn trưa"), Hợp đồng B (chưa có phụ cấp "Trợ cấp ăn trưa")

Các bước thực hiện:
1. Chọn bản ghi Cập nhật Phụ cấp hợp đồng có mẫu phúc lộc là "Trợ cấp ăn trưa" và Số lượng là 10.
2. Nhấn nút Xác nhận.
3. Hệ thống thực hiện các bước sau:
    - Lọc các bản ghi phụ cấp hợp đồng hiện có thuộc mẫu "Trợ cấp ăn trưa".
    - Cập nhật trường Số lượng thành 10 cho các bản ghi đã lọc.
    - Xác định Hợp đồng B chưa có phụ cấp thuộc mẫu "Trợ cấp ăn trưa".
    - Tạo mới bản ghi phụ cấp cho Hợp đồng B với Số lượng là 10.
4. Hệ thống sinh bút toán Nợ/Có dựa trên các trường cấu hình.

Kết quả:
- Bản ghi phụ cấp của Hợp đồng A được cập nhật Số lượng là 10.
- Bản ghi phụ cấp mới được tạo cho Hợp đồng B với Số lượng là 10.
- Bút toán được ghi nhận theo cấu hình của hệ thống.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (5 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Phúc lợi | Advantage | Chọn mẫu phúc lợi cho nhân viên. | Tùy chỉnh Xboss |
| Hợp đồng | Contracts | Chọn các hợp đồng nhân viên. | Tùy chỉnh Xboss |
| Số tiền | Amount | Nhập số tiền. | Tùy chỉnh Xboss |
| Tiền tệ | Currency Id | Chọn loại tiền tệ. | Tùy chỉnh Xboss |
| Công ty | Company | Chọn công ty quản lý. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Phúc lợi | Hệ thống điền | - | Luôn bắt buộc | Không sửa tay |
| Hợp đồng | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Số tiền | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Tiền tệ | Tự lấy | lấy từ Phúc lợi | - | Luôn sửa được |
| Công ty | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Công ty: mặc định tính lúc tạo mới [Code]

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Confirm | luôn hiện | - | Tùy chỉnh Xboss | có |

#### Confirm
- Kích hoạt: nút Confirm trên Cập nhật Phụ cấp hợp đồng
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Lọc các bản ghi phụ cấp hợp đồng hiện có thuộc cùng loại mẫu với loại mẫu của phiếu hiện tại.
  2. Cập nhật trường Số lượng cho các bản ghi phụ cấp hợp đồng đã lọc ở bước 1.
  3. Xác định các hợp đồng chưa có phụ cấp thuộc loại mẫu này.
  4. Tạo mới các bản ghi phụ cấp hợp đồng cho các hợp đồng ở bước 3 với Số lượng bằng với Số lượng trên phiếu hiện tại.
- Dữ liệu tự lấy: Số lượng lấy từ phiếu hiện tại
- Kết quả: cập nhật Số lượng của các bản ghi phụ cấp hợp đồng hiện có; tạo mới các bản ghi phụ cấp hợp đồng; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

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
| Phúc lợi | Không sửa tay | Không |

Chi tiết điều kiện:
- Không có dữ kiện về việc thêm hoặc xóa được khi nào [?].
- Không có dữ kiện về việc xóa chứng từ được ở trạng thái nào [?].

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Mức tin cậy: [Code]

### Liên kết phân hệ khác

Khi xác nhận Phụ cấp hợp đồng, hệ thống thực hiện cập nhật và tạo mới dữ liệu tại phân hệ Nhân sự.

Cập nhật Phụ cấp hợp đồng

Khi nhấn nút Xác nhận, hệ thống thực hiện các hành động sau:

1. Cập nhật số tiền cho các Phúc lợi của nhân viên trên hợp đồng hiện có. Hệ thống lọc các bản ghi có cùng Mẫu phúc lợi với bản ghi hiện tại và cập nhật trường Số tiền.
2. Tạo mới các bản ghi Phúc lợi của nhân viên trên hợp đồng cho các hợp đồng chưa có bản ghi phúc lợi tương ứng. Hệ thống tạo mới dựa trên Hợp đồng, Mẫu phúc lợi và Số tiền từ bản ghi hiện tại.

> **Lưu ý:** Hệ thống chỉ cập nhật và tạo mới dựa trên các bản ghi có cùng **Mẫu phúc lợi**. Các bản ghi thuộc mẫu khác không bị ảnh hưởng.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Officer | có | có | có | - |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Nhân viên lương được quyền xem, tạo và chỉnh sửa các bản ghi liên quan đến quyền lợi hợp đồng.

Quy tắc lọc bản ghi hiện chưa có quy định cụ thể [?]. Hệ thống áp dụng cơ chế gộp quyền: người dùng có quyền nếu thuộc nhóm có quyền truy cập mẫu dữ liệu hoặc thỏa mãn quy tắc lọc bản ghi. Đối với dữ liệu đa công ty, hệ thống có trường công ty và áp dụng quy tắc lọc theo công ty để đảm bảo người dùng chỉ thấy dữ liệu của công ty đang chọn.

Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Một số chức năng được thực thi vượt phân quyền để đảm bảo nghiệp vụ vận hành thông suốt. Vai trò cụ thể của từng nhóm người dùng chưa được xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/update_contract_advantage.md](../../_tech/nhan_su_luong/update_contract_advantage.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
