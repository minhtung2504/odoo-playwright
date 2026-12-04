---
title: Các trường cần ký trên tài liệu
linh_vuc: Kế toán & Tài chính
loai: chung_tu
model: sign.item
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Các trường cần ký trên tài liệu

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ quản lý các trường cần ký trên tài liệu
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Người dùng chọn menu tương ứng để nhập thông tin bắt buộc và nhấn nút lưu
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Các trường cần ký trên tài liệu: Hệ thống tự động điền những thông tin nào khi tạo mới?
Cách hỏi khác: -
Thông tin tự động điền khi tạo mới
Hệ thống tự động điền các thông tin sau: Bắt buộc mặc định là True, Tên Trường mặc định tính lúc tạo mới, Trang tài liệu mặc định là 1 và Căn chỉnh mặc định là center. Xem mục Giá trị tự động điền.

#### Các trường cần ký trên tài liệu: Làm thế nào để tạo mới một chứng từ?
Cách hỏi khác: -
Cách tạo mới;Các bước tạo mới
Người dùng nhập các thông tin bắt buộc gồm Loại, Trang tài liệu, Vị trí X, Vị trí Y, Chiều rộng, Chiều cao và nhấn nút để lưu và tạo mới chứng từ. Xem mục Hướng dẫn thao tác.

#### Các trường cần ký trên tài liệu: Người dùng thuộc nhóm Người dùng mẫu có quyền gì?
Cách hỏi khác: -
Quyền của nhóm Người dùng mẫu
Người dùng thuộc nhóm Người dùng mẫu chỉ được xem các mục mẫu nếu họ là người được ủy quyền, thuộc nhóm quản lý mẫu hoặc là người dùng được chỉ định của mẫu đó. Riêng quyền tạo, sửa, xóa các mục mẫu của nhóm Người dùng mẫu chỉ được thực hiện khi mẫu chưa có yêu cầu ký và thỏa mãn các điều kiện về quyền sở hữu tương tự. Xem mục Phân quyền.

#### Các trường cần ký trên tài liệu: Hệ thống hiển thị dữ liệu của công ty nào cho người dùng?
Cách hỏi khác: -
Dữ liệu công ty nào
Vì hệ thống không có trường công ty trên mẫu và không có quy tắc lọc theo công ty, người dùng có thể thấy dữ liệu của tất cả công ty. Xem mục Phân quyền.

#### Các trường cần ký trên tài liệu: Các trường nào là bắt buộc khi nhập thông tin?
Cách hỏi khác: -
Các trường bắt buộc
Người dùng phải nhập các thông tin bắt buộc gồm Loại, Trang tài liệu, Vị trí X, Vị trí Y, Chiều rộng và Chiều cao. Xem mục Hướng dẫn thao tác.

#### Các trường cần ký trên tài liệu: Trang tài liệu mặc định là bao nhiêu?
Cách hỏi khác: Trang tài liệu tự động điền giá trị nào?
Trang tài liệu mặc định là 1.
Xem mục Giá trị tự động điền.

#### Các trường cần ký trên tài liệu: Căn chỉnh mặc định là gì?
Cách hỏi khác: Căn chỉnh tự động điền giá trị nào?
Căn chỉnh mặc định là center.
Xem mục Giá trị tự động điền.

#### Các trường cần ký trên tài liệu: Ai có quyền tạo và sửa mẫu khi chưa có yêu cầu ký?
Cách hỏi khác: Nhóm Quản trị mẫu được làm gì?
Người dùng thuộc nhóm Quản trị mẫu được quyền tạo, sửa, xóa và xem các mục mẫu khi mẫu đó chưa có yêu cầu ký.
Xem mục Phân quyền.

#### Các trường cần ký trên tài liệu: Người dùng mẫu có quyền gì đối với mẫu chưa có yêu cầu ký?
Cách hỏi khác: Nhóm Người dùng mẫu được quyền gì?
Người dùng thuộc nhóm Người dùng mẫu được quyền tạo, sửa, xóa các mục mẫu khi mẫu chưa có yêu cầu ký và thỏa mãn các điều kiện về quyền sở hữu tương tự.
Xem mục Phân quyền.

#### Các trường cần ký trên tài liệu: Người dùng mẫu có quyền xem mẫu khi nào?
Cách hỏi khác: Điều kiện để Người dùng mẫu xem mẫu là gì?
Người dùng thuộc nhóm Người dùng mẫu chỉ được xem các mục mẫu nếu họ là người được ủy quyền, thuộc nhóm quản lý mẫu hoặc là người dùng được chỉ định của mẫu đó.
Xem mục Phân quyền.

## Cấu hình trước khi dùng

Không có.

Các danh mục cần khai báo trước:
*   Mẫu Tài liệu
*   Loại
*   Người phụ trách

Các trường cần ký trên tài liệu:
*   Loại
*   Trang tài liệu
*   Vị trí X
*   Vị trí Y
*   Chiều rộng
*   Chiều cao

## Quy trình

Chứng từ không có trường trạng thái. Các bước chính của chức năng bao gồm:
- Các trường cần ký trên tài liệu.

## Hướng dẫn thao tác

1. Chọn menu tương ứng để bắt đầu quy trình.
2. Nhập các thông tin bắt buộc sau:
   - Loại
   - Trang tài liệu
   - Vị trí X
   - Vị trí Y
   - Chiều rộng
   - Chiều cao
3. Nhấn nút để lưu và tạo mới chứng từ.

Kết quả: Hệ thống tạo mới chứng từ với các thông tin đã nhập.

