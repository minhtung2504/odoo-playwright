---
title: Thẻ Tài sản cố định (S23-DN)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: S23-DN
report_id: l10n_vn_xb_account_reports_tt200:l10n_vn.s23dn.fixed.asset.card
do_tin_cay: Code
cap_nhat: 2026-12-02
nguon: ollama
---
# Thẻ Tài sản cố định (S23-DN)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-02 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo TSCĐ và CCCD → Thẻ Tài sản cố định (S23-DN).
- Ai mở được: Hiển thị đầy đủ tính năng kế toán; Quản trị viên thanh toán.
- Loại: Wizard (PDF/Excel).

## 1. Báo cáo dùng để làm gì
Báo cáo Thẻ Tài sản cố định (S23-DN) được sử dụng để quản lý và theo dõi thông tin chi tiết của từng tài sản cố định trong danh mục tài sản của doanh nghiệp. Bộ phận kế toán và quản lý tài sản sử dụng báo cáo này để trích xuất dữ liệu tài sản phục vụ việc kiểm kê và quản lý nội bộ. Báo cáo lấy dữ liệu từ các chứng từ liên quan đến tài sản cố định và các thông tin định danh tài sản trong hệ thống.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo TSCĐ và CCCD → Thẻ Tài sản cố định (S23-DN) | Hiển thị đầy đủ tính năng kế toán; Quản trị viên thanh toán |

## 3. Các cách xem và khác biệt
Báo cáo Thẻ Tài sản cố định (S23-DN) được sử dụng để quản lý và theo dõi thông tin chi tiết của tài sản cố định trong hệ thống.

Đường dẫn menu: Kế toán → Báo cáo → Báo cáo TSCĐ và CCCD → Thẻ Tài sản cố định (S23-DN)

#### Cách xem và khác biệt

| Cách xem | Nút | Kiểm tra trước khi chạy | Khác biệt |
| - | Print Pdf | Không kiểm tra | Hệ thống mở báo cáo định dạng PDF trong tab mới. |
| - | Print Excel | Không kiểm tra | Hệ thống hiện thông báo lỗi "Excel export is not yet implemented." [Code] |

> **Lưu ý:** Hiện tại chức năng xuất Excel chưa được triển khai và sẽ hiển thị thông báo lỗi khi người dùng nhấn nút Print Excel.

#### Các thông tin chi tiết khác
Chưa xác định [?]

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc | Mặc định | Hệ thống lọc thế nào | Ảnh hưởng |
|---|---|---|---|
| Từ ngày | 01/01 của năm khi hệ thống khởi động lần cuối | Lọc theo ngày Từ ngày | Ảnh hưởng đến dòng phát sinh và dòng tổng. |
| Đến ngày | Hôm nay | Lọc theo ngày Đến ngày | Ảnh hưởng đến dòng phát sinh và dòng tổng. |
| Tài sản | - | Lọc theo trạng thái Tài sản trong danh sách ['open', 'book', 'normal', 'stock__in'] | Ảnh hưởng đến dòng phát sinh và dòng tổng. |
| Công ty | Công ty đang chọn | Lọc theo Công ty trong danh sách allowed_company_ids | Ảnh hưởng đến dòng phát sinh và dòng tổng. |

### 4.1 Tổ hợp bộ lọc dễ nhầm
*   Từ ngày và Đến ngày cùng chọn ngày hiện tại: Hệ thống lọc các dòng phát sinh trong ngày hôm nay. Để xem dữ liệu lịch sử, cần điều chỉnh Từ ngày về các mốc thời gian trong quá khứ.
*   Từ ngày và Đến ngày cùng chọn ngày 01/01 của năm khi hệ thống khởi động lần cuối: Hệ thống lọc các dòng phát sinh từ đầu năm đến nay. Để xem dữ liệu của một tháng cụ thể, cần điều chỉnh Đến ngày về ngày cuối cùng của tháng đó.
*   Tài sản chọn trạng thái không mong muốn: Hệ thống lọc theo trạng thái Tài sản trong danh sách ['open', 'book', 'normal', 'stock__in']. Cần kiểm tra kỹ trạng thái của tài sản trước khi lọc để đảm bảo không bỏ sót dữ liệu.
*   Công ty không chọn đúng đơn vị quản lý: Hệ thống lọc theo Công ty trong danh sách `allowed_company_ids`. Cần đảm bảo chọn đúng Công ty quản lý tài sản để hiển thị đầy đủ dòng phát sinh và dòng tổng.

