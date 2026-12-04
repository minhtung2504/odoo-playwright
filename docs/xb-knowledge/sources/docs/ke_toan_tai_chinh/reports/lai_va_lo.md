---
title: Lãi và lỗ
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_account_reports:profit_and_loss_report
do_tin_cay: Code
cap_nhat: 2026-11-28
nguon: ollama
---
# Lãi và lỗ

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-28 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Statement Reports → xb_account_reports.profit_and_loss_client_menu.
- Ai mở được: theo quyền xem mục cha.
- Loại: Báo cáo tài chính (công thức).

## 1. Báo cáo dùng để làm gì
Báo cáo Lãi và lỗ dùng để theo dõi biến động lợi nhuận và chi phí của doanh nghiệp trong một khoảng thời gian nhất định. Bộ phận kế toán sử dụng báo cáo này để đánh giá kết quả hoạt động kinh doanh và lập kế hoạch tài chính. Số liệu trong báo cáo được tổng hợp từ các chứng từ kế toán và các tài khoản liên quan.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Statement Reports → xb_account_reports.profit_and_loss_client_menu | Không gắn nhóm riêng, theo quyền xem mục cha |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng bảng phân tích. Người dùng có thể xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc trên màn hình | Bật |
|---|---|
| Mở rộng tất cả | có |
| Sổ nhật ký | có |

## 5. Dữ liệu nào được đưa vào
Dữ liệu được đưa vào báo cáo bao gồm:
- Dữ liệu lấy từ các bút toán (`account.move`) và các dòng định khoản (`account.move.line`).
- Các dòng được chọn dựa trên khoảng thời gian từ ngày bắt đầu đến ngày kết thúc, thuộc công ty được chọn và có trạng thái đã xác nhận hoặc đã thanh toán.
- Dữ liệu được lọc theo loại tài khoản thuộc nhóm tài khoản doanh thu, chi phí và tài khoản tài sản/nợ phải trả tùy thuộc vào cấu hình loại tài khoản trên loại khoản vay.
- Các dòng thuộc loại tài khoản không thuộc nhóm báo cáo lãi lỗ hoặc các dòng không có giá trị số tiền sẽ bị loại bỏ khỏi báo cáo.
- Dữ liệu được nhóm theo tài khoản và loại tài khoản để hiển thị cấu trúc báo cáo.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Lãi và lỗ hiển thị các chỉ tiêu tài chính theo cấu trúc phân cấp từ doanh thu đến chi phí. Báo cáo chia thành các nhóm chính bao gồm:
*   Doanh thu: Các khoản thu nhập từ hoạt động kinh doanh chính.
*   Chi phí: Các khoản chi phí vận hành và sản xuất.
*   Lợi nhuận: Các dòng tổng hợp kết quả kinh doanh.

Các dòng dữ liệu được sắp xếp theo thứ tự hiển thị trong cấu hình báo cáo. Các dòng tổng nằm ở cuối mỗi nhóm hoặc cuối báo cáo để tổng hợp giá trị cho các chỉ tiêu thành phần.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Số dư | Balance | `balance` | Số dư của tài khoản kế toán. | Lấy từ trường Số dư (balance) trên mẫu báo cáo. | Số dư (balance) của bút toán | [?] |

### 7.1 Các chỉ tiêu
Bảng sinh từ khai báo dòng báo cáo. [n] là giá trị chỉ tiêu mã n. TK 121* là các tài khoản có mã bắt đầu bằng 121.

