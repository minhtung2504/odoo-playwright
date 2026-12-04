---
title: Khen thưởng
linh_vuc: Nhân sự & Lương
loai: chung_tu
model: hr.award
do_tin_cay: Code+View
cap_nhat: 2026-11-26
---
# Khen thưởng

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-26 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ Khen thưởng dùng để ghi nhận các hoạt động khen thưởng cho nhân viên.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Người dùng tạo chứng từ Khen thưởng, sau đó thực hiện xác nhận, phê duyệt hoặc hủy bỏ yêu cầu.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Nút Submit chuyển trạng thái sang xác nhận, nút Confirm chuyển sang Chờ phê duyệt, nút Approve chuyển sang phê duyệt, nút Cancel chuyển sang hủy, nút Set to Draft chuyển về trạng thái nháp.
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Phê duyệt yêu cầu khen thưởng chuyển sang trạng thái nào?
Cách hỏi khác: Bấm nút phê duyệt thì trạng thái thay đổi thế nào; Phê duyệt xong trạng thái là gì
Khi nhấn nút Approve, hệ thống kiểm tra quyền và điều kiện chuyển đổi, sau đó chuyển trạng thái chứng từ sang phê duyệt.
Xem mục Approve.

#### Hủy bỏ yêu cầu khen thưởng chuyển sang trạng thái nào?
Cách hỏi khác: Bấm nút hủy thì trạng thái thay đổi thế nào; Hủy thành công trạng thái là gì
Khi nhấn nút Cancel, hệ thống kiểm tra quyền và chuyển trạng thái sang hủy.
Xem mục Cancel.

#### Khen thưởng: Đưa yêu cầu về bản thảo chuyển sang trạng thái nào?
Cách hỏi khác: Bấm nút Set to Draft thì trạng thái thay đổi thế nào; Đưa về bản thảo thì trạng thái là gì
Khi nhấn nút Set to Draft, hệ thống kiểm tra quyền và điều kiện, sau đó chuyển trạng thái sang nháp.
Xem mục Set to Draft.

#### Tại sao không xóa được chứng từ khen thưởng?
Cách hỏi khác: Tại sao hệ thống báo lỗi khi xóa; Tại sao không xóa được khi không ở trạng thái dự thảo
Hệ thống chỉ cho phép xóa chứng từ khi chứng từ ở trạng thái Dự thảo. Nếu xóa khi chứng từ ở trạng thái khác, hệ thống báo lỗi "Cannot delete award not in draft".
Xem mục Xóa.

#### Khen thưởng: Tại sao không thể tạo mới chứng từ khi trạng thái là xác nhận?
Cách hỏi khác: Tại sao không tạo mới được khi đang ở trạng thái xác nhận; Tại sao hệ thống báo lỗi khi tạo mới
Hệ thống kiểm tra trạng thái của Khen thưởng, nếu trạng thái là xác nhận, hệ thống chặn hành động tạo mới và báo lỗi "Cannot create a award with validated status. A award need confirm to become validate".
Xem mục Tạo mới.

#### Khen thưởng: Bấm nút Submit thì hệ thống làm gì?
Cách hỏi khác: Nút Submit có tác dụng gì; Bấm Submit thì hệ thống xử lý thế nào
Hệ thống kiểm tra quyền thực hiện hành động chuyển trạng thái sang xác nhận, sau đó chuyển trạng thái chứng từ sang xác nhận và cập nhật hoạt động.
Xem mục Submit.

#### Khen thưởng: Lỡ xóa chứng từ khi không ở trạng thái Dự thảo thì xử lý thế nào?
Cách hỏi khác: Xóa sai trạng thái thì sao; Hệ thống báo lỗi gì khi xóa không đúng trạng thái
Hệ thống sẽ dừng xử lý và hiển thị thông báo lỗi "Cannot delete award not in draft".
Xem mục Xóa.

