---
title: Dòng chi tiết lương bằng các khoản đóng góp
linh_vuc: Nhân sự & Lương
loai: wizard
model: payslip.lines.contribution.register
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Dòng chi tiết lương bằng các khoản đóng góp

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Dòng chi tiết lương bằng các khoản đóng góp không có trường trạng thái.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Người dùng tạo mới dòng chi tiết lương bằng các khoản đóng góp và nhấn nút Print để in thông tin.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Nút Print lấy danh sách bản ghi đang chọn để thực thi hành động báo cáo dựa trên cấu hình đăng ký đóng góp.
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Dòng chi tiết lương bằng các khoản đóng góp: Nút Print có tác dụng gì?
Cách hỏi khác: Nút Print dùng để làm gì?; Chức năng của nút Print là gì?
Nút Print dùng để in thông tin của dòng chi tiết lương bằng các khoản đóng góp. Hệ thống lấy danh sách các bản ghi đang được chọn, lấy dữ liệu hiển thị và thực thi hành động báo cáo dựa trên cấu hình đăng ký đóng góp. Xem mục Print.

#### Dòng chi tiết lương bằng các khoản đóng góp: Hệ thống tự động điền thông tin gì khi tạo mới?
Cách hỏi khác: Các trường nào được tự động điền?; Khi tạo mới hệ thống điền gì?
Hệ thống tự động điền trường Từ ngày và Đến ngày tại thời điểm tạo mới. Xem mục Giá trị tự động điền.

#### Dòng chi tiết lương bằng các khoản đóng góp: Ai có quyền thực hiện các thao tác trên bản ghi đóng góp lương?
Cách hỏi khác: Ai được phép xem, tạo, sửa và xóa đóng góp lương?; Quyền hạn của nhóm Nhân viên lương là gì?
Người dùng thuộc nhóm Nhân viên lương được quyền xem, tạo, sửa và xóa các bản ghi trong danh sách đóng góp lương. Quyền này được gộp từ các nhóm kế thừa bao gồm nhóm Quản lý nhóm lương, nhóm Người dùng nhân sự và nhóm Quản lý nhân viên hợp đồng.
Xem mục Phân quyền.

## Cấu hình trước khi dùng

Mức tin cậy: [?]

không có

## Quy trình

Dòng chi tiết lương bằng các khoản đóng góp không có trường trạng thái.

### Các bước chính của chức năng
1. Tạo dòng chi tiết lương bằng các khoản đóng góp.
2. Nhấn nút Print để in thông tin.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới dòng chi tiết lương bằng các khoản đóng góp

1. Chọn chức năng tạo mới dòng chi tiết lương bằng các khoản đóng góp.
2. Nhập thông tin vào các trường bắt buộc:
   - Từ ngày
   - Đến ngày
3. Nhấn nút Print để in chứng từ.

Kết quả: Hệ thống tạo mới dòng chi tiết lương bằng các khoản đóng góp với các thông tin đã nhập.

> **Lưu ý:** Các trường Từ ngày và Đến ngày là bắt buộc phải nhập.

## Kịch bản minh họa

Người dùng tạo một dòng chi tiết lương bằng các khoản đóng góp với các thông tin sau:
- Số tiền: 1.000.000 (số liệu minh họa)
- Khoản đóng góp: [Tên khoản đóng góp]

Hệ thống ghi nhận dữ liệu và không có trường trạng thái cho loại dòng này. Người dùng nhấn nút Print để thực hiện hành động báo cáo. Hệ thống lấy danh sách các bản ghi đang được chọn từ ngữ cảnh hiện tại, lấy dữ liệu hiển thị và thực thi hành động báo cáo dựa trên cấu hình đăng ký đóng góp. Hệ thống sinh báo cáo ở trạng thái chưa xác định [?].

Bút toán được ghi nhận dựa trên cấu hình:
- Nợ: Tài khoản lấy từ trường Tài khoản đóng góp
- Có: Tài khoản lấy từ trường Tài khoản đóng góp

### Kịch bản 2: In báo cáo đóng góp cho nhiều dòng chi tiết

Người dùng chọn nhiều dòng chi tiết lương bằng các khoản đóng góp cùng lúc. Người dùng nhấn nút Print. Hệ thống lấy danh sách các bản ghi đang được chọn từ ngữ cảnh hiện tại, lấy dữ liệu hiển thị của các bản ghi này và thực thi hành động báo cáo dựa trên cấu hình đăng ký đóng góp. Hệ thống sinh báo cáo ở trạng thái chưa xác định [?].

Bút toán được ghi nhận dựa trên cấu hình:
- Nợ: Tài khoản lấy từ trường Tài khoản đóng góp
- Có: Tài khoản lấy từ trường Tài khoản đóng góp

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (2 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Từ ngày | Date From | Chọn ngày bắt đầu. | Tùy chỉnh Xboss |
| Đến ngày | Date To | Chọn ngày kết thúc. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Từ ngày | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Luôn sửa được |
| Đến ngày | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Từ ngày: mặc định tính lúc tạo mới [Code]
- Đến ngày: mặc định tính lúc tạo mới [Code]

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Print | luôn hiện | - | Tùy chỉnh Xboss | có |

#### Print
- Kích hoạt: nút Print trên Dòng chi tiết lương bằng các khoản đóng góp
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống lấy danh sách các bản ghi đang được chọn từ ngữ cảnh hiện tại.
  2. Hệ thống lấy dữ liệu hiển thị của các bản ghi này.
  3. Hệ thống thực thi hành động báo cáo dựa trên cấu hình đăng ký đóng góp.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: sinh báo cáo ở trạng thái chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

Không có công thức tính riêng.

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

Không có quy tắc chặn riêng được khai báo bằng ràng buộc hay thông báo lỗi trong code.

## Sửa và xóa theo trạng thái

Mức tin cậy: [?]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| - | - | - |

| Hành động | Điều kiện |
| :--- | :--- |
| Thêm dòng chi tiết lương | Chưa xác định [?] |
| Xóa dòng chi tiết lương | Chưa xác định [?] |
| Xóa chứng từ | Chưa xác định [?] |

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

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Nhân viên lương được quyền xem, tạo, sửa và xóa các bản ghi trong danh sách đóng góp lương. Quyền này được gộp từ các nhóm kế thừa bao gồm nhóm Quản lý nhóm lương, nhóm Người dùng nhân sự và nhóm Quản lý nhân viên hợp đồng.

Quy tắc lọc bản ghi hiện chưa có quy định cụ thể [?]. Đối với dữ liệu đa công ty, hệ thống không có trường công ty và không có quy tắc lọc theo công ty cho mẫu dữ liệu này. Các trường, nút và menu không bị ẩn theo nhóm. Các chức năng chạy quyền hệ thống chưa được xác định [?].

Vai trò Nhân viên lương có quyền thực hiện các thao tác trên bản ghi đóng góp lương. Các quyền khác chưa được xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/payslip_lines_contribution_register.md](../../_tech/nhan_su_luong/payslip_lines_contribution_register.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
