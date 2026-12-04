---
title: Bảng điều khiển kiểm toán
linh_vuc: Dự án & Thi công
loai: bao_cao
bao_cao: -
report_id: xb_project_audit_dashboard:action_audit_plan_dashboard
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Bảng điều khiển kiểm toán

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Bảng điều khiển.
- Ai mở được: theo quyền xem mục cha.
- Loại: Màn hình JS (client action).

## 1. Báo cáo dùng để làm gì
Bảng điều khiển kiểm toán được sử dụng để giám sát và quản lý tiến độ kiểm soát chất lượng trong các dự án thi công. Người quản lý dự án và bộ phận kiểm soát chất lượng sử dụng bảng này để theo dõi các chỉ số KPI, số lượng lỗi và trạng thái thực hiện kế hoạch kiểm toán. Dữ liệu được tổng hợp từ các kế hoạch kiểm toán và kết quả kiểm toán thực tế.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Bảng điều khiển | Không gắn nhóm riêng, theo quyền xem mục cha |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng màn hình JS (client action). Hệ thống không hỗ trợ xuất PDF hoặc Excel cho báo cáo này.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc | Mặc định | Hệ thống lọc thế nào | Ảnh hưởng |
| :--- | :--- | :--- | :--- |
| Năm | Năm hiện tại | Lấy danh sách các năm có kế hoạch kiểm toán (bao gồm cả năm hiện tại và năm được chọn) để hiển thị trên bộ lọc. | Lọc dữ liệu kế hoạch kiểm toán trong khoảng từ ngày 01/01 đến 31/12 của năm được chọn. |
| Từ ngày | - | Chưa xác định [?] | Chưa xác định [?] |
| Đến ngày | - | Chưa xác định [?] | Chưa xác định [?] |
| Loại dự án | - | Chưa xác định [?] | Chưa xác định [?] |
| Mã dự án | - | Chưa xác định [?] | Chưa xác định [?] |
| Dự án | - | Chưa xác định [?] | Chưa xác định [?] |
| Phạm vi kiểm tra | - | Chưa xác định [?] | Chưa xác định [?] |
| Thành phần | - | Chưa xác định [?] | Chưa xác định [?] |
| Người tạo | - | Chưa xác định [?] | Chưa xác định [?] |
| Người duyệt | - | Chưa xác định [?] | Chưa xác định [?] |
| Trạng thái | - | Chưa xác định [?] | Chưa xác định [?] |

### 4.1 Tổ hợp bộ lọc dễ nhầm
*   Chọn Năm nhưng không chọn Từ ngày/Đến ngày: Hệ thống sẽ lọc dữ liệu kế hoạch kiểm toán trong khoảng từ ngày 01/01 đến 31/12 của năm được chọn. Để tránh lấy dư dữ liệu ngoài ý muốn, cần kết hợp với các điều kiện về ngày cụ thể nếu chỉ muốn xem một giai đoạn ngắn trong năm.
*   Lọc theo Năm khi dữ liệu có trùng lặp giữa các năm: Do hệ thống lấy danh sách các năm có kế hoạch kiểm toán để hiển thị trên bộ lọc, việc chỉ chọn Năm có thể bao gồm cả các kế hoạch của năm hiện tại và năm được chọn. Cần kiểm tra thêm các trường thông tin khác để đảm bảo độ chính xác của dữ liệu.
*   Lọc Năm mà không có điều kiện loại trừ khác: Hệ thống lọc dữ liệu kế hoạch kiểm toán dựa trên năm được chọn nhưng các trường như Loại dự án, Mã dự án hoặc Phạm vi kiểm tra chưa được xác định [?]. Cần lưu ý kiểm tra các trường này để thu hẹp phạm vi kết quả.

## 5. Dữ liệu nào được đưa vào
Dữ liệu của Bảng điều khiển kiểm toán được tổng hợp từ các thông tin sau:

