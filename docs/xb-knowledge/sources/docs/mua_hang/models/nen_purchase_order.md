---
title: Đơn mua hàng
linh_vuc: Kế toán & Tài chính
loai: chung_tu
model: purchase.order
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# Đơn mua hàng

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Yêu cầu báo giá
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): RFQ -> RFQ đã gửi -> To Approve -> Đơn mua hàng -> Đã khoá / Đã hủy
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Confirm Order, Approve Order, Create Bill, Confirm Receipt Date, Send PO by Email, Cancel, Lock, Unlock, Receive Products, Create Customs Clearance Request, Create Subcontractor Contract, Request Advance Payments, Create Amendment
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): Purchase

## Hỏi đáp nhanh

#### Đơn mua hàng: Làm thế nào để khóa đơn mua hàng?
Cách hỏi khác: Cách khóa đơn hàng; Nút khóa đơn hàng nằm ở đâu?
Nhấn nút Lock. Hệ thống khóa đơn mua hàng để ngăn chỉnh sửa khi trạng thái hiện tại khác Đơn mua hàng.
Xem mục Khóa Đơn mua hàng.

#### Đơn mua hàng: Tại sao không thấy nút Lập hóa đơn?
Cách hỏi khác: Tại sao không lập được hóa đơn?; Nút Create Bill không hiển thị?
Nút này chỉ hiển thị khi trạng thái không thuộc (Đơn mua hàng, Đã khoá) hoặc trạng thái thanh toán thuộc (Không có gì để lập hóa đơn, Đã thanh toán hết).
Xem mục Lập hóa đơn cho Đơn mua hàng.

#### Đơn mua hàng: Làm thế nào để hủy đơn hàng?
Cách hỏi khác: -
Cách hỏi khác; Cách hủy đơn mua hàng?
Nhấn nút Cancel. Hệ thống chuyển trạng thái đơn hàng sang Đã hủy khi trạng thái hiện tại không thuộc (RFQ, To Approve, RFQ đã gửi, Đơn mua hàng).
Xem mục Hủy Đơn mua hàng.

#### Đơn mua hàng: Làm thế nào để mở khóa đơn hàng?
Cách hỏi khác: -
Cách hỏi khác; Cách mở khóa đơn hàng?
Nhấn nút Unlock. Hệ thống mở khóa đơn mua hàng cho phép chỉnh sửa khi trạng thái hiện tại khác Đã khoá.
Xem mục Mở khóa Đơn mua hàng.

#### Đơn mua hàng: Làm thế nào để nhận hàng?
Cách hỏi khác: -
Cách hỏi khác; Cách nhận sản phẩm?
Nhấn nút Receive Products. Hệ thống cập nhật trạng thái đơn hàng thành Đã giao khi trạng thái hiện tại là Đã giao hoặc trạng thái không thuộc (Đơn mua hàng, Đã khoá) hoặc số lượng lô hàng đang nhập là 0.
Xem mục Nhận hàng.

#### Đơn mua hàng: Làm thế nào để tạo yêu cầu thông quan?
Cách hỏi khác: -
Cách hỏi khác; Cách tạo yêu cầu thông quan?
Nhấn nút Create Customs Clearance Request. Hệ thống tạo yêu cầu thông quan cho đơn hàng khi số tài liệu thông quan hoặc không Yêu cầu thông quan hoặc không Nhập khẩu nước ngoài hoặc trạng thái không thuộc [Đơn mua hàng, Đã khoá].
Xem mục Tạo yêu cầu thông quan.

#### Đơn mua hàng: Làm thế nào để khóa đơn hàng để ngăn chỉnh sửa?
Cách hỏi khác: Cách khóa đơn hàng; Khóa đơn hàng
Nhấn nút Lock để khóa đơn hàng. Hệ thống sẽ ngăn chặn việc chỉnh sửa đơn hàng sau khi thực hiện.
Xem mục Khóa Đơn mua hàng.

#### Đơn mua hàng: Làm thế nào để mở khóa đơn hàng?
Cách hỏi khác: Cách mở khóa đơn hàng; Unlock đơn hàng
Nhấn nút Unlock để mở khóa đơn hàng. Hệ thống cho phép chỉnh sửa đơn hàng sau khi thực hiện.
Xem mục Mở khóa Đơn mua hàng.

#### Đơn mua hàng: Làm thế nào để tạo hóa đơn cho đơn hàng?
Cách hỏi khác: Cách lập hóa đơn; Tạo hóa đơn từ đơn mua hàng
Nhấn nút Create Bill để hệ thống tạo hóa đơn dựa trên dữ liệu đơn mua hàng. Nút này chỉ hiển thị khi trạng thái không thuộc (Đơn mua hàng, Đã khoá) hoặc trạng thái thanh toán thuộc (Không có gì để lập hóa đơn, Đã thanh toán hết).
Xem mục Lập hóa đơn cho Đơn mua hàng.

#### Đơn mua hàng: Làm thế nào để nhận hàng?
Cách hỏi khác: Cách nhận hàng; Nhận hàng vào hệ thống
Nhấn nút Receive Products để hệ thống cập nhật trạng thái đơn hàng thành Đã giao. Điều kiện áp dụng khi đơn hàng ở trạng thái Đã giao hoặc trạng thái không thuộc (Đơn mua hàng, Đã khoá) hoặc số lượng lô hàng đang nhập là 0.
Xem mục Nhận hàng.

#### Đơn mua hàng: Làm thế nào để tạo yêu cầu thông quan?
Cách hỏi khác: Tạo yêu cầu thông quan; Tạo yêu cầu hải quan
Nhấn nút Create Customs Clearance Request để hệ thống tạo yêu cầu thông quan cho đơn hàng. Điều kiện áp dụng khi có số tài liệu thông quan hoặc không yêu cầu thông quan hoặc không nhập khẩu nước ngoài hoặc trạng thái không thuộc [Đơn mua hàng, Đã khoá].
Xem mục Tạo yêu cầu thông quan.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập menu theo đường dẫn: Purchase → Orders → Requests for Quotation.

Các danh mục cần khai báo trước bao gồm:
- Contractor Rating Answer Id
- Nhà cung cấp
- Địa chỉ dropship
- Tiền tệ
- Vị trí tài chính
- Quốc gia tính thuế
- Điều khoản thanh toán
- Incoterm
- Sản phẩm
- Bên mua
- Công ty
- Requisitions
- Hợp đồng khung
- Giao hàng đến
- Nhật ký hoá đơn
- Purchase Order Note Template
- Phiếu giá IPC
- Phiếu kho
- Loại / Phân loại
- Sub Contractor Job
- Đơn bán liên công ty
- Liên kết tạm ứng
- Dự án
- Đơn mua hàng gốc
- Progress Report Approver

Các tham số cần bật chưa xác định [?].

Cách cấp số chứng từ chưa xác định [?].

## Quy trình

RFQ -> RFQ đã gửi -> To Approve -> Đơn mua hàng -> Đã khoá / Đã hủy

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| RFQ | RFQ đã gửi | Send by Email | - | Trạng thái khác RFQ |
| RFQ đã gửi | To Approve | Confirm Order | - | Trạng thái khác RFQ đã gửi |
| To Approve | Đơn mua hàng | Approve Order | Administrator | Trạng thái khác To Approve |
| Đơn mua hàng | Đã khoá | Lock | - | Trạng thái khác Đơn mua hàng |
| Đơn mua hàng | Đã hủy | Cancel | - | Trạng thái không thuộc (RFQ, To Approve, RFQ đã gửi, Đơn mua hàng) |
| Đã hủy | RFQ | Set to Draft | - | Trạng thái khác Đã hủy |
| Đã khoá | Đơn mua hàng | Unlock | Administrator | Trạng thái khác Đã khoá |
| RFQ | - | Print RFQ | user | Trạng thái khác RFQ |
| RFQ đã gửi | - | Re-Send by Email | - | Trạng thái khác RFQ đã gửi |
| Đơn mua hàng | - | Send PO by Email | - | Trạng thái khác Đơn mua hàng |
| Đơn mua hàng | - | Confirm Receipt Date | - | Trạng thái không thuộc (Đơn mua hàng, Đã khoá) hoặc Nhắc nhở đã xác nhận hoặc không Ngày hàng về dự kiến |
| RFQ | - | Gửi RFQ | - | luôn |
| Đơn mua hàng | - | Create Bill | - | Trạng thái không thuộc (Đơn mua hàng, Đã khoá) hoặc Trạng thái thanh toán thuộc (Không có gì để lập hoá đơn, Đã thanh toán hết) |
| Đơn mua hàng | - | Create Bills | - | luôn |
| Đơn mua hàng | - | Create Bill | - | Trạng thái không thuộc (Đơn mua hàng, Đã khoá) hoặc Trạng thái thanh toán thuộc (Không có gì để lập hoá đơn, Đã thanh toán hết) |
| Đơn mua hàng | - | Create Bills from Receipts | - | luôn |
| Đơn mua hàng | - | Create Bill from Receipts | - | Trạng thái không thuộc (Đơn mua hàng, Đã khoá) |
| Đơn mua hàng | - | Create Receipt | purchase receipts | (Chỉ tổng biên lai > 0) hoặc (Trạng thái không thuộc (Đơn mua hàng, Đã khoá)) hoặc (Trạng thái thanh toán thuộc (Không có gì để lập hoá đơn, Đã thanh toán hết)) |
| Đơn mua hàng | - | Create Receipts | purchase receipts | luôn |
| Đơn mua hàng | - | Receive Products | User | Đã giao hoặc Trạng thái không thuộc (Đơn mua hàng, Đã khoá) hoặc Số lượng lô hàng đang nhập là 0 |
| Đơn mua hàng | - | Xem phiếu nhập kho | User | Số lượng lô hàng đang nhập là 0 |
| Đơn mua hàng | - | Xem phiếu nhập kho nhà thầu | User | Số lượng lô hàng đang nhập là 0 |
| Đơn mua hàng | - | Create Customs Clearance Request | User | Số tài liệu thông quan hoặc không Yêu cầu thông quan hoặc không Nhập khẩu nước ngoài hoặc Trạng thái không thuộc [Đơn mua hàng, Đã khoá] |
| Đơn mua hàng | - | Xem tờ khai hải quan | User | Số tài liệu thông quan là 0 |
| Đơn mua hàng | - | Create Subcontractor Contract | - | Là hợp đồng nhà thầu là đúng hoặc Trạng thái khác Đơn mua hàng |
| Đơn mua hàng | - | Xem hợp đồng nhà thầu | - | Là hợp đồng nhà thầu là đúng |
| Đơn mua hàng | - | Create Vendor IPC | - | Là hợp đồng nhà thầu khác đúng |
| Đơn mua hàng | - | Xem Vendor IPC | - | Là hợp đồng nhà thầu khác đúng |
| Đơn mua hàng | - | Request Advance Payments | - | Trạng thái không thuộc [Đơn mua hàng, Đã khoá] hoặc Trạng thái thanh toán là Đã thanh toán hết |
| Đơn mua hàng | - | Xem yêu cầu quy trình | - | SL Đề nghị là 0 |
| Đơn mua hàng | - | Xem dòng chi phí công việc | - | Là hợp đồng nhà thầu là đúng |
| Đơn mua hàng | - | Confirm | - | Contract Status khác Draft |
| Đơn mua hàng | - | Close Contract | - | Contract Status khác In Progress |
| Đơn mua hàng | - | Reopen | Administrator | Contract Status khác Completed |
| Đơn mua hàng | - | Create Vendor IPC | - | Contract Status khác In Progress |
| Đơn mua hàng | - | Set To Draft | - | Contract Status khác Đã hủy |
| Đơn mua hàng | - | Create Amendment | - | Trạng thái không thuộc (Đơn mua hàng, Đã khoá) |
| Đơn mua hàng | - | Inbound Bill (OCR) | - | Trạng thái không thuộc (Đơn mua hàng, Đã khoá) |
| Đơn mua hàng | - | Xem yêu cầu hóa đơn đến | - | luôn |
| Đơn mua hàng | - | Xem hóa đơn đến | - | luôn |
| Đơn mua hàng | - | Xem đơn bán hàng | sale salesman | Số lượng bán hàng nguồn là 0 |
| Đơn mua hàng | - | Cập nhật phân bổ phân tích | analytic accounting | Trạng thái khác RFQ |
| Đơn mua hàng | - | Import Purchase Order Line | security purchase order | Trạng thái không thuộc [RFQ, RFQ đã gửi, Đơn mua hàng] |
| Đơn mua hàng | - | Advance Payment | advance payment purchase | Trạng thái không thuộc [Đơn mua hàng, to_approve] |
| Đơn mua hàng | - | Xem đơn mua phí về kho | - | không Đơn mua phí về kho |
| Đơn mua hàng | - | Xem chi phí về kho | - | SL phí về kho là 0 |
| Đơn mua hàng | - | Create Alternative | - | luôn |
| Đơn mua hàng | - | Compare Product Lines | - | không Đơn mua hàng dự trù |
| Đơn mua hàng | - | Xem lịch sử mua hàng | - | theo điều kiện trên màn hình |
| Đơn mua hàng | - | Xem báo cáo dự báo sản phẩm | - | theo điều kiện trên màn hình |
| Đơn mua hàng | - | Báo cáo chậm trễ nhà cung cấp | - | Trạng thái thuộc [Đơn mua hàng, Đã khoá] hoặc không Nhà cung cấp |
| Đơn mua hàng | - | Budget | - | không Is Analytic hoặc Is Above Budget |
| Đơn mua hàng | - | Xem đối chiếu thanh toán | Billing | Số tiền tạm ứng là 0 |
| Đơn mua hàng | - | Xem thanh toán trước | Billing | SL thanh toán là 0 |
| Đơn mua hàng | - | Xem sửa đổi | - | Amendment Count là 0 |
| Đơn mua hàng | - | Xem yêu cầu thanh toán trước | - | SL Đề nghị là 0 |
| Đơn mua hàng | - | Task Deliverable | - | không Có dịch vụ |
| Đơn mua hàng | - | Xem đơn bán hàng | sale salesman | Số lượng bán hàng nguồn là 0 |
| Đơn mua hàng | - | Xem đơn mua phí về kho | - | không Đơn mua phí về kho |
| Đơn mua hàng | - | Xem chi phí về kho | - | SL phí về kho là 0 |
| Đơn mua hàng | - | Xem đơn bán hàng | sale salesman | Số lượng bán hàng nguồn là 0 |
| Đơn mua hàng | - | Xem đơn bán hàng | sale salesman | Số lượng bán hàng nguồn là 0 |
| Đơn mua hàng | - | Xem đơn bán hàng | sale salesman | Số lượng bán hàng nguồn là 0 |
| Đơn mua hàng | - | Xem đơn bán hàng | sale salesman | Số lượng bán hàng nguồn là 0 |
| Đơn mua hàng | - | Xem đơn bán hàng | sale salesman | Số lượng bán hàng nguồn là 0 |
| Đơn mua hàng | - | Xem đơn bán hàng | sale salesman | Số lượng bán hàng nguồn là 0 |
| Đơn mua hàng | - | Xem đơn bán hàng | sale salesman | Số lượng bán hàng nguồn là 0 |
| Đơn mua hàng | - | Xem đơn bán hàng | sale salesman | Số lượng bán hàng nguồn là 0 |
| Đơn mua hàng | - | Xem đơn bán hàng | sale salesman | Số lượng bán hàng nguồn là 0 |
| Đơn mua hàng | - | Xem đơn bán hàng | sale salesman | Số lượng bán hàng nguồn là 0 |
| Đơn mua hàng | - | Xem đơn bán hàng | sale salesman | Số lượng bán hàng nguồn là 0 |
| Đơn mua hàng | - | Xem đơn bán hàng | sale salesman | Số lượng bán hàng nguồn là 0 |
| Đơn mua hàng | - | Xem đơn bán hàng | sale salesman | Số lượng bán hàng nguồn là 0 |
| Đơn mua hàng | - | Xem đơn bán hàng | sale salesman | Số lượng bán hàng nguồn là 0 |
| Đơn mua hàng | - | Xem đơn bán hàng | sale salesman | Số lượng bán hàng nguồn là 0 |
| Đơn mua hàng | - | Xem đơn bán hàng | sale salesman | Số lượng bán hàng nguồn là 0 |
| Đơn mua hàng | - | Xem đơn bán hàng | sale salesman | Số lượng bán hàng nguồn là 0 |
| Đơn mua hàng | - | Xem đơn bán hàng | sale salesman | Số lượng bán hàng nguồn là 0 |
| Đơn mua hàng | - | Xem đơn bán hàng | sale salesman | Số lượng bán hàng nguồn là 0 |
| Đơn mua hàng | - | Xem đơn bán hàng | sale salesman | Số lượng bán hàng nguồn là 0 |
| Đơn mua hàng | - | Xem đơn bán hàng | sale salesman | Số lượng bán hàng nguồn là 0 |
| Đơn mua hàng | - | Xem đơn bán hàng | sale salesman | Số lượng bán hàng nguồn là 0 |
| Đơn mua hàng | - | Xem đơn bán hàng | sale salesman | Số lượng bán hàng nguồn là 0 |
| Đơn mua hàng | - | Xem đơn bán hàng | sale salesman | Số lượng bán hàng nguồn là 0 |
| Đơn mua hàng | - | Xem đơn bán hàng | sale salesman | Số lượng bán hàng nguồn là 0 |
| Đơn mua hàng | - | Xem đơn bán hàng | sale salesman | Số lượng bán hàng nguồn là 0 |
| Đơn mua hàng | - | Xem đơn bán hàng | sale salesman | Số lượng bán hàng nguồn là 0 |
| Đơn mua hàng | - | Xem đơn bán hàng | sale salesman | Số lượng bán hàng nguồn là 0 |
| Đơn mua hàng | - | Xem đơn bán hàng | sale salesman | Số lượng bán hàng nguồn là 0 |
| Đơn mua hàng | - | Xem đơn bán hàng | sale salesman | Số lượng bán hàng nguồn là 0 |
| Đơn mua hàng | - | Xem đơn bán hàng | sale salesman | Số lượng bán hàng nguồn là 0 |
| Đơn mua hàng | - | Xem đơn bán hàng | sale salesman | Số lượng bán hàng nguồn là 0 |
| Đơn mua hàng | - | Xem đơn bán hàng | sale salesman | Số lượng bán hàng nguồn là 0 |
| Đơn mua hàng | - | Xem đơn bán hàng | sale salesman | Số lượng bán hàng nguồn là 0 |
| Đơn mua hàng | - | Xem đơn bán hàng | sale salesman | Số lượng bán hàng nguồn là 0 |
| Đơn mua hàng | - | Xem đơn bán hàng | sale salesman | Số lượng bán hàng nguồn là 0 |
| Đơn mua hàng | - | Xem đơn bán hàng | sale salesman | Số lượng bán hàng nguồn là 0 |
| Đơn mua hàng | - | Xem đơn bán hàng | sale salesman | Số lượng bán hàng nguồn là 0 |
| Đơn mua hàng | - | Xem đơn bán hàng | sale salesman | Số lượng bán hàng nguồn là 0 |
| Đơn mua hàng | - | Xem đơn bán hàng | sale salesman | Số lượng bán hàng nguồn là 0 |
| Đơn mua hàng | - | Xem đơn bán hàng | sale salesman | Số lượng bán hàng nguồn là 0 |
| Đơn mua hàng | - | Xem đơn bán hàng | sale salesman | Số lượng bán hàng nguồn là 0 |
| Đơn mua hàng | - | Xem đơn bán hàng | sale salesman | Số lượng bán hàng nguồn là 0 |
| Đơn mua hàng | - | Xem đơn bán hàng | sale salesman | Số lượng bán hàng nguồn là 0 |
| Đơn mua hàng | - | Xem đơn bán hàng | sale salesman | Số lượng bán hàng nguồn là 0 |
| Đơn mua hàng | - | Xem đơn bán hàng | sale salesman | Số lượng bán hàng nguồn là 0 |
| Đơn mua hàng | - | Xem đơn bán hàng | sale salesman | Số lượng bán hàng nguồn là 0 |
| Đơn mua hàng | - | Xem đơn bán hàng | sale salesman | Số lượng bán hàng nguồn là 0 |
| Đơn mua hàng | - | Xem đơn bán hàng |

