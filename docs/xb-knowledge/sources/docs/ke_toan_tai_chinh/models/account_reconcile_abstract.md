---
title: account.reconcile.abstract
linh_vuc: Kế toán & Tài chính
loai: chung_tu
model: account.reconcile.abstract
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# account.reconcile.abstract

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chức năng thực hiện đối soát giữa các giao dịch
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Chọn các giao dịch cần đối soát và xác nhận đối soát
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### account.reconcile.abstract: Chứng từ đối chiếu: Các trường dữ liệu mặc định khi tạo mới là gì?
Cách hỏi khác: Khi tạo mới các trường tự động điền giá trị nào?; Giá trị mặc định của các trường là gì?
Các trường như Thêm Phát sinh Kế toán, Manual Reference, Manual Delete, Manual Line Id, Manual Kind, Manual Account Id, Manual Partner Id, Manual Analytic Distribution, Manual Model Id, Manual Name, Manual Amount, Manual Original Amount, Manual Move Type, Manual Move Id và Có thể sửa đều mặc định là False.
Xem mục Giá trị tự động điền.

#### account.reconcile.abstract: Chứng từ đối chiếu: Các trường nào không cho phép chỉnh sửa thủ công?
Cách hỏi khác: Trường nào bị khóa; Danh sách trường không cho sửa
Các trường Manual Original Amount, Manual Move Type và Manual Move Id không cho phép chỉnh sửa thủ công ở tất cả các trạng thái. Chứng từ không cho phép thêm hoặc xóa dữ liệu tại bất kỳ trạng thái nào.
Xem mục Sửa và xóa theo trạng thái.

#### account.reconcile.abstract: Chứng từ đối chiếu: Các trường nào tự động điền giá trị mặc định khi tạo mới?
Cách hỏi khác: Giá trị mặc định khi tạo; Các trường mặc định
Các trường Thêm Phát sinh Kế toán, Manual Reference, Manual Delete, Manual Line Id, Manual Kind, Manual Account Id, Manual Partner Id, Manual Analytic Distribution, Manual Model Id, Manual Name, Manual Amount, Manual Original Amount, Manual Move Type và Manual Move Id mặc định là False. Trường Có thể sửa mặc định là False.
Xem Giá trị tự động điền.
Xem mục Các trường.

## Cấu hình trước khi dùng

Mức tin cậy: [?]

### Cấu hình trước khi dùng

Đường dẫn menu: không có.

Danh mục cần khai báo trước:
- Thêm Phát sinh Kế toán
- Manual Line Id
- Manual Account Id
- Manual Partner Id
- Manual Model Id
- Sổ nhật ký
- Tiền tệ
- Manual Original Currency Id
- Manual Move Id

Tham số cần bật: không có.

Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ không có trường trạng thái.

Các bước chính của chức năng:
- Thực hiện đối soát giữa các giao dịch.
- Chọn các giao dịch cần đối soát.
- Xác nhận đối soát.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
1. Truy cập menu chưa xác định [?].
2. Nhấn nút chưa xác định [?].
3. Nhập các thông tin vào các trường chưa xác định [?].
4. Nhấn nút chưa xác định [?].
Kết quả: Hệ thống tạo mới chứng từ với các thông tin đã nhập.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản đối soát giao dịch đơn giản
1. Thực hiện đối soát giữa các giao dịch.
2. Chọn các giao dịch cần đối soát.
3. Xác nhận đối soát.

Hệ thống tự điền các trường liên quan đến quá trình đối soát khi xác nhận. Chứng từ được sinh ra sau khi xác nhận đối soát. Bút toán Nợ/Có được ghi nhận dựa trên các trường cấu hình của hệ thống.