*   Dữ liệu được lấy từ các bản kế hoạch kiểm toán (`project.audit.plan`) và các bản ghi kiểm toán (`project.audit`).
*   Các bản kế hoạch kiểm toán được lọc theo năm dựa trên trường Ngày bắt đầu (`start_date`), đồng thời áp dụng bộ lọc công ty từ cấu hình hệ thống.
*   Các bản ghi kiểm toán được lọc theo năm và các điều kiện tìm kiếm văn bản (nếu có).
*   Dữ liệu hiển thị bao gồm tổng số lượng bản kế hoạch, thống kê theo loại dự án, và danh sách chi tiết các bản kế hoạch/kiểm toán dựa trên phân trang.
*   Các bản ghi không thuộc công ty được chọn hoặc không nằm trong khoảng thời gian của năm được chọn sẽ bị loại bỏ khỏi kết quả hiển thị.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Bảng điều khiển kiểm toán hiển thị các thông tin tổng quát về kế hoạch và kết quả kiểm toán dự án. Báo cáo được chia thành các khối dữ liệu chính bao gồm:

*   Kế hoạch kiểm toán: Hiển thị danh sách các kế hoạch kiểm toán theo tháng, bao gồm các thông tin về loại dự án, mã dự án, tên dự án, phạm vi kiểm tra và thành phần thực hiện.
*   Kết quả kiểm toán: Hiển thị danh sách các biên bản kiểm toán, hình ảnh và trạng thái NCR/CAR.
*   Biểu đồ và chỉ số: Bao gồm biểu đồ tròn về nhóm lỗi, biểu đồ cột chồng về loại lỗi và các chỉ số KPI về NCR.

Thứ tự sắp xếp của các dòng dữ liệu trong báo cáo được quy định như sau:
*   Kế hoạch kiểm toán: Sắp xếp theo thứ tự thời gian từ ngày bắt đầu và ngày kết thúc.
*   Kết quả kiểm toán: Sắp xếp theo thứ tự thời gian từ ngày bắt đầu và ngày kết thúc.

Các dòng tổng được hiển thị tại:
*   Tổng số lượng: Nằm trong khối Kế hoạch kiểm toán để tổng hợp số lượng theo loại lỗi.
*   Tổng số bản ghi: Nằm trong khối Kết quả kiểm toán để tổng hợp số lượng bản ghi kiểm toán.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| No. | No. | - | Số thứ tự của dòng trong báo cáo. | Lấy giá trị từ biến row_index cộng 1. | Số thứ tự (row_index) | [Code] |
| Tên dự án | Tên dự án | - | Tên của dự án kiểm toán. | Lấy từ trường project_name. | Tên dự án (project_name) | [Code] |
| Tổng | Tổng | - | Tổng số lượng hoặc giá trị tổng của dự án. | Tính dựa trên giá trị delta của trạng thái. | Tổng (state.delta) | [Code] |
| Nhóm lỗi | Nhóm lỗi | - | Phân loại nhóm lỗi của dự án. | Lấy từ trường type của đối tượng bt. | Nhóm lỗi (bt.type) | [Code] |
| Số lượng | Số lượng | - | Số lượng tương ứng với nhóm lỗi. | Lấy từ trường count của đối tượng bt. | Số lượng (bt.count) | [Code] |
| Từ ngày | Từ ngày | - | Thời điểm bắt đầu của kế hoạch kiểm toán. | Lấy từ trường ngày bắt đầu của kế hoạch. | Ngày bắt đầu (row.start_date) | [Code] |
| Đến ngày | Đến ngày | - | [?] | Lấy từ trường ngày kết thúc của kế hoạch. | Ngày kết thúc (row.end_date) | [Code] |
| Loại dự án | Loại dự án | - | Phân loại của dự án. | Lấy từ trường loại dự án. | Loại dự án (row.project_type) | [Code] |
| Mã dự án | Mã dự án | - | Mã định danh của dự án. | Lấy từ trường mã dự án. | Mã dự án (row.project_code) | [Code] |
| Dự án | Dự án | - | Tên của dự án. | Lấy từ trường tên dự án. | Dự án (row.project_name) | [Code] |
| Phạm vi kiểm tra | Phạm vi kiểm tra | - | Cho biết phạm vi kiểm tra của kế hoạch kiểm toán. | Lấy từ trường scope của bản ghi. | Phạm vi kiểm tra (scope) | [Code] |
| Thành phần | Thành phần | - | Cho biết thành phần kiểm tra. | Lấy từ trường team của bản ghi. | Thành phần (team) | [Code] |
| Người tạo | Người tạo | - | Cho biết người tạo kế hoạch kiểm toán. | Lấy từ trường creator của bản ghi. | Người tạo (creator) | [Code] |
| Người duyệt | Người duyệt | - | Cho biết người duyệt kế hoạch kiểm toán. | Lấy từ trường approver của bản ghi. | Người duyệt (approver) | [Code] |
| Trạng thái | Trạng thái | - | Cho biết trạng thái của kế hoạch kiểm toán. | Lấy từ trường status_label của bản ghi. | Trạng thái (status_label) | [Code] |
| Biên bản | Biên bản | - | Số lượng biên bản được lập. | Lấy từ trường count của đối tượng biên bản. | Số lượng biên bản (bt.count) | [Code] |
| Hình ảnh | Hình ảnh | - | Số lượng hình ảnh đính kèm. | Lấy từ trường count của đối tượng hình ảnh. | Số lượng hình ảnh (p) | [Code] |
| NCR | NCR | - | Tổng số lượng lỗi không phù hợp. | Lấy từ trường total của đối tượng NCR. | Tổng số lượng NCR (state.ncr.total) | [Code] |
| CAR | CAR | - | Tổng số lượng yêu cầu khắc phục. | Lấy từ trường total của đối tượng CAR. | Tổng số lượng CAR (state.audits.total) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| No. | Tên dự án | Tổng | Nhóm lỗi | Số lượng | Từ ngày | Đến ngày | Loại dự án | Mã dự án | Dự án | Phạm vi kiểm tra | Thành phần | Người tạo | Người duyệt | Trạng thái | Biên bản | Hình ảnh | NCR | CAR |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Dự án A | 10 | Phần cứng | 5 | 01/01/2024 | 10/01/2024 | Xây dựng | DA001 | Dự án A | Nội bộ | Đội A | Nguyễn Văn A | Trần Văn B | Đã hoàn thành | 2 | 10 | 5 | 3 |
| 2 | Dự án B | 20 | Phần mềm | 12 | 05/01/2024 | 15/01/2024 | Bảo trì | DA002 | Dự án B | Bên ngoài | Đội B | Lê Văn C | Hoàng Văn D | Đang xử lý | 4 | 15 | 8 | 2 |
| 3 | Dự án C | 15 | Quy trình | 15 | 10/01/2024 | 20/01/2024 | Xây dựng | DA003 | Dự án C | Nội bộ | Đội C | Phạm Văn E | Trần Văn B | Đã hoàn thành | 3 | 5 | 10 | 5 |

