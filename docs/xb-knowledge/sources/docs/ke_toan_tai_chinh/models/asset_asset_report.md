---
title: Phân tích tài sản
linh_vuc: Kế toán & Tài chính
loai: chung_tu
model: asset.asset.report
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# Phân tích tài sản

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ Phân tích tài sản
- [Ai thao tác](#phân-quyền): Người dùng thuộc nhóm Quản lý tài sản và Kế toán
- [Quy trình](#quy-trình): Nháp đến Đang khấu hao đến Hết khấu hao hoặc Nhập kho hoặc Đã thanh lý hoặc Đã tiêu hủy
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Phân tích tài sản: Tôi có thể chỉnh sửa các thông tin khi chứng từ ở trạng thái Đang khấu hao không?
Cách hỏi khác: Sửa thông tin trạng thái Đang khấu hóa; Chỉnh sửa khi đang khấu hao?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Sửa và xóa theo trạng thái.

#### Phân tích tài sản: Làm thế nào để tạo mới một chứng từ Phân tích tài sản?
Cách hỏi khác: Cách tạo chứng từ mới; Tạo mới Phân tích tài sản?
Người dùng truy cập menu Assets, thực hiện tạo mới chứng từ Phân tích tài sản và nhập các thông tin bắt buộc trước khi lưu.
Xem mục Hướng dẫn thao tác.

#### Phân tích tài sản: Hệ thống cho phép thêm mới chứng từ ở trạng thái nào?
Cách hỏi khác: Thêm mới ở trạng thái nào?; Cho phép tạo mới ở đâu?
Hệ thống cho phép thêm mới chứng từ ở trạng thái Nháp.
Xem mục Sửa và xóa theo trạng thái.

#### Phân tích tài sản: Những trường thông tin nào có thể chỉnh sửa khi chứng từ ở trạng thái Nháp?
Cách hỏi khác: Sửa thông tin trạng thái Nháp; các trường cho phép sửa khi nháp
Hệ thống cho phép chỉnh sửa tất cả các trường thông tin như Year, Ngày, Depreciation Date, Tài sản, Nhóm tài sản, Đối tác, Tình trạng, Amount of Depreciation Lines, Amount of Installment Lines, Đã vào sổ, Installment Count, Depreciation Count, Gross Amount, Posted Amount, Unposted Amount, Công ty, Đang sử dụng, Số lô/sê-ri, Thiết bị, Nhân viên, Phòng/ban khi chứng từ ở trạng thái Nháp. Xem mục Sửa và xóa theo trạng thái.

#### Phân tích tài sản: Hệ thống cho phép xóa chứng từ ở trạng thái nào?
Cách hỏi khác: Xóa chứng từ ở trạng thái nào; quy định xóa chứng từ
Hệ thống chỉ cho phép xóa chứng từ ở trạng thái Nháp. Xem mục Sửa và xóa theo trạng thái.

#### Phân tích tài sản: Các danh mục nào cần khai báo trước khi sử dụng chức năng này?
Cách hỏi khác: Cấu hình trước khi dùng; cần khai báo gì trước
Người dùng cần khai báo các danh mục: Tài sản, Nhóm tài sản, Đối tác, Công ty, Số lô/sê-ri, Thiết bị, Nhân viên, Phòng/ban. Xem mục Cấu hình trước khi dùng.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập đường dẫn: Invoicing ‣ Reporting ‣ Management ‣ Assets.

Các danh mục cần khai báo trước:
*   Tài sản
*   Nhóm tài sản
*   Đối tác
*   Công ty
*   Số lô/sê-ri
*   Thiết bị
*   Nhân viên
*   Phòng/ban

Tham số cần bật: không có.

Cách cấp số chứng từ: không có.

## Quy trình

Nháp -> Đang khấu hao -> Hết khấu hao / Nhập kho / Đã thanh lý / Đã tiêu hủy

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Nháp | Đang khấu hao | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |
| Đang khấu hao | Hết khấu hao | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |
| Đang khấu hao | Nhập kho | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |
| Đang khấu hao | Đã thanh lý | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |
| Đang khấu hao | Đã tiêu hủy | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |

## Hướng dẫn thao tác

1. Truy cập menu Assets.
2. Thực hiện tạo mới chứng từ Phân tích tài sản.
3. Nhập các thông tin bắt buộc.
4. Lưu chứng từ.

Kết quả: Hệ thống tạo mới chứng từ Phân tích tài sản với các thông tin đã nhập.

## Kịch bản minh họa

Do dữ kiện chưa xác định các bước chuyển đổi trạng thái và điều kiện cụ thể, kịch bản chỉ mô tả các trạng thái có trong quy trình.

### Kịch bản 1: Quản lý tài sản từ lúc lập nháp đến khi hết khấu hao

1. Người dùng tạo tài sản ở trạng thái Nháp.
2. Tài sản chuyển sang trạng thái Đang khấu hao.
3. Tài sản chuyển sang trạng thái Hết khấu hao.

Các bước chuyển đổi trạng thái và điều kiện thực hiện chưa xác định [?]. Các trường hệ thống tự điền và chứng từ phát sinh chưa xác định [?]. Bút toán Nợ/Có chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (21 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Year | Year | - | Tùy chỉnh Xboss |
| Ngày | Date | Ghi nhận ngày lập bản ghi. | Tùy chỉnh Xboss |
| Depreciation Date | Depreciation Date | Ghi nhận ngày trích khấu hao. | Tùy chỉnh Xboss |
| Tài sản | Asset | Chọn tài sản liên quan. | Tùy chỉnh Xboss |
| Nhóm tài sản | Asset category | Chọn nhóm tài sản. | Tùy chỉnh Xboss |
| Đối tác | Partner | Chọn đối tác liên quan. | Tùy chỉnh Xboss |
| Tình trạng | Status | Theo dõi tình trạng bản ghi. | Tùy chỉnh Xboss |
| Amount of Depreciation Lines | Amount of Depreciation Lines | Ghi nhận giá trị trích khấu hao. | Tùy chỉnh Xboss |
| Amount of Installment Lines | Amount of Installment Lines | Ghi nhận giá trị trả góp. | Tùy chỉnh Xboss |
| Đã vào sổ | Posted | Đánh dấu bản ghi đã vào sổ. | Tùy chỉnh Xboss |
| Installment Count | Installment Count | Ghi nhận số lần trả góp. | Tùy chỉnh Xboss |
| Depreciation Count | Depreciation Count | Ghi nhận số lần trích khấu hao. | Tùy chỉnh Xboss |
| Gross Amount | Gross Amount | Ghi nhận tổng giá trị. | Tùy chỉnh Xboss |
| Posted Amount | Posted Amount | Ghi nhận giá trị đã vào sổ. | Tùy chỉnh Xboss |
| Unposted Amount | Unposted Amount | Ghi nhận giá trị chưa vào sổ. | Tùy chỉnh Xboss |
| Công ty | Company | Chọn công ty quản lý. | Tùy chỉnh Xboss |
| Đang sử dụng | Active | Đánh dấu trạng thái đang sử dụng. | Tùy chỉnh Xboss |
| Số lô/sê-ri | Lot/Seria Number | Chọn số lô hoặc sê-ri. | Tùy chỉnh Xboss |
| Thiết bị | Equipment | Chọn thiết bị bảo trì. | Tùy chỉnh Xboss |
| Nhân viên | Employee | Chọn nhân viên phụ trách. | Tùy chỉnh Xboss |
| Phòng/ban | Department | Chọn phòng ban quản lý. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Year | Hệ thống điền | - | - | Không sửa tay |
| Ngày | Hệ thống điền | - | - | Không sửa tay |
| Depreciation Date | Hệ thống điền | - | - | Không sửa tay |
| Tài sản | Hệ thống điền | - | - | Không sửa tay |
| Nhóm tài sản | Hệ thống điền | - | - | Không sửa tay |
| Đối tác | Hệ thống điền | - | - | Không sửa tay |
| Tình trạng | Hệ thống điền | - | - | Không sửa tay |
| Amount of Depreciation Lines | Hệ thống điền | - | - | Không sửa tay |
| Amount of Installment Lines | Hệ thống điền | - | - | Không sửa tay |
| Đã vào sổ | Hệ thống điền | - | - | Không sửa tay |
| Installment Count | Hệ thống điền | - | - | Không sửa tay |
| Depreciation Count | Hệ thống điền | - | - | Không sửa tay |
| Gross Amount | Hệ thống điền | - | - | Không sửa tay |
| Posted Amount | Hệ thống điền | - | - | Không sửa tay |
| Unposted Amount | Hệ thống điền | - | - | Không sửa tay |
| Công ty | Hệ thống điền | - | - | Không sửa tay |
| Đang sử dụng | Hệ thống điền | - | - | Không sửa tay |
| Số lô/sê-ri | Hệ thống điền | - | - | Không sửa tay |
| Thiết bị | Hệ thống điền | - | - | Không sửa tay |
| Nhân viên | Hệ thống điền | - | - | Không sửa tay |
| Phòng/ban | Hệ thống điền | - | - | Không sửa tay |

### Trường lựa chọn

Giá trị của Tình trạng:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Nháp | Chưa được phê duyệt |
| Đang khấu hao | - |
| Hết khấu hao | - |
| Nhập kho | Đường chưa xác định [?] |
| Đã thanh lý | Đường chưa xác định [?] |
| Đã tiêu hủy | Đường cửng chưa xác định [?] |

## Giá trị tự động điền

Không có giá trị tự động điền ngoài giá trị người dùng nhập. [Code+View]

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

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Nháp | Đang khấu hao | Hết khấu hao | Nhập kho | Đã thanh lý | Đã tiêu hủy |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Year | Cho phép | Không | Không | Không | Không | Không |
| Ngày | Cho phép | Không | Không | Không | Không | Không |
| Depreciation Date | Cho phép | Không | Không | Không | Không | Không |
| Tài sản | Cho phép | Không | Không | Không | Không | Không |
| Nhóm tài sản | Cho phép | Không | Không | Không | Không | Không |
| Đối tác | Cho phép | Không | Không | Không | Không | Không |
| Tình trạng | Cho phép | Không | Không | Không | Không | Không |
| Amount of Depreciation Lines | Cho phép | Không | Không | Không | Không | Không |
| Amount of Installment Lines | Cho phép | Không | Không | Không | Không | Không |
| Đã vào sổ | Cho phép | Không | Không | Không | Không | Không |
| Installment Count | Cho phép | Không | Không | Không | Không | Không |
| Depreciation Count | Cho phép | Không | Không | Không | Không | Không |
| Gross Amount | Cho phép | Không | Không | Không | Không | Không |
| Posted Amount | Cho phép | Không | Không | Không | Không | Không |
| Unposted Amount | Cho phép | Không | Không | Không | Không | Không |
| Công ty | Cho phép | Không | Không | Không | Không | Không |
| Đang sử dụng | Cho phép | Không | Không | Không | Không | Không |
| Số lô/sê-ri | Cho phép | Không | Không | Không | Không | Không |
| Thiết bị | Cho phép | Không | Không | Không | Không | Không |
| Nhân viên | Cho phép | Không | Không | Không | Không | Không |
| Phòng/ban | Cho phép | Không | Không | Không | Không | Không |

Chi tiết bổ sung:
- Cho phép thêm mới chứng từ ở trạng thái Nháp.
- Cho phép xóa chứng từ ở trạng thái Nháp.
- Không cho phép xóa chứng từ ở các trạng thái khác ngoài Nháp.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Không có phát sinh sang phân hệ khác trong dữ kiện.

## Báo cáo liên quan

Mức tin cậy: [?]

### Phân tích tài sản

Truy cập và quyền xem
Truy cập tại menu Phân tích tài sản.
Người dùng có quyền xem báo cáo này mới có thể xem được.

Tham số lọc
Chưa xác định [?].

Nguồn dữ liệu và điều kiện chọn dòng
Dữ liệu từ báo cáo Phân tích tài sản.
Chưa xác định [?].

Định dạng và khổ giấy
Chưa xác định [?].

In nhiều bản ghi
Chưa xác định [?].

Ngôn ngữ in
Chưa xác định [?].

Lưu bản in thành tệp đính kèm
Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Show Full Accounting Features | có | - | - | - |
| asset manager | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản lý tài sản có quyền xem, tạo, sửa và xóa bản ghi báo cáo tài sản. Người dùng thuộc nhóm Kế toán có quyền xem bản ghi báo cáo tài sản.

Quy tắc lọc bản ghi chưa được thiết lập [?]. Hệ thống hỗ trợ đa công ty vì mẫu dữ liệu có trường Công ty và có quy tắc lọc theo Công ty. Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Một số chức năng được thực hiện vượt phân quyền để đảm bảo vận hành hệ thống.

Vai trò cụ thể của từng nhóm chưa được xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-078 | Trường Giá trị khấu hao không xuất hiện trên bất kỳ giao diện nào. | Việc thiếu hiển thị không gây ảnh hưởng đến tính toán hoặc dữ liệu kế toán. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/asset_asset_report.md#trường) | Giữ nguyên vì trường này phục vụ việc truy vấn dữ liệu cho báo cáo. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/asset_asset_report.md](../../_tech/ke_toan_tai_chinh/asset_asset_report.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