## 5. Dữ liệu nào được đưa vào
Mức tin cậy: [UI]

### Thẻ Tài sản cố định (S23-DN)

Báo cáo Thẻ Tài sản cố định (S23-DN) cung cấp thông tin chi tiết về danh mục tài sản cố định và các tài sản cần trích khấu hao. Người dùng có thể xem báo cáo này qua menu: Kế toán → Báo cáo → Báo cáo TSCĐ và CCCD → Thẻ Tài sản cố định (S23-DN).

#### Cách thức xem báo cáo
Hệ thống hỗ trợ xuất báo cáo dưới dạng tệp tin:
*   In PDF: Nhấn nút Print Pdf để tải về tệp định dạng PDF.
*   Xuất Excel: Nhấn nút Print Excel để tải về tệp định dạng Excel.

#### Dữ liệu nào được đưa vào
Báo cáo lấy dữ liệu từ các chứng từ và điều kiện sau:
*   Dữ liệu được lấy từ các tài sản cố định và các bút toán liên quan đến tài sản cố định.
*   Hệ thống lọc các dòng dựa trên các điều kiện chưa xác định [?].
*   Dữ liệu được lọc theo công ty, khoảng ngày và loại tài khoản chưa xác định [?].
*   Các dòng không thuộc trạng thái hoạt động hoặc không thuộc phạm vi báo cáo chưa xác định [?].

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Thẻ Tài sản cố định (S23-DN) hiển thị thông tin chi tiết về tài sản cố định. Báo cáo được chia thành các khối nội dung để người dùng dễ dàng theo dõi.

Thứ tự sắp xếp các dòng trong báo cáo được quy định như sau:
- Các dòng dữ liệu chi tiết của tài sản.
- Dòng tổng cộng nằm ở cuối báo cáo.

> **Lưu ý:** Báo cáo này chỉ hỗ trợ xuất file qua các nút **Print Pdf** và **Print Excel**. Hệ thống chưa hỗ trợ xem trực tiếp trên màn hình.

## 7. Các cột
Không có cột khai báo tĩnh [?]. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.
Không có số dư đầu kỳ.
Không có số dư cuối kỳ.

## 9. Ví dụ
Chưa lập ví dụ vì chưa trích được bảng cột [?]. Chạy report_template_extract.py --all-print rồi viết lại.

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo TSCĐ và CCCD → Thẻ Tài sản cố định (S23-DN) | Hiển thị đầy đủ tính năng kế toán; Quản trị viên thanh toán |

## 12. Hỏi đáp
#### Bộ lọc Từ ngày ảnh hưởng gì đến số liệu?
Ảnh hưởng đến dòng phát sinh và dòng tổng. Mặc định: 01/01 của năm khi hệ thống khởi động lần cuối. Xem mục 4.

#### Bộ lọc Đến ngày ảnh hưởng gì đến số liệu?
Ảnh hưởng đến dòng phát sinh và dòng tổng. Mặc định: Hôm nay. Xem mục 4.

#### Bộ lọc Tài sản ảnh hưởng gì đến số liệu?
Ảnh hưởng đến dòng phát sinh và dòng tổng. Xem mục 4.

#### Vì sao báo cáo thiếu dòng khi chọn Từ ngày và Đến ngày cùng là ngày hiện tại?
Hệ thống lọc các dòng phát sinh trong ngày hôm nay. Người dùng cần điều chỉnh Từ ngày về các mốc thời gian trong quá khứ để xem dữ liệu lịch sử.

#### Vì sao báo cáo thiếu dòng khi chọn Tài sản với trạng thái không mong muốn?
Hệ thống lọc theo trạng thái Tài sản trong danh sách ['open', 'book', 'normal', 'stock__in']. Người dùng cần kiểm tra kỹ trạng thái của tài sản trước khi lọc để tránh bỏ sót dữ liệu.

#### Vì sao báo cáo không hiển thị số dư đầu kỳ và số dư cuối kỳ?
Báo cáo không có dòng tổng riêng, không có số dư đầu kỳ và không có số dư cuối kỳ.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
