---
title: Bảng tổng hợp công nợ tạm ứng
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: l10n_vn_cc1_account_reports:advance_payment_liability_summary_report
do_tin_cay: Code
cap_nhat: 2026-11-28
nguon: ollama
---
# Bảng tổng hợp công nợ tạm ứng

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-28 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Bảng tổng hợp công nợ tạm ứng được sử dụng để theo dõi và quản lý các khoản nợ phát sinh từ việc tạm ứng của khách hàng hoặc đối tác. Nhân viên kế toán sử dụng báo cáo này để đối chiếu số dư thực tế với sổ cái, lấy dữ liệu từ các bút toán liên quan đến tài khoản công nợ và tài khoản tạm ứng.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| [?] Chưa tìm thấy menu mở báo cáo | - |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng bảng phân tích. Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc trên màn hình | Bật |
|---|---|
| Khoảng ngày | có |
| Mở rộng tất cả | có |
| So sánh kỳ | không |
| Đối tác | có |
| Tài khoản | có |

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ các tài khoản kế toán thuộc danh sách xác định bởi hàm lấy danh sách tài khoản cho báo cáo công nợ tạm ứng [Code].
*   Hệ thống lọc các dòng dữ liệu dựa trên danh sách đối tác nếu người dùng chọn bộ lọc đối tác; nếu không chọn, hệ thống vẫn giữ lại các dòng không có đối tác để đảm bảo tổng số khớp với sổ cái [Code].
*   Dữ liệu được lọc theo khoảng ngày dựa trên ngày đến của bộ lọc hiện tại [Code].
*   Các dòng dữ liệu có giá trị bằng 0 ở cả bốn trường: Nợ đầu kỳ, Có đầu kỳ, Nợ kỳ này và Có kỳ này đều bị loại bỏ khỏi báo cáo [Code].
*   Dữ liệu được nhóm theo cặp đối tác và tài khoản kế toán để tính toán số dư đầu kỳ, số phát sinh trong kỳ và số dư cuối kỳ [Code].

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Bảng tổng hợp công nợ tạm ứng hiển thị danh sách các tài khoản công nợ tạm ứng theo từng đối tác.

Báo cáo được chia thành các dòng dữ liệu đại diện cho cặp Đối tác và Tài khoản. Mỗi dòng hiển thị các thông tin về số dư đầu kỳ, số phát sinh trong kỳ và số dư cuối kỳ.

Thứ tự sắp xếp của các dòng dữ liệu được quy định như sau:
1. Nhóm các dòng không có đối tác lên trước (hiển thị một dòng cho mỗi tài khoản).
2. Sắp xếp theo tên hiển thị của đối tác.
3. Sắp xếp theo mã tài khoản.

Dòng tổng được tính toán dựa trên các giá trị của các dòng con thuộc cùng một nhóm đối tác và tài khoản.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Stt | No. | `stt` | Số thứ tự của dòng trong báo cáo. | Tăng dần từ 1 cho mỗi dòng dữ liệu. | Số thứ tự (stt) | [Code] |
| Mã khách | Employee Code | `partner_code` | Mã của khách hàng. | Lấy từ trường mã tham chiếu của đối tác. | Mã khách hàng (partner_code) | [Code] |
| Tên khách hàng | Employee Name | `partner_name` | Tên của khách hàng. | Lấy từ tên hiển thị của đối tác. | Tên khách hàng (partner_name) | [Code] |
| Tài khoản | Account | `account_code` | Mã tài khoản kế toán. | Lấy từ mã của tài khoản kế toán. | Tài khoản (account_code) | [Code] |
| Nợ đầu kỳ | Opening Debit | `opening_debit` | Số dư nợ đầu kỳ. | Lấy từ giá trị nợ của số dư đầu kỳ sau khi tách biệt. | Nợ đầu kỳ (opening_debit) | [Code] |
| Có đầu kỳ | Opening Credit | `opening_credit` | Số dư Có của khoản tạm ứng tại thời điểm bắt đầu kỳ báo cáo. | Lấy từ bản đồ số dư đầu kỳ (opening_map). | Số Có của dư đầu kỳ (opening_credit) | [Code] |
| Phát sinh nợ | Period Debit | `period_debit` | Số phát sinh Nợ trong kỳ báo cáo. | Lấy từ bản đồ phát sinh trong kỳ (period_map). | Số Nợ phát sinh trong kỳ (period_debit) | [Code] |
| Phát sinh có | Period Credit | `period_credit` | Số phát sinh Có trong kỳ báo cáo. | [?] | Số Có phát sinh trong kỳ (period_credit) | [Code] |
| Nợ cuối kỳ | Closing Debit | `closing_debit` | Số dư Nợ cuối kỳ báo cáo. | Tính bằng cách lấy (Số dư đầu kỳ + Phát sinh Nợ - Phát sinh Có) và chia tách thành số dư Nợ. | Số Nợ cuối kỳ (closing_debit) | [Code] |
| Có cuối kỳ | Closing Credit | `closing_credit` | Số dư Có cuối kỳ báo cáo. | Tính bằng cách lấy (Số dư đầu kỳ + Phát sinh Nợ - Phát sinh Có) và chia tách thành số dư Có. | Số Có cuối kỳ (closing_credit) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Số dư đầu kỳ
Số dư đầu kỳ được tính bằng cách lấy giá trị thuần của số dư đầu kỳ (Số dư Nợ - Số dư Có).
Công thức: `Số dư đầu kỳ = Số dư Nợ đầu kỳ - Số dư Có đầu kỳ`
Hệ thống thực hiện tách giá trị thuần này thành hai cột Nợ và Có dựa trên quy tắc cân bằng kế toán.

