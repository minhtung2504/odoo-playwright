---
title: Đối ứng thanh toán
linh_vuc: Kế toán – Mở rộng
loai: chung_tu
model: account.payment.counterpart
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# Đối ứng thanh toán

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ Đối ứng thanh toán
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Tạo mới đối ứng thanh toán, xác nhận thông tin đối ứng thanh toán, lưu đối ứng thanh toán
- [Trường và công thức chính](#công-thức-tính): Phân bổ, Tổng, Là ngoại lệ, Cần thanh toán
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): Lưu thay đổi Phân bổ báo lỗi số tiền không được âm và lớn hơn không
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Đối ứng thanh toán: Hệ thống xác định trường Là ngoại lệ như thế nào?
Cách hỏi khác: Điều kiện xác định Là ngoại lệ; Cách tính Là ngoại lệ
Trường Là ngoại lệ được xác định là True nếu hệ thống hỗ trợ khớp 3 bên và loại chứng từ là Hóa đơn mua hoặc Hoàn tiền mua và trường Giải phóng để thanh toán là Ngoại lệ, hoặc không có dòng bút toán nào. Các trường hợp khác là False.
Xem mục Công thức tính

#### Đối ứng thanh toán: Hệ thống hiển thị giá trị Cần thanh toán như thế nào khi khác loại tiền tệ?
Cách hỏi khác: Cách hiển thị Cần thanh toán; Cần thanh toán khác loại tiền tệ
Hệ thống hiển thị Cần thanh toán dưới dạng chuỗi gồm: Giá trị tuyệt đối của Số dư (theo loại tiền tệ của công ty) và Giá trị tuyệt đối của Số dư ngoại tệ (theo loại tiền tệ của dòng bút toán).
Xem mục Công thức tính

#### Đối ứng thanh toán: Có thể chỉnh sửa trường Công ty hoặc Tiền tệ thanh toán không?
Cách hỏi khác: Chỉnh sửa Công ty; Sửa Tiền tệ thanh toán
Không. Các trường này không cho phép sửa tay vì hệ thống tự tính hoặc tự lấy.
Xem mục Sửa và xóa theo trạng thái

#### Đối ứng thanh toán: Hệ thống tự động điền giá trị nào khi lưu chứng từ?
Cách hỏi khác: Trường tự động điền khi lưu; Giá trị tự động điền
Hệ thống tự động điền các trường Tổng và Phân bổ.
Xem mục Giá trị tự động điền

#### Đối ứng thanh toán: Cách tính toán trường Cần thanh toán?
Cách hỏi khác: Cần thanh toán tính như thế nào?; Công thức Cần thanh toán
Nếu Buộc cần thanh toán khác 0.0, Cần thanh toán bằng Buộc cần thanh toán. Nếu Buộc cần thanh toán bằng 0.0, Cần thanh toán bằng Giá trị tuyệt đối của Số dư ngoại tệ hoặc Số dư tùy loại tiền tệ. Nếu loại tiền tệ của Thanh toán khác với dòng bút toán, hệ thống hiển thị Cần thanh toán dưới dạng chuỗi gồm Giá trị tuyệt đối của Số dư và Giá trị tuyệt đối của Số dư ngoại tệ.
Xem mục Công thức tính

#### Đối ứng thanh toán: Trường Phân bổ và Tổng tự động điền từ đâu?
Cách hỏi khác: Phân bổ và Tổng lấy từ đâu?; Có sửa được Phân bổ và Tổng không?
Khi lưu, hệ thống tự động gán giá trị cho trường Tổng và Phân bổ. Các trường này thuộc loại trường tính có lưu và giá trị gán thêm.
Xem mục Giá trị tự động điền

#### Đối ứng thanh toán: Trình tự mặc định khi tạo mới là bao nhiêu?
Cách hỏi khác: Trình tự mặc định là gì?; Tạo mới tự động điền trình tự nào?
Trình tự mặc định khi tạo mới là 10.
Xem mục Giá trị tự lấp

#### Đối ứng thanh toán: Ai có quyền thực hiện các thao tác trên đối tác thanh toán?
Cách hỏi khác: Ai được quyền Đọc, Ghi, Tạo, Xóa?; Phân quyền đối tác thanh toán
Người dùng thuộc nhóm Người dùng nội bộ có quyền Đọc, Ghi, Tạo và Xóa đối với dữ liệu đối tác thanh toán. Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi.
Xem mục Phân quyền

