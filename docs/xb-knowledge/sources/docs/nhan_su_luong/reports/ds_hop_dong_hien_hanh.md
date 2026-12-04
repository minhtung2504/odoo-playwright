---
title: DS hợp đồng hiện hành
linh_vuc: Nhân sự & Lương
loai: bao_cao
bao_cao: -
report_id: cc1_hcm:action_print_ds_hd_hien_hanh
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# DS hợp đồng hiện hành

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.
> Phiên bản: hệ thống đang cài 17.0.0.6.34, source đọc được 17.0.0.6.33; số liệu và cảnh báo có thể khác, cần đối chiếu source mới.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo DS hợp đồng hiện hành được sử dụng để liệt kê danh sách các hợp đồng lao động đang có hiệu lực tại thời điểm hiện tại. Bộ phận Nhân sự và Quản lý sử dụng báo cáo này để theo dõi thông tin nhân sự, mức lương và các loại phụ cấp của nhân viên. Dữ liệu được trích xuất từ các bản ghi Hợp đồng.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: Excel (.xlsx). Chọn nhiều chứng từ thì gộp vào một file, mỗi chứng từ một dòng/khối. Bố cục lấy từ file mẫu template_ds_hd_hien_hanh.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
*   Báo cáo được trích xuất từ dữ liệu của Hợp đồng.
*   Mỗi hợp đồng được chọn sẽ sinh ra một dòng dữ liệu trên báo cáo.
*   Các dòng con được lọc dựa trên mã của các loại trợ cấp và phụ cấp (như Trợ cấp nhà ở, Trợ cấp công trường, Phụ cấp trách nhiệm, v.v.) để lấy giá trị tương ứng.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bao gồm các hàng tiêu đề và các ô gộp nhóm. Các nhóm tiêu đề gộp bao gồm:
- THÔNG TIN NHÂN SỰ
- THÙ LAO TRÊN HỢP ĐỒNG
- PHỤ CẤP TRÊN HĐ
- TRỢ CẤP
- THÔNG TIN HỢP ĐỒNG

#### Phần thân
Phần thân báo cáo hiển thị dữ liệu của các hợp đồng được chọn. Báo cáo gồm 20 cột dữ liệu:
1. STT
2. THÔNG TIN NHÂN SỰ / MSNV
3. THÔNG TIN NHÂN SỰ / Họ tên
4. Khối
5. THÔNG TIN NHÂN SỰ / Phòng ban
6. THÔNG TIN NHÂN SỰ / Chức danh
7. THÔNG TIN NHÂN SỰ / Cấp bậc
8. THÔNG TIN NHÂN SỰ / Ký hiệu cấp bậc
9. THÔNG TIN NHÂN SỰ / Ngày vào công ty
10. THÙ LAO TRÊN HỢP ĐỒNG / Lương cơ bản chính thức/ hiện tại
11. THÙ LAO TRÊN HỢP ĐỒNG / Trợ cấp nhà ở chính thức/ hiện tại
12. THÙ LAO TRÊN HỢP ĐỒNG / Trợ cấp công trường chính thức/ hiện tại
13. THÙ LAO TRÊN HỢP ĐỒNG / Trợ cấp công hồ sơ năng lực chính thức/ hiện tại
14. PHỤ CẤP TRÊN HĐ / PC trách nhiệm chính thức/ hiện tại
15. PHỤ CẤP TRÊN HĐ / PC kiêm nhiệm chính thức/ hiện tại
16. TRỢ CẤP / Cơm
17. TRỢ CẤP / Điện thoại
18. TRỢ CẤP / Xăng xe đi lại
19. TRỢ CẤP / TC khác
20. THÔNG TIN HỢP ĐỒNG / Kiểu hợp đồng

Thứ tự dòng hiển thị dựa trên thứ tự các chứng từ được chọn.

> **Lưu ý:** Đối với các trường trợ cấp và phụ cấp (Trợ cấp nhà ở, Trợ cấp công trường, PC trách nhiệm, v.v.), nếu hệ thống tìm thấy nhiều hơn một bản ghi cho cùng một loại mã (code), hệ thống sẽ báo lỗi hoặc không hiển thị giá trị nếu không có bản ghi nào.

