---
title: account_report.import.wizard
linh_vuc: Kế toán & Tài chính
loai: wizard
model: account_report.import.wizard
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# account_report.import.wizard

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ này không có trường trạng thái.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Người dùng chọn loại báo cáo và nhấn nút Import để bắt đầu quá trình nhập dữ liệu.
- [Trường và công thức chính](#công-thức-tính): không có công thức tính riêng.
- [Nút chính](#nút-bấm-và-chức-năng): Nút Import và nút Export Template.
- [Chặn chính](#quy-tắc-chặn): Hệ thống báo lỗi khi thiếu file, sai định dạng hoặc không tìm thấy hàm nhập liệu.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### account_report.import.wizard: Nhập báo cáo: Hệ thống báo lỗi "No file uploaded." khi nhấn nút Import là vì sao?
Cách hỏi khác: Lỗi không chọn tệp tin; Tại sao báo lỗi không có tệp?
Hệ thống báo lỗi này khi người dùng nhấn nút Import mà chưa chọn tệp tin. Xem mục Nút bấm và chức năng > Import.

#### account_report.import.wizard: Nhập báo cáo: Làm thế nào để hệ thống chấp nhận tệp tin nhập báo cáo?
Cách hỏi khác: Định dạng file nào được hỗ trợ?; File nào được chấp nhận?
Người dùng phải chọn tệp tin có định dạng .xlsx. Hệ thống sẽ báo lỗi nếu định dạng không đúng. Xem mục Nút bấm và chức năng > Import.

#### account_report.import.wizard: Nhập báo cáo: Tại sao hệ thống báo "Import function for template %s not found."?
Cách hỏi khác: Lỗi không tìm thấy hàm nhập liệu; Tại sao báo lỗi mẫu báo cáo không tìm thấy?
Hệ thống báo lỗi này khi không tìm thấy hàm nhập liệu tương ứng với tên mẫu trong file. Xem mục Nút bấm và chức năng > Import.

#### account_report.import.wizard: Nhập báo cáo: Nút Export Template có luôn hiển thị trên giao diện không?
Cách hỏi khác: Nút xuất mẫu báo cáo có hiện không?; Nút Export Template có luôn hiện?
Nút này luôn hiển thị trên giao diện. Xem mục Quy trình nhập dữ liệu báo cáo.

#### account_report.import.wizard: Nhập báo cáo: Làm thế nào để xuất mẫu báo cáo?
Cách hỏi khác: Cách xuất mẫu báo cáo; Làm sao để lấy mẫu báo cáo?
Người dùng nhấn nút Export Template. Hệ thống sẽ thực thi hành động báo cáo tương ứng với bản ghi. Xem mục Hướng dẫn thao tác > Xuất mẫu báo cáo.

#### account_report.import.wizard: Nhập báo cáo: Hệ thống báo "Could not find record(s)." khi nhấn nút Export Template là do đâu?
Cách hỏi khác: Tại sao không tìm thấy bản ghi khi xuất mẫu?; Lỗi không tìm thấy bản ghi?
Hệ thống báo lỗi này khi không tìm thấy dữ liệu hoặc trường Model trống. Xem mục Nút bấm và chức năng > Export Template.

#### account_report.import.wizard: Nhập dữ liệu báo cáo: Hệ thống kiểm tra gì khi nhấn nút Import?
Cách hỏi khác: Điều kiện để nhập dữ liệu báo cáo; Kiểm tra khi import
Hệ thống kiểm tra sự hiện diện của tệp tin và định dạng file. File phải được chọn và phải có định dạng .xlsx. Nếu không có tệp tin, hệ thống báo "No file uploaded.". Nếu sai định dạng, hệ thống báo "Unsupported file format. Only *.xlsx file format is supported.".
Xem mục Nút bấm và chức năng.

#### account_report.import.wizard: Nhập dữ liệu báo cáo: Làm thế nào để xuất mẫu báo cáo?
Cách hỏi khác: Cách xuất mẫu báo cáo; Xuất template báo cáo
Nhấn nút Export Template trên giao diện. Hệ thống sẽ xuất mẫu báo cáo cho người dùng.
Xem mục Xuất mẫu báo cáo.

#### account_report.import.wizard: Nhập dữ liệu báo cáo: Hệ thống xử lý như thế nào khi nhập dữ liệu từ file Excel?
Cách hỏi khác: Quy trình xử lý file Excel; Cách hệ thống đọc file báo cáo
Hệ thống kiểm tra định dạng file, đọc dữ liệu từ file Excel và xác định dòng bắt đầu dựa trên từ khóa 'start_lines'. Hệ thống tìm hàm nhập liệu tương ứng với tên mẫu trong file và thực thi hàm đó. Nếu không tìm thấy mẫu, hệ thống báo "Import function for template %s not found.".
Xem mục Nút bấm và chức năng.

#### account_report.import.wizard: Nhập dữ liệu báo cáo: Ai có quyền thực hiện các chức năng nhập và xuất báo cáo?
Cách hỏi khác: Phân quyền nhập báo cáo; Ai được làm báo cáo
Người dùng thuộc nhóm được cấp quyền Đọc, Ghi, Tạo, Xóa đối với mẫu dữ liệu Nhập báo cáo kế toán có thể thực hiện. Các chức năng Nhập xuất hóa đơn khách hàng, Nhập xuất bút toán, Nhập xuất hóa đơn nhà cung cấp và Nhập phiếu kế toán tổng hợp được thực thi vượt phân quyền.
Xem mục Phân quyền.

#### account_report.import.wizard: Nhập dữ liệu báo cáo: Các trường dữ liệu có tự động điền không?
Cách hỏi khác: Có trường nào tự động điền không?; Giá trị tự động điền
Không có giá trị tự động điền ngoài giá trị người dùng nhập.
Xem mục Giá trị tự động điền.

## Cấu hình trước khi dùng

Mức tin cậy: [?]

### Cấu hình trước khi dùng

Không có.

Không có.

Không có.

## Quy trình

Chứng từ này không có trường trạng thái.

### Quy trình nhập dữ liệu báo cáo

Các bước chính của chức năng:
1. Người dùng chọn loại báo cáo và nhấn nút Import để bắt đầu quá trình nhập dữ liệu.
2. Hệ thống kiểm tra sự hiện diện của tệp tin. Nút Import chỉ hiển thị khi chưa có tệp tin nào được chọn.
3. Sau khi hoàn tất nhập liệu, người dùng có thể nhấn nút Export Template để xuất mẫu báo cáo. Nút này luôn hiển thị trên giao diện.

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| - | - | - | - | - |

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Nhập dữ liệu báo cáo
1. Chọn nút Import.
2. Chọn tệp tin cần nhập.
3. Nhấn nút Import để hoàn tất.
Kết quả: Hệ thống thực hiện nhập dữ liệu báo cáo dựa trên tệp tin được chọn.

### Xuất mẫu báo cáo
1. Nhấn nút Export Template.
Kết quả: Hệ thống xuất mẫu báo cáo cho người dùng.

## Kịch bản minh họa

Kịch bản này mô tả quá trình nhập dữ liệu báo cáo từ tệp tin mẫu.

1. Người dùng chọn loại báo cáo và chọn tệp tin cần nhập.
2. Người dùng nhấn nút Import.
3. Hệ thống kiểm tra định dạng tệp tin. Nếu tệp không phải định dạng .xlsx, hệ thống báo lỗi "Unsupported file format. Only *.xlsx file format is supported."
4. Hệ thống kiểm tra tên mẫu trong tệp. Nếu không nằm trong danh sách hỗ trợ, hệ thống báo lỗi "Please use template file from report to import."
5. Hệ thống xác định dòng bắt đầu dữ liệu dựa trên từ khóa 'start_lines'.
6. Hệ thống tìm hàm nhập liệu tương ứng với tên mẫu trong tệp. Nếu không tìm thấy, hệ thống báo lỗi "Import function for template %s not found."
7. Hệ thống thực thi hàm nhập liệu tương ứng với mẫu đã chọn.
8. Hệ thống tạo chứng từ và ghi nhận bút toán Nợ/Có dựa trên các trường cấu hình.

Số liệu minh họa:
- Tệp tin mẫu chứa dữ liệu báo cáo cho một loại khoản vay cụ thể.
- Hệ thống ghi nhận bút toán Nợ/Có dựa trên các trường cấu hình tương ứng với loại báo cáo được chọn.

> **Lưu ý:** Hệ thống không cho phép hoàn tác sau khi quá trình nhập dữ liệu hoàn tất.

### Xuất mẫu báo cáo

Kịch bản này mô tả quá trình xuất dữ liệu báo cáo dựa trên các bản ghi đã chọn.

1. Người dùng chọn các bản ghi cần xuất báo cáo.
2. Người dùng nhấn nút Export Template.
3. Hệ thống kiểm tra trường Model để xác định loại bản ghi.
4. Nếu hệ thống không tìm thấy dữ liệu hoặc trường Model trống, hệ thống báo lỗi "Could not find record(s)."
5. Hệ thống lấy danh sách bản ghi dựa trên các ID được chọn.
6. Hệ thống thực thi hành động báo cáo tương ứng với bản ghi.

Số liệu minh họa:
- Người dùng chọn các bản ghi báo cáo cần xuất.
- Hệ thống thực thi hành động báo cáo cho các bản ghi đã chọn.

> **Lưu ý:** Hệ thống không cho phép hoàn tác sau khi quá trình xuất mẫu báo cáo hoàn tất.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (5 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| File | File | Tải lên tệp tin. | Tùy chỉnh Xboss |
| File Name | File Name | Tên của tệp tin. | Tùy chỉnh Xboss |
| Model | Model | - | Tùy chỉnh Xboss |
| Record IDs | Record IDs | - | Tùy chỉnh Xboss |
| Report | Report | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| File | Người dùng nhập | - | - | Luôn sửa được |
| File Name | Người dùng nhập | - | - | Luôn sửa được |
| Model | Hệ thống điền | - | Luôn bắt buộc | Không sửa tay |
| Record IDs | Hệ thống điền | - | Luôn bắt buộc | Không sửa tay |
| Report | Người dùng nhập | - | - | Luôn sửa được |



## Giá trị tự động điền

Không có giá trị tự động điền ngoài giá trị người dùng nhập. [Code+View]

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Export Template | luôn hiện | - | Tùy chỉnh Xboss | có |
| Import | ẩn khi không File | - | Tùy chỉnh Xboss | có |

#### Import
- Kích hoạt: nút Import trên cửa sổ Import
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: File phải được chọn. Thiếu thì hệ thống báo "No file uploaded."
- Các bước xử lý:
  1. Hệ thống kiểm tra định dạng file. Nếu không phải .xlsx, hệ thống báo "Unsupported file format. Only *.xlsx file format is supported."
  2. Hệ thống đọc dữ liệu từ file Excel. Nếu tên mẫu không nằm trong danh sách hỗ trợ, hệ thống báo "Please use template file from report to import."
  3. Hệ thống xác định dòng bắt đầu dữ liệu dựa trên từ khóa 'start_lines'.
  4. Hệ thống tìm hàm nhập liệu tương ứng với tên mẫu trong file. Nếu không tìm thấy, hệ thống báo "Import function for template %s not found."
  5. Hệ thống thực thi hàm nhập liệu tương ứng với mẫu đã chọn.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]; chưa xác định [?]; bút toán Nợ/Có theo ghi theo trường cấu hình, không tự điền số tài khoản
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Export Template
- Kích hoạt: nút Export Template trên Import Wizard
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống kiểm tra trường Model để xác định loại bản ghi.
  2. Nếu không tìm thấy dữ liệu hoặc trường Model trống, hệ thống báo "Could not find record(s)."
  3. Hệ thống lấy danh sách bản ghi dựa trên các ID được chọn.
  4. Hệ thống thực thi hành động báo cáo tương ứng với bản ghi.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

Không có công thức tính riêng.

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Model | "Model %s not supported." | [?] |
| Bấm nút Import | "No file uploaded." | [?] |
| Bấm nút Import | "Unsupported file format. Only *.xlsx file format is supported." | [?] |
| Bấm nút Import | "Error importing file: %s" | [?] |
| Bấm nút Import | "Import function for template %s not found." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Model | Không sửa tay | Không |
| Record IDs | Không sửa tay | Không |

Chi tiết điều kiện:
- Không có dữ kiện về việc thêm hoặc xóa chứng từ khi ở các trạng thái cụ thể [?].
- Không có dữ kiện về việc xóa chứng từ ở trạng thái nào [?].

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
| Show Full Accounting Features | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ có quyền truy cập khi thỏa mãn đồng thời các quy tắc toàn cục và ít nhất một quy tắc nhóm.

Đối với dữ liệu đa công ty, hệ thống không có trường công ty trên mẫu dữ liệu và không có quy tắc lọc theo công ty [?]. Các quyền truy cập được gộp qua nhóm người dùng, trong đó nhóm Người dùng kế toán kế thừa quyền từ nhóm Người dùng hóa đơn và Người dùng chỉ đọc.

Nhóm người dùng được cấp quyền Đọc, Ghi, Tạo, Xóa đối với mẫu dữ liệu Nhập báo cáo kế toán. Các chức năng Nhập xuất hóa đơn khách hàng, Nhập xuất bút toán, Nhập xuất hóa đơn nhà cung cấp và Nhập phiếu kế toán tổng hợp được thực thi vượt phân quyền.

Các trường, nút và menu không được hiển thị hoặc ẩn dựa trên nhóm người dùng [?]. Vai trò cụ thể của từng người dùng phụ thuộc vào nhóm được gán [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-139 | Hệ thống sử dụng quyền hệ thống để lấy cấu hình kế toán từ các tham số cấu hình của hệ thống. Việc sử dụng quyền này là cần thiết để truy cập dữ liệu cấu hình chung của công ty. | Việc sử dụng quyền hệ thống không gây ảnh hưởng đến tính toàn vẹn của dữ liệu kế toán. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_report_import_wizard.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi chuẩn của Odoo khi truy cập tham số cấu hình. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/account_report_import_wizard.md](../../_tech/ke_toan_tai_chinh/account_report_import_wizard.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
