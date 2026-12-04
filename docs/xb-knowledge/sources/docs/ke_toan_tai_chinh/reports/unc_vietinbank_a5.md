---
title: UNC - Vietinbank (A5)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_account_reports:action_print_unc_vietinbank_a5_template_pdf
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# UNC - Vietinbank (A5)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo UNC - Vietinbank (A5) được sử dụng để lập chứng từ ủy nhiệm chi theo mẫu quy định của ngân hàng Vietinbank. Nhân viên kế toán sử dụng báo cáo này để trích xuất dữ liệu từ các bút toán thanh toán nhằm phục vụ việc giao dịch với ngân hàng. Báo cáo lấy số liệu từ các chứng từ thanh toán trong hệ thống.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: [?]. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Mẫu in được tạo từ chứng từ thanh toán.
Mỗi chứng từ được chọn sẽ sinh ra các dòng dựa trên cấu trúc của mẫu in `unc_vietinbank_a5_template_pdf`.
Các dòng trong mẫu in được hiển thị hoặc ẩn dựa trên các điều kiện logic trong mẫu.
Các dòng con được lọc theo các điều kiện cụ thể được định nghĩa trong mẫu in.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Phần đầu
Báo cáo bao gồm các hàng tiêu đề cột và các ô gộp.

Phần thân
Báo cáo hiển thị các dòng dữ liệu dựa trên thứ tự chứng từ được chọn.

Phần cuối
Chưa xác định [?].

## 7. Các cột
Không có cột khai báo tĩnh [?]. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Mức tin cậy: [UI]

### Báo cáo UNC - Vietinbank (A5)

Báo cáo này được sử dụng để in chứng từ thanh toán theo mẫu của ngân hàng Vietinbank.

#### Xem trực tiếp trên màn hình
Hệ thống hiển thị dữ liệu thanh toán dựa trên các thông tin từ chứng từ thanh toán.

#### In PDF
Mẫu in được thiết kế để hiển thị thông tin thanh toán theo định dạng của Vietinbank.

#### Xuất Excel
Hệ thống xuất dữ liệu thanh toán ra file Excel.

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
#### Vì sao báo cáo không có dòng tổng?
Báo cáo không có dòng tổng riêng vì hệ thống in theo chứng từ đang chọn.

#### Vì sao báo cáo không có số dư đầu kỳ và cuối kỳ?
Báo cáo không có dòng tổng riêng vì hệ thống in theo sử dụng dữ liệu từ chứng từ thanh toán đang chọn.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
