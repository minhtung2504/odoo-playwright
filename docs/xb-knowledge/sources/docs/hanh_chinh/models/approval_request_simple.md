---
title: Yêu cầu phê duyệt
linh_vuc: Tồn kho & Sản xuất
loai: chung_tu
model: approval.request
do_tin_cay: Code+View
cap_nhat: 2026-11-26
---
# Yêu cầu phê duyệt

Yêu cầu phê duyệt là chứng từ dùng để gửi yêu cầu phê duyệt cho các đề nghị hoặc yêu cầu. Nhân viên sử dụng để gửi yêu cầu và quản lý quy trình phê duyệt. Chứng từ có các trạng thái Mới, Đã Trình, Được phê duyệt, Bị từ chối, Hoàn thành, Đã hủy.

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-26 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Quản lý yêu cầu phê duyệt
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Mới sang Đã Trình bằng nút Submit khi số lượng đính kèm nhỏ hơn 1 hoặc không yêu cầu người duyệt hoặc trạng thái khác Mới
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Submit, View approval await entries, Approve, Refuse, Withdraw, Cancel, Back To New, Force Approval, Undo, Mark as Done
- [Chặn chính](#quy-tắc-chặn): Mới, Đã Trình, Được phê duyệt, Bị từ chối, Đã hủy, Hoàn thành
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): Approval

## Hỏi đáp nhanh

#### Yêu cầu phê duyệt: Nhấn nút Submit thì hệ thống làm gì?
Cách hỏi khác: Nút Submit có tác dụng gì?; Bấm Submit để làm gì?
Hệ thống chuyển trạng thái yêu cầu từ Mới sang Đã Trình. Điều kiện thực hiện là Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới.
Xem mục Quy trình.

#### Yêu cầu phê duyệt: Tại sao không thể rút lại yêu cầu?
Cách hỏi khác: Tại sao nút Withdraw không hoạt động?; Điều kiện để rút lại yêu cầu là gì?
Chưa xác định [?].
Xem mục Các trường.

#### Yêu cầu phê duyệt: Làm thế nào để hủy một yêu cầu?
Cách hỏi khác: Cách hủy yêu cầu; Làm sao để hủy yêu cầu?
Người dùng chọn yêu cầu đang ở trạng thái Mới, Đã hủy, Hoàn thành hoặc không có trạng thái tôi phê duyệt và không có quyền can thiệp vào đề nghị, sau đó nhấn nút Cancel.
Xem mục Hủy yêu cầu.

#### Yêu cầu phê duyệt: Làm thế nào để đưa yêu cầu về trạng thái mới?
Cách hỏi khác: Cách quay lại trạng thái mới; Làm sao để reset yêu cầu?
Người dùng chọn yêu cầu không ở trạng thái Đã hủy hoặc không có trạng thái tôi phê duyệt và không có quyền can thiệp vào đề nghị, sau đó nhấn nút Back To New.
Xem mục Quay lại trạng thái mới.

#### Yêu cầu phê duyệt: Làm thế nào để phê duyệt cưỡng bức?
Cách hỏi khác: Cách dùng Force Approval; Làm sao để phê duyệt cưỡng bức?
Người dùng chọn yêu cầu không ở trạng thái Đã Trình, sau đó nhấn nút Force Approval. 
**Lưu ý:** Nút này chỉ dành cho người dùng có quyền Officer.
Xem mục Phê duyệt cưỡng bức.

#### Yêu cầu phê duyệt: Làm thế nào để hoàn tác thao tác?
Cách hỏi khác: Cách dùng nút Undo; Làm sao để hoàn tác?
Người dùng chọn yêu cầu không ở trạng thái Hoàn thành, sau đó nhấn nút Undo. 
**Lưu ý:** Nút này chỉ dành cho người dùng có quyền Officer.
Xem mục Hoàn tác.

#### Yêu cầu phê duyệt: Làm thế nào để phê duyệt một yêu cầu?
Cách hỏi khác: Cách duyệt yêu cầu; Phê duyệt yêu cầu
Chọn yêu cầu cần xử lý và nhấn nút Approve để phê duyệt. Hệ thống cập nhật trạng thái cho yêu cầu.
Xem mục Phê duyệt.

#### Yêu cầu phê duyệt: Làm thế nào để từ chối một yêu cầu?
Cách hỏi khác: Từ chối yêu cầu; Cách bác bỏ yêu cầu
Chọn yêu cầu cần xử lý và nhấn nút Refuse để từ chối yêu cầu. Hệ thống cập nhật trạng thái cho yêu cầu.
Xem mục Từ chối.

#### Yêu cầu phê duyệt: Làm thế nào để rút lại yêu cầu đã gửi?
Cách hỏi khác: Rút lại yêu cầu; Hủy yêu cầu đã gửi
Chọn yêu cầu đang ở trạng thái Mới, Hoàn thành hoặc có trạng thái tôi phê duyệt là Chờ người khác duyệt, Chờ duyệt, Đã hủy. Nhấn nút Withdraw để rút lại yêu cầu.
Xem mục Rút lại yêu cầu.

#### Yêu cầu phê duyệt: Làm thế nào để đưa yêu cầu trở lại trạng thái mới?
Cách hỏi khác: Quay lại trạng thái mới; Reset yêu cầu
Chọn yêu cầu không ở trạng thái Đã hủy hoặc không có trạng thái tôi phê duyệt và không có quyền can thiệp vào đề nghị. Nhấn nút Back To New để đưa yêu cầu về trạng thái mới.
Xem mục Quay lại trạng thái mới.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập vào các menu sau để quản lý yêu cầu phê duyệt:
*   Approval ‣ Overview ‣ My Requests
*   Approval ‣ Manager ‣ Approvals to Review
*   Approval ‣ Manager ‣ All Approvals

Các danh mục cần khai báo trước bao gồm:
*   Kiểu phê duyệt
*   Nhân viên
*   Người đề nghị
*   Phòng ban
*   Công ty
*   Người buộc phê duyệt
*   Người đã duyệt gần đây nhất
*   Người phê duyệt tiếp theo
*   Liên hệ
*   Tiền tệ
*   Thiết bị
*   Danh mục thiết bị
*   Trả thiết bị
*   Yêu cầu chuyến đi
*   Phòng ban có nhu cầu
*   Vị trí cần tuyển

Tham số cần bật: chưa xác định [?]

Cách cấp số chứng từ: không có.

## Quy trình

Mới -> Đã Trình -> Được phê duyệt, Bị từ chối / Đã hủy

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới |
| Mới | Đã Trình | Submit | - | Số lượng đính

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới
1. Truy cập menu My Requests, Approvals to Review hoặc All Approvals.
2. Nhấn nút **Submit** để gửi yêu cầu phê duyệt.
3. Hệ thống hiển thị trạng thái mới cho yêu cầu.

### Xem yêu cầu chờ duyệt
1. Truy cập menu Approvals to Review hoặc All Approvals.
2. Nhấn nút **View approval await entries** để xem danh sách các yêu cầu đang chờ xử lý.

### Phê duyệt
1. Chọn yêu cầu cần xử lý.
2. Nhấn nút **Approve** để phê duyệt.
3. Hệ thống cập nhật trạng thái cho yêu cầu.

### Từ chối
1. Chọn yêu cầu cần xử lý.
2. Nhấn nút **Refuse** để từ chối yêu cầu.
3. Hệ thống cập nhật trạng thái cho yêu cầu.

### Rút lại yêu cầu
1. Chọn yêu cầu đang ở trạng thái Mới, Hoàn thành hoặc có trạng thái tôi phê duyệt là Chờ người khác duyệt, Chờ duyệt, Đã hủy.
2. Nhấn nút **Withdraw** để rút lại yêu cầu.
3. Hệ thống cập nhật trạng thái cho yêu cầu.

### Hủy yêu cầu
1. Chọn yêu cầu đang ở trạng thái Mới, Đã hủy, Hoàn thành hoặc không có trạng thái tôi phê duyệt và không có quyền can thiệp vào đề nghị.
2. Nhấn nút **Cancel** để hủy yêu cầu.
3. Hệ thống cập nhật trạng thái cho yêu cầu.

