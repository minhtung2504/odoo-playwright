---
title: Mô hình tự động kết chuyển tài khoản
linh_vuc: Kế toán – Kết chuyển tự động
loai: chung_tu
model: account.auto.transfer.model
do_tin_cay: Code+View
cap_nhat: 2026-11-26
---
# Mô hình tự động kết chuyển tài khoản

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-26 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Mô hình tự động kết chuyển tài khoản
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Người dùng thực hiện thao tác qua nút Perform Transfer để thực hiện kết chuyển
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Perform Transfer, Deactivate, Activate
- [Chặn chính](#quy-tắc-chặn): Lưu thay đổi Dòng tài khoản nguồn của mô hình kết chuyển, Lưu thay đổi Dòng kết chuyển, Lưu thay đổi Tổng tỷ lệ phần trăm kết chuyển
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Mô hình tự động kết chuyển tài khoản: Làm thế nào để dừng hoạt động của mô hình?
Cách hỏi khác: Vô hiệu hóa mô hình như thế nào?; Cách tắt mô hình?
Nhấn nút Deactivate trên mô hình cần dừng hoạt động. Hệ thống cập nhật trạng thái thành Vô hiệu hóa.
Xem mục Vô hiệu hóa mô hình.

#### Mô hình tự động kết chuyển tài khoản: Nút Perform Transfer có tác dụng gì?
Cách hỏi khác: Nút thực hiện kết chuyển làm gì?; Bấm Perform Transfer thì hệ thống làm gì?
Hệ thống thực hiện quy trình kết chuyển dựa trên cấu hình của mô hình. Hệ thống xác định các dòng bút toán khớp với tài khoản nguồn, phân bổ số dư vào các tài khoản đích dựa trên tỷ lệ phần trăm và tạo các bút toán mới.
Xem mục Perform Transfer.

#### Mô hình tự động kết chuyển tài khoản: Tại sao không thể chỉnh sửa các trường khi trạng thái là Đã kích hoạt?
Cách hỏi khác: Tại sao bị khóa khi đã kích hoạt?; Tại sao không sửa được thông tin?
Các trường Công ty, Ngày bắt đầu, Tần suất, Sổ nhật ký Đích, Dòng tài khoản nguồn của mô hình kết chuyển, Dòng kết chuyển và Phương thức kết chuyển bị khóa khi Tình trạng là Đã kích hoạt.
Xem mục Sửa và xóa theo trạng thái.

#### Mô hình tự động kết chuyển tài khoản: Tại sao không lưu được dòng tài khoản nguồn?
Cách hỏi khác: Tại sao báo lỗi khi lưu dòng tài khoản nguồn?; Lỗi trùng tài khoản là gì?
Hệ thống báo lỗi nếu dòng của mô hình kết chuyển chứa tài khoản đã được định nghĩa bởi một dòng khác.
Xem mục Quy tắc chặn.

#### Mô hình tự động kết chuyển tài khoản: Tại sao không lưu được tổng tỷ lệ phần trăm?
Cách hỏi khác: Tại sao không cho lưu tổng phần trăm?; Lỗi phần trăm là gì?
Hệ thống báo lỗi nếu tổng phần trăm kết chuyển lớn hơn 100%.
Xem mục Quy tắc chặn.

#### Mô hình tự động kết chuyển tài khoản: Làm thế nào để xem kết quả kết chuyển?
Cách hỏi khác: Xem kết quả ở đâu?; Cách kiểm tra dữ liệu đã kết chuyển?
Chọn mô hình hoặc hành động liên quan và nhấn nút xem kết quả. Hệ thống hiển thị thông tin kết chuyển đã được tạo.
Xem mục Xem kết quả kết chuyển.

## Cấu hình trước khi dùng

Mở menu tại Kế toán ‣ Cấu hình ‣ Thiết lập.

Các danh mục cần khai báo trước gồm:
* Công ty
* Sổ nhật ký Đích

Các trường bắt buộc nhập gồm:
* Tình trạng
* Ngày bắt đầu
* Tần suất
* Sổ nhật ký Đích
* Phương thức kết chuyển

Cách cấp số chứng từ: không có.

## Quy trình

Vô hiệu hóa -> Đã kích hoạt

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Vô hiệu hóa | Đã kích hoạt | Activate | Chưa xác định [?] | Chưa xác định [?] |
| Đã kích hoạt | Vô hiệu hóa | Deactivate | Chưa xác định [?] | Chưa xác định [?] |
| - | - | Perform Transfer | Chưa xác định [?] | Chưa xác định [?] |

Các bước chính của chức năng:
1. Người dùng thực hiện thao tác qua nút Perform Transfer để thực hiện kết chuyển.
2. Hệ thống hiển thị kết quả qua hành động xem kết chuyển được tạo.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới mô hình tự động kết chuyển tài khoản
1. Truy cập menu Automatic Transfer Models.
2. Nhấn nút tạo mới.
3. Nhập các thông tin bắt buộc:
    - Tình trạng
    - Ngày bắt đầu
    - Tần suất
    - Sổ nhật ký Đích
    - Phương thức kết chuyển
4. Nhấn Activate để kích hoạt mô hình.
Kết quả: Hệ thống tạo mới mô hình tự động kết chuyển tài khoản với các thông tin cấu hình ban đầu.

### Thực hiện kết chuyển
1. Chọn mô hình cần thực hiện.
2. Nhấn Perform Transfer.
Kết quả: Hệ thống thực hiện quy trình kết chuyển dựa trên cấu hình của mô hình.

### Vô hiệu hóa mô hình
1. Chọn mô hình cần dừng hoạt động.
2. Nhấn Deactivate.
Kết quả: Mô hình tự động kết chuyển tài khoản chuyển sang trạng thái không hoạt động.

### Xem kết quả kết chuyển
1. Chọn mô hình hoặc hành động liên quan.
2. Nhấn nút xem kết quả để kiểm tra dữ liệu đã kết chuyển.
Kết quả: Hệ thống hiển thị thông tin kết chuyển đã được tạo.

## Kịch bản minh họa

Người dùng thực hiện thao tác qua nút Perform Transfer trên Mô hình tự động kết chuyển tài khoản để thực hiện chuyển đổi số dư giữa các tài khoản.

Số liệu minh họa:
- Tài khoản nguồn: Tài khoản A có số dư 100.
- Dòng đích: Tài khoản B với tỷ lệ phần trăm 60%, Tài khoản C với tỷ lệ phần trăm 40%.

Các bước thực hiện:
1. Người dùng nhấn nút Perform Transfer.
2. Hệ thống xác định các dòng bút toán khớp với tài khoản nguồn trong dòng nguồn của mô hình.
3. Hệ thống phân bổ số dư của các dòng bút toán khớp với tài khoản nguồn vào các tài khoản đích dựa trên tỷ lệ phần trăm tương ứng được định nghĩa trong dòng đích.
4. Hệ thống tạo các bút toán mới cho tài khoản đích để ghi nhận số dư được chuyển sang.
5. Hệ thống tạo bút toán mới cho tài khoản nguồn để ghi nhận phần còn lại sau khi trừ đi các tỷ lệ phần trăm đã phân bổ.
6. Hệ thống hiển thị kết quả qua hành động xem kết chuyển được tạo.

Kết quả:
- Hệ thống sinh chứng từ ở trạng thái chưa xác định [?].
- Bút toán Nợ và Có được ghi theo trường cấu hình [?].
- Bút toán được tạo với loại chứng từ là Bút toán hoặc hóa đơn.

> **Lưu ý:** Các thông tin về việc phát sinh sang kế toán, kho, dự án, lương hoặc các loại phiếu kho cụ thể chưa được xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (16 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Trình tự | Sequence | - | Tùy chỉnh Xboss |
| Tên | Name | - | Tùy chỉnh Xboss |
| Tình trạng | Status | - | Tùy chỉnh Xboss |
| Công ty | Company | - | Tùy chỉnh Xboss |
| Ngày bắt đầu | Start Date | - | Tùy chỉnh Xboss |
| Ngày kết thúc | Stop Date | - | Tùy chỉnh Xboss |
| Tần suất | Frequency | - | Tùy chỉnh Xboss |
| Sổ nhật ký Đích | Destination Journal | - | Tùy chỉnh Xboss |
| Dòng tài khoản nguồn của mô hình kết chuyển | Transfer Model Source Account Lines | - | Tùy chỉnh Xboss |
| Tài khoản gốc | Origin Accounts | - | Tùy chỉnh Xboss |
| Dòng kết chuyển | Transfer Model Lines | - | Tùy chỉnh Xboss |
| Tài khoản Đích | Destination Accounts | - | Tùy chỉnh Xboss |
| Tổng tỷ lệ phần trăm kết chuyển | Total Transfer Percentage | - | Tùy chỉnh Xboss |
| Bút toán kết chuyển | Transfer Entries | - | Tùy chỉnh Xboss |
| Số lượng bút toán sổ nhật ký | Journal Entries Count | - | Tùy chỉnh Xboss |
| Phương thức kết chuyển | Forward Method | The balance of an account is computed by debit sum - credit sum (of all the journal items) of an account. Auto: If the balance of the Source Account is greater than zero, a new journal item will be created to DEBIT the balance into the Destimation Account and CREDIT the same amount into the Source Account. If the balance is less than zero, the entry will be reversed. Credit -> Debit: CREDIT the Destimation Account and DEBIT the Source Account with the Credit Balance of the source account. If the source account has Debit Balance instead, an exception will be raised. Debit -> Credit: The reverse way of the method 'Credit -> Debit'. In general, 'Auto' is the most suitable method for account that may have positive balance a time and negative one another time. 'Credit -> Debit' is the method to ensure that the SOURCE account must have NEGATIVE balance to be able to get carried forward. 'Debit -> Credit' is the method to ensure that the SOURCE account must have POSITIVE balance to be able to get carried forward. If you are not sure about these, please choose 'Auto'. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Trình tự | Người dùng nhập | mặc định 10 | - | Luôn sửa được |
| Tên | Người dùng nhập | - | - | Luôn sửa được |
| Tình trạng | Hệ thống điền | mặc định Vô hiệu hóa | Luôn bắt buộc | Không sửa tay |
| Công ty | Tự tính | tự tính từ Sổ nhật ký Đích (có lưu) | - | Khóa khi Tình trạng là Đã kích hoạt |
| Ngày bắt đầu | Người dùng nhập | mặc định _default_date_start | Luôn bắt buộc | Khóa khi Tình trạng là Đã kích hoạt |
| Ngày kết thúc | Người dùng nhập | - | - | Luôn sửa được |
| Tần suất | Người dùng nhập | mặc định Hàng tháng | Luôn bắt buộc | Khóa khi Tình trạng là Đã kích hoạt |
| Sổ nhật ký Đích | Người dùng nhập | - | Luôn bắt buộc | Khóa khi Tình trạng là Đã kích hoạt |
| Dòng tài khoản nguồn của mô hình kết chuyển | Người dùng nhập | - | - | Khóa khi Tình trạng là Đã kích hoạt |
| Tài khoản gốc | Tự tính | tự tính | - | Luôn sửa được |
| Dòng kết chuyển | Người dùng nhập | - | - | Khóa khi Tình trạng là Đã kích hoạt |
| Tài khoản Đích | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Tổng tỷ lệ phần trăm kết chuyển | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Bút toán kết chuyển | Hệ thống điền | - | - | Không sửa tay |
| Số lượng bút toán sổ nhật ký | Tự tính | tự tính từ Bút toán kết chuyển | - | Luôn sửa được |
| Phương thức kết chuyển | Người dùng nhập | mặc định Tự động | Luôn bắt buộc | Khóa khi Tình trạng là Đã kích hoạt |

### Trường lựa chọn

Giá trị của Tình trạng:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Vô hiệu hóa | Chứng từ bị vô hiệu hóa |
| Đã kích hoạt | Chứng từ được kích hoạt |

Giá trị của Tần suất:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Hàng tháng | Kết chuyển hàng tháng |
| Hàng quý | Kết chuyển hàng quý |
| Hàng năm | Kếtất chuyển hàng năm |

Giá trị của Phương thức kết chuyển:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Tự động | - |
| Có -> Nợ | Chứng từ kết chuyển từ Có đến Nợ |
| Nợ -> Có | Chứng từ kết chuyển từ Nợ đến Có |

## Giá trị tự động điền

Lúc tạo mới:
- Trình tự: mặc định 10
- Tình trạng: mặc định Vô hiệu hóa
- Ngày bắt đầu: mặc định _default_date_start
- Tần suất: mặc định Hàng tháng
- Phương thức kết chuyển: mặc định Tự động

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Công ty, Tài khoản Đích, Tổng tỷ lệ phần trăm kết chuyển

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Activate | ẩn khi theo điều kiện trên màn hình | - | Tùy chỉnh Xboss | có |
| Perform Transfer | ẩn khi theo điều kiện trên màn hình | - | Tùy chỉnh Xboss | có |
| Deactivate | ẩn khi theo điều kiện trên màn hình | - | Tùy chỉnh Xboss | có |
| xb_account_auto_transfer.action_view_generated_transfer | luôn hiện | - | - | có |

#### Perform Transfer
- Kích hoạt: nút Perform Transfer trên Mô hình tự động kết chuyển tài khoản
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống xác định các dòng bút toán khớp với tài khoản nguồn trong dòng nguồn của mô hình.
  2. Hệ thống phân bổ số dư của các dòng bút toán khớp với tài khoản nguồn vào các tài khoản đích dựa trên tỷ lệ phần trăm tương ứng được định nghĩa trong dòng đích.
  3. Hệ thống tạo các bút toán mới cho tài khoản đích để ghi nhận số dư được chuyển sang.
  4. Hệ thống tạo bút toán mới cho tài khoản nguồn để ghi nhận phần còn lại sau khi trừ đi các tỷ lệ phần trăm đã phân bổ.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: sinh chứng từ ở trạng thái chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Deactivate
- Kích hoạt: nút Deactivate trên Mô hình tự động kết chuyển tài khoản
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống cập nhật trạng thái thành Vô hiệu hóa
- Dữ liệu tự lấy: không có
- Kết quả: trạng thái đổi thành Vô hiệu hóa; không sinh chứng từ; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Activate
- Kích hoạt: nút Activate trên Mô hình tự động kết chuyển tài khoản
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống cập nhật trạng thái thành Đã kích hoạt
- Dữ liệu tự lấy: không có
- Kết quả: trạng thái đổi thành Đã kích hoạt; không sinh chứng từ; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

Mức tin cậy: [Code]

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Dòng tài khoản nguồn của mô hình kết chuyển | "The line '%s' of the transfer model '%s' contains the account '%s' which is already defined by another line." | [?] |
| Lưu thay đổi Dòng kết chuyển | "The line '%s' of the transfer model '%s' contains the account '%s' which is already defined by another line." | [?] |
| Lưu thay đổi Tổng tỷ lệ phần trăm kết chuyển | "The total percentage must not be greater than 100%" | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Tình trạng | - | Không sửa tay |
| Công ty | Đã kích hoạt | Khóa |
| Ngày bắt đầu | Đã kích hoạt | Khóa |
| Tần suất | Đã kích hoạt | Khóa |
| Sổ nhật ký Đích | Đã kích hoạt | Khóa |
| Dòng tài khoản nguồn của mô hình kết chuyển | Đã kích hoạt | Khóa |
| Dòng kết chuyển | Đã kích hoạt | Khóa |
| Bút toán kết chuyển | - | Không sửa tay |
| Phương thức kết chuyển | Đã kích hoạt | Khóa |

Chi tiết điều kiện chỉnh sửa và xóa:

*   Thêm mới: Hệ thống cho phép thêm mới khi chưa có dữ kiện xác định [?].
*   Chỉnh sửa: Các trường Công ty, Ngày bắt đầu, Tần suất, Sổ nhật ký Đích, Dòng tài khoản nguồn của mô hình kết chuyển, Dòng kết chuyển và Phương thức kết chuyển bị khóa khi Tình trạng là Đã kích hoạt.
*   Xóa: Hệ thống cho phép xóa chứng từ khi chưa có dữ kiện xác định [?].

> **Lưu ý:** Hệ thống kiểm tra trùng lặp tài khoản và tổng phần trăm kết chuyển khi thực hiện thay đổi. Cụ thể:
*   Dòng của mô hình kết chuyển không được chứa tài khoản đã được định nghĩa bởi một dòng khác.
*   Tổng phần trăm kết chuyển không được lớn hơn 100%.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Mức tin cậy: [Code]

### Tự động chạy và thông báo

Hệ thống thực hiện Perform Automatic Transfer với tần suất 1 ngày. Việc kích hoạt và chọn bản ghi thực hiện được cấu hình theo cấu hình khi cài [?].

Hệ thống thực hiện hành động Perform Transfers trên các bản ghi thuộc mô hình tự động kết chuyển tài khoản.

Hệ thống ghi lại lịch sử thay đổi trên chứng từ bao gồm các trường: Tên, Tình trạng, Ngày bắt đầu, Ngày kết thúc, Tần suất, và Sổ nhật ký Đích.

Hệ thống thực hiện hành động message_post khi chạy tác vụ tự động.

## Liên kết phân hệ khác

Mô hình tự động kết chuyển tài khoản thực hiện việc tạo bút toán khi thực hiện hành động chuyển đổi.

### Liên kết phân hệ khác

Khi thực hiện hành động chuyển đổi, hệ thống tự động tạo bút toán.

Bút toán được tạo với các thông tin sau:
- Loại chứng từ: Bút toán hoặc hóa đơn.
- Nội dung bút toán: Nợ và Có được ghi theo trường cấu hình [?].

> **Lưu ý:** Các thông tin về việc phát sinh sang kế toán, kho, dự án, lương hoặc các loại phiếu kho cụ thể chưa được xác định [?].

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Show Full Accounting Features | có | có | có | có |
| Show Accounting Features - Readonly | có | - | - | - |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Người dùng kế toán có quyền Đọc, Ghi, Tạo và Xóa bản ghi. Người dùng thuộc nhóm Chỉ xem kế toán chỉ có quyền Đọc.

Quy tắc lọc bản ghi áp dụng cho mọi người, chỉ cho phép xem dữ liệu thuộc công ty đang chọn. Bản ghi có trường Công ty và hệ thống áp dụng quy tắc lọc theo công ty. Các quyền truy cập được gộp từ nhóm và quyền mẫu dữ liệu; quy tắc toàn cục phải thỏa mãn đồng thời, quy tắc nhóm chỉ cần một trong các điều kiện thỏa mãn.

Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Hệ thống có chức năng chạy quyền hệ thống để vượt phân quyền khi cần thiết. Vai trò của người dùng thuộc nhóm Người dùng kế toán là [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Dòng tài khoản nguồn của mô hình kết chuyển | Danh sách dòng con của chứng từ | Tài khoản của Nguồn Mô hình kết tài khoản tự động |
| Dòng kết chuyển | Danh sách dòng con của chứng từ | Dòng đích của Mô hình kết chuyển tài khoản tự động |
| Bút toán kết chuyển | Danh sách dòng con của chứng từ | Bút toán sổ nhật ký |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-058 | Trường Tài khoản nguồn không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_auto_transfer_model.md#trường) | Giữ nguyên. |
| HT-KT-059 | Trường Tài khoản đích không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ vì trường này không được hiển thị. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_auto_transfer_model.md#trường) | Giữ nguyên. |
| HT-KT-060 | Trường Chứng từ chuyển đổi không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ vì trường này không được hiển thị. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_auto_transfer_model.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các logic xử lý ngầm. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/account_auto_transfer_model.md](../../_tech/ke_toan_tai_chinh/account_auto_transfer_model.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