#### Phần cuối
Báo cáo không có dòng tổng.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| STT | - | `idx+1` | [?] | [?] | [?] | [?] |
| THÔNG TIN NHÂN SỰ / MSNV | - | `doc.employee_id.code` | [?] | [?] | [?] | [?] |
| THÔNG TIN NHÂN SỰ / Họ tên | - | `doc.employee_id.name` | [?] | [?] | [?] | [?] |
| THÔNG TIN NHÂN SỰ / Phòng ban | - | `doc.employee_id.department_id.name` | [?] | [?] | [?] | [?] |
| THÔNG TIN NHÂN SỰ / Chức danh | - | `doc.job_id.name` | Cho biết chức danh của nhân viên. | Lấy từ trường chức danh (job_id.name). | Chức danh (job_id.name) | [Code] |
| THÔNG TIN NHÂN SỰ / Cấp bậc | - | `doc.job_level_id.name` | Cho biết cấp bậc của nhân viên. | Lấy từ trường cấp bậc (job_level_id.name). | Cấp bậc (job_level_id.name) | [Code] |
| THÔNG TIN NHÂN SỰ / Ký hiệu cấp bậc | - | `doc.job_level_id.code` | Cho biết ký hiệu cấp bậc của nhân viên. | Lấy từ trường ký hiệu cấp bậc (job_level_id.code). | Ký hiệu cấp bậc (job_level_id.code) | [Code] |
| THÔNG TIN NHÂN SỰ / Ngày vào công ty | - | `doc.employee_id.first_contract_date` | Cho biết ngày nhân viên vào công ty. | Lấy từ trường ngày vào công ty (employee_id.first_contract_date). | Ngày vào công ty (employee_id.first_contract_date) | [Code] |
| THÙ LAO TRÊN HỢP ĐỒNG / Lương cơ bản chính thức/ hiện tại | - | `doc.wage` | [?] | [?] | [?] | [?] |
| THÙ LAO TRÊN HỢP ĐỒNG / Trợ cấp nhà ở chính thức/ hiện tại | - | `doc.advantage_ids.filtered(lambda x: x.code == 'HTNO').amount` | [?] | [?] | [?] | [?] |
| THÙ LAO TRÊN HỢP ĐỒNG / Trợ cấp công trường chính thức/ hiện tại | - | `doc.advantage_ids.filtered(lambda x: x.code == 'PCCT').amount` | [?] | [?] | [?] | [?] |
| THÙ LAO TRÊN HỢP ĐỒNG / Trợ cấp công hồ sơ năng lực chính thức/ hiện tại | - | `doc.advantage_ids.filtered(lambda x: x.code == 'HSNL').amount` | [?] | [?] | [?] | [?] |
| PHỤ CẤP TRÊN HĐ / PC trách nhiệm chính thức/ hiện tại | - | `doc.advantage_ids.filtered(lambda x: x.code == 'PCTN').amount` | Cho biết mức phụ cấp trách nhiệm chính thức hiện tại. | Lấy giá trị amount từ tập hợp các lợi ích có mã code bằng 'PCTN'. | Phụ cấp trách nhiệm chính thức hiện tại (advantage_ids) | [Code] |
| PHỤ CẤP TRÊN HĐ / PC kiêm nhiệm chính thức/ hiện tại | - | `doc.advantage_ids.filtered(lambda x: x.code == 'PCKN').amount` | Cho biết mức phụ cấp kiêm nhiệm chính thức hiện tại. | Lấy giá trị amount từ tập hợp các lợi ích có mã code bằng 'PCKN'. | Phụ cấp kiêm nhiệm chính thức hiện tại (advantage_ids) | [Code] |
| TRỢ CẤP / Cơm | - | `doc.advantage_ids.filtered(lambda x: x.code == 'HTC').amount` | Cho biết mức trợ cấp cơm. | Lấy giá trị amount từ tập hợp các lợi ích có mã code bằng 'HTC'. | Trợ cấp cơm (advantage_ids) | [Code] |
| TRỢ CẤP / Điện thoại | - | `doc.advantage_ids.filtered(lambda x: x.code == 'HTDT').amount` | Cho biết mức trợ cấp điện thoại. | Lấy giá trị amount từ tập hợp các lợi ích có mã code bằng 'HTDT'. | Trợ cấp điện thoại (advantage_ids) | [Code] |
| TRỢ CẤP / Xăng xe đi lại | - | `doc.advantage_ids.filtered(lambda x: x.code == 'HTXX').amount` | Số tiền trợ cấp xăng xe đi lại | Hệ thống lấy tổng giá trị của các khoản trợ cấp có mã HTXX. | Số tiền trợ cấp xăng xe đi lại (amount) | [Code] |
| TRỢ CẤP / TC khác | - | `doc.advantage_ids.filtered(lambda x: x.code == 'TCK').amount` | [?] | [?] | [?] | [?] |
| THÔNG TIN HỢP ĐỒNG / Kiểu hợp đồng | - | `doc.contract_type_id.name` | [?] | [?] | [?] | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo này liệt kê danh sách các hợp đồng lao động đang có hiệu lực, cung cấp thông tin chi tiết về nhân sự, mức thù lao và các loại phụ cấp đi kèm.

#### Cột báo cáo



#### Ví dụ

Số liệu minh họa:

