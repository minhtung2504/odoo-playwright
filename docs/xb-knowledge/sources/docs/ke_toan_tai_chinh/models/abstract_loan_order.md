---
title: Hợp đồng Vay Trừu tượng
linh_vuc: Tài chính – Vay & cho vay
loai: chung_tu
model: abstract.loan.order
do_tin_cay: Code+View
cap_nhat: 2026-11-26
---
# Hợp đồng Vay Trừu tượng

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-26 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Hợp đồng Vay Trừu tượng
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Dự thảo -> Xác nhận -> Hoàn thành / Đã hủy
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Confirm, Register Disbursement, Xem hóa đơn, Mark as Done, Cancel, Set to Draft, Xem các dòng hoàn tiền, Xem các dòng lãi, Xem các khoản thanh toán, Xem các bút toán, Reconciled entries, Compute
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): Kế toán, Kho, Dự án, Lương

## Hỏi đáp nhanh

#### Hợp đồng Vay Trừu tượng: Nút Confirm có tác dụng gì?
Cách hỏi khác: Nút Xác nhận; Xác nhận hợp đồng
Nút này cập nhật Tình trạng thành Xác nhận, tính toán lại dữ liệu dòng, xác nhận các dòng giải ngân và tạo lịch sử đơn vay. Điều kiện thực hiện là hợp đồng phải ở trạng thái Dự thảo. Xem mục Confirm.

#### Hợp đồng Vay Trừu tượng: Tại sao không thể bấm nút Mark as Done?
Cách hỏi khác: Lỗi khi đánh dấu hoàn thành; Không thể hoàn thành hợp đồng
Hệ thống không cho phép thực hiện nếu hợp đồng còn dòng Giải ngân, dòng Hoàn tiền hoặc dòng Lãi vay ở trạng thái Xác nhận. Ngoài ra, hệ thống yêu cầu các hóa đơn liên quan phải ở trạng thái Đã ghi sổ. Xem mục Mark as Done.

#### Hợp đồng Vay Trừu tượng: Làm thế nào để hủy hợp đồng?
Cách hỏi khác: Hủy hợp đồng; Hủy bỏ hợp đồng
Hệ thống cập nhật trạng thái hợp đồng thành Đã hủy, đồng thời hủy các dòng giải ngân, xóa các dòng hoàn tiền và xóa các dòng lãi suất. Điều kiện thực hiện là hợp đồng phải ở trạng thái khác Xác nhận và chưa có dữ liệu thanh toán giải ngân. Xem mục Cancel.

#### Hợp đồng Vay Trừu tượng: Nút Register Disbursement dùng để làm gì?
Cách hỏi khác: Đăng ký giải ngân; Nút giải ngân
Nút này thực hiện đăng ký giải ngân cho hợp đồng. Điều kiện thực hiện là hợp đồng phải có Tình trạng khác Xác nhận hoặc Chờ nhận ≤ 0. Xem mục Đăng ký giải ngân.

#### Hợp đồng Vay Trừu tượng: Làm thế nào để xem các bút toán đã đối chiếu?
Cách hỏi khác: Xem bút toán đối chiếu; Xem Reconciled entries
Hệ thống hiển thị các bút toán đã đối chiếu. Điều kiện thực hiện là Số lượng Bút toán Sổ nhật ký phải bằng 0. Xem mục Xem các bút toán đã đối chiếu.

#### Hợp đồng Vay Trừu tượng: Tại sao không thể lập hóa đơn?
Cách hỏi khác: Lỗi lập hóa đơn; Không lập được hóa đơn
Hệ thống báo lỗi nếu không tìm thấy dòng lãi suất nào ở trạng thái Xác nhận. Điều kiện thực hiện là hợp đồng phải có Tình trạng khác Xác nhận hoặc Tình trạng hoá đơn khác Chờ hoá đơn. Xem mục Lập hóa đơn.

#### Hợp đồng Vay Trừu tượng: Làm thế nào để xem danh sách dòng hoàn tiền?
Cách hỏi khác: Xem dòng hoàn tiền; Xem danh sách hoàn tiền
Hệ thống hiển thị danh sách các dòng hoàn tiền nếu số lượng dòng hoàn tiền lớn hơn 1. Điều kiện thực hiện là Số lượng Khoản Giải ngân phải bằng 0. Xem mục Xem danh sách dòng hoàn tiền.

#### Hợp đồng Vay Trừu tượng: Hệ thống tự động lấy dữ liệu gì khi nhấn nút Xem danh sách dòng hoàn tiền?
Cách hỏi khác: Dữ liệu tự lấy cho nút Xem danh sách dòng hoàn tiền; nút Xem danh sách dòng hoàn tiền lấy dữ liệu từ đâu
Xem mục Xem danh sách dòng hoàn tiền.
Hệ thống xác định số lượng dòng hoàn tiền hiện có. Điều kiện để thực hiện là SL Khoản Giải ngân phải bằng 0.

#### H hợp đồng Vay Trừu tượng: Khi nhấn nút Confirm, hệ thống sẽ thực hiện những gì?
Cách hỏi khác: Nút Confirm làm gì; quy trình khi nhấn xác nhận
Xem mục Confirm.
Hệ thống kiểm tra phân bổ phân tích, tính toán lại dữ liệu dòng, cập nhật Tình trạng thành Xác nhận, xác nhận các dòng giải ngân và tạo lịch sử đơn vay. Hệ thống ghi chatter và tạo chứng từ lịch sử đơn vay.

#### Hợp đồng Vay Trừu tượng: Việc hủy hợp đồng sẽ ảnh hưởng thế nào đến các dòng giải ngân và lãi suất?
Cách hỏi khác: Hủy hợp đồng thì sao; tác động của nút Cancel
Xem mục Cancel.
Hệ thống hủy các dòng giải ngân, xóa các dòng hoàn tiền và xóa các dòng lãi suất. Trạng thái hợp đồng chuyển sang Đã hủy.

