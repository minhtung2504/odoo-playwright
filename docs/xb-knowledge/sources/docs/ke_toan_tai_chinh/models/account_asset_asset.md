---
title: Tài sản
linh_vuc: Kế toán & Tài chính
loai: chung_tu
model: account.asset.asset
do_tin_cay: Code+View
cap_nhat: 2026-11-24
---
# Tài sản

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-24 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Hệ thống quản lý tài sản cố định và khấu hao.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Nháp đến Đang khấu hao đến Hết khấu hao hoặc Đã thanh lý hoặc Đã tiêu hủy hoặc Tạm dừng khấu hảo hoặc Đã hủy.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Confirm, Compute Depreciation, Sell, Dispose, Close Depreciation, Set to Draft, Modify Depreciation, Revalution of Asset, View a Sales Invoice, Xem bút toán, Product Moves, Stock In, Update Job Cost.
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): Invoicing, Assets & Depreciation, Assets.

## Hỏi đáp nhanh

#### Tài sản: Nút Confirm có tác dụng gì?
Cách hỏi khác: Bấm nút Confirm thì hệ thống làm gì?; Chức năng của nút Confirm là gì?
Hệ thống chuyển trạng thái tài sản sang trạng thái đã xác nhận. Điều kiện thực hiện là người dùng chọn tài sản cần xác nhận và nhấn nút Confirm.
Xem mục Xác nhận.

#### Tài sản: Làm thế nào để tính toán khấu hao cho tài sản?
Cách hỏi khác: Cách tính toán khấu hao trên hệ thống?; Nút Compute Depreciation dùng để làm gì?
Hệ thống thực hiện tính toán và cập nhật dữ liệu khấu hao khi người dùng chọn tài sản và nhấn nút Compute Depreciation.
Xem mục Tính toán khấu hao.

#### Tài sản: Tại sao không thể thực hiện bán tài sản khi đang ở trạng thái Đang khấu hao?
Cách hỏi khác: Tại sao không bán được tài sản khi đang khấu hao?; Điều kiện để bán tài sản là gì?
Hệ thống yêu cầu tình trạng tài sản không thuộc nhóm (Đang khấu hao, Hết khấu hao) để thực hiện quy trình bán tài sản.
Xem mục Quy trình.

#### Tài sản: Làm thế nào để đóng khấu hao cho tài sản?
Cách hỏi khác: Cách đóng khấu hao cho tài sản?; Nút Close Depreciation dùng khi nào?
Hệ thống hiển thị thông báo xác nhận "Depreciation is complete (residual value is zero, or the posted entries total Original Value - Non-Depreciated Value + Revaluation Value). Close it now?" khi người dùng chọn tài sản có thể đóng khấu hao và nhấn nút Close Depreciation. Người dùng cần xác nhận để hoàn tất đóng khấu hao.
Xem mục Đóng khấu hao.

#### Tài sản: Làm thế nào để đưa tài sản về trạng thái Nháp?
Cách hỏi khác: Cách đưa tài sản về bản nháp?; Nút Set to Draft dùng khi nào?
Hệ thống đưa tài sản về trạng thái Nháp khi người dùng chọn tài sản có Số lượng bút toán khấu hao khác 0 hoặc đang ở trạng thái Nháp và nhấn nút Set to Draft.
Xem mục Đưa về bản nháp.

#### Tài sản: Tại sao không thể cập nhật chi phí công việc cho tài sản đã có Phương án kinh doanh?
Cách hỏi khác: Điều kiện để cập nhật chi phí công việc là gì?; Tại sao không cập nhật được chi phí công việc?
Hệ thống chỉ cho phép cập nhật chi phí cho công việc liên quan đến tài sản khi tài sản chưa có Phương án kinh doanh và chưa có Mục chi phí.
Xem mục Cập nhật chi phí công việc.

#### Tài sản: Làm thế nào để tính toán khấu hao cho tài sản?
Cách hỏi khác: Cách tính khấu hao; Tính toán khấu hao như thế nào?
Chọn tài sản cần tính toán và nhấn nút Compute Depreciation. Hệ thống sẽ thực hiện tính toán và cập nhật dữ liệu khấu hao.
Xem mục Tính toán khấu hao.

#### Tài sản: Làm thế nào để bán hoặc thanh lý tài sản?
Cách hỏi khác: Cách bán tài sản; Làm sao để thanh lý tài sản?
Để bán tài sản, chọn tài sản có tình trạng không phải là Đang khấu hao hoặc Hết khấu hao và nhấn nút Sell. Để thanh lý tài sản, chọn tài sản có tình trạng không phải là Đang khấu hao hoặc Hết khấu hao và nhấn nút Dispose.
Xem mục Bán tài sản, Thanh lý tài sản.

#### Tài sản: Ai có quyền đóng khấu hao?
Cách hỏi khác: Ai được đóng khấu hao?; Quyền đóng khấu hao thuộc về ai?
Người dùng có vai trò account manager được thực hiện đóng khấu hao. Thao tác này thực hiện khi tài sản có thể đóng khấu hao.
Xem mục Quy trình.

#### Tài sản: Làm thế nào để đưa tài sản về bản nháp?
Cách hỏi khác: Cách đưa về bản nháp; Làm sao để đưa tài sản về nháp?
Chọn tài sản có Số lượng bút toán khấu hao khác 0 hoặc đang ở trạng thái Nháp và nhấn nút Set to Draft. Hệ thống sẽ đưa tài sản về trạng thái Nháp.
Xem mục Đưa về bản nháp.

