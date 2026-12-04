---
title: Khớp thanh toán giải ngân vay
linh_vuc: Tài chính – Vay & cho vay
loai: chung_tu
model: loan.borrow.disbursement.payment.match
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Khớp thanh toán giải ngân vay

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ Khớp thanh toán giải ngân vay
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Tạo mới khợp thanh toán giải ngân vay và nhập thông tin chi tiết
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Khớp thanh toán giải ngân vay: Người dùng quản lý khoản vay được phép thực hiện những thao tác nào?
Cách hỏi khác: Quyền của người quản lý khoản vay; Nhóm quản lý khoản vay làm được gì
Người dùng quản lý khoản vay có quyền xem, tạo, chỉnh sửa và xóa dữ liệu thanh toán khớp lệnh vay.
Xem mục Phân quyền.

#### Khớp thanh toán giải ngân vay: Tại sao không thể xóa hoặc sửa chứng từ này?
Cách hỏi khác: Tại sao không cho xóa; Tại sao không cho sửa
Chưa đủ dữ liệu trong tài liệu.
Xem mục Sửa và xóa theo trạng thái.

#### Khớp thanh toán giải ngân vay: Hệ thống có quy định chặn nào khi tạo chứng từ không?
Cách hỏi khác: Có quy tắc chặn nào không; Tại sao không tạo được
Chưa đủ dữ liệu trong tài liệu.
Xem mục Quy tắc chặn.

#### Khớp thanh toán giải ngân vay: Hệ thống có tự động điền thông tin nào cho chứng từ này không?
Cách hỏi khác: Có trường nào tự động lấy dữ liệu không?; Các trường tự động điền là gì?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Giá trị tự động điền.

#### Khớp thanh toán giải ngân vay: Chứng từ này có liên kết sang phân hệ khác như kế toán hay kho không?
Cách hỏi khác: Có ghi sổ sang phân hệ nào không?; Liên kết với phân hệ khác như thế nào?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Liên kết phân hệ khác.

#### Khớp thanh toán giải ngân vay: Các trường tính toán trên chứng từ này được quy định thế nào?
Cách hỏi khác: Công thức tính toán là gì?; Cách tính các trường?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Công thức tính.

#### Khớp thanh toán giải ngân vay: Báo cáo liên quan đến chứng từ này lấy dữ liệu từ đâu?
Cách hỏi khác: Có báo cáo nào cho chứng từ này không?; Xem báo cáo ở đâu?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Báo cáo liên quan.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Không có.

Danh mục cần khai báo trước:
*   Giải ngân
*   Hợp đồng

Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ không có trường trạng thái.

Các bước chính của chức năng:
1. Tạo mới khợp thanh toán giải ngân vay.
2. Nhập thông tin chi tiết và thực hiện các bước nghiệp vụ liên quan.

## Hướng dẫn thao tác

Vì dữ kiện cung cấp cho chứng từ Khớp thanh toán giải ngân vay không chứa thông tin về các nút, số chứng từ, trường bắt buộc hoặc đường dẫn menu, các nội dung hướng dẫn thao tác chưa xác định [?].

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản giải ngân vay thông thường
Người dùng tạo mới khợp thanh toán giải ngân vay để thực hiện việc giải ngân cho khách hàng.

1. Người dùng nhập thông tin chi tiết vào chứng từ.
2. Hệ thống tự động điền các trường thông tin dựa trên dữ kiện hiện có [?].
3. Hệ thống sinh chứng từ liên quan.
4. Bút toán được ghi nhận với các tài khoản lấy từ trường cấu hình:
- Nợ: Tài khoản lấy từ trường cấu hình [?].
- Có: Tài khoản lấy từ trường cấu hình [?].

> **Lưu ý:** Do dữ kiện chưa cung cấp các trường thông tin cụ thể và các bước nghiệp vụ chi tiết, các bước thực hiện và bút toán cụ thể chưa được xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (2 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Giải ngân | Disbursement | Chọn giải ngân thuộc kế hoạch giải ngân. | Tùy chỉnh Xboss |
| Hợp đồng | Order Id | Chọn hợp đồng liên quan. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Giải ngân | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Hợp đồng | Tự lấy | lấy từ Giải ngân | - | Luôn sửa được |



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

Mức tin cậy: [?]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Cho phép sửa | Cho phép xóa |
| :--- | :--- | :--- | :--- |
| - | - | - | - |

Chi tiết điều kiện:
- Chưa xác định [?] khi nào có thể thêm hoặc xóa chứng từ.
- Chưa xác định [?] chứng từ được xóa ở trạng thái nào.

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
| Show Full Accounting Features | có | - | - | - |
| User | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Người dùng kế toán có quyền xem dữ liệu thanh toán khớp lệnh vay. Người dùng thuộc nhóm Người dùng quản lý khoản vay có quyền xem, tạo, chỉnh sửa và xóa dữ liệu thanh toán khớp lệnh vay.

Quy tắc lọc bản ghi hiện chưa có quy định cụ thể [?]. Hệ thống áp dụng cơ chế gộp quyền: quyền truy cập mẫu dữ liệu được cộng gộp qua các nhóm, trong khi các quy tắc lọc toàn cục yêu cầu thỏa mãn đồng thời và quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện.

Vì hệ thống không có trường công ty trên mẫu dữ liệu và không có quy tắc lọc theo công ty, dữ liệu hiển thị không bị giới hạn theo công ty. Các trường, nút và menu không bị ẩn theo nhóm. Hệ thống không có chức năng chạy quyền hệ thống để vượt phân quyền [?].

Vai trò của các nhóm người dùng:
- Người dùng kế toán: Xem dữ liệu thanh toán khớp lệnh vay [Code].
- Người dùng quản lý khoản vay: Xem, tạo, chỉnh sửa và xóa dữ liệu thanh toán khớp lệnh vay [Code].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-152 | Trường Giải ngân không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_borrow_disbursement_payment_match.md#trường) | Giữ nguyên vì trường này có thể được sử dụng trong nội bộ hệ thống hoặc cho các chức năng không hiển thị trực tiếp trên giao diện. |
| HT-KT-153 | Trường Mã đơn hàng không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến chức năng nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_borrow_disbursement_payment_match.md#trường) | Giữ nguyên vì trường này được định nghĩa để phục vụ mục đích nội bộ hoặc tính toán liên quan. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/loan_borrow_disbursement_payment_match.md](../../_tech/ke_toan_tai_chinh/loan_borrow_disbursement_payment_match.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