#### Hợp đồng Vay Trừu tượng: Hệ thống có liên kết với phân hệ nào khi thực hiện các thao tác trên hợp đồng?
Cách hỏi khác: Liên kết với kế toán hay kho; các phân hệ liên quan
Xem mục Liên kết phân hệ khác.
Hệ thống tạo chứng từ chi dựa trên cấu hình của loại khoản vay và tạo bản ghi trong lịch sử đơn vay. Các hành động liên kết với các phân hệ khác như kế toán, kho, dự án, lương chưa được xác định [?].

#### Hợp đồng Vay Trừu tượng: Làm thế nào để xem các bút toán đã đối chiếu?
Cách hỏi khác: Xem bút toán đã đối chiếu ở đâu; nút Reconciled entries
Xem mục Reconciled entries.
Hệ thống lấy danh sách các bút toán từ các dòng chi trả và các dòng hoàn tiền của hợp đồng sau đó mở giao diện đối chiếu. Điều kiện là SL Bút toán Sổ nhật ký phải bằng 0.

#### Hợp đồng Vay Trừu tượng: Quyền thực hiện nút Set to Draft?
Cách hỏi khác: Ai được phép đưa về bản thảo; quyền thực hiện nút Set to Draft
Xem mục Set to Draft.
Chưa đủ dữ liệu trong tài liệu.

## Cấu hình trước khi dùng

Mở chứng từ tại menu Kế toán ‣ Cấu hình ‣ Thiết lập.

Các danh mục cần khai báo trước bao gồm:
- Vị trí tài khoản thuế
- Đối tác
- Tiền tệ
- Kiểu Lãi suất
- Kiểu Lãi suất của Nợ Quá hạn
- Sản phẩm Lãi
- Điều khoản thanh toán lãi vay
- Công ty
- Sổ nhật ký
- Tài khoản khoản vay
- Người phụ trách
- Business Unit
- Cost Center

Không có tham số cần bật.

Không có cách cấp số chứng từ.

## Quy trình

Dự thảo -> Xác nhận -> Hoàn thành / Đã hủy

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Dự thảo | Xác nhận | Confirm | - | Tình trạng khác Dự thảo |
| Dự thảo | Xác nhận | Compute | no one | Tình trạng khác Dự thảo |
| Dự thảo | Dự thảo | Set to Draft | - | Tình trạng khác Đã hủy |
| Dự thảo | Xác nhận | Register Disbursement | - | Tình trạng khác Xác nhận hoặc Chờ nhận ≤ 0 |
| Dự thảo | Xác nhận | Tạo hóa đơn | - | Tình trạng khác Xác nhận hoặc Tình trạng hoá đơn khác Chờ hoá đơn |
| Xác nhận | Hoàn thành | Mark as Done | - | Tình trạng khác Xác nhận |
| Xác nhận | Đã hủy | Cancel | - | Tình trạng khác Xác nhận |
| Dự thảo | Xác nhận | Xem dòng hoàn tiền | - | SL Khoản Giải ngân là 0 |
| Dự thảo | Xác nhận | Xem dòng lãi | - | luôn |
| Dự thảo | Xác nhận | Xem thanh toán | - | Number of Payments là 0 |
| Dự thảo | Xác nhận | Xem bút toán | - | SL Bút toán Sổ nhật ký là 0 |
| Dự thảo | Xác nhận | Reconciled entries | - | SL Bút toán Sổ nhật ký là 0 |
| Dự thảo | Xác nhận | Xem hóa đơn | - | SL Hóa đơn là 0 hoặc Tình trạng khác Xác nhận |

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Xác nhận
1. Chọn hợp đồng vay có Tình trạng khác Dự thảo.
2. Nhấn nút Confirm.
3. Hệ thống chuyển trạng thái hợp đồng sang Xác nhận.

### Đăng ký giải ngân
1. Chọn hợp đồng vay có Tình trạng khác Xác nhận hoặc Chờ nhận ≤ 0.
2. Nhấn nút Register Disbursement.
3. Hệ thống thực hiện đăng ký giải ngân.

### Xem hóa đơn
1. Chọn hợp đồng vay có Tình trạng khác Xác nhận hoặc Tình trạng hoá đơn khác Chờ hoá đơn.
2. Nhấn nút Xem hóa đơn.
3. Hệ thống hiển thị thông tin hóa đơn.

### Đánh dấu hoàn thành
1. Chọn hợp đồng vay có Tình trạng khác Xác nhận.
2. Nhấn nút Mark as Done.
3. Hệ thống cập nhật trạng thái hoàn thành.

### Hủy hợp đồng
1. Chọn hợp đồng vay có Tình trạng khác Xác nhận.
2. Nhấn nút Cancel.
3. Hệ thống chuyển trạng thái hợp đồng sang Đã hủy.

### Đưa về bản thảo
1. Chọn hợp đồng vay có Tình trạng khác Đã hủy.
2. Nhấn nút Set to Draft.
3. Hệ thống chuyển trạng thái hợp đồng về Dự thảo.

### Xem các dòng hoàn tiền
1. Chọn hợp đồng vay có SL Khoản Giải ngân là 0.
2. Nhấn nút Xem các dòng hoàn tiền.
3. Hệ thống hiển thị danh sách các dòng hoàn tiền.

### Xem các dòng lãi
1. Nhấn nút Xem các dòng lãi.
2. Hệ thống hiển thị danh sách các dòng lãi.

### Xem các khoản thanh toán
1. Chọn hợp đồng vay có Number of Payments là 0.
2. Nhấn nút Xem các khoản thanh toán.
3. Hệ thống hiển thị danh sách các khoản thanh toán.

### Xem các bút toán
1. Chọn hợp đồng vay có SL Bút toán Sổ nhật ký là 0.
2. Nhấn nút Xem các bút toán.
3. Hệ thống hiển thị danh sách các bút toán.

### Xem các bút toán đã đối chiếu
1. Chọn hợp đồng vay có SL Bút toán Sổ nhật ký là 0.
2. Nhấn nút Reconciled entries.
3. Hệ thống hiển thị các bút toán đã đối chiếu.

