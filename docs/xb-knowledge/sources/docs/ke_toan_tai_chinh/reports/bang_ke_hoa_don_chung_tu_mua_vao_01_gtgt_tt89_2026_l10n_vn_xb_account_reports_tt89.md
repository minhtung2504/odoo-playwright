---
title: Bảng kê hóa đơn, chứng từ mua vào (01/GTGT-TT89/2026)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: l10n_vn_xb_account_reports_tt89:l10n_vn.c119.gtgt.tt89
do_tin_cay: Code
cap_nhat: 2026-12-02
nguon: ollama
---
# Bảng kê hóa đơn, chứng từ mua vào (01/GTGT-TT89/2026)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-02 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo thuế → Bảng kê hóa đơn, chứng từ mua vào (01/GTGT-TT89/2026).
- Ai mở được: Hiển thị đầy đủ tính năng kế toán.
- Loại: Wizard (PDF/Excel).

## 1. Báo cáo dùng để làm gì
Báo cáo Bảng kê hóa đơn, chứng từ mua vào (01/GTGT-TT89/2026) được sử dụng để tổng hợp và liệt kê các hóa đơn, chứng từ mua hàng hóa và dịch vụ trong kỳ tính thuế. Bộ phận kế toán sử dụng báo cáo này để phục vụ việc kê khai thuế GTGT và đối chiếu dữ liệu mua vào. Báo cáo lấy dữ liệu từ các chứng từ mua hàng và hóa đơn đầu vào của doanh nghiệp, tuân thủ theo mẫu biểu 01/GTGT-TT89/2026.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo thuế → Bảng kê hóa đơn, chứng từ mua vào (01/GTGT-TT89/2026) | Hiển thị đầy đủ tính năng kế toán |
| Kế toán → Báo cáo → Báo cáo thuế → Bảng kê hóa đơn, chứng từ mua vào (01/GTGT-TT89/2026) | Hiển thị đầy đủ tính năng kế toán |

## 3. Các cách xem và khác biệt
Mức tin cậy: [UI]

### Bảng kê hóa đơn, chứng từ mua vào (01/GTGT-TT89/2026)

Báo cáo này cung cấp danh sách các hóa đơn và chứng từ mua hàng hóa, dịch vụ phục vụ cho việc kê khai thuế.

#### Cách xem và khác biệt

| Cách xem | Nút | Kiểm tra trước khi chạy | Khác biệt |
| - | Print Excel | Không kiểm tra | - |

> **Lưu ý:** Hệ thống hiện chỉ hỗ trợ xuất báo cáo dưới dạng Excel.

Đường dẫn menu:
Kế toán → Báo cáo → Báo cáo thuế → Bảng kê hóa đơn, chứng từ mua vào (01/GTGT-TT89/2026)

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc | Mặc định | Hệ thống lọc thế nào | Ảnh hưởng |
|---|---|---|---|
| Công ty | Công ty đang chọn | [?] | [?] |
| Từ ngày | - | [?] | [?] |
| Đến ngày | - | [?] | [?] |
| Loại | month | [?] | [?] |
| Tháng (ẩn theo điều kiện) | 1 | [?] | [?] |
| Quý (ẩn theo điều kiện) | I | [?] | [?] |
| Lọc theo loại ngày | accounting_date | [?] | [?] |

