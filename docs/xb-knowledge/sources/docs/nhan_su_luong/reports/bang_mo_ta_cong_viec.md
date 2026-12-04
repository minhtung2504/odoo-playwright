---
title: Bảng mô tả công việc
linh_vuc: Nhân sự & Lương
loai: bao_cao
bao_cao: -
report_id: cc1_hcm_recruitment:action_print_bang_mo_ta_cong_viec
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Bảng mô tả công việc

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.
> Phiên bản: hệ thống đang cài 17.0.7.10.38, source đọc được 17.0.7.10.37; số liệu và cảnh báo có thể khác, cần đối chiếu source mới.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Bảng mô tả công việc được sử dụng để liệt kê chi tiết các nhiệm vụ và yêu cầu công việc của từng vị trí trong công ty. Nhân sự và quản lý trực tiếp sử dụng báo cáo này để làm cơ sở đánh giá năng lực và định hướng phát triển cho nhân viên. Dữ liệu báo cáo được lấy từ các yêu cầu tuyển dụng và thông tin vị trí công việc trong hệ thống.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: Word (.docx). Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu 002_CC1_MO_TA_CONG_VIEC.odt (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Mẫu in Bảng mô tả công việc được thiết lập với các đặc điểm sau:
- In từ mẫu Yêu cầu tuyển dụng.
- Vòng lặp sinh dòng dựa trên dữ liệu của yêu cầu tuyển dụng được chọn.
- Các dòng con được lọc dựa trên các khóa `company` và `hr_department_legal_name` [?].

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Phần đầu của báo cáo bao gồm các hàng tiêu đề và các ô gộp để định danh thông tin chung của vị trí công việc. Các thông tin hiển thị gồm:
- Chức danh
- Cấp bậc
- Phòng/ ban
- Địa điểm làm việc
- Báo cáo trực tiếp cho
- Báo cáo chức năng cho

Phần thân của báo cáo hiển thị các nội dung chi tiết về công việc, bao gồm:
- Nhiệm vụ 1:, Nhiệm vụ 2:, Nhiệm vụ 3:, ...
- Chi tiết công việc
- Tỉ trọng
- 1., 2., 3., 4.
- Nội bộ (Các phòng ban nội bộ trong công ty?):
- Bên ngoài (Các đối tác bên ngoài, Các sở ban ngành?):
- Người lập:
- --------------------------------------------
- Ký Tên:Ngày:
- ------------------------------------------------------
- Phê duyệt của Trưởng Phòng ban:
- --------------------------------------------
- Ký Tên:Ngày:
- ------------------------------------------------------
- Xác nhận của Nhân viên:
- ------------------------------------------------------
- NHIỆM VỤ CHÍNH
- CHI TIẾT CÔNG VIỆC
- MỐI QUAN HỆ TRONG CÔNG VIỆC
- YÊU CẦU:
- Kiến thức
- Kinh nghiệm
- Kỹ năng chuyên môn
- Kỹ năng mềm
- Yêu cầu khác (nếu có)

Phần cuối của báo cáo không có dòng tổng.

Thứ tự các dòng được sắp xếp theo thứ tự chứng từ được chọn.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Chức danh | - | `data._object_.job_id.name or ''` | Cho biết chức danh của vị trí công việc. | Lấy từ trường Chức danh (job_id.name). | Chức danh (job_id.name) | [Code] |
| Cấp bậc | - | `data._object_.level_id.name or ''` | Cho biết cấp bậc của vị trí công việc. | Lấy từ trường Cấp bậc (level_id.name). | Cấp bậc (level_id.name) | [Code] |
| Phòng/ ban | - | `data._object_.department_id.name or ''` | Cho biết phòng ban của vị trí công việc. | Lấy từ trường Phòng/ ban (department_id.name). | Phòng/ ban (department_id.name) | [Code] |
| Địa điểm làm việc | - | `data._object_.work_location_id.name or ''` | Cho biết địa điểm làm việc của vị trí công việc. | Lấy từ trường Địa điểm làm việc (work_location_id.name). | Địa điểm làm việc (work_location_id.name) | [Code] |
| Báo cáo trực tiếp cho | - | `data._object_.report_for_user_id.name or ''` | Cột cho biết người quản lý trực tiếp của vị trí công việc. | Lấy từ trường tên của người quản lý trực tiếp (report_for_user_id.name). | Tên người quản lý trực tiếp (report_for_user_id.name) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Báo cáo này được sử dụng để in bảng mô tả công việc cho các vị trí tuyển dụng. Hệ thống hỗ trợ xuất báo cáo dưới định dạng Word (DOCX).

#### Cách thức xem báo cáo
Người dùng có thể xem báo cáo trực tiếp trên màn hình hoặc xuất file để in ấn.

#### Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

#### Bảng cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
|---|---|---|---|---|---|
| Chức danh | `Job Name` | `job_id.name` | Tên chức danh của công việc | Lấy từ tên của công việc | Tên của công việc (`job_id.name`) |
| Cấp bậc | `Level Name` | `level_id.name` | Cấp bậc của công việc | Lấy từ tên của cấp bậc | Tên của cấp bậc (`level_id.name`) |
| Phòng/ ban | `Department Name` | `department_id.name` | Phòng ban quản lý công việc | Lấy từ tên của phòng ban | Tên của phòng ban (`department_id.name`) |
| Địa điểm làm việc | `Work Location Name` | `work_location_id.name` | Địa điểm làm việc của công việc | Lấy từ tên của địa điểm làm việc | Tên của địa điểm làm việc (`work_location_id.name`) |
| Báo cáo trực tiếp cho | `Report For User Name` | `report_for_user_id.name` | Người quản lý trực tiếp | Lấy từ tên của người quản lý trực tiếp | Tên của người quản lý trực tiếp (`report_for_user_id.name`) |
| Nhiệm vụ 1: | `Task 1` | - | Nội dung nhiệm vụ 1 | - | - |
| Nhiệm vụ 2: | `Task 2` | - | Nội dung nhiệm vụ 2 | - | - |
| Nhiệm vụ 3: | `Task 3` | - | Nội dung nhiệm vụ 3 | - | - |
| Chi tiết công việc | `Job Details` | - | Mô tả chi tiết công việc | - | - |
| Tỉ trọng | `Weight` | - | Tỉ trọng của nhiệm vụ | - | - |
| 1. | `1.` | - | Số thứ tự 1 | - | - |
| 2. | `2.` | - | Số thứ tự 2 | - | - |
| 3. | `3.` | - | Số thứ tự 3 | - | - |
| 4. | `4.` | - | Số thứ tự 4 | - | - |
| Nội bộ (Các phòng ban nội bộ trong công ty?): | `Internal` | - | Các công việc nội bộ | - | - |
| Bên ngoài (Các đối tác bên ngoài/ Các sở ban ngành?): | `External` | - | Các công việc bên ngoài | - | - |
| Người lập: | `Created By` | - | Người lập báo cáo | - | - |
| -------------------------------------------- | `---` | - | Đường kẻ phân cách | - | - |
| Ký Tên:Ngày: | `Signature Date` | - | Ngày ký tên | - | - |
| -------------------------------------- | `---` | - | Đường kẻ phân cách | - | - |
| Phê duyệt của Trưởng Phòng ban: | `Department Manager Approval` | - | Ý kiến phê duyệt của Trưởng phòng | - | - |
| -------------------------------------------- | `---` | - | Đường kẻ phân cách | - | - |
| Ký Tên:Ngày: | `Signature Date` | - | Ngày ký tên | - | - |
| -------------------------------------- | `---` | - | Đường kẻ phân cách | - | - |
| Xác nhận của Nhân viên: | `Employee Confirmation` | - | Xác nhận của nhân viên | - | - |
| -------------------------------------------- | `---` | - | Đường kẻ phân cách | - | - |
| Ký Tên:Ngày: | `Signature Date` | - | Ngày ký tên | - | - |
| -------------------------------------- | `---` | - | Đường kẻ phân cách | - | - |
| NHIỆM VỤ CHÍNH | `Main Tasks` | - | Danh sách nhiệm vụ chính | - | - |
| CHI TIẾT CÔNG VIỆC | `Job Details` | - | Mô tả chi tiết công việc | - | - |
| MỐI QUAN HỆ TRONG CÔNG VIỆC | `Work Relationships` | - | Các mối quan hệ công việc | - | - |
| YÊU CẦU: | `Requirements` | - | Các yêu cầu công việc | - | - |
| Kiến thức | `Knowledge` | - | Kiến thức cần thiết | - | - |
| Kinh nghiệm | `Experience` | - | Kinh nghiệm yêu cầu | - | - |
| Kỹ năng chuyên môn | `Professional Skills` | - | Kỹ năng chuyên môn | - | - |
| Kỹ năng mềm | `Soft Skills` | - | Kỹ năng mềm | - | - |
| Yêu cầu khác (nếu có) | `Other Requirements` | - | Các yêu cầu khác | - | - |

## 9. Ví dụ
Báo cáo Bảng mô tả công việc hiển thị thông tin chi tiết về chức danh, cấp bậc, phòng ban và địa điểm làm việc của các vị trí công việc.

#### Bộ lọc
*   Đầu kỳ: Không có dữ kiện về bộ lọc đầu kỳ [?].
*   Dòng phát sinh: Không có dữ kiện về bộ lọc dòng phát sinh [?].
*   Dòng tổng: Không có dữ kiện về bộ lọc dòng tổng [?].
*   Cuối kỳ: Không có dữ kiện về bộ lọc cuối kỳ [?].
*   Cột hiển thị: Không có dữ kiện về bộ lọc cột hiển thị [?].

#### Cột báo cáo


#### So sánh cách xuất
*   Xem trực tiếp trên màn hình: Hiển thị các cột theo cấu hình mặc định của hệ thống.
*   In PDF: Hiển thị các cột theo cấu hình mặc định của hệ thống.
*   Xuất Excel: Hiển thị các cột theo cấu hình mặc định của hệ thống.

#### Ví dụ
Ví dụ số liệu minh họa cho báo cáo:

| Chức danh | Cấp bậc | Phòng/ ban | Địa điểm làm việc | Báo cáo trực tiếp cho |
|---|---|---|---|---|
| Nhân viên | Cấp 1 | Nhân sự | Hà Nội | Nguyễn Văn A |
| Quản lý | Cấp 2 | Kinh doanh | TP.HCM | Trần Thị B |
| Chuyên viên | Cấp 1 | Kỹ thuật | Đà Nẵng | Lê Văn C |

Phép tính kiểm tra:
Nhân viên + Cấp 1 = 2 dòng (số liệu minh họa)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột Chức danh lấy từ đâu?
Lấy từ trường Chức danh (job_id.name). Nguồn: Chức danh. Xem mục 7.

#### Cột Cấp bậc lấy từ đâu?
Lấy từ trường Cấp bậc (level_id.name). Nguồn: Cấp bậc. Xem mục 7.

#### Cột Phòng/ ban lấy từ đâu?
Lấy từ trường Phòng/ ban (department_id.name). Nguồn: Phòng/ ban. Xem mục 7.

#### Cột Địa điểm làm việc lấy từ đâu?
Lấy từ trường Địa điểm làm việc (work_location_id.name). Nguồn: Địa điểm làm việc. Xem mục 7.

#### Cột Báo cáo trực tiếp cho lấy từ đâu?
Lấy từ trường tên của người quản lý trực tiếp (report_for_user_id.name). Nguồn: Tên người quản lý trực tiếp. Xem mục 7.

#### Vì sao báo cáo không có dòng tổng?
Báo cáo này không có dòng tổng riêng.

#### Vì sao báo cáo không có số dư đầu kỳ và cuối kỳ?
Báo cáo này không có dòng tổng riêng.

#### Vì sao báo cáo không có bộ lọc?
Báo cáo in theo chứng từ đang chọn.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Nhân sự & Lương](../menus/nhan_su_luong.md)