## Hướng dẫn thao tác

1. Nhấn nút Confirm Order.
2. Hệ thống chuyển trạng thái đơn hàng sang Đơn mua hàng.

### Phê duyệt Đơn mua hàng
1. Nhấn nút Approve Order.
2. Hệ thống cập nhật trạng thái đơn hàng.

### Lập hóa đơn cho Đơn mua hàng
1. Nhấn nút Create Bill.
2. Hệ thống tạo hóa đơn dựa trên dữ liệu đơn mua hàng.

> **Lưu ý:** Nút này chỉ hiển thị khi trạng thái không thuộc (Đơn mua hàng, Đã khoá) hoặc trạng thái thanh toán thuộc (Không có gì để lập hóa đơn, Đã thanh toán hết).

### Xác nhận ngày hàng về
1. Nhấn nút Confirm Receipt Date.
2. Hệ thống cập nhật trường Nhắc nhở đã xác nhận.

### Gửi Đơn mua hàng qua Email
1. Nhấn nút Send PO by Email.
2. Hệ thống gửi thông tin đơn mua hàng qua email.

### Hủy Đơn mua hàng
1. Nhấn nút Cancel.
2. Hệ thống chuyển trạng thái đơn hàng sang Đã hủy.

### Khóa Đơn mua hàng
1. Nhấn nút Lock.
2. Hệ thống khóa đơn mua hàng để ngăn chỉnh sửa.

### Mở khóa Đơn mua hàng
1. Nhấn nút Unlock.
2. Hệ thống mở khóa đơn mua hàng cho phép chỉnh sửa.

### Nhận hàng
1. Nhấn nút Receive Products.
2. Hệ thống cập nhật trạng thái đơn hàng thành Đã giao.

### Tạo yêu cầu thông quan
1. Nhấn nút Create Customs Clearance Request.
2. Hệ thống tạo yêu cầu thông quan cho đơn hàng.

### Tạo hợp đồng nhà thầu
1. Nhấn nút Create Subcontractor Contract.
2. Hệ thống tạo hợp đồng nhà thầu mới.

### Yêu cầu thanh toán tạm ứng
1. Nhấn nút Request Advance Payments.
2. Hệ thống tạo yêu cầu thanh toán tạm ứng cho đơn hàng.

### Tạo bản sửa đổi
1. Nhấn nút Create Amendment.
2. Hệ thống tạo bản sửa đổi cho đơn hàng.

### Nhập hóa đơn đến (OCR)
1. Nhấn nút Inbound Bill (OCR).
2. Hệ thống thực hiện trích xuất dữ liệu hóa đơn bằng công nghệ OCR.

## Kịch bản minh họa

Kịch bản này mô tả quá trình từ một yêu cầu báo giá (RFQ) được gửi đi đến khi đơn hàng được phê duyệt chính thức bởi quản trị viên.

1. Gửi yêu cầu báo giá: Người dùng tạo yêu cầu báo giá và nhấn nút Gửi RFQ hoặc Send by Email. Hệ thống chuyển trạng thái từ RFQ sang RFQ đã gửi.
2. Xác nhận đơn hàng: Người dùng nhấn nút Confirm Order trên đơn hàng có trạng thái RFQ đã gửi. Hệ thống kiểm tra loại mua hàng, nếu là tài sản công cụ thì thực hiện xác thực các dòng tài sản. Trạng thái chuyển sang To Approve.
3. Phê duyệt đơn hàng: Người dùng có quyền Administrator nhấn nút Approve Order.
   - Hệ thống kiểm tra quyền phê duyệt dựa trên cấu hình quy trình phê duyệt của công ty.
   - Hệ thống kiểm tra sản phẩm Landed Cost: Nếu sản phẩm Landed Cost không có ngày đặt hàng dự kiến, hệ thống báo lỗi và không cho phép tạo đơn hàng.
   - Hệ thống cập nhật trạng thái thành Đơn mua hàng và ghi nhận ngày phê duyệt.
   - Nếu công ty có cấu hình khóa đơn hàng, hệ thống tự động chuyển trạng thái thành Đã khoá.
   - Hệ thống tạo phiếu nhập kho (Picking) cho các sản phẩm thuộc loại sản phẩm hoặc vật tư tiêu hao.
   - Hệ thống thực hiện các xử lý bổ sung như tạo đơn bán hàng liên công ty, thêm nhà cung cấp vào sản phẩm và lập lịch hoạt động cho yêu cầu vật tư.
4. Kết quả: Trạng thái đơn hàng chuyển thành Đơn mua hàng. Hệ thống sinh phiếu nhập kho và ghi nhận bút toán Nợ/Có theo trường cấu hình.

### Kịch bản hủy đơn hàng

Kịch bản này mô tả quá trình hủy một đơn hàng khi chưa có hóa đơn nhà cung cấp nào được tạo.

1. Chuẩn bị hủy: Đơn hàng đang ở trạng thái RFQ và chưa có hóa đơn nhà cung cấp nào liên quan.
2. Thực hiện hủy: Người dùng nhấn nút Cancel trên đơn hàng.
3. Kiểm tra điều kiện:
   - Hệ thống kiểm tra các hóa đơn nhà cung cấp liên quan. Vì chưa có hóa đơn nào, hệ thống cho phép tiếp tục.
   - Hệ thống kiểm tra các dòng đơn hàng có chuyển động (move) ở trạng thái Đã hoàn tất. Vì chưa có chuyển động nào, hệ thống cho phép tiếp tục.
4. Xử lý hủy:
   - Hệ thống chuyển đổi phương thức mua hàng của các dòng đơn hàng có sản phẩm MTO sang MTS.
   - Hệ thống hủy các chuyển động (moves) liên quan và hủy các đơn nhận hàng (pickings) có trạng thái khác Đã hủy.
   - Hệ thống cập nhật trạng thái đơn hàng thành Đã hủy và đặt trường Xác nhận nhắc nhở email thành False.
   - Hệ thống thực hiện các logic hủy chuẩn của hệ thống và thực hiện các logic hủy bổ sung của Xboss.
   - Hệ thống lập lịch hoạt động cho yêu cầu vật tư với loại 'cancel'.
5. Kết quả: Trạng thái đơn hàng chuyển thành Đã hủy. Hệ thống ghi nhận bút toán Nợ/Có theo trường cấu hình và gửi thông báo cho đơn hàng bán hàng liên kết (nếu có).

