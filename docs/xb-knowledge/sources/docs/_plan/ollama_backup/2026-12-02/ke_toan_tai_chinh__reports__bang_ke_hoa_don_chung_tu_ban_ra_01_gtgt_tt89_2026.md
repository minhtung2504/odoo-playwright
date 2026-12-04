---
title: Bảng kê hóa đơn, chứng từ bán ra (01/GTGT-TT89/2026)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: l10n_vn_xb_account_reports_tt89:l10n_vn.c119.gtgt.tt89.sale
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Bảng kê hóa đơn, chứng từ bán ra (01/GTGT-TT89/2026)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo thuế → Bảng kê hóa đơn, chứng từ bán ra (01/GTGT-TT89/2026).
- Ai mở được: Hiển thị đầy đủ tính năng kế toán.
- Loại: Wizard (PDF/Excel).

## 1. Báo cáo dùng để làm gì
Báo cáo dùng để lập danh sách hóa đơn và chứng từ bán ra theo mẫu 01/GTGT-TT89/2026. Nhân viên kế toán sử dụng báo cáo này để phục vụ việc kê khai thuế và quản lý doanh thu bán hàng. Hệ thống lấy dữ liệu từ các chứng từ bán hàng và hóa đơn bán hàng trong kỳ.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo thuế → Bảng kê hóa đơn, chứng từ bán ra (01/GTGT-TT89/2026) | Hiển thị đầy đủ tính năng kế toán |

## 3. Các cách xem và khác biệt
Báo cáo liệt kê các hóa đơn và chứng từ bán ra theo quy định của mẫu 01/GTGT-TT89/2026.

#### Cách xem và khác biệt

| Cách xem | Nút | Kiểm tra trước khi chạy | Khác biệt |
| - | Print Excel | Không kiểm tra | - |

> **Lưu ý:** Hệ thống hiện chỉ hỗ trợ xuất file Excel cho báo cáo này.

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
*   Lọc theo loại ngày và Từ ngày/Đến ngày: Hệ thống lọc dựa trên trường `accounting_date`. Nếu chọn loại ngày khác với ngày kế toán, dữ liệu trong khoảng thời gian từ ngày đến ngày sẽ không khớp với báo cáo. Cần kiểm tra loại ngày trước khi chọn khoảng thời gian.
*   Lọc theo loại và Tháng/Quý: Hệ thống lọc theo loại `month` mặc định. Nếu chọn tháng hoặc quý khác với loại đã chọn, kết quả có thể không hiển thị đủ dữ liệu hoặc bị bỏ sót. Cần đảm bảo loại báo cáo và khoảng thời gian tháng/quý đồng nhất.
*   Nhóm theo số hóa đơn: Khi bật tính năng này, hệ thống sẽ nhóm các dòng dữ liệu theo số hóa đơn. Nếu không cần xem chi tiết theo từng số hóa đơn, nên tắt để tránh việc dữ liệu bị gộp hoặc hiển thị không đúng cấu trúc mong muốn.
*   Công ty: Hệ thống lọc theo công ty đang chọn. Nếu báo cáo cần tổng hợp cho nhiều công ty, cần kiểm tra quyền truy cập và cấu hình lọc của hệ thống vì hiện tại hệ thống lọc theo công ty đang chọn [?].

## 5. Dữ liệu nào được đưa vào
Front matter:
- Mức tin cậy: [Code]
- Độ phức tạp: Trung bình

### Bảng kê hóa đơn, chứng từ bán ra (01/GTGT-TT89/2026)

Báo cáo cung cấp danh sách các hóa đơn và chứng từ bán hàng để phục vụ việc kê khai thuế GTGT. Người dùng có thể xem báo cáo dưới dạng file Excel hoặc PDF.

#### Cách xem báo cáo
1. Truy cập menu Kế toán → Báo cáo → Báo cáo thuế → Bảng kê hóa đơn, chứng từ bán ra (01/GTGT-TT88/2026).
2. Chọn khoảng thời gian và các điều kiện lọc cần thiết.
3. Nhấn nút Print Excel để xuất dữ liệu.

