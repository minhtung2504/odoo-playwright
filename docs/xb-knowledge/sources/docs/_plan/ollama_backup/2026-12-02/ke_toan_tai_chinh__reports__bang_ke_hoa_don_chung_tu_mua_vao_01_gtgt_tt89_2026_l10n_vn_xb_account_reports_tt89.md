---
title: Bảng kê hóa đơn, chứng từ mua vào (01/GTGT-TT89/2026)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: l10n_vn_xb_account_reports_tt89:l10n_vn.c119.gtgt.tt89
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Bảng kê hóa đơn, chứng từ mua vào (01/GTGT-TT89/2026)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo thuế → Bảng kê hóa đơn, chứng từ mua vào (01/GTGT-TT89/2026).
- Ai mở được: Hiển thị đầy đủ tính năng kế toán.
- Loại: Wizard (PDF/Excel).

## 1. Báo cáo dùng để làm gì
Báo cáo Bảng kê hóa đơn, chứng từ mua vào (01/GTGT-TT89/2026) dùng để tổng hợp danh mục hóa đơn và chứng từ mua hàng hóa, dịch vụ trong kỳ tính thuế. Nhân viên kế toán sử dụng báo cáo này để phục vụ việc kê khai thuế GTGT và đối chiếu dữ liệu mua vào. Báo cáo lấy dữ liệu từ các chứng từ mua vào trong hệ thống. Báo cáo tuân thủ mẫu biểu quy định tại mẫu 01/GTGT-TT89/2026.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo thuế → Bảng kê hóa đơn, chứng từ mua vào (01/GTGT-TT89/2026) | Hiển thị đầy đủ tính năng kế toán |
| Kế toán → Báo cáo → Báo cáo thuế → Bảng kê hóa đơn, chứng từ mua vào (01/GTGT-TT89/2026) | Hiển thị đầy đủ tính năng kế toán |

## 3. Các cách xem và khác biệt
| Cách xem | Nút | Kiểm tra trước khi chạy | Khác biệt |
| :--- | :--- | :--- | :--- |
| Xuất Excel | Print Excel | Không kiểm tra | - |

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
*   Lọc theo Công ty và Loại: Hệ thống lọc theo Công ty đang chọn và Loại là tháng. Nếu người dùng muốn xem dữ liệu theo Quý nhưng không thay đổi loại, hệ thống vẫn chỉ hiển thị dữ liệu của tháng hiện tại. Để tránh, cần chọn đúng loại Quý trước khi xem.
*   Lọc theo Từ ngày và Đến ngày với Loại tháng: Khi chọn loại là tháng, hệ thống lọc theo tháng hiện tại. Việc chọn Từ ngày và Đến ngày trong cùng một tháng có thể không làm thay đổi kết quả nếu tháng đó đã được chọn làm loại mặc định. Cần kiểm tra xem hệ thống có ưu tiên lọc theo khoảng ngày hay lọc theo loại tháng trước. [?]
*   Lọc theo Loại và Tháng/Quý: Hệ thống lọc theo loại tháng và tháng hiện tại. Nếu người dùng chọn loại Quý nhưng không đổi tháng, hệ thống vẫn hiển thị dữ liệu của tháng hiện tại. Cần chọn đúng loại Quý và đảm bảo tháng hiển thị khớp với kỳ báo cáo.
*   Lọc theo Loại ngày và các mốc thời gian: Hệ thống lọc theo ngày kế toán (`accounting_date`). Nếu người dùng chọn Từ ngày/Đến ngày nhưng dữ liệu có ngày ghi nhận khác với ngày kế toán, dữ liệu sẽ bị loại bỏ. Cần xác định rõ loại ngày đang sử dụng trong báo cáo để chọn khoảng ngày chính xác. [?]

## 5. Dữ liệu nào được đưa vào
Dữ liệu được đưa vào báo cáo bao gồm:
- Dữ liệu từ các chứng từ mua hàng và hóa đơn mua vào.
- Các chứng từ có trạng thái đã thanh toán hoặc đã ghi nhận.
- Chứng từ thuộc công ty được chọn trong bộ lọc.
- Chứng từ nằm trong khoảng thời gian được chọn.
- Chứng từ có loại tài khoản thuộc loại tài khoản mua hàng.
- Loại bỏ các chứng từ có trạng thái dự thảo hoặc chưa được phê duyệt.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu bằng tiêu đề Bảng kê hóa đơn, chứng từ mua vào (01/GTGT-TT89/2026).

Nội dung báo cáo được chia thành các khối dữ liệu dựa trên thông tin hóa đơn và chứng từ mua vào. Các dòng dữ liệu được sắp xếp theo thứ tự thời gian và mã số chứng từ.

Dòng tổng nằm ở cuối báo cáo.

## 7. Các cột
Không có cột khai báo tĩnh [?]. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Số hóa đơn (Invoice Number) | Ngày hóa đơn (Invoice Date) | Tên đơn vị bán hàng (Supplier Name) | Thành tiền (Amount) | Thuế suất (Tax Rate) | Tiền thuế (Tax Amount) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| HD001 | 01/01/2026 | Công ty A | 1,000,000 | 10% | 100,000 |
| HD002 | 02/01/2026 | Công ty B | 2,000,000 | 10% | 200,000 |
| HD003 | 03/01/2026 | Công ty C | 5,000,000 | 8% | 400,000 |

Kiểm tra phép tính:
1,000,000 * 10% = 100,000
2,000,000 * 10% = 200,000
5,000,000 * 8% = 400,000

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo thuế → Bảng kê hóa đơn, chứng từ mua vào (01/GTGT-TT89/2026) | Hiển thị đầy đủ tính năng kế toán |
| Kế toán → Báo cáo → Báo cáo thuế → Bảng kê hóa đơn, chứng từ mua vào (01/GTGT-TT89/2026) | Hiển thị đầy đủ tính năng kế toán |

Báo cáo đọc dữ liệu bằng truy vấn trực tiếp; quyền xem từng bản ghi không được kiểm tra lại. [Code]

## 12. Hỏi đáp
#### Vì sao báo cáo thiếu dữ liệu khi chọn loại là tháng nhưng chọn Từ ngày và Đến ngày trong cùng một tháng?
Hệ thống lọc theo loại tháng mặc định. Cần kiểm tra xem hệ thống ưu tiên lọc theo khoảng ngày hay lọc theo loại tháng trước [?].

#### Vì sao báo cáo chỉ hiển thị dữ liệu của tháng hiện tại khi chọn loại Quý nhưng không đổi tháng?
Hệ thống lọc theo loại tháng và tháng hiện tại. Người dùng cần chọn đúng loại Quý và đảm bảo tháng hiển thị khớp với kỳ báo cáo.

#### Vì sao dữ liệu bị loại bỏ khi chọn Từ ngày và Đến ngày?
Hệ thống lọc theo ngày kế toán (accounting_date). Dữ liệu có ngày ghi nhận khác với ngày kế toán sẽ bị loại bỏ.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
