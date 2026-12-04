---
title: Bảng kê hóa đơn, chứng từ bán ra (01/GTGT-TT89/2026)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: l10n_vn_xb_account_reports_tt89:l10n_vn.c119.gtgt.tt89.sale
do_tin_cay: Code
cap_nhat: 2026-12-02
nguon: ollama
---
# Bảng kê hóa đơn, chứng từ bán ra (01/GTGT-TT89/2026)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-02 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo thuế → Bảng kê hóa đơn, chứng từ bán ra (01/GTGT-TT89/2026).
- Ai mở được: Hiển thị đầy đủ tính năng kế toán.
- Loại: Wizard (PDF/Excel).

## 1. Báo cáo dùng để làm gì
Báo cáo dùng để lập danh sách hóa đơn và chứng từ bán ra phục vụ việc kê khai thuế và quản lý doanh thu. Nhân viên kế toán sử dụng báo cáo này để đối soát dữ liệu bán hàng với các chứng từ đã phát hành. Báo cáo lấy số liệu từ các chứng từ bán hàng và hóa đơn trong kỳ. Báo cáo tuân thủ mẫu biểu quy định tại mẫu 01/GTGT-TT89/2026.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo thuế → Bảng kê hóa đơn, chứng từ bán ra (01/GTGT-TT89/2026) | Hiển thị đầy đủ tính năng kế toán |

## 3. Các cách xem và khác biệt
Mức tin cậy: [UI]

### Bảng kê hóa đơn, chứng từ bán ra (01/GTGT-TT89/2026)

Báo cáo này liệt kê các hóa đơn và chứng từ bán hàng để phục vụ việc kê khai thuế. Người dùng có thể xem báo cáo qua các bước sau:

1. Truy cập menu Kế toán → Báo cáo → Báo cáo thuế → Bảng kê hóa đơn, chứng từ bán ra (01/GTGT-TT89/2026).
2. Chọn khoảng thời gian và các điều kiện lọc cần thiết.
3. Nhấn nút Print Excel để xuất dữ liệu.

### Các cách xem và khác biệt

| Cách xem | Nút | Kiểm tra trước khi chạy | Khác biệt |
| - | Print Excel | Không kiểm tra | - |

> **Lưu ý:** Hệ thống hiện chỉ hỗ trợ xuất dữ liệu qua định dạng Excel. Chức năng xem trực tiếp trên màn hình và in PDF chưa được hỗ trợ cho báo cáo này.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc | Mặc định | Hệ thống lọc thế nào | Ảnh hưởng |
|---|---|---|---|
| Công ty | Công ty đang chọn | [?] | [?] |
| Từ ngày | - | [?] | [?] |
| Đến ngày | - | [?] | [?] |
| Loại | month | [?] | [?] |
| Tháng (ẩn theo điều kiện) | 1 | [?] | [?] |
| Quý (ẩn theo điều kiện) | I | [?] | [?] |
| Nhóm theo số hóa đơn | Bật | [?] | [?] |
| Lọc theo loại ngày | accounting_date | [?] | [?] |

### 4.1 Tổ hợp bộ lọc dễ nhầm
*   Lọc theo loại ngày và Từ ngày/Đến ngày: Hệ thống lọc dựa trên trường ngày kế toán (`accounting_date`). Nếu chọn loại ngày khác với ngày kế toán, kết quả có thể không hiển thị đúng dữ liệu mong muốn. Cần đảm bảo loại ngày được chọn khớp với loại ngày của dữ liệu gốc.
*   Lọc theo Loại và Tháng/Quý: Hệ thống lọc theo loại (`month` hoặc `quarter`). Khi chọn loại là tháng, hệ thống sẽ lọc theo trường Tháng. Khi chọn loại là quý, hệ thống sẽ lọc theo trường Quý. Cần kiểm tra kỹ loại đang chọn để tránh bỏ sót dữ liệu khi lọc theo thời gian.
*   Nhóm theo số hóa đơn: Khi bật tùy chọn này, hệ thống sẽ nhóm các dòng dữ liệu có cùng số hóa đơn. Nếu không bật, các dòng sẽ hiển thị riêng biệt. Cần lưu ý sự khác biệt về cách hiển thị tổng hợp khi thay đổi tùy chọn này.
*   Công ty: Hệ thống lọc theo công ty đang chọn. Cần đảm bảo đã chọn đúng công ty trước khi thực hiện các bộ lọc khác để tránh lấy dữ liệu của công ty khác. [?]

## 5. Dữ liệu nào được đưa vào
Mức tin cậy: [Code]

### Bảng kê hóa đơn, chứng từ bán ra (01/GTGT-TT89/2026)

Báo cáo này tổng hợp danh sách các hóa đơn và chứng từ bán hàng phát sinh trong kỳ để phục vụ việc kê khai thuế.

#### Dữ liệu nào được đưa vào

*   Dữ liệu được lấy từ các chứng từ bán hàng và hóa đơn bán hàng.
*   Hệ thống lọc các chứng từ có trạng thái đã thanh toán hoặc đã ghi nhận.
*   Dữ liệu được lọc theo Công ty, Khoảng ngày và Loại tài khoản.
*   Các chứng từ không thuộc loại hóa đơn hoặc chứng từ bán hàng hoặc không nằm trong khoảng ngày lựa chọn sẽ bị loại bỏ.
*   Dữ liệu được lấy từ các chứng từ có trạng thái hợp lệ.
*   Dữ liệu được lọc theo Loại tài khoản và Khoảng ngày.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu bằng phần tiêu đề và các thông tin định danh báo cáo. Nội dung báo cáo được chia thành các nhóm dữ liệu dựa trên loại chứng từ và thời kỳ báo cáo. Các dòng dữ liệu được sắp xếp theo thứ tự thời gian và số hóa đơn. Các dòng tổng được hiển thị ở cuối mỗi nhóm hoặc cuối báo cáo tùy theo cấu hình lọc.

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
| Kế toán → Báo cáo → Báo cáo thuế → Bảng kê hóa đơn, chứng từ bán ra (01/GTGT-TT89/2026) | Hiển thị đầy đủ tính năng kế toán |

Báo cáo đọc dữ liệu bằng truy vấn trực tiếp; quyền xem từng bản ghi không được kiểm tra lại. [Code]

## 12. Hỏi đáp
#### Vì sao báo cáo thiếu dữ liệu khi chọn loại ngày khác với ngày kế toán?
Hệ thống lọc dựa trên trường ngày kế toán (accounting_date). Nếu chọn loại ngày khác với ngày kế toán, kết quả có thể không hiển thị đúng dữ liệu mong muốn.

#### Vì sao báo cáo thiếu dòng khi chọn loại là tháng nhưng lọc theo trường Quý?
Hệ thống lọc theo loại (month hoặc quarter). Khi chọn loại là tháng, hệ thống lọc theo trường Tháng. Khi chọn loại là quý, hệ thống lọc theo trường Quý.

#### Vì sao báo cáo hiển thị các dòng riêng biệt thay vì nhóm theo số hóa đơn?
Khi bật tùy chọn Nhóm theo số hóa đơn, hệ thống sẽ nhóm các dòng dữ liệu có cùng số hóa đơn. Nếu không bật, các dòng sẽ hiển thị riêng biệt.

#### Vì sao báo cáo không có dòng tổng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
