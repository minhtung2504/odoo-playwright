---
title: BÁO CÁO KẾT QUẢ HOẠT ĐỘNG SẢN XUẤT KINH DOANH
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: l10n_vn_cc1_account_reports:profit_and_loss_s41a_cc1_report
do_tin_cay: Code
cap_nhat: 2026-11-28
nguon: ollama
---
# BÁO CÁO KẾT QUẢ HOẠT ĐỘNG SẢN XUẤT KINH DOANH

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-28 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Statement Reports → Báo cáo kết quả hoạt động sản xuất kinh doanh.
- Ai mở được: Hiển thị đầy đủ tính năng kế toán.
- Loại: Báo cáo tài chính (công thức).

## 1. Báo cáo dùng để làm gì
Báo cáo kết quả hoạt động sản xuất kinh doanh dùng để theo dõi tình hình hoạt động kinh doanh và kết quả tài chính của doanh nghiệp trong một kỳ nhất định. Bộ phận kế toán và ban lãnh đạo sử dụng báo cáo này để đánh giá kết quả sản xuất kinh doanh và quản trị dòng tiền. Số liệu trong báo cáo được tổng hợp từ các chứng từ kế toán thuộc các tài khoản doanh thu, chi phí và các tài khoản liên quan đến hoạt động sản xuất kinh doanh.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Statement Reports → Báo cáo kết quả hoạt động sản xuất kinh doanh | Hiển thị đầy đủ tính năng kế toán |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng bảng phân tích. Người dùng có thể xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc trên màn hình | Bật |
|---|---|
| Mở rộng tất cả | có |
| Khoảng ngày | có |
| Sổ nhật ký | có |
| So sánh kỳ | không |

## 5. Dữ liệu nào được đưa vào
Dữ liệu được đưa vào báo cáo bao gồm:
- Dữ liệu từ các bút toán kế toán (`account.move`) thuộc các công ty được chọn trong bộ lọc.
- Các dòng dữ liệu nằm trong khoảng thời gian từ ngày bắt đầu đến ngày kết thúc.
- Các dòng có loại tài khoản thuộc danh mục tài khoản doanh thu, chi phí và tài khoản sản xuất kinh doanh.
- Hệ thống loại bỏ các bút toán có trạng thái không phải là "Đã ghi sổ" (`posted`).
- Dữ liệu được lấy từ các tài khoản có sự thay đổi số dư trong kỳ hoặc có phát sinh trong kỳ.
- Các dòng dữ liệu thuộc về các loại tài khoản không thuộc nhóm doanh thu, chi phí hoặc sản xuất kinh doanh bị loại bỏ [?].

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu bằng phần tiêu đề và các thông tin định danh báo cáo. Nội dung báo cáo được chia thành các khối dữ liệu theo từng loại tài khoản và các chỉ tiêu kinh doanh.

Thứ tự sắp xếp các dòng dữ liệu dựa trên cấu hình của báo cáo. Các dòng tổng được hiển thị sau mỗi nhóm hoặc sau khi kết thúc một nhóm dữ liệu để tổng hợp giá trị.

Các dòng tổng nằm ở cuối mỗi nhóm hoặc cuối báo cáo tùy thuộc vào cấu hình của báo cáo.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Mã số | Item code | `line_code` | Mã số của sản phẩm hoặc dịch vụ. | Lấy từ trường Mã số của sản phẩm hoặc dịch vụ. | Mã số của sản phẩm hoặc dịch vụ (line_code) | [Code] |
| Ghi chú | Notes | `statement` | Nội dung ghi chú cho từng dòng dữ liệu. | Lấy từ trường Ghi chú của sản phẩm hoặc dịch vụ. | Ghi chú của sản phẩm hoặc dịch vụ (statement) | [Code] |
| Quý này năm nay | This quarter, current year | `q_ty` | Số tiền của sản phẩm hoặc dịch vụ trong quý này năm nay. | Tính bằng tổng hợp các dòng dữ liệu cho sản phẩm hoặc dịch vụ trong quý này năm nay. | Số tiền của các sản phẩm hoặc dịch vụ (q_ty) | [Code] |
| Quý này năm trước | This quarter, previous year | `q_ly` | Số tiền của sản phẩm hoặc dịch vụ trong quý này năm trước. | Tính bằng tổng hợp các dòng dữ liệu cho sản phẩm hoặc dịch vụ trong quý này năm trước. | Số tiền của các sản phẩm hoặc dịch vụ (q_ly) | [Code] |
| Lũy kế từ đầu năm đến quý này năm nay | Year-to-date to this quarter, current year | `ytd_ty` | Lũy kế từ đầu năm đến quý nhất này năm nay. | Tính bằng tổng hợp các dòng dữ liệu cho sản phẩm hoặc dịch vụ trong quý này năm nay từ đầu năm đến quý này năm vào năm nay. | L luy kế từ đầu năm đến quý này năm nay (ytd_ty) | [Code] |
| Lũy kế từ đầu năm đến quý này năm trước | Year-to-date to this quarter, previous year | `ytd_ly` | Cho biết số dư lũy kế từ đầu năm đến quý này của năm trước. | [?] | Giá trị của trường Lũy kế từ đầu năm đến quý này năm trước (`ytd_ly`) | [Code] |

