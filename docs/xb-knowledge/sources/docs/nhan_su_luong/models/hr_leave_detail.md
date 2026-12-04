---
title: Chi tiết nghỉ
linh_vuc: Nhân sự & Lương
loai: chung_tu
model: hr.leave.detail
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Chi tiết nghỉ

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ chi tiết nghỉ
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Đệ trình, Chờ Duyệt, Chấp thuận Lần 2, Đã phê duyệt
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Chi tiết nghỉ: Khi nào trạng thái chuyển từ Chờ Duyệt sang Đã từ chối?
Cách hỏi khác: Làm sao để chuyển sang Đã từ chối; Điều kiện chuyển trạng thái Chờ Duyết là gì?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Quy trình.

#### Chi tiết nghỉ: Khi nào trạng thái chuyển từ Chờ Duyệt sang Chấp thuận Lần 2?
Cách hỏi khác: Làm sao để chuyển sang Chấp thuận Lần 2; Điều kiện chuyển trạng thái Chờ Duyết là gì?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Quy trình.

#### Chi tiết nghỉ: Khi nào trạng thái chuyển từ Chấp thuận Lần 2 sang Đã phê duyệt?
Cách hỏi khác: Làm sao để chuyển sang Đã phê duyệt; Điều kiện chuyển trạng thái Chấp thuận Lần 2 là gì?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Quy trình.

#### Chi tiết nghỉ: Tại sao không sửa được thông tin Nhân viên khi ở trạng thái Đệ trình?
Cách hỏi khác: Tại sao không sửa được Nhân viên; Tại sao không sửa được thông tin khi Đệ trình?
Hệ thống không cho phép sửa tay trường Nhân viên ở trạng thái Đệ trình.
Xem mục Sửa và xóa theo trạng thái.

#### Chi tiết nghỉ: Tại sao không sửa được thông tin Phòng ban khi ở trạng thái Chờ Duyệt?
Cách hỏi khác: Tại sao không sửa được Phòng ban; Tại sao không sửa được thông tin khi Chờ Duyết?
Hệ thống không cho phép sửa tay trường Phòng ban ở trạng thái Chờ Duyết.
Xem mục Sửa và xóa theo trạng thái.

#### Chi tiết nghỉ: Tại sao không sửa được thông tin Kiểu Nghỉ khi ở trạng thái Đã từ chối?
Cách hỏi khác: Tại sao không sửa được Kiểu Nghỉ; Tại sao không sửa được thông tin khi Đã từ chối?
Hệ thống không cho phép sửa tay trường Kiểu Nghỉ ở trạng thái Đã từ chối.
Xem mục Sửa và xóa theo trạng thái.

#### Chi tiết nghỉ: các trường thông tin có được sửa sau khi đã gửi duyệt không?
Cách hỏi khác: sửa thông tin khi đang chờ duyệt; chỉnh sửa trạng thái nghỉ?
Các trường Nhân viên, Phòng ban, Nghỉ, Kiểu Nghỉ, Chế độ và Tình trạng không được sửa tay trong mọi trạng thái từ Đệ trình đến Đã phê duyệt. Xem mục Sửa và xóa theo trạng trạng.

#### Chi tiết nghỉ: hệ thống có tự động điền thông tin nào không?
Cách hỏi khác: thông tin tự động điền; có trường nào tự lấy dữ liệu không?
Hệ thống không có giá trị tự động điền ngoài giá trị người dùng nhập. Xem mục Giá trị tự động điền.

#### Chi tiết nghỉ: dữ liệu này có gửi sang phân hệ nào khác không?
Cách hỏi khác: có sang kế toán không; có gửi sang kho không?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### Chi tiết nghỉ: báo cáo này lấy dữ liệu từ đâu?
Cách hỏi khác: nguồn dữ liệu báo cáo; xem báo cáo ở đâu?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

## Cấu hình trước khi dùng

Truy cập vào menu Time Off ‣ Reporting ‣ Time Off Details để xem báo cáo chi tiết nghỉ.

Các danh mục cần khai báo trước gồm:
* Nhân viên
* Phòng ban
* Nghỉ
* Kiểu Nghỉ

Không có tham số cần bật.

Không có cách cấp số chứng từ.

## Quy trình

Đệ trình -> Chờ Duyệt -> Đã từ chối / Chấp thuận Lần 2 -> Đã phê duyệt

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Đệ trình | Chờ Duyệt | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |
| Chờ Duyệt | Đã từ chối | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |
| Chờ Duyệt | Chấp thuận Lần 2 | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |
| Chấp thuận Lần 2 | Đã phê duyệt | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
1. Truy cập menu Time Off Details.
2. Thực hiện tạo mới chứng từ.
3. Nhập các thông tin bắt buộc.
4. Lưu chứng từ.

Kết quả: Hệ thống tạo mới chứng từ chi tiết nghỉ.

## Kịch bản minh họa

Kịch bản 1: Phê duyệt Chi tiết nghỉ

1. Người dùng tạo Chi tiết nghỉ với các thông tin cần thiết. Hệ thống chuyển trạng thái sang Chờ Duyệt.
2. Người quản lý xem xét và thực hiện các thao tác để chuyển trạng thái từ Chờ Duyệt sang Chấp thuận Lần 2.
3. Người quản lý thực hiện thao tác để chuyển trạng thái từ Chấp thuận Lần 2 sang Đã phê duyệt.

Trạng thái hệ thống:
- Trạng thái Chờ Duyệt được thiết lập sau khi gửi từ trạng thái Đệ trình.
- Trạng thái Chấp thuận Lần 2 được thiết lập từ trạng thái Chờ Duyệt.
- Trạng thái Đã phê duyệt được thiết lập từ trạng thái Chấp thuận Lần 2.

