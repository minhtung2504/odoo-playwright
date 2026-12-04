---
title: Báo cáo lưu chuyển tiền tệ (B03-DN)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: B03-DN
report_id: l10n_vn_xb_account_reports:cash_flow_c200_report
do_tin_cay: Code
cap_nhat: 2026-11-28
nguon: ollama
---
# Báo cáo lưu chuyển tiền tệ (B03-DN)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-28 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: Báo cáo tài chính (công thức).

## 1. Báo cáo dùng để làm gì
Báo cáo lưu chuyển tiền tệ (B03-DN) dùng để theo dõi sự biến động của dòng tiền vào và ra trong một kỳ kế toán cụ thể. Bộ phận kế toán sử dụng báo cáo này để phân tích khả năng thanh toán và nguồn vốn của doanh nghiệp. Số liệu báo cáo được tổng hợp từ các chứng từ kế toán liên quan đến dòng tiền.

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
- Dữ liệu lấy từ các bút toán kế toán (`account.move`) thuộc các loại tài khoản thuộc nhóm tài khoản tiền mặt, tương đương tiền, đầu tư tài chính ngắn hạn, và các tài khoản liên quan đến hoạt động kinh doanh.
- Hệ thống lọc các bút toán có trạng thái đã ghi sổ (`posted`) và thuộc công ty được chọn trong bộ lọc báo cáo.
- Dữ liệu được lọc theo khoảng thời gian từ ngày bắt đầu đến ngày kết thúc của kỳ báo cáo.
- Các dòng phát sinh được phân loại dựa trên loại tài khoản và sự biến động của dòng tiền (dòng tiền từ hoạt động kinh doanh, hoạt động đầu tư, hoạt động tài chính).
- Các bút toán không thuộc các loại tài khoản quy định hoặc không có trạng thái đã ghi sổ sẽ bị loại bỏ khỏi báo cáo.
- Dữ liệu được tổng hợp và tính toán dựa trên công thức của báo cáo lưu chuyển tiền tệ để xác định dòng tiền thuần và dòng tiền cuối kỳ.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu bằng phần thông tin chung bao gồm tên báo cáo, kỳ báo cáo và đơn vị tính.

Nội dung báo cáo được chia thành các nhóm chính:
- Lưu chuyển tiền tệ từ hoạt động kinh doanh: Tổng hợp các dòng tiền phát sinh từ hoạt động sản xuất, kinh doanh và cung cấp dịch vụ.
- Lưu chuyển tiền tệ từ hoạt động đầu tư: Tổng hợp các dòng tiền phát sinh từ việc mua sắm, thanh lý tài sản cố định và các khoản đầu tư khác.
- Lưu chuyển tiền tệ từ hoạt động tài chính: Tổng hợp các dòng tiền phát sinh từ việc huy động vốn, trả nợ gốc và lãi vay.

Các dòng dữ liệu trong báo cáo được sắp xếp theo thứ tự xuất hiện trong các nhóm trên. Dòng tổng của mỗi nhóm nằm ở cuối mỗi nhóm tương ứng.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Số dư | Balance | `balance` | [?] | Lấy từ trường Số dư (balance). | Số dư của bút toán (balance) | [?] |

### 7.1 Các chỉ tiêu
Bảng sinh từ khai báo dòng báo cáo. [n] là giá trị chỉ tiêu mã n. TK 121* là các tài khoản có mã bắt đầu bằng 121.