#### Tài sản: Làm thế nào để cập nhật chi phí công việc?
Cách hỏi khác: Cách cập nhật chi phí công việc; Làm sao để cập nhật chi phí công việc?
Chọn tài sản chưa có Phương án kinh doanh và chưa có Mục chi phí, sau đó nhấn nút Update Job Cost. Hệ thống sẽ cập nhật chi phí cho công việc liên quan đến tài sản.
Xem mục Cập nhật chi phí công việc.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập menu theo đường dẫn: Invoicing ‣ Assets & Depreciation ‣ Assets.

Các danh mục cần khai báo trước bao gồm:
* Tiền tệ
* Công ty
* Loại tài sản
* Đối tác
* Tài khoản chi phí
* Tài khoản ghi giảm tài sản cố định
* Tài khoản ghi tăng tài sản
* Sản phẩm
* Tài khoản tài sản
* Tài khoản khấu hao
* Số lô/sê-ri
* Tài khoản nhập kho
* Thiết bị
* Phương án kinh doanh
* Mục chi phí

Cách cấp số chứng từ: không có.

## Quy trình

Nháp -> Đang khấu hao -> Hết khấu hao / Đã thanh lý / Đã tiêu hủy / Tạm dừng khấu hao / Đã hủy

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Nháp | Đang khấu hao | Confirm | - | Tình trạng khác Nháp |
| Nháp | Đang khấu hao | Compute Depreciation | - | Tình trạng khác Nháp |
| Đang khấu hao | Hết khấu hao | Close Depreciation | account manager | Không có thể đóng khấu hao |
| Đang khấu hao | Đã thanh lý | Sell | - | Tình trạng không thuộc (Đang khấu hao, Hết khấu hao) |
| Đang khấu hao | Đã tiêu hủy | Dispose | - | Tình trạng không thuộc (Đang khấu hao, Hết khấu hao) |
| Đang khấu hao | Nhập kho | Stock In | - | Tình trạng không thuộc (Đang khấu hao, Hết khấu hao) |
| Đang khấu hao | Tạm dừng khấu hao | - | - | Chưa xác định [?] |
| Đang khấu hao | Đã hủy | - | - | Chưa xác định [?] |
| Đã thanh lý | - | View a Sales Invoice | Accounting Assets Management | Tình trạng khác Đã thanh lý |
| - | - | Set to Draft | - | Số lượng bút toán khấu hao khác 0 hoặc Tình trạng là Nháp |
| - | - | Modify Depreciation | - | Tình trạng khác Đang khấu hao |
| - | - | Revalution of Asset | - | Tình trạng khác Đang khấu hao |
| - | - | Mở bút toán | - | Luôn |
| - | - | Product Moves | stock user | Luôn |
| - | - | Update Job Cost | - | Không Phương án kinh doanh và không Mục chi phí |

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Xác nhận
1. Chọn tài sản cần xác nhận.
2. Nhấn nút Confirm.
3. Hệ thống chuyển trạng thái tài sản sang trạng thái đã xác nhận.

### Tính toán khấu hao
1. Chọn tài sản cần tính toán.
2. Nhấn nút Compute Depreciation.
3. Hệ thống thực hiện tính toán và cập nhật dữ liệu khấu hao.

### Bán tài sản
1. Chọn tài sản có tình trạng không phải là Đang khấu hao hoặc Hết khấu hao.
2. Nhấn nút Sell.
3. Hệ thống thực hiện quy trình bán tài sản.

### Thanh lý tài sản
1. Chọn tài sản có tình trạng không phải là Đang khấu hao hoặc Hết khấu hao.
2. Nhấn nút Dispose.
3. Hệ thống thực hiện quy trình thanh lý tài sản.

### Đóng khấu hao
1. Chọn tài sản có thể đóng khấu hao.
2. Nhấn nút Close Depreciation.
3. Hệ thống hiển thị thông báo xác nhận: "Depreciation is complete (residual value is zero, or the posted entries total Original Value - Non-Depreciated Value + Revaluation Value). Close it now?".
4. Xác nhận để hoàn tất đóng khấu hao.

### Đưa về bản nháp
1. Chọn tài sản có Số lượng bút toán khấu hao khác 0 hoặc đang ở trạng thái Nháp.
2. Nhấn nút Set to Draft.
3. Hệ thống đưa tài sản về trạng thái Nháp.

### Điều chỉnh khấu hao
1. Chọn tài sản có tình trạng khác Đang khấu hao.
2. Nhấn nút Modify Depreciation.
3. Hệ thống thực hiện điều chỉnh thông tin khấu hao.

### Tái định giá tài sản
1. Chọn tài sản có tình trạng khác Đang khấu hao.
2. Nhấn nút Revalution of Asset.
3. Hệ thống thực hiện quy trình tái định giá.

### Xem hóa đơn bán hàng
1. Chọn tài sản có tình trạng khác Đã thanh lý.
2. Nhấn nút View a Sales Invoice.
3. Hệ thống hiển thị hóa đơn bán hàng liên quan đến tài sản.

### Xem bút toán
1. Nhấn nút Xem bút toán.
2. Hệ thống hiển thị danh sách các bút toán liên quan.

### Xem di chuyển kho
1. Nhấn nút Product Moves.
2. Hệ thống hiển thị lịch sử di chuyển sản phẩm của tài sản.

### Nhập kho
1. Chọn tài sản có tình trạng không phải là Đang khấu hao hoặc Hết khấu hao.
2. Nhấn nút Stock In.
3. Hệ thống thực hiện quy trình nhập kho cho tài sản.

