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
Báo cáo dùng để in kết quả cuộc thi cho bộ phận Nhân sự. Báo cáo tổng hợp thông tin từ các cuộc thi và danh sách thí sinh tham gia, lấy số liệu từ chứng từ Cuộc thi.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Báo cáo này được sử dụng để in kết quả của các cuộc thi trong hệ thống.

#### Dữ liệu được đưa vào
- In từ chứng từ Cuộc thi.
- Vòng lặp qua các bản ghi Cuộc thi để hiển thị thông tin chung.
- Vòng lặp qua các dòng trong mục Đăng ký tham gia của mỗi Cuộc thi để hiển thị chi tiết kết quả.
- Hiển thị các trường: Tên cuộc thi, Trạng thái, Mô tả, Ngày bắt đầu, Ngày kết thúc, Mã đăng ký, Tên đăng ký, Số phiếu bầu.

#### Bảng cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Tên cuộc thi | Name | `name` | Tên của cuộc thi | Lấy từ trường Tên (`name`) | Tên của cuộc thi (`name`) |
| Trạng thái | Status | `status` | Trạng thái hiện tại của cuộc thi | Lấy từ trường Trạng thái (`status`) | Trạng thái (`status`) |
| Mô tả | Description | `description` | Nội dung mô tả cuộc thi | Lấy từ trường Mô tả (`description`) | Mô tả (`description`) |
| Ngày bắt đầu | Start Date | `start_date` | Ngày bắt đầu cuộc thi | Lấy từ trường Ngày bắt đầu (`start_date`) | Ngày bắt đầu (`start_date`) |
| Ngày kết thúc | End Date | `end_date` | Ngày kết thúc cuộc thi | Lấy từ trường Ngày kết thúc (`end_date`) | Ngày kết thúc (`end_date`) |
| Mã đăng ký | Code | `code` | Mã định danh của bản đăng ký | Lấy từ trường Mã (`code`) | Mã (`code`) |
| Tên đăng ký | Name | `name` | Tên của bản đăng ký | Lấy từ trường Tên (`name`) | Tên (`name`) |
| Số phiếu bầu | Vote Count | `vote_count` | Tổng số phiếu bầu nhận được | Lấy từ trường Số phiếu bầu (`vote_count`) | Số phiếu bầu (`vote_count`) |

#### So sánh các cách xuất
- Xem trực tiếp trên màn hình: Hiển thị danh sách các cuộc thi và thông tin đăng ký tương ứng.
- In PDF: Hiển thị đầy đủ thông tin cuộc thi và danh sách đăng ký kèm theo Mã, Tên và Số phiếu bầu.
- Xuất Excel: Hiển thị đầy đủ thông tin cuộc thi và danh sách đăng ký kèm theo Mã, Tên và Số phiếu bầu.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Mức tin cậy: [UI]

### Cấu trúc báo cáo và thứ tự sắp xếp

Báo cáo In kết quả cuộc thi hiển thị thông tin chi tiết về các cuộc thi và kết quả tham gia của thí sinh.

#### Phần đầu
Tiêu đề báo cáo hiển thị tên cuộc thi, trạng thái và mô tả. Các hàng tiêu đề cột bao gồm:
- Mô tả
- Ngày bắt đầu cuộc thi
- Ngày kết thúc cuộc thi

#### Phần thân
Báo cáo hiển thị danh sách các mục tham gia dựa trên danh sách kết quả của từng cuộc thi.
- Các dòng hiển thị bao gồm:
  - Mã tham gia
  - Tên tham gia
  - Số lượt bình chọn
- Thứ tự dòng hiển thị theo thứ tự chứng từ được chọn.

Báo cáo gồm 3 cột chính:
- Người tham gia
- Mục tham gia
- Đánh giá

> **Lưu ý:** Báo cáo không hiển thị dòng tổng.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Participant | Participant | `t-field=entry.code` | Cho biết người tham gia. | Lấy từ trường Mã người tham gia (entry.code). | Mã người tham gia (entry.code) | [Code] |
| Entry | Entry | `t-field=entry.name` | Cho biết tên bài dự thi. | Lấy từ trường Tên bài dự thi (entry.name). | Tên bài dự thi (entry.name) | [Code] |
| Rating | Rating | `t-field=entry.vote_count` | Cho biết số lượt bình chọn. | Lấy từ trường Số lượt bình chọn (entry.vote_count). | Số lượt bình chọn (entry.vote_count) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Mức tin cậy: [Code]

### Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Sử dụng chức năng này để in kết quả của các bài dự thi trong cuộc thi.

#### Cách thực hiện
1. Truy cập vào danh sách các bài dự thi.
2. Chọn các bản ghi cần in.
3. Chọn hành động in kết quả cuộc thi.

#### Bảng cột


#### Ví dụ
Ví dụ số liệu minh họa cho kết quả cuộc thi.

| Participant | Entry | Rating |
|---|---|---|
| P001 | Bài viết 1 | 10 |
| P002 | Bài viết 2 | 5 |
| P003 | Bài viết 3 | 8 |

Kiểm tra: 10 + 5 + 8 = 23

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
Hệ thống không thiết lập dòng tổng riêng cho báo cáo này. [?]

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Nhân sự & Lương](../menus/nhan_su_luong.md)