> **Lưu ý:** Hệ thống sẽ báo lỗi nếu đơn hàng đã có hóa đơn nhà cung cấp chưa được hủy hoặc đã có các chuyển động (moves) được hoàn tất.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (137 trường); 7 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Rating Capacity Experience | Rating Capacity Experience | Đánh giá năng lực kinh nghiệm. | Tùy chỉnh Xboss |
| Rating Technical | Rating Technical | Đánh giá năng lực kỹ thuật. | Tùy chỉnh Xboss |
| Rating Contract Responsiveness | Rating Contract Responsiveness | Đánh giá mức độ đáp ứng hợp đồng. | Tùy chỉnh Xboss |
| Contractor Rating Answer Id | Contractor Rating Answer Id | Lựa chọn câu trả lời đánh giá nhà cung cấp. | Tùy chỉnh Xboss |
| Mã đơn hàng | Order Reference | Mã đơn hàng. | Chuẩn Odoo |
| Mức độ ưu tiên | Priority | Mức độ ưu tiên của đơn hàng. | Chuẩn Odoo |
| Chứng từ gốc | Source Document | Chứng từ gốc tạo ra yêu cầu mua hàng. | Chuẩn Odoo |
| Mã nhà cung cấp | Vendor Reference | Reference of the sales order or bid sent by the vendor. It's used to do the matching when you receive the products as this reference is usually written on the delivery order sent by your vendor. | Chuẩn Odoo |
| Hạn đặt hàng | Order Deadline | Hạn xác nhận và chuyển đổi báo giá thành đơn hàng. | Chuẩn Odoo |
| Ngày xác nhận | Confirmation Date | Ngày phê duyệt đơn hàng. | Chuẩn Odoo |
| Nhà cung cấp | Vendor | Chọn nhà cung cấp từ danh sách đã phê duyệt. | Chuẩn bị ghi đè |
| Địa chỉ dropship | Dropship Address | Địa chỉ giao hàng trực tiếp cho khách hàng. | Chuẩn Odoo |
| Tiền tệ | Currency | Đơn vị tiền tệ của đơn hàng. | Chuẩn Odoo |
| Trạng thái | Status | Trạng thái hiện tại của đơn hàng. | Chuẩn Odoo |
| Chi tiết đơn hàng | Order Lines | Danh sách chi tiết sản phẩm trong đơn hàng. | Chuẩn Odoo |
| Điều khoản và điều kiện | Terms and Conditions | Các điều khoản và điều kiện bổ sung. | Chuẩn Odoo |
| Số lượng hóa đơn | Bill Count | Số lượng hóa đơn đi kèm. | Chuẩn Odoo |
| Hoá đơn | Bills | Danh sách các hóa đơn liên quan. | Chuẩn Odoo |
| Trạng thái thanh toán | Billing Status | Trạng thái thanh toán của hóa đơn. | Chuẩn Odoo |
| Ngày hàng về dự kiến | Expected Arrival | Ngày hàng về dự kiến từ nhà cung cấp. | Chuẩn Odoo |
| Số tiền trước thuế | Untaxed Amount | Số tiền trước thuế. | Chuẩn Odoo |
| Tổng thuế | Tax Totals | Tổng số tiền thuế. | Chuẩn bị ghi đè |
| Tổng | Total | Tổng giá trị đơn hàng. | Chuẩn Odoo |
| Vị trí tài chính | Fiscal Position | Vị trí tài chính của đơn hàng. | Chuẩn Odoo |
| Quốc gia tính thuế | Tax Country Id | Quốc gia để tính thuế. | Chuẩn Odoo |
| Phương thức làm tròn khi tính thuế | Tax calculation rounding method | Phương thức làm tròn khi tính thuế. | Chuẩn Odoo |
| Điều khoản thanh toán | Payment Terms | Điều khoản thanh toán. | Chuẩn Odoo |
| Incoterm | Incoterm | Điều khoản thương mại quốc tế. | Chuẩn Odoo |
| Sản phẩm | Product | Sản phẩm trong đơn hàng. | Chuẩn Odoo |
| Bên mua | Buyer | Người mua hàng. | Chuẩn Odoo |
| Công ty | Company | Công ty thực hiện đơn hàng. | Chuẩn Odoo |
| Nhắc nhở đã xác nhận | Reminder Confirmed | Xác nhận nhà cung cấp đã nhận email nhắc nhở. | Chuẩn Odoo |
| Nhận hàng đã xác nhận | Reception Confirmed | Xác nhận nhà cung cấp đã nhận xác nhận nhận hàng. | Chuẩn Odoo |
| Email nhắc nhở nhận hàng | Receipt Reminder Email | Gửi email nhắc nhở nhận hàng. | Chuẩn Odoo |
| Ngày trước khi nhận hàng | Days Before Receipt | Số ngày nhắc nhở trước khi nhận hàng. | Chuẩn Odoo |
| Requisitions | Requisitions | - | Tùy chỉnh Xboss |
| Hợp đồng khung | Blanket Order | Hợp đồng khung cho yêu cầu mua hàng. | Chuẩn Odoo |
| Số lượng | Is Quantity Copy | - | Chuẩn Odoo |
| Đơn mua hàng dự trù | Alternative POs | Các đơn mua hàng dự trù khác. | Chuẩn Odoo |
| Có đơn dự trù | Has Alternatives | Xác nhận đơn hàng có liên kết với đơn dự trù. | Chuẩn Odoo |
| Địa điểm Incoterm | Incoterm Location | Xác định địa điểm bàn giao hàng hóa. | Chuẩn Odoo |
| Số lượng lô hàng đang nhập | Incoming Shipment count | Theo dõi số lượng lô hàng đang nhập. | Chuẩn Odoo |
| Giao hàng đến | Deliver To | Xác định loại nghiệp vụ giao nhận hàng. | Chuẩn bị ghi đè |
| Loại vị trí đích | Destination Location Type | Xác định loại vị trí đích. | Chuẩn Odoo |
| Đã giao | Is Shipped | Đánh dấu trạng thái đã giao hàng. | Chuẩn Odoo |
| Ngày hàng về | Arrival | Ghi nhận ngày hàng về. | Chuẩn Odoo |
| Tỷ lệ giao hàng đúng hạn | On Time Rate | Theo dõi tỷ lệ giao hàng đúng hạn. | Chuẩn Odoo |
| Trạng thái phiếu nhập kho | Receipt Status | Theo dõi trạng thái phiếu nhập kho. | Chuẩn Odoo |
| Is Above Budget | Is Above Budget | - | Tùy chỉnh Xboss |
| Is Above Threshold | Is Above Threshold | - | Tùy chỉnh Xboss |
| Is Analytic | Is Analytic | - | Tùy chỉnh Xboss |
| Display Product Packaging | Display Product Packaging | Hiển thị thông tin đóng gói sản phẩm. | Tùy chỉnh Xboss |
| Is Required Journal | Is Required Journal | - | Tùy chỉnh Xboss |
| Nhật ký hoá đơn | Billing Journal | Chọn sổ nhật ký cho hóa đơn. | Tùy chỉnh Xboss |
| Purchase Order Note Template | Purchase Order Note Template | - | Tùy chỉnh Xboss |
| Quotation Notes | Quotation Notes | - | Tùy chỉnh Xboss |
| Số tiền tạm ứng | Advance Payment Amount | Ghi nhận số tiền tạm ứng. | Tùy chỉnh Xboss |
| Thanh toán tạm ứng | Advance Payments | Liên kết các phiếu thanh toán tạm ứng. | Tùy chỉnh Xboss |
| SL thanh toán | Payments Count | Theo dõi số lượng thanh toán tạm ứng. | Tùy chỉnh Xboss |
| Chỉ tổng biên lai | Only Receipt Count | Tính tổng số lượng biên lai. | Tùy chỉnh Xboss |
| Chi tổng hóa đơn | Only Invoice Count | Chi tiết tổng số lượng hóa đơn. | Tùy chỉnh Xboss |
| Phiếu giá IPC | IPC | Liên kết với phiếu giá IPC. | Tùy chỉnh Xboss |
| Phiếu kho | Stock Picking | Liên kết với phiếu kho. | Tùy chỉnh Xboss |
| Số lượng bán hàng nguồn | Number of Source Sale | Theo dõi số lượng đơn bán hàng nguồn. | Chuẩn Odoo |
| Display Manufacturer | Display Manufacturer | Hiển thị thông tin nhà sản xuất. | Tùy chỉnh Xboss |
| Loại / Phân loại | Type | Xác định loại đơn mua hàng. | Tùy chỉnh Xboss |
| Sections | Sections | - | Tùy chỉnh Xboss |
| Phân bổ theo chiều phân tích | Analytic Distribution | - | Tùy chỉnh Xboss |
| Display Secondary Uom | Display Secondary Uom | Hiển thị đơn vị tính phụ. | Tùy chỉnh Xboss |
| Additional Detail ID | Additional Detail ID | - | Tùy chỉnh Xboss |
| Sub Contractor Job | Sub Contractor Job | Liên kết với công việc của nhà thầu phụ. | Tùy chỉnh Xboss |
| Sh Account Payment Ids | Sh Account Payment Ids | - | Tùy chỉnh Xboss |
| Residual amount | Residual amount | Theo dõi số tiền còn lại. | Tùy chỉnh Xboss |
| Tự động sinh đơn mua | Auto Generated Purchase Order | Đánh dấu đơn mua được tạo tự động. | Tùy chỉnh Xboss |
| Đơn bán liên công ty | Inter-Company Sale Order | Liên kết với đơn bán liên công ty. | Tùy chỉnh Xboss |
| Mua phí về kho | Purchase Landed Costs | Liên kết các chi phí về kho. | Tùy chỉnh Xboss |
| Phí về kho cho | Landed Costs for | Liên kết các đơn mua hàng tạo phí về kho. | Tùy chỉnh Xboss |
| Đơn mua phí về kho | Landed Costs Orders | Liên kết các đơn mua phí về kho. | Tùy chỉnh Xboss |
| Mua phí về kho | Landed Cost Purchases | Theo dõi số lượng đơn mua phí về kho. | Tùy chỉnh Xboss |
| Điều chỉnh phí về kho | Landed Cost Adjustments | Liên kết các dòng điều chỉnh phí về kho. | Tùy chỉnh Xboss |
| Phí về kho | Landed Costs | Chọn các loại phí phát sinh khi nhập hàng về kho. | Tùy chỉnh Xboss |
| SL phí về kho | Landed Costs Count | Hiển thị số lượng phí về kho. | Tùy chỉnh Xboss |
| Nhập khẩu nước ngoài | Foreign Import | Đánh dấu hàng hóa nhập khẩu từ nước ngoài. | Tùy chỉnh Xboss |
| Phiếu thông quan nhập khẩu | Customs Clearance Requests | Chọn các phiếu thông quan nhập khẩu. | Tùy chỉnh Xboss |
| Số tài liệu thông quan | # of Customs Declaration Documents | Hiển thị số lượng phiếu thông quan. | Tùy chỉnh Xboss |
| Available Transfer Types | Available Transfer Types | Technical field to filter transfer types based on foreign import | Tùy chỉnh Xboss |
| Yêu cầu thông quan | Customs Clearance Required | Xác định việc có yêu cầu thông quan hay không. | Tùy chỉnh Xboss |
| Cảnh báo nhập khẩu nước ngoài | Foreign Import Warning | Hiển thị cảnh báo cho hàng nhập khẩu nước ngoài. | Tùy chỉnh Xboss |
| Mô tả dự án | Project Description | Nhập mô tả cho dự án. | Tùy chỉnh Xboss |
| Ngày bắt đầu | Start Date | Chọn ngày bắt đầu hợp đồng. | Tùy chỉnh Xboss |
| Ngày kết thúc | End Date | Chọn ngày kết thúc hợp đồng. | Tùy chỉnh Xboss |
| Số tham chiếu hợp đồng | Contract Reference Number | Nhập số tham chiếu của hợp đồng. | Tùy chỉnh Xboss |
| Là hợp đồng nhà thầu | Is Subcontractor Contract | Đánh dấu đây là hợp đồng thầu phụ. | Tùy chỉnh Xboss |
| Tỷ lệ tạm ứng | Advance Payment Percentage | Chọn tỷ lệ tạm ứng cho hợp đồng. | Tùy chỉnh Xboss |
| Liên kết tạm ứng | Advance Payment Link | Liên kết với phiếu thanh toán tạm ứng. | Tùy chỉnh Xboss |
| Điều khoản thu hồi tạm ứng | Advance Payment Deduction Terms | Chọn điều khoản thu hồi tạm ứng. | Tùy chỉnh Xboss |
| Số tiền phạt | Penalty Amount | Nhập số tiền phạt. | Tùy chỉnh Xboss |
| Dự án | Subcontractor Contract Project | Chọn dự án liên quan đến hợp đồng. | Tùy chỉnh Xboss |
| Tỷ lệ thu hồi tạm ứng | Advance Payment deduction Percentage | Chọn tỷ lệ thu hồi tạm ứng. | Tùy chỉnh Xboss |
| Đơn mua hàng gốc | Original Purchase Order | Liên kết với đơn mua hàng gốc. | Tùy chỉnh Xboss |
| Các khoản giữ lại | Retentions | Chọn các khoản giữ lại. | Tùy chỉnh Xboss |
| Phiếu giá IPC | IPC | Chọn các phiếu giá IPC. | Tùy chỉnh Xboss |
| Advance Tracking | Advance Tracking | - | Tùy chỉnh Xboss |
| Chi phí | HR Expenses | Chọn các khoản chi phí. | Tùy chỉnh Xboss |
| SL Đề nghị | Request Count | Hiển thị số lượng đề nghị thanh toán. | Tùy chỉnh Xboss |
| Sẵn sàng đề nghị thanh toán | Is Ready Payment Request | Đánh dấu trạng thái sẵn sàng đề nghị thanh toán. | Tùy chỉnh Xboss |
| Có liên kết với đề nghị thanh toán | Is Linked to Request Payment | Đánh dấu việc đã liên kết với đề nghị thanh toán. | Tùy chỉnh Xboss |
| Contract Type | Contract Type | Chọn loại hợp đồng. | Tùy chỉnh Xboss |
| Contract Status | Contract Status | Chọn trạng thái hợp đồng. | Tùy chỉnh Xboss |
| Contract Date | Contract Date | Chọn ngày ký kết hợp đồng. | Tùy chỉnh Xboss |
| Appendix Reference Number | Appendix Reference Number | Nhập số tham chiếu của phụ lục. | Tùy chỉnh Xboss |
| Appendix Date | Appendix Date | Chọn ngày lập phụ lục. | Tùy chỉnh Xboss |
| Appendix Start Date | Appendix Start Date | Chọn ngày bắt đầu của phụ lục. | Tùy chỉnh Xboss |
| Appendix End Date | Appendix End Date | Chọn ngày kết thúc của phụ lục. | Tùy chỉnh Xboss |
| Appendix Status | Appendix Status | Chọn trạng thái của phụ lục. | Tùy chỉnh Xboss |
| Job Cost Line Count | Job Cost Line Count | Hiển thị số lượng dòng chi phí công việc. | Tùy chỉnh Xboss |
| Display Company Name | Display Company Name | Hiển thị tên công ty. | Tùy chỉnh Xboss |
| Contract Details | Contract Details | Chọn các chi tiết hợp đồng. | Tùy chỉnh Xboss |
| Loại hình dịch vụ | Business Type | Chọn loại hình dịch vụ. | Tùy chỉnh Xboss |
| Gói thầu | Construction Package | Nhập tên gói thầu. | Tùy chỉnh Xboss |
| Is Readonly Contract Project | Is Readonly Contract Project | - | Tùy chỉnh Xboss |
| Log Workflow Trans Ids | Log Workflow Trans Ids | - | Tùy chỉnh Xboss |
| Có dịch vụ | Has Service Product | - | Tùy chỉnh Xboss |
| Progress Report Approver | Progress Report Approver | - | Tùy chỉnh Xboss |
| Kế hoạch S-Curve | S-Curve Plans | - | Tùy chỉnh Xboss |
| Đang hoạt động | Active | - | Tùy chỉnh Xboss |
| Procurement Type | Procurement Type | - | Tùy chỉnh Xboss |
| Amendment | Amendment | - | Tùy chỉnh Xboss |
| Amendment Count | Amendment Count | - | Tùy chỉnh Xboss |
| Has Amendment | Has Amendment | - | Tùy chỉnh Xboss |
| Current Version | Current Version | - | Tùy chỉnh Xboss |
| Purchase Aggregated Tax Lines | Purchase Aggregated Tax Lines | - | Tùy chỉnh Xboss |
| Số yêu cầu OCR | OCR Requests Count | - | Tùy chỉnh Xboss |
| Số hóa đơn đầu vào | Inbound Bills Count | - | Tùy chỉnh Xboss |
| Hóa đơn đầu vào | Inbound Bills | - | Tùy chỉnh Xboss |
| Yêu cầu OCR | OCR Requests | - | Tùy chỉnh Xboss |
| Có tác vụ OCR đang chạy | Has Running OCR Jobs | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Rating Capacity Experience | Người dùng nhập | - | - | Luôn sửa được |
| Rating Technical | Người dùng nhập | - | - | Luôn sửa được |
| Rating Contract Responsiveness | Người dùng nhập | - | - | Luôn sửa được |
| Contractor Rating Answer Id | Tự tính | tự tính từ Survey contractor evaluation ids | - | Luôn sửa được |
| Mã đơn hàng | Người dùng nhập | mặc định New; gán thêm khi lưu mới | Luôn bắt buộc | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Mức độ ưu tiên | Người dùng nhập | mặc định Bình thường | - | Luôn sửa được |
| Chứng từ gốc | Người dùng nhập | - | - | Luôn sửa được |
| Mã nhà cung cấp | Người dùng nhập | - | - | Luôn sửa được |
| Hạn đặt hàng | Người dùng nhập | mặc định fields.Datetime.now | Luôn bắt buộc | Khóa khi Trạng thái thuộc [Đã hủy, Đã khoá, Đơn mua hàng] |
| Ngày xác nhận | Hệ thống điền | - | - | Không sửa tay |
| Nhà cung cấp | Người dùng nhập | mặc định theo màn hình hoặc nút mở chứng từ | Luôn bắt buộc | Khóa khi Trạng thái thuộc [Đã hủy, Đã khoá, Đơn mua hàng] hoặc luôn khóa trên một số màn hình |
| Địa chỉ dropship | Tự tính | tự tính từ Giao hàng đến (có lưu) | Khi Loại vị trí đích là customer | Khóa khi Trạng thái thuộc [Đã hủy, Đã khoá, Đơn mua hàng] |
| Tiền tệ | Người dùng nhập | mặc định tính lúc tạo mới [Code]; điền khi đổi Nhà cung cấp, Công ty | Luôn bắt buộc | Khóa khi Trạng thái thuộc [Đã hủy, Đã khoá, Đơn mua hàng] hoặc luôn khóa trên một số màn hình |
| Trạng thái | Hệ thống điền | mặc định RFQ | - | Không sửa tay |
| Chi tiết đơn hàng | Người dùng nhập | - | - | Khóa khi Trạng thái thuộc (Đã khoá, Đã hủy) hoặc theo điều kiện trên màn hình |
| Điều khoản và điều kiện | Người dùng nhập | - | - | Luôn sửa được |
| Số lượng hóa đơn | Tự tính | mặc định 0; tự tính (có lưu) | - | Luôn sửa được |
| Hoá đơn | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Trạng thái thanh toán | Tự tính | mặc định Không có gì để lập hoá đơn; tự tính từ Trạng thái (có lưu) | - | Không sửa tay (tự tính hoặc tự lấy) |
| Ngày hàng về dự kiến | Tự tính | tự tính (có lưu) | Khi theo điều kiện trên màn hình | Khóa khi Trạng thái không thuộc (RFQ, RFQ đã gửi, To Approve, Đơn mua hàng) |
| Số tiền trước thuế | Tự tính | tự tính (có lưu) | - | Không sửa tay (tự tính hoặc tự lấy) |
| Tổng thuế | Tự tính | tự tính từ Lang, Tổng, Số tiền trước thuế, Lang | - | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Tổng | Tự tính | tự tính (có lưu) | - | Không sửa tay (tự tính hoặc tự lấy) |
| Vị trí tài chính | Người dùng nhập | điền khi đổi Nhà cung cấp, Công ty | - | Khóa khi Trạng thái thanh toán là Đã thanh toán hết hoặc Trạng thái là Đã khoá |
| Quốc gia tính thuế | Tự tính | tự tính | - | Luôn sửa được |
| Phương thức làm tròn khi tính thuế | Tự lấy | lấy từ Công ty | - | Không sửa tay (tự tính hoặc tự lấy) |
| Điều khoản thanh toán | Người dùng nhập | điền khi đổi Nhà cung cấp, Công ty | - | Khóa khi Trạng thái thanh toán là Đã thanh toán hết hoặc Trạng thái là Đã khoá |
| Incoterm | Người dùng nhập | - | - | Khóa khi Trạng thái là Đã khoá |
| Sản phẩm | Tự lấy | lấy từ Chi tiết đơn hàng | Khi theo điều kiện trên màn hình | Khóa khi Trạng thái thuộc (Đơn mua hàng, To Approve, Đã khoá, Đã hủy) |
| Bên mua | Người dùng nhập | mặc định tính lúc tạo mới [Code]; điền khi đổi Nhà cung cấp, Công ty | - | Luôn sửa được |
| Công ty | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Khóa khi Trạng thái thuộc [Đã hủy, Đã khoá, Đơn mua hàng] hoặc luôn khóa trên một số màn hình |
| Nhắc nhở đã xác nhận | Hệ thống điền | mặc định False | - | Không sửa tay |
| Nhận hàng đã xác nhận | Hệ thống điền | mặc định False | - | Không sửa tay |
| Email nhắc nhở nhận hàng | Tự tính | tự tính từ Công ty, Nhà cung cấp | - | Luôn sửa được |
| Ngày trước khi nhận hàng | Tự tính | tự tính từ Công ty, Nhà cung cấp | - | Luôn sửa được |
| Requisitions | Người dùng nhập | - | - | Luôn sửa được |
| Hợp đồng khung | Người dùng nhập | mặc định theo màn hình hoặc nút mở chứng từ | - | Luôn sửa được |
| Số lượng | Tự lấy | lấy từ Hợp đồng khung | - | Luôn sửa được |
| Đơn mua hàng dự trù | Tự lấy | lấy từ Nhóm mua hàng | - | Khóa khi theo điều kiện trên màn hình |
| Có đơn dự trù | Tự tính | tự tính từ Nhóm mua hàng | - | Luôn sửa được |
| Địa điểm Incoterm | Người dùng nhập | - | - | Khóa khi Trạng thái là Đã khoá |
| Số lượng lô hàng đang nhập | Tự tính | tự tính từ Nhận hàng | - | Luôn sửa được |
| Giao hàng đến | Tự tính | mặc định _default_picking_type; điền khi đổi Công ty; điền khi đổi Nhập khẩu nước ngoài, Công ty; tự tính từ Dự án, Công ty, Là hợp đồng nhà thầu (có lưu) | Luôn bắt buộc | Khóa khi Trạng thái thuộc [Đã hủy, Đã khoá, Đơn mua hàng] |
| Loại vị trí đích | Tự lấy | lấy từ Giao hàng đến | - | Không sửa tay (tự tính hoặc tự lấy) |
| Đã giao | Tự tính | tự tính từ Nhận hàng | - | Luôn sửa được |
| Ngày hàng về | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Tỷ lệ giao hàng đúng hạn | Tự lấy | lấy từ Nhà cung cấp | - | Luôn sửa được |
| Trạng thái phiếu nhập kho | Tự tính | tự tính từ Nhận hàng (có lưu) | - | Luôn sửa được |
| Is Above Budget | Tự tính | tự tính | - | Luôn sửa được |
| Is Above Threshold | Tự tính | tự tính | - | Luôn sửa được |
| Is Analytic | Tự tính | tự tính | - | Luôn sửa được |
| Display Product Packaging | Tự tính | tự tính từ Chi tiết đơn hàng | - | Luôn sửa được |
| Is Required Journal | Tự lấy | lấy từ Công ty | - | Luôn sửa được |
| Nhật ký hoá đơn | Người dùng nhập | điền khi đổi Hợp đồng khung | Khi Is Required Journal và Trạng thái thuộc [RFQ, RFQ đã gửi] | Khóa khi Trạng thái không thuộc [RFQ, RFQ đã gửi] |
| Purchase Order Note Template | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Quotation Notes | Tự tính | tự tính từ Purchase Order Note Template (có lưu) | - | Khóa khi Trạng thái khác RFQ |
| Số tiền tạm ứng | Tự tính | điền khi đổi Tỷ lệ tạm ứng; tự tính | - | Luôn sửa được |
| Thanh toán tạm ứng | Người dùng nhập | - | - | Luôn sửa được |
| SL thanh toán | Tự tính | tự tính | - | Luôn sửa được |
| Chỉ tổng biên lai | Tự tính | tự tính từ Hoá đơn | - | Luôn sửa được |
| Chi tổng hóa đơn | Tự tính | tự tính từ Hoá đơn | - | Luôn sửa được |
| Phiếu giá IPC | Người dùng nhập | - | - | Khóa khi Trạng thái thuộc [Đã hủy, Đã khoá, Đơn mua hàng] |
| Phiếu kho | Người dùng nhập | - | - | Luôn sửa được |
| Số lượng bán hàng nguồn | Tự tính | tự tính | - | Luôn sửa được |
| Display Manufacturer | Tự tính | tự tính từ Chi tiết đơn hàng | - | Luôn sửa được |
| Loại / Phân loại | Người dùng nhập | - | Luôn bắt buộc trên màn hình | Luôn sửa được |
| Sections | Tự tính | tự tính từ Chi tiết đơn hàng | - | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Phân bổ theo chiều phân tích | Người dùng nhập | - | - | Luôn sửa được |
| Display Secondary Uom | Tự tính | tự tính từ Chi tiết đơn hàng | - | Luôn sửa được |
| Additional Detail ID | Người dùng nhập | - | - | Luôn sửa được |
| Sub Contractor Job | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Sh Account Payment Ids | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Residual amount | Tự tính | tự tính từ Tổng (có lưu) | - | Không sửa tay (tự tính hoặc tự lấy) |
| Tự động sinh đơn mua | Người dùng nhập | - | - | Luôn sửa được |
| Đơn bán liên công ty | Hệ thống điền | - | - | Không sửa tay |
| Mua phí về kho | Người dùng nhập | điền khi đổi Chi tiết đơn hàng | - | Khóa khi Trạng thái thuộc [Đã hủy, Đã khoá, Đơn mua hàng, RFQ đã gửi, To Approve] hoặc trạng thái RFQ đã gửi, To Approve, Đơn mua hàng, Đã khoá, Đã hủy |
| Phí về kho cho | Tự tính | tự tính từ Chi tiết đơn hàng (có lưu) | - | Luôn sửa được |
| Đơn mua phí về kho | Hệ thống điền | - | - | Không sửa tay |
| Mua phí về kho | Tự tính | tự tính | - | Luôn sửa được |
| Điều chỉnh phí về kho | Hệ thống điền | - | - | Không sửa tay |
| Phí về kho | Tự tính | tự tính từ Điều chỉnh phí về kho (có lưu) | - | Luôn sửa được |
| SL phí về kho | Tự tính | tự tính | - | Luôn sửa được |
| Nhập khẩu nước ngoài | Tự tính | tự tính từ Công ty (có lưu) | - | Khóa khi Trạng thái khác RFQ |
| Phiếu thông quan nhập khẩu | Hệ thống điền | - | - | Không sửa tay |
| Số tài liệu thông quan | Tự tính | tự tính từ Phiếu thông quan nhập khẩu | - | Luôn sửa được |
| Available Transfer Types | Tự tính | tự tính từ Nhập khẩu nước ngoài, Công ty | - | Luôn sửa được |
| Yêu cầu thông quan | Tự tính | tự tính từ Nhập khẩu nước ngoài | - | Luôn sửa được |
| Cảnh báo nhập khẩu nước ngoài | Tự tính | tự tính từ Nhập khẩu nước ngoài, Giao hàng đến, Công ty | - | Luôn sửa được |
| Mô tả dự án | Người dùng nhập | - | - | Luôn sửa được |
| Ngày bắt đầu | Người dùng nhập | - | - | Luôn sửa được |
| Ngày kết thúc | Người dùng nhập | - | - | Luôn sửa được |
| Số tham chiếu hợp đồng | Người dùng nhập | - | - | Luôn sửa được |
| Là hợp đồng nhà thầu | Người dùng nhập | mặc định False; mặc định theo màn hình hoặc nút mở chứng từ | - | Luôn sửa được |
| Tỷ lệ tạm ứng | Người dùng nhập | - | - | Luôn sửa được |
| Liên kết tạm ứng | Người dùng nhập | - | - | Luôn sửa được |
| Điều khoản thu hồi tạm ứng | Người dùng nhập | - | - | Luôn sửa được |
| Số tiền phạt | Người dùng nhập | - | - | Luôn sửa được |
| Dự án | Tự tính | tự tính (có lưu) | Luôn bắt buộc trên màn hình | Khóa khi Is Readonly Contract Project |
| Tỷ lệ thu hồi tạm ứng | Người dùng nhập | - | - | Luôn sửa được |
| Đơn mua hàng gốc | Người dùng nhập | - | - | Luôn sửa được |
| Các khoản giữ lại | Người dùng nhập | - | - | Luôn sửa được |
| Phiếu giá IPC | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Advance Tracking | Người dùng nhập | - | - | Luôn sửa được |
| Chi phí | Người dùng nhập | - | - | Luôn sửa được |
| SL Đề nghị | Tự tính | tự tính | - | Luôn sửa được |
| Sẵn sàng đề nghị thanh toán | Tự tính | tự tính từ Chi phí, Residual amount, Trạng thái, Trạng thái thanh toán (có lưu) | - | Luôn sửa được |
| Có liên kết với đề nghị thanh toán | Tự tính | tự tính từ Chi phí (có lưu) | - | Luôn sửa được |
| Contract Type | Tự lấy | lấy từ Loại / Phân loại | - | Luôn sửa được |
| Contract Status | Tự tính | tự tính từ Trạng thái (có lưu) | - | Luôn sửa được |
| Contract Date | Người dùng nhập | - | - | Luôn sửa được |
| Appendix Reference Number | Người dùng nhập | - | - | Luôn sửa được |
| Appendix Date | Người dùng nhập | - | - | Luôn sửa được |
| Appendix Start Date | Người dùng nhập | - | - | Luôn sửa được |
| Appendix End Date | Người dùng nhập | - | - | Luôn sửa được |
| Appendix Status | Người dùng nhập | mặc định Active | - | Luôn sửa được |
| Job Cost Line Count | Tự tính | tự tính | - | Luôn sửa được |
| Display Company Name | Tự tính | tự tính từ Công ty | - | Luôn sửa được |
| Contract Details | Người dùng nhập | - | - | Luôn sửa được |
| Loại hình dịch vụ | Người dùng nhập | mặc định Xây lắp | - | Khóa khi Requisitions hoặc Trạng thái khác RFQ |
| Gói thầu | Người dùng nhập | - | - | Luôn sửa được |
| Is Readonly Contract Project | Tự tính | tự tính từ Dự án | - | Luôn sửa được |
| Log Workflow Trans Ids | Tự tính | tự tính | - | Luôn sửa được |
| Có dịch vụ | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Progress Report Approver | Người dùng nhập | - | - | Luôn sửa được |
| Kế hoạch S-Curve | Người dùng nhập | - | - | Luôn sửa được |
| Đang hoạt động | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Procurement Type | Tự tính | tự tính từ Requisitions, Chứng từ gốc (có lưu) | - | Khóa khi Chứng từ gốc |
| Amendment | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Amendment Count | Tự tính | tự tính từ Amendment | - | Luôn sửa được |
| Has Amendment | Tự tính | tự tính từ Amendment | - | Luôn sửa được |
| Current Version | Tự tính | tự tính | - | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Purchase Aggregated Tax Lines | Tự tính | tự tính từ Chi tiết đơn hàng, Tiền tệ (có lưu) | - | Luôn sửa được |
| Số yêu cầu OCR | Tự tính | tự tính | - | Luôn sửa được |
| Số hóa đơn đầu vào | Tự tính | tự tính | - | Luôn sửa được |
| Hóa đơn đầu vào | Người dùng nhập | - | - | Luôn sửa được |
| Yêu cầu OCR | Người dùng nhập | - | - | Luôn sửa được |
| Có tác vụ OCR đang chạy | Tự tính | tự tính | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Mức độ ưu tiên:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Bình thường | Mức độ ưu tiên bình thường |
| Khẩn cấp | Mức độ ưu tiên khẩn cấp |

