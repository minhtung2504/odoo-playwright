---
title: Đơn mua hàng
linh_vuc: Kế toán & Tài chính
loai: chung_tu
model: purchase.order
do_tin_cay: Code+View
cap_nhat: 2026-11-23
---
# Đơn mua hàng

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs) sinh ngày 2026-11-23 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): không có
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): RFQ -> RFQ đã gửi -> To Approve -> Đơn mua hàng -> Đã khoá / Đã hủy
- [Trường và công thức chính](#công-thức-tính): Số tiền tạm ứng = Tổng số tiền của các hóa đơn con trong danh sách hóa đơn được đối chiếu. SL thanh toán = Số lượng bản ghi trong danh sách các đơn hàng thanh toán liên kết. Amendment Count = Số lượng bản ghi trong danh sách các yêu cầu sửa đổi có trạng thái là đã xác nhận. Thuế = Tổng số tiền thuế của các dòng sản phẩm trong đơn hàng. Tổng = Số tiền trước thuế + Thuế. Số tiền trước thuế = Tổng số tiền của các dòng sản phẩm trong đơn hàng (không bao gồm thuế). Dự án = ID dự án từ yêu cầu mua hàng liên kết. Contract Status = Trạng thái hợp đồng dựa trên trạng thái hiện tại của đơn hàng. Chi tổng hóa đơn = Số lượng hóa đơn và biên lai. Chỉ tổng biên lai = Số lượng biên lai.
- [Nút chính](#nút-bấm-và-chức-năng): Approve Order, Cancel, Confirm Order, Confirm Receipt Date, Lock, Set to Draft, Unlock, Update Analytic Distribution
- [Chặn chính](#quy-tắc-chặn): Trạng thái không thuộc (RFQ, To Approve, RFQ đã gửi, Đơn mua hàng) khi bấm Cancel
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): Liên kết với Đơn mua: tạo mới Đơn mua cho hợp đồng thầu phụ. Liên kết với Chứng từ khác: tạo mới chứng từ sửa đổi. Liên kết với Bút toán hoặc hóa đơn: tạo hoặc cập nhật bút toán hoặc hóa đơn. Liên kết với Chi tiết mua hàng: cập nhật thông tin chi tiết mua hàng. Liên kết với Nhóm đơn mua hàng cho thông báo mời thầu: tạo mới hoặc cập nhật nhóm đơn mua hàng.

## Hỏi đáp nhanh

#### Đơn mua hàng: Vì sao không hủy được đơn hàng khi có hóa đơn liên quan?
Cách hỏi khác: tại sao không cho hủy đơn hàng; lỗi không hủy được đơn hàng là gì
Hệ thống không cho phép hủy nếu có hóa đơn nhà cung cấp nào không ở trạng thái Đã hủy hoặc Dự thảo. Hệ thống sẽ báo "Unable to cancel this purchase order. You must first cancel the related vendor bills."
Xem mục Nút bấm và chức năng

#### Đơn mua hàng: Lỡ bấm nút Cancel khi đơn hàng đang ở trạng thái Đơn mua hàng thì sao?
Cách hỏi khác: thao tác sai khi hủy đơn hàng; xử lý thế nào nếu đơn hàng đang ở trạng thái Đơn mua hàng mà bấm hủy
Chưa đủ dữ liệu trong tài liệu.
Xem mục Quy trình

#### Đơn mua hàng: Khi nào đơn hàng được chuyển sang trạng thái Đơn mua hàng?
Cách hỏi khác: làm sao để xác nhận đơn hàng; quy trình chuyển sang trạng thái Đơn mua hàng
Đơn hàng chuyển sang trạng thái Đơn mua hàng khi người dùng bấm nút Approve Order và đơn hàng đang ở trạng thái khác To Approve. Hệ thống sẽ kiểm tra quyền phê duyệt, thực hiện các bước xác nhận đơn hàng và cập nhật trạng thái.
Xem mục Quy trình

#### Đơn mua hàng: Bấm nút Lock thì hệ thống làm gì?
Cách hỏi khác: nút khóa đơn hàng có tác dụng gì; khóa đơn hàng để làm gì
Hệ thống khóa đơn hàng để ngăn chỉnh sửa khi người dùng bấm nút Lock và đơn hàng đang ở trạng thái khác Đơn mua hàng.
Xem mục Đảo hoặc điều chỉnh

#### Đơn mua hàng: Dự án tự lấy từ đâu? Sửa lại được không?
Cách hỏi khác: trường Dự án lấy từ đâu; có sửa được Dự án không
Dự án được lấy từ trường Dự án trên yêu cầu mua hàng liên kết.
Trường này không cho phép sửa đổi vì thuộc nhóm trường không sửa tay (tự tính hoặc tự lấy).
Ví dụ: Nếu yêu cầu mua hàng liên kết có Dự án là "Dự án A", thì trường Dự án trên Đơn mua hàng sẽ tự động lấy giá trị "Dự án A".
Xem mục Giá trị tự động điền.

#### Đơn mua hàng: Sau khi Đã hủy có sửa được các trường nào không?
Cách hỏi khác: Đơn hàng đã hủy có sửa được gì không
Các trường thuộc nhóm Hạn đặt hàng, Nhà cung cấp, Địa chỉ dropship, Tiền tệ, Sản phẩm, Công ty, Đơn mua hàng dự trù, Giao hàng đến và Phiếu giá IPC đều bị khóa khi trạng thái là Đã hủy.
Các trường khác như Ngày xác nhận, Trạng thái, Nhận hàng đã xác nhận, Số tiền trước thuế, Tổng, Phương thức làm tròn khi tính thuế, Đơn bán liên công ty, Đơn mua phí về kho, Điều chỉnh phí về kho, Phiếu thông quan nhập khẩu, Dự án, Loại hình dịch vụ, Procurement Type, Amendment và Current Version đều không cho phép sửa đổi.
Xem mục Sửa và xóa theo trạng thái.

#### Đơn mua hàng: Khi bấm nút Approve Order hệ thống làm gì?
Cách hỏi khác: nút phê duyệt đơn hàng làm gì
Hệ thống kiểm tra quyền phê duyệt dựa trên cấu hình số bước xác nhận và hạn mức của người dùng.
Hệ thống kiểm tra và tạo đơn mua hàng cho các sản phẩm chi phí hạ tầng nếu chưa có ngày đặt hàng.
Hệ thống thực hiện các bước xác nhận đơn hàng, cập nhật trạng thái thành Đơn mua hàng và ghi nhận ngày phê duyệt.
Hệ thống thực hiện bổ sung nhà cung cấp vào sản phẩm và lập lịch hoạt động xác nhận cho yêu cầu vật tư.
Xem mục Nút bấm và chức năng.

#### Đơn mua hàng: Đơn mua hàng có liên kết gì sang các phân hệ khác?
Cách hỏi khác: đơn mua hàng có tác động gì sang hệ thống khác
Khi bấm nút tạo hợp đồng thầu phụ, hệ thống tạo mới một Đơn mua cho hợp đồng thầu phụ với các thông tin như Đối tác, Sản phẩm, Số lượng, Đơn vị tính, Đơn giá, Chi phí công việc và Thuế được sao chép sang.
Khi bấm nút tạo sửa đổi, hệ thống tạo mới một chứng từ sửa đổi và cập nhật ngày sửa đổi là ngày hiện tại.
Khi thực hiện các hành động liên quan đến việc khấu trừ thanh toán, hệ thống sẽ tạo hoặc cập nhật bút toán hoặc hóa đơn.
Hệ thống cập nhật thông tin chi tiết mua hàng khi có sự thay đổi về thông tin đơn hàng.
Xem mục Liên kết phân hệ khác.

#### Đơn mua hàng: Ai được phép bấm nút Cancel?
Cách hỏi khác: ai có quyền hủy đơn hàng
Chưa đủ dữ liệu trong tài liệu.
Xem mục Nút bấm và chức năng.

#### Đơn mua hàng: Số liệu trên báo cáo Đơn mua hàng lấy từ đâu?
Cách hỏi khác: báo cáo Đơn mua hàng lấy dữ liệu từ đâu
Dữ liệu của bản ghi Đơn mua hàng đang mở.
Xem mục Báo cáo liên quan.

## Cấu hình trước khi dùng

Đường dẫn menu: Purchase → Orders → Requests for Quotation, Purchase → Orders → Purchase Orders, Purchase → Orders → Subcontractor Contract.
Danh mục cần khai báo trước: chưa xác định [?].
Tham số cần bật: chưa xác định [?].
Cách cấp số chứng từ: chưa xác định [?].

## Quy trình

RFQ -> RFQ đã gửi -> To Approve -> Đơn mua hàng -> Đã khoá / Đã hủy

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
|---|---|---|---|---|
| RFQ | RFQ đã gửi | Send by Email | - | Trạng thái khác RFQ |
| RFQ | RFQ đã gửi | Gửi email | - | luôn |
| RFQ đã gửi | To Approve | Confirm Order | - | Trạng thái khác RFQ đã gửi |
| To Approve | Đơn mua hàng | Approve Order | Administrator | Trạng thái khác To Approve |
| Đơn mua hàng | Đã khoá | Lock | - | Trạng thái khác Đơn mua hàng |
| Đơn mua hàng | Đã hủy | Cancel | - | Trạng thái không thuộc (RFQ, To Approve, RFQ đã gửi, Đơn mua hàng) |
| Đã hủy | RFQ | Set to Draft | - | Trạng thái khác Đã hủy |
| Đã khoá | Đơn mua hàng | Unlock | Administrator | Trạng thái khác Đã khoá |
| RFQ | To Approve | Confirm | - | Contract Status khác Draft |
| Đơn mua hàng | Đơn mua hàng | Confirm Receipt Date | - | Trạng thái không thuộc (Đơn mua hàng, Đã khoá) hoặc Nhắc nhở đã xác nhận hoặc không Ngày hàng về dự kiến |
| Đơn mua hàng | Đơn mua hàng | Receive Products | User | Đã giao hoặc Trạng thái không thuộc (Đơn mua hàng, Đã khoá) hoặc Số lượng lô hàng đang nhập là 0 |
| Đơn mua hàng | Đơn mua hàng | Xem phiếu nhập kho | User | Số lượng lô hàng đang nhập là 0 |
| Đơn mua hàng | Đơn mua hàng | Create Bill | - | Trạng thái không thuộc (Đơn mua hàng, Đã khoá) hoặc Trạng thái thanh toán thuộc (Không có gì để lập hoá đơn, Đã thanh toán hết) |
| Đơn mua hàng | Đơn mua hàng | Create Bills | - | luôn |
| Đơn mua hàng | Đơn mua hàng | Create Bills from Receipts | - | luôn |
| Đơn mua hàng | Đơn mua hàng | Create Bill from Receipts | - | Trạng thái không thuộc (Đơn mua hàng, Đã khoá) |
| Đơn mua hàng | Đơn mua hàng | Create Receipt | purchase receipts | (Chỉ tổng biên lai > 0) hoặc (Trạng thái không thuộc (Đơn mua hàng, Đã khoá)) hoặc (Trạng thái thanh toán thuộc (Không có gì để lập hoá đơn, Đã thanh toán hết)) |
| Đơn mua hàng | Đơn mua hàng | Create Receipts | purchase receipts | luôn |
| Đơn mua hàng | Đơn mua hàng | Advance Payment | advance payment purchase | Trạng thái không thuộc [Đơn mua hàng, to_approve] |
| Đơn mua hàng | Đơn mua hàng | Create Customs Clearance Request | User | Số tài liệu thông quan hoặc không Yêu cầu thông quan hoặc không Nhập khẩu nước ngoài hoặc Trạng thái không thuộc [Đơn mua hàng, Đã khoá] |
| Đơn mua hàng | Đơn mua hàng | Create Subcontractor Contract | - | Là hợp đồng nhà thầu là đúng hoặc Trạng thái khác Đơn mua hàng |
| Đơn mua hàng | Đơn mua hàng | Create Vendor IPC | - | Là hợp đồng nhà thầu khác đúng |
| Đơn mua hàng | Đơn mua hàng | Request Advance Payments | - | Trạng thái không thuộc [Đơn mua hàng, Đã khoá] hoặc Trạng thái thanh toán là Đã thanh toán hết |
| Đơn mua hàng | Đơn mua hàng | Create Amendment | - | Trạng thái không thuộc (Đơn mua hàng, Đã khoá) |
| Đơn mua hàng | Đơn mua hàng | Inbound Bill (OCR) | - | Trạng thái không thuộc (Đơn mua hàng, Đã khoá) |

## Hướng dẫn thao tác

1. Chọn nút Create Alternative để tạo một bản ghi thay thế.
2. Hệ thống sẽ tạo mới một bản ghi Đơn mua hàng.

### Xác nhận
#### Confirm Order
- Kích hoạt: nút Confirm Order trên chứng từ.
- Ai được chạy: nhóm quyền hệ thống.
- Điều kiện trước: Trạng thái khác RFQ đã gửi.
- Các bước xử lý:
  1. Hệ thống chuyển đổi trạng thái đơn hàng.
- Kết quả: Đơn mua hàng được xác nhận.

#### Approve Order
- Kích hoạt: nút Approve Order trên chứng từ.
- Ai được chạy: nhóm quyền Administrator.
- Điều kiện trước: Trạng thái khác To Approve.
- Các bước xử lý:
  1. Hệ thống phê duyệt đơn hàng.
- Kết quả: Đơn hàng được phê duyệt.

#### Confirm Receipt Date
- Kích hoạt: nút Confirm Receipt Date trên chứng từ.
- Ai được chạy: không ai (không có quyền truy cập).
- Điều kiện trước: Trạng thái không thuộc (Đơn mua hàng, Đã khoá) hoặc Nhắc nhở đã xác nhận hoặc không Ngày hàng về dự kiến.
- Các bước xử lý:
  1. Hệ thống xác nhận ngày nhận hàng.
- Kết quả: Trường Nhắc nhở đã xác nhận được cập nhật.

### Hủy
#### Cancel
- Kích hoạt: nút Cancel trên chứng từ.
- Ai được chạy: nhóm quyền hệ thống.
- Điều kiện trước: Trạng thái không thuộc (RFQ, To Approve, RFQ đã gửi, Đơn mua hàng).
- Các bước xử lý:
  1. Hệ thống hủy bỏ đơn hàng.
- Kết quả: Đơn hàng chuyển sang trạng thái Đã hủy.

#### Set to Draft
- Kích hoạt: nút Set to Draft trên chứng từ.
- Ai được chạy: nhóm quyền hệ thống.
- Điều kiện trước: Trạng thái khác Đã hủy.
- Các bước xử lý:
  1. Hệ thống đưa đơn hàng về trạng thái dự thảo.
- Kết quả: Đơn hàng trở về trạng thái dự thảo.

### Đảo hoặc điều chỉnh
#### Lock
- Kích hoạt: nút Lock trên chứng từ.
- Ai được chạy: nhóm quyền hệ thống.
- Điều kiện trước: Trạng thái khác Đơn mua hàng.
- Các bước xử lý:
  1. Hệ thống khóa đơn hàng để ngăn chỉnh sửa.
- Kết quả: Đơn hàng được khóa.

#### Unlock
- Kích hoạt: nút Unlock trên chứng từ.
- Ai được chạy: nhóm quyền Administrator.
- Điều kiện trước: Trạng thái khác Đã khoá.
- Các bước xử lý:
  1. Hệ thống mở khóa đơn hàng.
- Kết quả: Đơn hàng được mở khóa.

#### Update Analytic Distribution
- Kích hoạt: nút Cập nhật phân bổ cho đơn hàng trên chứng từ.
- Ai được chạy: nhóm quyền analytic accounting.
- Điều kiện trước: Trạng thái khác RFQ.
- Các bước xử lý:
  1. Hệ thống cập nhật phân bổ cho đơn hàng.
- Kết quả: Trường Phân bổ theo chiều phân tích được cập nhật.

## Kịch bản minh họa

Kịch bản này mô tả quy trình phê duyệt một đơn hàng từ trạng thái Đang phê duyệt (To Approve) sang trạng thái Đơn mua hàng.

Kịch bản:
1. Người dùng có quyền phê duyệt (Administrator) thực hiện bấm nút Phê duyệt đơn hàng khi đơn hàng đang ở trạng thái Đang phê duyệt.
2. Hệ thống kiểm tra quyền phê duyệt dựa trên cấu hình số bước xác nhận của công ty và hạn mức phê duyệt của người dùng.
3. Hệ thống kiểm tra và tạo đơn mua hàng cho các sản phẩm chi phí hạ tầng (landed cost) nếu chưa có ngày đặt hàng.
4. Hệ thống thực hiện các bước xác nhận đơn hàng như tạo phiếu nhập kho, cập nhật trạng thái.
5. Hệ thống kiểm tra và tạo đơn bán hàng liên công ty nếu thỏa mãn điều kiện cấu hình.
6. Hệ thống gửi thông báo hoạt động xác nhận cho yêu cầu vật tư và ghi chatter.
7. Hệ thống cập nhật trạng thái thành Đơn mua hàng và ghi nhận ngày phê duyệt.
8. Nếu đơn hàng thuộc công ty có cấu hình khóa đơn hàng, hệ thống cập nhật trạng trạng thái thành Đã khoá.
9. Hệ thống thực hiện bổ sung nhà cung cấp vào sản phẩm.
10. Hệ thống kiểm tra và tạo đơn bán hàng liên công ty dựa trên cấu hình tự động xác nhận.
11. Hệ thống lập lịch hoạt động xác nhận cho yêu cầu vật tư.

Kết quả:
- Trạng thái đơn hàng chuyển sang Đơn mua hàng.
- Hệ thống sinh phiếu nhập kho ở trạng thái dự thảo.
- Bút toán Nợ/Có được ghi nhận theo trường cấu hình.

Ví dụ (số liệu minh họa):
Đơn hàng có tổng tiền 1.000.000 đ, cấu hình yêu cầu xác nhận 2 bước với hạn mức 500.000 đ. Người dùng có quyền phê duyệt đơn hàng trên 500.000 đ sẽ thực hiện thành công việc phê duyệt.

### Hủy đơn hàng
Kịch bản này mô tả quy trình hủy một đơn hàng khi không còn các ràng buộc về hóa đơn hoặc lệnh nhận hàng.

Kịch bản:
1. Người dùng thực hiện bấm nút Hủy trên đơn hàng đang ở trạng thái Đơn mua hàng.
2. Hệ thống kiểm tra các hóa đơn nhà cung cấp liên quan: Nếu có hóa đơn nào không ở trạng thái Đã hủy hoặc Dự thảo, hệ thống báo "Unable to cancel this purchase order. You must first cancel the related vendor bills."
3. Hệ thống kiểm tra việc nhận hàng: Nếu có bất kỳ lệnh nhận hàng nào đã hoàn thành, hệ thống báo "Unable to cancel purchase order [Tên đơn hàng] as some receptions have already been done."
4. Hệ thống xử lý các dòng đơn hàng:
   - Thực hiện hủy các lệnh di chuyển liên quan.
   - Nếu có lệnh di chuyển đích không phải trạng thái Đã hoàn thành hoặc Đã loại bỏ, hệ thống sẽ thực hiện hủy hoặc chuyển phương thức cung ứng sang MTS tùy thuộc vào cấu hình `propagate_cancel`.
5. Hệ thống cập nhật trạng thái đơn hàng thành Đã hủy và đặt Xác nhận nhắc nhở về False.
6. Hệ thống thực hiện hủy các lệnh nhận hàng có trạng thái khác Đã hủy.
7. Hệ thống xóa bỏ các liên kết đến các lệnh di chuyển.
8. Hệ thống gửi thông báo liên công ty nếu đơn hàng có liên kết đơn bán hàng liên công ty.
9. Hệ thống tìm các dòng chi phí hạ tầng liên quan đến đơn hàng này và xóa bỏ. Nếu đơn hàng không còn dòng sản phẩm nào, hệ thống sẽ thực hiện hủy và xóa bỏ các đơn hàng chi phí hạ tầng đó.
10. Hệ thống lập lịch hoạt động: Kiểm tra các đơn bán hàng liên quan qua dòng chi phí công việc. Nếu có sự sai lệch về thông tin vật tư, hệ thống sẽ lập lịch hoạt động cảnh báo hoặc thông báo cho đơn bán hàng tương ứng.
11. Hệ thống thực thi các logic hủy mặc định của hệ thống: Cập nhật trạng thái đơn hàng thành Đã hủy, xóa bỏ các liên kết và thực hiện các xử lý bổ sung của hệ thống.

Kết quả:
- Trạng thái đơn hàng chuyển sang Đã hủy.
- Hệ thống sinh trạng thái Đã hủy.
- Bút toán Nợ/Có được ghi nhận theo trường cấu hình.

> **Lưu ý:** Các trường như Số tiền tạm ứng, SL thanh toán, Amendment Count, Thuế, Tổng, Số tiền trước thuế, Dự án, Contract Status, Chi tổng hóa đơn và Chỉ tổng biên lai là các trường tính toán tự động, người dùng không thể sửa đổi trực tiếp.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (137 trường); 7 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Rating Capacity Experience | Rating Capacity Experience | - | Tùy chỉnh Xboss |
| Rating Technical | Rating Technical | - | Tùy chỉnh Xboss |
| Rating Contract Responsiveness | Rating Contract Responsiveness | - | Tùy chỉnh Xboss |
| Contractor Rating Answer Id | Contractor Rating Answer Id | - | Tùy chỉnh Xboss |
| Mã đơn hàng | Order Reference | - | Chuẩn Odoo |
| Mức độ ưu tiên | Priority | - | Chuẩn Odoo |
| Chứng từ gốc | Source Document | Reference of the document that generated this purchase order request (e.g. a sales order) | Chuẩn Odoo |
| Mã nhà cung cấp | Vendor Reference | Reference of the sales order or bid sent by the vendor. It's used to do the matching when you receive the products as this reference is usually written on the delivery order sent by your vendor. | Chuẩn Odoo |
| Hạn đặt hàng | Order Deadline | Depicts the date within which the Quotation should be confirmed and converted into a purchase order. | Chuẩn Odoo |
| Ngày xác nhận | Confirmation Date | - | Chuẩn Odoo |
| Nhà cung cấp | Vendor | Select the customer from the list of approved customers. | Chuẩn bị ghi đè |
| Địa chỉ dropship | Dropship Address | Put an address if you want to deliver directly from the vendor to the customer. Otherwise, keep empty to deliver to your own company. | Chuẩn Odoo |
| Tiền tệ | Currency | - | Chuẩn Odoo |
| Trạng thái | Status | - | Chuẩn Odoo |
| Chi tiết đơn hàng | Order Lines | - | Chuẩn Odoo |
| Điều khoản và điều kiện | Terms and Conditions | - | Chuẩn Odoo |
| Số lượng hóa đơn | Bill Count | - | Chuẩn Odoo |
| Hoá đơn | Bills | - | Chuẩn Odoo |
| Trạng thái thanh toán | Billing Status | - | Chuẩn Odoo |
| Ngày hàng về dự kiến | Expected Arrival | Delivery date promised by vendor. This date is used to determine expected arrival of products. | Chuẩn Odoo |
| Số tiền trước thuế | Untaxed Amount | Số tiền trước thuế của sản phẩm. | Chuẩn Odoo |
| Tổng thuế | Tax Totals | Tổng số tiền thuế. | Chuẩn bị ghi đè |
| Tổng | Total | Tổng số tiền thanh toán. | Chuẩn Odoo |
| Vị trí tài chính | Fiscal Position | Xác định vị trí tài chính để áp dụng quy định thuế. | Chuẩn Odoo |
| Quốc gia tính thuế | Tax Country Id | Chọn quốc gia để lọc các loại thuế phù hợp. | Chuẩn Odoo |
| Phương thức làm tròn khi tính thuế | Tax calculation rounding method | Chọn cách làm tròn khi tính toán thuế. | Chuẩn Odoo |
| Điều khoản thanh toán | Payment Terms | Chọn điều khoản thanh toán cho đơn hàng. | Chuẩn Odoo |
| Incoterm | Incoterm | Chọn điều kiện thương mại quốc tế. | Chuẩn Odoo |
| Sản phẩm | Product | Chọn sản phẩm cần mua. | Chuẩn Odoo |
| Bên mua | Buyer | Thông tin bên mua. | Chuẩn Odoo |
| Công ty | Company | Chọn công ty thực hiện giao dịch. | Chuẩn Odoo |
| Nhắc nhở đã xác nhận | Reminder Confirmed | Xác nhận nhà cung cấp đã nhận được email nhắc nhở. | Chuẩn Odoo |
| Nhận hàng đã xác nhận | Reception Confirmed | Xác nhận nhà cung cấp đã nhận hàng. | Chuẩn Odoo |
| Email nhắc nhở nhận hàng | Receipt Reminder Email | Gửi email nhắc nhở khi nhận hàng. | Chuẩn Odoo |
| Ngày trước khi nhận hàng | Days Before Receipt | Số ngày cần nhắc nhở trước khi nhận hàng. | Chuẩn Odoo |
| Requisitions | Requisitions | - | Tùy chỉnh Xboss |
| Hợp đồng khung | Blanket Order | Liên kết với hợp đồng khung. | Chuẩn Odoo |
| Số lượng | Is Quantity Copy | Chọn loại số lượng. | Chuẩn Odoo |
| Đơn mua hàng dự trù | Alternative POs | Danh sách các đơn mua hàng dự trù. | Chuẩn Odoo |
| Có đơn dự trù | Has Alternatives | Xác nhận đơn hàng có liên kết với đơn dự trù. | Chuẩn Odoo |
| Địa điểm Incoterm | Incoterm Location | Xác định địa điểm giao hàng theo điều kiện Incoterm. | Chuẩn Odoo |
| Số lượng lô hàng đang nhập | Incoming Shipment count | Số lượng lô hàng đang trong quá trình nhập. | Chuẩn Odoo |
| Giao hàng đến | Deliver To | Xác định loại nghiệp vụ giao hàng đến. | Chuẩn bị ghi đè |
| Loại vị trí đích | Destination Location Type | Technical field used to display the Drop Ship Address | Chuẩn Odoo |
| Đã giao | Is Shipped | Đánh dấu trạng thái hàng đã giao. | Chuẩn Odoo |
| Ngày hàng về | Arrival | Ngày hàng về đến kho. | Chuẩn Odoo |
| Tỷ lệ giao hàng đúng hạn | On Time Rate | Tỷ lệ giao hàng đúng hạn của đơn hàng. | Chuẩn Odoo |
| Trạng thái phiếu nhập kho | Receipt Status | Trạng thái hiện tại của phiếu nhập kho. | Chuẩn Odoo |
| Is Above Budget | Is Above Budget | - | Tùy chỉnh Xboss |
| Is Above Threshold | Is Above Threshold | - | Tùy chỉnh Xboss |
| Is Analytic | Is Analytic | - | Tùy chỉnh Xboss |
| Display Product Packaging | Display Product Packaging | Hiển thị bao bì của sản phẩm. | Tùy chỉnh Xboss |
| Is Required Journal | Is Required Journal | - | Tùy chỉnh Xboss |
| Nhật ký hoá đơn | Billing Journal | Chọn sổ nhật ký để ghi nhận hóa đơn. | Tùy chỉnh Xboss |
| Purchase Order Note Template | Purchase Order Note Template | - | Tùy chỉnh Xboss |
| Quotation Notes | Quotation Notes | - | Tùy chỉnh Xboss |
| Số tiền tạm ứng | Advance Payment Amount | Số tiền đã tạm ứng cho nhà cung cấp. | Tùy chỉnh Xboss |
| Thanh toán tạm ứng | Advance Payments | Danh sách các phiếu thanh toán tạm ứng. | Tùy chỉnh Xboss |
| SL thanh toán | Payments Count | Số lượng phiếu thanh toán tạm ứng. | Tùy chỉnh Xboss |
| Chỉ tổng biên lai | Only Receipt Count | Tổng số lượng biên lai của hóa đơn. | Tùy chỉnh Xboss |
| Chi tổng hóa đơn | Only Invoice Count | Tính tổng số lượng hóa đơn. | Tùy chỉnh Xboss |
| Phiếu giá IPC | IPC | Chọn phiếu giá IPC cho công trình. | Tùy chỉnh Xboss |
| Phiếu kho | Stock Picking | Liên kết với phiếu kho. | Tùy chỉnh Xboss |
| Số lượng bán hàng nguồn | Number of Source Sale | Số lượng bán hàng nguồn. | Chuẩn Odoo |
| Display Manufacturer | Display Manufacturer | Hiển thị thông tin nhà sản xuất. | Tùy chỉnh Xboss |
| Loại / Phân loại | Type | Chọn loại hoặc phân loại đơn mua. | Tùy chỉnh Xboss |
| Sections | Sections | Danh sách các phần của đơn mua. | Tùy chỉnh Xboss |
| Phân bổ theo chiều phân tích | Analytic Distribution | Phân bổ chi phí theo chiều phân tích. | Tùy chỉnh Xboss |
| Display Secondary Uom | Display Secondary Uom | Hiển thị đơn vị đo lường phụ. | Tùy chỉnh Xboss |
| Additional Detail ID | Additional Detail ID | Danh sách chi tiết bổ sung. | Tùy chỉnh Xboss |
| Sub Contractor Job | Sub Contractor Job | Chọn công việc cho nhà thầu phụ. | Tùy chỉnh Xboss |
| Sh Account Payment Ids | Sh Account Payment Ids | Danh sách các phiếu thanh toán. | Tùy chỉnh Xboss |
| Residual amount | Residual amount | Số tiền còn lại. | Tùy chỉnh Xboss |
| Tự động sinh đơn mua | Auto Generated Purchase Order | Tự động tạo đơn mua hàng. | Tùy chỉnh Xboss |
| Đơn bán liên công ty | Inter-Company Sale Order | Liên kết với đơn bán liên công ty. | Tùy chỉnh Xboss |
| Mua phí về kho | Purchase Landed Costs | Danh sách các phí về kho. | Tùy chỉnh Xboss |
| Phí về kho cho | Landed Costs for | Đơn mua hàng tạo ra phí về kho. | Tùy chỉnh Xboss |
| Đơn mua phí về kho | Landed Costs Orders | Danh sách các đơn mua phí về kho. | Tùy chỉnh Xboss |
| Mua phí về kho | Landed Cost Purchases | Số lượng đơn mua phí về kho. | Tùy chỉnh Xboss |
| Điều chỉnh phí về kho | Landed Cost Adjustments | Danh sách các dòng điều chỉnh phí về kho. | Tùy chỉnh Xboss |
| Phí về kho | Landed Costs | Chọn các chi phí phát sinh khi nhập hàng về kho. | Tùy chỉnh Xboss |
| SL phí về kho | Landed Costs Count | Số lượng chi phí về kho đã chọn. | Tùy chỉnh Xboss |
| Nhập khẩu nước ngoài | Foreign Import | Đánh dấu đơn hàng là giao dịch nhập khẩu nước ngoài. | Tùy chỉnh Xboss |
| Phiếu thông quan nhập khẩu | Customs Clearance Requests | Chọn các phiếu thông quan nhập khẩu liên quan. | Tùy chỉnh Xboss |
| Số tài liệu thông quan | # of Customs Declaration Documents | Số lượng phiếu thông quan nhập khẩu. | Tùy chỉnh Xboss |
| Available Transfer Types | Available Transfer Types | - | Tùy chỉnh Xboss |
| Yêu cầu thông quan | Customs Clearance Required | Xác định việc có yêu cầu thông quan hay không. | Tùy chỉnh Xboss |
| Cảnh báo nhập khẩu nước ngoài | Foreign Import Warning | Hiển thị cảnh báo cho đơn hàng nhập khẩu nước ngoài. | Tùy chỉnh Xboss |
| Mô tả dự án | Project Description | Mô tả chi tiết về dự án. | Tùy chỉnh Xboss |
| Ngày bắt đầu | Start Date | Ngày bắt đầu thực hiện hợp đồng. | Tùy chỉnh Xboss |
| Ngày kết thúc | End Date | Ngày kết thúc thực hiện hợp đồng. | Tùy chỉnh Xboss |
| Số tham chiếu hợp đồng | Contract Reference Number | Số tham chiếu của hợp đồng. | Tùy chỉnh Xboss |
| Là hợp đồng nhà thầu | Is Subcontractor Contract | Xác định đây có phải là hợp đồng thầu phụ không. | Tùy chỉnh Xboss |
| Tỷ lệ tạm ứng | Advance Payment Percentage | Tỷ lệ phần trăm tiền tạm ứng. | Tùy chỉnh Xboss |
| Liên kết tạm ứng | Advance Payment Link | Liên kết với phiếu thanh toán tạm ứng. | Tùy chỉnh Xboss |
| Điều khoản thu hồi tạm ứng | Advance Payment Deduction Terms | Chọn điều khoản thu hồi tiền tạm ứng. | Tùy chỉnh Xboss |
| Số tiền phạt | Penalty Amount | Số tiền phạt phát sinh. | Tùy chỉnh Xboss |
| Dự án | Subcontractor Contract Project | Chọn dự án liên quan đến hợp đồng. | Tùy chỉnh Xboss |
| Tỷ lệ thu hồi tạm ứng | Advance Payment deduction Percentage | Tỷ lệ phần trăm thu hồi tạm ứng. | Tùy chỉnh Xboss |
| Đơn mua hàng gốc | Original Purchase Order | Liên kết với đơn mua hàng gốc. | Tùy chỉnh Xboss |
| Các khoản giữ lại | Retentions | Lưu trữ các khoản giữ lại. | Tùy chỉnh Xboss |
| Phiếu giá IPC | IPC | Liên kết với các Phiếu giá (IPC). | Tùy chỉnh Xboss |
| Advance Tracking | Advance Tracking | - | Tùy chỉnh Xboss |
| Chi phí | HR Expenses | Ghi nhận các khoản Chi phí. | Tùy chỉnh Xboss |
| SL Đề nghị | Request Count | Số lượng đề nghị đã gửi. | Tùy chỉnh Xboss |
| Sẵn sàng đề nghị thanh toán | Is Ready Payment Request | Xác định xem đã sẵn sàng để thanh toán. | Tùy chỉnh Xboss |
| Có liên kết với đề nghị thanh toán | Is Linked to Request Payment | Xác định xem đã liên kết với đề nghị thanh toán. | Tùy chỉnh Xboss |
| Contract Type | Contract Type | Chọn loại hợp đồng. | Tùy chỉnh Xboss |
| Contract Status | Contract Status | Theo dõi trạng thái hợp đồng. | Tùy chỉnh Xboss |
| Contract Date | Contract Date | Ngày ký kết hợp đồng. | Tùy chỉnh Xboss |
| Appendix Reference Number | Appendix Reference Number | - | Tùy chỉnh Xboss |
| Appendix Date | Appendix Date | Ngày lập phụ lục. | Tùy chỉnh Xboss |
| Appendix Start Date | Appendix Start Date | Ngày bắt đầu của phụ lục. | Tùy chỉnh Xboss |
| Appendix End Date | Appendix End Date | Ngày kết thúc của phụ lục. | Tùy chỉnh Xboss |
| Appendix Status | Appendix Status | Theo dõi trạng thái phụ lục. | Tùy chỉnh Xboss |
| Job Cost Line Count | Job Cost Line Count | Số lượng dòng chi phí công việc. | Tùy chỉnh Xboss |
| Display Company Name | Display Company Name | Hiển thị tên công ty. | Tùy chỉnh Xboss |
| Contract Details | Contract Details | Chi tiết các điều khoản hợp đồng. | Tùy chỉnh Xboss |
| Loại hình dịch vụ | Business Type | Chọn loại hình dịch vụ. | Tùy chỉnh Xboss |
| Gói thầu | Construction Package | Tên gói thầu xây dựng. | Tùy chỉnh Xboss |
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
| Đã khoá | Đơn mua hàng đã khoá |
| Đã hủy | Đơn mua hàng đã hủy |

Giá trị của Trạng thái thanh toán:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Không có gì để lập hoá đơn | Không có gì để lập hoá hoá đơn |
| Waiting Bills | Đanh chờ hóa đơn |
| Đã thanh toán hết | Đã thanh toán hết |

Giá trị của Trạng thái phiếu nhập kho:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Chưa nhận | Chưa nhận |
| Đã nhận một phần | - |
| Đã nhận hết | Đã nhận hết |

Giá trị của Điều khoản thu hồi tạm ứng:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Khấu trừ vào lần thanh toán đầu tiên | Khấu trừ vào lần thanh toán đầu tiên |
| Khấu trừ dần theo % trên mỗi lần thanh toán | - |
| Khấu trừ vào lần thanh toán cuối cùng | Khấu trừ vào lần thanh toán cuối cùng |
| Khấu trừ vào bất kỳ lần thanh toán nào | - |

Giá trị của Contract Status:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Draft | Hợp đồng dự thảo |
| In Progress | Hợp đồng đang thực hiện |
| Completed | Hợp đồng hoàn thành |
| Đã hủy | Đơn mua hàng đã hủy |

Giá trị của Appendix Status:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Active | Phụ lục hợp đồng đang hoạt động |
| Inactive | Phụ lục hợp đồng không hoạt động |

Giá trị của Loại hình dịch vụ:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Thương mại | Dịch vụ thương mại |
| Xây lắp | Dịch vụ xây lắp |
| Văn phòng | Dịch vụ văn phòng |

Giá trị của Procurement Type:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Goods/Materials | Mua hàng hóa/vật tư |
| Assets/Tools | Mua hàng tài sản/cụ cụ dụng cụ |
| Services | Mua hàng dịch vụ |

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
| Create Subcontractor Contract | ẩn khi Là hợp đồng nhà thầu là đúng hoặc Trạng thái khác Đơn mua hàng | - | Tùy chỉnh Xboss | có |
| action_view_subcontractor_contracts | ẩn khi Là hợp đồng nhà thầu là đúng | - | Tùy chỉnh Xboss | chưa lập |
| Create Vendor IPC | ẩn khi Là hợp đồng nhà thầu khác đúng | - | - | có |
| action_view_vendor_ipc | ẩn khi Là hợp đồng nhà thầu khác đúng | - | Tùy chỉnh Xboss | có |
| Request Advance Payments | ẩn khi Trạng thái không thuộc [Đơn mua hàng, Đã khoá] hoặc Trạng thái thanh toán là Đã thanh toán hết | - | Tùy chỉnh Xboss | chưa lập |
| action_view_workflow_request | ẩn khi SL Đề nghị là 0 | - | Tùy chỉnh Xboss | có |
| action_view_job_cost_lines | ẩn khi Là hợp đồng nhà thầu là đúng | - | Tùy chỉnh Xboss | chưa lập |
| Confirm | ẩn khi Contract Status khác Draft | - | Chuẩn bị ghi đè | có |
| Create Receipt | ẩn khi theo điều kiện trên màn hình | - | Tùy chỉnh Xboss | có |
| Close Contract | ẩn khi Contract Status khác In Progress | - | Chuẩn Odoo | chưa lập |
| Reopen | ẩn khi Contract Status khác Completed | Administrator | Chuẩn Odoo | chưa lập |
| Create Vendor IPC | ẩn khi Contract Status khác In Progress | - | - | có |
| Set To Draft | ẩn khi Contract Status khác Đã hủy | - | Chuẩn Odoo | chưa lập |
| action_view_subcontractor_picking | ẩn khi Số lượng lô hàng đang nhập là 0 | User | Tùy chỉnh Xboss | có |
| Task Deliverable | ẩn khi không Có dịch vụ | - | Tùy chỉnh Xboss | chưa lập |
| Task Deliverable | ẩn khi không Có dịch vụ | - | Tùy chỉnh Xboss | chưa lập |
| action_view_advance_payment_request | ẩn khi SL Đề nghị là 0 | - | Tùy chỉnh Xboss | chưa lập |
| action_view_amendments | ẩn khi Amendment Count là 0 | - | Tùy chỉnh Xboss | chưa lập |
| Create Amendment | ẩn khi Trạng thái không thuộc (Đơn mua hàng, Đã khoá) | - | Tùy chỉnh Xboss | có |
| Inbound Bill (OCR) | ẩn khi Trạng thái không thuộc (Đơn mua hàng, Đã khoá) | - | Tùy chỉnh Xboss | có |
| action_view_ocr_requests | luôn hiện | - | Tùy chỉnh Xboss | chưa lập |
| action_view_inbound_bills | luôn hiện | - | Tùy chỉnh Xboss | chưa lập |

- Kích hoạt: nút Approve Order trên Đơn mua hàng
- Ai được chạy: Administrator. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái khác To Approve. Thiếu thì hệ thống báo "In the request for quotation %s, landed cost product '%s' has no scheduled order date. So, it is not possible to create a purchase order for the landed cost products. Please update this scheduled order date."
- Các bước xử lý:
  1. Kiểm tra quyền phê duyệt dựa trên cấu hình số bước xác nhận của công ty và hạn mức phê duyệt của người dùng.
  2. Kiểm tra và tạo đơn mua hàng cho các sản phẩm chi phí hạ tầng (landed cost) nếu chưa có ngày đặt hàng.
  3. Kiểm tra và thực hiện các bước xác nhận đơn hàng (như tạo phiếu nhập kho, cập nhật trạng thái).
  4. Kiểm tra và tạo đơn bán hàng liên công ty nếu thỏa mãn điều kiện cấu hình.
  5. Gửi thông báo hoạt động xác nhận cho yêu cầu vật tư.
  6. Nếu đơn hàng thuộc trạng thái Đã khoá hoặc Đơn mua hàng, hệ thống sẽ thực hiện các bước xác nhận chuẩn của Odoo.
  7. Cập nhật trạng thái thành Đơn mua hàng và ghi nhận ngày phê duyệt.
  8. Nếu đơn hàng thuộc công ty có cấu hình khóa đơn hàng, hệ thống cập nhật trạng thái thành Đã khoá.
  9. Thực hiện bổ sung nhà cung cấp vào sản phẩm.
  10. Kiểm tra và tạo đơn bán hàng liên công ty dựa trên cấu hình tự động xác nhận.
  11. Lập lịch hoạt động xác nhận cho yêu cầu vật tư.
- Dữ liệu tự lấy: Ngày phê duyệt lấy từ hệ thống
- Kết quả: trạng thái đổi thành Đơn mua hàng; sinh phiếu nhập kho ở trạng thái dự thảo; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: ghi chatter; gửi thông báo hoạt động; tạo phiếu nhập kho; tạo đơn bán hàng liên công ty
- Hoàn tác: không hoàn tác được
- Ví dụ (số liệu minh họa): Đơn hàng có tổng tiền 1.000.000 đ, cấu hình yêu cầu xác nhận 2 bước với hạn mức 500.000 đ. Người dùng có quyền phê duyệt đơn hàng trên 500.000 đ sẽ thực hiện thành công việc phê duyệt.

- Kích hoạt: nút Cancel trên Đơn mua hàng
- Ai được chạy: Nhóm quyền chưa xác định [?]. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái không thuộc (RFQ, To Approve, RFQ đã gửi, Đơn mua hàng). Thiếu thì hệ thống báo "Unable to cancel this purchase order. You must first cancel the related vendor bills."
- Các bước xử lý:
  1. Kiểm tra các hóa đơn nhà cung cấp liên quan: Nếu có hóa đơn nào không ở trạng thái Đã hủy hoặc Dự thảo, hệ thống báo "Unable to cancel this purchase order. You must first cancel the related vendor bills."
  2. Kiểm tra việc nhận hàng: Nếu có bất kỳ lệnh nhận hàng nào đã hoàn thành, hệ thống báo "Unable to cancel purchase order [Tên đơn hàng] as some receptions have already been done."
  3. Xử lý các dòng đơn hàng:
     - Nếu đơn hàng ở trạng thái RFQ, To Approve, Đơn mua hàng:
       - Thực hiện hủy các lệnh di chuyển liên quan.
       - Nếu có lệnh di chuyển đích (move_dest_ids) không phải trạng thái Đã hoàn thành hoặc Đã loại bỏ, hệ thống sẽ thực hiện hủy hoặc chuyển phương thức cung ứng sang MTS tùy thuộc vào cấu hình `propagate_cancel`.
     - Cập nhật trạng thái đơn hàng thành Đã hủy và đặt Xác nhận nhắc nhở về False.
  4. Xử lý các lệnh nhận hàng: Thực hiện hủy các lệnh nhận hàng có trạng thái khác Đã hủy.
  5. Cập nhật dữ liệu liên kết: Xóa bỏ các liên kết đến các lệnh di chuyển (move_dest_ids).
  6. Gửi thông báo liên công ty: Nếu đơn hàng có liên kết đơn bán hàng liên công ty, hệ thống gửi thông báo cho đơn bán hàng đó với nội dung: "The Inter-company Purchase Order '[Tên đơn hàng]' of the company [Tên công ty] was cancelled. Please contact that company to solve the issue."
  7. Xử lý chi phí hạ tầng (Landed Costs): Tìm các dòng chi phí hạ tầng liên quan đến đơn hàng này và xóa bỏ. Nếu đơn hàng không còn dòng sản phẩm nào, hệ thống sẽ thực hiện hủy và xóa bỏ các đơn hàng chi phí hạ tầng đó.
  8. Lập lịch hoạt động: Hệ thống kiểm tra các đơn bán hàng liên quan qua dòng chi phí công việc (job cost line). Nếu có sự sai lệch về thông tin vật tư (dựa trên dữ liệu từ Ngày dự kiến và các dòng sản phẩm), hệ thống sẽ lập lịch hoạt động cảnh báo hoặc thông báo cho đơn bán hàng tương ứng.
  9. Thực thi các logic hủy mặc định của hệ thống: Cập nhật trạng thái đơn hàng thành Đã hủy, xóa bỏ các liên kết và thực hiện các xử lý bổ sung của hệ thống.
- Dữ liệu tự lấy: Trạng thái lấy từ trạng thái hiện tại của đơn hàng.
- Kết quả: Trạng thái đổi thành Đã hủy; sinh trạng thái Đã hủy; bút toán Nợ/Có theo trường cấu hình.
- Tác động phụ: Ghi chatter; gửi thông báo liên công ty; lập lịch hoạt động cho đơn bán hàng.
- Hoàn tác: không hoàn tác được

#### Confirm Order
- Kích hoạt: nút Confirm Order trên Đơn mua hàng
- Ai được chạy: Không xác định [?]. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái khác RFQ đã gửi. Thiếu thì hệ thống báo "Chưa đủ dữ liệu trong tài liệu"
- Các bước xử lý:
  1. Kiểm tra nếu có yêu cầu xác nhận từ ngữ cảnh (context) và người dùng thuộc nhóm quyền xác nhận ngày quá khứ, hệ thống sẽ hiển thị cửa sổ xác nhận.
  2. Nếu là loại mua sắm tài sản (assets_tools), hệ thống thực hiện kiểm tra các dòng tài sản.
  3. Hệ thống kiểm tra các yêu cầu mua hàng thay thế. Nếu có yêu cầu thay thế ở trạng thái RFQ, RFQ đã gửi hoặc To Approve, hệ thống sẽ hiển thị cửa sổ cảnh báo.
  4. Hệ thống thực hiện xác nhận đơn hàng:
    - Kiểm tra phân phối phân tích trên các dòng đơn hàng.
    - Cập nhật nhà cung cấp vào danh sách sản phẩm nếu chưa có và số lượng nhà cung cấp hiện tại chưa quá 10.
    - Kiểm tra quy trình phê duyệt:
      - Nếu đơn hàng đủ điều kiện phê duyệt (dựa trên cấu hình công ty hoặc quyền quản lý mua hàng), hệ thống thực hiện phê duyệt.
      - Nếu không đủ điều kiện, hệ thống chuyển trạng thái đơn hàng sang To Approve.
    - Nếu đơn hàng có liên kết với yêu cầu mua hàng và thuộc loại loại trừ (exclusive), hệ thống sẽ hủy các đơn hàng khác trong cùng yêu cầu đó và cập nhật trạng thái yêu cầu mua hàng.
  5. Nếu đơn hàng có cấu hình bán hàng nội bộ (inter-company sale), hệ thống tự động tạo và xác nhận đơn bán hàng nội bộ tương ứng.
- Dữ liệu tự lấy: Trạng thái lấy từ hệ thống; các dòng đơn hàng lấy từ danh sách dòng đơn hàng.
- Kết quả: Trạng thái đổi thành Đơn mua hàng hoặc To Approve; bút toán Nợ/Có theo trường cấu hình.
- Tác động phụ: Ghi chatter; gửi thông báo cho đối tác nếu đối tác chưa được đăng ký nhận thông báo; lập lịch hoạt động xác nhận cho yêu cầu vật tư; tạo đơn bán hàng nội bộ.
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Tạo hóa đơn trên Đơn mua hàng
- Ai được chạy: Không có thông tin [?]
- Điều kiện trước: Trạng thái không thuộc (Đơn mua hàng, Đã khoá) hoặc Trạng thái thanh toán thuộc (Không có gì để lập hoá đơn, Đã thanh toán hết). Thiếu thì hệ thống báo "There is no invoiceable line. If a product has a control policy based on received quantity, please make sure that a quantity has been received." hoặc "Storable and consumable products are billed from their receipts: use "Create Bill from Receipts"."
- Các bước xử lý:
  1. Kiểm tra điều kiện tạo hóa đơn:
     - Nếu có yêu cầu tạo phiếu nhập kho và đơn hàng đã có số lượng phiếu nhập, hệ thống báo "Receipts was created from this purchase order, You can't create Invoice".
     - Nếu có yêu cầu tạo hóa đơn và đơn hàng đã có số lượng hóa đơn, hệ thống báo "Invoice was created from this purchase order, You can't create Receipt".
  2. Chuẩn bị dữ liệu hóa đơn:
     - Hệ thống lọc các dòng sản phẩm có số lượng cần lập hóa đơn lớn hơn 0.
     - Các dòng sản phẩm thuộc loại hàng hóa sẽ bị bỏ qua trong quá trình lập hóa đơn từ đơn hàng này.
     - Hệ thống lấy thông tin phân bổ chi phí và mã tham chiếu từ đơn hàng để đưa vào hóa đơn.
  3. Nhóm hóa đơn: Hệ thống nhóm các hóa đơn theo Công ty, Đối tác và Loại tiền tệ để tạo hàng loạt.
  4. Tạo hóa đơn: Hệ thống tạo các bản ghi hóa đơn dựa trên dữ liệu đã chuẩn bị.
- Dữ liệu tự lấy: Các trường hóa đơn lấy từ Đơn mua hàng
- Kết quả: Các bản ghi hóa đơn được tạo mới; hiển thị danh sách hóa đơn
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Cập nhật phân bổ theo chiều phân tích trên Đơn mua hàng
- Ai được chạy: analytic accounting. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái khác RFQ. Thiếu thì hệ thống báo "Chưa xác định [?]"
- Các bước xử lý:
  1. Hệ thống lấy giá trị từ trường Phân bổ theo chiều phân tích trên tiêu đề đơn hàng.
  2. Hệ thống gán giá trị này cho tất cả các dòng sản phẩm trong đơn hàng.
- Dữ liệu tự lấy: Phân bổ theo chiều phân tích lấy từ tiêu đề đơn hàng
- Kết quả: Phân bổ theo chiều phân tích của các dòng sản phẩm thay đổi; không sinh chứng từ mới; không có tác động đến bút toán
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Mức tin cậy: [Code]

Đơn mua hàng là chứng từ dùng để đặt hàng từ nhà cung cấp. Chứng từ này được sử dụng bởi bộ phận mua hàng để quản lý việc nhập hàng và theo dõi đơn hàng.

Tra cứu nhanh
Là gì: Đơn mua hàng
Ai thao tác: Nhân viên mua hàng
Quy trình: Tạo đơn mua hàng -> Xác nhận -> Tạo phiếu nhập kho
Trường và công thức chính: Không có
Nút chính: Create Receipt
Chặn chính: Chỉ cho phép tạo phiếu nhập kho khi đơn hàng ở trạng thái Đơn mua hàng hoặc Đã khoá
Sang phân hệ khác: Liên kết với Kho và Kế toán

Hỏi đáp nhanh
#### Đơn mua hàng: Tại sao không thể tạo phiếu nhập khi đơn hàng ở trạng thái RFQ?
Cách hỏi khác: vì sao không cho tạo phiếu nhập khi đang yêu cầu báo giá
Chưa đủ dữ liệu trong tài liệu.

#### Đơn mua hàng: Bấm nút Create Receipt thì hệ thống làm gì?
Cách hỏi khác: nút Create Receipt có tác dụng gì
Hệ thống kiểm tra trạng thái của đơn hàng. Nếu đơn hàng ở trạng thái Đơn mua hàng hoặc Đã khoá, hệ thống sẽ mở cửa sổ wizard để tạo phiếu nhập kho. Nếu không thuộc hai trạng thái này, hệ thống báo lỗi "You can only create a manual receipt for a purchase order in the purchase or done state.".
Xem mục Nút bấm và chức năng.

#### Đơn mua hàng: Đơn mua hàng được tạo ở trạng thái nào?
Cách hỏi khác: đơn hàng mới tạo có trạng thái gì
Đơn mua hàng mới tạo ở trạng thái RFQ.
Xem mục Quy trình.

#### Đơn mua hàng: Sau khi xác nhận đơn hàng, trạng thái thay đổi thế nào?
Cách hỏi khác: đơn hàng chuyển sang trạng thái nào khi gửi
Đơn hàng chuyển sang trạng thái RFQ đã gửi.
Xem mục Quy trình.

#### Đơn mua hàng: Đơn mua hàng được khóa ở trạng thái nào?
Cách hỏi khác: trạng thái Đã khoá là gì
Đơn mua hàng được khóa ở trạng thái Đã khoá.
Xem mục Quy trình.

#### Đơn mua hàng: Đơn mua hàng bị hủy ở trạng thái nào?
Cách hỏi khác: trạng thái Đã hủy là gì
Đơn mua hàng bị hủy ở trạng thái Đã hủy.
Xem mục Quy trình.

Cấu hình trước khi dùng
Không có.

Quy trình
1. Tạo đơn mua hàng mới.
2. Xác nhận đơn hàng để chuyển sang trạng thái RFQ đã gửi.
3. Khi cần nhập kho, bấm nút Create Receipt để tạo phiếu nhập.

Hướng dẫn thao tác
#### Tạo mới
1. Chọn loại sản phẩm và số lượng cần đặt.
2. Nhấn Lưu để tạo đơn mua hàng ở trạng thái RFQ.

#### Xác nhận
1. Kiểm tra thông tin đơn hàng.
2. Nhấn nút Xác nhận để chuyển trạng thái đơn hàng.

#### Tạo phiếu nhập kho
1. Đảm bảo đơn hàng đang ở trạng thái Đơn mua hàng hoặc Đã khoá.
2. Nhấn nút Create Receipt.
3. Hệ thống mở cửa sổ wizard để chọn loại phiếu nhập và ngày nhập.
4. Nhấn Xác nhận trên wizard để tạo phiếu nhập kho.

Kịch bản minh họa đầu cuối
Kịch bản 1: Đặt hàng sản phẩm A với số lượng 100.
- Bước 1: Tạo đơn mua hàng mới với sản phẩm A, số lượng 100.
- Bước 2: Hệ thống tự điền trạng thái RFQ.
- Bước 3: Nhấn Xác nhận, trạng thái chuyển sang RFQ đã gửi.
- Bước 4: Nhấn nút Create Receipt, hệ thống mở wizard để tạo phiếu nhập cho 100 sản phẩm A.

Các trường
| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Trạng thái | State | Hiển thị trạng thái hiện tại của đơn hàng | Chuẩn Odoo |
| RFQ | RFQ | Trạng thái yêu cầu báo giá | Chuẩn Odoo |
| RFQ đã gửi | RFQ sent | Trạng thái đã gửi yêu cầu báo giá | Chuẩn Odoo |
| To Approve | To Approve | Trạng thái chờ phê duyệt | Chuẩn Odoo |
| Đơn mua hàng | Purchase | Trạng thái đơn mua hàng | Chuẩn Odoo |
| Đã khoá | Done | Trạng thái đã hoàn tất/khóa | Chuẩn Odoo |
| Đã hủy | Cancelled | Trạng thái đã hủy | Chuẩn Odoo |

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Trạng thái | Hệ thống | RFQ | Luôn luôn | Không |

Giá trị tự động điền
- Lúc tạo mới: Trạng thái lấy giá trị RFQ.
- Khi lưu: Trạng thái chuyển thành RFQ đã gửi khi bấm nút Xác nhận.

Nút bấm và chức năng
#### Tạo phiếu nhập
- Kích hoạt: nút Create Receipt trên Đơn mua hàng
- Ai được chạy: Không có. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái phải là Đơn mua hàng hoặc Đã khoá. Thiếu thì hệ thống báo "You can only create a manual receipt for a purchase order in the purchase or done state."
- Các bước xử lý:
  1. Kiểm tra trạng thái đơn hàng.
  2. Mở cửa sổ wizard tạo phiếu nhập kho.
- Dữ liệu tự lấy: ID đơn mua hàng lấy từ chứng từ hiện tại; Loại phiếu nhập lấy bày từ cấu hình của đơn hàng; Ngày dự kiến lấy từ thời gian hiện tại.
- Kết quả: Mở cửa sổ wizard; sinh phiếu nhập kho ở trạng thái dự thảo; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Quy tắc chặn
| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Bấm nút Create Receipt khi đơn hàng ở trạng thái RFQ | You can only create a manual receipt for a purchase order in the purchase or done state. | Đảm bảo đơn hàng đã được xác nhận hoặc hoàn tất trước khi tạo phiếu nhập. |

Sửa và xóa theo trạng thái
| Nhóm trường | Trạng thái | Dòng chi tiết | Xóa chứng từ |
|---|---|---|---|
| Trạng thái | RFQ | Không thể sửa | Không |
| Trạng thái | RFQ đã gửi | Không thể sửa | Không |
| Trạng thái | Đơn mua hàng | Không thể sửa | Không |
| Trạng thái | Đã khoá | Không thể sửa | Không |
| Trạng thái | Đã hủy | Không thể sửa | Không |

Tự động chạy và thông báo
không có

Liên kết phân hệ khác
Phát sinh phiếu nhập kho sang phân hệ Kho và bút toán sang phân hệ Kế toán.

Đánh giá hiện trạng
| Mã | Phát hiện (lời nghiệp vụ) | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-Mua-01 | Nút Create Receipt chưa có phân quyền cụ thể | Người dùng không có quyền vẫn có thể bấm nút | Thấp | [Code] | `_tech/` | Giữ nguyên |

Mức tin cậy: [Code+View]

Đơn mua hàng cho phép người dùng xem các hóa đơn của nhà cung cấp liên quan đến đơn hàng. Khi bấm nút Xem hóa đơn, hệ thống sẽ kiểm tra và hiển thị danh sách hoặc chi tiết hóa đơn tùy theo số lượng kết quả tìm thấy.

Tra cứu nhanh
- Là gì: Xem hóa đơn liên quan đến đơn mua hàng
- Ai thao tác: Nhân viên mua hàng, Kế toán
- Quy trình: Xem hóa đơn từ Đơn mua hàng
- Trường và công thức chính: Không có
- Nút chính: Xem hóa đơn
- Chặn chính: Đơn hàng tự động tạo từ giao dịch liên công ty
- Sang phân hệ khác: Không có

Hỏi đáp nhanh
#### Đơn mua hàng: Nút Xem hóa đơn làm gì?
Cách hỏi khác: bấm nút xem hóa đơn thì sao; xem hóa đơn ở đâu
Hệ thống sẽ hiển thị các hóa đơn của nhà cung cấp liên quan đến đơn mua hàng. Nếu chỉ có một hóa đơn, hệ thống sẽ mở trực tiếp biểu mẫu hóa đơn đó.
Xem mục Nút bấm và chức năng.

#### Đơn mua hàng: Vì sao không xem được hóa đơn khi đơn hàng được tự động tạo từ giao dịch liên công ty?
Cách hỏi khác: tại sao không xem được hóa đơn khi đơn hàng tự động
Vì các đơn hàng này được tự động tạo từ giao dịch liên công ty, hóa đơn sẽ được tự động tạo khi hóa đơn của nhà cung cấp được xác nhận.
Xem mục Quy tắc chặn.

#### Đơn mua hàng: Nút Xem hóa đơn hiển thị khi nào?
Cách hỏi khác: khi nào hiện nút xem hóa đơn
Nút hiển thị khi Số lượng hóa đơn là 0 hoặc Trạng thái thuộc (RFQ, RFQ đã gửi, To Approve).
Xem mục Nút bấm và chức năng.

Cấu hình trước khi dùng
- Không có

Quy trình
1. Mở Đơn mua hàng.
2. Nhấn nút Xem hóa đơn.
3. Hệ thống hiển thị hóa đơn liên quan.

Hướng dẫn thao tác
#### Xem hóa đơn
1. Mở một Đơn mua hàng đang ở trạng thái RFQ, RFQ đã gửi hoặc To Approve.
2. Nhấn nút Xem hóa đơn.
3. Hệ thống kiểm tra các hóa đơn liên quan:
   - Nếu có nhiều hơn một hóa đơn: Hệ thống hiển thị danh sách các hóa đơn.
   - Nếu chỉ có một hóa đơn: Hệ thống mở trực tiếp biểu mẫu hóa đơn đó.
   - Nếu không có hóa đơn nào: Hệ thống đóng cửa sổ hiện tại.

Kịch bản minh họa đầu cuối
Đơn mua hàng có trạng thái RFQ, có 1 hóa đơn liên quan.
Nhấn nút Xem hóa đơn -> Hệ thống mở trực tiếp biểu mẫu hóa đơn đó.

Các trường
| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Số lượng hóa đơn | Invoice count | Hiển thị số lượng hóa đơn liên quan | Chuẩn Odoo |
| Trạng thái | Status | Trạng thái của đơn mua hàng | Chuẩn Odoo |

Giá trị tự động điền
- Lúc tạo mới: Không có
- Khi chọn trường khác: Không có
- Khi lưu: Không có
- Khi bấm nút: Không có

Nút bấm và chức năng
#### Xem hóa đơn
- Kích hoạt: nút Xem hóa đơn trên Đơn mua hàng
- Ai được chạy: Không có. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Đơn hàng không được thuộc loại tự động tạo từ giao dịch liên công ty. Nếu vi phạm hệ thống báo "These purchase order(s): '[Tên đơn hàng]' were auto generated by inter company transactions, so you can't create bills for them. These bills will be auto generated when the supplier invoices were validated."
- Các bước xử lý:
  1. Kiểm tra nếu đơn hàng thuộc loại tự động tạo từ giao dịch liên công ty và (số lượng hóa đơn bằng 0 hoặc có cấu hình tạo hóa đơn) thì báo lỗi.
  2. Lấy danh sách hóa đơn liên quan từ trường hóa đơn liên quan.
  3. Nếu danh sách có nhiều hơn 1 hóa đơn, chuẩn bị hành động hiển thị danh sách.
  4. Nếu danh sách có 1 hóa đơn, chuẩn bị hành động hiển thị biểu mẫu hóa đơn.
  5. Nếu không có hóa đơn nào, chuẩn bị hành động đóng cửa sổ.
- Dữ liệu tự lấy: hóa đơn liên quan lấy từ trường hóa đơn liên quan
- Kết quả: hiển thị hành động xem hóa đơn; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Quy tắc chặn
| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Xem hóa đơn khi đơn hàng tự động tạo từ giao dịch liên công ty | These purchase order(s): '[Tên đơn hàng]' were auto generated by inter company transactions, so you can't create bills for them. These bills will be auto generated when the supplier invoices were validated. | Kiểm tra lại đơn hàng và hóa đơn liên quan |

Sửa và xóa theo trạng thái
| Nhóm trường | Trạng thái | Dòng chi tiết | Xóa chứng từ |
|---|---|---|---|
| Không có | Không có | Không có | Không có |

Tự động chạy và thông báo
không có

Liên kết phân hệ khác
không có

Báo cáo liên quan
không có

Phân quyền
không có

Các thành phần liên quan
không có

Đánh giá hiện trạng
| Mã | Phát hiện (lời nghiệp vụ) | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-MU-01 | Nút Xem hóa đơn bị chặn nếu đơn hàng là tự động tạo từ giao dịch liên công ty | Trung bình | Trung bình | [Code] | `_tech/` | Giữ nguyên |

Mức tin cậy: [Code]

Đơn mua hàng là chứng từ dùng để đặt hàng từ nhà cung cấp. Người dùng sử dụng Đơn mua hàng để quản lý việc đặt hàng, theo dõi trạng thái giao hàng và tạo hóa đơn mua hàng từ các phiếu nhập kho.

Tra cứu nhanh
Là gì: Đơn mua hàng
Ai thao tác: Nhân viên mua hàng, Quản lý mua hàng
Quy trình: Tạo đơn -> Xác nhận -> Nhận hàng -> Tạo hóa đơn
Trường và công thức chính: Không có
Nút chính: Create Bill from Receipts
Chặn chính: Chỉ cho phép tạo hóa đơn từ đơn hàng đã xác nhận hoặc đã khóa
Sang phân hệ khác: Kho, Kế toán

Hỏi đáp nhanh
#### Đơn mua hàng: Tại sao không tạo được hóa đơn khi đơn hàng ở trạng thái RFQ?
Cách hỏi khác: vì sao báo lỗi khi bấm nút tạo hóa đơn
Chỉ được tạo hóa đơn khi Đơn mua hàng ở trạng thái Đơn mua hàng hoặc Đã khoá.
Xem mục Quy tắc chặn.

#### Đơn mua hàng: Nút Create Bill from Receipts hiện khi nào?
Cách hỏi khác: nút này xuất hiện ở trạng thái nào
Nút hiển thị khi Đơn mua hàng ở trạng thái không thuộc (Đơn mua hàng, Đã khoá).
Xem mục Hướng dẫn thao tác.

#### Đơn mua hàng: Bấm nút Create Bill from Receipts thì hệ thống làm gì?
Cách hỏi khác: nút này có tác dụng gì
Hệ thống kiểm tra trạng thái đơn hàng, nếu hợp lệ sẽ mở cửa sổ wizard để tạo hóa đơn mua hàng.
Xem mục Phiếu chức năng.

#### Đơn mua hàng: Tại sao không tạo được hóa đơn khi đơn hàng chưa xác nhận?
Cách hỏi khác: vì sao báo lỗi Bills can only be created from confirmed purchase orders.
Hệ thống yêu cầu Đơn mua hàng phải ở trạng thái Đơn mua hàng hoặc Đã khoá mới cho phép tạo hóa đơn.
Xem mục Quy tắc chặn.

Cấu hình trước khi dùng
Không có.

Quy trình
1. Tạo Đơn mua hàng.
2. Xác nhận Đơn mua hàng.
3. Nhận hàng vào kho.
4. Bấm nút Create Bill from Receipts để tạo hóa đơn.

Hướng dẫn thao tác
#### Tạo mới
1. Chọn nhà cung cấp và sản phẩm.
2. Nhập số lượng và đơn giá.
3. Bấm Xác nhận để chuyển sang trạng thái Đơn mua hàng.

#### Tạo hóa đơn từ phiếu nhập
1. Đảm bảo Đơn mua hàng đã được xác nhận hoặc đã khóa.
2. Bấm nút Create Bill from Receipts.
3. Thực hiện các bước trong cửa sổ wizard để tạo hóa đơn.

Kịch bản minh họa đầu cuối
Đơn mua hàng sản phẩm A với số lượng 10, trạng thái Đơn mua hàng -> Bấm nút Create Bill from Receipts -> Hệ thống mở wizard tạo hóa đơn.

Các trường
| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Trạng thái | State | Theo dõi trạng thái đơn hàng | Chuẩn Odoo |
| Đơn mua hàng | Purchase | Trạng thái đã xác nhận | Chuẩn Odoo |
| Đã khoá | Done | Trạng thái đã hoàn tất | Chuẩn Odoo |
| Đã hủy | Cancel | Trạng thái đã hủy | Chuẩn Odoo |
| RFQ | RFQ | Trạng thái yêu cầu báo giá | Chuẩn Odoo |
| RFQ đã gửi | RFQ Sent | Trạng thái đã gửi yêu cầu báo giá | Chuẩn Odoo |
| To Approve | To Approve | Trạng thái chờ phê duyệt | Chuẩn Odoo |

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Trạng thái | Hệ thống | Chưa xác định [?] | Luôn luôn | Không |

Giá trị tự động điền
Lúc tạo mới: Chưa xác định [?]

Nút bấm và chức năng
#### Create Bill from Receipts
- Kích hoạt: nút Create Bill from Receipts trên Đơn mua hàng
- Ai được chạy: Không có.
- Điều kiện trước: Đơn mua hàng phải ở trạng thái Đơn mua hàng hoặc Đã khoá. Thiếu thì hệ thống báo "Bills can only be created from confirmed purchase orders."
- Các bước xử lý:
  1. Kiểm tra trạng thái đơn hàng.
  2. Kiểm tra điều kiện của các phiếu nhập kho liên quan.
  3. Mở cửa sổ wizard tạo hóa đơn với các giá trị mặc định:
     - Phía hóa đơn: Mua hàng
     - Công ty: Công ty hiện tại
     - Đối tác: Đối tác thương mại của nhà cung cấp
     - Danh sách đơn mua hàng: Danh sách đơn hàng hiện tại
- Dữ liệu tự lấy: Phía hóa đơn lấy từ cấu hình, Công ty lấy từ hệ thống, Đối tác lấy từ nhà cung cấp, Danh sách đơn mua hàng lấy từ bản ghi hiện tại.
- Kết quả: Mở cửa sổ wizard; các trường mặc định được gán giá trị.
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Quy tắc chặn
| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Bấm nút Create Bill from Receipts khi đơn hàng chưa xác nhận | Bills can only be created from confirmed purchase orders. | Xác nhận đơn hàng trước khi thực hiện |

Sửa và xóa theo trạng thái
| Nhóm trường | Trạng thái | Dòng chi tiết | Xóa chứng từ |
|---|---|---|---|
| Trạng thái | Đã hủy | Không thể sửa | Được |
| Trạng thái | Đã khoá | Không thể sửa | Không |

Tự động chạy và thông báo
không có

Liên kết phân hệ khác
Phát sinh hóa đơn mua hàng sang phân hệ Kế toán.

Đánh giá hiện trạng
| Mã | Phát hiện (lời nghiệp vụ) | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-PUR-01 | Nút Create Bill from Receipts không hiển thị khi đơn hàng ở trạng thái Đã khoá | Người dùng không thể tạo hóa đơn cho đơn hàng đã hoàn tất | Thấp | [Code] | `_tech/` | Giữ nguyên |

#### Inbound Bill (OCR)
- Kích hoạt: nút Inbound Bill (OCR) trên Đơn mua hàng
- Ai được chạy: không có. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái phải là Đơn mua hàng hoặc Đã khoá. Thiếu thì hệ thống báo "Purchase order must be confirmed before uploading vendor bills."
- Các bước xử lý:
  1. Hệ thống kiểm tra trạng thái của Đơn mua hàng.
  2. Hệ thống kiểm tra cấu hình AI.
  3. Hệ thống mở cửa sổ wizard để tải lên hóa đơn của nhà cung cấp.
- Dữ liệu tự lấy: ID Đơn mua hàng lấy từ bản ghi hiện tại
- Kết quả: mở cửa sổ wizard; không có
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Create Subcontractor Contract
- Kích hoạt: nút Create Subcontractor Contract trên Đơn mua hàng
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái là RFQ hoặc RFQ đã gửi hoặc To Approve hoặc Đơn mua hàng hoặc Đã khoá hoặc Đã hủy.
- Các bước xử lý:
  1. Xác định các thông tin cơ bản cho hợp đồng nhà thầu bao gồm: Đối tác, đánh dấu là hợp đồng thầu phụ, nguồn gốc từ đơn mua hàng hiện tại, đơn mua hàng gốc, nhà thầu và dự án hợp đồng.
  2. Sao chép các dòng sản phẩm từ đơn mua hàng hiện tại sang đơn mua hàng mới của hợp đồng nhà thầu, bao gồm: Sản phẩm, tên, số lượng sản phẩm, đơn vị tính, đơn giá, mã chi phí công việc, dòng chi phí công việc và các loại thuế.
  3. Tạo mới đơn mua hàng cho hợp đồng nhà thầu.
  4. Mở đơn mua hàng mới vừa tạo ở giao diện biểu mẫu hợp đồng nhà thầu.
- Dữ liệu tự lấy: Đối tác lấy từ Đối tác; nguồn gốc lấy từ Tên; đơn mua hàng gốc lấy từ ID; nhà thầu lấy từ Nhà thầu; dự án hợp đồng lấy từ Dự án của Nhà thầu.
- Kết quả: sinh Đơn mua hàng mới ở trạng thái RFQ; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Mức tin cậy: [Code]

Đơn mua hàng là chứng từ dùng để đặt hàng từ nhà cung cấp. Khi cần thay đổi thông tin của một đơn hàng đã xác nhận, người dùng sử dụng chức năng sửa đổi để tạo ra phiên bản mới.

Tra cứu nhanh
- Là gì: Tạo bản sửa đổi cho đơn mua hàng
- Ai thao tác: Nhân viên mua hàng
- Quy trình: Đơn mua hàng ‣ Sửa đổi
- Trường và công thức chính: Số phiên bản, Ngày sửa đổi
- Nút chính: Create Amendment
- Chặn chính: Chỉ cho phép sửa đổi đơn hàng ở trạng thái Đơn mua hàng hoặc Đã khoá
- Sang phân hệ khác: Không có

Cấu hình trước khi dùng
- Danh mục cần khai báo trước: Đơn mua hàng

Quy trình
1. Tạo Đơn mua hàng.
2. Xác nhận đơn hàng để chuyển sang trạng thái Đơn mua hàng.
3. Bấm nút Create Amendment để tạo bản sửa đổi.

Hướng dẫn thao tác
#### Tạo bản sửa đổi
- Kích hoạt: nút Create Amendment trên Đơn mua hàng
- Ai được chạy: Không có.
- Điều kiện trước: Trạng thái phải là Đơn mua hàng hoặc Đã khoá. Thiếu thì hệ thống báo "You can only create an amendment for a confirmed Purchase Order."
- Các bước xử lý:
  1. Hệ thống kiểm tra trạng thái đơn hàng.
  2. Hệ thống tìm số phiên bản lớn nhất hiện tại của các bản sửa đổi liên quan.
  3. Hệ thống tạo mới một bản sửa đổi với số phiên bản kế tiếp và ngày sửa đổi là ngày hiện tại.
  4. Hệ thống mở giao diện đơn sửa đổi mới.
- Dữ liệu tự lấy: Số phiên bản lấy từ số phiên bản lớn nhất của các bản sửa đổi hiện có; Ngày sửa đổi lấy từ ngày hiện tại.
- Kết quả: Sinh chứng từ sửa đổi mới; bút toán Nợ/Có theo trường cấu hình.
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Các trường
| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Số phiên bản | Version Number | Lưu số thứ tự của bản sửa đổi | Tùy chỉnh Xboss |
| Ngày sửa đổi | Date Amendment | Lưu ngày thực hiện sửa đổi | Tù duy chỉnh Xboss |

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Số phiên bản | Tự tính | Lấy từ số phiên bản lớn nhất + 1 | Khi tạo mới | Không |
| Ngày sửa đổi | Tự lấy | Lấy từ ngày hiện tại | Khi tạo mới | Không |

Nút bấm và chức năng
#### Tạo bản sửa đổi
- Kích hoạt: nút Create Amendment trên Đơn mua hàng
- Ai được chạy: Không có.
- Điều kiện trước: Trạng thái phải là Đơn mua hàng hoặc Đã khoá. Thiếu thì hệ thống báo "You can only create an amendment for a confirmed Purchase Order."
- Các bước xử lý:
  1. Hệ thống kiểm tra trạng thái đơn hàng.
  2. Hệ thống tìm số phiên bản lớn nhất hiện tại của các bản sửa đổi liên quan.
  3. Hệ thống tạo mới một bản sửa đổi với số phiên bản kế tiếp và ngày sửa đổi là ngày hiện tại.
  4. Hệ thống mở giao diện đơn sửa đổi mới.
- Dữ liệu tự lấy: Số phiên bản lấy từ số phiên bản lớn nhất của các bản sửa đổi hiện có; Ngày sửa đổi lấy từ ngày hiện tại.
- Kết quả: Sinh chứng từ sửa đổi mới; bút toán Nợ/Có theo trường cấu hình.
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Quy tắc chặn
| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Bấm Create Amendment khi đơn hàng chưa được xác nhận | You can only create an amendment for a confirmed Purchase Order. | Xác nhận đơn hàng trước khi thực hiện sửa đổi |

Đánh giá hiện trạng
| Mã | Phát hiện (lời nghiệp vụ) | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-MU-01 | Nút Create Amendment không có nhóm quyền cụ thể | Có thể bất kỳ ai cũng bấm được nút này | Trung bình | [Code] | `_tech/` | Cần hỏi khách |

Mức tin cậy: [Code]

Đơn mua hàng là chứng từ dùng để yêu cầu báo giá hoặc đặt hàng từ nhà cung cấp. Chứng từ này được sử dụng bởi bộ phận mua hàng để quản lý quy trình phê duyệt và theo dõi các yêu cầu mua hàng.

Tra cứu nhanh
Là gì: Đơn mua hàng
Ai thao tác: Nhân viên mua hàng, Quản lý
Quy trình: Tạo mới -> Gửi -> Phê duyệt -> Đơn mua hàng
Trường và công thức chính: SL Đề nghị
Nút chính: Xem yêu cầu quy trình
Chặn chính: Không có
Sang phân hệ khác: Không có

Hỏi đáp nhanh
#### Đơn mua hàng: Bấm nút Xem yêu cầu quy trình thì hệ thống làm gì?
Cách hỏi khác: nút này dùng để làm gì; bấm vào đây thì hiện gì
Hệ thống mở cửa sổ xem yêu cầu quy trình cho các bản ghi liên quan đến các khoản chi phí có trong đơn hàng.
Xem mục Nút bấm và chức năng.

Cấu hình trước khi dùng
Không có.

Quy trình
1. Tạo mới Đơn mua hàng.
2. Chọn trạng thái RFQ đã gửi.
3. Bấm nút Xem yêu cầu quy trình để xem quy trình.

Hướng dẫn thao tác
#### Xem yêu cầu quy trình
1. Chọn Đơn mua hàng có SL Đề nghị là 0.
2. Bấm nút Xem yêu cầu quy trình.
3. Hệ thống hiển thị danh sách các bản ghi liên quan đến quy trình của các khoản chi phí.

Kịch bản minh họa đầu cuối
Đơn mua hàng có SL Đề nghị là 0 -> Bấm nút Xem yêu cầu quy trình -> Hệ thống hiển thị danh sách các bản ghi liên quan đến quy trình của các khoản chi phí.

Các trường
| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| SL Đề nghị | Quantity Requested | Số lượng đề nghị | Chuẩn Odoo |

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| SL Đề nghị | Người dùng nhập | - | - | - |

Giá trị tự động điền
Không có.

Nút bấm và chức năng
#### Xem yêu cầu quy trình
- Kích hoạt: nút Xem yêu cầu quy trình trên Đơn mua hàng
- Ai được chạy: Không xác định [?]. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: SL Đề nghị là 0. Thiếu thì hệ thống báo "Chưa xác định [?]"
- Các bước xử lý:
  1. Hệ thống lấy danh sách các bản ghi chi phí liên quan đến Đơn mua hàng.
  2. Hệ thống lọc các bản ghi dựa trên ID của trang giấy (sheet_id).
  3. Hệ thống mở cửa sổ hành động với bộ lọc và ngữ cảnh quy trình của các bản ghi chi phí.
- Dữ liệu tự lấy: Không có
- Kết quả: Mở cửa sổ hành động; không sinh chứng từ; bút toán Nợ/Có theo ghi theo trường cấu hình, không tự điền số tài khoản
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Đánh giá hiện trạng
| Mã | Phát hiện (lời nghiệp vụ) | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-Mua-01 | Nút Xem yêu cầu quy trình hiển thị khi SL Đề nghị là 0 | Không rõ mục đích nghiệp vụ của việc lọc SL Đề nghị bằng 0 | Thấp | [Code] | _tech_/Xem yêu cầu quy trình | Giữ nguyên |

Mức tin cậy: [Code]

Đơn mua hàng là chứng từ dùng để đặt hàng từ nhà cung cấp. Người quản lý mua hàng sử dụng chứng từ này để yêu cầu hàng hóa hoặc dịch vụ.

Là hợp đồng nhà thầu khác đúng; Ai thao tác; Quy trình; Trường và công thức chính; Nút chính; Chặn chính; Sang phân hệ khác.

#### Xem thông tin thanh toán trung gian
- Kích hoạt: nút Xem thông tin thanh toán trung gian trên Đơn mua hàng
- Ai được chạy: Không xác định [?]
- Điều kiện trước: Trạng thái là RFQ, RFQ đã gửi, To Approve, Đơn mua hàng, Đã khoá hoặc Đã hủy.
- Các bước xử lý:
  1. Hệ thống mở cửa sổ hiển thị danh sách chứng từ thanh toán trung gian liên quan đến Đơn mua hàng này.
- Dữ liệu tự lấy: purchase_order_id lấy từ ID của Đơn mua hàng hiện tại
- Kết quả: Không có
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Xem danh sách lô hàng gia công trên Đơn mua hàng
- Ai được chạy: User. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Số lượng lô hàng đang nhập là 0. Thiếu thì hệ thống báo "Số lượng lô hàng đang nhập là 0"
- Các bước xử lý:
  1. Hệ thống xác định các lô hàng hiện có liên quan đến các đơn mua hàng được chọn.
  2. Hệ thống lấy hành động hiển thị danh sách lô hàng từ hệ thống.
  3. Hệ thống thiết lập bộ lọc để hiển thị đúng các lô hàng đã tìm thấy.
  4. Hệ thống mở giao diện danh sách lô hàng với các thông tin mặc định:
     - Đối tác mặc định lấy từ trường Đối tác của đơn mua hàng.
     - Nguồn gốc mặc định lấy từ trường Tên của đơn mua hàng.
     - Loại lô hàng mặc định lấy từ trường Loại lô hàng của đơn mua hàng.
     - Hiển thị thêm thành phần đơn vị gia công.
- Dữ liệu tự lấy: Đối tác, Tên, Loại lô hàng lấy từ đơn mua hàng
- Kết quả: mở giao diện danh sách lô hàng; không sinh chứng từ; bút toán Nợ/Có theo ghi theo trường cấu hình, không tự điền số tài khoản
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Các nút dưới đây chưa lập phiếu (vượt giới hạn số phiếu của lần chạy): Budget, Catalog, Close Contract, Compare Product Lines, Confirm Receipt Date, Create Alternative, Lock, Print RFQ, Re-Send by Email, Receive Products, Reopen, Request Advance Payments, Send PO by Email, Send by Email, Set To Draft, Set to Draft, Task Deliverable, Unlock, action_open_reconcile_view, action_rfq_send, action_view_advance_payment, action_view_advance_payment_request, action_view_amendments, action_view_custom_declarations, action_view_inbound_bills, action_view_job_cost_lines, action_view_landed_cost_po, action_view_landed_costs, action_view_ocr_requests, action_view_picking, action_view_sale_orders, action_view_subcontractor_contracts.

## Công thức tính

Số tiền tạm ứng = Tổng số tiền của các hóa đơn con trong danh sách hóa đơn được đối chiếu.
Số tiền tạm ứng được tính bằng tổng các giá trị tại trường Số tiền của các bản ghi trong danh sách hóa đơn con từ các hóa đơn liên kết.
Không có quy định về làm tròn.
Chưa xác định [?].
Chưa xác định [?].

SL thanh toán = Số lượng bản ghi trong danh sách các đơn hàng thanh toán liên kết.
Số lượng này được tính bằng cách đếm số lượng bản ghi trong danh sách các đơn hàng thanh toán liên kết.
Không có quy định về làm tròn.
Chưa xác định [?].
Chưa xác định [?].

Amendment Count = Số lượng bản ghi trong danh sách các yêu cầu sửa đổi có trạng thái là đã xác nhận.
Số lượng này được tính bằng cách đếm số lượng bản ghi trong danh sách các yêu cầu sửa đổi có trạng thái là đã xác nhận.
Không có quy định về làm tròn.
Chưa xác định [?].
Chưa xác định [?].

Thuế = Tổng số tiền thuế của các dòng sản phẩm trong đơn hàng.
Số tiền thuế được tính bằng tổng giá trị của các dòng sản phẩm trong đơn hàng.
Không có quy định về làm tròn.
Chưa xác định [?].
Chưa xác định [?].

Tổng = Tổng số tiền chưa thuế cộng với tổng số tiền thuế.
Công thức: Tổng = Số tiền trước thuế + Thuế.
Không có quy định về làm tròn.
Chưa xác định [?].
Chưa xác định [?].

Số tiền trước thuế = Tổng số tiền của các dòng sản phẩm trong đơn hàng (không bao gồm thuế).
Số tiền trước thuế được tính bằng tổng giá trị của các dòng sản phẩm trong đơn hàng.
Không có quy định về làm tròn.
Chưa xác định [?].
Chưa xác định [?].

Dự án = ID dự án từ yêu cầu mua hàng liên kết.
Dự án được lấy từ trường Dự án trên yêu cầu mua hàng liên kết.
Không có quy định về làm tròn.
Chưa xác định [?].
Chưa xác định [?].

Contract Status = Trạng thái hợp đồng dựa trên trạng thái hiện tại của đơn hàng.
Trạng thái hợp đồng được xác định như sau:
- Nếu trạng thái là 'nháp', 'đã gửi' hoặc 'đang phê duyệt': Trạng thái hợp đồng là 'nháp'.
- Nếu trạng thái là 'mua': Trạng thái hợp đồng là 'đang thực hiện'.
- Nếu trạng thái là 'xong' hoặc 'hủy': Trạng thái hợp đồng là giá trị tương ứng với trạng thái hiện tại.
Không có quy định về làm tròn.
Chưa xác định [?].
Chưa xác định [?].

Chi tổng hóa đơn = Số lượng hóa đơn và biên lai.
Số lượng này được tính bằng cách đếm số lượng hóa đơn có trạng thái khác 'hủy' và là loại hóa đơn.
Không có quy định về làm tròn.
Chưa xác định [?].
Chưa xác định [?].

Chỉ tổng biên lai = Số lượng biên lai.
Số lượng này được tính bằng cách đếm số lượng hóa đơn có loại là 'nhận hàng' và trạng thái khác 'hủy'.
Không có quy định về làm tròn.
Chưa xác định [?].
Chưa xác định [?].

> **Lưu ý:** Các trường như Số tiền tạm ứng, SL thanh toán, Amendment Count, Thuế, Tổng, Số tiền trước thuế, Dự án, Contract Status, Chi tổng hóa đơn và Chỉ tổng biên lai là các trường tính toán tự động, người dùng không thể sửa đổi trực tiếp.

## Wizard

Không có wizard gắn với chứng từ này.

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
| Bấm nút Create Amendment | "You can only create an amendment for a confirmed Purchase Order." | [?] |
| Bấm nút Inbound Bill (OCR) | "Purchase order must be confirmed before uploading vendor bills." | [?] |
| Lưu thay đổi Công ty, Chi tiết đơn hàng | "Your quotation contains products from company %(product_company)s whereas your quotation belongs to company %(quote_company)s.   Please change the company of your quotation or remove the products from other companies (%(bad_products)s)." | [?] |
| Lưu | "In order to delete a purchase order, you must cancel it first." | [?] |
| Bấm nút Cancel | "Unable to cancel this purchase order. You must first cancel the related vendor bills." | [?] |
| Bấm nút Cancel | "Unable to cancel purchase order %s as some receptions have already been done." | [?] |

## Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
|---|---|---|
| Mã đơn hàng | Luôn khóa trên một số màn hình | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Hạn đặt hàng | Đã hủy, Đã khoá, Đơn mua hàng | Khóa khi Trạng thái thuộc [Đã hủy, Đã khoá, Đơn mua hàng] |
| Ngày xác nhận | Không sửa tay | Không sửa tay |
| Nhà cung cấp | Đã hủy, Đã khoá, Đơn mua hàng | Khóa khi Trạng thái thuộc [Đã hủy, Đã khoá, Đơn mua hàng] hoặc luôn khóa trên một số màn hình |
| Địa chỉ dropship | Đã hủy, Đã khoá, Đơn mua hàng | Khóa khi Trạng thái thuộc [Đã hủy, Đã khoá, Đơn mua hàng] |
| Tiền tệ | Đã hủy, Đã khoá, Đơn mua hàng | Khóa khi Trạng thái thuộc [Đã hủy, Đã khoá, Đơn mua hàng] hoặc luôn khóa trên một số màn hình |
| Trạng thái | Không sửa tay | Không sửa tay |
| Chi tiết đơn hàng | Đã khoá, Đã hủy | Khóa khi Trạng thái thuộc (Đã khoá, Đã hủy) hoặc theo điều kiện trên màn hình |
| Trạng thái thanh toán | Không sửa tay (tự tính hoặc tự lấy) | Không sửa tay (tự tính hoặc tự lấy) |
| Ngày hàng về dự kiến | RFQ, RFQ đã gửi, To Approve, Đơn mua hàng | Khóa khi Trạng thái không thuộc (RFQ, RFQ đã gửi, To Approve, Đơn mua hàng) |
| Số tiền trước thuế | Không sửa tay (tự tính hoặc tự lấy) | Không sửa tay (tự tính hoặc tự lấy) |
| Tổng thuế | Luôn khóa trên một số màn hình | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Tổng | Không sửa tay (tự tính hoặc tự lấy) | Không sửa tay (tự tính hoặc tự lấy) |
| Vị trí tài chính | Đã thanh toán hết, Đã khoá | Khóa khi Trạng thái thanh toán là Đã thanh toán hết hoặc Trạng thái là Đã khoá |
| Phương thức làm tròn khi tính thuế | Không sửa tay (tự tính hoặc tự lấy) | Không sửa tay (tự tính hoặc tự lấy) |
| Điều khoản thanh toán | Đã thanh toán hết, Đã khoá | Khóa khi Trạng thái thanh toán là Đã thanh toán hết hoặc Trạng thái là Đã khoá |
| Incoterm | Đã khoá | Khóa khi Trạng thái là Đã khoá |
| Sản phẩm | Đơn mua hàng, To Approve, Đã khoá, Đã hủy | Khóa khi Trạng thái thuộc (Đơn mua hàng, To Approve, Đã khoá, Đã hủy) |
| Công ty | Đã hủy, Đã khoá, Đơn mua hàng | Khóa khi Trạng thái thuộc [Đã hủy, Đã khoá, Đơn mua hàng] hoặc luôn khóa trên một số màn hình |
| Nhắc nhở đã xác nhận | Không sửa tay | Không sửa tay |
| Nhận hàng đã xác nhận | Không sửa tay | Không sửa tay |
| Đơn mua hàng dự trù | Theo điều kiện trên màn hình | Khóa khi theo điều kiện trên màn hình |
| Địa điểm Incoterm | Đã khoá | Khóa khi Trạng thái là Đã khoá |
| Giao hàng đến | Đã hủy, Đã khoá, Đơn mua hàng | Khóa khi Trạng thái thuộc [Đã hủy, Đã khoá, Đơn mua hàng] |
| Loại vị trí đích | Không sửa tay (tự tính hoặc tự lấy) | Không sửa tay (tự tính hoặc tự lấy) |
| Nhật ký hoá đơn | RFQ, RFQ đã gửi | Khóa khi Trạng thái không thuộc [RFQ, RFQ đã gửi] |
| Quotation Notes | Khác RFQ | Khóa khi Trạng thái khác RFQ |
| Phiếu giá IPC | Đã hủy, Đã khoá, Đơn mua hàng | Khóa khi Trạng thái thuộc [Đã hủy, Đã khoá, Đơn mua hàng] |
| Sections | Luôn khóa trên một số màn hình | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Sub Contractor Job | Luôn khóa trên một số màn hình | Khóa khi luôn khóa trên một số màn hình |
| Sh Account Payment Ids | Luôn khóa trên một số màn hình | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Residual amount | Không sửa tay (tự tính hoặc tự lấy) | Không sửa tay (tự tính hoặc tự lấy) |
| Đơn bán liên công ty | Không sửa tay | Không sửa tay |
| Mua phí về kho | Đã hủy, Đã khoá, Đơn mua hàng, RFQ đã gửi, To Approve | Khóa khi Trạng thái thuộc [Đã hủy, Đã khoá, Đơn mua hàng, RFQ đã gửi, To Approve] hoặc trạng thái RFQ đã gửi, To Approve, Đơn mua hàng, Đã khoá, Đã hủy |
| Đơn mua phí về kho | Không sửa tay | Không sửa tay |
| Điều chỉnh phí về kho | Không sửa tay | Không sửa tay |
| Nhập khẩu nước ngoài | Khác RFQ | Khóa khi Trạng thái khác RFQ |
| Phiếu thông quan nhập khẩu | Không sửa tay | Không sửa tay |
| Dự án | Is Readonly Contract Project | Khóa khi Is Readonly Contract Project |
| Phiếu giá IPC | Luôn khóa trên một số màn hình | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Loại hình dịch vụ | Requisitions, Khác RFQ | Khóa khi Requisitions hoặc Trạng thái khác RFQ |
| Procurement Type | Chứng từ gốc | Khóa khi Chứng từ gốc |
| Amendment | Luôn khóa trên một số màn hình | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Current Version | Luôn khóa trên một số màn hình | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |

Chi tiết thêm/xóa:
- Các trường có thuộc tính "Không sửa tay (tự tính hoặc tự lấy)" hoặc "Không sửa tay" không cho phép chỉnh sửa thủ công.
- Các trường khác được phép chỉnh sửa tùy thuộc vào trạng thái của chứng từ như mô tả trong bảng trên.

Xóa chứng từ:
- Chưa xác định [?]

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

không có

## Liên kết phân hệ khác

Khi thực hiện các thao tác trên Đơn mua hàng, hệ thống sẽ tự động tạo hoặc cập nhật các chứng từ liên quan như sau:

Liên kết với Đơn mua:
- Khi bấm nút tạo hợp đồng thầu phụ, hệ thống tạo mới một Đơn mua cho hợp đồng thầu phụ.
- Các thông tin từ Đơn mua hiện tại như Đối tác, Sản phẩm, Số lượng, Đơn vị tính, Đơn giá, Chi phí công việc và Thuế sẽ được sao chép sang Đơn mua mới.
- Hệ thống tự động thiết lập thuộc tính là hợp đồng thầu phụ và liên kết với Đơn mua gốc.

Liên kết với Chứng từ khác:
- Khi bấm nút tạo sửa đổi, hệ thống tạo mới một chứng từ sửa đổi.
- > **Lưu ý:** Thao tác này chỉ thực hiện được khi Đơn mua ở trạng thái Đã xác nhận hoặc Đã hoàn thành.
- Hệ thống tự động lấy số phiên bản mới nhất và cập nhật ngày sửa đổi là ngày hiện tại.

Liên kết với Bút toán hoặc hóa đơn:
- Khi thực hiện các hành động liên quan đến việc khấu trừ thanh toán, hệ thống sẽ tạo hoặc cập nhật bút toán hoặc hóa đơn.
- Bút toán Nợ/Có được ghi nhận dựa trên các trường cấu hình của hệ thống.

Liên kết với Chi tiết mua hàng:
- Hệ thống cập nhật thông tin chi tiết mua hàng khi có sự thay đổi về thông tin đơn hàng.

Liên kết với Nhóm đơn mua hàng cho thông báo mời thầu:
- Hệ thống tạo mới hoặc cập nhật nhóm đơn mua hàng khi có thao tác liên quan đến thông báo mời thầu.

Chưa xác định [?] các liên kết sang phân hệ Kho, Dự án hoặc Lương từ dữ kiện được cung cấp.

## Báo cáo liên quan

Đơn mua hàng

Báo cáo liên quan

Đơn mua hàng
- Mở tại: Nút In trên chứng từ Đơn mua hàng.
- Ai xem được: Người dùng có quyền truy cập chứng từ Đơn mua hàng.
- Tham số lọc: Chưa xác định [?].
- Nguồn dữ liệu: Dữ liệu của bản ghi Đơn mua hàng đang mở.
- Điều kiện chọn dòng: Chưa xác định [?].
- Định dạng: PDF.
- Khổ giấy: Chưa xác định [?].
- In nhiều bản ghi: Chưa xác định [?].
- Ngôn ngữ in: Chưa xác định [?].
- Có lưu bản in thành tệp đính kèm không: Chưa xác định [?].

Yêu cầu báo giá
- Mở tại: Nút In trên chứng từ Đơn mua hàng.
- Ai xem được: Người dùng có quyền truy cập chứng từ Đơn mua hàng.
- Tham số lọc: Chưa xác định [?].
- Nguồn dữ liệu: Dữ liệu của bản ghi Đơn mua hàng đang mở.
- Điều kiện chọn dòng: Chưa xác định [?].
- Định dạng: PDF.
- Khổ giấy: Chưa xác định [?].
- In nhiều bản ghi: Chưa xác định [?].
- Ngôn ngữ in: Chưa xác định [?].
- Có lưu bản in thành tệp đính kèm không: Chưa xác định [?].

Yêu cầu báo giá (.xlsx)
- Mở tại: Nút In trên chứng từ Đơn mua hàng.
- Ai xem được: Người dùng có quyền truy cập chứng từ Đơn mua hàng.
- Tham số lọc: Chưa xác định [?].
- Nguồn dữ liệu: Dữ liệu của bản ghi Đơn mua hàng đang mở.
- Điều kiện chọn dòng: Chưa xác định [?].
- Định dạng: Excel.
- Khổ giấy: Chưa xác định [?].
- In nhiều bản ghi: Chưa xác định [?].
- Ngôn ngữ in: Chưa xác định [?].
- Có lưu bản in thành tệp đính kèm không: Chưa xác định [?].

Yêu cầu báo giá (.pdf)
- Mở tại: Nút In trên chứng từ Đơn mua hàng.
- Ai xem được: Người dùng có quyền truy cập chứng từ Đơn mua hàng.
- Tham số lọc: Chưa xác định [?].
- Nguồn dữ liệu: Dữ liệu của bản ghi Đơn mua hàng đang mở.
- Điều kiện chọn dòng: Chưa xác định [?].
- Định dạng: PDF.
- Khổ giấy: Chưa xác định [?].
- In nhiều bản ghi: Chưa xác định [?].
- Ngôn ngữ in: Chưa xác định [?].
- Có lưu bản in thành tệp đính kèm không: Chưa xác định [?].

Đơn mua hàng (.pdf)
- Mở tại: Nút In trên chứng từ Đơn mua hàng.
- Ai xem được: Người dùng có quyền truy cập chứng từ Đơn mua hàng.
- Tham số lọc: Chưa xác định [?].
- Nguồn dữ liệu: Dữ liệu của bản ghi Đơn mua hàng đang mở.
- Điều kiện chọn dòng: Chưa xác định [?].
- Định dạng: PDF.
- Khổ giấy: Chưa xác định [?].
- In nhiều bản ghi: Chưa xác định [?].
- Ngôn ngữ in: Chưa xác định [?].
- Có lưu bản in thành tệp đính kèm không: Chưa xác định [?].

Đơn mua hàng (.xlsx)
- Mở tại: Nút In trên chứng từ Đơn mua hàng.
- Ai xem được: Người dùng có quyền truy cập chứng từ Đơn mua hàng.
- Tham số lọc: Chưa xác định [?].
- Nguồn dữ liệu: Dữ liệu của bản ghi Đơn mua hàng đang mở.
- Điều kiện chọn dòng: Chưa xác định [?].
- Định dạng: Excel.
- Khổ giấy: Chưa xác định [?].
- In nhiều bản ghi: Chưa xác định [?].
- Ngôn ngữ in: Chưa xác định [?].
- Có lưu bản in thành tệp đính kèm không: Chưa xác định [?].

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

Hệ thống áp dụng quy tắc lọc dữ liệu dựa trên công ty đang chọn cho mọi người dùng. Bản ghi chỉ hiển thị khi thuộc về công ty đang chọn. Các quy tắc lọc toàn cục phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần một trong các điều kiện thỏa mãn. Bản ghi có trường Công ty và có quy tắc lọc theo công ty. Các nhóm quyền cụ thể như Người dùng mua hàng, Quản lý mua hàng, Người dùng giao dịch ngoại thương và Người dùng kho có quyền truy cập và thao tác trên đơn mua hàng. Người dùng cổng thông tin chỉ có quyền xem đơn mua hàng. Một số nút như In yêu cầu báo giá, Phê duyệt đơn hàng, Xác nhận ngày nhận, Mở khóa, Nhận sản phẩm và Tạo biên nhận bị giới hạn theo nhóm quyền. Các chức năng như kiểm tra đơn hàng, phê duyệt, hủy và các xử lý liên quan đến đơn hàng nội bộ được thực thi vượt phân quyền. Vai trò cụ thể của từng nhóm quyền chưa xác định [?].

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
| HT-S-007 | Hệ thống thay thế hoàn toàn hàm phê duyệt đơn hàng thay vì kế thừa và mở rộng. Việc gán trực tiếp hàm này làm mất đi các logic xử lý của các module khác có thể được cài đặt cùng lúc. | Có thể gây xung đột với các module mở rộng của Odoo hoặc các module khác của Xboss, dẫn đến việc bỏ qua các bước kiểm tra hoặc phê duyệt quan trọng. | Cao | Code | [Hồ sơ kỹ thuật](../../_tech/SCM/purchase_order.md#gán-thay-hàm-ở-cấp-module-monkey-patch) | Sửa thành kế thừa và ghi đè (override) theo đúng quy tắc của Odoo để đảm bảo tính tương thích. |
| HT-S-008 | Hệ thống bỏ qua logic của các tầng trước khi tạo hóa đơn từ đơn hàng vì muốn thay đổi cách thức tính toán hóa đơn cho mặt hàng. | Có thể làm mất dữ liệu hoặc bỏ qua các bước kiểm tra nghiệp vụ quan trọng của Odoo chuẩn nếu không được kiểm soát chặt chẽ. | Cao | Code | [Hồ sơ kỹ thuật](../../_tech/SCM/purchase_order.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là thay đổi logic nghiệp vụ chủ chốt của Xboss. |
| HT-S-009 | Hệ thống bỏ qua logic phân bổ phân tích của các tầng trước khi cập nhật phân bổ phân tích của đơn hàng. | Có thể gây sai lệch dữ liệu phân bổ phân tích trên các dòng đơn hàng. | Cao | Code | [Hồ sơ kỹ thuật](../../_tech/SCM/purchase_order.md#chuỗi-hàm-và-ghi-đè) | Sửa hoặc thay bằng chức năng chuẩn Odoo 17. |
| HT-S-010 | Hệ thống bỏ qua logic xử lý của các tầng trước khi hiển thị danh sách đơn hàng lấy hàng của nhà thầu phụ vì hàm này không gọi super(). | Có thể gây ra lỗi logic nghiệp vụ nếu các tầng trước có các quy tắc kiểm tra hoặc tính toán quan trọng. | Cao | Code | [Hồ sơ kỹ thuật](../../_tech/SCM/purchase_order.md#chuỗi-hàm-và-ghi-đè) | Sửa hoặc thay bằng chức năng chuẩn Odoo 17.0 (chức năng hiển thị đơn hàng lấy hàng). |
| HT-S-011 | Hệ thống sử dụng tham chiếu cứng đến giao diện của cửa sổ xác nhận mua hàng, có thể gây lỗi nếu ID của giao diện này bị thay đổi hoặc xóa. | Gây khó khăn cho việc nâng cấp hoặc tùy chỉnh giao diện trong tương lai. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/SCM/purchase_order.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |
| HT-S-012 | Hệ thống sử dụng tham chiếu cứng cho mẫu ghi chú đơn hàng mua hàng. Việc sử dụng tham chiếu cứng có thể gây khó khăn khi thay đổi hoặc xóa mẫu ghi chú mặc định. | Thay đổi hành vi chuẩn của Odoo làm gây khó yếu cho việc nâng cấp hệ thống. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/SCM/purchase_order.md#chuỗi-hàm-và-ghi-đè) | Sửa hoặc thay bằng chức năng chuẩn Odoo 17. |
| HT-S-013 | Hệ thống sử dụng tham chiếu cứng đến giao diện đơn hàng mua hàng chuẩn của hiện tại. Điều này gây khó khăn khi thay đổi giao diện đơn hàng mua hàng trong tương lai. | Thay đổi hành vi chuẩn của các module khác bị ảnh hưởng bởi việc ghi đè, gây khó nâng cấp hệ thống. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/SCM/purchase_order.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |
| HT-S-014 | Hệ thống sử dụng tham chiếu cứng đến giao diện của module khác thay vì sử dụng cấu hình từ hành động (action) của hệ thống. Điều này có thể gây lỗi nếu giao diện đó được xóa hoặc thay đổi. | Gây khó khăn cho việc nâng cấp hệ thống và bảo trì. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/SCM/purchase_order.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |
| HT-S-015 | Nút Đóng hợp đồng không được giới hạn quyền truy cập trên giao diện. | Người dùng không có quyền vẫn có thể thấy và bấm được nút Đóng hợp đồng. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/SCM/purchase_order.md#nút-trên-view) | Sửa hoặc thay bằng chức năng chuẩn Odoo 17 (Sử dụng nhóm quyền truy cập cho nút bấm) |
| HT-S-016 | Nút Thiết lập lại đơn hàng thành bản thảo không được giới hạn quyền truy cập bởi nhóm người dùng trên giao diện. | Người dùng không có quyền vẫn có thể thấy và bấm được nút này trên giao diện. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/SCM/purchase_order.md#nút-trên-view) | cần hỏi khách |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/SCM/purchase_order.md](../../_tech/SCM/purchase_order.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