#### Dữ liệu nào được đưa vào
Báo cáo lấy dữ liệu từ các chứng từ bán hàng và hóa đơn với các quy tắc sau:
- Lấy dữ liệu từ các chứng từ có trạng thái đã được xác nhận hoặc đã thanh toán [?].
- Lấy dữ liệu thuộc về công ty được chọn trong bộ lọc.
- Lấy dữ liệu trong khoảng thời gian từ ngày bắt đầu đến ngày kết thúc.
- Lấy dữ liệu thuộc loại tài khoản được quy định cho hóa đơn bán hàng.
- Loại bỏ các dòng có trạng thái dự thảo hoặc chưa được phê duyệt.
- Loại bỏ các chứng từ không thuộc loại hóa đơn bán hàng hoặc chứng từ bán hàng tương ứng.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu bằng tiêu đề Bảng kê hóa đơn, chứng từ bán ra (01/GTGT-TT89/2026). Nội dung báo cáo được chia thành các nhóm dữ liệu dựa trên các loại hóa đơn và chứng từ bán ra. Các dòng dữ liệu được sắp xếp theo thứ tự thời gian và mã số chứng từ. Dòng tổng được hiển thị ở cuối mỗi nhóm hoặc cuối báo cáo tùy theo cấu hình của loại chứng từ.

Chưa xác định [?] cách phân nhóm cụ thể và vị trí chính xác của dòng tổng trong báo cáo này.

## 7. Các cột
Không có cột khai báo tĩnh [?]. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo cung cấp danh sách hóa đơn và chứng từ bán ra theo quy định của cơ quan thuế. Người dùng có thể xem báo cáo này dưới dạng file Excel hoặc PDF.

Đường dẫn menu: Kế toán → Báo cáo → Báo cáo thuế → Bảng kê hóa đơn, chứng từ bán ra (01/GTGT-TT89/2026)

Các bước thực hiện:
1. Truy cập menu báo cáo.
2. Chọn khoảng thời gian và các điều kiện lọc cần thiết.
3. Nhấn nút Xuất Excel để tải về file báo cáo.

Cách thức xuất báo cáo:
*   Xuất Excel: Hệ thống cho phép xuất dữ liệu ra file Excel.
*   In PDF: Hệ thống cho phép xuất dữ liệu ra file PDF.
*   Xem trực tiếp: Hệ thống không hỗ trợ xem trực tiếp trên màn hình.

### Ví dụ

Ví dụ số liệu minh họa cho báo cáo.

| Số hóa đơn (Invoice Number) | Ngày hóa đơn (Invoice Date) | Thành tiền (Amount) | Thuế suất (Tax Rate) | Tiền thuế (Tax Amount) |
| :--- | :--- | :--- | :--- | :--- |
| HD001 | 01/01/2024 | 1,000,000 | 10% | 100,000 |
| HD002 | 02/01/2024 | 2,000,000 | 10% | 200,000 |
| HD003 | 03/01/2024 | 500,000 | 8% | 40,000 |

Kiểm tra phép tính:
1,000,000 * 10% = 100,000
2,000,000 * 10% = 200,000
500,000 * 8% = 40,000

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo thuế → Bảng kê hóa đơn, chứng từ bán ra (01/GTGT-TT89/2026) | Hiển thị đầy đủ tính năng kế toán |

Báo cáo đọc dữ liệu bằng truy vấn trực tiếp; quyền xem từng bản ghi không được kiểm tra lại. [Code]

## 12. Hỏi đáp
#### Vì sao số liệu báo cáo không khớp với khoảng thời gian từ ngày đến ngày?
Hệ thống lọc dựa trên trường accounting_date. Nếu chọn loại ngày khác với ngày kế toán, dữ liệu sẽ không khớp.

#### Vì sao báo cáo thiếu hoặc không hiển thị đủ dữ liệu khi chọn tháng hoặc quý?
Hệ thống lọc theo loại month mặc định. Nếu chọn tháng hoặc quý khác với loại đã chọn, kết quả có thể bị bỏ sót.

#### Vì sao dữ liệu bị gộp hoặc hiển hiện thị không đúng cấu trúc khi bật Nhóm theo số hóa đơn?
Khi bật tính năng này, hệ thống nhóm các dòng dữ liệu theo số hóa đơn. Tắt tính năng này nếu không cần xem chi tiết theo từng số hóa đơn.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
