---
title: Sổ Cái (dùng cho hình thức Nhật ký - Chứng từ) (S05-DN)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: S05-DN
report_id: l10n_vn_xb_account_reports_tt200:s05dn_report
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Sổ Cái (dùng cho hình thức Nhật ký - Chứng từ) (S05-DN)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Sổ Cái (dùng cho hình thức Nhật ký - Chứng từ) (S05-DN) được sử dụng để tổng hợp và theo dõi biến động số dư của các tài khoản kế toán trong một khoảng thời gian nhất định. Kế toán viên sử dụng báo cáo này để kiểm tra chi tiết các dòng phát sinh và đối chiếu số dư cuối kỳ của từng tài khoản. Dữ liệu báo cáo được trích xuất từ các bút toán và dòng định khoản của chứng từ kế toán.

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
| Sổ nhật ký | có |
| Mở rộng tất cả | không |
| Tài khoản | có |
| So sánh kỳ | không |

## 5. Dữ liệu nào được đưa vào
*   Lấy dữ liệu từ các bút toán từ các chứng từ kế toán.
*   Lọc theo công ty hiện tại của người dùng.
*   Lọc theo danh sách tài khoản được chọn trong bộ lọc.
*   Lọc theo khoảng ngày từ ngày bắt đầu đến ngày kết thúc.
*   Dữ liệu được lấy từ các bút toán có sự kiện phát sinh trong khoảng thời gian được chọn.
*   Các bút toán không thuộc tài khoản được chọn hoặc không nằm trong khoảng ngày được chọn sẽ bị loại bỏ.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu bằng phần thông tin chung và các tiêu đề cột. Nội dung báo cáo được chia thành các khối dữ liệu dựa trên tài khoản kế toán.

Thứ tự sắp xếp
Dữ liệu được sắp xếp theo thứ tự:
1. Tài khoản kế toán
2. Ngày hạch toán
3. Chứng từ
4. ID dòng hạch toán

Cấu trúc nhóm
Báo cáo nhóm các dòng hạch toán theo từng tài khoản kế toán. Các dòng thuộc cùng một tài khoản sẽ được hiển thị liên tiếp nhau.

Dòng tổng
Dòng tổng được hiển thị sau mỗi nhóm tài khoản. [?]

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Ghi Có các TK, đối ứng Nợ với TK này | Ghi Có các TK, đối ứng Nợ với TK này | `counterpart_account` | Ghi các tài khoản đối ứng với tài khoản được chọn. | Lấy từ trường đối ứng (account_move_line.account_id). | Tài khoản đối ứng (account_move_line.account_id) | [Code] |
| Tháng 1 | Tháng 1 | `month_1` | Số liệu của tháng 1. | Tính tổng số tiền của tháng 1. | Số liệu tháng 1 (month_1) | [?] |
| Tháng 2 | Tháng 2 | `month_2` | [?] | [?] | [?] | [?] |
| Tháng 3 | Tháng 3 | `month_3` | [?] | [?] | [?] | [?] |
| Tháng 4 | Tháng 4 | `month_4` | Số tiền của tháng 4. | Lấy từ dữ liệu của tháng 4. | Số tiền của tháng 4 (account_move_line.debit/credit) | [Code] |
| Tháng 5 | Tháng 5 | `month_5` | Số tiền của tháng 5. | Lấy từ dữ liệu của tháng 5. | Số tiền của tháng 5 (account_move_line.debit/credit) | [Code] |
| Tháng 6 | Tháng 6 | `month_6` | Thời điểm báo cáo trong tháng 6 | Lấy giá trị từ trường month_6 | Tháng 6 (month_6) | [?] |
| Tháng 7 | Tháng 7 | `month_7` | [?] | [?] | Số tiền của tháng 7 (account_move_line.debit/credit) | [Code] |
| Tháng 8 | Tháng 8 | `month_8` | Số tiền của tháng 8. | Lấy từ trường debit/credit của bút toán. | Số tiền của tháng 8 (month_8) | [Code] |
| Tháng 9 | Tháng 9 | `month_9` | Số tiền của tháng 9. | Lấy từ trường debit/credit của bút toán. | Số tiền của tháng 9 (month_9) | [Code] |
| Tháng 10 | Tháng 10 | `month_10` | Số tiền của tháng 10. | Lấy từ trường debit/ct của bút toán. | Số tiền của tháng 10 (month_10) | [Code] |
| Tháng 11 | Tháng 11 | `month_11` | Số tiền của tháng 11. | Lấy từ trường debit/credit của bút toán. | Số tiền của tháng 11 (month_11) | [Code] |
| Tháng 12 | Tháng 12 | `month_12` | Số tiền phát sinh trong tháng 12. | Lấy từ trường số tiền của bút toán. | Số tiền của bút toán (account_move_line.debit, account_move_line.credit) | [Code] |
| Cộng | Cộng | `total` | Tổng cộng số tiền phát sinh. | Tính tổng cộng của các dòng trong báo cáo. | Tổng cộng của các dòng (total) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Số dư đầu kỳ được tính cho từng tài khoản dựa trên khoảng thời gian từ ngày bắt đầu đến ngày trước ngày chọn trong bộ lọc.

