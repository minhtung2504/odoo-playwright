---
title: Xem trước Mẫu Báo cáo Thông tư Kế toán Việt Nam Tiêu chuẩn
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: l10n_vn_xb:report_accounting_circular_external_preview_action
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Xem trước Mẫu Báo cáo Thông tư Kế toán Việt Nam Tiêu chuẩn

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo dùng để xem trước mẫu báo cáo tài chính theo quy định của Thông tư Kế toán Việt Nam. Kế toán viên sử dụng báo cáo này để kiểm tra định dạng và nội dung trước khi xuất bản chính thức. Dữ liệu được lấy từ các chứng từ kế toán và dữ liệu tài chính của công ty.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Mẫu báo cáo được thiết lập với các đặc điểm sau:

- Hệ thống lấy dữ liệu từ thực thể Công ty.
- Vòng lặp duyệt qua các bản ghi Công ty để hiển thị thông tin.
- Các trường thông tin được hiển thị dựa trên dữ liệu của Công ty.
- Hệ thống hiển thị thông tin từ thực thể Công ty nhưng trường thông tin `company_id` không có trong nguồn dữ liệu của thực thể này [?].

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Mức tin cậy: [Code]

### Cấu trúc báo cáo và thứ tự sắp xếp

Báo cáo hiển thị tiêu đề và các hàng tiêu đề cột, các ô gộp theo mẫu in quy định. Phần thân báo cáo hiển thị các dòng dữ liệu dựa trên thứ tự chứng từ được chọn. Báo cáo không có dòng tổng.

## 7. Các cột
Không có cột khai báo tĩnh [?]. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Báo cáo này cho phép xem trước mẫu báo cáo theo quy định của Thông tư Kế toán Việt Nam.

#### Xem trước Mẫu Báo cáo Thông tư Kế toán Việt Nam Tiêu chuẩn

Dòng tổng, số dư đầu kỳ và cuối kỳ

Không có dòng tổng riêng.

## 9. Ví dụ
Chưa lập ví dụ vì chưa trích được bảng cột [?]. Chạy report_template_extract.py --all-print rồi viết lại.

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cần lưu ý gì khi dùng báo cáo này (HT-?)?
Mẫu in dùng trường không có trong source (o.company_id.sudo). In bị lỗi hoặc ô để trống. Xem mục 13.

## 13. Đánh giá hiện trạng
| Mã | Phát hiện | Ảnh hưởng | Mức | Mức tin cậy |
|---|---|---|---|---|
| HT-? | Mẫu in dùng trường không có trong source (o.company_id.sudo) | In bị lỗi hoặc ô để trống | Cao | [Code] |

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
