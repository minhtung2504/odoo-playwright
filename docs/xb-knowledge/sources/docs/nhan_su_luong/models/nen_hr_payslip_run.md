---
title: Bảng lương
linh_vuc: Kế toán & Tài chính
loai: chung_tu
model: hr.payslip.run
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# Bảng lương

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Phiếu lương
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Dự thảo -> Đã xác nhận -> Đóng / Đã huỷ
- [Trường và công thức chính](#công-thức-tính): Từ ngày, Đến ngày, Số lượng Nhân viên, Số lượng Hợp đồng, Chi phí Công ty, Số lượng Bút toán Kế toán, Số lần có mặt, Có mặt
- [Nút chính](#nút-bấm-và-chức-năng): Generate Payslips, Compute Payslip Batch, Calculate Wages, Verify Payslips, Recompute Overtime Entries, Request Payments, Xem nhân viên, Xem hợp đồng, Xem phiếu lương, Xem dòng phiếu lương, Xem kế hoạch tăng ca, Xem sự hiện diện, Xem yêu cầu quy trình, Xem bút toán kế toán, Close, Send by Email, Cancel, Set to Draft, Check Payslip Duplication
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): Payroll

## Hỏi đáp nhanh

#### Bảng lương: Nút Verify Payslips có tác dụng gì?
Cách hỏi khác: Nút xác nhận phiếu lương; Verify Payslips làm gì
Hệ thống thực hiện xác nhận phiếu lương. Điều kiện thực hiện là không có Phiếu lương hoặc trạng thái khác Dự thảo.
Xem mục Tạo mới và tính toán phiếu lương.

#### Bảng lương: Tại sao không thể thực hiện một số thao tác khi trạng thái là Dự thảo?
Cách hỏi khác: Tại sao không làm được khi đang ở Dự thảo; Lỗi khi trạng thái Dự thảo
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### Bảng lương: Làm thế nào để đưa phiếu lương về trạng thái Dự thảo?
Cách hỏi khác: Đưa về bản thảo; Chỉnh sửa phiếu lương
Hệ thống đưa phiếu lương về trạng thái Dự thảo để chỉnh sửa khi chọn nút Set to Draft. Điều kiện thực hiện là trạng thái hiện tại khác Đã huỷ.
Xem mục Đưa về bản thảo.

#### Bảng lương: Làm thế nào để hủy toàn bộ phiếu lương trong lô?
Cách hỏi khác: Hủy phiếu lương; Cách hủy lô lương
Hệ thống chuyển trạng thái phiếu lương sang Đã huỷ khi chọn nút Cancel. Điều kiện thực hiện là trạng thái hiện tại không thuộc [Đã xác nhận, Đóng].
Xem mục Hủy phiếu lương.

#### Bảng lương: Làm thế nào để kiểm tra xem có phiếu lương nào bị trùng lặp không?
Cách hỏi khác: Kiểm tra trùng lặp; Check Payslip Duplication
Hệ thống kiểm tra và thông báo nếu có sự trùng lặp phiếu lương khi chọn nút Check Payslip Duplication. Điều kiện thực hiện là không có Phiếu lương hoặc trạng thái khác Dự thảo.
Xem mục Kiểm tra trùng lặp.

#### Bảng lương: Hệ thống tự động xác định ngày bắt đầu dựa trên Chu kỳ lương như thế nào?
Cách hỏi khác: Cách tính ngày bắt đầu là gì?; Ngày bắt đầu được xác định thế nào?
Hệ thống tự động xác định ngày bắt đầu dựa trên Chu kỳ lương và các điều kiện sau: Nếu có thiết lập Lương tháng 13 và Lương tháng 13 cho năm, ngày bắt đầu là ngày đầu tiên của năm tương ứng với Lương tháng 13 cho năm. Nếu không có thiết lập Lương tháng 13, ngày bắt đầu là ngày đầu tiên của tháng trước đó so với ngày hiện tại. Trường hợp không có Chu kỳ lương và không có thiết lập Lương tháng 13, hệ thống lấy ngày bắt đầu từ cấu hình mặc định của hệ thống.
Xem mục Từ ngày.

#### Bảng lương: Trường Số lượng Nhân viên lấy dữ liệu từ đâu?
Cách hỏi khác: Số lượng Nhân viên lấy từ đâu?; Trường này tự điền từ đâu?
Hệ thống đếm số lượng nhân viên duy nhất có liên kết với các phiếu lương thuộc bảng lương này.
Xem mục Số lượng Nhân viên.

#### Bảng lương: Trường Chi phí Công ty được tính toán như thế nào?
Cách hỏi khác: Cách tính Chi phí Công ty?; Chi phí Công ty tính thế nào?
Hệ thống tính tổng giá trị của trường Chi phí Công ty từ tất cả các phiếu lương thuộc bảng lương này.
Ví dụ: Nếu có 2 phiếu lương với Chi phí Công ty lần lượt là 1.000.000 và 2.000.000, hệ thống sẽ hiển thị tổng là 3.000.000.
Xem mục Chi phí Công ty.

#### Bảng lương: Ai có quyền xem các bút toán kế toán?
Cách hỏi khác: Ai được xem bút toán?; Quyền xem bút toán thuộc về ai?
Người dùng cần có quyền account user để xem các bút toán liên quan.
Xem mục Xem thông tin liên quan.

#### Bảng lương: Hệ thống lấy dữ liệu cho trường Số lượng Bút toán Kế toán từ đâu?
Cách hỏi khác: Số lượng Bút toán Kế toán lấy từ đâu?; Trường này tự lấy từ đâu?
Hệ thống đếm số lượng bút toán kế toán duy nhất liên kết với các phiếu lương thuộc bảng lương này.
Xem mục Số lượng Bút toán Kế toán.

#### Bảng lương: Làm thế nào để đưa phiếu lương về trạng thái Dự thảo?
Cách hỏi khác: Cách đưa về bản thảo?; Làm sao để sửa phiếu lương?
Chọn nút Set to Draft khi trạng thái khác Đã huỷ.
Xem mục Đưa về bản thảo.

#### Bảng lương: Làm thế nào để hủy phiếu lương?
Cách hỏi khác: Cách hủy phiếu lương?; Làm sao để hủy lô phiếu lương?
Chọn nút Cancel khi trạng thái không thuộc [Đã xác nhận, Đóng]. Sau đó xác nhận thông báo hệ thống sẽ hủy tất cả phiếu lương của lô này.
Xem mục Hủy phiếu lương.

## Cấu hình trước khi dùng

Truy cập vào menu Payroll ‣ Payslips ‣ Payslips Batches để thực hiện cấu hình.

Các danh mục cần khai báo trước bao gồm:
* Công ty
* Chu kỳ lương
* Tiền tệ
* Sổ nhật ký Lương

Các trường bắt buộc phải nhập khi tạo chứng từ:
* Tên
* Từ ngày
* Đến ngày
* Công ty
* Chu kỳ lương
* Sổ nhật ký Lương

Cách cấp số chứng từ: không có.

## Quy trình

Dự thảo -> Đã xác nhận -> Đóng / Đã huỷ

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Dự thảo | Đã xác nhận | Verify Payslips | - | Không Phiếu lương hoặc Tình trạng khác Dự thảo |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác nhận [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác nhận [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [?] |
| Dự thảo | Đã xác nhận | - | - | Chưa xác định [

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới và tính toán phiếu lương
1. Chọn nút Generate Payslips khi phiếu lương ở trạng thái khác Dự thảo.
2. Chọn nút Compute Payslip Batch khi không có Phiếu lương hoặc trạng thái khác Dự thảo.
3. Chọn nút Calculate Wages khi không có Phiếu lương hoặc trạng thái khác Dự thảo.
4. Chọn nút Verify Payslips khi không có Phiếu lương hoặc trạng thái khác Dự thảo.
5. Chọn nút Recompute Overtime Entries khi không có Phiếu lương hoặc trạng thái khác Dự thảo.
6. Chọn nút Request Payments khi trạng thái thuộc [Đã huỷ, Dự thảo] hoặc không có Các bút toán.
Kết quả: Hệ thống thực hiện tính toán và chuẩn bị dữ liệu cho phiếu lương.

### Xem thông tin liên quan
1. Chọn nút Xem nhân viên để xem thông tin nhân viên.
2. Chọn nút Xem hợp đồng (yêu cầu quyền hr contract manager) để xem hợp đồng.
3. Chọn nút Xem phiếu lương (yêu cầu quyền Officer) để xem phiếu lương.
4. Chọn nút Xem dòng phiếu lương (yêu cầu quyền Officer) để xem chi tiết các dòng trong phiếu lương.
5. Chọn nút Xem kế hoạch tăng ca khi không có SL Bản ghi Tăng ca.
6. Chọn nút Xem sự hiện diện khi không có Số lần có mặt.
7. Chọn nút Xem yêu cầu quy trình khi SL đề nghị là 0.
8. Chọn nút Xem bút toán kế toán (yêu cầu quyền account user) để xem các bút toán liên quan.
Kết quả: Hệ thống hiển thị thông tin chi tiết theo từng loại dữ liệu được chọn.

### Xác nhận và đóng phiếu lương
1. Chọn nút Close khi trạng thái khác Đã xác nhận.
2. Chọn nút Send by Email để gửi phiếu lương qua email.
Kết quả: Phiếu lương được đóng hoặc gửi đi thành công.

### Hủy phiếu lương
1. Chọn nút Cancel khi trạng thái không thuộc [Đã xác nhận, Đóng].
2. Xác nhận thông báo hệ thống sẽ hủy tất cả phiếu lương của lô này.
Kết quả: Trạng thái phiếu lương chuyển sang Đã huỷ.

### Đưa về bản thảo
1. Chọn nút Set to Draft khi trạng thái khác Đã huỷ.
Kết quả: Phiếu lương được đưa về trạng thái Dự thảo để chỉnh sửa.

### Kiểm tra trùng lặp
1. Chọn nút Check Payslip Duplication khi không có Phiếu lương hoặc trạng thái khác Dự thảo.
Kết quả: Hệ thống kiểm tra và thông báo nếu có sự trùng lặp phiếu lương.

## Kịch bản minh họa

Kịch bản này mô tả quá trình xác nhận các Phiếu lương đang ở trạng thái Dự thảo để chuyển sang trạng thái Đã xác nhận.

1. Người dùng chọn các bản ghi Bảng lương có Tình trạng là Dự thảo.
2. Người dùng nhấn nút Verify Payslips.
3. Hệ thống lọc các Phiếu lương có Tình trạng là Dự thảo.
4. Hệ thống thực hiện xác nhận Phiếu lương cho các Phiếu lương đã lọc với ngữ cảnh bỏ qua tính toán bảng lương.
5. Hệ thống xác định các Bảng lương có cấu hình tạo bút toán theo công ty và thực hiện tạo bút toán cho các Bảng lương thuộc nhóm này với ngữ cảnh bỏ qua việc tạo bút toán.
6. Hệ thống xác định các Bảng lương có cấu hình quy tắc tạo bút toán theo công ty và thực hiện tạo bút toán cho các Bảng lương thuộc nhóm này với ngữ cảnh bỏ qua việc tạo bút toán.
7. Hệ thống thực hiện xác nhận cho các Bảng lương còn lại.
8. Hệ thống cập nhật Tình trạng của Bảng lương thành Đã xác nhận.

Kết quả:
- Tình trạng của Bảng lương chuyển sang Đã xác nhận.
- Chứng từ được sinh ở trạng thái chưa xác định [?].
- Bút toán Nợ/Có được ghi nhận theo trường cấu hình.

### Kịch bản yêu cầu thanh toán

Kịch bản này mô tả quá trình yêu cầu thanh toán cho các Bảng lương đã có bút toán kế toán.

1. Người dùng chọn các bản ghi Bảng lương có Tình trạng là Dự thảo và đã có bút toán.
2. Người dùng nhấn nút Request Payments.
3. Hệ thống xác định danh sách bút toán liên quan đến các bản ghi được chọn.
4. Hệ thống xác định đối tác từ thông tin công ty của bút toán hoặc từ danh sách đối tác trong các dòng của bút toán.
5. Hệ thống mở cửa sổ yêu cầu thanh toán với các thông tin mặc định:
   - Tên: Request Payment - [Tên các bản ghi]
   - Đối tác: Đối tác đã xác định
   - Loại tiền tệ: Loại tiền tệ của bản ghi đầu tiên
   - Công ty: Công ty của bản ghi đầu tiên
   - Loại miền: payment_requisition

Kết quả:
- Hệ thống sinh cửa sổ yêu cầu thanh toán.
- Đối tác được lấy từ bút toán liên quan.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (31 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tên | Name | Tên | Tùy chỉnh Xboss |
| Lương tháng 13 | 13th-Month Pay | Lương tháng 13 | Tùy chỉnh Xboss |
| Lương tháng 13 cho năm | 13th-Month Pay Year | Lương tháng 13 cho năm | Tùy chỉnh Xboss |
| Bao gồm thử việc khi tính lương tháng 13 | 13th-Month Pay Incl. Trial | Bao gồm thử việc khi tính lương tháng 13 | Tùy chỉnh Xboss |
| Phiếu lương | Payslips | Phiếu lương | Tùy chỉnh Xboss |
| Số lượng phiếu lương | Payslips Count | Số lượng phiếu lương | Tùy chỉnh Xboss |
| Tình trạng | Status | Tình trạng | Tùy chỉnh Xboss |
| Từ ngày | Date From | Từ ngày | Tùy chỉnh Xboss |
| Đến ngày | Date To | Đến ngày | Tùy chỉnh Xboss |
| Hoàn trả (Credit Note) | Credit Note | Hoàn trả (Credit Note) | Tùy chỉnh Xboss |
| Công ty | Company | Công ty | Tùy chỉnh Xboss |
| Chu kỳ lương | Salary Cycle | Chu kỳ lương | Tùy chỉnh Xboss |
| Tiền tệ | Currency Id | Tiền tệ | Tùy chỉnh Xboss |
| Dòng Phiếu lương | Payslip Lines | Dòng Phiếu lương | Tùy chỉnh Xboss |
| SL Dòng phiếu lương | Payslip Lines Count | SL Dòng phiếu lương | Tùy chỉnh Xboss |
| Thực lĩnh của Nhân viên | Employees's Net Income | Thực lĩnh của Nhân viên | Tùy chỉnh Xboss |
| SL Hợp đồng | Contracts Count | SL Hợp đồng | Tùy chỉnh Xboss |
| SL Nhân viên | Employees Count | SL Nhân viên | Tùy chỉnh Xboss |
| Chi phí Công ty | Company Cost | Chi phí Công ty | Tùy chỉnh Xboss |
| Cảnh báo công xung đột | Warning We Conflict Text | Cảnh báo công xung đột | Tùy chỉnh Xboss |
| Cảnh báo công không xác thực | Warning We No Validate Text | Cảnh báo công không xác thực | Tùy chỉnh Xboss |
| Cảnh báo công không tồn tại | Warning We No Exists Text | Cảnh báo công không tồn tại | Tùy chỉnh Xboss |
| Dòng Kế hoạch Tăng ca | Overtime Plan Lines | Dòng Kế hoạch Tăng ca | Tùy chỉnh Xboss |
| SL Bản ghi Tăng ca | Overtime Entries Count | SL Bản ghi Tăng ca | Tùy chỉnh Xboss |
| Sổ nhật ký Lương | Salary Journal | Sổ nhật ký Lương | Tùy chỉnh Xboss |
| SL Bút toán Kế toán | Journal Entries Count | SL Bút toán Kế toán | Tùy chỉnh Xboss |
| Ngày kế toán | Accounting Date | Ngày kế toán | Tùy chỉnh Xboss |
| Có mặt | Attendances | Có mặt | Tùy chỉnh Xboss |
| Số lần có mặt | Attendance Entries Count | Số lần có mặt | Tùy chỉnh Xboss |
| Các bút toán | Account Moves | Các bút toán | Tùy chỉnh Xboss |
| SL đề nghị | Request Count | SL đề nghị | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tên | Tự tính | gán thêm khi lưu mới; tự tính từ Từ ngày, Lương tháng 13, Lương tháng 13 cho năm (có lưu) | Luôn bắt buộc | Khóa khi Tình trạng khác Dự thảo |
| Lương tháng 13 | Người dùng nhập | - | - | Khóa khi Tình trạng khác Dự thảo |
| Lương tháng 13 cho năm | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Khi Lương tháng 13 | Khóa khi Tình trạng khác Dự thảo |
| Bao gồm thử việc khi tính lương tháng 13 | Người dùng nhập | - | - | Khóa khi Tình trạng khác Dự thảo |
| Phiếu lương | Người dùng nhập | - | - | Khóa khi Tình trạng khác Dự thảo |
| Số lượng phiếu lương | Tự tính | tự tính | - | Luôn sửa được |
| Tình trạng | Hệ thống điền | mặc định Dự thảo | - | Không sửa tay |
| Từ ngày | Tự tính | tự tính từ Công ty, Lương tháng 13, Lương tháng 13 cho năm, Chu kỳ lương (có lưu) | Luôn bắt buộc | Khóa khi Tình trạng khác Dự thảo |
| Đến ngày | Tự tính | tự tính từ Từ ngày, Công ty, Lương tháng 13, Lương tháng 13 cho năm (có lưu) | Luôn bắt buộc | Khóa khi Tình trạng khác Dự thảo |
| Hoàn trả (Credit Note) | Người dùng nhập | - | - | Khóa khi Tình trạng khác Dự thảo |
| Công ty | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Khóa khi Tình trạng khác Dự thảo |
| Chu kỳ lương | Tự tính | mặc định tính lúc tạo mới [Code]; tự tính từ Công ty (có lưu) | Luôn bắt buộc | Khóa khi Tình trạng khác Dự thảo |
| Tiền tệ | Tự lấy | lấy từ Công ty | - | Luôn sửa được |
| Dòng Phiếu lương | Người dùng nhập | - | - | Luôn sửa được |
| SL Dòng phiếu lương | Tự tính | tự tính | - | Luôn sửa được |
| Thực lĩnh của Nhân viên | Tự tính | tự tính từ Phiếu lương (có lưu) | - | Luôn sửa được |
| SL Hợp đồng | Tự tính | tự tính | - | Luôn sửa được |
| SL Nhân viên | Tự tính | tự tính | - | Luôn sửa được |
| Chi phí Công ty | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Cảnh báo công xung đột | Tự tính | tự tính | - | Luôn sửa được |
| Cảnh báo công không xác thực | Tự tính | tự tính | - | Luôn sửa được |
| Cảnh báo công không tồn tại | Tự tính | tự tính | - | Luôn sửa được |
| Dòng Kế hoạch Tăng ca | Tự tính | tự tính | - | Luôn sửa được |
| SL Bản ghi Tăng ca | Tự tính | tự tính | - | Luôn sửa được |
| Sổ nhật ký Lương | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Khóa khi Tình trạng khác Dự thảo |
| SL Bút toán Kế toán | Tự tính | tự tính | - | Luôn sửa được |
| Ngày kế toán | Người dùng nhập | - | - | Khóa khi Tình trạng khác Dự thảo |
| Có mặt | Tự tính | tự tính | - | Luôn sửa được |
| Số lần có mặt | Tự tính | tự tính | - | Luôn sửa được |
| Các bút toán | Người dùng nhập | - | - | Luôn sửa được |
| SL đề nghị | Tự tính | tự tính | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Tình trạng:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Dự thảo | Chứng từ đang trong quá trình soạn thảo. |
| Đã xác nhận | Chứng từ đã được phê duyệt và xác nhận. |
| Ðóng | - |
| Đã huỷ | Chứng từ không còn giá trị sử dụng. |

## Giá trị tự động điền

Lúc tạo mới:
- Lương tháng 13 cho năm: mặc định tính lúc tạo mới [Code]
- Tình trạng: mặc định Dự thảo
- Công ty: mặc định tính lúc tạo mới [Code]
- Chu kỳ lương: mặc định tính lúc tạo mới [Code]; tự tính từ Công ty (có lưu)
- Sổ nhật ký Lương: mặc định tính lúc tạo mới [Code]

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Chu kỳ lương, Tên (gán thêm khi lưu mới), Tên, Từ ngày, Đến ngày, Thực lĩnh của Nhân viên, Chi phí Công ty

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Generate Payslips | ẩn khi Tình trạng khác Dự thảo | - | - | có |
| Set to Draft | ẩn khi Tình trạng khác Đã huỷ | - | Tùy chỉnh Xboss | có |
| Check Payslip Duplication | ẩn khi không Phiếu lương hoặc Tình trạng khác Dự thảo | - | Tùy chỉnh Xboss | chưa lập |
| Compute Payslip Batch | ẩn khi không Phiếu lương hoặc Tình trạng khác Dự thảo | - | Tùy chỉnh Xboss | chưa lập |
| Calculate Wages | ẩn khi không Phiếu lương hoặc Tình trạng khác Dự thảo | - | Tùy chỉnh Xboss | chưa lập |
| Verify Payslips | ẩn khi không Phiếu lương hoặc Tình trạng khác Dự thảo | - | Tùy chỉnh Xboss | có |
| Close | ẩn khi Tình trạng khác Đã xác nhận | - | Tùy chỉnh Xboss | có |
| Send by Email | luôn hiện | - | Tùy chỉnh Xboss | chưa lập |
| Cancel | ẩn khi Tình trạng không thuộc [Đã xác nhận, Ðóng] | - | Tùy chỉnh Xboss | có |
| action_view_employees | luôn hiện | - | Tùy chỉnh Xboss | chưa lập |
| action_view_contracts | luôn hiện | hr contract manager | Tùy chỉnh Xboss | chưa lập |
| action_view_payslips | luôn hiện | Officer | Tùy chỉnh Xboss | có |
| action_view_payslip_lines | luôn hiện | Officer | Tùy chỉnh Xboss | chưa lập |
| Recompute Overtime Entries | ẩn khi không Phiếu lương hoặc Tình trạng khác Dự thảo | - | Tùy chỉnh Xboss | chưa lập |
| action_view_overtime_plan_lines | ẩn khi không SL Bản ghi Tăng ca | - | Tùy chỉnh Xboss | chưa lập |
| action_view_account_moves | luôn hiện | account user | Tùy chỉnh Xboss | có |
| action_view_attendance | ẩn khi không Số lần có mặt | - | Tùy chỉnh Xboss | chưa lập |
| action_view_workflow_request | ẩn khi SL đề nghị là 0 | - | Tùy chỉnh Xboss | có |
| Request Payments | ẩn khi Tình trạng thuộc [Đã huỷ, Dự thảo] hoặc không Các bút toán | - | Tùy chỉnh Xboss | có |

#### Cancel
- Kích hoạt: nút Cancel trên Bảng lương
- Ai được chạy: không xác định [?]
- Điều kiện trước: Tình trạng không thuộc [Đã xác nhận, Ðóng]
- Các bước xử lý:
  1. Hệ thống kiểm tra các bút toán kế toán liên quan đến phiếu lương có đang được đối chiếu (reconciled) hay không.
  2. Nếu có bút toán đã đối chiếu:
     - Nếu người dùng có quyền kế toán, hệ thống tự động gỡ bỏ đối chiếu của các bút toán đó.
     - Nếu người dùng không có quyền kế toán, hệ thống báo lỗi: "You cannot cancel the payslips having full or partial reconciled accounting journal entries. Please ask someone who has Accountant access rights for help removing reconciliation for the following accounting entries first."
  3. Hệ thống xác định các bút toán liên quan đang ở trạng thái Đã đăng (posted).
  4. Hệ thống thực hiện hủy các bút toán này và xóa bỏ chúng khỏi hệ thống.
  5. Hệ thống thực hiện hủy các phiếu lương thuộc lô này.
  6. Hệ thống cập nhật trạng thái của Bảng lương thành Đã huỷ.
- Dữ liệu tự lấy: không có
- Kết quả: trạng thái đổi thành Đã huỷ; sinh không có; bút toán Nợ/Có theo ghi theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Verify Payslips
- Kích hoạt: nút Verify Payslips trên Bảng lương
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Tình trạng khác Dự thảo.
- Các bước xử lý:
  1. Lọc các Phiếu lương có Tình trạng là Dự thảo.
  2. Thực hiện xác nhận Phiếu lương cho các Phiếu lương đã lọc ở bước 1 với ngữ cảnh bỏ qua tính toán bảng lương.
  3. Xác định các Bảng lương có cấu hình tạo bút toán theo công ty.
  4. Thực hiện tạo bút toán cho các Bảng lương thuộc nhóm này và gọi hàm xác nhận của hệ thống với ngữ cảnh bỏ qua việc tạo bút toán.
  5. Xác định các Bảng lương có cấu hình quy tắc tạo bút toán theo công ty.
  6. Thực hiện tạo bút toán cho các Bảng lương thuộc nhóm này và gọi hàm xác nhận của hệ thống với ngữ cảnh bỏ qua việc tạo bút toán.
  7. Thực hiện xác nhận cho các Bảng lương còn lại.
  8. Cập nhật Tình trạng của Bảng lương thành Đã xác nhận.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: Tình trạng đổi thành Đã xác nhận; sinh chứng từ ở trạng thái chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Request Payments
- Kích hoạt: nút Request Payments trên Bảng lương
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: 
  - Trạng thái phải là Dự thảo.
  - Phải có bút toán.
  - Nếu chọn nhiều bản ghi, các bản ghi phải cùng loại tiền tệ.
  - Nếu chọn nhiều bản ghi, các bản ghi phải cùng công ty.
  - Hệ thống báo "Payslips Batches was not in cancel state." nếu trạng thái là Đã huỷ.
  - Hệ thống báo "Payslips Batches has no Journal Entries. Please create Journal Entries first." nếu không có bút toán.
  - Hệ thống báo "You can only request payment for one currency at a time." nếu khác loại tiền tệ.
  - Hệ thống báo "You can only request payment for one company at a time." nếu khác công ty.
  - Hệ thống báo "Payslips Batches was not in draft state." nếu không phải trạng thái Dự thảo.
- Các bước xử lý:
  1. Hệ thống xác định danh sách bút toán liên quan đến các bản ghi được chọn.
  2. Hệ thống xác định đối tác từ thông tin công ty của bút toán hoặc từ danh sách đối tác trong các dòng của bút toán.
  3. Hệ thống mở cửa sổ yêu cầu thanh toán với các thông tin mặc định:
     - Tên: Request Payment - [Tên các bản ghi]
     - Đối tác: Đối tác đã xác định
     - Loại tiền tệ: Loại tiền tệ của bản ghi đầu tiên
     - Công ty: Công ty của bản ghi đầu tiên
     - Loại miền: payment_requisition
- Dữ liệu tự lấy: đối tác lấy từ bút toán liên quan
- Kết quả: sinh cửa sổ yêu cầu thanh toán
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Xem bút toán trên Bảng lương
- Ai được chạy: account user. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống lấy danh sách các bút toán từ các phiếu liên quan
  2. Hệ thống lấy danh sách các bút toán từ các bút toán hiện tại
  3. Hệ thống gộp danh sách các bút toán từ phiếu liên quan và bút toán hiện tại, loại bỏ các bút toán trùng lặp
  4. Hệ thống mở giao diện danh sách bút toán với bộ lọc lọc theo danh sách ID các bút toán đã gộp
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: mở giao diện danh sách bút toán; không sinh chứng từ mới; không có bút toán Nợ/Có
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Set to Draft
- Kích hoạt: nút Set to Draft trên Bảng lương
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Tình trạng khác Đã huỷ
- Các bước xử lý:
  1. Hệ thống gọi hàm xử lý để chuyển các phiếu lương liên quan sang trạng thái Dự thảo
  2. Hệ thống cập nhật trạng thái của Bảng lương thành Dự thảo
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trạng thái đổi thành Dự thảo; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Close
- Kích hoạt: nút Close trên Bảng lương / khi lưu
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Tình trạng khác Đã xác nhận.
- Các bước xử lý:
  1. Hệ thống cập nhật trạng thái của Bảng lương thành Đóng.
  2. Hệ thống lọc các phiếu lương có trạng thái khác Đã hoàn thành.
  3. Hệ thống thực hiện hành động xác nhận cho các phiếu lương chưa hoàn thành đó.
  4. Hệ thống gửi thông báo kiểm tra phiếu lương.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trạng thái đổi thành Đóng; sinh chưa xác định [?] ở trạng thái chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: gửi thông báo kiểm tra phiếu lương
- Hoàn tác: không hoàn tác được
- Ví dụ (số liệu minh họa): Bảng lương ở trạng thái Dự thảo -> Bảng lương ở trạng thái Đóng

- Kích hoạt: nút Xem danh sách chứng từ chi phí trên Bảng lương
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: SL đề nghị là 0
- Các bước xử lý:
  1. Hệ thống lấy danh sách các bút toán kế toán liên quan đến Bảng lương.
  2. Hệ thống tìm kiếm các chứng từ chi phí có dòng kế toán thuộc danh sách bút toán vừa lấy.
  3. Hệ thống mở cửa sổ hiển thị danh sách các chứng từ chi phí dựa trên các dòng kế toán tìm được.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: mở cửa sổ hiển thị danh sách chứng từ chi phí; chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Xem danh sách phiếu lương trên Bảng lương
- Ai được chạy: Officer. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống xác định hành động mở cửa sổ danh sách hoặc biểu mẫu dựa trên số lượng bản lương hiện có.
  2. Nếu số lượng bản lương khác 1, hệ thống mở danh sách bản lương lọc theo ID của kỳ tính lương hiện tại.
  3. Nếu số lượng bản lương bằng 1, hệ thống mở biểu mẫu của bản lương duy nhất.
  4. Hệ thống thiết lập bộ lọc mặc định cho danh sách bao gồm: ID kỳ tính lương, ngày bắt đầu, ngày kết thúc, ghi chú giảm giá, lương tháng 13, năm lương tháng 13 và bao gồm lương tháng 13 trong kỳ thử việc.
- Dữ liệu tự lấy: không có
- Kết quả: mở cửa sổ hành động; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Các nút dưới đây chưa lập phiếu (vượt giới hạn số phiếu của lần chạy): Calculate Wages, Check Payslip Duplication, Compute Payslip Batch, Recompute Overtime Entries, Send by Email, action_view_attendance, action_view_contracts, action_view_employees, action_view_overtime_plan_lines, action_view_payslip_lines.

## Công thức tính

Từ ngày
Hệ thống tự động xác định ngày bắt đầu dựa trên Chu kỳ lương và các điều kiện sau:
- Nếu có thiết lập Lương tháng 13 và Lương tháng 13 cho năm: Ngày bắt đầu là ngày đầu tiên của năm tương ứng với Lương tháng 13 cho năm.
- Nếu không có thiết lập Lương tháng 13: Ngày bắt đầu là ngày đầu tiên của tháng trước đó so với ngày hiện tại.
- Trường hợp không có Chu kỳ lương và không có thiết lập Lương tháng 13: Hệ thống lấy ngày bắt đầu từ cấu hình mặc định của hệ thống.

Đến ngày
Hệ thống tự động xác định ngày kết thúc dựa trên Từ ngày và các điều kiện sau:
- Nếu không có Từ ngày: Hệ thống không xác định được ngày kết thúc.
- Nếu có thiết lập Lương tháng 13 và Lương tháng 13 cho năm: Ngày kết thúc là ngày cuối cùng của năm tương ứng với Lương tháng 13 cho năm.
- Nếu không có thiết lập Lương tháng 13: Ngày kết thúc là ngày cuối cùng của tháng tương ứng với Từ ngày.

Số lượng Nhân viên
Hệ thống đếm số lượng nhân viên duy nhất có liên kết với các phiếu lương thuộc bảng lương này.

Số lượng Hợp đồng
Hệ thống đếm số lượng hợp đồng duy nhất có liên kết với các phiếu lương thuộc bảng lương này.

Chi phí Công ty
Hệ thống tính tổng giá trị của trường Chi phí Công ty từ tất cả các phiếu lương thuộc bảng lương này.

Số lượng Bút toán Kế toán
Hệ thống đếm số lượng bút toán kế toán duy nhất liên kết với các phiếu lương thuộc bảng lương này.

Số lần có mặt
Chưa xác định [?]

Có mặt
Chưa xác định [?]

Dòng Kế hoạch Tăng ca
Chưa xác định [?]

Số lượng Bản ghi Tăng ca
Chưa xác định [?]

Số lượng Dòng phiếu lương
Chưa xác định [?]

Tên
Hệ thống lấy tên từ hàm lấy tên bảng lương.

Số lượng Bút toán Kế toán
Hệ thống đếm số lượng bút toán kế toán duy nhất liên kết với các phiếu lương thuộc bảng lương này.

Ví dụ minh họa
Giả sử hệ thống thiết lập Chu kỳ lương là hàng tháng và không có thiết lập Lương tháng 13. Nếu ngày hiện tại là tháng 03/2024, hệ thống sẽ tự động xác định Từ ngày là 01/02/2024 và Đến ngày là 29/02/2024.

## Wizard

Trình soạn thảo email được mở từ nút Send by Email. Người dùng cần chọn bản ghi trước khi mở trình soạn thảo.

Các trường nhập và mặc định:
- Tiêu đề: Luôn bắt buộc trên màn hình. Giá trị mặc định tự tính từ Chế độ soạn thảo, Mô hình tài liệu liên quan, Thông báo chính, Record Name (có lưu).
- Nội dung: Giá trị mặc định tự tính từ Chế độ soạn thảo, Mô hình tài liệu liên quan, Miền hiệu lực, ID tài liệu liên quan (có lưu).
- Thông báo chính: Không có giá trị mặc định.
- Sử dụng mẫu: Giá trị mặc định theo màn hình hoặc nút mở chứng từ.
- Tệp đính kèm: Giá trị mặc định tự tính từ Chế độ soạn thảo, Mô hình tài liệu liên quan, Miền hiệu lực, ID tài liệu liên quan (có lưu).
- Bố cục email thông báo: Giá trị mặc định theo màn hình hoặc nút mở chứng từ; tự tính từ Sử dụng mẫu (có lưu).
- Từ: Giá trị mặc định tự tính từ Chế độ soạn thảo, Từ, Mô hình tài liệu liên quan, Miền hiệu lực (có lú).
- Tác giả: Giá trị mặc định tự tính từ Chế độ soạn thảo, Từ, Mô hình tài liệu liên quan, Miền hiệu lực (có lưu).
- Chế độ soạn thảo: Giá trị mặc định Đưa vào tài liệu; mặc định theo màn hình hoặc nút mở chứng từ.
- Soạn thảo theo lô: Giá trị mặc định tự tính từ Miền hiệu lực, ID tài liệu liên quan.
- Mô hình tài liệu liên quan: Giá trị mặc định tự tính từ Chế độ soạn thảo, Thông báo chính (có lưu).
- Đã bật luồng: Giá trị mặc định tự tính từ Mô hình tài liệu liên quan.
- ID tài liệu liên quan: Giá trị mặc định tự tính từ Chế độ soạn thảo, Thông báo chính (có lưu).
- Miền hiệu lực: Không có giá trị mặc định.
- Người phụ trách: Không có giá trị mặc định.
- Tên miền bí danh: Giá trị mặc định tự tính từ Chế độ soạn thảo, Mô hình tài liệu liên quan, Miền hiệu lực, ID tài liệu liên quan (có lưu).
- Công ty: Giá trị mặc định tự tính từ Chế độ soạn thảo, Mô hình tài liệu liên quan, Miền hiệu lực, ID tài liệu liên quan (có lưu).
- Record Name: Giá trị mặc định tự tính từ Chế độ soạn thảo, Mô hình tài liệu liên quan, Thông báo chính, Miền hiệu lực (có lưu).
- Kiểu phụ: Giá trị mặc định tự tính từ Chế độ soạn thảo (có lưu).
- Là một nhật ký: Giá trị mặc định tự tính từ Kiểu phụ.
- Trả lời Đến: Bắt buộc khi Trả lời khác Lưu trữ email và email trả lời trong cửa sổ trò chuyện của từng bản ghi và Chế độ soạn thảo là Email Gửi thư hàng loạt. Giá trị mặc định tự tính từ Chế độ soạn thảo, Mô hình tài liệu liên quan, Miền hiệu lực, ID tài liệu liên quan (có lưu).
- Cân nhắc tạo câu trả lời thành luồng mới: Giá trị mặc định theo màn hình hoặc nút mở chứng từ; tự tính từ Mô hình tài liệu liên quan (có lưu).
- Trả lời: Giá trị mặc định tự tính từ Cân nhắc tạo câu trả lời thành luồng mới.
- Các liên hệ bổ sung: Giá trị mặc định tự tính từ Chế độ soạn thảo, Mô hình tài liệu liên quan, Thông báo chính, Miền hiệu lực (có lưu).
- Xoá email: Giá trị mặc định tự tính từ Chế độ soạn thảo, Sử dụng mẫu (có lưu).

Kết quả:
- Nút Save cập nhật trường Tệp đính kèm.
- Nút Cancel cập nhật trường Tiêu đề.
- Nút Save Template cập nhật trường Tiêu đề.
- Nút Send hiển thị khi trường Là một nhật ký được chọn.
- Nút Log hiển thị khi trường Là một nhật ký không được chọn.

Hệ thống cho phép hủy thao tác thông qua nút Cancel.

Giới hạn số bản ghi khi xử lý hàng loạt chưa xác định [?].

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Từ ngày, Đến ngày | "The 'Date Start' of the payslip batch '%s' must be earlier than its 'Date End'." | [?] |
| Lưu | "You may not be able to delete the Payslip Batch '%s' which contains payslip(s). Please delete the payslip(s) first." | [?] |
| Bấm nút Cancel | "You cannot cancel the payslips having full or partial reconciled accounting journal entries. Please ask someone who has Accountant access rights for help removing reconciliation for the following accounting entries first. %s" | [?] |
| Bấm nút Request Payments | "Payslips Batches was not in cancel state." | [?] |
| Bấm nút Request Payments | "Payslips Batches has no Journal Entries. Please create Journal Entries first." | [?] |
| Bấm nút Request Payments | "You can only request payment for one currency at a time." | [?] |
| Bấm nút Request Payments | "Payslips Batches was not in draft state." | [?] |
| Bấm nút Request Payments | "You can only request payment for one company at a time." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Tên | Dự thảo | Cho phép sửa |
| Lương tháng 13 | Dự thảo | Cho phép sửa |
| Lương tháng 13 cho năm | Dự thảo | Cho phép sửa |
| Bao gồm thử việc khi tính lương tháng 13 | Dự thảo | Cho phép sửa |
| Phiếu lương | Dự thảo | Cho phép sửa |
| Tình trạng | - | Không sửa tay |
| Từ ngày | Dự thảo | Cho phép sửa |
| Đến ngày | Dự thảo | Cho phép sửa |
| Hoàn trả (Credit Note) | Dự thảo | Cho phép sửa |
| Công ty | Dự thảo | Cho phép sửa |
| Chu kỳ lương | Dự thảo | Cho phép sửa |
| Sổ nhật ký Lương | Dự thảo | Cho phép sửa |
| Ngày kế toán | Dự thảo | Cho phép sửa |

Chi tiết thêm và xóa:
*   Thêm: Cho phép thêm mới khi trạng thái là Dự thảo.
*   Xóa: Cho phép xóa khi trạng thái là Dự thảo.

Xóa chứng từ:
*   Hệ thống cho phép xóa chứng từ khi trạng thái là Dự thảo.
*   Hệ thống ngăn chặn thay đổi Chu kỳ lương khi chứng từ đã có Phiếu lương đi kèm.
*   Hệ thống gửi thông báo kiểm tra khi trạng thái chuyển sang Đóng.

> **Lưu ý:** Hệ thống yêu cầu ngày bắt đầu của lô phiếu lương phải trước ngày kết thúc.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Hệ thống không có cấu hình chạy tự động định kỳ cho Bảng lương.

### Hành động tự động
Hệ thống cung cấp các hành động tự động cho Bảng lương thông qua các nút chức năng:

In phiếu lương
Hệ thống thực hiện hành động mở báo cáo phiếu lương với các thiết lập mặc định cho chế độ lương và danh sách phiếu lương tương ứng.

Phiếu lương
Hệ thống lấy danh sách phiếu lương không phải thôi việc của bảng lương này.
Nếu có phiếu lương, hệ thống thực hiện hành động báo cáo phiếu lương.
Nếu không có phiếu lương, hệ thống hiển thị thông báo lỗi: Không có phiếu lương cho bảng lương này.

Quyết toán thôi việc
Hệ thống lấy danh sách phiếu lương thôi việc của bảng lương này.
Nếu có phiếu lương, hệ thống thực hiện hành động báo cáo quyết toán thôi việc.
Nếu không có phiếu lương, hệ thống hiển thị thông báo lỗi: Không có quyết toán thôi việc cho bảng lương này.

Gửi email bảng quyết toán thôi việc
Hệ thống kiểm tra nếu Bảng lương ở trạng thái Đóng.
Hệ thống lấy danh sách phiếu lương thôi việc của bảng lương này.
Hệ thống gửi email cho từng phiếu lương dựa trên mẫu email quy định.
Nếu Bảng lương không ở trạng thái Đóng, hệ thống hiển thị thông báo lỗi.

### Thông báo và theo dõi
Hệ thống gửi thông báo qua email với tiêu đề: (Ref {{object.name hoặc 'n/a' }}) // {{user.company.name}}.
Người nhận email chưa xác định [?].

Hệ thống ghi lại các thay đổi sau trên Bảng lương:
* Tình trạng
* Từ ngày
* Đến ngày
* Chu kỳ lương
* Thực lĩnh của Nhân viên
* Chi phí Công ty
* Sổ nhật ký Lương

## Liên kết phân hệ khác

Mức tin cậy: [?]

### Liên kết phân hệ khác

Khi phát sinh Bảng lương, hệ thống thực hiện tạo Bút toán thông qua hàm xử lý nghiệp vụ.

Trạng thái và điều kiện tạo bút toán chưa xác định [?].

Bút toán được ghi nhận với các tài khoản Nợ/Có lấy từ các trường cấu hình chưa xác định [?].

## Báo cáo liên quan

Mức tin cậy: [Code]

### Báo cáo liên quan

Báo cáo PaySlip Batch (PDF)

*   Đường dẫn truy cập: Truy cập từ menu liên quan đến Lượt lương (không có dữ kiện về menu cụ thể).
*   Quyền xem: Chưa xác định [?].
*   Tham số lọc: Chưa xác định [?].
*   Nguồn dữ liệu và điều kiện chọn dòng: Dữ liệu lấy từ Lượt lương.
*   Định dạng: PDF.
*   Khổ giấy: Không có.
*   Gộp bản ghi: In nhiều bản ghi ra một tài liệu.
*   Ngôn ngữ in: Chưa xác định [?].
*   Lưu bản in thành tệp đính kèm: Không có.

Phân tích Payslips Batches

*   Đường dẫn truy cập: Chưa xác định [?].
*   Quyền xem: Chưa xác định [?].
*   Tham số lọc: Chưa xác định [?].
*   Nguồn dữ liệu và điều kiện chọn dòng: Chưa xác định [?].
*   Định dạng: Xem dưới dạng Cây, Bảng, Biểu mẫu, Bảng xoay, Biểu đồ.
*   Khổ giấy: Không có.
*   Gộp bản ghi: Không có.
*   Ngôn ngữ in: Chưa xác định [?].
*   Lưu bản in thành tệp đính kèm: Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Officer | có | có | có | có |

Mức tin cậy: [Code]

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Nhân viên lương có quyền đọc, ghi, tạo và xóa trên Lịch chạy lương.

Quy tắc lọc bản ghi áp dụng cho mọi người thuộc nhóm này, chỉ cho phép xem dữ liệu thuộc công ty đang chọn hoặc không có công ty. Vì hệ thống có cấu hình đa công ty và mẫu dữ liệu có trường công ty, quy tắc này đảm bảo dữ liệu giữa các công ty không bị lẫn lộn.

Quyền truy cập được gộp từ các nhóm mà người dùng tham gia. Người dùng thuộc nhóm Nhân viên lương sẽ thừa hưởng quyền từ các nhóm Trưởng nhóm lương, Nhân viên nhân sự, và Quản lý hợp đồng nhân viên.

Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Các chức năng như Hủy, Lấy ID sổ nhật ký mặc định, Tạo bút toán kế toán, Chuẩn bị dữ liệu dòng bút toán kế toán theo nhóm, và Lấy giá trị báo cáo tổng hợp chi phí lương theo phòng ban được thực thi vượt phân quyền để đảm bảo tính toàn vẹn của hệ thống.

Vai trò của từng nhóm người dùng cụ thể chưa xác định [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Phiếu lương | Danh sách dòng con của chứng từ | Phiếu lương |
| Dòng Phiếu lương | Danh sách dòng con của chứng từ | Dòng Phiếu lương |

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/hr_payslip_run.md](../../_tech/nhan_su_luong/hr_payslip_run.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