### Xem hóa đơn
1. Chọn hợp đồng vay có SL Hóa đơn là 0 hoặc Tình trạng khác Xác nhận.
2. Nhấn nút Xem hóa đơn.
3. Hệ thống hiển thị thông tin hóa đơn.

### Tính toán
1. Chọn hợp đồng vay có Tình trạng khác Dự thảo.
2. Nhấn nút Compute.
3. Hệ thống thực hiện tính toán. [Code]

## Kịch bản minh họa

Mức tin cậy: [Code]

### Xác nhận hợp đồng và phát sinh khoản chi

Kịch bản này mô tả quy trình từ khi hợp đồng ở trạng thái Dự thảo cho đến khi được Xác nhận và phát sinh khoản chi.

1. Người dùng tạo Hợp đồng Vay Trừu tượng với trạng thái Dự thảo.
2. Người dùng nhấn nút Xác nhận.
3. Hệ thống kiểm tra phân bổ phân tích và tính toán lại dữ liệu dòng.
4. Hệ thống cập nhật Tình trạng thành Xác nhận.
5. Hệ thống xác nhận các dòng giải ngân và tạo lịch sử đơn vay.
6. Hệ thống ghi nhận bút toán Nợ/Có dựa trên các trường cấu hình tương ứng [Code].

Kết quả:
- Tình trạng hợp đồng chuyển sang Xác nhận.
- Hệ thống sinh chứng từ lịch sử đơn vay.
- Hệ thống phát sinh khoản chi dựa trên cấu hình của loại khoản vay.

Số liệu minh họa:
- Số tiền giải ngân: 100.000.000 VNĐ.
- Bút toán: Hệ thống ghi nhận Nợ/Có dựa trên các trường cấu hình tương ứng.

### Lập hóa đơn cho hợp đồng đã xác nhận

Kịch bản này mô tả việc lập hóa đơn cho các dòng lãi suất sau khi hợp đồng đã được Xác nhận.

1. Người dùng đảm bảo hợp đồng ở trạng thái Xác nhận và các dòng lãi suất có trạng thái Xác nhận.
2. Người dùng nhấn nút Lập hóa đơn.
3. Hệ thống kiểm tra các dòng lãi suất có trạng thái Xác nhận.
4. Hệ thống mở cửa sổ wizard để chọn các dòng lãi suất cần lập hóa đơn.
5. Hệ thống mở giao diện lập hóa đơn với danh sách dòng lãi suất đã chọn.
6. Hệ thống ghi nhận bút toán Nợ/Có dựa trên các trường cấu hình tương ứng [Code].

Kết quả:
- Hệ thống hiển thị giao diện lập hóa đơn với các dòng lãi suất đã chọn.
- Hệ thống ghi nhận bút toán Nợ/Có dựa trên các trường cấu hình tương ứng.

