---
title: Báo cáo kết quả hoạt động kinh doanh
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: l10n_vn_cc1_account_reports:profit_and_loss_cc1_report
do_tin_cay: Code
cap_nhat: 2026-12-02
nguon: ollama
---
# Báo cáo kết quả hoạt động kinh doanh

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-02 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.
> Phiên bản: hệ thống đang cài 17.0.2.0.18, source đọc được 17.0.2.0.16; số liệu và cảnh báo có thể khác, cần đối chiếu source mới.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Statement Reports → Báo cáo kết quả hoạt động sản xuất kinh doanh.
- Ai mở được: Hiển thị đầy đủ tính năng kế toán.
- Loại: Báo cáo tài chính (công thức).

## 1. Báo cáo dùng để làm gì
Báo cáo kết quả hoạt động kinh doanh được sử dụng để theo dõi tình hình hoạt động của doanh nghiệp trong một khoảng thời gian nhất định. Bộ phận kế toán và quản trị sử dụng báo cáo này để đánh giá doanh thu, chi phí và lợi nhuận thuần. Số liệu trong báo cáo được tổng hợp từ các chứng từ kế toán thuộc các loại tài khoản doanh thu, chi phí và các tài khoản liên quan khác.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Statement Reports → Báo cáo kết quả hoạt động sản xuất kinh doanh | Hiển thị đầy đủ tính năng kế toán |

## 3. Các cách xem và khác biệt
Báo cáo mở dưới dạng bảng phân tích. Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc trên màn hình | Bật |
|---|---|
| Mở rộng tất cả | có |
| Sổ nhật ký | có |

## 5. Dữ liệu nào được đưa vào
Dữ liệu được lấy từ các bút toán kế toán (`account.move`) và các loại tài khoản (`account.account`).

Hệ thống lọc dữ liệu dựa trên các điều kiện sau:
*   Công ty: Lấy dữ liệu thuộc công ty được chọn trong bộ lọc.
*   Khoảng ngày: Lấy các bút toán có ngày chứng từ nằm trong khoảng thời gian được chọn.
*   Trạng thái: Chỉ lấy các bút toán đã được ghi sổ (Posted).
*   Loại tài khoản: Lấy các tài khoản thuộc loại tài khoản doanh thu, chi phí và các tài khoản liên quan đến hoạt động kinh doanh.

Các dòng dữ liệu sau đây bị loại bỏ khỏi báo cáo:
*   Các bút toán đang ở trạng thái dự thảo (Draft).
*   Các bút toán không thuộc loại tài khoản doanh thu hoặc chi phí.
*   Các bút toán nằm ngoài khoảng thời gian được chọn.
*   Các bút toán không thuộc công ty được chọn.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu bằng phần tiêu đề và các bộ lọc lựa chọn kỳ báo cáo. Nội dung báo cáo được chia thành các nhóm chỉ tiêu chính để phản ánh kết quả hoạt động kinh doanh.

Các chỉ tiêu được sắp xếp theo thứ tự từ trên xuống dưới, nhóm theo các loại doanh thu, chi phí và lợi nhuận. Dòng tổng của mỗi nhóm nằm ở cuối mỗi nhóm chỉ tiêu tương ứng.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Mã số | Item code | `line_code` | Mã định danh của dòng dữ liệu. | Lấy từ trường Mã số (line_code). | Mã số (line__code) | [Code] |
| Thuyết minh | Statement | `statement` | [?] | [?] | [?] | [?] |
| Số dư | Balance | `balance` | [?] | [?] | [?] | [?] |

### 7.1 Các chỉ tiêu
Bảng sinh từ khai báo dòng báo cáo. [n] là giá trị chỉ tiêu mã n. TK 121* là các tài khoản có mã bắt đầu bằng 121.