### Chứng từ
Các trường cần ký trên tài liệu:
- Loại
- Trang tài liệu
- Vị trí X
- Vị trí Y
- Chiều rộng
- Chiều cao

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản ký duyệt chứng từ
Chứng từ không có trường trạng thái. Quy trình thực hiện dựa trên các trường cần ký trên tài liệu.

1. Người dùng nhập các thông tin cần thiết vào chứng từ.
2. Người dùng thực hiện ký trên các trường cần ký trên tài liệu.
3. Hệ thống tự điền các trường hệ thống [?].
4. Hệ thống sinh chứng từ.
5. Hệ thống ghi nhận bút toán Nợ/Có với tài khoản lấy từ các trường cấu hình.

Số liệu minh họa:
- Số tiền: 1.000.000 VNĐ (số liệu minh họa).
- Tài khoản Nợ: lấy từ trường cấu hình.
- Tài khoản Có: lấy từ trường cấu hình.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (13 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Mẫu Tài liệu | Document Template | Chọn mẫu tài liệu chuẩn cho việc soạn thảo. | Tùy chỉnh Xboss |
| Loại | Type | Chọn loại mục chữ ký. | Tùy chỉnh Xboss |
| Bắt buộc | Required | Xác định trường thông tin bắt buộc. | Tùy chỉnh Xboss |
| Người phụ trách | Responsible | Chọn người chịu trách nhiệm cho mục chữ ký. | Tùy chỉnh Xboss |
| Tuỳ chọn để chọn lựa | Selection options | Chọn các tùy chọn cho trường lựa chọn. | Tùy chỉnh Xboss |
| Tên Trường | Field Name | Đặt tên cho trường thông tin. | Tùy chỉnh Xboss |
| Trang tài liệu | Document Page | Xác định số trang của tài liệu. | Tùy chỉnh Xboss |
| Vị trí X | Position X | Xác định tọa độ X trên trang. | Tùy chỉnh Xboss |
| Vị trí Y | Position Y | Xác định tọa độ Y trên trang. | Tùy chỉnh Xboss |
| Chiều rộng | Width | Xác định chiều rộng của trường. | Tùy chỉnh Xboss |
| Chiều cao | Height | Xác định chiều cao của trường. | Tùy chỉnh Xboss |
| Căn chỉnh | Alignment | Chọn kiểu căn chỉnh văn bản. | Tùy chỉnh Xboss |
| Giao dịch | Transaction Id | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Mẫu Tài liệu | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Loại | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Bắt buộc | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Người phụ trách | Người dùng nhập | - | - | Luôn sửa được |
| Tuỳ chọn để chọn lựa | Người dùng nhập | - | - | Luôn sửa được |
| Tên Trường | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Trang tài liệu | Người dùng nhập | mặc định 1 | Luôn bắt buộc | Luôn sửa được |
| Vị trí X | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Vị trí Y | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Chiều rộng | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Chiều cao | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Căn chỉnh | Người dùng nhập | mặc định center | Luôn bắt buộc | Luôn sửa được |
| Giao dịch | Người dùng nhập | - | - | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Bắt buộc: mặc định True
- Tên Trường: mặc định tính lúc tạo mới [Code]
- Trang tài liệu: mặc định 1
- Căn chỉnh: mặc định center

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
- Việc thêm chứng từ chưa xác định [?].
- Việc xóa chứng từ chưa xác định [?].

Sửa chứng từ
- Việc sửa chứng từ chưa xác định [?].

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
| sign user | có | có | có | có |

Hệ thống phân quyền dựa trên quyền truy cập mẫu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản trị mẫu được quyền tạo, sửa, xóa và xem các mục mẫu khi mẫu đó chưa có yêu cầu ký. Người dùng thuộc nhóm Người dùng mẫu chỉ được xem các mục mẫu nếu họ là người được ủy quyền, thuộc nhóm quản lý mẫu hoặc là người dùng được chỉ định của mẫu đó. Riêng quyền tạo, sửa, xóa các mục mẫu của nhóm Người dùng mẫu chỉ được thực hiện khi mẫu chưa có yêu cầu ký và thỏa mãn các điều kiện về quyền sở hữu tương tự.

Quy tắc lọc bản ghi áp dụng cho nhóm Quản trị mẫu và Người dùng mẫu. Hệ thống gộp quyền truy cập mẫu từ các nhóm và áp dụng đồng thời các quy tắc lọc. Vì hệ thống không có trường công ty trên mẫu và không có quy tắc lọc theo công ty, người dùng có thể thấy dữ liệu của tất cả công ty. Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm quyền của người dùng. Các chức năng chạy vượt phân quyền chưa xác định [?].

> **Lưu ý:** Quyền của người dùng được xác định dựa trên sự kết hợp giữa quyền truy cập mẫu và các quy tắc lọc bản ghi cụ thể cho từng nhóm.

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-198 | Trường Lựa chọn lựa chọn không xuất hiện trên bất kỳ giao diện nào. | Việc thiếu hiển thị không ảnh hưởng đến tính năng nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/sign_item.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các mục đích kỹ thuật hoặc mở rộng trong tương lai. |
| HT-KT-199 | Trường Tên trường không xuất hiện trên bất kỳ giao diện nào. | Việc thiếu hiển thị không ảnh hưởng đến tính toán kế toán hoặc quy trình nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/sign_item.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các mục đích kỹ thuật hoặc báo cáo nội bộ. |
| HT-KT-200 | Trường Căn chỉnh không xuất hiện trên bất kỳ giao diện nào. | - | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/sign_item.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các mục đích kỹ thuật hoặc ẩn. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/sign_item.md](../../_tech/ke_toan_tai_chinh/sign_item.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