### Quay lại trạng thái mới
1. Chọn yêu cầu không ở trạng thái Đã hủy hoặc không có trạng thái tôi phê duyệt và không có quyền can thiệp vào đề nghị.
2. Nhấn nút **Back To New** để đưa yêu cầu về trạng thái mới.
3. Hệ thống cập nhật trạng thái cho yêu cầu.

### Phê duyệt cưỡng bức
1. Chọn yêu cầu không ở trạng thái Đã Trình.
2. Nhấn nút **Force Approval** để phê duyệt cưỡng bức.
3. Hệ thống cập nhật trạng thái cho yêu cầu.

### Hoàn tác
1. Chọn yêu cầu không ở trạng thái Hoàn thành.
2. Nhấn nút **Undo** để hoàn tác thao tác.
3. Hệ thống cập nhật trạng thái cho yêu cầu.

### Đánh dấu hoàn thành
1. Chọn yêu cầu không ở trạng thái Được phê duyệt.
2. Nhấn nút **Mark as Done** để đánh dấu hoàn thành.
3. Hệ thống cập nhật trạng thái cho yêu cầu.

> **Lưu ý:** Các nút **Force Approval**, **Undo** và **Mark as Done** chỉ dành cho người dùng có quyền **Officer**.

## Kịch bản minh họa

Kịch bản này mô tả quy trình từ khi tạo yêu cầu bảo trì cho đến khi được phê duyệt thành công.

1. Người dùng tạo mới một yêu cầu với loại là bảo trì thiết bị.
2. Người dùng nhấn nút Submit.
3. Hệ thống kiểm tra các điều kiện sau:
    - Kiểm tra loại yêu cầu bảo trì để yêu cầu trường thiết bị không được trống.
    - Kiểm tra quyền quản lý và danh sách người phê duyệt.
    - Kiểm tra số lượng phê duyệt tối thiểu theo cấu hình.
    - Kiểm tra tài liệu đính kèm (nếu có yêu cầu tài liệu).
4. Hệ thống chuyển trạng thái yêu cầu sang Đã Trình.
5. Hệ thống sinh chứng từ ở trạng thái Đã Trình.
6. Hệ thống ghi nhận bút toán Nợ/Có dựa trên trường cấu hình.
7. Người phê duyệt kiểm tra và phê duyệt yêu cầu.
8. Hệ thống chuyển trạng thái sang Được phê duyệt.
9. Hệ thống cập nhật bút toán Nợ/Có theo trường cấu hình.

Số liệu minh họa:
- Loại yêu cầu: Bảo trì thiết bị.
- Trạng thái ban đầu: Mới.
- Trạng thái sau khi nhấn Submit: Đã Trình.
- Trạng thái cuối cùng: Được phê duyệt.

### Kịch bản hủy yêu cầu chấm công

Kịch bản này mô tả quy trình hủy một yêu cầu chấm công khi đang ở trạng thái mới.

1. Người dùng chọn yêu cầu chấm công đang ở trạng thái Mới.
2. Người dùng nhấn nút Cancel.
3. Hệ thống kiểm tra điều kiện:
    - Kiểm tra yêu cầu không ở trạng thái Hoàn thành.
    - Kiểm tra quyền can thiệp của người dùng.
4. Hệ thống thực hiện các bước xử lý:
    - Xóa các hoạt động phê duyệt của người dùng hiện tại.
    - Cập nhật trạng thái của các người phê duyệt thành Đã hủy.
    - Xóa bỏ người phê duyệt bắt buộc và ngày hoàn thành.
    - Lọc các dòng chưa có phê duyệt ngoại lệ và có liên kết với chấm công để thực hiện hủy.
5. Hệ thống chuyển trạng thái yêu cầu sang Đã hủy.
6. Hệ thống sinh chứng từ ở trạng thái Đã hủy.
7. Hệ thống ghi nhận bút toán Nợ/Có dựa trên trường cấu hình.