Giá trị của Trạng thái:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| RFQ | Yêu cầu báo giá |
| RFQ đã gửi | Yêu cầu báo giá đã gửi |
| To Approve | Chờ phê duyệt |
| Đơn mua hàng | Đơn mua hàng |
| Đã khoá | Đơn mua hàng đã khóa |
| Đã hủy | Yêu cầu báo giá đã hủy |

Giá trị của Trạng thái thanh toán:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Không có gì để lập hoá đơn | Không có gì để lập hoá đơn |
| Waiting Bills | Đường chờ lập hoá đơn |
| Đã thanh toán hết | Đơn mua hàng đã thanh toán hết |

Giá trị của Trạng thái phiếu nhập kho:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Chưa nhận | Phiếu nhập kho chưa nhận |
| Đã nhận một phần | - |
| Đã nhận hết | Phiếu nhập kho đã nhận hết |

Giá trị của Điều khoản thu hồi tạm ứng:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Khấu trừ vào lần thanh toán đầu tiên | Khấu trừ vào lần thanh toán đầu tiên |
| Khấu trừ dần theo % trên mỗi lần thanh toán | - |
| Khấu trừ vào lần thanh toán cuối cùng | Khấu trừ vào lần thanh toán cuối cùng |
| Khấu trừ vào bất kỳ lần thanh toán nào | Khấu trừ vào bất kỳ lần thanh toán nào |

