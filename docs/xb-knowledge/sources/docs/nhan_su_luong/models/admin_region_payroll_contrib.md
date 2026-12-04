---
title: Đóng góp lương theo vùng hành chính
linh_vuc: Nhân sự & Lương
loai: chung_tu
model: admin.region.payroll.contrib
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Đóng góp lương theo vùng hành chính

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Đóng góp lương theo vùng hành chính
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Tạo mới đóng góp lương theo vùng hành chính và xác nhận thông tin
- [Trường và công thức chính](#công-thức-tính): Cơ sở đóng góp tối thiểu bằng Mức lương tối thiểu của Vùng hành chính
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): Lưu chứng từ khi vi phạm các ràng buộc cơ sở dữ liệu
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Đóng góp lương theo vùng hành chính: Tại sao không lưu được chứng từ khi Cơ sở đóng góp tối thiểu nhỏ hơn 0?
Cách hỏi khác: Lỗi báo Cơ sở đóng góp tối thiểu phải lớn hơn hoặc bằng 0; Tại sao không lưu được khi giá trị âm?
Hệ thống báo lỗi "Min. Contribution Base must be greater than or equal 0!". Bạn cần nhập giá trị Cơ sở đóng góp tối thiểu từ 0 trở lên.
Xem mục Quy tắc chặn.

#### Đóng góp lương theo vùng hành chính: Hệ thống báo lỗi gì khi lưu chứng từ có cùng Vùng hành chính và Kiểu Đóng góp từ Lương?
Cách hỏi khác: Tại sao không lưu được khi trùng lặp dữ liệu; Lỗi báo Administrative Region Payroll Contribution must be unique?
Hệ thống báo lỗi "Administrative Region Payroll Contribution must be unique per Administrative Region & Payroll Contribution Type.". Bạn cần kiểm tra và đảm bảo sự kết hợp giữa Vùng hành chính và Kiểu Đóng góp từ Lương là duy nhất.
Xem mục Quy tắc chặn.

#### Nút Lưu có tác dụng gì khi tạo mới Đóng góp lương theo vùng hành chính?
Cách hỏi khác: Nhấn Lưu thì hệ thống làm gì; Lưu chứng từ mới như thế nào?
Hệ thống tạo mới chứng từ Đóng góp lương theo vùng hành chính với các thông tin đã nhập.
Xem mục Tạo mới Đóng góp lương theo vùng hành chính.

#### Đóng góp lương theo vùng hành chính: Cơ sở đóng góp tối thiểu được tính như thế nào?
Cách hỏi khác: Cách tính Cơ sở đóng góp tối thiểu; Công thức tính đóng góp tối thiểu?
Cơ sở đóng góp tối thiểu bằng Mức lương tối thiểu của Vùng hành chính. Ví dụ: Nếu Vùng hành chính có Mức lương tối thiểu là 5.000 thì Cơ sở đóng góp tối thiểu sẽ là 5.000.
Xem mục Công thức tính.

#### Các trường thông tin nào là bắt buộc khi tạo mới Đóng góp lương theo vùng hành chính?
Cách hỏi khác: Cần nhập những thông tin nào; Các trường bắt buộc là gì?
Bạn phải nhập Vùng hành chính, Kiểu Đóng góp từ Lương, Cơ sở đóng góp tối đa và Cơ sở đóng góp tối thiểu.
Xem mục Tạo mới Đóng góp lương theo vùng hành chính.

#### Đóng góp lương theo vùng hành chính: Trường Cơ sở đóng góp tối thiểu tự động lấy giá trị từ đâu?
Cách hỏi khác: Cơ sở đóng góp tối thiểu lấy từ đâu; Giá trị mặc định của Cơ sở đóng góp tối thiểu
Trường này tự tính dựa trên Mức lương tối thiểu của Vùng hành chính. Khi lưu, hệ thống sẽ cập nhật giá trị này.
Xem mục Giá trị tự động điền.