> **Lưu ý:** Nếu không có dòng lãi suất ở trạng thái Xác nhận, hệ thống sẽ báo lỗi và yêu cầu xác nhận các dòng lãi suất trước khi lập hóa đơn.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (45 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Vị trí tài khoản thuế | Fiscal Position | Điều chỉnh thuế và tài khoản cho khách hàng hoặc đơn hàng cụ thể. | Tùy chỉnh Xboss |
| Tình trạng | Status | Hiển thị trạng thái hiện tại của bản ghi. | Tùy chỉnh Xboss |
| Tên | Name | Tên của bản ghi. | Tùy chỉnh Xboss |
| Đối tác | Loan Partner | Liên kết với đối tác liên quan. | Tùy chỉnh Xboss |
| Tiền tệ | Currency Id | Chọn đơn vị tiền tệ cho bản ghi. | Tùy chỉnh Xboss |
| Số tiền khoản vay | Loan Amount | Số tiền của khoản vay. | Tùy chỉnh Xboss |
| Ngày Xác nhận | Confirmation Date | Ngày xác nhận đơn hàng. | Tùy chỉnh Xboss |
| Ngày Kết thúc | Contract End | Ngày hết hạn của hợp đồng. | Tùy chỉnh Xboss |
| Thời hạn | Loan Duration | Thời hạn của hợp đồng vay. | Tùy chỉnh Xboss |
| Contract No. | Contract No. | Số hợp đồng theo thực tế của ngân hàng. | Tùy chỉnh Xboss |
| Phương thức Giải ngân | Disbursement Method | Chọn cách thức giải ngân cho khoản vay. | Tùy chỉnh Xboss |
| Ngày bắt đầu | Start Date | Ngày bắt đầu giải ngân lần đầu. | Tùy chỉnh Xboss |
| Số lần Giải ngân | Disbursements Number | Số lần giải ngân. | Tùy chỉnh Xboss |
| Số tháng chu kỳ giải ngân | Disbursement Period Months | Số tháng chu kỳ giải ngân. | Tùy chỉnh Xboss |
| Ngày kết thúc | End Date | Ngày kết thúc giải ngân. | Tùy chỉnh Xboss |
| Phương thức Hoàn gốc | Refund Method | Chọn phương thức hoàn gốc. | Tùy chỉnh Xboss |
| Ngày Bắt đầu Hoàn Gốc | Refund Start Date | Ngày bắt đầu hoàn gốc. | Tùy chỉnh Xboss |
| Số lần Hoàn Gốc | Refund Numbers | Số lần hoàn gốc. | Tùy chỉnh Xboss |
| Số tháng chu kỳ hoàn gốc | Refund Period Months | Số tháng chu kỳ hoàn gốc. | Tùy chỉnh Xboss |
| Kiểu Lãi suất | Interest Rate Type | Kiểu lãi suất áp dụng trong thời hạn vay. | Tùy chỉnh Xboss |
| Kiểu Lãi suất của Nợ Quá hạn | Expired Loan's Interest Rate Type | Kiểu lãi suất áp dụng sau khi quá hạn. | Tùy chỉnh Xboss |
| Sản phẩm Lãi | Interest Product | Sản phẩm cung cấp dịch vụ cho việc lập hóa đơn lãi. | Tùy chỉnh Xboss |
| Thanh toán Lãi | Interest Cycle | Chọn chu kỳ tính lãi. | Tùy chỉnh Xboss |
| Ngày đầu kỳ | Period Start Day | Ngày bắt đầu của chu kỳ tính lãi. | Tùy chỉnh Xboss |
| Gồm cả Ngày giải Ngân | Include Disbursement Date | Tính lãi bao gồm cả ngày giải ngân. | Tùy chỉnh Xboss |
| Gồm cả Ngày Hoàn Gốc | Include Refund Date | Tính lãi bao gồm cả ngày hoàn gốc. | Tùy chỉnh Xboss |
| Điều khoản thanh toán lãi vay | Interest Payment Terms | Điều khoản thanh toán lãi vay. | Tùy chỉnh Xboss |
| Ngày đến Hạn | Due Day | Ngày đến hạn tính từ ngày cuối chu kỳ. | Tùy chỉnh Xboss |
| Hoá đơn | Invoices | Danh sách hóa đơn liên quan. | Tùy chỉnh Xboss |
| SL Hóa đơn | Invoices Count | Số lượng hóa đơn. | Tùy chỉnh Xboss |
| Điều khoản và Điều kiện | Terms and Conditions | Các điều khoản và điều kiện. | Tùy chỉnh Xboss |
| Công ty | Company | Liên kết với công ty. | Tùy chỉnh Xboss |
| Sổ nhật ký | Journal | Chọn sổ nhật ký. | Tùy chỉnh Xboss |
| Tài khoản khoản vay | Loan Account | Tài khoản cho khoản vay. | Tùy chỉnh Xboss |
| SL Khoản Giải ngân | Disbursements Count | Số lượng khoản giải ngân. | Tùy chỉnh Xboss |
| Đã nhận | Received | Số tiền đã nhận. | Tùy chỉnh Xboss |
| Chờ nhận | To-Receive | Số tiền còn chờ nhận. | Tùy chỉnh Xboss |
| Đã Hoàn Gốc | Refunded | Số tiền đã hoàn gốc. | Tùy chỉnh Xboss |
| Người phụ trách | Responsible | Người phụ trách bản ghi. | Tùy chỉnh Xboss |
| Thuế | Taxes | Các loại thuế áp dụng khi lập hóa đơn lãi. | Tùy chỉnh Xboss |
| SL Bút toán Sổ nhật ký | Journal Entries Count | Số lượng bút toán trong sổ nhật ký. | Tùy chỉnh Xboss |
| Tình trạng hoá đơn | Invoice Status | Trạng thái hiện tại của hóa đơn. | Tùy chỉnh Xboss |
| Number of Payments | Number of Payments | - | Tùy chỉnh Xboss |
| Business Unit | Business Unit | Đơn vị kinh doanh quản lý hóa đơn. | Tùy chỉnh Xboss |
| Cost Center | Cost Center | Trung tâm chi phí của hóa đơn. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Vị trí tài khoản thuế | Tự tính | tự tính từ Đối tác, Công ty (có lưu) | - | Luôn sửa được |
| Tình trạng | Người dùng nhập | mặc định Dự thảo | Luôn bắt buộc | Luôn sửa được |
| Tên | Hệ thống điền | mặc định / | Luôn bắt buộc | Không sửa tay |
| Đối tác | Người dùng nhập | - | Luôn bắt buộc | Khóa khi Tình trạng khác Dự thảo hoặc Tình trạng thuộc [Đã hủy, Xác nhận, Hoàn thành] |
| Tiền tệ | Tự tính | mặc định tính lúc tạo mới [Code]; tự tính từ Sổ nhật ký, Công ty (có lưu) | Luôn bắt buộc | Khóa khi Tình trạng khác Dự thảo hoặc Tình trạng thuộc [Đã hủy, Xác nhận, Hoàn thành] |
| Số tiền khoản vay | Người dùng nhập | - | Luôn bắt buộc | Khóa khi Tình trạng khác Dự thảo hoặc Tình trạng thuộc [Đã hủy, Xác nhận, Hoàn thành] |
| Ngày Xác nhận | Người dùng nhập | mặc định fields.Date.today | Luôn bắt buộc | Khóa khi Tình trạng khác Dự thảo hoặc Tình trạng thuộc [Đã hủy, Xác nhận, Hoàn thành] |
| Ngày Kết thúc | Tự tính | tự tính từ Ngày bắt đầu, Ngày Xác nhận (có lưu) | Luôn bắt buộc | Khóa khi Tình trạng khác Dự thảo hoặc Tình trạng thuộc [Đã hủy, Xác nhận, Hoàn thành] |
| Thời hạn | Tự tính | tự tính từ Ngày Xác nhận, Ngày Kết thúc (có lưu) | - | Luôn sửa được |
| Contract No. | Người dùng nhập | - | - | Luôn sửa được |
| Phương thức Giải ngân | Người dùng nhập | mặc định Theo Số lần | Luôn bắt buộc | Khóa khi Tình trạng khác Dự thảo |
| Ngày bắt đầu | Tự tính | tự tính từ Ngày kết thúc, Phương thức Giải ngân, Số lần Giải ngân, Số tháng chu kỳ giải ngân (có lưu) | Khi Phương thức Giải ngân khác Theo yêu cầu | Khóa khi Phương thức Giải ngân là Ngày kết thúc hoặc Tình trạng khác Dự thảo |
| Số lần Giải ngân | Người dùng nhập | mặc định 1 | Luôn bắt buộc | Khóa khi Tình trạng khác Dự thảo |
| Số tháng chu kỳ giải ngân | Người dùng nhập | mặc định 1 | Luôn bắt buộc | Khóa khi Tình trạng khác Dự thảo |
| Ngày kết thúc | Người dùng nhập | - | Khi Phương thức Giải ngân là Ngày kết thúc | Khóa khi Tình trạng khác Dự thảo |
| Phương thức Hoàn gốc | Người dùng nhập | mặc định Ngày kết thúc hợp đồng | Luôn bắt buộc | Khóa khi Tình trạng khác Dự thảo |
| Ngày Bắt đầu Hoàn Gốc | Tự tính | tự tính từ Phương thức Hoàn gốc, Số lần Hoàn Gốc, Số tháng chu kỳ hoàn gốc, Ngày Kết thúc (có lưu) | Khi Phương thức Hoàn gốc là Theo Số lần | Khóa khi Tình trạng khác Dự thảo |
| Số lần Hoàn Gốc | Người dùng nhập | mặc định 1 | Luôn bắt buộc | Khóa khi Tình trạng khác Dự thảo |
| Số tháng chu kỳ hoàn gốc | Người dùng nhập | mặc định 1 | Luôn bắt buộc | Khóa khi Tình trạng khác Dự thảo |
| Kiểu Lãi suất | Người dùng nhập | - | Luôn bắt buộc | Khóa khi Tình trạng khác Dự thảo hoặc Tình trạng thuộc [Đã hủy, Xác nhận, Hoàn thành] |
| Kiểu Lãi suất của Nợ Quá hạn | Người dùng nhập | - | Luôn bắt buộc | Khóa khi Tình trạng khác Dự thảo |
| Sản phẩm Lãi | Tự tính | mặc định tính lúc tạo mới [Code]; tự tính từ Kiểu Lãi suất (có lưu) | Luôn bắt buộc | Khóa khi Tình trạng khác Dự thảo |
| Thanh toán Lãi | Người dùng nhập | mặc định Hàng tháng | Luôn bắt buộc | Khóa khi Tình trạng khác Dự thảo |
| Ngày đầu kỳ | Người dùng nhập | mặc định 1 | Luôn bắt buộc | Khóa khi Tình trạng khác Dự thảo |
| Gồm cả Ngày giải Ngân | Người dùng nhập | - | - | Khóa khi Tình trạng khác Dự thảo |
| Gồm cả Ngày Hoàn Gốc | Người dùng nhập | mặc định True | - | Khóa khi Tình trạng khác Dự thảo |
| Điều khoản thanh toán lãi vay | Người dùng nhập | - | - | Luôn sửa được |
| Ngày đến Hạn | Người dùng nhập | mặc định 0 | - | Luôn sửa được |
| Hoá đơn | Tự tính | tự tính từ Interest line ids (có lưu) | - | Luôn sửa được |
| SL Hóa đơn | Tự tính | tự tính từ Hoá đơn (có lưu) | - | Luôn sửa được |
| Điều khoản và Điều kiện | Người dùng nhập | - | - | Luôn sửa được |
| Công ty | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Khóa khi Tình trạng thuộc [Đã hủy, Xác nhận, Hoàn thành] |
| Sổ nhật ký | Người dùng nhập | - | Luôn bắt buộc | Khóa khi Tình trạng khác Dự thảo |
| Tài khoản khoản vay | Người dùng nhập | - | Luôn bắt buộc | Khóa khi Tình trạng khác Dự thảo |
| SL Khoản Giải ngân | Người dùng nhập | - | - | Luôn sửa được |
| Đã nhận | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Chờ nhận | Tự tính | tự tính từ Đã nhận, Số tiền khoản vay (có lưu) | - | Luôn sửa được |
| Đã Hoàn Gốc | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Người phụ trách | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Thuế | Người dùng nhập | - | - | Luôn sửa được |
| SL Bút toán Sổ nhật ký | Tự tính | tự tính | - | Luôn sửa được |
| Tình trạng hoá đơn | Tự tính | tự tính từ Tình trạng, Interest line ids (có lưu) | - | Luôn sửa được |
| Number of Payments | Người dùng nhập | - | - | Luôn sửa được |
| Business Unit | Người dùng nhập | - | - | Khóa khi Tình trạng khác Dự thảo |
| Cost Center | Người dùng nhập | - | - | Khóa khi Tình trạng khác Dự thảo |

### Trường lựa chọn

Giá trị của Tình trạng:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Dự thảo | Chứng từ đang trong quá trình soạn thảo. |
| Xác nhận | Chứng từ đã được phê duyệt và xác nhận. |
| Hoàn thành | Chứng từ đã hoàn tất quy trình nghiệp vụ. |
| Đã hủy | Chứng từ không còn giá trị sử dụng. |

Giá trị của Phương thức Giải ngân:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Theo Số lần | Giải ngân theo số lần quy định. |
| Ngày kết thúc | Giải ngân dựa trên ngày kết thúc. |
| Theo yêu cầu | Giải ngân dựa trên yêu cầu của khách hàng. |

Giá trị của Phương thức Hoàn gốc:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Ngày kết thúc hợp đồng | Hoàn gốc dựa trên ngày kết thúc hợp đồng. |
| Theo Số lần | Giải ngân theo số lần quy định. |

Giá trị của Thanh toán Lãi:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Hàng tuần | Thanh toán lãi định kỳ hàng tuần. |
| Hàng tháng | - |
| Hàng quý | Thanh toán lãi định kỳ hàng quý. |
| 6 tháng 1 lần | Thanh toán lãi định kỳ 6 tháng một lần. |
| Thường niên | Thanh toán lãi định kỳ hàng năm. |

Giá trị của Tình trạng hoá đơn:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Không có gì để Xuất Hoá đơn | Không có dữ liệu để xuất hóa đơn. |
| Chờ hoá đơn | Chứng từ bị thiếu hóa đơn. |
| Đã xuất đủ Hoá đơn | Chứng từ đã được xuất hóa đơn đầy đủ. |

## Giá trị tự động điền

Lúc tạo mới:
- Tình trạng: mặc định Dự thảo
- Tên: mặc định /
- Tiền tệ: mặc định tính lúc tạo mới [Code]; tự tính từ Sổ nhật ký, Công ty (có lưu)
- Ngày Xác nhận: mặc định fields.Date.today
- Phương thức Giải ngân: mặc định Theo Số lần
- Số lần Giải ngân: mặc định 1
- Số tháng chu kỳ giải ngân: mặc định 1
- Phương thức Hoàn gốc: mặc định Ngày kết thúc hợp đồng
- Số lần Hoàn Gốc: mặc định 1
- Số tháng chu kỳ hoàn gốc: mặc định 1
- Sản phẩm Lãi: mặc định tính lúc tạo mới [Code]; tự tính từ Kiểu Lãi suất (có lưu)
- Thanh toán Lãi: mặc định Hàng tháng
- Ngày đầu kỳ: mặc định 1
- Gồm cả Ngày Hoàn Gốc: mặc định True
- Ngày đến Hạn: mặc định 0
- Công ty: mặc định tính lúc tạo mới [Code]
- Người phụ trách: mặc định tính lúc tạo mới [Code]

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Tiền tệ, Sản phẩm Lãi, Vị trí tài khoản thuế, Ngày Kết thúc, Thời hạn, Ngày bắt đầu, Ngày Bắt đầu Hoàn Gốc, Hoá đơn, SL Hóa đơn, Đã nhận, Chờ nhận, Đã Hoàn Gốc, Tình trạng hoá đơn

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Confirm | ẩn khi Tình trạng khác Dự thảo | - | Tùy chỉnh Xboss | có |
| Compute | ẩn khi Tình trạng khác Dự thảo | no one | Tùy chỉnh Xboss | chưa lập |
| Set to Draft | ẩn khi Tình trạng khác Đã hủy | - | Tùy chỉnh Xboss | có |
| Register Disbursement | ẩn khi Tình trạng khác Xác nhận hoặc Chờ nhận ≤ 0 | - | Tùy chỉnh Xboss | chưa lập |
| action_invoice | ẩn khi Tình trạng khác Xác nhận hoặc Tình trạng hoá đơn khác Chờ hoá đơn | - | Tùy chỉnh Xboss | có |
| Mark as Done | ẩn khi Tình trạng khác Xác nhận | - | Tùy chỉnh Xboss | có |
| Cancel | ẩn khi Tình trạng khác Xác nhận | - | Tùy chỉnh Xboss | có |
| action_view_refund_lines | ẩn khi SL Khoản Giải ngân là 0 | - | Tùy chỉnh Xboss | có |
| action_view_interest_lines | luôn hiện | - | Tùy chỉnh Xboss | chưa lập |
| action_view_payments | ẩn khi Number of Payments là 0 | - | Tùy chỉnh Xboss | có |
| action_view_moves | ẩn khi SL Bút toán Sổ nhật ký là 0 | - | Tùy chỉnh Xboss | chưa lập |
| Reconciled entries | ẩn khi SL Bút toán Sổ nhật ký là 0 | - | Tùy chỉnh Xboss | có |
| action_view_invoice | ẩn khi SL Hóa đơn là 0 hoặc Tình trạng khác Xác nhận | - | Tùy chỉnh Xboss | chưa lập |

#### Set to Draft
- Kích hoạt: nút Set to Draft trên Hợp đồng Vay Trừu tượng
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Tình trạng phải là Đã hủy. Thiếu thì hệ thống báo "You may not be able to cancel the order ' %s' while its status is not Cancelled"
- Các bước xử lý:
  1. Hệ thống kiểm tra trạng thái của hợp đồng.
  2. Hệ thống cập nhật trạng thái hợp đồng thành Dự thảo.
  3. Hệ thống chuyển các dòng giải ngân liên quan sang trạng thái Dự thảo.
  4. Hệ thống xác nhận các dòng giải ngân.
  5. Hệ thống tạo lại các dòng hoàn tiền cho các dòng giải ngân.
  6. Hệ thống xóa lịch sử thay đổi của hợp đồng.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: Tình trạng hợp đồng đổi thành Dự thảo; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Confirm
- Kích hoạt: nút Confirm trên Hợp đồng Vay Trừu tượng
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Tình trạng phải là Dự thảo. Thiếu thì hệ thống báo "You may not be able to confirm the order '%s' while its status is not Draft"
- Các bước xử lý:
  1. Kiểm tra phân bổ phân tích
  2. Tính toán lại dữ liệu dòng
  3. Cập nhật Tình trạng thành Xác nhận
  4. Xác nhận các dòng giải ngân
  5. Tạo lịch sử đơn vay
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: Tình trạng đổi thành Xác nhận; sinh chứng từ lịch sử đơn vay; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: ghi chatter; tạo chứng từ lịch sử đơn vay
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Lập hóa đơn trên Hợp đồng Vay Trừu tượng
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Tình trạng khác Xác nhận hoặc Tình trạng hoá đơn khác Chờ hoá đơn. Nếu không có dòng lãi suất ở trạng thái Xác nhận, hệ thống báo "No interest found for invoicing. If you have draft interests available, please confirm them before you can invoice them. Tips: massively confirmation action is available at Interest list views..."
- Các bước xử lý:
  1. Hệ thống kiểm tra các dòng lãi suất có trạng thái Xác nhận.
  2. Hệ thống mở cửa sổ wizard để chọn các dòng lãi suất cần lập hóa đơn.
  3. Hệ thống mở giao diện lập hóa đơn với danh sách dòng lãi suất đã chọn.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]; chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Mark as Done
