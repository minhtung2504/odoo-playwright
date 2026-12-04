---
title: ir.actions.report.execution
linh_vuc: Kế toán & Tài chính
loai: wizard
model: ir.actions.report.execution
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# ir.actions.report.execution

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): không có
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Draft sang Hoàn tất (tất toán)
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): Hệ thống tạo hoặc ghi dữ liệu vào Kênh thảo luận khi thực hiện các thao tác liên quan đến việc tạo hoặc ghi chứng từ.

## Hỏi đáp nhanh

#### ir.actions.report.execution: Có xóa được khi đã hoàn tất không?
Cách hỏi khác: -
**Có xóa được không?**
Không, chứng từ chỉ có thể xóa khi ở trạng thái Draft. Xem mục Sửa và xóa theo trạng thái.

#### ir.actions.report.execution: Có thêm hoặc xóa dữ liệu khi đã hoàn tất không?
Cách hỏi khác: -
**Có thêm được không?**
Không, chứng từ chỉ có thể thêm hoặc xóa khi ở trạng thái Draft. Xem mục Sửa và xóa theo trạng thái.

#### ir.actions.report.execution: Hệ thống có tự động tạo dữ liệu vào Kênh thảo luận khi tạo chứng từ không?
Cách hỏi khác: -
**Có gửi vào kênh thảo luận không?**
Có, hệ thống thực hiện tạo hoặc ghi dữ liệu vào Kênh thảo luận khi thực hiện các thao tác liên quan đến việc tạo hoặc ghi chứng từ. Xem mục Liên kết phân hệ khác.

#### ir.actions.report.execution: Khi tạo mới chứng từ, trạng thái mặc định của hệ thống là gì?
Cách hỏi khác: -
**Trạng thái mặc định là gì?**
Trạng thái mặc định là Draft. Xem mục Giá trị tự động điền.

#### ir.actions.report.execution: Ai có quyền quản trị và xóa báo cáo?
Cách hỏi khác: Quyền xóa báo cáo; Ai được quyền quản trị báo cáo
Nhóm Quản trị hệ thống có quyền Đọc, Ghi, Tạo và Xóa đối với báo cáo.
Xem mục Phân quyền.

#### ir.actions.report.execution: Chứng từ có thể xóa khi ở trạng thái nào?
Cách hỏi khác: Xóa chứng từ ở trạng trạng thái nào; Điều kiện xóa chứng từ
Chứng từ chỉ có thể xóa khi ở trạng thái Draft.
Xem mục Sửa và xóa theo trạng thái.

#### ir.actions.report.execution: Hệ thống có ghi dữ liệu sang phân hệ nào khi tạo chứng từ?
Cách hỏi khác: Liên kết phân hệ; Ghi dữ liệu sang kế toán
Hệ thống thực hiện tạo hoặc ghi dữ liệu vào Kênh thảo luận khi thực hiện các thao tác liên quan đến việc tạo hoặc ghi chứng từ.
Xem mục Liên kết phân hệ khác.

## Cấu hình trước khi dùng

Đường dẫn menu mở chứng từ: không có.
Danh mục cần khai báo trước:
- Report
- Attachment
Tham số cần bật: không có.
Cách cấp số chứng từ: không có.

## Quy trình

Draft -> Hoàn tất (tất toán)

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Draft | Hoàn tất (tất toán) | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
1. Truy cập menu chưa xác định [?].
2. Nhấn nút chưa xác định [?].
3. Nhập các thông tin vào các trường chưa xác định [?].
4. Nhấn nút chưa xác định [?].
Kết quả: Hệ thống tạo mới chứng từ.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản hoàn tất (tất toán)

Hệ thống cho phép chuyển trạng thái từ Dự thảo sang Hoàn tất (tất toán).

1. Người dùng thực hiện thao tác chuyển trạng thái từ Dự thảo sang Hoàn tất (tất toán).
2. Hệ thống thực hiện tạo hoặc ghi dữ liệu vào Kênh thảo luận khi thực hiện các thao tác liên quan đến việc tạo hoặc ghi chứng từ.

Trạng thái và dữ liệu:
- Trạng thái bắt đầu: Dự thảo.
- Trạng thái kết thúc: Hoàn tất (tất toán).
- Các trường hệ thống tự điền: Chưa xác định [?].
- Bút toán Nợ/Có: Chưa xác định [?].
- Chứng từ được sinh: Chưa xác định [?].

> **Lưu ý:** Chưa xác định [?] các chứng từ cụ thể, trạng thái hoặc bút toán Nợ/Có phát sinh sang các phân hệ kế toán, kho, dự án, lương từ dữ kiện được cung cấp.

## Các trường

