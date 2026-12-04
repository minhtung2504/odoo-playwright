---
title: Sổ Cái (dùng cho hình thức Nhật ký - Chứng từ) (S05-DN)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: S05-DN
report_id: l10n_vn_xb_account_reports_tt200:s05dn_report
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Sổ Cái (dùng cho hình thức Nhật ký - Chứng từ) (S05-DN)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Sổ Cái (dùng cho hình thức Nhật ký - Chứng từ) (S05-DN) được sử dụng để theo dõi biến động và số dư của các tài khoản kế toán theo từng tài khoản cụ thể. Kế toán sử dụng báo cáo này để kiểm tra chi tiết các bút toán phát sinh trong một khoảng thời gian nhất định. Dữ liệu báo cáo được trích xuất từ các bút toán của chứng từ kế toán.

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
*   Dữ liệu được lấy từ các dòng của bút toán kế toán.
*   Hệ thống lọc các dòng có tài khoản nằm trong danh sách tài khoản được chọn.
*   Dữ liệu được lọc theo công ty hiện tại của người dùng.
*   Dữ liệu được lọc trong khoảng ngày từ ngày bắt đầu đến ngày kết thúc của kỳ báo cáo.
*   Dữ liệu được lọc theo điều kiện phạm vi nghiêm ngặt (strict range) dựa trên các tham số lọc của báo cáo.
*   Dữ liệu được sắp xếp theo thứ tự: Tài khoản, Ngày, Số chứng từ, và ID dòng.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu bằng phần thông tin chung và các tiêu đề cột. Nội dung báo cáo được chia thành các khối dữ liệu dựa trên tài khoản kế toán.

Thứ tự sắp xếp dữ liệu được thực hiện theo các tiêu chí sau:
1. Tài khoản kế toán: Nhóm các dòng theo mã tài khoản.
2. Ngày hạch toán: Sắp xếp theo trình tự thời gian tăng dần trong cùng một tài khoản.
3. Số chứng từ: Sắp xếp theo số thứ tự của chứng từ.
4. ID dòng: Sắp xếp theo ID của dòng bút toán để đảm bảo thứ tự hiển thị cố định.

Dòng tổng được hiển thị ở cuối mỗi nhóm tài khoản.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Ghi Có các TK, đối ứng Nợ với TK này | Ghi Có các TK, đối ứng Nợ với TK này | `counterpart_account` | Cho biết các tài khoản đối ứng với tài khoản hiện tại. | Lấy từ dữ liệu bút toán. | Tài khoản đối ứng (account_move_line.account_id) | [Code] |
| Tháng 1 | Tháng 1 | `month_1` | Số liệu tháng 1. | Lấy từ dữ liệu bút toán. | Tháng 1 (account_move_line.date) | [Code] |
| Tháng 2 | Tháng 2 | `month_2` | Số liệu tháng 2. | Lấy từ dữ liệu bút toán. | Tháng 2 (account_move_line.date) | [Code] |
| Tháng 3 | Tháng 3 | `month_3` | Số liệu tháng 3. | Lấy từ dữ liệu bút toán | Tháng 3 (account_move_line.date) | [Code] |
| Tháng 4 | Tháng 4 | `month_4` | Số liệu tháng 4. | Lấy từ dữ liệu bút toán. | Tháng 4 (account_move_line.date) | [Code] |
| Tháng 5 | Tháng 5 | `month_5` | [?] | [?] | [?] | [?] |
| Tháng 6 | Tháng 6 | `month_6` | [?] | [?] | [?] | [?] |
| Tháng 7 | Tháng 7 | `month_7` | [?] | [?] | [?] | [?] |
| Tháng 8 | Tháng 8 | `month_8` | [?] | [?] | [?] | [?] |
| Tháng 9 | Tháng 9 | `month_9` | [?] | [?] | [?] | [?] |
| Tháng 10 | Tháng 10 | `month_10` | [?] | [?] | [?] | [?] |
| Tháng 11 | Tháng 11 | `month_11` | [?] | [?] | [?] | [?] |
| Tháng 12 | Tháng 12 | `month_12` | [?] | [?] | [?] | [?] |
| Cộng | Cộng | `total` | [?] | [?] | [?] | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Số dư đầu kỳ được tính cho từng tài khoản dựa trên khoảng thời gian từ trước ngày bắt đầu của bộ lọc. Hệ thống lấy dữ liệu từ các bút toán có ngày trước ngày bắt đầu (`date_from`) và thuộc phạm vi tài khoản được chọn.

Số dư cuối kỳ được tính bằng cách cộng dồn các bút toán phát sinh trong khoảng thời gian từ ngày bắt đầu (`date_from`) đến ngày kết thúc (`date_to`) của bộ lọc.

Quy tắc tính toán:
- Số dư đầu kỳ: Tổng các bút toán có ngày nhỏ hơn ngày bắt đầu của bộ lọc.
- Số dư cuối kỳ: Tổng các bút toán có ngày nằm trong khoảng từ ngày bắt đầu đến ngày kết thúc của bộ lọc.
- Quy tắc ngày: Hệ thống sử dụng ngày của bút toán (`account_move_line.date`) để lọc dữ liệu.
- Quy tắc làm tròn: Chưa xác định [?].

