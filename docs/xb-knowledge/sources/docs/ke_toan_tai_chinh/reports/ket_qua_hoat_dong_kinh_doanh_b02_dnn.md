---
title: Kết quả hoạt động kinh doanh (B02-DNN)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: B02-DNN
report_id: l10n_vn_xb_account_reports:profit_and_loss_c133_report
do_tin_cay: Code
cap_nhat: 2026-11-28
nguon: ollama
---
# Kết quả hoạt động kinh doanh (B02-DNN)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-28 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: Báo cáo tài chính (công thức).

## 1. Báo cáo dùng để làm gì
Báo cáo Kết quả hoạt động kinh doanh (B02-DNN) dùng để tổng hợp tình hình hoạt động kinh doanh của doanh nghiệp trong một kỳ nhất định. Bộ phận kế toán sử dụng báo cáo này để theo dõi doanh thu, chi phí và lợi nhuận thuần. Số liệu trong báo cáo được tổng hợp từ các chứng từ kế toán và các tài khoản liên quan đến doanh thu, chi phí và các khoản mục kinh doanh khác.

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

## 5. Dữ liệu nào được đưa vào
Dữ liệu được đưa vào báo cáo bao gồm:
- Dữ liệu lấy từ các bút toán (`account.move`) thuộc các loại tài khoản thuộc nhóm doanh thu, chi phí và các tài khoản liên quan đến kết quả kinh doanh.
- Hệ thống lọc các bút toán có trạng thái đã ghi sổ (`posted`) và thuộc công ty được chọn trong bộ lọc báo cáo.
- Dữ liệu được lọc theo khoảng thời gian từ ngày bắt đầu đến ngày kết thúc của kỳ báo cáo.
- Các bút toán thuộc loại tài khoản không thuộc nhóm doanh thu, chi phí hoặc các tài khoản không liên quan đến kết quả kinh doanh bị loại bỏ.
- Dữ liệu được nhóm theo loại tài khoản để tính toán các chỉ tiêu trên báo cáo.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu bằng phần tiêu đề và các thông tin định danh báo cáo. Nội dung báo cáo được chia thành các nhóm chỉ tiêu chính để phản ánh kết quả hoạt động kinh doanh.

Các chỉ tiêu được sắp xếp theo thứ tự từ trên xuống dưới. Dòng tổng của mỗi nhóm nằm ở cuối mỗi nhóm chỉ tiêu.

Chưa xác định [?] cách báo cáo chia khối hoặc nhóm cụ thể.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Số dư | Balance | `balance` | Số dư của tài khoản. | Lấy từ trường Số dư (balance). | Số dư (balance) | [?] |

### 7.1 Các chỉ tiêu
Bảng sinh từ khai báo dòng báo cáo. [n] là giá trị chỉ tiêu mã n. TK 121* là các tài khoản có mã bắt đầu bằng 121.

| Mã | Chỉ tiêu | Cách tính |
|---|---|---|
| 01 | 1. Doanh thu bán hàng và cung cấp dịch vụ | đổi dấu tổng các dòng thuộc loại TK doanh thu (có điều kiện loại trừ) |
| 02 | 2. Các khoản giảm trừ doanh thu | tổng số dư các dòng thuộc loại TK doanh thu (có điều kiện loại trừ) |
| 10 | 3. Doanh thu thuần về bán hàng và cung cấp dịch vụ (10 = 01 - 02) | [01] - [02] |
| 11 | 4. Giá vốn hàng bán | tổng số dư các dòng thuộc TK 611*, TK 621*, TK 622*, TK 623*, TK 627*, loại TK giá vốn (có điều kiện loại trừ) |
| 20 | 5. Lợi nhuận gộp về bán hàng và cung cấp dịch vụ (20 = 10 - 11) | [10] - [11] |
| 21 | 6. Doanh thu hoạt động tài chính | đổi dấu tổng các dòng thuộc TK 515* (có điều kiện loại trừ) |
| 22 | 7. Chi phí tài chính | tổng số dư các dòng thuộc TK 635* (có điều kiện loại trừ) |
| 23 | - Trong đó: Chi phí lãi vay | tổng số dư các dòng thuộc TK 635* (có điều kiện loại trừ) |
| 24 | 8. Chi phí quản lý kinh doanh | tổng số dư các dòng thuộc TK 642* (có điều kiện loại trừ) |
| 30 | 9. Lợi nhuận thuần từ hoạt động kinh doanh 30 = 20 + 21 - 22 - 24 | [20] + [21] - [22] - [24] |
| 31 | 10. Thu nhập khác | đổi dấu tổng các dòng thuộc loại TK thu nhập khác (có điều kiện loại trừ) |
| 32 | 11. Chi phí khác | tổng số dư các dòng thuộc TK 811* (có điều kiện loại trừ) |
| 40 | 12. Lợi nhuận khác (40 = 31 - 32) | [31] - [32] |
| 50 | 13. Tổng lợi nhuận kế toán trước thuế (50 = 30 + 40) | [30] + [40] |
| 51 | 14. Chi phí thuế thu nhập doanh nghiệp hiện hành | tổng số dư các dòng thuộc TK 821* (có điều kiện loại trừ) |
| 60 | 15. Lợi nhuận sau thuế thu nhập doanh nghiệp (60 = 50 - 51) | [50] - [51] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.
Không có số dư đầu kỳ.
Không có số dư cuối kỳ.

## 9. Ví dụ
| Số dư | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| 100,000 | Balance | `balance` | Số dư của tài khoản. | Lấy từ trường Số dư (balance). | Số dư (balance) | [?] |
| 50,000 | Balance | `balance` | Số dư của tài khoản. | Lấy từ trường Số dư (balance). | Số dư (balance) | [?] |
| 150,000 | Balance | `balance` | Số dư của tài khoản. | Lấy từ trường Số dư (balance). | Số dư (balance) | [?] |

Kiểm tra phép tính:
100,000 + 50,000 = 150,000

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| [?] Chưa tìm thấy menu mở báo cáo | - |

## 12. Hỏi đáp
#### Cột Số dư lấy từ đâu?
Lấy từ trường Số dư (balance). Nguồn: Số dư (balance). Xem mục 7.

#### Vì sao báo cáo không có dòng tổng?
Hệ thống không thiết lập dòng tổng riêng cho báo cáo này.

#### Vì sao báo cáo không có số dư đầu kỳ và cuối kỳ?
Báo cáo không bao gồm số dư đầu kỳ và cuối kỳ.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