Chưa tìm thấy bản dịch tiếng Việt của module; hai cột nhãn dùng chuỗi gốc trong mã nguồn.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (7 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Report | Report | Chọn báo cáo cần thực hiện. | Tùy chỉnh Xboss |
| Arguments | Arguments | Nhập các tham số bổ sung cho báo cáo. | Tùy chỉnh Xboss |
| Context | Context | Cấu hình ngữ cảnh thực hiện báo cáo. | Tùy chỉnh Xboss |
| State | State | Trạng thái hiện tại của báo cáo. | Tùy chỉnh Xboss |
| Time | Time | Thời gian thực hiện báo trình báo cáo. | Tùy chỉnh Xboss |
| Attachment | Attachment | Đính kèm tệp tin liên quan. | Tùy chỉnh Xboss |
| User Following | User Following | Danh sách người dùng theo dõi báo cáo. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Report | Hệ thống điền | - | Luôn bắt buộc | Không sửa tay |
| Arguments | Hệ thống điền | - | - | Không sửa tay |
| Context | Hệ thống điền | - | - | Không sửa tay |
| State | Hệ thống điền | mặc định Draft | Luôn bắt buộc | Không sửa tay |
| Time | Hệ thống điền | - | - | Không sửa tay |
| Attachment | Tự tính | tự tính từ State | - | Luôn sửa được |
| User Following | Người dùng nhập | - | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của State:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Draft | Trạng thái chờ xử lý |
| Hoàn tất (tất toán) | Trạng thái đã hoàn tất thanh toán |

## Giá trị tự động điền

Lúc tạo mới:
- State: mặc định Draft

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
| Report | Draft, Hoàn tất (tất toán) | Không sửa tay |
| Arguments | Draft, Hoàn tất (tất toán) | Không sửa tay |
| Context | Draft, Hoàn tất (tất toán) | Không sửa tay |
| State | Draft, Hoàn tất (tất toán) | Không sửa tay |
| Time | Draft, Hoàn tất (tất toán) | Không sửa tay |

Chứng từ chỉ có thể thêm hoặc xóa khi ở trạng thái Draft.
Chứng từ chỉ có thể xóa khi ở trạng thái Draft.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Mục Tự động chạy và thông báo không có.

## Liên kết phân hệ khác

Mức tin cậy: [?]

### Liên kết phân hệ khác

Hệ thống thực hiện tạo hoặc ghi dữ liệu vào Kênh thảo luận khi thực hiện các thao tác liên quan đến việc tạo hoặc ghi chứng từ.

Chưa xác định [?] các chứng từ cụ thể, trạng thái hoặc bút toán Nợ/Có phát sinh sang các phân hệ kế toán, kho, dự án, lương từ dữ kiện được cung cấp.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Settings | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn nếu mẫu dữ liệu có trường công ty và có quy tắc lọc công ty [?]. Quyền truy cập được gộp từ quyền mẫu dữ liệu và quyền nhóm; các quy tắc toàn cục phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện.

Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Hệ thống cho phép thực hiện các chức năng vượt phân quyền như in báo cáo và lấy kênh thông tin. Nhóm Quản trị hệ thống có quyền Đọc, Ghi, Tạo và Xóa đối với báo cáo. Các vai trò khác chưa xác định [?].

> **Lưu ý:** Hệ thống kiểm tra quyền truy cập dựa trên nhóm người dùng hiện tại và các quyền được gán cho nhóm đó.

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-147 | Hệ thống sử dụng quyền hệ thống để gửi thông báo sau khi in báo cáo, nhằm đảm bảo việc gửi thông báo thành công ngay cả khi có sự cố trong quá trình in. | Việc sử dụng quyền hệ thống là cần thiết để đảm bảo tính toàn vẹn của quy trình gửi thông báo. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/ir_actions_report_execution.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên. |
| HT-KT-148 | Hệ thống tự động tìm kiếm và tạo mới kênh thảo luận nhóm cho người dùng dựa nhân danh đối tác liên quan. [Code] | Hệ thống sử dụng quyền hệ thống để truy cập dữ liệu thảo luận chung, cho phép người dùng tìm thấy các kênh thảo luận hiện có thay vì bị giới hạn bởi quy trình tạo mới mặc định. [Code] | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/ir_actions_report_execution.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là xử lý logic nghiệp vụ cụ thể cho báo cấu hình báo cáo. |
| HT-KT-149 | Trường Người tạo không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến chức năng nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/ir_actions_report_execution.md#trường) | Giữ nguyên vì trường này chỉ phục vụ cho mục đích kỹ thuật hoặc lịch sử hệ thống. |
| HT-KT-150 | Trường Ngày tạo không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ vì trường này chỉ dùng để ghi nhận thời điểm tạo bản ghi. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/ir_actions_report_execution.md#trường) | Giữ nguyên. |
| HT-KT-151 | Trường Báo cáo không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến chức năng nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/ir_actions_report_execution.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho mục đích nội bộ hoặc xử lý dữ liệu ngầm. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/ir_actions_report_execution.md](../../_tech/ke_toan_tai_chinh/ir_actions_report_execution.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