- Kích hoạt: nút Mark as Done trên Hợp đồng Vay Trừu tượng
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Tình trạng phải là Xác nhận. Thiếu thì hệ thống báo "You may not be able to set the order '%s' as Done while its status is not Confirmed"
- Các bước xử lý:
  1. Kiểm tra nếu hợp đồng còn dòng Giải ngân ở trạng thái Xác nhận, hệ thống báo "You may not be able to mark the Loan Contract %s as Done while it still has a confirmed disbursement. You may need to remove or cancel it to proceed."
  2. Kiểm tra nếu hợp đồng còn dòng Hoàn tiền ở trạng thái Xác nhận, hệ thống báo "You may not be able to mark the Loan Contract %s as Done while it still has a confirmed refund. You may need to remove or cancel it to proceed."
  3. Kiểm tra nếu hợp đồng còn dòng Lãi vay ở trạng thái Xác nhận, hệ thống báo "You may not be able to mark the Loan Contract %s as Done while it still has a confirmed loan interest. You may need to remove or cancel it to proceed."
  4. Kiểm tra các hóa đơn liên quan, nếu hóa đơn chưa ở trạng thái Đã ghi sổ, hệ thống báo "You may not be able to mark the Loan Contract %s as Done while the invoice %s is not in Posted state."
  5. Xóa các dòng Lãi vay không thuộc trạng thái Xác nhận, Đã thanh toán hoặc Đã hủy.
  6. Cập nhật trạng thái hợp đồng thành Hoàn thành.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: Tình trạng đổi thành Hoàn thành; chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Cancel
