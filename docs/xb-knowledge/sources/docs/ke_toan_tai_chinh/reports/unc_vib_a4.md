---
title: UNC - VIB (A4)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_account_reports:action_print_unc_vib_a4_template_pdf
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# UNC - VIB (A4)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo UNC - VIB (A4) được sử dụng để lập chứng từ thanh toán cho ngân hàng VIB. Nhân viên kế toán sử dụng báo cáo này để trích xuất dữ liệu từ các bút toán thanh toán nhằm phục vụ việc giao dịch với ngân hàng.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: [?]. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Mức tin cậy: [Code]

### In chứng từ UNC - VIB (A4)

Sử dụng mẫu in này để xuất chứng từ thanh toán với định dạng A4 theo quy định của ngân hàng VIB.

#### Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ Chứng từ thanh toán.
*   Mỗi chứng từ thanh toán được chọn sẽ được in thành một bản báo cáo.
*   Các dòng trong mẫu in được hiển thị dựa trên các điều kiện xác định trong mẫu `unc_vib_a4_template_pdf`.
*   Các dòng con được lọc dựa trên các điều kiện lọc trong mẫu `unc_vib_a4_template_pdf`.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Mức tin cậy: [Code]

### Cấu trúc báo cáo và thứ tự sắp xếp

Báo cáo UNC - VIB (A4) hiển thị các thông tin về chứng từ thanh toán.

#### Phần đầu
Tiêu đề báo cáo và các hàng tiêu đề cột được hiển thị ở đầu trang. Các ô gộp được thiết lập để nhóm các cột dữ liệu tương ứng.

#### Phần thân
Hệ thống hiển thị danh sách các dòng dữ liệu dựa trên thứ tự chứng từ được chọn.

#### Phần cuối
[?] chưa xác định mẫu có dòng tổng hay không.

## 7. Các cột
Không có cột khai báo tĩnh [?]. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Mức tin cậy: [Code]

### Dòng tổng, số dư đầu kỳ và cuối kỳ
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
#### Vì sao báo cáo không có dòng tổng riêng?
Báo cáo in theo chứng từ đang chọn và không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
