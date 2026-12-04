---
title: advance.approval.request
linh_vuc: Nhân sự & Lương
loai: wizard
model: advance.approval.request
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# advance.approval.request

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): không có
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Người dùng thực hiện thao tác trên chứng từ và nhấn nút Submit để gửi yêu cầu.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Nút Submit tạo mới chứng từ yêu cầu phê duyệt và cập nhật liên kết giữa các khoản tạm ứng.
- [Chặn chính](#quy-tắc-chặn): Hệ thống báo lỗi khi các khoản tạm ứng không thuộc cùng một nhân viên hoặc không có dòng dữ liệu.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### advance.approval.request: Yêu cầu phê duyệt tạm ứng: Không thể gửi yêu cầu phê duyệt nếu nó đã được liên kết với một yêu cầu phê duyệt khác?
Cách hỏi khác: Tại sao không gửi được yêu cầu đã liên kết; Lỗi liên kết yêu cầu phê duyệt
Hệ thống yêu cầu yêu cầu phê duyệt tạm ứng chưa được liên kết với bất kỳ yêu cầu phê duyệt nào khác. Nếu không hệ thống báo lỗi "Cannot submit the Advance Request '[Tên yêu cầu]' that has been linked to an approval request." Xem mục Nút bấm và chức năng.

#### advance.approval.request: Yêu cầu phê duyệt tạm ứng: Khi nhấn nút Submit hệ thống sẽ thực hiện những gì?
Cách hỏi khác: Nút Submit làm gì; Quy trình gửi yêu cầu phê duyệt
Hệ thống kiểm tra tính hợp lệ của dữ liệu, tạo mới chứng từ yêu cầu phê duyệt và cập nhật liên kết giữa các khoản tạm ứng với yêu cầu phê duyệt mới tạo. Sau đó hệ thống chuyển hướng người dùng đến giao diện của chứng từ yêu cầu phê duyệt vừa tạo. Xem mục Nút bấm và chức năng.

#### advance.approval.request: Yêu cầu phê duyệt tạm ứng: Các thông tin nào được hệ thống tự động lấy khi tạo yêu cầu phê duyệt?
Cách hỏi khác: Các trường tự động điền khi Submit; Dữ liệu lấy từ đâu khi gửi yêu cầu
Tiêu đề lấy từ Tiêu đề, Loại phê duyệt lấy từ Loại phê duyệt cho nhân viên, Nhân viên lấy từ Nhân viên của khoản tạm ứng đầu tiên, Ngày lấy từ ngày hiện tại, Công ty lấy từ Công ty hiện tại, Đơn vị tiền tệ lấy từ Đơn vị tiền tệ của công ty và Hạn chót lấy từ cấu hình của Loại phê duyệt cho nhân viên. Xem mục Nút bấm và chức năng.

#### advance.approval.request: Yêu cầu phê duyệt tạm ứng: Có thể chỉnh sửa trường Employee Advance khi chứng từ đang ở một số màn hình không?
Cách hỏi khác: Có sửa được trường Employee Advance không?
Không thể chỉnh sửa vì hệ thống khóa chỉnh sửa trường Employee Advance khi luôn khóa trên một số màn hình. Xem mục Sửa và xóa theo trạng thái.

#### advance.approval.request: Yêu cầu phê duyệt: Hệ thống có tạo bút toán kế toán hay phiếu kho khi gửi yêu cầu không?
Cách hỏi khác: Có tạo bút toán khi gửi yêu cầu không; Có tạo phiếu kho không
Hệ thống không thực hiện tạo bút toán kế toán hoặc phiếu kho tại bước này. Xem mục Liên kết phân hệ khác.

#### advance.approval.request: Yêu cầu phê duyệt: Điều kiện để gửi yêu cầu phê duyệt là gì?
Cách hỏi khác: Cần điều kiện gì để bấm Submit; Tại sao không gửi được yêu cầu
Hệ thống yêu cầu tất cả các khoản tạm ứng phải thuộc về cùng một nhân viên, yêu cầu phải có ít nhất một dòng chi tiết và chưa được liên kết với bất kỳ yêu cầu phê duyệt nào khác. Nếu không thỏa mãn, hệ thống sẽ báo lỗi tương ứng. Xem mục Nút bấm và chức năng.

#### advance.approval.request: Yêu cầu phê duyệt: Sau khi bấm Submit hệ thống xử lý như thế nào?
Cách hỏi khác: Quy trình sau khi bấm Submit; Hệ thống làm gì khi gửi yêu cầu
Hệ thống kiểm tra tính hợp lệ của dữ liệu, tạo mới chứng từ yêu cầu phê duyệt và cập nhật liên kết giữa các khoản tạm ứng với yêu cầu phê duyệt mới tạo. Sau đó, hệ thống chuyển hướng người dùng đến giao diện của chứng từ yêu cầu phê duyệt vừa tạo. Xem mục Nút bấm và chức năng.

#### advance.approval.request: Yêu cầu phê duyệt: Trường Employee Advance có thể chỉnh sửa được không?
Cách hỏi khác: Có sửa được trường Employee Advance không; Khóa chỉnh sửa trường Employee Advance
Trường Employee Advance không thể chỉnh sửa vì bị khóa khi luôn khóa trên một số màn hình. Xem mục Sửa và xóa theo trạng thái.

## Cấu hình trước khi dùng

Mức tin cậy: [?]

Không có.

## Quy trình

Chứng từ không có trường trạng thái. Các bước chính của chức năng bao gồm:

1. Người dùng thực hiện các thao tác cần thiết trên chứng từ.
2. Người dùng nhấn nút Submit để gửi yêu cầu.

## Hướng dẫn thao tác

1. Chọn nút Submit.
2. Nhập thông tin vào trường Title.
3. Hệ thống yêu cầu nhập trường Title để hoàn tất.

Kết quả: Yêu cầu phê duyệt được tạo mới.

## Kịch bản minh họa

Mức tin cậy: [Code]

### Kịch bản gửi yêu cầu phê duyệt tạm ứng

Người dùng thực hiện quy trình gửi yêu cầu phê duyệt cho các khoản tạm ứng của nhân viên với các bước sau:

1. Người dùng tạo yêu cầu tạm ứng và nhập các dòng chi tiết.
2. Người dùng nhấn nút Submit trên yêu cầu tạm ứng.
3. Hệ thống kiểm tra các điều kiện:
   - Tất cả các khoản tạm ứng phải thuộc về cùng một nhân viên.
   - Yêu cầu tạm ứng phải có ít nhất một dòng chi tiết.
   - Yêu cầu tạm ứng chưa được liên kết với bất kỳ yêu cầu phê duyệt nào khác.
4. Hệ thống tạo mới chứng từ trong phân hệ Yêu cầu phê duyệt.
5. Hệ thống cập nhật ID của yêu cầu phê duyệt mới vào trường Yêu cầu phê duyệt trên các dòng của yêu cầu tạm ứng.
6. Hệ thống chuyển hướng người dùng đến giao diện của chứng từ Yêu cầu phê duyệt vừa tạo.

Số liệu minh họa:
- Tiêu đề: Yêu cầu tạm ứng máy tính (lấy từ Tiêu đề)
- Loại phê duyệt: Tạm ứng của nhân viên (lấy từ Loại phê duyệt cho nhân viên)
- Nhân viên: Nguyễn Văn A (lấy từ Nhân viên của khoản tạm ứng đầu tiên)
- Ngày: Ngày hiện tại
- Công ty: Công ty X (lấy từ Công ty hiện tại)
- Đơn vị tiền tệ: VND (lấy từ Đơn vị tiền tệ của công ty)
- Hạn chót: Lấy từ cấu hình của Loại phê duyệt cho nhân viên

Kết quả:
- Sinh chứng từ yêu cầu phê duyệt ở trạng thái chưa xác định [?].
- Bút toán Nợ/Có được ghi nhận theo trường cấu hình.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (2 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Title | Title | Tiêu đề | Tùy chỉnh Xboss |
| Employee Advance | Employee Advance | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Title | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Employee Advance | Người dùng nhập | tự điền lúc tạo mới | - | Khóa khi luôn khóa trên một số màn hình |



## Giá trị tự động điền

Lúc tạo mới:
- Employee Advance: tự điền lúc tạo mới

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Submit | luôn hiện | - | Tùy chỉnh Xboss | có |

#### Submit
- Kích hoạt: nút Submit trên yêu cầu phê duyệt tạm ứng
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: 
  - Tất cả các khoản tạm ứng phải thuộc về cùng một nhân viên. Nếu không hệ thống báo "All employee advances must belong to the same employee: [Tên nhân viên]"
  - Yêu cầu phê duyệt tạm ứng phải có dòng dữ liệu. Nếu không hệ thống báo "Cannot submit the Advance Request '[Tên yêu cầu]' when it does not have any advance lines."
  - Yêu cầu phê duyệt tạm ứng chưa được liên kết với yêu cầu phê duyệt nào khác. Nếu không hệ thống báo "Cannot submit the Advance Request '[Tên yêu cầu]' that has been linked to an approval request."
- Các bước xử lý:
  1. Hệ thống kiểm tra tính hợp lệ của dữ liệu yêu cầu.
  2. Hệ thống tạo mới chứng từ yêu cầu phê duyệt.
  3. Hệ thống cập nhật liên kết giữa các khoản tạm ứng với yêu cầu phê duyệt mới tạo.
  4. Hệ thống chuyển hướng người dùng đến giao diện của chứng từ yêu cầu phê duyệt vừa tạo.
- Dữ liệu tự lấy: 
  - Tiêu đề lấy từ Tiêu đề
  - Loại phê duyệt lấy từ Loại phê duyệt cho nhân viên (loại là tạm ứng của nhân viên)
  - Nhân viên lấy từ Nhân viên của khoản tạm ứng đầu tiên
  - Ngày lấy từ ngày hiện tại
  - Công ty lấy từ Công ty hiện tại
  - Đơn vị tiền tệ lấy từ Đơn vị tiền tệ của công ty
  - Hạn chót lấy từ cấu hình của Loại phê duyệt cho nhân viên
- Kết quả: sinh chứng từ yêu cầu phê duyệt ở trạng thái chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

Không có công thức tính riêng.

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Bấm nút Submit | "All employee advances must belong to the same employee: %s" | [?] |
| Bấm nút Submit | "Cannot submit the Advance Request '%s' when it does not have any advance lines." | [?] |
| Bấm nút Submit | "Cannot submit the Advance Request '%s' that has been linked to an approval request." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Employee Advance | Khóa khi luôn khóa trên một số màn hình | Không thể chỉnh sửa |
| - | - | - |

Chi tiết điều kiện:
- Thêm mới: Chưa xác định [?].
- Xóa: Chưa xác định [?].
- Xóa chứng từ: Chưa xác định [?].

> **Lưu ý:** Hệ thống khóa chỉnh sửa trường Employee Advance khi luôn khóa trên một số màn hình.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Mức tin cậy: [Code]

### Liên kết phân hệ khác

Khi người dùng nhấn nút Phê duyệt trên yêu cầu tạm ứng, hệ thống thực hiện các bước sau:

1. Kiểm tra điều kiện phê duyệt:
- Tất cả các khoản tạm ứng phải thuộc về cùng một nhân viên.
- Yêu cầu tạm ứng phải có ít nhất một dòng chi tiết.
- Yêu cầu tạm ứng chưa được liên kết với bất kỳ yêu cầu phê duyệt nào khác.

2. Tạo yêu cầu phê duyệt:
Hệ thống tự động tạo một chứng từ trong phân hệ Yêu cầu phê duyệt. Chứng từ này được tạo dựa trên các giá trị chuẩn bị từ yêu cầu tạm ứng hiện tại.

3. Liên kết dữ liệu:
Hệ thống cập nhật ID của yêu cầu phê duyệt mới vào trường Yêu cầu phê duyệt trên các dòng của yêu cầu tạm ứng.

4. Chuyển hướng giao diện:
Hệ thống mở cửa sổ hiển thị chứng từ Yêu cầu phê duyệt vừa được tạo để người dùng tiếp tục xử lý.

> **Lưu ý:** Hệ thống không thực hiện tạo bút toán kế toán hoặc phiếu kho tại bước này.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| (không có dòng quyền riêng cho model này) | - | - | - | - |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn vì hệ thống không có trường công ty và không có quy tắc lọc theo công ty [?]. Quyền truy cập được gộp từ quyền mẫu dữ liệu và quyền nhóm; các quy tắc toàn cục phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện. Các trường, nút và menu được ẩn hoặc hiển thị dựa trên nhóm người dùng. Hệ thống thực hiện các chức năng vượt phân quyền tại các bước xác định mặc định và khi gửi bản ghi. Vai trò cụ thể của từng người dùng chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-080 | Hệ thống sử dụng quyền hệ thống để lấy danh sách các khoản vay hiện tại khi người dùng thực hiện yêu cầu phê duyệt. | Việc sử dụng quyền hệ thống đảm bảo dữ liệu được lấy đầy đủ từ các bản ghi hiện có. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/advance_approval_request.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là xử lý logic nghiệp vụ để đảm bảo tính toàn vẹn của dữ liệu. |
| HT-NS-081 | Hệ thống thực hiện kiểm tra tính hợp lệ của yêu cầu tạm ứng của nhân viên trước khi gửi duyệt. Quy trình kiểm tra bao gồm việc đảm bảo tất cả yêu cầu tạm ứng thuộc về cùng một nhân viên, yêu cầu phải có ít nhất một dòng chi tiết và yêu cầu chưa được liên kết với yêu cầu phê duyệt nào khác. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/advance_approval_request.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là xử lý logic nghiệp vụ cần thiết. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/advance_approval_request.md](../../_tech/nhan_su_luong/advance_approval_request.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
