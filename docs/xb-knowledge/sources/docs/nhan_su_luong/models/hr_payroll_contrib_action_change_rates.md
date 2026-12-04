---
title: Tỷ lệ Thay đổi Hành động Đóng góp từ lương
linh_vuc: Nhân sự & Lương
loai: wizard
model: hr.payroll.contrib.action.change.rates
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Tỷ lệ Thay đổi Hành động Đóng góp từ lương

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ Tỷ lệ Thay đổi Hành động Đóng góp từ lương
- [Ai thao tác](#phân-quyền): Nhân viên lương
- [Quy trình](#quy-trình): Thiết lập tỷ lệ thay đổi hành động đóng góp từ lương
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): Hệ thống báo lỗi khi lưu thay đổi nếu các bản ghi có loại khác nhau hoặc tỷ lệ đóng góp khác nhau
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Tỷ lệ Thay đổi Hành động Đóng góp từ lương: Tại sao không lưu được khi các bản ghi có tỷ lệ đóng góp của nhân viên khác nhau?
Cách hỏi khác: -
Tại sao không lưu được khi tỷ lệ khác nhau; Lỗi tỷ lệ đóng góp nhân viên
Hệ thống báo các bản ghi đóng góp bạn chọn có tỷ lệ đóng góp của nhân viên khác nhau. Bạn cần lọc cho các bản ghi có cùng tỷ lệ trước. Xem mục Quy tắc chặn.

#### Tỷ lệ Thay đổi Hành động Đóng góp từ lương: Tại sao không lưu được khi các bản ghi có tỷ lệ đóng góp của công ty khác nhau?
Cách hỏi khác: -
Tại sao không lưu được khi tỷ lệ công ty khác nhau; Lỗi tỷ lệ đóng góp công ty
Hệ thống báo các bản ghi đóng góp bạn chọn có tỷ lệ đóng góp của công ty khác nhau. Bạn cần lọc cho các bản ghi có cùng tỷ lệ trước. Xem mục Quy tắc chặn.

#### Tỷ lệ Thay đổi Hành động Đóng góp từ lương: Hệ thống tự động điền những thông tin nào khi tạo mới?
Cách hỏi khác: -
Thông tin tự động điền khi tạo mới; Các trường tự động điền
Hệ thống mặc định trường Đăng ký Đóng góp từ Lương theo màn hình hoặc nút mở chứng từ. Xem mục Giá trị tự động điền.

#### Tỷ lệ Thay đổi Hành động Đóng góp từ lương: Hệ thống tự động cập nhật những gì khi lưu chứng từ?
Cách hỏi khác: -
Cập nhật gì khi lưu; Các trường tự động cập nhật
Hệ thống tự động gán giá trị cho Tỷ lệ đóng góp của Nhân viên (%) và Tỷ lệ đóng góp của Công ty (%) khi lưu. Xem mục Giá trị tự động điền.

#### Tỷ lệ Thay đổi Hành động Đóng góp từ lương: Các trường nào được cập nhật khi lưu chứng từ?
Cách hỏi khác: Khi lưu chứng từ hệ thống cập nhật gì?; Trường nào tự động tính khi lưu?
Hệ thống tự động cập nhật Tỷ lệ đóng góp của Nhân viên (%) và Tỷ lệ đóng góp của Công ty (%) khi lưu chứng từ. Xem mục Giá trị tự động điền.

#### Tỷ lệ Thay đổi Hành động Đóng góp từ lương: Ai có quyền thực hiện các thao tác trên bản ghi?
Cách hỏi khác: Ai được phép chỉnh sửa bản ghi này?; Quyền hạn của nhóm Nhân viên lương là gì?
Người dùng thuộc nhóm Nhân viên lương có quyền đọc, ghi, tạo và xóa trên các bản ghi liên quan đến thay đổi tỷ lệ lương. Xem mục Phân quyền.

#### Tỷ lệ Thay đổi Hành động Đóng góp từ lương: Hệ thống báo lỗi gì khi lưu thay đổi Đăng ký Đóng góp từ Lương?
Cách hỏi khác: Tại sao không lưu được Đăng ký Đóng góp từ Lương?; Lỗi khi lưu Đăng ký Đóng góp từ Lương là gì?
Hệ thống báo lỗi nếu người dùng cố gắng sửa đổi các bản ghi của các loại khác nhau cùng một lúc hoặc các bản ghi có tỷ lệ đóng góp của nhân viên/công ty khác nhau. Xem mục Quy tắc chặn.

#### Tỷ lệ Thay đổi Hành động Đóng góp từ lương: Các bước thực hiện chức năng này là gì?
Cách hỏi khác: Quy trình thực hiện như thế nào?; Các bước thực hiện chức năng này?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### Tỷ lệ Thay đổi Hành động Đóng góp từ lương: Công thức tính các trường trong chứng từ này là gì?
Cách hỏi khác: Cách tính tỷ lệ đóng góp?; Công thức tính là gì?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### Tỷ lệ Thay đổi Hành động Đóng góp từ lương: Chứng từ này có liên kết sang phân hệ nào không?
Cách hỏi khác: Có gửi dữ liệu sang kế toán hay kho không?; Liên kết phân hệ khác?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

## Cấu hình trước khi dùng

Mở chứng từ tại menu Kế toán ‣ Cấu hình ‣ Thiết lập.

Danh mục cần khai báo trước: Đăng ký Đóng góp từ Lương.

Tham số cần bật: không có.

Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ này không có trường trạng thái.

Các bước chính của chức năng:
1. Thiết lập tỷ lệ thay đổi hành động đóng góp từ lương.
2. Hệ thống chưa xác định [?] các bước thực hiện cụ thể cho chức năng này.

## Hướng dẫn thao tác

1. Chọn chức năng tạo mới trong hệ thống.
2. Nhập thông tin vào trường Đăng ký Đóng góp từ Lương.
3. Lưu chứng từ.

Kết quả: Hệ thống tạo mới chứng từ Tỷ lệ Thay đổi Hành động Đóng góp từ lương với thông tin đã nhập.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản thiết lập tỷ lệ thay đổi hành động đóng góp từ lương

Hệ thống chưa xác định [?] các bước thực hiện cụ thể cho chức năng này. Do đó, không có kịch bản minh họa cho quy trình đi qua các trạng thái, các trường hệ thống tự điền, chứng từ được sinh hoặc bút toán Nợ/Có.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (3 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Đăng ký Đóng góp từ Lương | Payroll Contribution Register | Lưu danh sách các loại đóng góp từ lương. | Tùy chỉnh Xboss |
| Tỷ lệ đóng góp của Nhân viên (%) | Employee Contribution Rate (%) | Xác định tỷ lệ đóng góp của nhân viên. | Tùy chỉnh Xboss |
| Tỷ lệ đóng góp của Công ty (%) | Company Contribution Rate (%) | Xác định tỷ lệ đóng góp của công ty. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Đăng ký Đóng góp từ Lương | Người dùng nhập | mặc định theo màn hình hoặc nút mở chứng từ | Luôn bắt buộc | Luôn sửa được |
| Tỷ lệ đóng góp của Nhân viên (%) | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Tỷ lệ đóng góp của Công ty (%) | Tự tính | tự tính (có lưu) | - | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Đăng ký Đóng góp từ Lương: mặc định theo màn hình hoặc nút mở chứng từ

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Tỷ lệ đóng góp của Nhân viên (%), Tỷ lệ đóng góp của Công ty (%)

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|



## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Đăng ký Đóng góp từ Lương | "You may not be able to modify registers of different types (%s) at the same time. Please filter for a single type first." | [?] |
| Lưu thay đổi Đăng ký Đóng góp từ Lương | "The contribution registers of `%s` you selected have different employee contribution rates. You may want to filter for the registers of the same rate first. Details: %s" | [?] |
| Lưu thay đổi Đăng ký Đóng góp từ Lương | "The contribution registers of `%s` you selected have different company contribution rates. You may want to filter for the registers of the same rate first. Details: %s" | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Tỷ lệ Thay đổi Hành động Đóng góp từ lương | Chưa xác định [?] | Chưa xác định [?] |

Hệ thống cho phép thêm hoặc xóa dữ liệu dựa trên quy định hiện tại. Các quy định về việc thêm/xóa và trạng thái cho phép xóa chứng từ chưa được xác định [?].

Hệ thống hiển thị thông báo khi người dùng cố gắng chỉnh sửa các bản ghi có loại khác nhau hoặc có tỷ lệ đóng góp khác nhau:
- Không thể sửa đổi các bản ghi của các loại khác nhau (%s) cùng một lúc. Vui lòng lọc cho một loại trước.
- Các bản ghi đóng góp của `%s` bạn chọn có tỷ lệ đóng góp của nhân viên khác nhau. Vui lòng lọc cho các bản ghi có cùng tỷ lệ trước. Chi tiết: %s
- Các bản ghi đóng góp của `%s` bạn chọn có tỷ lệ đóng góp của công ty khác nhau. Vui lòng lọc cho các bản ghi có cùng tỷ lệ trước. Chi tiết: %s

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Không có phát sinh sang phân hệ khác trong dữ kiện.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Officer | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Nhân viên lương có quyền đọc, ghi, tạo và xóa trên các bản ghi liên quan đến thay đổi tỷ lệ lương.

Quyền truy cập được gộp từ các nhóm mà người dùng tham gia; người dùng chỉ cần thuộc một trong các nhóm kế thừa để có quyền truy cập. Quy tắc lọc bản ghi áp dụng đồng thời cho mọi người dùng. Hệ thống không có quy tắc lọc theo công ty vì mẫu dữ liệu không có trường công ty.

Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Một số chức năng được thực thi vượt phân quyền để đảm bảo vận hành hệ thống.

Vai trò Nhân viên lương có quyền thực hiện các thao tác trên bản ghi [?].
Vai trò Trưởng nhóm lương có quyền thực hiện các thao tác trên bản ghi [?].
Vai trò Quản lý hợp đồng nhân viên có quyền thực hiện các thao tác trên bản ghi [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/hr_payroll_contrib_action_change_rates.md](../../_tech/nhan_su_luong/hr_payroll_contrib_action_change_rates.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
