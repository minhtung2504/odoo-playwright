---
title: xb.bank.gateway.connector
linh_vuc: Kế toán & Tài chính
loai: chung_tu
model: xb.bank.gateway.connector
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# xb.bank.gateway.connector

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Cấu hình cổng thanh toán ngân hàng
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Nháp / chờ duyệt hồ sơ sang Đã duyệt merchant rồi sang Đã kết nối kỹ thuật hoặc Tạm ngưng
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Kích hoạt kết nối và Ingestion log
- [Chặn chính](#quy-tắc-chặn): Thông báo Merchant phải được duyệt trước khi kết nối kỹ thuật hoặc Cần cấu hình ít nhất một tài khoản ngân hàng hoặc Webhook token phải duy nhất
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### xb.bank.gateway.connector: Cổng kết nối: Hệ thống tự động tạo gì khi tạo mới cổng kết nối?
Cách hỏi khác: Các trường tự động điền khi tạo mới; Mã API và Webhook tự tạo như thế nào
Hệ thống tự động kiểm tra trường Mã API và Mã Webhook, nếu không có giá trị thì hệ thống tự tạo mã ngẫu nhiên. Ngoài ra, các trường Provider, Environment, State, Active và Chế độ xác thực cũng được mặc định điền khi tạo mới. Xem mục Tạo mới.

#### xb.bank.gateway.connector: Cổng kết nối: Có thể chỉnh sửa thông tin khi cổng thanh toán ở trạng thái Tạm ngưng không?
Cách hỏi khác: Cho phép sửa ở trạng thái Tạm ngưng không?
Có, người dùng có thể chỉnh sửa các trường thông tin ở mọi trạng thái của chứng từ bao gồm Nháp / chờ duyệt hồ sơ, Đã duyệt merchant, Đã kết nối kỹ thuật và Tạm ngưng. Xem mục Sửa và xóa theo trạng thái.

#### xb.bank.gateway.connector: Cổng kết nối: Làm thế nào để xem nhật ký nhập liệu của cổng kết nối?
Cách hỏi khác: Xem log hệ thống ở đâu?
Chọn chứng từ cần thiết trong menu Gateway connectors và nhấn nút Ingestion log. Hệ thống sẽ mở cửa sổ hiển thị danh sách và biểu mẫu của nhật ký nhập liệu thuộc cổng kết nối hiện tại. Xem mục Xem nhật ký hệ thống.

#### xb.bank.gateway.connector: Cổng kết nối: Tại sao hệ thống báo Webhook token phải duy nhất?
Cách hỏi khác: Lỗi trùng Webhook token; Tại sao không lưu được Webhook?
Hệ thống áp dụng ràng buộc cơ sở dữ liệu để đảm bảo Webhook token phải là duy nhất. Xem mục Quy tắc chặn.

#### xb.bank.gateway.connector: Kết nối cổng thanh toán: Hệ thống tự động tạo mã gì nếu để trống?
Cách hỏi khác: Mã API và Mã Webhook tự tạo như thế nào?; Nếu không nhập Mã API thì sao?
Hệ thống tự động kiểm tra trường Mã API và Mã Webhook, nếu không có giá trị thì hệ thống tự tạo mã ngẫu nhiên. Xem mục Nút bấm và chức năng.

#### xb.bank.gateway.connector: Kết nối cổng thanh toán: Có thể sửa đổi thông tin khi chứng từ ở trạng thái Đã kết nối kỹ thuật không?
Cách hỏi khác: Trạng thái Đã kết nối kỹ thuật có cho sửa không?; Cho phép sửa ở trạng thái nào?
Người dùng có thể chỉnh sửa các trường thông tin ở mọi trạng thái của chứng từ, bao gồm cả trạng thái Đã kết nối kỹ thuật. Xem mục Sửa và xóa theo trạng thái.

#### xb.bank.gateway.connector: Kết nối cổng thanh toán: Ai có quyền thực hiện các thao tác với dữ liệu kết nối cổng thanh toán?
Cách hỏi khác: Phân quyền cho cổng thanh toán; Ai được xem và sửa dữ liệu này?
Người dùng thuộc nhóm Quản lý kế toán có quyền xem, tạo, sửa và xóa dữ liệu kết nối cổng thanh toán ngân hàng. Người dùng thuộc nhóm Nhân viên kế toán chỉ có quyền xem dữ liệu này. Xem mục Phân quyền.

#### xb.bank.gateway.connector: Kết nối cổng thanh toán: Hệ thống báo lỗi gì khi bấm Kích hoạt kết nối mà chưa duyệt Merchant?
Cách hỏi khác: Lỗi khi chưa duyệt Merchant; Bấm Kích hoạt kết nối báo gì nếu chưa duyệt?
Hệ thống báo "Merchant phải được duyệt trước khi kết nối kỹ thuật." Xem mục Quy tắc chặn.

#### xb.bank.gateway.connector: Kết nối cổng thanh toán: Hệ thống báo lỗi gì khi bấm Kích hoạt kết nối mà chưa cấu hình tài khoản ngân hàng?
Cách hỏi khác: Lỗi khi thiếu tài khoản ngân hàng; Cần cấu hình tài khoản ngân hàng báo gì?
Hệ thống báo "Cần cấu hình ít nhất một tài khoản ngân hàng → journal." Xem mục Quy tắc chặn.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập đường dẫn: Invoicing ‣ Configuration ‣ Gateway connectors.

Các danh mục cần khai báo trước:
- Công ty
- Nhà cung cấp
- Môi trường
- Trạng thái

Không có thông tin về tham số cần bật hoặc cách cấp số chứng từ.

## Quy trình

Nháp / chờ duyệt hồ sơ -> Đã duyệt merchant -> Đã kết nối kỹ thuật / Tạm ngưng

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Nháp / chờ duyệt hồ sơ | Đã duyệt merchant | - | Chưa xác định [?] | Chưa xác định [?] |
| Đã duyệt merchant | Đã kết nối kỹ thuật | Kích hoạt kết nối | Chưa xác định [?] | Merchant phải được duyệt trước khi kết nối kỹ thuật và cần cấu hình ít nhất một tài khoản ngân hàng |
| Đã kết nối kỹ thuật | Tạm ngưng | - | Chưa xác định [?] | Chưa xác định [?] |

> **Lưu ý:** Nút Ingestion log luôn hiển thị trên giao diện.

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Kích hoạt kết nối
1. Truy cập menu Gateway connectors.
2. Chọn chứng từ cần thiết.
3. Nhấn nút Kích hoạt kết nối.
4. Hệ thống cập nhật trạng thái sang Đã kết nối kỹ thuật.

> **Lưu ý:** Nút Kích hoạt kết nối chỉ hiển thị khi trạng thái của chứng từ là Đã kết nối kỹ thuật [?].

### Xem nhật ký hệ thống
1. Truy cập menu Gateway connectors.
2. Chọn chứng từ cần thiết.
3. Nhấn nút Ingestion log để xem nhật ký hệ thống.

## Kịch bản minh họa

Kịch bản này mô tả quá trình chuyển đổi trạng thái từ Đã duyệt merchant sang Đã kết nối kỹ thuật khi cổng thanh toán đã được cấu hình đầy đủ.

1. Người dùng kiểm tra trạng thái hiện tại của cổng thanh toán là Đã duyệt merchant.
2. Người dùng đảm bảo hệ thống đã có ít nhất một tài khoản ngân hàng cấu hình.
3. Người dùng nhấn nút Kích hoạt kết nối.
4. Hệ thống kiểm tra trạng thái hiện tại và sự tồn tại của tài khoản ngân hàng.
5. Hệ thống cập nhật trạng thái sang Đã kết nối kỹ thuật.

Số liệu minh họa:
- Trạng thái ban đầu: Đã duyệt merchant.
- Trạng thái sau khi thực hiện: Đã kết nối kỹ thuật.
- Chứng từ được sinh: Không có.
- Bút toán Nợ/Có: Ghi nhận theo trường cấu hình.

### Kịch bản tạo mới cổng thanh toán

Kịch bản này mô tả quá trình hệ thống tự động khởi tạo các thông tin định danh khi tạo mới bản ghi.

1. Người dùng tạo mới bản ghi cổng thanh toán.
2. Hệ thống kiểm tra trường Mã API. Nếu trường này trống, hệ thống tự tạo mã ngẫu nhiên.
3. Hệ thống kiểm tra trường Mã Webhook. Nếu trường này trống, hệ thống tự tạo mã ngẫu nhiên.
4. Hệ thống tạo bản ghi với các giá trị đã được bổ sung.
5. Bản ghi được lưu với trạng thái Nháp / chờ duyệt hồ sơ.

Số liệu minh họa:
- Mã API: Hệ thống tự tạo (ví dụ: API_001).
- Mã Webhook: Hệ thống tự tạo (ví dụ: WH_001).
- Trạng thái: Nháp / chờ duyệt hồ sơ.
- Bút toán Nợ/Có: Ghi nhận theo trường cấu hình.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (19 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Name | Name | Tên cổng thanh toán. | Tùy chỉnh Xboss |
| Provider | Provider | Chọn nhà cung cấp dịch vụ thanh toán. | Tùy chỉnh Xboss |
| Mã merchant | Mã merchant | Mã định danh của đơn vị kinh doanh. | Tùy chỉnh Xboss |
| PayME x-api-client | PayME x-api-client | Chuỗi định danh PayME cấp cho kết nối. | Tùy chỉnh Xboss |
| PayME Secret Key (checksum) | PayME Secret Key (checksum) | Khóa bí mật dùng để xác thực giao dịch. | Tùy chỉnh Xboss |
| Environment | Environment | Môi trường vận hành của hệ thống. | Tùy chỉnh Xboss |
| State | State | Trạng thái hoạt động của cổng thanh toán. | Tùy chỉnh Xboss |
| Active | Active | Trạng thái kích hoạt của cổng thanh toán. | Tùy chỉnh Xboss |
| Company Id | Company Id | Công ty quản lý cổng thanh toán. | Tùy chỉnh Xboss |
| API Key (Odoo nhận webhook) | API Key (Odoo nhận webhook) | Khóa API để nhận thông báo từ cổng thanh toán. | Tùy chỉnh Xboss |
| Webhook path token | Webhook path token | Mã định danh đường dẫn nhận thông báo. | Tùy chỉnh Xboss |
| Webhook URL | Webhook URL | Địa chỉ nhận thông báo từ cổng thanh toán. | Tùy chỉnh Xboss |
| Tài khoản NH | Tài khoản NH | Danh sách tài khoản ngân hàng liên kết. | Tùy chỉnh Xboss |
| Log Ids | Log Ids | Danh sách lịch sử giao dịch. | Tùy chỉnh Xboss |
| Log Count | Log Count | Số lượng bản ghi lịch sử. | Tùy chỉnh Xboss |
| Chế độ xác thực | Chế độ xác thực | Phương thức xác thực giao dịch. | Tùy chỉnh Xboss |
| PayME Public Key (RSA) | PayME Public Key (RSA) | Khóa công khai của PayME. | Tùy chỉnh Xboss |
| Merchant Private Key | Merchant Private Key | Khóa riêng của đơn vị kinh doanh. | Tùy chỉnh Xboss |
| Note | Note | Ghi chú bổ sung. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Name | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Provider | Người dùng nhập | mặc định Generic / Custom (X-API-Key) | Luôn bắt buộc | Luôn sửa được |
| Mã merchant | Người dùng nhập | - | - | Luôn sửa được |
| PayME x-api-client | Người dùng nhập | - | - | Luôn sửa được |
| PayME Secret Key (checksum) | Người dùng nhập | - | - | Luôn sửa được |
| Environment | Người dùng nhập | mặc định Sandbox | Luôn bắt buộc | Luôn sửa được |
| State | Người dùng nhập | mặc định Nháp / chờ duyệt hồ sơ | Luôn bắt buộc | Luôn sửa được |
| Active | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Company Id | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Luôn sửa được |
| API Key (Odoo nhận webhook) | Người dùng nhập | gán thêm khi lưu mới | Khi Provider là Generic / Custom (X-API-Key) | Luôn sửa được |
| Webhook path token | Người dùng nhập | gán thêm khi lưu mới | - | Luôn sửa được |
| Webhook URL | Tự tính | tự tính từ Webhook path token | - | Luôn sửa được |
| Tài khoản NH | Người dùng nhập | - | - | Luôn sửa được |
| Log Ids | Người dùng nhập | - | - | Luôn sửa được |
| Log Count | Tự tính | tự tính từ Log Ids | - | Luôn sửa được |
| Chế độ xác thực | Người dùng nhập | mặc định Checksum md5 | Luôn bắt buộc | Luôn sửa được |
| PayME Public Key (RSA) | Người dùng nhập | - | - | Luôn sửa được |
| Merchant Private Key | Người dùng nhập | - | - | Luôn sửa được |
| Note | Người dùng nhập | - | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Provider:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Generic / Custom (X-API-Key) | - |
| PayME (IPN + checksum) | - |

Giá trị của Environment:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Sandbox | - |
| Production | - |

Giá trị của State:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Nháp / chờ duyệt hồ sơ | - |
| Đã duyệt merchant | - |
| Đã kết nối kỹ thuật | - |
| Tạm ngưng | - |

Giá trị của Chế độ xác thực:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Checksum md5 | - |
| RSA + AES (Phase 3b) | - |

## Giá trị tự động điền

Lúc tạo mới:
- Provider: mặc định Generic / Custom (X-API-Key)
- Environment: mặc định Sandbox
- State: mặc định Nháp / chờ duyệt hồ sơ
- Active: mặc định True
- Company Id: mặc định tính lúc tạo mới [Code]
- Chế độ xác thực: mặc định Checksum md5

Khi lưu (trường tính có lưu và giá trị gán thêm):
- API Key (Odoo nhận webhook) (gán thêm khi lưu mới), Webhook path token (gán thêm khi lưu mới)

Khi bấm nút:
- Kích hoạt kết nối: ghi State

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Kích hoạt kết nối | ẩn khi State là Đã kết nối kỹ thuật | - | Tùy chỉnh Xboss | có |
| Ingestion log | luôn hiện | - | Tùy chỉnh Xboss | có |

#### Kích hoạt kết nối
- Kích hoạt: nút Kích hoạt kết nối trên cổng thanh toán
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái phải là Đã duyệt merchant hoặc Đã kết nối kỹ thuật; phải có ít nhất một tài khoản ngân hàng. Thiếu thì hệ thống báo "Merchant phải được duyệt trước khi kết nối kỹ thuật." hoặc "Cần cấu hình ít nhất một tài khoản ngân hàng → journal."
- Các bước xử lý:
  1. Hệ thống kiểm tra trạng thái hiện tại của cổng thanh toán.
  2. Hệ thống kiểm tra sự tồn tại của tài khoản ngân hàng cấu hình.
  3. Hệ thống cập nhật trạng thái sang Đã kết nối kỹ thuật.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: Trạng thái đổi thành Đã kết nối kỹ thuật; không sinh chứng từ; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Ingestion log
- Kích hoạt: nút Ingestion log trên cổng kết nối
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống mở cửa sổ hiển thị danh sách và biểu mẫu của nhật ký nhập liệu (Ingestion log) thuộc cổng kết nối hiện tại.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Tạo mới
- Kích hoạt: tự động khi tạo mới
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống kiểm tra trường Mã API, nếu không có giá trị thì hệ thống tự tạo mã ngẫu nhiên.
  2. Hệ thống kiểm tra trường Mã Webhook, nếu không có giá trị thì hệ thống tự tạo mã ngẫuẩn.
  3. Hệ thống thực hiện tạo bản ghi với các giá trị đã được bổ sung.
- Dữ liệu tự lấy: Mã API và Mã Webhook lấy từ hệ thống tạo ngẫu nhiên
- Kết quả: tạo mới bản ghi ở trạng thái Nháp / chờ duyệt hồ sơ; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Bấm nút Kích hoạt kết nối | "Merchant phải được duyệt trước khi kết nối kỹ thuật." | [?] |
| Bấm nút Kích hoạt kết nối | "Cần cấu hình ít nhất một tài khoản ngân hàng → journal." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "Webhook token phải duy nhất." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Nháp / chờ duyệt hồ sơ | Đã duyệt merchant | Đã kết nối kỹ thuật | Tạm ngưng |
| :--- | :--- | :--- | :--- | :--- |
| **Thông tin chung** | Cho phép sửa | Cho phép sửa | Cho phép sửa | Cho phép sửa |
| **Thông tin kết nối** | Cho phép sửa | Cho phép sửa | Cho phép sửa | Cho phép sửa |
| **Thông tin thanh toán** | Cho phép sửa | Cho phép sửa | Cho phép sửa | Cho phép sửa |

Quy định chỉnh sửa
Người dùng có thể chỉnh sửa các trường thông tin ở mọi trạng thái của chứng từ.

Quy định xóa
Chưa xác định [?] khả năng xóa chứng từ ở các trạng thái khác nhau.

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
| Billing Administrator | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản lý kế toán có quyền xem, tạo, sửa và xóa dữ liệu kết nối cổng thanh toán ngân hàng. Người dùng thuộc nhóm Nhân viên kế toán chỉ có quyền xem dữ liệu này.

Quy tắc lọc bản ghi áp dụng cho mọi người trong hệ thống. Hệ thống có trường công ty và áp dụng quy tắc lọc theo công ty để đảm bảo người dùng chỉ thấy dữ liệu của công ty đang chọn. Các quyền truy cập được gộp theo nhóm: người dùng có quyền nếu thuộc ít nhất một nhóm có quyền hoặc thỏa mãn đồng thời các quy tắc toàn cục.

Các chức năng và trường dữ liệu được ẩn hoặc hiện dựa trên nhóm người dùng. Hệ thống hỗ trợ các chức năng chạy vượt phân quyền cho các tác vụ hệ thống như xử lý phản hồi từ cổng thanh toán.

Vai trò cụ thể của từng nhóm người dùng chưa xác định [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Tài khoản NH | Danh sách dòng con của chứng từ | - |
| Log Ids | Danh sách dòng con của chứng từ | - |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-217 | Hệ thống sử dụng quyền hệ thống để lấy URL gốc của trang web từ cấu hình hệ thống. | Việc sử dụng quyền hệ thống ở đây chỉ để truy cập thông tin cấu hình chung của công ty và không ảnh hưởng đến dữ liệu nghiệp vụ. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/xb_bank_gateway_connector.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi chuẩn để lấy thông tin cấu hình hệ thống. |
| HT-KT-218 | Trường Công ty không xuất hiện trên các giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ vì trường này được thiết lập mặc định theo công ty hiện tại của người dùng. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/xb_bank_gateway_connector.md#trường) | Giữ nguyên vì trường này là bắt buộc và tự động lấy giá trị từ môi trường hệ thống. |
| HT-KT-219 | Trường nhật ký kết nối không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/xb_bank_gateway_connector.md#trường) | Giữ nguyên. |
| HT-KT-220 | Trường Khóa công khai PayME (RSA) hiện không có trên giao diện người dùng. | Người dùng không thể nhập hoặc xem thông tin khóa công khai của PayME. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/xb_bank_gateway_connector.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các tác vụ xử lý ngầm hoặc tích hợp hệ thống. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/xb_bank_gateway_connector.md](../../_tech/ke_toan_tai_chinh/xb_bank_gateway_connector.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
