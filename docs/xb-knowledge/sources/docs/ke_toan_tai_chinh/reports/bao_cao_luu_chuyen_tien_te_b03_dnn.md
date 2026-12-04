---
title: Báo cáo lưu chuyển tiền tệ (B03-DNN)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: B03-DNN
report_id: l10n_vn_xb_account_reports:cash_flow_c133_report
do_tin_cay: Code
cap_nhat: 2026-11-28
nguon: ollama
---
# Báo cáo lưu chuyển tiền tệ (B03-DNN)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-28 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: Báo cáo tài chính (công thức).

## 1. Báo cáo dùng để làm gì
Báo cáo lưu chuyển tiền tệ (B03-DNN) dùng để theo dõi sự biến động của dòng tiền vào và dòng tiền ra trong một kỳ kế toán. Bộ phận kế toán sử dụng báo cáo này để đánh giá khả năng thanh toán và tình hình tài chính của doanh nghiệp. Số liệu trong báo cáo được tổng hợp từ các chứng từ kế toán liên quan đến dòng tiền.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| [?] Chưa tìm thấy menu mở báo cáo | - |

## 3. Các cách xem và khác biệt
Báo cáo mở dưới dạng màn hình báo cáo. Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc trên màn hình | Bật |
|---|---|
| Khoảng ngày | có |
| Mở rộng tất cả | có |
| So sánh kỳ | có |
| Sổ nhật ký | không |
| Chỉ bút toán đã vào sổ / Bao gồm bút toán chưa vào sổ | có |

## 5. Dữ liệu nào được đưa vào
Dữ liệu được đưa vào báo cáo bao gồm:
- Dữ liệu lấy từ các bút toán kế toán (`account.move`) thuộc các loại tài khoản thuộc nhóm tài khoản tiền mặt, tương đương tiền, đầu tư tài chính ngắn hạn và các tài khoản liên quan đến hoạt động kinh doanh.
- Hệ thống lọc các bút toán có trạng thái đã xác nhận (`posted`) và thuộc công ty được chọn trong khoảng thời gian báo cáo.
- Dòng dữ liệu được chọn dựa trên loại tài khoản và sự biến động của số dư giữa các kỳ.
- Các bút toán không thuộc loại tài khoản tiền mặt hoặc không có sự thay đổi về số dư trong kỳ sẽ bị loại bỏ khỏi báo cáo.
- Dữ liệu được nhóm theo loại hoạt động: hoạt động kinh doanh, hoạt động tài chính và hoạt động đầu tư.
- Các bút toán có sự thay đổi về số dư giữa kỳ trước và kỳ này được sử dụng để tính toán dòng tiền.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu bằng phần thông tin chung bao gồm tên báo cáo, kỳ báo cáo và đơn vị tính.

Nội dung báo cáo được chia thành các nhóm dòng chính:
- Lưu chuyển tiền tệ từ hoạt động kinh doanh: Nhóm các dòng liên quan đến dòng tiền vào và ra từ hoạt động sản xuất, kinh doanh.
- Lưu chuyển tiền tệ từ hoạt động đầu tư: Nhóm các dòng liên quan đến việc mua sắm, thanh lý tài sản cố định và các khoản đầu tư khác.
- Lưu chuyển tiền tệ từ hoạt động tài chính: Nhóm các dòng liên quan đến việc huy động vốn, trả nợ gốc và lãi vay.

Các dòng trong báo cáo được sắp xếp theo thứ tự xuất hiện trong cấu hình báo cáo. Dòng tổng của mỗi nhóm nằm ở cuối mỗi nhóm tương ứng.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Số dư | Balance | `balance` | [?] | Lấy từ trường Số dư (balance). | Số dư của bút toán (balance) | [?] |

### 7.1 Các chỉ tiêu
Bảng sinh từ khai báo dòng báo cáo. [n] là giá trị chỉ tiêu mã n. TK 121* là các tài khoản có mã bắt đầu bằng 121.

