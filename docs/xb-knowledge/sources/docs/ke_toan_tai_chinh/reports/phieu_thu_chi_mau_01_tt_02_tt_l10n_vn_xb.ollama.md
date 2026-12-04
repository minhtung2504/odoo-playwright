---
title: Phiếu Thu/Chi (Mẫu 01-TT/02-TT)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: l10n_vn_xb:act_report_account_payment
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Phiếu Thu/Chi (Mẫu 01-TT/02-TT)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Phiếu Thu/Chi (Mẫu 01-TT/02-TT) được sử dụng để ghi nhận và theo dõi các khoản thu, chi của đơn vị. Kế toán sử dụng báo cáo này để lập chứng từ theo mẫu quy định của pháp luật. Dữ liệu của báo cáo được trích xuất từ các chứng từ thanh toán.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Mức tin cậy: [Code]

### Dữ liệu nào được đưa vào
* In từ chứng từ loại Thanh toán.
* Vòng lặp qua danh sách các chứng từ được chọn để sinh dòng cho mẫu in.
* Hiển thị mã mẫu dựa trên loại giao dịch của chứng từ: nếu là loại vào thì hiển thị 01-TT, ngược lại hiển thị 02-TT.
* Hiển thị ngôn ngữ của người dùng hiện tại và thông tin chứng từ liên quan.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo gồm 3 phần chính:

Phần đầu
Bao gồm tiêu đề và các hàng tiêu đề cột. Các ô tiêu đề được gộp theo nhóm để hiển thị thông tin chung cho các cột con.

Phần thân
Bao gồm các dòng dữ liệu của chứng từ. Hệ thống duyệt qua danh sách các chứng từ được chọn và hiển thị thông tin của từng chứng từ. Thứ tự hiển thị dựa trên thứ tự chứng từ được chọn.

Phần cuối
[?] chưa xác định mẫu có dòng tổng hay không.

## 7. Các cột
Không có cột khai báo tĩnh [?]. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Báo cáo này được sử dụng để in chứng từ Phiếu Thu/Chi theo mẫu quy định. Hệ thống kiểm tra trạng thái của các chứng từ trước khi xuất báo cáo. Nếu có bất kỳ chứng từ nào đang ở trạng thái Nháp hoặc Đã hủy, hệ thống sẽ báo lỗi và yêu cầu người dùng thực hiện xác nhận hoặc hoàn tất chứng từ trước khi in.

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
#### Vì sao báo cáo không hiển thị dòng tổng?
Báo cáo này được sử dụng để in chứng từ Phiếu Thu/Chi theo mẫu quy định và không có dòng tổng riêng.

#### Vì sao báo cáo báo lỗi khi in?
Hệ thống kiểm tra trạng thái các chứng từ trước khi xuất báo cáo. Nếu có chứng từ nào ở trạng thái Nháp hoặc Đã hủy, hệ thống sẽ báo lỗi và yêu cầu xác nhận hoặc hoàn tất chứng từ trước khi in.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