Giá trị của Contract Status:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Draft | Hợp đồng dự thảo |
| In Progress | Hợp đồng đang thực hiện |
| Completed | Hợp đồng đã hoàn thành |
| Đã hủy | Hợp đồng đã hủy |

Giá trị của Appendix Status:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Active | Phụ lục đang hoạt động |
| Inactive | Phập lục đang không hoạt động |

Giá trị của Loại hình dịch vụ:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Thương mại | Dịch vụ loại hình thương mại |
| Xây lắp | Dịch vụ loại hình xây lắp |
| Văn phòng | Dịch vụ loại hình văn phòng |

Giá trị của Procurement Type:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Goods/Materials | Mua sắm hàng hóa/vật tư |
| Assets/Tools | Mua sắm tài sản/cụ cụ dụng cụ |
| Services | Mua sắm dịch vụ |

## Giá trị tự động điền

Lúc tạo mới:
- Mã đơn hàng: mặc định New; gán thêm khi lưu mới
- Mức độ ưu tiên: mặc định Bình thường
- Hạn đặt hàng: mặc định fields.Datetime.now
- Tiền tệ: mặc định tính lúc tạo mới [Code]; điền khi đổi Nhà cung cấp, Công ty
- Trạng thái: mặc định RFQ
- Số lượng hóa đơn: mặc định 0; tự tính (có lưu)
- Trạng thái thanh toán: mặc định Không có gì để lập hoá đơn; tự tính từ Trạng thái (có lưu)
- Bên mua: mặc định tính lúc tạo mới [Code]; điền khi đổi Nhà cung cấp, Công ty
- Công ty: mặc định tính lúc tạo mới [Code]
- Nhắc nhở đã xác nhận: mặc định False
- Nhận hàng đã xác nhận: mặc định False
- Giao hàng đến: mặc định _default_picking_type; điền khi đổi Công ty; điền khi đổi Nhập khẩu nước ngoài, Công ty; tự tính từ Dự án, Công ty, Là hợp đồng nhà thầu (có lưu)
- Purchase Order Note Template: mặc định tính lúc tạo mới [Code]
- Là hợp đồng nhà thầu: mặc định False; mặc định theo màn hình hoặc nút mở chứng từ
- Appendix Status: mặc định Active
- Loại hình dịch vụ: mặc định Xây lắp
- Đang hoạt động: mặc định True
- Nhà cung cấp: mặc định theo màn hình hoặc nút mở chứng từ
- Hợp đồng khung: mặc định theo màn hình hoặc nút mở chứng từ

Khi chọn hoặc đổi trường trên form:
- Khi đổi Nhà cung cấp, Công ty: hệ thống điền Tiền tệ, Bên mua, Vị trí tài chính, Điều khoản thanh toán
- Khi đổi Công ty: hệ thống điền Giao hàng đến
- Khi đổi Nhập khẩu nước ngoài, Công ty: hệ thống điền Giao hàng đến
- Khi đổi Hợp đồng khung: hệ thống điền Nhật ký hoá đơn
- Khi đổi Chi tiết đơn hàng: hệ thống điền Mua phí về kho
- Khi đổi Tỷ lệ tạm ứng: hệ thống điền Số tiền tạm ứng

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Mã đơn hàng (gán thêm khi lưu mới), Số lượng hóa đơn, Trạng thái thanh toán, Giao hàng đến, Địa chỉ dropship, Hoá đơn, Ngày hàng về dự kiến, Ngày bắt đầu lịch, Số tiền trước thuế, Thuế, Tổng, Tỷ giá, Nhận hàng, Ngày hàng về, Trạng thái phiếu nhập kho, Quotation Notes, Residual amount, Phí về kho cho, Phí về kho, Nhập khẩu nước ngoài, Dự án, Sẵn sàng đề nghị thanh toán, Có liên kết với đề nghị thanh toán, Contract Status, Có dịch vụ, Procurement Type, Purchase Aggregated Tax Lines

Khi bấm nút:
- update_analytic_distribution: ghi Phân bổ theo chiều phân tích

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Send by Email | ẩn khi Trạng thái khác RFQ | - | Chuẩn Odoo | chưa lập |
| Print RFQ | ẩn khi Trạng thái khác RFQ | user | Chuẩn Odoo | chưa lập |
| Confirm Order | ẩn khi Trạng thái khác RFQ đã gửi | - | Chuẩn bị ghi đè | có |
| Approve Order | ẩn khi Trạng thái khác To Approve | Administrator | Chuẩn bị ghi đè | có |
| Create Bill | ẩn khi Trạng thái không thuộc (Đơn mua hàng, Đã khoá) hoặc Trạng thái thanh toán thuộc (Không có gì để lập hoá đơn, Đã thanh toán hết) | - | Chuẩn bị ghi đè | có |
| Re-Send by Email | ẩn khi Trạng thái khác RFQ đã gửi | - | Chuẩn Odoo | chưa lập |
| Send PO by Email | ẩn khi Trạng thái khác Đơn mua hàng | - | Chuẩn Odoo | chưa lập |
| Confirm Receipt Date | ẩn khi Trạng thái không thuộc (Đơn mua hàng, Đã khoá) hoặc Nhắc nhở đã xác nhận hoặc không Ngày hàng về dự kiến | no one | Chuẩn Odoo | chưa lập |
| Set to Draft | ẩn khi Trạng thái khác Đã hủy | - | Chuẩn Odoo | chưa lập |
| Cancel | ẩn khi Trạng thái không thuộc (RFQ, To Approve, RFQ đã gửi, Đơn mua hàng) | - | Chuẩn bị ghi đè | có |
| Lock | ẩn khi Trạng thái khác Đơn mua hàng | - | Chuẩn Odoo | chưa lập |
| Unlock | ẩn khi Trạng thái khác Đã khoá | Administrator | Chuẩn Odoo | chưa lập |
| action_view_invoice | ẩn khi Số lượng hóa đơn là 0 hoặc Trạng thái thuộc (RFQ, RFQ đã gửi, To Approve) | - | Chuẩn bị ghi đè | có |
| Catalog | luôn hiện | - | Chuẩn Odoo | chưa lập |
| action_purchase_history | ẩn khi theo điều kiện trên màn hình | - | - | có |
| Create Bills | luôn hiện | - | Chuẩn bị ghi đè | có |
| Create Alternative | luôn hiện | - | Chuẩn Odoo | chưa lập |
| Compare Product Lines | ẩn khi không Đơn mua hàng dự trù | - | Chuẩn Odoo | chưa lập |
| Receive Products | ẩn khi Đã giao hoặc Trạng thái không thuộc (Đơn mua hàng, Đã khoá) hoặc Số lượng lô hàng đang nhập là 0 | User | Chuẩn Odoo | chưa lập |
| action_view_picking | ẩn khi Số lượng lô hàng đang nhập là 0 | User | Chuẩn Odoo | chưa lập |
| action_product_forecast_report | ẩn khi theo điều kiện trên màn hình | - | - | có |
| %(action_purchase_vendor_delay_report)d | ẩn khi Trạng thái thuộc [Đơn mua hàng, Đã khoá] hoặc không Nhà cung cấp | - | - | có |
| Budget | ẩn khi không Is Analytic hoặc Is Above Budget | - | Tùy chỉnh Xboss | chưa lập |
| action_open_reconcile_view | ẩn khi Số tiền tạm ứng là 0 | Billing | Tùy chỉnh Xboss | chưa lập |
| action_view_advance_payment | ẩn khi SL thanh toán là 0 | Billing | Tùy chỉnh Xboss | chưa lập |
| Create Receipt | ẩn khi (Chỉ tổng biên lai > 0) hoặc (Trạng thái không thuộc (Đơn mua hàng, Đã khoá)) hoặc (Trạng thái thanh toán thuộc (Không có gì để lập hoá đơn, Đã thanh toán hết)) | purchase receipts | Chuẩn bị ghi đè | có |
| Create Receipts | luôn hiện | purchase receipts | Chuẩn bị ghi đè | có |
| Create Bill | ẩn khi Trạng thái không thuộc (Đơn mua hàng, Đã khoá) hoặc Trạng thái thanh toán thuộc (Không có gì để lập hoá đơn, Đã thanh toán hết) | - | - | có |
| action_view_sale_orders | ẩn khi Số lượng bán hàng nguồn là 0 | sale salesman | Chuẩn Odoo | chưa lập |
| update_analytic_distribution | ẩn khi Trạng thái khác RFQ | analytic accounting | Tùy chỉnh Xboss | có |
| Import Purchase Order Line | ẩn khi Trạng thái không thuộc [RFQ, RFQ đã gửi, Đơn mua hàng] | security purchase order | - | có |
| Advance Payment | ẩn khi Trạng thái không thuộc [Đơn mua hàng, to_approve] | advance payment purchase | - | có |
| action_view_landed_cost_po | ẩn khi không Đơn mua phí về kho | - | Tùy chỉnh Xboss | chưa lập |
| action_view_landed_costs | ẩn khi SL phí về kho là 0 | - | Tùy chỉnh Xboss | chưa lập |
| Create Bill from Receipts | ẩn khi Trạng thái không thuộc (Đơn mua hàng, Đã khoá) | - | Tùy chỉnh Xboss | có |
| Create Bills from Receipts | luôn hiện | - | Tùy chỉnh Xboss | có |
| action_rfq_send | luôn hiện | - | Chuẩn Odoo | chưa lập |
| Create Customs Clearance Request | ẩn khi Số tài liệu thông quan hoặc không Yêu cầu thông quan hoặc không Nhập khẩu nước ngoài hoặc Trạng thái không thuộc [Đơn mua hàng, Đã khoá] | User | - | có |
| action_view_custom_declarations | ẩn khi Số tài liệu thông quan là 0 | User | Tùy chỉnh Xboss | chưa lập |
| Create Subcontractor Contract | ẩn khi Là hợp đồng nhà thầu là đúng hoặc Trạng thái khác Đơn mua hàng | - | Tùy chỉnh Xboss | chưa lập |
| action_view_subcontractor_contracts | ẩn khi Là hợp đồng nhà thầu là đúng | - | Tùy chỉnh Xboss | chưa lập |
| Create Vendor IPC | ẩn khi Là hợp đồng nhà thầu khác đúng | - | - | có |
| action_view_vendor_ipc | ẩn khi Là hợp đồng nhà thầu khác đúng | - | Tùy chỉnh Xboss | chưa lập |
| Request Advance Payments | ẩn khi Trạng thái không thuộc [Đơn mua hàng, Đã khoá] hoặc Trạng thái thanh toán là Đã thanh toán hết | - | Tùy chỉnh Xboss | chưa lập |
| action_view_workflow_request | ẩn khi SL Đề nghị là 0 | - | Tùy chỉnh Xboss | chưa lập |
| action_view_job_cost_lines | ẩn khi Là hợp đồng nhà thầu là đúng | - | Tùy chỉnh Xboss | chưa lập |
| Confirm | ẩn khi Contract Status khác Draft | - | Chuẩn bị ghi đè | có |
| Create Receipt | ẩn khi theo điều kiện trên màn hình | - | Tùy chỉnh Xboss | có |
| Close Contract | ẩn khi Contract Status khác In Progress | - | Chuẩn Odoo | chưa lập |
| Reopen | ẩn khi Contract Status khác Completed | Administrator | Chuẩn Odoo | chưa lập |
| Create Vendor IPC | ẩn khi Contract Status khác In Progress | - | - | có |
| Set To Draft | ẩn khi Contract Status khác Đã hủy | - | Chuẩn Odoo | chưa lập |
| action_view_subcontractor_picking | ẩn khi Số lượng lô hàng đang nhập là 0 | User | Tùy chỉnh Xboss | chưa lập |
| Task Deliverable | ẩn khi không Có dịch vụ | - | Tùy chỉnh Xboss | chưa lập |
| Task Deliverable | ẩn khi không Có dịch vụ | - | Tùy chỉnh Xboss | chưa lập |
| action_view_advance_payment_request | ẩn khi SL Đề nghị là 0 | - | Tùy chỉnh Xboss | chưa lập |
| action_view_amendments | ẩn khi Amendment Count là 0 | - | Tùy chỉnh Xboss | chưa lập |
| Create Amendment | ẩn khi Trạng thái không thuộc (Đơn mua hàng, Đã khoá) | - | Tùy chỉnh Xboss | chưa lập |
| Inbound Bill (OCR) | ẩn khi Trạng thái không thuộc (Đơn mua hàng, Đã khoá) | - | Tùy chỉnh Xboss | chưa lập |
| action_view_ocr_requests | luôn hiện | - | Tùy chỉnh Xboss | chưa lập |
| action_view_inbound_bills | luôn hiện | - | Tùy chỉnh Xboss | chưa lập |