Số liệu minh họa:
- Trạng thái ban đầu: Mới.
- Trạng thái cuối cùng: Đã hủy.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (90 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Mã | Code | Định danh yêu cầu phê duyệt. | Tùy chỉnh Xboss |
| Chủ đề phê duyệt | Approval Subject | Xác định chủ đề của yêu cầu. | Tùy chỉnh Xboss |
| Kiểu phê duyệt | Approval Type | Chọn loại quy trình phê duyệt. | Tùy chỉnh Xboss |
| Ảnh | Approval Type Image | Hiển thị hình ảnh cho loại phê duyệt. | Tùy chỉnh Xboss |
| Kiểu | Type | Phân loại yêu cầu. | Tùy chỉnh Xboss |
| Nhân viên | Employee | Xác định nhân viên chịu trách nhiệm. | Tùy chỉnh Xboss |
| Người đề nghị | Request Owner | Xác định người gửi yêu cầu. | Tùy chỉnh Xboss |
| Phòng ban | Department | Chọn phòng ban của nhân viên. | Tùy chỉnh Xboss |
| Công ty | Company Id | Chọn công ty quản lý. | Tùy chỉnh Xboss |
| Hạn chót | Deadline | Xác định thời hạn hoàn thành phê duyệt. | Tùy chỉnh Xboss |
| Tình trạng | Status | Theo dõi trạng thái yêu cầu. | Tùy chỉnh Xboss |
| Ngày duyệt | Approved Date | Ghi nhận ngày phê duyệt. | Tùy chỉnh Xboss |
| Ngày hoàn thành | Date Done | Ghi nhận ngày hoàn thành. | Tùy chỉnh Xboss |
| Tình trạng tôi phê duyệt | My Approval Status | Theo dõi trạng thái phê duyệt cá nhân. | Tùy chỉnh Xboss |
| Tiến trình phê duyệt | Approval Progress | Theo dõi tiến độ phê duyệt. | Tùy chỉnh Xboss |
| Người buộc phê duyệt | Forcing Approver | Xác định người thực hiện phê duyệt cưỡng bức. | Tùy chỉnh Xboss |
| Lý do buộc phê duyệt | Forcing Reason | Ghi lý do phê duyệt cưỡng bức. | Tùy chỉnh Xboss |
| Có quyền can thiệp vào đề nghị | Has Access To Request | Xác định quyền can thiệp vào yêu cầu. | Tùy chỉnh Xboss |
| Có thể thay đổi người yêu cầu phê duyệt | Can Change Request Owner | Cho phép thay đổi người yêu cầu. | Tùy chỉnh Xboss |
| Người phê duyệt | Approvers | Danh sách người có quyền phê duyệt. | Tùy chỉnh Xboss |
| Người đã duyệt gần đây nhất | Last Approver | Xác định người duyệt gần nhất. | Tùy chỉnh Xboss |
| Người phê duyệt tiếp theo | Next Approver | Xác định người duyệt tiếp theo. | Tùy chỉnh Xboss |
| Lý do từ chối | Refuse Reason | Ghi lý do từ chối yêu cầu. | Tùy chỉnh Xboss |
| Attachments | Attachments | Danh sách tệp đính kèm. | Tùy chỉnh Xboss |
| Số lượng đính kèm | Number of Attachments | Số lượng tệp đính kèm. | Tùy chỉnh Xboss |
| Mô tả | Description | Mô tả chi tiết nội dung yêu cầu. | Tùy chỉnh Xboss |
| Ngày đề nghị | Date | Ghi nhận ngày gửi yêu cầu. | Tùy chỉnh Xboss |
| Ngày bắt đầu | Date start | Ghi nhận ngày bắt đầu. | Tùy chỉnh Xboss |
| Ngày kết thúc | Date end | Ghi nhận ngày kết thúc. | Tùy chỉnh Xboss |
| Số lượng | Quantity | Số lượng yêu cầu. | Tùy chỉnh Xboss |
| Điểm đi | Location | Xác định điểm đi. | Tùy chỉnh Xboss |
| Điểm đến | To Location | Xác định điểm đến. | Tùy chỉnh Xboss |
| Ngày xác nhận | Date Confirmed | Ghi nhận ngày xác nhận. | Tùy chỉnh Xboss |
| Liên hệ | Contact | Xác định đối tác liên quan. | Tùy chỉnh Xboss |
| Số tiền | Amount | Số tiền yêu cầu. | Tùy chỉnh Xboss |
| Tiền tệ | Currency | Chọn loại tiền tệ. | Tùy chỉnh Xboss |
| Số thứ tự/vị trí | Number | Xác định số thứ tự hoặc vị trí. | Tùy chỉnh Xboss |
| Số lượng (số đếm) | Count | Số lượng đếm. | Tùy chỉnh Xboss |
| Tham chiếu | Reference | Số tham chiếu. | Tùy chỉnh Xboss |
| Yêu cầu người duyệt | Request Approvers | Danh sách yêu cầu người duyệt. | Tùy chỉnh Xboss |
| Dòng sản phẩm | Product Line Ids | Liệt kê các dòng sản phẩm. | Tùy chỉnh Xboss |
| Có ngày | Has Date | Chọn có ngày hay không. | Tùy chỉnh Xboss |
| Có khoảng thời gian | Has Period | Chọn có khoảng thời gian hay không. | Tùy chỉnh Xboss |
| Có số lượng | Has Quantity | Chọn có số lượng hay không. | Tùy chỉnh Xboss |
| Có số tiền | Has Amount | Chọn có số tiền hay không. | Tùy chỉnh Xboss |
| Có số thứ tự/vị trí | Has Number | Chọn có số thứ tự hay không. | Tùy chỉnh Xboss |
| Có số lượng (số đếm) | Has Count | Chọn có số lượng đếm hay không. | Tùy chỉnh Xboss |
| Có tham chiếu | Has Reference | - | Tùy chỉnh Xboss |
| Có liên hệ | Has Partner | Chọn có liên hệ hay không. | Tùy chỉnh Xboss |
| Có thanh toán | Has Payment Method | Chọn có phương thức thanh toán hay không. | Tùy chỉnh Xboss |
| Có địa điểm | Has Location | Chọn có địa điểm hay không. | Tùy chỉnh Xboss |
| Có điểm đến | Has To Location | Chọn có điểm đến hay không. | Tùy chỉnh Xboss |
| Có sản phẩm | Has Product | Chọn có sản phẩm hay không. | Tùy chỉnh Xboss |
| Tài liệu | Requirer Document | Chọn loại tài liệu yêu cầu. | Tùy chỉnh Xboss |
| Mô tả đề nghị | Requirer Description | Chọn loại mô tả đề nghị. | Tùy chỉnh Xboss |
| Số lượt phê duyệt tối thiểu | Minimum Approvals | Số lượt phê duyệt tối thiểu. | Tùy chỉnh Xboss |
| Phê duyệt theo trình tự | Sequential Approvals | Chọn phê duyệt theo trình tự. | Tùy chỉnh Xboss |
| Origin | Origin | Tham chiếu nguồn gốc. | Tùy chỉnh Xboss |
| Yêu cầu bảo trì | Maintenance Request | Liệt kê các yêu cầu bảo trì. | Tùy chỉnh Xboss |
| Thiết bị | Equipment | Chọn thiết bị liên quan. | Tùy chỉnh Xboss |
| Số lượng yêu cầu bảo trì | Maintenance Request Count | Số lượng yêu cầu bảo trì. | Tùy chỉnh Xboss |
| Yêu cầu đặt xe | Vehicle Request | Liệt kê các yêu cầu đặt xe. | Tùy chỉnh Xboss |
| Số lượng yêu cầu đặt xe | Vehicle Request Count | Số lượng yêu cầu đặt xe. | Tùy chỉnh Xboss |
| Điện thoại | Phone | Số điện thoại liên hệ. | Tùy chỉnh Xboss |
| Yêu cầu cấp thiết bị | Equipment Allocation Request | Liệt kê các yêu cầu cấp thiết bị. | Tùy chỉnh Xboss |
| Danh mục thiết bị | Equipment Category | Chọn danh mục thiết bị. | Tùy chỉnh Xboss |
| Trả thiết bị | Return Equipment | Chọn thiết bị trả lại. | Tùy chỉnh Xboss |
| Y/c cấp t.bị | Equipment Request Count | Số lượng yêu cầu cấp thiết bị. | Tùy chỉnh Xboss |
| Đăng ký văn phòng phẩm | Material Requisition | Liết kê các yêu cầu văn phòng phẩm. | Tùy chỉnh Xboss |
| Số lượng Yêu cầu | Material Requisition Count | Số lượng yêu cầu văn phòng phẩm. | Tùy chỉnh Xboss |
| Có chi phí đi công tác | Has Business Trip Expense | Chọn có chi phí đi công tác hay không. | Tùy chỉnh Xboss |
| Yêu cầu chuyến đi | Trip Request Id | Chọn yêu cầu chuyến đi. | Tùy chỉnh Xboss |
| Dòng yêu cầu chuyến đi | Trip Request Line Ids | Liệt kê các dòng yêu cầu chuyến đi. | Tùy chỉnh Xboss |
| Phòng ban có nhu cầu | Demand Department | Chọn phòng ban có nhu cầu. | Tùy chỉnh Xboss |
| Có thể thay đổi Phòng ban yêu cầu | Can Change Demand Department | Cho phép thay đổi phòng ban yêu cầu. | Tùy chỉnh Xboss |
| Vị trí cần tuyển | Requested Position | Chọn vị trí cần tuyển dụng. | Tùy chỉnh Xboss |
| Nhân viên được tuyển | Hired Employees | Số lượng nhân viên đã tuyển. | Tùy chỉnh Xboss |
| SL cần tuyển | Expected Employees | Số lượng nhân viên cần tuyển. | Tùy chỉnh Xboss |
| Ngày cần NV mới | Date Expected | Ngày cần nhân viên mới. | Tùy chỉnh Xboss |
| Yêu cầu công việc | Job Requirements | Mô tả yêu cầu công việc. | Tùy chỉnh Xboss |
| Mô tả công việc | Job Description | Mô tả chi tiết nội dung công việc. | Tùy chỉnh Xboss |
| Ứng viên | Applicants | Danh sách ứng viên tham gia tuyển dụng. | Tùy chỉnh Xboss |
| Nhân viên đã tuyển | Recruited Employees | Danh sách nhân viên đã được tuyển chọn. | Tùy chỉnh Xboss |
| Đã tuyển được | # of Employees | Số lượng nhân viên đã tuyển được. | Tùy chỉnh Xboss |
| Tỷ lệ Nhân viên đã tuyển | Recruited Employees Rate | Tỷ lệ phần trăm nhân viên đã tuyển. | Tùy chỉnh Xboss |
| SL Ứng viên | # of Applications | Số lượng ứng viên tham gia ứng tuyển. | Tùy chỉnh Xboss |
| Tuyển nhiều hơn mong đợi | More than expected | Đánh dấu nếu tuyển dụng vượt quá mong đợi. | Tùy chỉnh Xboss |
| Phát sinh chấm công chờ duyệt | Approval Await Timesheet Entries | Danh sách các bản ghi chấm công chờ duyệt. | Tùy chỉnh Xboss |
| Cần duyệt Chấm công | Need Timesheets Approval | Đánh dấu việc cần duyệt chấm công. | Tùy chỉnh Xboss |
| Yêu cầu bổ sung chấm công theo lịch phân ca | Manual Attendance Planning | Đay là danh sách yêu cầu bổ sung chấm công theo lịch phân ca. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Mã | Hệ thống điền | gán thêm khi lưu mới; mặc định theo màn hình hoặc nút mở chứng từ | - | Không sửa tay |
| Chủ đề phê duyệt | Người dùng nhập | mặc định False | Luôn bắt buộc | Khóa khi Tình trạng khác Mới |
| Kiểu phê duyệt | Người dùng nhập | mặc định theo màn hình hoặc nút mở chứng từ | Luôn bắt buộc | Khóa khi Tình trạng khác Mới |
| Ảnh | Tự lấy | lấy từ Kiểu phê duyệt | - | Luôn sửa được |
| Kiểu | Tự lấy | lấy từ Kiểu phê duyệt | - | Luôn sửa được |
| Nhân viên | Người dùng nhập | mặc định tính lúc tạo mới [Code]; mặc định theo màn hình hoặc nút mở chứng từ | Luôn bắt buộc | Khóa khi Tình trạng khác Mới |
| Người đề nghị | Tự lấy | lấy từ Nhân viên; mặc định theo màn hình hoặc nút mở chứng từ | - | Luôn sửa được |
| Phòng ban | Tự tính | tự tính từ Nhân viên (có lưu) | - | Khóa khi Tình trạng khác Mới |
| Công ty | Tự lấy | lấy từ Kiểu phê duyệt | - | Không sửa tay (tự tính hoặc tự lấy) |
| Hạn chót | Tự tính | tự tính từ Kiểu phê duyệt (có lưu) | Luôn bắt buộc | Luôn sửa được |
| Tình trạng | Tự tính | mặc định Mới; mặc định theo màn hình hoặc nút mở chứng từ; tự tính từ Người buộc phê duyệt, Ngày hoàn thành (có lưu) | - | Không sửa tay (tự tính hoặc tự lấy) |
| Ngày duyệt | Tự tính | tự tính từ Người buộc phê duyệt, Ngày hoàn thành (có lưu) | - | Luôn sửa được |
| Ngày hoàn thành | Hệ thống điền | - | - | Không sửa tay |
| Tình trạng tôi phê duyệt | Tự tính | tự tính từ Uid | - | Luôn sửa được |
| Tiến trình phê duyệt | Tự tính | tự tính từ Số lượt phê duyệt tối thiểu, Tình trạng | - | Luôn sửa được |
| Người buộc phê duyệt | Hệ thống điền | - | - | Không sửa tay |
| Lý do buộc phê duyệt | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Có quyền can thiệp vào đề nghị | Tự tính | tự tính từ Người đề nghị, Uid | - | Luôn sửa được |
| Có thể thay đổi người yêu cầu phê duyệt | Tự tính | tự tính từ Người đề nghị, Uid | - | Luôn sửa được |
| Người phê duyệt | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Người đã duyệt gần đây nhất | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Người phê duyệt tiếp theo | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Lý do từ chối | Người dùng nhập | - | - | Luôn sửa được |
| Attachments | Người dùng nhập | - | - | Luôn sửa được |
| Số lượng đính kèm | Tự tính | tự tính | - | Luôn sửa được |
| Mô tả | Người dùng nhập | mặc định theo màn hình hoặc nút mở chứng từ | Khi Mô tả đề nghị là required | Khóa khi Tình trạng khác Mới |
| Ngày đề nghị | Người dùng nhập | - | Khi Có ngày là required | Khóa khi Tình trạng khác Mới |
| Ngày bắt đầu | Người dùng nhập | - | Khi Có khoảng thời gian là required | Khóa khi Tình trạng khác Mới |
| Ngày kết thúc | Người dùng nhập | - | Khi Có khoảng thời gian là required | Khóa khi Tình trạng khác Mới |
| Số lượng | Người dùng nhập | - | Khi Có số lượng là required và Có sản phẩm là no | Khóa khi Tình trạng khác Mới |
| Điểm đi | Người dùng nhập | - | Khi Có địa điểm là required | Khóa khi Tình trạng khác Mới |
| Điểm đến | Người dùng nhập | mặc định theo màn hình hoặc nút mở chứng từ | Khi Có điểm đến là required | Khóa khi Tình trạng khác Mới |
| Ngày xác nhận | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Liên hệ | Người dùng nhập | - | Khi Có liên hệ là required | Khóa khi Tình trạng khác Mới |
| Số tiền | Người dùng nhập | - | Khi Có số tiền là required | Khóa khi Tình trạng khác Mới |
| Tiền tệ | Tự tính | tự tính từ Công ty (có lưu) | Khi Có số tiền khác no | Khóa khi Tình trạng khác Mới |
| Số thứ tự/vị trí | Người dùng nhập | mặc định theo màn hình hoặc nút mở chứng từ | Khi Có số thứ tự/vị trí là required | Khóa khi Tình trạng khác Mới |
| Số lượng (số đếm) | Người dùng nhập | - | Khi Có số lượng (số đếm) là required hoặc Kiểu là vehicle_booking | Khóa khi Tình trạng khác Mới |
| Tham chiếu | Người dùng nhập | - | Khi Có tham chiếu là required | Luôn sửa được |
| Yêu cầu người duyệt | Tự tính | tự tính từ Nhân viên, Kiểu phê duyệt (có lưu) | - | Khóa khi không Có quyền can thiệp vào đề nghị hoặc Tình trạng khác Mới |
| Dòng sản phẩm | Người dùng nhập | - | - | Khóa khi Tình trạng khác Mới |
| Có ngày | Tự lấy | lấy từ Kiểu phê duyệt | - | Luôn sửa được |
| Có khoảng thời gian | Tự lấy | lấy từ Kiểu phê duyệt | - | Luôn sửa được |
| Có số lượng | Tự lấy | lấy từ Kiểu phê duyệt | - | Luôn sửa được |
| Có số tiền | Tự lấy | lấy từ Kiểu phê duyệt | - | Luôn sửa được |
| Có số thứ tự/vị trí | Tự lấy | lấy từ Kiểu phê duyệt | - | Luôn sửa được |
| Có số lượng (số đếm) | Tự lấy | lấy từ Kiểu phê duyệt | - | Luôn sửa được |
| Có tham chiếu | Tự lấy | lấy từ Kiểu phê duyệt | - | Luôn sửa được |
| Có liên hệ | Tự lấy | lấy từ Kiểu phê duyệt | - | Luôn sửa được |
| Có thanh toán | Tự lấy | lấy từ Kiểu phê duyệt | - | Luôn sửa được |
| Có địa điểm | Tự lấy | lấy từ Kiểu phê duyệt | - | Luôn sửa được |
| Có điểm đến | Tự lấy | lấy từ Kiểu phê duyệt | - | Luôn sửa được |
| Có sản phẩm | Tự lấy | lấy từ Kiểu phê duyệt | - | Luôn sửa được |
| Tài liệu | Tự lấy | lấy từ Kiểu phê duyệt | - | Luôn sửa được |
| Mô tả đề nghị | Tự lấy | lấy từ Kiểu phê duyệt | - | Luôn sửa được |
| Số lượt phê duyệt tối thiểu | Tự lấy | lấy từ Kiểu phê duyệt | - | Luôn sửa được |
| Phê duyệt theo trình tự | Tự lấy | lấy từ Kiểu phê duyệt | - | Luôn sửa được |
| Origin | Người dùng nhập | - | - | Luôn sửa được |
| Yêu cầu bảo trì | Người dùng nhập | - | - | Luôn sửa được |
| Thiết bị | Người dùng nhập | mặc định theo màn hình hoặc nút mở chứng từ | Khi Kiểu là maintenance_type | Khóa khi Tình trạng khác Mới |
| Số lượng yêu cầu bảo trì | Tự tính | tự tính | - | Luôn sửa được |
| Yêu cầu đặt xe | Người dùng nhập | - | - | Luôn sửa được |
| Số lượng yêu cầu đặt xe | Tự tính | tự tính từ Yêu cầu đặt xe | - | Luôn sửa được |
| Điện thoại | Người dùng nhập | gán thêm khi lưu mới; điền khi đổi Nhân viên | - | Khóa khi Tình trạng khác Mới |
| Yêu cầu cấp thiết bị | Người dùng nhập | - | - | Luôn sửa được |
| Danh mục thiết bị | Người dùng nhập | mặc định theo màn hình hoặc nút mở chứng từ | Khi Kiểu là equipment_allocation | Khóa khi Tình trạng khác Mới |
| Trả thiết bị | Người dùng nhập | - | Khi Kiểu là equipment_return | Khóa khi Tình trạng khác Mới |
| Y/c cấp t.bị | Tự tính | tự tính | - | Luôn sửa được |
| Đăng ký văn phòng phẩm | Người dùng nhập | - | - | Luôn sửa được |
| Số lượng Yêu cầu | Tự tính | tự tính | - | Luôn sửa được |
| Có chi phí đi công tác | Tự lấy | lấy từ Kiểu phê duyệt | - | Luôn sửa được |
| Yêu cầu chuyến đi | Người dùng nhập | - | - | Luôn sửa được |
| Dòng yêu cầu chuyến đi | Người dùng nhập | - | - | Khóa khi Tình trạng khác Mới |
| Phòng ban có nhu cầu | Hệ thống điền | mặc định tính lúc tạo mới [Code] | Khi Kiểu là recruitment | Không sửa tay |
| Có thể thay đổi Phòng ban yêu cầu | Tự tính | tự tính từ Nhân viên | - | Luôn sửa được |
| Vị trí cần tuyển | Hệ thống điền | - | Khi Kiểu là recruitment | Không sửa tay |
| Nhân viên được tuyển | Tự tính | tự tính từ Vị trí cần tuyển, Phòng ban có nhu cầu | - | Luôn sửa được |
| SL cần tuyển | Hệ thống điền | mặc định 1 | Khi Kiểu là recruitment | Không sửa tay |
| Ngày cần NV mới | Hệ thống điền | mặc định fields.Date.context_today | Khi Kiểu là recruitment | Không sửa tay |
| Yêu cầu công việc | Người dùng nhập | điền khi đổi Vị trí cần tuyển | Khi Kiểu là recruitment | Khóa khi Tình trạng là Hoàn thành |
| Mô tả công việc | Người dùng nhập | điền khi đổi Vị trí cần tuyển | Khi Kiểu là recruitment | Khóa khi Tình trạng là Hoàn thành |
| Ứng viên | Hệ thống điền | - | - | Không sửa tay |
| Nhân viên đã tuyển | Tự tính | tự tính từ Ứng viên (có lưu) | - | Luôn sửa được |
| Đã tuyển được | Tự tính | tự tính từ Nhân viên đã tuyển (có lưu) | - | Luôn sửa được |
| Tỷ lệ Nhân viên đã tuyển | Tự tính | tự tính từ Đã tuyển được | - | Luôn sửa được |
| SL Ứng viên | Tự tính | tự tính từ Ứng viên (có lưu) | - | Luôn sửa được |
| Tuyển nhiều hơn mong đợi | Tự tính | tự tính từ SL cần tuyển, Đã tuyển được (có lưu) | - | Luôn sửa được |
| Phát sinh chấm công chờ duyệt | Tự tính | tự tính từ Kiểu | - | Luôn sửa được |
| Cần duyệt Chấm công | Tự tính | tự tính từ Kiểu | - | Luôn sửa được |
| Yêu cầu bổ sung chấm công theo lịch phân ca | Tự tính | tự tính từ Nhân viên (có lưu) | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Tình trạng:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Mới | Chứng từ mới tạo |
| Đã Trình | Chứng từ đang chờ duyệt |
| Được phê duyệt | Chứng từ đã được phê duyệt |
| Bị từ chối | Chứng từ bị từ chối |
| Hoàn thành | Chứng từ đã hoàn thành |
| Đã hủy | Chứng từ đã bị hủy |

Giá trị của Tình trạng tôi phê duyệt:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Mới | - |
| Chờ duyệt | - |
| Chờ người khác duyệt | - |
| Được phê duyệt | - |
| Bị từ chối | - |
| Đã hủy | - |

## Giá trị tự động điền

Lúc tạo mới:
- Chủ đề phê duyệt: mặc định False
- Nhân viên: mặc định tính lúc tạo mới [Code]; mặc định theo màn hình hoặc nút mở chứng từ
- Người đề nghị: lấy từ Nhân viên; mặc định theo màn hình hoặc nút mở chứng từ
- Tình trạng: mặc định Mới; mặc định theo màn hình hoặc nút mở chứng từ; tự tính từ Người buộc phê duyệt, Ngày hoàn thành (có lưu)
- Phòng ban có nhu cầu: mặc định tính lúc tạo mới [Code]
- SL cần tuyển: mặc định 1
- Ngày cần NV mới: mặc định fields.Date.context_today
- Mã: gán thêm khi lưu mới; mặc định theo màn hình hoặc nút mở chứng từ
- Kiểu phê duyệt: mặc định theo màn hình hoặc nút mở chứng từ
- Thiết bị: mặc định theo màn hình hoặc nút mở chứng từ
- Mô tả: mặc định theo màn hình hoặc nút mở chứng từ
- Số thứ tự/vị trí: mặc định theo màn hình hoặc nút mở chứng từ
- Điểm đến: mặc định theo màn hình hoặc nút mở chứng từ
- Danh mục thiết bị: mặc định theo màn hình hoặc nút mở chứng từ

Khi chọn hoặc đổi trường trên form:
- Khi đổi Nhân viên: hệ thống điền Điện thoại
- Khi đổi Vị trí cần tuyển: hệ thống điền Mô tả công việc, Yêu cầu công việc

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Tình trạng, Mã (gán thêm khi lưu mới), Điện thoại (gán thêm khi lưu mới), Phòng ban, Hạn chót, Ngày duyệt, Người phê duyệt, Người đã duyệt gần đây nhất, Người phê duyệt tiếp theo, Tiền tệ, Yêu cầu người duyệt, Nhân viên đã tuyển, Đã tuyển được, SL Ứng viên, Tuyển nhiều hơn mong đợi, Yêu cầu bổ sung chấm công theo lịch phân ca

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Submit | ẩn khi Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới | - | Tùy chỉnh Xboss | có |
| Approve | ẩn khi Số lượng đính kèm < 1 hoặc Tình trạng thuộc [Được phê duyệt, Bị từ chối, Đã hủy] hoặc Tình trạng tôi phê duyệt khác Chờ duyệt | - | Tùy chỉnh Xboss | có |
| Refuse | ẩn khi Tình trạng thuộc [Được phê duyệt, Bị từ chối, Đã hủy] hoặc Tình trạng tôi phê duyệt khác Chờ duyệt | - | Tùy chỉnh Xboss | có |
| Withdraw | ẩn khi Tình trạng thuộc [Mới, Hoàn thành] hoặc Tình trạng tôi phê duyệt thuộc [Chờ người khác duyệt, Chờ duyệt, Đã hủy] hoặc không Tình trạng tôi phê duyệt | - | Tùy chỉnh Xboss | chưa lập |
| Back To New | ẩn khi Tình trạng khác Đã hủy hoặc không Tình trạng tôi phê duyệt và không Có quyền can thiệp vào đề nghị | - | Tùy chỉnh Xboss | chưa lập |
| Cancel | ẩn khi Tình trạng thuộc [Mới, Đã hủy, Hoàn thành] hoặc không Tình trạng tôi phê duyệt và không Có quyền can thiệp vào đề nghị | - | Tùy chỉnh Xboss | có |
| Force Approval | ẩn khi Tình trạng khác Đã Trình | Officer | Tùy chỉnh Xboss | có |
| Undo | ẩn khi Tình trạng khác Hoàn thành | Officer | Tùy chỉnh Xboss | có |
| Mark as Done | ẩn khi Tình trạng khác Được phê duyệt | Officer | Tùy chỉnh Xboss | có |
| action_get_attachment_view | ẩn khi Số lượng đính kèm là 0 | - | Tùy chỉnh Xboss | chưa lập |
| action_approve | luôn hiện | - | Tùy chỉnh Xboss | có |
| Create Maintenance Request | ẩn khi Tình trạng khác Được phê duyệt hoặc Kiểu khác maintenance_type | equipment manager | - | có |
| action_view_maintenance_request | ẩn khi Kiểu khác maintenance_type hoặc Số lượng yêu cầu bảo trì là 0 | equipment manager | Tùy chỉnh Xboss | chưa lập |
| Create Vehicle Request | ẩn khi Tình trạng khác Được phê duyệt hoặc Kiểu khác vehicle_booking | fleet user | - | có |
| action_view_vehicle_request | ẩn khi Kiểu khác vehicle_booking hoặc Số lượng yêu cầu đặt xe là 0 | - | Tùy chỉnh Xboss | chưa lập |
| Create Equipment Allocation Request | ẩn khi Tình trạng khác Được phê duyệt hoặc Kiểu khác equipment_allocation | equipment manager | - | có |
| Go to Equipment Allocation | ẩn khi Tình trạng khác Được phê duyệt hoặc Kiểu khác equipment_return | equipment manager | Tùy chỉnh Xboss | có |
| action_view_equipment_request | ẩn khi Kiểu khác equipment_allocation hoặc Y/c cấp t.bị là 0 | equipment manager | Tùy chỉnh Xboss | chưa lập |
| Create Material Requisition | ẩn khi Tình trạng khác Được phê duyệt hoặc Kiểu khác material_requisition | material requisition officer | Tùy chỉnh Xboss | chưa lập |
| action_view_material_requisition | ẩn khi Kiểu khác material_requisition hoặc Số lượng Yêu cầu là 0 | - | Tùy chỉnh Xboss | chưa lập |
| action_view_trip_request | ẩn khi Kiểu khác business_trip hoặc không Yêu cầu chuyến đi | - | Tùy chỉnh Xboss | chưa lập |
| Employees Recruited | ẩn khi Kiểu khác recruitment hoặc không Đã tuyển được | - | Tùy chỉnh Xboss | chưa lập |
| Timesheets | ẩn khi Kiểu khác timesheets | - | Tùy chỉnh Xboss | chưa lập |
| Choose Available Timesheets | ẩn khi Tình trạng khác draft | - | Tùy chỉnh Xboss | chưa lập |
| Clear Timesheets | ẩn khi Tình trạng khác draft | - | Tùy chỉnh Xboss | chưa lập |
| Draft | ẩn khi theo điều kiện trên màn hình | approval team leader | Tùy chỉnh Xboss | chưa lập |
| View approval await entries | luôn hiện | - | Tùy chỉnh Xboss | chưa lập |

#### Submit
- Kích hoạt: nút Submit trên Yêu cầu phê duyệt
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Số lượng đính kèm < 1 hoặc không Yêu cầu người duyệt hoặc Tình trạng khác Mới. Thiếu thì hệ thống báo "You have to attach at lease one document." (nếu yêu cầu tài liệu) hoặc các thông báo liên quan đến quản lý và cấp bậc tùy thuộc vào loại yêu cầu.
- Các bước xử lý:
  1. Kiểm tra loại yêu cầu để yêu cầu dữ liệu bắt buộc:
     - Nếu là loại bảo trì (maintenance_type): yêu cầu thiết bị không được trống.
     - Nếu là loại cấp phát thiết bị (equipment_allocation): yêu cầu danh mục thiết bị không được trống.
     - Nếu là loại trả thiết bị (equipment_return): yêu cầu thiết bị trả không được trống, phải được cấp phát cho nhân viên và phải là nhân viên liên quan.
     - Nếu là loại yêu cầu vật tư (material_requisition): yêu cầu dòng sản phẩm không được trống.
     - Nếu là loại lập kế hoạch chuyên cần (attendance_planning): yêu cầu danh sách lập kế hoạch chuyên cần thủ công không được trống.
  2. Kiểm tra quyền quản lý:
     - Nếu yêu cầu quản lý trực tiếp: kiểm tra quản lý có trong danh sách người phê duyệt không.
     - Nếu yêu cầu quản lý bộ phận: kiểm tra quản lý bộ phận có trong danh sách người phê duyệt không.
     - Nếu yêu cầu quản lý cấp cao: kiểm tra quản lý cấp cao có trong danh sách người phê duyệt không.
  3. Kiểm tra số lượng phê duyệt tối thiểu: kiểm tra tổng số lượt phê duyệt có trong danh sách có đủ so với cấu hình tối thiểu không.
  4. Kiểm tra tài liệu đính kèm: nếu yêu cầu tài liệu thì phải có ít nhất một tài liệu đính kèm.
  5. Xác nhận yêu cầu: chuyển trạng thái sang Đã Trình.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: Tình trạng đổi thành Đã Trình; sinh chứng từ ở trạng thái Đã Trình; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Cancel trên Yêu cầu phê duyệt
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Tình trạng thuộc [Mới, Đã hủy, Hoàn thành] hoặc không Tình trạng tôi phê duyệt và không Có quyền can thiệp vào đề nghị. Nếu không thỏa mãn hệ thống báo "Only requests that are not done can be canceled."
- Các bước xử lý:
  1. Kiểm tra nếu có yêu cầu nào ở trạng thái Hoàn thành thì dừng xử lý và báo lỗi.
  2. Xóa các hoạt động phê duyệt của người dùng hiện tại.
  3. Cập nhật trạng thái của các người phê duyệt thành Đã hủy.
  4. Xóa bỏ người phê duyệt bắt buộc và ngày hoàn thành.
  5. Nếu loại yêu cầu là chấm công, hệ thống lọc các dòng chưa có phê duyệt ngoại lệ và có liên kết với chấm công để thực hiện hủy.
  6. Nếu loại yêu cầu là chuyến công tác, hệ thống gửi thông báo cảnh báo đến yêu cầu chuyến công tác liên quan.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trạng thái chuyển sang Đã hủy; sinh chứng từ ở trạng thái Đã hủy; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: gửi thông báo cảnh báo cho yêu cầu chuyến công tác nếu có
- Hoàn tác: không hoàn tác được

#### Mark as Done
- Kích hoạt: nút Mark as Done trên Yêu cầu phê duyệt
- Ai được chạy: Officer. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Tình trạng khác Được phê duyệt.
- Các bước xử lý:
  1. Hệ thống kiểm tra các yêu cầu xe liên quan đến yêu cầu phê duyệt này.
  2. Nếu yêu cầu xe có trạng thái là Mới, hệ thống báo "Please Confirm or Cancel Vehicle Request %(request_name)s."
  3. Nếu yêu cầu xe có trạng thái là Đã Xác nhận, hệ thống thực hiện hành động hoàn thành cho yêu cầu xe đó.
  4. Hệ thống cập nhật trường Ngày hoàn thành bằng thời điểm hiện tại.
- Dữ liệu tự lấy: Ngày hoàn thành lấy từ thời điểm hiện tại
- Kết quả: Tình trạng chuyển sang Hoàn thành; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Refuse trên Yêu cầu phê duyệt
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Tình trạng thuộc [Được phê duyệt, Bị từ chối, Đã hủy] hoặc Tình trạng tôi phê duyệt khác Chờ duyệt.
- Các bước xử lý:
  1. Hệ thống xác định người phê duyệt dựa trên người dùng hiện tại.
  2. Hệ thống gọi hành vi từ chối kèm lý do.
  3. Nếu loại chứng từ là bảng chấm công, hệ thống lọc các dòng yêu cầu phê duyệt không có ngoại lệ trạng thái phê duyệt và có liên kết bảng chấm công.
  4. Hệ thống thực hiện từ chối cho các dòng này với quyền hệ thống và bỏ qua ngoại lệ trạng thái phê duyệt.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]; sinh chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Approve trên Yêu cầu phê duyệt
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Tình trạng thuộc [Được phê duyệt, Bị từ chối, Đã hủy] hoặc Tình trạng tôi phê duyệt khác Chờ duyệt, hoặc Số lượng đính kèm < 1
- Các bước xử lý:
  1. Kiểm tra quyền phê duyệt: Hệ thống kiểm tra nếu có bất kỳ phê duyệt nào trong chuỗi phê duyệt tuần tự đang ở trạng thái Chờ duyệt thì báo lỗi "You cannot approve before the previous approver."
  2. Xác định người phê duyệt: Nếu không truyền đối tượng người phê duyệt, hệ thống lấy người phê duyệt từ danh sách người phê duyệt có ID người dùng trùng với người dùng hiện tại.
  3. Cập nhật trạng thái người phê duyệt: Cập nhật trạng thái của người phê duyệt được chọn thành Được phê duyệt.
  4. Cập nhật người phê duyệt tiếp theo: Hệ thống cập nhật người phê duyệt tiếp theo sang trạng thái Đã Trình, chỉ cập nhật cho người phê duyệt kế tiếp trong chuỗi.
  5. Gửi thông báo hoạt động: Hệ thống thực hiện hành động phản hồi cho các hoạt động phê duyệt của người dùng.
  6. Kiểm tra và tạo phiếu chi phí chuyến công tác: Nếu loại yêu cầu là chuyến công tác và chưa có yêu cầu chuyến công tác liên kết, hệ thống kiểm tra trạng thái hiện tại, nếu là Được phê duyệt thì thực hiện tạo phiếu chi phí chuyến công tác.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: Trạng thái của người phê duyệt đổi thành Được phê duyệt; sinh phiếu chi phí chuyến công tác ở trạng thái chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: ghi chatter
