---
title: Phiếu ứng tuyển nội bộ
linh_vuc: Nhân sự & Lương
loai: bao_cao
bao_cao: -
report_id: cc1_hcm_recruitment:action_print_phieu_ung_tuyen_noi_bo
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Phiếu ứng tuyển nội bộ

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.
> Phiên bản: hệ thống đang cài 17.0.7.10.38, source đọc được 17.0.7.10.37; số liệu và cảnh báo có thể khác, cần đối chiếu source mới.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Phiếu ứng tuyển nội bộ được sử dụng để tổng hợp thông tin ứng tuyển của nhân viên trong nội bộ doanh nghiệp. Bộ phận Nhân sự sử dụng báo cáo này để xem xét năng lực, kinh nghiệm và các đánh giá liên quan đến việc đề bạt hoặc thuyên chuyển nội bộ. Dữ liệu được trích xuất từ các chứng từ ứng tuyển nội bộ.

### Bảng cột

| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
|---|---|---|---|---|---|
| Công việc | - | `name` | Tên công việc | Lấy từ trường tên của dòng kinh nghiệm | Tên của dòng kinh nghiệm (`resume_line_experience_ids.name`) |
| Nơi làm việc | - | `description` | Mô tả nơi làm việc | Lấy từ trường mô tả của dòng kinh nghiệm | Mô tả của dòng kinh nghiệm (`resume_line_experience_ids.description`) |
| Từ ngày | - | `date_start` | Ngày bắt đầu làm việc | Lấy từ trường ngày bắt đầu của dòng kinh nghiệm | Ngày bắt đầu của dòng kinh nghiệm (`resume_line_experience_ids.date_start`) |
| Đến ngày | - | `date_end` | Ngày kết thúc làm việc | Lấy từ trường ngày kết thúc của dòng kinh nghiệm | Ngày kết thúc của dòng kinh nghiệm (`resume_line_experience_ids.date_end`) |
| Bằng cấp | - | `description` | Tên bằng cấp | Lấy từ trường mô tả của dòng giáo dục | Mô tả của dòng giáo dục (`resume_line_education_ids.description`) |
| Chuyên ngành | - | `major_id` | Tên chuyên ngành | Lấy từ tên của trường chuyên ngành | Tên của trường chuyên ngành (`resume_line_education_ids.major_id.name`) |
| Tên trường/Đơn vị Đào tạo | - | `name` | Tên trường | Lấy từ trường tên của dòng giáo dục | Tên của dòng giáo dục (`resume_line_education_ids.name`) |
| Thời gian | - | `date_start` | Thời gian đào tạo | Lấy từ trường ngày bắt đầu của dòng giáo dục | Ngày bắt đầu của dòng giáo dục (`resume_line_education_ids.date_start`) |
| CÁC KHÓA ĐÀO TẠO ĐÃ THAM GIA | - | `name` | Tên khóa đào tạo | Lấy từ trường tên của dòng chứng chỉ | Tên của dòng chứng chỉ (`resume_line_certificate_ids.name`) |
| Năm đào tạo | - | `date_start` | Năm đào tạo | Lấy từ trường ngày bắt đầu của dòng chứng chỉ và định dạng năm | Ngày bắt đầu của dòng chứng chỉ (`resume_line_certificate_ids.date_start`) |
| Đơn vị Đào tạo | - | `description` | Mô tả đơn vị đào tạo | Lấy từ trường mô tả của dòng chứng chỉ | Mô tả của dòng chứng chỉ (`resume_line_certificate_ids.description`) |
| Vị trí ứng tuyển | - | `job_id.name` | Tên vị trí ứng tuyển | Lấy từ tên của vị trí ứng tuyển | Tên của vị trí ứng tuyển (`job_id.name`) |
| Họ và Tên | - | `emp_id.name` | Tên nhân viên | Lấy từ tên của nhân viên | Tên của nhân viên (`emp_id.name`) |
| Mã số nhân viên | - | `emp_id.code` | Mã số nhân viên | Lấy từ mã của nhân viên | Mã của nhân viên (`emp_id.code`) |
| Chức danh hiện tại | - | `emp_id.job_id.name` | Tên chức danh hiện tại | Lấy từ tên của chức danh hiện tại của nhân viên | Tên của chức danh hiện tại (`emp_id.job_id.name`) |
| Số điện thoại | - | `partner_mobile` | Số điện thoại | Lấy từ trường số điện thoại | Số điện thoại (`partner_mobile`) |
| Ngày gia nhập | - | `emp_id.first_contract_date` | Ngày ký hợp đồng đầu tiên | Lấy từ ngày ký hợp đồng đầu tiên của nhân viên | Ngày ký hợp đồng đầu tiên của nhân viên (`emp_id.first_contract_date`) |
| Phòng/Ban | - | `emp_id.department_id.name` | Tên phòng ban | Lấy từ tên của phòng ban của nhân viên | Tên của phòng ban của nhân viên (`emp_id.department_id.name`) |
| Công việc | - | `name` | Tên công việc | Lấy từ trường tên của dòng kinh nghiệm | Tên của dòng kinh nghiệm (`resume_line_experience_ids.name`) |
| Nơi làm việc | - | `description` | Mô tả nơi làm việc | Lấy từ trường mô tả của dòng kinh nghiệm | Mô tả của dòng kinh nghiệm (`resume_line_experience_ids.description`) |
| Từ ngày | - | `date_start` | Ngày bắt đầu | Lấy từ trường ngày bắt đầu của dòng kinh nghiệm | Ngày bắt đầu của dòng kinh nghiệm (`resume_line_experience_ids.date_start`) |
| Đến ngày | - | `date_end` | Ngày kết thúc | Lấy từ trường ngày kết thúc của dòng kinh nghiệm | Ngày kết thúc của dòng kinh nghiệm (`resume_line_experience_ids.date_end`) |
| Bằng cấp | - | `description` | Tên bằng cấp | Lấy từ trường mô tả của dòng giáo dục | Mô tả của dòng giáo dục (`resume_line_education_ids.description`) |
| Chuyên ngành | - | `major_id.name` | Tên chuyên ngành | Lấy từ tên của trường chuyên ngành | Tên của trường chuyên ngành (`resume_line_education_ids.major_id.name`) |
| Tên trường/Đơn vị Đào tạo | - | `name` | Tên trường | Lấy từ trường tên của dòng giáo dục | Tên của dòng giáo dục (`resume_line_education_ids.name`) |
| Thời gian | - | `date_start` | Thời gian | Lấy từ trường ngày bắt đầu của dòng giáo dục | Ngày bắt đầu của dòng giáo dục (`resume_line_education_ids.date_start`) |
| CÁC KHÓA ĐÀO TẠO ĐÃ THAM GIA | - | `name` | Tên khóa đào tạo | Lấy từ trường tên của dòng chứng chỉ | Tên của dòng chứng chỉ (`resume_line_certificate_ids.name`) |
| Năm đào tạo | - | `date_start` | Năm đào tạo | Lấy từ trường ngày bắt đầu của dòng chứng chỉ | Ngày bắt đầu của dòng chứng chỉ (`resume_line_certificate_ids.date_start`) |
| Đơn vị Đào tạo | - | `description` | Mô tả đơn vị đào tạo | Lấy từ trường mô tả của dòng chứng chỉ | Mô tả của dòng chứng chỉ (`resume_line_certificate_ids.description`) |
| Điều gì thúc đẩy Anh/Chị ứng cử vào vị trí này? | - | `cc1_driving_force` | Động lực ứng cử | Lấy từ trường động lực ứng cử | Động lực ứng cử (`cc1_driving_force`) |
| Hãy liệt kê những điểm mạnh và điểm yếu của Anh/Chị khi ứng cử vào vị trí này? | - | `strengths`, `weakness` | Điểm mạnh và điểm yếu | Lấy từ trường điểm mạnh và điểm yếu | Điểm mạnh (`strengths`) và điểm yếu (`weakness`) |
| Ý kiến nhận xét của Trưởng phòng/Ban về nhân viên ứng tuyển | - | `hr_department_legal_name_short` | Nhận xét của Trưởng phòng | Lấy từ trường tên ngắn gọn của phòng nhân sự | Tên ngắn gọn của phòng nhân sự (`hr_department_legal_name_short`) |
| 1. Kết quả công việc | - | `create_date` | Ngày tạo | Lấy từ trường ngày tạo | Ngày tạo (`create_date`) |
| 2. Kiến thức & kinh nghiệm chuyên môn | - | `workflow_signing_data` | Ngày ký duyệt | Lấy từ dữ liệu luồng phê duyệt cho mã 'QLTT' | Dữ liệu luồng phê duyệt (`QLTT`) |
| 3. Kỹ năng Quản trị/ Quản lý | - | `workflow_signing_data` | Ngày ký duyệt | Lấy từ dữ liệu luồng phê duyệt cho mã 'TPB' | Dữ liệu luồng phê duyệt (`TPB`) |
| 4. Thái độ, Hành vi | - | `workflow_signing_data` | Ngày ký duyệt | Lấy từ dữ liệu luồng phê duyệt cho mã 'PHCNS' | Dữ liệu luồng phê duyệt (`PHCNS`) |
| 5. Gắn kết đội ngũ | - | `emp_id.name` | Tên nhân viên | Lấy từ tên của nhân viên | Tên của nhân viên (`emp_id.name`) |
| 6. Phối hợp công việc giữa các Bộ phận/Phòng/Ban | - | `workflow_signing_data` | Trạng thái và người duyệt | Lấy từ dữ liệu luồng phê duyệt cho mã 'QLTT' | Dữ liệu luồng phê duyệt (`QLTT`) |
| 7. Mức độ tiềm năng | - | `workflow_signing_data` | Trạng thái và người duyệt | Lấy từ dữ liệu luồng phê duyệt cho mã 'TPB' | Dữ liệu luồng phê duyệt (`TPB`) |
| Xác nhận của Nhân viên | - | `workflow_signing_data` | Trạng thái và người duyệt | Lấy từ dữ liệu luồng phê duyệt cho mã 'PHCNS' | Dữ liệu luồng phê duyệt (`PHCNS`) |
| Phê duyệt bởiQuản lý trực tiếp | - | - | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |
| Phê duyệt bởiT | - | - | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu 004_CC1_PHIEU_UNG_TUYEN_NOI_BO.odt (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
*   In từ chứng từ ứng tuyển nội bộ.
*   Vòng lặp sinh dòng cho các mục kinh nghiệm, học vấn và chứng chỉ đào tạo.
*   Điều kiện ẩn/hiện dựa trên trạng thái thay đổi (thăng chức, chuyển công tác, điều chỉnh lương) và kiểm tra sự tồn tại của các dòng kinh nghiệm, học vấn, chứng chỉ.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Phần đầu
Bao gồm các hàng tiêu đề và các ô gộp. Các thông tin hiển thị bao gồm:
- Vị trí ứng tuyển
- Họ và Tên:
- Mã số nhân viên:
- Chức danh hiện tại:
- Số điện thoại:
- Ngày gia nhập:
- Phòng/Ban:

Phần thân
Phần này hiển thị các nhóm dữ liệu dựa trên các vòng lặp và điều kiện hiển thị:

*   Công việc (hiển thị khi có dữ liệu kinh nghiệm):
    *   Công việc
    *   Nơi làm việc
    *   Từ ngày
    *   Đến ngày
*   TRÌNH ĐỘ CHUYÊN MÔN (hiển thị khi có dữ liệu giáo dục):
    *   Bằng cấp
    *   Chuyên ngành
    *   Tên trường/Đơn vị Đào tạo
    *   Thời gian
*   CÁC KHÓA ĐÀO TẠO ĐÃ THAM GIA (hiển thị khi có dữ liệu chứng chỉ):
    *   Năm đào tạo
    *   Đơn vị Đào tạo

Các thông tin bổ sung khác bao gồm:
- Điều gì thúc đẩy Anh/Chị ứng cử vào vị trí này?
- Hãy liệt kê những điểm mạnh và điểm yếu của Anh/Chị khi ứng cử vào vị trí này?
- Ý kiến nhận xét của Trưởng phòng/Ban về nhân viên ứng tuyển
- Kết quả công việc
- Kiến thức & kinh nghiệm chuyên môn
- Kỹ năng Quản trị/ Quản lý
- Thái độ, Hành vi
- Gắn kết đội ngũ
- Phối hợp công việc giữa các Bộ phận/Phòng/Ban
- Mức độ tiềm năng

Phần cuối
Bao gồm các thông tin xác nhận và phê duyệt:
- Xác nhận của Nhân viên
- Phê duyệt bởi Quản lý trực tiếp
- Phê duyệt bởi Trưởng Phòng/Ban

Thứ tự các dòng trong báo cáo được sắp xếp theo thứ tự chứng từ được chọn.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Công việc | - | `line.name or ''` | Tên công việc ứng tuyển | Lấy từ trường Tên công việc trên phiếu ứng tuyển | Tên công việc (line.name) | [Code] |
| Nơi làm việc | - | `line.description or ''` | Mô tả vị trí làm việc hoặc nội dung ứng tuyển | Lấy giá trị từ trường Mô tả của dòng ứng tuyển | Mô tả (description) | [Code] |
| Từ ngày | - | `line.date_start and data._tools_.format_date(line.date_start) or ''` | Thời điểm bắt đầu của phiếu ứng tuyển | Lấy giá trị từ trường Ngày bắt đầu của dòng. | Ngày bắt đầu (line.date_start) | [Code] |
| Đến ngày | - | `line.date_end and data._tools_.format_date(line.date_end) or ''` | Thời điểm kết thúc của phiếu ứng tuyển nội bộ | Lấy giá trị từ trường Ngày kết thúc của phiếu ứng tuyển nội bộ | Ngày kết thúc của phiếu ứng tuyển nội bộ (date_end) | [Code] |
| Bằng cấp | - | `line.description or ''` | [?] | [?] | [?] | [?] |
| Chuyên ngành | - | `line.major_id and line.major_id.name or ''` | [?] | [?] | [?] | [?] |
| Tên trường/Đơn vị Đào tạo | - | `line.name or ''` | [?] | [?] | [?] | [?] |
| Thời gian | - | `line.date_start and data._tools_.format_date(line.date_start) or ''` | Thời gian bắt đầu của ứng viên | Lấy giá trị từ trường Ngày bắt đầu của ứng viên. | Ngày bắt đầu của ứng viên (date_start) | [Code] |
| CÁC KHÓA ĐÀO TẠO ĐÃ THAM GIA | - | `line.name or ''` | [?] | [?] | [?] | [?] |
| Năm đào tạo | - | `line.date_start and line.date_start.strftime('%Y') or ''` | [?] | [?] | [?] | [?] |
| Đơn vị Đào tạo | - | `line.description or ''` | [?] | [?] | [?] | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Người dùng có thể xem báo cáo Phiếu ứng tuyển nội bộ để theo dõi danh sách các vị trí đang tuyển dụng và thông tin ứng tuyển của nhân viên nội bộ.

Cách xem trực tiếp trên màn hình:
1. Truy cập menu Nhân sự & Lương.
2. Chọn báo cáo Phiếu ứng tuyển nội bộ.
3. Hệ thống hiển thị danh sách các dòng ứng tuyển bao gồm Công việc, Nơi làm việc, Từ ngày, Đến ngày và các thông tin đào tạo liên quan.

Cách xuất báo cáo:
- In PDF: Hệ thống xuất file PDF chứa các cột thông tin ứng tuyển.
- Xuất Excel: Hệ thống xuất file Excel với các cột tương ứng.
- So sánh: Các báo cáo trực tiếp, PDF và Excel đều hiển thị các cột Công việc, Nơi làm việc, Từ ngày, Đến ngày.

#### Bảng cột


#### Ví dụ số liệu minh họa
Ví dụ số liệu minh họa cho báo cáo Phiếu ứng tuyển nội bộ với các dòng dữ liệu giả định.

| Công việc | Nơi làm việc | Từ ngày | Đến ngày |
|---|---|---|---|
| Nhân viên kinh doanh | Văn phòng TP.HCM | 01/01/2024 | 31/12/2024 |
| Chuyên viên nhân sự | Trực tuyến | 01/02/2024 | 01/03/2024 |
| Quản lý dự án | Văn phòng Hà Nội | 01/01/2024 | 01/01/2025 |

Kiểm tra phép tính:
01/01/2024 + 01/01/2025 = 01/01/2025 (Số liệu minh họa)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột Công việc lấy từ đâu?
Lấy từ trường Tên công việc trên phiếu ứng tuyển. Nguồn: Tên công việc. Xem mục 7.

#### Cột Nơi làm việc lấy từ đâu?
Lấy giá trị từ trường Mô tả của dòng ứng tuyển. Nguồn: Mô tả (description). Xem mục 7.

#### Cột Từ ngày lấy từ đâu?
Lấy giá trị từ trường Ngày bắt đầu của dòng. Nguồn: Ngày bắt đầu. Xem mục 7.

#### Cột Đến ngày lấy từ đâu?
Lấy giá trị từ trường Ngày kết thúc của phiếu ứng tuyển nội bộ. Nguồn: Ngày kết thúc của phiếu ứng tuyển nội bộ. Xem mục 7.

#### Cột Thời gian lấy từ đâu?
Lấy giá trị từ trường Ngày bắt đầu của ứng viên. Nguồn: Ngày bắt đầu của ứng viên. Xem mục 7.

#### Vì sao báo cáo không có bộ lọc?
Báo cáo in theo chứng từ đang chọn.

#### Vì sao báo cáo không có dòng tổng riêng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Nhân sự & Lương](../menus/nhan_su_luong.md)
