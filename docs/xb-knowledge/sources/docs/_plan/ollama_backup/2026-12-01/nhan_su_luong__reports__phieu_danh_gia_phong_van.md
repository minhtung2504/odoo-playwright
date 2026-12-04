---
title: PHIẾU ĐÁNH GIÁ PHỎNG VẤN
linh_vuc: Nhân sự & Lương
loai: bao_cao
bao_cao: -
report_id: cc1_hcm_recruitment_survey:action_report_recruiment_assess_applicant
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# PHIẾU ĐÁNH GIÁ PHỎNG VẤN

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo PHIẾU ĐÁNH GIÁ PHỎNG VẤN được sử dụng để ghi lại kết quả đánh giá ứng viên sau quá trình phỏng vấn. Bộ phận Nhân sự sử dụng báo cáo này để lưu trữ đánh giá chi tiết cho từng ứng viên dựa trên các tiêu chí đánh giá cụ thể. Dữ liệu được lấy từ các chứng từ đánh giá ứng viên trong hệ thống.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu phieu_danh_gia_phong_van.odt (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
*   In từ mẫu Kết quả khảo sát.
*   Vòng lặp `line in data['result_list']` sinh ra các dòng cho bảng tại Sheet Table3.
*   Điều kiện `line[0]`, `not line[0]`, và các chỉ số từ `data['conclusion_data']` được sử dụng để ẩn/hiện hoặc xử lý dữ liệu trong mẫu.
*   Dòng con trong `result_list` được lọc dựa trên các giá trị tại chỉ số `line[1]` đến `line[7]`.

Bảng cột theo vòng lặp

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | YẾU TỐ ĐÁI GIÁ | `line[1] or ''` |

Mọi ô có biểu thức

| Vị trí | Biểu thức |
|---|---|
| Table2/1/3 | `data._object_.assess_applicant_id.partner_name or ''` |
| Table2/1/6 | `data._object_.assess_applicant_id.job_id.name or ''` |
| Table2/2/3 | `data._object_.assess_applicant_id.department_id.name or ''` |
| Table2/2/6 | `data._tools_.format_date(data._object_.create_date or '')` |
| Table2/3/3 | `data._object_.partner_id.name or ''` |
| Table2/3/6 | `data._object_.partner_id.employee_ids and data._object_.partner_id.employee_ids[0].job_id.name or ''` |
| Table3/5/1 | `line[1] or ''` |
| Table3/8/1 | `line[1] or ''` |
| Table3/8/2 | `line[2] or ''` |
| Table3/8/3 | `line[3] or ''` |
| Table3/8/5 | `line[4] or ''` |
| Table3/8/7 | `line[5] or ''` |
| Table3/8/9 | `line[6] or ''` |
| Table3/8/11 | `line[7] or ''` |
| Table4/1/1 | `data['other_comment_response_data'] or ''` |
| Table4/17/2 | `data['reason_reject_response_data'] or ''` |
| Table4/20/1 | `data._object_.partner_id.name or '' ; data._tools_.format_date(data._object_.create_date or '')` |

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bao gồm các hàng tiêu đề và các ô gộp chứa thông tin tĩnh:
- PHIẾU ĐÁNH GIÁ PHỎNG VẤN
- Số hiệu: CC1-HR-01.F5
- Ngày hiệu lực
- Lần ban hành: 02
- Tên ứng viên
- Vị trí dự tuyển
- Bộ phận
- Ngày phỏng vấn
- Tên người phỏng vấn
- Chức vụ

#### Phần thân
Phần thân báo cáo hiển thị danh sách các yếu tố đánh giá dựa trên dữ liệu từ `result_list`.
- Số cột: 1
- Nhóm tiêu đề gộp: YẾU TỐ ĐÁNH GIÁ

Các dòng hiển thị theo thứ tự chứng từ được chọn.

#### Phần cuối
Báo cáo bao gồm các thông tin kết luận và nhận xét:
- NHẬN XÉT
- KẾT LUẬN
- Các lựa chọn trạng thái: Đạt, Tuyển dụng, Không đạt, Chuyển vị trí khác, Xem xét sau.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| YẾU TỐ ĐÁNH GIÁ | - | `line[1] or ''` | Cho biết yếu tố đánh giá. | Lấy từ dòng dữ liệu trong danh sách kết quả. | Yếu tố đánh giá (line[1]) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo PHIẾU ĐÁNH GIÁ PHỎNG VẤN hiển thị kết quả đánh giá nhân sự dựa trên các yếu tố đã thiết lập.

#### Bộ lọc báo cáo
Báo cáo hỗ trợ các bộ lọc sau:
- Thời gian: Lọc dữ liệu theo khoảng thời gian phát sinh hoặc thực hiện đánh giá.
- Nhân viên: Lọc kết quả theo từng nhân viên cụ thể.
- Yếu tố đánh giá: Lọc theo các tiêu chí đánh giá khác nhau.

Các bộ lọc này ảnh hưởng đến:
- Đầu kỳ: Không thay đổi.
- Dòng phát sinh: Lọc các dòng dữ liệu thuộc phạm vi thời gian và nhân viên được chọn.
- Dòng tổng: Tính toán lại tổng dựa trên các dòng phát sinh sau khi lọc.
- Cuối kỳ: Không thay đổi.
- Cột hiển thị: Không thay đổi.

#### So sánh các hình thức xuất báo cáo
- Xem trực tiếp trên màn hình: Hiển thị đầy đủ các cột và hàng trong giao diện web.
- In PDF: Định dạng chuẩn để in ấn, hiển thị các cột theo thứ tự ưu tiên của mẫu in.
- Xuất Excel: Xuất dữ liệu thô và định dạng bảng tính, hỗ trợ tính toán tiếp trên Excel.

#### Bảng cột


#### Ví dụ số liệu minh họa
Ví dụ số liệu minh họa cho báo cáo:

| YẾU TỐ ĐÁNH GIÁ |
|---|
| Kỹ năng chuyên môn |
| Thái độ làm việc |
| Khả năng lãnh đạo |

Kiểm tra phép tính:
- Số dòng hiển thị = 3 (Số dòng thực tế trong bảng)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột YẾU TỐ ĐÁNH GIÁ lấy từ đâu?
Lấy từ dòng dữ liệu trong danh sách kết quả. Nguồn: Yếu tố đánh giá (line[1]). Xem mục 7.

#### Vì sao báo cáo không có bộ lọc?
Báo cáo in theo chứng từ đang chọn.

#### Vì sao báo cáo không có dòng tổng riêng?
Hệ thống không thiết lập dòng tổng riêng cho báo cáo này.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Nhân sự & Lương](../menus/nhan_su_luong.md)
