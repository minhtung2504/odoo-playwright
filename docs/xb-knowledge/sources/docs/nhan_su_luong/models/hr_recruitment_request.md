---
title: Yêu cầu tuyển dụng
linh_vuc: Nhân sự & Lương
loai: chung_tu
model: hr.recruitment.request
do_tin_cay: Code+View
cap_nhat: 2026-11-25
---
# Yêu cầu tuyển dụng

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-25 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Quản lý các yêu cầu tuyển dụng
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Dự thảo -> Chờ phê duyệt -> Đã phê duyệt -> Đang tuyển dụng -> Hoàn thành / Bị từ chối
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Approve, Start Recruitment, Refuse, Set to Draft, Set to Done, Submit to Manager
- [Chặn chính](#quy-tắc-chặn): Kiểm tra sự tồn tại của yêu cầu cho vị trí công việc này và kiểm tra tính nhất quán của cấp bậc và phòng ban
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Yêu cầu tuyển dụng: Nút Approve có tác dụng gì?
Cách hỏi khác: Nút phê duyệt làm gì?; Bấm Approve thì hệ thống xử lý thế nào?
<đáp: Hệ thống cập nhật ngày phê duyệt là ngày hiện tại và người phê duyệt là người đang thực hiện thao tác. Hệ thống cập nhật trạng thái của yêu cầu: nếu công việc đã được đăng trên website thì trạng thái là Đang tuyển dụng, ngược lại là Đã phê duyệt. Điều kiện trước là tình trạng không thuộc Chờ phê duyệt. Xem mục Nút bấm và chức năng.>

#### Yêu cầu tuyển dụng: Tại sao không thể gửi yêu cầu khi đang ở trạng thái Dự thảo?
Cách hỏi khác: Tại sao nút Submit to Manager không bấm được?; Lỗi khi gửi yêu cầu ở trạng thái Dự thảo.
<đáp: Hệ thống yêu cầu tình trạng hiện tại không thuộc trạng thái Dự thảo để thực hiện gửi yêu cầu. Xem mục Nút bấm và chức năng.>

#### Làm thế nào để đưa yêu cầu tuyển dụng về trạng thái Dự thảo?
Cách hỏi khác: Cách đưa về bản thảo?; Làm sao để Set to Draft?
<đáp: Nhấn nút Set to Draft trên yêu cầu tuyển dụng. Hệ thống sẽ cập nhật tình trạng thành Dự thảo và gửi thông báo hoạt động đến người phụ trách tuyển dụng nếu có dữ liệu tại trường Người phụ trách tuyển dụng. Điều kiện trước là tình trạng không thuộc Chờ phê duyệt và Bị từ chối. Xem mục Nút bấm và chức năng.>

#### Yêu cầu tuyển dụng: Nút Start Recruitment thực hiện những gì?
Cách hỏi khác: Bấm nút Bắt đầu tuyển dụng thì sao?; Start Recruitment làm gì?
<đáp: Hệ thống cập nhật tình trạng thành Đang tuyển dụng và gửi thông báo công việc cho người phụ trách tuyển dụng. Điều kiện trước là tình trạng không thuộc Đã phê duyệt. Xem mục Nút bấm và chức năng.>

#### Yêu cầu tuyển dụng: Tại sao không thể thực hiện nút Set to Done?
Cách hỏi khác: Tại sao không bấm được nút Hoàn thành?; Lỗi khi bấm Set to Done.
<đáp: Hệ thống yêu cầu tình trạng hiện tại không thuộc Đang tuyển dụng để thực hiện nút Set to Done. Xem mục Nút bấm và chức năng.>

#### Yêu cầu tuyển dụng: Khi nhấn nút Approve, hệ thống tự động cập nhật những trường nào?
Cách hỏi khác: Nút Approve cập nhật những gì?; Phê duyệt tự động cập nhật trường nào?
Hệ thống tự động cập nhật Ngày phê duyệt là ngày hiện tại và Người phê duyệt là người đang thực hiện thao tác. Vị trí cần tuyển được cập nhật và trạng thái của yêu cầu thay đổi. Xem mục Approve.

#### Yêu cầu tuyển dụng: Ai có quyền nhấn nút Approve?
Cách hỏi khác: Ai được phép phê duyệt?; Quyền bấm nút Approve là gì?
Người dùng có quyền Administrator được phép thực hiện thao tác này. Xem mục Approve.

#### Yêu cầu tuyển dụng: Khi nhấn nút Refuse, hệ thống tự động cập nhật những trường nào?
Cách hỏi khác: Nút Refuse cập nhật những gì?; Từ chối tự động cập nhật trường nào?
Hệ thống cập nhật Tình trạng thành Bị từ chối, cập nhật Ngày từ chối thành ngày hiện tại và cập nhật Người phê duyệt thành người dùng hiện tại. Xem mục Refuse.

#### Yêu cầu tuyển dụng: Khi nhấn nút Submit to Manager, trạng thái của yêu cầu thay đổi như thế nào?
Cách hỏi khác: Submit to Manager đổi trạng thái gì?; Nút gửi cho quản lý đổi trạng thái nào?
Hệ thống cập nhật Tình trạng thành Chờ phê duyệt. Xem mục Submit to Manager.

#### Yêu cầu tuyển dụng: Hệ thống có tự động gửi email nhắc nhở phê duyệt không?
Cách hỏi khác: Có gửi email nhắc phê duyệt không?; Làm sao để nhận thông báo phê duyệt quá hạn?
Hệ thống tự động gửi email nhắc nhở khi phát hiện các yêu cầu quá hạn với tần suất 12 giờ một lần. Nội dung email là [Phê duyệt] Yêu cầu Tuyển dụng {{ object.name }}. Xem mục Tự động chạy và thông báo.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập menu Recruitment ‣ Recruitment Requests để quản lý các yêu cầu tuyển dụng.

Các danh mục cần khai báo trước khi sử dụng:
* Vị trí cần tuyển
* Phòng ban
* Người tuyển dụng
* Người đề nghị
* Công ty
* Được duyệt bởi
* Loại hợp đồng
* Địa điểm làm việc
* Báo cáo cho
* Bằng cấp
* Ngành
* Lĩnh vực
* Cấp bậc
* Thời gian làm việc
* Nhân viên thay thế

Cách cấp số chứng từ: không có.

## Quy trình

Dự thảo -> Chờ phê duyệt -> Đã phê duyệt -> Đang tuyển dụng -> Hoàn thành / Bị từ chối

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Dự thảo | Chờ phê duyệt | Submit to Manager | Người dùng | Tình trạng không thuộc [Dự thảo] |
| Chờ phê duyệt | Đã phê duyệt | Approve | Quản trị viên | Tình trạng không thuộc [Chờ phê duyệt] |
| Chờ phê duyệt, Đã phê duyệt | Bị từ chối | Refuse | Quản trị viên | Tình trạng không thuộc [Chờ phê duyệt, Đã phê duyệt] |
| Chờ phê duyệt, Bị từ chối | Dự thảo | Set to Draft | Chưa xác định [?] | Tình trạng không thuộc [Chờ phê duyệt, Bị từ chối] |
| Đã phê duyệt | Đang tuyển dụng | Start Recruitment | Nhân viên: Quản lý tất cả ứng viên | Tình trạng không thuộc [Đã phê duyệt] |
| Đang tuyển dụng | Hoàn thành | Set to Done | Nhân viên: Quản lý tất cả ứng viên, Quản trị viên | Tình trạng không thuộc [Đang tuyển dụng] |

## Hướng dẫn thao tác

1. Truy cập menu Recruitment Requests.
2. Nhấn nút tạo mới để tạo Yêu cầu tuyển dụng.
3. Nhập các thông tin bắt buộc:
    - Chủ đề
    - Phòng ban
    - Số NV cần tuyển
    - Ngày cần NV mới
    - Mô tả công việc
    - Yêu cầu công việc
    - Tình trạng
4. Nhấn Submit to Manager để gửi yêu cầu.
Kết quả: Hệ thống chuyển trạng thái chứng từ sang trạng thái khác với Dự thảo.

### Phê duyệt
1. Truy cập menu Requests to Approve.
2. Nhấn nút Approve để phê duyệt yêu cầu.
3. Hệ thống cập nhật trường Vị trí cần tuyển.
Kết quả: Hệ thống chuyển trạng thái chứng từ sang trạng thái khác với Chờ phê duyệt.

### Từ chối
1. Truy cập menu Requests to Approve hoặc Approved Requests.
2. Nhấn nút Refuse để từ chối yêu cầu.
Kết quả: Hệ thống chuyển trạng thái chứng từ sang trạng thái khác với Chờ phê duyệt và Đã phê duyệt.

### Đưa về bản thảo
1. Truy cập menu Requests to Approve hoặc Bị từ chối.
2. Nhấn nút Set to Draft.
Kết quả: Hệ thống chuyển trạng thái chứng từ sang trạng trị khác với Chờ phê duyệt và Bị từ chối.

### Bắt đầu tuyển dụng
1. Truy cập menu Approved Requests.
2. Nhấn nút Start Recruitment.
Kết quả: Hệ thống chuyển trạng thái chứng từ sang trạng thái khác với Đã phê duyệt.

### Hoàn tất tuyển dụng
1. Truy cập menu Đang tuyển dụng.
2. Nhấn nút Set to Done.
Kết quả: Hệ thống chuyển trạng thái chứng từ sang trạng thái khác với Đang tuyển dụng.

## Kịch bản minh họa

Kịch bản này mô tả quy trình từ khi yêu cầu tuyển dụng được gửi đến khi bắt đầu quá trình tuyển dụng.

1. Người dùng tạo yêu cầu tuyển dụng với trạng thái Dự thảo.
2. Người dùng nhấn nút Submit to Manager để chuyển trạng thái sang Chờ phê duyệt.
3. Quản trị viên kiểm tra và nhấn nút Approve.
   - Hệ thống tự động lấy Ngày phê duyệt là ngày hiện tại và Người phê duyệt là người đang thực hiện thao tác.
   - Hệ thống kiểm tra công việc liên kết. Nếu chưa có công việc liên kết nhưng có dữ liệu công việc tạm thời, hệ thống tự tạo mới công việc từ dữ liệu tạm thời.
   - Hệ thống cập nhật trạng thái thành Đã phê duyệt (nếu công việc chưa được đăng trên website) hoặc Đang tuyển dụng (nếu công việc đã được đăng trên website).
   - Hệ thống gọi hàm gợi ý số lượng tuyển dụng cho công việc.
   - Nếu có cập nhật người tuyển dụng, hệ thống lập lịch hoạt động cho người tuyển dụng.
   - Bút toán Nợ/Có được ghi nhận theo trường cấu hình.
4. Nhân viên có quyền Quản lý tất cả ứng viên nhấn nút Start Recruitment.
   - Hệ thống cập nhật trạng thái thành Đang tuyển dụng.
   - Hệ thống gửi thông báo công việc cho người phụ trách tuyển dụng.
   - Bút toán Nợ/Có được ghi nhận theo trường cấu hình.

### Kịch bản từ chối yêu cầu tuyển dụng

Kịch bản này mô tả quy trình khi yêu cầu tuyển dụng không được phê duyệt.

1. Người dùng tạo yêu cầu tuyển dụng với trạng thái Dự thảo.
2. Người dùng nhấn nút Submit to Manager để chuyển trạng thái sang Chờ phê duyệt.
3. Quản trị viên nhấn nút Refuse để từ chối yêu cầu.
   - Hệ thống cập nhật trạng thái thành Bị từ chối.
   - Hệ thống tự động lấy Ngày từ chối là ngày hiện tại và Người phê duyệt là người đang thực hiện thao tác.
   - Hệ thống gọi hàm ghi để cập nhật dữ liệu.
   - Nếu có dữ liệu tại trường Người tuyển dụng, hệ thống lập lịch hoạt động cho người đó.
   - Bút toán Nợ/Có được ghi nhận theo trường cấu hình.

> **Lưu ý:** Các bước chuyển trạng thái từ **Chờ phê duyệt** hoặc **Đã phê duyệt** sang **Bị từ chối** đều yêu cầu trạng thái hiện tại không thuộc [Chờ phê duyệt, Đã phê duyệt].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (76 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Chủ đề | Subject | Nội dung chính của yêu cầu tuyển dụng. | Tùy chỉnh Xboss |
| Vị trí cần tuyển | Requested Position | Vị trí công việc cần tuyển dụng. | Tùy chỉnh Xboss |
| Chức danh Công việc | Job Title | Tên chức danh công việc nếu chưa chọn vị trí có sẵn. | Tùy chỉnh Xboss |
| Phòng ban | Department | Phòng ban yêu cầu tuyển dụng. | Tùy chỉnh Xboss |
| Người tuyển dụng | Recruiter | Người chịu trách nhiệm tuyển dụng. | Tùy chỉnh Xboss |
| Người đề nghị | Requested By | Người gửi yêu cầu tuyển dụng. | Tùy chỉnh Xboss |
| Nhân viên được tuyển | Hired Employees | - | Tùy chỉnh Xboss |
| Số NV cần tuyển | Expected Employees | Số lượng nhân viên cần tuyển mới. | Tùy chỉnh Xboss |
| Ngày cần NV mới | Date Expected | Ngày dự kiến cần nhân viên mới. | Tùy chỉnh Xboss |
| Mô tả công việc | Job Description | Mô tả chi tiết công việc. | Tùy chỉnh Xboss |
| Yêu cầu công việc | Job Requirements | Các yêu cầu cụ thể đối với ứng viên. | Tùy chỉnh Xboss |
| Lý do | Reason | Lý do cần tuyển dụng thêm nhân viên. | Tùy chỉnh Xboss |
| Tình trạng | Status | Trạng thái hiện tại của yêu cầu tuyển dụng. | Tùy chỉnh Xboss |
| Ngày đề nghị | Date Confirmed | Ngày gửi yêu cầu tuyển dụng. | Tùy chỉnh Xboss |
| Ngày được chấp thuận | Date Approved | Ngày yêu cầu được phê duyệt. | Tùy chỉnh Xboss |
| Ngày bị từ chối | Date Refused | Ngày yêu cầu bị từ chối. | Tùy chỉnh Xboss |
| Công ty | Company | Công ty thực hiện tuyển dụng. | Tùy chỉnh Xboss |
| Ứng viên | Applicants | Danh sách ứng viên ứng tuyển. | Tùy chỉnh Xboss |
| Nhân viên đã tuyển | Recruited Employees | Danh sách nhân viên đã trúng tuyển. | Tùy chỉnh Xboss |
| Đã tuyển được | # of Employees | - | Tùy chỉnh Xboss |
| Tỷ lệ NV đã tuyển | Recruited Employees Rate | - | Tùy chỉnh Xboss |
| SL Ứng viên | # of Applications | Số lượng ứng viên ứng tuyển. | Tùy chỉnh Xboss |
| Được duyệt bởi | Approved By | Người phê duyệt yêu cầu tuyển dụng. | Tùy chỉnh Xboss |
| Loại hợp đồng | Proposed Contract Type | Loại hợp đồng lao động. | Tùy chỉnh Xboss |
| Thẻ tuyển dụng | Recruitment Tags | Các thẻ gắn với yêu cầu tuyển dụng. | Tùy chỉnh Xboss |
| Tuyển nhiều hơn mong đợi | More than expected | Đánh dấu nếu tuyển được nhiều hơn dự kiến. | Tùy chỉnh Xboss |
| Hoạt động | Active | Trạng thái hoạt động của yêu cầu. | Tùy chỉnh Xboss |
| Là đặc biệt | Is Special | - | Tùy chỉnh Xboss |
| Là tuyển nội bộ | Is Internal Request | Đánh dấu nếu là yêu cầu tuyển dụng nội bộ. | Tùy chỉnh Xboss |
| Địa điểm làm việc | Work Location | Địa điểm làm việc của nhân viên. | Tùy chỉnh Xboss |
| Lý do từ chối | Reason Reject | Lý do từ chối yêu cầu tuyển dụng. | Tùy chỉnh Xboss |
| Báo cáo cho | Report For | - | Tùy chỉnh Xboss |
| Bằng cấp | Degree | Bằng cấp yêu cầu cho ứng viên. | Tùy chỉnh Xboss |
| Số năm kinh nghiệm | Experience Years | Số năm kinh nghiệm làm việc. | Tùy chỉnh Xboss |
| Chi tiết kinh nghiệm | Experience Details | Chi tiết về kinh nghiệm làm việc. | Tùy chỉnh Xboss |
| Vi tính | Computer Exp | Yêu cầu về kỹ năng máy tính. | Tùy chỉnh Xboss |
| Kỹ năng | Skill | Các kỹ năng cần thiết cho công việc. | Tùy chỉnh Xboss |
| Ngành | Major | Ngành học chuyên môn. | Tùy chỉnh Xboss |
| Lĩnh vực | Area | Lĩnh vực chuyên môn của nhân viên. | Tùy chỉnh Xboss |
| Yêu cầu ngoại hình | Appearance Requirements | Yêu cầu về ngoại hình của ứng viên. | Tùy chỉnh Xboss |
| Yêu cầu chứng chỉ | Certificate Requirements | Ghi nhận các yêu cầu về chứng chỉ. | Tùy chỉnh Xboss |
| Cấp bậc | Level | Chọn cấp bậc cho vị trí tuyển dụng. | Tùy chỉnh Xboss |
| Ngoại ngữ | Foreign | Ghi nhận thông tin ngoại ngữ. | Tùy chỉnh Xboss |
| Quyền lợi khác | Other Benefit | Ghi nhận các quyền lợi khác. | Tùy chỉnh Xboss |
| Thời gian làm việc | Working Schedule | Chọn lịch làm việc của nhân viên. | Tùy chỉnh Xboss |
| Thời hạn hợp đồng | Contract Duration | Ghi nhận thời hạn hợp đồng. | Tùy chỉnh Xboss |
| Lý do thay thế | Replacement Reason | Chọn lý do thay thế nhân sự. | Tùy chỉnh Xboss |
| Tuyển thay thế | Replace Recruitment | Chọn loại hình tuyển thay thế. | Tùy chỉnh Xboss |
| Nhân viên thay thế | Employee to Replace | Chọn nhân viên bị thay thế. | Tùy chỉnh Xboss |
| Employees to Replace | Employees to Replace | Chọn danh sách nhân viên bị thay thế. | Tùy chỉnh Xboss |
| Yêu cầu thuyên chuyển | Employee Transfer Request | Đánh dấu yêu cầu chuyển đổi nhân sự. | Tùy chỉnh Xboss |
| Ngày kết thúc | Date End Replace | Ghi nhận ngày kết thúc thay thế. | Tùy chỉnh Xboss |
| Tuyển thêm | Extra recruitment | Chọn loại hình tuyển dụng thêm. | Tùy chỉnh Xboss |
| Tuyển vị trí mới | New recruitment | Chọn loại hình tuyển dụng vị trí mới. | Tùy chỉnh Xboss |
| Mức lương thấp nhất | Min salary | Ghi nhận mức lương thấp nhất. | Tùy chỉnh Xboss |
| Mức lương vừa | Mid salary | Ghi ciências mức lương vừa. | Tùy chỉnh Xboss |
| Mức lương cao nhất | Max salary | Ghi nhận mức lương cao nhất. | Tùy chỉnh Xboss |
| Mức lương thấp nhất theo cấp bậc | Min salary level | Ghi nhận mức lương thấp nhất theo cấp bậc. | Tùy chỉnh Xboss |
| Mức lương vừa theo cấp bậc | Mid salary level | Ghi nhận mức lương vừa theo cấp bậc. | Tùy chỉnh Xboss |
| Mức lương cao nhất theo cấp bậc | Max salary level | Ghi nhận mức lương cao nhất theo cấp bậc. | Tùy chỉnh Xboss |
| Hồ sơ năng lực | Qualificate profile | Ghi nhận hồ sơ năng lực. | Tùy chỉnh Xboss |
| Loại/Quy Mô Dự Án | Project type | Ghi nhận loại hoặc quy mô dự án. | Tùy chỉnh Xboss |
| Chứng chỉ | Certificate | Ghi nhận thông tin chứng chỉ. | Tùy chỉnh Xboss |
| Quyền truy cập sau phòng ban | After Department Access Right | Đánh dấu quyền truy cập sau phòng ban. | Tùy chỉnh Xboss |
| Phân loại nội bộ | Internal Reclassify | Đánh dấu phân loại nội bộ. | Tùy chỉnh Xboss |
| Đã gửi thư quá hạn | Is Sent Overdue Mail | Đánh dấu việc đã gửi thư quá hạn. | Tùy chỉnh Xboss |
| Tệp mô tả công việc | Job Description File | Tải lên tệp mô tả công việc. | Tùy chỉnh Xboss |
| Tên tệp mô tả công việc | Job Description Filename | Ghi nhận tên tệp mô tả công việc. | Tùy chỉnh Xboss |
| Nhật ký luồng công việc | Log Workflow Trans Ids | Ghi nhận nhật ký luồng công việc. | Tùy chỉnh Xboss |
| Ngày thông báo | Notification Date | Ghi nhận ngày thông báo cho người xử lý. | Tùy chỉnh Xboss |
| Loại | Department Type | Chọn loại phòng ban. | Tùy chỉnh Xboss |
| Miền Phòng ban Yêu cầu | Request Department Domain | Ghi nhận miền phòng ban yêu cầu. | Tùy chỉnh Xboss |
| Số lượng ứng viên sẵn sàng tuyển dụng | Count Applicant Ready To Hire | Ghi nhận số lượng ứng viên sẵn sàng. | Tùy chỉnh Xboss |
| Vượt định biên | Staffing Plan Warning | Đánh dấu cảnh báo vượt định biên. | Tùy chỉnh Xboss |
| Nội dung cảnh báo vượt định biên | Staffing Plan Warning Message | Ghi nhận nội dung cảnh báo vượt định biên. | Tùy chỉnh Xboss |
| Công trường | Construction Site | Đánh dấu vị trí tại công trường. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Chủ đề | Tự tính | tự tính từ Phòng ban, Vị trí cần tuyển (có lưu) | Luôn bắt buộc | Khóa khi Tình trạng không thuộc [Dự thảo, Chờ phê duyệt] |
| Vị trí cần tuyển | Người dùng nhập | - | - | Khóa khi Tình trạng không thuộc [Dự thảo, Chờ phê duyệt] |
| Chức danh Công việc | Người dùng nhập | - | Khi Vị trí cần tuyển là sai | Khóa khi Tình trạng không thuộc [Dự thảo, Chờ phê duyệt] |
| Phòng ban | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Khóa khi Tình trạng không thuộc [Dự thảo, Chờ phê duyệt] |
| Người tuyển dụng | Tự tính | tự tính từ Vị trí cần tuyển (có lưu) | - | Khóa khi Tình trạng không thuộc [Dự thảo, Chờ phê duyệt] hoặc Tình trạng thuộc [Hoàn thành, Bị từ chối] |
| Người đề nghị | Hệ thống điền | mặc định tính lúc tạo mới [Code] | - | Không sửa tay |
| Nhân viên được tuyển | Tự tính | tự tính từ Vị trí cần tuyển, Phòng ban | Luôn bắt buộc | Luôn sửa được |
| Số NV cần tuyển | Người dùng nhập | mặc định 1 | Luôn bắt buộc | Khóa khi Tình trạng không thuộc [Dự thảo, Chờ phê duyệt] |
| Ngày cần NV mới | Người dùng nhập | mặc định fields.Date.today | Luôn bắt buộc | Khóa khi Tình trạng không thuộc [Dự thảo, Chờ phê duyệt] |
| Mô tả công việc | Người dùng nhập | điền khi đổi Vị trí cần tuyển | Luôn bắt buộc | Khóa khi Tình trạng không thuộc [Dự thảo, Chờ phê duyệt] hoặc Tình trạng thuộc [Hoàn thành, Bị từ chối] |
| Yêu cầu công việc | Người dùng nhập | điền khi đổi Vị trí cần tuyển | Luôn bắt buộc | Khóa khi Tình trạng không thuộc [Dự thảo, Chờ phê duyệt] hoặc Tình trạng thuộc [Hoàn thành, Bị từ chối] |
| Lý do | Người dùng nhập | - | - | Khóa khi Tình trạng không thuộc [Dự thảo, Chờ phê duyệt] |
| Tình trạng | Hệ thống điền | mặc định Dự thảo | Luôn bắt buộc | Không sửa tay |
| Ngày đề nghị | Người dùng nhập | - | - | Luôn sửa được |
| Ngày được chấp thuận | Người dùng nhập | - | - | Luôn sửa được |
| Ngày bị từ chối | Người dùng nhập | - | - | Luôn sửa được |
| Công ty | Tự tính | tự tính từ Vị trí cần tuyển, Phòng ban (có lưu) | - | Khóa khi Tình trạng không thuộc [Dự thảo, Chờ phê duyệt] |
| Ứng viên | Hệ thống điền | - | - | Không sửa tay |
| Nhân viên đã tuyển | Tự tính | tự tính từ Ứng viên, Ứng viên (có lưu) | - | Luôn sửa được |
| Đã tuyển được | Tự tính | tự tính từ Nhân viên đã tuyển (có lưu) | - | Luôn sửa được |
| Tỷ lệ NV đã tuyển | Tự tính | tự tính từ Đã tuyển được, Số NV cần tuyển (có lưu) | - | Luôn sửa được |
| SL Ứng viên | Tự tính | tự tính từ Ứng viên (có lưu) | - | Luôn sửa được |
| Được duyệt bởi | Hệ thống điền | - | - | Không sửa tay |
| Loại hợp đồng | Người dùng nhập | - | - | Khóa khi Tình trạng không thuộc [Dự thảo, Chờ phê duyệt] |
| Thẻ tuyển dụng | Người dùng nhập | - | - | Luôn sửa được |
| Tuyển nhiều hơn mong đợi | Tự tính | tự tính từ Số NV cần tuyển, Đã tuyển được (có lưu) | - | Luôn sửa được |
| Hoạt động | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Là đặc biệt | Người dùng nhập | mặc định theo màn hình hoặc nút mở chứng từ | - | Luôn sửa được |
| Là tuyển nội bộ | Người dùng nhập | - | - | Luôn sửa được |
| Địa điểm làm việc | Người dùng nhập | - | - | Khóa khi Tình trạng không thuộc [Dự thảo, Chờ phê duyệt] |
| Lý do từ chối | Người dùng nhập | - | - | Luôn sửa được |
| Báo cáo cho | Người dùng nhập | - | Luôn bắt buộc trên màn hình | Khóa khi Tình trạng không thuộc [Dự thảo, Chờ phê duyệt] |
| Bằng cấp | Người dùng nhập | - | Luôn bắt buộc trên màn hình | Khóa khi Tình trạng không thuộc [Dự thảo, Chờ phê duyệt] |
| Số năm kinh nghiệm | Người dùng nhập | - | - | Khóa khi Tình trạng không thuộc [Dự thảo, Chờ phê duyệt] |
| Chi tiết kinh nghiệm | Người dùng nhập | - | - | Khóa khi Tình trạng không thuộc [Dự thảo, Chờ phê duyệt] |
| Vi tính | Người dùng nhập | - | - | Khóa khi Tình trạng không thuộc [Dự thảo, Chờ phê duyệt] |
| Kỹ năng | Người dùng nhập | - | - | Khóa khi Tình trạng không thuộc [Dự thảo, Chờ phê duyệt] |
| Ngành | Người dùng nhập | - | - | Khóa khi Tình trạng không thuộc [Dự thảo, Chờ phê duyệt] |
| Lĩnh vực | Người dùng nhập | - | - | Khóa khi Tình trạng không thuộc [Dự thảo, Chờ phê duyệt] |
| Yêu cầu ngoại hình | Người dùng nhập | - | - | Khóa khi Tình trạng không thuộc [Dự thảo, Chờ phê duyệt] |
| Yêu cầu chứng chỉ | Người dùng nhập | - | - | Khóa khi Tình trạng không thuộc [Dự thảo, Chờ phê duyệt] |
| Cấp bậc | Người dùng nhập | - | Luôn bắt buộc trên màn hình | Khóa khi Tình trạng không thuộc [Dự thảo, Chờ phê duyệt] |
| Ngoại ngữ | Người dùng nhập | - | - | Khóa khi Tình trạng không thuộc [Dự thảo, Chờ phê duyệt] |
| Quyền lợi khác | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Khóa khi Tình trạng không thuộc [Dự thảo, Chờ phê duyệt] |
| Thời gian làm việc | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Khóa khi Tình trạng không thuộc [Dự thảo, Chờ phê duyệt] |
| Thời hạn hợp đồng | Người dùng nhập | - | - | Luôn sửa được |
| Lý do thay thế | Người dùng nhập | - | - | Khóa khi Tình trạng không thuộc [Dự thảo, Chờ phê duyệt] |
| Tuyển thay thế | Người dùng nhập | điền khi đổi Lý do thay thế | Khi Lý do thay thế | Khóa khi Tình trạng không thuộc [Dự thảo, Chờ phê duyệt] |
| Nhân viên thay thế | Người dùng nhập | - | - | Luôn sửa được |
| Employees to Replace | Người dùng nhập | - | - | Khóa khi Tình trạng không thuộc [Dự thảo, Chờ phê duyệt] |
| Yêu cầu thuyên chuyển | Người dùng nhập | - | - | Luôn sửa được |
| Ngày kết thúc | Người dùng nhập | - | - | Khóa khi Tình trạng không thuộc [Dự thảo, Chờ phê duyệt] |
| Tuyển thêm | Người dùng nhập | - | - | Khóa khi Tình trạng không thuộc [Dự thảo, Chờ phê duyệt] |
| Tuyển vị trí mới | Người dùng nhập | - | - | Khóa khi Tình trạng không thuộc [Dự thảo, Chờ phê duyệt] |
| Mức lương thấp nhất | Người dùng nhập | - | - | Khóa khi Tình trạng thuộc [cancel, refuse] |
| Mức lương vừa | Người dùng nhập | - | - | Khóa khi Tình trạng thuộc [cancel, refuse] |
| Mức lương cao nhất | Người dùng nhập | - | - | Khóa khi Tình trạng thuộc [cancel, refuse] |
| Mức lương thấp nhất theo cấp bậc | Người dùng nhập | - | - | Khóa khi Tình trạng thuộc [cancel, refuse] |
| Mức lương vừa theo cấp bậc | Người dùng nhập | - | - | Khóa khi Tình trạng thuộc [cancel, refuse] |
| Mức lương cao nhất theo cấp bậc | Người dùng nhập | - | - | Khóa khi Tình trạng thuộc [cancel, refuse] |
| Hồ sơ năng lực | Người dùng nhập | - | - | Khóa khi Tình trạng không thuộc [Dự thảo, Chờ phê duyệt] |
| Loại/Quy Mô Dự Án | Người dùng nhập | - | - | Khóa khi Tình trạng không thuộc [Dự thảo, Chờ phê duyệt] |
| Chứng chỉ | Người dùng nhập | - | - | Khóa khi Tình trạng không thuộc [Dự thảo, Chờ phê duyệt] |
| Quyền truy cập sau phòng ban | Người dùng nhập | - | - | Luôn sửa được |
| Phân loại nội bộ | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Đã gửi thư quá hạn | Người dùng nhập | - | - | Luôn sửa được |
| Tệp mô tả công việc | Người dùng nhập | - | - | Luôn sửa được |
| Tên tệp mô tả công việc | Người dùng nhập | - | - | Luôn sửa được |
| Nhật ký luồng công việc | Tự tính | tự tính | - | Luôn sửa được |
| Ngày thông báo | Người dùng nhập | - | - | Luôn sửa được |
| Loại | Tự lấy | lấy từ Phòng ban | - | Luôn sửa được |
| Miền Phòng ban Yêu cầu | Tự tính | tự tính từ Người đề nghị, Uid | - | Luôn sửa được |
| Số lượng ứng viên sẵn sàng tuyển dụng | Tự tính | tự tính từ Ứng viên | - | Luôn sửa được |
| Vượt định biên | Tự tính | tự tính từ Vị trí cần tuyển, Phòng ban, Cấp bậc, Ngày cần NV mới | - | Luôn sửa được |
| Nội dung cảnh báo vượt định biên | Tự tính | tự tính từ Vị trí cần tuyển, Phòng ban, Cấp bậc, Ngày cần NV mới | - | Luôn sửa được |
| Công trường | Người dùng nhập | mặc định theo màn hình hoặc nút mở chứng từ | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Tình trạng:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Dự thảo | Chứng từ đang trong quá trình soạn thảo. |
| Bị từ chối | Chứng từ bị từ chối. |
| Chờ phê duyệt | Chứng từ đang chờ người quản lý phê duyệt. |
| Đã phê duyệt | Chứng từ đã được phê duyệt. |
| Đang tuyển dụng | Chứng từ đang trong quá trình tuyển dụng. |
| Hoàn thành | Chứng từ đã hoàn thành. |

Giá trị của Lý do thay thế:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Thuyên chuyển | - |
| Nghỉ việc | - |

## Giá trị tự động điền

Lúc tạo mới:
- Phòng ban: mặc định tính lúc tạo mới [Code]
- Người đề nghị: mặc định tính lúc tạo mới [Code]
- Số NV cần tuyển: mặc định 1
- Ngày cần NV mới: mặc định fields.Date.today
- Tình trạng: mặc định Dự thảo
- Hoạt động: mặc định True
- Quyền lợi khác: mặc định tính lúc tạo mới [Code]
- Thời gian làm việc: mặc định tính lúc tạo mới [Code]
- Phân loại nội bộ: mặc định False
- Là đặc biệt: mặc định theo màn hình hoặc nút mở chứng từ
- Công trường: mặc định theo màn hình hoặc nút mở chứng từ

Khi chọn hoặc đổi trường trên form:
- Khi đổi Vị trí cần tuyển: hệ thống điền Mô tả công việc, Yêu cầu công việc
- Khi đổi Lý do thay thế: hệ thống điền Tuyển thay thế

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Chủ đề, Người tuyển dụng, Công ty, Nhân viên đã tuyển, Đã tuyển được, Tỷ lệ NV đã tuyển, SL Ứng viên, Tuyển nhiều hơn mong đợi

Khi bấm nút:
- Approve: ghi Vị trí cần tuyển

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Submit to Manager | ẩn khi Tình trạng không thuộc [Dự thảo] | user | Tùy chỉnh Xboss | có |
| Approve | ẩn khi Tình trạng không thuộc [Chờ phê duyệt] | Administrator | Tùy chỉnh Xboss | có |
| Refuse | ẩn khi Tình trạng không thuộc [Chờ phê duyệt, Đã phê duyệt] | Administrator | Tùy chỉnh Xboss | có |
| Set to Draft | ẩn khi Tình trạng không thuộc [Chờ phê duyệt, Bị từ chối] | - | Tùy chỉnh Xboss | có |
| Start Recruitment | ẩn khi Tình trạng không thuộc [Đã phê duyệt] | Officer: Manage all applicants | Tùy chỉnh Xboss | có |
| Set to Done | ẩn khi Tình trạng không thuộc [Đang tuyển dụng] | Officer: Manage all applicants, Administrator | Tùy chỉnh Xboss | có |

#### Approve
- Kích hoạt: nút Approve trên Yêu cầu tuyển dụng
- Ai được chạy: Administrator. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Tình trạng không thuộc [Chờ phê duyệt]. Thiếu thì hệ thống báo "Please select an existing job or contact your administrator for further help."
- Các bước xử lý:
  1. Kiểm tra nếu yêu cầu chưa có công việc liên kết và có dữ liệu công việc tạm thời, hệ thống tạo mới công việc từ dữ liệu tạm thời.
  2. Kiểm tra nếu yêu cầu vẫn chưa có công việc liên kết, hệ thống báo lỗi "Please select an existing job or contact your administrator for further help."
  3. Hệ thống cập nhật ngày phê duyệt là ngày hiện tại và người phê duyệt là người đang thực hiện thao tác.
  4. Hệ thống cập nhật trạng thái của yêu cầu: nếu công việc đã được đăng trên website thì trạng thái là Đang tuyển dụng, ngược lại là Đã phê duyệt.
  5. Hệ thống gọi hàm gợi ý số lượng tuyển dụng cho công việc.
  6. Nếu có cập nhật người tuyển dụng, hệ thống lập lịch hoạt động cho người tuyển dụng.
- Dữ liệu tự lấy: Ngày phê duyệt lấy từ ngày hiện tại; Người phê duyệt lấy từ người dùng hiện tại
- Kết quả: Vị trí cần tuyển được cập nhật; trạng thái yêu cầu đổi giá trị; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: lập lịch hoạt động cho người tuyển dụng; ghi chatter
- Hoàn tác: không hoàn tác được

#### Start Recruitment
- Kích hoạt: nút Start Recruitment trên Yêu cầu tuyển dụng
- Ai được chạy: Officer: Manage all applicants. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Tình trạng không thuộc [Đã phê duyệt].
- Các bước xử lý:
  1. Hệ thống cập nhật Tình trạng thành Đang tuyển dụng.
  2. Hệ thống gửi thông báo công việc cho người phụ trách tuyển dụng.
- Dữ liệu tự lấy: -
- Kết quả: Tình trạng đổi giá trị thành Đang tuyển dụng; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: ghi chatter và gửi thông báo công việc cho người phụ trách tuyển dụng
- Hoàn tác: không hoàn tác được

#### Refuse
- Kích hoạt: nút Refuse trên Yêu cầu tuyển dụng
- Ai được chạy: Administrator. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Tình trạng không thuộc [Chờ phê duyệt, Đã phê duyệt]
- Các bước xử lý:
  1. Hệ thống cập nhật Tình trạng thành Bị từ chối
  2. Hệ thống cập nhật Ngày từ chối thành ngày hiện tại
  3. Hệ thống cập nhật Người phê duyệt thành người dùng hiện tại
  4. Hệ thống gọi hàm ghi để cập nhật dữ liệu
  5. Hệ thống kiểm tra nếu có dữ liệu tại trường Người tuyển dụng thì lập lịch hoạt động cho người đó
- Dữ liệu tự lấy: Ngày từ chối lấy từ ngày hiện tại; Người phê duyệt lấy từ người dùng hiện tại
- Kết quả: Tình trạng đổi giá trị thành Bị từ chối; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: lập lịch hoạt động cho Người tuyển dụng
- Hoàn tác: không hoàn tác được

#### Set to Draft
- Kích hoạt: nút Set to Draft trên Yêu cầu tuyển dụng
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Tình trạng không thuộc [Chờ phê duyệt, Bị từ chối]
- Các bước xử lý:
  1. Hệ thống cập nhật Tình trạng thành Dự thảo
  2. Hệ thống gửi thông báo hoạt động đến người phụ trách tuyển dụng nếu có dữ liệu tại trường Người phụ trách tuyển dụng
- Dữ liệu tự lấy: không có
- Kết quả: Tình trạng đổi giá trị thành Dự thảo; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: ghi chatter và gửi thông báo hoạt động cho người phụ trách tuyển dụng
- Hoàn tác: không hoàn tác được

#### Set to Done
- Kích hoạt: nút Set to Done trên Yêu cầu tuyển dụng
- Ai được chạy: Officer: Manage all applicants, Administrator. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Tình trạng không thuộc [Đang tuyển dụng]. Thiếu thì hệ thống báo chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống cập nhật Tình trạng thành Hoàn thành
  2. Hệ thống cập nhật Tình trạng thành Hoàn thành [Code]
- Dữ liệu tự lấy: không có
- Kết quả: Tình trạng đổi giá trị thành Hoàn thành; sinh không có; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: ghi chatter (lập lịch hoạt động cho người phụ trách tuyển dụng nếu có ID người phụ trách tuyển dụng)
- Hoàn tác: không hoàn tác được

#### Submit to Manager
- Kích hoạt: nút Submit to Manager trên Yêu cầu tuyển dụng
- Ai được chạy: người dùng. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Tình trạng không thuộc [Dự thảo].
- Các bước xử lý:
  1. Cập nhật Tình trạng thành Chờ phê duyệt
  2. Cập nhật Ngày xác nhận thành ngày hiện tại
  3. Hệ thống gửi thông báo hoạt động cho người phụ trách tuyển dụng nếu có dữ liệu người phụ trách tuyển dụng
- Dữ liệu tự lấy: Ngày xác nhận lấy từ ngày hiện tại
- Kết quả: Tình trạng đổi giá trị thành Chờ phê duyệt; sinh không có; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: ghi chatter và gửi thông báo hoạt động cho người phụ trách tuyển dụng
- Hoàn tác: không hoàn tác được

#### Tạo mới
- Kích hoạt: tự động khi tạo mới
- Ai được chạy: không có
- Điều kiện trước: không có
- Các bước xử lý:
  1. Hệ thống thực hiện kiểm tra kế hoạch nhân sự
- Dữ liệu tự lấy: không có
- Kết quả: không có
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Vị trí cần tuyển, Cấp bậc, Phòng ban, Tình trạng | "An existing request for this job position already exists." | [?] |
| Lưu thay đổi Phòng ban, Cấp bậc | "Department Inconsistency! The grade '%s' is applicable to the employees of the department '%s' only while the employee '%s' belongs to the department '%s'. Please change either the grade or the employee department or revise the grade's applicable department." | [?] |
| Bấm nút Approve | "Please select an existing job or contact your administrator for further help." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "Expected Employees must be greater than 0" | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

Hệ thống quy định quyền chỉnh sửa các trường thông tin dựa trên Tình trạng của Yêu cầu tuyển dụng.

| Nhóm trường | Điều kiện chỉnh sửa |
| :--- | :--- |
| Chủ đề, Vị trí cần tuyển, Chức danh Công việc, Phòng ban, Số NV cần tuyển, Ngày cần NV mới, Lý do, Công ty, Loại hợp đồng, Địa điểm làm việc, Báo cáo cho, Bằng cấp, Số năm kinh nghiệm, Chi tiết kinh nghiệm, Vi tính, Kỹ năng, Ngành, Lĩnh vực, Yêu cầu ngoại hình, Yêu cầu chứng chỉ, Cấp bậc, Ngoại ngữ, Quyền lợi khác, Thời gian làm việc, Lý do thay thế, Tuyển thay thế, Employees to Replace, Ngày kết thúc, Tuyển thêm, Tuyển vị trí mới, Hồ sơ năng lực, Loại/Quy Mô Dự Án, Chứng chỉ | Chỉ cho phép chỉnh sửa khi Tình trạng là **Dự thảo** hoặc **Chờ phê duyệt**. |
| Người tuyển dụng, Mô tả công việc, Yêu cầu công việc | Chỉ cho phép chỉnh sửa khi Tình trạng là **Dự thảo** hoặc **Chờ phê duyệt**. Trường này bị khóa khi Tình trạng là **Hoàn thành** hoặc **Bị từ chối**. |
| Mức lương thấp nhất, Mức lương vừa, Mức lương cao nhất, Mức lương thấp nhất theo cấp bậc, Mức lương vừa theo cấp bậc, Mức lương cao nhất theo cấp bậc | Khóa khi Tình trạng thuộc [cancel, refuse] [?]. |
| Người đề nghị, Tình trạng, Ứng viên, Được duyệt bởi | Không cho phép chỉnh sửa thủ công. |

Thêm và xóa dữ liệu

*   Thêm mới: Hệ thống kiểm tra sự tồn tại của yêu cầu cho vị trí công việc này. Nếu yêu cầu đã tồn tại, hệ thống báo lỗi: "An existing request for this job position already exists."
*   Kiểm tra cấp bậc: Hệ thống kiểm tra tính nhất quán của cấp bậc và phòng ban. Nếu cấp bậc chỉ áp dụng cho nhân viên của một phòng ban nhất định nhưng nhân viên hiện tại thuộc phòng ban khác, hệ thống sẽ báo lỗi: "Department Inconsistency! The grade '%s' is applicable to the employees of the department '%s' only while the employee '%s' belongs to the department '%s'. Please change either the grade or the employee department or revise the grade's applicable department."

Xóa chứng từ

Chưa xác định [?] trạng thái nào cho phép xóa chứng từ.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Hệ thống thực hiện kiểm tra các Yêu cầu tuyển dụng quá hạn phê duyệt định kỳ.

Cấu hình tự động chạy
*   Tên nghiệp vụ: Recruitment Request: Send Reminder Email for Approval
*   Tần suất: 12 giờ một lần
*   Trạng thái: Hoạt động
*   Số lần chạy: Không giới hạn
*   Bản ghi tác động: Yêu cầu tuyển dụng
*   Hành động: Gửi email nhắc nhở phê duyệt cho các yêu cầu quá hạn.
*   Xử lý lỗi: Không có.
*   Cấu hình: Theo cấu hình khi cài [?].

Thông báo và theo dõi
Hệ thống gửi email nhắc nhở khi phát hiện yêu cầu quá hạn.
*   Nội dung email: [Phê duyệt] Yêu cầu Tuyển dụng {{ object.name }}
*   Người nhận: Người dùng hiện tại đang thực hiện tác vụ.
*   Theo dõi thay đổi: Hệ thống ghi lại lịch sử thay đổi cho các trường: Chủ đề, Vị trí cần tuyển, Phòng ban, Người tuyển dụng, Nhân viên được tuyển, Số NV cần tuyển, Ngày cần NV mới, Công ty, Hoạt động, Là đặc biệt, Là tuyển nội bộ, Công trường.

> **Lưu ý:** Hệ thống thực hiện gửi email và cập nhật lịch trình hoạt động cho yêu cầu tuyển dụng.

## Liên kết phân hệ khác

Không có phát sinh sang phân hệ khác trong dữ kiện.

## Báo cáo liên quan

Yêu cầu tuyển dụng
*   Đường dẫn: Không có.
*   Người xem: Không có.
*   Tham số lọc: Không có.
*   Nguồn dữ liệu và điều kiện chọn dòng: Không có.
*   Định dạng: Không có.
*   Khổ giấy: Không có.
*   In nhiều bản ghi: Không có.
*   Ngôn ngữ in: Không có.
*   Lưu bản in thành tệp đính kèm: Không có.

Bảng mô tả công việc
*   Đường dẫn: Không có.
*   Người xem: Không có.
*   Tham số lọc: Không có.
*   Nguồn dữ liệu và điều kiện chọn dòng: Không có.
*   Định dạng: Không có.
*   Khổ giấy: Không có.
*   In nhiều bản ghi: Không có.
*   Ngôn ngữ in: Không có.
*   Lưu bản in thành tệp đính kèm: Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| user | có | có | có | có |
| Officer: Manage all applicants | có | - | - | - |
| Administrator | có | - | - | - |
| site candidate | có | - | - | - |

Hệ thống phân quyền dựa trên quyền truy cập mẫu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Người dùng yêu cầu tuyển dụng chỉ thấy các yêu cầu do chính họ tạo hoặc các yêu cầu mà họ là người theo dõi. Người dùng thuộc nhóm Người dùng tuyển dụng có quyền xem, sửa, tạo yêu cầu nếu họ là người tuyển dụng được chỉ định. Quản lý tuyển dụng có toàn quyền trên các yêu cầu tuyển dụng. Nhóm Ứng viên trang web chỉ có quyền xem các yêu cầu tuyển dụng cho công trình đang trong trạng thái tuyển dụng và đã được công bố trên website.

Quy tắc lọc bản ghi áp dụng cho mọi người và yêu cầu thỏa mãn đồng thời các điều kiện toàn cục. Các quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện. Hệ thống hỗ trợ đa công ty với trường công ty và quy tắc lọc theo công ty. Các nút Gửi cho quản lý, Phê duyệt, Từ chối, Bắt đầu tuyển dụng và Đặt thành hoàn tất được ẩn hoặc hiện dựa trên nhóm người dùng. Hệ thống thực hiện các chức năng vượt phân quyền cho các trường và hàm liên quan đến bộ phận và kiểm tra yêu cầu hiện có.

> **Lưu ý:** Các quyền hạn cụ thể cho từng vai trò chưa xác định [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Ứng viên | Danh sách dòng con của chứng từ | Ứng viên |
| Nhân viên đã tuyển | Danh sách dòng con của chứng từ | Nhân viên |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-H-001 | Hệ thống kiểm tra quyền quản lý bộ phận khi gán mặc định bộ phận cho yêu cầu tuyển dụng. Nếu người dùng không phải quản lý viên của bộ lậu phận đó, hệ thống trả về giá trị trống. | Việc sử dụng quyền hệ thống tại đây là cần thiết để truy cập dữ liệu bộ phận nhằm mục đích kiểm tra quyền quản lý. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/HCM/hr_recruitment_request.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là logic nghiệp vụ cụ thể để đảm bảo tính bảo mật của dữ liệu. |
| HT-H-002 | Hệ thống kiểm tra sự tồn tại của yêu cầu tuyển dụng cho một vị trí công việc khi người dùng thực hiện thao tác. Hệ thống sử dụng quyền hệ thống để thực hiện việc tìm kiếm và đếm số lượng yêu cầu tuyển dụng hiện có. | Việc sử dụng quyền hệ thống cho phép truy cập dữ liệu mà người dùng hiện tại không có quyền truy cập. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/HCM/hr_recruitment_request.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/HCM/hr_recruitment_request.md](../../_tech/HCM/hr_recruitment_request.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