| Mã | Chỉ tiêu | Cách tính |
|---|---|---|
| 20 | I. Lưu chuyển tiền từ hoạt động kinh doanh | [01] + [02] + [03] + [04] + [05] + [06] + [07] |
| 01 | 1. Tiền thu từ bán hàng, cung cấp dịch vụ và doanh thu khác | [01_01] + [01_02] |
| 01_01 | 1.1 Thanh toán trực tiếp bằng tiền | tổng số dư các dòng thuộc loại TK tiền (có điều kiện loại trừ) |
| 01_02 | 1.2 Thanh toán qua công nợ | đổi dấu tổng các dòng thuộc TK 131* (có điều kiện loại trừ) |
| 02 | 2. Tiền chi trả cho người cung cấp hàng hóa và dịch vụ | [02_01] + [02_02] |
| 02_01 | 2.1 Thanh toán trực tiếp bằng tiền | đổi dấu tổng các dòng thuộc TK 15*, TK 121*, TK 242*, loại TK chi phí (có điều kiện loại trừ) |
| 02_02 | 2.2 Thanh toán qua công nợ | đổi dấu tổng các dòng thuộc TK 331* (có điều kiện loại trừ) |
| 03 | 3. Tiền chi trả cho người lao động | đổi dấu tổng các dòng thuộc TK 334* (có điều kiện loại trừ) |
| 04 | 4. Tiền lãi vay đã trả | [04_01] + [04_02] |
| 04_01 | 4.1 Thanh toán trực tiếp bằng tiền | đổi dấu tổng các dòng thuộc TK 635* |
| 04_02 | 4.2 Thanh toán qua công nợ | đổi dấu tổng các dòng thuộc TK 335*, loại TK phải trả |
| 05 | 5. Thuế thu nhập doanh nghiệp đã nộp | đổi dấu tổng các dòng thuộc TK 3334* |
| 06 | 6. Tiền thu khác từ hoạt động kinh doanh | tổng số dư các dòng thuộc loại TK tiền; [01] + [22_01] + [22_03] + [24] + [26] + [27] + [31] + [33]; [06] - [06] |
| 07 | 7. Tiền chi khác cho hoạt động kinh doanh | tổng số dư các dòng thuộc loại TK tiền; [02] + [03] + [04] + [05] + [21] + [22_02] + [22_04] + [23] + [25] + [32] + [34] + [35] + [36] + [61]; [07] - [07] |
| 30 | II. Lưu chuyển tiền từ hoạt động đầu tư | [21] + [22] + [23] + [24] + [25] + [26] + [27] |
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
| 25_01 | 5.1 Thanh toán trực tiếp bằng tiền | tổng số dư các dòng thuộc loại TK tiền, loại TK tài sản ngắn hạn |
| 25_02 | 5.2 Thanh toán qua công nợ | đổi dấu tổng các dòng thuộc loại TK phải trả |
| 26 | 6.Tiền thu hồi đầu tư góp vốn vào đơn vị khác | [26_01] + [26_02] (đổi dấu tổng) |
| 26_01 | 6.1 Thanh toán trực tiếp bằng tiền | tổng số dư các dòng thuộc loại TK tiền, loại TK tài sản ngắn hạn |
| 26_02 | 6.2 Thanh toán qua công nợ | đổi dấu tổng các dòng thuộc loại TK phải thu |
| 27 | 7.Tiền thu lãi cho vay, cổ tức và lợi nhuận được chia | [27_01] + [27_02] |
| 27_01 | 7.1 Thanh toán trực tiếp bằng tiền | tổng số dư các dòng thuộc loại TK tiền, loại TK tài sản ngắn hạn |
| 27_02 | 7.2 Thanh toán qua công nợ | đổi dấu tổng các dòng thuộc loại TK phải thu |
| 40 | III. Lưu chuyển tiền từ hoạt động tài chính | [31] + [32] + [33] + [34] + [35] + [36] |
| 31 | 1. Tiền thu từ phát hành cổ phiếu, nhận vốn góp của chủ sở hữu | đổi dấu tổng các dòng thuộc TK 419*, TK 411* (có điều kiện loại trừ) |
| 32 | 2. Tiền trả lại vốn góp cho các chủ sở hữu, mua lại cổ phiếu  của doanh nghiệp đã phát hành | đổi dấu tổng các dòng thuộc TK 419*, TK 411* (có điều kiện loại trừ) |
| 33 | 3. Tiền thu từ đi vay | đổi dấu tổng các dòng thuộc TK 3411*, TK 3431*, TK 3432*, TK 41112*, TK 171* |
| 34 | 4. Tiền trả nợ gốc vay | đổi dấu tổng các dòng thuộc TK 3411*, TK 3431*, TK 3432*, TK 41112*, TK 171* |
| 35 | 5. Tiền chi trả nợ thuê tài chính | đổi dấu tổng các dòng thuộc TK 3412 |
| 36 | 6. Cổ tức, lợi nhuận đã trả cho chủ sở hữu | [36_01] + [36_02] |
| 36_01 | 6.1 Thanh toán trực tiếp bằng tiền | đổi dấu tổng các dòng thuộc TK 421* |
| 36_02 | 6.2 Thanh toán qua công nợ | đổi dấu tổng các dòng thuộc TK 338* |
| 50 | Lưu chuyển tiền thuần trong kỳ (50 = 20 + 30 + 40) | [20] + [30] + [40] |
| 60 | Tiền và tương đương tiền đầu kỳ | tổng số dư các dòng thuộc loại TK tiền |
| 61 | Ảnh hưởng của thay đổi tỷ giá hối đoái quy đổi ngoại tệ | tổng số dư các dòng thuộc loại TK tiền |
| 70 | Tiền và tương đương tiền cuối kỳ (70 = 50 + 60 + 61) | [50] + [60] + [61] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.
Không có số dư đầu kỳ.
Không có số dư cuối kỳ.

