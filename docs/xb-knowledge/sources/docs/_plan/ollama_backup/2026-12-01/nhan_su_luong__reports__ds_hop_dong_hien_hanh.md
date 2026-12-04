---
title: DS hợp đồng hiện hành
linh_vuc: Nhân sự & Lương
loai: bao_cao
bao_cao: -
report_id: cc1_hcm:action_print_ds_hd_hien_hanh
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# DS hợp đồng hiện hành

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.
> Phiên bản: hệ thống đang cài 17.0.0.6.34, source đọc được 17.0.0.6.33; số liệu và cảnh báo có thể khác, cần đối chiếu source mới.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo DS hợp đồng hiện hành được sử dụng để liệt kê danh sách các hợp đồng lao động đang có hiệu lực trong hệ thống. Bộ phận Nhân sự sử dụng báo cáo này để quản lý và theo dõi các điều khoản thù lao, phụ cấp và thông tin nhân sự của nhân viên. Dữ liệu báo cáo được trích xuất từ các bản ghi Hợp đồng.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: Excel (.xlsx). Chọn nhiều chứng từ thì gộp vào một file, mỗi chứng từ một dòng/khối. Bố cục lấy từ file mẫu template_ds_hd_hien_hanh.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
*   Báo cáo được in từ mẫu hợp đồng.
*   Mỗi hợp đồng được chọn sẽ sinh ra các dòng dữ liệu tương ứng với các trường thông tin nhân sự, thù lao và phụ cấp.
*   Các dòng con được lọc dựa trên mã loại phụ cấp (ví dụ: 'HTNO', 'PCCT', 'HSNL', 'PCTN', 'PCKN', 'HTC', 'HTDT', 'HTXX', 'TCK') để hiển thị giá trị tương ứng.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bao gồm các hàng tiêu đề và các ô gộp để phân loại nhóm thông tin. Các nhóm tiêu đề gộp bao gồm:
- THÔNG TIN NHÂN SỰ
- THÙ LAO TRÊN HỢP ĐỒNG
- PHỤ CẤP TRÊN HĐ
- TRỢ CẤP
- THÔNG TIN HỢP ĐỒNG

#### Phần thân
Phần thân báo cáo hiển thị dữ liệu của các hợp đồng được chọn. Báo cáo gồm 20 cột dữ liệu:
- STT
- THÔNG TIN NHÂN SỰ / MSNV
- THÔNG TIN NHÂN SỰ / Họ tên
- THÔNG TIN NHÂN SỰ / Phòng ban
- THÔNG TIN NHÂN SỰ / Chức danh
- THÔNG TIN NHÂN SỰ / Cấp bậc
- THÔNG TIN NHÂN SỰ / Ký hiệu cấp bậc
- THÔNG TIN NHÂN SỰ / Ngày vào công ty
- THÙ LAO TRÊN HỢP ĐỒNG / Lương cơ bản chính thức/ hiện tại
- THÙ LAO TRÊN HỢP ĐỒNG / Trợ cấp nhà ở chính thức/ hiện tại
- THÙ LAO TRÊN HỢP ĐỒNG / Trợ cấp công trường chính thức/ hiện tại
- THÙ LAO TRÊN HỢP ĐỒNG / Trợ cấp công hồ sơ năng lực chính thức/ hiện tại
- PHỤ CẤP TRÊN HĐ / PC trách nhiệm chính thức/ hiện tại
- PHỤ CẤP TRÊN HĐ / PC kiêm nhiệm chính thức/ hiện tại
- TRỢ CẤP / Cơm
- TRỢ CẤP / Điện thoại
- TRỢ CẤP / Xăng xe đi lại
- TRỢ CẤP / TC khác
- THÔNG TIN HỢP ĐỒNG / Kiểu hợp đồng

Thứ tự dòng hiển thị dựa trên thứ tự của các chứng từ được chọn.