Phép tính kiểm tra:
Số lượng (5) + NCR (5) = Tổng (10)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Bảng điều khiển | Không gắn nhóm riêng, theo quyền xem mục cha |

## 12. Hỏi đáp
#### Cột No. lấy từ đâu?
Lấy giá trị từ biến row_index cộng 1. Nguồn: Số thứ tự. Xem mục 7.

#### Cột Tên dự án lấy từ đâu?
Lấy từ trường project_name. Nguồn: Tên dự án. Xem mục 7.

#### Cột Tổng lấy từ đâu?
Tính dựa trên giá trị delta của trạng thái. Nguồn: Tổng. Xem mục 7.

#### Cột Nhóm lỗi lấy từ đâu?
Lấy từ trường type của đối tượng bt. Nguồn: Nhóm lỗi. Xem mục 7.

#### Cột Số lượng lấy từ đâu?
Lấy từ trường count của đối tượng bt. Nguồn: Số lượng. Xem mục 7.

#### Vì sao báo cáo thiếu dòng khi chỉ chọn Năm?
Hệ thống lọc dữ liệu kế hoạch kiểm toán trong khoảng từ ngày 01/01 đến 31/12 của năm được chọn. Việc chỉ chọn Năm có thể bao gồm cả các kế hoạch của năm hiện tại và năm được chọn.

#### Vì sao số liệu báo cáo có thể chứa dữ liệu trùng lặp giữa các năm?
Do hệ thống lấy danh sách các năm có kế hoạch kiểm toán để hiển thị trên bộ lọc, việc chỉ chọn Năm có thể bao lặp các kế hoạch của năm hiện tại và năm được chọn.

#### Vì sao báo cáo thiếu điều kiện lọc theo Loại dự án hoặc Mã dự án?
Các trường như Loại dự án, Mã dự án hoặc Phạm vi kiểm tra chưa được xác định [?].

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Dự án & Thi công](../menus/du_an_thi_cong.md)
