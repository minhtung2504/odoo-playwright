---
title: Báo cáo danh sách công văn
linh_vuc: Hệ thống & CNTT
loai: bao_cao
bao_cao: -
report_id: cc1_document:action_report_office_documentary_list
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Báo cáo danh sách công văn

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo danh sách công văn được sử dụng để quản lý và theo dõi toàn bộ danh mục công văn đến và đi trong hệ thống. Bộ phận hành chính và quản trị sử dụng báo cáo này để kiểm soát tiến độ xử lý, nội dung tóm tắt và người phụ trách của từng công văn. Dữ liệu báo cáo được lấy từ các chứng từ công văn trong hệ thống.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: [?]. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Báo cáo danh sách công văn được trích xuất từ các chứng từ công văn.
Mỗi chứng từ công văn được chọn sẽ sinh ra một dòng trong báo cáo.
Dòng con thuộc cột Tình trạng chỉ hiển thị khi có dữ liệu tại trường trạng thái của công việc liên quan.
Dòng con thuộc cột Phụ trách hiển thị tên người dùng, người hỗ trợ, người tạo hoặc người nhận báo cáo tùy thuộc vào cấu hình của công việc liên quan.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo gồm 7 cột với các nhóm tiêu đề gộp như sau:
- Số CV đến Ngày nhận (Số CV, Ngày nhận)
- Số phát hành Ngày phát hành (Số phát hành, Ngày phát hành, Người gửi)
- Trích yếu
- Tóm tắt nội dung
- Phụ trách (Người dùng, Người hỗ trợ, Người tạo, Người nhận báo cáo)
- Tình trạng (Trạng thái, Ngày kết thúc)

Phần đầu của báo cáo bao gồm các hàng tiêu đề cột và các ô gộp tương ứng với cấu trúc trên.

Phần thân báo cáo hiển thị danh sách các công văn dựa trên thứ tự chứng từ được chọn. Mỗi dòng hiển thị các thông tin:
- Số nội bộ
- Ngày nhận
- Mã công văn
- Ngày phát hành
- Người gửi
- Tên công văn
- Nội dung
- Tên người dùng
- Tên người hỗ trợ
- Tên người tạo
- Tên người nhận báo cáo
- Tên trạng thái (nếu có)
- Ngày kết thúc (nếu có)

Báo cáo không có dòng tổng.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| # | # | `t-out=acc` | Số thứ tự của dòng trong báo cáo. | Tăng dần từ 1. | Số thứ tự (acc) | [Code] |
| Số CV đến Ngày nhận | Số CV đến Ngày nhận | `t-out=o.internal_code ; t-out=o.receipt_date and o.receipt_date.strftime('%d/%m/%Y') or ''` | Số và ngày nhận của công văn đến. | Lấy mã nội bộ (internal_code) và ngày nhận (receipt_date) định dạng DD/MM/YYYY. | Số CV đến Ngày nhận (internal_code, receipt_date) | [Code] |
| Số phát hành Ngày phát hành | Số phát hành Ngày phát hành | `t-out=o.code ; t-out=o.date_issued and o.date_issued.strftime('%d/%m/%Y') or '' ; t-out=o.sender_id and o.sender_id.name` | Số và ngày phát hành của công văn. | Lấy mã (code), ngày phát hành (date_issued) định dạng DD/MM/YYYY và tên người gửi (sender_id.name). | Số phát hành Ngày phát hành (code, date_issued, sender_id.name) | [Code] |
| Trích yếu | Trích yếu | `t-out=o.name or ''` | Nội dung tóm tắt của công văn. | Lấy tên (name). | Trích yếu (name) | [Code] |
| Tóm tắt nội dung | Tóm tắt nội dung | `t-out=o.content or ''` | Cột cho biết nội dung tóm tắt của công văn. | Lấy từ trường Nội dung (content). | Nội dung tóm tắt (content) | [Code] |
| Phụ trách | Phụ trách | `t-out=t_user.name ; t-out=t_supporter.name ; t-out=task.creator_id.name ; t-out=t_report_to.name` | Người phụ trách công văn | Lấy từ tên người dùng của các trường Phụ trách, Người hỗ trợ, Người tạo, hoặc Người báo cáo. | Tên người dùng trong các trường (Phụ trách, Người hỗ trợ, Người tạo, Người báo cáo) | [Code] |
| Tình trạng | Tình trạng | `t-out=task.stage_id.name ; t-out=task.date_end.strftime('%d/%m/%Y') or ''` | [?] | Lấy từ trường Tên giai đoạn (stage_id.name) và Ngày kết thúc (date_end) định dạng ngày/tháng/năm. | Tình trạng và ngày kết thúc (stage_id.name, date_end) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| # | Số CV đến Ngày nhận | Số phát hành Ngày phát hành | Trích yếu | Tóm tắt nội dung | Phụ trách | Tình trạng |
|---|---|---|---|---|---|---|
| 1 | CV001 15/03/2024 | CV001 16/03/2024 | Đề nghị cấp phép | Nội dung chi tiết 1 | Nguyễn Văn A | Giai đoạn 1 20/03/2024 |
| 2 | CV002 17/03/2024 | CV002 18/03/2024 | Báo cáo định kỳ | Nội dung chi tiết 2 | Trần Thị B | Giai đoạn 2 21/03/2024 |
| 3 | CV003 19/03/2024 | CV003 20/03/2024 | Đơn xin nghỉ | Nội dung chi tiết 3 | Lê Văn C | Giai đoạn 3 22/03/2024 |

Phép tính kiểm tra:
1 + 1 = 2 (Số thứ tự tăng dần)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột # lấy từ đâu?
Tăng dần từ 1. Nguồn: Số thứ tự (acc). Xem mục 7.

#### Cột Số CV đến Ngày nhận lấy từ đâu?
Lấy mã nội bộ (internal_code) và ngày nhận (receipt_date) định dạng DD/MM/YYYY. Nguồn: Số CV đến Ngày nhận. Xem mục 7.

#### Cột Số phát hành Ngày phát hành lấy từ đâu?
Lấy mã (code), ngày phát hành (date_issued) định dạng DD/MM/YYYY và tên người gửi (sender_id.name). Nguồn: Số phát hành Ngày phát hành. Xem mục 7.

#### Cột Trích yếu lấy từ đâu?
Lấy tên (name). Nguồn: Trích yếu (name). Xem mục 7.

#### Cột Tóm tắt nội dung lấy từ đâu?
Lấy từ trường Nội dung (content). Nguồn: Nội dung tóm tắt (content). Xem mục 7.

#### Vì sao báo cáo không có dòng tổng?
Báo cáo không có dòng tổng riêng vì hệ thống không thiết lập dòng tổng cho báo cáo này.

#### Vì sao báo cáo thiếu dòng?
Báo cáo hiển thị theo chứng từ đang chọn vì không có bộ lọc.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Hệ thống & CNTT](../menus/he_thong_cntt.md)
