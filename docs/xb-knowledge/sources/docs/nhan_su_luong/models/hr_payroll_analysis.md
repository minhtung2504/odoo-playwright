---
title: Phân tích Lương
linh_vuc: Nhân sự & Lương
loai: chung_tu
model: hr.payroll.analysis
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Phân tích Lương

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ Phân tích Lương
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Dự thảo sang Đang đợi hoặc Hoàn thành hoặc Đã huỷ
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Phân tích Lương: Khi nào có thể xóa chứng từ?
Cách hỏi khác: Làm sao để xóa chứng từ?; Xóa chứng từ khi nào?
Người dùng chỉ có thể xóa chứng từ khi trạng thái là Đã huỷ. Xem mục Sửa và xóa theo trạng thái.

#### Phân tích Lương: Những trường thông tin nào được phép sửa khi ở trạng thái Đang đợi?
Cách hỏi khác: Đang đợi sửa được những gì?; Cho phép sửa gì khi đang đợi?
Người dùng có thể sửa các trường Phiếu lương, Ghi nhận đóng góp, Quy tắc tính lương, Tên Quy Tắc lương, Cấu trúc lương, Nhân viên, Mã số Thẻ, Phòng/Ban, Chức vụ, Số tiền, Công ty và Lương tháng 13 khi chứng từ ở trạng thái Đang đợi. Xem mục Sửa và xóa theo trạng thái.

#### Phân tích Lương: Ai có quyền xem dữ liệu của nhân viên thuộc phòng ban quản lý?
Cách hỏi khác: Ai xem được dữ liệu phòng ban quản lý?; Quyền xem của Trưởng nhóm lương?
Người dùng thuộc nhóm Trưởng nhóm lương được quyền xem dữ liệu của nhân viên thuộc quyền quản lý trực tiếp hoặc nhân viên thuộc phòng ban do người dùng quản lý. Xem mục Phân quyền.

#### Phân tích Lương: Những trường nào không cho sửa khi đã hoàn thành?
Cách hỏi khác: Trường nào bị khóa khi hoàn thành?; Không sửa được gì khi hoàn thành?
Các trường như Phiếu lương, Ghi nhận đóng góp, Quy tắc tính lương, Tên Quy Tắc lương, Cấu trúc lương, Nhân viên, Mã số Thẻ, Phòng/Ban, Chức vụ, Số tiền, Công ty và Lương tháng 13 không cho phép chỉnh sửa thủ công khi chứng từ ở trạng thái Hoàn thành hoặc Đã huỷ.
Xem mục Sửa và xóa theo trạng thái.

#### Phân tích Lương: Ai có quyền xem dữ liệu của nhân viên thuộc quyền quản lý trực tiếp?
Cách hỏi khác: Quyền xem của Trưởng nhóm lương?; Ai được xem dữ liệu quản lý?
Người dùng thuộc nhóm Trưởng nhóm lương được quyền xem dữ liệu của nhân viên thuộc quyền quản lý trực tiếp hoặc nhân viên thuộc phòng ban do người dùng quản lý.
Xem mục Phân quyền.

#### Phân tích Lương: Người dùng thuộc nhóm Nhân viên lương được xem những gì?
Cách hỏi khác: Quyền của nhóm Nhân viên lương?; Nhân viên lương xem được gì?
Người dùng thuộc nhóm Nhân viên lương có quyền xem toàn bộ dữ liệu [?].
Xem mục Phân quyền.

#### Phân tích Lương: Hệ thống lọc dữ liệu theo công ty như thế nào?
Cách hỏi khác: Cách lọc đa công ty?; Quy tắc lọc công ty?
Quy tắc lọc đa công ty áp dụng cho tất cả người dùng để đảm bảo dữ liệu hiển thị theo công ty đang chọn.
Xem mục Phân quyền.

## Cấu hình trước khi dùng

Mở menu tại Payroll ‣ Reporting ‣ Payroll Analysis.

Các danh mục cần khai báo trước bao gồm:
* Phiếu lương
* Ghi nhận đóng góp
* Quy tắc tính lương
* Cấu trúc lương
* Nhóm
* Nhân viên
* Phòng/Ban
* Chức vụ
* Công ty
* Nhóm Ghi nhận đóng góp

Không có tham số cần bật.

Không có cách cấp số chứng từ.

## Quy trình

Dự thảo -> Đang đợi -> Hoàn thành / Đã huỷ

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Dự thảo | Đang đợi | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |
| Đang đợi | Hoàn thành | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |
| Đang đợi | Đã huỷ | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |
| Dự thảo | Đã huỷ | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
1. Truy cập menu Payroll Analysis.
2. Thực hiện tạo mới chứng từ Phân tích Lương.
3. Hệ thống chưa xác định các trường bắt buộc và nút chức năng cần thiết để hoàn tất việc tạo mới [?].
4. Kết quả: Chứng từ được tạo mới với trạng thái chưa xác định [?].

