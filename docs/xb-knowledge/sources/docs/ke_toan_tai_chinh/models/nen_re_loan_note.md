---
title: re.loan.note
linh_vuc: Kế toán & Tài chính
loai: chung_tu
model: re.loan.note
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# re.loan.note

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): không có
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): không có
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### re.loan.note: Ghi chú cho vay: Tại sao không lưu được chứng từ khi nhập số tiền âm?
Cách hỏi khác: Lỗi báo số tiền âm; Tại sao không lưu được khi Amount âm?
Hệ thống báo lỗi vì Số tiền của chứng từ không được là số âm. Xem mục Quy tắc chặn.

#### re.loan.note: Ghi chú cho vay: Hệ thống tự động điền thông tin gì khi tạo mới chứng từ?
Cách hỏi khác: Các trường tự động điền khi tạo mới; Tên chứng từ tự lấy từ đâu?
Hệ thống tự động xác định công ty dựa trên trường Công ty, nếu không có thì lấy từ Cơ sở cho vay, nếu vẫn không có thì lấy công ty hiện tại của người dùng. Hệ thống lấy số thứ tự từ chuỗi số của loại Chứng từ cho vay dựa trên công ty và ngày chứng từ để gán vào trường Tên chứng từ. Xem mục Nút bấm và chức năng.

#### re.loan.note: Ghi chú cho vay: Nút Xem giải ngân trên Ghi chú cho vay có chức năng gì?
Cách hỏi khác: Nút Xem giải ngân làm gì; Cách xem danh sách giải ngân?
Hệ thống mở cửa sổ hiển thị danh sách và biểu mẫu Giải ngân của Ghi chú cho vay. Nếu số lượng giải ngân bằng 1, hệ thống hiển thị trực tiếp biểu mẫu giải ngân mới nhất. Xem mục Nút bấm và chức năng.

#### re.loan.note: Ghi chú cho vay: Hệ thống kiểm tra điều kiện gì khi lưu chứng từ?
Cách hỏi khác: Các ràng buộc khi lưu chứng từ; Kiểm tra điều kiện gì khi lưu?
Hệ thống kiểm tra Số tham chiếu ngân hàng không được trùng lặp với ngân hàng đã đăng ký, Số tiền của chứng từ không được là số âm và kiểm tra thời hạn trong hợp đồng. Xem mục Sửa và xóa theo trạng thái.

#### re.loan.note: Ghi chú cho vay: Các trường nào bị khóa khi lưu chứng từ?
Cách hỏi khác: Trường nào không cho sửa?
Trường Số tham chiếu ngân hàng và Tài khoản vay bị khóa khi theo điều kiện trên màn hình. Trường Name không được sửa tay. Xem mục Sửa và xóa theo trạng thái.

#### re.loan.note: Chứng từ cho vay: Hệ thống tự động lấy công ty nào khi tạo mới chứng từ?
Cách hỏi khác: Công ty nào được lấy tự động khi tạo mới?; Hệ thống lấy công ty từ đâu?
Hệ thống xác định công ty dựa trên trường Công ty, nếu không có thì lấy từ Cơ sở cho vay, nếu vẫn không có thì lấy công ty hiện tại của người dùng.
Xem mục Tạo mới.

#### re.loan.note: Chứng từ cho vay: Ai có quyền xem báo cáo Đề nghị giải ngân (BIDV)?
Cách hỏi khác: Ai được xem báo cáo này?; Quyền xem báo cáo Đề nghị giải ngân là gì?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Báo cáo Đề nghị giải ngân (BIDV).

#### re.loan.note: Chứng từ cho vay: Hệ thống kiểm tra điều kiện gì khi lưu chứng từ?
Cách hỏi khác: Các điều kiện khi lưu là gì?; Kiểm tra gì khi lưu chứng từ?
Hệ thống kiểm tra Số tham chiếu ngân hàng không được trùng lặp với ngân hàng đã đăng ký và Số tiền của chứng từ không được là số âm. Hệ thống cũng kiểm tra thời hạn trong hợp đồng.
Xem mục Sửa và xóa theo trạng thái.

#### re.loan.note: Chứng từ cho vay: Các trường nào bị khóa khi lưu chứng từ?
Cách hỏi khác: Trường nào không cho sửa?; Trường nào bị khóa?
Trường Số tham chiếu ngân hàng và Tài khoản vay sẽ bị khóa khi theo điều kiện trên màn hình. Trường Name không được sửa tay.
Xem mục Sửa và xóa theo trạng thái.