Dữ liệu hệ thống:
- Các bước chuyển trạng thái từ Đệ trình đến Đã phê duyệt chưa xác định [?].
- Người thực hiện các bước chuyển trạng thái chưa xác định [?].
- Điều kiện để chuyển trạng thái chưa xác định [?].

Chứng từ và bút toán:
- Không có chứng từ được sinh ra trong kịch bản này.
- Không có bút toán phát sinh trong kịch bản này.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (11 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Nhân viên | Employee | Chọn nhân viên thực hiện hoặc tham gia. | Tùy chỉnh Xboss |
| Phòng ban | Department | Chọn phòng ban quản lý. | Tùy chỉnh Xboss |
| Ngày bắt đầu | Date From | Chọn ngày bắt đầu. | Tùy chỉnh Xboss |
| Ngày kết thúc | Date To | Chọn ngày kết thúc. | Tùy chỉnh Xboss |
| Ngày | Date | Chọn ngày diễn ra. | Tùy chỉnh Xboss |
| Ngày | Days | Số ngày nghỉ. | Tùy chỉnh Xboss |
| Giờ | Hours | Số giờ nghỉ. | Tùy chỉnh Xboss |
| Nghỉ | Time Off | Chọn loại nghỉ phép. | Tùy chỉnh Xboss |
| Kiểu Nghỉ | Time Off Type | - | Tùy chỉnh Xboss |
| Chế độ | Mode | Chọn chế độ nghỉ. | Tùy chỉnh Xboss |
| Tình trạng | Status | Xem trạng thái hiện tại của đơn. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Nhân viên | Hệ thống điền | - | - | Không sửa tay |
| Phòng ban | Hệ thống điền | - | - | Không sửa tay |
| Ngày bắt đầu | Người dùng nhập | - | - | Luôn sửa được |
| Ngày kết thúc | Người dùng nhập | - | - | Luôn sửa được |
| Ngày | Người dùng nhập | - | - | Luôn sửa được |
| Ngày | Người dùng nhập | - | - | Luôn sửa được |
| Giờ | Người dùng nhập | - | - | Luôn sửa được |
| Nghỉ | Hệ thống điền | - | - | Không sửa tay |
| Kiểu Nghỉ | Hệ thống điền | - | - | Không sửa tay |
| Chế độ | Hệ thống điền | - | - | Không sửa tay |
| Tình trạng | Hệ thống điền | - | - | Không sửa tay |

### Trường lựa chọn

Giá trị của Chế độ:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Theo nhân viên | Quản lý theo cá nhân |
| Theo Công ty | Quản lý theo pháp nhân |
| Theo phòng ban | Quần lý theo đơn vị hành chính |
| Theo thẻ nhân viên | Quản lý theo thẻ định danh |

Giá trị của Tình trạng:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Đệ trình | - |
| Chờ Duyệt | - |
| Đã từ chối | - |
| Chấp thuận Lần 2 | - |
| Đã phê duyệt | - |

## Giá trị tự động điền

Không có giá trị tự động điền ngoài giá trị người dùng nhập. [Code+View]

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|



## Công thức tính

Không có công thức tính riêng.

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

Không có quy tắc chặn riêng được khai báo bằng ràng buộc hay thông báo lỗi trong code.

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Đệ trình | Chờ Duyệt | Đã từ chối | Chấp thuận Lần 2 | Đã phê duyệt |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Nhân viên | Không sửa tay | Không sửa tay | Không sửa tay | Không sửa tay | Không sửa tay |
| Phòng ban | Không sửa tay | Không sửa tay | Không sửa tay | Không sửa tay | Không sửa tay |
| Nghỉ | Không sửa tay | Không sửa tay | Không sửa tay | Không sửa tay | Không sửa tay |
| Kiểu Nghỉ | Không sửa tay | Không sửa tay | Không sửa tay | Không sửa tay | Không sửa tay |
| Chế độ | Không sửa tay | Không sửa tay | Không sửa tay | Không sửa tay | Không sửa tay |
| Tình trạng | Không sửa tay | Không sửa tay | Không sửa tay | Không sửa tay | Không sửa tay |

Chi tiết thêm/xóa
Chưa xác định [?].

Xóa chứng từ
Chưa xác định [?].

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Không có.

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
| Administrator | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản lý kỳ nghỉ được cấp quyền Đọc, Ghi, Tạo và Xóa đối với chi tiết kỳ nghỉ. Quyền truy cập được kế thừa từ nhóm Người dùng kỳ nghỉ.

Quy tắc lọc bản ghi áp dụng cho mọi người trong hệ thống. Hệ thống kiểm tra các quy tắc toàn cục và quy tắc nhóm; người dùng cần thỏa mãn tất cả quy tắc toàn cục và ít nhất một quy tắc nhóm để truy cập dữ liệu. Đối với dữ liệu đa công ty, mẫu dữ liệu không có trường công ty và không có quy tắc lọc theo công ty [?].

Hệ thống ẩn các trường, nút và menu dựa trên nhóm người dùng. Các chức năng chạy quyền hệ thống cho phép thực hiện hành động vượt phân quyền khi cần thiết. Vai trò cụ thể của từng nhóm người dùng chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-100 | Trường Chế độ không xuất hiện trên bất kỳ giao diện nào. | Trường này không ảnh hưởng đến quy trình nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_leave_detail.md#trường) | Giữ nguyên. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/hr_leave_detail.md](../../_tech/nhan_su_luong/hr_leave_detail.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
