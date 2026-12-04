---
title: Trình tạo báo cáo đánh giá nhân sự
linh_vuc: -
loai: wizard
model: hr.appraisal.report.wizard
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Trình tạo báo cáo đánh giá nhân sự

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Báo cáo đánh giá nhân sự là chức năng cho phép người dùng tạo và in báo cáo đánh giá nhân sự.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Người dùng tạo mới báo cáo đánh giá nhân sự và nhấn nút Print để in báo cáo.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Nút Print thực thi hành động in báo cáo dựa trên danh sách đánh giá nhân sự liên quan.
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Trình tạo báo cáo đánh giá nhân sự: Làm thế nào để tạo mới báo cáo đánh giá nhân sự?
Cách hỏi khác: Các bước tạo báo cáo mới?;Cách tạo báo cáo đánh giá nhân sự?
Người dùng truy cập menu PA Progress Report hoặc PA Result Summary, chọn chức năng tạo mới, nhập thông tin vào trường Báo cáo và lưu. Xem mục Tạo mới báo cáo đánh giá nhân sự.

#### Nút Print trên Trình tạo báo cáo đánh giá nhân sự làm gì?
Cách hỏi khác: Nút Print dùng để làm gì?;Chức năng của nút Print?
Hệ thống thực thi hành động in báo cáo dựa trên danh sách đánh giá nhân sự liên quan. Xem mục Nút bấm và chức năng.

#### Trình tạo báo cáo đánh giá nhân sự: Hệ thống tự động điền thông tin gì khi tạo mới báo cáo?
Cách hỏi khác: Các trường tự động điền khi tạo mới?;Thông tin mặc định khi tạo báo cáo?
Ngày bắt đầu và Ngày kết thúc mặc định tính lúc tạo mới, Sắp xếp theo mặc định là Phòng ban. Xem mục Giá trị tự động điền.

#### Trình tạo báo cáo đánh giá nhân sự: Tại sao không thể xóa hoặc sửa báo cáo đánh giá nhân sự?
Cách hỏi khác: Điều kiện xóa báo cáo?;Quy định sửa xóa báo cáo?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### Trình tạo báo cáo đánh giá nhân sự: Các trường nào tự động điền khi tạo mới báo cáo đánh giá nhân sự
Cách hỏi khác: Trường nào tự lấy giá trị khi tạo mới; Ngày bắt đầu và ngày kết thúc tự điền thế nào
Ngày bắt đầu và Ngày kết thúc mặc định tính lúc tạo mới. Trường Sắp xếp theo mặc định là Phòng ban. Trường Báo cáo mặc định theo màn hình hoặc nút mở chứng từ. Xem mục Giá trị tự động điền.

#### Trình tạo báo cáo đánh giá nhân sự: Ai có quyền quản lý báo cáo đánh giá nhân sự
Cách hỏi khác: Vai trò Quản lý đánh giá được làm gì; Quyền của Quản lý đánh giá
Vai trò Quản lý đánh giá có quyền xem, tạo và chỉnh sửa bản ghi của mẫu đánh giá. Các quyền khác cho vai trò này chưa xác định [?]. Xem mục Phân quyền.

#### Trình tạo báo cáo đánh giá nhân sự: Nút Print trên báo cáo đánh giá nhân sự dùng để làm gì
Cách hỏi khác: Nút Print có tác dụng gì; Chức năng của nút Print
Nút Print thực thi hành động in báo cáo dựa trên danh sách đánh giá nhân sự liên quan. Hệ thống thực hiện lệnh in báo cáo khi người dùng nhấn nút. Xem mục Nút bấm và chức năng.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

Truy cập vào menu Appraisals ‣ Reporting để xem các báo cáo đánh giá nhân sự.

Danh mục cần khai báo trước:
- Báo cáo

Cách cấp số chứng từ: không có.

## Quy trình

Trình tạo báo cáo đánh giá nhân sự không có trường trạng thái.

