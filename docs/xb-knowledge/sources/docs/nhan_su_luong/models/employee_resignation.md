---
title: Đơn xin thôi việc của nhân viên
linh_vuc: Kế toán & Tài chính
loai: chung_tu
model: hr.employee.resignation
do_tin_cay: Code+View
cap_nhat: 2026-11-26
---
# Đơn xin thôi việc của nhân viên

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-26 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Đơn xin thôi việc của nhân viên
- [Ai thao tác](#phân-quyền): Người dùng thuộc nhóm Nhân sự
- [Quy trình](#quy-trình): Dự thảo -> Đã nộp -> Đã duyệt -> Hoàn thành / Đã từ chối -> Đã hủy
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Submit, Approve, Refuse, Set to Draft, Cancel, Done
- [Chặn chính](#quy-tắc-chặn): Lưu khi không ở trạng thái Dự thảo, Submit khi không phải Dự thảo, Approve khi không phải Đã nộp hoặc Đã từ chối, Set to Draft khi không phải Đã hủy hoặc Đã từ chối, Cancel khi không phải Đã nộp hoặc Đã duyệt, Done khi không phải Đã duyệt
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Đơn xin thôi việc của nhân viên: Làm thế nào để duyệt đơn xin thôi việc?
Cách hỏi khác: Cách phê duyệt đơn nghỉ việc; Làm sao để duyệt đơn?
Đơn xin thôi việc chuyển sang trạng thái **Đã duyệt**. Truy cập đơn xin thôi việc đang ở trạng thái **Đã nộp** và nhấn nút **Approve**.
Xem mục Duyệt đơn.

#### Đơn xin thôi việc của nhân viên: Làm thế nào để từ chối đơn xin thôi việc?
Cách hỏi khác: Cách từ chối đơn nghỉ việc; Làm sao để bác đơn?
Đơn xin thôi việc chuyển sang trạng thái **Đã từ chối**. Truy cập đơn xin thôi việc đang ở trạng thái **Đã nộp** và nhấn nút **Refuse**.
Xem mục Từ chối đơn.

#### Đơn xin thôi việc của nhân viên: Làm thế nào để hủy đơn xin thôi việc?
Cách hỏi khác: Cách hủy đơn nghỉ việc; Làm sao để hủy đơn?
Đơn xin thôi việc chuyển sang trạng thái **Đã hủy**. Truy cập đơn xin thôi việc có trạng thái không phải **Đã nộp** hoặc **Đã duyệt** và nhấn nút **Cancel**.
Xem mục Hủy đơn.

#### Đơn xin thôi việc của nhân viên: Làm thế nào để đưa đơn về bản thảo?
Cách hỏi khác: Cách đưa đơn về dự thảo; Làm sao để đưa về bản thảo?
Đơn xin thôi việc chuyển về trạng thái **Dự thảo**. Truy cập đơn xin thôi việc có trạng thái không phải **Đã hủy** hoặc **Đã từ chối** và nhấn nút **Set to Draft**.
Xem mục Đưa về bản thảo.

#### Đơn xin thôi việc của nhân viên: Làm thế nào để hoàn tất đơn xin thôi việc?
Cách hỏi khác: Cách hoàn tất đơn nghỉ việc; Làm sao để hoàn tất đơn?
Đơn xin thôi việc chuyển sang trạng thái **Hoàn thành**. Truy cập đơn xin thôi việc có trạng thái khác **Đã duyệt** và nhấn nút **Done**.
Lưu ý: Nút **Done** chỉ dành cho nhóm quyền **hr manager**.
Xem mục Hoàn tất.

#### Đơn xin thôi việc của nhân viên: Tại sao không thể bấm nút Submit?
Cách hỏi khác: Tại sao không gửi được đơn?
Hệ thống chỉ cho phép gửi đơn khi đơn đang ở trạng thái **Dự thảo**. Nếu không thỏa mãn điều kiện này, hệ thống báo lỗi "You can submit draft resignations only!".
Xem mục Quy tắc chặn.

#### Đơn xin thôi việc của nhân viên: Tại sao không thể bấm nút Approve?
Cách hỏi khác: Tại sao không duyệt được đơn?
Hệ thống chỉ cho phép phê duyệt khi đơn đang ở trạng thái **Từ chối** hoặc **Đã nộp**. Nếu không thỏa mãn điều kiện này, hệ thống báo lỗi "You can only approve the resignations that are in either Refused state or Submitted state!".
Xem mục Quy tắc chặn.

#### Đơn xin thôi việc của nhân viên: Tại sao không thể bấm nút Cancel?
Cách hỏi khác: Tại sao không hủy được đơn?
Hệ thống chỉ cho phép hủy đơn khi đơn đang ở trạng thái **Đã nộp** hoặc **Đã duyệt**. Nếu không thỏa mãn điều kiện này, hệ thống báo lỗi "You can only cancel the resignations that are in either Approved state or Submitted state!".
Xem mục Quy tắc chặn.

#### Đơn xin thôi việc của nhân viên: hệ thống tự động điền những gì khi tạo mới?
Cách hỏi khác: các trường tự động điền khi tạo mới; trường nào tự lấy giá trị khi tạo
Khi tạo mới, hệ thống tự động lấy mã số từ chuỗi định danh của Đơn xin thôi việc của nhân viên để gán vào trường Tên. Các trường Tham chiếu mặc định là New, Nhân viên và Công ty được tính toán lúc tạo mới. Xem mục Giá trị tự động điền.

#### Đơn xin thôi việc của nhân viên: trường nào có thể sửa khi đơn đã gửi?
Cách hỏi khác: có thể sửa gì khi đơn ở trạng thái Đã nộp; chỉnh sửa dữ liệu khi đơn đã gửi
Các trường Tham chiếu, Nhân viên và Ngày duyệt không cho phép chỉnh sửa thủ công trong mọi trạng thái. Ngày thôi việc và Kế hoạch chỉ cho phép chỉnh sửa khi đơn đang ở trạng thái Dự thảo. Xem mục Sửa và xóa theo trạng thái.

#### Đơn xin thôi việc của nhân viên: hệ thống có tạo hoạt động gì sau khi duyệt?
Cách hỏi khác: duyệt đơn có tạo hoạt động không; sau khi duyệt hệ thống làm gì
Khi phê duyệt đơn, hệ thống tự động tạo hoạt động cho người chịu trách nhiệm dựa trên kế hoạch liên quan. Hệ thống lấy thông tin Tóm tắt và Ghi chú từ kế hoạch, đồng thời tính toán Ngày hết hạn dựa trên loại hoạt động. Xem mục Liên kết phân hệ khác.

#### Đơn xin thôi việc của nhân viên: hệ thống có tạo bút toán hay phiếu kho không?
Cách hỏi khác: có ghi sổ sang kế toán không; có tạo phiếu kho không
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### Đơn xin thôi việc của nhân viên: ai có quyền xem và chỉnh sửa đơn?
Cách hỏi khác: quyền xem và sửa đơn thuộc về ai; phân quyền cho đơn nghỉ việc
Người dùng thuộc nhóm Nhân sự có quyền xem, tạo, chỉnh sửa và xóa bản ghi nghỉ việc. Người dùng cơ bản chỉ có quyền xem và tạo. Xem mục Phân quyền.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập đường dẫn: Employees ‣ Resignations ‣ Resignations.

Các danh mục cần khai báo trước:
- Nhân viên
- Kế hoạch
- Công ty

Số thứ tự chứng từ được cấp tự động với tiền tố RS và độ dài 5 ký tự.

Không có tham số cần bật.

## Quy trình

Dự thảo -> Đã nộp -> Đã duyệt -> Hoàn thành / Đã từ chối -> Đã hủy

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Dự thảo | Đã nộp | Submit | - | Tình trạng khác Dự thảo |
| Đã nộp | Đã duyệt | Approve | - | Tình trạng khác Đã nộp |
| Đã nộp | Đã từ chối | Refuse | - | Tình trạng khác Đã nộp |
| Dự thảo | Dự thảo | Set to Draft | - | Tình trạng không thuộc [Đã hủy, Đã từ chối] |
| Dự thảo | Đã hủy | Cancel | - | Tình trạng không thuộc [Đã nộp, Đã duyệt] |
| Đã duyệt | Hoàn thành | Done | hr manager | Tình trạng khác Đã duyệt |

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới
1. Truy cập menu Resignations.
2. Chọn tạo mới đơn xin thôi việc.
3. Nhập các thông tin bắt buộc: Tham chiếu, Nhân viên, Tình trạng, Ngày thôi việc, Kế hoạch, Công ty.
4. Nhấn Submit để gửi đơn.
Kết quả: Đơn xin thôi việc chuyển sang trạng thái Đã nộp.

### Duyệt đơn
1. Truy cập đơn xin thôi việc đang ở trạng thái Đã nộp.
2. Nhấn Approve.
Kết quả: Đơn xin thôi việc chuyển sang trạng thái Đã duyệt.

### Từ chối đơn
1. Truy cập đơn xin thôi việc đang ở trạng thái Đã nộp.
2. Nhấn Refuse.
Kết quả: Đơn xin thôi việc chuyển sang trạng thái Đã từ chối.

### Hủy đơn
1. Truy cập đơn xin thôi việc có trạng thái không phải Đã nộp hoặc Đã duyệt.
2. Nhấn Cancel.
Kết quả: Đơn xin thôi việc chuyển sang trạng thái Đã hủy.

### Đưa về bản thảo
1. Truy cập đơn xin thôi việc có trạng thái không phải Đã hủy hoặc Đã từ chối.
2. Nhấn Set to Draft.
Kết quả: Đơn xin thôi việc chuyển về trạng thái Dự thảo.

### Hoàn tất
1. Truy cập đơn xin thôi việc có trạng thái khác Đã duyệt.
2. Nhấn Done.
Kết quả: Đơn xin thôi việc chuyển sang trạng thái hoàn tất.

> **Lưu ý:** Nút **Done** chỉ dành cho nhóm quyền **hr manager**.

## Kịch bản minh họa

Mức tin cậy: [Code]

### Kịch bản nộp và phê duyệt đơn xin thôi việc

Nhân viên tạo đơn xin thôi việc với trạng thái Dự thảo. Nhân viên nhấn nút Submit để chuyển trạng thái đơn thành Đã nộp. Hệ thống kiểm tra trạng thái đơn và cập nhật thành Đã nộp.

Quản lý nhân sự thực hiện phê duyệt đơn ở trạng thái Đã nộp. Hệ thống kiểm tra trạng thái đơn và chuyển sang Đã duyệt. Khi đơn được phê duyệt, hệ thống xác định người chịu trách nhiệm từ kế hoạch của đơn. Nếu tìm thấy người chịu trách nhiệm và người này có quyền truy cập, hệ thống tạo hoạt động với các thông tin sau:
- Tóm tắt: Lấy từ kế hoạch.
- Ghi chú: Lấy từ kế hoạch.
- Ngày hết hạn: Hệ thống tự tính toán dựa trên loại hoạt động.
- Người thực hiện: Người chịu trách nhiệm được xác định.

> **Lưu ý:** Nếu không tìm thấy người chịu trách nhiệm trong kế hoạch, hệ thống sẽ báo lỗi.

Sau khi đơn ở trạng thái Đã duyệt, quản lý nhân sự nhấn nút Done. Hệ thống kiểm tra trạng thái đơn là Đã duyệt, cập nhật trạng thái nhân viên tương ứng thành không hoạt động và cập nhật trạng thái đơn thành Hoàn thành.

Số liệu minh họa:
- Trạng thái ban đầu: Dự thảo
- Trạng thái sau khi nhấn Submit: Đã nộp
- Trạng thái sau khi phê duyệt: Đã duyệt
- Trạng thái cuối cùng: Hoàn thành

Chứng từ và bút toán:
- Chứng từ được sinh: Không sinh chứng từ mới.
- Bút toán Nợ/Có: Theo trường cấu hình.
- Các tác động khác: Chưa xác định [?] việc phát sinh bút toán sang kế toán, phiếu kho, dự án hoặc lương từ chứng từ này.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (8 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tham chiếu | Ref. | Dùng để đặt tên cho hồ sơ. | Tùy chỉnh Xboss |
| Nhân viên | Employee | Chọn nhân viên liên quan. | Tùy chỉnh Xboss |
| Tình trạng | Status | Hiển thị trạng thái hiện tại. | Tùy chỉnh Xboss |
| Lý do | Reason | Ghi lý do cho hồ sơ. | Tùy chỉnh Xboss |
| Ngày thôi việc | Date Resign | Ngày chấm dứt mọi hợp đồng của nhân viên. | Tùy chỉnh Xboss |
| Ngày duyệt | Date Approved | - | Tùy chỉnh Xboss |
| Kế hoạch | Plan | Chọn kế hoạch hoạt động liên quan. | Tùy chỉnh Xboss |
| Công ty | Company | Chọn công ty quản lý. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tham chiếu | Hệ thống điền | mặc định New; gán thêm khi lưu mới | Luôn bắt buộc | Không sửa tay |
| Nhân viên | Hệ thống điền | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Không sửa tay |
| Tình trạng | Người dùng nhập | mặc định Dự thảo | Luôn bắt buộc | Luôn sửa được |
| Lý do | Người dùng nhập | - | - | Luôn sửa được |
| Ngày thôi việc | Người dùng nhập | - | Luôn bắt buộc | Khóa khi Tình trạng khác Dự thảo |
| Ngày duyệt | Hệ thống điền | - | - | Không sửa tay |
| Kế hoạch | Tự tính | tự tính từ Nhân viên (có lưu) | Luôn bắt buộc | Khóa khi Tình trạng khác Dự thảo |
| Công ty | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Luôn sửa được |

### Trường lựa chọn

Giá trị của Tình trạng:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Dự thảo | Chứng từ đang trong quá trình soạn thảo |
| Đã nộp | Chứng từ đã được gửi để phê duyệt |
| Đã duyệt | Nhân viên được phê duyệt |
| Đã từ chối | Chứng từ bị từ chối |
| Hoàn thành | Chứng từ đã hoàn thành |
| Đã hủy | Chứng từ đã bị hủy |

## Giá trị tự động điền

Lúc tạo mới:
- Tham chiếu: mặc định New; gán thêm khi lưu mới
- Nhân viên: mặc định tính lúc tạo mới [Code]
- Tình trạng: mặc định Dự thảo
- Công ty: mặc định tính lúc tạo mới [Code]

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Tham chiếu (gán thêm khi lưu mới), Kế hoạch

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Submit | ẩn khi Tình trạng khác Dự thảo | - | Tùy chỉnh Xboss | có |
| Approve | ẩn khi Tình trạng khác Đã nộp | - | Tùy chỉnh Xboss | có |
| Refuse | ẩn khi Tình trạng khác Đã nộp | - | Tùy chỉnh Xboss | có |
| Set to Draft | ẩn khi Tình trạng không thuộc [Đã hủy, Đã từ chối] | - | Tùy chỉnh Xboss | có |
| Cancel | ẩn khi Tình trạng không thuộc [Đã nộp, Đã duyệt] | - | Tùy chỉnh Xboss | có |
| Done | ẩn khi Tình trạng khác Đã duyệt | hr manager | Tùy chỉnh Xboss | có |

#### Submit
- Kích hoạt: nút Submit trên Đơn xin thôi việc của nhân viên
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Tình trạng phải là Dự thảo. Thiếu thì hệ thống báo "You can submit draft resignations only!"
- Các bước xử lý:
  1. Hệ thống kiểm tra trạng thái đơn.
  2. Hệ thống cập nhật trạng thái đơn thành Đã nộp.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: Tình trạng đổi thành Đã nộp; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Set to Draft
- Kích hoạt: nút Set to Draft trên Đơn xin thôi việc của nhân viên
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Tình trạng phải thuộc [Đã hủy, Đã từ chối]. Thiếu thì hệ thống báo "You can only set draft the resignations that are in Cancelled or Refused state!"
- Các bước xử lý:
  1. Hệ thống kiểm tra trạng thái của đơn xin thôi việc.
  2. Hệ thống cập nhật trạng thái đơn thành Dự thảo.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: Tình trạng đổi thành Dự thảo; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Done
- Kích hoạt: nút Done trên Đơn xin thôi việc của nhân viên
- Ai được chạy: hr manager. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Tình trạng phải là Đã duyệt. Thiếu thì hệ thống báo "You can only set done the resignations that are Approved state!"
- Các bước xử lý:
  1. Hệ thống kiểm tra trạng thái đơn là Đã duyệt
  2. Hệ thống cập nhật trạng thái nhân viên tương ứng thành không hoạt động
  3. Hệ thống cập nhật trạng thái đơn thành Hoàn thành
- Dữ liệu tự lấy: -
- Kết quả: Tình trạng đổi thành Hoàn thành; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Cancel
- Kích hoạt: nút Cancel trên Đơn xin thôi việc của nhân viên
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Tình trạng phải thuộc [Đã nộp, Đã duyệt]. Thiếu thì hệ thống báo "You can only cancel the resignations that are in either Approved state or Submitted state!"
- Các bước xử lý:
  1. Hệ thống kiểm tra trạng thái đơn.
  2. Hệ thống cập nhật trạng thái đơn thành Đã hủy.
  3. Hệ thống xóa ngày phê duyệt.
  4. Hệ thống xóa các hoạt động liên quan đến đơn này.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trạng thái đổi thành Đã hủy; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: xóa hoạt động trong chatter
- Hoàn tác: không hoàn tác được

#### Approve
- Kích hoạt: nút Approve trên Đơn xin thôi việc của nhân viên
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Tình trạng phải là Đã nộp hoặc Đã từ chối. Thiếu thì hệ thống báo "You can only approve the resignations that are in either Refused state or Submitted state!"
- Các bước xử lý:
  1. Hệ thống kiểm tra trạng thái đơn xin thôi việc.
  2. Hệ thống cập nhật Ngày duyệt là thời điểm hiện tại và chuyển trạng thái đơn sang Đã duyệt.
  3. Hệ thống kiểm tra các loại hoạt động trong kế hoạch của đơn xin thôi việc.
  4. Hệ thống xác định người chịu trách nhiệm cho mỗi loại hoạt động.
  5. Hệ thống kiểm tra quyền truy cập của người chịu trách nhiệm.
  6. Hệ thống tạo hoạt động mới cho người chịu trách nhiệm với thời hạn được tính toán từ loại hoạt động.
- Dữ liệu tự lấy: Ngày duyệt lấy từ thời điểm hiện tại
- Kết quả: Tình trạng đổi thành Đã duyệt; sinh hoạt động ở trạng thái mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: ghi chatter
- Hoàn tác: không hoàn tác được

#### Refuse
- Kích hoạt: nút Refuse trên Đơn xin thôi việc của nhân viên
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Tình trạng khác Đã nộp.
- Các bước xử lý:
  1. Hệ thống cập nhật trạng thái đơn thành Đã từ chối.
- Dữ liệu tự lấy: không có
- Kết quả: trạng thái đổi thành Đã từ chối; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Tạo mới
- Kích hoạt: tự động khi tạo mới
- Ai được chạy: không có
- Điều kiện trước: không có
- Các bước xử lý:
  1. Hệ thống lấy mã số từ chuỗi định danh của Đơn xin thôi việc của nhân viên để gán vào trường Tên.
- Dữ liệu tự lấy: Tên lấy từ chuỗi định danh của Đơn xin thôi việc của nhân viên
- Kết quả: Tên đổi giá trị; sinh Đơn xin thôi việc của nhân viên ở trạng thái Dự thảo; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu | "You may not be able to delete the employee resignation '%s' which is not in Draft state. You may need to set it to Draft first" | [?] |
| Bấm nút Submit | "You can submit draft resignations only!" | [?] |
| Bấm nút Approve | "You can only approve the resignations that are in either Refused state or Submitted state!" | [?] |
| Bấm nút Set to Draft | "You can only set draft the resignations that are in Cancelled or Refused state!" | [?] |
| Bấm nút Cancel | "You can only cancel the resignations that are in either Approved state or Submitted state!" | [?] |
| Bấm nút Done | "You can only set done the resignations that are Approved state!" | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Tham chiếu | Tất cả | Không sửa tay |
| Nhân viên | Tất cả | Không sửa tay |
| Ngày thôi việc | Dự thảo | Cho phép sửa |
| Ngày thôi việc | Khác Dự thảo | Khóa |
| Ngày duyệt | Tất cả | Không sửa tay |
| Kế hoạch | Dự thảo | Cho phép sửa |
| Kế hoạch | Khác Dự thảo | Khóa |

Chi tiết điều kiện chỉnh sửa:
*   Ngày thôi việc và Kế hoạch chỉ cho phép chỉnh sửa khi đơn đang ở trạng thái Dự thảo.
*   Các trường Tham chiếu, Nhân viên, Ngày duyệt không cho phép chỉnh sửa thủ công trong mọi trạng thái.

Chi tiết điều kiện xóa:
*   Chưa xác định [?]

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Mục Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Mức tin cậy: [Code]

Khi phê duyệt Đơn xin thôi việc, hệ thống tự động tạo hoạt động cho người chịu trách nhiệm dựa trên kế hoạch liên quan.

Hệ thống chỉ cho phép phê duyệt khi đơn đang ở trạng thái Từ chối hoặc Đã gửi. Nếu đơn ở trạng thái khác, hệ thống sẽ báo lỗi.

Sau khi phê duyệt, hệ thống xác định người chịu trách nhiệm từ kế hoạch của đơn. Nếu tìm thấy người chịu trách nhiệm và người này có quyền truy cập, hệ thống tạo hoạt động với các thông tin sau:
- Tóm tắt: Lấy từ kế hoạch.
- Ghi chú: Lấy từ kế hoạch.
- Ngày hết hạn: Hệ thống tự tính toán dựa trên loại hoạt động.
- Người thực hiện: Người chịu trách nhiệm được xác định.

> **Lưu ý:** Nếu không tìm thấy người chịu trách nhiệm trong kế hoạch, hệ thống sẽ báo lỗi.

Chưa xác định [?] việc phát sinh bút toán sang kế toán, phiếu kho, dự án hoặc lương từ chứng từ này.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| user | có | có | có | - |
| Officer: Manage all employees | có | có | có | có |

Mức tin cậy: [Code]

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Nhân sự có quyền xem, tạo, chỉnh sửa và xóa bản ghi nghỉ việc. Người dùng cơ bản chỉ có quyền xem và tạo.

Quy tắc lọc bản ghi áp dụng cho mọi người, chỉ cho phép xem dữ liệu của công ty đang chọn. Bản ghi nghỉ việc có trường công ty và hệ thống áp dụng quy tắc lọc theo công ty.

Các quyền truy cập được gộp theo nhóm: người dùng có quyền nếu thuộc nhóm có quyền hoặc có quyền trực tiếp trên mẫu dữ liệu. Quy tắc lọc toàn cục yêu cầu thỏa mãn đồng thời các điều kiện, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện.

Nhóm Nhân sự được hiển thị nút Hoàn thành. Các chức năng chạy quyền hệ thống chưa xác định [?]. Vai trò của người dùng cơ bản chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/hr_employee_resignation.md](../../_tech/nhan_su_luong/hr_employee_resignation.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
