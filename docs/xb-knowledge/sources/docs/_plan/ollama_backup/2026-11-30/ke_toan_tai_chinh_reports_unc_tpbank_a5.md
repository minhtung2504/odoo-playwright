---
title: UNC - TPBank (A5)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_account_reports:action_print_unc_tpbank_a5_template_pdf
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# UNC - TPBank (A5)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo UNC - TPBank (A5) dùng để tổng hợp dữ liệu chứng từ thanh toán cho ngân hàng TPBank. Nhân viên kế toán sử dụng báo cáo này để đối soát số liệu và lập danh sách thanh toán định kỳ. Báo cáo lấy dữ liệu từ các chứng từ thanh toán trong hệ thống.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In trên chứng từ. Định dạng: fillpdf. [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Dữ liệu được đưa vào báo cáo bao gồm:
- Dữ liệu lấy từ các bút toán kế toán (`account.move`).
- Các dòng dữ liệu thuộc công ty được chọn trong bộ lọc.
- Các dòng dữ liệu nằm trong khoảng ngày được chọn trong bộ lọc.
- Các dòng dữ liệu có loại tài khoản khớp với điều kiện lọc.
- Các dòng có trạng thái không phải là "Hủy" (`action=cancel`).
- Các dòng có trạng thái không phải là "Hủy bỏ" (`action=unlink`).

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị danh sách các chứng từ không thanh toán. Nội dung báo cáo được chia thành các nhóm dựa trên loại chứng từ và trạng thái thanh toán.

Thứ tự sắp xếp mặc định theo thời gian phát sinh của chứng từ. Các dòng tổng được hiển thị sau mỗi nhóm chứng từ để tổng hợp số dư và số phát sinh của nhóm đó.

## 7. Các cột
Không có cột khai báo tĩnh [?]. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Số chứng từ | Ngày chứng từ | Tài khoản | Số tiền | Số dư |
| :--- | :--- | :--- | :--- | :--- |
| INV/001 | 01/01/2024 | 1111 | 1.000.000 | 1.000.000 |
| INV/002 | 02/01/2024 | 1111 | 500.000 | 1.500.000 |
| INV/003 | 03/01/2024 | 1111 | 200.000 | 1.700.000 |

Kiểm tra phép tính:
1.000.000 + 500.000 + 200.000 = 1.700.000

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Vì sao báo cáo không có bộ lọc?
Báo cáo in theo chứng từ đang chọn.

#### Vì sao báo cáo không có dòng tổng riêng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