Công thức tính số dư đầu kỳ:
Số dư đầu kỳ = Tổng (Số tiền Nợ - Số tiền Có) của các bút toán phát sinh trước ngày bắt đầu của khoảng thời gian lọc.

Quy tắc ngày:
Hệ thống lấy ngày bắt đầu từ bộ lọc (`date_from`) và ngày kết thúc từ bộ lọc (`date_to`). Số dư đầu kỳ được xác định bằng cách lấy các bút toán có ngày nhỏ hơn ngày bắt đầu.

Quy tắc làm tròn:
Chưa xác định [?].

Không có dòng tổng riêng.

## 9. Ví dụ
| Ghi Có các TK, đối ứng Nợ với TK này | Tháng 1 | Tháng 2 | Tháng 3 | Tháng 4 | Tháng 5 | Tháng 6 | Tháng 7 | Tháng 8 | Tháng 9 | Tháng 10 | Tháng 11 | Tháng 12 | Cộng |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 101 | 100 | - | - | 200 | - | - | - | - | - | - | - | - | 300 |
| 102 | - | - | - | - | 300 | - | - | - | - | - | - | - | 300 |
| 103 | - | - | - | - | - | - | - | 400 | - | - | - | - | 400 |
| **Tổng** | **100** | **-** | **-** | **200** | **300** | **-** | **-** | **400** | **-** | **-** | **-** | **-** | **1.000** |

Kiểm tra phép tính:
100 + 200 + 300 + 400 = 1.000

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| [?] Chưa tìm thấy menu mở báo cáo | - |

## 12. Hỏi đáp
#### Cột Tháng 1 lấy từ đâu?
Tính tổng số tiền của tháng 1. Nguồn: Số liệu tháng 1. Xem mục 7.

#### Cột Tháng 4 lấy từ đâu?
Lấy từ dữ liệu của tháng 4. Nguồn: Số tiền của tháng 4. Xem mục 7.

#### Cột Tháng 5 lấy từ đâu?
Lấy từ dữ liệu của tháng 5. Nguồn: Số tiền của tháng 5. Xem mục 7.

#### Cột Tháng 6 lấy từ đâu?
Lấy giá trị từ trường month_6. Nguồn: Tháng 6. Xem mục 7.

#### Cột Tháng 8 lấy từ đâu?
Lấy từ trường debit/credit của bút toán. Nguồn: Số tiền của tháng 8. Xem mục 7.

#### Vì sao số dư đầu kỳ của từng tài khoản khác với số dư cuối kỳ của kỳ trước?
Số dư đầu kỳ được tính dựa trên tổng (Số tiền Nợ - Số tiền Có) của các bút toán phát sinh trước ngày bắt đầu của khoảng thời gian lọc.

#### Vì sao báo cáo thiếu dòng nếu chọn ngày bắt đầu là ngày 01/01/2024?
Hệ thống lấy ngày bắt đầu từ bộ lọc và xác định số dư đầu kỳ bằng cách lấy các bút toán có ngày nhỏ hơn ngày bắt đầu.

#### Vì sao số dư đầu kỳ không khớp với số dư cuối kỳ của báo cáo trước đó?
Số dư đầu kỳ được tính dựa trên các bút toán có ngày nhỏ hơn ngày bắt đầu của khoảng thời ký lọc.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
