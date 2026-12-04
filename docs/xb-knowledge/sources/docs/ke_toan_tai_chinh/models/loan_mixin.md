---
title: loan.mixin
linh_vuc: Tài chính – Vay & cho vay
loai: chung_tu
model: loan.mixin
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# loan.mixin

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ vay không có thông tin về nút, số chứng từ, trường bắt buộc hoặc menu.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Dự thảo sang Xác nhận và sang Đã thanh toán.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Hệ thống tự động tạo mới bản ghi ở trạng thái Dự thảo khi tạo mới.
- [Chặn chính](#quy-tắc-chặn): Hệ thống báo lỗi khi lưu nếu chứng từ không ở trạng thái Dự thảo khi xóa.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### loan.mixin: Khoản vay: Hệ thống tự động lấy số thứ tự khi nào?
Cách hỏi khác: Làm thế nào để lấy số thứ tự tự động?; Tự động lấy số thứ tự khi nào
Hệ thống tự động lấy số thứ tự khi người dùng tạo mới bản ghi mà trường Tên không có giá trị hoặc bằng '/'. Hệ thống sử dụng hàm lấy số thứ tự để sinh tên cho bản ghi.
Xem mục Tạo mới.

#### loan.mixin: Khoản vay: Tại sao hệ thống báo lỗi khi lưu chứng từ?
Cách hỏi khác: Lỗi "The document... must be in Draft state to get deleted" là gì?; Tại sao không lưu được?
Hệ thống báo lỗi này khi người dùng cố gắng xóa chứng từ nhưng chứng từ không ở trạng thái Dự thảo. Người dùng cần chuyển chứng từ về trạng thái Dự thảo trước khi thực hiện xóa.
Xem mục Quy tắc chặn.

#### loan.mixin: Khoản vay: Khi tạo mới chứng từ, hệ thống mặc định các trường nào?
Cách hỏi khác: Các trường mặc định khi tạo mới?; Tình trạng mặc định là gì?
Hệ thống mặc định trạng thái là Dự thảo và trường Tham chiếu là /.
Xem mục Giá trị tự động điền.

#### loan.mixin: Khoản vay: Làm thế nào để hệ thống tự động sinh bản ghi mới?
Cách hỏi khác: Quy trình tạo mới bản ghi?; Hệ thống tạo mới như thế nào?
Hệ thống kiểm tra trường Tên, nếu trống hoặc bằng '/' thì lấy số thứ tự từ hàm lấy số thứ tự để tạo mới bản ghi. Bản ghi mới sẽ ở trạng thái Dự thảo và sinh bút toán Nợ/Có theo trường cấu hình.
Xem mục Tạo mới.

#### loan.mixin: Khoản vay: Làm sao để sửa trường Tham chiếu sau khi tạo mới?
Cách hỏi khác: Sửa tham chiếu như thế nào?; Cập nhật tham chiếu sau khi lưu
Trường Tham chiếu được gán thêm khi lưu mới.
Xem mục Giá trị tự động điền.

#### loan.mixin: Khoản vay: Trường Tham chiếu mặc định là gì?
Cách hỏi khác: Tham chiếu mặc định là gì?; Giá trị mặc định của Tham chiếu?
Khi tạo mới, trường Tham chiếu mặc định là /. Trường này được gán thêm giá trị khi lưu mới.
Xem mục Giá trị tự động điền.

#### loan.mixin: Khoản vay: Ai có quyền xem dữ liệu của công ty?
Cách hỏi khác: Làm sao để xem dữ liệu theo công ty?; Quyền xem dữ liệu công ty?
Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn vì mẫu dữ liệu có trường Công ty và có quy tắc lọc theo công ty. Hệ thống áp dụng quyền truy cập dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi.
Xem mục Phân quyền.

#### loan.mixin: Khoản vay: Làm sao để xóa chứng từ?
Cách hỏi khác: Cách xóa chứng từ?; Xóa chứng từ như thế nào?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Không có.

## Quy trình

Dự thảo -> Xác nhận -> Đã thanh toán

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Dự thảo | Xác nhận | - | - | - |
| Xác nhận | Đã thanh toán | - | - | - |

## Hướng dẫn thao tác

Vì dữ kiện cung cấp cho chứng từ vay không chứa thông tin về nút, số chứng từ, trường bắt buộc hoặc menu, các nội dung hướng dẫn thao tác chưa xác định [?].

## Kịch bản minh họa

Mức tin cậy: [UI]

### Kịch bản giải ngân khoản vay

Bước 1: Tạo mới bản ghi
Người dùng tạo mới bản ghi khoản vay. Hệ thống kiểm tra trường Tên. Nếu trường Tên không có giá trị hoặc bằng '/', hệ thống tự động lấy số thứ tự từ hàm lấy số thứ tự [Code]. Hệ thống tạo mới bản ghi ở trạng thái Dự thảo.

Bước 2: Xác nhận và Thanh toán
Hệ thống tự động chuyển trạng thái từ Dự thảo sang Xác nhận và sau đó sang Đã thanh toán.

Kết quả và Bút toán
Hệ thống sinh bản ghi ở trạng thái Đã thanh toán. Bút toán Nợ/Có được ghi nhận theo trường cấu hình.

Số liệu minh họa:
- Tên: Khoản vay 001 (hệ thống tự lấy số thứ tự)
- Trạng thái cuối: Đã thanh toán
- Bút toán:
    - Nợ: Tài khoản lấy từ trường cấu hình
    - Có: Tài khoản lấy từ trường cấu hình

> **Lưu ý:** Hệ thống không cho phép hoàn tác sau khi tạo mới.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (6 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tình trạng | Status | Tình trạng dùng để theo dõi tiến độ xử lý. | Tùy chỉnh Xboss |
| Tham chiếu | Ref. | Tham chiếu dùng để định danh hồ sơ. | Tùy chỉnh Xboss |
| Tiền tệ | Currency | Tiền tệ dùng để chọn đơn vị tiền tệ. | Tùy chỉnh Xboss |
| Công ty | Company | Công ty dùng để chọn đơn vị kinh doanh. | Tùy chỉnh Xboss |
| Ngày đến hạn | Due Date | Ngày đến hạn dùng để theo theo dõi thời điểm thanh toán. | Tùy chỉnh Xboss |
| Ngày đề nghị | Date Confirmed | Ngày đề nghị dùng để ghi nhận ngày gửi yêu cầu. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tình trạng | Người dùng nhập | mặc định Dự thảo | Luôn bắt buộc | Luôn sửa được |
| Tham chiếu | Hệ thống điền | mặc định /; gán thêm khi lưu mới | Luôn bắt buộc | Không sửa tay |
| Tiền tệ | Người dùng nhập | - | - | Luôn sửa được |
| Công ty | Người dùng nhập | - | - | Luôn sửa được |
| Ngày đến hạn | Người dùng nhập | - | - | Luôn sửa được |
| Ngày đề nghị | Người dùng nhập | - | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Tình trạng:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Dự thảo | Chứng từ chưa được phê duyệt |
| Xác nhận | Chứng từ đã được phê duyệt |
| Đã thanh toán | Chứng từ đã được thanh toán |

## Giá trị tự động điền

Lúc tạo mới:
- Tình trạng: mặc định Dự thảo
- Tham chiếu: mặc định /; gán thêm khi lưu mới

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Tham chiếu (gán thêm khi lưu mới)

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|

#### Tạo mới
- Kích hoạt: tự động khi tạo mới
- Ai được chạy: không có
- Điều kiện trước: không có
- Các bước xử lý:
  1. Hệ thống kiểm tra trường Tên. Nếu trường Tên không có giá trị hoặc bằng '/', hệ thống tự động lấy số thứ tự từ hàm lấy số thứ tự.
  2. Hệ thống thực hiện tạo mới bản ghi.
- Dữ liệu tự lấy: Tên lấy từ hàm lấy số thứ tự
- Kết quả: sinh bản ghi ở trạng thái Dự thảo; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

Không có công thức tính riêng.

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu | "The document '%s' must be in Draft state to get deleted. Please set it to Draft first!" | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Dự thảo | Xác nhận | Đã thanh toán |
| :--- | :--- | :--- | :--- |
| Tham chiếu | Sửa được | Không sửa tay | Không sửa tay |

Chi tiết thay đổi:
- Thêm hoặc xóa dữ liệu chưa xác định [?].
- Xóa chứng từ chưa xác định [?].

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

không có

## Liên kết phân hệ khác

Không có phát sinh sang phân hệ khác trong dữ kiện.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| (không có dòng quyền riêng cho model này) | - | - | - | - |

Mức tin cậy: [?]

Hệ thống áp dụng quyền truy cập dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn vì mẫu dữ liệu có trường Công ty và có quy tắc lọc theo công ty.

Quyền truy cập mẫu dữ liệu được gộp qua các nhóm người dùng. Quy tắc lọc toàn cục yêu cầu thỏa mãn đồng thời tất cả các điều kiện, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện.

Hệ thống ẩn các trường, nút và menu dựa trên nhóm người dùng. Các chức năng chạy quyền hệ thống cho phép thực hiện hành động vượt phân quyền.

Vai trò cụ thể của người dùng chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-168 | Trường Trạng thái hiện chưa xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường Trạng thái. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_mixin.md#trường) | Giữ nguyên vì trường này có thể được sử dụng trong các view cấu hình hoặc view nội bộ. |
| HT-KT-169 | Trường Tiền tệ không xuất hiện trên giao diện người dùng. | Việc thiếu trường này trên giao diện không ảnh hưởng đến tính toán và xử lý dữ liệu. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_mixin.md#trường) | Giữ nguyên vì trường này chỉ dùng để phục vụ tính toán nội bộ. |
| HT-KT-170 | Trường Công ty không xuất hiện trên bất kỳ giao diện người dùng nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_mixin.md#trường) | Giữ nguyên. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/loan_mixin.md](../../_tech/ke_toan_tai_chinh/loan_mixin.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