- Hoàn tác: không hoàn tác được

#### Go to Equipment Allocation
- Kích hoạt: nút Go to Equipment Allocation trên Yêu cầu phê duyệt
- Ai được chạy: equipment manager. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Tình trạng khác Được phê duyệt hoặc Kiểu khác equipment_return. Thiếu thì hệ thống báo "The equipment to be returned is not allocated to related employee!"
- Các bước xử lý:
  1. Hệ thống kiểm tra thiết bị trả lại có thuộc quyền phân bổ của nhân viên liên quan hay không.
  2. Hệ thống mở cửa sổ hiển thị thông tin phân bổ thiết bị.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: không có
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Undo
- Kích hoạt: nút Undo trên Yêu cầu phê duyệt
- Ai được chạy: Officer. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Tình trạng khác Hoàn thành.
- Các bước xử lý:
  1. Kiểm tra quyền của người dùng thuộc nhóm phê duyệt.
  2. Thiết lập trường Ngày hoàn thành về giá trị trống.
- Dữ liệu tự lấy: -
- Kết quả: trường Ngày hoàn thành đổi giá trị; không sinh chứng từ; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Force Approval
- Kích hoạt: nút Force Approval trên Yêu cầu phê duyệt
- Ai được chạy: Officer. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Tình trạng Đã Trình. Thiếu thì hệ thống báo "You can only force approve requests that are in 'Submitted' status."
- Các bước xử lý:
  1. Hệ thống kiểm tra người dùng có thuộc nhóm quyền Officer hay không. Nếu không thuộc nhóm, hệ thống báo "Only users who are members of the group `[?]` can force approval. Please contact your administrator."
  2. Hệ thống kiểm tra yêu cầu có ở trạng thái Đã Trình hay không.
  3. Hệ thống mở cửa sổ xác nhận Force Approval với các thông tin mặc định là ID của yêu cầu và loại là force.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]; sinh chứng từ ở trạng thái chưa xác định [?]; bút toán Nợ/Có theo ghi theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Các nút dưới đây chưa lập phiếu (vượt giới hạn số phiếu của lần chạy): Back To New, Choose Available Timesheets, Clear Timesheets, Create Material Requisition, Draft, Employees Recruited, Timesheets, View approval await entries, Withdraw, action_get_attachment_view, action_view_equipment_request, action_view_maintenance_request, action_view_material_requisition, action_view_trip_request, action_view_vehicle_request.