> **Lưu ý:** Các bước thực hiện đối soát và các trường hệ thống tự điền chưa được xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (21 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Reconcile Lines Widget | Reconcile Lines Widget | - | Tùy chỉnh Xboss |
| Reconcile Lines Widget Info | Reconcile Lines Widget Info | - | Tùy chỉnh Xboss |
| Thêm Phát sinh Kế toán | Add Account Move Line Id | - | Tùy chỉnh Xboss |
| Manual Reference | Manual Reference | - | Tùy chỉnh Xboss |
| Manual Delete | Manual Delete | - | Tùy chỉnh Xboss |
| Manual Line Id | Manual Line Id | - | Tùy chỉnh Xboss |
| Manual Kind | Manual Kind | - | Tùy chỉnh Xboss |
| Manual Account Id | Manual Account Id | - | Tùy chỉnh Xboss |
| Manual Partner Id | Manual Partner Id | - | Tùy chỉnh Xboss |
| Manual Analytic Distribution | Manual Analytic Distribution | - | Tùy chỉnh Xboss |
| Manual Model Id | Manual Model Id | - | Tùy chỉnh Xboss |
| Sổ nhật ký | Manual Journal | - | Tùy chỉnh Xboss |
| Manual Name | Manual Name | - | Tùy chỉnh Xboss |
| Tiền tệ | Manual Currency Id | - | Tùy chỉnh Xboss |
| Manual Amount | Manual Amount | - | Tùy chỉnh Xboss |
| Manual Original Currency Id | Manual Original Currency Id | - | Tùy chỉnh Xboss |
| Manual Original Amount | Manual Original Amount | - | Tùy chỉnh Xboss |
| Manual Move Type | Manual Move Type | - | Tùy chỉnh Xboss |
| Manual Move Id | Manual Move Id | - | Tùy chỉnh Xboss |
| Có thể Đối soát | Can Reconcile | - | Tùy chỉnh Xboss |
| Có thể sửa | Can edit | Technical field helping differentiate between lines that are allowed to modify content | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Reconcile Lines Widget | Tự tính | tự tính từ Reconcile Lines Widget Info | - | Luôn sửa được |
| Reconcile Lines Widget Info | Người dùng nhập | - | - | Luôn sửa được |
| Thêm Phát sinh Kế toán | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Manual Reference | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Manual Delete | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Manual Line Id | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Manual Kind | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Manual Account Id | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Manual Partner Id | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Manual Analytic Distribution | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Manual Model Id | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Sổ nhật ký | Người dùng nhập | - | - | Luôn sửa được |
| Manual Name | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Tiền tệ | Người dùng nhập | - | - | Luôn sửa được |
| Manual Amount | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Manual Original Currency Id | Người dùng nhập | - | - | Luôn sửa được |
| Manual Original Amount | Hệ thống điền | mặc định False | - | Không sửa tay |
| Manual Move Type | Hệ thống điền | mặc định False | - | Không sửa tay |
| Manual Move Id | Hệ thống điền | mặc định False | - | Không sửa tay |
| Có thể Đối soát | Tự tính | tự tính từ Reconcile Lines Widget | - | Luôn sửa được |
| Có thể sửa | Người dùng nhập | mặc định False | - | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Thêm Phát sinh Kế toán: mặc định False
- Manual Reference: mặc định False
- Manual Delete: mặc định False
- Manual Line Id: mặc định False
- Manual Kind: mặc định False
- Manual Account Id: mặc định False
- Manual Partner Id: mặc định False
- Manual Analytic Distribution: mặc định False
- Manual Model Id: mặc định False
- Manual Name: mặc định False
- Manual Amount: mặc định False
- Manual Original Amount: mặc định False
- Manual Move Type: mặc định False
- Manual Move Id: mặc định False
- Có thể sửa: mặc định False

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|



## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

Không có quy tắc chặn riêng được khai báo bằng ràng buộc hay thông báo lỗi trong code.

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Manual Original Amount | Tất cả các trạng thái | Không sửa tay |
| Manual Move Type | Tất cả các trạng thái | Không sửa tay |
| Manual Move Id | Tất cả các trạng thái | Không sửa tay |

Chứng từ không cho phép thêm hoặc xóa dữ liệu tại bất kỳ trạng thái nào. Chứng từ không cho phép xóa tại bất kỳ trạng thái nào.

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
| (không có dòng quyền riêng cho model này) | - | - | - | - |

Mức tin cậy: [?]

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn nếu hệ thống có quy tắc lọc theo công ty và trường công ty tồn tại trên mẫu dữ liệu. Quy tắc lọc toàn cục yêu cầu thỏa mãn đồng thời tất cả điều kiện, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện.

Quyền truy cập mẫu dữ liệu được gộp qua các nhóm người dùng. Các trường, nút và menu có thể bị ẩn hoặc hiển thị tùy theo nhóm người dùng được gán. Hệ thống hỗ trợ các chức năng chạy vượt phân quyền cho các tác vụ đặc thù.

Vai trò cụ thể và các quyền hạn đi kèm chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-131 | Trường dữ liệu hiển thị dòng đối chiếu không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ vì trường này không được sử dụng trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_reconcile_abstract.md#trường) | Giữ nguyên. |
| HT-KT-132 | Trường Thông tin tiện ích dòng đối chiếu không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ vì trường này không được hiển thị. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_reconcile_abstract.md#trường) | Giữ nguyên. |
| HT-KT-133 | Trường Định danh dòng bút toán bổ sung không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ vì trường này không được hiển thị cho người dùng. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_reconcile_abstract.md#trường) | Giữ nguyên vì đây có thể là trường bổ trợ cho các tính toán nội bộ hoặc xử lý dữ liệu phía máy chủ. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/account_reconcile_abstract.md](../../_tech/ke_toan_tai_chinh/account_reconcile_abstract.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
