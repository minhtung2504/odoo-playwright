---
title: Nhập kho tài sản
linh_vuc: Kế toán & Tài chính
loai: wizard
model: asset.stock.in.wizard
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Nhập kho tài sản

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ Nhập kho tài sản
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Người dùng tạo mới chứng từ Nhập kho tài sản và nhấn nút Stock-in để thực hiện nhập kho.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Nút Stock-in thực hiện lệnh xử lý loại bỏ tài sản với ngữ cảnh nhập kho, vị trí kho và ngày nhập kho.
- [Chặn chính](#quy-tắc-chặn): Hệ thống báo lỗi khi bấm nút Stock-in nếu tài sản thiếu số lô hoặc số series hoặc ngày chuyển kho trước ngày nhập kho/mua hàng.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Nhập kho tài sản: Nút Stock-in thực hiện những gì?
Cách hỏi khác: Chức năng của nút Stock-in; Bấm Stock-in thì hệ thống làm gì?
Hệ thống kiểm tra ngày chuyển kho không được trước ngày nhập kho hoặc mua hàng trước đó. Hệ thống thực hiện lệnh xử lý loại bỏ tài sản với ngữ cảnh nhập kho, vị trí kho và ngày nhập kho. Trạng thái tài sản thay đổi và sinh chứng từ mới. Bút toán Nợ/Có được ghi theo trường cấu hình. Xem mục Nút bấm và chức năng.

#### Nhập kho tài sản: Tại sao không sửa được trường Tài sản?
Cách hỏi khác: Tại sao không chỉnh sửa được Tài sản?; Không sửa được trường Tài sản?
Nhập kho tài sản không thể chỉnh sửa thủ công trường Tài sản. Xem mục Sửa và xóa theo trạng thái.

#### Nhập kho tài sản: Hệ thống tự động điền thông tin nào khi tạo mới?
Cách hỏi khác: Thông tin nào tự động điền?
Ngày điều chuyển mặc định là thời điểm hiện tại. Tài sản và Địa điểm nhập kho tự điền lúc tạo mới. Xem mục Giá trị tự động điền.

#### Nhập kho tài sản: Trường Tài sản có thể sửa sau khi lưu không?
Cách hỏi khác: Có sửa được trường Tài sản không?; Tài sản có cho phép chỉnh sửa không?
Không. Hệ thống không cho phép chỉnh sửa thủ công trường Tài sản. Xem mục Sửa và xóa theo trạng thái.

#### Nhập kho tài sản: Ai có quyền thực hiện thao tác trên mẫu nhập kho tài sản?
Cách hỏi khác: Ai được quyền làm?
Nhóm quản lý tài sản kế toán được cấp quyền đọc, ghi, tạo và xóa đối với mẫu nhập kho tài sản. Nhóm này kế thừa quyền từ nhóm người dùng kế toán. Xem mục Phân quyền.

#### Nhập kho tài sản: Hệ thống báo lỗi gì khi bấm nút Stock-in nếu thiếu số lô/số series?
Cách hỏi khác: Lỗi gì khi thiếu số lô?; Báo lỗi gì khi bấm Stock-in nếu không có số lô?
Hệ thống báo "Emptying the Lot/Serial Number is not allowed when transfering!". Xem mục Quy tắc chặn.

#### Nhập kho tài sản: Hệ thống báo lỗi gì khi ngày chuyển kho trước ngày nhập kho/mua hàng?
Cách hỏi khác: Lỗi gì khi ngày chuyển kho không hợp lệ?; Báo lỗi gì khi ngày chuyển trước ngày mua?
Hệ thống báo "The Date of Transfer cannot be set before purchase date/stock input date!". Xem mục Quy tắc chặn.

#### Nhập kho tài sản: Các trường nào tự động điền khi tạo mới?
Cách hỏi khác: Trường nào tự điền?; Những gì tự động điền khi tạo mới?
Ngày điều chuyển, Tài sản và Địa điểm nhập kho tự điền lúc tạo mới. Xem mục Giá trị tự động điền.

## Cấu hình trước khi dùng

Đường dẫn menu mở chứng từ: không có.

Các danh mục cần khai báo trước:
*   Tài sản
*   Địa điểm nhập kho

Các tham số cần bật: không có.

Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ này không có trường trạng thái.

### Quy trình thực hiện
1. Tạo mới chứng từ Nhập kho tài sản.
2. Nhấn nút Stock-in để thực hiện nhập kho.

### Chuyển đổi trạng thái
| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| - | - | - | - | - |
| - | - | - | - | - |

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới
1. Chọn nút Stock-in.
2. Nhập các thông tin bắt buộc:
   - Tài sản
   - Ngày điều chuyển
   - Địa điểm nhập kho
3. Lưu chứng từ.

Kết quả: Hệ thống tạo mới chứng từ Nhập kho tài sản với các thông tin đã nhập.

## Kịch bản minh họa

Kịch bản này mô tả việc nhập kho tài sản khi tài sản đã được gán số lô hoặc số series.

1. Người dùng tạo mới chứng từ Nhập kho tài sản.
2. Người dùng nhập các thông tin cần thiết và nhấn nút Stock-in.
3. Hệ thống kiểm tra điều kiện: tài sản phải có số lô/số series. Nếu thiếu, hệ thống báo lỗi "Emptying the Lot/Serial Number is not allowed when transfering!".
4. Hệ thống kiểm tra ngày chuyển kho không được trước ngày nhập kho/mua hàng trước đó. Nếu vi phạm, hệ thống báo lỗi "The Date of Transfer cannot be set before purchase date/stock input date!".
5. Hệ thống thực hiện lệnh xử lý loại bỏ tài sản với ngữ cảnh nhập kho, vị trí kho và ngày nhập kho.
6. Hệ thống cập nhật trạng thái tài sản.
7. Hệ thống sinh chứng từ ở trạng thái chưa xác định [?].
8. Hệ thống ghi nhận bút toán Nợ/Có theo trường cấu hình.

Số liệu minh họa:
- Ngày nhập kho: 01/01/2024
- Số lượng: 1
- Tài khoản ghi nhận: lấy từ trường cấu hình

> **Lưu ý:** Hệ thống không cho phép hoàn tác sau khi thực hiện lệnh xử lý.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (3 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tài sản | Asset | Chọn tài sản cần điều chuyển. | Tùy chỉnh Xboss |
| Ngày điều chuyển | Date of Transfer | Ngày thực hiện việc điều chuyển. | Tùy chỉnh Xboss |
| Địa điểm nhập kho | Stock-in Location | Chọn địa điểm nhận hàng sau khi điều chuyển. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tài sản | Hệ thống điền | tự điền lúc tạo mới | Luôn bắt buộc | Không sửa tay |
| Ngày điều chuyển | Người dùng nhập | mặc định fields.Datetime.now | Luôn bắt buộc | Luôn sửa được |
| Địa điểm nhập kho | Người dùng nhập | tự điền lúc tạo mới | Luôn bắt buộc | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Ngày điều chuyển: mặc định fields.Datetime.now
- Tài sản: tự điền lúc tạo mới
- Địa điểm nhập kho: tự điền lúc tạo mới

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Stock-in | luôn hiện | - | Tùy chỉnh Xboss | có |

#### Stock-in
- Kích hoạt: nút Stock-in trên Nhập kho tài sản
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: tài sản phải có số lô/số series. Thiếu thì hệ thống báo "Emptying the Lot/Serial Number is not allowed when transfering!"
- Các bước xử lý:
  1. Hệ thống kiểm tra ngày chuyển kho không được trước ngày nhập kho/mua hàng trước đó. Thiếu thì hệ thống báo "The Date of Transfer cannot be set before purchase date/stock input date!"
  2. Hệ thống thực hiện lệnh xử lý loại bỏ tài sản với ngữ cảnh nhập kho, vị trí kho và ngày nhập kho.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trạng thái tài sản thay đổi; sinh chứng từ ở trạng thái chưa xác định [?]; bút toán Nợ/Có theo ghi theo trường cấu hình, không tự điền số tài khoản
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

Không có công thức tính riêng.

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Bấm nút Stock-in | "Emptying the Lot/Serial Number is not allowed when transfering!" | [?] |
| Bấm nút Stock-in | "The Date of Transfer cannot be set before purchase date/stock input date!" | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Tài sản | Không sửa tay | Không |

Chi tiết điều kiện:
- Nhập kho tài sản không thể chỉnh sửa thủ công trường Tài sản.
- Chưa xác định [?] điều kiện thêm hoặc xóa dữ liệu.
- Chưa xác định [?] trạng thái cho phép xóa chứng từ.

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
| Accounting Assets Management | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn nếu mẫu dữ liệu có trường công ty và có quy tắc lọc theo công ty. Quy tắc lọc toàn cục yêu cầu thỏa mãn đồng thời tất cả điều kiện, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện.

Nhóm quản lý tài sản kế toán được cấp quyền đọc, ghi, tạo và xóa đối với mẫu nhập kho tài sản. Nhóm này kế thừa quyền từ nhóm người dùng kế toán. Các trường, nút và menu sẽ bị ẩn nếu nhóm người dùng không có quyền truy cập. Chức năng tạo nhập kho tài sản được thực hiện vượt phân quyền để đảm bảo dữ liệu được ghi nhận chính xác.

Vai trò quản lý tài sản có quyền thực hiện các thao tác trên mẫu nhập kho tài sản [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-145 | Hệ thống thực hiện nhập kho từ Wizard cho quyền hệ thống để lấy thông tin vị trí kho và cập nhật trạng thái sản phẩm. | Hệ thống cập nhật dữ liệu vị trí kho khi thực hiện chuyển đổi trạng thái sản phẩm. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/asset_stock_in_wizard.md#chuỗi-hàm-và-ghi-đè) | Giữên |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/asset_stock_in_wizard.md](../../_tech/ke_toan_tai_chinh/asset_stock_in_wizard.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
