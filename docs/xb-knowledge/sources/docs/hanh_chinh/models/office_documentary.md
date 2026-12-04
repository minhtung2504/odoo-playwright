---
title: Văn bản
linh_vuc: -
loai: chung_tu
model: office.documentary
do_tin_cay: Code+View
cap_nhat: 2026-11-26
---
# Văn bản

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-26 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Hệ thống quản lý văn bản hành chính với các loại văn bản như nội bộ, đến, đi, công ty và chủ tịch.
- [Ai thao tác](#phân-quyền): Người quản trị công văn và người phụ trách văn bản.
- [Quy trình](#quy-trình): Nháp, Trình, Đã duyệt, Đã hoàn thành, Từ chối, Đã hủy.
- [Trường và công thức chính](#công-thức-tính): Mã phát hành tự động tạo dựa trên ngày phát hành và số thứ tự.
- [Nút chính](#nút-bấm-và-chức-năng): Submit, Approve, Refuse, Mark as Done, Cancel, Set to Draft, Gửi Email, Gửi Lại Email, Assign Task, Sent a Task, Mở tài liệu, Create Outgoing Document, Incoming Document, Xem tài liệu, Xem danh sách nhiệm vụ.
- [Chặn chính](#quy-tắc-chặn): Hệ thống khóa các trường dữ liệu khi trạng thái khác Nháp trừ một số trường cho phép sửa khi là người phụ trách.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): Hệ thống cho phép mời người theo dõi thông qua văn bản và tạo chứng từ Mời người theo báo.

## Hỏi đáp nhanh

#### Văn bản: Nhấn nút Submit thì hệ thống làm gì?
Cách hỏi khác: Nút Submit có tác dụng gì; Khi bấm Submit hệ thống sẽ chuyển trạng thái thế nào
Hệ thống chuyển văn bản sang trạng thái Trình. Điều kiện áp dụng là trạng thái hiện tại phải khác Nháp.
Xem mục Quy trình

#### Tại sao không thể xóa văn bản khi đang ở trạng thái Đã duyệt?
Cách hỏi khác: Tại sao hệ thống báo lỗi khi xóa văn bản; Tại sao không xóa được văn bản
Hệ thống chỉ cho phép xóa chứng từ khi đang ở trạng thái Nháp. Nếu xóa ở trạng thái khác, hệ thống sẽ báo lỗi: `Code [mã chứng từ] code already exists`.
Xem mục Sửa và xóa theo trạng thái

#### Làm thế nào để đưa văn bản về trạng thái Nháp?
Cách hỏi khác: Cách đưa văn bản về bản nháp; Làm sao để Set to Draft
Nhấn nút Set to Draft. Điều kiện áp dụng là trạng thái hiện tại phải khác Đã hủy.
Xem mục Đưa về bản nháp

#### Văn bản: Nhấn nút Mark as Done thì hệ thống làm gì?
Cách hỏi khác: Nút Mark as Done dùng để làm gì; Khi bấm Mark as Done hệ thống cập nhật gì
Hệ thống chuyển văn bản sang trạng thái Đã hoàn thành và tự động cập nhật trường Ngày gửi. Điều kiện áp dụng là trạng thái hiện tại không thuộc (Nháp, Đã duyệt) hoặc loại văn bản là Nhập về và đang ở trạng thái Nháp.
Xem mục Đánh dấu hoàn thành

#### Làm thế nào để gửi lại Email cho văn bản?
Cách hỏi khác: Cách gửi lại email; Làm sao để thực hiện Gửi Lại Email
Nhấn nút Gửi Lại Email và xác nhận thông báo "Bạn có chắc muốn gửi lại email không?". Điều kiện áp dụng là văn bản phải ở trạng thái Đã hoàn thành và không phải là Resend. Hệ thống sẽ tự động cập nhật trường Ngày gửi.
Xem mục Gửi lại Email

#### Văn bản: Làm thế nào để xem danh sách nhiệm vụ?
Cách hỏi khác: Xem danh sách nhiệm vụ ở đâu; Cách xem nhiệm vụ liên kết
Nhấn nút Xem nhiệm vụ để xem danh sách nhiệm vụ.
Xem mục Giao nhiệm vụ

#### Văn bản: Số lượng tài liệu được tính như thế nào?
Cách hỏi khác: Cách hệ thống đếm số lượng tài liệu; Công thức tính số lượng tài liệu?
Số lượng tài liệu bằng số lượng bản ghi trong danh sách tài liệu liên kết.
Xem mục Công thức tính

#### Văn bản: Trường First Pdf Data lấy dữ liệu từ đâu?
Cách hỏi khác: Dữ liệu PDF đầu tiên lấy từ đâu?; First Pdf Data lấy từ đâu?
Hệ thống lấy dữ liệu của tệp tin đầu tiên có định dạng PDF trong danh sách đính kèm. Nếu không có tệp đính kèm hoặc không có tệp nào là PDF, trường này sẽ trống.
Xem mục Công thức tính

#### Văn bản: Ai có quyền từ chối văn bản?
Cách hỏi khác: Điều kiện để từ chối văn bản là gì?; Ai được phép từ chối?
Người dùng được quyền từ chối nếu thỏa mãn điều kiện: (Tình trạng khác 'đã duyệt' VÀ Người tạo là người đang đăng nhập) HOẶC Là người phụ trách HOẶC Là người quản trị công văn. Nếu Tình trạng là 'đã duyệt', quyền này bị loại bỏ trừ khi người dùng thuộc nhóm quản trị hoặc phụ trách.
Xem mục Công thức tính

#### Văn bản: Trường Ngày gửi được cập nhật khi nào?
Cách hỏi khác: Khi nào hệ thống tự động cập nhật Ngày gửi?; Cách cập nhật Ngày gửi?
Hệ thống tự động cập nhật Ngày gửi khi người dùng nhấn nút Mark as Done hoặc Gửi Email hoặc Gửi Lại Email.
Xem mục Quy trình

#### Văn bản: Các trường nào không thể sửa sau khi đã lưu?
Cách hỏi khác: Trường nào bị khóa không cho sửa?; Có những trường nào không cho chỉnh sửa thủ công?
Các trường Trạng thái, Process và Process Compute không cho phép chỉnh sửa thủ công. Ngoài ra, nhiều trường khác như Mã phát hành, Số công văn đến, Ngày nhận sẽ bị khóa khi Trạng thái khác Nháp.
Xem mục Sửa và xóa theo trạng thái

#### Văn bản: Hệ thống có gửi thông báo hay lập lịch gì khi gửi văn bản không?
Cách hỏi khác: Các tác động phụ khi gửi văn bản là gì?; Gửi văn bản có thông báo gì không?
Hệ thống thực hiện các tác động phụ sau: Gửi thông báo tin nhắn khi có hoạt động xử lý tài liệu đính kèm và Lập lịch hoạt động khi thực hiện hành động gửi văn bản.
Xem mục Tự động chạy và thông báo

#### Văn bản: Hành động mời người theo dõi có liên kết với phân hệ nào không?
Cách hỏi khác: Mời người theo dõi có tạo ra chứng từ nào không?; Liên kết phân hệ của hành động mời người theo dõi?
Hệ thống cho phép thực hiện hành động mời người theo dõi thông qua Văn bản. Khi thực hiện hành động này, hệ thống tạo ra một chứng từ khác là Mời người theo dõi. Các bút toán hoặc phiếu kho phát sinh sang kế toán, kho, dự án, lương chưa xác định [?].
Xem mục Liên kết phân hệ khác

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập các loại văn bản tại menu:
Documents ‣ Documentary ‣ Internal Notification
Documents ‣ Documentary ‣ Incoming Documentary
Documents ‣ Documentary ‣ Outgoing Documentary
Documents ‣ Documentary ‣ Company Documentary
Documents ‣ Documentary ‣ Chairman Documentary

Danh mục cần khai báo trước:
- Người chủ trì
- Người soạn thảo
- Người duyệt
- Loại công văn
- Thư mục lưu trữ
- Thu mục gốc
- Vị trí lưu trữ
- Đơn vị phát hành
- Công ty
- Công trình/Vụ việc
- Tình trạng
- Văn bản đến liên quan
- Người phụ trách
- Department
- User Job
- Approval Job

Tham số cần bật: không có.

Cách cấp số chứng từ: không có.

## Quy trình

Nháp -> Trình -> Đã duyệt -> Đã hoàn thành / Từ chối / Đã hủy

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Nháp | Trình | Submit | - | Trạng thái khác Nháp |
| Trình | Đã duyệt | Approve | - | Trạng thái khác Trình hoặc (không Là người phụ trách và không Là người quản trị công văn) |
| Nháp | Đã hoàn thành | Mark as Done | - | Trạng thái không thuộc (Nháp, Đã duyệt) hoặc (Loại khác Nhập về và Trạng thái là Nháp) |
| Nháp | Đã hủy | Cancel | - | Trạng thái khác Trình hoặc không Là người phụ trách |
| Đã duyệt | Đã hoàn thành | Mark as Done | - | Trạng thái không thuộc (Nháp, Đã duyệt) hoặc (Loại khác Nhập về và Trạng thái là Nháp) |
| Đã duyệt | Từ chối | Refuse | - | Trạng thái không thuộc (Trình, Đã duyệt) hoặc không Được từ chối |
| Đã hủy | Nháp | Set to Draft | - | Trạng thái khác Đã hủy |

> **Lưu ý:** Các nút Submit, Approve, Refuse, Mark as Done, Cancel và Set to Draft có điều kiện hiển thị dựa trên trạng thái hiện tại của Văn bản.

Các bước chính của chức năng:
1. Tạo mới Văn bản với trạng thái Nháp.
2. Nhấn nút Submit để chuyển sang trạng thái Trình.
3. Người quản trị hoặc người phụ trách nhấn Approve để duyệt Văn bản.
4. Nhấn Mark as Done để hoàn thành Văn bản. Hệ thống tự động cập nhật Ngày gửi.
5. Nhấn Cancel để hủy Văn bản hoặc Set to Draft để đưa về trạng thái Nháp.
6. Nhấn Refuse nếu Văn bản không được duyệt.
7. Nhấn Gửi Email khi Văn bản ở trạng thái Đã hoàn thành hoặc Nháp. Hệ thống tự động cập nhật Ngày gửi.
8. Nhấn Gửi Lại Email khi Văn bản ở trạng thái Đã hoàn thành và không phải là Resend. Hệ thống tự động cập nhật Ngày gửi.
9. Nhấn Assign Task để giao việc.
10. Nhấn Sent a Task khi có nhiệm vụ liên kết hoặc trạng thái không thuộc (Đã duyệt, Đã hoàn thành).
11. Nhấn Mở tài liệu khi Số lượng tài liệu là 0.
12. Nhấn Create Outgoing Document theo điều kiện trên màn hình.
13. Nhấn Incoming Document theo điều kiện trên màn hình.
14. Nhấn Xem tài liệu đi khi Loại khác Nhập về hoặc không Outgoing Count.
15. Nhấn Xem danh sách nhiệm vụ để xem danh sách nhiệm vụ.

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới văn bản
1. Chọn menu Incoming Documentary hoặc Outgoing Documentary để bắt đầu quy trình.
2. Nhấn nút Incoming Document hoặc Create Outgoing Document tùy theo loại văn bản cần khởi tạo.
3. Điền các thông tin bắt buộc bao gồm: Trích Yếu, Ngày nhận, Thư mục lưu trữ, Công ty và Trạng thái.
4. Nhấn nút Submit để chuyển văn bản sang trạng thái chờ xử lý.
Kết quả: Văn bản được tạo mới và chuyển sang trạng thái chờ duyệt.

### Duyệt văn bản
1. Kiểm tra nội dung văn bản tại trạng thái Trình.
2. Nhấn nút Approve để phê duyệt văn bản.
Kết quả: Văn bản chuyển sang trạng thái Đã duyệt.

### Từ chối văn bản
1. Kiểm tra văn bản tại trạng thái phù hợp với điều kiện từ chối.
2. Nhấn nút Refuse để từ chối văn bản.
Kết quả: Văn bản được chuyển sang trạng thái từ chối.

### Hủy văn bản
1. Kiểm tra văn bản tại trạng thái khác Trình và không phải là Người phụ trách.
2. Nhấn nút Cancel để hủy văn bản.
Kết quả: Văn bản chuyển sang trạng thái Đã hủy.

### Đưa về bản nháp
1. Kiểm tra văn bản tại trạng thái khác Đã hủy.
2. Nhấn nút Set to Draft để đưa văn bản về trạng thái Nháp.
Kết quả: Văn bản được đưa về trạng thái Nháp.

### Đánh dấu hoàn thành
1. Kiểm tra văn bản tại trạng thái không thuộc Nháp, Đã duyệt hoặc văn bản loại Nhập về đang ở trạng thái Nháp.
2. Nhấn nút Mark as Done.
Kết quả: Hệ thống cập nhật trường Ngày gửi.

### Gửi Email
1. Kiểm tra văn bản tại trạng thái Đã hoàn thành, Nháp hoặc loại Nhập về.
2. Nhấn nút Gửi Email.
Kết quả: Hệ thống cập nhật trường Ngày gửi.

### Gửi lại Email
1. Kiểm tra văn bản tại trạng thái Đã hoàn thành và không phải là Resend.
2. Nhấn nút Gửi Lại Email.
3. Xác nhận thông báo "Bạn có chắc muốn gửi lại email không?".
Kết quả: Hệ thống cập nhật trường Ngày gửi.

### Giao nhiệm vụ
1. Nhấn nút Assign Task để gán nhiệm vụ cho người phụ trách.
2. Nhấn nút Sent a Task để gửi thông báo nhiệm vụ khi văn bản chưa ở trạng thái Đã duyệt, Đã hoàn thành hoặc khi người dùng không phải là Người phụ trách và không phải là Người quản trị công văn.
3. Nhấn nút Xem nhiệm vụ để xem danh sách nhiệm vụ liên kết.
Kết quả: Nhiệm vụ được gán và gửi đến người phụ trách.

### Xem tài liệu
1. Nhấn nút Xem tài liệu khi số lượng tài liệu bằng 0.
2. Nhấn nút Xem tài liệu đi khi loại văn bản khác Nhập về hoặc không có Outgoing Count.
Kết quả: Hệ thống hiển thị tài liệu liên quan.

## Kịch bản minh họa

Kịch bản này mô tả quy trình xử lý một văn bản thông thường từ khi khởi tạo đến khi hoàn thành.

1. Khởi tạo: Người dùng tạo mới Văn bản với trạng thái Nháp.
2. Trình duyệt: Người dùng nhấn nút Submit để chuyển trạng thái sang Trình. Hệ thống thực hiện các bước sau:
    - Xác định người nhận thông báo hoạt động (người phê duyệt hoặc người dùng hiện tại).
    - Lập lịch hoạt động với loại hoạt động là dữ liệu cần xem xét, ngày hết hạn lấy từ trường Ngày hết hạn.
    - Cập nhật các tệp đính kèm: Hệ thống lọc các tệp đính kèm còn lại (không có kích thước tệp), tạo các bản ghi tài liệu mới và thực hiện lưu trữ tài liệu.
    - Cập nhật trạng thái văn bản thành Trình.
    - Cập nhật các trường dữ liệu và thực hiện các xử lý sau khi ghi: So sánh danh sách người xử lý liên quan và danh sách theo dõi, đăng ký/hủy đăng ký nhận thông báo và gửi lời mời theo dõi nếu có thay đổi.
    - Kết quả: Trạng thái đổi thành Trình; sinh tài liệu ở trạng thái chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình.
3. Phê duyệt: Người quản trị hoặc người phụ trách nhấn nút Approve để duyệt Văn bản. Trạng thái chuyển sang Đã duyệt.
4. Hoàn thành: Người dùng nhấn nút Mark as Done để hoàn thành Văn bản. Hệ thống thực hiện các bước sau:
    - Kiểm tra các bản ghi có trạng thái là Nháp và các bản ghi Đã duyệt nhưng thiếu bằng chứng tác vụ.
    - Lọc ra các bản ghi hợp lệ và thực thi hành động hoàn thành.
    - Cập nhật Ngày gửi cho các bản ghi loại khác Nhập về nếu chưa có ngày gửi.
    - Xử lý các tệp đính kèm: Cập nhật ID tài nguyên và mô hình, lọc các tệp cần xử lý, bỏ qua các tệp trống, tạo các bản ghi tài liệu mới và đưa tài liệu vào vị trí lưu trữ.
    - Cập nhật trạng thái của các bản ghi hợp lệ sang Đã hoàn thành.
    - Gửi thông báo hoạt động và hiển thị thông báo tổng kết (số lượng bản ghi đã hoàn thành, các tệp đính kèm trống bị bỏ qua, các bản ghi không thuộc trạng thái cho phép).
    - Kết quả: Trạng thái đổi thành Đã hoàn thảo; bút toán Nợ/Có theo trường cấu hình.
    - Dữ liệu tự lấy: Ngày gửi lấy từ hệ thống (nếu chưa có dữ liệu và loại bản ghi khác Nhập về).

### Quy trình xử lý Văn bản bị từ chối

Kịch bản này mô tả quy trình xử lý khi Văn bản không được phê duyệt.

1. Khởi tạo: Người dùng tạo mới Văn bản với trạng trạng thái Nháp.
2. Trình duyệt: Người dùng nhấn nút Submit để chuyển trạng thái sang Trình. Hệ thống thực hiện các bước lập lịch hoạt động, xử lý tệp đính kèm và cập nhật trạng thái thành Trình.
3. Từ chối: Người dùng nhấn nút Refuse nếu Văn bản không được duyệt.
    - Điều kiện: Hệ thống xác định quyền được từ chối dựa trên các điều kiện: (Tình trạng khác 'đã duyệt' VÀ Người tạo là người đang đăng nhập) HOẶC Là người phụ trách HOẶC Là người quản trị công văn.
    - Kết quả: Trạng thái đổi thành Từ chối; bút toán Nợ/Có theo trường cấu hình.
4. Đưa về Nháp: Người dùng nhấn nút Set to Draft để đưa văn bản về trạng thái Nháp. Hệ thống thực hiện các bước sau:
    - Xóa các hoạt động lịch trình liên quan đến dữ liệu cần xem xét của người dùng hiện tại.
    - Cập nhật trạng thái của Văn bản thành Nháp.
    - Xóa dữ liệu người dùng và ngày hết hạn của Văn bản.
    - Kết quả: Trạng thái đổi thành Nháp; bút toán Nợ/Có theo trường cấu hình.
    - Tác động phụ: Hệ thống gửi lời mời theo dõi cho người nhận nếu có thay đổi ở các trường loại nhận, người nhận, nhóm nhận, phòng ban nhận hoặc nhân viên nhận.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (67 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Mã phát hành | Code | - | Tùy chỉnh Xboss |
| Số công văn đến | Internal Code | - | Tùy chỉnh Xboss |
| Trích Yếu | Name | - | Tùy chỉnh Xboss |
| Ngày nhận | Receipt Date | - | Tùy chỉnh Xboss |
| Ngày gửi | Sent Date | - | Tùy chỉnh Xboss |
| Ngày bắt đầu | Start Date | - | Tùy chỉnh Xboss |
| Ngày kết thúc | End Date | - | Tùy chỉnh Xboss |
| Ngày phát hành | Date Issued | - | Tùy chỉnh Xboss |
| Người chủ trì | Person in Charge | - | Tùy chỉnh Xboss |
| Người soạn thảo | Creator | - | Tùy chỉnh Xboss |
| Người duyệt | Approver | - | Tùy chỉnh Xboss |
| Số lượng bản sao | Number Of Copy | - | Tùy chỉnh Xboss |
| Tóm tắt | Summary | - | Tùy chỉnh Xboss |
| Số trang | Number Of Page | - | Tùy chỉnh Xboss |
| Độ ưu tiên | Priority | - | Tùy chỉnh Xboss |
| Loại | Type | - | Tùy chỉnh Xboss |
| Loại công văn | Document Type | - | Tùy chỉnh Xboss |
| Thẻ phân loại | Tag Ids | - | Tùy chỉnh Xboss |
| Thư mục lưu trữ | Workspace | - | Tùy chỉnh Xboss |
| Thu mục gốc | Root Workspace | - | Tùy chỉnh Xboss |
| Vị trí lưu trữ | Storage Location | - | Tùy chỉnh Xboss |
| Tài liệu | Document Ids | - | Tùy chỉnh Xboss |
| Số lượng tài liệu | Count Document | - | Tùy chỉnh Xboss |
| Nội dung | Content | - | Tùy chỉnh Xboss |
| Đơn vị phát hành | Sender Id | - | Tùy chỉnh Xboss |
| Hình thức nhận | Receive Type | - | Tùy chỉnh Xboss |
| Người tiếp nhận | Receiver Ids | - | Tùy chỉnh Xboss |
| Đội/nhóm tiếp nhận | Receiver Team Ids | - | Tùy chỉnh Xboss |
| Phòng/ban tiếp nhận | Receiver Department Ids | - | Tùy chỉnh Xboss |
| Nhân viên tiếp nhận | Receiver Employee Ids | - | Tùy chỉnh Xboss |
| Đang hoạt động | Active | - | Tùy chỉnh Xboss |
| Công ty | Company Id | - | Tùy chỉnh Xboss |
| Ngày hạn chót | Date Deadline | - | Tùy chỉnh Xboss |
| Đính kèm | Attachments | - | Tùy chỉnh Xboss |
| Trạng thái | Status | - | Tùy chỉnh Xboss |
| Là người phụ trách | Is Responsible | - | Tùy chỉnh Xboss |
| Được từ chối | Can Refuse | - | Tùy chỉnh Xboss |
| Là người quản trị công văn | Is Documentary Admin | - | Tùy chỉnh Xboss |
| Các nhiệm vụ liên kết | Linked Tasks | - | Tùy chỉnh Xboss |
| Số lượng nhiệm vụ liên kết | Linked Task Count | - | Tùy chỉnh Xboss |
| Thực hiện cần đính kèm chứng minh | Need Attachment When Processing | Xác định yêu cầu đính kèm chứng minh. | Tùy chỉnh Xboss |
| Công trình/Vụ việc | Analytic/Project | Chọn công trình hoặc vụ việc liên quan. | Tùy chỉnh Xboss |
| Người liên quan | Person in Charge | Hiển thị danh sách người liên quan. | Tùy chỉnh Xboss |
| Tình trạng | Status | Hiển thị trạng thái công việc. | Tùy chỉnh Xboss |
| Hạn chót | Represent Task Deadline | Hiển thị hạn chót của công việc. | Tùy chỉnh Xboss |
| Tình trạng | Represent Task Stage | Chọn trạng thái của công việc. | Tùy chỉnh Xboss |
| Đính kèm trên Task | Task Attachments | Chọn các tệp đính kèm của công việc. | Tùy chỉnh Xboss |
| Văn bản đến liên quan | Related Incoming Document | Chọn văn bản đến liên quan. | Tùy chỉnh Xboss |
| Outgoing Document Ids | Outgoing Document Ids | Danh sách các văn bản đi. | Tùy chỉnh Xboss |
| Outgoing Count | Outgoing Count | Số lượng văn bản đi. | Tùy chỉnh Xboss |
| Số văn bản liên quan | Related Document Number | Số văn bản liên quan nội bộ. | Tùy chỉnh Xboss |
| Incoming Code | Incoming Code | Mã văn bản đến. | Tùy chỉnh Xboss |
| Trích yếu Văn bản liên quan | Related Document Name | Trích yếu văn bản đến. | Tùy chỉnh Xboss |
| Phát hành đến | Receiver | Danh sách người tiếp nhận. | Tùy chỉnh Xboss |
| Đơn vị phát hành | Sender | Đơn vị phát hành văn bản. | Tùy chỉnh Xboss |
| Người phụ trách | Responsible Person | Chọn người phụ trách. | Tùy chỉnh Xboss |
| Department | Department | Chọn bộ phận tạo lập. | Tùy chỉnh Xboss |
| Process | Process | Chọn quy trình xử lý. | Tùy chỉnh Xboss |
| Process Compute | Process Compute | Tính toán ngày hạn chót. | Tùy chỉnh Xboss |
| Handler | Handler | Hiển thị người chủ trì. | Tùy chỉnh Xboss |
| Date Deadline | Date Deadline | Hiển thị ngày hạn chót. | Tùy chỉnh Xboss |
| Resend | Resend | Đánh dấu yêu cầu gửi lại. | Tùy chỉnh Xboss |
| User Job | User Job | Chọn công việc của người dùng. | Tùy chỉnh Xboss |
| Approval Job | Approval Job | Chọn công việc phê duyệt. | Tùy chỉnh Xboss |
| Supporters | Supporters | Danh sách người hỗ trợ. | Tùy chỉnh Xboss |
| Followers | Followers | Danh sách người theo dõi. | Tùy chỉnh Xboss |
| First Pdf Data | First Pdf Data | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Mã phát hành | Tự tính | tự tính từ Ngày phát hành (có lưu) | - | Khóa khi Trạng thái khác Nháp hoặc luôn khóa trên một số màn hình |
| Số công văn đến | Người dùng nhập | - | - | Khóa khi Trạng thái khác Nháp |
| Trích Yếu | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Ngày nhận | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Khóa khi Trạng thái khác Nháp |
| Ngày gửi | Người dùng nhập | mặc định False | Khi Trạng thái khác Nháp | Khóa khi Trạng thái khác Nháp hoặc Trạng thái là Đã hoàn thành |
| Ngày bắt đầu | Người dùng nhập | - | - | Khóa khi Trạng thái khác Nháp |
| Ngày kết thúc | Người dùng nhập | - | - | Khóa khi Trạng thái khác Nháp |
| Ngày phát hành | Người dùng nhập | - | Luôn bắt buộc trên màn hình | Khóa khi Trạng thái khác Nháp và Loại là Nhập về hoặc Trạng thái khác Nháp |
| Người chủ trì | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Khi Trạng thái khác Nháp và Loại là Nhập về | Khóa khi Trạng thái khác Nháp hoặc Trạng thái khác Trình |
| Người soạn thảo | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Khóa khi Trạng thái khác Nháp |
| Người duyệt | Người dùng nhập | - | - | Khóa khi Trạng thái khác Nháp hoặc luôn khóa trên một số màn hình |
| Số lượng bản sao | Người dùng nhập | - | - | Khóa khi Trạng thái khác Nháp |
| Tóm tắt | Người dùng nhập | - | - | Luôn sửa được |
| Số trang | Người dùng nhập | - | - | Khóa khi Trạng thái khác Nháp |
| Độ ưu tiên | Người dùng nhập | mặc định Bình thường | - | Khóa khi không Là người phụ trách |
| Loại | Người dùng nhập | mặc định theo màn hình hoặc nút mở chứng từ | - | Luôn sửa được |
| Loại công văn | Người dùng nhập | - | - | Khóa khi Trạng thái khác Nháp |
| Thẻ phân loại | Người dùng nhập | - | - | Khóa khi Trạng thái khác Nháp |
| Thư mục lưu trữ | Người dùng nhập | tự điền lúc tạo mới | Luôn bắt buộc | Khóa khi Trạng thái khác Nháp |
| Thu mục gốc | Tự tính | tự tính từ Loại, Loại, Loại, Công ty (có lưu) | - | Luôn sửa được |
| Vị trí lưu trữ | Người dùng nhập | - | - | Khóa khi Trạng thái khác Nháp |
| Tài liệu | Người dùng nhập | - | - | Luôn sửa được |
| Số lượng tài liệu | Tự tính | tự tính | - | Luôn sửa được |
| Nội dung | Người dùng nhập | - | - | Khóa khi không Là người phụ trách |
| Đơn vị phát hành | Người dùng nhập | - | - | Khóa khi Trạng thái khác Nháp hoặc Trạng thái khác Nháp và Loại là Nhập về |
| Hình thức nhận | Người dùng nhập | - | - | Khóa khi Trạng thái khác Nháp |
| Người tiếp nhận | Người dùng nhập | - | - | Khóa khi Trạng thái khác Nháp |
| Đội/nhóm tiếp nhận | Người dùng nhập | - | - | Khóa khi Trạng thái khác Nháp |
| Phòng/ban tiếp nhận | Người dùng nhập | - | - | Khóa khi Trạng thái khác Nháp |
| Nhân viên tiếp nhận | Người dùng nhập | - | - | Khóa khi Trạng thái khác Nháp |
| Đang hoạt động | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Công ty | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Khóa khi Trạng thái khác Nháp |
| Ngày hạn chót | Người dùng nhập | - | Khi Trạng thái khác Nháp và Loại thuộc (Nhập về) | Khóa khi Trạng thái khác Nháp và không Là người phụ trách hoặc Trạng thái là Đã hoàn thành |
| Đính kèm | Người dùng nhập | - | - | Khóa khi Trạng thái khác Nháp hoặc Trạng thái là Đã hoàn thành |
| Trạng thái | Hệ thống điền | mặc định Nháp | Luôn bắt buộc | Không sửa tay |
| Là người phụ trách | Tự tính | tự tính từ Người chủ trì, Uid, Người chủ trì, Người duyệt | - | Luôn sửa được |
| Được từ chối | Tự tính | tự tính từ Trạng thái, Là người phụ trách, Là người quản trị công văn | - | Luôn sửa được |
| Là người quản trị công văn | Tự tính | tự tính từ Người chủ trì, Uid | - | Luôn sửa được |
| Các nhiệm vụ liên kết | Người dùng nhập | - | - | Luôn sửa được |
| Số lượng nhiệm vụ liên kết | Tự tính | tự tính từ Các nhiệm vụ liên kết (có lưu) | - | Luôn sửa được |
| Thực hiện cần đính kèm chứng minh | Người dùng nhập | - | - | Luôn sửa được |
| Công trình/Vụ việc | Người dùng nhập | - | - | Luôn sửa được |
| Người liên quan | Tự tính | tự tính | - | Luôn sửa được |
| Tình trạng | Tự tính | tự tính | - | Luôn sửa được |
| Hạn chót | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Tình trạng | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Đính kèm trên Task | Tự tính | tự tính | - | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Văn bản đến liên quan | Người dùng nhập | - | - | Luôn sửa được |
| Outgoing Document Ids | Người dùng nhập | - | - | Luôn sửa được |
| Outgoing Count | Tự tính | tự tính | - | Luôn sửa được |
| Số văn bản liên quan | Tự lấy | lấy từ Văn bản đến liên quan | - | Luôn sửa được |
| Incoming Code | Tự lấy | lấy từ Văn bản đến liên quan | - | Luôn sửa được |
| Trích yếu Văn bản liên quan | Tự lấy | lấy từ Văn bản đến liên quan | - | Luôn sửa được |
| Phát hành đến | Tự tính | tự tính từ Người tiếp nhận (có lưu) | - | Luôn sửa được |
| Đơn vị phát hành | Tự tính | tự tính từ Đơn vị phát hành (có lưu) | - | Luôn sửa được |
| Người phụ trách | Người dùng nhập | - | - | Luôn sửa được |
| Department | Tự lấy | lấy từ Người soạn thảo | - | Khóa khi Trạng thái khác Nháp |
| Process | Hệ thống điền | - | - | Không sửa tay |
| Process Compute | Tự tính | tự tính từ Ngày hạn chót | - | Không sửa tay (tự tính hoặc tự lấy) |
| Handler | Tự tính | tự tính từ Người chủ trì, Process | - | Luôn sửa được |
| Date Deadline | Tự tính | tự tính từ Người chủ trì, Process | - | Luôn sửa được |
| Resend | Người dùng nhập | - | - | Luôn sửa được |
| User Job | Tự lấy | lấy từ Người chủ trì | - | Luôn sửa được |
| Approval Job | Tự lấy | lấy từ Người duyệt | - | Luôn sửa được |
| Supporters | Người dùng nhập | - | - | Khóa khi Trạng thái là Đã hoàn thành |
| Followers | Người dùng nhập | - | - | Khóa khi Trạng thái là Đã hoàn thành |
| First Pdf Data | Tự tính | tự tính | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Độ ưu tiên:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Bình thường | Bình thường |
| Khẩn cấp | Khẩn cấp |

Giá trị của Loại:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Nhập về | Nhập về |
| Xuất đi | Xuất đi |
| Nội bộ | Nội bộ |
| HĐQT | HĐQT |
| Công ty | Công ty |

Giá trị của Hình thức nhận:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Công ty | Công ty |
| Phòng ban | - |
| Đội ngũ | - |
| Nhân viên | - |

Giá trị của Trạng thái:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Nháp | Nháp |
| Trình | Trình |
| Đã duyệt | Đã duyệt |
| Từ chối | Từ chối |
| Đã hoàn thành | Đã hoàn thành |
| Đã hủy | Đã hủy |

Giá trị của Process:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Overdue | Quá hạn |
| Need to be processed today | Cần xử lý hôm nay |
| Hoàn tất (tất toán) | Hoàn tất (tất toán) |
| Đã hủy | Đã hủy |

Giá trị của Process Compute:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Overdue | Quá hạn |
| Need to be processed today | Cần xử lý hôm giây |
| Hoàn tất (tất toán) | - |
| Đã hủy | - |

## Giá trị tự động điền

Lúc tạo mới:
- Ngày nhận: mặc định tính lúc tạo mới [Code]
- Ngày gửi: mặc định False
- Người chủ trì: mặc định tính lúc tạo mới [Code]
- Người soạn thảo: mặc định tính lúc tạo mới [Code]
- Độ ưu tiên: mặc định Bình thường
- Đang hoạt động: mặc định True
- Công ty: mặc định tính lúc tạo mới [Code]
- Trạng thái: mặc định Nháp
- Thư mục lưu trữ: tự điền lúc tạo mới
- Loại: mặc định theo màn hình hoặc nút mở chứng từ

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Mã phát hành, Thu mục gốc, Số lượng nhiệm vụ liên kết, Hạn chót, Tình trạng, Phát hành đến, Đơn vị phát hành

Khi bấm nút:
- Mark as Done: ghi Ngày gửi
- Gửi Email: ghi Ngày gửi
- Gửi Lại Email: ghi Ngày gửi

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Cancel | ẩn khi Trạng thái khác Trình hoặc không Là người phụ trách | - | Tùy chỉnh Xboss | chưa lập |
| Submit | ẩn khi Trạng thái khác Nháp | - | Tùy chỉnh Xboss | có |
| Refuse | ẩn khi Trạng thái không thuộc (Trình, Đã duyệt) hoặc không Được từ chối | - | Tùy chỉnh Xboss | chưa lập |
| Approve | ẩn khi Trạng thái khác Trình hoặc (không Là người phụ trách và không Là người quản trị công văn) | - | Tùy chỉnh Xboss | có |
| Mark as Done | ẩn khi Trạng thái không thuộc (Nháp, Đã duyệt) hoặc (Loại khác Nhập về và Trạng thái là Nháp) | - | Tùy chỉnh Xboss | có |
| Set to Draft | ẩn khi Trạng thái khác Đã hủy | - | Tùy chỉnh Xboss | có |
| open_document | ẩn khi Số lượng tài liệu là 0 | - | Tùy chỉnh Xboss | có |
| Sent a Task | ẩn khi Số lượng nhiệm vụ liên kết > 0 hoặc Trạng thái không thuộc (Đã duyệt, Đã hoàn thành) hoặc (không Là người phụ trách và không Là người quản trị công văn) | - | Tùy chỉnh Xboss | có |
| action_open_tasks | luôn hiện | - | Tùy chỉnh Xboss | có |
| Create Outgoing Document | ẩn khi theo điều kiện trên màn hình | - | Tùy chỉnh Xboss | chưa lập |
| Assign Task | ẩn khi luôn | - | - | có |
| action_view_outgoing_documents | ẩn khi Loại khác Nhập về hoặc không Outgoing Count | - | Tùy chỉnh Xboss | chưa lập |
| Incoming Document | ẩn khi theo điều kiện trên màn hình | - | Tùy chỉnh Xboss | chưa lập |
| Gửi Email | ẩn khi Trạng thái thuộc (Đã hoàn thành, Nháp) hoặc Resend hoặc Loại là Nhập về | - | Tùy chỉnh Xboss | có |
| Gửi Lại Email | ẩn khi Trạng thái là Đã hoàn thành hoặc không Resend | - | Tùy chỉnh Xboss | có |

#### Mark as Done
- Kích hoạt: nút Mark as Done trên Văn bản
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái không thuộc (Nháp, Đã duyệt) hoặc (Loại khác Nhập về và Trạng thái là Nháp).
- Các bước xử lý:
  1. Hệ thống kiểm tra các bản ghi có trạng thái là Nháp.
  2. Hệ thống kiểm tra các bản ghi có trạng thái là Đã duyệt nhưng có yêu cầu đính kèm và chưa có tài liệu đính kèm từ tác vụ liên kết đã đóng.
  3. Hệ thống lọc ra các bản ghi hợp lệ (không phải Nháp và không thiếu bằng chứng tác vụ).
  4. Hệ thống lọc bỏ các bản ghi không thuộc trạng thái cho phép (không phải Nháp, Đã duyệt).
  5. Hệ thống thực thi hành động hoàn thành cho các bản ghi hợp lệ.
  6. Hệ thống cập nhật Ngày gửi cho các bản ghi loại khác Nhập về nếu chưa có ngày gửi.
  7. Hệ thống thực hiện xử lý các tệp đính kèm:
     - Cập nhật ID tài nguyên và mô hình của tệp đính kèm để liên kết với bản ghi hiện tại.
     - Lọc các tệp đính kèm cần xử lý (không trùng với các tài liệu đã có).
     - Lọc và bỏ qua các tệp đính kèm trống (không có kích thước file).
     - Thông báo cho người dùng nếu có tệp đính kèm trống bị bỏ qua.
     - Tạo các bản ghi tài liệu mới từ các tệp đính kèm cần xử lý.
     - Thực hiện đưa tài liệu vào vị trí lưu trữ.
  8. Hệ thống cập nhật trạng thái của các bản ghi hợp lệ sang Đã hoàn thành.
  9. Hệ thống gửi thông báo hoạt động cho người dùng dựa trên loại hoạt động dữ liệu cần xem xét.
  10. Hệ thống hiển thị thông báo tổng kết:
     - Thông báo số lượng bản ghi đã hoàn thành.
     - Thông báo các tệp đính kèm trống bị bỏ qua (nếu có).
     - Thông báo các bản ghi không thuộc trạng thái cho phép (nếu có).
- Dữ liệu tự lấy: Ngày gửi lấy từ hệ thống (nếu chưa có dữ liệu và loại bản ghi khác Nhập về)
- Kết quả: Trạng thái đổi thành Đã hoàn thành; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: ghi chatter; gửi thông báo hoạt động; cập nhật tài liệu liên kết; tạo bản ghi tài liệu mới; gọi hệ thống lưu trữ tài liệu
- Hoàn tác: không hoàn tác được

#### Submit
- Kích hoạt: nút Submit trên Văn bản
- Ai được chạy: không xác định [?]
- Điều kiện trước: Trạng thái khác Nháp
- Các bước xử lý:
  1. Xác định người nhận thông báo hoạt động: nếu văn bản có ID phê duyệt và loại là loại đi, hệ thống lấy người phê duyệt làm người nhận; nếu không, hệ thống lấy người dùng hiện tại làm người nhận.
  2. Lập lịch hoạt động với loại hoạt động là `xb_document_base.mail_activity_type_data_to_review`, ngày hết hạn lấy từ trường Ngày hết hạn.
  3. Cập nhật các tệp đính kèm:
     - Cập nhật ID tài nguyên và mô hình của các tệp đính kèm liên kết với văn bản hiện tại.
     - Xác định các tệp đính kèm cần xử lý (không nằm trong danh sách tài liệu hiện tại).
     - Loại bỏ các tệp đính kèm không có kích thước tệp.
     - Tạo các bản ghi tài liệu mới cho các tệp đính kèm còn lại với các thông tin như tên, không gian làm việc, thẻ, chủ sở hữu, vị trí, loại tài liệu, số lượng bản sao, tóm tắt và số trang.
     - Thực hiện lưu trữ tài liệu vào vị trí lưu trữ.
  4. Cập nhật trạng thái văn bản thành Trình.
  5. Cập nhật các trường dữ liệu và thực hiện các xử lý sau khi ghi:
     - So sánh danh sách người xử lý liên quan và danh sách theo dõi.
     - Đăng ký nhận thông báo cho các người dùng mới được thêm vào.
     - Hủy đăng ký nhận thông báo cho các người dùng bị loại bỏ khỏi danh sách.
     - Gửi lời mời theo dõi cho các người nhận nếu có thay đổi ở các trường loại nhận, người nhận, nhóm nhận, phòng ban nhận hoặc nhân viên nhận.
- Dữ liệu tự lấy: không có
- Kết quả: trạng thái đổi thành Trình; sinh tài liệu ở trạng thái chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: lập lịch hoạt động; gửi thông báo nếu có tệp đính kèm trống; đăng ký/hủy đăng ký nhận thông báo; gửi lời mời theo dõi
- Hoàn tác: không hoàn tác được

#### Set to Draft
- Kích hoạt: nút Set to Draft trên Văn bản
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái khác Đã hủy
- Các bước xử lý:
  1. Hệ thống xóa các hoạt động lịch trình liên quan đến loại dữ liệu cần xem xét của người dùng hiện tại
  2. Hệ thống cập nhật trạng thái của Văn bản thành Nháp
  3. Hệ thống xóa dữ liệu người dùng và ngày hết hạn của Văn bản
- Dữ liệu tự lấy: không có
- Kết quả: trạng thái đổi thành Nháp; Văn bản ở trạng thái Nháp; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: hệ thống gửi lời mời theo dõi cho người nhận nếu có thay đổi ở các trường loại nhận, người nhận, nhóm nhận, phòng ban nhận hoặc nhân viên nhận
- Hoàn tác: không hoàn tác được

#### Sent a Task
- Kích hoạt: nút Sent a Task trên Văn bản
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Số lượng nhiệm vụ liên kết > 0 hoặc Trạng thái không thuộc (Đã duyệt, Đã hoàn thành) hoặc (không Là người phụ trách và không Là người quản trị công văn)
- Các bước xử lý:
  1. Hệ thống lấy ID dự án mặc định từ cấu hình thuộc tính công ty (documentary_sent_task_project_id) hoặc từ cấu hình hệ thống (documentary_default_sent_task_project_id)
  2. Hệ thống lấy ID người tạo mặc định từ cấu hình thuộc tính công ty (documentary_sent_task_creator_id)
  3. Hệ thống lấy danh sách người báo cáo mặc định từ cấu hình thuộc tính công ty (documentary_sent_task_report_to_ids)
  4. Hệ thống mở cửa sổ tạo mới nhiệm vụ với các thông tin mặc định:
     - Tên: lấy từ tên Văn bản
     - Loại dự án: thiết lập là "nhiệm vụ khác"
     - Mô tả: lấy từ nội dung Văn bản
     - ID văn bản: liên kết với Văn bản hiện tại
     - ID dự án: lấy từ cấu hình
     - Danh sách thẻ: lấy từ cấu hình
  5. Hệ thống cập nhật các thông tin mặc định vào ngữ cảnh của hành động mở cửa sổ nhiệm vụ
- Dữ liệu tự lấy: Tên lấy từ tên Văn bản; Mô tả lấy từ nội dung Văn bản; ID dự án lấy từ cấu hình; Danh sách thẻ lấy từ cấu hình
- Kết quả: mở cửa sổ tạo mới nhiệm vụ; chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Mở tác vụ trên Văn bản
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: số lượng tác vụ liên kết phải lớn hơn 0.
- Các bước xử lý:
  1. Hệ thống kiểm tra số lượng tác vụ liên kết.
  2. Nếu số lượng tác vụ liên kết lớn hơn 1, hệ thống mở danh sách tác vụ liên kết.
  3. Nếu số lượng tác vụ liên kết bằng 1, hệ thống mở trực tiếp tác vụ liên kết đó.
  4. Hệ thống thiết lập hiển thị danh sách tác vụ và ẩn thông tin văn bản hành chính.
  5. Hệ thống lấy các thông tin mặc định cho tác vụ mới bao gồm:
     - Tên: lấy từ tên văn bản
     - Loại dự án: thiết lập là tác vụ khác
     - Mô tả: lấy từ nội dung văn bản
     - Văn bản hành chính: liên kết với văn bản hiện tại
     - Dự án: lấy từ cấu hình dự án mặc định gửi tác vụ của công ty hoặc cấu hình hệ thống
     - Thẻ: lấy từ cấu hình thẻ mặc định gửi tác vụ của công ty
     - Người tạo: lấy từ cấu hình người tạo mặc định gửi tác vụ của công ty
     - Người báo cáo: lấy từ cấu hình người báo cáo mặc định gửi tác vụ của công ty
- Dữ liệu tự lấy: tên lấy từ tên văn bản; nội dung lấy từ nội dung văn bản; văn bản hành chính lấy từ ID văn bản hiện tại; dự án lấy từ cấu hình dự án mặc định gửi tác vụ của công ty; thẻ lấy từ cấu hình thẻ mặc định gửi tác vụ của công ty; người tạo lấy từ cấu hình người tạo mặc định gửi tác vụ của công ty; người báo cáo lấy từ cấu hình người báo cáo mặc định gửi tác vụ của công ty
- Kết quả: mở giao diện tác vụ mới; chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Approve
- Kích hoạt: nút Approve trên Văn bản
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái khác Trình hoặc (không Là người phụ trách và không Là người quản trị công văn)
- Các bước xử lý:
  1. Hệ thống xóa các hoạt động lịch trình liên quan đến dữ liệu cần xem xét của người dùng.
  2. Hệ thống cập nhật trạng thái thành Đã duyệt.
  3. Hệ thống cập nhật Ngày nhận là ngày hiện tại.
  4. Hệ thống thực hiện ghi dữ liệu và xử lý các logic liên quan đến người xử lý liên quan, người theo dõi và gửi lời mời theo dõi cho người nhận.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trạng thái đổi thành Đã duyệt; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: ghi chatter, gửi lời mời theo dõi cho người nhận
- Hoàn tác: không hoàn tác được

#### Gửi Email
- Kích hoạt: nút Gửi Email trên Văn bản
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái thuộc (Đã hoàn thành, Nháp) hoặc Resend hoặc Loại là Nhập về.
- Các bước xử lý:
  1. Hệ thống kiểm tra nếu loại không phải là Nhập về và chưa có Ngày gửi thì cập nhật Ngày gửi là ngày hiện tại [Code]
  2. Hệ thống tìm các tệp đính kèm liên quan đến Văn bản này
  3. Hệ thống mở cửa sổ Gửi Email với các thông tin mặc định:
     - Chủ đề: kết hợp từ Mã và Mã nội bộ
     - Nội dung: lấy từ tên Văn bản
     - Tệp đính kèm: danh sách tệp tìm được
     - Người nhận: lấy từ trường Người nhận
  4. Hệ thống cập nhật trường Ngày gửi
- Dữ liệu tự lấy: Ngày gửi lấy từ ngày hiện tại (nếu điều kiện thỏa mãn)
- Kết quả: Ngày gửi được cập nhật; sinh cửa sổ Gửi Email ở trạng thái mới
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Phiếu văn bản trên Văn bản
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Số lượng tài liệu là 0
- Các bước xử lý:
  1. Hệ thống mở cửa sổ xem danh sách các tài liệu liên quan đến Văn bản hiện tại
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Các nút dưới đây chưa lập phiếu (vượt giới hạn số phiếu của lần chạy): Cancel, Create Outgoing Document, Incoming Document, Refuse, action_view_outgoing_documents.

## Công thức tính

Được từ chối
Hệ thống xác định quyền được từ chối dựa trên các điều kiện sau:
- Công thức: (Tình trạng khác 'đã duyệt' VÀ Người tạo là người đang đăng nhập) HOẶC Là người phụ trách HOẶC Là người quản trị công văn.
- Trường hợp biên: Nếu Tình trạng là 'đã duyệt', quyền này sẽ bị loại bỏ trừ khi người dùng thuộc nhóm quản trị hoặc phụ trách.

Mã phát hành
Hệ thống tự động tạo mã dựa trên ngày phát hành:
- Công thức: Nếu có Ngày phát hành, Mã phát hành = Ngày phát hành (định dạng YYYYMMDD).
- Trường hợp biên: Nếu trong ngày đã có các văn bản khác, hệ thống sẽ thêm số thứ tự vào sau dấu chấm (ví dụ: 20231027.1, 20231027.2). Hệ thống kiểm tra và cấp số tiếp theo cho đến khi không trùng lặp với các văn bản hiện có.

Số lượng tài liệu
- Công thức: Số lượng tài liệu = Số lượng bản ghi trong danh sách tài liệu liên kết.

Date Deadline
- Công thức: Chưa xác định [?].

First Pdf Data
- Công thức: Hệ thống lấy dữ liệu của tệp tin đầu tiên có định dạng PDF trong danh sách đính kèm.
- Trường hợp biên: Nếu không có tệp đính kèm hoặc không có tệp nào là PDF, trường này sẽ trống.

Là người quản trị công văn
- Công thức: Hệ thống kiểm tra quyền của người dùng hiện tại trong nhóm quyền quản trị công văn.

Là người phụ trách
- Công thức: 
  - Đối với loại văn bản thông thường: Là người phụ trách nếu Người chủ trì là người đang đăng nhập.
  - Đối với loại văn bản đi: Là người phụ trách nếu Người duyệt là người đang đăng nhập.

Số lượng nhiệm vụ liên kết
- Công thức: Số lượng nhiệm vụ liên kết = Số lượng bản ghi trong danh sách nhiệm vụ liên kết.

Lưu ý:
> **Quan trọng:** Các trường như **Là người phụ trách**, **Là người quản trị công văn** và **Được từ chối** được tính toán tự động dựa trên quyền hạn và vai trò của người dùng trong hệ thống.

## Wizard

Mở từ nút Gửi Email.
Cần chọn bản ghi Văn bản trước khi mở.
Các trường nhập và mặc định:
- To: Luôn bắt buộc, mặc định điền khi đổi Template.
- Subject: Luôn bắt buộc, mặc định điền khi đổi Template.
- Body: Mặc định tự điền lúc tạo mới; điền khi đổi Template.
- Res Id: Chưa xác định [?].
- Res Model: Chưa xác định [?].
- CC: Chưa xác định [?].
- BCC: Chưa xác định [?].
- Template: Chưa xác định [?].
- Attachments: Chưa xác định [?].

Kết quả: Hệ thống tạo và gửi thư dựa trên thông tin từ nút Send.
Hủy được không: Chưa xác định [?].
Giới hạn số bản ghi khi xử lý hàng loạt: Chưa xác định [?].

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Mã phát hành, Số công văn đến | "Code %(documentary_code)s code already exists" | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

Hệ thống quy định quyền chỉnh sửa và xóa Văn bản dựa trên Trạng thái hiện tại của chứng từ.

#### Khả năng chỉnh sửa trường dữ liệu

| Nhóm trường | Điều kiện khóa |
| :--- | :--- |
| Mã phát hành | Khóa khi **Trạng thái** khác **Nháp** hoặc luôn khóa trên một số màn hình |
| Số công văn đến | Khóa khi **Trạng thái** khác **Nháp** |
| Ngày nhận | Khóa khi **Trạng thái** khác **Nháp** |
| Ngày gửi | Khóa khi **Trạng thái** khác **Nháp** hoặc **Trạng thái** là **Đã hoàn thành** |
| Ngày bắt đầu | Khóa khi **Trạng thái** khác **Nháp** |
| Ngày kết thúc | Khóa khi **Trạng thái** khác **Nháp** |
| Ngày phát hành | Khóa khi **Trạng thái** khác **Nháp** và **Loại** là **Nhập về** hoặc **Trạng thái** khác **Nháp** |
| Người chủ trì | Khóa khi **Trạng thái** khác **Nháp** hoặc **Trạng thái** khác **Trình** |
| Người soạn thảo | Khóa khi **Trạng thái** khác **Nháp** |
| Người duyệt | Khóa khi **Trạng thái** khác **Nháp** hoặc luôn khóa trên một số màn hình |
| Số lượng bản sao | Khóa khi **Trạng thái** khác **Nháp** |
| Số trang | Khóa khi **Trạng thái** khác **Nháp** |
| Độ ưu tiên | Khóa khi không **Là người phụ trách** |
| Loại công văn | Khóa khi **Trạng thái** khác **Nháp** |
| Thẻ phân loại | Khóa khi **Trạng thái** khác **Nháp** |
| Thư mục lưu trữ | Khóa khi **Trạng thái** khác **Nháp** |
| Vị trí lưu trữ | Khóa khi **Trạng thái** khác **Nháp** |
| Nội dung | Khóa khi không **Là người phụ trách** |
| Đơn vị phát hành | Khóa khi **Trạng thái** khác **Nháp** hoặc **Trạng thái** khác **Nháp** và **Loại** là **Nhập về** |
| Hình thức nhận | Khóa khi **Trạng thái** khác **Nháp** |
| Người tiếp nhận | Khóa khi **Trạng thái** khác **Nháp** |
| Đội/nhóm tiếp nhận | Khóa khi **Trạng thái** khác **Nháp** |
| Phòng/ban tiếp nhận | Khóa khi **Trạng thái** khác **Nháp** |
| Nhân viên tiếp nhận | Khóa khi **Trạng thái** khác **Nháp** |
| Công ty | Khóa khi **Trạng thái** khác **Nháp** |
| Ngày hạn chót | Khóa khi **Trạng thái** khác **Nháp** và không **Là người phụ trách** hoặc **Trạng thái** là **Đã hoàn thành** |
| Đính kèm | Khóa khi **Trạng thái** khác **Nháp** hoặc **Trạng thái** là **Đã hoàn thành** |
| Trạng thái | Không sửa tay |
| Đính kèm trên Task | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Department | Khóa khi **Trạng thái** khác **Nháp** |
| Process | Không sửa tay |
| Process Compute | Không sửa tay (tự tính hoặc tự lấy) |
| Supporters | Khóa khi **Trạng thái** là **Đã hoàn thành** |
| Followers | Khóa khi **Trạng thái** là **Đã hoàn thành** |

> **Lưu ý:** Các trường **Trạng thái**, **Process** và **Process Compute** không cho phép chỉnh sửa thủ công.

#### Quy định thêm và xóa

*   Thêm mới: Người dùng có thể thêm mới dữ liệu khi chứng từ ở trạng thái Nháp.
*   Xóa chứng từ: Hệ thống chỉ cho phép xóa chứng từ khi đang ở trạng thái Nháp. Nếu cố tình xóa khi ở trạng thái khác, hệ thống sẽ báo lỗi: `Code [mã chứng từ] code already exists`.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Hệ thống không có cấu hình chạy tự động định kỳ.

Hệ thống cho phép thực hiện hành động Đánh dấu hoàn thành hàng loạt trên các bản ghi Văn bản. Người dùng thực hiện chọn các bản ghi cần xử lý và chạy hành động này để chuyển trạng thái của văn bản sang hoàn thành.

Hệ thống theo dõi các thay đổi sau trên Văn bản:
- Số công văn đến
- Trích Yếu
- Ngày nhận
- Ngày gửi
- Ngày bắt đầu
- Ngày kết thúc
- Ngày phát hành
- Người chủ trì
- Người soạn thảo
- Người duyệt
- Thư mục lưu trữ
- Vị trí lưu trữ
- Ngày hạn chót
- Trạng thái
- Công trình/Vụ việc

Hệ thống thực hiện các tác động phụ sau:
- Gửi thông báo tin nhắn khi có hoạt động xử lý tài liệu đính kèm.
- Lập lịch hoạt động khi thực hiện hành động gửi văn bản.

## Liên kết phân hệ khác

Mức tin cậy: [?]

### Liên kết phân hệ khác

Hệ thống cho phép thực hiện hành động mời người theo dõi thông qua Văn bản.

Khi thực hiện hành động này, hệ thống tạo ra một chứng từ khác là Mời người theo dõi.

Chưa xác định [?] các bút toán hoặc phiếu kho phát sinh sang kế toán, kho, dự án, lương từ hành động này.

## Báo cáo liên quan

Mức tin cậy: [?]

### Báo cáo danh sách văn bản hành chính

Truy cập và quyền xem
Truy cập từ menu Văn bản. Quyền xem chưa xác định [?].

Tham số lọc
Chưa xác định [?].

Nguồn dữ liệu và điều kiện chọn dòng
Chưa xác định [?].

Định dạng và khổ giấy
Chưa xác định [?].

In nhiều bản ghi
Chưa xác định [?].

Ngôn ngữ in
Chưa xác định [?].

Lưu bản in thành tệp đính kèm
Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Officer | có | có | có | - |
| user | có | có | có | - |
| Administrator | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Người dùng tài liệu chỉ có quyền Xem và Tạo bản ghi. Người dùng thuộc nhóm Quản trị tài liệu có quyền Xem, Tạo, Chỉnh sửa và Xóa bản ghi.

Quy tắc lọc bản ghi áp dụng cho mọi người: chỉ hiển thị dữ liệu thuộc công ty đang chọn. Quy tắc lọc cho nhóm Người dùng tài liệu cho phép xem bản ghi do chính người dùng tạo, người dùng tạo bản ghi hoặc có liên quan đến đối tác của người dùng. Quy tắc cho nhóm Cán bộ tài liệu và Người dùng văn phòng hiện chưa có điều kiện lọc cụ thể [?].

Hệ thống kiểm tra quyền truy cập mẫu dữ liệu gộp qua nhóm. Quy tắc toàn cục phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các quy tắc. Bản ghi có trường Công ty và áp dụng quy tắc lọc theo công ty. Các trường, nút và menu được ẩn dựa trên nhóm quyền hạn. Một số chức năng được thực thi vượt phân quyền như Tạo, Xử lý tài liệu đính kèm, Gửi nhiệm vụ, Tải tài liệu từ đường dẫn, Đưa tài liệu vào vị trí lưu trữ, Tính toán trạng thái xử lý và Gửi lời mời theo dõi.

> **Lưu ý:** Các quyền hạn cụ thể cho từng vai trò chưa được xác định [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Tài liệu | Danh sách dòng con của chứng từ | Tài liệu |
| Các nhiệm vụ liên kết | Danh sách dòng con của chứng từ | Công việc |
| Outgoing Document Ids | Danh sách dòng con của chứng từ | Văn bản |

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/hanh_chinh/office_documentary.md](../../_tech/hanh_chinh/office_documentary.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
