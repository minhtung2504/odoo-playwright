---
title: UNC - Indovina (A4)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_account_reports:action_print_unc_ivb_a4_template_pdf
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# UNC - Indovina (A4)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo UNC - Indovina (A4) được sử dụng để lập chứng từ thanh toán cho đối tác Indovina. Kế toán sử dụng báo cáo này để trích xuất dữ liệu từ các bút toán thanh toán nhằm phục vụ việc đối chiếu và lưu trữ hồ sơ thanh toán.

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

### Dữ liệu nào được đưa vào

*   In từ chứng từ loại Thanh toán.
*   Mỗi chứng từ được chọn sẽ sinh ra các dòng dựa trên mẫu in `unc_ivb_a4_template_pdf`.
*   Mẫu in hiển thị tên báo cáo là UNC_Indovina.
*   Chưa xác định [?] các điều kiện ẩn/hiện hoặc lọc dòng con trong mẫu in vì dữ kiện không cung cấp.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Mức tin cậy: [UI]

### Cấu trúc báo cáo và thứ tự sắp xếp

Báo cáo UNC - Indovina (A4) hiển thị các thông tin liên quan đến chứng từ thanh toán.

#### Phần đầu
Tiêu đề báo cáo hiển thị là UNC_Indovina. Các hàng tiêu đề cột và ô gộp được thiết lập theo mẫu in của hệ thống.

#### Phần thân
Báo cáo hiển thị các dòng dữ liệu dựa trên thứ tự chứng từ được chọn.

#### Phần cuối
Báo cáo không có dòng tổng.

## 7. Các cột
Không có cột khai báo tĩnh [?]. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Mức tin cậy: [Code]

### Báo cáo UNC - Indovina (A4)

Báo cáo này được sử dụng để in chứng từ với định dạng khổ A4.

#### Xem trực tiếp trên màn hình
Không có dữ kiện về việc xem trực tiếp trên màn hình.

#### In PDF
Báo cáo hiển thị nội dung dựa trên mẫu in `UNC_Indiva`.

#### Xuất Excel
Không có dữ kiện về việc xuất Excel.

#### Dòng tổng, số dư đầu kỳ và cuối kỳ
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
#### Vì sao báo cáo thiếu dòng tổng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
