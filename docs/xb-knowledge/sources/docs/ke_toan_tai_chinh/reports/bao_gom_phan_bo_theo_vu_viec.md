---
title: Bao gồm phân bổ theo vụ việc?
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_account_reports:trial_balance_report
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Bao gồm phân bổ theo vụ việc?

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo kiểm toán → xb_account_reports.trial_balance_client_menu.
- Ai mở được: theo quyền xem mục cha.
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo dùng để lập bảng cân đối số dư nhằm kiểm tra số dư các tài khoản kế toán tại một thời điểm hoặc trong một khoảng thời gian cụ thể. Bộ phận kế toán sử dụng báo cáo này để đối chiếu số liệu, kiểm soát sự biến động của các tài khoản và phục vụ công tác lập báo cáo tài chính. Dữ liệu được lấy từ các bút toán và số dư của các tài khoản kế toán trong hệ thống.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo kiểm toán → xb_account_reports.trial_balance_client_menu | Không gắn nhóm riêng, theo quyền xem mục cha |
| Kế toán → Báo cáo → Báo cáo kiểm toán → xb_account_reports.trial_balance_client_menu | Không gắn nhóm riêng, theo quyền xem mục cha |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng bảng phân tích. Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc trên màn hình | Bật |
|---|---|
| Phân cấp tài khoản | không |
| Tài khoản phân tích | có |
| Mở rộng tất cả | có |
| So sánh tăng trưởng | không |
| Sổ nhật ký | có |

## 5. Dữ liệu nào được đưa vào
Dữ liệu được trích xuất từ các bút toán kế toán (`account.move.line`) với các điều kiện sau:
*   Dữ liệu được lấy từ các bút toán thuộc các công ty được chọn trong bộ lọc.
*   Các bút toán phải nằm trong khoảng ngày được xác định bởi bộ lọc thời gian.
*   Dữ liệu được nhóm theo tài khoản (`account_id`) và mã tài khoản (`account_code`).
*   Hệ thống lấy dữ liệu từ các bút toán có số dư hoặc có phát sinh trong kỳ.
*   Dữ liệu được quy đổi sang loại tiền tệ của báo cáo dựa trên tỷ giá tại ngày kết thúc của khoảng thời gian được chọn.
*   Các dòng không có số dư hoặc không có phát sinh trong kỳ sẽ bị loại bỏ khỏi kết quả hiển thị.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Bao gồm phân bổ theo vụ việc? hiển thị dữ liệu cân đối kế toán với cấu trúc phân bổ theo các cột thời kỳ.

Báo cáo được chia thành các khối chính sau:
*   Số dư đầu kỳ (Initial Balance): Hiển thị ở đầu báo cáo.
*   Số liệu kỳ này: Hiển thị các cột Nợ và Có của kỳ hiện tại.
*   Số liệu kỳ so sánh: Hiển thị các cột Nợ và Có của kỳ so sánh (nếu có).
*   Số dư cuối kỳ (End Balance): Hiển thị ở cuối báo cáo.

Thứ tự sắp xếp các dòng dữ liệu dựa trên Mã tài khoản (`account_code`).

Dòng tổng được tính toán và hiển thị dựa trên các quy tắc sau:
*   Số dư đầu kỳ:
    *   Nếu so sánh có kỳ trước, hệ thống lấy số dư đến ngày bắt đầu của kỳ so sánh.
    *   Nếu không có kỳ so sánh hoặc kỳ so sánh lớn hơn kỳ hiện tại, hệ thống lấy số dư đến ngày bắt đầu của kỳ hiện tại.
*   Số dư cuối kỳ:
    *   Đối với các tài khoản thông thường, hệ thống tính toán dựa trên số dư cuối cùng của kỳ hiện tại.
    *   Đối với tài khoản lợi nhuận chưa phân phối, hệ thống tính toán dựa trên tổng số dư đầu kỳ cộng với chênh lệch phát sinh trong kỳ.
    *   Đối với các tài khoản đặc biệt (như phải thu/phải trả) có cấu hình hiển thị cả hai bên, hệ thống sẽ hiển thị cả số dư Nợ và Có.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Phát sinh nợ | Debit | `debit` | Số dư phát sinh nợ của tài khoản. | Tính tổng số dư của các bút toán trong kỳ. Nếu tổng số dư lớn hơn 0 thì lấy giá trị làm phát sinh nợ, ngược lại bằng 0. | Số dư phát sinh nợ (account.move.line.balance) | [Code] |
| Phát sinh có | Credit | `credit` | Số dư phát sinh có của tài khoản. | [?] | Số dư phát sinh có (account.move.line.balance) | [Code] |
| Tên tài khoản | Account Name | `account_name` | Tên của tài khoản kế toán. | Lấy từ thông tin tài khoản. | Tên tài khoản (account.account.name) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Số dư đầu kỳ
Số dư đầu kỳ được tính toán dựa trên ngày bắt đầu của kỳ báo cáo.
- Nếu có chọn so sánh và ngày bắt đầu của kỳ so sánh nhỏ hơn ngày bắt đầu của kỳ hiện tại, hệ thống lấy ngày bắt đầu của kỳ so sánh làm mốc tính toán.
- Nếu không có so sánh hoặc ngày bắt đầu của kỳ so sánh lớn hơn ngày bắt đầu của kỳ hiện tại, hệ thống lấy ngày bắt đầu của kỳ hiện tại làm mốc tính toán.
- Hệ thống lấy ngày kết thúc của mốc tính toán trừ đi 1 ngày để xác định ngày cuối cùng của dữ liệu đầu kỳ.
- Số dư được tính bằng cách lấy tổng số dư của các bút toán thuộc tài khoản đó tính đến ngày xác định.
- Số dư Nợ được tính khi tổng số dư lớn hơn 0.
- Số dư Có được tính khi tổng số dư nhỏ hơn 0.
- Đối với các tài khoản đặc biệt được đánh dấu hiển thị cả hai bên (như khoản phải thu/phải trả), hệ thống sẽ hiển thị cả hai giá trị Nợ và Có dựa trên số dư thực tế.

