---
title: Bù trừ công nợ
linh_vuc: Kế toán – Bù trừ công nợ
loai: chung_tu
model: account.business.offset
do_tin_cay: Code+View
cap_nhat: 2026-11-24
---
# Bù trừ công nợ

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-24 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ bù trừ công nợ giúp thực hiện các thao tác liên quan đến bù trừ công nợ.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Nháp -> Trình -> Đã ghi sổ / Hủy
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Submit, Post, Reset to Draft, Cancel, Xem bút toán, Xem các bút tác bên nợ, Xem các bút toán bù trừ
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): Bút toán hoặc hóa đơn, Dòng bù trừ công nợ

## Hỏi đáp nhanh

#### Bù trừ công nợ: Bấm nút Submit thì hệ thống làm gì?
Cách hỏi khác: Nút Submit có tác dụng gì?
Hệ thống kiểm tra các điều kiện về đối tác, tài khoản và các dòng bù trừ, sau đó chuyển trạng thái chứng từ sang Trình. Xem mục Submit.

#### Bù trừ công nợ: Tại sao không thể bấm nút Submit khi thiếu thông tin đối tác?
Cách hỏi khác: Tại sao hệ thống báo Partner is required to submit the business offset?
Hệ thống yêu cầu đối tác bắt buộc phải có để thực hiện trình chứng từ. Xem mục Submit.

#### Bù trừ công nợ: Tại sao không thể bấm nút Submit khi chọn cùng một tài khoản cho cùng một đối tác?
Cách hỏi khác: Tại sao không cho phép xóa cùng một tài khoản cho cùng một đối tác?
Hệ thống không cho phép xóa cùng một tài khoản cho cùng một đối tác nếu không đáp ứng điều kiện đối tác thanh toán nhiều người hoặc đối tác chính trùng với đối tác chính. Xem mục Submit.

#### Bù trừ công nợ: Làm thế nào để đưa chứng từ về trạng thái Nháp?
Cách hỏi khác: Cách điều chỉnh lại thông tin trên chứng từ đã trình?
Nhấn nút Reset to Draft để đưa chứng từ về trạng thái Nháp. Điều kiện là trạng thái hiện tại không thuộc (Trình, Hủy). Xem mục Đảo hoặc điều chỉnh.

#### Bù trừ công nợ: Tại sao không thể bấm nút Reset to Draft khi chứng từ đã có bút toán Đã ghi sổ?
Cách hỏi khác: Tại sao hệ thống báo Cannot cancel with posted moves?
Hệ thống kiểm tra các bút toán có trạng thái Đã ghi sổ và ngăn chặn việc đưa về trạng thái Nháp để đảm bảo tính toàn vẹn dữ liệu. Xem mục Reset to Draft.

#### Bù trừ công nợ: Làm thế nào để hủy một chứng từ đang ở trạng thái Nháp?
Cách hỏi khác: Cách hủy bỏ chứng từ bù trừ công nợ?
Nhấn nút Cancel để chuyển chứng từ sang trạng thái Hủy. Điều kiện là chứng từ đang ở trạng thái Nháp hoặc Hủy. Xem mục Hủy.

#### Bù trừ công nợ: Tại sao không thể xóa chứng từ khi trạng thái là Đã ghi sổ?
Cách hỏi khác: Làm sao để xóa chứng từ đã ghi sổ?
Hệ thống không cho phép xóa trực tiếp khi trạng thái là Đã ghi sổ. Người dùng phải thực hiện Hủy chứng từ trước khi xóa. Xem mục Sửa và xóa theo trạng thái.

#### Bù trừ công nợ: Các trường nào không được sửa khi ở trạng thái Trình?
Cách hỏi khác: Khóa trường khi Trình; Chỉnh sửa trạng thái Trình
Các trường bị khóa bao gồm: Loại, Đối tượng, Số tiền cấn trừ, Tiền tệ, Đã phân bổ bên nợ, Đã phân bổ bên có, Nhãn đối chiếu bên nợ, Nhãn thông tin đối soát bên có và Số tiền cần đối chiếu.
Xem mục Sửa và xóa theo trạng thái.

#### Bù trừ công nợ: Làm thế nào để đưa chứng từ về trạng thái Nháp?
Cách hỏi khác: Đảo trạng thái chứng từ; Reset về Nháp
Nhấn nút Reset to Draft khi trạng thái hiện tại không thuộc (Trình, Hủy). Hệ thống sẽ kiểm tra các bút toán có trạng thái Đã ghi sổ, nếu có sẽ báo lỗi "Cannot cancel with posted moves. Cancel the posted moves first.", sau đó hệ thống kiểm tra các bút toán có trạng thái Nháp để thực hiện hủy và cập nhật trạng thái chứng từ về Nháp.
Xem mục Nút bấm và chức năng.