- Kích hoạt: nút Approve Order trên Đơn mua hàng
- Ai được chạy: Administrator. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái khác To Approve.
- Các bước xử lý:
  1. Kiểm tra quyền phê duyệt dựa trên cấu hình quy trình phê duyệt của công ty và quyền hạn của người dùng.
  2. Kiểm tra sản phẩm Landed Cost: Nếu sản phẩm Landed Cost không có ngày đặt hàng dự kiến, hệ thống báo "In the request for quotation %s, landed cost product '%s' has no scheduled order date. So, it is not possible to create a purchase order for the landed cost products. Please update this scheduled order date."
  3. Thực hiện các bước phê duyệt chuẩn của hệ thống:
     - Cập nhật trạng thái thành Đơn mua hàng và ghi nhận ngày phê duyệt.
     - Nếu đơn hàng thuộc công ty có cấu hình khóa đơn hàng, hệ thống tự động chuyển trạng thái thành Đã khoá.
  4. Tạo phiếu nhập kho (Picking) cho các sản phẩm thuộc loại sản phẩm hoặc vật tư tiêu hao.
  5. Thực hiện các xử lý bổ sung của Xboss:
     - Kiểm tra và hiển thị cửa sổ xác nhận nếu người dùng thuộc nhóm quyền phê duyệt đơn hàng quá hạn và có yêu cầu kích hoạt cửa sổ xác nhận.
     - Cập nhật ngày phê duyệt cho các đơn hàng có trạng thái Đơn mua hàng hoặc Đã khoá nếu có ngày phê duyệt trong ngữ cảnh.
     - Thực hiện tạo đơn bán hàng liên công ty nếu thỏa mãn điều kiện cấu hình và dữ liệu đơn hàng.
     - Thực hiện thêm nhà cung cấp vào sản phẩm.
     - Lập lịch hoạt động xác nhận cho yêu cầu vật tư.
- Dữ liệu tự lấy: ngày phê duyệt lấy từ ngữ cảnh (nếu có)
- Kết quả: trạng thái đổi thành Đơn mua hàng; sinh phiếu nhập kho; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: ghi chatter, tạo phiếu nhập kho, lập lịch hoạt động
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Cancel trên Đơn mua hàng
- Ai được chạy: [?]. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái không thuộc (RFQ, To Approve, RFQ đã gửi, Đơn mua hàng). Thiếu thì hệ thống báo "Unable to cancel this purchase order. You must first cancel the related vendor bills."
- Các bước xử lý:
  1. Kiểm tra các hóa đơn nhà cung cấp liên quan, nếu có hóa đơn nào không ở trạng thái Đã hủy hoặc Dự thảo thì báo lỗi "Unable to cancel this purchase order. You must first cancel the related vendor bills."
  2. Nếu đơn hàng có các dòng đơn hàng có chuyển động (move) ở trạng thái Đã hoàn tất, hệ thống báo lỗi "Unable to cancel purchase order [Tên đơn hàng] as some receptions have already been done."
  3. Nếu đơn hàng ở trạng thái RFQ, To Approve, Đơn mua hàng, hệ thống thực hiện:
    - Chuyển đổi phương thức mua hàng của các dòng đơn hàng có sản phẩm MTO sang MTS.
    - Hủy các chuyển động (moves) liên quan đến dòng đơn hàng.
    - Hủy các đơn nhận hàng (pickings) có trạng thái khác Đã hủy.
    - Xóa liên kết giữa dòng đơn hàng và các chuyển động đích (move_dest_ids).
  4. Cập nhật trạng thái đơn hàng thành Đã hủy và đặt trường Xác nhận nhắc nhở email thành False.
  5. Thực hiện các logic hủy của hệ thống chuẩn.
  6. Thực hiện các logic hủy của hệ thống chuẩn (gọi qua super).
  7. Thực hiện hủy hoạt động (activity) liên quan đến đơn hàng.
  8. Kiểm tra đơn hàng liên kết nội bộ (inter-company), gửi thông báo cho đơn hàng bán hàng liên kết với nội dung: "The Inter-company Purchase Order '[Tên đơn hàng]' of the company [Tên công ty] was cancelled. Please contact that company to solve the issue."
  9. Thực hiện các logic hủy của hệ thống chuẩn (gọi qua super).
  10. Tìm các dòng đơn hàng có cấu hình chi phí cập bến (landed cost) thuộc đơn hàng đang ở trạng thái Dự thảo hoặc chính đơn hàng này, thực hiện xóa các dòng đó.
  11. Nếu đơn hàng nào không còn dòng đơn hàng nào, thực hiện hủy và xóa đơn hàng đó.
  12. Thực hiện các logic hủy của hệ hàng chuẩn (gọi qua super).
  13. Lập lịch hoạt động cho yêu cầu vật tư với loại 'cancel'.
  14. Lập lịch hoạt động cho yêu cầu vật tư với loại 'cancel'.
  15. Thực hiện các logic hủy của hệ thống chuẩn (gọi qua super).
  16. Lập lịch hoạt động cho yêu cầu vật tư với loại 'cancel'.
  17. Thực hiện các logic hủy của hệ thống chuẩn (gọi qua super).
  18. Lập lịch hoạt động cho yêu cầu vật tư với loại 'cancel'.
- Dữ liệu tự lấy: không có
- Kết quả: Trạng thái đổi thành Đã hủy; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ:
  - Gửi thông báo cho đơn hàng bán hàng liên kết.
  - Lập lịch hoạt động cho yêu cầu vật tư.
  - Ghi chatter: thông báo hủy đơn hàng liên kết.
- Hoàn tác: không hoàn tác được
- Ví dụ (số liệu minh họa): Đơn hàng có trạng thái RFQ và chưa có hóa đơn nhà cung cấp nào được tạo -> Đơn hàng chuyển sang trạng thái Đã hủy.

#### Confirm Order
- Kích hoạt: nút Confirm Order trên Đơn mua hàng
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái khác RFQ đã gửi.
- Các bước xử lý:
  1. Kiểm tra loại mua hàng, nếu là tài sản công cụ (assets_tools) thì thực hiện xác thực các dòng tài sản.
  2. Kiểm tra yêu cầu xác nhận bổ sung (launch_confirmation_wizard) từ ngữ cảnh hệ thống và quyền của người dùng. Nếu thỏa mãn, hiển thị cửa sổ xác nhận.
  3. Kiểm tra các yêu cầu báo giá thay thế (alternative POs). Nếu có yêu cầu báo giá thay thế ở trạng thái RFQ, RFQ đã gửi hoặc To Approve, hệ thống hiển thị thông báo yêu cầu xác nhận.
  4. Thực hiện xác nhận đơn hàng:
    - Xác định phân bổ phân tích cho các dòng đơn hàng.
    - Cập nhật nhà cung cấp vào sản phẩm: Nếu sản phẩm chưa có nhà cung cấp và số lượng nhà cung cấp hiện tại <= 10, hệ thống sẽ thêm nhà cung cấp từ thông tin đối tác của đơn hàng.
    - Kiểm tra quy trình phê duyệt:
      - Nếu đơn hàng đủ điều kiện phê duyệt (dựa trên cấu hình công ty hoặc quyền quản lý mua hàng), hệ thống thực hiện phê duyệt.
      - Nếu không đủ điều kiện phê duyệt, hệ thống chuyển trạng thái đơn hàng sang To Approve.
    - Gửi thông báo cho đối tác nếu đối tác chưa được đăng ký nhận thông báo.
  5. Kiểm tra và xử lý các đơn hàng liên quan đến yêu cầu mua hàng (requisition):
    - Nếu đơn hàng thuộc loại độc quyền (exclusive), hệ thống tự động hủy các đơn hàng khác cùng thuộc yêu cầu mua hàng đó.
    - Cập nhật trạng thái hoàn thành cho yêu cầu mua hàng.
  6. Kiểm tra và tạo đơn bán hàng liên công ty (inter-company sale order):
    - Nếu đơn hàng thuộc công ty có cấu hình bán hàng liên công ty, hệ thống kiểm tra đơn bán hàng tự động.
    - Nếu đơn bán hàng tự động đã được xác nhận, hệ thống thực hiện xác nhận đơn bán hàng đó với quyền của người dùng liên công ty.
- Dữ liệu tự lấy: các trường lấy từ cấu hình hệ thống và dữ liệu đơn hàng
- Kết quả: trạng thái đơn hàng chuyển sang Đơn mua hàng hoặc To Approve; sinh chứng từ ở trạng thái Đã khoá; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: gửi thông báo cho đối tác; gửi thông báo cho yêu cầu mua hàng; lập lịch hoạt động xác nhận cho yêu cầu vật tư; tạo đơn bán hàng liên công ty
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Create Bill trên Đơn mua hàng
- Ai được chạy: [?]. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái không thuộc (Đơn mua hàng, Đã khoá) hoặc Trạng thái thanh toán thuộc (Không có gì để lập hoá đơn, Đã thanh toán hết).
- Các bước xử lý:
  1. Hệ thống kiểm tra nếu Đơn mua hàng có thuộc tính `create_invoice` trong ngữ cảnh và đã có số lượng nhận hàng, nếu có sẽ báo lỗi: "Receipts was created from this purchase order, You can't create Invoice"
  2. Hệ thống kiểm tra nếu Đơn mua hàng có thuộc tính `create_receipt` trong ngữ cảnh và đã có số lượng hóa đơn, nếu có sẽ báo lỗi: "Invoice was created from this purchase order, You can't create Receipt"
  3. Hệ thống kiểm tra trạng thái của Đơn mua hàng, nếu không phải là "To Invoice" thì bỏ qua
  4. Hệ thống lấy dữ liệu hóa đơn từ Đơn mua hàng
  5. Hệ thống duyệt qua các dòng trong Đơn mua hàng:
     - Nếu là dòng phân đoạn, bỏ qua
     - Nếu số lượng cần lập hóa đơn (`qty_to_invoice`) khác 0:
       - Nếu dòng sản phẩm thuộc loại hàng hóa (`GOODS_TYPES`), bỏ qua
       - Nếu có dòng phân đoạn đang chờ, lấy dữ liệu dòng phân đoạn đó để lập hóa đơn
       - Lấy dữ liệu dòng hiện tại để lập hóa đơn
  6. Nếu không có dòng nào đủ điều kiện lập hóa đơn, hệ thống báo lỗi: "There is no invoiceable line. If a product has a control policy based on received quantity, please make sure that a quantity has been received."
  7. Hệ thống nhóm các hóa đơn theo công ty, đối tác và loại tiền tệ để tạo hàng loạt
  8. Hệ thống kiểm tra nếu Đơn mua hàng được tạo tự động từ giao dịch liên công ty và (không có hóa đơn nào hoặc có thuộc tính `create_bill` trong ngữ cảnh), hệ thống báo lỗi: "These purchase order(s): '[tên đơn hàng]' were auto generated by inter company transactions, so you can't create bills for them. These bills will be auto generated when the supplier invoices were validated."
  9. Hệ thống tạo hóa đơn
  10. Hệ thống hiển thị hóa đơn vừa tạo
- Dữ liệu tự lấy: dữ liệu hóa đơn lấy từ Đơn mua hàng
- Kết quả: sinh hóa đơn ở trạng thái chưa thanh toán; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Cập nhật phân bổ phân tích trên Đơn mua hàng
- Ai được chạy: analytic accounting. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái khác RFQ.
- Các bước xử lý:
  1. Hệ thống kiểm tra trường Phân bổ theo chiều phân tích trên đơn hàng.
  2. Nếu trường Phân bổ theo chiều phân tích trống, hệ thống bỏ qua.
  3. Hệ thống gán giá trị của trường Phân bổ theo chiều phân tích từ đơn hàng cho tất cả các dòng trong đơn hàng.
