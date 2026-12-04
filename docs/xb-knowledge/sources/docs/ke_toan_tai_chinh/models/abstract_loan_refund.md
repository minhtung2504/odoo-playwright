---
title: Chia sẻ logics nghiệp vụ giữa các đồ thuật xuất hoá đơn lãi vay/cho vay
linh_vuc: Tài chính – Vay & cho vay
loai: chung_tu
model: abstract.loan.refund
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# Chia sẻ logics nghiệp vụ giữa các đồ thuật xuất hoá đơn lãi vay/cho vay

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ hoàn tiền
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Nháp, Xác nhận, Hoàn tất hoặc Huỷ
- [Trường và công thức chính](#công-thức-tính): Cần thanh toán bằng Số tiền trừ đi Giá trị Đã thanh toán
- [Nút chính](#nút-bấm-và-chức-năng): Confirm, Set to Draft, Register Refund, Cancel, Xem bút toán
- [Chặn chính](#quy-tắc-chặn): Thông báo lỗi khi tổng số tiền hoàn trả lớn hơn số tiền giải ngân hoặc khi trạng thái hợp đồng và khoản giải ngân không hợp lệ
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Chia sẻ logics nghiệp vụ giữa các đồ thuật xuất hoá đơn lãi vay/cho vay: Làm thế nào để đưa chứng từ về trạng thái bản thảo?
Cách hỏi khác: Cách đặt lại bản thảo; Làm sao để đưa về bản thảo
Nhấn nút Set to Draft. Hệ thống chuyển trạng trạng thái chứng từ về bản thảo.
Xem mục Đặt lại làm bản thảo

#### Chia sẻ logics nghiệp vụ giữa các đồ thuật xuất hoá đơn lãi vay/cho vay: Làm thế nào để hủy chứng từ?
Cách hỏi khác: Cách hủy chứng từ; Làm sao để hủy
Nhấn nút Cancel. Hệ thống chuyển trạng thái chứng từ sang hủy.
Xem mục Hủy

#### Chia sẻ logics nghiệp vụ giữa các đồ thuật xuất hoá đơn lãi vay/cho vay: Làm thế nào để xem các bút toán liên quan?
Cách hỏi khác: Xem bút toán ở đâu?; Cách xem bút toán
Nhấn nút Xem bút toán. Hệ thống hiển thị danh sách bút toán sổ nhật ký.
Xem mục Xem bút toán

#### Chia sẻ logics nghiệp vụ giữa các đồ thuật xuất hoá đơn lãi vay/cho vay: Tại sao không thể xác nhận chứng từ?
Cách hỏi khác: Lỗi không xác nhận được; Tại sao không bấm được nút Confirm
Hệ thống sẽ báo lỗi nếu hợp đồng liên quan không ở trạng thái Xác nhận, hoặc khoản giải ngân gốc không ở trạng thái Đã thanh toán, hoặc ngày của chứng từ hoàn tiền trước ngày của khoản giải ngân liên quan.
Xem mục nút bấm và chức năng Confirm

#### Chia sẻ logics nghiệp vụ giữa các đồ thuật xuất hoá đơn lãi vay/cho vay: Tại sao không thể hủy chứng từ?
Cách hỏi khác: Lỗi không hủy được; Tại sao không bấm được nút Cancel
Hệ thống báo lỗi nếu trạng thái thanh toán liên quan không thuộc trạng thái Dự thảo hoặc Đã hủy.
Xem mục nút bấm và chức năng Cancel

#### Chia sẻ logics nghiệp vụ giữa các đồ thuật xuất hoá đơn lãi vay/cho vay: Tại sao không thể lưu thay đổi số tiền?
Cách hỏi khác: Lỗi khi lưu Amount; Tại sao không lưu được số tiền
Hệ thống báo lỗi nếu tổng số tiền hoàn trả lớn hơn số tiền giải ngân liên quan.
Xem mục Quy tắc chặn

#### Chia sẻ logics nghiệp vụ giữa các đồ thuật xuất hoá đơn lãi vay/cho vay: Làm thế nào để đăng ký hoàn tiền?
Cách hỏi khác: Cách đăng ký hoàn tiền; Làm sao để Register Refund
Nhấn nút Register Refund. Hệ thống lọc các bản ghi có trạng thái đã xác nhận và mở cửa sổ hành động thanh toán hoàn tiền với dữ liệu mặc định là các bản ghi đã lọc.
Xem mục nút bấm và chức năng Register Refund

#### Chia sẻ logics nghiệp vụ giữa các đồ thuật xuất hoá đơn lãi vay/cho vay: Làm thế nào để tính toán số tiền cần thanh toán?
Cách hỏi khác: Cách tính số tiền cần thanh toán; Công thức tính Cần thanh toán
Số tiền cần thanh toán bằng Số tiền trừ đi Giá trị Đã thanh toán.
Ví dụ: Số tiền là 100.000.000, Tổng Giá trị khớp nối của các bản ghi khớp nối thanh toán là 40.000.000 thì Cần thanh toán là 60.000.000.
Xem mục Công thức tính

#### Chia sẻ logics nghiệp vụ giữa các đồ thuật xuất hoá đơn lãi vay/cho vay: Các trường tự động điền khi lưu chứng từ
Cách hỏi khác: -
Trường nào tự động điền; Các trường tự động điền khi lưu
Giá trị Đã thanh toán và Cần thanh toán sẽ được hệ thống tự động điền khi lưu.
Xem mục Giá trị tự động điền.

#### Chia sẻ logics nghiệp vụ giữa các đồ thuật xuất hoá đơn lãi vay/cho vay: Điều kiện để xác nhận chứng từ hoàn tiền
Cách hỏi khác: -
Điều kiện xác nhận; Cách xác nhận
Hệ thống yêu cầu hợp đồng liên quan phải ở trạng thái Xác nhận, khoản giải ngân gốc phải ở trạng thái Đã thanh toán và ngày của chứng từ hoàn tiền phải sau ngày của khoản giải ngân liên quan.
Xem mục Confirm.

#### Chia sẻ logics nghiệp vụ giữa các đồ thuật xuất hoá đơn lãi vay/cho vay: Quy định về việc chỉnh sửa chứng từ khi ở trạng thái Huỷ
Cách hỏi khác: -
Sửa chứng từ khi đã hủy; Chỉnh sửa trạng thái Huỷ
Khi chứng từ ở trạng thái Huỷ, các trường không được sửa, không được thêm hoặc xóa và không được xóa chứng từ.
Xem mục Sửa và xóa theo trạng thái.

#### Chia sẻ logics nghiệp vụ giữa các đồ thuật xuất hoá đơn lãi vay/cho vay: Cách hệ thống xử lý khi bấm nút Hủy
Cách hỏi khác: -
Cách hủy chứng từ; Quy trình hủy
Hệ thống kiểm tra các thanh toán liên quan, chuyển các thanh toán có trạng thái Đã huỷ về trạng thái Dự thảo, xóa các thanh toán đó và cập nhật trạng thái chứng từ thành Huỷ.
Xem mục Cancel.

#### Chia sẻ logics nghiệp vụ giữa các đồ thuật xuất hoá đơn lãi vay/cho vay: Cách xem danh sách bút toán của chứng từ
Cách hỏi khác: -
Cách xem bút toán; Xem danh sách bút toán
Hệ thống hiển thị danh sách bút toán liên quan đến chứng từ. Nếu danh sách có nhiều hơn 1 bút toán, hệ thống thiết lập bộ lọc để hiển thị tất cả bút toán; nếu chỉ có duy nhất 1 bút toán, hệ thống hiển thị giao diện biểu mẫu cho bút toán đó.
Xem mục Xem bút toán.

#### Chia sẻ logics nghiệp vụ giữa các đồ thuật xuất hoá đơn lãi vay/cho vay: Quy định về giới hạn số tiền hoàn trả
Cách hỏi khác: -
Giới hạn hoàn tiền; Quy tắc hoàn tiền
Hệ thống kiểm tra tổng số tiền hoàn trả không được lớn hơn số tiền giải ngân liên quan.
Xem mục Sửa và xóa theo trạng trị.

## Cấu hình trước khi dùng

không có

## Quy trình

Nháp -> Xác nhận -> Hoàn tất / Huỷ

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Nháp | Xác nhận | Confirm | Chưa xác định [?] | Tình trạng khác Nháp |
| Nháp | Nháp | Set to Draft | Chưa xác định [?] | Tình trạng khác Huỷ |
| Xác nhận | Xác nhận | Register Refund | Chưa xác định [?] | Tình trạng khác Xác nhận |
| Xác nhận | Huỷ | Cancel | Chưa xác định [?] | Tình trạng không thuộc (Xác nhận, Đã thanh toán) |
| - | - | Xem bút toán | Chưa xác định [?] | Số lượng bút toán Sổ nhật ký là 0 |

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Xác nhận
1. Nhấn nút Confirm.
2. Hệ thống chuyển trạng thái chứng từ sang xác nhận.

### Đặt lại làm bản thảo
1. Nhấn nút Set to Draft.
2. Hệ thống chuyển trạng thái chứng từ về bản thảo.

### Đăng ký hoàn tiền
1. Nhấn nút Register Refund.
2. Hệ thống thực hiện đăng ký hoàn tiền.

### Hủy
1. Nhấn nút Cancel.
2. Hệ thống chuyển trạng thái chứng từ sang hủy.

### Xem bút toán
1. Nhấn nút Xem bút toán.
2. Hệ thống hiển thị danh sách bút toán sổ nhật ký.
> **Lưu ý:** Nút này chỉ khả dụng khi Số lượng Bút toán Sổ nhật ký là 0.

## Kịch bản minh họa

Kịch bản này mô tả việc xác nhận một chứng từ hoàn tiền khi các điều kiện về trạng thái hợp đồng và khoản giải ngân gốc đã được đáp ứng.

1. Người dùng tạo chứng từ hoàn tiền ở trạng thái Nháp.
2. Người dùng nhấn nút Confirm để xác nhận.
3. Hệ thống kiểm tra các điều kiện sau:
   - Hợp đồng liên quan phải ở trạng thái Xác nhận.
   - Khoản giải ngân gốc phải ở trạng thái Đã thanh toán.
   - Ngày của chứng từ hoàn tiền phải sau ngày của khoản giải ngân liên quan.
4. Nếu các điều kiện trên thỏa mãn, hệ thống thực thi logic xác nhận mặc định.
5. Hệ thống cập nhật trạng thái chứng từ sang Xác nhận.
6. Hệ thống tạo bút toán Nợ/Có dựa trên các trường cấu hình.

Số liệu minh họa:
- Số tiền: 100.000.000
- Tổng Giá trị khớp nối của các bản ghi khớp nối thanh toán: 40.000.000
- Cần thanh toán: 60.000.000 (Hệ thống tự điền dựa trên công thức: Số tiền - Giá trị Đã thanh toán)

### Huỷ chứng từ hoàn tiền khi không có thanh toán nào đang xử lý

Kịch bản này mô tả việc huỷ một chứng từ hoàn tiền khi các thanh toán liên quan đều đang ở trạng thái Dự thảo hoặc Đã huỷ.

1. Người dùng tạo chứng từ hoàn tiền ở trạng thái Nháp.
2. Người dùng nhấn nút Cancel để huỷ chứng từ.
3. Hệ thống kiểm tra trạng thái của các thanh toán liên quan:
   - Nếu có thanh toán nào không ở trạng thái Dự thảo hoặc Đã huỷ, hệ thống dừng xử lý và báo lỗi.
4. Hệ thống xác định các thanh toán có trạng thái Đã huỷ.
5. Hệ thống chuyển các thanh toán đã xác định về trạng thái Dự thảo và xóa các thanh toán đó.
6. Hệ thống cập nhật trạng thái của chứng từ thành Huỷ.
7. Hệ thống sinh chứng từ ở trạng thái Huỷ và tạo bút toán Nợ/Có dựa trên các trường cấu hình.

> **Lưu ý:** Hệ thống sẽ báo lỗi nếu cố gắng huỷ chứng từ khi trạng thái thanh toán không thuộc (Dự thảo, Đã huỷ).

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (6 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tình trạng | State | Theo dõi trạng thái của yêu cầu hoàn gốc khoản vay. | Tùy chỉnh Xboss |
| Giá trị Đã thanh toán | Paid Amount | Ghi nhận số tiền thực tế đã thanh toán. | Tùy chỉnh Xboss |
| Cần thanh toán | To-Pay Amount | Tính toán số tiền còn lại cần thanh toán. | Tùy chỉnh Xboss |
| Thanh toán | Payments | Liên kết với các chứng từ thanh toán. | Tùy chỉnh Xboss |
| Bút toán Sổ nhật ký | Journal Entries | Liên kết với các bút toán sổ nhật ký. | Tùy chỉnh Xboss |
| SL Bút toán Sổ nhật ký | Journal Entries Count | Hiển thị tổng số lượng bút toán sổ nhật ký. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tình trạng | Người dùng nhập | - | - | Luôn sửa được |
| Giá trị Đã thanh toán | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Cần thanh toán | Tự tính | tự tính từ Amount, Giá trị Đã thanh toán (có lưu) | - | Luôn sửa được |
| Thanh toán | Người dùng nhập | - | - | Luôn sửa được |
| Bút toán Sổ nhật ký | Người dùng nhập | - | - | Luôn sửa được |
| SL Bút toán Sổ nhật ký | Tự tính | tự tính | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Tình trạng:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Huỷ | - |

## Giá trị tự động điền


Khi lưu (trường tính có lưu và giá trị gán thêm):
- Giá trị Đã thanh toán, Cần thanh toán

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Confirm | ẩn khi Tình trạng khác draft | - | Tùy chỉnh Xboss | có |
| Set to Draft | ẩn khi Tình trạng khác Huỷ | - | - | có |
| Register Refund | ẩn khi Tình trạng khác confirmed | - | Tùy chỉnh Xboss | có |
| Cancel | ẩn khi Tình trạng không thuộc (confirmed, paid) | - | Tùy chỉnh Xboss | có |
| action_view_moves | ẩn khi SL Bút toán Sổ nhật ký là 0 | - | Tùy chỉnh Xboss | có |

#### Confirm
- Kích hoạt: nút Confirm trên chứng từ
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Tình trạng khác dự thảo.
- Các bước xử lý:
  1. Kiểm tra hợp đồng liên quan phải ở trạng thái Xác nhận. Nếu không, hệ thống báo "You may not be able to confirm the refund '%s' while its contract (Ref.: %s) is not in Confirmed state."
  2. Nếu khoản giải ngân có trạng thái Hoàn tiền và chưa có chứng từ thanh toán khớp nối, hệ thống cập nhật trạng thái khoản giải ngân thành Đã thanh toán.
  3. Kiểm tra khoản giải ngân gốc phải ở trạng thái Đã thanh toán. Nếu không, hệ thống báo "You may not be able to confirm the refund '%s' while the original disbursement (Ref.: %s) is not in Paid state."
  4. Kiểm tra ngày của chứng từ hoàn tiền phải sau ngày của khoản giải ngân liên quan. Nếu không, hệ thống báo "You may not be able to confirm the refund %s while the date of which is earlier than its associated disbursement's date"
  5. Thực thi các logic xác nhận mặc định của hệ thống.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trạng thái chứng từ chuyển sang Xác nhận; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Cancel
- Kích hoạt: nút Cancel trên chứng từ
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Tình trạng không thuộc (confirmed, paid). Nếu không thỏa mãn, hệ thống báo "You may not be able to cancel the refund %s while its payments status is neither Draft nor Cancelled. Please cancel those payments first" [Code]
- Các bước xử lý:
  1. Kiểm tra trạng thái của các thanh toán liên quan; nếu có thanh toán nào không ở trạng thái Dự thảo hoặc Đã huỷ, hệ thống dừng xử lý và báo lỗi.
  2. Xác định các thanh toán có trạng thái Đã huỷ.
  3. Chuyển các thanh toán đã xác định ở bước 2 về trạng thái Dự thảo.
  4. Xóa các thanh toán đã xác định ở bước 2.
  5. Cập nhật trạng thái của chứng từ thành Huỷ.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trạng thái đổi thành Huỷ; sinh chứng từ ở trạng thái Huỷ; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Xem bút toán trên chứng từ
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: SL Bút toán Sổ nhật ký là 0.
- Các bước xử lý:
  1. Hệ thống xác định danh sách bút toán liên quan đến chứng từ.
  2. Hệ thống xác định hành động hiển thị cửa sổ cho các bút toán này.
  3. Nếu danh sách có nhiều hơn 1 bút toán, hệ thống thiết lập bộ lọc để hiển thị tất cả bút toán trong danh sách.
  4. Nếu danh sách có duy nhất 1 bút toán, hệ thống thiết lập hiển thị giao diện biểu mẫu cho bút toán đó.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Register Refund
- Kích hoạt: nút Register Refund trên phiếu hoàn tiền
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Tình trạng khác đã xác nhận.
- Các bước xử lý:
  1. Hệ thống lọc các bản ghi có trạng thái đã xác nhận.
  2. Hệ thống mở cửa sổ hành động thanh toán hoàn tiền với dữ liệu mặc định là các bản ghi đã lọc.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

Mức tin cậy: [Code]

### Công thức tính

Số lượng Bút toán Sổ nhật ký
Không có.

Giá trị Đã thanh toán
Công thức: Tổng các Giá trị khớp nối của các bản ghi khớp nối thanh toán.
Làm tròn: Chưa xác định [?].
Ngày: Chưa xác định [?].
Tỷ giá: Chưa xác định [?].

Cần thanh toán
Công thức: Số tiền - Giá trị Đã thanh toán.
Làm tròn: Chưa xác định [?].
Ngày: Chưa xác định [?].
Tỷ giá: Chưa xác định [?].
Trường hợp biên: Chưa xác định [?].

Ví dụ minh họa
Số liệu minh họa:
- Số tiền: 100.000.000
- Tổng Giá trị khớp nối của các bản ghi khớp nối thanh toán: 40.000.000
- Cần thanh toán: 60.000.000

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Amount, Disbursement id | "You must not have total refund amount that is greater that the associated disbursement amount (%s). You were trying to add %s to make the total refund amount %s." | [?] |
| Bấm nút Confirm | "You may not be able to confirm the refund '%s' while its contract (Ref.: %s) is not in Confirmed state." | [?] |
| Bấm nút Confirm | "You may not be able to confirm the refund '%s' while the original disbursement (Ref.: %s) is not in Paid state." | [?] |
| Bấm nút Confirm | "You may not be able to confirm the refund %s while the date of which is earlier than its associated disbursement's date" | [?] |
| Bấm nút Cancel | "You may not be able to cancel the refund %s while its payments status is neither Draft nor Cancelled. Please cancel those payments first" | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái Huỷ |
| - | - |
| Các trường | Không được sửa |
| Thêm/Xóa | Không được thêm hoặc xóa |
| Xóa chứng từ | Không được xóa |

> **Lưu ý:** Hệ thống kiểm tra tổng số tiền hoàn trả không được lớn hơn số tiền giải ngân liên quan. Nếu vượt quá, hệ thống hiển thị thông báo: "You must not have total refund amount that is greater that the associated disbursement amount (%s). You were trying to add %s to make the total refund amount %s."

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

Hệ thống áp dụng quyền truy cập dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn vì hệ thống không có trường công ty và không có quy tắc lọc theo công ty [?]. Quyền truy cập mẫu dữ liệu được gộp qua các nhóm người dùng. Quy tắc lọc toàn cục yêu cầu thỏa mãn đồng thời tất cả các điều kiện, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện. Các trường, nút và menu được ẩn hoặc hiển thị dựa trên nhóm người dùng. Hệ thống có chức năng chạy quyền hệ thống để vượt phân quyền [?]. Vai trò cụ thể của người dùng chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-104 | Hệ thống thực hiện việc hiển thị danh sách hoặc chi tiết của các bút toán liên quan đến hoàn tiền vay, nhưng khi có một bút toán duy nhất, hệ thống chỉ hiển thị giao diện đơn lẻ thay vì danh sách. | Thay đổi hành vi chuẩn của Odoo để phù thể hợp lý với quy trình nghiệp vụ của Xboss. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/abstract_loan_refund.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi được thiết kế chủ đích cho quy trình hoàn tiền. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/abstract_loan_refund.md](../../_tech/ke_toan_tai_chinh/abstract_loan_refund.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