#### Đối ứng thanh toán: Các trường nào không cho phép sửa thủ công?
Cách hỏi khác: Có sửa được Tiền tệ thanh toán không?; Các trường không sửa tay
Các trường Tiền tệ thanh toán, Bút toán ngoại tệ và Công ty không cho phép sửa tay vì hệ thống tự tính hoặc tự lấy.
Xem mục Sửa và xóa theo trạng thái

## Cấu hình trước khi dùng

Mở chứng từ tại: không có.

Các danh mục cần khai báo trước:
*   Thanh toán
*   Hạng mục bút toán
*   Tài khoản
*   Bút toán
*   Tiền tệ thanh toán
*   Bút toán ngoại tệ
*   Công ty

Tham số cần bật: không có.

Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ không có trường trạng thái.

Các bước chính của chức năng:
- Tạo mới đối ứng thanh toán.
- Xác nhận thông tin đối ứng thanh toán.
- Lưu đối ứng thanh toán.

## Hướng dẫn thao tác

Vì dữ kiện cung cấp cho chứng từ Đối ứng thanh toán không chứa thông tin về các nút, số chứng từ, trường bắt buộc, menu hoặc các bước thao tác cụ thể, các nội dung dưới đây chưa xác định [?].

### Tạo mới
1. Truy cập menu chưa xác định [?].
2. Chọn chức năng chưa xác định [?].
3. Nhập các thông tin vào các trường chưa xác định [?].
4. Nhấn nút chưa xác định [?].

Kết quả: Hệ thống tạo mới chứng từ Đối ứng thanh toán với các thông tin đã nhập.

## Kịch bản minh họa

Mức tin cậy: [Code]

### Kịch bản đối ứng thanh toán đơn giản

Kịch bản này mô tả việc đối ứng thanh toán khi hệ thống tự động tính toán dựa trên số dư của dòng bút toán.

Các bước thực hiện:
1. Tạo mới đối ứng thanh toán.
2. Nhập các thông tin cần thiết cho dòng bút toán.
3. Hệ thống tự động điền các trường sau:
- Phân bổ: Hệ thống chuyển đổi 100.000 USD sang EUR tại ngày 01/01/2024 dựa trên loại tiền tệ của Thanh toán, công ty của dòng bút toán và ngày của Thanh toán.
- Cần thanh toán: Hệ thống hiển thị giá trị 100.000 (theo loại tiền tệ công ty) và (100.000) (theo loại tiền tệ USD).
- Là ngoại lệ: Hệ thống xác định giá trị dựa trên loại chứng từ và trường Giải phóng để thanh toán.
4. Lưu đối ứng thanh toán.

Chứng từ được sinh:
- Đối ứng thanh toán.

Bút toán:
- Nợ: Tài khoản lấy từ trường Tài khoản lãi phải thu trên Loại khoản vay.
- Có: Tài khoản lấy từ trường Tài khoản lãi phải thu trên Loại khoản vay.
*(Số liệu minh họa: Số dư 100.000, Số dư ngoại tệ 100.000, Loại tiền tệ dòng bút toán USD, Loại tiền tệ thanh toán EUR, Buộc cần thanh toán 0.00, Ngày thanh toán 01/01/2024)*

