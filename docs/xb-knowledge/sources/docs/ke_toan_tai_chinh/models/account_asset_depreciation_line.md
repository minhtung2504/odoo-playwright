---
title: Chi tiết Khấu hao Tài sản
linh_vuc: Kế toán & Tài chính
loai: chung_tu
model: account.asset.depreciation.line
do_tin_cay: Code+View
cap_nhat: 2026-11-25
---
# Chi tiết Khấu hao Tài sản

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-25 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chức năng quản lý chi tiết khấu hao tài sản
- [Ai thao tác](#phân-quyền): Người dùng quản lý tài sản và kế toán
- [Quy trình](#quy-trình): Tạo mới chi tiết khấu hao tài sản và xác nhận thông tin
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có quy tắc chặn riêng
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): Liên kết với bút toán kế toán

## Hỏi đáp nhanh

#### Chi tiết Khấu hao Tài sản: Tại sao không thể sửa số tháng của tài sản đã dừng khấu hao?
Cách hỏi khác: Tại sao không sửa được số tháng?; Tại sao không cho sửa số tháng khi dừng khấu hao?
Hệ thống không cho phép sửa tay trường Số tháng khi tài sản đã dừng khấu hao. Xem mục Sửa và xóa theo trạng thái.

#### Chi tiết Khấu hao Tài sản: Nhấn nút lưu khi tạo mới có tác dụng gì?
Cách hỏi khác: Lưu chứng từ mới làm gì?; Nhấn lưu thì hệ thống làm gì?
Hệ thống tạo mới bản ghi Chi tiết Khấu hao Tài sản với các thông tin đã nhập. Xem mục Tạo mới Chi tiết Khấu hao Tài sản.

#### Chi tiết Khấu hao Tài sản: Tại sao người dùng nhóm Người dùng kế toán không thể xóa bản ghi?
Cách hỏi khác: Tại sao không xóa được?; Tại sao không cho xóa?
Người dùng thuộc nhóm Người dùng kế toán chỉ có quyền xem. Xem mục Phân quyền.

#### Chi tiết Khấu hao Tài sản: Các trường nào được hệ thống tự động điền khi lưu?
Cách hỏi khác: Trường nào tự động điền?; Hệ thống tự điền những gì?
Hệ thống tự động điền các trường Khấu hao, Tình trạng bút toán khấu hao và Đã vào sổ khi lưu. Xem mục Giá trị tự động điền.

#### Chi tiết Khấu hao Tài sản: Hệ thống có tự động tạo bút toán kế toán không?
Cách hỏi khác: Bút toán được tạo khi nào?; Liên kết với kế toán như thế nào?
Hệ thống tạo bút toán từ dữ liệu của Chi tiết Khấu hao Tài sản khi thực hiện hành động liên quan đến chứng từ này. Các tài khoản Nợ và Có được lấy từ các trường cấu hình tương ứng trên hệ thống.
Xem mục Liên kết phân hệ khác.

#### Chi tiết Khấu hao Tài sản: Các trường nào được hệ thống tự động điền khi lưu?
Cách hỏi khác: Trường nào tự động cập nhật?; Giá trị tự động điền là gì?
Hệ thống tự động điền các trường Khấu hao, Tình trạng bút toán khấu hao và Đã vào sổ khi lưu chứng từ.
Xem mục Giá trị tự động điền.

#### Chi tiết Khấu hao Tài sản: Các trường nào không được sửa sau khi đã dừng khấu hao?
Cách hỏi khác: Sau khi dừng khấu hao có sửa được gì không?; Quy định sửa đổi trạng thái?
Trường Tài sản đã dừng khấu hao và Số tháng không được sửa tay khi ở trạng thái dừng khấu hao.
Xem mục Sửa và xóa theo trạng thái.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập vào menu Invoicing ‣ Reporting ‣ Management ‣ Asset Depreciation để thực hiện cấu hình.

Các danh mục cần khai báo trước bao gồm:
*   Tài sản
*   Công ty
*   Tiền tệ
*   Bút toán khấu hao
*   Loại tài sản

Không có tham số cần bật.

Không có cách cấp số chứng từ.

## Quy trình

Chứng từ không có trường trạng thái.

Các bước chính của chức năng:
1. Tạo mới chi tiết khấu hao tài sản.
2. Lưu và xác nhận thông tin.
3. Xem báo cáo chi tiết khấu hao.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới Chi tiết Khấu hao Tài sản

1. Truy cập menu Asset Depreciation.
2. Nhập các thông tin bắt buộc sau:
   - Tài sản
   - Khấu hao hiện tại
   - Kỳ khấu hao tiếp theo
   - Lũy kế khấu hao
3. Nhấn nút lưu để tạo mới chứng từ.

Kết quả: Hệ thống tạo mới bản ghi Chi tiết Khấu hao Tài sản với các thông tin đã nhập.

## Kịch bản minh họa

Người dùng tạo mới chi tiết khấu hao tài sản để theo dõi việc trích lập khấu hao định kỳ.

1. Người dùng nhập thông tin vào Chi tiết Khấu hao Tài sản.
2. Hệ thống tự điền các trường dựa trên cấu hình của tài sản và phương pháp khấu hao.
3. Người dùng nhấn Lưu và Xác nhận để hoàn tất việc tạo mới.
4. Hệ thống tạo bút toán kế toán dựa trên dữ liệu của Chi tiết Khấu hao Tài sản.

Bút toán kế toán:
*   Thời điểm tạo: Khi thực hiện hành động liên quan đến Chi tiết Khấu hao Tài sản.
*   Chứng từ tạo: Bút toán hoặc hóa đơn.
*   Nội dung bút toán: Tài khoản Nợ và Có được lấy từ các trường cấu hình tương ứng trên hệ thống.

Số liệu minh họa:
*   Giá trị tài sản: 100.000.000 VNĐ (số liệu minh họa).
*   Thời gian khấu hao: 10 năm (số liệu minh họa).
*   Mức khấu hao hàng tháng: 833.333 VNĐ (số liệu minh họa).
*   Bút toán:
    *   Nợ: Tài khoản lấy từ trường cấu hình tương ứng (số liệu minh họa: 833.333 VNĐ).
    *   Có: Tài khoản lấy từ trường cấu hình tương ứng (số liệu minh họa: 833.333 VNĐ).

### Kịch bản 2: Xem báo cáo chi tiết khấu hao

Người dùng kiểm tra lịch sử và tiến độ khấu hao của tài sản.

1. Người dùng truy cập mục báo cáo chi tiết khấu hao.
2. Hệ thống hiển thị danh sách các chi tiết khấu hao đã được xác nhận.
3. Người dùng xem các thông tin về mức khấu hao và số dư còn lại của tài sản.

> **Lưu ý:** Hệ thống thực hiện tạo bút toán khi thực hiện các thao tác trên Chi tiết Khấu hao Tài sản.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (22 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Khấu hao | Depreciation Name | Tên của dòng khấu hao. | Tùy chỉnh Xboss |
| Thứ tự | Sequence | - | Tùy chỉnh Xboss |
| Tài sản | Asset | Tài sản liên kết với dòng khấu hao này. | Tùy chỉnh Xboss |
| Công ty | Company | Công ty sở hữu tài sản. | Tùy chỉnh Xboss |
| Tình trạng tài sản | State of Asset | Tình trạng hiện tại của tài sản. | Tùy chỉnh Xboss |
| Tiền tệ | Currency | Đơn vị tiền tệ sử dụng. | Tùy chỉnh Xboss |
| Khấu hao hiện tại | Current Depreciation | Giá trị khấu hao hiện tại. | Tùy chỉnh Xboss |
| Kỳ khấu hao tiếp theo | Next Period Depreciation | Giá trị còn lại cho kỳ tiếp theo. | Tùy chỉnh Xboss |
| Lũy kế khấu hao | Cumulative Depreciation | Tổng giá trị đã khấu hao lũy kế. | Tùy chỉnh Xboss |
| Ngày vào sổ | Accounting Date | Ngày ghi nhận vào sổ. | Tùy chỉnh Xboss |
| Bút toán khấu hao | Depreciation Entry | Bút toán liên kết với dòng khấu hao. | Tùy chỉnh Xboss |
| Tình trạng bút toán khấu hao | Depreciation Entry Status | Trạng thái liên kết với bút toán. | Tùy chỉnh Xboss |
| Đã vào sổ | Posted | Xác nhận bút toán đã được vào sổ. | Tùy chỉnh Xboss |
| Tài sản đã dừng khấu hao | Asset Stopped Depreciating | Đánh dấu tài sản đã dừng khấu hao. | Tùy chỉnh Xboss |
| Số tháng | Number of Months in a Period | - | Tùy chỉnh Xboss |
| Tiền tệ nguyên giá | Asset Original Currency | Giá trị nguyên giá bằng tiền tệ. | Tùy chỉnh Xboss |
| Loại | Type | Loại dòng khấu hao. | Tùy chỉnh Xboss |
| Loại tài sản | Category Id | Phân loại tài sản. | Tùy chỉnh Xboss |
| Analytic Distribution Add | Analytic Distribution Add | Phân bổ chi phí phân tích bổ sung. | Tùy chỉnh Xboss |
| Ngày | Day | Ngày ghi nhận. | Tùy chỉnh Xboss |
| Tháng | Month | Tháng ghi nhận. | Tùy chỉnh Xboss |
| Năm | Year | Năm ghi nhận. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Khấu hao | Tự tính | tự tính từ Tài sản (có lưu) | - | Luôn sửa được |
| Thứ tự | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Tài sản | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Công ty | Tự lấy | lấy từ Tài sản | - | Luôn sửa được |
| Tình trạng tài sản | Tự lấy | lấy từ Tài sản | - | Luôn sửa được |
| Tiền tệ | Tự lấy | lấy từ Tài sản | - | Luôn sửa được |
| Khấu hao hiện tại | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Kỳ khấu hao tiếp theo | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Lũy kế khấu hao | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Ngày vào sổ | Người dùng nhập | - | - | Luôn sửa được |
| Bút toán khấu hao | Người dùng nhập | - | - | Luôn sửa được |
| Tình trạng bút toán khấu hao | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Đã vào sổ | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Tài sản đã dừng khấu hao | Hệ thống điền | - | - | Không sửa tay |
| Số tháng | Hệ thống điền | - | - | Không sửa tay |
| Tiền tệ nguyên giá | Tự lấy | lấy từ Tài sản | - | Luôn sửa được |
| Loại | Tự lấy | lấy từ Tài sản | - | Luôn sửa được |
| Loại tài sản | Tự lấy | lấy từ Tài sản | - | Luôn sửa được |
| Analytic Distribution Add | Người dùng nhập | - | - | Luôn sửa được |
| Ngày | Tự tính | tự tính từ Ngày vào sổ | - | Luôn sửa được |
| Tháng | Tự tính | tự tính từ Ngày vào sổ | - | Luôn sửa được |
| Năm | Tự tính | tự tính từ Ngày vào sổ | - | Luôn sửa được |



## Giá trị tự động điền


Khi lưu (trường tính có lưu và giá trị gán thêm):
- Khấu hao, Tình trạng bút toán khấu hao, Đã vào sổ

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|



## Công thức tính

Mức tin cậy: [UI]

### Công thức tính

Không có.

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

Không có quy tắc chặn riêng được khai báo bằng ràng buộc hay thông báo lỗi trong code.

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Tài sản đã dừng khấu hao | Không sửa tay | Không |
| Số tháng | Không sửa tay | Không |

Chi tiết thêm/xóa
Chưa xác định [?]

Xóa chứng từ
Chưa xác định [?]

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

không có

## Liên kết phân hệ khác

Mức tin cậy: [?]

### Liên kết phân hệ khác

Hệ thống thực hiện tạo bút toán khi thực hiện các thao tác trên Chi tiết Khấu hao Tài sản.

Bút toán kế toán
Hệ thống tạo bút toán từ dữ liệu của Chi tiết Khấu hao Tài sản.
*   Thời điểm tạo: Khi thực hiện hành động liên quan đến Chi tiết Khấu hao Tài sản.
*   Chứng từ tạo: Bút toán hoặc hóa đơn.
*   Nội dung bút toán: Các tài khoản Nợ và Có được lấy từ các trường cấu hình tương ứng trên hệ thống.

Kho, Dự án, Lương
Chưa xác định [?].

## Báo cáo liên quan

Mức tin cậy: [?]

### Chi tiết Khấu hao Tài sản
Truy cập báo cáo tại mục Phân tích trên thanh menu.
Người xem: chưa xác định [?].
Tham số lọc: chưa xác định [?].
Nguồn dữ liệu: chưa xác định [?].
Điều kiện chọn dòng: chưa xác định [?].
Định dạng: chưa xác định [?].
Khổ giấy: chưa xác định [?].
In nhiều bản ghi ra một tài liệu hay gộp: chưa xác định [?].
Ngôn ngữ in: chưa xác định [?].
Có lưu bản in thành tệp đính kèm không: chưa xác định [?].

### Phân tích Khấu hao Tài sản
Truy cập báo cáo tại mục Phân tích trên thanh menu.
Người xem: chưa xác định [?].
Tham số lọc: chưa xác định [?].
Nguồn dữ liệu: chưa xác định [?].
Điều kiện chọn dòng: chưa xác định [?].
Định dạng: chưa xác định [?].
Khổ giấy: chưa xác định [?].
In nhiều bản ghi ra một tài liệu hay gộp: chưa xác định [?].
Ngôn ngữ in: chưa xác định [?].
Có lưu bản in thành tệp đính kèm không: chưa xác định [?].

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Show Full Accounting Features | có | - | - | - |
| asset manager | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản lý tài sản có quyền xem, tạo, sửa và xóa bản ghi. Người dùng thuộc nhóm Người dùng kế toán chỉ có quyền xem.

Quy tắc lọc bản ghi áp dụng cho mọi người, chỉ cho phép xem dữ liệu thuộc công ty đang chọn. Bản ghi có trường công ty và hệ thống áp dụng quy tắc lọc theo công ty. Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng.

Hệ thống thực hiện kiểm tra quyền truy cập cho các chức năng chạy quyền hệ thống như chuẩn bị bút toán.

> **Lưu ý:** Quy tắc lọc bản ghi yêu cầu thỏa mãn đồng thời các điều kiện nếu có nhiều quy tắc toàn cục, nhưng chỉ cần thỏa mãn một trong các quy tắc thuộc nhóm.

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-007 | Hệ thống cho phép nhiều module cùng ghi đè hàm xử lý chuẩn bị dữ liệu cho bút toán, nhưng chỉ bản ghi đè cuối cùng và các tầng gọi hàm chuẩn từ bản ghi đè đó mới có hiệu ý lực. | Việc chồng chéo nhiều lớp ghi đè có thể gây khó khăn cho việc kiểm soát quy trình và nâng cấp hệ thống. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_asset_depreciation_line.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |
| HT-KT-008 | Hệ thống sử dụng quyền hệ thống để lấy thông tin phân bổ phân tích từ tài sản cố định. Việc này cần thiết vì thông tin phân bổ phân tích có thể bị hạn chế quyền truy cập bởi người dùng thông thường. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_asset_depreciation_line.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên. |
| HT-KT-009 | Trường Công ty không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ vì trường này chỉ dùng để lưu trữ dữ liệu. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_asset_depreciation_line.md#trường) | Giữ nguyên. |
| HT-KT-010 | Trường Số lượng tháng trong một kỳ không xuất hiện trên bất kỳ giao diện nào. | Việc thiếu hiển thị không ảnh hưởng đến tính toán và lưu trữ dữ liệu. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_asset_depreciation_line.md#trường) | Giữ nguyên vì trường này được sử dụng để tính toán ngày bắt đầu và ngày kết thúc của dòng khấu hao. |
| HT-KT-011 | Trường Loại không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_asset_depreciation_line.md#trường) | Giữ nguyên. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/account_asset_depreciation_line.md](../../_tech/ke_toan_tai_chinh/account_asset_depreciation_line.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
