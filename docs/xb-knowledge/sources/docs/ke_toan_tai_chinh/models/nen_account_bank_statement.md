---
title: Sao kê ngân hàng
linh_vuc: Kế toán & Tài chính
loai: chung_tu
model: account.bank.statement
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# Sao kê ngân hàng

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ Sao kê ngân hàng
- [Ai thao tác](#phân-quyền): Người dùng nhập liệu thông tin sao kê từ ngân hàng
- [Quy trình](#quy-trình): Nhập liệu thông tin sao kê từ ngân hàng, kiểm tra và đối chiếu dữ liệu, lưu trữ và quản lý lịch sử giao dịch
- [Trường và công thức chính](#công-thức-tính): Số dư đầu kỳ, Số dư cuối kỳ, Tiến trình AI (%), Trạng thái tiến trình AI, Mô tả vấn đề
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): A connector account can only have one statement checkpoint per date.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): Kế toán

## Hỏi đáp nhanh

#### Sao kê ngân hàng: Hệ thống tự động điền trường nào khi tạo mới?
Cách hỏi khác: Trường nào tự động điền khi tạo mới?
Hệ thống tự điền trường Dòng sao kê khi tạo mới.
Xem mục Giá trị tự động điền.

#### Sao kê ngân hàng: Làm thế nào để tính Số dư đầu kỳ?
Cách hỏi khác: Công thức tính Số dư đầu kỳ; Cách tính Số dư đầu kỳ?
Số dư đầu kỳ bằng Số dư cuối kỳ của chứng từ trước đó cộng với Tổng số tiền của các dòng nằm giữa chứng từ trước đó và chứng từ hiện tại. Nếu không tìm thấy chứng từ trước đó, Số dư đầu kỳ bằng giá trị Số dư đầu kỳ ban đầu của chứng từ.
Ví dụ số liệu minh họa: Nếu không tìm thấy chứng từ trước đó, Số dư đầu kỳ sẽ bằng giá trị Số dư đầu kỳ ban đầu của chứng từ.
Xem mục Công thức tính.

#### Sao kê ngân hàng: Làm thế nào để tính Số dư cuối kỳ?
Cách hỏi khác: Công thức tính Số dư cuối kỳ; Cách tính Số dư cuối kỳ?
Số dư cuối kỳ bằng Số dư đầu kỳ cộng với Tổng số tiền của các dòng thuộc chứng từ hiện tại có trạng thái Đã ghi sổ.
Xem mục Công thức tính.

#### Sao kê ngân hàng: Làm thế nào để tính Tiến trình AI (%)?
Cách hỏi khác: Cách tính Tiến trình AI; Công thức tính Tiến trình AI?
Tiến trình AI (%) bằng (Số dòng đã hoàn thành / Tổng số dòng gửi cho AI) * 100. Nếu tổng số dòng gửi cho AI bằng 0, Tiến trình AI (%) bằng 0.0. Kết quả được làm tròn đến 1 chữ số thập phân.
Ví dụ số liệu minh họa: Nếu có 10 dòng gửi cho AI và 5 dòng đã hoàn thành, Tiến trình AI (%) là 50.0%.
Xem mục Công thức tính.

#### Sao kê ngân hàng: Trạng thái tiến trình AI hiển thị như thế nào khi có dòng đang chờ?
Cách hỏi khác: Trạng thái tiến trình AI khi có dòng chờ; Hiển thị tiến trình AI như thế nào?
Trạng thái tiến trình AI hiển thị là "Số dòng đã hoàn thành/Tổng số dòng (Tiến trình AI%) - Đang xử lý trong nền...".
Ví dụ số liệu minh họa: Nếu có 10 dòng gửi cho AI, 5 dòng đang chờ, Trạng thái tiến trình AI là "0/10 lines (0.0%) - Processing in background...".
Xem mục Công thức tính.

#### Sao kê ngân hàng: Hệ thống hiển thị Mô tả vấn đề khi nào?
Cách hỏi khác: Khi nào hiện Mô tả vấn đề?; Điều kiện hiển thị Mô tả vấn đề?
Mô tả vấn đề hiển thị "Số dư bắt đầu không khớp với số dư cuối của chứng từ trước đó, hoặc thiếu một chứng từ trước đó." nếu không hợp lệ. Mô tả vấn đề hiển thị "Số dư hiện tại (Số dư cuối) không khớp với số dư cuối được chỉ định." nếu không hoàn tất.
Xem mục Công thức tính.

#### Sao kê ngân hàng: Số dư cuối kỳ được tính như thế nào?
Cách hỏi khác: Cách tính số dư cuối kỳ; Công thức tính số dư cuối kỳ
Số dư cuối kỳ bằng Số dư đầu kỳ cộng với Tổng số tiền của các dòng thuộc chứng từ hiện tại có trạng thái Đã ghi sổ. Xem mục Công thức tính.

#### Sao kê ngân hàng: Tiến trình AI (%) được tính như thế nào?
Cách hỏi khác: Cách tính phần trăm tiến trình AI; Công thức tính tiến trình AI
Tiến trình AI (%) bằng (Số dòng đã hoàn thành / Tổng số dòng gửi cho AI) * 100. Nếu tổng số dòng gửi cho AI bằng 0, Tiến trình AI (%) bằng 0.0. Ví dụ số liệu minh họa: Nếu có 10 dòng gửi cho AI và 5 dòng đã hoàn thành, Tiến trình AI (%) là 50.0%. Xem mục Công thức tính.

#### Sao kê ngân hàng: Trạng thái tiến trình AI hiển thị như thế nào?
Cách hỏi khác: Cách hiển thị trạng thái tiến trình AI
Nếu có dòng đang chờ, trạng thái là "Số dòng đã hoàn thành/Tổng số dòng (Tiến trình AI%) - Đang xử lý trong nền...". Nếu đã hoàn tất tất cả các dòng, trạng thái là "Số dòng đã hoàn tất/Tổng số dòng (100%) - Đã hoàn tất". Xem mục Công thức tính.

#### Sao kê ngân hàng: Mô tả vấn đề được hiển thị khi nào?
Cách hỏi khác: Cách hiển thị mô tả vấn đề
Nếu không hợp lệ, Mô tả vấn đề là "Số dư bắt đầu không khớp với số dư cuối của chứng từ trước đó, hoặc thiếu một chứng từ trước đó.". Nếu không hoàn tất, Mô tả vấn đề là "Số dư hiện tại (Số dư cuối) không khớp với số dư cuối được chỉ định.". Xem mục Công thức tính.

#### Sao kê ngân hàng: Trường Dòng sao kê được tự động điền như thế nào?
Cách hỏi khác: Dòng sao kê tự điền từ đâu; Có sửa được Dòng sao kê không
Trường Dòng sao kê tự điền lúc tạo mới. Chưa đủ dữ liệu trong tài liệu. Xem mục Giá trị tự động điền.

#### Sao kê ngân hàng: Ai có quyền chỉnh sửa bản ghi này?
Cách hỏi khác: Ai được quyền sửa; Phân quyền cho Sao kê ngân hàng
Người dùng thuộc nhóm Người dùng kế toán có quyền xem, chỉnh sửa, tạo mới và xóa bản ghi. Người dùng thuộc nhóm Nhân viên kế toán hoặc Người xem báo cáo chỉ có quyền xem. Xem mục Phân quyền.

## Cấu hình trước khi dùng

Đường dẫn menu: không có.
Danh mục cần khai báo trước:
- Công ty
- Tiền tệ
- Sổ nhật ký
- Bank Connector Account
- D Bank Connector Connection Id
- D Bank Connector Provider Id
Tham số cần bật: không có.
Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ này không có trường trạng thái.

Các bước chính của chức năng:
- Nhập liệu thông tin sao kê từ ngân hàng.
- Kiểm tra và đối chiếu dữ liệu.
- Lưu trữ và quản lý lịch sử giao dịch.

## Hướng dẫn thao tác

1. Chọn mục Sao kê ngân hàng.
2. Nhập nội dung vào trường Dòng sao kê.
3. Hệ thống yêu cầu nhập trường Dòng sao kê.

Kết quả: Hệ thống tạo mới bản ghi Sao kê ngân hàng.

## Kịch bản minh họa

Kịch bản này mô tả quá trình nhập và xử lý một chứng từ sao kê ngân hàng đơn giản với một dòng dữ liệu được gửi cho AI và đã hoàn thành xử lý.

Các bước thực hiện:
1. Nhập thông tin sao kê từ ngân hàng.
2. Hệ thống xác định các giá trị sau:
    - Số dư đầu kỳ: Vì không có chứng từ trước đó, hệ thống lấy giá trị từ trường Số dư đầu kỳ ban đầu của chứng từ.
    - Tiến trình AI (%): Hệ thống tính toán dựa trên số dòng đã hoàn thành và tổng số dòng gửi cho AI. Với 1 dòng gửi cho AI và 1 dòng đã hoàn thành, giá trị là 100.0%.
    - Trạng thái tiến trình AI: Hệ thống hiển thị "1/1 lines (100.0%) - Đã hoàn tất".
3. Hệ thống ghi nhận trạng thái Đã ghi sổ cho dòng dữ liệu.
4. Hệ thống tính toán Số dư cuối kỳ: Lấy Số dư đầu kỳ cộng với Tổng số tiền của dòng đã ghi sổ.
5. Chứng từ được tạo với các thông tin sau:
    - Số dư đầu kỳ: [Số liệu minh họa]
    - Số dư cuối kỳ: [Số liệu minh họa]
    - Tiến trình AI (%): 100.0%
    - Trạng thái tiến trình AI: 1/1 lines (100.0%) - Đã hoàn tất
    - Mô tả vấn đề: Trống.

Bút toán:
- Nợ: [Tài khoản lấy từ cấu hình]
- Có: [Tài khoản lấy từ cấu hình]
- Số tiền: [Số liệu minh họa]

### Sao kê ngân hàng có 10 dòng gửi cho AI và 5 dòng đang chờ

Kịch bản này mô tả quá trình nhập một chứng từ sao kê ngân hàng lớn với nhiều dòng dữ liệu, trong đó một phần dữ liệu vẫn đang trong quá trình xử lý của AI.

Các bước thực hiện:
1. Nhập thông tin sao kê từ ngân hàng.
2. Hệ thống xác định các giá trị sau:
    - Số dư đầu kỳ: Hệ thống tìm chứng từ trước đó cùng sổ nhật ký và tính toán dựa trên Số dư cuối kỳ của chứng từ đó cộng với Tổng số tiền của các dòng có trạng thái Đã ghi sổ nằm giữa.
    - Tiến trình AI (%): Hệ thống tính toán dựa trên số dòng đã hoàn thành và tổng số dòng gửi cho AI. Với 10 dòng gửi cho AI và 5 dòng đã hoàn thành, giá trị là 50.0%.
    - Trạng thái tiến trình AI: Hệ thống hiển thị "0/10 lines (0.0%) - Đang xử lý trong nền..." (do có 5 dòng đang chờ).
3. Hệ thống ghi nhận trạng thái Đã ghi sổ cho các dòng đã hoàn thành.
4. Hệ thống tính toán Số dư cuối kỳ: Lấy Số dư đầu kỳ cộng với Tổng số tiền của các dòng thuộc chứng từ hiện tại có trạng thái Đã ghi sổ.
5. Chứng từ được tạo với các thông tin sau:
    - Số dư đầu kỳ: [Số liệu minh họa]
    - Số dư cuối kỳ: [Số liệu minh họa]
    - Tiến trình AI (%): 50.0%
    - Trạng thái tiến trình AI: 0/10 lines (0.0%) - Đang xử lý trong nền...
    - Mô tả vấn đề: Trống.

Bút toán:
- Nợ: [Tài khoản lấy từ cấu hình]
- Có: [Tài khoản lấy từ cấu hình]
- Số tiền: [Số liệu minh họa]

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (20 trường); 2 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tham chiếu | Reference | - | Chuẩn Odoo |
| Ngày | Date | - | Chuẩn Odoo |
| Số dư đầu kỳ | Starting Balance | The opening balance of a statement is the closing balance from the preceding statement. | Chuẩn bị ghi đè |
| Số dư đã tính | Computed Balance | - | Chuẩn Odoo |
| Số dư cuối kỳ | Ending Balance | The closing balance is the actual amount remaining in the account journal. | Chuẩn bị ghi đè |
| Công ty | Company Id | - | Chuẩn Odoo |
| Tiền tệ | Currency Id | - | Chuẩn Odoo |
| Sổ nhật ký | Journal Id | - | Chuẩn Odoo |
| Dòng sao kê | Statement lines | - | Chuẩn Odoo |
| Hoàn tất | Is Complete | - | Chuẩn Odoo |
| Hợp lệ | Is Valid | - | Chuẩn Odoo |
| Mô tả vấn đề | Problem Description | - | Chuẩn Odoo |
| Tệp đính kèm | Attachments | - | Chuẩn Odoo |
| Bank Connector Account | Bank Connector Account | - | Tùy chỉnh Xboss |
| Bank Connector Checkpoint Date | Bank Connector Checkpoint Date | - | Tùy chỉnh Xboss |
| D Bank Connector Connection Id | D Bank Connector Connection Id | - | Tùy chỉnh Xboss |
| D Bank Connector Provider Id | D Bank Connector Provider Id | - | Tùy chỉnh Xboss |
| Đang chờ AI | Waiting for AI | - | Tùy chỉnh Xboss |
| Tiến trình AI (%) | AI Progress (%) | - | Tùy chỉnh Xboss |
| Trạng thái tiến trình AI | AI Progress Status | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tham chiếu | Tự tính | tự tính từ Create date (có lưu) | - | Luôn sửa được |
| Ngày | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Số dư đầu kỳ | Tự tính | tự tính từ Create date (có lưu) | - | Luôn sửa được |
| Số dư đã tính | Tự tính | tự tính từ Số dư đầu kỳ (có lưu) | - | Luôn sửa được |
| Số dư cuối kỳ | Tự tính | tự tính từ Số dư đầu kỳ (có lưu) | - | Luôn sửa được |
| Công ty | Tự lấy | lấy từ Sổ nhật ký | - | Luôn sửa được |
| Tiền tệ | Tự tính | tự tính từ Sổ nhật ký | - | Luôn sửa được |
| Sổ nhật ký | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Dòng sao kê | Người dùng nhập | tự điền lúc tạo mới | Luôn bắt buộc | Luôn sửa được |
| Hoàn tất | Tự tính | tự tính từ Số dư đã tính, Số dư cuối kỳ (có lưu) | - | Luôn sửa được |
| Hợp lệ | Tự tính | tự tính từ Số dư đã tính, Số dư cuối kỳ | - | Luôn sửa được |
| Mô tả vấn đề | Tự tính | tự tính từ Hợp lệ, Hoàn tất, Hợp lệ, Hoàn tất | - | Luôn sửa được |
| Tệp đính kèm | Người dùng nhập | - | - | Luôn sửa được |
| Bank Connector Account | Hệ thống điền | - | - | Không sửa tay |
| Bank Connector Checkpoint Date | Hệ thống điền | - | - | Không sửa tay |
| D Bank Connector Connection Id | Tự lấy | lấy từ Bank Connector Account | - | Không sửa tay (tự tính hoặc tự lấy) |
| D Bank Connector Provider Id | Tự lấy | lấy từ D Bank Connector Connection Id | - | Không sửa tay (tự tính hoặc tự lấy) |
| Đang chờ AI | Tự tính | tự tính | - | Luôn sửa được |
| Tiến trình AI (%) | Tự tính | tự tính | - | Luôn sửa được |
| Trạng thái tiến trình AI | Tự tính | tự tính | - | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Dòng sao kê: tự điền lúc tạo mới

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Tham chiếu, Ngày, Chỉ mục dòng đầu tiên, Số dư đầu kỳ, Số dư đã tính, Số dư cuối kỳ, Sổ nhật ký, Hoàn tất

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|



## Công thức tính

Số dư đầu kỳ
Công thức: Số dư đầu kỳ = Số dư cuối kỳ của chứng từ trước đó (cùng sổ nhật ký) + Tổng số tiền của các dòng nằm giữa chứng từ trước đó và chứng từ hiện tại.
- Số dư cuối kỳ của chứng từ trước đó: Lấy từ chứng từ có chỉ mục dòng đầu tiên nhỏ hơn Chỉ mục dòng đầu tiên của chứng từ hiện tại và thuộc cùng sổ nhật ký.
- Tổng số tiền của các dòng nằm giữa: Tổng số tiền của các dòng có trạng thái Đã ghi sổ và có chỉ mục dòng nằm giữa chỉ mục dòng đầu tiên của chứng từ trước đó và chỉ mục dòng đầu tiên của chứng từ hiện tại.
- Trường hợp biên: Nếu không tìm thấy chứng từ trước đó, Số dư đầu kỳ sẽ bằng giá trị Số dư đầu kỳ ban đầu của chứng từ.
- Làm tròn: Không có.
- Ngày: Không có.
- Tỷ giá: Không có.

Số dư cuối kỳ
Công thức: Số dư cuối kỳ = Số dư đầu kỳ + Tổng số tiền của các dòng thuộc chứng từ hiện tại có trạng thái Đã ghi sổ.
- Làm tròn: Không có.
- Ngày: Không có.
- Tỷ giá: Không có.

Tiến trình AI (%)
Công thức: Tiến trình AI (%) = (Số dòng đã hoàn thành / Tổng số dòng gửi cho AI) * 100.
- Số dòng đã hoàn thành: Số dòng có trạng thái Đã hoàn thành hoặc Trạng thái lỗi.
- Tổng số dòng gửi cho AI: Tổng số dòng có thuộc tính tham chiếu nhập khẩu AI.
- Trường hợp biên: Nếu tổng số dòng gửi cho AI bằng 0, Tiến trình AI (%) bằng 0.0.
- Làm tròn: Làm tròn đến 1 chữ số thập phân.
- Ngày: Không có.
- Tỷ giá: Không có.
- Số liệu minh họa: Nếu có 10 dòng gửi cho AI và 5 dòng đã hoàn thành, Tiến trình AI (%) là 50.0%.

Trạng thái tiến trình AI
Công thức:
- Nếu có dòng đang chờ: Trạng thái tiến trình AI = "Số dòng đã hoàn thành/Tổng số dòng (Tiến trình AI%) - Đang xử lý trong nền..."
- Nếu đã hoàn thành tất cả các dòng: Trạng thái tiến trình AI = "Số dòng đã hoànất/Tổng số dòng (100%) - Đã hoàn tất"
- Các trường hợp khác: Trống.
- Số liệu minh họa: Nếu có 10 dòng gửi cho AI, 5 dòng đang chờ, Trạng thái tiến trình AI là "0/10 lines (0.0%) - Processing in background...".

Mô tả vấn đề
Công thức:
- Nếu không hợp lệ: Mô tả vấn đề = "Số dư bắt đầu không khớp với số dư cuối của chứng từ trước đó, hoặc thiếu một chứng từ trước đó."
- Nếu không hoàn tất: Mô tả vấn đề = "Số dư hiện tại (Số dư cuối) không khớp với số dư cuối được chỉ định."
- Trường hợp biên: Nếu không thỏa mãn cả hai điều kiện trên, Mô tả vấn đề là trống.
- Làm tròn: Không có.
- Ngày: Không có.
- Tỷ giá: Không có.

Hợp lệ
Công thức: Không có.

Hoàn tất
Công thức: Không có.

Đang chờ AI
Công thức: Không có.

Số dư đã tính
Công thức: Không có.

Ngày
Công thức: Không có.

Chỉ mục dòng đầu tiên
Công thức: Không có.

Tiền tệ
Công thức: Không có.

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu (ràng buộc cơ sở dữ liệu) | "A connector account can only have one statement checkpoint per date." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Bank Connector Account | Tất cả | Không sửa tay |
| Bank Connector Checkpoint Date | Tất cả | Không sửa tay |
| D Bank Connector Connection Id | Tất cả | Không sửa tay (tự tính hoặc tự lấy) |
| D Bank Connector Provider Id | Tất cả | Không sửa tay (tự tính hoặc tự lấy) |

Thêm và xóa chứng từ

*   Thêm: Chưa xác định [?].
*   Xóa: Chưa xác định [?].

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Mức tin cậy: [?]

### Liên kết phân hệ khác

Hệ thống thực hiện các hành động liên kết khi tạo hoặc ghi dữ liệu cho chứng từ Sao kê ngân hàng.

Hiện tại, các hành động liên kết đến các phân hệ kế toán, kho, dự án, lương chưa được xác định [?].

## Báo cáo liên quan

Mức tin cậy: [UI]

### Sao kê ngân hàng

Truy cập và quyền xem
Truy cập tại menu Kế toán. Quyền xem chưa xác định [?].

Tham số lọc
Không có.

Nguồn dữ liệu và điều kiện chọn dòng
Dữ liệu từ báo cáo Sao kê ngân hàng.

Định dạng và khổ giấy
Định dạng PDF. Khổ giấy Euro Bank Statement.

In nhiều bản ghi
Không có.

Ngôn ngữ in
Không có.

Lưu bản in thành tệp đính kèm
Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Show Accounting Features - Readonly | có | - | - | - |
| Billing | có | - | - | - |
| Show Full Accounting Features | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn do quy tắc lọc áp dụng cho mọi người. Quy tắc lọc theo công ty được áp dụng vì mẫu dữ liệu có trường công ty.

Quyền truy cập được gộp từ các nhóm người dùng. Người dùng thuộc nhóm Người dùng kế toán có quyền xem, chỉnh sửa, tạo mới và xóa bản ghi. Người dùng thuộc nhóm Nhân viên kế toán hoặc Người xem báo cáo chỉ có quyền xem. Các nhóm quyền này được kế thừa từ nhóm người dùng cơ bản.

Hệ thống ẩn các trường, nút và menu dựa trên nhóm người dùng. Các chức năng chạy quyền hệ thống cho phép thực hiện hành động vượt phân quyền. Vai trò cụ thể của từng nhóm người dùng chưa xác định [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Dòng sao kê | Danh sách dòng con của chứng từ | Dòng sao kê ngân hàng |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-064 | Trường Bank Connector Account và Bank Connector Checkpoint Date hiện diện trong hệ thống nhưng không được hiển thị trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với các trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_bank_statement.md#trường) | cần hỏi khách |
| HT-KT-065 | Trường Ngày kiểm tra của kết nối ngân hàng không xuất hiện trên giao diện người dùng. | - | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_bank_statement.md#trường) | Giữ nguyên vì trường này được định nghĩa để phục vụ mục đích kỹ thuật hoặc báo cáo. |
| HT-KT-066 | Trường Kết nối ngân hàng không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ vì trường này chỉ dùng để lưu trữ dữ liệu liên quan đến kết nối ngân hàng. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_bank_statement.md#trường) | Giữ nguyên vì trường này được thiết lập để lưu trữ dữ liệu liên quan đến kết nối ngân hàng. |
| HT-KT-067 | Trường Nhà cung cấp kết nối ngân hàng không xuất hiện trên bất kỳ giao diện người dùng nào. | Không ảnh hưởng đến nghiệp vụ vì trường này chỉ dùng để lưu trữ dữ liệu. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_bank_statement.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các logic xử lý ngầm. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/account_bank_statement.md](../../_tech/ke_toan_tai_chinh/account_bank_statement.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