#### Bù trừ công nợ: Ai có quyền thực hiện các thao tác trên hệ thống?
Cách hỏi khác: Phân quyền bấm nút; Ai được thực hiện
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### Bù trừ công nợ: Hệ thống tự động lấy dữ liệu từ đâu cho trường Số tiền cần đối chiếu?
Cách hỏi khác: Tự động lấy Số tiền cần đối chiếu; Nguồn dữ liệu Số tiền cần đối chiếu
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### Bù trừ công nợ: Khi bấm nút Post, hệ thống kiểm tra những gì?
Cách hỏi khác: Điều kiện nút Post; Kiểm tra khi ghi sổ
Hệ thống kiểm tra đối tác bắt buộc, đối tác thanh toán (nếu loại bù trừ không phải là trả trước nhà cung cấp), đối tác thanh toán phải khác đối tác chính (nếu không phải là cùng đối tác), tài khoản nợ và có phải cho phép đối chiếu, không được xóa cùng một tài khoản cho cùng một đối tác, và tổng phân bổ nợ/có phải bằng số tiền bù trừ tùy theo loại bù trừ.
Xem mục Nút bấm và chức năng.

#### Bù trừ công nợ: Báo cáo này lấy dữ liệu từ đâu?
Cách hỏi khác: Nguồn dữ liệu báo cáo; Dữ liệu báo cáo lấy từ đâu
Dữ liệu từ chứng từ Bù trừ công nợ.
Xem mục Báo cáo liên quan.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập menu Jobs ‣ Business Offset ‣ Business Offset để thực hiện các thao tác liên quan đến bù trừ công nợ.

Các danh mục cần khai báo trước bao gồm:
* Loại
* Nhật ký
* Đối tượng
* Đối tượng bên có
* Tài khoản bên nợ
* Tà khoản bên có
* Tiền tệ
* Công ty
* Nhân viên

Hệ thống tự động cấp số chứng từ theo quy tắc: BTRG/năm/số thứ tự (ví dụ: BTRG/2024/0001). Số thứ tự có 4 chữ số. Hệ thống sử dụng dải số dựa trên ngày chứng từ.

## Quy trình

Nháp -> Trình -> Đã ghi sổ / Hủy

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Nháp | Trình | Submit | - | - |
| Trình | Đã ghi sổ | Post | - | - |
| Nháp | Hủy | Cancel | - | - |
| Trình | Hủy | Cancel | - | - |
| Nháp | Nháp | Reset to Draft | - | Trạng thái không thuộc (Trình, Hủy) |
| Đã ghi sổ | Nháp | Reset to Draft | - | Trạng thái không thuộc (Trình, Hủy) |

> **Lưu ý:** Nút Reset to Draft chỉ khả dụng khi trạng thái hiện tại không thuộc (Trình, Hủy).

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới
1. Truy cập menu Business Offset.
2. Chọn tạo mới chứng từ.
3. Nhập các thông tin bắt buộc:
    - Số chứng từ
    - Loại
    - Nhật ký
    - Đối tượng
    - Tài khoản bên nợ
    - Tài khoản bên có
    - Số tiền cấn trừ
    - Tiền tệ
    - Ngày
    - Công ty
4. Nhấn nút Submit để chuyển trạng thái chứng từ.
Kết quả: Hệ thống tạo mới chứng từ bù trừ công nợ với các thông tin đã nhập.

### Xác nhận
1. Chọn chứng từ cần xác nhận.
2. Nhấn nút Post để hoàn tất quy trình.
Kết quả: Chứng từ được chuyển sang trạng thái đã ghi sổ.

### Hủy
1. Chọn chứng từ đang ở trạng thái Nháp hoặc Hủy.
2. Nhấn nút Cancel.
Kết quả: Chứng từ được chuyển sang trạng thái Hủy.

### Đảo hoặc điều chỉnh
1. Chọn chứng từ cần điều chỉnh.
2. Nhấn nút Reset to Draft để đưa chứng từ về trạng thái Nháp.
3. Cập nhật lại các thông tin cần thiết.
4. Nhấn nút Submit để tiếp tục quy trình.
Kết quả: Chứng từ được cập nhật thông tin mới và chuyển trạng thái.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản bù trừ công nợ cơ bản