Số dư cuối kỳ
Số dư cuối kỳ được tính toán dựa trên dữ liệu phát sinh trong kỳ báo cáo.
- Nếu tài khoản không được cấu hình để bao gồm số dư đầu kỳ, hệ thống tính toán số dư cuối kỳ bằng cách lấy Số dư đầu kỳ cộng với Số phát sinh Nợ trừ đi Số phát sinh Có.
- Đối với tài khoản lợi nhuận chưa phân phối, hệ thống tính toán số dư cuối kỳ bằng cách lấy Số dư đầu kỳ cộng với Số phát sinh Nợ trừ đi Số phát sinh Có.
- Các giá trị được làm tròn theo độ chính xác của loại tiền tệ tương ứng.

Quy tắc ngày
- Ngày tính toán được xác định từ trường Ngày bắt đầu của kỳ báo cáo.
- Trường hợp có so sánh, hệ thống so sánh ngày bắt đầu của kỳ so sánh và kỳ hiện tại để chọn ngày mốc phù hợp nhất.

Quy tắc làm tròn
- Hệ thống sử dụng độ chính xác của loại tiền tệ (currency precision) để làm tròn các giá trị tiền tệ trước khi tính toán tổng.

## 9. Ví dụ
| Phát sinh nợ | Phát sinh có | Tên tài khoản |
|---|---|---|
| 100.00 | 0.00 | Tiền mặt |
| 0.00 | 50.00 | Phải thu khách hàng |
| 200.00 | 0.00 | Thiết bị |

Kiểm tra phép tính:
100.00 + 0.00 = 100.00 (Phát sinh nợ của tài khoản Tiền mặt)
0.00 + 50.00 = 50.00 (Phát sinh có của tài khoản Phải thu khách hàng)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo kiểm toán → xb_account_reports.trial_balance_client_menu | Không gắn nhóm riêng, theo quyền xem mục cha |
| Kế toán → Báo cáo → Báo cáo kiểm toán → xb_account_reports.trial_balance_client_menu | Không gắn nhóm riêng, theo quyền xem mục cha |

## 12. Hỏi đáp
#### Cột Phát sinh nợ lấy từ đâu?
Tính tổng số dư của các bút toán trong kỳ. Nếu tổng số dư lớn hơn 0 thì lấy giá trị làm phát sinh nợ, ngược lại bằng 0. Nguồn: Số dư phát sinh nợ. Xem mục 7.

#### Cột Tên tài khoản lấy từ đâu?
Lấy từ thông tin tài khoản. Nguồn: Tên tài khoản. Xem mục 7.

#### Cần lưu ý gì khi dùng báo cáo này (HT-KT-237)?
Hệ thống lấy dữ liệu báo cáo từ tài khoản kế toán mà không kiểm tra quyền truy cập của người dùng. Người dùng không có quyền xem dữ liệu của các tài khoản kế toán có thể xem được báo cáo này. Xem mục 13.

#### Vì sao số dư đầu kỳ của kỳ so sánh nhỏ hơn kỳ hiện tại?
Hệ thống lấy ngày bắt đầu của kỳ so sánh làm mốc tính toán khi có chọn so sánh và ngày bắt đầu của kỳ so sánh nhỏ hơn ngày bắt đầu của kỳ hiện tại.

#### Vì sao báo cáo thiếu dòng dữ liệu của ngày cuối cùng?
Hệ thống lấy ngày kết thúc của mốc tính toán trừ đi 1 ngày để xác định ngày cuối cùng của dữ liệu đầu kỳ.

#### Vì sao số dư cuối kỳ của tài khoản không bao gồm số dư đầu kỳ?
Hệ thống tính toán số dư cuối kỳ bằng cách lấy Số dư đầu kỳ cộng với Số phát sinh Nợ trừ nhất Số phát sinh Có khi tài khoản không được cấu hình để bao gồm số dư đầu kỳ.

#### Vì sao số dư Nợ và Có của tài khoản đặc biệt hiển thị cả hai?
Đối với các tài khoản đặc biệt được đánh dấu hiển thị cả hai bên (như khoản phải thu/phải trả), hệ thống sẽ hiển thị cả hai giá trị Nợ và Có dựa trên số dư thực tế.

## 13. Đánh giá hiện trạng
| Mã | Phát hiện | Ảnh hưởng | Mức | Mức tin cậy |
|---|---|---|---|---|
| HT-KT-237 | Hệ thống lấy dữ liệu báo cáo từ tài khoản kế toán mà không kiểm tra quyền truy cập của người dùng. | Người dùng không có quyền xem dữ liệu của các tài khoản kế toán có thể xem được báo cáo này. | Cao | [Code] |

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