#### Khen thưởng: Các trường cho phép sửa khi chứng từ ở trạng thái Dự thảo là gì?
Cách hỏi khác: Sửa trường nào ở trạng thái Draft?
Các trường cho phép sửa gồm: **Căn cứ**, **Nhân viên**, **Công ty**, **Bộ phận**, **Chức vụ**, **Cấp khen thưởng**, **Quản lý**, **Quyết định số**, **Ngày trao thưởng**, **Loại khen thưởng**, **Hình thức khen thưởng**, **Bình luận của người quản lý**, **Quyết định** và **Người phê duyệt**.
Xem mục Sửa và xóa theo trạng thái.

#### Khen thưởng: Các trường mặc định khi tạo mới chứng từ là gì?
Cách hỏi khác: Tự động điền khi tạo mới
Các trường mặc định gồm: Các tiểu bang mặc định là **draft**, **Công ty** và **Ngày trao thưởng** được tính lúc tạo mới, **Cấp khen thưởng** mặc định là **Công ty**, **Tùy chọn** mặc định là **fix_amount** và điền khi đổi **Hình thức khen thưởng**.
Xem mục Giá trị tự động điền.

#### Khen thưởng: Kấn thưởng: Hệ thống tự động cập nhật những gì khi thay đổi Nhân viên?
Cách hỏi khác: Đổi Nhân viên thì gì thay đổi?; Tự động điền khi đổi Nhân viên
Hệ thống tự động điền **Bộ phận**, **Chức vụ** và **Quản lý**.
Xem mục Giá trị tự động điền.

#### Khen thưởng: Ai có quyền xem và chỉnh sửa các bản ghi khen thưởng?
Cách hỏi khác: Phân quyền khen thưởng; Ai được quyền chỉnh sửa?
Người dùng thuộc nhóm **Người dùng khen thưởng** có quyền xem và tạo bản ghi nhưng chỉ được chỉnh sửa hoặc xóa các bản ghi do chính họ tạo ra hoặc thuộc quyền sở hữu của họ.
Xem mục Phân quyền.

#### Khen thưởng: Điều kiện thực hiện nút Xác nhận là gì?
Cách hỏi khác: Điều kiện bấm nút Confirm; Khi nào được xác nhận?
Nút **Confirm** chỉ khả dụng khi các tiểu bang không thuộc trạng thái **Chờ phê duyệt**. Nếu không thỏa mãn, hệ thống báo lỗi "Cannot confirm awards, you are not allow to do this action".
Xem mục Nút bấm và chức năng.

#### Kấn thưởng: Hệ thống có tự động gửi email hay tạo việc cần làm khi có chứng từ khen thưởng không?
Cách hỏi khác: Có gửi email không?; Tự động tạo việc cần làm?
Hệ thống không thiết lập hành động tự động cho chứng từ **Khen thưởng**, không gửi email tự động và không tạo việc cần làm tự động.
Xem mục Tự động chạy và thông báo.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập đường dẫn: Employees ‣ Awards.

Các danh mục cần khai báo trước:
- Nhân viên
- Công ty
- Bộ phận
- Chức vụ
- Quản lý
- Loại khen thưởng
- Hình thức khen thưởng
- Hành động
- Quyết định
- Người phê duyệt

Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ không có trường trạng thái. Các bước chính của chức năng bao gồm:

1. Tạo và gửi yêu cầu khen thưởng bằng nút Submit.
2. Xác nhận yêu cầu bằng nút Confirm.
3. Phê duyệt yêu cầu bằng nút Approve.
4. Hủy bỏ yêu cầu bằng nút Cancel.
5. Đưa yêu cầu về trạng thái nháp bằng nút Set to Draft.

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới
1. Truy cập menu Awards.
2. Chọn tạo mới chứng từ Khen thưởng.
3. Nhập các thông tin bắt buộc:
   - Căn cứ
   - Nhân viên
   - Ngày trao thưởng
   - Tùy chọn
4. Nhấn nút Submit để lưu bản ghi.
Kết quả: Hệ thống lưu chứng từ với trạng thái ban đầu.

### Xác nhận
1. Mở chứng từ Khen thưởng cần xác nhận.
2. Nhấn nút Confirm.
Kết quả: Hệ thống chuyển trạng thái chứng từ sang trạng thái xác nhận.