#### Ai có quyền quản trị đóng góp lương theo vùng hành chính?
Cách hỏi khác: Ai được quyền xem và sửa đóng góp lương theo vùng hành chính; Phân quyền đóng góp lương theo vùng hành chính
Vai trò Quản trị viên lương khu vực có quyền xem, tạo, sửa và xóa bản ghi. Vai trò Người dùng hệ thống và Quản trị viên hợp đồng có quyền xem bản ghi.
Xem mục Phân quyền.

## Cấu hình trước khi dùng

Mở chứng từ tại menu: không có.

Các danh mục cần khai báo trước:
- Vùng hành chính
- Kiểu Đóng góp từ Lương
- Công ty
- Quốc gia
- Tiền tệ

Các tham số cần bật: không có.

Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ không có trường trạng thái.

Các bước chính của chức năng:
1. Tạo mới đóng góp lương theo vùng hành chính.
2. Lưu và xác nhận thông tin đóng góp lương.
3. Thực hiện các nghiệp vụ liên quan đến đóng góp lương theo vùng hành chính.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới Đóng góp lương theo vùng hành chính

1. Chọn loại chứng từ Đóng góp lương theo vùng hành chính.
2. Nhập các thông tin bắt buộc sau:
    - Vùng hành chính
    - Kiểu Đóng góp từ Lương
    - Cơ sở đóng góp tối đa
    - Cơ sở đóng góp tối thiểu
3. Nhấn nút lưu để tạo chứng từ.

Kết quả: Hệ thống tạo mới chứng từ Đóng góp lương theo vùng hành chính với các thông tin đã nhập.

> **Lưu ý:** Các trường Vùng hành chính, Kiểu Đóng góp từ Lương, Cơ sở đóng góp tối đa và Cơ sở đóng góp tối thiểu là bắt buộc.

## Kịch bản minh họa

Người dùng thực hiện các bước sau để tạo và xác nhận đóng góp lương:

1. Chọn Tạo mới đóng góp lương theo vùng hành chính.
2. Nhập các thông tin cần thiết và nhấn Lưu.
3. Nhấn Xác nhận để hoàn tất chứng từ.

Hệ thống tự động điền trường Cơ sở đóng góp tối thiểu dựa trên giá trị từ trường Mức lương tối thiểu của Vùng hành chính tương ứng.

Ví dụ minh họa:
Giả sử Vùng hành chính có Mức lương tối thiểu là 5.000.
Khi tạo chứng từ, hệ thống tự điền Cơ sở đóng góp tối thiểu là 5.000.
Số liệu minh họa.

Chứng từ được sinh ra sau khi nhấn Xác nhận.
Bút toán kế toán được ghi nhận như sau:
- Nợ: Tài khoản lấy từ trường cấu hình.
- Có: Tài khoản lấy từ trường cấu hình.