Kịch bản này mô tả quy trình từ lúc lập bản ghi đến khi hoàn tất ghi sổ.

1. Người dùng tạo bản ghi Bù trừ công nợ mới với trạng thái Nháp.
2. Người dùng nhấn nút Submit để chuyển trạng thái sang Trình.
3. Người dùng nhấn nút Post để chuyển trạng thái sang Đã ghi sổ.

Các bước xử lý và dữ liệu hệ thống:
- Hệ thống tạo Bút toán hoặc hóa đơn thông qua hàm logic tạo bút toán hoặc hóa đơn.
- Hệ thống tạo Dòng bù trừ công nợ thông qua hàm logic gán dòng bù trừ công nợ còn lại.
- Khi nhấn nút Xem bút toán trên Bù trừ công nợ, hệ thống hiển thị danh sách các bút toán liên quan đến chứng từ.
- Khi nhấn nút Xem các bút toán bên nợ trên Bù trừ công nợ, hệ thống mở cửa sổ hiển thị danh sách các bút toán liên quan đến các dòng bên nợ của chứng từ hiện tại.
- Khi nhấn nút Xem các bút toán bù trừ trên Bù trừ công nợ, hệ thống lấy danh sách bút toán từ các dòng bù trừ công nợ và mở cửa sổ hiển thị.

Kết quả và bút toán:
- Hệ thống không sinh ra chứng từ mới từ các nút xem.
- Bút toán Nợ/Có được ghi nhận theo trường cấu hình.
- Chưa xác định [?] thời điểm phát sinh, loại chứng từ cụ thể, trạng thái của chứng từ và các bút toán Nợ/Có cho các phân hệ kế toán, kho, dự án, lương.