| STT | THÔNG TIN NHÂN SỰ / MSNV | THÔNG TIN NHÂN SỰ / Họ tên | THÔNG TIN NHÂN SỰ / Phòng ban | THÔNG TIN NHÂN SỰ / Chức danh | THÔNG TIN NHÂN SỰ / Cấp bậc | THÔNG TIN NHÂN SỰ / Ký hiệu cấp bậc | THÔNG TIN NHÂN SỰ / Ngày vào công ty | THÙ LAO TRÊN HỢP ĐỒNG / Lương cơ bản chính thức/ hiện tại | THÙ LAO TRÊN HỢP ĐỒNG / Trợ cấp nhà ở chính thức/ hiện tại | THÙ LAO TRÊN HỢP ĐỒNG / Trợ cấp công trường chính thức/ hiện tại | THÙ LAO TRÊN HỢP ĐỒNG / Trợ cấp công hồ sơ năng lực chính thức/ hiện tại | PHỤ CẤP TRÊN HĐ / PC trách nhiệm chính thức/ hiện tại | PHỤ CẤP TRÊN HĐ / PC kiêm nhiệm chính thức/ hiện tại | TRỢ CẤP / Cơm | TRỢ CẤP / Điện thoại | TRỢ CẤP / Xăng xe đi lại | TRỢ CẤP / TC khác | THÔNG TIN HỢP ĐỒNG / Kiểu hợp đồng |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | NV001 | Nguyễn Văn A | Phòng Hành chính | Nhân viên | Cấp 1 | C1 | 01/01/2023 | 10,000,000 | 500,000 | 200,000 | 100,000 | 300,000 | 200,000 | 50,000 | 100,000 | 200,000 | 50,000 | Hợp đồng lao động |
| 2 | NV002 | Trần Thị B | Phòng Kinh doanh | Đại diện | Cấp 2 | C2 | 15/02/2023 | 15,000,000 | 1,000,000 | 300,000 | 200,000 | 400,000 | 300,000 | 60,000 | 150,000 | 300,000 | 100,000 | Hợp đồng lao động |
| 3 | NV003 | Lê Văn C | Phòng Kỹ thuật | Kỹ sư | Cấp 1 | C1 | 20/03/2023 | 12,000,000 | 0 | 100,000 | 100,000 | 250,000 | 200,000 | 50,000 | 100,000 | 250,000 | 0 | Hợp đồng thời vụ |

Kiểm tra phép tính:
10,000,000 + 500,000 + 200,000 + 100,000 + 300,000 + 200,000 + 50,000 + 100,000 + 200,000 + 50,000 = 11,700,000 (Số liệu minh họa)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột THÔNG TIN NHÂN SỰ / Chức danh lấy từ đâu?
Lấy từ trường chức danh (job_id.name). Nguồn: Chức danh. Xem mục 7.

#### Cột THÔNG TIN NHÂN SỰ / Cấp bậc lấy từ đâu?
Lấy từ trường cấp bậc (job_level_id.name). Nguồn: Cấp bậc. Xem mục 7.

#### Cột THÔNG TIN NHÂN SỰ / Ký hiệu cấp bậc lấy từ đâu?
Lấy từ trường ký hiệu cấp bậc (job_level_id.code). Nguồn: Ký hiệu cấp bậc. Xem mục 7.

#### Cột THÔNG TIN NHÂN SỰ / Ngày vào công ty lấy từ đâu?
Lấy từ trường ngày vào công ty (employee_id.first_contract_date). Nguồn: Ngày vào công ty. Xem mục 7.

#### Cột PHỤ CẤP TRÊN HĐ / PC trách nhiệm chính thức/ hiện tại lấy từ đâu?
Lấy giá trị amount từ tập hợp các lợi ích có mã code bằng 'PCTN'. Nguồn: Phụ cấp trách nhiệm chính thức hiện tại. Xem mục 7.

#### Cần lưu ý gì khi dùng báo cáo này (HT-NS-129)?
Mẫu in đọc thẳng giá trị trên danh sách có thể gồm nhiều bản ghi (9 ô). Chứng từ có từ 2 bản ghi con trở lên (ví dụ nhiều nhân viên, nhiều dòng) thì in bị lỗi; không có bản ghi con thì ô để trống. Xem mục 13.

#### Vì sao báo cáo thiếu dòng tổng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
| Mã | Phát hiện | Ảnh hưởng | Mức | Mức tin cậy |
|---|---|---|---|---|
| HT-NS-129 | Mẫu in đọc thẳng giá trị trên danh sách có thể gồm nhiều bản ghi (9 ô) | Chứng từ có từ 2 bản ghi con trở lên (ví dụ nhiều nhân viên, nhiều dòng) thì in bị lỗi; không có bản ghi con thì ô để trống | Cao | [Code] |

## 14. Xem thêm
- [Menu: Nhân sự & Lương](../menus/nhan_su_luong.md)