> **Lưu ý:** Chưa xác định [?] quy định về làm tròn, ngày tính hoặc tỷ giá cho trường hợp biên.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (9 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Vùng hành chính | Administrative Region | - | Tùy chỉnh Xboss |
| Kiểu Đóng góp từ Lương | Payroll Contribution Type | - | Tùy chỉnh Xboss |
| Công ty | Company Id | - | Tùy chỉnh Xboss |
| Quốc gia | Country Id | - | Tùy chỉnh Xboss |
| Tiền tệ | Currency Id | - | Tùy chỉnh Xboss |
| Cơ sở đóng góp tối đa | Max. Contribution Base | The amount that is used to bound the maximum base for payroll contribution of the combination of the type and the administrative region specified here.                                   Leave it zero to disable this bound. | Tùy chỉnh Xboss |
| Cơ sở đóng góp tối thiểu | Min. Contribution Base | The amount that is used to bound the minimum base for payroll contribution of the combination of the type and the administrative region specified here.                                   Leave it zero to disable this bound. | Tùy chỉnh Xboss |
| Đóng góp tối đa bởi Nhân viên | Max. Contribution by Employee | The maximum amount per month that the employee has to contribute. Leave this zero to disable this limit. | Tùy chỉnh Xboss |
| Đóng góp tối đa bởi Công ty | Max. Contribution by Company | The maximum amount per month that the company has to contribute. Leave this zero to disable this limit. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Vùng hành chính | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Kiểu Đóng góp từ Lương | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Công ty | Tự lấy | lấy từ Kiểu Đóng góp từ Lương | - | Luôn sửa được |
| Quốc gia | Tự lấy | lấy từ Vùng hành chính | - | Luôn sửa được |
| Tiền tệ | Tự lấy | lấy từ Công ty | - | Luôn sửa được |
| Cơ sở đóng góp tối đa | Người dùng nhập | mặc định 0.0 | Luôn bắt buộc | Luôn sửa được |
| Cơ sở đóng góp tối thiểu | Tự tính | mặc định 0.0; tự tính (có lưu) | Luôn bắt buộc | Luôn sửa được |
| Đóng góp tối đa bởi Nhân viên | Người dùng nhập | mặc định 0.0 | - | Luôn sửa được |
| Đóng góp tối đa bởi Công ty | Người dùng nhập | mặc định 0.0 | - | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Cơ sở đóng góp tối đa: mặc định 0.0
- Cơ sở đóng góp tối thiểu: mặc định 0.0; tự tính (có lưu)
- Đóng góp tối đa bởi Nhân viên: mặc định 0.0
- Đóng góp tối đa bởi Công ty: mặc định 0.0

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Cơ sở đóng góp tối thiểu

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|



## Công thức tính

Mức độ tin cậy: [Test]

### Công thức tính

Cơ sở đóng góp tối thiểu
Công thức: Cơ sở đóng góp tối thiểu = Mức lương tối thiểu của Vùng hành chính.
Hệ thống lấy giá trị từ trường Mức lương tối thiểu của Vùng hành chính tương ứng.
Không có quy định về làm tròn, ngày tính hoặc tỷ giá.
Trường hợp biên: Chưa xác định [?].

Ví dụ minh họa
Giả sử Vùng hành chính có Mức lương tối thiểu là 5.000.
Cơ sở đóng góp tối thiểu sẽ là 5.000.
Số liệu minh họa.

[Test]

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu (ràng buộc cơ sở dữ liệu) | "Administrative Region Payroll Contribution must be unique per Administrative Region & Payroll Contribution Type." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "Max. Contribution Base must be greater than or equal Min. Contribution Base!" | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "Min. Contribution Base must be greater than or equal 0!" | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "Max. Contribution by Employee must be greater than or equal 0!" | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "Max. Contribution by Company must be greater than or equal 0!" | [?] |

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

Chưa xác định [?] các trường có thể sửa hoặc xóa dựa trên trạng thái của Đóng góp lương theo vùng hành chính.

Chưa xác định [?] điều kiện thêm hoặc xóa các trường của Đóng góp lương theo vùng hành chính.

Chưa xác định [?] trạng thái cho phép xóa chứng từ Đóng góp lương theo vùng hành chính.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Mức tin cậy: [?]

### Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Không có phát sinh sang phân hệ khác trong dữ kiện.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| user | có | - | - | - |
| Administrator | có | có | có | có |

Hệ thống phân quyền dựa trên quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn do quy tắc lọc áp dụng cho mọi người. Quyền truy cập được gộp từ quyền mẫu và quyền nhóm; quy tắc toàn cục phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần một quy tắc thỏa mãn. Hệ thống có trường công ty và quy tắc lọc theo công ty. Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Một số chức năng chạy quyền hệ thống để vượt phân quyền. Vai trò Quản trị viên lương khu vực có quyền xem, tạo, sửa và xóa bản ghi [Code]. Vai trò Người dùng hệ thống có quyền xem bản ghi [Code]. Vai trò Quản trị viên hợp đồng có quyền xem bản ghi [Code]. Các vai trò khác chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-079 | Trường Quốc gia không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/admin_region_payroll_contrib.md#trường) | Giữ nguyên. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/admin_region_payroll_contrib.md](../../_tech/nhan_su_luong/admin_region_payroll_contrib.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
