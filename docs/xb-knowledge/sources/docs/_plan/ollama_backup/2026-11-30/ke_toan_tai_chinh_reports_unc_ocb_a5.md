---
title: UNC - OCB (A5)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_account_reports:action_print_unc_ocb_a5_template_pdf
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# UNC - OCB (A5)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo UNC - OCB (A5) được sử dụng để kiểm tra và đối soát số dư các khoản vay của khách hàng. Nhân viên kế toán sử dụng báo cáo này để trích xuất dữ liệu từ các chứng từ liên quan đến khoản vay và các nghiệp vụ phát sinh trong kỳ. Báo cáo phục vụ việc lập báo cáo định kỳ theo quy định của ngân hàng.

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
- Các dòng dữ liệu có loại tài khoản thuộc loại được chọn trong bộ lọc.
- Các dòng dữ liệu có trạng thái là "Đã ghi sổ" (`posted`).
- Các dòng dữ liệu có trạng thái là "Đã hủy" (`cancel`) bị loại bỏ.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo UNC - OCB (A5) hiển thị danh sách các nghiệp vụ liên quan đến chứng từ. Báo cáo được chia thành các khối dữ liệu để phân loại nội dung. Thứ tự sắp xếp và vị trí các dòng tổng được quy định như sau:

- Thứ tự sắp xếp: [?]
- Vị trí dòng tổng: [?]
- Các khối báo cáo: [?]

Chưa xác định [?] cấu trúc chi tiết của báo cáo do thiếu dữ kiện về cách phân nhóm và quy tắc sắp xếp dòng.

## 7. Các cột
Không có cột khai báo tĩnh [?]. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.
Không có số dư đầu kỳ.
Không có số dư cuối kỳ.

## 9. Ví dụ
| Số phát sinh (Số phát sinh) | Số dư đầu kỳ (Số dư đầu kỳ) | Số dư cuối kỳ (Số dư cuối kỳ) |
| :--- | :--- | :--- |
| 100.000 | 50.000 | 150.000 |
| 200.000 | 100.000 | 300.000 |
| -50.000 | 20.000 | -30.000 |

Phép tính kiểm tra:
50.000 (Số dư đầu kỳ) + 100.000 (Số phát sinh) = 150.000 (Số dư cuối kỳ)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Vì sao báo cáo không có số dư đầu kỳ và cuối kỳ?
Báo cáo không có dòng tổng riêng, không có số dư đầu kỳ và không có số dư cuối kỳ.

#### Vì sao báo cáo không có bộ lọc?
Báo cáo in theo chứng từ đang chọn và không có bộ lọc.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