> **Lưu ý:** Các trường **Tổng**, **Cần thanh toán** và **Phân bổ** sẽ hiển thị định dạng tiền tệ kèm theo đơn vị tiền tệ tương ứng khi có sự khác biệt về loại tiền tệ giữa thanh toán và dòng bút toán.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (18 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Nhãn | Label | Tên dòng thanh toán. | Tùy chỉnh Xboss |
| Trình tự | Sequence | Nhập trình tự hiển thị. | Tùy chỉnh Xboss |
| Thanh toán | Payment | Liên kết với thanh toán. | Tùy chỉnh Xboss |
| Hạng mục bút toán | Journal Items | Nhập hạng mục bút toán. | Tùy chỉnh Xboss |
| Tài khoản | Account | Nhập tài khoản kế toán. | Tùy chỉnh Xboss |
| Bút toán | Move Id | Nhập bút toán. | Tùy chỉnh Xboss |
| Trạng thái | Move State | Nhập trạng thái bút toán. | Tùy chỉnh Xboss |
| Tiền tệ thanh toán | Payment Currency | Nhập loại tiền tệ thanh toán. | Tùy chỉnh Xboss |
| Bút toán ngoại tệ | Journal Entry Currency | Nhập loại tiền tệ của bút toán. | Tùy chỉnh Xboss |
| Công ty | Company | Nhập công ty quản lý. | Tùy chỉnh Xboss |
| Tham chiếu | Reference | Nhập thông tin tham chiếu. | Tùy chỉnh Xboss |
| Ngày đến hạn | Due Date | Nhập ngày đến hạn. | Tùy chỉnh Xboss |
| Tổng | Total | Nhập tổng số tiền. | Tùy chỉnh Xboss |
| Cần thanh toán | To Pay | Nhập số tiền cần thanh toán. | Tùy chỉnh Xboss |
| Là ngoại lệ | Is Exception | - | Tùy chỉnh Xboss |
| Phân bổ | Allocate | Nhập số tiền phân bổ. | Tùy chỉnh Xboss |
| Buộc số tiền | Force Total | Nhập số tiền bắt buộc. | Tùy chỉnh Xboss |
| Buộc cần thanh toán | Force To Pay | Nhập số tiền bắt buộc cần thanh toán. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Nhãn | Tự lấy | lấy từ Hạng mục bút toán | - | Luôn sửa được |
| Trình tự | Người dùng nhập | mặc định 10 | - | Luôn sửa được |
| Thanh toán | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Hạng mục bút toán | Người dùng nhập | - | - | Luôn sửa được |
| Tài khoản | Tự lấy | lấy từ Hạng mục bút toán | - | Luôn sửa được |
| Bút toán | Tự lấy | lấy từ Hạng mục bút toán | - | Luôn sửa được |
| Trạng thái | Tự lấy | lấy từ Bút toán | - | Luôn sửa được |
| Tiền tệ thanh toán | Tự lấy | lấy từ Thanh toán | - | Không sửa tay (tự tính hoặc tự lấy) |
| Bút toán ngoại tệ | Tự lấy | lấy từ Hạng mục bút toán | - | Không sửa tay (tự tính hoặc tự lấy) |
| Công ty | Tự lấy | lấy từ Thanh toán | - | Không sửa tay (tự tính hoặc tự lấy) |
| Tham chiếu | Tự lấy | lấy từ Hạng mục bút toán | - | Luôn sửa được |
| Ngày đến hạn | Tự lấy | lấy từ Hạng mục bút toán | - | Luôn sửa được |
| Tổng | Tự tính | tự tính từ Hạng mục bút toán, Buộc số tiền (có lưu) | - | Luôn sửa được |
| Cần thanh toán | Tự tính | tự tính | - | Luôn sửa được |
| Là ngoại lệ | Tự tính | tự tính | - | Luôn sửa được |
| Phân bổ | Tự tính | tự tính từ Hạng mục bút toán, Thanh toán, Buộc cần thanh toán (có lưu) | - | Luôn sửa được |
| Buộc số tiền | Người dùng nhập | - | - | Luôn sửa được |
| Buộc cần thanh toán | Người dùng nhập | - | - | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Trình tự: mặc định 10

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Tổng, Phân bổ

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|



## Công thức tính

Mức tin cậy: [Code]

### Công thức tính

Phân bổ
Công thức:
- Nếu Buộc cần thanh toán khác 0.0: Phân bổ = Buộc cần thanh toán
- Nếu Buộc cần thanh toán bằng 0.0: Phân bổ = Giá trị tuyệt đối của Số dư ngoại tệ (nếu không cùng loại tiền tệ) hoặc Giá trị tuyệt đối của Số dư (nếu cùng loại tiền tệ)
- Nếu loại tiền tệ của Thanh toán khác với loại tiền tệ của dòng bút toán: Hệ thống thực hiện chuyển đổi loại tiền tệ cho Phân bổ dựa trên loại tiền tệ của Thanh toán, công ty của dòng bút toán và ngày của Thanh toán (nếu không có ngày thì lấy ngày hiện tại).

Tổng
Công thức:
- Nếu Buộc số tiền khác 0.0: Tổng = Buộc số tiền
- Nếu Buộc số tiền bằng 0.0: Tổng = Giá trị tuyệt đối của Số tiền (nếu không cùng loại tiền tệ) hoặc Giá trị tuyệt đối của Số dư (nếu cùng loại tiền tệ)

Là ngoại lệ
Công thức:
- Là ngoại lệ = True nếu (Hệ thống hỗ trợ khớp 3 bên và loại chứng từ là Hóa đơn mua hoặc Hoàn tiền mua và trường Giải phóng để thanh toán là Ngoại lệ) hoặc không có dòng bút toán nào.
- Trường hợp khác: Là ngoại lệ = False.

Cần thanh toán
Công thức:
- Nếu Buộc cần thanh toán khác 0.0: Cần thanh toán = Buộc cần thanh toán
- Nếu Buộc cần thanh toán bằng 0.0: Cần thanh toán = Giá trị tuyệt đối của Số dư ngoại tệ (nếu không cùng loại tiền tệ) hoặc Giá trị tuyệt đối của Số dư (nếu cùng loại tiền tệ)
- Nếu loại tiền tệ của Thanh toán khác với loại tiền tệ của dòng bút toán: Hệ thống hiển thị Cần thanh toán dưới dạng chuỗi gồm: Giá trị tuyệt đối của Số dư (theo loại tiền tệ của công ty) và Giá trị tuyệt đối của Số dư ngoại tệ (theo loại tiền tệ của dòng bút toán).
- Nếu cùng loại tiền tệ: Hệ thống hiển thị Cần thanh toán theo loại tiền tệ của dòng bút toán.

> **Lưu ý:** Các trường **Tổng**, **Cần thanh toán** và **Phân bổ** sẽ hiển thị định dạng tiền tệ kèm theo đơn vị tiền tệ tương ứng khi có sự khác biệt về loại tiền tệ giữa thanh toán và dòng bút toán.

Ví dụ minh họa
Số liệu minh họa:
- Số dư: 100.000
- Số dư ngoại tệ: 100.000
- Loại tiền tệ dòng bút toán: USD
- Loại tiền tệ thanh toán: EUR
- Buộc cần thanh toán: 0.00
- Ngày thanh toán: 01/01/2024

Kết quả:
- Phân bổ: Hệ thống chuyển đổi 100.000 USD sang EUR tại ngày 01/01/2024.
- Cần thanh toán: Hiển thị giá trị 100.000 (theo loại tiền tệ công ty) và (100.000) (theo loại tiền tệ USD).

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Phân bổ | "The payment amount cannot be negative and greather than zero." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Tiền tệ thanh toán | Không sửa tay (tự tính hoặc tự lấy) | Không |
| Bút toán ngoại tệ | Không sửa tay (tự tính hoặc tự lấy) | Không |
| Công ty | Không sửa tay (tự tính hoặc tự lấy) | Không |

Chi tiết chỉnh sửa và xóa

*   Thêm mới: Chưa xác định [?]
*   Xóa chứng từ: Chưa xác định [?]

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
| user | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Người dùng nội bộ có quyền Đọc, Ghi, Tạo và Xóa đối với dữ liệu đối tác thanh toán.

Quy tắc lọc bản ghi hiện chưa có quy định cụ thể [?]. Hệ thống áp dụng cơ chế gộp quyền: quyền truy cập mẫu dữ liệu được cộng gộp qua các nhóm, trong đó các quy tắc toàn cục phải thỏa mãn đồng thời, còn quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện.

Vì mẫu dữ liệu có trường Công ty và hệ thống có quy tắc lọc theo công ty, người dùng chỉ thấy dữ liệu của công ty đang chọn. Các trường, nút và menu sẽ được ẩn hoặc hiện dựa trên nhóm người dùng. Hệ thống hỗ trợ các chức năng chạy quyền hệ thống để thực hiện các tác vụ vượt phân quyền khi cần thiết.

Vai trò cụ thể của từng nhóm người dùng chưa được xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-124 | Trường Label không xuất hiện trên bất kỳ giao diện nào trong phạm vi quét. | Không ảnh hưởng đến nghiệp vụ vì trường này không được hiển thị cho người dùng. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_payment_counterpart.md#trường) | Giữ nguyên vì đây là trường bổ trợ cho hệ thống hoặc chưa được sử dụng. |
| HT-KT-125 | Trường Thứ tự không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_payment_counterpart.md#trường) | Giữ nguyên. |
| HT-KT-126 | Trường Dòng bút toán không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến chức năng nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_payment_counterpart.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các mục đích nội bộ hoặc hiển thị trên các view khác chưa được quét. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/account_payment_counterpart.md](../../_tech/ke_toan_tai_chinh/account_payment_counterpart.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