#### re.loan.note: Chứng từ cho vay: Hệ thống báo lỗi gì khi lưu Số tham chiếu ngân hàng bị trùng?
Cách hỏi khác: Lỗi gì khi trùng số tham chiếu?; Thông báo lỗi khi trùng số tham chiếu là gì?
Hệ thống báo lỗi "The Bank Reference Number "%(ref)s" already exists for bank "%(bank)s"!" khi lưu thay đổi Số tham chiếu ngân hàng, Partner id, State.
Xem mục Quy tắc chặn.

#### re.loan.note: Chứng từ cho vay: Hệ thống báo lỗi gì khi nhập số tiền âm?
Cách hỏi khác: Lỗi gì khi nhập số tiền âm?; Thông báo khi số tiền âm là gì?
Hệ thống báo lỗi "The note amount cannot be negative." khi lưu thay đổi Amount, State.
Xem mục Quy tắc chặn.

## Cấu hình trước khi dùng

Mở chứng từ tại: không có.
Danh mục cần khai báo trước:
- Tài khoản vay

Tham số cần bật: không có.
Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ này không có trường trạng thái.

### Xem danh sách giải ngân
Người dùng có thể xem danh sách giải ngân từ giao diện chứng từ.

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| - | - | Xem danh sách giải ngân | - | Giải ngân là 0 |

> **Lưu ý:** Điều kiện Giải ngân là 0 chưa xác định [?].

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Xem danh sách giải ngân
1. Nhấn nút Giải ngân là 0.
2. Hệ thống hiển thị danh sách các khoản giải ngân có trạng thái tương ứng.

## Kịch bản minh họa

Người dùng thực hiện các bước sau để tạo mới và xem danh sách giải ngân cho một khoản vay:

1. Người dùng tạo mới chứng từ. Hệ thống tự động xác định công ty dựa trên trường Công ty, nếu không có thì lấy từ Cơ sở cho vay, nếu vẫn không có thì lấy công ty hiện tại của người dùng.
2. Hệ thống lấy số thứ tự từ chuỗi số của loại Chứng từ cho vay dựa trên công ty và ngày chứng từ.
3. Hệ thống gán số thứ tự vào trường Tên chứng từ.
4. Người dùng nhấn nút Xem danh sách giải ngân với giá trị Giải ngân là 0.
5. Hệ thống mở cửa sổ hiển thị danh sách và biểu mẫu Giải ngân của Ghi chú cho vay.
6. Vì số lượng giải ngân bằng 1, hệ thống hiển thị trực tiếp biểu mẫu giải ngân mới nhất.

Số liệu minh họa:
- Công ty: Công ty A
- Tên chứng từ: [Số thứ tự từ chuỗi số của loại Chứng từ cho vay]
- Giải ngân: 0

Kết quả:
- Tên chứng từ được cập nhật giá trị.
- Chứng từ cho vay được sinh ra ở trạng thái chưa xác định [?].
- Hệ thống hiển thị biểu mẫu giải ngân.

