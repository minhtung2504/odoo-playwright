---
title: Ca trực
linh_vuc: Nhân sự & Lương
loai: chung_tu
model: planning.sheet
do_tin_cay: Code+View
cap_nhat: 2026-11-25
---
# Ca trực

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-25 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Quản lý các ca trực
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Nháp, Đã xác nhận, Đã đăng, Đã hủy
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Confirm, Publish and Send, Cancel, Draft, Import, Mở ca trực
- [Chặn chính](#quy-tắc-chặn): Bấm nút Confirm khi không ở trạng thái Nháp hoặc thiếu ca trực, Bấm nút Publish and Send khi không thuộc quyền, Bấm nút Cancel khi trạng thái thuộc Đã xác nhận hoặc Đã đăng, Bấm nút Draft khi không ở trạng thái Đã hủy
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Ca trực: Làm thế nào để chuyển ca trực sang trạng thái Đã xác nhận?
Cách hỏi khác: Cách xác nhận ca trực; Quy trình xác nhận ca trực
Nhấn nút Confirm khi bản ghi đang ở trạng thái Nháp và có ít nhất một ca trực. Hệ thống sẽ cập nhật trạng thái thành Đã xác nhận. Xem mục Xác nhận.

#### Ca trực: Nút Publish and Send có tác dụng gì?
Cách hỏi khác: Nút đăng và gửi làm gì?; Chức năng Publish and Send
Nút này dùng để gửi thông báo và tạo bản ghi lập kế hoạch. Hệ thống sẽ kiểm tra quyền quản lý, kiểm tra các ca trực đã đăng, kiểm tra email nhân viên và cập nhật lại dữ liệu chấm công. Xem mục Publish and Send.

#### Ca trực: Làm thế nào để đưa ca trực về trạng thái Nháp?
Cách hỏi khác: Cách chuyển về bản nháp; Cách reset ca trực về nháp
Nhấn nút Draft khi bản ghi đang ở trạng thái Đã hủy. Hệ thống sẽ chuyển trạng thái của ca trực sang Nháp. Xem mục Chuyển về bản nháp.

#### Ca trực: Tại sao hệ thống báo lỗi khi bấm nút Cancel?
Cách hỏi khác: Lỗi không cho phép hủy ca trực; Tại sao không hủy được ca trực
Hệ thống báo lỗi nếu trạng thái hiện tại của ca trực thuộc nhóm (Đã xác nhận, Đã đăng). Xem mục Quy tắc chặn.

#### Ca trực: Nút Mở ca trực hiển thị cái gì?
Cách hỏi khác: Xem lịch trình làm việc; Xem danh sách ca trực
Hệ thống mở cửa sổ xem lịch trình làm việc với các chế độ xem Gantt, Danh sách và Biểu mẫu. Hệ thống tự động thiết lập ngày bắt đầu là ngày bắt đầu của ca trực và lọc dữ liệu theo ID của ca trực hiện tại. Xem mục Nút bấm và chức năng.

#### Ca trực: Làm thế nào để nhập dữ liệu từ tệp tin?
Cách hỏi khác: Cách import dữ liệu ca trực; Nhập dữ liệu từ file
Nhấn nút Import khi bản ghi không ở trạng thái Nháp hoặc không được nhập. Hệ thống sẽ mở cửa sổ mới để nhập dữ liệu từ tệp tin. Xem mục Nhập dữ liệu.

#### Ca trực: Làm thế nào để hủy một ca trực đã đăng?
Cách hỏi khác: Cách hủy ca trực; Hủy ca trực khi đang ở trạng thái Đã đăng?
Mở bản ghi Ca trực có trạng thái không thuộc Đã xác nhận và Đã đăng, sau đó nhấn nút Cancel. Hệ thống sẽ thực hiện gỡ đăng các ca trực đang ở trạng thái Đã đăng trước khi chuyển sang trạng thái Đã hủy. Xem mục Hủy.

#### Ca trực: Làm thế nào để chuyển một ca trực từ trạng thái Đã hủy về Nháp?
Cách hỏi khác: Cách reset ca trực về bản nháp; Chuyển trạng thái Đã hủy sang Nháp?
Mở bản ghi Ca trực có trạng thái khác Đã hủy và nhấn nút Draft. Hệ thống sẽ cập nhật trạng thái của Ca trực sang Nháp. Xem mục Chuyển về bản nháp.

#### Ca trực: Ai có quyền thực hiện hành động Công bố và gửi?
Cách hỏi khác: Ai được phép Publish and Send?; Quyền thực hiện hành động Công bố và gửi?
Người dùng phải thuộc nhóm quản lý để thực hiện hành động này. Nếu không thuộc nhóm quản lý, hệ thống sẽ báo lỗi không cho phép thực hiện. Xem mục Liên kết phân hệ khác.

#### Ca trực: Hệ thống tự động thực hiện gì khi nhấn nút Publish and Send?
Cách hỏi khác: Các bước xử lý khi Publish and Send; Publish and Send làm gì?
Hệ thống kiểm tra quyền người dùng, kiểm tra xem các ca trực đã được đăng chưa và kiểm tra danh sách nhân viên thiếu email công việc. Hệ thống thực hiện tính toán lại dữ liệu chấm công, tạo mới bản ghi lập kế hoạch, gửi thông báo và cập nhật trạng thái thành Đã đăng. Xem mục Publish and Send.

#### Ca trực: Làm thế nào để nhập dữ liệu ca trực từ tệp tin?
Cách hỏi khác: Cách Import ca trực; Nhập dữ liệu từ file?
Mở bản ghi Ca trực có trạng thái khác Nháp hoặc không Nhập, sau đó nhấn nút Import. Hệ thống sẽ mở cửa sổ mới để nhập dữ liệu Ca trực từ tệp tin. Xem mục Nhập dữ liệu.

#### Ca trực: Các trường nào được phép sửa khi Ca trực ở trạng thái Nháp?
Cách hỏi khác: Sửa gì được khi ở trạng thái Nháp?; Cho phép sửa trường nào khi là bản nháp?
Người dùng được phép sửa các trường Tên, Lên kế hoạch bởi, Ngày bắt đầu, Ngày kết thúc và Ca làm việc. Các trường này sẽ bị khóa khi trạng thái chuyển sang Đã xác nhận hoặc Đã đăng. Xem mục Sửa và xóa theo trạng thái.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập menu Planning ‣ Manager ‣ Shift Planning Sheets để quản lý các ca trực.

Các danh mục cần khai báo trước gồm:
* Lên kế hoạch bởi
* Công ty

Cách cấp số chứng từ: không có.

## Quy trình

Nháp -> Đã xác nhận -> Đã đăng / Đã hủy

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Nháp | Đã xác nhận | Confirm | - | Phải có ít nhất một ca trực |
| Đã xác nhận | Đã đăng | Publish and Send | Quản lý lập kế hoạch | - |
| Đã xác nhận | Đã hủy | Cancel | Administrator | Trạng thái không thuộc (Đã xác nhận, Đã đăng) |
| Đã hủy | Nháp | Draft | - | - |
| Nháp | - | Import | Trạng thái khác Nháp hoặc không Nhập | - |
| - | - | Mở ca trực | - | Luôn |

> **Lưu ý:** Nút Publish and Send sẽ gửi thông báo và tạo bản ghi kế hoạch nếu các ca trực chưa được đăng. Nếu tất cả các ca trực đã được đăng, hệ thống sẽ hiển thị cảnh báo.

> **Quan trọng:** Việc hủy ca trực sẽ thực hiện gỡ đăng các ca trực đang ở trạng thái Đã đăng trước khi chuyển sang trạng thái Đã hủy.

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới
1. Truy cập menu Shift Planning Sheets.
2. Nhấn nút tạo mới để tạo Ca trực.
3. Nhập các thông tin bắt buộc:
    - Tên
    - Lên kế hoạch bởi
    - Ngày bắt đầu
    - Ngày kết thúc
    - Công ty
4. Nhấn lưu để lưu bản ghi với trạng thái Nháp.

### Xác nhận
1. Mở bản ghi Ca trực có trạng thái khác Nháp.
2. Nhấn nút Confirm.
3. Hệ thống cập nhật trường Trạng thái.

### Đăng và gửi
1. Mở bản ghi Ca trực có trạng thái khác Đã xác nhận.
2. Nhấn nút Publish and Send.
3. Hệ thống cập nhật trường Trạng thái.

### Hủy
1. Mở bản ghi Ca trực có trạng thái không thuộc Đã xác nhận và Đã đăng.
2. Nhấn nút Cancel.
3. Hệ thống cập nhật trường Trạng thái.

### Chuyển về bản nháp
1. Mở bản ghi Ca trực có trạng thái khác Đã hủy.
2. Nhấn nút Draft.
3. Hệ thống cập nhật trường Trạng thái.

### Nhập dữ liệu
1. Mở bản ghi Ca trực có trạng thái khác Nháp hoặc không Nhập.
2. Nhấn nút Import.
3. Hệ thống thực hiện nhập dữ liệu.

### Xem danh sách ca trực
1. Nhấn nút Xem danh sách ca trực để xem danh sách các ca trực.

## Kịch bản minh họa

Mức tin cậy: [Code]

### Kịch bản công bố và gửi kế hoạch

Kịch bản này mô tả quy trình từ khi tạo ca trực đến khi hoàn tất việc công bố và gửi thông báo cho nhân viên.

1. Người dùng tạo mới ca trực với trạng thái Nháp.
2. Người dùng nhấn nút Confirm để xác nhận ca trực. Hệ thống kiểm tra điều kiện phải có ít nhất một ca trực thuộc và cập nhật trạng thái thành Đã xác nhận.
3. Người dùng thuộc nhóm quản lý lập kế hoạch nhấn nút Publish and Send.
4. Hệ thống thực hiện các bước sau:
    - Kiểm tra xem tất cả các ca trực đã được đăng chưa.
    - Kiểm tra danh sách nhân viên thiếu địa chỉ email công việc.
    - Xác định thời gian bắt đầu và kết thúc của các ca trực để tạo mới bản ghi lập kế hoạch.
    - Xóa các bản ghi chấm công cũ trong khoảng thời gian hiệu lực và tính toán lại ngày chấm công.
    - Tính toán lại mẫu ca trực cho các yêu cầu chấm công thủ công thuộc loại lập kế hoạch.
    - Tạo mới bản ghi lập kế hoạch và gửi thông báo cho các nhân viên liên quan.
    - Cập nhật trạng thái ca trực thành Đã đăng.
5. Kết quả:
    - Trạng thái ca trực chuyển sang Đã đăng.
    - Hệ thống sinh bản ghi lập kế hoạch ở trạng thái chưa xác định [?].
    - Bút toán Nợ/Có được ghi nhận theo trường cấu hình.

> **Lưu ý:** Nếu tất cả các ca trực đã được đăng, hệ thống sẽ hiển thị thông báo cảnh báo. Nếu có nhân viên thiếu email công việc, hệ thống sẽ trả về danh sách này để hiển thị.

### Kịch bản khôi phục ca trực từ trạng thái Đã hủy

Kịch bản này mô tả cách đưa một ca trực đã bị hủy trở lại trạng thái để chỉnh sửa.

1. Ca trực hiện đang ở trạng thái Đã hủy.
2. Người dùng nhấn nút Draft.
3. Hệ thống kiểm tra trạng thái hiện tại và chuyển trạng thái của ca trực về Nháp.
4. Kết quả:
    - Trạng thái ca trực chuyển sang Nháp.
    - Không có chứng từ mới nào được sinh ra.
    - Bút toán Nợ/Có được ghi nhận theo trường cấu hình.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (12 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tên | Name | Tên | Tùy chỉnh Xboss |
| Trạng thái | State | Trạng thái | Tùy chỉnh Xboss |
| Lên kế hoạch bởi | Planned by | Lên kế hoạch bởi | Tùy chỉnh Xboss |
| Ngày bắt đầu | Start Date | Ngày bắt đầu | Tùy chỉnh Xboss |
| Ngày kết thúc | End Date | Ngày kết thúc | Tùy chỉnh Xboss |
| Ca làm việc | Slots | Ca làm việc | Tùy chỉnh Xboss |
| Số lượng ca làm việc | Slot Count | Số lượng ca làm việc | Tùy chỉnh Xboss |
| Công ty | Company | Công ty | Tùy chỉnh Xboss |
| Lý do | Reasons | Lý do | Tùy chỉnh Xboss |
| Nhập | Imported | Nhập | Tùy chỉnh Xboss |
| Lịch sử đã phân ca | Planning Slots Values | - | Tùy chỉnh Xboss |
| Cảnh báo tính lại dữ liệu vào/ra | Recompute Attendance Warning Message | Cảnh báo tính lại dữ liệu vào/ra | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tên | Tự tính | tự tính từ Ngày bắt đầu (có lưu) | Luôn bắt buộc | Khóa khi Trạng thái khác Nháp |
| Trạng thái | Người dùng nhập | mặc định Nháp | - | Luôn sửa được |
| Lên kế hoạch bởi | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Khóa khi luôn khóa trên một số màn hình hoặc Trạng thái khác Nháp |
| Ngày bắt đầu | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Khóa khi Trạng thái khác Nháp |
| Ngày kết thúc | Tự tính | tự tính từ Ngày bắt đầu (có lưu) | Luôn bắt buộc | Khóa khi Trạng thái khác Nháp |
| Ca làm việc | Người dùng nhập | - | - | Khóa khi Nhập hoặc Trạng thái khác Nháp |
| Số lượng ca làm việc | Tự tính | tự tính từ Ca làm việc | - | Luôn sửa được |
| Công ty | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Luôn sửa được |
| Lý do | Người dùng nhập | - | - | Luôn sửa được |
| Nhập | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Lịch sử đã phân ca | Người dùng nhập | - | - | Luôn sửa được |
| Cảnh báo tính lại dữ liệu vào/ra | Tự tính | tự tính từ Trạng thái | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Trạng thái:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Nháp | - |
| Đã xác nhận | - |
| Đã đăng | - |
| Đã hủy | - |

## Giá trị tự động điền

Lúc tạo mới:
- Trạng thái: mặc định Nháp
- Lên kế hoạch bởi: mặc định tính lúc tạo mới [Code]
- Ngày bắt đầu: mặc định tính lúc tạo mới [Code]
- Công ty: mặc định tính lúc tạo mới [Code]
- Nhập: mặc định False

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Tên, Ngày kết thúc

Khi bấm nút:
- Confirm: ghi Trạng thái
- Publish and Send: ghi Trạng thái
- Cancel: ghi Trạng thái
- Draft: ghi Trạng thái

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Confirm | ẩn khi Trạng thái khác Nháp | - | Tùy chỉnh Xboss | có |
| Import | ẩn khi Trạng thái khác Nháp hoặc không Nhập | - | Tùy chỉnh Xboss | có |
| Publish and Send | ẩn khi Trạng thái khác Đã xác nhận | - | Tùy chỉnh Xboss | có |
| Cancel | ẩn khi Trạng thái không thuộc (Đã xác nhận, Đã đăng) | Administrator | Tùy chỉnh Xboss | có |
| Draft | ẩn khi Trạng thái khác Đã hủy | - | Tùy chỉnh Xboss | có |
| action_open_shifts | luôn hiện | - | Tùy chỉnh Xboss | có |

#### Publish and Send
- Kích hoạt: nút Publish and Send trên Ca trực
- Ai được chạy: nhóm quản lý lập kế hoạch. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái khác Đã xác nhận. Thiếu thì hệ thống báo "You are not allowed to publish and send this sheet."
- Các bước xử lý:
  1. Hệ thống kiểm tra quyền của người dùng thực hiện.
  2. Hệ thống kiểm tra xem tất cả các ca trực đã được đăng chưa. Nếu tất cả đã được đăng hoặc không có dữ liệu thời gian bắt đầu/kết thúc, hệ thống hiển thị thông báo cảnh báo "All shifts are already published and sent."
  3. Hệ thống kiểm tra danh sách nhân viên chưa có email công việc. Nếu có, hệ thống trả về thông tin để hiển thị danh sách này.
  4. Hệ thống lấy danh sách chấm công của người dùng trong khoảng thời gian hiệu lực và thực hiện các xử lý sau:
     - Xóa các bản ghi chấm công cũ trong khoảng thời gian hiệu lực.
     - Tính toán lại ngày chấm công.
     - Tạo mới các bản ghi chấm công.
     - Tạo lại các bản ghi công việc để đồng bộ với dữ liệu chấm công.
  5. Hệ thống lấy danh sách yêu cầu chấm công thủ công và thực hiện các xử lý sau:
     - Tính toán lại mẫu ca trực cho các yêu cầu chấm công thủ công thuộc loại lập kế hoạch.
     - Xóa bản ghi chấm công cũ.
     - Tạo mới bản ghi chấm công.
     - Tạo lại các bản ghi công việc để đồng bộ với dữ liệu chấm công.
  6. Hệ thống thực hiện các xử lý của bản gốc:
     - Xác định thời gian bắt đầu và kết thúc của các ca trực.
     - Kiểm tra và trả về danh sách nhân viên chưa có email công việc (nếu có).
     - Tạo mới bản ghi lập kế hoạch với thời gian bắt đầu và kết thúc.
     - Gửi thông báo lập kế hoạch cho các ca trực và nhân viên liên quan.
     - Cập nhật Trạng thái thành Đã đăng.
  7. Hệ thống cập nhật giá trị các ô ca trực dựa trên các giá trị mới nhất.
  8. Hệ thống cập nhật lại các bản ghi chấm công của người dùng dựa trên các ca trực thay đổi.
- Dữ liệu tự lấy: thời gian bắt đầu và kết thúc lấy từ các ca trực liên quan
- Kết quả: Trạng thái đổi thành Đã đăng; sinh bản ghi lập kế hoạch ở trạng thái chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: gửi thông báo thành công hoặc cảnh báo; kiểm tra và hiển thị danh sách nhân viên thiếu email công việc; cập nhật và đồng bộ dữ liệu chấm công và bản ghi công việc
- Hoàn tác: không hoàn tác được

#### Draft
- Kích hoạt: nút Draft trên Ca trực
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái phải là Đã hủy. Thiếu thì hệ thống báo "The sheet must be in cancelled state to be reset to draft."
- Các bước xử lý:
  1. Hệ thống kiểm tra trạng thái hiện tại của Ca trực
  2. Hệ thống chuyển trạng thái của Ca trực sang Nháp
- Dữ liệu tự lấy: không có
- Kết quả: Trạng thái đổi thành Nháp; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Confirm
- Kích hoạt: nút Confirm trên Ca trực
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái là Nháp; có ít nhất một Ca trực thuộc. Thiếu thì hệ thống báo "The sheet must be in draft state to be confirmed." hoặc "The sheet must have at least one slot to be confirmed."
- Các bước xử lý:
  1. Hệ thống kiểm tra trạng thái hiện tại của Ca trực.
  2. Hệ thống kiểm tra số lượng Ca trực thuộc.
  3. Hệ thống cập nhật Trạng thái thành Đã xác nhận.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: Trạng thái đổi giá trị thành Đã xác nhận; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Cancel
- Kích hoạt: nút Cancel trên Ca trực
- Ai được chạy: Administrator. Chạy với quyền hệ thống (bỏ qua phân quyền): có
- Điều kiện trước: Trạng thái không thuộc (Đã xác nhận, Đã đăng). Thiếu thì hệ thống báo "You are not allowed to cancel this sheet."
- Các bước xử lý:
  1. Hệ thống kiểm tra người dùng có thuộc nhóm quản lý kế hoạch hay không.
  2. Hệ thống thực hiện hủy đăng các ca trực có trạng thái Đã đăng.
  3. Hệ thống cập nhật Trạng thái thành Đã hủy.
- Dữ liệu tự lấy: -
- Kết quả: Trạng thái đổi giá trị thành Đã hủy; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Import
- Kích hoạt: nút Import trên Ca trực
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái khác Nháp hoặc không Nhập.
- Các bước xử lý:
  1. Hệ thống mở cửa sổ mới để nhập dữ liệu Ca trực.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Mở ca trực trên Ca trực
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống mở cửa sổ xem lịch trình làm việc với tên hiển thị là Mở ca trực: [Tên ca trực]
  2. Hệ thống hiển thị dữ liệu theo chế độ xem Gantt, Danh sách và Biểu mẫu
  3. Hệ thống thiết lập ngày bắt đầu mặc định là ngày bắt đầu của ca trực
  4. Hệ thống thiết lập quy mô hiển thị mặc định là tháng
  5. Hệ thống lọc dữ liệu theo ID của ca trực hiện tại
- Dữ liệu tự lấy: ngày bắt đầu lấy từ ngày bắt đầu của ca trực
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

không có

## Wizard

Mở từ nút Import.

Cần chọn bản ghi Ca trực trước khi mở.

Các trường nhập và mặc định:
- Bảng: không bắt buộc, không có mặc định.
- Tên: Luôn bắt buộc, tự tính từ Bảng (có lưu).
- Tệp: Luôn bắt buộc, không có mặc định.
- Tên tệp: không bắt buộc, không có mặc định.
- Ngày bắt đầu: Luôn bắt buộc, tự tính từ Bảng (có lưu).
- Ngày kết thúc: Luôn bắt buộc, tự tính từ Bảng (có lưu).
- Chạy thử?: không bắt buộc, mặc định False.
- Hiển thị các tùy chọn nâng cao?: không bắt buộc, mặc định False.
- Số dòng: không bắt buộc, mặc định 3.
- Số cột: không bắt buộc, mặc định 4.

Kết quả: Hệ thống tạo bản ghi nhập dữ liệu từ tệp tin, kiểm tra nội dung tệp và xác thực các cột lịch trình làm việc. Nếu tệp không có nội dung hoặc bị lỗi, hệ thống báo lỗi. Nếu ô trong cột lịch trình bị trống, hệ thống báo lỗi.

Hành động hủy: chưa xác định [?].

Giới hạn số bản ghi khi xử lý hàng loạt: chưa xác định [?].

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Bấm nút Confirm | "The sheet must be in draft state to be confirmed." | [?] |
| Bấm nút Confirm | "The sheet must have at least one slot to be confirmed." | [?] |
| Bấm nút Publish and Send | "You are not allowed to publish and send this sheet." | [?] |
| Bấm nút Cancel | "You are not allowed to cancel this sheet." | [?] |
| Bấm nút Draft | "The sheet must be in cancelled state to be reset to draft." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái Nháp | Trạng thái Đã xác nhận | Trạng thái Đã đăng | Trạng thái Đã hủy |
| :--- | :--- | :--- | :--- | :--- |
| Tên | Cho phép sửa | Khóa | Khóa | Khóa |
| Lên kế hoạch bởi | Cho phép sửa | Khóa | Khóa | Khóa |
| Ngày bắt đầu | Cho phép sửa | Khóa | Khóa | Khóa |
| Ngày kết thúc | Cho phép sửa | Khóa | Khóa | Khóa |
| Ca làm việc | Cho phép sửa | Khóa | Khóa | Khóa |

Chi tiết điều kiện:
*   Thêm mới: Chưa xác định [?].
*   Xóa: Chưa xác định [?].
*   Xóa chứng từ: Chưa xác định [?].

> **Lưu ý:** Trường Lên kế hoạch bởi bị khóa trên một số màn hình hoặc khi Trạng thái khác Nháp.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

không có

## Liên kết phân hệ khác

Mức tin cậy: [Code]

### Liên kết phân hệ khác

Khi thực hiện hành động Công bố và gửi, hệ thống thực hiện các xử lý sau:

Điều kiện thực hiện
Người dùng phải thuộc nhóm quản lý để thực hiện hành động này. Nếu không thuộc nhóm quản lý, hệ thống báo lỗi không cho phép thực hiện.

Xử lý dữ liệu
Hệ thống kiểm tra trạng thái của các ca trực.
Nếu tất cả các ca trực đã ở trạng thái Đã công bố và gửi, hệ thống hiển thị thông báo cảnh báo.
Nếu chưa có ca trực nào được công bố hoặc gửi, hệ thống thực hiện các bước sau:
1. Kiểm tra danh sách nhân viên thiếu địa chỉ email. Nếu có, hệ thống trả về thông báo về danh sách này.
2. Tạo mới bản kế hoạch với thời gian bắt đầu và thời gian kết thúc dựa trên các ca trực.
3. Gửi bản kế hoạch cho các nhân viên tương ứng.
4. Cập nhật trạng thái của bản kế hoạch thành Đã công bố và gửi.

Cập nhật chấm công
Hệ thống thực hiện tính toán lại dữ liệu chấm công sau khi thực hiện hành động Công bố và gửi:
* Tính toán lại chấm công người dùng:
    * Hệ thống xác định các bản ghi chấm công của người dùng trong khoảng thời gian bị ảnh hưởng.
    * Xóa các bản ghi chấm công cũ trong khoảng thời gian này nếu chúng khớp với mã QR hoạt động quy định.
    * Tính toán lại ngày chấm công.
    * Đồng bộ hóa dữ liệu chấm công.
    * Tạo lại các bản ghi công việc để đồng bộ với dữ liệu chấm công mới.
* Tính toán lại chấm công thủ công:
    * Hệ thống xác định các yêu cầu chấm công thủ công thuộc loại kế hoạch.
    * Tính toán lại mẫu ca trực cho các yêu cầu này.
    * Xóa các bản ghi chấm công cũ liên quan.
    * Tạo mới các bản ghi chấm công.
    * Tạo lại các bản ghi công việc để đồng bộ với dữ cả chấm công mới.

> **Lưu ý:** Các hành động xóa và tạo mới bản ghi chấm công được thực hiện để đảm bảo dữ liệu chấm công khớp với lịch trình sau khi công bố.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Supervisor | có | có | có | có |
| Administrator | có | có | có | có |

Hệ thống phân quyền dựa trên quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Giám sát lập kế hoạch chỉ có quyền đọc bản ghi thuộc sở hữu cá nhân hoặc bản ghi ở trạng thái Đã xuất bản. Nhóm này có quyền tạo, chỉnh sửa và xóa bản ghi thuộc sở hữu cá nhân khi ở trạng thái Dự thảo hoặc Đã hủy. Người dùng thuộc nhóm Quản lý lập kế hoạch có quyền quản trị toàn bộ bản ghi lập kế hoạch.

Quy tắc lọc bản ghi áp dụng cho mọi người trong nhóm tương ứng. Hệ thống gộp quyền truy cập mẫu dữ liệu từ các nhóm và quy tắc lọc bản ghi. Quy tắc toàn cục phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện. Bản ghi lập kế hoạch có trường Công ty và áp dụng quy tắc lọc theo công ty cho tất cả người dùng.

Các nút và menu được ẩn hoặc hiện dựa trên nhóm quyền của người dùng. Một số chức năng chạy quyền hệ thống để thực hiện các tác vụ vượt phân quyền như gửi thông báo hoặc tính toán lại dữ liệu.

Vai trò Giám sát lập kế hoạch có quyền xem, tạo, chỉnh sửa và xóa bản ghi lập kế hoạch [Code].
Vai trò Quản lý lập kế hoạch có quyền xem, tạo, chỉnh sửa và xóa bản ghi lập kế hoạch [Code].
Vai trò Người dùng lập kế hoạch chưa xác định [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Ca làm việc | Danh sách dòng con của chứng từ | Ca trực |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-H-005 | Hệ thống thực hiện xóa và cập nhật lại dữ liệu chấm công của nhân viên trong khoảng thời gian quy định khi thực hiện hành động công bố và gửi thông báo. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/HCM/planning_sheet.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi thay đổi logic nghiệp vụ của Xboss. |
| HT-H-006 | Hệ thống tính toán lại và gửi thông báo cho các yêu cầu điểm danh thủ công khi thực hiện hành động Phát hành và gửi. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/HCM/planning_sheet.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/HCM/planning_sheet.md](../../_tech/HCM/planning_sheet.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