> **Lưu ý:** Đối với các trường trợ cấp và phụ cấp (Trợ cấp nhà ở, Trợ cấp công trường, PC trách nhiệm, Cơm, Điện thoại...), nếu hệ thống tìm thấy nhiều hơn một bản ghi thỏa mãn điều kiện lọc, báo cáo sẽ báo lỗi hoặc không hiển thị giá trị.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| STT | - | `idx+1` | [?] | [?] | [?] | [?] |
| THÔNG TIN NHÂN SỰ / MSNV | - | `doc.employee_id.code` | [?] | [?] | [?] | [?] |
| THÔNG TIN NHÂN SỰ / Họ tên | - | `doc.employee_id.name` | [?] | [?] | [?] | [?] |
| THÔNG TIN NHÂN SỰ / Phòng ban | - | `doc.employee_id.department_id.name` | [?] | [?] | [?] | [?] |
| THÔNG TIN NHÂN SỰ / Chức danh | - | `doc.job_id.name` | Cho biết chức danh của nhân viên. | Lấy từ trường Chức danh (job_id.name). | Chức danh (job_id.name) | [Code] |
| THÔNG TIN NHÂN SỰ / Cấp bậc | - | `doc.job_level_id.name` | Cho biết cấp bậc của nhân viên. | Lấy từ trường Cấp bậc (job_level_id.name). | Cấp bậc (job_level_id.name) | [Code] |
| THÔNG TIN NHÂN SỰ / Ký hiệu cấp bậc | - | `doc.job_level_id.code` | Cho biết ký hiệu cấp bậc của nhân viên. | Lấy từ trường Ký hiệu cấp bậc (job_level_id.code). | Ký hiệu cấp bậc (job_level_id.code) | [Code] |
| THÔNG TIN NHÂN SỰ / Ngày vào công ty | - | `doc.employee_id.first_contract_date` | Cho biết ngày nhân viên bắt đầu làm việc tại công ty. | Lấy từ trường Ngày vào công ty (employee_id.first_contract_date). | Ngày vào công ty (employee_id.first_contract_date) | [Code] |
| THÙ LAO TRÊN HỢP ĐỒNG / Lương cơ bản chính thức/ hiện tại | - | `doc.wage` | [?] | [?] | [?] | [?] |
| THÙ LAO TRÊN HỢP ĐỒNG / Trợ cấp nhà ở chính thức/ hiện tại | - | `doc.advantage_ids.filtered(lambda x: x.code == 'HTNO').amount` | [?] | [?] | [?] | [?] |
| THÙ LAO TRÊN HỢP ĐỒNG / Trợ cấp công trường chính thức/ hiện tại | - | `doc.advantage_ids.filtered(lambda x: x.code == 'PCCT').amount` | [?] | [?] | [?] | [?] |
| THÙ LAO TRÊN HỢP ĐỒNG / Trợ cấp công hồ sơ năng lực chính thức/ hiện tại | - | `doc.advantage_ids.filtered(lambda x: x.code == 'HSNL').amount` | [?] | [?] | [?] | [?] |
| PHỤ CẤP TRÊN HĐ / PC trách nhiệm chính thức/ hiện tại | - | `doc.advantage_ids.filtered(lambda x: x.code == 'PCTN').amount` | Cho biết mức phụ cấp trách nhiệm chính thức hiện tại. | Lấy giá trị amount từ tập hợp các lợi ích có mã code là 'PCTN'. | Phụ cấp trách nhiệm chính thức hiện tại (advantage_ids) | [Code] |
| PHỤ CẤP TRÊN HĐ / PC kiêm nhiệm chính thức/ hiện tại | - | `doc.advantage_ids.filtered(lambda x: x.code == 'PCKN').amount` | Cho biết mức phụ cấp kiêm nhiệm chính thức hiện tại. | Lấy giá trị amount từ tập hợp các lợi ích có mã code là 'PCKN'. | Phụ cấp kiêm nhiệm chính thức hiện tại (advantage_ids) | [Code] |
| TRỢ CẤP / Cơm | - | `doc.advantage_ids.filtered(lambda x: x.code == 'HTC').amount` | Cho biết mức trợ cấp cơm. | Lấy giá trị amount từ tập hợp các lợi ích có mã code là 'HTC'. | Trợ cấp cơm (advantage_ids) | [Code] |
| TRỢ CẤP / Điện thoại | - | `doc.advantage_ids.filtered(lambda x: x.code == 'HTDT').amount` | Cho biết mức trợ cấp điện thoại. | Lấy giá trị amount từ tập hợp các lợi ích có mã code là 'HTDT'. | Trợ cấp điện thoại (advantage_ids) | [Code] |
| TRỢ CẤP / Xăng xe đi lại | - | `doc.advantage_ids.filtered(lambda x: x.code == 'HTXX').amount` | Số tiền trợ cấp xăng xe đi lại của hợp đồng lao động. | Hệ thống lấy tổng giá trị của các khoản trợ cấp có mã HTXX từ danh sách các khoản trợ cấp của hợp đồng. | Số tiền trợ cấp xăng xe đi lị (amount) | [Code] |
| TRỢ CẤP / TC khác | - | `doc.advantage_ids.filtered(lambda x: x.code == 'TCK').amount` | [?] | [?] | [?] | [?] |
| THÔNG TIN HỢP ĐỒNG / Kiểu hợp đồng | - | `doc.contract_type_id.name` | [?] | [?] | [?] | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| STT | THÔNG TIN NHÂN SỰ / MSNV | THÔNG TIN NHÂN SỰ / Họ tên | THÔNG TIN NHÂN SỰ / Phòng ban | THÔNG TIN NHÂN SỰ / Chức danh | THÔNG TIN NHÂN SỰ / Cấp bậc | THÔNG TIN NHÂN SỰ / Ký hiệu cấp bậc | THÔNG TIN NHÂN sực / Ngày vào công ty | THÙ LAO TRÊN HỢP ĐỒNG / Lương cơ basa chính thức/ hiện tại | THÙ LAO TRÊN HỢP ĐỒNG / Trợ cấp nhà ở chính thức/ hiện tại | THÙ LAO TRÊN HỢP ĐỒNG / Trợ cấp công trường chính thức/ hiện tại | THÙ LAO TRÊN HỢP ĐỒNG / Trợ cấp công hồ sơ năng lực chính thức/ hiện tại | PHỤ CẤP TRÊN HĐ / PC trách nhiệm chính thức/ hiện tại | PHỤ CẤP TRÊN HĐ / PC kiêm nhiệm chính thức/ hiện tại | TRỢ CẤP / Cơm | TRỢ CẤP / Điện thoại | TRỢ CẤP / Xăng xe đi lại | THÙ LAO TRÊN HỢP ĐỒNG / Trợ cấp công hồ sơ năng lực chính thức/ hiện tại | THÔNG TIN HỢP ĐỒNG / Kiểu hợp đồng |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | NV001 | Nguyễn Văn A | Phòng Nhân sự | Nhân viên | Cấp 1 | C1 | 01/01/2023 | 10,000,000 | 500,000 | 200,000 | 100,000 | 300,000 | 200,000 | 500,000 | 300,000 | 1,000,000 | 100,000 | Loại A |
| 2 | NV002 | Trần Thị B | Phòng Kế toán | Kế toán viên | Cấp 2 | C2 | 15/02/2023 | 12,000,000 | 600,000 | 300,000 | 200,000 | 400,000 | 300,000 | 600,000 | 400,000 | 1,200,000 | 200,000 | Loại B |
| 3 | NV003 | Lê Văn C | Phòng Sản xuất | Công nhân | Cấp 1 | C1 | 20/03/2023 | 8,000,000 | 400,000 | 150,000 | 50,000 | 200,000 | 100,000 | 400,000 | 300,000 | 800,000 | 100,000 | Loại A |