### Phê duyệt
1. Mở chứng từ Khen thưởng cần phê duyệt.
2. Nhấn nút Approve.
Kết quả: Hệ thống chuyển trạng thái chứng từ sang trạng thái phê duyệt.

### Hủy
1. Mở chứng từ Khen thưởng cần hủy.
2. Nhấn nút Cancel.
Kết quả: Hệ thống chuyển trạng thái chứng từ sang trạng thái hủy.

### Đưa về bản thảo
1. Mở chứng từ Khen thưởng cần đưa về bản thảo.
2. Nhấn nút Set to Draft.
Kết quả: Hệ thống chuyển trạng thái chứng từ về bản thảo.

## Kịch bản minh họa

Người dùng tạo yêu cầu khen thưởng với các thông tin cần thiết và nhấn nút Submit. Hệ thống kiểm tra quyền và chuyển trạng thái chứng từ sang xác nhận. Sau đó, người dùng nhấn nút Confirm để chuyển trạng thái sang Chờ phê duyệt. Cuối cùng, người dùng nhấn nút Approve để phê duyệt yêu cầu.

Số liệu minh họa:
- Số tiền khen thưởng: 1.000.000 VNĐ (số liệu minh họa).

Trạng thái và kết quả:
- Trạng thái ban đầu: Nháp.
- Sau khi nhấn Submit: Xác nhận.
- Sau khi nhấn Confirm: Chờ phê duyệt.
- Sau khi nhấn Approve: Đã phê duyệt.

Bút toán:
- Hệ thống ghi nhận bút toán Nợ/Có dựa trên các trường cấu hình.

### Kịch bản hủy yêu cầu khen thưởng

Người dùng tạo yêu cầu khen thưởng và nhấn nút Submit để chuyển sang trạng thái xác nhận. Nếu yêu cầu không còn phù hợp, người dùng nhấn nút Cancel để hủy bỏ yêu cầu.

Số liệu minh họa:
- Số tiền khen thưởng: 500.000 VNĐ (số liệu minh họa).

Trạng thái và kết quả:
- Trạng thái ban đầu: Nháp.
- Sau khi nhấn Submit: Xác nhận.
- Sau khi nhấn Cancel: Đã hủy.

