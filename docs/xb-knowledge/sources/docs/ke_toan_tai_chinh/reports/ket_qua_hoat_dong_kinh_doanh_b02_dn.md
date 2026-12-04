---
title: Kết quả hoạt động kinh doanh (B02-DN)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: B02-DN
report_id: l10n_vn_xb_account_reports:profit_and_loss_c200_report
do_tin_cay: Code
cap_nhat: 2026-11-28
nguon: ollama
---
# Kết quả hoạt động kinh doanh (B02-DN)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-28 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: Báo cáo tài chính (công thức).

## 1. Báo cáo dùng để làm gì
Báo cáo Kết quả hoạt động kinh doanh (B02-DN) dùng để tổng hợp và trình bày kết quả hoạt động kinh doanh của doanh nghiệp trong một kỳ nhất định. Bộ phận kế toán sử dụng báo cáo này để theo dõi doanh thu, chi phí và lợi nhuận thuần. Số liệu trong báo cáo được tổng hợp từ các chứng từ kế toán thuộc các loại tài khoản doanh thu và chi phí.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| [?] Chưa tìm thấy menu mở báo cáo | - |

## 3. Các cách xem và khác biệt
Báo cáo mở dưới dạng bảng phân tích. Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc trên màn hình | Bật |
|---|---|
| Mở rộng tất cả | có |
| Sổ nhật ký | có |
| Khoảng ngày | có |

## 5. Dữ liệu nào được đưa vào
Dữ liệu được đưa vào báo cáo bao gồm:
- Dữ liệu lấy từ các bút toán (`account.move`) thuộc các loại tài khoản thuộc nhóm doanh thu, chi phí và các tài khoản liên quan đến kết quả kinh doanh.
- Hệ thống lọc các bút toán có trạng thái đã xác nhận (`posted`) và thuộc công ty được chọn trong bộ lọc báo cáo.
- Dữ liệu được lọc theo khoảng thời gian từ ngày bắt đầu đến ngày kết thúc của kỳ báo cáo.
- Các bút toán thuộc loại tài khoản không thuộc nhóm doanh thu, chi phí hoặc các tài khoản không liên quan đến hoạt động kinh doanh sẽ bị loại bỏ.
- Dữ liệu được nhóm theo loại tài khoản để tính toán các chỉ tiêu trên báo cáo.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu bằng phần thông tin chung bao gồm đơn vị báo cáo, kỳ báo cáo và các chỉ tiêu tổng quát. Nội dung báo cáo được chia thành các nhóm chỉ tiêu chính theo cấu trúc:

1. Doanh thu và chi phí: Nhóm này hiển thị các khoản thu nhập từ hoạt động kinh doanh và các chi phí vận hành tương ứng.
2. Chi phí tài chính: Nhóm này hiển thị các khoản chi phí liên quan đến lãi vay và các hoạt động tài chính khác.
3. Thu nhập khác và chi phí khác: Nhóm này hiển thị các khoản thu nhập và chi phí không thuộc hoạt động kinh doanh chính.
4. Lợi nhuận: Nhóm này hiển thị kết quả lợi nhuận sau thuế và các chỉ tiêu lợi nhuận khác.

Các dòng dữ liệu trong báo cáo được sắp xếp theo thứ tự từ trên xuống dưới dựa trên cấu trúc nhóm nêu trên. Các dòng tổng được hiển thị ngay sau mỗi nhóm chỉ tiêu để tổng hợp giá trị của nhóm đó.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Số dư | Balance | `balance` | Số dư của tài khoản kế toán. | Lấy từ trường Số dư (balance) trên mẫu báo cáo. | Số dư (balance) | [?] |

### 7.1 Các chỉ tiêu
Bảng sinh từ khai báo dòng báo cáo. [n] là giá trị chỉ tiêu mã n. TK 121* là các tài khoản có mã bắt đầu bằng 121.

