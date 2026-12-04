---
title: Dòng kế hoạch sản lượng thanh toán
linh_vuc: Dự án & Thi công
loai: chung_tu
model: deliverable.payment.plan.line
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# Dòng kế hoạch sản lượng thanh toán

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Dòng kế hoạch sản lượng thanh toán
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Người dùng tạo mới dòng kế hoạch sản lượng thanh toán bằng cách nhập thông tin vào các trường bắt buộc và nhấn nút lưu.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Dòng kế hoạch sản lượng thanh toán: Hệ thống tự động điền những trường nào khi lưu?
Cách hỏi khác: Những trường nào được tự động tính toán khi lưu dòng kế hoạch?
Hệ thống tự động điền các trường: Tên, Giá trị Kế hoạch Chủ đầu tư luỹ kế, % Kế hoạch, % Kế hoạch lũy kế, Giá trị kế hoạch lũy kế, Giá trị nghiệm thu kế hoạch lũy kế, Giá trị thực tế, % Thực tế, Giá trị thực tế lũy kế, % Thực tế lũy kế, Giá trị nghiệm thu thực tế, Giá trị nghiệm thu thực tế lũy kế, Giá trị thanh toán thực tế, Giá trị thanh toán thực tế lũy kế, Lũy kế KH dòng tiền thu, Lũỳ kế KH dòng tiền chi, Lũy kế KH chi phí.
Xem mục Giá trị tự động điền.

#### Dòng kế hoạch sản lượng thanh toán: Tại sao không thể sửa thủ công trường Tiền tệ?
Cách hỏi khác: Có thể chỉnh sửa trường Tiền tệ không?
Người dùng không thể sửa tay trường Tiền tệ vì trường này tự tính hoặc tự lấy dữ liệu.
Xem mục Sửa và xóa theo trạng thái.

#### Dòng kế hoạch sản lượng thanh toán: Tại sao không thể sửa thủ công trường Giá trị Kế hoạch Chủ đầu tư luỹ kế?
Cách hỏi khác: Có thể chỉnh sửa Giá trị Kế hoạch Chủ đầu tư luỹ kế không?
Người dùng không thể sửa tay trường Giá trị Kế hoạch Chủ đầu tư luỹ kế vì trường này tự tính hoặc tự lấy dữ liệu.
Xem mục Sửa và xóa theo trạng thái.

#### Dòng kế hoạch sản lượng thanh toán: Ai có quyền thực hiện các thao tác trên dòng kế hoạch thanh toán sản phẩm?
Cách hỏi khác: Ai được phép tạo và sửa dòng kế hoạch thanh toán?
Người dùng thuộc nhóm Người dùng dự án có quyền Đọc, Ghi, Tạo và Xóa đối với các dòng kế hoạch thanh toán sản phẩm. Xem mục Phân quyền.

#### Dòng kế hoạch sản lượng thanh toán: Các trường nào được hệ thống tự động điền khi lưu?
Cách hỏi khác: Những trường nào tự động cập nhật khi lưu dòng kế hoạch?
Hệ thống tự động điền các trường: Tên, Giá trị Kế hoạch Chủ đầu tư luỹ kế, % Kế hoạch, % Kế hoạch lũy kế, Giá trị kế hoạch lũy kế, Giá trị nghiệm thu kế hoạch lũy kế, Giá trị thực tế, % Thực tế, Giá trị thực tế lũy kế, % Thực tế lũy kế, Giá trị nghiệm thu thực tế, Giá trị nghiệm thu thực tế lũy kế, Giá trị thanh toán thực tế, Giá trị thanh toán thực tế lũy kế, Lũy kế KH dòng tiền thu, Lũy kế KH dòng tiền chi, Lũy kế KH chi phí. Xem mục Giá trị tự động điền.

#### Dòng kế hoạch sản lượng thanh toán: Dữ liệu trên báo cáo được lấy từ đâu?
Cách hỏi khác: Nguồn dữ liệu của báo cáo là gì?
Dữ liệu được lấy từ Dòng kế hoạch sản lượng thanh toán. Xem mục Báo cáo liên quan.

## Cấu hình trước khi dùng

Mức tin cậy: [?]

Không có.

Không có.

Không có.

## Quy trình

