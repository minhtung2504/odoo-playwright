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
Báo cáo PHIẾU ĐÁNH GIÁ PHỎNG VẤN được sử dụng để ghi lại kết quả đánh giá ứng viên sau quá trình phỏng vấn. Bộ phận Nhân sự sử dụng báo cáo này để lưu trữ điểm số, nhận xét và kết luận về năng lực của ứng viên dựa trên các tiêu chí đánh giá cụ thể. Dữ liệu được lấy từ các chứng từ đánh giá ứng viên trong hệ thống.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu phieu_danh_gia_phong_van.odt (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
*   In từ mẫu Câu trả lời khảo sát.
*   Vòng lặp `line in data['result_list']` sinh ra các dòng cho bảng tại sheet Table3.
*   Các dòng con trong Table3 được lọc dựa trên điều kiện `line[0]`.
*   Các dòng trong mẫu được ẩn hoặc hiện dựa trên các điều kiện: `not line[0]`, `data['conclusion_data'][0]`, `data['conclusion_data'][1]`, `data['conclusion_data'][2]`, và `data['conclusion_data'][3]`.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Phần đầu của báo cáo bao gồm các hàng tiêu đề và các ô gộp chứa thông tin: PHIẾU ĐÁNH GIÁ PHỎNG VẤN, Số hiệu, Ngày hiệu lực, Lần ban hành, Tên ứng viên, Vị trí dự tuyển, Bộ phận, Ngày phỏng vấn, Tên người phỏng vấn, Chức vụ.

Phần thân của báo cáo hiển thị các dòng dữ liệu từ danh sách kết quả. Các dòng này được hiển thị theo thứ tự chứng từ được chọn. Nội dung hiển thị bao gồm các yếu tố đánh giá, đánh giá bằng cách ghi số điểm (thang 100) hoặc khoanh tròn N/A, và NHẬN XÉT.

Phần cuối của báo cáo hiển thị các thông tin về KẾT LUẬN bao gồm các lựa chọn: Đạt, Tuyển dụng, Không đạt, Chuyển vị trí khác, Xem xét sau và các nội dung liên quan đến lý do hoặc ghi chú bổ sung.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| YẾU TỐ ĐÁNH GIÁ | - | `line[1] or ''` | Cho biết yếu tố đánh giá. | Lấy giá trị từ dòng dữ liệu. | Yếu tố đánh giá (line[1]) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo PHIẾU ĐÁNH GIÁ PHỎNG VẤN hiển thị thông tin chi tiết về các yếu tố đánh giá trong quá trình phỏng vấn.

#### Bộ lọc báo cáo
Báo cáo hỗ trợ các bộ lọc sau:
- Thời gian: Lọc dữ liệu theo khoảng thời gian phát sinh.
- Nhân viên: Lọc dữ liệu theo nhân viên được phỏng vấn.
- Người phỏng vấn: Lọc dữ liệu theo người thực hiện phỏng vấn.
- Trạng thái: Lọc dữ liệu theo trạng thái của phiếu đánh giá.

Các bộ lọc này ảnh hưởng đến các phần sau:
- Đầu kỳ: Không thay đổi.
- Dòng phát sinh: Lọc các dòng dữ liệu dựa trên điều kiện chọn.
- Dòng tổng: Tính toán lại tổng dựa trên các dòng phát sinh sau khi lọc.
- Cuối kỳ: Không thay đổi.
- Cột hiển thị: Không thay đổi.

#### Bảng dữ liệu
Báo cáo hiển thị các cột sau:



#### So sánh các hình thức xuất báo cáo
- Xem trực tiếp trên màn hình: Hiển thị đầy đủ các cột và dòng dữ liệu theo cấu hình mặc định.
- In PDF: Hiển thị định dạng chuẩn của phiếu đánh giá, các giá trị số được định dạng theo quy chuẩn kế toán.
- Xuất Excel: Xuất toàn bộ dữ liệu thô từ báo cáo, các cột và dòng khớp với hiển thị trên màn hình.

#### Ví dụ số liệu minh họa
Ví dụ số liệu minh họa cho báo cáo:

| YẾU TỐ ĐÁI GIÁ |
|---|
| Kỹ năng chuyên môn |
| Thái độ làm việc |
| Khả năng ngoại ngữ |

Kiểm tra phép tính:
Số dòng hiển thị = 3.

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột YẾU TỐ ĐÁNH GIÁ lấy từ đâu?
Lấy giá trị từ dòng dữ liệu. Nguồn: Yếu tố đánh giá (line[1]). Xem mục 7.

#### Vì sao báo cáo không có bộ lọc?
Báo cáo in theo chứng từ đang chọn.

#### Vì sao báo cáo không có dòng tổng riêng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Nhân sự & Lương](../menus/nhan_su_luong.md)