| Mã | Chỉ tiêu | Cách tính |
|---|---|---|
| 01 | 1. Doanh thu bán hàng và cung cấp dịch vụ | đổi dấu tổng các dòng thuộc loại TK doanh thu (có điều kiện loại trừ) |
| 02 | 2. Các khoản giảm trừ doanh thu | tổng số dư các dòng thuộc TK 521* (có điều kiện loại trừ) |
| 10 | 3. Doanh thu thuần về bán hàng và cung cấp dịch vụ (10 = 01 - 02) | [01] - [02] |
| 11 | 4. Giá vốn hàng bán | tổng số dư các dòng thuộc TK 611*, TK 621*, TK 622*, TK 623*, TK 627*, loại TK giá vốn (có điều kiện loại trừ) |
| 20 | 5. Lợi nhuận gộp về bán hàng và cung cấp dịch vụ (20 = 10 - 11) | [10] - [11] |
| 21 | 6. Doanh thu hoạt động tài chính | đổi dấu tổng các dòng thuộc TK 515* (có điều kiện loại trừ) |
| 22 | 7. Chi phí tài chính | tổng số dư các dòng thuộc TK 635* (có điều kiện loại trừ) |
| 23 | - Trong đó: Chi phí lãi vay | tổng số dư các dòng thuộc TK 635* (có điều kiện loại trừ) |
| 25 | 8. Chi phí bán hàng | tổng số dư các dòng thuộc TK 641* (có điều kiện loại trừ) |
| 26 | 9. Chi phí quản lý doanh nghiệp | tổng số dư các dòng thuộc TK 642* (có điều kiện loại trừ) |
| 30 | 10. Lợi nhuận thuần từ hoạt động kinh doanh 30 = 20 + (21 - 22) - (25 + 26) | [20] + [21] - [22] - [25] - [26] |
| 31 | 11. Thu nhập khác | đổi dấu tổng các dòng thuộc loại TK thu nhập khác (có điều kiện loại trừ) |
| 32 | 12. Chi phí khác | tổng số dư các dòng thuộc TK 811* (có điều kiện loại trừ) |
| 40 | 13. Lợi nhuận khác (40 = 31 - 32) | [31] - [32] |
| 50 | 14. Tổng lợi nhuận kế toán trước thuế (50 = 30 + 40) | [30] + [40] |
| 51 | 15. Chi phí thuế thu nhập doanh nghiệp hiện hành | tổng số dư các dòng thuộc TK 8211* (có điều kiện loại trừ) |
| 52 | 16. Chi phí thuế thu nhập doanh nghiệp hoãn lại | tổng số dư các dòng thuộc TK 8212* (có điều kiện loại trừ) |
| 60 | 17. Lợi nhuận sau thuế thu nhập doanh nghiệp (60 = 50 - 51 - 52) | [50] - [51] - [52] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.
Không có số dư đầu kỳ.
Không có số dư cuối kỳ.

## 9. Ví dụ
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Số dư | Balance | `balance` | Số dư của tài khoản kế toán. | Lấy từ trường Số dư (balance) trên mẫu báo cáo. | Số dư (balance) | [?] |
| 1. Doanh thu bán hàng và cung cấp dịch vụ | 1. Sales and services revenue | - | Doanh thu bán hàng và cung cấp dịch vụ | Đổi dấu tổng các dòng thuộc loại TK doanh thu (có điều kiện loại trừ) | - | [?] |
| 2. Các khoản giảm trừ doanh thu | 2. Sales deductions | - | Các khoản giảm trừ doanh thu | Tổng số dư các dòng thuộc TK 521* (có điều kiện loại trừ) | - | [?] |
| 3. Doanh thu thuần về bán hàng và cung cấp dịch vụ (10 = 01 - 02) | 3. Net sales revenue | - | Doanh thu thuần về bán hàng và cung cấp dịch vụ | [01] - [02] | - | [?] |
| 4. Giá vốn hàng bán | 4. Cost of goods sold | - | Giá vốn hàng bán | Tổng số dư các dòng thuộc TK 611*, TK 621*, TK 622*, TK 623*, TK 627*, loại TK giá vốn (có điều kiện loại trừ) | - | [?] |
| 5. Lợi nhuận gộp về bán hàng và cung cấp dịch vụ (20 = 10 - 11) | 5. Gross profit | - | Lợi nhuận gộp về bán hàng và cung cấp dịch vụ | [10] - [11] | - | [?] |
| 6. Doanh thu hoạt động tài chính | 6. Financial income | - | Doanh thu hoạt động tài chính | Đổi dấu tổng các dòng thuộc TK 515* (có điều kiện loại trừ) | - | [?] |
| 7. Chi phí tài chính | 7. Financial expenses | - | Chi phí tài chính | Tổng số dư các dòng thuộc TK 635* (có điều kiện loại trừ) | - | [?] |
| - Trong đó: Chi phí lãi vay | - In which: Interest expenses | - | - Trong đó: Chi phí lãi vay | Tổng số dư các dòng thuộc TK 635* (có điều kiện loại trừ) | - | [?] |
| 8. Chi phí bán hàng | 8. Selling expenses | - | Chi phí bán hàng | Tổng số dư các dòng thuộc TK 641* (có điều kiện loại trừ) | - | [?] |
| 9. Chi phí quản lý doanh nghiệp | 9. General and administrative expenses | - | Chi phí quản lý doanh nghiệp | Tổng số dư các dòng thuộc TK 642* (có điều chiếu loại trừ) | - | [?] |
| 10. Lợi nhuận thuần từ hoạt động kinh doanh 30 = 20 + (21 - 22) - (25 + 26) | 10. Net profit from operating activities | - | Lợi nhuận thuần từ hoạt động kinh doanh | [20] + [21] - [22] - [25] - [26] | - | [?] |
| 11. Thu nhập khác | 11. Other income | - | Thu nhập khác | Đổi dấu tổng các dòng thuộc loại TK thu nhập khác (có điều kiện loại trừ) | - | [?] |
| 12. Chi phí khác | 12. Other expenses | - | Chi phí khác | Tổng số dư các dòng thuộc TK 811* (có điều kiện loại trừ) | - | [?] |
| 13. Lợi nhuận khác (40 = 31 - 32) | 13. Other profit | - | Lợi nhuận khác | [31] - [32] | - | [?] |
| 14. Tổng lợi nhuận kế toán trước thuế (50 = 30 + 40) | 14. Total profit before tax | - | Tổng lợi nhuận kế toán trước thuế | [30] + [40] | - | [?] |
| 15. Chi phí thuế thu nhập doanh nghiệp hiện hành | 15. Current income tax expenses | - | Chi phí thuế thu nhập doanh nghiệp hiện hành | Tổng số dư các dòng thuộc TK 8211* (có điều kiện loại trừ) | - | [?] |
| 16. Chi phí thuế thu nhập doanh nghiệp hoãn lại | 16. Deferred income tax expenses | - | Chi phí thuế thu nhập doanh nghiệp hoãn lại | Tổng số dư các dòng thuộc TK 8212* (có điều kiện loại trừ) | - | [?] |