Dòng kế hoạch sản lượng thanh toán không có trường trạng thái.

### Các bước chính của chức năng
1. Tạo dòng kế hoạch sản lượng thanh toán mới.
2. Nhập các thông tin cần thiết vào dòng kế hoạch.
3. Lưu dòng kế hoạch để hệ thống ghi nhận dữ liệu.

## Hướng dẫn thao tác

1. Chọn mục tạo mới trong hệ thống.
2. Nhập thông tin vào các trường bắt buộc:
   - Kế hoạch
   - Từ ngày
3. Nhấn nút lưu để tạo mới dòng kế hoạch sản lượng thanh toán.

Kết quả: Hệ thống tạo mới dòng kế hoạch sản lượng thanh toán với các thông tin đã nhập.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản tạo dòng kế hoạch sản lượng thanh toán mới
1. Người dùng tạo dòng kế hoạch sản lượng thanh toán mới.
2. Người dùng nhập các thông tin cần thiết vào dòng kế hoạch.
3. Người dùng lưu dòng kế hoạch để hệ thống ghi nhận dữ liệu.
4. Hệ thống ghi nhận dữ liệu cho dòng kế hoạch.
5. Các trường hệ thống tự điền chưa xác định [?].
6. Chứng từ được sinh chưa xác định [?].
7. Bút toán Nợ/Có chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (28 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tên | Name | Nhập tên của bản ghi. | Tùy chỉnh Xboss |
| Kế hoạch | Plan | Chọn kế hoạch sản lượng thanh toán. | Tùy chỉnh Xboss |
| Tiền tệ | Currency | Chọn loại tiền tệ. | Tùy chỉnh Xboss |
| Từ ngày | From Date | Chọn ngày bắt đầu. | Tùy chỉnh Xboss |
| Đến ngày | To Date | Chọn ngày kết thúc. | Tùy chỉnh Xboss |
| Kế hoạch Chủ đầu tư | Investor Plan Amount | Nhập giá trị kế hoạch của Chủ đầu tư. | Tùy chỉnh Xboss |
| Giá trị Kế hoạch Chủ đầu tư luỹ kế | Investor Plan Accumulated Amount | Lưu trữ giá trị kế hoạch Chủ đầu tư lũy kế. | Tùy chỉnh Xboss |
| % Kế hoạch | Plan % | Nhập tỷ lệ phần trăm kế hoạch. | Tùy chỉnh Xboss |
| Giá trị kế hoạch | Plan Amount | Nhập giá trị kế hoạch. | Tùy chỉnh Xboss |
| % Kế hoạch lũy kế | Plan % Accumulated | Lưu trữ tỷ lệ phần trăm kế hoạch lũy kế. | Tùy chỉnh Xboss |
| Giá trị kế hoạch lũy kế | Plan Accumulated Amount | Lưu trữ giá trị kế hoạch lũy kế. | Tùy chỉnh Xboss |
| Giá trị nghiệm thu kế hoạch | Plan IPC Amount | Nhập giá trị nghiệm thu kế hoạch. | Tùy chỉnh Xboss |
| Giá trị nghiệm thu kế hoạch lũy kế | Plan Accumulated IPC Amount | Lưu trữ giá trị nghiệm thu kế hoạch lũy kế. | Tùy chỉnh Xboss |
| Giá trị thực tế | Actual Amount | Nhập giá trị thực tế. | Tùy chỉnh Xboss |
| % Thực tế | Actual % | - | Tùy chỉnh Xboss |
| Giá trị thực tế lũy kế | Actual Accumulated Amount | Lưu trữ giá trị thực tế lũy kế. | Tùy chỉnh Xboss |
| % Thực tế lũy kế | Actual % Accumulated | Lưu trữ tỷ lệ phần trăm thực tế lũy kế. | Tùy chỉnh Xboss |
| Giá trị nghiệm thu thực tế | Actual IPC Amount | Nhập giá trị nghiệm thu thực tế. | Tùy chỉnh Xboss |
| Giá trị nghiệm thu thực tế lũy kế | Actual Accumulated IPC Amount | Lưu trữ giá trị nghiệm thu thực tế lũy kế. | Tùy chỉnh Xboss |
| Giá trị thanh toán thực tế | Actual Paid Amount | Nhập giá trị thanh toán thực tế. | Tùy chỉnh Xboss |
| Giá trị thanh toán thực tế lũy kế | Actual Accumulated Paid Amount | Lưu trữ giá trị thanh toán thực tế lũy kế. | Tùy chỉnh Xboss |
| KH dòng tiền thu | Plan Cash In Amount | Nhập kế hoạch dòng tiền thu. | Tùy chỉnh Xboss |
| KH dòng tiền chi | Plan Cash Out Amount | Nhập kế hoạch dòng tiền chi. | Tùy chỉnh Xboss |
| Lũy kế KH dòng tiền thu | Plan Accumulated Cash In Amount | Lưu trữ kế hoạch dòng tiền thu lũy kế. | Tùy chỉnh Xboss |
| Lũy kế KH dòng tiền chi | Plan Accumulated Cash Out Amount | Lưu trữ kế hoạch dòng tiền chi lũy kế. | Tùy chỉnh Xboss |
| Hệ số chuyển đổi chi phí | Cost Conversion Rate | Nhập hệ số chuyển đổi chi phí. | Tùy chỉnh Xboss |
| KH chi phí | Plan Cost | Nhập kế hoạch chi phí. | Tùy chỉnh Xboss |
| Lũy kế KH chi phí | Accumulated Cost | Planned cost of the earlier lines of the plan plus this line. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tên | Tự tính | tự tính từ Từ ngày (có lưu) | - | Luôn sửa được |
| Kế hoạch | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Tiền tệ | Tự lấy | lấy từ Kế hoạch | - | Không sửa tay (tự tính hoặc tự lấy) |
| Từ ngày | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Đến ngày | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Kế hoạch Chủ đầu tư | Người dùng nhập | - | - | Luôn sửa được |
| Giá trị Kế hoạch Chủ đầu tư luỹ kế | Tự tính | tự tính từ Kế hoạch Chủ đầu tư, Từ ngày (có lưu) | - | Không sửa tay (tự tính hoặc tự lấy) |
| % Kế hoạch | Tự tính | tự tính từ Giá trị kế hoạch (có lưu) | - | Luôn sửa được |
| Giá trị kế hoạch | Tự tính | - | - | Luôn sửa được |
| % Kế hoạch lũy kế | Tự tính | tự tính từ Giá trị kế hoạch, % Kế hoạch, Giá trị nghiệm thu kế hoạch, Từ ngày (có lưu) | - | Luôn sửa được |
| Giá trị kế hoạch lũy kế | Tự tính | tự tính từ Giá trị kế hoạch, % Kế hoạch, Giá trị nghiệm thu kế hoạch, Từ ngày (có lưu) | - | Luôn sửa được |
| Giá trị nghiệm thu kế hoạch | Người dùng nhập | - | - | Luôn sửa được |
| Giá trị nghiệm thu kế hoạch lũy kế | Tự tính | tự tính từ Giá trị kế hoạch, % Kế hoạch, Giá trị nghiệm thu kế hoạch, Từ ngày (có lưu) | - | Luôn sửa được |
| Giá trị thực tế | Tự tính | tự tính từ Từ ngày, Đến ngày (có lưu) | - | Luôn sửa được |
| % Thực tế | Tự tính | tự tính từ Từ ngày, Đến ngày (có lưu) | - | Luôn sửa được |
| Giá trị thực tế lũy kế | Tự tính | tự tính từ Từ ngày, Đến ngày (có lưu) | - | Luôn sửa được |
| % Thực tế lũy kế | Tự tính | tự tính từ Từ ngày, Đến ngày (có lưu) | - | Luôn sửa được |
| Giá trị nghiệm thu thực tế | Tự tính | tự tính từ Từ ngày, Đến ngày (có lưu) | - | Luôn sửa được |
| Giá trị nghiệm thu thực tế lũy kế | Tự tính | tự tính từ Kế hoạch (có lưu) | - | Luôn sửa được |
| Giá trị thanh toán thực tế | Tự tính | tự tính từ Từ ngày, Đến ngày (có lưu) | - | Luôn sửa được |
| Giá trị thanh toán thực tế lũy kế | Tự tính | tự tính từ Kế hoạch (có lưu) | - | Luôn sửa được |
| KH dòng tiền thu | Người dùng nhập | - | - | Luôn sửa được |
| KH dòng tiền chi | Người dùng nhập | - | - | Luôn sửa được |
| Lũy kế KH dòng tiền thu | Tự tính | tự tính từ KH dòng tiền thu, KH dòng tiền chi, Từ ngày (có lưu) | - | Luôn sửa được |
| Lũy kế KH dòng tiền chi | Tự tính | tự tính từ KH dòng tiền thu, KH dòng tiền chi, Từ ngày (có lưu) | - | Luôn sửa được |
| Hệ số chuyển đổi chi phí | Người dùng nhập | - | - | Luôn sửa được |
| KH chi phí | Người dùng nhập | - | - | Luôn sửa được |
| Lũy kế KH chi phí | Tự tính | tự tính từ KH chi phí, Từ ngày (có lưu) | - | Luôn sửa được |



## Giá trị tự động điền


Khi lưu (trường tính có lưu và giá trị gán thêm):
- Tên, Giá trị Kế hoạch Chủ đầu tư luỹ kế, % Kế hoạch, % Kế hoạch lũy kế, Giá trị kế hoạch lũy kế, Giá trị nghiệm thu kế hoạch lũy kế, Giá trị thực tế, % Thực tế, Giá trị thực tế lũy kế, % Thực tế lũy kế, Giá trị nghiệm thu thực tế, Giá trị nghiệm thu thực tế lũy kế, Giá trị thanh toán thực tế, Giá trị thanh toán thực tế lũy kế, Lũy kế KH dòng tiền thu, Lũy kế KH dòng tiền chi, Lũy kế KH chi phí

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|



## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

Không có quy tắc chặn riêng được khai báo bằng ràng buộc hay thông báo lỗi trong code.

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Tiền tệ | - | Không sửa tay (tự tính hoặc tự lấy) |
| Giá trị Kế hoạch Chủ đầu tư luỹ kế | - | Không sửa tay (tự tính hoặc tự lấy) |

Thêm và xóa chứng từ

*   Thêm: Chưa xác định [?]
*   Xóa: Chưa xác định [?]

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Không có phát sinh sang phân hệ khác trong dữ kiện.

## Báo cáo liên quan

* Vị trí mở: không có
* Người xem: không có
* Tham số lọc: không có
* Nguồn dữ liệu: Dữ liệu từ Dòng kế hoạch sản lượng thanh toán
* Điều kiện chọn dòng: không có
* Định dạng: Biểu đồ
* Khổ giấy: không có
* In nhiều bản ghi: không có
* Ngôn ngữ in: không có
* Lưu bản in thành tệp đính kèm: không có

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| User | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Người dùng dự án có quyền Đọc, Ghi, Tạo và Xóa đối với các dòng kế hoạch thanh toán sản phẩm.

Quy tắc lọc bản ghi hiện chưa có quy định cụ thể [?]. Hệ thống kiểm tra quyền truy cập dựa trên các nhóm người dùng và quy tắc toàn cục. Đối với dữ liệu đa công ty, mẫu dữ liệu này không có trường Công ty và không có quy tắc lọc theo công ty [?].

Các nút chức năng và menu không bị ẩn theo nhóm. Hệ thống không có chức năng chạy vượt phân quyền [?]. Vai trò của Người dùng dự án là có quyền thực hiện các thao tác trên dòng kế hoạch thanh toán sản phẩm [Code].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-DA-025 | Trường Tên không xuất hiện trên bất kỳ giao diện nào trong phạm vi quét. | Việc thiếu hiển thị trường này không ảnh hưởng đến tính toán và lưu trữ dữ liệu. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/deliverable_payment_plan_line.md#trường) | cần hỏi khách |
| HT-DA-026 | Trường To Date được định nghĩa trong mô hình nhưng không xuất hiện trên bất kỳ giao diện người dùng nào. | Người dùng không thể nhìn thấy hoặc tương tác với trường To Date trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/deliverable_payment_plan_line.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các logic xử lý nội bộ hoặc tính toán. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/du_an_thi_cong/deliverable_payment_plan_line.md](../../_tech/du_an_thi_cong/deliverable_payment_plan_line.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
