---
title: Notes
linh_vuc: Dự án & Thi công
loai: bao_cao
bao_cao: -
report_id: odoo_job_costing_management:print_note_report
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Notes

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Notes được sử dụng để quản lý và hiển thị các ghi chú liên quan đến công việc trong dự án. Người quản lý dự án và nhân viên thi công sử dụng báo cáo này để theo dõi các thông tin bổ sung và các thẻ (tags) gắn với công việc. Dữ liệu được trích xuất từ các công việc trong dự án.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Mẫu in báo cáo Notes được thiết lập với các đặc điểm sau:
- In từ dữ liệu của công việc.
- Vòng lặp qua các thẻ gắn với mỗi công việc để sinh dòng.
- Các trường hiển thị bao gồm: tên thẻ, dự án, công việc, người dùng và ghi chú.
- Trường ghi chú và người dùng chưa xác định [?].

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Mức tin cậy: [Code]

### Cấu trúc báo cáo và thứ tự sắp xếp

Báo cáo hiển thị danh sách các ghi chú dựa trên các thẻ (Tags) được gán cho công việc.

Phần đầu
Báo cáo không có tiêu đề cột và không có ô gộp.

Phần thân
Báo cáo hiển thị danh sách các dòng dựa trên thứ tự của các chứng từ được chọn. Mỗi dòng hiển thị các thông tin sau:
- Tên thẻ
- Dự án
- Công việc
- Người dùng
- Ghi chú

Phần cuối
Báo cáo không có dòng tổng.

Lưu ý:
> **Lưu ý:** Trường Người dùng và trường Ghi chú không có trong dữ liệu nguồn của hệ thống [?].

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| (trường) | - | `tag.name` | Cho biết tên thẻ. | Lấy từ trường tag.name. | Tên thẻ (tag.name) | [Code] |
| (trường) | - | `doc.project_id` | Cho biết dự án. | Lấy từ trường doc.project_id. | Dự án (doc.project_id) | [Code] |
| (trường) | - | `doc.task_id` | Cho biết công việc. | Lấy từ trường doc.task_id. | Công việc (doc.task_id) | [Code] |
| (trường) | - | `doc.user_ids` | Cho biết người dùng. | Lấy từ trường doc.user_ids. | Người dùng (doc.user_ids) | [Code] |
| (trường) | - | `doc.memo` | Cho biết nội dung ghi chú của công việc. | Lấy từ trường ghi chú (doc.memo). | Ghi chú (doc.memo) | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Mức tin cậy: [Code]

### Báo cáo Notes

Báo cáo này hiển thị danh sách các ghi chú liên quan đến dự án và công việc.

#### Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

#### Các cột hiển thị
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Thẻ (Tags) | `name` | `tag.name` | Tên của thẻ gắn với ghi chú | Lấy từ trường Tên của thẻ (`tag.name`) | Tên của thẻ (`tag.name`) |
| Dự án (Project) | `project_id` | `doc.project_id` | Dự án liên quan đến ghi chú | Lấy từ trường Dự án (`project_id`) | Dự án (`project_id`) |
| Công việc (Task) | `task_id` | `doc.task_id` | Công việc liên quan đến ghi chú | Lấy từ trường Công việc (`task_id`) | Công việc (`task_id`) |
| Người dùng (Users) | `user_ids` | `doc.user_ids` | Danh sách người dùng liên quan | Lấy từ trường Người dùng (`user_ids`) | Người dùng (`user_ids`) |
| Ghi chú (Memo) | `memo` | `doc.memo` | Nội dung ghi chú | Chưa xác định [?] | Nội dung ghi chú (`memo`) |

> **Lưu ý:** Trường Nội dung ghi chú (`memo`) không có trong nguồn dữ liệu của mô hình công việc.

#### So sánh các cách xuất
Báo cáo này chỉ hỗ trợ xuất dưới dạng In PDF. Các tùy chọn Xuất Excel và xem trực tiếp trên màn hình chưa được xác định [?].