Số dư cuối kỳ
Số dư cuối kỳ được tính bằng cách lấy giá trị thuần của số dư đầu kỳ cộng với giá trị thuần của biến động trong kỳ (Số dư Nợ phát sinh - Số dư Có phát sinh).
Công thức: `Số dư cuối kỳ = (Số dư Nợ đầu kỳ - Số dư Có đầu kỳ) + (Số dư Nợ phát sinh - Số dư Có phát sinh)`
Hệ thống thực hiện tách giá trị thuần này thành hai cột Nợ và Có dựa trên quy tắc cân bằng kế toán.

Quy tắc làm tròn
Hệ thống sử dụng quy tắc làm tròn của loại tiền tệ hiện tại của công ty.

Quy tắc ngày
Ngày tính toán được lấy từ trường Ngày đến (`date_to`) trong cấu hình lọc báo cáo.

## 9. Ví dụ
| Stt | Mã khách | Tên khách hàng | Tài khoản | Nợ đầu kỳ | Có đầu kỳ | Phát sinh nợ | Phát sinh có | Nợ cuối kỳ | Có cuối kỳ |
|---|---|---|---|---|---|---|---|---|---|
| 1 | KH001 | Công ty A | 131 | 100.000 | 0 | 50.000 | 20.000 | 130.000 | 0 |
| 2 | KH002 | Công ty B | 131 | 0 | 0 | 0 | 10.000 | 0 | 10.000 |
| 3 | KH003 | Công ty C | 131 | 0 | 0 | 20.000 | 10.000 | 10.000 | 0 |

Kiểm tra phép tính:
Dòng 1: 100.000 (Nợ đầu kỳ) + 50.000 (Phát sinh nợ) - 20.000 (Phát sinh có) = 130.000 (Nợ cuối kỳ)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Có thể mở chứng từ gốc từ dòng báo cáo. [Code]

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| [?] Chưa tìm thấy menu mở báo cáo | - |

## 12. Hỏi đáp
#### Cột Nợ đầu kỳ lấy từ đâu?
Lấy từ giá trị nợ của số dư đầu kỳ sau khi tách biệt. Nguồn: Nợ đầu kỳ. Xem mục 7.

#### Cột Có đầu kỳ lấy từ đâu?
Lấy từ bản đồ số dư đầu kỳ (opening_map). Nguồn: Số Có của dư đầu kỳ. Xem mục 7.

#### Cột Phát sinh nợ lấy từ đâu?
Lấy từ bản đồ phát sinh trong kỳ (period_map). Nguồn: Số Nợ phát sinh trong kỳ. Xem mục 7.

#### Cột Nợ cuối kỳ lấy từ đâu?
Tính bằng cách lấy (Số dư đầu kỳ + Phát sinh Nợ - Phát sinh Có) và chia tách thành số dư Nợ. Nguồn: Số Nợ cuối kỳ. Xem mục 7.

#### Cột Có cuối kỳ lấy từ đâu?
Tính bằng cách lấy (Số dư đầu kỳ + Phát sinh Nợ - Phát sinh Có) và chia tách thành số dư Có. Nguồn: Số Có cuối kỳ. Xem mục 7.

#### Cần lưu ý gì khi dùng báo cáo này (HT-KT-238)?
Mã tài khoản 141 được viết cứng trong logic lấy danh sách tài khoản cho báo cáo công nợ tạm ứng. Hệ thống không thể lấy dữ liệu từ các tài khoản khác nếu doanh nghiệp sử dụng tài khoản khác cho mục đích quản lý công n ý. Xem mục 13.

#### Vì sao số dư cuối kỳ khác với tổng phát sinh trong kỳ?
Số dư cuối kỳ bao gồm giá trị thuần của số dư đầu kỳ cộng với giá trị thuần của biến động trong kỳ.

#### Vì sao báo cáo hiển thị số dư đầu kỳ?
Số dư đầu kỳ được tính bằng cách lấy giá trị thuần của số dư đầu kỳ (Số dư Nợ - Số dư Có).

#### Vì sao số dư cuối kỳ được tính toán dựa trên ngày?
Ngày tính toán được lấy từ trường Ngày đến trong cấu hình lọc báo cáo.

## 13. Đánh giá hiện trạng
| Mã | Phát hiện | Ảnh hưởng | Mức | Mức tin cậy |
|---|---|---|---|---|
| HT-KT-238 | Mã tài khoản 141 được viết cứng trong logic lấy danh sách tài khoản cho báo cáo công nợ tạm ứng. | Hệ thống không thể lấy dữ liệu từ các tài khoản khác nếu doanh nghiệp sử dụng tài khoản khác cho mục đích quản lý công n ý. | Cao | [Code] |

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