Bút toán:
- Hệ thống ghi nhận bút toán Nợ/Có dựa trên các trường cấu hình.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (25 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Các tiểu bang | States | Theo dõi trạng thái của hồ sơ. | Tùy chỉnh Xboss |
| Căn cứ | Description | Ghi lại căn cứ thực hiện. | Tùy chỉnh Xboss |
| Chỉ số màu | Color Index | Hiển thị màu sắc trên giao diện. | Tùy chỉnh Xboss |
| Nhân viên | Employee | Chọn nhân viên nhận thưởng. | Tùy chỉnh Xboss |
| Công ty | Company | Chọn công ty quản lý. | Tùy chỉnh Xboss |
| Bộ phận | Department | Chọn bộ phận làm việc. | Tùy chỉnh Xboss |
| Chức vụ | Job | Chọn chức vụ đảm nhiệm. | Tùy chỉnh Xboss |
| Cấp khen thưởng | Reward level | Chọn cấp độ khen thưởng. | Tùy chỉnh Xboss |
| Quản lý | Manager | Chọn người quản lý trực tiếp. | Tùy chỉnh Xboss |
| Quyết định số | Decision No | Ghi lại số quyết định. | Tùy chỉnh Xboss |
| Ngày trao thưởng | Award Date | Chọn ngày trao thưởng. | Tùy chỉnh Xboss |
| Đính kèm | Attachments | Đính kèm tài liệu liên quan. | Tùy chỉnh Xboss |
| Loại khen thưởng | Award Type | Chọn loại khen thưởng. | Tùy chỉnh Xboss |
| Hình thức khen thưởng | Honour Action | Chọn hình thức khen thưởng. | Tùy chỉnh Xboss |
| Bình luận của người quản lý | Manager Comments | Ghi lại bình luận của quản lý. | Tùy chỉnh Xboss |
| Căn cứ | Description | Mô tả chi tiết căn cứ. | Tùy chỉnh Xboss |
| Thêm lương | Salary Adjustment | Chọn hình thức điều chỉnh lương. | Tùy chỉnh Xboss |
| Tùy chọn | Salary Deduction | Chọn tùy chọn điều chỉnh. | Tùy chỉnh Xboss |
| Ngày | Days | Nhập số ngày điều chỉnh. | Tùy chỉnh Xboss |
| Số tiền | Amount | Nhập số tiền điều chỉnh. | Tùy chỉnh Xboss |
| Dựa trên | Based On | Chọn cơ sở điều chỉnh. | Tùy chỉnh Xboss |
| Hành động | Action | - | Tùy chỉnh Xboss |
| Quyết định | Decision | Chọn quyết định liên quan. | Tùy chỉnh Xboss |
| Mã NV | Code | Mã định danh nhân viên. | Tùy chỉnh Xboss |
| Người phê duyệt | Approver | Chọn người phê duyệt hồ sơ. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Các tiểu bang | Hệ thống điền | mặc định draft | - | Không sửa tay |
| Căn cứ | Người dùng nhập | - | Luôn bắt buộc | Khóa khi Các tiểu bang khác draft |
| Chỉ số màu | Người dùng nhập | - | - | Luôn sửa được |
| Nhân viên | Người dùng nhập | điền khi đổi Công ty | Luôn bắt buộc | Khóa khi Các tiểu bang khác draft |
| Công ty | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc trên màn hình | Khóa khi Các tiểu bang khác draft |
| Bộ phận | Người dùng nhập | điền khi đổi Công ty; điền khi đổi Nhân viên | - | Khóa khi Các tiểu bang khác draft |
| Chức vụ | Người dùng nhập | điền khi đổi Công ty; điền khi đổi Nhân viên | - | Khóa khi Các tiểu bang khác draft |
| Cấp khen thưởng | Người dùng nhập | mặc định Công ty | Luôn bắt buộc trên màn hình | Khóa khi Các tiểu bang khác draft |
| Quản lý | Người dùng nhập | điền khi đổi Nhân viên | - | Khóa khi Các tiểu bang khác draft |
| Quyết định số | Người dùng nhập | - | - | Khóa khi Các tiểu bang khác draft |
| Ngày trao thưởng | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Khóa khi Các tiểu bang khác draft |
| Đính kèm | Người dùng nhập | - | - | Khóa khi Các tiểu bang là action |
| Loại khen thưởng | Người dùng nhập | - | Luôn bắt buộc trên màn hình | Khóa khi Các tiểu bang khác draft |
| Hình thức khen thưởng | Người dùng nhập | - | - | Khóa khi Các tiểu bang khác draft |
| Bình luận của người quản lý | Người dùng nhập | - | - | Khóa khi Các tiểu bang khác draft |
| Căn cứ | Người dùng nhập | - | - | Khóa khi Các tiểu bang khác draft |
| Thêm lương | Tự lấy | lấy từ Hình thức khen thưởng; điền khi đổi Hình thức khen thưởng | - | Luôn sửa được |
| Tùy chọn | Người dùng nhập | mặc định fix_amount; điền khi đổi Hình thức khen thưởng | Luôn bắt buộc | Luôn sửa được |
| Ngày | Người dùng nhập | điền khi đổi Hình thức khen thưởng | Khi Tùy chọn là salary_day | Luôn sửa được |
| Số tiền | Người dùng nhập | điền khi đổi Hình thức khen thưởng | Khi Tùy chọn là fix_amount | Luôn sửa được |
| Dựa trên | Người dùng nhập | điền khi đổi Hình thức khen thưởng | Khi Tùy chọn là salary_day | Luôn sửa được |
| Hành động | Tự lấy | lấy từ Hình thức khen thưởng | - | Không sửa tay (tự tính hoặc tự lấy) |
| Quyết định | Người dùng nhập | - | - | Khóa khi Các tiểu bang khác draft |
| Mã NV | Tự lấy | lấy từ Nhân viên | - | Luôn sửa được |
| Người phê duyệt | Người dùng nhập | - | - | Khóa khi Các tiểu bang khác draft |

### Trường lựa chọn

Giá trị của Cấp khen thưởng:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Công ty | Cấp cho toàn công ty |
| Bộ phận | Cấp cho đơn vị bộ phận |

Giá trị của Dựa trên:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Lương cơ bản | Tính toán dựa trên lương cơ bản |
| Lương tổng | Tính toán dựa trên việc tính toán lương tổng |

## Giá trị tự động điền

Lúc tạo mới:
- Các tiểu bang: mặc định draft
- Công ty: mặc định tính lúc tạo mới [Code]
- Cấp khen thưởng: mặc định Công ty
- Ngày trao thưởng: mặc định tính lúc tạo mới [Code]
- Tùy chọn: mặc định fix_amount; điền khi đổi Hình thức khen thưởng

Khi chọn hoặc đổi trường trên form:
- Khi đổi Hình thức khen thưởng: hệ thống điền Thêm lương, Tùy chọn, Số tiền, Dựa trên, Ngày
- Khi đổi Công ty: hệ thống điền Bộ phận, Nhân viên, Chức vụ
- Khi đổi Nhân viên: hệ thống điền Bộ phận, Chức vụ, Quản lý

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Submit | ẩn khi Các tiểu bang không thuộc [draft] | - | Tùy chỉnh Xboss | có |
| Confirm | ẩn khi Các tiểu bang không thuộc [to_confirm] | - | Tùy chỉnh Xboss | có |
| Approve | ẩn khi Các tiểu bang không thuộc [to_approve] | - | Tùy chỉnh Xboss | có |
| Cancel | ẩn khi Các tiểu bang không thuộc [to_confirm, to_approve, validate] | - | Tùy chỉnh Xboss | có |
| Set to Draft | ẩn khi Các tiểu bang không thuộc [to_confirm, cancel] | - | Tùy chỉnh Xboss | có |

#### Submit
- Kích hoạt: nút Submit trên Khen thưởng
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Các tiểu bang không thuộc [draft]. Thiếu thì hệ thống báo "Cannot submit awards, you are not allow to do this action"
- Các bước xử lý:
  1. Hệ thống kiểm tra quyền thực hiện hành động chuyển trạng thái sang xác nhận
  2. Hệ thống chuyển trạng thái chứng từ sang xác nhận
  3. Hệ thống cập nhật hoạt động
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trạng thái thay đổi; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: ghi chatter
- Hoàn tác: không hoàn tác được

#### Set to Draft
- Kích hoạt: nút Set to Draft trên Khen thưởng
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Các tiểu bang không thuộc [to_confirm, cancel]. Thiếu thì hệ thống báo "Cannot set draft award, you are not allow to do this action"
- Các bước xử lý:
  1. Kiểm tra quyền thực hiện hành động chuyển trạng thái sang nháp
  2. Kiểm tra điều kiện thay đổi trạng thái
  3. Chuyển trạng thái sang nháp
  4. Cập nhật hoạt động
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trạng thái đổi thành nháp; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: cập nhật hoạt động
- Hoàn tác: không hoàn tác được

#### Confirm
- Kích hoạt: nút Confirm trên Khen thưởng
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Các tiểu bang không thuộc [to_confirm]. Thiếu thì hệ thống báo "Cannot confirm awards, you are not allow to do this action"
- Các bước xử lý:
  1. Hệ thống kiểm tra quyền thực hiện hành động xác nhận
  2. Hệ thống kiểm tra điều kiện chuyển đổi trạng thái
  3. Hệ thống chuyển đổi trạng thái sang Chờ phê duyệt
  4. Hệ thống cập nhật hoạt động
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trạng thái thay đổi; sinh không có; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Cancel
- Kích hoạt: nút Cancel trên Khen thưởng
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Các tiểu bang không thuộc [to_confirm, to_approve, validate]. Thiếu thì hệ thống báo "Cannot cancel awards, you are not allow to do this action"
- Các bước xử lý:
  1. Kiểm tra quyền thay đổi trạng thái sang hủy
  2. Chuyển trạng thái sang hủy
  3. Cập nhật hoạt động
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trạng thái thay đổi; sinh không có; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Approve
- Kích hoạt: nút Approve trên Khen thưởng
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Các tiểu bang không thuộc [to_approve]. Thiếu thì hệ thống báo "Cannot approve awards, you are not allow to do this action"
- Các bước xử lý:
  1. Hệ thống kiểm tra quyền thực hiện hành động phê duyệt.
  2. Hệ thống kiểm tra xem trạng thái mới có thể chuyển đổi được không.
  3. Hệ thống chuyển trạng thái sang phê duyệt.
  4. Hệ thống cập nhật hoạt động.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trạng thái đổi thành phê duyệt; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: cập nhật hoạt động
- Hoàn tác: không hoàn tác được

#### Lưu thay đổi
- Kích hoạt: tự động khi lưu thay đổi
- Ai được chạy: không có
- Điều kiện trước: trạng thái và dữ liệu bắt buộc chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống kiểm tra trạng thái mới của Khen thưởng.
  2. Hệ thống kiểm tra quyền của người dùng hiện tại.
  3. Hệ thống kiểm tra mối quan hệ giữa nhân viên và người dùng hiện tại.
  4. Hệ thống xác nhận trạng thái chuyển đổi hợp lệ.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]; chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Xóa
