---
title: xb.bank.ingestion.log
linh_vuc: Kế toán & Tài chính
loai: chung_tu
model: xb.bank.ingestion.log
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# xb.bank.ingestion.log

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): -
- [Ai thao tác](#phân-quyền): -
- [Quy trình](#quy-trình): -
- [Trường và công thức chính](#công-thức-tính): -
- [Nút chính](#nút-bấm-và-chức-năng): -
- [Chặn chính](#quy-tắc-chặn): -
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): -

## Hỏi đáp nhanh

#### xb.bank.ingestion.log: Nhật ký nhập lệu ngân hàng: Hệ thống tự động chuyển trạng thái từ Đã nhận sang các trạng thái nào?
Cách hỏi khác: Các trạng thái chuyển đổi là gì?; Quy trình chuyển trạng thái?
Hệ thống xử lý dữ liệu và chuyển sang trạng thái Đã xử lý, Trùng hoặc Lỗi tùy theo kết quả kiểm tra.
Chưa đủ dữ liệu trong tài liệu về điều kiện chuyển trạng thái và người thực hiện.
Xem mục Quy trình.

#### xb.bank.ingestion.log: Nhật ký nhập liệu ngân hàng: Trường State mặc định là gì khi tạo mới?
Cách hỏi khác: Trạng thái mặc định khi tạo mới; State tự động điền gì?
Trường State mặc định là Đã nhận. Xem mục Giá trị tự động điền.

#### xb.bank.ingestion.log: Nhật ký nhập liệu ngân hàng: Trường Company Id được lấy từ đâu khi tạo mới?
Cách hỏi khác: Công ty mặc định là gì; Company Id tự động điền từ đâu?
Trường Company Id mặc định tính lúc tạo mới. Xem mục Giá trị tự động điền.

#### xb.bank.ingestion.log: Nhật ký nhập liệu ngân hàng: Các trường Statement Line Id và Batch Id có cho phép sửa thủ công không?
Cách hỏi khác: Có sửa được Batch Id không; Statement Line Id có cho sửa tay không?
Không, các trường này không cho sửa tay tại tất cả các trạng thái Đã nhận, Đã xử lý, Trùng và Lỗi. Xem mục Sửa và xóa theo trạng thái.

#### xb.bank.ingestion.log: Nhật ký nhập liệu ngân hàng: Hệ thống tự động chuyển trạng thái từ Đã nhận sang các trạng thái khác như thế nào?
Cách hỏi khác: Quy trình chuyển trạng thái; điều kiện chuyển sang Đã xử lý là gì?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

## Cấu hình trước khi dùng

Đường dẫn menu: không có.
Danh mục cần khai báo trước:
- Kênh nguồn
- Định danh kết nối
- Dòng sao kê
- Mã lô
- Công ty
Tham số cần bật: không có.
Cách cấp số chứng từ: không có.

## Quy trình

Đã nhận -> Đã xử lý / Trùng / Lỗi

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Đã nhận | Đã xử lý | - | - | - |
| Đã nhận | Trùng | - | - | - |
| Đã nhận | Lỗi | - | - | - |

Các bước chính của chức năng:
1. Hệ thống ghi nhận dữ liệu vào trạng thái Đã nhận.
2. Hệ thống xử lý dữ liệu và chuyển sang trạng thái Đã xử lý, Trùng hoặc Lỗi tùy theo kết quả kiểm tra.

> **Lưu ý:** Các điều kiện chuyển trạng thái và người thực hiện chưa xác định [?].

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
1. Chọn chức năng tạo mới trong hệ thống.
2. Nhập thông tin vào trường Source Channel.
3. Nhập thông tin vào trường State.
4. Nhấn nút lưu để tạo mới.
Kết quả: Hệ thống tạo mới bản ghi với trạng thái và kênh nguồn đã nhập.

Lưu ý:
> **Quan trọng:** Các trường **Source Channel** và **State** là bắt buộc phải nhập.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản xử lý dữ liệu thành công
Hệ thống ghi nhận dữ liệu vào trạng thái Đã nhận. Sau khi hệ thống xử lý dữ liệu, trạng thái chuyển sang Đã xử lý.

Số liệu minh họa:
- Số lượng bản ghi: 10
- Giá trị dữ liệu: 1.000.000

Chứng từ được sinh:
- Hệ thống tự động tạo chứng từ sau khi chuyển sang trạng thái Đã xử lý.

Bút toán:
- Nợ: Tài khoản lấy từ trường cấu hình.
- Có: Tài khoản lấy từ trường cấu hình.

> **Lưu ý:** Các điều kiện chuyển trạng thái và người thực hiện chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (12 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Name | Name | Tên giao dịch. | Tùy chỉnh Xboss |
| Connector Id | Connector Id | - | Tùy chỉnh Xboss |
| Source Channel | Source Channel | - | Tùy chỉnh Xboss |
| Environment | Environment | Môi trường hệ thống. | Tùy chỉnh Xboss |
| State | State | Trạng thái giao dịch. | Tùy chỉnh Xboss |
| External Transaction Id | External Transaction Id | Mỗi trường đều chưa xác định [?]. | Tùy chỉnh Xboss |
| Account Number | Account Number | Số tài khoản. | Tùy chỉnh Xboss |
| Payload JSON | Payload JSON | Dữ liệu thô từ hệ thống bên ngoài. | Tùy chỉnh Xboss |
| Error Message | Error Message | Nội dung thông báo lỗi. | Tùy chỉnh Xboss |
| Statement Line Id | Statement Line Id | - | Tùy chỉnh Xboss |
| Batch Id | Batch Id | Mã lô giao dịch. | Tùy chỉnh Xboss |
| Company Id | Company Id | Công ty quản lý. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Name | Tự tính | tự tính | - | Luôn sửa được |
| Connector Id | Người dùng nhập | - | - | Luôn sửa được |
| Source Channel | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Environment | Tự lấy | lấy từ Connector Id | - | Luôn sửa được |
| State | Người dùng nhập | mặc định Đã nhận | Luôn bắt buộc | Luôn sửa được |
| External Transaction Id | Người dùng nhập | - | - | Luôn sửa được |
| Account Number | Người dùng nhập | - | - | Luôn sửa được |
| Payload JSON | Người dùng nhập | - | - | Luôn sửa được |
| Error Message | Người dùng nhập | - | - | Luôn sửa được |
| Statement Line Id | Hệ thống điền | - | - | Không sửa tay |
| Batch Id | Hệ thống điền | - | - | Không sửa tay |
| Company Id | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Source Channel:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| File Excel | Nguồn dữ liệu từ tệp tin Excel |
| Webhook realtime | Nguồn dữ liệu từ hệ thống gửi qua Webhook |
| API pull (cron) | Nập dữ liệu từ hệ thống khác qua API định kỳ |

Giá trị của State:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Đã nhận | - |
| Đã xử lý | - |
| Trùng | - |
| Lỗi | - |

## Giá trị tự động điền

Lúc tạo mới:
- State: mặc định Đã nhận
- Company Id: mặc định tính lúc tạo mới [Code]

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

| Nhóm trường | Đã nhận | Đã xử lý | Trùng | Lỗi |
| :--- | :--- | :--- | :--- | :--- |
| Statement Line Id | Không sửa tay | Không sửa tay | Không sửa tay | Không sửa tay |
| Batch Id | Không sửa tay | Không sửa tay | Không sửa tay | Không sửa tay |

Thêm và xóa chứng từ
- Không có dữ kiện về việc thêm hoặc xóa chứng từ tại các trạng thái hiện tại [?].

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
| Billing | có | - | - | - |
| Billing Administrator | có | có | có | - |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn vì hệ thống có trường công ty và quy tắc lọc theo công ty. Quyền truy cập được gộp từ các nhóm: người dùng cần thuộc một trong các nhóm có quyền để thực hiện thao tác.

Nhóm Quản lý kế toán có quyền Xem, Chỉnh sửa và Tạo bản ghi nhật ký nhập liệu ngân hàng. Nhóm Nhân viên kế toán chỉ có quyền Xem bản ghi nhật ký nhập liệu ngân hàng. Các quyền này được kế thừa theo cấu trúc nhóm: Nhóm Quản lý kế toán bao gồm quyền của Nhóm Nhân viên kế toán.

Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng thuộc quản lý. Hệ thống có chức năng chạy quyền hệ thống để thực hiện các tác vụ vượt phân quyền khi cần thiết.

> **Lưu ý:** Các quy tắc lọc bản ghi cụ thể cho từng loại dữ liệu chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-221 | Trường Tên không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ vì trường này chỉ dùng để hiển thị tên định danh cho bản ghi. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/xb_bank_ingestion_log.md#trường) | Giữ nguyên. |
| HT-KT-222 | Trường Mã lô nhập khẩu không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ vì trường này không được hiển thị. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/xb_bank_ingestion_log.md#trường) | Giữ nguyên vì trường này không được sử dụng trên giao diện. |
| HT-KT-223 | Trường Công ty không xuất hiện trên các giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ vì trường này chỉ dùng để lưu trữ dữ liệu nội bộ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/xb_bank_ingestion_log.md#trường) | Giữ nguyên. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/xb_bank_ingestion_log.md](../../_tech/ke_toan_tai_chinh/xb_bank_ingestion_log.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