### Các bước chính của chức năng
1. Tạo mới trình tạo báo cáo đánh giá nhân sự.
2. Nhấn nút Print để thực hiện chức năng.

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới báo cáo đánh giá nhân sự
1. Truy cập menu PA Progress Report hoặc PA Result Summary.
2. Chọn chức năng tạo mới báo cáo đánh giá nhân sự.
3. Nhập thông tin vào trường Báo cáo.
4. Lưu báo cáo.
Kết quả: Hệ thống tạo mới bản ghi báo cáo đánh giá nhân sự.

### In báo cáo đánh giá nhân sự
1. Mở báo cáo đánh giá nhân sự cần in.
2. Nhấn nút Print.
Kết quả: Hệ thống thực hiện lệnh in báo cáo.

## Kịch bản minh họa

Người dùng tạo mới Trình tạo báo cáo đánh giá nhân sự và nhấn nút Print để hệ thống thực thi hành động in báo cáo dựa trên danh sách đánh giá nhân sự liên quan.

Hệ thống sinh báo cáo ở trạng thái chưa xác định [?].

Các thông tin về ai được chạy, điều kiện trước, dữ liệu tự lấy và trạng thái báo cáo sau khi sinh chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (5 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Báo cáo | Report | Chọn báo cáo cần trích xuất. | Tùy chỉnh Xboss |
| Các đánh giá | Appraisals | Chọn các đánh giá cần trích xuất. | Tùy chỉnh Xboss |
| Ngày bắt đầu | Date Start | Chọn ngày bắt bày đầu. | Tùy chỉnh Xboss |
| Ngày kết thúc | Date End | Chọn ngày kết thúc. | Tùy chỉnh Xboss |
| Sắp xếp theo | Sort By | Chọn tiêu chí sắp xếp dữ liệu. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Báo cáo | Người dùng nhập | mặc định theo màn hình hoặc nút mở chứng từ | Luôn bắt buộc | Luôn sửa được |
| Các đánh giá | Tự tính | tự tính | - | Luôn sửa được |
| Ngày bắt đầu | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Ngày kết thúc | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Sắp xếp theo | Người dùng nhập | mặc định Phòng ban | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Sắp xếp theo:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Phòng ban | - |
| Trạng thái | - |

## Giá trị tự động điền

Lúc tạo mới:
- Ngày bắt đầu: mặc định tính lúc tạo mới [Code]
- Ngày kết thúc: mặc định tính lúc tạo mới [Code]
- Sắp xếp theo: mặc định Phòng ban
- Báo cáo: mặc định theo màn hình hoặc nút mở chứng từ

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Print | luôn hiện | - | Tùy chỉnh Xboss | có |

#### Print
- Kích hoạt: nút Print trên Trình tạo báo cáo đánh giá nhân sự
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống thực thi hành động in báo cáo dựa trên danh sách đánh giá nhân sự liên quan
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: sinh báo cáo ở trạng thái chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

Không có quy tắc chặn riêng được khai báo bằng ràng buộc hay thông báo lỗi trong code.

## Sửa và xóa theo trạng thái

Mức tin cậy: [?]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Cho phép sửa | Cho phép xóa |
| :--- | :--- | :--- | :--- |
| - | - | - | - |

Chi tiết điều kiện

*   Thêm mới: Chưa xác định [?].
*   Xóa chứng từ: Chưa xác định [?].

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
| hr appraisal manager | có | có | có | - |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn nếu mẫu dữ liệu có trường công ty và có quy tắc lọc công ty [?]. Quyền truy cập được gộp từ quyền mẫu dữ liệu và quyền nhóm; các quy tắc toàn cục phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện. Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Hệ thống có chức năng chạy vượt phân quyền cho các tác vụ quản trị. Vai trò Quản lý đánh giá có quyền xem, tạo và chỉnh sửa bản ghi của mẫu đánh giá [Code]. Các quyền khác cho vai trò này chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-095 | Trường Đánh giá không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_appraisal_report_wizard.md#trường) | Giữ nguyên vì trường này được tính toán tự động và chỉ dùng để phục vụ hành động in báo cáo. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/hr_appraisal_report_wizard.md](../../_tech/nhan_su_luong/hr_appraisal_report_wizard.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