Số liệu minh họa:
- Số liệu minh họa cho các trường dữ liệu chưa được xác định trong kịch bản này.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (35 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Số chứng từ | Number | - | Tùy chỉnh Xboss |
| Độ ưu tiên | Priority | - | Tùy chỉnh Xboss |
| Loại | Type | - | Tùy chỉnh Xboss |
| Loại bù trừ công nợ | Offset Accounting Type | - | Tùy chỉnh Xboss |
| Trạng thái | Status | - | Tùy chỉnh Xboss |
| Nhật ký | Journal | - | Tùy chỉnh Xboss |
| Đối tượng | Partner | Reduce accounts payable. | Tùy chỉnh Xboss |
| Đối tượng bên có | Credit Partner | Increase the payment obligation. | Tùy chỉnh Xboss |
| Tài khoản bên nợ | Debit Account | - | Tùy chỉnh Xboss |
| Tài khoản bên có | Credit Account | - | Tùy chỉnh Xboss |
| Số tiền cấn trừ | Offset Amount | - | Tùy chỉnh Xboss |
| Tiền tệ | Currency | - | Tùy chỉnh Xboss |
| Ngày | Date | - | Tùy chỉnh Xboss |
| Diễn giải | Description | - | Tùy chỉnh Xboss |
| Công ty | Company | - | Tùy chỉnh Xboss |
| Bút toán | Journal Entries | - | Tùy chỉnh Xboss |
| SL bút toán | Move Count | - | Tùy chỉnh Xboss |
| SL bút toán bên nợ | Debit Entry Count | - | Tùy chỉnh Xboss |
| SL bút toán bên có | Credit Entry Count | - | Tùy chỉnh Xboss |
| Đã trình | Is Submitted | - | Tùy chỉnh Xboss |
| Đối chiếu bên nợ | Debit Reconciliation | - | Tùy chỉnh Xboss |
| Nhân viên | Employee | - | Tùy chỉnh Xboss |
| Thông tin đối soát bên có | Credit Reconciliation | - | Tùy chỉnh Xboss |
| Đã phân bổ bên nợ | Debit Allocated | - | Tùy chỉnh Xboss |
| Đã phân bổ bên có | Credit Allocated | - | Tùy chỉnh Xboss |
| Chưa thanh toán bên nợ | Debit Outstanding Widget | - | Tùy chỉnh Xboss |
| Chưa thanh toán bên có | Credit Outstanding Widget | - | Tùy chỉnh Xboss |
| Thanh toán bên nợ | Debit Payments Widget | - | Tùy chỉnh Xboss |
| Thanh toán bên có | Credit Payments Widget | - | Tùy chỉnh Xboss |
| Cần đối chiếu bên nợ | Has Debit Outstanding | - | Tùy chỉnh Xboss |
| Cần đối chiếu bên có | Has Credit Outstanding | - | Tùy chỉnh Xboss |
| Nhãn đối chiếu bên nợ | Debit Reconcile Label | - | Tùy chỉnh Xboss |
| Nhãn thông tin đối soát bên có | Credit Reconcile Label | - | Tùy chỉnh Xboss |
| Số tiền cần đối chiếu | Amount To Reconcile | - | Tùy chỉnh Xboss |
| Số tiền cần đối chiếu | Amount To Reconcile | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Số chứng từ | Hệ thống điền | mặc định /; gán thêm khi lưu mới | Luôn bắt buộc | Không sửa tay |
| Độ ưu tiên | Người dùng nhập | mặc định Thấp | - | Luôn sửa được |
| Loại | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Khóa khi Trạng thái khác Nháp hoặc Đã trình hoặc Đối chiếu bên nợ hoặc Thông tin đối soát bên có |
| Loại bù trừ công nợ | Tự lấy | lấy từ Loại | - | Không sửa tay (tự tính hoặc tự lấy) |
| Trạng thái | Người dùng nhập | mặc định Nháp | - | Luôn sửa được |
| Nhật ký | Tự tính | tự tính từ Loại (có lưu) | Luôn bắt buộc | Luôn sửa được |
| Đối tượng | Tự tính | tự tính từ Loại, Nhân viên (có lưu) | Luôn bắt buộc | Khóa khi Trạng thái khác Nháp hoặc Đối chiếu bên nợ |
| Đối tượng bên có | Tự tính | tự tính từ Loại, Đối tượng (có lưu) | - | Khóa khi Trạng thái khác Nháp hoặc Thông tin đối soát bên có hoặc Loại bù trừ công nợ là same_partner |
| Tài khoản bên nợ | Tự tính | tự tính từ Loại (có lưu) | Luôn bắt buộc | Luôn sửa được |
| Tài khoản bên có | Tự tính | tự tính từ Loại (có lưu) | Luôn bắt buộc | Luôn sửa được |
| Số tiền cấn trừ | Người dùng nhập | - | Luôn bắt buộc | Khóa khi Trạng thái khác Nháp hoặc Đối chiếu bên nợ hoặc Thông tin đối soát bên có |
| Tiền tệ | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Khóa khi luôn khóa trên một số màn hình |
| Ngày | Người dùng nhập | mặc định fields.Date.context_today | Luôn bắt buộc | Khóa khi Trạng thái khác Nháp |
| Diễn giải | Người dùng nhập | - | Luôn bắt buộc trên màn hình | Khóa khi Trạng thái khác Nháp |
| Công ty | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Khóa khi Trạng thái khác Nháp |
| Bút toán | Người dùng nhập | - | - | Luôn sửa được |
| SL bút toán | Tự tính | tự tính từ Bút toán | - | Luôn sửa được |
| SL bút toán bên nợ | Tự tính | tự tính từ Bút toán | - | Luôn sửa được |
| SL bút toán bên có | Tự tính | tự tính từ Bút toán | - | Luôn sửa được |
| Đã trình | Người dùng nhập | - | - | Luôn sửa được |
| Đối chiếu bên nợ | Người dùng nhập | - | - | Luôn sửa được |
| Nhân viên | Người dùng nhập | - | Khi Loại bù trừ công nợ là advance_vendor | Khóa khi Trạng thái khác Nháp |
| Thông tin đối soát bên có | Người dùng nhập | - | - | Luôn sửa được |
| Đã phân bổ bên nợ | Tự tính | tự tính | - | Khóa khi luôn khóa trên một số màn hình |
| Đã phân bổ bên có | Tự tính | tự tính | - | Khóa khi luôn khóa trên một số màn hình |
| Chưa thanh toán bên nợ | Tự tính | tự tính từ Trạng thái, Đối tượng, Tài khoản bên nợ, Số tiền cấn trừ | - | Luôn sửa được |
| Chưa thanh toán bên có | Tự tính | tự tính từ Trạng thái, Loại bù trừ công nợ, Đối tượng bên có, Đối tượng | - | Luôn sửa được |
| Thanh toán bên nợ | Tự tính | tự tính | - | Luôn sửa được |
| Thanh toán bên có | Tự tính | tự tính | - | Luôn sửa được |
| Cần đối chiếu bên nợ | Tự tính | tự tính từ Trạng thái, Đối tượng, Tài khoản bên nợ, Số tiền cấn trừ | - | Luôn sửa được |
| Cần đối chiếu bên có | Tự tính | tự tính từ Trạng thái, Loại bù trừ công nợ, Đối tượng bên có, Đối tượng | - | Luôn sửa được |
| Nhãn đối chiếu bên nợ | Tự tính | tự tính từ Đối tượng, Tài khoản bên nợ, Đối tượng bên có, Tài khoản bên có | - | Khóa khi luôn khóa trên một số màn hình |
| Nhãn thông tin đối soát bên có | Tự tính | tự tính từ Đối tượng, Tài khoản bên nợ, Đối tượng bên có, Tài khoản bên có | - | Khóa khi luôn khóa trên một số màn hình |
| Số tiền cần đối chiếu | Tự lấy | lấy từ Số tiền cấn trừ | - | Không sửa tay (tự tính hoặc tự lấy) |
| Số tiền cần đối chiếu | Tự lấy | lấy từ Số tiền cấn trừ | - | Không sửa tay (tự tính hoặc tự lấy) |

### Trường lựa chọn

Giá trị của Độ ưu tiên:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Thấp | Mức độ ưu tiên thấp. |
| Trung bình | Mức độ ưu tiên trung bình. |
| Cao | Mức độ ưu tiên cao. |
| Khẩn cấp | Mức độ ưu tiên khẩn cấp. |

Giá trị của Trạng thái:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Nháp | - |
| Trình | - |
| Đã ghi sổ | - |
| Hủy | - |

## Giá trị tự động điền

Lúc tạo mới:
- Số chứng từ: mặc định /; gán thêm khi lưu mới
- Độ ưu tiên: mặc định Thấp
- Loại: mặc định tính lúc tạo mới [Code]
- Trạng thái: mặc định Nháp
- Tiền tệ: mặc định tính lúc tạo mới [Code]
- Ngày: mặc định fields.Date.context_today
- Công ty: mặc định tính lúc tạo mới [Code]

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Số chứng từ (gán thêm khi lưu mới), Nhật ký, Đối tượng, Đối tượng bên có, Tài khoản bên nợ, Tài khoản bên có

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Submit | ẩn khi Trạng thái khác Nháp | - | Tùy chỉnh Xboss | có |
| Post | ẩn khi Trạng thái khác Trình | - | Tùy chỉnh Xboss | có |
| Reset to Draft | ẩn khi Trạng thái không thuộc (Trình, Hủy) | - | Tùy chỉnh Xboss | có |
| Cancel | ẩn khi Trạng thái thuộc (Nháp, Hủy) | - | Tùy chỉnh Xboss | có |
| action_view_move | ẩn khi không SL bút toán | - | Tùy chỉnh Xboss | có |
| action_view_debit_entries | ẩn khi không SL bút toán bên nợ | - | Tùy chỉnh Xboss | có |
| action_view_credit_entries | ẩn khi không SL bút toán bên có | - | Tùy chỉnh Xboss | có |

- Kích hoạt: nút Xem bút toán trên Bù trừ công nợ
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: không có SL bút toán
- Các bước xử lý:
  1. Hệ thống xác định danh sách các bút toán liên quan đến chứng từ.
  2. Hệ thống lấy hành động hiển thị cửa sổ từ định nghĩa hệ thống cho dòng nhật ký sổ cái.
  3. Hệ thống thiết lập bộ lọc để hiển thị các bút toán có ID nằm trong danh sách đã xác định.
  4. Hệ thống thiết lập ngữ cảnh cho phép xem nhưng không cho phép tạo mới hoặc xóa.
  5. Nếu danh sách chỉ có một bút toán, hệ thống hiển thị ở chế độ biểu mẫu và xác định ID của bút toán đó.
- Dữ liệu tự lấy: không có
- Kết quả: hiển thị danh sách bút toán; không có chứng từ mới được sinh ra; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Xem các bút toán bên nợ trên Bù trừ công nợ
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: không có số lượng bút toán bên nợ.
- Các bước xử lý:
  1. Hệ thống xác định các bút toán liên quan đến các dòng bên nợ của chứng từ hiện tại.
  2. Hệ thống mở cửa sổ hiển thị danh sách các bút toán này.
  3. Nếu chỉ có duy nhất một bút toán, hệ thống hiển thị trực tiếp giao diện biểu mẫu của bút toán đó.
- Dữ liệu tự lấy: không có
- Kết quả: mở giao diện xem bút toán; không sinh chứng từ mới; không thay đổi giá trị trường nào
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Xem các bút toán bù trừ trên Bù trừ công nợ
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: không có Số lượng bút toán bên có
- Các bước xử lý:
  1. Hệ thống lấy danh sách bút toán từ các dòng bù trừ công nợ
  2. Hệ thống mở cửa sổ hiển thị danh sách các bút toán này
  3. Nếu chỉ có một bút toán, hệ thống hiển thị trực tiếp giao diện chi tiết của bút toán đó
- Dữ liệu tự lấy: danh sách bút toán lấy từ các dòng bù trừ công nợ
- Kết quả: mở giao diện danh sách bút toán; chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Submit
- Kích hoạt: nút Submit trên Bù trừ công nợ / khi lưu
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái Nháp. Thiếu thì hệ thống báo "Partner is required to submit the business offset.", "Credit Partner is required to submit the business offset.", "Partner and Credit Partner must be different partners.", "Debit and accounts must allow reconciliation.", "Cannot clear the same account for the same partner.", "Total debit allocation (%) must equal the offset amount (%)", "Total credit allocation (%) must equal the offset amount (%)"
- Các bước xử lý:
  1. Kiểm tra đối tác và tài khoản:
     - Đối tác bắt buộc phải có.
     - Đối tác tín dụng bắt buộc phải có nếu loại bù trừ không phải là trả trước nhà cung cấp.
     - Đối tác và Đối tác tín dụng phải khác nhau nếu loại bù trừ không phải là cùng đối tác.
     - Tài khoản nợ và tài khoản có phải cho phép đối chiếu.
     - Không được xóa cùng một tài khoản cho cùng một đối tác.
     - Nếu loại bù trừ là cùng đối tác, nhà cung cấp - nhà cung cấp, hoặc nhà cung cấp - khách hàng: Tổng phân bổ nợ phải bằng số tiền bù trừ.
     - Nếu loại bù trừ là cùng đối tác, nhà cung cấp - khách hàng, trả trước nhà cung cấp, hoặc khách hàng - khách hàng: Tổng phân bổ có phải bằng số tiền bù trừ.
  2. Kiểm tra các dòng bù trừ:
     - Chứng từ phải thuộc cùng công ty.
     - Chứng từ đã Hủy không được sử dụng để bù trừ.
     - Chứng từ phải được Đã ghi sổ trước khi trình bù trừ (nếu có cấu hình kiểm tra trạng thái còn lại).
     - Chứng từ không được phép đã đối chiếu.
     - Số tiền phân bổ không được âm.
     - Số tiền phân bổ không được vượt quá số dư còn lại.
     - Chứng từ phải khớp với tài khoản được chọn.
     - Chứng từ phải khớp với đối tác được chọn.
     - Chứng từ phải có đối tác để sử dụng trong bù trừ đa đối tác.
  3. Cập nhật trạng thái: Chuyển trạng thái sang Trình và đánh dấu đã trình.
- Dữ liệu tự lấy: không có
- Kết quả: Trạng thái đổi thành Trình; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Post
- Kích hoạt: nút Post trên Bù trừ công nợ
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái khác Trình
- Các bước xử lý:
  1. Kiểm tra đối tác bắt buộc phải có. Nếu thiếu hệ thống báo "Partner is required to submit the business offset."
  2. Kiểm tra đối tác thanh toán (Credit Partner) nếu loại bù trừ không phải là trả trước nhà cung cấp. Nếu thiếu hệ thống báo "Credit Partner is required to submit the business offset."
  3. Kiểm tra đối tác thanh toán phải khác đối tác chính nếu loại bù trừ không phải là cùng đối tác. Nếu trùng hệ thống báo "Partner and Credit Partner must be different partners."
  4. Kiểm tra tài khoản nợ và tài khoản có phải là tài khoản cho phép đối chiếu không. Nếu không hệ thống báo "Debit and credit accounts must allow reconciliation."
  5. Kiểm tra không được xóa cùng một tài khoản cho cùng một đối tác nếu không phải là đối tác thanh toán nhiều người và đối tác thanh toán hoặc đối tác chính trùng với đối tác chính. Nếu vi phạm hệ thống báo "Cannot clear the same account for the same partner."
  6. Kiểm tra tổng phân bổ nợ phải bằng số tiền bù trừ nếu loại bù trừ là cùng đối tác, nhà cung cấp-nhà cung cấp, hoặc nhà cung cấp-khách hàng. Nếu không hệ thống báo "Total debit allocation (%s) must equal the offset amount (%s)."
  7. Kiểm tra tổng phân bổ có phải bằng số tiền bù trừ nếu loại bù trừ là cùng đối tác, nhà cung cấp-khách hàng, trả trước nhà cung cấp, hoặc khách hàng-khách hàng. Nếu không hệ thống báo "Total credit allocation (%s) must equal the offset amount (%s)."
  8. Tạo bút toán kế toán từ các dòng phân bổ.
  9. Nếu loại bút toán cấu hình tự động ghi sổ, hệ thống thực hiện ghi sổ.
  10. Thực hiện đối chiếu các dòng phân bổ.
  11. Cập nhật trạng thái Bù trừ công nợ thành Đã ghi sổ.
- Dữ liệu tự lấy: không có
- Kết quả: trạng thái Đã ghi sổ; sinh bút toán kế toán ở trạng thái Đã ghi sổ; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Reset to Draft
- Kích hoạt: nút Reset to Draft trên Bù trừ công nợ
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái không thuộc (Trình, Hủy)
- Các bước xử lý:
  1. Hệ thống kiểm tra các bút toán có trạng thái Đã ghi sổ. Nếu có, hệ thống báo "Cannot cancel with posted moves. Cancel the posted moves first."
  2. Hệ thống kiểm tra các bút toán có trạng thái Nháp. Nếu có, hệ thống thực hiện hủy các bút toán này.
  3. Hệ thống cập nhật trạng thái của Bù trừ công nợ thành Nháp.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trạng thái đổi thành Nháp; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Cancel
- Kích hoạt: nút Cancel trên Bù trừ công nợ
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: trạng thái Nháp hoặc Hủy. Nếu có các bút toán ở trạng thái Đã ghi sổ, hệ thống báo "Cannot cancel with posted moves. Cancel the posted moves first."
- Các bước xử lý:
  1. Hệ thống kiểm tra các bút toán liên quan đến Bù trừ công nợ.
  2. Nếu có bút toán ở trạng thái Đã ghi sổ, hệ thống dừng xử lý và báo lỗi.
  3. Nếu có bút toán ở trạng thái Nháp, hệ thống thực hiện hủy các bút toán này.
  4. Hệ thống cập nhật trạng thái của Bù trừ công nợ thành Hủy.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trạng thái đổi thành Hủy; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Xóa
- Kích hoạt: tự động khi xóa
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: 
  - Tên không được là "/"
  - Trạng thái không được là Đã ghi sổ
  - Nếu vi phạm hệ thống báo "Cannot delete a record with a name." hoặc "Cannot delete a posted record. Cancel it first."
- Các bước xử lý:
  1. Kiểm tra tên của Bù trừ công nợ
  2. Kiểm tra trạng thái của Bù trừ công nợ
  3. Kiểm tra các bút toán liên quan đến Bù trừ công nợ
  4. Nếu có bút toán ở trạng thái Nháp, hệ thống thực hiện hủy các bút toán này
  5. Thực hiện xóa Bù trừ công nợ
- Dữ liệu tự lấy: không có
- Kết quả: Bù trừ công nợ bị xóa; không có chứng từ nào được sinh; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Các nút dưới đây chưa lập phiếu (vượt giới hạn số phiếu của lần chạy): .

## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Số tiền cấn trừ | "Clearing amount must be greater than zero." | [?] |
| Lưu thay đổi Loại, Đối tượng, Đối tượng bên có | "Please select a Clearing Partner (partner B)." | [?] |
| Lưu thay đổi Loại, Đối tượng, Đối tượng bên có | "Partner and Credit Partner must be different partners." | [?] |
| Lưu thay đổi Loại, Đối tượng, Đối tượng bên có | "Same-partner clearing requires Partner and Clearing Partner to be identical." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Số chứng từ | Tất cả | Không sửa tay |
| Loại | Nháp | Cho phép sửa |
| Loại | Trình, Đối chiếu bên nợ, Thông tin đối soát bên có | Khóa |
| Loại bù trừ công nợ | Tất cả | Không sửa tay (tự tính hoặc tự lấy) |
| Đối tượng | Nháp | Cho phép sửa |
| Đối tượng | Trình, Đối chiếu bên nợ | Khóa |
| Đối tượng bên có | Nháp | Cho phép sửa |
| Đối tượng bên có | Thông tin đối soát bên có, Loại bù trừ công nợ là same_partner | Khóa |
| Số tiền cấn trừ | Nháp | Cho phép sửa |
| Số tiền cấn trừ | Đối chiếu bên nợ, Thông tin đối soát bên có | Khóa |
| Tiền tệ | Một số màn hình | Khóa |
| Ngày | Nháp | Cho phép sửa |
| Diễn giải | Nháp | Cho phép sửa |
| Công ty | Nháp | Cho phép sửa |
| Nhân viên | Nháp | Cho phép sửa |
| Đã phân bổ bên nợ | Một số màn hình | Khóa |
| Đã phân bổ bên có | Một số màn hình | Khóa |
| Nhãn đối chiếu bên nợ | Một số màn hình | Khóa |
| Nhãn thông tin đối soát bên có | Một số màn hình | Khóa |
| Số tiền cần đối chiếu | Tất cả | Không sửa tay (tự tính hoặc tự lấy) |

Chi tiết thêm và xóa:
*   Thêm: Cho phép thêm mới khi trạng thái là Nháp.
*   Xóa: Hệ thống không cho phép xóa chứng từ khi trạng thái là Đã ghi sổ. Người dùng phải thực hiện Hủy chứng từ trước khi xóa.

> **Lưu ý:** Hệ thống kiểm tra số tiền cấn trừ phải lớn hơn 0. Nếu nhập số tiền không hợp lệ, hệ thống hiển thị thông báo: Clearing amount must be greater than zero.

> **Quan trọng:** Hệ thống kiểm tra đối tượng đối soát. Người dùng phải chọn Đối tượng bên có (partner B). Đối tượng và Đối tượng bên có phải là hai đối tượng khác nhau, trừ trường hợp đối soát cùng đối tượng (Same-partner clearing) yêu cầu Đối tượng và Đối tượng bên có phải trùng nhau.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

không có

## Liên kết phân hệ khác

Mức tin cậy: [?]

### Liên kết phân hệ khác

Khi thực hiện Bù trừ công nợ, hệ thống thực hiện các hành động sau:

Bút toán hoặc hóa đơn
Hệ thống tạo Bút toán hoặc hóa đơn thông qua hàm logic tạo bút toán hoặc hóa đơn.

Dòng bù trừ công nợ
Hệ thống tạo Dòng bù trừ công nợ thông qua hàm logic gán dòng bù trừ công nợ còn lại.

Chưa xác định [?] thời điểm phát sinh, loại chứng từ cụ thể, trạng thái của chứng từ và các bút toán Nợ/Có cho các phân hệ kế toán, kho, dự án, lương từ dữ kiện được cung cấp.

## Báo cáo liên quan

Mức tin cậy: [UI]

### Báo cáo liên quan

#### Bù trừ công nợ
* Vị trí mở: Trong danh sách Bù trừ công nợ.
* Người xem: Chưa xác định [?].
* Tham số lọc: Chưa xác định [?].
* Nguồn dữ liệu: Dữ liệu từ chứng từ Bù trừ công nợ.
* Điều kiện chọn dòng: Chưa xác định [?].
* Định dạng: PDF.
* Khổ giấy: Không có.
* Gộp bản ghi: Chưa xác định [?].
* Ngôn ngữ in: Chưa xác định [?].
* Lưu bản in thành tệp đính kèm: Chưa xác định [?].

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| account business offset user | có | có | có | - |
| account business offset admin | có | có | có | có |
| user | có | - | - | - |

Hệ thống phân quyền dựa trên nhóm người dùng và quy tắc lọc bản ghi. Người dùng thuộc nhóm Người dùng bù trừ kinh doanh có quyền xem, tạo và chỉnh sửa bản ghi. Nhóm Quản trị viên bù trừ kinh doanh có quyền đầy đủ bao gồm xóa. Người dùng thông thường chỉ có quyền xem.

Quy tắc lọc bản ghi áp dụng cho mọi người, chỉ cho phép xem dữ liệu của công ty đang chọn. Hệ thống kiểm tra quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc. Đối với dữ liệu đa công ty, hệ thống kiểm tra trường Công ty để lọc bản ghi. Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Một số chức năng thực hiện vượt phân quyền để đảm bảo tính đúng đắn của dữ liệu.

Vai trò Quản trị viên bù trừ kinh doanh có quyền thực hiện các thao tác quản trị [?]. Vai trò Người dùng bù trừ kinh doanh thực hiện các thao tác nghiệp vụ [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Bút toán | Danh sách dòng con của chứng từ | Bút toán |
| Đối chiếu bên nợ | Danh sách dòng con của chứng từ | Dòng bù trừ công nợ |
| Thông tin đối soát bên có | Danh sách dòng con của chứng từ | Dòng bù trừ công nợ |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-001 | Hệ thống sử dụng quyền hệ thống để lấy thông tin đối tác từ nhân viên khi loại đối ứng là thanh toán trước cho nhà cung cấp. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_business_offset.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là kỹ thuật để đảm bảo tính toàn vẹn của dữ liệu. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/account_business_offset.md](../../_tech/ke_toan_tai_chinh/account_business_offset.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
