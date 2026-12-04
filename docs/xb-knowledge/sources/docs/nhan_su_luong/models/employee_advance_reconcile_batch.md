---
title: Đối soát hàng loạt
linh_vuc: Nhân sự & Lương
loai: wizard
model: employee.advance.reconcile.batch
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Đối soát hàng loạt

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Đối soát hàng loạt là chức năng cho phép tạo chứng từ Đối soát cho từng nhân viên thuộc danh sách đối soát.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Chọn các bản ghi cần đối soát và nhấn nút Generate để thực hiện xử lý.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Nút Generate tìm kiếm khoản tạm ứng đã hoàn thành và tạo bản ghi Đối soát cho nhân viên thỏa mãn điều kiện.
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): Hệ thống tự động tạo chứng từ Đối soát cho từng nhân viên thuộc danh sách đối soát.

## Hỏi đáp nhanh

#### Đối soát hàng loạt: Hệ thống tự động tạo chứng từ gì khi tạo mới?
Cách hỏi khác: Tạo mới chứng từ Đối soát hàng loạt thì có gì tự động?; Khi tạo mới có tự tạo chứng từ nào không?
Hệ thống tự động tạo chứng từ Đối soát cho từng nhân viên thuộc danh sách đối soát. Chứng từ được tạo với các thông tin gồm Ngày, Nhật ký và Nhân viên. Xem mục Liên kết phân hệ khác.

#### Đối soát hàng loạt: Các thông tin nào được tự động lấy khi tạo chứng từ Đối soát?
Cách hỏi khác: Thông tin nào được lấy tự động?; Các trường nào tự động điền?
Ngày và Nhật ký lấy từ dữ liệu trên chứng từ Đối soát hàng loạt. Nhân viên lấy từ danh sách nhân viên thỏa mãn điều kiện lọc. Xem mục Liên kết phân hệ khác.

#### Đối soát hàng loạt: Khi tạo mới chứng từ, các trường nào được mặc định?
Cách hỏi khác: Trường nào tự động điền khi tạo mới?; Mặc định các trường nào?
Ngày mặc định là ngày hiện tại. Sổ nhật ký tạm ứng nhân viên mặc định là sổ nhật ký mặc định. Xem mục Giá trị tự động điền.

#### Đối soát hàng loạt: Hệ thống lọc danh sách nhân viên dựa trên điều kiện nào?
Cách hỏi khác: Điều kiện lọc nhân viên là gì?; Làm sao để hệ thống xác định danh sách nhân viên?
Hệ thống xác định danh sách nhân viên có trong danh sách chọn và có khoản tạm ứng chưa đối soát dựa trên ngày đối soát và công ty. Xem mục Nút bấm và chức năng.

#### Đối soát hàng loạt: Ai có quyền thực hiện các thao tác trên chứng từ này?
Cách hỏi khác: Ai được phép làm; phân quyền như thế nào
Người dùng thuộc nhóm Người dùng kế toán và Người dùng tạm ứng nhân viên đều có quyền xem, tạo và chỉnh sửa bản ghi nhưng không có quyền xóa. Xem mục Phân quyền.

#### Đối soát hàng loạt: Nút Generate thực hiện những gì?
Cách hỏi khác: Nút Generate làm gì; chức năng của nút Generate
Hệ thống tìm kiếm các khoản tạm ứng đã hoàn thành thuộc cùng sổ nhật ký với dữ liệu trên chứng từ. Hệ thống xác định danh sách nhân viên có trong danh sách chọn và có khoản tạm ứng chưa đối soát dựa trên ngày đối soát và công ty. Hệ thống tạo các bản ghi Đối soát cho từng nhân viên thỏa mãn điều kiện. Xem mục Nút bấm và chức năng.

#### Đối soát hàng loạt: Các trường Ngày và Sổ nhật ký tạm ứng nhân viên tự động điền giá trị nào khi tạo mới?
Cách hỏi khác: Giá trị mặc định của Ngày và Sổ nhật ký; tự động điền gì
Ngày mặc định là ngày hiện tại. Sổ nhật ký tạm ứng nhân viên mặc định là sổ nhật ký mặc định. Xem mục Giá trị tự động điền.

#### Đối soát hàng loạt: Hệ thống tạo ra những gì sau khi nhấn nút Generate?
Cách hỏi khác: Kết quả của nút Generate; sinh ra cái gì
Hệ thống sinh các bản ghi Đối soát và bút toán Nợ/Có theo trường cấu hình. Xem mục Nút bấm và chức năng.

#### Đối soát hàng loạt: Các bút toán Nợ/Có của chứng từ Đối soát được xác định như thế nào?
Cách hỏi khác: Cách tính bút toán; lấy từ đâu
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập đường dẫn: Employee Advance ‣ Accounting ‣ Reconcile Batches.

Danh mục cần khai báo trước:
- Sổ nhật ký tạm ứng nhân viên.

Tham số cần bật: không có.

Cách cấp số chứng từ: không có.

## Quy trình

Đối soát hàng loạt không có trường trạng thái.

### Các bước chính của chức năng
1. Chọn các bản ghi cần đối soát.
2. Nhấn nút Generate để thực hiện xử lý.

### Chuyển đổi trạng thái
| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| - | - | - | - | - |
| - | - | - | - | - |

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới đối soát hàng loạt

1. Chọn nút Generate.
2. Nhập thông tin vào các trường bắt buộc:
   - Ngày
   - Sổ nhật ký tạm ứng nhân viên
3. Hệ thống tạo mới chứng từ đối soát hàng loạt.

Kết quả: Chứng từ được tạo với các thông tin cơ bản.

## Kịch bản minh họa

Mức tin cậy: [UI]