- Kích hoạt: tự động khi xóa
- Ai được chạy: không có
- Điều kiện trước: trạng thái phải là Dự thảo. Thiếu thì hệ thống báo "Cannot delete award not in draft"
- Các bước xử lý:
  1. Hệ thống kiểm tra trạng thái của chứng từ.
  2. Nếu không phải trạng thái Dự thảo, hệ thống dừng xử lý và hiển thị thông báo lỗi.
  3. Nếu hợp lệ, hệ thống thực hiện xóa chứng từ.
- Dữ liệu tự lấy: không có
- Kết quả: xóa chứng từ; không có
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Tạo mới
- Kích hoạt: tự động khi tạo mới
- Ai được chạy: không có
- Điều kiện trước: trạng thái không được là xác nhận. Thiếu thì hệ thống báo "Cannot create a award with validated status. A award need confirm to become validate"
- Các bước xử lý:
  1. Hệ thống kiểm tra trạng thái của Khen thưởng
  2. Nếu trạng thái là xác nhận, hệ thống chặn hành động tạo mới
- Dữ liệu tự lấy: không có
- Kết quả: không có
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

Không có công thức tính riêng.

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

Không có quy tắc chặn riêng được khai báo bằng ràng buộc hay thông báo lỗi trong code.

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Các tiểu bang | - | Không sửa tay |
| Căn cứ | Draft | Cho phép sửa |
| Nhân viên | Draft | Cho phép sửa |
| Công ty | Draft | Cho phép sửa |
| Bộ phận | Draft | Cho phép sửa |
| Chức vụ | Draft | Cho phép sửa |
| Cấp khen thưởng | Draft | Cho phép sửa |
| Quản lý | Draft | Cho phép sửa |
| Quyết định số | Draft | Cho phép sửa |
| Ngày trao thưởng | Draft | Cho phép sửa |
| Đính kèm | Action | Cho phép sửa |
| Loại khen thưởng | Draft | Cho phép sửa |
| Hình thức khen thưởng | Draft | Cho phép sửa |
| Bình luận của người quản lý | Draft | Cho phép sửa |
| Quyết định | Draft | Cho phép sửa |
| Người phê duyệt | Draft | Cho phép sửa |
| Hành động | - | Không sửa tay (tự tính hoặc tự lấy) |