- Kích hoạt: nút Cancel trên Hợp đồng Vay Trừu tượng
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Tình trạng khác Xác nhận.
- Các bước xử lý:
  1. Kiểm tra nếu hợp đồng đã có dữ liệu thanh toán giải ngân thì hệ thống báo "You may not be able to cancel the contract '%s' while there has been a disbursement made to it."
  2. Hủy các dòng giải ngân
  3. Xóa các dòng hoàn tiền
  4. Xóa các dòng lãi suất
  5. Cập nhật trạng thái hợp đồng thành Đã hủy
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trạng thái đổi thành Đã hủy; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Reconciled entries
- Kích hoạt: nút Reconciled entries trên Hợp đồng Vay Trừu tượng
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: SL Bút toán Sổ nhật ký là 0
- Các bước xử lý:
  1. Hệ thống lấy danh sách các bút toán từ các dòng chi trả và các dòng hoàn tiền của hợp đồng.
  2. Hệ thống mở giao diện đối chiếu cho các bút toán này.
- Dữ liệu tự lấy: danh sách bút toán lấy từ các dòng chi trả và các dòng hoàn tiền
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Xem danh sách dòng hoàn tiền trên Hợp đồng Vay Trừu tượng
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: SL Khoản Giải ngân là 0
- Các bước xử lý:
  1. Hệ thống xác định số lượng dòng hoàn tiền hiện có.
  2. Nếu số lượng dòng hoàn tiền lớn hơn 1, hệ thống mở cửa sổ hiển thị danh sách các dòng hoàn tiền.
  3. Nếu số lượng dòng hoàn tiền bằng 1, hệ thống mở biểu mẫu của dòng hoàn tiền đó.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Xem thanh toán trên Hợp đồng Vay Trừu tượng
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Số lượng thanh toán là 0.
- Các bước xử lý:
  1. Hệ thống thực thi hành động xem thanh toán.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Các nút dưới đây chưa lập phiếu (vượt giới hạn số phiếu của lần chạy): Compute, Register Disbursement, action_view_interest_lines, action_view_invoice, action_view_moves.

## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Ngày bắt đầu, Ngày Xác nhận | "Disbursement start date: %s cannot be smaller Contract confirm date: %s" | [?] |
| Lưu thay đổi Ngày Bắt đầu Hoàn Gốc | "The First refund (%s) must not be earlier than the first disbursement (%s)" | [?] |
| Lưu thay đổi Công ty, Sản phẩm Lãi | "The product '%s' seems to not belong to the company %s" | [?] |
| Lưu thay đổi Thanh toán Lãi, Ngày đầu kỳ | "Period Start Day must be 1~7 for Weekly term" | [?] |
| Lưu thay đổi Thanh toán Lãi, Ngày đầu kỳ | "Period Start Day must be 1~28 for Monthly term" | [?] |
| Lưu thay đổi Thanh toán Lãi, Ngày đầu kỳ | "Period Start Day must be 1~89 for Quarterly term" | [?] |
| Lưu thay đổi Thanh toán Lãi, Ngày đầu kỳ | "Period Start Day must be 1~180 for Biannually term" | [?] |
| Lưu thay đổi Thanh toán Lãi, Ngày đầu kỳ | "Period Start Day must be 1~360 for Annually term" | [?] |
| Lưu thay đổi Phương thức Hoàn gốc, Số lần Hoàn Gốc | "The Refund Numbers must be greater than zero while the Refund Method is set as 'By Number'." | [?] |
| Lưu thay đổi Phương thức Hoàn gốc, Số lần Hoàn Gốc, Số tháng chu kỳ hoàn gốc | "Period Months for must be greater than 0 (zero) while the Refund Method is set as 'By Number' and the Refund Numbers is greater than 1 (one)." | [?] |
| Lưu thay đổi Số tháng chu kỳ giải ngân, Số lần Giải ngân | "Disbursement Period Months must be greater than Zero (0) while Disbursements Number is greater than One (1)." | [?] |
| Lưu thay đổi Phương thức Giải ngân, Số lần Giải ngân | "When choosing 'By Number' as the Disbursement Method, the Disbursements Number must be greater than Zero" | [?] |
| Lưu thay đổi Ngày bắt đầu, Ngày Bắt đầu Hoàn Gốc | "The First refund (%s) must not be earlier than the first disbursement (%s)" | [?] |
| Bấm nút Confirm | "You may not be able to confirm the order '%s' while its status is not Draft" | [?] |
| Bấm nút Set to Draft | "You may not be able to cancel the order ' %s' while its status is not Cancelled" | [?] |
| Bấm nút action_invoice | "No interest found for invoicing. If you have draft interests available, please confirm them before you can invoice them. Tips: massively confirmation action is available at Interest list views..." | [?] |
| Bấm nút Mark as Done | "You may not be able to set the order '%s' as Done while its status is not Confirmed" | [?] |
| Bấm nút Mark as Done | "You may not be able to mark the Loan Contract %s as Done while it still has a confirmed disbursement. You may need to remove or cancel it to proceed." | [?] |
| Bấm nút Mark as Done | "You may not be able to mark the Loan Contract %s as Done while it still has a confirmed refund. You may need to remove or cancel it to proceed." | [?] |
| Bấm nút Mark as Done | "You may not be able to mark the Loan Contract %s as Done while it still has a confirmed loan interest. You may need to remove or cancel it to proceed." | [?] |
| Bấm nút Mark as Done | "You may not be able to mark the Loan Contract %s as Done while the invoice %s is not in Posted state." | [?] |
| Bấm nút Cancel | "You may not be able to cancel the contract '%s' while there has been a disbursement made to it." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "Loan amount less than or equal to 0 makes no sense. It must be greater than zero!" | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "Loan Duration must be greater than zero!" | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code+View]

