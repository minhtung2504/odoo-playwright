---
title: Chiều phân tích
linh_vuc: Kế toán & Tài chính
loai: chung_tu
model: account.analytic.plan
do_tin_cay: Code+View
cap_nhat: 2026-11-25
---
# Chiều phân tích

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-25 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Kế hoạch phân tích
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Người dùng xem kế hoạch con và tài khoản phân tích liên quan đến chiều phân tích
- [Trường và công thức chính](#công-thức-tính): Số kế hoạch con là số lượng tài khoản con của kế hoạch
- [Nút chính](#nút-bấm-và-chức-năng): Nút Xem kế hoạch con mở cửa sổ danh sách và biểu mẫu của các kế hoạch phân tích có cha là kế hoạch hiện tại
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Chiều phân tích: Bấm nút Xem tài khoản phân tích thì hệ thống làm gì?
Cách hỏi khác: Nút Xem tài khoản phân tích có tác dụng gì?; Xem tài khoản phân tích làm gì?
Hệ thống mở cửa sổ hiển thị danh sách và biểu mẫu của các tài khoản phân tích thuộc kế hoạch hiện tại. Xem mục Nút bấm và chức năng.

#### Chiều phân tích: Hệ thống tự động điền những thông tin nào khi tạo mới?
Cách hỏi khác: Khi tạo mới hệ thống điền gì?; Các trường tự động điền khi tạo mới là gì?
Hệ thống tự điền Màu sắc với giá trị mặc định là [?], Trình tự mặc định là 10 và Khả năng áp dụng mặc định là Tuỳ chọn. Xem mục Giá trị tự động điền.

#### Chiều phân tích: Cách tính Số tất cả tài khoản phân tích là gì?
Cách hỏi khác: Công thức tính Số tất cả tài khoản phân tích?; Tính Số tất cả tài khoản phân tích như thế nào?
Số tất cả tài khoản phân tích bằng Tổng số lượng tài khoản thuộc các kế hoạch con của kế hoạch hiện tại. Ví dụ: Kế hoạch A có 2 kế hoạch con là B và C. Kế hoạch B có 2 tài khoản, kế hoạch C có 3 tài khoản. Số tất cả tài khoản phân tích của kế hoạch A là 5 (số liệu minh họa). Xem mục Công thức tính.

#### Chiều phân tích: Cách tính Tên đầy đủ của kế hoạch là gì?
Cách hỏi khác: Công thức tính Tên đầy đủ?; Tên đầy đủ được tính như thế nào?
Nếu có kế hoạch cha, Tên đầy đủ bằng Tên đầy đủ của kế hoạch cha / Tên của kế hoạch hiện tại. Nếu không có kế hoạch cha, Tên đầy đủ bằng Tên của kế hoạch hiện tại. Ví dụ: Kế hoạch hiện tại tên là "Chi phí Marketing", kế hoạch cha tên là "Chi phí Bán hàng". Tên đầy đủ là "Chi phí Bán hàng / Chi phí Marketing" (số liệu minh họa). Xem mục Công thức tính.

#### Chiều phân tích: Làm thế nào để xem các kế hoạch con liên quan đến chiều phân tích?
Cách hỏi khác: Xem kế hoạch con ở đâu?; Cách xem kế hoạch con?
Người dùng nhấn nút Xem kế hoạch con trên chứng từ để xem các kế hoạch con liên quan. Xem mục Hướng dẫn thao tác.

#### Chiều phân tích: Tên đầy đủ của kế hoạch được xác định như thế nào?
Cách hỏi khác: Tên đầy đủ hiển thị thế nào?
Nếu có kế hoạch cha, Tên đầy đủ bằng Tên đầy đủ của kế hoạch cha / Tên của kế hoạch hiện tại. Nếu không có kế hoạch cha, Tên đầy đủ bằng Tên của kế hoạch hiện tại. Ví dụ: Kế hoạch hiện tại tên là "Chi phí Marketing", kế hoạch cha tên là "Chi phí Bán hàng". Tên đầy đủ là "Chi phí Bán hàng / Chi phí Marketing" (số liệu minh họa).
Xem mục Công thức tính.

#### Chiều phân tích: Các trường nào được tự động điền khi tạo mới?
Cách hỏi khác: Khi tạo mới hệ thống tự điền những gì?
Màu sắc mặc định là Màu sắc mặc định. Trình tự mặc định là 10. Khả năng áp dụng mặc định mặc định là Tuỳ chọn.
Xem mục Giá trị tự động điền.

#### Chiều phân tích: Số kế hoạch con được tính như thế nào?
Cách hỏi khác: Cách tính số lượng kế hoạch con?
Số kế hoạch con bằng Số lượng các tài khoản con của kế hoạch. Ví dụ: Một kế hoạch có 3 tài khoản con trực thuộc, Số kế hoạch con là 3 (số liệu minh họa).
Xem mục Công thức tính.

#### Chiều phân tích: Số tài khoản phân tích được tính như thế nào?
Cách hỏi khác: Cách tính số tài khoản phân tích?
Số tài khoản phân tích bằng Số lượng tài khoản thuộc kế hoạch. Ví dụ: Một kế hoạch có 5 tài khoản thuộc về nó, Số tài khoản phân tích là 5 (số liệu minh họa).
Xem mục Công thức tính.

#### Chiều phân tích: Hệ thống có đồng bộ hóa dữ liệu gì với các phân hệ khác không?
Cách hỏi khác: Có đồng bộ dữ liệu gì không?
Hệ thống thực hiện đồng bộ hóa cột kế hoạch và đồng bộ hóa cột kế hoạch bắt buộc khi có hành động tạo hoặc ghi dữ liệu trên trường dữ liệu.
Xem mục Liên kết phân hệ khác.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập vào menu Analytic Plans để thực hiện thiết lập.

Các danh mục cần khai báo trước:
- Cha

Các trường bắt buộc nhập:
- Tên
- Khả năng áp dụng mặc định

Không có tham số cần bật.
Không có quy định về cách cấp số chứng từ.

## Quy trình

Chứng từ không có trường trạng thái.

### Các bước chính của chức năng
1. Xem kế hoạch con: Người dùng có thể xem các kế hoạch con liên quan đến chiều phân tích.
2. Xem tài khoản phân tích: Người dùng có thể xem các tài khoản phân tích liên quan đến chiều phân tích.

## Hướng dẫn thao tác

1. Truy cập menu Analytic Plans.
2. Nhấn nút Xem kế hoạch con để xem các kế hoạch con liên quan.
3. Nhấn nút Xem tài khoản phân tích để xem các tài khoản phân tích liên quan.

## Kịch bản minh họa

Mức tin cậy: [UI]

### Xem kế hoạch con của kế hoạch hiện tại

Người dùng thực hiện xem danh sách các kế hoạch con liên quan đến chiều phân tích.

1. Người dùng nhấn nút Xem kế hoạch con trên chứng từ.
2. Hệ thống mở cửa sổ danh sách và biểu mẫu của các kế hoạch phân tích có cha là kế hoạch hiện tại.
3. Hệ thống tự lấy dữ liệu Kế hoạch cha từ kế hoạch hiện tại và Màu sắc từ kế hoạch hiện tại.

> **Lưu ý:** Hành động này không làm thay đổi giá trị trường, không sinh chứng từ mới và không tạo bút toán.

### Xem tài khoản phân tích của kế hoạch hiện tại

Người dùng thực hiện xem danh sách các tài khoản phân tích thuộc kế hoạch hiện tại.

1. Người dùng nhấn nút Xem tài khoản phân tích trên tài khoản phân tích.
2. Hệ thống mở cửa sổ hiển thị danh sách và biểu mẫu của các tài khoản phân tích thuộc kế hoạch hiện tại.
3. Dữ liệu tự lấy và kết quả xử lý chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (8 trường); 7 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tên | Name | Tên kế hoạch phân tích. | Chuẩn Odoo |
| Cha | Parent | Cha của kế hoạch phân tích. | Chuẩn Odoo |
| Số kế hoạch con | Children Plans Count | Số lượng kế hoạch con. | Chuẩn Odoo |
| Số tất cả tài khoản phân tích | All Analytic Accounts Count | Số lượng tài khoản phân tích. | Chuẩn Odoo |
| Màu sắc | Color | Màu sắc hiển thị. | Chuẩn Odoo |
| Trình tự | Sequence | Thứ tự hiển thị. | Chuẩn Odoo |
| Khả năng áp dụng mặc định | Default Applicability | Khả năng áp dụng mặc định. | Chuẩn Odoo |
| Khả năng áp dụng | Applicability | Danh sách các ứng dụng của kế hoạch phân tích. | Chuẩn Odoo |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tên | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Cha | Người dùng nhập | - | - | Luôn sửa được |
| Số kế hoạch con | Tự tính | tự tính từ Phụ | - | Luôn sửa được |
| Số tất cả tài khoản phân tích | Tự tính | tự tính từ Tài khoản, Phụ | - | Luôn sửa được |
| Màu sắc | Người dùng nhập | mặc định _default_color | - | Luôn sửa được |
| Trình tự | Người dùng nhập | mặc định 10 | - | Luôn sửa được |
| Khả năng áp dụng mặc định | Người dùng nhập | mặc định Tuỳ chọn | Luôn bắt buộc | Luôn sửa được |
| Khả năng áp dụng | Người dùng nhập | - | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Khả năng áp dụng mặc định:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Tuỳ chọn | Cho phép lựa chọn tùy ý |
| Bắt buộc | Yêu cầu bắt buộc |
| Không khả dụng | - |

## Giá trị tự động điền

Lúc tạo mới:
- Màu sắc: mặc định _default_color
- Trình tự: mặc định 10
- Khả năng áp dụng mặc định: mặc định Tuỳ chọn

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Tên đầy đủ

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| action_view_children_plans | luôn hiện | - | Chuẩn Odoo | có |
| action_view_analytical_accounts | luôn hiện | - | Chuẩn Odoo | có |

- Kích hoạt: nút Xem kế hoạch con trên chứng từ
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống mở cửa sổ danh sách và biểu mẫu của các kế hoạch phân tích có cha là kế hoạch hiện tại.
- Dữ liệu tự lấy: Kế hoạch cha lấy từ kế hoạch hiện tại; Màu sắc lấy từ kế hoạch hiện tại
- Kết quả: không có thay đổi giá trị trường; không sinh chứng từ mới; không có bút toán
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Xem tài khoản phân tích trên tài khoản phân tích
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống mở cửa sổ hiển thị danh sách và biểu mẫu của các tài khoản phân tích thuộc kế hoạch hiện tại
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

Mức tin cậy: [UI]

### Công thức tính

Số kế hoạch con
Công thức: Số kế hoạch con = Số lượng các tài khoản con của kế hoạch.
Làm tròn: Không có.
Ngày: Không có.
Tỷ giá: Không có.
Trường hợp biên: Không có.
Ví dụ: Một kế hoạch có 3 tài khoản con trực thuộc, Số kế hoạch con là 3 (số liệu minh họa).

Số tất cả tài khoản phân tích
Công thức: Số tất cả tài khoản phân tích = Tổng số lượng tài khoản thuộc các kế hoạch con của kế hoạch hiện tại.
Làm tròn: Không có.
Ngày: Không có.
Tỷ giá: Không có.
Trường hợp biên: Không có.
Ví dụ: Kế hoạch A có 2 kế hoạch con là B và C. Kế hoạch B có 2 tài khoản, kế hoạch C có 3 tài khoản. Số tất cả tài khoản phân tích của kế hoạch A là 5 (số liệu minh họa).

Số tài khoản phân tích
Công thức: Số tài khoản phân tích = Số lượng tài khoản thuộc kế hoạch.
Làm tròn: Không có.
Ngày: Không có.
Tỷ giá: Không có.
Trường hợp biên: Không có.
Ví dụ: Một kế hoạch có 5 tài khoản thuộc về nó, Số tài khoản phân tích là 5 (số liệu minh họa).

Tên đầy đủ
Công thức:
- Nếu có kế hoạch cha: Tên đầy đủ = Tên đầy đủ của kế hoạch cha / Tên của kế hoạch hiện tại.
- Nếu không có kế hoạch cha: Tên đầy đủ = Tên của kế hoạch hiện tại.
Làm tròn: Không có.
Ngày: Không có.
Tỷ giá: Không có.
Trường hợp biên: Không có.
Ví dụ: Kế hoạch hiện tại tên là "Chi phí Marketing", kế hoạch cha tên là "Chi phí Bán hàng". Tên đầy đủ là "Chi phí Bán hàng / Chi phí Marketing" (số liệu minh họa).

Gốc
Công thức: Không có.

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

Không có quy tắc chặn riêng được khai báo bằng ràng buộc hay thông báo lỗi trong code.

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Tất cả các trường | Chưa xác định [?] | Chưa xác định [?] |

| Hành động | Điều kiện |
| :--- | :--- |
| Thêm | Chưa xác định [?] |
| Xóa | Chưa xác định [?] |
| Xóa chứng từ | Chưa xác định [?] |

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Mức tin cậy: [?]

### Liên kết phân hệ khác

Hệ thống thực hiện đồng bộ hóa dữ liệu thông qua các hàm xử lý liên quan đến trường dữ liệu.

Đồng bộ hóa cột kế hoạch
Hệ thống thực hiện đồng bộ hóa cột kế hoạch khi có hành động tạo hoặc ghi dữ liệu trên trường dữ liệu.

Đồng bộ hóa cột kế hoạch bắt buộc
Hệ thống thực hiện đồng bộ hóa cột kế hoạch bắt buộc khi có hành động tạo hoặc ghi dữ liệu trên trường dữ liệu.

Lưu ý:
Các hành động tạo hoặc ghi dữ liệu trên trường dữ liệu thuộc loại chứng từ khác chưa được xác định [?].

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| analytic accounting | có | có | có | có |
| Show Full Accounting Features | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn vì mẫu dữ liệu có trường công ty và hệ thống áp dụng quy tắc lọc theo công ty. Quyền truy cập được gộp từ các nhóm người dùng; người dùng cần thỏa mãn đồng thời các quy tắc toàn cục nhưng chỉ cần thỏa mãn một trong các quy tắc nhóm. Các quyền truy cập mẫu dữ liệu hiện tại cho phép người dùng xem, tạo, sửa và xóa. Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Một số chức năng được thực thi vượt phân quyền để đảm bảo tính toàn vẹn của dữ liệu. Vai trò cụ thể của từng nhóm người dùng chưa xác định [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Phụ | Danh sách dòng con của chứng từ | Chiều phân tích |
| Tài khoản | Danh sách dòng con của chứng từ | Tài khoản phân tích |
| Khả năng áp dụng | Danh sách dòng con của chứng từ | Các ứng dụng của kế hoạch phân tích |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-045 | Hệ thống sử dụng quyền hệ thống để lấy thông tin cấu hình công ty từ tham số cấu hình. | Việc sử dụng quyền hệ thống ở đây là cần thiết để truy cập dữ liệu cấu hình chung. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_analytic_plan.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |
| HT-KT-046 | Hệ thống tự động tạo mới hoặc xóa bỏ các trường dữ liệu trên các mô hình liên quan khi thực hiện đồng bộ hóa tên cột cho kế hoạch phân tích. | Việc sử dụng quyền hệ thống đảm bảo các thay đổi cấu trúc dữ liệu được thực hiện chính xác trên các mô hình liên quan. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_analytic_plan.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi thay đổi cấu trúc dữ liệu bắt buộc. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/account_analytic_plan.md](../../_tech/ke_toan_tai_chinh/account_analytic_plan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