Chi tiết thêm/xóa:
*   Thêm: Chưa xác định [?]
*   Xóa: Hệ thống chỉ cho phép xóa chứng từ khi chứng từ ở trạng thái Draft. Nếu xóa khi chứng từ ở trạng thái khác, hệ thống báo lỗi "Cannot delete award not in draft".

> **Lưu ý:** Các trường như Căn cứ, Nhân viên, Công ty, Bộ phận, Chức vụ, Cấp khen thưởng, Quản lý, Quyết định số, Ngày trao thưởng, Loại khen thưởng, Hình thức khen thưởng, Bình luận của người quản lý, Quyết định và Người phê duyệt đều bị khóa khi trạng thái khác **Draft**.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Mức tin cậy: [?]

### Tự động chạy và thông báo

Hệ thống không có cấu hình chạy tự động cho nghiệp vụ này.

Hành động tự động
Hệ thống không có hành động tự động nào được thiết lập cho chứng từ Khen thưởng.

Email
Hệ thống không gửi email tự động cho chứng từ Khen thưởng.

Việc cần làm
Hệ thống không tạo việc cần làm tự động cho chứng từ Khen thưởng.

Ghi theo dõi trên chứng từ
Hệ thống ghi theo dõi các thay đổi sau trên chứng từ Khen thưởng:
* Các tiểu bang
* Nhân viên
* Cấp khen thưởng
* Ngày trao thưởng
* Loại khen thưởng
* Hình thức khen thưởng
* Bình luận của người quản lý
* Căn cứ
* Tùy chọn
* Ngày
* Số tiền
* Dựa trên

