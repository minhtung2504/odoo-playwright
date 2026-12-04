---
title: UNC - Techcombank (A5)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_account_reports:action_print_unc_techcombank_a5_template_pdf
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# UNC - Techcombank (A5)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo UNC - Techcombank (A5) được sử dụng để lập chứng từ ủy nhiệm chi gửi cho ngân hàng Techcombank. Nhân viên kế toán sử dụng báo cáo này để trích xuất dữ liệu từ các bút toán thanh toán nhằm phục vụ việc chuyển tiền. Báo cáo lấy dữ liệu từ các chứng từ thanh toán trong hệ thống.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: [?]. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Mẫu in này được thiết lập để in từ chứng từ thanh toán.

Hệ thống duyệt qua danh sách các chứng từ thanh toán được chọn để tạo ra các dòng dữ liệu cho báo cáo.

Mẫu in không chứa điều kiện ẩn/hiện hoặc lọc dòng con nào dựa trên dữ liệu nghiệp vụ.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Mức tin cậy: [Code]

### Cấu trúc báo cáo và thứ tự sắp xếp

Báo cáo UNC - Techcombank (A5) được thiết kế để hiển thị thông tin thanh toán theo mẫu chuẩn của ngân hàng Techcombank.

#### Phần đầu
Phần đầu của báo cáo bao gồm các hàng tiêu đề và các ô gộp để định danh thông tin chung của chứng từ.

#### Phần thân
Phần thân của báo cáo hiển thị danh sách các dòng dữ liệu phát sinh. Thứ tự hiển thị của các dòng được sắp xếp theo thứ tự của chứng từ được chọn.

#### Phần cuối
Báo cáo không có dòng tổng.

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
#### Vì sao báo cáo không có dòng tổng?
Báo cáo in theo chứng từ đang chọn. Không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