- Dữ liệu tự lấy: Phân bổ theo chiều phân tích lấy từ đơn hàng
- Kết quả: Phân bổ theo chiều phân tích của các dòng đơn hàng thay đổi; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Create Receipt trên Đơn mua hàng
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Đơn mua hàng phải ở trạng thái Đơn mua hàng hoặc Đã khoá. Nếu không hệ thống báo "You can only create a manual receipt for a purchase order in the purchase or done state."
- Các bước xử lý:
  1. Hệ thống mở cửa sổ wizard để tạo phiếu nhập kho thủ công
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Xem hóa đơn trên Đơn mua hàng
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Số lượng hóa đơn là 0 hoặc Trạng thái thuộc (RFQ, RFQ đã gửi, To Approve).
- Các bước xử lý:
  1. Hệ thống kiểm tra nếu đơn hàng thuộc loại tự động tạo từ giao dịch liên công ty và đang có hóa đơn hoặc có yêu cầu tạo hóa đơn, hệ thống báo lỗi: "These purchase order(s): '%s' were auto generated by inter company transactions, so you can't create bills for them.These bills will be auto generated when the supplier invoices were validated." [Code]
  2. Hệ thống lấy danh sách hóa đơn liên kết với đơn mua hàng.
  3. Nếu không tìm thấy hóa đơn nào, hệ thống đóng cửa sổ hiện tại.
  4. Nếu tìm thấy một hóa đơn, hệ thống mở hóa đơn đó ở chế độ biểu mẫu.
  5. Nếu tìm thấy nhiều hơn một hóa đơn, hệ thống mở danh sách các hóa đơn đó.
- Dữ liệu tự lấy: Danh sách hóa đơn lấy từ đơn mua hàng
- Kết quả: hiển thị hóa đơn; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Create Bill from Receipts trên Đơn mua hàng
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái phải là Đơn mua hàng hoặc Đã khoá. Thiếu thì hệ thống báo "Bills can only be created from confirmed purchase orders."
- Các bước xử lý:
  1. Hệ thống kiểm tra trạng thái đơn hàng.
  2. Hệ thống mở cửa sổ wizard để tạo hóa đơn từ đơn mua hàng.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]; chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Các nút dưới đây chưa lập phiếu (vượt giới hạn số phiếu của lần chạy): Budget, Catalog, Close Contract, Compare Product Lines, Confirm Receipt Date, Create Alternative, Create Amendment, Create Subcontractor Contract, Inbound Bill (OCR), Lock, Print RFQ, Re-Send by Email, Receive Products, Reopen, Request Advance Payments, Send PO by Email, Send by Email, Set To Draft, Set to Draft, Task Deliverable, Unlock, action_open_reconcile_view, action_rfq_send, action_view_advance_payment, action_view_advance_payment_request, action_view_amendments, action_view_custom_declarations, action_view_inbound_bills, action_view_job_cost_lines, action_view_landed_cost_po, action_view_landed_costs, action_view_ocr_requests, action_view_picking, action_view_sale_orders, action_view_subcontractor_contracts, action_view_subcontractor_picking, action_view_vendor_ipc, action_view_workflow_request.

## Công thức tính

Số tiền tạm ứng
Số tiền tạm ứng bằng tổng các giá trị của phần thanh toán từ các hóa đơn liên quan.
Công thức: Số tiền tạm ứng = Tổng (Phần thanh toán của các hóa đơn)
Chưa xác định [?] cách thức lấy phần thanh toán từ hóa đơn.
Số liệu minh họa: Nếu các hóa đơn liên quan có các phần thanh toán là 100, 200 và 300, thì Số tiền tạm ứng là 600.

SL thanh toán
Chưa có công thức.

Amendment Count
Amendment Count bằng số lượng các bản sửa đổi có trạng thái là 'confirmed'.
Công thức: Amendment Count = Số lượng bản sửa đổi (Trạng thái = 'confirmed')
Số liệu minh họa: Nếu có 3 bản sửa đổi và cả 3 đều ở trạng thái 'confirmed', Amendment Count là 3.

Thuế
Chưa có công thức.

Tổng
Tổng bằng Số tiền trước thuế cộng với Thuế.
Công thức: Tổng = Số tiền trước thuế + Thuế
Số liệu minh họa: Nếu Số tiền trước thuế là 100 và Thuế là 10, Tổng là 110.

Số tiền trước thuế
Chưa có công thức.

Available Transfer Types
Chưa có công thức.

Dự án
Dự án lấy từ Dự án của yêu cầu mua hàng liên quan.
Công thức: Dự án = Dự án của yêu cầu mua hàng
Số liệu minh họa: Nếu yêu cầu mua hàng thuộc Dự án A, Dự án sẽ là Dự án A.

Contract Status
Trạng thái hợp đồng được xác định dựa trên trạng thái hiện tại của đơn hàng:
- Nếu trạng thái là 'draft', 'sent', 'to approve': Trạng thái hợp đồng là 'draft'.
- Nếu trạng thái là 'purchase': Trạng thái hợp đồng là 'in_progress'.
- Nếu trạng thái là 'done', 'cancel': Trạng thái hợp đồng là giá trị tương ứng của trạng thái đó.

Contractor Rating Answer Id
Chưa có công thức.

Chi tổng hóa đơn
Chưa có công thức.

Chỉ tổng biên lai
Chưa có công thức.

## Wizard

Trình soạn thảo email
Mở từ nút: Send by Email
Cần chọn bản ghi trước: Đơn mua hàng
Các trường nhập và mặc định:
- Tiêu đề: Luôn bắt buộc trên màn hình; mặc định tự tính từ Chế độ soạn thảo, Mô hình tài liệu liên quan, Thông báo chính, Record Name (có lưu)
- Nội dung: mặc định tự tính từ Chế độ soạn thảo, Mô hình tài liệu liên quan, Miền hiệu lực, ID tài liệu liên quan (có lưu)
- Thông báo chính: mặc định -
- Sử dụng mẫu: mặc định theo màn hình hoặc nút mở chứng từ
- Tệp đính kèm: mặc định tự tính từ Chế độ soạn thảo, Mô hình tài liệu liên quan, Miền hiệu lực, ID tài liệu liên quan (có lưu)
- Bố cục email thông báo: mặc định theo màn hình hoặc nút mở chứng từ; tự tính từ Sử dụng mẫu (có lữu)
- Từ: mặc định tự tính từ Chế độ soạn thảo, Từ, Mô hình tài liệu liên quan, Miền hiệu lực (có lữu)
- Tác giả: mặc định tự tính từ Chế độ soạn thảo, Từ, Mô hình tài liệu liên quan, Miền hiệu lực (có lữu)
- Chế độ soạn thảo: mặc định Đưa vào tài liệu; mặc định theo màn hình hoặc nút mở chứng từ
- Soạn thảo theo lô: mặc định tự tính từ Miền hiệu lực, ID tài liệu liên quan
- Mô hình tài liệu liên quan: mặc định tự tính từ Chế độ soạn thảo, Thông báo chính (có lữu)
- Đã bật luồng: mặc định tự tính từ Mô hình tài liệu liên quan
- ID tài liệu liên quan: mặc định tự tính từ Chế độ soạn thảo, Thông báo chính (có lữu)
- Miền hiệu lực: mặc định -
- Người phụ trách: mặc định -
- Tên miền bí danh: mặc định tự tính từ Chế độ soạn thảo, Mô hình tài liệu liên quan, Miền hiệu lực, ID tài liệu liên quan (có lữu)
- Công ty: mặc định tự tính từ Chế độ soạn thảo, Mô hình tài liệu liên quan, Miền hiệu lực, ID tài liệu liên quan (có lữu)
- Record Name: mặc định tự tính từ Chế độ soạn thảo, Mô hình tài liệu liên quan, Thông báo chính, Miền hiệu lực (có lữu)
- Kiểu phụ: mặc định tự tính từ Chế độ soạn thảo (có lữu)
- Là một nhật ký: mặc định tự tính từ Kiểu phụ
- Trả lời Đến: Luôn bắt buộc khi Trả lời khác Lưu trữ email và email trả lời trong cửa sổ trò chuyện của từng bản ghi và Chế độ soạn thảo là Email Gửi thư hàng loạt; mặc định tự tính từ Chế độ soạn thảo, Mô hình tài liệu liên quan, Miền hiệu lực, ID tài liệu liên quan (có lữu)
- Cân nhắc tạo câu trả lời thành luồng mới: mặc định theo màn hình hoặc nút mở chứng từ; tự tính từ Mô hình tài liệu liên quan (có lữu)
- Trả lời: mặc định tự tính từ Cân nhắc tạo câu trả lời thành luồng mới
- Các liên hệ bổ sung: mặc định tự tính từ Chế độ soạn thảo, Mô hình tài liệu liên quan, Thông báo chính, Miền hiệu lực (có lữu)
- Xoá email: mặc định tự tính từ Chế độ soạn thảo, Sử dụng mẫu (có lữu)
Kết quả:
- Nút Send: Hiển thị khi Là một nhật ký
- Nút Log: Hiển thị khi không Là một nhật ký
- Nút Save Template: Hiển thị theo điều kiện trên màn hình; cập nhật trường Tiêu đề
- Nút Save: Luôn hiển thị; cập nhật trường Tệp đính kèm
- Nút Cancel: Luôn hiển thị; cập nhật trường Tiêu đề
Hủy được không: Có, thông qua nút Cancel.

Công cụ dùng để đặt trước giá trị cho đơn mua hàng dự trù
Mở từ nút: Create Alternative
Cần chọn bản ghi trước: Đơn mua hàng
Các trường nhập và mặc định:
- Đơn mua hàng gốc: mặc định -
- Nhà cung cấp: Luôn bắt buộc
- Thông báo cảnh báo: mặc định tự tính từ Nhà cung cấp, Sao chép sản phẩm
- Sao chép sản phẩm: mặc định True
Kết quả:
- Nút Create Alternative: Luôn hiển thị
Hủy được không: Chưa xác định [?]

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Hoá đơn | "You may not have both invoices and receipts for the same purchase order `%s`. Either should be fine." | [?] |
| Lưu thay đổi Là hợp đồng nhà thầu | "Subcontract products cannot be used on commercial purchase orders." | [?] |
| Lưu | "You cannot delete Subcontractor Contracts that are not in Draft state." | [?] |
| Bấm nút Approve Order | "In the request for quotation %s, landed cost product '%s' has no scheduled order date. So, it is not possible to create a purchase order for the landed cost products. Please update this scheduled order date." | [?] |
| Bấm nút Create Bill | "Receipts was created from this purchase order, You can't create Invoice" | [?] |
| Bấm nút Create Bill | "Invoice was created from this purchase order, You can't create Receipt" | [?] |
| Bấm nút Create Bill | "There is no invoiceable line. If a product has a control policy based on received quantity, please make sure that a quantity has been received." | [?] |
| Bấm nút Create Bill | "Storable and consumable products are billed from their receipts: use "Create Bill from Receipts"." | [?] |
| Bấm nút action_view_invoice | "These purchase order(s): '%s' were auto generated by inter company transactions, so you can't create bills for them.These bills will be auto generated when the supplier invoices were validated." | [?] |
| Bấm nút Create Bills | "Receipts was created from this purchase order, You can't create Invoice" | [?] |
| Bấm nút Create Bills | "Invoice was created from this purchase order, You can't create Receipt" | [?] |
| Bấm nút Create Bills | "There is no invoiceable line. If a product has a control policy based on received quantity, please make sure that a quantity has been received." | [?] |
| Bấm nút Create Bills | "Storable and consumable products are billed from their receipts: use "Create Bill from Receipts"." | [?] |
| Bấm nút Create Receipt | "Receipts was created from this purchase order, You can't create Invoice" | [?] |
| Bấm nút Create Receipt | "Invoice was created from this purchase order, You can't create Receipt" | [?] |
| Bấm nút Create Receipt | "There is no invoiceable line. If a product has a control policy based on received quantity, please make sure that a quantity has been received." | [?] |
| Bấm nút Create Receipt | "Storable and consumable products are billed from their receipts: use "Create Bill from Receipts"." | [?] |
| Bấm nút Create Receipts | "Receipts was created from this purchase order, You can't create Invoice" | [?] |
| Bấm nút Create Receipts | "Invoice was created from this purchase order, You can't create Receipt" | [?] |
| Bấm nút Create Receipts | "There is no invoiceable line. If a product has a control policy based on received quantity, please make sure that a quantity has been received." | [?] |
| Bấm nút Create Receipts | "Storable and consumable products are billed from their receipts: use "Create Bill from Receipts"." | [?] |
| Bấm nút Create Bill from Receipts | "Bills can only be created from confirmed purchase orders." | [?] |
| Bấm nút Create Bills from Receipts | "Bills can only be created from confirmed purchase orders." | [?] |
| Bấm nút Create Receipt | "You can only create a manual receipt for a purchase order in the purchase or done state." | [?] |

## Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Mã đơn hàng | Luôn khóa trên một số màn hình | Khóa |
| Hạn đặt hàng | Đã hủy, Đã khoá, Đơn mua hàng | Khóa |
| Ngày xác nhận | - | Không sửa tay |
| Nhà cung cấp | Đã hủy, Đã khoá, Đơn mua hàng hoặc luôn khóa trên một số màn hình | Khóa |
| Địa chỉ dropship | Đã hủy, Đã khoá, Đơn mua hàng | Khóa |
| Tiền tệ | Đã hủy, Đã khoá, Đơn mua hàng hoặc luôn khóa trên một số màn hình | Khóa |
| Trạng thái | - | Không sửa tay |
| Chi tiết đơn hàng | Đã khoá, Đã hủy hoặc theo điều kiện trên màn hình | Khóa |
| Trạng thái thanh toán | - | Không sửa tay (tự tính hoặc tự lấy) |
| Ngày hàng về dự kiến | Không thuộc (RFQ, RFQ đã gửi, To Approve, Đơn mua hàng) | Khóa |
| Số tiền trước thuế | - | Không sửa tay (tự tính hoặc tự lấy) |
| Tổng thuế | Luôn khóa trên một số màn hình | Khóa |
| Tổng | - | Không sửa tay (tự tính hoặc tự lấy) |
| Vị trí tài chính | Đã thanh toán hết hoặc Đã khoá | Khóa |
| Phương thức làm tròn khi tính thuế | - | Không sửa tay (tự tính hoặc tự lấy) |
| Điều khoản thanh toán | Đã thanh toán hết hoặc Đã khoá | Khóa |
| Incoterm | Đã khoá | Khóa |
| Sản phẩm | Đơn mua hàng, To Approve, Đã khoá, Đã hủy | Khóa |
| Công ty | Đã hủy, Đã khoá, Đơn mua hàng hoặc luôn khóa trên một số màn hình | Khóa |
| Nhắc nhở đã xác nhận | - | Không sửa tay |
| Nhận hàng đã xác nhận | - | Không sửa tay |
| Đơn mua hàng dự trù | Theo điều kiện trên màn hình | Khóa |
| Địa điểm Incoterm | Đã khoá | Khóa |
| Giao hàng đến | Đã hủy, Đã khoá, Đơn mua hàng | Khóa |
| Loại vị trí đích | - | Không sửa tay (tự tính hoặc tự lấy) |
| Nhật ký hoá đơn | Không thuộc [RFQ, RFQ đã gửi] | Khóa |
| Quotation Notes | Khác RFQ | Khóa |
| Phiếu giá IPC | Đã hủy, Đã khoá, Đơn mua hàng | Khóa |
| Sections | Luôn khóa trên một số màn hình | Khóa |
| Sub Contractor Job | Luôn khóa trên một số màn hình | Khóa |
| Sh Account Payment Ids | Luôn khóa trên một số màn hình | Khóa |
| Residual amount | - | Không sửa tay (tự tính hoặc tự lấy) |
| Đơn bán liên công ty | - | Không sửa tay |
| Mua phí về kho | Đã hủy, Đã khoá, Đơn mua hàng, RFQ đã gửi, To Approve | Khóa |
| Đơn mua phí về kho | - | Không sửa tay |
| Điều chỉnh phí về kho | - | Không sửa tay |
| Nhập khẩu nước ngoài | Khác RFQ | Khóa |
| Phiếu thông quan nhập khẩu | - | Không sửa tay |
| Dự án | Is Readonly Contract Project | Khóa |
| Phiếu giá IPC | Luôn khóa trên một số màn hình | Khóa |
| Loại hình dịch vụ | Requisitions hoặc Trạng thái khác RFQ | Khóa |
| Procurement Type | Khi Chứng từ gốc | Khóa |
| Amendment | Luôn khóa trên một số màn hình | Khóa |
| Current Version | Luôn khóa trên một số màn hình | Khóa |

### Thêm và xóa dữ liệu
Hệ thống kiểm tra các điều kiện sau khi thực hiện thay đổi:
*   Công ty sản phẩm: Thông báo nếu báo giá chứa sản phẩm từ công ty khác với công ty của báo giá.
*   Hóa đơn và Biên nhận: Thông báo nếu đơn mua hàng có cả hóa đơn và biên nhận.
*   Sản phẩm thầu phụ: Thông báo nếu sản phẩm thầu phụ được sử dụng trên đơn mua hàng thương mại.

### Xóa chứng từ
Chưa xác định [?] trạng thái nào cho phép xóa chứng từ.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Hệ thống thực hiện gửi nhắc nhở cho Đơn mua hàng định kỳ mỗi 1 ngày. Việc kích hoạt và chọn bản ghi thực hiện theo cấu hình khi cài [?].

Các hành động tự động và thủ công trên Đơn mua hàng:
* Chia sẻ: Thực hiện hành động chia sẻ đơn hàng.
* Tạo hóa đơn nhà cung cấp: Tạo hóa đơn dựa trên các bản ghi được chọn.
* Gửi nhắc nhở: Gửi email nhắc nhở cho đơn hàng.

Hệ thống gửi các loại email sau:
* Purchase: Request For Quotation: Gửi đến đối tác liên quan.
* Purchase: Purchase Order: Gửi đến đối tác liên quan.
* Purchase: Vendor Reminder: Gửi đến đối tác liên quan.

Các trường thông tin được theo dõi thay đổi trên Đơn mua hàng bao gồm:
* Nhà cung cấp
* Trạng thái
* Số tiền trước thuế
* Bên mua
* Nhập khẩu nước ngoài
* Progress Report Approver

Hệ thống tự động ghi lại lịch sử thay đổi và thông báo cho các hành động sau:
* Ghi nhận thông báo khi tạo hoặc cập nhật đơn hàng.
* Ghi nhận thông báo khi thực hiện hành động chia sẻ.
* Ghi nhận thông báo khi gửi nhắc nhở.
* Ghi nhận thông báo khi thực hiện các hành động xác nhận hoặc xem trước email nhắc nhở.
* Ghi nhận thông báo khi tạo đơn hàng hoặc cập nhật hoạt động OCR.
* Lập lịch hoạt động khi cập nhật ngày tạo hoạt động.

## Liên kết phân hệ khác

Mức tin cậy: [Code]

### Liên kết phân hệ khác

Khi thực hiện các hành động trên Đơn mua hàng, hệ thống tự động tạo các chứng từ liên quan đến hợp đồng thầu phụ và sửa đổi đơn hàng.

#### Tạo hợp đồng thầu phụ
Khi thực hiện hành động tạo hợp đồng thầu phụ, hệ thống tạo mới một Đơn mua khác với các thông tin sau:
*   Đối tác: Lấy từ thông tin đối tác trên đơn mua hiện tại.
*   Đánh dấu thầu phụ: Hệ thống tự động xác định là hợp đồng thầu phụ.
*   Nguồn gốc: Liên kết với tên của đơn mua hiện tại.
*   Đơn mua gốc: Liên kết với ID của đơn mua hiện tại.
*   Nhà thầu phụ: Lấy từ thông tin nhà thầu phụ được chọn.
*   Dự án hợp đồng: Lấy từ thông tin dự án của nhà thầu phụ.
*   Chi tiết mua hàng: Hệ thống sao chép các dòng sản phẩm từ đơn mua hiện tại sang đơn mua mới bao gồm: tên sản phẩm, số lượng sản phẩm, đơn vị tính, đơn giá, chi phí công việc, dòng chi phí công việc và các loại thuế.

#### Tạo sửa đổi đơn hàng
Hệ thống cho phép tạo Chứng từ khác để sửa đổi đơn hàng với điều kiện đơn mua phải ở trạng thái Đã xác nhận hoặc Xong.
*   Số phiên bản: Hệ thống tự động lấy số phiên bản lớn nhất hiện tại cộng thêm 1.
*   Ngày sửa đổi: Hệ thống tự động lấy ngày hiện tại.

> **Lưu ý:** Hệ thống chỉ cho phép tạo sửa đổi khi đơn hàng đã được xác nhận hoặc hoàn tất.

#### Các tác vụ liên quan khác
*   Cập nhật thông tin chi tiết mua hàng: Hệ thống thực hiện cập nhật thông tin khi có hành động ghi hoặc cập nhật.
*   Khấu trừ thanh toán: Hệ thống thực hiện xử lý bút toán hoặc hóa đơn khi có hành động thực hiện khấu trừ thanh toán.
*   Nhóm đơn mua cho thông báo mời thầu: Hệ thống thực hiện tạo hoặc ghi nhóm đơn mua khi có hành động liên quan đến thông báo mời thầu.

## Báo cáo liên quan

Mức tin cậy: [UI]

### Đơn mua hàng

#### Purchase Order
* Nơi mở: Trong danh sách Đơn mua hàng.
* Người xem: Chưa xác định [?].
* Tham số lọc: Chưa xác định [?].
* Nguồn dữ liệu và điều kiện chọn dòng: Dữ liệu từ Đơn mua hàng.
* Định dạng: PDF.
* Khổ giấy: Chưa xác định [?].
* In nhiều bản ghi: Chưa xác định [?].
* Ngôn ngữ in: Chưa xác định [?].
* Lưu bản in thành tệp đính kèm: Chưa xác định [?].

#### Request for Quotation
* Nơi mở: Trong danh sách Đơn mua hàng.
* Người xem: Chưa xác định [?].
* Tham số lọc: Chưa xác định [?].
* Nguồn dữ liệu và điều kiện chọn dòng: Dữ liệu từ Đơn mua hàng.
* Định dạng: PDF.
* Khổ giấy: Chưa xác định [?].
* In nhiều bản ghi: Chưa xác định [?].
* Ngôn ngữ in: Chưa xác định [?].
* Lưu bản in thành tệp đính kèm: Chưa xác định [?].

#### Request for Quotation (.xlsx)
* Nơi mở: Trong danh sách Đơn mua hàng.
* Người xem: Chưa xác định [?].
* Tham số lọc: Chưa xác định [?].
* Nguồn dữ liệu và điều kiện chọn dòng: Dữ liệu từ Đơn mua hàng.
* Định dạng: Excel.
* Khổ giấy: Chưa xác định [?].
* In nhiều bản ghi: Chưa xác định [?].
* Ngôn ngữ in: Chưa xác định [?].
* Lưu bản in thành tệp đính kèm: Chưa xác định [?].

#### Request for Quotation (.pdf)
* Nơi mở: Trong danh sách Đơn mua hàng.
* Người xem: Chưa xác định [?].
* Tham số lọc: Chưa xác định [?].
* Nguồn dữ liệu và điều kiện chọn dòng: Dữ liệu từ Đơn mua hàng.
* Định dạng: PDF.
* Khổ giấy: Chưa xác định [?].
* In nhiều bản ghi: Chưa xác định [?].
* Ngôn ngữ in: Chưa xác định [?].
* Lưu bản in thành tệp đính kèm: Chưa xác định [?].

#### Purchase Order (.pdf)
* Nơi mở: Trong danh sách Đơn mua hàng.
* Người xem: Chưa xác định [?].
* Tham số lọc: Chưa xác định [?].
* Nguồn dữ liệu và điều kiện chọn dòng: Dữ liệu từ Đơn mua hàng.
* Định dạng: PDF.
* Khổ giấy: Chưa xác định [?].
* In nhiều bản ghi: Chưa xác định [?].
* Ngôn ngữ in: Chưa xác định [?].
* Lưu bản in thành tệp đính kèm: Chưa xác định [?].

#### Purchase Order (.xlsx)
* Nơi mở: Trong danh sách Đơn mua hàng.
* Người xem: Chưa xác định [?].
* Tham số lọc: Chưa xác định [?].
* Nguồn dữ liệu và điều kiện chọn dòng: Dữ liệu từ Đơn mua hàng.
* Định dạng: Excel.
* Khổ giấy: Chưa xác định [?].
* In nhiều bản ghi: Chưa xác định [?].
* Ngôn ngữ in: Chưa xác định [?].
* Lưu bản in thành tệp đính kèm: Chưa xác định [?].

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| purchase user | có | có | có | có |
| purchase manager | có | có | có | có |
| Show Accounting Features - Readonly | có | - | - | - |
| Billing | có | có | - | - |
| Portal | có | - | - | - |
| User | có | - | - | - |
| User | có | - | - | - |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn dựa trên quy tắc lọc đa công ty áp dụng cho mọi người. Quy tắc lọc toàn cục yêu cầu thỏa mãn đồng thời tất cả các điều kiện, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện.

Hệ thống có trường Công ty và quy tắc lọc theo công ty để đảm bảo tính riêng biệt của dữ liệu. Các nhóm người dùng có quyền truy cập khác nhau đến các nút như In yêu cầu báo giá, Phê duyệt đơn hàng, Xác nhận ngày nhận, Mở khóa, Nhận sản phẩm, Tạo biên nhận và Tạo các biên nhận. Một số chức năng chạy quyền hệ thống được thực hiện để vượt phân quyền trong các tác vụ như kiểm tra công ty của dòng đơn hàng, ghi, tạo, phê duyệt, hủy, thêm nhà cung cấp vào sản phẩm, khấu trừ thanh toán, tạo đơn bán hàng nội bộ, tạo chuỗi nội bộ, chuẩn bị dữ liệu đơn bán hàng nội bộ, tính toán cảnh báo xuất nhập khẩu, tính toán lịch sử luồng công việc, lấy dữ liệu ký duyệt luồng công việc và xác thực dòng tài sản.

Nhóm người dùng Người dùng giao dịch ngoại thương có quyền xem đơn hàng có thuộc loại giao dịch ngoại thương. Nhóm Người dùng mua hàng có quyền xem, ghi, tạo và xóa đơn hàng.

> **Lưu ý:** Các quyền cụ thể của từng vai trò chưa xác định [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Chi tiết đơn hàng | Danh sách dòng con của chứng từ | Chi tiết mua hàng |
| Đơn mua hàng dự trù | Danh sách dòng con của chứng từ | Đơn mua hàng |
| Quotation Notes | Danh sách dòng con của chứng từ | - |
| Sections | Danh sách dòng con của chứng từ | Chi tiết mua hàng |
| Additional Detail ID | Danh sách dòng con của chứng từ | - |
| Sh Account Payment Ids | Danh sách dòng con của chứng từ | Phiếu thanh toán |
| Mua phí về kho | Danh sách dòng con của chứng từ | Mua phí về kho |
| Điều chỉnh phí về kho | Danh sách dòng con của chứng từ | Chi tiết Điều chỉnh Giá trị Kho |
| Các khoản giữ lại | Danh sách dòng con của chứng từ | - |
| Phiếu giá IPC | Danh sách dòng con của chứng từ | Phiếu giá (IPC) |
| Advance Tracking | Danh sách dòng con của chứng từ | - |
| Chi phí | Danh sách dòng con của chứng từ | Chi phí |
| Contract Details | Danh sách dòng con của chứng từ | - |
| Kế hoạch S-Curve | Danh sách dòng con của chứng từ | Kế hoạch sản lượng thanh toán |
| Amendment | Danh sách dòng con của chứng từ | - |
| Purchase Aggregated Tax Lines | Danh sách dòng con của chứng từ | - |
| Hóa đơn đầu vào | Danh sách dòng con của chứng từ | Hóa đơn đầu vào |
| Yêu cầu OCR | Danh sách dòng con của chứng từ | Yêu cầu OCR hóa đơn nhà cung cấp |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-S-008 | Hệ thống thay thế hoàn toàn phương thức tạo hóa đơn từ đơn hàng mua vì hàng hóa bị bỏ qua khi lập hóa đơn theo từng dòng sản phẩm. Logic chuẩn của Odoo bị bỏ qua để thực hiện việc lập hóa đơn từ trình điều khiển chuyển hàng thay vì từ đơn hàng mua. | - | Cao | Code | [Hồ sơ kỹ thuật](../../_tech/mua_hang/purchase_order.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là thay đổi hành vi chuẩn có lý do rõ ràng. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/mua_hang/purchase_order.md](../../_tech/mua_hang/purchase_order.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
