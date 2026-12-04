---
title: UNC - SHB (A5)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_account_reports:action_print_unc_shb_a5_template_pdf
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# UNC - SHB (A5)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo UNC - SHB (A5) được sử dụng để lập chứng từ thanh toán cho khách hàng hoặc nhà cung cấp. Nhân viên kế toán sử dụng báo cáo này để kiểm tra và đối chiếu số liệu thanh toán từ các bút toán thanh toán. Dữ liệu của báo cáo được lấy từ các chứng từ thanh toán trong hệ thống.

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
*   Dữ liệu được trích xuất từ loại chứng từ thanh toán.
*   Mỗi chứng từ thanh toán được chọn sẽ sinh ra các dòng dữ liệu tương ứng trong mẫu in.
*   Mẫu in hiển thị thông tin dựa trên cấu trúc của mẫu `UNC_SHB`.
*   Các dòng dữ liệu được lọc và hiển thị dựa trên các điều kiện định nghĩa trong mẫu in `unc_shb_a5_template_pdf`.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Mức tin cậy: [UI]

### Cấu trúc báo cáo và thứ tự sắp xếp

Báo cáo UNC - SHB (A5) được thiết kế để in chứng từ với cấu trúc gồm ba phần:

Phần đầu
Phần này bao gồm các hàng tiêu đề cột và các ô gộp để định danh thông tin chung của chứng từ.

Phần thân
Phần này hiển thị danh sách các dòng dữ liệu. Thứ tự hiển thị của các dòng được sắp xếp theo thứ tự chứng từ được chọn.

Phần cuối
Mẫu in không có dòng tổng.

## 7. Các cột
Không có cột khai báo tĩnh [?]. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Mức tin cậy: [Code]

### Báo cáo UNC - SHB (A5)

Báo cáo này được sử dụng để in chứng từ với mẫu in được định nghĩa trong hệ thống.

#### Xem trực tiếp trên màn hình
Không có dữ kiện về việc xem trực tiếp trên màn hình.

#### In PDF
Báo cáo hiển thị mẫu in `UNC_SHB`.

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
#### Vì sao báo cáo không có dòng tổng riêng?
Hệ thống không định nghĩa dòng tổng riêng cho báo cáo này. Xem tại mục Dòng tổng, số dư đầu kỳ và cuối kỳ.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