### Cập nhật chi phí công việc
1. Chọn tài sản chưa có Phương án kinh doanh và chưa có Mục chi phí.
2. Nhấn nút Update Job Cost.
3. Hệ thống cập nhật chi phí cho công việc liên quan đến tài sản.

## Kịch bản minh họa

Mức tin cậy: [Code]

### Kịch bản đóng khấu hao tài sản khi hết giá trị còn lại

Kịch bản này mô tả quy trình đóng khấu hao cho một tài sản đã hoàn thành việc trích khấu hao và có giá trị còn lại bằng 0.

Số liệu minh họa:
- Tên tài sản: Máy tính xách tay
- Tình trạng: Đang khấu hao
- Giá trị còn lại: 0
- Người thực hiện: Quản trị kế toán

Các bước thực hiện:
1. Người dùng chọn tài sản Máy tính xách tay.
2. Người dùng nhấn nút Đóng khấu hao.
3. Hệ thống kiểm tra quyền của người dùng thuộc nhóm quản trị kế toán.
4. Hệ thống kiểm tra điều kiện đóng khấu hao của tài sản (Trạng thái Đang khấu hao và giá trị còn lại bằng 0).
5. Hệ thống ghi nhận thông báo "Document closed (depreciation manually closed once fully posted)." vào nhật ký.
6. Hệ thống cập nhật trạng thái tài sản thành Hết khấu hao.
7. Hệ thống cập nhật trạng thái thiết bị liên quan.

Kết quả:
- Trạng thái tài sản chuyển sang Hết khấu hao.
- Bút toán Nợ/Có được ghi nhận theo trường cấu hình.

