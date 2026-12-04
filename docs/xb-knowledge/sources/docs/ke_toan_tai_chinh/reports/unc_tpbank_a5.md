---
title: UNC - TPBank (A5)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_account_reports:action_print_unc_tpbank_a5_template_pdf
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# UNC - TPBank (A5)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo UNC - TPBank (A5) được sử dụng để lập chứng từ thanh toán cho ngân hàng TPBank. Kế toán sử dụng báo cáo này để đối soát dữ liệu và in mẫu chứng từ thanh toán chuẩn của ngân hàng. Số liệu trong báo cáo được lấy từ các bút toán thanh toán.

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
*   Các dòng dữ liệu được lọc và hiển thị dựa trên các điều kiện xác định trong mẫu in.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo gồm các phần sau:

Phần đầu
Bao gồm tiêu đề và các hàng tiêu đề cột. Các cột được nhóm và gộp tiêu đề theo mẫu in.

Phần thân
Bao gồm các dòng dữ liệu của chứng từ được chọn. Thứ tự hiển thị dòng dựa trên thứ tự chứng từ được chọn.

Phần cuối
Báo cáo không có dòng tổng.

Báo cáo hiển thị các cột theo mẫu in.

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
Báo cáo in theo chứng từ đang chọn. Không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