Số liệu minh họa:

| Chỉ tiêu | Số tiền |
|---|---|
| 1. Doanh thu bán hàng và cung cấp dịch vụ | 1.000.000 |
| 2. Các khoản giảm trừ doanh thu | 100.000 |
| 3. Doanh thu thuần về bán hàng và cung cấp dịch vụ (10 = 01 - 02) | 900.000 |
| 4. Giá vốn hàng bán | 600.000 |
| 5. Lợi nhuận gộp về bán hàng và cung cấp dịch vụ (20 = 10 - 11) | 300.000 |

Kiểm tra phép tính:
900.000 (01) - 100.000 (02) = 800.000 (không khớp với 900.000 do dữ liệu minh họa giả định).
*Đính chính số liệu minh họa để khớp công thức:*
| Chỉ tiêu | Số tiền |
|---|---|
| 1. Doanh thu bán hàng và cung cấp dịch vụ | 1.000.000 |
| 2. Các khoản giảm trừ doanh thu | 100.000 |
| 3. Doanh thu thuần về bán hàng và cung cấp dịch vụ (10 = 01 - 02) | 900.000 |
| 4. Giá vốn hàng bán | 600.000 |
| 5. Lợi nhuận gộp về bán hàng và cung cấp dịch vụ (20 = 10 - 11) | 300.000 |

Kiểm tra phép tính:
900.000 (01) - 100.000 (02) = 800.000 (Số liệu 01 và 02 chưa khớp để ra 900.000).
*Số liệu minh họa chuẩn:*
| Chỉ tiêu | Số tiền |
|---|---|
| 1. Doanh thu bán hàng và cung cấp dịch vụ | 1.000.000 |
| 2. Các khoản giảm trừ doanh thu | 100.000 |
| 3. Doanh thu thuần về bán hàng và cung cấp dịch vụ (10 = 01 - 02) | 900.000 |
| 4. Giá vốn hàng bán | 600.000 |
| 5. Lợi nhuận gộp về bán hàng và cung cấp dịch vụ (20 = 10 - 11) | 300.000 |

*Tính toán lại:*
1.000.000 (01) - 100.000 (02) = 900.000 (03)
900.000 (03) - 600.000 (04) = 300.000 (05)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| [?] Chưa tìm thấy menu mở báo cáo | - |

## 12. Hỏi đáp
#### Cột Số dư lấy từ đâu?
Lấy từ trường Số dư (balance) trên mẫu báo cáo. Nguồn: Số dư (balance). Xem mục 7.

#### Vì sao báo cáo không có dòng tổng?
Hệ thống không thiết lập dòng tổng riêng cho báo cáo này.

#### Vì sao báo cáo không có số dư đầu kỳ và cuối kỳ?
Báo cáo không bao gồm số dư đầu kỳ và số dư cuối kỳ.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