## Công thức tính

không có

## Wizard

Mức tin cậy: [Code]

Mở từ nút Trình Xác nhận Phê duyệt trên chứng từ Yêu cầu phê duyệt.

Người dùng cần chọn một bản ghi Yêu cầu phê duyệt trước khi mở wizard.

Các trường nhập và mặc định:
- Kiểu: Luôn bắt buộc. Giá trị mặc định là -.
- Đề nghị: Không bắt buộc. Giá trị mặc định là -.
- Người phê duyệt: Không bắt buộc. Giá trị mặc định là -.
- Lý do: Luôn bắt buộc. Giá trị mặc định là -.

Kết quả:
- Nếu chọn Kiểu là force, hệ thống thực hiện hành động phê duyệt bắt buộc với lý do được nhập.
- Nếu chọn Kiểu là refuse, hệ thống thực hiện hành động từ chối với lý do được nhập.
- Việc xử lý thành công hay thất bại phụ thuộc vào logic của hành động phê duyệt/từ chối trên bản ghi gốc.

Hệ thống cho phép hủy wizard.

Giới hạn số bản ghi khi xử lý hàng loạt chưa xác định [?].

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Ngày bắt đầu, Ngày kết thúc | "The start date must be earlier than the end date." | [?] |
| Lưu thay đổi Yêu cầu người duyệt | "You cannot assign the same approver multiple times on the same request." | [?] |
| Lưu | "You can only delete records which are in new status." | [?] |
| Lưu thay đổi Vị trí cần tuyển, Tình trạng | "An existing request for this job position already exists" | [?] |
| Lưu thay đổi Kiểu phê duyệt, Approval request line ids | "You can not create Timesheet Approval Request while type of Approval Type is not Timesheets" | [?] |
| Lưu thay đổi Approval request line ids, Kiểu phê duyệt | "You can not create Timesheet Approval Request for multiple employees at a time!" | [?] |
| Bấm nút Submit | "You have to add at least %s approvers to confirm your request." | [?] |
| Bấm nút Submit | "You have to attach at lease one document." | [?] |
| Bấm nút Submit | "This request needs to be approved by your manager. There is no manager linked to your employee profile." | [?] |
| Bấm nút Submit | "This request needs to be approved by your manager. There is no user linked to your manager." | [?] |
| Bấm nút Submit | "This request needs to be approved by your manager. Your manager is not in the approvers list." | [?] |
| Bấm nút Submit | "This request needs to be approved by the department manager. There is no manager linked to the department." | [?] |
| Bấm nút Submit | "This request needs to be approved by the department manager. There is no user linked to the department manager." | [?] |
| Bấm nút Submit | "This request needs to be approved by the department manager. The department manager is not in the approvers list." | [?] |
| Bấm nút Submit | "This request needs to be approved by the chief officer. There is no parent department linked to the department." | [?] |
| Bấm nút Submit | "This request needs to be approved by the chief officer. There is no manager linked to the parent department." | [?] |
| Bấm nút Submit | "This request needs to be approved by the chief officer. There is no user linked to the parent department manager." | [?] |
| Bấm nút Submit | "This request needs to be approved by the chief officer. The chief officer is not in the approvers list." | [?] |
| Bấm nút Submit | "Equipment cannot be empty!" | [?] |
| Bấm nút Submit | "Equipment Category cannot be empty!" | [?] |
| Bấm nút Submit | "Return Equipment cannot be empty!" | [?] |
| Bấm nút Submit | "The equipment to be returned is not allocated to any employee!" | [?] |
| Bấm nút Submit | "The equipment to be returned is not allocated to related employee!" | [?] |
| Bấm nút Submit | "Product cannot be empty!" | [?] |