| Mã | Chỉ tiêu | Cách tính |
|---|---|---|
| 20 | I. Lưu chuyển tiền từ hoạt động kinh doanh | [01] + [02] + [03] + [04] + [05] + [06] + [07] |
| 01 | 1. Tiền thu từ bán hàng, cung cấp dịch vụ và doanh thu khác | [01_01] + [01_02] - [01_03] |
| 01_01 | 1.1 Thanh toán trực tiếp bằng tiền | tổng số dư các dòng thuộc loại TK tiền (có điều kiện loại trừ) |
| 01_02 | 1.2 Thanh toán qua công nợ | đổi dấu tổng các dòng thuộc TK 131* (có điều kiện loại trừ) |
| 01_03 | 1.3 Các khoản loại trừ | đổi dấu tổng các dòng thuộc TK 141* |
| 02 | 2. Tiền chi trả cho người cung cấp hàng hóa và dịch vụ | [02_01] + [02_02] |
| 02_01 | 2.1 Thanh toán trực tiếp bằng tiền | tổng số dư các dòng thuộc loại TK tiền, loại TK tài sản ngắn hạn (có điều kiện loại trừ) |
| 02_02 | 2.2 Thanh toán qua công nợ | đổi dấu tổng các dòng thuộc TK 331* (có điều kiện loại trừ) |
| 03 | 3. Tiền chi trả cho người lao động | đổi dấu tổng các dòng thuộc TK 334* |
| 04 | 4. Tiền lãi vay đã trả | [04_01] + [04_02] (tổng số dư) |
| 04_01 | 4.1 Thanh toán trực tiếp bằng tiền | tổng số dư các dòng thuộc loại TK tiền |
| 04_02 | 4.2 Thanh toán qua công nợ | đổi dấu tổng các dòng thuộc TK 331*, TK 335* |
| 05 | 5. Thuế thu nhập doanh nghiệp đã nộp | đổi dấu tổng các dòng thuộc TK 3334* |
| 06 | 6. Tiền thu khác từ hoạt động kinh doanh | tổng số dư các dòng thuộc loại TK tiền; [01] + [22_01] + [22_03] + [24] + [25] + [31] + [33]; [06] - [06] |
| 07 | 7. Tiền chi khác cho hoạt động kinh doanh | tổng số dư các dòng thuộc [?] điều kiện lọc dòng bút toán; [02] + [03] + [04] + [05] + [21] + [22_02] + [22_04] + [23] + [32] + [34] + [35]; [07] - [07] |
| 30 | II. Lưu chuyển tiền từ hoạt động đầu tư | [21] + [22] + [23] + [24] + [25] |
| 21 | 1.Tiền chi để mua sắm, xây dựng TSCĐ và các tài sản dài hạn khác | [21_01] + [21_02] |
| 21_01 | 1.1 Thanh toán trực tiếp bằng tiền | tổng số dư các dòng thuộc loại TK tiền, loại TK tài sản ngắn hạn |
| 21_02 | 1.2 Thanh toán qua công nợ | đổi dấu tổng các dòng thuộc TK 331* |
| 22 | 2. Tiền thu từ thanh lý, nhượng bán TSCĐ và các tài sản dài hạn khác | [22_01] + [22_02] + [22_03] + [22_04] |
| 22_01 | 2.1 Tiền thu thanh lý (Đối ứng qua TK Tiền) | tổng số dư các dòng thuộc loại TK tiền, loại TK tài sản ngắn hạn |
| 22_02 | 2.2 Tiền chi các khoản chi phí thanh lý (Đối ứng qua TK Tiền) | tổng số dư các dòng thuộc loại TK tiền, loại TK tài sản ngắn hạn |
| 22_03 | 2.3 Tiền thu thanh lý (Đối ứng qua TK công nợ) | đổi dấu tổng các dòng thuộc TK 131* |
| 22_04 | 2.4 Tiền chi các khoản chi phí thanh lý (Đối ứng qua TK công nợ) | đổi dấu tổng các dòng thuộc TK 331* |
| 23 | 3.Tiền chi cho vay, mua các công cụ nợ của đơn vị khác | đổi dấu tổng các dòng thuộc TK 128*, TK 171* |
| 24 | 4.Tiền thu hồi cho vay, bán lại các công cụ nợ của đơn vị khác | đổi dấu tổng các dòng thuộc TK 128*, TK 171* |
| 25 | 5.Tiền chi đầu tư góp vốn vào đơn vị khác | [25_01] + [25_02] |
| 25_01 | 5.1 Thanh toán trực tiếp bằng tiền | đổi dấu tổng các dòng thuộc loại TK tiền, loại TK tài sản ngắn hạn |
| 25_02 | 5.2 Thanh toán qua công nợ | tổng số dư các dòng thuộc loại TK phải trả |
| 40 | III. Lưu chuyển tiền từ hoạt động tài chính | [31] + [32] + [33] + [34] + [35] |
| 31 | 1. Tiền thu từ phát hành cổ phiếu, nhận vốn góp của chủ sở hữu | đổi dấu tổng các dòng thuộc TK 419*, TK 411* |
| 32 | 2. Tiền trả lại vốn góp cho các chủ sở hữu, mua lại cổ phiếu của doanh nghiệp đã phát hành | đổi dấu tổng các dòng thuộc TK 419*, TK 411* |
| 33 | 3. Tiền thu từ đi vay | đổi dấu tổng các dòng thuộc TK 341* |
| 34 | 4. Tiền trả nợ gốc vay và nợ thuê tài chính | đổi dấu tổng các dòng thuộc TK 341* |
| 35 | 5. Cổ tức, lợi nhuận đã trả cho chủ sở hữu | [35_01] + [35_02] |
| 35_01 | 5.1 Thanh toán trực tiếp bằng tiền | đổi dấu tổng các dòng thuộc TK 421* |
| 35_02 | 5.2 Thanh toán qua công nợ | đổi dấu tổng các dòng thuộc TK 338* |
| 50 | Lưu chuyển tiền thuần trong kỳ (50 = 20 + 30 + 40) | [20] + [30] + [40] |
| 60 | Tiền và tương đương tiền đầu kỳ | tổng số dư các dòng thuộc loại TK tiền |
| 61 | Ảnh hưởng của thay đổi tỷ giá hối đoái quy đổi ngoại tệ | tổng số dư các dòng thuộc loại TK tiền |
| 70 | Tiền và tương đương tiền cuối kỳ (70 = 50 + 60 + 61) | [50] + [60] + [61] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.
Không có số dư đầu kỳ.
Không có số dư cuối kỳ.