### 4.1 Tổ hợp bộ lọc dễ nhầm
*   Lọc theo loại ngày là Ngày kế toán và chọn Tháng/Quý: Hệ thống lọc dựa trên trường Ngày kế toán (`accounting_date`). Nếu người dùng chọn Tháng hoặc Quý nhưng không chọn ngày cụ thể, hệ thống sẽ lấy toàn bộ dữ liệu trong tháng/quý đó của năm hiện tại. Kiểm tra xem có dữ liệu của các năm khác trong cùng tháng/quý đó không.
*   Lọc theo loại ngày là Ngày chứng từ và chọn Tháng/Quý: Hệ thống lọc dựa trên trường Ngày chứng thư. Nếu người dùng chọn Tháng hoặc Quý, hệ thống sẽ lấy toàn bộ dữ liệu trong tháng/quý đó của năm hiện tại. Ngày chứng từ và ngày kế toán có thể khác nhau tùy vào quy định của doanh nghiệp.
*   Lọc theo loại ngày là Ngày kế toán và chọn Loại là tháng: Hệ thống lọc dựa trên trường Ngày kế toán và lọc theo tháng. Nếu người dùng chọn loại là tháng, hệ thống sẽ hiển thị dữ liệu của tháng đó. Xác nhận loại tháng được chọn khớp với khoảng thời gian cần báo cáo.
*   Lọc theo loại ngày là Ngày chứng từ và chọn Loại là tháng: Hệ thống lọc dựa trên trường Ngày chứng từ và lọc theo tháng. Nếu người dùng chọn loại là tháng, hệ thống sẽ hiển thị dữ liệu của tháng đó. Ngày chứng từ và ngày kế toán có thể khác nhau tùy vào quy định của doanh nghiệp.
*   Lọc theo loại ngày là Ngày kế toán và chọn Tháng/Quý khi không chọn ngày cụ thể: Hệ thống lọc dựa trên trường Ngày kế toán và lọc theo tháng/quý. Nếu người dùng không chọn ngày cụ thể, hệ thống sẽ lấy toàn bộ dữ liệu trong tháng/quý đó của năm hiện tại. Kiểm tra xem có dữ liệu của các năm khác trong cùng tháng/quý đó không.

## 5. Dữ liệu nào được đưa vào
*   Lấy dữ liệu từ các chứng từ mua hàng và hóa đơn mua vào.
*   Lấy các chứng từ có trạng thái đã thanh toán hoặc đã ghi nhận.
*   Lọc theo công ty, khoảng ngày và loại tài khoản theo cấu hình của báo cáo.
*   Chỉ bao gồm các chứng từ thuộc loại tài khoản mua hàng và dịch vụ.
*   Loại bỏ các chứng từ không thuộc phạm vi báo cáo thuế mua vào.
*   Chưa xác định [?] điều kiện loại bỏ cụ thể cho các loại chứng từ khác.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu bằng phần tiêu đề và các thông tin định danh báo cáo. Nội dung báo cáo được chia thành các khối dữ liệu dựa trên các loại chứng từ mua vào.

Các dòng dữ liệu được sắp xếp theo thứ tự thời gian và mã số chứng từ. Các dòng tổng được hiển thị tại cuối mỗi nhóm hoặc cuối báo cáo tùy theo cấu trúc nhóm dữ liệu.

Chưa xác định [?] cách báo cáo chia khối hoặc nhóm cụ thể và vị trí chính xác của dòng tổng.

## 7. Các cột
Không có cột khai báo tĩnh [?]. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Chưa lập ví dụ vì chưa trích được bảng cột [?]. Chạy report_template_extract.py --all-print rồi viết lại.

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo thuế → Bảng kê hóa đơn, chứng từ mua vào (01/GTGT-TT89/2026) | Hiển thị đầy đủ tính năng kế toán |
| Kế toán → Báo cáo → Báo cáo thuế → Bảng kê hóa đơn, chứng từ mua vào (01/GTGT-TT89/2026) | Hiển thị đầy đủ tính năng kế toán |

Báo cáo đọc dữ liệu bằng truy vấn trực tiếp; quyền xem từng bản ghi không được kiểm tra lại. [Code]

## 12. Hỏi đáp
#### Vì sao báo cáo thiếu dữ liệu của các năm khác trong cùng tháng/quý?
Hệ thống lọc dựa trên trường Ngày kế toán hoặc Ngày chứng từ tùy theo lựa chọn của người dùng. Khi chọn Tháng hoặc Quý mà không chọn ngày cụ thể, hệ thống chỉ lấy dữ liệu của năm hiện tại.

#### Vì sao báo cáo thiếu dữ liệu khi chọn Loại là tháng?
Hệ thống lọc dựa trên trường Ngày kế toán hoặc Ngày chứng từ tùy theo lựa chọn của người dùng. Người dùng cần xác nhận loại tháng được chọn khớp với khoảng thời gian cần báo cáo.

#### Vì sao báo cáo thiếu dữ liệu khi chọn loại ngày là Ngày chứng từ?
Ngày chứng từ và ngày kế toán có thể khác nhau tùy vào quy định của doanh nghiệp.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
