---
title: Kế hoạch Giải ngân
linh_vuc: Tài chính – Vay & cho vay
loai: chung_tu
model: abstract.loan.disbursement
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# Kế hoạch Giải ngân

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Kế hoạch Giải ngân
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Nháp -> Xác nhận -> Huỷ / Đã Hoàn Gốc
- [Trường và công thức chính](#công-thức-tính): Cần Nhận = Số tiền - Giá trị Đã nhận; Cần Hoàn gốc = Tổng số tiền phải trả của các dòng hoàn tiền
- [Nút chính](#nút-bấm-và-chức-năng): Confirm, Set to Draft, Cancel, Xem bút toán, Compute Refunds & Interests, Đăng ký thanh toán giải ngân
- [Chặn chính](#quy-tắc-chặn): Lưu thay đổi Amount, Order id, Tình trạng vượt quá hạn mức cho vay; Xác nhận khi hợp đồng chưa xác nhận; Đặt về dự thảo khi hợp đồng đã hủy; Hủy khi chưa đối soát thanh toán hoặc đã hoàn gốc
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): -

## Hỏi đáp nhanh

#### Kế hoạch Giải ngân: Làm thế nào để hủy một kế hoạch giải ngân?
Cách hỏi khác: Hủy kế hoạch; Cancel
Nhấn nút Cancel để hủy kế hoạch giải ngân. Nút này chỉ khả dụng khi tình trạng không thuộc xác nhận hoặc đã thanh toán. Xem mục Hủy.

#### Kế hoạch Giải ngân: Tại sao không thể xác nhận kế hoạch giải ngân?
Cách hỏi khác: Lỗi xác nhận; Không xác nhận được
Hệ thống báo lỗi nếu Hợp đồng vay không ở trạng thái Xác nhận. Hệ thống kiểm tra trạng thái Hợp đồng vay trước khi thực hiện xác nhận. Xem mục Confirm.

#### Kế hoạch Giải ngân: Tại sao không thể đưa kế hoạch giải ngân về trạng thái dự thảo?
Cách hỏi khác: Lỗi Set to Draft; Không cho phép đưa về bản thảo
Hệ thống báo lỗi nếu đơn hàng liên kết ở trạng thái Huỷ. Hệ thống kiểm tra trạng thái của đơn hàng liên kết trước khi thực hiện. Xem mục Set to Draft.

#### Kế hoạch Giải ngân: Tại sao không thể hủy kế hoạch giải ngân?
Cách hỏi khác: Lỗi hủy; Không cho phép hủy
Hệ thống báo lỗi nếu kế hoạch giải ngân đang ở trạng thái đã thanh toán hoặc đã Hoàn Gốc. Hệ thống cũng báo lỗi nếu bất kỳ thanh toán nào liên quan không ở trạng thái Dự thảo hoặc Đã Huỷ. Xem mục Cancel.

#### Kế hoạch Giải ngân: Làm thế nào để tính toán lại các khoản hoàn và lãi?
Cách hỏi khác: Tính toán bổ sung; Compute Refunds & Interests
Nhấn nút Compute Refunds & Interests để tính toán các khoản hoàn và lãi. Nút này khả dụng khi tình trạng khác dự thảo. Xem mục Tính toán bổ sung.

#### Kế hoạch Giải ngân: Làm thế nào để xem các bút toán liên quan?
Cách hỏi khác: Xem bút toán; Xem sổ nhật ký
Nhấn nút Xem bút toán để xem các bút toán liên quan. Nút này khả dụng khi số lượng bút toán sổ nhật ký bằng 0. Xem mục Xem bút toán.

#### Kế hoạch Giải ngân: Làm thế nào để đăng ký giải ngân?
Cách hỏi khác: Đăng ký giải ngân; Đăng ký thanh toán
Chọn nút Đăng ký giải ngân để bắt đầu quy trình đăng ký giải ngân. Hệ thống cho phép thực hiện khi tình trạng khác đã xác nhận. Xem mục Tạo mới.

#### Kế hoạch Giải ngân: Cần Hoàn gốc được tính như thế nào?
Cách hỏi khác: Công thức tính Cần Hoàn gốc; Cần Hoàn gốc tính thế nào?
Cần Hoàn gốc được tính bằng công thức: Cần Hoàn gốc = Tổng số tiền phải trả của các dòng hoàn tiền.
Trường hợp không có dòng hoàn tiền nào, hệ thống lấy giá trị từ trường Số tiền của chứng từ.
Ví dụ số liệu minh họa:
- Số tiền: 100.000.000
- Các dòng hoàn tiền có tổng Số tiền phải trả là: 10.000.000
- Kết quả tính toán: Cần Hoàn gốc là 10.000.000.
Xem mục Công thức tính.

#### Kế hoạch Giải ngân: Trường Ngày lãi cuối lấy dữ liệu từ đâu?
Cách hỏi khác: Ngày lãi cuối lấy từ đâu?; Ngày lãi cuối tự động điền từ đâu?
Hệ thống lấy ngày từ trường Ngày đến của bản ghi lãi cuối cùng.
Nếu không có bản ghi lãi cuối, trường này hiển thị giá trị trống.
Xem mục Công thức tính.

#### Kế hoạch Giải ngân: Khi xác nhận kế hoạch giải ngân hệ thống có tự động làm gì không?
Cách hỏi khác: Xác nhận kế hoạch giải ngân có tự động tạo gì không?; Liên kết với phân hệ nào?
Khi xác nhận Kế hoạch Giải ngân, hệ thống tự động tạo mới chứng từ trong Lịch sử đơn vay.
Hệ thống kiểm tra trạng thái của Hợp đồng vay trước khi thực hiện.
Nếu Hợp đồng vay không ở trạng thái Đã xác nhận, hệ thống báo lỗi và không cho phép xác nhận.
Xem mục Liên kết phân hệ khác.

#### Kế hoạch Giải ngân: Ai có quyền bấm nút Confirm?
Cách hỏi khác: Ai được bấm nút Xác nhận?; Quyền bấm nút Confirm?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Nút bấm và chức năng.

#### Kế hoạch Giải ngân: Khi bấm nút Cancel hệ thống kiểm tra điều kiện gì?
Cách hỏi khác: Điều kiện để hủy kế hoạch giải ngân?; Bấm nút Cancel bị báo lỗi khi nào?
Hệ thống kiểm tra nếu Kế hoạch Giải ngân đang ở trạng thái đã thanh toán (paid), hệ thống báo lỗi.
Hệ thống kiểm tra nếu Kế hoạch Giải ngân đang ở trạng thái đã Hoàn Gốc (refunded), hệ thống báo lỗi.
Hệ thống kiểm tra nếu bất kỳ thanh toán nào liên quan đến Kế hoạch Giải ngân không ở trạng thái Dự thảo (draft) hoặc Đã Huỷ (cancelled), hệ thống báo lỗi.
Xem mục Nút bấm và chức năng.

## Cấu hình trước khi dùng

Mở menu tại Kế toán ‣ Cấu hình ‣ Thiết lập.

Các danh mục cần khai báo trước:
*   Tài khoản khoản vay
*   Sổ nhật ký
*   Business Unit
*   Cost Center

Cách cấp số chứng từ: không có.

## Quy trình

Nháp -> Xác nhận -> Huỷ / Đã Hoàn Gốc

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Nháp | Xác nhận | Confirm | Chưa xác định [?] | Tình trạng khác Nháp |
| Nháp | Xác nhận | Compute Refunds & Interests | Chưa xác định [?] | Tình trạng khác Nháp |
| Xác nhận | Huỷ | Cancel | Chưa xác định [?] | Tình trạng không thuộc (Xác nhận, Đã thanh toán) |
| Huỷ | Nháp | Set to Draft | Chưa xác định [?] | Tình trạng khác Huỷ |
| Xác nhận | Xác nhận | Đăng ký giải ngân | Chưa xác định [?] | Tình trạng khác Xác nhận |
| Xác nhận | Xác nhận | Xem bút toán | Chưa xác định [?] | Số lượng Bút toán Sổ nhật ký là 0 |

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới
1. Chọn nút Đăng ký giải ngân để bắt đầu quy trình đăng ký giải ngân.
2. Hệ thống cho phép thực hiện khi tình trạng khác đã xác nhận.
3. Kết quả sau khi thực hiện là hệ thống mở trình duyệt đăng ký giải ngân.

### Xác nhận
1. Nhấn nút Confirm để chuyển trạng thái kế hoạch giải ngân.
2. Nút này khả dụng khi tình trạng khác dự thảo.
3. Kết quả sau khi thực hiện là hệ thống cập nhật trạng thái xác nhận cho kế hoạch giải ngân.

### Hủy
1. Nhấn nút Cancel để hủy kế hoạch giải ngân.
2. Nút này chỉ khả dụng khi tình trạng không thuộc xác nhận hoặc đã thanh toán.
3. Kết quả sau khi thực hiện là hệ thống chuyển trạng thái kế hoạch giải ngân sang Hủy.

### Đảo hoặc điều chỉnh
1. Nhấn nút Set to Draft để đưa kế hoạch giải ngân về trạng thái dự thảo.
2. Nút này khả dụng khi tình trạng khác Hủy.
3. Kết quả sau khi thực hiện là hệ thống cập nhật trạng thái dự thảo.

### Tính toán bổ sung
1. Nhấn nút Compute Refunds & Interests để tính toán các khoản hoàn và lãi.
2. Nút này khả dụng khi tình trạng khác dự thảo.
3. Kết quả sau khi thực hiện là hệ thống cập nhật số liệu hoàn và lãi.

### Xem bút toán
1. Nhấn nút Xem bút toán để xem các bút toán liên quan.
2. Nút này khả dụng khi số lượng bút toán sổ nhật ký bằng 0.
3. Kết quả sau khi thực hiện là hệ thống hiển thị danh sách bút toán.

## Kịch bản minh họa

Kịch bản này mô tả quy trình từ khi lập bản thảo đến khi xác nhận giải ngân thành công.

1. Người dùng tạo Kế hoạch Giải ngân với trạng thái Dự thảo.
2. Người dùng nhấn nút Confirm để xác nhận.
3. Hệ thống kiểm tra trạng thái của Hợp đồng vay. Nếu Hợp đồng vay không ở trạng thái Xác nhận, hệ thống báo lỗi và dừng xử lý.
4. Hệ thống thực thi các bước xác nhận mặc định.
5. Hệ thống thực hiện hành động tạo lại các dòng hoàn gốc.
6. Hệ thống tạo bản ghi trong Lịch sử đơn vay dựa trên dữ liệu từ Đơn vay.
7. Hệ thống cập nhật các dòng hoàn tiền (nếu có).
8. Hệ thống chuyển trạng thái Kế hoạch Giải ngân sang Xác nhận.
9. Hệ thống ghi nhận bút toán Nợ/Có dựa trên các trường cấu hình.
10. Hệ thống ghi lại nội dung vào Chatter.

Số liệu minh họa:
- Số tiền: 100.000.000
- Giá trị Đã nhận: 40.000.000
- Tổng Số tiền phải trả của các dòng hoàn tiền: 10.000.000
- Cần Nhận (hệ thống tự điền): 60.000.000
- Cần Hoàn gốc (hệ thống tự điền): 10.000.000

### Kịch bản hủy Kế hoạch Giải ngân

Kịch bản này mô tả quy trình hủy một Kế hoạch Giải ngân chưa được thanh toán hoặc hoàn gốc.

1. Người dùng tạo Kế hoạch Giải ngân với trạng thái Dự thảo.
2. Người dùng nhấn nút Cancel để hủy.
3. Hệ thống kiểm tra các điều kiện sau:
   - Nếu Kế hoạch Giải ngân đang ở trạng thái Đã thanh toán, hệ thống báo lỗi.
   - Nếu Kế hoạch Giải ngân đang ở trạng thái Đã Hoàn Gốc, hệ thống báo lỗi.
   - Nếu bất kỳ thanh toán nào liên quan đến Kế hoạch Giải ngân không ở trạng thái Dự thảo hoặc Đã Huỷ, hệ thống báo lỗi.
4. Hệ thống chuyển các thanh toán liên quan đang ở trạng thái Đã Huỷ về trạng thái Dự thảo.
5. Hệ thống xóa các thanh toán liên quan đang ở trạng thái Đã Huỷ.
6. Hệ thống cập nhật trạng thái Kế hoạch Giải ngân thành Huỷ.
7. Hệ thống xóa bỏ dữ liệu ngày xác nhận.
8. Hệ thống ghi nhận bút toán Nợ/Có dựa trên các trường cấu hình.
9. Hệ thống sinh chứng từ ở trạng thái chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (15 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tình trạng | State | - Draft: the disbursement is just a draft for reviews before confirmation - Confirmed: the disbursement is confirmed but no payment is made - Paid: the disbursement is paid and encoded into the accounting system with a journal entry. - Cancelled: This disbursement was cancelled. | Tùy chỉnh Xboss |
| Tài khoản khoản vay | Loan Account | - | Tùy chỉnh Xboss |
| Promissory Note No. | Promissory Note No. | The promissory note number according to the bank's actual. | Tùy chỉnh Xboss |
| Ngày Hoàn gốc | Refund Date | The date on which this loan amount is expected to be refunded. If not specified, the contract end date will be proposed. | Tùy chỉnh Xboss |
| Ngày Hoàn Gốc Hoàn toàn | Fully Refunded Date | - | Tùy chỉnh Xboss |
| Sổ nhật ký | Journal | - | Tùy chỉnh Xboss |
| Giá trị Đã nhận | Received Amount | The actual amount that have been paid for this disbursement. | Tùy chỉnh Xboss |
| Cần Nhận | To-Receive Amount | - | Tùy chỉnh Xboss |
| Cần Hoàn gốc | To-Refund Amount | - | Tùy chỉnh Xboss |
| Thanh toán | Payments | - | Tùy chỉnh Xboss |
| Bút toán Sổ nhật ký | Journal Entries | - | Tùy chỉnh Xboss |
| SL Bút toán Sổ nhật ký | Journal Entries Count | - | Tùy chỉnh Xboss |
| Ngày lãi cuối | Last Interest Date | The technical field to store Date To value of the last Loan Interest line of this disbursement | Tùy chỉnh Xboss |
| Business Unit | Business Unit | - | Tùy chỉnh Xboss |
| Cost Center | Cost Center | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tình trạng | Người dùng nhập | - | - | Luôn sửa được |
| Tài khoản khoản vay | Hệ thống điền | - | - | Không sửa tay |
| Promissory Note No. | Người dùng nhập | - | - | Luôn sửa được |
| Ngày Hoàn gốc | Người dùng nhập | - | - | Luôn sửa được |
| Ngày Hoàn Gốc Hoàn toàn | Tự tính | tự tính | - | Luôn sửa được |
| Sổ nhật ký | Người dùng nhập | - | - | Khóa khi Tình trạng khác draft |
| Giá trị Đã nhận | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Cần Nhận | Tự tính | tự tính từ Amount, Giá trị Đã nhận (có lưu) | - | Luôn sửa được |
| Cần Hoàn gốc | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Thanh toán | Người dùng nhập | - | - | Luôn sửa được |
| Bút toán Sổ nhật ký | Người dùng nhập | - | - | Luôn sửa được |
| SL Bút toán Sổ nhật ký | Tự tính | tự tính | - | Luôn sửa được |
| Ngày lãi cuối | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Business Unit | Hệ thống điền | - | - | Chỉ ở trạng thái draft |
| Cost Center | Hệ thống điền | - | - | Chỉ ở trạng thái draft |

### Trường lựa chọn

Giá trị của Tình trạng:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Đã Hoàn Gốc | Chứng từ đã được hoàn gốc |
| Huỷ | Chứng từ bị hủy bỏ |

## Giá trị tự động điền


Khi lưu (trường tính có lưu và giá trị gán thêm):
- Giá trị Đã nhận, Cần Nhận, Cần Hoàn gốc, Ngày lãi cuối

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Confirm | ẩn khi Tình trạng khác draft | - | Tùy chỉnh Xboss | có |
| Set to Draft | ẩn khi Tình trạng khác Huỷ | - | Tùy chỉnh Xboss | có |
| action_disbursement_register_wizard | ẩn khi Tình trạng khác confirmed | - | Tùy chỉnh Xboss | có |
| Compute Refunds & Interests | ẩn khi Tình trạng khác draft | - | Tùy chỉnh Xboss | có |
| Cancel | ẩn khi Tình trạng không thuộc (confirmed, paid) | - | Tùy chỉnh Xboss | có |
| action_view_moves | ẩn khi SL Bút toán Sổ nhật ký là 0 | - | Tùy chỉnh Xboss | có |

#### Confirm
- Kích hoạt: nút Confirm trên Kế hoạch Giải ngân
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Tình trạng khác Dự thảo.
- Các bước xử lý:
  1. Kiểm tra trạng thái hợp đồng liên quan. Nếu hợp đồng không ở trạng thái Xác nhận, hệ thống báo lỗi "You may not be able to confirm the disbursement '%s' while its contract (Ref.: %s) is not in Confirmed state."
  2. Thực thi các bước xác nhận mặc định của hệ thống.
  3. Thực hiện hành động tạo lại các dòng hoàn gốc.
  4. Tạo bản ghi lịch sử đơn vay cho từng bản ghi hiện tại.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: Tình trạng chuyển sang Xác nhận; sinh bản ghi lịch sử đơn vay; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: ghi chatter
- Hoàn tác: không hoàn tác được

#### Set to Draft
- Kích hoạt: nút Set to Draft trên Kế hoạch Giải ngân
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Tình trạng khác Huỷ.
- Các bước xử lý:
  1. Kiểm tra trạng thái của đơn hàng liên kết.
  2. Nếu đơn hàng liên kết ở trạng thái Huỷ, hệ thống báo "Cannot set this disbursement plan line to draft because it linked to the contract %s in the 'Cancelled' state"
  3. Thực hiện chuyển trạng thái về bản thảo.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trạng thái đổi thành bản thảo; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Cancel
- Kích hoạt: nút Cancel trên Kế hoạch Giải ngân
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Tình trạng không thuộc (confirmed, paid).
- Các bước xử lý:
  1. Kiểm tra nếu Kế hoạch Giải ngân đang ở trạng thái đã thanh toán (paid), hệ thống báo "You have to unreconcile all the payments related to the disbursement %s before cancellation"
  2. Kiểm tra nếu Kế hoạch Giải ngân đang ở trạng thái đã Hoàn Gốc (refunded), hệ thống báo "You may not be able to cancel the disbursement %s while it has been refunded already."
  3. Kiểm tra nếu bất kỳ thanh toán nào liên quan đến Kế hoạch Giải ngân không ở trạng thái Dự thảo (draft) hoặc Đã Huỷ (cancelled), hệ thống báo "You may not be able to cancel the disbursement %s while its payments status is neither Draft nor Cancelled. Please cancel those payments first"
  4. Chuyển các thanh toán liên quan đang ở trạng thái Đã Huỷ (cancelled) về trạng thái Dự thảo (draft)
  5. Xóa các thanh toán liên quan đang ở trạng thái Đã Huỷ (cancelled)
  6. Cập nhật trạng thái Kế hoạch Giải ngân thành Huỷ (cancelled)
  7. Xóa bỏ dữ liệu ngày xác nhận (date_confirmed)
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trạng thái đổi thành Huỷ (cancelled); sinh chứng từ ở trạng thái chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Xem bút toán trên Kế hoạch Giải ngân
- Ai được chạy: không có. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: SL Bút toán Sổ nhật ký là 0. Thiếu thì hệ thống báo chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống lấy danh sách các bút toán liên quan đến Kế hoạch Giải ngân.
  2. Hệ thống xác định hành động hiển thị dựa trên số lượng bút toán:
     - Nếu có nhiều hơn 1 bút toán, hệ thống lọc và hiển thị danh sách các bút toán này.
     - Nếu chỉ có 1 bút toán, hệ thống hiển thị giao diện biểu mẫu của bút toán đó.
- Dữ liệu tự lấy: không có
- Kết quả: hiển thị giao diện danh sách hoặc biểu mẫu bút toán; chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Compute Refunds & Interests
- Kích hoạt: nút Compute Refunds & Interests trên Kế hoạch Giải ngân
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Tình trạng khác Dự thảo.
- Các bước xử lý:
  1. Hệ thống kiểm tra tham số `regenerate` trong ngữ cảnh để xóa các dòng Hoàn gốc ở trạng thái Dự thảo hiện có.
  2. Hệ thống xác định loại dòng dữ liệu cho Hoàn gốc và Lãi.
  3. Hệ thống lọc các bản ghi có số tiền hoàn gốc khác 0.
  4. Hệ thống xác định số lượng lần hoàn gốc.
  5. Nếu phương thức hoàn gốc chính là Số lần:
    - Hệ thống tính toán số tiền cho mỗi lần hoàn gốc dựa trên tổng số tiền hoàn gốc chia cho số lần.
    - Hệ thống xác định ngày bắt đầu hoàn gốc.
    - Hệ thống tạo các dòng Hoàn gốc với số tiền tương ứng và ngày bắt đầu cho mỗi lần.
    - Hệ thống điều chỉnh số tiền cho lần hoàn gốc cuối cùng để đảm bảo tổng số tiền chính xác.
    - Ngày bắt đầu của mỗi lần tiếp theo được cộng thêm theo chu kỳ của phương thức hoàn gốc chính.
  6. Nếu phương thức hoàn gốc chính là Kết thúc hợp đồng:
    - Hệ thống tạo dòng Hoàn gốc với số tiền và ngày kết thúc hợp đồng.
  7. Hệ thống thực hiện tính toán các dòng Lãi.
- Dữ liệu tự lấy: các dòng Hoàn gốc lấy từ các trường cấu hình và dữ liệu trên Kế hoạch Giải ngân
- Kết quả: sinh các dòng Hoàn gốc; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Đăng ký thanh toán giải ngân trên Kế hoạch Giải ngân
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Tình trạng khác Đã Xác nhận.
- Các bước xử lý:
  1. Hệ thống lọc các bản ghi có Tình trạng là Đã Xác nhận.
  2. Hệ thống lấy ID của các bản ghi này để đưa vào ngữ cảnh mặc định của cửa sổ hành động.
  3. Hệ thống mở cửa sổ hành động thanh toán giải ngân với danh sách bản ghi đã chọn.
  4. Hệ thống báo lỗi "The method `_get_disbursement_payment_action_xml_id()` has not been implemented for the model '%s' yet" nếu hàm lấy ID hành động chưa được cài đặt. [Code]
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

Ngày Hoàn Gốc Hoàn toàn
Không có.

Ngày lãi cuối
Hệ thống lấy ngày từ trường Ngày đến của bản ghi lãi cuối cùng.
Nếu không có bản ghi lãi cuối, trường này hiển thị giá trị trống. [Code]

SL Bút toán Sổ nhật ký
Hệ thống đếm số lượng bản ghi liên quan đến chứng từ này. [Code]

Giá trị Đã nhận
Hệ thống tính tổng số tiền khớp từ các bản ghi khớp thanh toán. [Code]

Cần Nhận
Công thức: Cần Nhận = Số tiền - Giá trị Đã nhận.
Hệ thống lấy Số tiền từ trường Số tiền của chứng từ. [Code]

Cần Hoàn gốc
Công thức: Cần Hoàn gốc = Tổng số tiền phải trả của các dòng hoàn tiền.
Trường hợp biên: Nếu không có dòng hoàn tiền nào, hệ thống lấy giá trị từ trường Số tiền của chứng từ. [Code]

Ví dụ minh họa
Số liệu minh họa:
- Số tiền: 100.000.000
- Giá trị Đã nhận: 40.000.000
- Các dòng hoàn tiền có tổng Số tiền phải trả là: 10.000.000

Kết quả tính toán:
- Cần Nhận: 60.000.000
- Cần Hoàn gốc: 10.000.000

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Amount, Order id, Tình trạng | "You must not have total disbursement amount that is greater that the contract's loan amount (%s). You were trying to add %s to make the total disbursement amount %s." | [?] |
| Bấm nút Confirm | "You may not be able to confirm the disbursement '%s' while its contract (Ref.: %s) is not in Confirmed state." | [?] |
| Bấm nút Set to Draft | "Cannot set this disbursement plan line to draft because it linked to the contract %s in the 'Cancelled' state" | [?] |
| Bấm nút Cancel | "You have to unreconcile all the payments related to the disbursement %s before cancellation" | [?] |
| Bấm nút Cancel | "You may not be able to cancel the disbursement %s while it has been refunded already." | [?] |
| Bấm nút Cancel | "You may not be able to cancel the disbursement %s while its payments status is neither Draft nor Cancelled. Please cancel those payments first" | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Tài khoản khoản vay | Mọi trạng thái | Không sửa tay |
| Sổ nhật ký | Khác với dự thảo | Khóa |
| Business Unit | Dự thảo | Cho phép sửa |
| Cost Center | Dự thảo | Cho phép sửa |

Chi tiết điều kiện chỉnh sửa và xóa:

*   Thêm/Xóa: Hệ thống kiểm tra tổng số tiền giải ngân. Tổng số tiền giải ngân không được lớn hơn số tiền cho vay của hợp đồng.
*   Xóa chứng từ: Khi thực hiện xóa chứng từ, hệ thống sẽ xóa các dòng hoàn gốc và các dòng lãi liên quan.

> **Lưu ý:** Hệ thống hiển thị thông báo lỗi khi người dùng cố gắng thêm số tiền giải ngân khiến tổng số tiền vượt quá hạn mức cho phép của hợp đồng.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

không có

## Liên kết phân hệ khác

Mức tin cậy: [Code]

### Liên kết phân hệ khác

Khi xác nhận Kế hoạch Giải ngân, hệ thống tự động tạo mới chứng từ trong Lịch sử đơn vay.

Hệ thống kiểm tra trạng thái của Hợp đồng vay trước khi thực hiện. Nếu Hợp đồng vay không ở trạng thái Đã xác nhận, hệ thống báo lỗi và không cho phép xác nhận Kế hoạch Giải ngân.

Hệ thống thực hiện các bước sau khi xác nhận:
1. Kiểm tra trạng thái Hợp đồng vay.
2. Thực hiện các logic xác nhận mặc định của hệ thống.
3. Tạo mới bản ghi trong Lịch sử đơn vay dựa trên dữ liệu chuẩn bị từ Đơn vay.
4. Cập nhật các dòng hoàn tiền (nếu có).

> **Lưu ý:** Việc tạo bản ghi trong **Lịch sử đơn vay** phụ thuộc vào dữ liệu được chuẩn bị từ **Đơn vay**.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| (không có dòng quyền riêng cho model này) | - | - | - | - |

Mức tin cậy: [?]

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn vì hệ thống không có trường công ty và không có quy tắc lọc theo công ty [?]. Quyền truy cập được gộp từ quyền mẫu dữ liệu và quyền nhóm; các quy tắc toàn cục phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong số đó. Các trường, nút và menu được ẩn hoặc hiển thị dựa trên nhóm người dùng. Hệ thống có chức năng chạy vượt phân quyền cho các tác vụ hệ thống. Vai trò cụ thể của người dùng chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-096 | Hệ thống đang sử dụng tham chiếu cứng đến giao diện mẫu của Odoo chuẩn để hiển thị chứng từ kế toán. Việc thiết lập này đảm bảo giao diện hiển thị đúng chuẩn của hệ thống kế toán. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/abstract_loan_disbursement.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là cách xử lý để đảm bảo hiển thị đúng giao diện chuẩn của O quy trình kế toán. |
| HT-KT-097 | Trường Thanh toán không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/abstract_loan_disbursement.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho mục đích kỹ thuật hoặc tính toán nội bộ. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/abstract_loan_disbursement.md](../../_tech/ke_toan_tai_chinh/abstract_loan_disbursement.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