## 9. Ví dụ
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
|---|---|---|---|---|---|
| 1.1 Thanh toán trực tiếp bằng tiền | 1.1 Direct payment | `01_01` | Tổng số dư các dòng thuộc loại TK tiền (có điều kiện loại trừ) | Tổng số dư các dòng thuộc loại TK tiền (có điều kiện loại trừ) | Tổng số dư các dòng thuộc loại TK tiền (có điều kiện loại trừ) |
| 1.2 Thanh toán qua công nợ | 1.2 Payment via accounts receivable | `01_02` | Đổi dấu tổng các dòng thuộc TK 131* (có điều kiện loại trừ) | Đổi dấu tổng các dòng thuộc TK 131* (có điều kiện loại trừ) | Đổi dấu tổng các dòng thuộc TK 131* (có điều kiện loại trừ) |
| 1.3 Các khoản loại trừ | 1.3 Exclusions | `01_03` | Đổi dấu tổng các dòng thuộc TK 141* | Đổi dấu tổng các dòng thuộc TK 141* | Đổi dấu tổng các dòng thuộc TK 141* |
| 2.1 Thanh toán trực tiếp bằng tiền | 2.1 Direct payment | `02_01` | Tổng số dư các dòng thuộc loại TK tiền, loại TK tài sản ngắn hạn (có điều kiện loại trừ) | Tổng số dư các dòng thuộc loại TK tiền, loại TK tài sản ngắn hạn (có điều kiện loại trừ) | Tổng số dư các dòng thuộc loại TK tiền, loại TK tài sản ngắn hạn (có điều kiện loại trừ) |
| 2.2 Thanh toán qua công nợ | 2.2 Payment via accounts payable | `02_02` | Đổi dấu tổng các dòng thuộc TK 331* (có điều kiện loại trừ) | Đổi dấu tổng các dòng thuộc TK 331* (có điều kiện loại trừ) | Đổi dấu tổng các dòng thuộc TK 331* (có điều kiện loại trừ) |
| 3. Tiền chi trả cho người lao động | 3. Cash paid to employees | `03` | Đổi dấu tổng các dòng thuộc TK 334* | Đổi dấu tổng các dòng thuộc TK 334* | Đổi dấu tổng các dòng thuộc TK 334* |
| 4.1 Thanh toán trực tiếp bằng tiền | 4.1 Direct payment | `04_01` | Tổng số dư các dòng thuộc loại TK tiền | Tổng số dư các dòng thuộc loại TK tiền | Tổng số dư các dòng thuộc loại TK tiền |
| 4.2 Thanh toán qua công nợ | 4.2 Payment via accounts payable | `04_02` | Đổi dấu tổng các dòng thuộc TK 331*, TK 335* | Đổi dấu tổng các dòng thuộc TK 331*, TK 335* | Đổi dấu tổng các dòng thuộc TK 331*, TK 335* |
| 5. Thuế thu nhập doanh nghiệp đã nộp | 5. Corporate income tax paid | `05` | Đổi dấu tổng các dòng thuộc TK 3334* | Đổi dấu tổng các dòng thuộc TK 3334* | Đổi dấu tổng các dòng thuộc TK 3334* |
| 6. Tiền thu khác từ hoạt động kinh doanh | 6. Other cash receipts from business activities | `06` | Tổng số dư các dòng thuộc loại TK tiền; [01] + [22_01] + [22_03] + [24] + [25] + [31] + [33]; [06] - [06] | Tổng số dư các dòng thuộc loại TK tiền; [01] + [22_01] + [22_03] + [24] + [25] + [31] + [33]; [06] - [06] | Tổng số dư các dòng thuộc loại TK tiền; [01] + [22_01] + [22_03] + [24] + [25] + [31] + [33]; [06] - [06] |
| 7. Tiền chi khác cho hoạt động kinh doanh | 7. Other cash payments for business activities | `07` | Tổng số dư các dòng thuộc [?] điều kiện lọc dòng bút toán; [02] + [03] + [04] + [05] + [21] + [22_02] + [22_04] + [23] + [32] + [34] + [35]; [07] - [07] | Tổng số dư các dòng thuộc [?] điều kiện lọc dòng bút toán; [02] + [03] + [04] + [05] + [21] + [22_02] + [22_04] + [23] + [32] + [34] + [35]; [07] - [07] | Tổng số dư các dòng thuộc [?] điều kiện lọc dòng bút toán; [02] + [03] + [04] + [05] + [21] + [22_02] + [22_04] + [23] + [32] + [34] + [35]; [07] - [07] |
| 21.1 Thanh toán trực tiếp bằng tiền | 21.1 Direct payment | `21_01` | Tổng số dư các dòng thuộc loại TK tiền, loại TK tài sản ngắn hạn | Tổng số dư các dòng thuộc loại TK tiền, loại TK tài sản ngắn hạn | Tổng số dư các dòng thuộc loại TK tiền, loại TK tài sản ngắn hạn |
| 21.2 Thanh toán qua công nợ | 21.2 Payment via accounts payable | `21_02` | Đổi dấu tổng các dòng thuộc TK 331* | Đổi dấu tổng các dòng thuộc TK 331* | Đổi dấu tổng các dòng thuộc TK 331* |
| 22.1 Tiền thu thanh lý (Đối ứng qua TK Tiền) | 22.1 Cash proceeds from disposal (via Cash) | `22_01` | Tổng số dư các dòng thuộc loại TK tiền, loại TK tài sản ngắn hạn | Tổng số dư các dòng thuộc loại TK tiền, loại TK tài sản ngắn hạn | Tổng số dư các dòng thuộc loại TK tiền, loại TK tài sản ngắn hạn |
| 22.2 Tiền chi các khoản chi phí thanh lý (Đối ứng qua TK Tiền) | 22.2 Cash paid for disposal costs (via Cash) | `22_02` | Tổng số dư các dòng thuộc loại TK tiền, loại TK tài sản ngắn hạn | Tổng số dư các dòng thuộc loại TK tiền, loại TK tài sản ngắn hạn | Tổng số dư các dòng thuộc loại TK tiền, loại TK tài sản ngắn hạn |
| 22.3 Tiền thu thanh lý (Đối ứng qua TK công nợ) | 22.3 Cash proceeds from disposal (via Accounts Payable) | `22_03` | Đổi dấu tổng các dòng thuộc TK 131* | Đổi dấu tổng các dòng thuộc TK 131* | Đổi dấu tổng các dòng thuộc TK 131* |
| 22.4 Tiền chi các khoản chi phí thanh lý (Đối ứng qua TK công nợ) | 22.4 Cash paid for disposal costs (via Accounts Payable) | `22_04` | Đổi dấu tổng các dòng thuộc TK 331* | Đổi dấu tổng các dòng thuộc TK 331* | Đổi dấu tổng các dòng thuộc TK 331* |
| 23. Tiền chi cho vay, mua các công cụ nợ của đơn vị khác | 23. Cash paid for loans, purchase of debt instruments | `23` | Đổi dấu tổng các dòng thuộc TK 128*, TK 171* | Đổi dấu tổng các dòng thuộc TK 128*, TK 171* | Đổi dấu tổng các dòng thuộc TK 128*, TK 171* |
| 24. Tiền thu hồi cho vay, bán lại các công cụ nợ của đơn vị khác | 24. Cash received from loans, resale of debt instruments | `24` | Đổi dấu tổng các dòng thuộc TK 128*, TK 171* | Đổi dấu tổng các dòng thuộc TK 128*, TK 171* | Đổi dấu tổng các dòng thuộc TK 128*, TK 171* |
| 25.1 Thanh toán trực tiếp bằng tiền | 25.1 Direct payment | `25_01` | Đổi dấu tổng các dòng thuộc loại TK tiền, loại TK tài sản ngắn hạn | Đổi dấu tổng các dòng thuộc loại TK tiền, loại TK tài sản ngắn hạn | Đổi dấu tổng các dòng thuộc loại TK tiền, loại TK tài sản ngắn hạn |
| 25.2 Thanh toán qua công nợ | 25.2 Payment via accounts payable | `25_02` | Tổng số dư các dòng thuộc loại TK phải trả | Tổng số dư các dòng thuộc loại TK phải trả | Tổng số dư các dòng thuộc loại TK phải trả |
| 31. Tiền thu từ phát hành cổ phiếu, nhận vốn góp của chủ sở hữu | 31. Cash received from share issuance, owner contributions | `31` | Đổi dấu tổng các dòng thuộc TK 419*, TK 411* | Đổi dấu tổng các dòng thuộc TK 419*, TK 411* | Đổi dấu tổng các dòng thuộc TK 419*, TK 411* |
| 32. Tiền trả lại vốn góp cho các chủ sở hữu, mua lại cổ phiếu của doanh nghiệp đã phát hành | 32. Cash paid for owner contributions, share repurchases | `32` | Đổi dấu tổng các dòng thuộc TK 419*, TK 411* | Đổi dấu tổng các dòng thuộc TK 419*, TK 411* | Đổi dấu tổng các dòng thuộc TK 419*, TK 411* |
| 33. Tiền thu từ đi vay | 33. Cash received from borrowings | `33` | Đổi dấu tổng các dòng thuộc TK 341* | Đổi dấu tổng các dòng thuộc TK 341* | Đổi dấu tổng các dòng thuộc TK 341* |
| 34. Tiền trả nợ gốc vay và nợ thuê tài chính | 34. Cash paid for principal and financial lease debts | `34` | Đổi dấu tổng các dòng thuộc TK 341* | Đổi dấu tổng các dòng thuộc TK 341* | Đổi dấu tổng các dòng thuộc TK 341* |
| 35. Cổ tức, lợi nhuận | 35. Dividends, profits | `35` | [?] | [?] | [?] |

### Ví dụ

Ví dụ số liệu minh họa cho các chỉ tiêu trong báo cáo.

| Chỉ tiêu | Số liệu minh họa |
|---|---|
| 1.1 Thanh toán trực tiếp bằng tiền | 100.000.000 |
| 1.2 Thanh toán qua công nợ | 50.000.000 |
| 1.3 Các khoản loại trừ | -10.000.000 |
| **1. Tiền thu từ bán hàng, cung cấp dịch vụ và doanh thu khác** | **140.000.000** |

Kiểm tra phép tính:
100.000.000 (1.1) + 50.000.000 (1.2) - 10.000.000 (1.3) = 140.000.000 (1)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| [?] Chưa tìm thấy menu mở báo cáo | - |

## 12. Hỏi đáp
#### Cột Số dư lấy từ đâu?
Lấy từ trường Số dư (balance). Nguồn: Số dư của bút toán (balance). Xem mục 7.

#### Vì sao báo cáo thiếu dòng tổng?
Báo cáo không có dòng tổng riêng.

#### Vì sao báo cáo thiếu số dư đầu kỳ và cuối kỳ?
Báo cáo không có số dư đầu kỳ và không có số dư cuối kỳ.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