Bút toán:
- Chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (5 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Name | Name | Tên của chứng từ. | Tùy chỉnh Xboss |
| Số tham chiếu ngân hàng | Reference Number | Số tham chiếu ngân hàng cấp cho chứng từ. | Tùy chỉnh Xboss |
| Tài khoản vay | Loan account | Tài khoản thanh toán gốc cho chứng từ này. | Tùy chỉnh Xboss |
| Giải ngân | Disbursements | Số lượng giải ngân. | Tùy chỉnh Xboss |
| Collection lines | Collection lines | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Name | Hệ thống điền | mặc định /; gán thêm khi lưu mới | - | Không sửa tay |
| Số tham chiếu ngân hàng | Người dùng nhập | - | - | Khóa khi theo điều kiện trên màn hình |
| Tài khoản vay | Người dùng nhập | - | - | Khóa khi theo điều kiện trên màn hình |
| Giải ngân | Tự tính | tự tính từ Disbursement ids | - | Luôn sửa được |
| Collection lines | Người dùng nhập | - | - | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Name: mặc định /; gán thêm khi lưu mới

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Name (gán thêm khi lưu mới)

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| action_view_disbursements | ẩn khi Giải ngân là 0 | - | Tùy chỉnh Xboss | có |

- Kích hoạt: nút Xem giải ngân trên Ghi chú cho vay
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Giải ngân là 0
- Các bước xử lý:
  1. Hệ thống mở cửa sổ hiển thị danh sách và biểu mẫu Giải ngân của Ghi chú cho vay
  2. Nếu số lượng giải ngân bằng 1, hệ thống hiển thị trực tiếp biểu mẫu giải ngân mới nhất
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Tạo mới
- Kích hoạt: tự động khi tạo mới
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống xác định công ty dựa trên trường Công ty, nếu không có thì lấy từ Cơ sở cho vay, nếu vẫn không có thì lấy công ty hiện tại của người dùng.
  2. Hệ thống lấy số thứ tự từ chuỗi số của loại Chứng từ cho vay dựa trên công ty và ngày chứng từ.
  3. Hệ thống gán số thứ tự vào trường Tên chứng từ.
- Dữ liệu tự lấy: Tên chứng từ lấy từ chuỗi số của loại Chứng từ cho vay
- Kết quả: Tên chứng từ đổi giá trị; sinh Chứng từ cho vay ở trạng thái chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Số tham chiếu ngân hàng, Partner id, State | "The Bank Reference Number "%(ref)s" already exists for bank "%(bank)s"!" | [?] |
| Lưu thay đổi Amount, State | "The note amount cannot be negative." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "The Promissory Note number must be unique per company!" | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái |
| :--- | :--- |
| Name | Không sửa tay |
| Số tham chiếu ngân hàng | Khóa khi theo điều kiện trên màn hình |
| Tài khoản vay | Khóa khi theo điều kiện trên màn hình |

Thêm và xóa chứng từ

*   Thêm: Chưa xác định [?]
*   Xóa: Chưa xác định [?]

Kiểm tra điều kiện khi lưu

Hệ thống kiểm tra các điều kiện sau khi lưu chứng từ:
*   Số tham chiếu ngân hàng không được trùng lặp với ngân hàng đã đăng ký.
*   Số tiền của chứng từ không được là số âm.
*   Kiểm tra thời hạn trong hợp đồng (chưa xác định [?] nội dung thông báo cụ thể).

> **Lưu ý:** Hệ thống kiểm tra tính duy nhất của Số tham chiếu ngân hàng để tránh trùng lặp dữ liệu.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Mục Tự động chạy và thông báo không có.

## Liên kết phân hệ khác

Không có phát sinh sang phân hệ khác trong dữ kiện.

## Báo cáo liên quan

Mức tin cậy: [UI]

### Báo cáo Đề nghị giải ngân (BIDV)

Người dùng mở báo cáo từ danh sách Ghi chú khoản vay.

Quyền xem báo cáo chưa xác định [?].

Tham số lọc chưa xác định [?].

Nguồn dữ liệu là các bản ghi trong danh sách Ghi chú khoản vay.

Điều kiện chọn dòng chưa xác định [?].

Định dạng báo cáo là tệp Excel.

Khổ giấy chưa xác định [?].

Báo cáo in nhiều bản ghi ra một tài liệu.

Ngôn ngữ in chưa xác định [?].

Hệ thống không lưu bản in thành tệp đính kèm.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Team Approver | có | - | - | - |
| Billing | có | - | - | - |
| Show Accounting Features - Readonly | có | - | - | - |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ có quyền truy cập khi thỏa mãn đồng thời các quy tắc toàn cục và ít nhất một quy tắc nhóm.

Đối với dữ liệu đa công ty, hệ thống không có trường công ty trên mẫu dữ liệu và không có quy tắc lọc theo công ty [?]. Các nhóm người dùng như Nhóm phê duyệt nhóm chi phí, Nhóm kế toán, và Nhóm chỉ đọc đều kế thừa từ nhóm người dùng cơ bản.

Các nhóm này được cấp quyền xem mẫu dữ liệu Ghi chú cho vay. Hệ thống cho phép thực hiện chức năng Lấy số thứ tự ghi chú vượt phân quyền. Các chức năng khác của vai trò này chưa xác định [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Collection lines | Danh sách dòng con của chứng từ | - |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-073 | Hệ thống sử dụng quyền hệ thống để tìm kiếm hoặc khởi tạo chuỗi số tự động cho ghi chú khoản vay theo từng công ty. | Việc sử dụng quyền hệ thống ở đây là cần thiết để truy cập dữ liệu cấu hình hệ thống và đảm bảo việc tạo mới chuỗi số tự động khi chưa có cấu hình cho từng công ty. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/re_loan_note.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |
| HT-KT-074 | Trường Dòng thu thập đã được định nghĩa nhưng chưa xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến tính năng nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/re_loan_note.md#trường) | Giữ nguyên vì trường này phục vụ cho việc tính toán tự động. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/re_loan_note.md](../../_tech/ke_toan_tai_chinh/re_loan_note.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