## Sửa và xóa theo trạng thái

| Trường | Mới | Đã Trình | Được phê duyệt | Bị từ chối | Hoàn thành | Đã hủy |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Mã | Không sửa tay | Khóa | Khóa | Khóa | Khóa | Khóa |
| Chủ đề phê duyệt | Cho phép | Khóa | Khóa | Khóa | Khóa | Khóa |
| Kiểu phê duyệt | Cho phép | Khóa | Khóa | Khóa | Khóa | Khóa |
| Nhân viên | Cho phép | Khóa | Khóa | Khóa | Khóa | Khóa |
| Phòng ban | Cho phép | Khóa | Khóa | Khóa | Khóa | Khóa |
| Công ty | Không sửa tay | Không sửa tay | Không sửa tay | Không sửa tay | Không sửa tay | Không sửa tay |
| Tình trạng | Không sửa tay | Không sửa tay | Không sửa tay | Không sửa tay | Không sửa tay | Không sửa tay |
| Ngày hoàn thành | Không sửa tay | Không sửa tay | Không sửa tay | Không sửa tay | Không sửa tay | Không sửa tay |
| Người buộc phê duyệt | Không sửa tay | Không sửa tay | Không sửa tay | Không sửa tay | Không sửa tay | Không sửa tay |
| Lý do buộc phê duyệt | Cho phép | Khóa | Khóa | Khóa | Khóa | Khóa |
| Mô tả | Cho phép | Khóa | Khóa | Khóa | Khóa | Khóa |
| Ngày đề nghị | Cho phép | Khóa | Khóa | Khóa | Khóa | Khóa |
| Ngày bắt đầu | Cho phép | Khóa | Khóa | Khóa | Khóa | Khóa |
| Ngày kết thúc | Cho phép | Khóa | Khóa | Khóa | Khóa | Khóa |
| Số lượng | Cho phép | Khóa | Khóa | Khóa | Khóa | Khóa |
| Điểm đi | Cho phép | Khóa | Khóa | Khóa | Khóa | Khóa |
| Điểm đến | Cho phép | Khóa | Khóa | Khóa | Khóa | Khóa |
| Ngày xác nhận | Cho phép | Khóa | Khóa | Khóa | Khóa | Khóa |
| Liên hệ | Cho phép | Khóa | Khóa | Khóa | Khóa | Khóa |
| Số tiền | Cho phép | Khóa | Khóa | Khóa | Khóa | Khóa |
| Tiền tệ | Cho phép | Khóa | Khóa | Khóa | Khóa | Khóa |
| Số thứ tự/vị trí | Cho phép | Khóa | Khóa | Khóa | Khóa | Khóa |
| Số lượng (số đếm) | Cho phép | Khóa | Khóa | Khóa | Khóa | Khóa |
| Yêu cầu người duyệt | Cho phép | Khóa | Khóa | Khóa | Khóa | Khóa |
| Dòng sản phẩm | Cho phép | Khóa | Khóa | Khóa | Khóa | Khóa |
| Thiết bị | Cho phép | Khóa | Khóa | Khóa | Khóa | Khóa |
| Điện thoại | Cho phép | Khóa | Khóa | Khóa | Khóa | Khóa |
| Danh mục thiết bị | Cho phép | Khóa | Khóa | Khóa | Khóa | Khóa |
| Trả thiết bị | Cho phép | Khóa | Khóa | Khóa | Khóa | Khóa |
| Dòng yêu cầu chuyến đi | Cho phép | Khóa | Khóa | Khóa | Khóa | Khóa |
| Phòng ban có nhu cầu | Không sửa tay | Không sửa tay | Không sửa tay | Không sửa tay | Không sửa tay | Không sửa tay |
| Vị trí cần tuyển | Không sửa tay | Không sửa tay | Không sửa tay | Không sửa tay | Không sửa tay | Không sửa tay |
| SL cần tuyển | Không sửa tay | Không sửa tay | Không sửa tay | Không sửa tay | Không sửa tay | Không sửa tay |
| Ngày cần NV mới | Không sửa tay | Không sửa tay | Không sửa tay | Không sửa tay | Không sửa tay | Không sửa tay |
| Yêu cầu công việc | Cho phép | Cho phép | Cho phép | Cho phép | Khóa | Cho phép |
| Mô tả công việc | Cho phép | Cho phép | Cho phép | Cho phép | Khóa | Cho phép |
| Ứng viên | Không sửa tay | Không sửa tay | Không sửa tay | Không sửa tay | Không sửa tay | Không sửa tay |