## 9. Ví dụ
| Mã | Chỉ tiêu | Cách tính |
|---|---|---|
| 01_01 | 1.1 Thanh toán trực tiếp bằng tiền | tổng số dư các dòng thuộc loại TK tiền (có điều kiện loại trừ) |
| 01_02 | 1.2 Thanh toán qua công nợ | đổi dấu tổng các dòng thuộc TK 131* (có điều kiện loại trừ) |
| 02_01 | 2.1 Thanh toán trực tiếp bằng tiền | đổi dấu tổng các dòng thuộc TK 15*, TK 121*, TK 242*, loại TK chi phí (có điều kiện loại trừ) |
| 02_02 | 2.2 Thanh toán qua công nợ | đổi dấu tổng các dòng thuộc TK 331* (có điều kiện loại trừ) |
| 03 | 3. Tiền chi trả cho người lao động | đổi dấu tổng các dòng thuộc TK 334* (có điều kiện loại trừ) |

Số liệu minh họa:

| Mã | Chỉ tiêu | Cách tính | Kết quả |
|---|---|---|---|
| 01_01 | 1.1 Thanh toán trực tiếp bằng tiền | tổng số dư các dòng thuộc loại TK tiền (có điều kiện loại trừ) | 100.000.000 |
| 01_02 | 1.2 Thanh toán qua công nợ | đổi dấu tổng các dòng thuộc TK 131* (có điều kiện loại trừ) | 50.000.000 |
| 02_01 | 2.1 Thanh toán trực tiếp bằng tiền | đổi dấu tổng các dòng thuộc TK 15*, TK 121*, TK 242*, loại TK chi phí (có điều kiện loại trừ) | 30.000.000 |
| 02_02 | 2.2 Thanh toán qua công nợ | đổi dấu tổng các dòng thuộc TK 331* (có điều kiện loại trừ) | 20.000.000 |
| 03 | 3. Tiền chi trả cho người lao động | đổi dấu tổng các dòng thuộc TK 334* (có điều kiện loại trừ) | 10.000.000 |

Kiểm tra phép tính:
100.000.000 (01_01) + 50.000.000 (01_02) = 150.000.000 (Tổng mục 01)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| [?] Chưa tìm thấy menu mở báo cáo | - |

## 12. Hỏi đáp
#### Cột Số dư lấy từ đâu?
Lấy từ trường Số dư (balance). Nguồn: Số dư của bút toán (balance). Xem mục 7.

#### Vì sao báo cáo thiếu dòng tổng và số dư?
Hệ thống không hiển thị dòng tổng riêng và không có số dư đầu kỳ hoặc cuối kỳ trong báo cáo này.

#### Vì sao báo cáo hiển thị các dòng dữ liệu khác nhau?
Báo cáo dựa trên các bộ lọc Khoảng ngày, Mở rộng tất cả, So sánh kỳ và Chỉ bút toán đã vào sổ/Bao gồm bút toán chưa vào sổ.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
