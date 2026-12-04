---
title: Hành vi
linh_vuc: Nhân sự & Lương
loai: chung_tu
model: hr.skill.description
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Hành vi

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Mô tả kỹ năng trong hệ thống.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): không có
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Hành vi: Tại sao không lưu được bản ghi khi có dữ liệu trùng lặp?
Cách hỏi khác: Lỗi trùng lặp bản ghi là gì?; Tại sao báo lỗi trùng Skill Type?
Hệ thống báo lỗi "There must not be more than one skill description record of the same Skill Type and Skill and Skill Level!" khi lưu bản ghi có sự trùng lặp về loại kỹ năng, kỹ năng và cấp độ kỹ năng. Xem mục Quy tắc chặn.

#### Hành vi: Làm thế nào để tạo mới bản ghi mô tả kỹ năng?
Cách hỏi khác: Cách tạo mới Skill Description?; Các bước tạo mới bản ghi?
Truy cập menu Skill Description và thực hiện các bước tạo mới. Hệ thống sẽ tạo mới bản ghi. Xem mục Tạo mới.

#### Hành vi: Làm thế nào để xóa bản ghi mô tả kỹ năng?
Cách hỏi khác: Cách xóa bản ghi?; Điều kiện xóa bản ghi?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### Hành vi: Làm thế nào để thêm hoặc xóa dữ liệu trong bản ghi?
Cách hỏi khác: Cách thêm dữ liệu?; Cách xóa dữ liệu?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### Hành vi: Những danh mục nào cần khai báo trước khi sử dụng?
Cách hỏi khác: Cần khai báo gì trước?; Các danh mục bắt buộc?
Người dùng cần khai báo các danh mục Nhóm năng lực, Năng lực và Cấp độ kỹ năng. Xem mục Cấu hình trước khi dùng.

#### Hành vi: Hệ thống báo lỗi gì khi lưu bản ghi trùng lặp?
Cách hỏi khác: Lỗi trùng lặp kỹ năng; báo lỗi khi lưu trùng Skill Type.
Hệ thống báo "There must not be more than one skill description record of the same Skill Type and Skill and Skill Level!". Cách xử lý chưa xác định [?].
Xem mục Quy tắc chặn.

#### Hành vi: Có trường nào tự động điền giá trị không?
Cách hỏi khác: Hệ thống có tự điền dữ liệu không?; giá trị tự động điền.
Không có giá trị tự động điền ngoài giá trị người dùng nhập.
Xem mục Giá trị tự động điền.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập đường dẫn: Skills Framework ‣ Skills ‣ Skill Description.

Các danh mục cần khai báo trước:
* Nhóm năng lực
* Năng lực
* Cấp độ kỹ năng

Các tham số cần bật: không có.

Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ không có trường trạng thái. Các bước chính của chức năng chưa xác định [?].

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
1. Truy cập menu Skill Description.
2. Thực hiện các bước tạo mới.
Kết quả: Hệ thống tạo mới bản ghi.

Chưa xác định [?] các nút và trường bắt buộc trong mục này.

## Kịch bản minh họa

Do dữ kiện chưa xác định [?] các bước chính của chức năng và không có công thức tính riêng, không thể xây dựng kịch bản nghiệp vụ đầy đủ.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (7 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Nhóm năng lực | Skill Type Id | Phân loại nhóm năng lực. | Tùy chỉnh Xboss |
| Năng lực | Skill Id | Chọn năng lực cụ thể. | Tùy chỉnh Xboss |
| Cấp độ kỹ năng | Skill Level Id | Chọn cấp độ kỹ năng. | Tùy chỉnh Xboss |
| Bắt buộc theo Chức danh | Required by Ranks | Xác định chức danh bắt buộc phải có năng lực này. | Tùy chỉnh Xboss |
| Có thì tốt hơn theo Chức danh | Preferred by Ranks | Xác định chức danh ưu tiên có năng lực này. | Tùy chỉnh Xboss |
| Tiêu đề | Name | Tiêu đề của năng lực. | Tùy chỉnh Xboss |
| Cấp độ kỹ năng | Skill Level | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Nhóm năng lực | Người dùng nhập | - | - | Luôn sửa được |
| Năng lực | Người dùng nhập | - | - | Luôn sửa được |
| Cấp độ kỹ năng | Người dùng nhập | - | - | Luôn sửa được |
| Bắt buộc theo Chức danh | Hệ thống điền | - | - | Không sửa tay |
| Có thì tốt hơn theo Chức danh | Hệ thống điền | - | - | Không sửa tay |
| Tiêu đề | Người dùng nhập | - | - | Luôn sửa được |
| Cấp độ kỹ năng | Tự lấy | lấy từ Cấp độ kỹ năng | - | Luôn sửa được |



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

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu (ràng buộc cơ sở dữ liệu) | "There must not be more than one skill description record of the same Skill Type and Skill and Skill Level!" | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Bắt buộc theo Chức danh | - | Không sửa tay |
| Có thì tốt hơn theo Chức danh | - | Không sửa tay |

Chi tiết hành vi:
- Hệ thống không cho phép chỉnh sửa các trường Bắt buộc theo Chức danh và Có thì tốt hơn theo Chức danh bằng cách sửa tay.
- Chưa xác định [?] điều kiện thêm hoặc xóa dữ liệu.
- Chưa xác định [?] trạng thái cho phép xóa chứng từ.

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
| user | có | - | - | - |
| Officer: Manage all employees | có | có | có | có |
| Officer Settings Skill Framework | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Nhân sự hoặc Cán bộ kỹ năng có quyền xem, tạo, chỉnh sửa và xóa bản ghi. Các quy tắc lọc bản ghi chưa được thiết lập nên chưa xác định [?] quy tắc lọc dữ liệu cho từng nhóm. Hệ thống không có trường công ty trên mẫu dữ liệu và không có quy tắc lọc theo công ty. Các trường, nút và menu không bị ẩn theo nhóm. Các chức năng chạy quyền hệ thống chưa được xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-068 | Trường Required by Ranks không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_skill_description.md#trường) | Giữ nguyên vì trường này không có trên view nào. |
| HT-NS-069 | Trường Preferred by Ranks không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến chức năng nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_skill_description.md#trường) | cần hỏi khách |
| HT-NS-070 | Trường Mức độ kỹ năng không xuất hiện trên bất kỳ giao diện nào. | - | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_skill_description.md#trường) | Giữ nguyên vì trường này chỉ phục vụ việc tính toán nội bộ. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/hr_skill_description.md](../../_tech/nhan_su_luong/hr_skill_description.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