Thêm và xóa
Người dùng có thể thêm mới hoặc chỉnh sửa dữ liệu khi Tình trạng là Mới.
Người dùng có thể thêm mới hoặc chỉnh sửa dữ liệu khi Tình trạng là Đã hủy.
Người dùng có thể thêm mới hoặc chỉnh sửa dữ liệu khi Tình trạng là Bị từ chối.
Người dùng có thể thêm mới hoặc chỉnh sửa dữ liệu khi Tình trạng là Được phê duyệt.
Người dùng có thể thêm mới hoặc chỉnh sửa dữ liệu khi Tình trạng là Hoàn thành.
Người dùng có thể thêm mới hoặc chỉnh sửa dữ liệu khi Tình trạng là Đã Trình.

Xóa chứng từ
Người dùng có thể xóa chứng từ khi Tình trạng là Mới.
Người dùng có thể xóa chứng từ khi Tình trạng là Đã Trình.
Người dùng có thể xóa chứng từ khi Tình trạng là Được phê duyệt.
Người dùng có thể xóa chứng từ khi Tình trạng là Bị từ chối.
Người dùng có thể xóa chứng từ khi Tình trạng là Hoàn thành.
Người dùng có thể xóa chứng từ khi Tình trạng là Đã hủy.

> **Lưu ý:** Hệ thống kiểm tra ngày bắt đầu phải trước ngày kết thúc.

