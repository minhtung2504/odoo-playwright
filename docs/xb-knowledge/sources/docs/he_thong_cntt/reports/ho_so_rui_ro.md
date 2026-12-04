---
title: Hồ sơ rủi ro
linh_vuc: Hệ thống & CNTT
loai: bao_cao
bao_cao: -
report_id: oi_risk_management:oi_risk.risk_profile_wizard
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Hồ sơ rủi ro

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Quản lý rủi ro → Báo cáo → Hồ sơ rủi ro.
- Ai mở được: theo quyền xem mục cha.
- Loại: Wizard (PDF/Excel).

## 1. Báo cáo dùng để làm gì
Báo cáo Hồ sơ rủi ro được sử dụng để tổng hợp và đánh giá các rủi ro hiện hữu trong hệ thống. Bộ phận quản lý rủi ro sử dụng báo cáo này để theo dõi các chỉ số an toàn và định mức rủi ro dựa trên dữ liệu từ các hồ sơ rủi ro đã được thiết lập.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Quản lý rủi ro → Báo cáo → Hồ sơ rủi ro | Không gắn nhóm riêng, theo quyền xem mục cha |

## 3. Các cách xem và khác biệt
Mức tin cậy: [UI]

### Hồ sơ rủi ro

Hệ thống cho phép tạo báo cáo Hồ sơ rủi ro để quản lý và đánh giá các yếu tố rủi ro trong hệ thống.

#### Cách xem và khác biệt

| Cách xem | Nút | Kiểm tra trước khi chạy | Khác biệt |
| - | Generate | Không kiểm tra | - |

> **Lưu ý:** Hệ thống hiện chỉ hỗ trợ xuất báo cáo dưới dạng PDF. Chức năng Xuất Excel và Xem trực tiếp trên màn hình chưa được hỗ trợ.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc | Mặc định | Hệ thống lọc thế nào | Ảnh hưởng |
|---|---|---|---|
| Nhóm phân loại | department | Lọc theo Nhóm phân loại | Ảnh hưởng đến dòng phát sinh và dòng tổng. |
| Phòng ban (ẩn theo điều kiện) | - | [?] | [?] |
| Loại rủi ro đánh giá | - | [?] | [?] |

### 4.1 Tổ hợp bộ lọc dễ nhầm
*   Nhóm phân loại: Hệ thống lọc theo Nhóm phân loại (trường `department`). Việc chọn nhóm này ảnh hưởng trực tiếp đến các dòng phát sinh và dòng tổng trong báo cáo. Để tránh sai lệch, cần đảm bảo dữ liệu rủi ro đã được gán đúng Nhóm phân loại trước khi lọc.
*   Phòng ban (ẩn theo điều kiện): Chưa xác định [?] cách hệ thống lọc và ảnh hưởng của bộ lọc này lên báo cáo.
*   Loại rủi ro đánh giá: Chưa xác định [?] cách hệ thống lọc và ảnh hưởng của bộ lọc này lên báo cáo.

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu lấy từ các bản ghi trong mô hình Hồ sơ rủi ro.
*   Hệ thống lấy dữ liệu dựa trên danh sách các bản ghi được chọn trong trình chọn hồ sơ rủi ro.
*   Dòng dữ liệu được chọn dựa trên các bản ghi có trong danh sách chọn của người dùng.
*   Các dòng dữ liệu thuộc về các bản ghi hồ sơ rủi ro được chọn trong wizard.
*   Dữ liệu được lấy từ các bản ghi có ID nằm trong danh sách chọn của người dùng.
*   Dòng dữ liệu được lọc dựa trên các bản ghi có trong danh sách chọn của người dùng.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Hồ sơ rủi ro hiển thị danh sách các hồ sơ rủi ro dựa trên dữ liệu từ trình thuật sĩ. Báo cáo được chia thành các khối thông tin để người dùng dễ dàng theo dõi các chỉ số rủi ro.

Thứ tự sắp xếp mặc định của báo cáo chưa xác định [?].

Dòng tổng nằm ở cuối báo cáo.

## 7. Các cột
Không có cột khai báo tĩnh [?]. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Đường dẫn menu: Quản lý rủi ro → Báo cáo → Hồ sơ rủi ro

Hệ thống cho phép tạo báo cáo Hồ sơ rủi ro thông qua cửa sổ Wizard. Người dùng chọn các tiêu chí cần thiết và nhấn nút Generate để hệ thống xử lý dữ liệu và xuất báo cáo dưới định dạng PDF.

#### Cách thức xuất báo cáo
Hệ thống hỗ trợ xuất báo cáo dưới định dạng PDF. Hiện tại hệ thống chưa hỗ trợ xuất file Excel hoặc xem trực tiếp trên màn hình.

#### Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.
Không có số dư đầu kỳ.
Không có số dư cuối kỳ.

## 9. Ví dụ
Chưa lập ví dụ vì chưa trích được bảng cột [?]. Chạy report_template_extract.py --all-print rồi viết lại.

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Quản lý rủi ro → Báo cáo → Hồ sơ rủi ro | Không gắn nhóm riêng, theo quyền xem mục cha |

## 12. Hỏi đáp
#### Bộ lọc Nhóm phân loại ảnh hưởng gì đến số liệu?
Ảnh hưởng đến dòng phát sinh và dòng tổng. Mặc định: department. Xem mục 4.

#### Vì sao báo cáo không có dòng tổng và số dư?
Hệ thống hiện tại không có dòng tổng riêng, không có số dư đầu kỳ và không có số dư cuối kỳ.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Hệ thống & CNTT](../menus/he_thong_cntt.md)
