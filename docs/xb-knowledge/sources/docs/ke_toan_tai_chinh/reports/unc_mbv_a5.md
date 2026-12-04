---
title: UNC - MBV (A5)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_account_reports:action_print_unc_mbv_a5_template_pdf
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# UNC - MBV (A5)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo UNC - MBV (A5) được sử dụng để lập chứng từ thanh toán cho các đơn vị hoặc cá nhân. Nhân viên kế toán sử dụng báo cáo này để đối soát và lập chứng từ dựa trên dữ liệu từ các bút toán thanh toán. Báo cáo lấy số liệu từ các chứng từ thanh toán.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: [?]. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Mẫu in UNC - MBV (A5) được thiết lập để in từ các chứng từ thanh toán.

Hệ thống thực hiện các quy tắc sau khi in:
- Lấy dữ liệu từ model chứng từ thanh toán.
- Vòng lặp sinh dòng dựa trên dữ liệu của chứng từ thanh toán được chọn.
- Các điều kiện ẩn/hiện và lọc dòng được thực hiện dựa trên mẫu in `unc_mbv_a5_template_pdf`.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị tiêu đề UNC_MBV. Các hàng tiêu đề cột và ô gộp được thiết lập theo mẫu in của hệ thống.

#### Phần thân
Hệ thống hiển thị các dòng dữ liệu dựa trên thứ tự chứng từ được chọn.

#### Phần cuối
- Chưa xác định [?]

## 7. Các cột
Không có cột khai báo tĩnh [?]. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Mức tin cậy: [Code]

### Báo cáo UNC - MBV (A5)

Báo cáo này được sử dụng để in chứng từ thanh toán với mẫu thiết kế riêng của Xboss.

#### Xem trực tiếp trên màn hình
Hệ thống hiển thị dữ liệu dựa trên các thông tin từ mẫu in.

#### In PDF
Báo cáo hiển thị theo mẫu `UNC_MBV`.

#### Xuất Excel
Báo cáo xuất ra định dạng Excel dựa trên mẫu `UNC_MBV`.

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
#### Vì sao báo cáo không có dòng tổng riêng?
Hệ thống không thiết lập dòng tổng riêng cho báo cáo này. Dữ liệu hiển thị dựa trên các thông tin từ mẫu in.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
