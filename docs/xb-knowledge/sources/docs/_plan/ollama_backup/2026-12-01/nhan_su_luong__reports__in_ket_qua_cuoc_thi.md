---
title: In kết quả cuộc thi
linh_vuc: Nhân sự & Lương
loai: bao_cao
bao_cao: -
report_id: xb_hr_contest:contest_result_report
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# In kết quả cuộc thi

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo dùng để in kết quả cuộc thi cho bộ phận Nhân sự. Báo cáo tổng hợp thông tin từ các cuộc thi và danh sách thí sinh tham gia, lấy số liệu từ các chứng từ cuộc thi và các bản ghi tham gia thi.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Báo cáo này được in từ dữ liệu cuộc thi. Hệ thống thực hiện các bước sau để hiển thị thông tin:

*   Lấy dữ liệu từ mẫu cuộc thi.
*   Duyệt qua danh sách các cuộc thi được chọn để hiển thị thông tin chung.
*   Với mỗi cuộc thi, hệ thống lặp qua danh sách các lượt tham gia để hiển thị chi tiết.
*   Các dòng hiển thị bao gồm:
    *   Mô tả cuộc thi.
    *   Ngày bắt đầu và ngày kết thúc.
    *   Mã lượt tham gia, Tên lượt tham gia và Số lượt bình chọn.

#### Dữ liệu được đưa vào
*   In từ mẫu cuộc thi.
*   Mỗi mẫu cuộc thi được chọn sẽ sinh ra các dòng thông tin cơ bản của cuộc thi.
*   Hệ thống lặp qua các lượt tham gia của mỗi cuộc thi để hiển thị chi tiết.
*   Các dòng con thuộc lượt tham gia được hiển thị đầy đủ.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Mức tin cậy: [UI]

### Cấu trúc báo cáo và thứ tự sắp xếp

Báo cáo In kết quả cuộc thi hiển thị thông tin chi tiết về các cuộc thi và kết quả của từng thí sinh tham gia.

#### Phần đầu
Tiêu đề báo cáo hiển thị các thông tin chung của cuộc thi bao gồm:
- Tên cuộc thi
- Trạng thái
- Mô tả
- Ngày bắt đầu
- Ngày kết thúc

#### Phần thân
Báo cáo hiển thị danh sách các thí sinh tham gia dựa trên danh sách kết quả của cuộc thi. Mỗi dòng hiển thị các thông tin sau:
- Mã thí sinh
- Tên thí sinh
- Số lượt bình chọn

Báo cáo hiển thị 3 cột dữ liệu chính: Thí sinh, Đăng ký, và Đánh giá.

#### Thứ tự sắp xếp
Các dòng dữ liệu được sắp xếp theo thứ tự chứng từ được chọn.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Participant | Participant | `t-field=entry.code` | Cho biết người tham gia. | Lấy từ trường Mã người tham gia (entry.code). | Mã người tham gia (entry.code) | [Code] |
| Entry | Entry | `t-field=entry.name` | Cho biết tên bài dự thi. | Lấy từ trường Tên bài dự thi (entry.name). | Tên bài dự thi (entry.name) | [Code] |
| Rating | Rating | `t-field=entry.vote_count` | Cho biết số lượt bình chọn. | Lấy từ trường Số lượt bình chọn (entry.vote_count). | Số lượt bình chọn (entry.vote_count) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Mức tin cậy: [UI]

### Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Sử dụng chức năng này để in kết quả của các bài dự thi trong cuộc thi.

#### Cách thực hiện
1. Truy cập vào danh sách các bài dự thi.
2. Chọn các bài dự thi cần in.
3. Chọn hành động in kết quả cuộc thi.

#### Bảng cột


#### Ví dụ
Ví dụ số liệu minh họa cho báo cáo:

| Participant | Entry | Rating |
|---|---|---|
| P001 | Bài viết 1 | 10 |
| P002 | Bài viết 2 | 5 |
| P003 | Bài viết 3 | 8 |

Phép tính kiểm tra: 10 + 5 = 15 (Số liệu minh họa).

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột Participant lấy từ đâu?
Lấy từ trường Mã người tham gia (entry.code). Nguồn: Mã người tham gia. Xem mục 7.

#### Cột Entry lấy từ đâu?
Lấy từ trường Tên bài dự thi (entry.name). Nguồn: Tên bài dự thi. Xem mục 7.

#### Cột Rating lấy từ đâu?
Lấy từ trường Số lượt bình chọn (entry.vote_count). Nguồn: Số lượt bình chọn. Xem mục 7.

#### Vì sao báo cáo In kết quả cuộc thi không có dòng tổng riêng?
Báo cáo không có dòng tổng riêng. Dòng tổng và số dư được hiển thị theo chứng từ đang chọn.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Nhân sự & Lương](../menus/nhan_su_luong.md)