Tác động phụ
Hệ thống cập nhật hoạt động cho các loại sau:
* Phản hồi hoạt động
* Lập lịch hoạt động
* Xóa hoạt động

## Liên kết phân hệ khác

Không có phát sinh sang phân hệ khác trong dữ kiện.

## Báo cáo liên quan

Mở tại: không có
Ai xem được: không có
Tham số lọc: không có
Nguồn dữ liệu: không có
Điều kiện chọn dòng: không có
Định dạng: không có
Khổ giấy: không có
In nhiều bản ghi ra một tài liệu hay gộp: không có
Ngôn ngữ in: không có
Có lưu bản in thành tệp đính kèm không: không có

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| user | có | có | - | - |
| Hr Award User | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Người dùng cơ bản chỉ thấy các bản ghi mà nhân viên sở hữu hoặc nhân viên cấp dưới trực tiếp sở hữu. Người dùng thuộc nhóm Người dùng khen thưởng có quyền xem và tạo bản ghi nhưng chỉ được chỉnh sửa hoặc xóa các bản ghi do chính họ tạo ra hoặc thuộc quyền sở hữu của họ.

Quy tắc lọc áp dụng cho mọi người trong nhóm. Hệ thống gộp quyền truy cập mẫu dữ liệu từ các nhóm mà người dùng tham gia; các quy tắc toàn cục phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện. Bản ghi có trường công ty và hệ thống áp dụng quy tắc lọc theo công ty để đảm bảo người dùng chỉ thấy dữ liệu của công ty đang chọn. Các trường, nút và menu được ẩn dựa trên nhóm quyền của người dùng. Hệ thống thực hiện các tác vụ vượt phân quyền cho chức năng cập nhật hoạt động.

Vai trò Quản trị viên khen thưởng có quyền đầy đủ trên mẫu dữ liệu [?].
Vai trò Người dùng cơ bản có quyền đọc và ghi nhưng không có quyền tạo và xóa [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-023 | Hệ thống sử dụng quyền hệ thống để thực hiện các hành vi cập nhật hoạt động khi trạng thái của bản ghi được thay đổi. Việc sử dụng quyền hệ thống được thực hiện tại các bước xác nhận, phê duyệt và hoàn tất. | Việc sử dụng quyền lặp lại quyền hệ thống có thể gây khó khăn cho việc nâng cấp hệ thống sau này. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_award.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì hành vi này là cần thiết để đảm bảo quyền truy cập đến các hoạt động liên quan đến quy trình phê duyệt. |
| HT-NS-024 | Trường Code không xuất hiện trên giao diện người dùng. | Việc thiếu hiển thị không ảnh hưởng đến tính năng nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_award.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho mục đích nội bộ hoặc ẩn trên giao diện. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/hr_award.md](../../_tech/nhan_su_luong/hr_award.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