### Sửa và xóa theo trạng thái

Hệ thống quy định quyền chỉnh sửa các trường thông tin trên Hợp đồng Vay Trừu tượng dựa trên Tình trạng của chứng từ.

#### Khả năng chỉnh sửa trường thông tin

| Nhóm trường | Dự thảo | Xác nhận | Hoàn thành | Đã hủy |
| :--- | :--- | :--- | :--- | :--- |
| Tên | Không sửa tay | Khóa | Khóa | Khóa |
| Đối tác | Cho phép | Khóa | Khóa | Khóa |
| Tiền tệ | Cho phép | Khóa | Khóa | Khóa |
| Số tiền khoản vay | Cho phép | Khóa | Khóa | Khóa |
| Ngày Xác nhận | Cho phép | Khóa | Khóa | Khóa |
| Ngày Kết thúc | Cho phép | Khóa | Khóa | Khóa |
| Phương thức Giải ngân | Cho phép | Khóa | Khóa | Khóa |
| Ngày bắt đầu | Cho phép | Khóa | Khóa | Khóa |
| Số lần Giải ngân | Cho phép | Khóa | Khóa | Khóa |
| Số tháng chu kỳ giải ngân | Cho phép | Khóa | Khóa | Khóa |
| Ngày kết thúc | Cho phép | Khóa | Khóa | Khóa |
| Phương thức Hoàn gốc | Cho phép | Khóa | Khóa | Khóa |
| Ngày Bắt đầu Hoàn Gốc | Cho phép | Khóa | Khóa | Khóa |
| Số lần Hoàn Gốc | Cho phép | Khóa | Khóa | Khóa |
| Số tháng chu kỳ hoàn gốc | Cho phép | Khóa | Khóa | Khóa |
| Kiểu Lãi suất | Cho phép | Khóa | Khóa | Khóa |
| Kiểu Lãi suất của Nợ Quá hạn | Cho phép | Khóa | Khóa | Khóa |
| Sản phẩm Lãi | Cho phép | Khóa | Khóa | Khóa |
| Thanh toán Lãi | Cho phép | Khóa | Khóa | Khóa |
| Ngày đầu kỳ | Cho phép | Khóa | Khóa | Khóa |
| Gồm cả Ngày giải Ngân | Cho phép | Khóa | Khóa | Khóa |
| Gồm cả Ngày Hoàn Gốc | Cho phép | Khóa | Khóa | Khóa |
| Công ty | Cho phép | Khóa | Khóa | Khóa |
| Sổ nhật ký | Cho phép | Khóa | Khóa | Khóa |
| Tài khoản khoản vay | Cho phép | Khóa | Khóa | Khóa |
| Business Unit | Cho phép | Khóa | Khóa | Khóa |
| Cost Center | Cho phép | Khóa | Khóa | Khóa |

> **Lưu ý:** Trường **Ngày bắt đầu** bị khóa nếu **Phương thức Giải ngân** được thiết lập là **Ngày kết thúc** hoặc **Tình trạng** khác **Dự thảo**.

#### Quy định thêm và xóa

*   Thêm mới: Cho phép thêm mới khi chứng từ ở trạng thái Dự thảo.
*   Xóa chứng từ: Hệ thống cho phép xóa chứng từ khi ở trạng thái Dự thảo.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Mục Tự động chạy và thông báo không có.

## Liên kết phân hệ khác

Mức tin cậy: [?]

### Liên kết phân hệ khác

Khi thực hiện các thao tác trên Hợp đồng Vay Trừu tượng, hệ thống thực hiện các hành động liên kết sau:

#### Phát sinh khoản chi
Hệ thống tạo chứng từ chi dựa trên cấu hình của loại khoản vay.
- Thời điểm: Khi thực hiện hành động phát sinh khoản chi.
- Chứng từ: Hệ thống xác định loại chứng từ dựa trên cấu hình của loại khoản vay [Code].
- Bút toán: Hệ thống ghi nhận bút toán Nợ/Có dựa trên các trường cấu hình tương ứng [Code].

#### Ghi nhận lịch sử đơn vay
Hệ thống tạo bản ghi trong lịch sử đơn vay.
- Thời điểm: Khi thực hiện hành động tạo lịch sử đơn vay.
- Chứng từ: Bản ghi lịch sử đơn vay.

Các hành động liên kết với các phân hệ khác như kế toán, kho, dự án, lương chưa được xác định [?].

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| (không có dòng quyền riêng cho model này) | - | - | - | - |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn vì hệ thống có trường công ty và quy tắc lọc theo công ty. Quyền truy cập được gộp từ quyền mẫu dữ liệu và quyền của nhóm. Quy tắc lọc toàn cục yêu cầu thỏa mãn đồng thời tất cả điều kiện, trong khi quy tắc nhóm chỉ cần thỏa mãn một điều kiện. Các trường, nút và menu được ẩn hoặc hiển thị dựa trên nhóm người dùng. Hệ thống có chức năng chạy vượt phân quyền cho các tác vụ hệ thống. Vai trò cụ thể thực hiện được các hành động nào chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-057 | Hệ thống thực hiện việc mở cửa sổ xem chi tiết các bút toán kế toán khi người dùng chọn hành động xem bút toán. Hệ thống kiểm tra số lượng bút toán trong danh sách lấy được, nếu có nhiều hơn một bút toán thì hiển thị danh sách, nếu chỉ có một bút tác thì hiển thị cửa sổ chi tiết. | Việc thiết lập hành vi này giúp người dùng không phải thao tác nhiều việc để xem chi tiết từng bút toán. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/abstract_loan_order.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì hành vi này là sự cải thiện cho người dùng. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/abstract_loan_order.md](../../_tech/ke_toan_tai_chinh/abstract_loan_order.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