> **Lưu ý:** Nếu tài sản không thỏa mãn điều kiện Đang khấu hao và giá trị còn lại bằng 0, hệ thống sẽ báo lỗi: "You can only close the depreciation of "%(name)s" once it is Running and its remaining value is zero (currently %(residual)s)."

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (50 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| # Bút toán khấu hao | # Asset Entries | Số lượng bút toán khấu hao đã tạo. | Tùy chỉnh Xboss |
| Số lượng bút toán khấu hao | Posted Entry Count | Số lượng bút toán khấu hao đã được ghi sổ. | Tùy chỉnh Xboss |
| Tên tài sản | Asset Name | Tên tài sản cố định. | Tùy chỉnh Xboss |
| Mã tham chiếu | Reference | Mã tham chiếu của tài sản. | Tùy chỉnh Xboss |
| Nguyên giá | Original Value | Giá trị gốc của tài sản. | Tùy chỉnh Xboss |
| Mua hàng | Related Purchase Journal Items | Các bút toán liên quan đến việc mua tài sản. | Tùy chỉnh Xboss |
| Tiền tệ | Currency | Đơn vị tiền tệ của tài sản. | Tùy chỉnh Xboss |
| Công ty | Company | Công ty quản lý tài sản. | Tùy chỉnh Xboss |
| Note | Note | Ghi chú bổ sung cho tài sản. | Tùy chỉnh Xboss |
| Loại tài sản | Category | Phân loại tài sản. | Tùy chỉnh Xboss |
| Ngày | Date | Ngày lập tài sản. | Tùy chỉnh Xboss |
| Tình trạng | Status | Trạng thái hiện tại của tài sản. | Tùy chỉnh Xboss |
| Có thể đóng khấu hao | Can Close Depreciation | Cho phép đóng bút toán khấu hao khi hoàn tất. | Tùy chỉnh Xboss |
| Đang sử dụng | Active | Trạng thái kích hoạt của tài sản. | Tùy chỉnh Xboss |
| Đối tác | Partner | Đối tác liên quan đến tài sản. | Tùy chỉnh Xboss |
| Tài khoản chi phí | Expense Account | Tài khoản ghi nhận chi phí khấu hao. | Tùy chỉnh Xboss |
| Tài khoản ghi giảm tài sản cố định | Decrease Asset Account | Tài khoản ghi giảm tài sản khi đánh giá lại. | Tùy chỉnh Xboss |
| Tài khoản ghi tăng tài sản | Increase Asset Account | Tài khoản ghi tăng tài sản khi đánh giá lại. | Tùy chỉnh Xboss |
| Phương pháp khấu hao | Computation Method | Phương pháp tính toán khấu hao. | Tùy chỉnh Xboss |
| Số lần khấu hao | Number of Depreciations | Số lần thực hiện khấu hao. | Tùy chỉnh Xboss |
| Số tháng | Number of Months in a Period | Khoảng thời gian giữa các lần khấu hao. | Tùy chỉnh Xboss |
| Ngày hết khấu hao | Ending Date | Ngày kết thúc quá trình khấu hao. | Tùy chỉnh Xboss |
| Hệ số khấu hao giảm dần | Degressive Factor | Hệ số áp dụng cho phương pháp khấu hao giảm dần. | Tùy chỉnh Xboss |
| Giá trị còn lại | Residual Value | Giá trị còn lại của tài sản. | Tùy chỉnh Xboss |
| Phương pháp tính theo thời gian | Time Method | Cách thức tính toán thời gian và số lần khấu hao. | Tùy chỉnh Xboss |
| Tính theo tỷ lệ thời gian | Prorata Temporis | Tính toán khấu hao theo tỷ lệ thời gian thực tế. | Tùy chỉnh Xboss |
| Chi tiết khấu hao | Depreciation Lines | Danh sách chi tiết các dòng khấu hao. | Tùy chỉnh Xboss |
| Revaluation Asset | Revaluation Asset | Danh sách các dòng đánh giá lại tài sản. | Tùy chỉnh Xboss |
| Tình trạng khấu hao | Depreciation Progress | Tiến độ thực hiện khấu hao. | Tùy chỉnh Xboss |
| Giá trị chưa khấu hao | Non-Depreciated Value | Giá trị dự kiến không thể khấu hao. | Tùy chỉnh Xboss |
| Giá trị sau đánh giá lại | Revaluation Value | Giá trị sau khi thực hiện đánh giá lại. | Tùy chỉnh Xboss |
| Bút toán khấu hao | Journal Entries | Các bút toán sổ nhật ký liên quan. | Tùy chỉnh Xboss |
| Loại | Type | Loại tài sản. | Tùy chỉnh Xboss |
| Sản phẩm | Asset Product | Sản phẩm đại diện cho tài sản. | Tùy chỉnh Xboss |
| Ngày vào sổ | Accounting Dates | Cách thức xác định ngày vào sổ kế toán. | Tùy chỉnh Xboss |
| Ngày khấu khao đầu tiên | First Accounting Date | Ngày thực hiện bút toán khấu hao đầu tiên. | Tùy chỉnh Xboss |
| Ngày mua hàng | Acquisition Date | Ngày mua hoặc nhận tài sản. | Tùy chỉnh Xboss |
| Tài khoản tài sản | Asset Account | Tài khoản kế toán của tài sản. | Tùy chỉnh Xboss |
| Tài khoản khấu hao | Depreciation Account | Tài khoản kế toán cho việc khấu hao. | Tùy chỉnh Xboss |
| Ngày | Day | - | Tùy chỉnh Xboss |
| Tháng | Month | - | Tùy chỉnh Xboss |
| Năm | Year | - | Tùy chỉnh Xboss |
| Depreciation Milestone Accounting Date | Depreciation Milestone Accounting Date | Before this date, the depreciation amount will be calculated as normal, but the move are not created. | Tùy chỉnh Xboss |
| Force Linear Depreciation Amount | Force Linear Depreciation Amount | Linear depreciation amount will be used instead of the calculated amount. | Tùy chỉnh Xboss |
| Số lô/sê-ri | Lot/Seria Number | - | Tùy chỉnh Xboss |
| Chi tiết phiếu kho | Stock Move Lines | - | Tùy chỉnh Xboss |
| Tài khoản nhập kho | Stock Input Account | Accounts are used in the stock re-input action, to support different entries generation method upon asset. When no account is set here, the Stock Input Account on Asset Category will be used instead. | Tùy chỉnh Xboss |
| Thiết bị | Equipment | - | Tùy chỉnh Xboss |
| Phương án kinh doanh | Job Cost Sheet | - | Tùy chỉnh Xboss |
| Mục chi phí | Job Cost Line | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| # Bút toán khấu hao | Tự tính | tự tính | - | Luôn sửa được |
| Số lượng bút toán khấu hao | Tự tính | tự tính | - | Luôn sửa được |
| Tên tài sản | Người dùng nhập | điền khi đổi Số lô/sê-ri | Luôn bắt buộc | Khóa khi Tình trạng khác Nháp |
| Mã tham chiếu | Tự tính | tự tính từ Tình trạng (có lưu) | - | Khóa khi Tình trạng khác Nháp |
| Nguyên giá | Tự tính | tự tính (có lưu) | Luôn bắt buộc | Khóa khi Tình trạng khác Nháp hoặc luôn khóa trên một số màn hình |
| Mua hàng | Người dùng nhập | - | - | Khóa khi Tình trạng là posted |
| Tiền tệ | Người dùng nhập | mặc định tính lúc tạo mới [Code]; điền khi đổi Công ty | Luôn bắt buộc | Khóa khi Tình trạng khác Nháp |
| Công ty | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Khóa khi Tình trạng khác Nháp |
| Note | Người dùng nhập | - | - | Luôn sửa được |
| Loại tài sản | Người dùng nhập | điền khi đổi Số lô/sê-ri | Luôn bắt buộc | Khóa khi Tình trạng khác Nháp |
| Ngày | Người dùng nhập | mặc định fields.Date.context_today | Luôn bắt buộc | Khóa khi Tình trạng khác Nháp |
| Tình trạng | Người dùng nhập | mặc định Nháp | Luôn bắt buộc | Luôn sửa được |
| Có thể đóng khấu hao | Tự tính | tự tính từ Tình trạng, Nguyên giá, Giá trị chưa khấu hao, Giá trị sau đánh giá lại | - | Luôn sửa được |
| Đang sử dụng | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Đối tác | Người dùng nhập | - | - | Luôn sửa được |
| Tài khoản chi phí | Tự tính | tự tính từ Loại tài sản (có lưu) | - | Khóa khi Tình trạng không thuộc (Nháp, Đang khấu hao) |
| Tài khoản ghi giảm tài sản cố định | Tự tính | tự tính từ Loại tài sản (có lưu) | - | Khóa khi Tình trạng không thuộc (Nháp, Đang khấu hao) |
| Tài khoản ghi tăng tài sản | Tự tính | tự tính từ Loại tài sản (có lưu) | - | Khóa khi Tình trạng không thuộc (Nháp, Đang khấu hao) |
| Phương pháp khấu hao | Người dùng nhập | mặc định Tuyến tính | Luôn bắt buộc | Khóa khi Tình trạng khác Nháp hoặc luôn khóa trên một số màn hình |
| Số lần khấu hao | Người dùng nhập | mặc định 5 | Khi Phương pháp tính theo thời gian là Số lượng bút toán | Khóa khi Tình trạng khác Nháp |
| Số tháng | Người dùng nhập | mặc định 12 | Luôn bắt buộc | Khóa khi Tình trạng khác Nháp |
| Ngày hết khấu hao | Người dùng nhập | - | Khi Phương pháp tính theo thời gian là Ngày hết khấu hao | Khóa khi Tình trạng khác Nháp |
| Hệ số khấu hao giảm dần | Người dùng nhập | mặc định 0.3 | Khi Phương pháp khấu hao là Khấu hao theo số dư giảm dần | Khóa khi Tình trạng khác Nháp |
| Giá trị còn lại | Tự tính | tự tính từ Nguyên giá, Giá trị chưa khấu hao, Depreciation Milestone Accounting Date, Tình trạng (có lưu) | - | Luôn sửa được |
| Phương pháp tính theo thời gian | Người dùng nhập | mặc định Số lượng bút toán | Luôn bắt buộc | Khóa khi Tình trạng khác Nháp |
| Tính theo tỷ lệ thời gian | Người dùng nhập | điền khi đổi Phương pháp tính theo thời gian | - | Khóa khi Tình trạng khác Nháp |
| Chi tiết khấu hao | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Revaluation Asset | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Tình trạng khấu hao | Tự tính | tự tính từ Nguyên giá, Giá trị chưa khấu hao, Giá trị còn lại, Giá trị sau đánh giá lại (có lưu) | - | Luôn sửa được |
| Giá trị chưa khấu hao | Người dùng nhập | - | - | Khóa khi Tình trạng khác Nháp |
| Giá trị sau đánh giá lại | Tự tính | tự tính từ Nguyên giá, Giá trị chưa khấu hao, Depreciation Milestone Accounting Date, Tình trạng (có lưu) | - | Luôn sửa được |
| Bút toán khấu hao | Người dùng nhập | - | - | Luôn sửa được |
| Loại | Tự lấy | lấy từ Loại tài sản; mặc định theo màn hình hoặc nút mở chứng từ | - | Luôn sửa được |
| Sản phẩm | Tự tính | điền khi đổi Số lô/sê-ri; tự tính từ Số lô/sê-ri (có lưu) | - | Luôn sửa được |
| Ngày vào sổ | Người dùng nhập | mặc định Thủ công | Luôn bắt buộc | Khóa khi Tình trạng khác Nháp |
| Ngày khấu khao đầu tiên | Người dùng nhập | điền khi đổi Ngày vào sổ | Khi Ngày vào sổ là Thủ công | Khóa khi Tình trạng khác Nháp |
| Ngày mua hàng | Tự tính | tự tính từ Mua hàng (có lưu) | - | Khóa khi Tình trạng khác Nháp |
| Tài khoản tài sản | Tự lấy | lấy từ Loại tài sản | - | Luôn sửa được |
| Tài khoản khấu hao | Tự lấy | lấy từ Loại tài sản | - | Luôn sửa được |
| Ngày | Tự tính | tự tính từ Ngày (có lưu) | - | Luôn sửa được |
| Tháng | Tự tính | tự tính từ Ngày (có lưu) | - | Luôn sửa được |
| Năm | Tự tính | tự tính từ Ngày (có lưu) | - | Luôn sửa được |
| Depreciation Milestone Accounting Date | Người dùng nhập | - | - | Khóa khi Tình trạng khác Nháp |
| Force Linear Depreciation Amount | Người dùng nhập | - | - | Khóa khi Tình trạng khác Nháp |
| Số lô/sê-ri | Người dùng nhập | - | - | Khóa khi Tình trạng khác Nháp |
| Chi tiết phiếu kho | Hệ thống điền | - | - | Không sửa tay |
| Tài khoản nhập kho | Người dùng nhập | - | - | Khóa khi Tình trạng không thuộc [Nháp, Đang khấu hao] |
| Thiết bị | Tự lấy | lấy từ Số lô/sê-ri | - | Luôn sửa được |
| Phương án kinh doanh | Người dùng nhập | - | - | Luôn sửa được |
| Mục chi phí | Người dùng nhập | - | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Tình trạng:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Nháp | Chứng từ đang trong quá trình soạn thảo. |
| Đang khấu hao | Tài sản đang trong quá trình khấu hao. |
| Hết khấu hao | Tần suất khấu hao đã đạt giới hạn. |
| Nhập kho | Tài sản đã được nhập vào kho. |
| Đã thanh lý | Tần suất khấu hao đã được thanh lý. |
| Đã tiêu hủy | Tần suất khấu hao đã được tiêu hủy. |
| Tạm dừng khấu hao | Quá trình khấu hao đang bị tạm dừng. |
| Đã hủy | Chứng từ đã bị hủy bỏ. |

Giá trị của Phương pháp khấu hao:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Tuyến tính | Khấu hao đều đặn qua các kỳ. |
| Khấu hao theo số dư giảm dần | Khấu hao dựa trên giá trị còn lại. |
| Khấu hao nhanh theo phương pháp số dư giảm dần | - |

Giá trị của Phương pháp tính theo thời gian:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Số lượng bút toán | Tính toán dựa trên số lượng bút toán. |
| Ngày hết khấu hao | Tính toán dựa trên ngày kết thúc. |

Giá trị của Ngày vào sổ:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Ngày cuối tháng | Ghi nhận vào ngày cuối cùng của tháng. |
| Thủ công | Gập ghi nhận theo thời gian chọn lựa. |

## Giá trị tự động điền

Lúc tạo mới:
- Tiền tệ: mặc định tính lúc tạo mới [Code]; điền khi đổi Công ty
- Công ty: mặc định tính lúc tạo mới [Code]
- Ngày: mặc định fields.Date.context_today
- Tình trạng: mặc định Nháp
- Đang sử dụng: mặc định True
- Phương pháp khấu hao: mặc định Tuyến tính
- Số lần khấu hao: mặc định 5
- Số tháng: mặc định 12
- Hệ số khấu hao giảm dần: mặc định 0.3
- Phương pháp tính theo thời gian: mặc định Số lượng bút toán
- Loại: lấy từ Loại tài sản; mặc định theo màn hình hoặc nút mở chứng từ
- Ngày vào sổ: mặc định Thủ công

Khi chọn hoặc đổi trường trên form:
- Khi đổi Công ty: hệ thống điền Tiền tệ
- Khi đổi Ngày vào sổ: hệ thống điền Ngày khấu khao đầu tiên
- Khi đổi Phương pháp tính theo thời gian: hệ thống điền Tính theo tỷ lệ thời gian
- Khi đổi Số lô/sê-ri: hệ thống điền Loại tài sản, Tên tài sản, Sản phẩm

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Sản phẩm, Mã tham chiếu, Nguyên giá, Tài khoản chi phí, Tài khoản ghi giảm tài sản cố định, Tài khoản ghi tăng tài sản, Giá trị còn lại, Tình trạng khấu hao, Giá trị sau đánh giá lại, Ngày mua hàng, Ngày, Tháng, Năm

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Confirm | ẩn khi Tình trạng khác Nháp | - | Tùy chỉnh Xboss | có |
| Compute Depreciation | ẩn khi Tình trạng khác Nháp | - | Tùy chỉnh Xboss | có |
| Sell | ẩn khi Tình trạng không thuộc (Đang khấu hao, Hết khấu hao) | - | - | có |
| Dispose | ẩn khi Tình trạng không thuộc (Đang khấu hao, Hết khấu hao) | - | - | có |
| Close Depreciation | ẩn khi không Có thể đóng khấu hao | account manager | Tùy chỉnh Xboss | có |
| Set to Draft | ẩn khi Số lượng bút toán khấu hao khác 0 hoặc Tình trạng là Nháp | - | Tùy chỉnh Xboss | có |
| Modify Depreciation | ẩn khi Tình trạng khác Đang khấu hao | - | - | có |
| Revalution of Asset | ẩn khi Tình trạng khác Đang khấu hao | - | - | có |
| View a Sales Invoice | ẩn khi Tình trạng khác Đã thanh lý | Accounting Assets Management | Tùy chỉnh Xboss | có |
| open_entries | luôn hiện | - | Tùy chỉnh Xboss | có |
| Product Moves | luôn hiện | stock user | Tùy chỉnh Xboss | có |
| Stock In | ẩn khi Tình trạng không thuộc (Đang khấu hao, Hết khấu hao) | - | - | có |
| Update Job Cost | ẩn khi không Phương án kinh doanh và không Mục chi phí | - | Tùy chỉnh Xboss | có |

#### View a Sales Invoice
Mức tin cậy: [Code]

#### Xem hóa đơn bán hàng
- Kích hoạt: nút View a Sales Invoice trên Tài sản
- Ai được chạy: Accounting Assets Management. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Tình trạng khác Đã thanh lý.
- Các bước xử lý:
  1. Hệ thống kiểm tra các hóa đơn liên quan có loại là hóa đơn bán hàng.
  2. Nếu chỉ có duy nhất một hóa đơn bán hàng, hệ thống chuẩn bị dữ liệu để tạo hóa đơn mới:
     - Lấy ngày hóa đơn từ ngày lớn nhất của các hóa đơn hiện có hoặc lấy ngày hiện tại.
     - Xác định nhật ký bán hàng của công ty.
     - Thiết lập khách hàng mặc định là khách hàng chính.
     - Thiết lập loại chứng từ là hóa đơn bán hàng.
     - Thiết lập loại nhật ký là bán hàng.
     - Thiết lập tài khoản tài sản là ID của tài sản hiện tại.
     - Thiết lập dòng hóa đơn mặc định với tài khoản lấy từ trường Tài khoản tăng giá trị định giá lại hoặc từ loại tài sản của sản phẩm.
     - Nếu có sản phẩm, cập nhật tên và tài khoản doanh thu của sản phẩm vào dòng hóa đơn.
     - Nếu có lô sản xuất, cập nhật sản phẩm từ lô sản xuất, tên sản phẩm, số lượng và đơn giá từ lô sản xuất.
     - Nếu công ty sử dụng biểu mẫu kế toán Việt Nam, hệ thống tìm kiếm tài khoản có mã 711 và cập nhật vào tài khoản của dòng hóa đơn.
  3. Hệ thống mở giao diện tạo hóa đơn với các thông tin mặc định trên.
- Dữ liệu tự lấy: Ngày lấy từ ngày lớn nhất của các hóa đơn hiện có; Nhật ký lấy từ nhật ký bán hàng của công ty; Khách hàng lấy từ khách hàng chính; Tài khoản lấy từ cấu hình tài khoản tăng giá trị định giá lại hoặc loại tài sản của sản phẩm.
- Kết quả: sinh hóa đơn ở trạng thái Nháp; bút toán Nợ/Có theo cấu hình.
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Close Depreciation
- Kích hoạt: nút Close Depreciation trên Tài sản
- Ai được chạy: account manager. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái Đang khấu hao và giá trị còn lại bằng 0. Thiếu thì hệ thống báo "You can only close the depreciation of "%(name)s" once it is Running and its remaining value is zero (currently %(residual)s)."
- Các bước xử lý:
  1. Kiểm tra quyền người dùng thuộc nhóm quản trị kế toán
  2. Kiểm tra điều kiện đóng khấu hao của tài sản
  3. Ghi nhận thông báo "Document closed (depreciation manually closed once fully posted)." vào nhật ký
  4. Cập nhật trạng thái tài sản thành Hết khấu hao
  5. Cập nhật trạng thái thiết bị liên quan
- Dữ liệu tự lấy: -
- Kết quả: trạng thái đổi thành Hết khấu hóa; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: ghi chatter
- Hoàn tác: không hoàn tác được

#### Confirm
- Kích hoạt: nút Confirm trên Tài sản
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Tình trạng khác Nháp
- Các bước xử lý:
  1. Hệ thống cập nhật trạng thái thành Đang khấu hao
  2. Hệ thống kiểm tra và ghi nhận các trường: phương pháp, số thứ tự phương pháp, kỳ phương pháp, thời điểm kết thúc phương pháp, hệ số tiến độ phương pháp, thời gian phương pháp, giá trị còn lại
  3. Hệ thống ghi nhận sự thay đổi của các trường trên vào lịch sử thay đổi
  4. Hệ thống tạo các bút toán khấu hao cho các dòng khấu hao chưa được kiểm tra dựa trên cấu hình của công ty
- Dữ liệu tự lấy: không có
- Kết quả: trạng thái đổi thành Đang khấu hao; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: ghi chatter
- Hoàn tác: không hoàn tác được

#### Set to Draft
- Kích hoạt: nút Set to Draft trên Tài sản
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Số lượng bút toán khấu hao khác 0 hoặc Tình trạng là Nháp
- Các bước xử lý:
  1. Hệ thống cập nhật Tình trạng thành Nháp
  2. Hệ thống thực hiện cập nhật trạng thái thiết bị
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: Tình trạng đổi giá trị thành Nháp; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Mở bút toán trên Tài sản
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống xác định danh sách bút toán từ các dòng khấu hao, các bút toán liên quan và các dòng định giá lại.
  2. Hệ thống hiển thị danh sách các bút toán này trong giao diện sổ nhật ký.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: hiển thị danh sách bút toán; chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Product Moves
- Kích hoạt: nút Product Moves trên Tài sản
- Ai được chạy: stock user. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống mở cửa sổ hiển thị các dòng chuyển kho liên quan đến tài sản này.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Update Job Cost
- Kích hoạt: nút Update Job Cost trên Tài sản
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Phương án kinh doanh và Mục chi phí không được trống.
- Các bước xử lý:
  1. Hệ thống lọc các dòng khấu hao đang ở trạng thái Nháp.
  2. Hệ thống cập nhật mô tả của các dòng khấu hao bằng cách lấy tên của dòng đầu tiên hoặc giữ nguyên mô tả hiện tại.
  3. Hệ thống cập nhật phân bổ phân tích cho các dòng khấu hao.
  4. Hệ thống cập nhật các trường sau cho các dòng chi tiết của các dòng khấu hao:
     - Chi phí công việc
     - Dòng chi phí công việc
     - Phân bổ phân tích
- Dữ liệu tự lấy: Phân bổ phân tích lấy từ Tài sản
- Kết quả: các dòng khấu hóa ở trạng thái Nháp được cập nhật dữ liệu; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Compute Depreciation
- Kích hoạt: nút Compute Depreciation trên Tài sản
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Tình trạng khác Nháp
- Các bước xử lý:
  1. Hệ thống kiểm tra các dòng khấu hao đã được ghi sổ và các dòng định giá lại.
  2. Hệ thống hủy các bút toán đã ghi sổ có liên kết với các dòng khấu hao chưa ghi sổ.
  3. Hệ thống xóa các bút toán nháp có liên kết với các dòng khấu hao chưa ghi sổ.
  4. Hệ thống gỡ bỏ liên kết giữa các dòng khấu hao chưa ghi sổ với bút toán.
  5. Hệ thống loại bỏ các dòng khấu hao cũ chưa ghi sổ.
  6. Hệ thống kiểm tra giá trị còn lại của tài sản.
  7. Hệ thống xác định ngày khấu hao tiếp theo dựa trên ngày của dòng khấu hao cuối cùng đã ghi sổ cộng với kỳ khấu hao.
- Dữ liệu tự lấy: giá trị còn lại lấy từ trường Giá trị còn lại
- Kết quả: cập nhật các dòng khấu hao; sinh bút toán Nợ/Có theo trường cấu hình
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
| Lưu thay đổi Ngày vào sổ, Ngày khấu khao đầu tiên, Ngày | "The first depreciation date cannot be set before purchase date/stock input date!" | [?] |
| Lưu | "You cannot delete a document that is in %s state." | [?] |
| Lưu | "You cannot delete a document that contains posted entries." | [?] |
| Lưu thay đổi Mã tham chiếu | "The reference %s already exists. Please enter another one." | [?] |
| Lưu thay đổi Tính theo tỷ lệ thời gian, Phương pháp tính theo thời gian | "Prorata temporis can be applied only for the "number of depreciations" time method." | [?] |
| Lưu thay đổi Số tháng | "You cannot validate an Number of Months in a Period with a negative" | [?] |
| Lưu thay đổi Tình trạng, Số lô/sê-ri | "Lot/Seria Number '%s' for asset exists." | [?] |
| Lưu | "You cannot delete asset that is already linked to a stock move line!" | [?] |
| Lưu thay đổi Tình trạng, Thiết bị | "Equipment "%s" for asset exists." | [?] |
| Bấm nút Close Depreciation | "Only an Accounting Administrator can close the depreciation of an asset." | [?] |
| Bấm nút Close Depreciation | "You can only close the depreciation of "%(name)s" once it is Running and its remaining value is zero (currently %(residual)s)." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Tên tài sản | Nháp | Cho phép sửa |
| Mã tham chiếu | Nháp | Cho phép sửa |
| Nguyên giá | Nháp | Cho phép sửa |
| Mua hàng | Nháp | Cho phép sửa |
| Tiền tệ | Nháp | Cho phép sửa |
| Công ty | Nháp | Cho phép sửa |
| Loại tài sản | Nháp | Cho phép sửa |
| Ngày | Nháp | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Mã tham chiếu | Khác Nháp | Khóa |
| Nguyên giá | Khác Nháp | Khóa |
| Mua hàng | Đã xác nhận | Khóa |
| Tiền tệ | Khác Nháp | Khóa |
| Công ty | Khác Nháp | Khóa |
| Loại tài sản | Khác Nháp | Khóa |
| Ngày | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Hết khấu hao | Khóa |
| Tên tài sản | Nhập kho | Khóa |
| Tên tài sản | Đã thanh lý | Khóa |
| Tên tài sản | Đã tiêu hủy | Khóa |
| Tên tài sản | Tạm dừng khấu hao | Khóa |
| Tên tài sản | Đã hủy | Khóa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |
| Tên tài sản | Khác Nháp | Khóa |
| Tên tài sản | Đang khấu hao | Cho phép sửa |

## Tự động chạy và thông báo

Hệ thống không có cấu hình chạy tự động (Cron) cho nghiệp vụ này.

Hệ thống không có hành động tự động hoặc gửi email tự động.

Hệ thống thực hiện các tác động phụ sau khi xác thực chứng từ:
*   Ghi thông báo vào nhật ký.
*   Xóa các dòng khấu hao chưa đăng ký.
*   Tạo bút toán kế toán.
*   Đóng bút toán khấu hao.

Hệ thống theo dõi các thay đổi sau trên chứng từ:
*   Tài khoản chi phí
*   Tài khoản ghi giảm tài sản cố định
*   Tài khoản ghi tăng tài sản
*   Giá trị sau đánh giá lại

## Liên kết phân hệ khác

Không có phát sinh sang phân hệ khác trong dữ kiện.

## Báo cáo liên quan

Mức tin cậy: [UI]

### Account Asset Card (S23-DN)

Đường dẫn truy cập
Người dùng truy cập báo cáo từ danh sách Tài sản.

Quyền xem
Chưa xác định [?].

Tham số lọc
Chưa xác định [?].

Nguồn dữ liệu và điều kiện chọn dòng
Báo cáo lấy dữ liệu từ các bản ghi trong danh sách Tài sản.

Định dạng và khổ giấy
Báo cáo sử dụng định dạng PDF với khổ giấy Euro.

Cách thức in
Báo cáo in các bản ghi được chọn ra một tài liệu.

Ngôn ngữ in
Chưa xác định [?].

Lưu bản in thành tệp đính kèm
Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Show Full Accounting Features | có | - | - | - |
| asset manager | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản trị tài sản có quyền xem, tạo, sửa và xóa bản ghi. Người dùng thuộc nhóm Người dùng kế toán chỉ có quyền xem.

Quy tắc lọc bản ghi áp dụng cho mọi người, chỉ cho phép xem dữ liệu thuộc công ty đang chọn. Hệ thống kiểm tra quyền truy cập mẫu dữ liệu thông qua các nhóm quyền; các quy tắc toàn cục phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần một quy tắc thỏa mãn.

Hệ thống có trường Công ty và áp dụng quy tắc lọc theo công ty. Các nút Đóng khấu hao, Xem hóa đơn bán hàng và Chuyển động sản phẩm bị ẩn dựa trên nhóm quyền. Một số chức năng chạy vượt phân quyền như Sao chép dữ liệu và Tính toán dữ liệu dòng khấu hao.

Vai trò của người dùng được xác định dựa trên các nhóm quyền kế thừa. Người dùng thuộc nhóm Người dùng kế toán có quyền của nhóm Hóa đơn kế toán và nhóm Chỉ đọc kế toán. Các quyền cụ thể cho từng vai trò khác chưa xác định [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Chi tiết khấu hao | Danh sách dòng con của chứng từ | Chi tiết Khấu hao Tài sản |
| Revaluation Asset | Danh sách dòng con của chứng từ | Dòng đánh giá lại tài sản |
| Bút toán khấu hao | Danh sách dòng con của chứng từ | Bút toán sổ nhật ký |
| Chi tiết phiếu kho | Danh sách dòng con của chứng từ | Chuyển sản phẩm (Chi tiết phiếu kho) |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-006 | Hệ thống sử dụng quyền hệ thống để lấy giá trị phân bổ phân tích cho tài sản cố định khi thực hiện sao chép dữ liệu. | Việc sử dụng quyền hệ thống đảm bảo dữ liệu phân bổ phân tích được sao chép chính xác từ bản ghi gốc. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_asset_asset.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là xử lý logic nghiệp vụ cần thiết. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/account_asset_asset.md](../../_tech/ke_toan_tai_chinh/account_asset_asset.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
