---
title: wizard.l10n_vn.c200_s11dn
linh_vuc: Kế toán & Tài chính
loai: wizard
model: wizard.l10n_vn.c200_s11dn
do_tin_cay: Code+View
cap_nhat: 2026-11-25
---
# wizard.l10n_vn.c200_s11dn

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-25 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Sổ nhật ký hàng tồn kho tổng quát là báo cáo hàng tồn kho.
- [Ai thao tác](#phân-quyền): Người dùng thuộc nhóm Quản lý kho có quyền xem tạo và chỉnh sửa báo cáo.
- [Quy trình](#quy-trình): Người dùng nhấn nút Export XLSX để xuất dữ liệu ra tệp Excel.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Nút Export XLSX điều hướng người dùng đến đường dẫn báo cáo xuất file.
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### wizard.l10n_vn.c200_s11dn: Chứng từ báo cáo hàng tồn kho: Nút Export XLSX trên chứng từ có chức năng gì?
Cách hỏi khác: Nút Export XLSX dùng để làm gì?
Nút này dùng để xuất dữ liệu ra tệp Excel. Hệ thống điều hướng người dùng đến đường dẫn báo cáo xuất file XLSX dựa trên ID của chứng từ. Xem mục Export XLSX.

#### wizard.l10n_vn.c200_s11dn: Chứng từ báo cáo hàng tồn kho: Có thể xóa chứng từ ở trạng thái nào?
Cách hỏi khác: Xóa chứng từ ở trạng thái nào?
Chưa xác định [?].
Xem mục Các trường.

#### wizard.l10n_vn.c200_s11dn: Chứng từ báo cáo hàng tồn kho: Có thể chỉnh sửa chứng từ khi nào?
Cách hỏi khác: Khi nào được sửa chứng từ?
Chưa xác định [?].
Xem mục Các trường.

#### wizard.l10n_vn.c200_s11dn: S11-DN: Ai có quyền xem và chỉnh sửa báo cáo kho?
Cách hỏi khác: Ai được phép xem báo cáo kho?; Quyền quản lý kho là gì?
Người dùng thuộc nhóm Quản lý kho có quyền xem, tạo và chỉnh sửa các bản ghi trong báo cáo kho. Hệ thống kiểm tra các quy tắc toàn cục và quy tắc nhóm để xác định quyền truy cập. Xem mục Phân quyền.

#### wizard.l10n_vn.c200_s11dn: S11-DN: Có trường nào tự động điền giá trị không?
Cách hỏi khác: Hệ thống tự điền gì?; Có dữ liệu tự động không?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

## Cấu hình trước khi dùng

Mở sổ nhật ký hàng tồn kho tổng quát (S11-DN) tại đường dẫn:
Inventory ‣ Vietnam Legal Reports ‣ General Inventory Journal (S11-DN)
Invoicing ‣ Reporting ‣ Stock Reports ‣ General Inventory Journal (S11-DN)

Người dùng cần khai báo Danh mục sản phẩm trước khi sử dụng.

Không có tham số cần bật.

Không có cách cấp số chứng từ.

## Quy trình

Chứng từ không có trường trạng thái.

### Quy trình xử lý
Nhấn nút Export XLSX để xuất dữ liệu ra tệp Excel.

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| - | - | **Export XLSX** | - | - |

## Hướng dẫn thao tác

1. Truy cập menu General Inventory Journal (S11-DN).
2. Nhấn nút Export XLSX.
3. Hệ thống xuất dữ liệu ra định dạng file Excel.

## Kịch bản minh họa

Người dùng thực hiện các bước sau để xuất dữ liệu từ chứng từ:
1. Truy cập chứng từ cần xuất.
2. Nhấn nút Export XLSX.
3. Hệ thống điều hướng người dùng đến đường dẫn báo cáo xuất file XLSX dựa trên ID của chứng từ.

Lưu ý:
> **Lưu ý:** Ai được phép chạy và điều kiện trước khi thực hiện chưa xác định [?].

Dữ liệu tự lấy và kết quả sau khi xuất chưa xác định [?]. Chứng từ không có trường trạng thái. Không có tác động phụ và không thể hoàn tác.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (1 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Product Category | Product Category | Chọn danh mục sản phẩm để giới hạn dữ liệu hiển thị. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Product Category | Người dùng nhập | - | - | Luôn sửa được |



## Giá trị tự động điền

Không có giá trị tự động điền ngoài giá trị người dùng nhập. [Code+View]

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Export XLSX | luôn hiện | - | Tùy chỉnh Xboss | có |

#### Export XLSX
- Kích hoạt: nút Export XLSX trên chứng từ
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống điều hướng người dùng đến đường dẫn báo cáo xuất file XLSX dựa trên ID của chứng từ.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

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
Chưa xác định [?] khi nào có thể thêm hoặc xóa chứng từ.
Chưa xác định [?] chứng từ được xóa ở trạng thái nào.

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
| Administrator | có | có | có | - |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản lý kho có quyền xem, tạo và chỉnh sửa các bản ghi trong báo cáo kho.

Quy tắc lọc bản ghi áp dụng cho mọi người trong hệ thống. Hệ thống kiểm tra các quy tắc toàn cục và quy tắc nhóm; người dùng cần thỏa mãn đồng thời các quy tắc toàn cục và ít nhất một quy tắc nhóm. Vì mẫu dữ liệu không có trường Công ty và không có quy tắc lọc theo Công ty, người dùng có thể thấy dữ liệu của tất cả các công ty.

Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Các chức năng chạy quyền hệ thống cho phép thực hiện hành động vượt phân quyền.

Vai trò Quản lý kho có quyền xem, tạo và chỉnh sửa báo cáo kho [Code]. Các quyền khác chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/wizard_l10n_vn_c200_s11dn.md](../../_tech/ke_toan_tai_chinh/wizard_l10n_vn_c200_s11dn.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