> **Lưu ý:** Không thể gán cùng một người phê duyệt nhiều lần trên cùng một yêu cầu.

> **Lưu ý:** Không thể tạo Yêu cầu phê duyệt bảng công cho nhiều nhân viên cùng lúc.

> **Lưu ý:** Hệ thống kiểm tra sự tồn tại của yêu cầu cho vị trí công việc này.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Mức tin cậy: [UI]

### Tự động chạy và thông báo

Cron
Không có.

Hành động tự động
Hệ thống hỗ trợ hành động Mở yêu cầu phê duyệt của tôi trên danh sách hành động của Yêu cầu phê duyệt.

Email
Không có.

Việc cần làm
Hệ thống thực hiện hành động Mở yêu cầu phê duyệt của tôi khi người dùng chọn từ danh sách hành động.

Ghi theo dõi trên chứng từ
Hệ thống ghi theo dõi các thay đổi sau trên Yêu cầu phê duyệt:
* Chủ đề phê duyệt
* Kiểu phê duyệt
* Nhân viên
* Hạn chót
* Tình trạng
* Lý do buộc phê duyệt
* Lý do từ chối
* Nhân viên được tuyển
* SL cần tuyển
* Ngày cần NV mới

Điều kiện kích hoạt
Chưa xác định [?].

Bản ghi bị tác động
Yêu cầu phê duyệt.

Người nhận
Chưa xác định [?].

## Liên kết phân hệ khác

Mức tin cậy: [?]

### Liên kết phân hệ khác

Hệ thống chưa xác định các hành vi liên kết sang kế toán, kho, dự án hoặc lương khi thực hiện yêu cầu phê duyệt [?].

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| user | có | có | có | có |
| approval officer | có | có | có | có |
| approval admin | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Quyền truy cập mẫu dữ liệu được gộp qua các nhóm người dùng; các quy tắc toàn cục phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần một quy tắc thỏa mãn.
Hệ thống có trường công ty và quy tắc lọc theo công ty để đảm bảo người dùng chỉ thấy dữ liệu của công ty đang chọn. Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng.
Người dùng thuộc nhóm Nhân viên phê duyệt có quyền xem, tạo và chỉnh sửa yêu cầu phê duyệt, nhưng chỉ được xóa khi yêu cầu ở trạng thái hủy. Người dùng thuộc nhóm Quản trị viên phê duyệt có toàn quyền trên yêu cầu phê duyệt.
Người dùng thuộc nhóm Người dùng cơ bản chỉ có quyền xem các yêu cầu mà họ là chủ sở hữu hoặc là người theo dõi. Họ chỉ có quyền tạo và chỉnh sửa khi yêu cầu ở trạng thái mới.
Hệ thống hỗ trợ các chức năng chạy vượt phân quyền như xác nhận, phê duyệt, từ chối, rút lại, hủy và hoàn tất.
> **Lưu ý:** Các quyền cụ thể của từng vai trò đối với các chức năng này chưa xác định [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Attachments | Danh sách dòng con của chứng từ | tệp đính kèm |
| Yêu cầu người duyệt | Danh sách dòng con của chứng từ | Yêu cầu người duyệt |
| Dòng sản phẩm | Danh sách dòng con của chứng từ | Dòng sản phẩm |
| Yêu cầu bảo trì | Danh sách dòng con của chứng từ | Yêu cầu bảo trì |
| Yêu cầu đặt xe | Danh sách dòng con của chứng từ | Cấp xe |
| Yêu cầu cấp thiết bị | Danh sách dòng con của chứng từ | Yêu cầu cấp thiết bị |
| Đăng ký văn phòng phẩm | Danh sách dòng con của chứng từ | Đăng ký văn phòng phẩm |
| Dòng yêu cầu chuyến đi | Danh sách dòng con của chứng từ | Đề nghị phê duyệt tuyến bay |
| Ứng viên | Danh sách dòng con của chứng từ | Ứng viên |
| Nhân viên đã tuyển | Danh sách dòng con của chứng từ | - |
| Yêu cầu bổ sung chấm công theo lịch phân ca | Danh sách dòng con của chứng từ | - |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-HC-012 | Hệ thống kiểm tra quyền hạn của người dùng trước khi cho phép thực hiện hành động phê duyệt cưỡng ép. Người dùng không thuộc nhóm quyền phê duyệt thì không thể thực hiện hành động này. | Việc sử dụng tham chiếu cứng có thể gây khó khăn cho việc nâng cấp hoặc thay đổi cấu hình nhóm quyền trong tương lai. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/approval_request.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |
| HT-HC-013 | Hệ thống kiểm tra quyền hạn của người dùng dựa trên nhóm quyền hạn của Cán bộ phê duyệt trước khi cho phép thực hiện hành động đặt trạng thái không hoàn thành. Việc sử dụng tham chiếu cứng đến nhóm quyền hạn này đảm bảo tính nhất quán trong việc kiểm tra quyền hạn. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/approval_request.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì logic kiểm tra quyền hạn đúng với mục tiêu nghiệp vụ. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/hanh_chinh/approval_request.md](../../_tech/hanh_chinh/approval_request.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