### Kịch bản đối soát nhân viên có khoản tạm ứng đã hoàn thành
Kịch bản này áp dụng khi nhân viên có khoản tạm ứng đã hoàn thành và cần được đối soát vào một ngày cụ thể.

1. Chọn các bản ghi cần đối soát và nhấn nút Generate.
2. Hệ thống tìm kiếm các khoản tạm ứng có trạng thái đã hoàn thành và thuộc cùng sổ nhật ký với dữ liệu trên chứng từ.
3. Hệ thống xác định danh sách nhân viên có trong danh sách chọn và có khoản tạm ứng chưa đối soát dựa trên ngày đối soát và công ty.
4. Hệ thống tạo các bản ghi Đối soát cho từng nhân viên thỏa mãn điều kiện.
5. Hệ thống tự động tạo chứng từ Đối soát với các thông tin sau:
   - Ngày: lấy từ trường Ngày của chứng từ Đối soát hàng loạt.
   - Nhật ký: lấy từ trường Nhật ký của chứng từ Đối soát hàng loạt.
   - Nhân viên: lấy từ danh sách nhân viên thỏa mãn điều kiện lọc.
6. Hệ thống sinh các bản ghi Đối soát và ghi nhận bút toán Nợ/Có dựa trên cấu hình tại trường Tài khoản kế toán của loại đối soát [?].

Số liệu minh họa:
- Ngày: 01/01/2024
- Nhật ký: Sổ chính
- Danh sách nhân viên: Nhân viên A
- Kết quả: Hệ thống tạo chứng từ Đối soát cho Nhân viên A với ngày 01/01/2024 và sổ nhật ký Sổ chính.

> **Lưu ý:** Các bút toán Nợ/Có của chứng từ Đối soát được xác định dựa trên cấu hình tại trường Tài khoản kế toán của loại đối soát [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (4 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Ngày | Date | - | Tùy chỉnh Xboss |
| Sổ nhật ký tạm ứng nhân viên | Employee Advance Journal | Chọn sổ nhật ký dành cho việc tạm ứng của nhân viên. | Tùy chỉnh Xboss |
| Miền nhân viên | Employee Domain | Lọc danh sách nhân viên theo điều kiện lọc. | Tùy chỉnh Xboss |
| Nhân viên | Employees | Chọn nhân viên tham gia vào việc tạm ứng. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Ngày | Người dùng nhập | mặc định fields.Date.today | Luôn bắt buộc | Luôn sửa được |
| Sổ nhật ký tạm ứng nhân viên | Người dùng nhập | mặc định _default_journal_id | Luôn bắt buộc | Luôn sửa được |
| Miền nhân viên | Tự tính | tự tính từ Sổ nhật ký tạm ứng nhân viên, Ngày | - | Luôn sửa được |
| Nhân viên | Người dùng nhập | - | - | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Ngày: mặc định fields.Date.today
- Sổ nhật ký tạm ứng nhân viên: mặc định _default_journal_id

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Generate | luôn hiện | - | Tùy chỉnh Xboss | có |

#### Generate
- Kích hoạt: nút Generate trên Đối soát hàng loạt
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống tìm kiếm các khoản tạm ứng có trạng thái đã hoàn thành và thuộc cùng sổ nhật ký với dữ liệu trên chứng từ.
  2. Hệ thống xác định danh sách nhân viên có trong danh sách chọn và có khoản tạm ứng chưa đối soát dựa trên ngày đối soát và công ty.
  3. Hệ thống tạo các bản ghi Đối soát cho từng nhân viên thỏa mãn điều kiện.
- Dữ liệu tự lấy: ngày, sổ nhật ký lấy từ dữ liệu trên chứng từ; nhân viên lấy từ danh sách nhân viên thỏa mãn điều kiện lọc
- Kết quả: sinh các bản ghi Đối soát; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

không có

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

Chi tiết điều kiện thay đổi

*   Thêm: Chưa xác định [?].
*   Xóa: Chưa xác định [?].
*   Xóa chứng từ: Chưa xác định [?].

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Khi tạo mới chứng từ Đối soát hàng loạt, hệ thống tự động tạo chứng từ Đối soát cho từng nhân viên thuộc danh sách đối soát.

Hệ thống thực hiện tạo chứng từ với các thông tin sau:
- Ngày: lấy từ trường Ngày của chứng từ Đối soát hàng loạt.
- Nhật ký: lấy từ trường Nhật ký của chứng từ Đối soát hàng loạt.
- Nhân viên: lấy từ danh sách nhân viên được lọc để đối soát.

> **Lưu ý:** Các bút toán Nợ/Có của chứng từ Đối soát được xác định dựa trên cấu hình tại trường Tài khoản kế toán của loại đối soát [?].

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| employee advance user | có | có | có | - |
| Show Full Accounting Features | có | có | có | - |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Người dùng kế toán và Người dùng tạm ứng nhân viên đều có quyền xem, tạo và chỉnh sửa bản ghi nhưng không có quyền xóa.

Quy tắc lọc bản ghi hiện chưa được thiết lập [?]. Hệ thống hỗ trợ đa công ty với trường công ty trên mẫu dữ liệu và quy tắc lọc theo công ty. Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Một số chức năng được thực thi với quyền hệ thống để vượt phân quyền khi cần thiết.

> **Lưu ý:** Quyền truy cập được gộp từ các nhóm người dùng mà thành viên thuộc về. Người dùng thuộc nhóm **Người dùng kế toán** có quyền truy cập bổ sung từ nhóm **Nhóm hóa đơn** và **Nhóm chỉ đọc**.

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/employee_advance_reconcile_batch.md](../../_tech/nhan_su_luong/employee_advance_reconcile_batch.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