| Mã | Chỉ tiêu | Cách tính |
|---|---|---|
| NEP | Lợi nhuận thuần | [OPINC] -[DEDUCTION] + [OIN] - [COS] - [EXP] - [DEP] |
| INC | Doanh thu | [OPINC] - [DEDUCTION] + [OIN] |
| GRP | Lợi nhuận Gộp | [OPINC] - [DEDUCTION] - [COS] |
| OPINC | Doanh thu Bán hàng và Cung cấp Dịch vụ | đổi dấu tổng các dòng thuộc [?] điều kiện lọc dòng bút toán (có điều kiện loại trừ) |
| DEDUCTION | Giảm trừ doanh thu | tổng số dư các dòng thuộc loại TK income_deduction (có điều kiện loại trừ) |
| COS | Giá vốn Hàng bán | tổng số dư các dòng thuộc loại TK giá vốn (có điều kiện loại trừ) |
| OIN | Thu nhập Khác | đổi dấu tổng các dòng thuộc loại TK thu nhập khác (có điều kiện loại trừ) |
| LEX | Chi phí | [EXP] + [DEP] |
| EXP | Chi phí | tổng số dư các dòng thuộc loại TK chi phí (có điều kiện loại trừ) |
| DEP | Khấu hao | tổng số dư các dòng thuộc loại TK khấu hao (có điều kiện loại trừ) |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Báo cáo Lãi và lỗ thuộc loại Báo cáo tài chính (công thức), được truy cập tại menu Kế toán → Báo cáo → Statement Reports.

#### Dòng tổng, số dư đầu kỳ và cuối kỳ

Không có dòng tổng riêng.
Không có số dư đầu kỳ.
Không có số dư cuối kỳ.

## 9. Ví dụ
Mức tin cậy: [?]

### 7.1 Các chỉ tiêu

Bảng sinh từ khai báo dòng báo cáo. [n] là giá trị chỉ tiêu mã n. TK 121* là các tài khoản có mã bắt đầu bằng 121.

| Mã | Chỉ tiêu | Cách tính |
|---|---|---|
| NEP | Lợi nhuận thuần | [OPINC] - [DEDUCTION] + [OIN] - [COS] - [EXP] - [DEP] |
| INC | Doanh thu | [OPINC] - [DEDUCTION] + [OIN] |
| GRP | Lợi nhuận Gộp | [OPINC] - [DEDUCTION] - [COS] |
| OPINC | Doanh thu Bán hàng và Cung cấp Dịch vụ | đổi dấu tổng các dòng thuộc [?] điều kiện lọc dòng bút toán (có điều kiện loại trừ) |
| DEDUCTION | Giảm trừ doanh thu | tổng số dư các dòng thuộc loại TK income_deduction (có điều kiện loại trừ) |
| COS | Giá vốn Hàng bán | tổng số dư các dòng thuộc loại TK giá vốn (có điều kiện loại trừ) |
| OIN | Thu nhập Khác | đổi dấu tổng các dòng thuộc loại TK thu nhập khác (có điều kiện loại trừ) |
| LEX | Chi phí | [EXP] + [DEP] |
| EXP | Chi phí | tổng số dư các dòng thuộc loại TK chi phí (có điều kiện loại trừ) |
| DEP | Khấu hao | tổng số dư các dòng thuộc loại TK khấu hao (có điều kiện loại trừ) |

### Ví dụ

Số liệu minh họa dưới đây giả định các giá trị của các chỉ tiêu để tính toán các chỉ tiêu tổng hợp.

| Chỉ tiêu | Giá trị |
|---|---|
| Doanh thu Bán hàng và Cung cấp Dịch vụ (OPINC) | 1.000.000 |
| Giảm trừ doanh thu (DEDUCTION) | 100.000 |
| Thu nhập Khác (OIN) | 50.000 |
| Giá vốn Hàng bán (COS) | 600.000 |
| Chi phí (EXP) | 200.000 |
| Khấu hao (DEP) | 50.000 |

Phép tính kiểm tra:
Doanh thu (INC) = 1.000.000 - 100.000 + 50.000 = 950.000

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Statement Reports → xb_account_reports.profit_and_loss_client_menu | Không gắn nhóm riêng, theo quyền xem mục cha |

## 12. Hỏi đáp
#### Cột Số dư lấy từ đâu?
Lấy từ trường Số dư (balance) trên mẫu báo cáo. Nguồn: Số dư (balance) của bút toán. Xem mục 7.

#### Vì sao báo cáo Lãi và lỗ không có số dư đầu kỳ và cuối kỳ?
Báo cáo này thuộc loại Báo cáo tài chính (công thức) nên không có số dư đầu kỳ và cuối kỳ.

#### Vì sao báo cáo Lãi và lỗ không có dòng tổng riêng?
Báo cáo này thuộc loại Báo cáo tài chính (công thức) nên không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
