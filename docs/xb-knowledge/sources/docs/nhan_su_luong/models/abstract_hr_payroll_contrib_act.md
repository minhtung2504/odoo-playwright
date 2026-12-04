---
title: Chỉa sẻ logics nghiệp vụ giữa các model hr.payroll.contrib.action
linh_vuc: Nhân sự & Lương
loai: chung_tu
model: abstract.hr.payroll.contrib.act
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Chỉa sẻ logics nghiệp vụ giữa các model hr.payroll.contrib.action

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): không có
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Người dùng thực hiện thao tác nghiệp vụ trên chứng từ và nhấn nút Process để xử lý.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Nút Process hiển thị form nhập thông tin thay đổi tỷ lệ đóng góp và xác nhận thay đổi.
- [Chặn chính](#quy-tắc-chặn): Hệ thống báo lỗi khi bấm nút Process vì phương thức chưa được cài đặt.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Chỉa sẻ logics nghiệp vụ giữa các model hr.payroll.contrib.action: Chia sẻ logics nghiệp vụ giữa các model hr.payroll.contrib.action: Hệ thống xử lý như thế nào khi cập nhật lịch sử đóng góp?
Cách hỏi khác: Cách cập nhật lịch sử đóng góp; Quy trình thay đổi lịch sử
Hệ thống cập nhật trường Ngày kết thúc của dòng lịch sử hiện tại thành trước 1 ngày so với ngày vừa nhập. Hệ thống tạo dòng lịch sử mới với ngày bắt đầu là ngày vừa chọn. Dòng lịch sử hiện tại được thay thế bằng dòng mới. Xem mục Nút bấm và chức năng.

#### Chỉa sẻ logics nghiệp vụ giữa các model hr.payroll.contrib.action: Chia sẻ logics nghiệp vụ giữa các model hr.payroll.contrib.action: Tại sao không thể thực hiện xử lý khi bấm nút Process?
Cách hỏi khác: Lỗi khi bấm nút Process; Tại sao báo lỗi process
Hệ thống báo lỗi "The method `process` has not been implemented for the model %s". Cách xử lý chưa xác định [?]. Xem mục Quy tắc chặn.

#### Chỉa sẻ logics nghiệp vụ giữa các model hr.payroll.contrib.action: Chia sẻ logics nghiệp vụ giữa các model hr.payroll.contrib.action: Hệ thống yêu cầu gì khi thực hiện tạo mới?
Cách hỏi khác: Cần nhập gì khi tạo mới; Yêu cầu khi tạo mới
Hệ thống yêu cầu nhập trường Ngày trước khi thực hiện. Xem mục Hướng dẫn thao tác.

#### Chỉa sẻ logics nghiệp vụ giữa các model hr.payroll.contrib.action: Chia sẻ logics nghiệp vụ giữa các model hr.payroll.contrib.action: Các đăng ký đóng góp từ lương nào sẽ được thay đổi tỷ lệ?
Cách hỏi khác: Những loại nào được thay đổi; Điều kiện thay đổi tỷ lệ
Các đăng ký đóng góp từ lương liên quan đến loại này ở trạng thái Đã xác nhận hoặc Tái tham gia sẽ được thay đổi tỷ lệ đóng góp của nhân viên và công ty. Xem mục Nút bấm và chức năng.

#### Chỉa sẻ logics nghiệp vụ giữa các model hr.payroll.contrib.action: Chia sẻ logics nghiệp vụ giữa các model hr.payroll.contrib.action: trường Ngày được tự động điền như thế nào
Cách hỏi khác: Ngày tự điền không; Ngày mặc định
Trường Ngày mặc định tính lúc tạo mới.
Xem mục Giá trị tự động điền.

#### Chỉa sẻ logics nghiệp vụ giữa các model hr.payroll.contrib.action: Chia sẻ logics nghiệp vụ giữa các model hr.payroll.contrib.action: ai có quyền bấm nút Process
Cách hỏi khác: Ai được bấm nút Process; Phân quyền nút Process
Chưa đủ dữ liệu trong tài liệu.
Xem mục Nút bấm và chức năng.

#### Chỉa sẻ logics nghiệp vụ giữa các model hr.payroll.contrib.action: Chia sẻ logics nghiệp vụ giữa các model hr.payroll.contrib.action: hệ thống có báo lỗi gì khi bấm nút Process không
Cách hỏi khác: Lỗi khi bấm Process; Báo lỗi Process
Hệ thống báo "The method `process` has not been implemented for the model `%s`". Cách xử lý chưa xác định [?].
Xem mục Quy tắc chặn.

## Cấu hình trước khi dùng

Mở chứng từ tại Kế toán ‣ Cấu hình ‣ Thiết lập.
Không có danh mục cần khai báo trước.
Không có tham số cần bật.
Không có cách cấp số chứng từ.

## Quy trình

Chứng từ không có trường trạng thái.

Các bước chính của chức năng:
1. Người dùng thực hiện các thao tác nghiệp vụ trên chứng từ.
2. Người dùng nhấn nút Process để thực hiện xử lý.
3. Hệ thống thực hiện xử lý dựa trên logic của nút Process.
4. Kết quả xử lý của nút Process chưa xác định [?].

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
1. Chọn nút Process.
2. Nhập thông tin vào trường Ngày.
3. Hệ thống yêu cầu nhập trường Ngày trước khi thực hiện.

Kết quả: Hệ thống ghi nhận dữ liệu mới.

## Kịch bản minh họa

Người dùng thực hiện thay đổi tỷ lệ đóng góp cho các đăng ký đóng góp từ lương đang ở trạng thái Đã xác nhận hoặc Tái tham gia.

1. Người dùng nhấn nút Process trên Kiểu đăng ký đóng góp từ lương.
2. Hệ thống hiển thị form nhập thông tin thay đổi gồm Ngày, Tỷ lệ đóng góp của nhân viên và Tỷ lệ đóng góp của công ty.
3. Người dùng nhập thông tin và nhấn Xác nhận thay đổi.
4. Hệ thống thực hiện các bước sau:
   - Cập nhật tỷ lệ đóng góp của nhân viên và công ty cho các đăng ký đóng góp từ lương liên quan đến loại này.
   - Cập nhật trường Ngày kết thúc của dòng lịch sử hiện tại thành ngày trước ngày vừa nhập trên form.
   - Tạo dòng lịch sử tình trạng đóng góp mới với ngày bắt đầu là ngày vừa chọn và không có ngày kết thúc.
   - Thay thế dòng lịch sử đóng góp hiện tại bằng dòng lịch sử đóng góp vừa tạo.
   - Tạo các bản ghi lịch sử thay đổi đóng góp từ lương.
   - Ghi nhận bút toán Nợ/Có theo trường cấu hình.

Số liệu minh họa:
- Ngày thay đổi: 15/05/2024
- Tỷ lệ đóng góp của nhân viên cũ: 5%
- Tỷ lệ đóng góp của nhân viên mới: 8%
- Tỷ lệ đóng góp của công ty cũ: 2%
- Tỷ lệ đóng góp của công ty mới: 3%
- Hệ thống cập nhật Ngày kết thúc của dòng lịch sử cũ là 14/05/2024.

> **Lưu ý:** Các kiểu đăng ký đóng góp không thay đổi tỷ lệ đóng góp sẽ không bị ảnh hưởng bởi thao tác này.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (1 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Ngày | Date | Ngày thực hiện giao dịch. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Ngày | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Ngày: mặc định tính lúc tạo mới [Code]

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Process | luôn hiện | - | Tùy chỉnh Xboss | có |

#### Process
- Kích hoạt: nút Process trên Kiểu đăng ký đóng góp từ lương
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hiển thị form nhập thông tin thay đổi gồm ngày, tỷ lệ đóng góp của nhân viên và tỷ lệ đóng góp của công ty
  2. Xác nhận thay đổi
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: 
  - Tất cả các đăng ký đóng góp từ lương liên quan đến loại này ở trạng thái Đã xác nhận hoặc Tái tham gia sẽ thay đổi tỷ lệ đóng góp của nhân viên và công ty
  - Hệ thống tạo ra các bản ghi lịch sử thay đổi đóng góp từ lương khi các đăng ký đóng góp từ lương này được thay đổi
  - Kiểu đăng ký đóng góp không thay đổi tỷ lệ đóng góp
  - Dòng lịch sử hiện tại trước khi được thay đổi sẽ cập nhật trường Ngày kết thúc có giá trị là trước 1 ngày với ngày vừa nhập trên form
  - Tạo thêm dòng lịch sử tình trạng đóng góp mới, ngày bắt đầu là ngày vừa chọn, không có ngày kết thúc
  - Dòng lịch sử đóng góp hiện tại sẽ được thay thế thành dòng lịch sử đóng góp vừa tạo
  - Các thông tin cơ sở tính toán, tỷ lệ đóng góp, trạng thái được thấy theo đăng ký đóng góp từ lương
  - Bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

Không có công thức tính riêng.

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Bấm nút Process | "The method `process` has not been implemented for the model `%s`" | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [?]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| - | - | - |

| Nhóm trường | Khả năng thêm/xóa |
| :--- | :--- |
| - | - |

| Nhóm trường | Khả năng xóa chứng từ |
| :--- | :--- |
| - | - |

Chưa xác định [?]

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
| (không có dòng quyền riêng cho model này) | - | - | - | - |

Mức tin cậy: [?]

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn vì hệ thống không có trường công ty và không có quy tắc lọc theo công ty [?]. Quyền truy cập được gộp từ quyền mẫu dữ liệu và quyền của nhóm. Quy tắc toàn cục yêu cầu thỏa mãn đồng thời tất cả điều kiện, trong khi quy tắc nhóm chỉ cần thỏa mãn một điều kiện. Các trường, nút và menu được ẩn hoặc hiển thị dựa trên nhóm người dùng. Hệ thống có chức năng chạy vượt phân quyền cho các tác vụ hệ thống. Vai trò cụ thể của người dùng chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/abstract_hr_payroll_contrib_act.md](../../_tech/nhan_su_luong/abstract_hr_payroll_contrib_act.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