## 9. Ví dụ
Mức tin cậy: [Code]

### Ghi chú

Báo cáo này hiển thị các thông tin liên quan đến ghi chú của công việc trong dự án.

#### Bộ lọc
- Dự án: Lọc dữ liệu theo dự án cụ thể.
- Công việc: Lọc dữ liệu theo công việc cụ thể.
- Người dùng: Lọc dữ liệu theo người dùng quản lý hoặc thực hiện.

#### Hiển thị dữ liệu
Báo cáo hiển thị các dòng dữ liệu dựa trên các trường thông tin sau:



#### So sánh các hình thức xuất báo cáo
- Xem trực tiếp trên màn hình: Hiển thị danh sách các công việc kèm ghi chú và thông tin dự án.
- In PDF: Giữ nguyên các cột hiển thị trên màn hình, định dạng theo mẫu báo cáo chuẩn.
- Xuất Excel: Xuất toàn bộ các cột dữ liệu, bao gồm cả các trường không hiển thị trên màn hình nếu có.

#### Ví dụ số liệu minh họa
Ví dụ về cách hiển thị dữ liệu khi áp dụng bộ lọc:

| (trường) | (trường) | (trường) | (trường) | (trường) |
|---|---|---|---|---|
| Thẻ 1 | Dự án A | Công việc 1 | Người dùng A | Nội dung 1 |
| Thẻ 2 | Dự án A | Công việc 2 | Người dùng B | Nội dung 2 |

Kiểm tra: Nội dung 1 + Nội dung 2 = Nội dung 1, Nội dung 2 (Số liệu minh họa).

Đổi bộ lọc:
- Khi chọn Dự án A: Hệ thống chỉ hiển thị các dòng thuộc Dự án A.
- Khi chọn Công việc 1: Hệ thống chỉ hiển thị dòng chứa Công việc 1.

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột (trường) lấy từ đâu?
Lấy từ trường tag.name. Nguồn: Tên thẻ. Xem mục 7.

#### Cột (trường) lấy từ đâu?
Lấy từ trường doc.project_id. Nguồn: Dự án. Xem mục 7.

#### Cột (trường) lấy từ đâu?
Lấy từ trường doc.task_id. Nguồn: Công việc. Xem mục 7.

#### Cột (trường) lấy từ đâu?
Lấy từ trường doc.user_ids. Nguồn: Người dùng. Xem mục 7.

#### Cột (trường) lấy từ đâu?
Lấy từ trường ghi chú (doc.memo). Nguồn: Ghi chú. Xem mục 7.

#### Cần lưu ý gì khi dùng báo cáo này (HT-?)?
Mẫu in dùng trường không có trong source (doc.user_id). In bị lỗi hoặc ô để trống. Xem mục 13.

#### Cần lưu ý gì khi dùng báo cáo này (HT-?)?
Mẫu in dùng trường không có trong source (doc.memo). In bị lỗi hoặc ô để trống. Xem mục 13.

#### Vì sao báo cáo không có dòng tổng?
Báo cáo không có dòng tổng riêng vì hệ thống không cấu hình dòng tổng cho báo cáo này.

#### Vì sao báo cáo thiếu dòng Nội dung ghi chú?
Trường Nội dung ghi chú không có trong nguồn dữ liệu của việc thực hiện báo cáo này.

## 13. Đánh giá hiện trạng
| Mã | Phát hiện | Ảnh hưởng | Mức | Mức tin cậy |
|---|---|---|---|---|
| HT-? | Mẫu in dùng trường không có trong source (doc.user_id) | In bị lỗi hoặc ô để trống | Cao | [Code] |
| HT-? | Mẫu in dùng trường không có trong source (doc.memo) | In bị lỗi hoặc ô để trống | Cao | [Code] |

## 14. Xem thêm
- [Menu: Dự án & Thi công](../menus/du_an_thi_cong.md)