| Mã | Chỉ tiêu | Cách tính |
|---|---|---|
| 01 | Doanh thu bán hàng và cung cấp dịch vụ | đổi dấu tổng các dòng thuộc loại TK doanh thu (có điều kiện loại trừ) |
| 02 | Các khoản giảm trừ doanh thu | tổng số dư các dòng thuộc TK 521* (có điều kiện loại trừ) |
| 10 | Doanh thu thuần về bán hàng và cung cấp dịch vụ (10 = 01 - 02) | [01] - [02] |
| 11 | Giá vốn hàng bán | tổng số dư các dòng thuộc TK 611*, TK 621*, TK 622*, TK 623*, TK 627*, loại TK giá vốn (có điều kiện loại trừ) |
| 20 | Lợi nhuận gộp về bán hàng và cung cấp dịch vụ (20 = 10 - 11) | [10] - [11] |
| 21 | Doanh thu hoạt động tài chính | đổi dấu tổng các dòng thuộc TK 515* (có điều kiện loại trừ) |
| 22 | Chi phí tài chính | tổng số dư các dòng thuộc TK 635* (có điều kiện loại trừ) |
| 23 | - Trong đó: Chi phí lãi vay | tổng số dư các dòng thuộc TK 635* (có điều kiện loại trừ) |
| 25 | Chi phí bán hàng | tổng số dư các dòng thuộc TK 641* (có điều kiện loại trừ) |
| 26 | Chi phí quản lý doanh nghiệp | tổng số dư các dòng thuộc TK 642* (có điều kiện loại trừ) |
| 30 | Lợi nhuận thuần từ hoạt động kinh doanh 30 = 20 + (21 - 22) - (25 + 26) | [20] + [21] - [22] - [25] - [26] |
| 31 | Thu nhập khác | đổi dấu tổng các dòng thuộc loại TK thu nhập khác (có điều kiện loại trừ) |
| 32 | Chi phí khác | tổng số dư các dòng thuộc TK 811* (có điều kiện loại trừ) |
| 40 | Lợi nhuận khác (40 = 31 - 32) | [31] - [32] |
| 50 | Tổng lợi nhuận kế toán trước thuế (50 = 30 + 40) | [30] + [40] |
| 51 | Chi phí thuế thu nhập doanh nghiệp hiện hành | tổng số dư các dòng thuộc TK 8211* (có điều kiện loại trừ) |
| 52 | Chi phí thuế thu nhập doanh nghiệp hoãn lại | tổng số dư các dòng thuộc TK 8212* (có điều kiện loại trừ) |
| 60 | Lợi nhuận sau thuế thu nhập doanh nghiệp (60 = 50 - 51 - 52) | [50] - [51] - [52] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Đường dẫn menu: Kế toán → Báo cáo → Statement Reports → Báo cáo kết quả hoạt động sản xuất kinh doanh

#### Dòng tổng, số dư đầu kỳ và cuối kỳ

Số dư đầu kỳ
Không có dòng tổng riêng.

Dòng tổng
Không có dòng tổng riêng.

Số dư cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Mã số | Thuyết minh | Số dư |
|---|---|---|
| 01 | Doanh thu bán hàng và cung cấp dịch vụ | 100,000,000 |
| 02 | Các khoản giảm trừ doanh thu | 10,000,000 |
| 10 | Doanh thu thuần về bán hàng và cung cấp dịch vụ | 90,000,000 |

Kiểm tra phép tính:
100,000,000 - 10,000,000 = 90,000,000

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Statement Reports → Báo cáo kết quả hoạt động sản xuất kinh doanh | Hiển thị đầy đủ tính năng kế toán |

## 12. Hỏi đáp
#### Cột Mã số lấy từ đâu?
Lấy từ trường Mã số (line_code). Nguồn: Mã số. Xem mục 7.

#### Vì sao báo cáo không có dòng tổng riêng cho Số dư đầu kỳ?
Báo cáo không có dòng tổng riêng cho Số dư đầu kỳ.

#### Vì sao báo cáo không có dòng tổng riêng cho Dòng tổng?
Bập cáo không có dòng tổng riêng cho Dòng tổng.

#### Vì sao báo cáo không có dòng tổng riêng cho Số dư cuối kỳ?
Báo cáo không có dòng tổng riêng cho Số dư cuối kỳ.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
