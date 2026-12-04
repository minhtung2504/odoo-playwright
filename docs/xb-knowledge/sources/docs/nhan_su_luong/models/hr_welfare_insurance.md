---
title: Bảo hiểm phúc lợi
linh_vuc: Nhân sự & Lương
loai: chung_tu
model: hr.welfare.insurance
do_tin_cay: Code+View
cap_nhat: 2026-11-26
---
# Bảo hiểm phúc lợi

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-26 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Bảo hiểm phúc lợi là loại chứng từ dùng để quản lý các loại bảo hiểm phúc lợi.
- [Ai thao tác](#phân-quyền): Người dùng thuộc nhóm Nhân sự có quyền xem tạo sửa và xóa bản ghi bảo hiểm phúc lợi.
- [Quy trình](#quy-trình): Mới sang Đang chạy và Đang chạy sang Đã hết hạn.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Nút Tạo và nút Lưu
- [Chặn chính](#quy-tắc-chặn): Số tiền phải lớn hơn 0 và Ngày hết hạn không được trước Ngày hiệu lực.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Bảo hiểm phúc lợi: Tại sao không lưu được khi Ngày hết hạn trước Ngày hiệu lực?
Cách hỏi khác: Lỗi ngày hết hạn; Tại sao không lưu được khi chọn ngày sai?
Hệ thống yêu cầu Ngày hết hạn không được trước Ngày hiệu lực. Người dùng cần kiểm tra lại các ngày đã chọn.
Xem mục Quy tắc chặn.

#### Bảo hiểm phúc lợi: Nhấn nút Lưu khi tạo mới có tác dụng gì?
Cách hỏi khác: Lưu bản ghi mới làm gì?; Nút Lưu có chức năng gì?
Hệ thống tạo mới bản ghi Bảo hiểm phúc lợi với các thông tin đã nhập.
Xem mục Tạo mới Bảo hiểm phúc lợi.

#### Bảo hiểm phúc lợi: Khi tạo mới hệ thống tự động điền những gì?
Cách hỏi khác: Tình trạng mặc định là gì?; Tiền tệ mặc định là gì?
Hệ thống mặc định Tình trạng là Mới và Tiền tệ được tính lúc tạo mới.
Xem mục Giá trị tự động điền.

#### Bảo hiểm phúc lợi: Khi nào trạng thái chuyển từ Mới sang Đang chạy?
Cách hỏi khác: Làm sao để chuyển sang Đang chạy?; Điều kiện chuyển trạng thái?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### Bảo hiểm phúc lợi: Làm thế nào để xóa bản ghi?
Cách hỏi khác: Cách xóa bảo hiểm phúc lợi?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### Bảo hiểm phúc lợi: Hệ thống kiểm tra điều kiện gì khi lưu?
Cách hỏi khác: Điều kiện lưu bảo hiểm phúc lợi; Kiểm tra khi lưu
Hệ thống kiểm tra số tiền phải lớn hơn 0. Hệ thống kiểm tra Ngày hết hạn không được trước Ngày hiệu lực.
Xem mục Sửa và xóa theo trạng thái.

#### Bảo hiểm phúc lợi: Ai có quyền thực hiện các thao tác trên bảo hiểm phúc lợi?
Cách hỏi khác: Ai được làm bảo hiểm phúc lợi; Phân quyền bảo hiểm phúc lợi
Người dùng thuộc nhóm Nhân sự có quyền xem, tạo, sửa và xóa bản ghi bảo hiểm phúc lợi. Hệ thống kiểm tra quyền dựa trên các nhóm người dùng và quy tắc toàn cục.
Xem mục Phân quyền.

#### Bảo hiểm phúc lợi: Tình trạng mặc định khi tạo mới là gì?
Cách hỏi khác: Tình trạng mặc định; Khi tạo mới tình trạng là gì
Tình trạng mặc định là Mới.
Xem mục Giá trị tự động điền.

#### Bảo hiểm phúc lợi: Tiền tệ được lấy từ đâu khi tạo mới?
Cách hỏi khác: Tiền tệ mặc định là gì; Tiền tệ lấy từ đâu
Tiền tệ mặc định tính lúc tạo mới.
Xem mục Giá trị tự động điền.

## Cấu hình trước khi dùng

Đường dẫn menu: không có.
Danh mục cần khai báo trước:
- Đơn vị cung cấp
- Tiền tệ
- Người dùng
- Nhân viên
- Công ty
Tham số cần bật: không có.
Cách cấp số chứng từ: không có.

## Quy trình

Mới -> Đang chạy -> Đã hết hạn

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Mới | Đang chạy | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |
| Đang chạy | Đã hết hạn | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới Bảo hiểm phúc lợi

1. Chọn menu Bảo hiểm phúc lợi.
2. Nhấn nút Tạo.
3. Nhập các thông tin bắt buộc:
   - Đơn vị cung cấp
   - Ngày hiệu lực
   - Người thụ hưởng
4. Nhấn nút Lưu.

Kết quả: Hệ thống tạo mới bản ghi Bảo hiểm phúc lợị với các thông tin đã nhập.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản Bảo hiểm phúc lợi

Hiện tại, quy trình chuyển đổi trạng thái từ Mới sang Đang chạy và từ Đang chạy sang Đã hết hạn chưa xác định [?]. Do thiếu dữ kiện về các bước thực hiện, nút bấm hoặc điều kiện chuyển đổi, kịch bản chi tiết không thể thiết lập.

Hệ thống chưa có công thức tính và không có liên kết phát sinh sang phân hệ khác trong dữ kiện.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (11 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Số thẻ BHSK | Welfare No | Số thẻ BHSK dùng để định danh thẻ. | Tùy chỉnh Xboss |
| Đơn vị cung cấp | Welfare Vendor | Đơn vị cung cấp dùng để chọn nhà cung cấp. | Tùy chỉnh Xboss |
| Số tiền | Amount | Số tiền dùng để ghi nhận giá trị thẻ. | Tùy chỉnh Xboss |
| Ngày hiệu lực | Effective Date | Ngày hiệu lực dùng để xác định thời điểm bắt đầu. | Tùy chỉnh Xboss |
| Ngày hết hạn | Expired Date | Ngày hết hạn dùng để xác định thời điểm kết thúc. | Tùy chỉnh Xboss |
| Người thụ hưởng | Beneficiary | Người thụ hưởng dùng để ghi nhận tên người nhận. | Tùy chỉnh Xboss |
| Tình trạng | Status | Tình trạng dùng để theo dõi trạng thái thẻ. | Tùy chỉnh Xboss |
| Tiền tệ | Currency | Tiền tệ dùng để chọn loại tiền tệ. | Tùy chỉnh Xboss |
| Người dùng | User | Người dùng dùng để xác định người tạo/cửa. | Tùy chỉnh Xboss |
| Nhân viên | Employee | Nhân viên dùng để liên kết với hồ sơ nhân viên. | Tùy chỉnh Xboss |
| Công ty | Company | Công ty dùng để xác định đơn vị quản lý. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Số thẻ BHSK | Người dùng nhập | - | Luôn bắt buộc trên màn hình | Luôn sửa được |
| Đơn vị cung cấp | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Số tiền | Người dùng nhập | - | - | Luôn sửa được |
| Ngày hiệu lực | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Ngày hết hạn | Người dùng nhập | - | - | Luôn sửa được |
| Người thụ hưởng | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Tình trạng | Người dùng nhập | mặc định Mới | - | Luôn sửa được |
| Tiền tệ | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Người dùng | Tự lấy | lấy từ Nhân viên | - | Luôn sửa được |
| Nhân viên | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Công ty | Tự tính | tự tính từ Nhân viên, Người dùng (có lưu) | - | Không sửa tay (tự tính hoặc tự lấy) |

### Trường lựa chọn

Giá trị của Tình trạng:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Mới | - |
| Đang chạy | - |
| Đã hết hạn | - |

## Giá trị tự động điền

Lúc tạo mới:
- Tình trạng: mặc định Mới
- Tiền tệ: mặc định tính lúc tạo mới [Code]

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Công ty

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
| Lưu thay đổi Số tiền | "Amount must be greater than 0 !" | [?] |
| Lưu thay đổi Ngày hiệu lực, Ngày hết hạn | "The Expired Date cannot be earlier than the Effective Date." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Mới | Đang chạy | Đã hết hạn |
| :--- | :--- | :--- | :--- |
| Công ty | Không sửa tay (tự tính hoặc tự lấy) | Không sửa tay (tự tính hoặc tự lấy) | Không sửa tay (tự tính hoặc tự lấy) |

Thêm và xóa chứng từ

*   Thêm: Chưa xác định [?].
*   Xóa: Chưa xác định [?].

> **Lưu ý:** Hệ thống kiểm tra số tiền phải lớn hơn 0.
> **Lưu ý:** Hệ thống kiểm tra Ngày hết hạn không được trước Ngày hiệu lực.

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
| user | có | - | - | - |
| Officer: Manage all employees | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Nhân sự có quyền xem, tạo, sửa và xóa bản ghi bảo hiểm phúc lợi. Quy tắc lọc bản ghi áp dụng cho mọi người, chỉ cho phép xem dữ liệu của công ty đang chọn. Hệ thống kiểm tra quyền dựa trên các nhóm người dùng và quy tắc toàn cục. Đối với dữ liệu đa công ty, hệ thống kiểm tra trường Công ty và áp dụng quy tắc lọc theo công ty. Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Hệ thống có chức năng chạy vượt phân quyền cho các tác vụ quản trị. Vai trò cụ thể của từng nhóm người dùng chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-034 | Trường User không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ vì trường này được thiết lập để lấy dữ liệu liên quan từ hồ sơ nhân viên. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_welfare_insurance.md#trường) | Giữ nguyên vì trường này phục vụ mục đích tính toán và liên kết dữ liệu. |
| HT-NS-035 | Trường Nhân viên không xuất hiện trên bất kỳ giao diện người dùng nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_welfare_insurance.md#trường) | Giữ nguyên vì trường này vẫn cần thiết cho việc tính toán và ràng buộc dữ liệu. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/hr_welfare_insurance.md](../../_tech/nhan_su_luong/hr_welfare_insurance.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
