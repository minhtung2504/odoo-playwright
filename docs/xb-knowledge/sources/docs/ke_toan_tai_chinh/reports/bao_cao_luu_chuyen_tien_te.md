---
title: Báo cáo lưu chuyển tiền tệ
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_account_reports:cash_flow_report
do_tin_cay: Code
cap_nhat: 2026-11-28
nguon: ollama
---
# Báo cáo lưu chuyển tiền tệ

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-28 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Statement Reports → xb_account_reports.cash_flow_client_menu.
- Ai mở được: theo quyền xem mục cha.
- Loại: Báo cáo tài chính (công thức).

## 1. Báo cáo dùng để làm gì
Báo cáo lưu chuyển tiền tệ dùng để theo dõi sự biến động của dòng tiền vào và ra trong một kỳ kế toán cụ thể. Bộ phận kế toán và quản trị sử dụng báo cáo này để đánh giá khả năng thanh toán và nguồn vốn của doanh nghiệp. Số liệu báo cáo được tổng hợp từ các chứng từ kế toán thuộc các loại khoản vay, khoản phải thu và các nghiệp vụ liên quan đến tiền mặt hoặc tiền gửi ngân hàng.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Statement Reports → xb_account_reports.cash_flow_client_menu | Không gắn nhóm riêng, theo quyền xem mục cha |

## 3. Các cách xem và khác biệt
Báo cáo mở dưới dạng màn hình báo cáo. Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc trên màn hình | Bật |
|---|---|
| Khoảng ngày | có |
| Mở rộng tất cả | có |
| So sánh kỳ | không |
| Sổ nhật ký | có |
| Chỉ bút toán đã vào sổ / Bao gồm bút toán chưa vào sổ | có |

## 5. Dữ liệu nào được đưa vào
Dữ liệu được đưa vào báo cáo bao gồm:
- Dữ liệu lấy từ các bút toán (`account.move`) và các loại tài khoản (`account.account`).
- Các dòng dữ liệu được chọn dựa trên khoảng thời gian báo cáo, công ty và loại tài khoản thuộc nhóm tiền mặt hoặc tương đương.
- Hệ thống lọc các bút toán có trạng thái không phải là "Đã thanh toán" hoặc "Đã ghi sổ" [?].
- Dữ liệu được nhóm theo loại tài khoản và các loại hình lưu chuyển tiền tệ (Hoạt động kinh doanh, Đầu tư, Tài chính).
- Các bút toán không thuộc phạm vi báo cáo lưu chuyển tiền tệ hoặc không có sự thay đổi về số dư trong kỳ sẽ bị loại bỏ.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu bằng phần thông tin chung và các tiêu đề nhóm. Nội dung báo cáo được chia thành các khối hoạt động chính của doanh nghiệp.

Các dòng dữ liệu được sắp xếp theo thứ tự các nhóm hoạt động. Dòng tổng của mỗi nhóm nằm ở cuối mỗi khối hoạt động.

Cấu trúc các khối:
- Hoạt động kinh doanh: Bao gồm các dòng phát sinh liên quan đến hoạt động sản xuất, kinh doanh và cung cấp dịch vụ.
- Hoạt động đầu tư: Bao gồm các dòng phát sinh liên quan đến việc mua sắm, thanh lý tài sản cố định hoặc các khoản đầu tư tài chính.
- Hoạt động tài chính: Bao gồm các dòng phát sinh liên quan đến việc huy động vốn, trả nợ gốc và lãi vay.

Thứ tự hiển thị:
1. Hoạt động kinh doanh
2. Hoạt động đầu tư
3. Hoạt động tài chính
4. Dòng tổng cộng (Tổng lưu chuyển tiền tệ thuần)

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Số dư | Balance | `balance` | Số dư của tài khoản tại thời điểm báo cáo. | Lấy từ trường Số dư (balance) của tài khoản. | Số dư (balance) của tài khoản | [?] |

### 7.1 Các chỉ tiêu
Bảng sinh từ khai báo dòng báo cáo. [n] là giá trị chỉ tiêu mã n. TK 121* là các tài khoản có mã bắt đầu bằng 121.

