---
title: Dòng mô tả năng lực của chức danh
linh_vuc: Nhân sự & Lương
loai: chung_tu
model: hr.rank.skill.description
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Dòng mô tả năng lực của chức danh

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ mô tả năng lực của chức danh
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Xem năng lực của các danh chỉ và xem danh sách các danh chỉ
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Hệ thống tự động tạo bản ghi mô tả kỹ năng nếu chưa tồn tại
- [Chặn chính](#quy-tắc-chặn): Hệ thống báo lỗi khi kỹ năng mong đợi không cao hơn kỹ năng yêu cầu
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Dòng mô tả năng lực của chức danh: Tại sao hệ thống báo lỗi "Required skills should be at lower skill level than preferred skills"?
Cách hỏi khác: Lỗi "Required skills should be at lower skill level than preferred skills" là gì?
Hệ thống báo lỗi "Required skills should be at lower skill level than preferred skills". Cách xử lý chưa xác định [?].
Xem mục Quy tắc chặn.

#### Dòng mô tả năng lực của chức danh: Tại sao hệ thống báo lỗi "Overlapped skills of the same level is not allowed!"?
Cách hỏi khác: Lỗi "Overlapped skills of the same level is not allowed!" là gì?
Hệ thống báo lỗi "Overlapped skills of the same level is not allowed!" do ràng buộc cơ sở dữ liệu. Cách xử lý chưa xác định [?].
Xem mục Quy tắc chặn.

#### Dòng mô tả năng lực của chức danh: Tại sao hệ thống báo lỗi "Overlapped skills of the same expectation is not allowed!"?
Cách hỏi khác: Lỗi "Overlapped skills of the same expectation is not allowed!" là gì?
Hệ thống báo lỗi "Overlapped skills of the same expectation is not allowed!" do ràng buộc cơ sở dữ liệu. Cách xử lý chưa xác định [?].
Xem mục Quy tắc chặn.

#### Dòng mô tả năng lực của chức danh: Bấm nút Tạo mới thì hệ thống làm gì?
Cách hỏi khác: Nút Tạo mới có tác dụng gì?; Khi bấm Tạo mới hệ thống xử lý thế nào?
Hệ thống thực hiện tạo bản ghi theo dữ liệu đầu vào, lọc các bản ghi chưa có thông tin mô tả kỹ năng và tự động tạo bản ghi mô tả kỹ năng nếu chưa tồn tại. Kết quả là sinh bản ghi mô tả kỹ năng và bút toán Nợ/Có theo trường cấu hình.
Xem mục Nút bấm và chức năng.

#### Dòng mô tả năng lực của chức danh: Khi tạo mới, trường Mong đợi sẽ hiển thị giá trị gì?
Cách hỏi khác: Giá trị mặc định của trường Mong đợi là gì?
Trường Mong đợi mặc định là Bắt buộc.
Xem mục Giá trị tự động điền.

#### Dòng mô tả năng lực của chức danh: Trường Mong đợi có tự động điền không?
Cách hỏi khác: Giá trị mặc định của trường Mong đợi là gì?; Khi tạo mới trường Mong đợi lấy từ đâu?
Trường Mong đợi mặc định là Bắt buộc khi tạo mới.
Xem mục Giá trị tự động điền.

#### Dòng mô tả năng lực của chức danh: Hệ thống có tự động tạo bản ghi mô tả kỹ năng không?
Cách hỏi khác: Khi tạo mới hệ thống có tự động tạo bản ghi nào không?; Quy trình tự động tạo bản ghi mô tả kỹ năng.
Hệ thống tự động tạo bản ghi mô tả kỹ năng nếu chưa tồn tại cho các bản ghi chưa có thông tin mô tả kỹ năng.
Xem mục Nút bấm và chức năng.

#### Dòng mô tả năng lực của chức danh: Hệ thống có liên kết với phân hệ nào không?
Cách hỏi khác: Bản ghi này có tạo bút toán hay phiếu kho không?; Liên kết với các phân hệ khác.
Chưa đủ dữ liệu trong tài liệu.
Xem mục Liên kết phân hệ khác.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập đường dẫn: Skills Framework ‣ Configuration ‣ Skill Requirements.

Các danh mục cần khai báo trước:
*   Chức danh
*   Mô tả Kỹ năng
*   Cấp độ kỹ năng

Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ không có trường trạng thái.

Các bước chính của chức năng:
- Xem năng lực của các danh chỉ.
- Xem danh sách các danh chỉ.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
1. Truy cập menu Skill Requirements.
2. Thực hiện các bước tạo mới.
Kết quả: Hệ thống tạo mới chứng từ.

Chưa xác định [?] các nút và trường bắt buộc trong mục này.
Chưa xác định [?] các bước thực hiện cụ thể trong mục này.
Chưa xác định [?] kết quả sau khi thực hiện.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản tạo mới mô tả năng lực

Hệ thống tự động tạo bản ghi trong danh mục Mô tả năng lực của chức danh khi phát sinh hành vi liên quan.

1. Hệ thống thực hiện tạo bản ghi theo dữ liệu đầu vào.
2. Hệ thống lọc các bản ghi chưa có thông tin mô tả kỹ năng.
3. Hệ thống tự động tạo bản ghi mô tả kỹ năng nếu chưa tồn tại cho các bản ghi này.

Số liệu minh họa:
- Dữ liệu đầu vào: [?]
- Kết quả: Sinh bản ghi mô tả kỹ năng.
- Bút toán Nợ/Có: Theo trường cấu hình.

> **Lưu ý:** Chưa xác định [?] thời điểm phát sinh, loại chứng từ và trạng thái cụ thể để kích hoạt việc tạo bản ghi này.

> **Lưu ý:** Chưa xác định [?] các bút toán Nợ/Có hoặc phiếu kho liên quan đến hành vi này.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (10 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tên | Name | Tên kỹ năng | Tùy chỉnh Xboss |
| Chức danh | Rank | Chức danh của người sở hữu kỹ năng. | Tùy chỉnh Xboss |
| Mong đợi | Expectation | Mức độ mong đợi của kỹ năng. | Tùy chỉnh Xboss |
| Mô tả Kỹ năng | Skill Description Id | Mô tả chi tiết về hành vi kỹ năng. | Tùy chỉnh Xboss |
| Mô Tả | Description | Mô tả bổ sung cho kỹ năng. | Tùy chỉnh Xboss |
| Cấp độ kỹ năng | Skill Level Id | Cấp độ đạt được của kỹ năng. | Tùy chỉnh Xboss |
| Chức danh | Job Ids | Danh sách chức danh liên quan. | Tùy chỉnh Xboss |
| Cấp bậc | Grade Ids | Danh sách cấp bậc liên quan. | Tùy chỉnh Xboss |
| Từ ngày | Date From | Ngày bắt đầu có hiệu lực. | Tùy chỉnh Xboss |
| Đến ngày | Date To | Ngày kết thúc có hiệu lượng. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tên | Tự tính | - | - | Luôn sửa được |
| Chức danh | Người dùng nhập | - | - | Luôn sửa được |
| Mong đợi | Người dùng nhập | mặc định Bắt buộc | Luôn bắt buộc | Luôn sửa được |
| Mô tả Kỹ năng | Tự tính | tự tính từ Skill type id, Skill id, Cấp độ kỹ năng (có lưu) | - | Luôn sửa được |
| Mô Tả | Tự lấy | lấy từ Mô tả Kỹ năng | - | Luôn sửa được |
| Cấp độ kỹ năng | Người dùng nhập | - | - | Luôn sửa được |
| Chức danh | Người dùng nhập | - | - | Luôn sửa được |
| Cấp bậc | Người dùng nhập | - | - | Luôn sửa được |
| Từ ngày | Người dùng nhập | - | - | Luôn sửa được |
| Đến ngày | Người dùng nhập | - | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Mong đợi:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Bắt buộc | Yêu cầu bắt buộc |
| Có thì tốt hơn | Thông tin bổ sung |

## Giá trị tự động điền

Lúc tạo mới:
- Mong đợi: mặc định Bắt buộc

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Mô tả Kỹ năng

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|

#### Tạo mới
- Kích hoạt: tự động khi tạo mới
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống thực hiện tạo bản ghi theo dữ liệu đầu vào.
  2. Hệ thống lọc các bản ghi chưa có thông tin mô tả kỹ năng.
  3. Hệ thống tự động tạo bản ghi mô tả kỹ năng nếu chưa tồn tại cho các bản ghi này.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: sinh bản ghi mô tả kỹ năng; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Chức danh, Skill type id, Skill id, Mong đợi | "Preferred skills should be at higher skill level than required skills" | [?] |
| Lưu thay đổi Chức danh, Skill type id, Skill id, Mong đợi | "Required skills should be at lower skill level than preferred skills" | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "Overlapped skills of the same level is not allowed!" | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "Overlapped skills of the same expectation is not allowed!" | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| - | - | - |

| Hành động | Điều kiện |
| :--- | :--- |
| Thêm | Chưa xác định [?] |
| Xóa | Chưa xác định [?] |
| Xóa chứng từ | Chưa xác định [?] |

Chứng từ
Dòng mô tả năng lực của chức danh.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Mức tin cậy: [?]

### Liên kết phân hệ khác

Hệ thống tự động tạo bản ghi trong danh mục Mô tả năng lực của chức danh khi phát sinh hành vi liên quan.

Chưa xác định [?] thời điểm phát sinh, loại chứng từ và trạng thái cụ thể để kích hoạt việc tạo bản ghi này.

Chưa xác định [?] các bút toán Nợ/Có hoặc phiếu kho liên quan đến hành vi này.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| user | có | - | - | - |
| Officer: Manage all employees | có | có | có | có |
| Officer Settings Skill Framework | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Nhân sự và nhóm Cán bộ kỹ năng có quyền xem, tạo, sửa và xóa bản ghi. Người dùng cơ bản chỉ có quyền xem.

Quy tắc lọc bản ghi chưa xác định [?]. Hệ thống áp dụng quyền truy cập mẫu dữ liệu theo nhóm: người dùng thuộc nhóm nào sẽ có quyền tương ứng của nhóm đó. Các quy tắc toàn cục phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các quy tắc.

Mẫu dữ liệu không có trường công ty và không có quy tắc lọc theo công ty. Các trường, nút và menu không bị ẩn theo nhóm. Hệ thống không có chức năng chạy quyền hệ thống [?].

Vai trò của người dùng được quy định như sau:
- Người dùng cơ bản: Xem bản ghi.
- Người dùng Nhân sự: Xem, tạo, sửa, xóa bản ghi.
- Cán bộ kỹ năng: Xem, tạo, sửa, xóa bản ghi.

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-067 | Trường Mô tả không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc nhập liệu trực tiếp vào trường Mô tả trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_rank_skill_description.md#trường) | Giữ nguyên vì trường này được thiết lập để hiển thị nội dung liên quan từ danh mục mô tả kỹ năng. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/hr_rank_skill_description.md](../../_tech/nhan_su_luong/hr_rank_skill_description.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