Kiểm tra phép tính:
10,000,000 + 500,000 + 200,000 + 100,000 + 300,000 + 200,000 + 500,000 + 300,000 + 1,000,000 + 800,000 = 13,900,000 (Số liệu minh họa)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột THÔNG TIN NHÂN SỰ / Chức danh lấy từ đâu?
Lấy từ trường Chức danh (job_id.name). Nguồn: Chức danh. Xem mục 7.

#### Cột THÔNG TIN NHÂN SỰ / Cấp bậc lấy từ đâu?
Lấy từ trường Cấp bậc (job_level_id.name). Nguồn: Cấp bậc. Xem mục 7.

#### Cột THÔNG TIN NHÂN SỰ / Ký hiệu cấp bậc lấy từ đâu?
Lấy từ trường Ký hiệu cấp bậc (job_level_id.code). Nguồn: Ký hiệu cấp bậc. Xem mục 7.

#### Cột THÔNG TIN NHÂN SỰ / Ngày vào công ty lấy từ đâu?
Lấy từ trường Ngày vào công ty (employee_id.first_contract_date). Nguồn: Ngày vào công ty. Xem mục 7.

#### Cột PHỤ CẤP TRÊN HĐ / PC trách nhiệm chính thức/ hiện tại lấy từ đâu?
Lấy giá trị amount từ tập hợp các lợi ích có mã code là 'PCTN'. Nguồn: Phụ cấp trách nhiệm chính thức hiện tại. Xem mục 7.

#### Cần lưu ý gì khi dùng báo cáo này (HT-?)?
Mẫu in đọc thẳng giá trị trên danh sách có thể gồm nhiều bản ghi (9 ô). Chứng từ có từ 2 bản ghi con trở lên (ví dụ nhiều nhân viên, nhiều dòng) thì in bị lỗi; không có bản ghi con thì ô để trống. Xem mục 13.

#### Vì sao báo cáo thiếu dòng tổng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
| Mã | Phát hiện | Ảnh hưởng | Mức | Mức tin cậy |
|---|---|---|---|---|
| HT-? | Mẫu in đọc thẳng giá trị trên danh sách có thể gồm nhiều bản ghi (9 ô) | Chứng từ có từ 2 bản ghi con trở lên (ví dụ nhiều nhân viên, nhiều dòng) thì in bị lỗi; không có bản ghi con thì ô để trống | Cao | [Code] |

## 14. Xem thêm
- [Menu: Nhân sự & Lương](../menus/nhan_su_luong.md)