| Mã | Chỉ tiêu | Cách tính |
|---|---|---|
| COPN | Tiền và tương đương tiền đầu kỳ | tổng số dư các dòng thuộc loại TK tiền |
| CNET | Lưu chuyển tiền thuần trong kỳ | Dòng tiêu đề, không tính |
| COA | Lưu chuyển tiền từ hoạt động sản xuất kinh doanh | Dòng tiêu đề, không tính |
| APCUS | Tiền ứng trước từ khách hàng | đổi dấu tổng các dòng thuộc loại TK phải thu |
| CROA | Tiền Thu được từ hoạt động SXKD | đổi dấu tổng các dòng thuộc [?] điều kiện lọc dòng bút toán |
| APSUP | Tiền ứng trước cho nhà cung cấp | đổi dấu tổng các dòng thuộc loại TK phải trả |
| CPOA | Tiền trả cho hoạt động SXKD | đổi dấu tổng các dòng thuộc [?] điều kiện lọc dòng bút toán |
| CINEX | Lưu chuyển tiền từ hoạt động đầu tư & các hoạt động khác | Dòng tiêu đề, không tính |
| IN | Tiền vào | đổi dấu tổng các dòng thuộc [?] điều kiện lọc dòng bút toán |
| OUT | Tiền ra | đổi dấu tổng các dòng thuộc [?] điều kiện lọc dòng bút toán |
| CFA | Lưu chuyển tiền từ hoạt động tài chính | Dòng tiêu đề, không tính |
| IN | Tiền vào | đổi dấu tổng các dòng thuộc [?] điều kiện lọc dòng bút toán |
| OUT | Tiền ra | đổi dấu tổng các dòng thuộc [?] điều kiện lọc dòng bút toán |
| CUNCA | Lưu chuyển tiền từ các hoạt động chưa phân loại | Dòng tiêu đề, không tính |
| IN | Tiền vào | [IN] - [APCUS] - [CROA] - [IN] - [IN] (tổng số dư); tổng số dư các dòng thuộc loại TK tiền |
| OUT | Tiền ra | [OUT] - [APSUP] - [CPOA] - [OUT] - [OUT] (tổng số dư); tổng số dư các dòng thuộc loại TK tiền |
| CCLS | Tiền và tương đương tiền cuối kỳ | tổng số dư các dòng thuộc loại TK tiền |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Truy cập báo cáo tại: Kế toán → Báo cáo → Statement Reports → Báo cáo lưu chuyển tiền tệ.

#### Dòng tổng, số dư đầu kỳ và cuối kỳ

Không có dòng tổng riêng.
Không có số dư đầu kỳ.
Không có số dư cuối kỳ.

## 9. Ví dụ
Dữ liệu gốc:
- Tài khoản 1111 (Tiền mặt): Số dư 100, Phát sinh tăng 50, Phát sinh giảm 20.
- Tài khoản 1311 (Phải thu khách hàng): Số dư 30, Phát sinh tăng 10, Phát sinh giảm 40.
- Tài khoản 3311 (Phải trả nhà cung cấp): Số dư 20, Phát sinh tăng 10, Phát sinh giảm 30.

Bảng thay đổi kết quả theo bộ lọc:

| Chỉ tiêu | Bộ lọc: Tổng số dư | Bộ lọc: Phát sinh trong kỳ |
|---|---|---|
| Tiền và tương đương tiền đầu kỳ | 100 | 100 |
| Tiền ứng trước từ khách hàng | 30 | 40 |
| Tiền ứng trước cho nhà cung cấp | 20 | 30 |
| Tiền vào | 50 | 50 |
| Tiền ra | 20 | 20 |
| Tiền và tương đương tiền cuối kỳ | 130 | 130 |

Kiểm tra phép tính:
100 (Đầu kỳ) + 50 (Tiền vào) - 20 (Tiền ra) = 130 (Cuối kỳ)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Statement Reports → xb_account_reports.cash_flow_client_menu | Không gắn nhóm riêng, theo quyền xem mục cha |

## 12. Hỏi đáp
#### Cột Số dư lấy từ đâu?
Lấy từ trường Số dư (balance) của tài khoản. Nguồn: Số dư (balance) của tài khoản. Xem mục 7.

#### Vì sao báo cáo không có số dư đầu kỳ và cuối kỳ?
Hệ thống không hiển thị số dư đầu kỳ và cuối kỳ cho báo cáo này.

#### Vì sao báo cáo không có dòng tổng?
Báo cáo lưu chuyển tiền tệ không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