Không có dòng tổng riêng.

## 9. Ví dụ
| Ghi Có các TK, đối ứng Nợ với TK này | Ghi Có các TK, đối ứng Nợ với TK này | Tài khoản đối ứng | Cho biết các tài khoản đối ứng với tài khoản hiện tại. | Lấy từ dữ liệu bút toán. | Tài khoản đối ứng (account_move_line.account_id) | [Code] |
| Tháng 1 | Tháng 1 | Tháng 1 | Số liệu tháng 1. | Lấy từ dữ liệu bút toán. | Tháng 1 (account_move_line.date) | [Code] |
| Tháng 2 | Tháng 2 | Tháng 2 | Số liệu tháng 2. | Lấy từ dữ liệu bút toán. | Tháng 2 (account_move_line.date) | [Code] |
| Tháng 3 | Tháng 3 | Tháng 3 | Số liệu tháng 3. | Lấy từ dữ liệu bút toán | Tháng 3 (account_move_line.date) | [Code] |
| Tháng 4 | Tháng 4 | Tháng 4 | Số liệu tháng 4. | Lấy từ dữ liệu bút toán. | Tháng 4 (account_move_line.date) | [Code] |
| Tháng 5 | Tháng 5 | Tháng 5 | [?] | [?] | [?] | [?] |
| Tháng 6 | Tháng 6 | Tháng 6 | [?] | [?] | [?] | [?] |
| Tháng 7 | Tháng 7 | Tháng 7 | [?] | [?] | [?] | [?] |
| Tháng 8 | Tháng 8 | Tháng 8 | [?] | [?] | [?] | [?] |
| Tháng 9 | Tháng 9 | Tháng 9 | [?] | [?] | [?] | [?] |
| Tháng 10 | Tháng 10 | Tháng 10 | [?] | [?] | [?] | [?] |
| Tháng 11 | Tháng 11 | Tháng 11 | [?] | [?] | [?] | [?] |
| Tháng 12 | Tháng 12 | Tháng 12 | [?] | [?] | [?] | [?] |
| Cộng | Cộng | Tổng | [?] | [?] | [?] | [?] |

Bộ dữ liệu gốc (số liệu minh họa):

| Ghi Có các TK, đối ứng Nợ với TK này | Tháng 1 | Tháng 2 | Tháng 3 | Tháng 4 |
|---|---|---|---|---|
| TK 111 | 100 | 200 | 300 | 400 |
| TK 112 | 50 | 150 | 250 | 350 |
| TK 131 | 200 | 300 | 400 | 500 |

Bảng thay đổi kết quả theo bộ lọc (số liệu minh họa):

| Bộ lọc | Ghi Có các TK, đối ứng Nợ với TK này | Tháng 1 | Tháng 2 | Tháng 3 | Tháng 4 |
|---|---|---|---|---|---|
| Không lọc | TK 111 | 100 | 200 | 300 | 400 |
| Chỉ chọn TK 111 | TK 111 | 100 | 200 | 300 | 400 |
| Chỉ chọn TK 131 | TK 131 | 200 | 300 | 400 | 500 |

Kiểm tra phép tính:
100 + 200 + 300 + 400 = 1000 (Tổng cộng cho TK 111)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| [?] Chưa tìm thấy menu mở báo cáo | - |

## 12. Hỏi đáp
#### Cột Tháng 1 lấy từ đâu?
Lấy từ dữ liệu bút toán. Nguồn: Tháng 1. Xem mục 7.

#### Cột Tháng 2 lấy từ đâu?
Lấy từ dữ liệu bút toán. Nguồn: Tháng 2. Xem mục 7.

#### Cột Tháng 3 lấy từ đâu?
Lấy từ dữ liệu bút toán. Nguồn: Tháng 3. Xem mục 7.

#### Cột Tháng 4 lấy từ đâu?
Lấy từ dữ liệu bút toán. Nguồn: Tháng 4. Xem mục 7.

#### Cột Ghi Có các TK, đối ứng Nợ với TK này lấy từ đâu?
Lấy từ dữ liệu bút toán. Nguồn: Tài khoản đối ứng. Xem mục 7.

#### Vì sao số dư đầu kỳ của một tài khoản khác với số dư cuối kỳ của kỳ trước?
Số dư đầu kỳ được tính từ các bút toán có ngày nhỏ hơn ngày bắt đầu của bộ lọc. Số dư cuối kỳ của kỳ trước có thể chứa các bút toán có ngày trùng với ngày bắt đầu của bộ lọc.

#### Vì sao báo cáo thiếu dòng khi chọn một khoảng ngày cụ thể?
Hệ thống lọc dữ liệu dựa trên ngày của bút toán (account_move_line.date) trong khoảng từ ngày bắt đầu đến ngày kết thúc của bộ lọc.

#### Vì sao số dư cuối kỳ không khớp với số dư cuối kỳ của kỳ trước?
Số dư cuối kỳ được tính bằng cách cộng dồn các bút toán phát sinh trong khoảng từ ngày bắt đầu đến ngày kết thúc của bộ lọc.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
