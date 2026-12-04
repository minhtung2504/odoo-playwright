---
title: Mẫu phúc lợi của nhân viên
linh_vuc: Nhân sự & Lương
loai: chung_tu
model: hr.advantage.template
do_tin_cay: Code+View
cap_nhat: 2026-11-26
---
# Mẫu phúc lợi của nhân viên

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-26 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Mẫu phúc lợi của nhân viên
- [Ai thao tác](#phân-quyền): nhân viên lương
- [Quy trình](#quy-trình): Người dùng chọn mẫu phúc lợi rồi nhấn nút cập nhật để hệ thống cập nhật thông tin dựa trên dữ liệu hiện tại
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): nút Update Contract Advantages cho phép cập nhật phúc lợi hàng tháng dựa trên mẫu phúc lộc của chức vụ hiện tại
- [Chặn chính](#quy-tắc-chặn): hệ thống báo lỗi khi lưu thay đổi số tiền hàng tháng giới hạn thấp hoặc giới hạn trên nếu không thỏa mãn điều kiện
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Mẫu phúc lợi của nhân viên: Hệ thống cập nhật dữ liệu như thế nào khi bấm Update Contract Advantages?
Cách hỏi khác: Cơ chế cập nhật của nút Update Contract Advantages là gì?
Hệ thống cập nhật Phúc lộc hàng tháng của tất cả hợp đồng liên quan đến Chức vụ này để giống với thiết lập tại Chức vụ. Ví dụ số liệu minh họa: Chức vụ có phúc lợi hàng tháng gồm mẫu A (100.000) và mẫu B (200.000). Hợp đồng nhân viên hiện có phúc lộc hàng tháng khác. Sau khi chạy, tất cả hợp đồng liên quan đến Chức vụ này sẽ được cập nhật thành mẫu A (100.000) và mẫu B (200.000). Xem mục Nút bấm và chức năng.

#### Mẫu phúc lợi của nhân viên: Tại sao không lưu được thay đổi cho Số tiền hàng tháng và Giới hạn Thấp?
Cách hỏi khác: Lỗi The Lower Bound must be less than or equal to the Monthly Amount là gì?
Hệ thống báo lỗi "The Lower Bound must be less than or equal to the Monthly Amount" khi bạn lưu thay đổi Số tiền hàng tháng, Giới hạn Thấp hoặc Tiền tệ. Cách xử lý chưa xác định [?]. Xem mục Quy tắc chặn.

#### Mẫu phúc lợi của nhân viên: Tại sao không lưu được thay đổi cho Số tiền hàng tháng và Giới hạn Trên?
Cách hỏi khác: Lỗi The Upper Bound must be greater than or equal to the Monthly Amount là gì?
Hệ thống báo lỗi "The Upper Bound must be greater than or equal to the Monthly Amount" khi bạn lưu thay đổi Số tiền hàng tháng, Giới hạn Trên hoặc Tiền tệ. Cách xử lý chưa xác định [?]. Xem mục Quy tắc chặn.

#### Mẫu phúc lợi của nhân viên: Hệ thống tự động điền trường nào khi tạo mới mẫu phúc lợi?
Cách hỏi khác: Trường nào được tự động điền khi tạo mới?
Hệ thống mặc định điền trường Công ty lúc tạo mới. Xem mục Giá trị tự động điền.

#### Ai có quyền cập nhật mẫu phúc lợi của nhân viên?
Cách hỏi khác: Ai được phép chỉnh sửa mẫu phúc lợi?; Phân quyền mẫu phúc lợi như thế nào?
Người dùng thuộc nhóm Nhân viên lương có quyền Đọc, Gị, Tạo và Xóa trên mẫu lợi ích nhân sự. Người dùng thuộc nhóm Nhân viên chỉ có quyền Đọc.
Xem mục Phân quyền.

#### Mẫu phúc lợi của nhân viên: Trường Công ty khi tạo mới được lấy từ đâu?
Cách hỏi khác: Công ty tự động điền như thế nào?; Trường Công ty lấy từ đâu?
Trường Công ty mặc định tính lúc tạo mới.
Xem mục Giá trị tự động điền.

#### Mẫu phúc lợi của nhân viên: Hệ thống cập nhật dữ liệu như thế nào khi nhấn Update Contract Advantages?
Cách hỏi khác: Cơ chế cập nhật của nút Update Contract Advantages?; Cập nhật phúc lợi hợp đồng như thế nào?
Hệ thống cập nhật Phúc lộc hàng tháng của tất cả hợp đồng liên quan đến Chức vụ để giống với thiết lập tại Chức vụ.
Ví dụ số liệu minh họa:
- Đầu vào: Chức vụ có phúc lợi hàng tháng gồm mẫu A (100.000) và mẫu B (200.000). Hợp đồng nhân viên hiện có phúc lộc hàng tháng khác.
- Đầu ra: Tất cả hợp đồng liên quan đến Chức vụ này sẽ được cập nhật thành mẫu A (100.000) và mẫu B (200.000).
Xem mục Nút bấm và chức năng.

#### Mẫu phúc lợi của nhân viên: Các trường nào được tự động cập nhật khi lưu?
Cách hỏi khác: Giới hạn Thấp và Giới hạn Trên tự động điền thế nào?; Trường nào tự động cập nhật khi lưu?
Hệ thống tự động cập nhật trường Giới hạn Thấp và Giới hạn Trên khi lưu.
Xem mục Giá trị tự động điền.

#### Mẫu phúc lợi của nhân viên: Hệ thống báo lỗi gì khi lưu thay đổi Số tiền hàng tháng và Giới hạn Thấp?
Cách hỏi khác: Lỗi khi lưu Số tiền hàng tháng và Giới hạn Thấp là gì?; Tại sao không lưu được Số tiền hàng tháng?
Hệ thống báo lỗi "The Lower Bound must be less than or equal to the Monthly Amount".
Xem mục Quy tắc chặn.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập đường dẫn: Payroll ‣ Configuration ‣ Payroll Entry ‣ HR Advantage Templates.

Các danh mục cần khai báo trước:
*   Công ty
*   Tiền tệ

Các trường bắt buộc nhập:
*   Tên
*   Giới hạn Thấp
*   Giới hạn Trên

Cách cấp số chứng từ: không có.

## Quy trình

Mẫu phúc lợi của nhân viên không có trường trạng thái.

### Các bước chính của chức năng
1. Người dùng chọn mẫu phúc lợi cần cập nhật.
2. Người dùng nhấn nút Update Contract Advantages.
3. Hệ thống thực hiện cập nhật thông tin dựa trên dữ liệu hiện tại.

> **Lưu ý:** Hệ thống chưa xác định hành vi cụ thể của nút **Update Contract Advantages** [?].

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Cập nhật quyền lợi hợp đồng

1. Chọn nút Update Contract Advantages.
2. Nhập thông tin vào các trường: Tên, Giới hạn Thấp, Giới hạn Trên.
3. Hệ thống lưu thay đổi.

Kết quả: Thông tin quyền lợi hợp đồng được cập nhật.

## Kịch bản minh họa

Người dùng thực hiện cập nhật phúc lợi cho các hợp đồng dựa trên cấu hình của Chức vụ.

Kịch bản cập nhật phúc lợi hàng tháng

1. Người dùng chọn mẫu phúc lợi cần cập nhật.
2. Người dùng nhấn nút Update Contract Advantages.
3. Hệ thống mở cửa sổ thiết lập phúc lợi hàng tháng dựa trên mẫu phúc lợi của Chức vụ hiện tại.
4. Hệ thống cập nhật Phúc lợi hàng tháng của tất cả hợp đồng liên quan đến Chức vụ này để giống với thiết lập tại Chức vụ.
5. Hệ thống cập nhật thông tin dựa trên dữ liệu hiện tại.

Số liệu minh họa:
- Đầu vào: Chức vụ có phúc lị hàng tháng gồm mẫu A (100.000) và mẫu B (200.000). Hợp đồng nhân viên hiện có phúc lợi hàng tháng khác.
- Đầu ra: Tất cả hợp đồng liên quan đến Chức vụ này được cập nhật thành mẫu A (100.000) và mẫu B (200.000).

Trạng thái và chứng từ:
- Mẫu phúc lợi của nhân viên không có trường trạng thái.
- Chưa xác định [?] chứng từ được sinh ra từ quá trình này.
- Chưa xác định [?] bút toán Nợ/Có phát sinh từ quá trình này.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (8 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tên | Name | Tên của phúc lợi. | Tùy chỉnh Xboss |
| Số tiền hàng tháng | Amount | Số tiền hàng tháng cho phúc lợi này. | Tùy chỉnh Xboss |
| Giới hạn Thấp | Lower Bound | Giới hạn thấp được chủ sử dụng cho phép. | Tùy chỉnh Xboss |
| Giới hạn Trên | Upper Bound | Giới hạn trên được chủ sử dụng cho phép. | Tùy chỉnh Xboss |
| Công ty | Company | Công ty áp dụng phúc lợi. | Tùy chỉnh Xboss |
| Tiền tệ | Currency Id | Tiền tệ sử dụng cho phúc lị. | Tùy chỉnh Xboss |
| Chức vụ | Job Positions | The job positions that are applied with this advantage template. when selecting this allowance template and related job position on employee contract, this allowance amount will be set as default value on contract. | Tùy chỉnh Xboss |
| Nhân tố Tăng ca | Overtime Base Factor | If enabled, advantages of this template will be added into the contract's Overtime Base Amount for overtime calculation. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tên | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Số tiền hàng tháng | Người dùng nhập | - | - | Luôn sửa được |
| Giới hạn Thấp | Tự tính | tự tính từ Tiền tệ, Số tiền hàng tháng (có lưu) | Luôn bắt buộc | Luôn sửa được |
| Giới hạn Trên | Tự tính | tự tính từ Tiền tệ, Số tiền hàng tháng (có lưu) | Luôn bắt buộc | Luôn sửa được |
| Công ty | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Tiền tệ | Tự lấy | lấy từ Công ty | - | Luôn sửa được |
| Chức vụ | Người dùng nhập | - | - | Luôn sửa được |
| Nhân tố Tăng ca | Người dùng nhập | - | - | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Công ty: mặc định tính lúc tạo mới [Code]

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Giới hạn Thấp, Giới hạn Trên

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Update Contract Advantages | luôn hiện | hr manager | Tùy chỉnh Xboss | có |

#### Update Contract Advantages
- Kích hoạt: nút Update Contract Advantages trên Mẫu phúc lợi của nhân viên
- Ai được chạy: hr manager. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống mở cửa sổ để thiết lập phúc lợi hàng tháng dựa trên mẫu phúc lợi của Chức vụ hiện tại.
  2. Hệ thống cập nhật Phúc lợi hàng tháng của tất cả hợp đồng liên quan đến Chức vụ này để giống với thiết lập tại Chức vụ.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: Phúc lợi hàng tháng của các hợp đồng liên quan được thay đổi; chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được
- Ví dụ (số liệu minh họa):
  - Đầu vào: Chức vụ có phúc lợi hàng tháng gồm mẫu A (100.000) và mẫu B (200.000). Hợp đồng nhân viên hiện có phúc lợi hàng tháng khác.
  - Đầu ra: Tất cả hợp đồng liên quan đến Chức vụ này sẽ được cập nhật thành mẫu A (100.000) và mẫu B (200.000).

## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Số tiền hàng tháng, Giới hạn Thấp, Tiền tệ | "The Lower Bound must be less than or equal to the Monthly Amount" | [?] |
| Lưu thay đổi Số tiền hàng tháng, Giới hạn Trên, Tiền tệ | "The Upper Bound must be greater than or equal to the Monthly Amount" | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Mẫu phúc lợi của nhân viên | Chưa xác định [?] | Chưa xác định [?] |

| Hành động | Điều kiện |
| :--- | :--- |
| Thêm | Chưa xác định [?] |
| Xóa | Chưa xác định [?] |
| Xóa chứng từ | Chưa xác định [?] |

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Mẫu phúc lợi của nhân viên không có cấu hình chạy tự động theo lịch trình (Cron).

Hệ thống hỗ trợ thực hiện các hành động tự động sau:
*   Cập nhật phúc lợi của vị trí công việc: Thực hiện cập nhật dữ liệu phúc lợi dựa trên vị trí công việc.
*   Tạo phúc lộc của vị trí công việc: Thực hiện tạo dữ liệu phúc lợi cho vị trí công việc.

Các hành động này được thực hiện thông qua các hành động máy chủ (Server Actions).

Theo dõi thay đổi
Hệ thống ghi lại lịch sử thay đổi cho các trường sau:
*   Tên
*   Số tiền hàng tháng
*   Giới hạn Thấp
*   Giới hạn Trên
*   Công ty
*   Tiền tệ

## Liên kết phân hệ khác

Không có phát sinh sang phân hệ khác trong dữ kiện.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Officer | có | có | có | có |
| Officer: Manage all employees | có | - | - | - |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Nhân viên lương có quyền Đọc, Ghi, Tạo và Xóa trên mẫu lợi ích nhân sự. Người dùng thuộc nhóm Nhân viên chỉ có quyền Đọc.

Quy tắc lọc bản ghi áp dụng cho mọi người, chỉ cho phép xem dữ liệu thuộc công ty đang chọn hoặc không thuộc công ty nào. Hệ thống kiểm tra quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc. Đối với các bản ghi thuộc nhiều công ty, hệ thống kiểm tra trường Công ty và áp dụng quy tắc lọc tương ứng.

Các chức năng và nút Cập nhật lợi ích hợp đồng bị ẩn đối với các nhóm không được cấp quyền. Hệ thống có chức năng chạy quyền hệ thống để thực hiện các tác vụ vượt phân quyền.

Vai trò của người dùng được xác định dựa trên các nhóm kế thừa:
- Nhân viên lương: Kế thừa từ Trưởng nhóm lương, Nhân viên, và Quản lý hợp đồng nhân viên.
- Nhân viên: Kế thừa từ Người dùng.

Các quyền cụ thể cho từng vai trò chưa xác định [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Chức vụ | Danh sách dòng con của chứng từ | Phúc lợi của nhân viên trên vị trí công việc |

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/hr_advantage_template.md](../../_tech/nhan_su_luong/hr_advantage_template.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