### 7.1 Các chỉ tiêu
Bảng sinh từ khai báo dòng báo cáo. [n] là giá trị chỉ tiêu mã n. TK 121* là các tài khoản có mã bắt đầu bằng 121.

| Mã | Chỉ tiêu | Cách tính |
|---|---|---|
| 01 | 1. Doanh thu bán hàng và cung cấp dịch vụ | [01A] + [01B] + [01C]; [01A] + [01B] + [01C]; [01A] + [01B] + [01C]; [01A] + [01B] + [01C] |
| 01A | - Doanh thu bán hàng và cung cấp dịch vụ | đổi dấu tổng các dòng thuộc TK 511*, TK 512*, TK 513* (có điều kiện loại trừ); đổi dấu tổng các dòng thuộc TK 511*, TK 512*, TK 513* (có điều kiện loại trừ); đổi dấu tổng các dòng thuộc TK 511*, TK 512*, TK 513* (có điều kiện loại trừ); đổi dấu tổng các dòng thuộc TK 511*, TK 512*, TK 513* (có điều kiện loại trừ) |
| 01B | - Thuế TTĐB, thuế XK, thuế GTGT tr/t phải nộp | đổi dấu tổng các dòng thuộc TK 5114*, TK 5115*, TK 5124*, TK 5125* (có điều kiện loại trừ); đổi dấu tổng các dòng thuộc TK 5114*, TK 5115*, TK 5124*, TK 5125* (có điều kiện loại trừ); đổi dấu tổng các dòng thuộc TK 5114*, TK 5115*, TK 5124*, TK 5125* (có điều kiện loại trừ); đổi dấu tổng các dòng thuộc TK 5114*, TK 5115*, TK 5124*, TK 5125* (có điều kiện loại trừ) |
| 01C | - Điều chỉnh giảm doanh thu | đổi dấu tổng các dòng thuộc TK 5117*, TK 5118*, TK 5127*, TK 5128*, TK 5214* (có điều kiện loại trừ); đổi dấu tổng các dòng thuộc TK 5117*, TK 5118*, TK 5127*, TK 5128*, TK 5214* (có điều kiện loại trừ); đổi dấu tổng các dòng thuộc TK 5117*, TK 5118*, TK 5127*, TK 5128*, TK 5214* (có điều kiện loại trừ); đổi dấu tổng các dòng thuộc TK 5117*, TK 5118*, TK 5127*, TK 5128*, TK 5214* (có điều kiện loại trừ) |
| 02 | 2. Deductions from revenue | [02A] + [02B] + [02C]; [02A] + [02B] + [02C]; [02A] + [02B] + [02C]; [02A] + [02B] + [02C] |
| 02A | + Chiết khấu thương mại | tổng số dư các dòng thuộc TK 5211* (có điều kiện loại trừ); tổng số dư các dòng thuộc TK 5211* (có điều kiện loại trừ); tổng số dư các dòng thuộc TK 5211* (có điều kiện loại trừ); tổng số dư các dòng thuộc TK 5211* (có điều kiện loại trừ) |
| 02B | + Giảm giá | tổng số dư các dòng thuộc TK 5212* (có điều kiện loại trừ); tổng số dư các dòng thuộc TK 5212* (có điều kiện loại trừ); tổng số dư các dòng thuộc TK 5212* (có điều kiện loại trừ); tổng số dư các dòng thuộc TK 5212* (có điều kiện loại trừ) |
| 02C | + Hàng bán bị trả lại | tổng số dư các dòng thuộc TK 5213* (có điều kiện loại trừ); tổng số dư các dòng thuộc TK 5213* (có điều kiện loại trừ); tổng số dư các dòng thuộc TK 5213* (có điều kiện loại trừ); tổng số dư các dòng thuộc TK 5213* (có điều kiện loại trừ) |
| 10 | 3. Doanh thu thuần về bán hàng và cung cấp dịch vụ (10 = 01 - 02) | [01] - [02]; [01] - [02]; [01] - [02]; [01] - [02] |
| 11 | 4. Giá vốn hàng bán | tổng số dư các dòng thuộc TK 611*, TK 621*, TK 622*, TK 623*, TK 627*, loại TK giá vốn (có điều kiện loại trừ); tổng số dư các dòng thuộc TK 611*, TK 621*, TK 622*, TK 623*, TK 627*, loại TK giá vốn (có điều kiện loại trừ); tổng số dư các dòng thuộc TK 611*, TK 621*, TK 622*, TK 623*, TK 627*, loại TK giá vốn (có điều kiện loại trừ); tổng số dư các dòng thuộc TK 611*, TK 621*, TK 622*, TK 623*, TK 627*, loại TK giá vốn (có điều kiện loại trừ) |
| 20 | 5. Lợi nhuận gộp về bán hàng và cung cấp dịch vụ (20 = 10 - 11) | [10] - [11]; [10] - [11]; [10] - [11]; [10] - [11] |
| 21 | 6. Financial operating revenue | [21A] + [21B]; [21A] + [21B]; [21A] + [21B]; [21A] + [21B] |
| 21A | - Doanh thu hoạt động tài chính | đổi dấu tổng các dòng thuộc TK 515* (có điều kiện loại trừ); đổi dấu tổng các dòng thuộc TK 515* (có điều kiện loại trừ); đổi dấu tổng các dòng thuộc TK 515* (có điều kiện loại trừ); đổi dấu tổng các dòng thuộc TK 515* (có điều kiện loại trừ) |
| 21B | - Doanh thu hoạt động tài chính | đổi dấu tổng các dòng thuộc TK 2293*, TK 2294* (có điều kiện loại trừ); đổi dấu tổng các dòng thuộc TK 2293*, TK 2294* (có điều kiện loại trừ); đổi dấu tổng các dòng thuộc TK 2293*, TK 2294* (có điều kiện loại trừ); đổi dấu tổng các dòng thuộc TK 2293*, TK 2294* (có điều kiện loại trừ) |
| 22 | 7. Chi phí tài chính | [23]; [23]; [23]; [23] |
| 23 | - Trong đó: Chi phí lãi vay | tổng số dư các dòng thuộc TK 6351* (có điều kiện loại trừ); tổng số dư các dòng thuộc TK 6351* (có điều kiện loại trừ); tổng số dư các dòng thuộc TK 6351* (có điều kiện loại trừ); tổng số dư các dòng thuộc TK 6351* (có điều kiện loại trừ) |
| 25 | 8. Chi phí bán hàng | tổng số dư các dòng thuộc TK 641* (có điều kiện loại trừ); tổng số dư các dòng thuộc TK 641* (có điều kiện loại trừ); tổng số dư các dòng thuộc TK 641* (có điều kiện loại trừ); tổng số dư các dòng thuộc TK 641* (có điều kiện loại trừ) |
| 26 | 9. Chi phí quản lý doanh nghiệp | [26A] - [26B]; [26A] - [26B]; [26A] - [26B]; [26A] - [26B] |
| 26A | - Chi phí quản lý doanh nghiệp | tổng số dư các dòng thuộc TK 642* (có điều kiện loại trừ); tổng số dư các dòng thuộc TK 642* (có điều kiện loại trừ); tổng số dư các dòng thuộc TK 642* (có điều kiện loại trừ); tổng số dư các dòng thuộc TK 642* (có điều kiện loại trừ) |
| 26B | - Chi phí quản lý doanh nghiệp giảm trừ | đổi dấu tổng các dòng thuộc TK 711*, TK 6428* (có điều kiện loại trừ); đổi dấu tổng các dòng thuộc TK 711*, TK 6428* (có điều kiện loại trừ); đổi dấu tổng các dòng thuộc TK 711*, TK 6428* (có điều kiện loại trừ); đổi dấu tổng các dòng thuộc TK 711*, TK 6428* (có điều kiện loại trừ) |
| 30 | 10. Lợi nhuận thuần từ hoạt động kinh doanh {30 = 20 + (21 - 22) - (25 + 26)} | [20] + [21] - [22] - [25] - [26]; [20] + [21] - [22] - [25] - [26]; [20] + [21] - [22] - [25] - [26]; [20] + [21] - [22] - [25] - [26] |
| 31 | 11. Thu nhập khác | đổi dấu tổng các dòng thuộc loại TK thu nhập khác (có điều kiện loại trừ); đổi dấu tổng các dòng thuộc loại TK thu nhập khác (có điều kiện loại trừ); đổi dấu tổng các dòng thuộc loại TK thu nhập khác (có điều kiện loại trừ); đổi dấu tổng các dòng thuộc loại TK thu nhập khác (có điều kiện loại trừ) |
| 32 | 12. Chi phí khác | tổng số dư các dòng thuộc TK 811* (có điều kiện loại trừ); tổng số dư các dòng thuộc TK 811* (có điều kiện loại trừ); tổng số dư các dòng thuộc TK 811* (có điều kiện loại trừ); tổng số dư các dòng thuộc TK 811* (có điều kiện loại trừ) |
| 40 | 13. Lợi nhuận khác (40 = 31 - 32) | [31] - [32]; [31] - [32]; [31] - [32]; [31] - [32] |
| 50 | 14. Tổng lợi nhuận kế toán trước thuế (50 = 30 + 40) | [30] + [40]; [30] + [40]; [30] + [40]; [30] + [40] |
| 51 | 15. Chi phí thuế TNDN hiện hành | tổng số dư các dòng thuộc TK 8211* (có điều kiện loại trừ); tổng số dư các dòng thuộc TK 8211* (có điều kiện loại trừ); tổng số dư các dòng thuộc TK 8211* (có điều kiện loại trừ); tổng số dư các dòng thuộc TK 8211* (có điều kiện loại trừ) |
| 52 | 16. Chi phí TNDN hoãn lại | [52A] + [52B]; [52A] + [52B]; [52A] + [52B]; [52A] + [52B] |
| 52A | - Chi phí thuế TNDN hoãn lại phải trả | tổng số dư các dòng thuộc TK 8212* (có điều kiện loại trừ); tổng số dư các dòng thuộc TK 8212* (có điều kiện loại trừ); tổng số dư các dòng thuộc TK 8212* (có điều kiện loại trừ); tổng số dư các dòng thuộc TK 8212* (có điều kiện loại trừ) |
| 52B | - Chi phí thuế TNDN hoãn lại phải thu | tổng số dư các dòng thuộc [?] điều kiện lọc dòng bút toán; tổng số dư các dòng thuộc [?] điều kiện lọc dòng bút toán; tổng số dư các dòng thuộc [?] điều kiện lọc dòng bút toán; tổng số dư các dòng thuộc [?] điều kiện lọc dòng bút toán |
| 60 | 17. Lợi nhuận sau thuế thu nhập doanh nghiệp (60 = 50 - 51 - 52) | [50] - [51] - [52]; [50] - [51] - [52]; [50] - [51] - [52]; [50] - [51] - [52] |
| 70 | 18. Lãi cơ bản trên cổ phiếu | tổng số dư các dòng thuộc [?] điều kiện lọc dòng bút toán; tổng số dư các dòng thuộc [?] điều kiện lọc dòng bút toán; tổng số dư các dòng thuộc [?] điều kiện lọc dòng bút toán; tổng số dư các dòng thuộc [?] điều kiện lọc dòng bút toán |
| 71 | 19. Lãi suy giảm trên cổ phiếu | tổng số dư các dòng thuộc [?] điều kiện lọc dòng bút toán; tổng số dư các dòng thuộc [?] điều kiện lọc dòng bút toán; tổng số dư các dòng thuộc [?] điều kiện lọc dòng bút toán; tổng số dư các dòng thuộc [?] điều kiện lọc dòng bút toán |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Đường dẫn menu: Kế toán → Báo cáo → Statement Reports → Báo cáo kết quả hoạt động sản xuất kinh doanh

#### Dòng tổng, số dư đầu kỳ và cuối kỳ

Không có dòng tổng riêng.
Không có số dư đầu kỳ.
Không có số dư cuối kỳ.

## 9. Ví dụ
| Mã số | Ghi chú | Quý này năm nay | Quý này năm trước | Lũy kế từ đầu năm đến quý này năm nay | Lũy kế từ đầu năm đến quý này năm trước |
|---|---|---|---|---|---|
| 01 | Doanh thu bán hàng và cung cấp dịch vụ | 1.000.000 | 800.000 | 3.000.000 | 2.500.000 |
| 02 | Deductions from revenue | -200.000 | -150.000 | -1.000.000 | -800.000 |
| 03 | Thu nhập thuần | 800.000 | 650.000 | 2.000.000 | 1.700.000 |

Kiểm tra phép tính:
1.000.000 (01) - 200.000 (02) = 800.000 (03)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Statement Reports → Báo cáo kết quả hoạt động sản xuất kinh doanh | Hiển thị đầy đủ tính năng kế toán |

## 12. Hỏi đáp
[?] Chưa sinh được hỏi đáp.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