## Kịch bản minh họa

Do dữ kiện chưa xác định các bước chuyển đổi trạng thái và quy trình xử lý cụ thể, kịch bản dưới đây chỉ mô tả các trạng thái có trong hệ thống.

#### Kịch bản 1: Phân tích Lương cơ bản
1. Người dùng tạo mới bản ghi Phân tích Lương với trạng thái Dự thảo.
2. Hệ thống chuyển sang trạng thái Đang đợi.
3. Hệ thống chuyển sang trạng thái Hoàn thành.

Số liệu minh họa:
- Số lượng nhân viên: 10
- Mức lương cơ bản: 10.000.000
- Tổng lương: 10.000.000

Trạng thái và chứng từ:
- Trạng thái cuối cùng là Hoàn thành.
- Chứng từ được sinh ra chưa xác định [?].
- Bút toán Nợ/Có chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (21 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Ngày xác nhận | Date Confirmed | Lưu ngày xác nhận giao dịch. | Tùy chỉnh Xboss |
| Từ ngày | Date From | Chọn ngày bắt đầu. | Tùy chỉnh Xboss |
| Đến ngày | Date To | Chọn ngày kết thúc. | Tùy chỉnh Xboss |
| Ngày tạo | Date Created | Hệ thống tự động ghi nhận ngày tạo. | Tùy chỉnh Xboss |
| Phiếu lương | Payslip | Liên kết với Phiếu lương. | Tùy chỉnh Xboss |
| Ghi nhận đóng góp | Contribution Register | Liên kết với Ghi nhận đóng góp. | Tùy chỉnh Xboss |
| Quy tắc tính lương | Salary Rule | Chọn Quy tắc tính lương. | Tùy chỉnh Xboss |
| Tên Quy Tắc lương | Salary Rule Name | Hiển thị tên Quy tắc lương. | Tùy chỉnh Xboss |
| Cấu trúc lương | Salary Structure | Chọn Cấu trúc lương. | Tùy chỉnh Xboss |
| Nhóm | Category | Chọn Nhóm Quy tắc Lương. | Tùy chỉnh Xboss |
| Nhân viên | Employee | Chọn Nhân viên. | Tùy chỉnh Xboss |
| Mã số Thẻ | Badge ID | Nhập mã số Thẻ. | Tùy chỉnh Xboss |
| Phòng/Ban | Department | Chọn Phòng/Ban. | Tùy chỉnh Xboss |
| Chức vụ | Job Position | Nhập Chức vụ. | Tùy chỉnh Xboss |
| Số tiền | Amount | Nhập số tiền. | Tùy chỉnh Xboss |
| Chi phí Công ty | Company Cost | Nhập Chi phí Công ty. | Tùy chỉnh Xboss |
| Công ty | Company | Chọn Công ty. | Tùy chỉnh Xboss |
| Trạng thái | State | Hiển thị trạng thái hiện tại. | Tùy chỉnh Xboss |
| Lương tháng 13 | 13th-Month Pay | Đánh dấu có lương tháng 13. | Tùy chỉnh Xboss |
| Quy tắc xuất hiện trên phiếu lương | Rules Appear on Payslip | Đánh dấu quy tắc xuất hiện trên phiếu lương. | Tùy chỉnh Xboss |
| Nhóm Ghi nhận đóng góp | Contribution Register Category | Chọn Nhóm Ghi nhận đóng góp. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Ngày xác nhận | Người dùng nhập | - | - | Luôn sửa được |
| Từ ngày | Người dùng nhập | - | - | Luôn sửa được |
| Đến ngày | Người dùng nhập | - | - | Luôn sửa được |
| Ngày tạo | Người dùng nhập | - | - | Luôn sửa được |
| Phiếu lương | Hệ thống điền | - | - | Không sửa tay |
| Ghi nhận đóng góp | Hệ thống điền | - | - | Không sửa tay |
| Quy tắc tính lương | Hệ thống điền | - | - | Không sửa tay |
| Tên Quy Tắc lương | Hệ thống điền | - | - | Không sửa tay |
| Cấu trúc lương | Hệ thống điền | - | - | Không sửa tay |
| Nhóm | Người dùng nhập | - | - | Luôn sửa được |
| Nhân viên | Hệ thống điền | - | - | Không sửa tay |
| Mã số Thẻ | Hệ thống điền | - | - | Không sửa tay |
| Phòng/Ban | Hệ thống điền | - | - | Không sửa tay |
| Chức vụ | Hệ thống điền | - | - | Không sửa tay |
| Số tiền | Hệ thống điền | - | - | Không sửa tay |
| Chi phí Công ty | Người dùng nhập | - | - | Luôn sửa được |
| Công ty | Hệ thống điền | - | - | Không sửa tay |
| Trạng thái | Người dùng nhập | - | - | Luôn sửa được |
| Lương tháng 13 | Hệ thống điền | - | - | Không sửa tay |
| Quy tắc xuất hiện trên phiếu lương | Người dùng nhập | - | - | Luôn sửa được |
| Nhóm Ghi nhận đóng góp | Người dùng nhập | - | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Trạng thái:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Dự thảo | - |
| Đang đợi | Chưa được phê duyệt |
| Hoàn thành | Đanh được phê duyệt |
| Đã huỷ | Chứng từ bị hủy bỏ |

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

| Nhóm trường | Dự thảo | Đang đợi | Hoàn thành | Đã huỷ |
| :--- | :--- | :--- | :--- | :--- |
| Phiếu lương | Sửa được | Sửa được | Không sửa | Không sửa |
| Ghi nhận đóng góp | Sửa được | Sửa được | Không sửa | Không sửa |
| Quy tắc tính lương | Sửa được | Sửa được | Không sửa | Không sửa |
| Tên Quy Tắc lương | Sửa được | Sửa được | Không sửa | Không sửa |
| Cấu trúc lương | Sửa được | Sửa được | Không sửa | Không sửa |
| Nhân viên | Sửa được | Sửa được | Không sửa | Không sửa |
| Mã số Thẻ | Sửa được | Sửa được | Không sửa | Không sửa |
| Phòng/Ban | Sửa được | Sửa được | Không sửa | Không sửa |
| Chức vụ | Sửa được | Sửa được | Không sửa | Không sửa |
| Số tiền | Sửa được | Sửa được | Không sửa | Không sửa |
| Công ty | Sửa được | Sửa được | Không sửa | Không sửa |
| Lương tháng 13 | Sửa được | Sửa được | Không sửa | Không sửa |

Người dùng có thể thêm hoặc sửa chứng từ khi trạng thái là Dự thảo hoặc Đang đợi.

Người dùng chỉ có thể xóa chứng từ khi trạng thái là Đã huỷ.

> **Lưu ý:** Các trường như Phiếu lương, Ghi nhận đóng góp, Quy tắc tính lương, Tên Quy Tắc lương, Cấu trúc lương, Nhân viên, Mã số Thẻ, Phòng/Ban, Chức vụ, Số tiền, Công ty và Lương tháng 13 không cho phép chỉnh sửa thủ công khi chứng từ ở trạng thái **Hoàn thành** hoặc **Đã huỷ**.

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
| Team Leader | có | - | - | - |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Trưởng nhóm lương được quyền xem dữ liệu của nhân viên thuộc quyền quản lý trực tiếp hoặc nhân viên thuộc phòng ban do người dùng quản lý. Người dùng thuộc nhóm Nhân viên lương có quyền xem toàn bộ dữ liệu [?]. Quy tắc lọc đa công ty áp dụng cho tất cả người dùng để đảm bảo dữ liệu hiển thị theo công ty đang chọn.

Quyền truy cập được gộp từ quyền nhóm và quy tắc lọc. Quy tắc toàn cục yêu cầu thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện. Hệ thống ẩn các trường, nút và menu dựa trên nhóm người dùng. Một số chức năng được thực thi vượt phân quyền để đảm bảo luồng nghiệp vụ.

> **Lưu ý:** Các quyền cụ thể cho từng vai trò chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-101 | Trường Tên quy tắc lương không xuất hiện trên bất kỳ giao diện nào. | - | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_payroll_analysis.md#trường) | Giữ nguyên vì trường này được sử dụng để lấy dữ liệu từ câu lệnh SQL trong hàm _select. |
| HT-NS-102 | Trường 13th-Month Pay không xuất hiện trên bất kỳ giao diện người dùng nào. | Không ảnh hưởng đến nghiệp vụ vì trường này không được hiển thị. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_payroll_analysis.md#trường) | Giữ nguyên vì trường này phục vụ cho việc truy vấn dữ liệu trong báo cáo. |
| HT-NS-103 | Trường Quy tắc xuất hiện trên phiếu lương chưa được hiển thị trên giao diện người dùng. | Việc thiếu hiển thị này không ảnh hưởng đến tính toán và dữ liệu hệ thống. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_payroll_analysis.md#trường) | Giữ nguyên vì trường này được sử dụng trong truy vấn SQL để lấy dữ liệu cho báo cáo. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/hr_payroll_analysis.md](../../_tech/nhan_su_luong/hr_payroll_analysis.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
