---
title: Bảng kê chứng từ theo tài khoản đối ứng
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_account_reports_custom:account_counterpart_statement_report
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Bảng kê chứng từ theo tài khoản đối ứng

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Bảng kê chứng từ theo tài khoản đối ứng được sử dụng để liệt kê chi tiết các bút toán phát sinh liên quan đến các tài khoản kế toán trong một khoảng thời gian nhất định. Báo cáo này phục vụ cho nhân viên kế toán trong việc đối chiếu và kiểm tra số dư, chi tiết các nghiệp vụ phát sinh trên từng tài khoản. Dữ liệu báo cáo được trích xuất từ các bút toán có số dư Nợ hoặc Có khác không.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| [?] Chưa tìm thấy menu mở báo cáo | - |

## 3. Các cách xem và khác biệt
Báo cáo mở dưới dạng màn hình báo cáo. Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc trên màn hình | Bật |
|---|---|
| Phân cấp tài khoản | không |
| Khoảng ngày | có |
| Mở rộng tất cả | có |
| So sánh kỳ | không |
| Đối tác | có |
| Chỉ bút toán đã vào sổ / Bao gồm bút toán chưa vào sổ | không |
| Sổ nhật ký | không |
| Tài khoản | có |

## 5. Dữ liệu nào được đưa vào
*   Lấy dữ liệu từ các dòng bút toán (`move.line.views`) có tài khoản kế toán nằm trong danh sách tài khoản được chọn hoặc các tài khoản con của chúng.
*   Điều kiện chọn dòng bao gồm:
    *   Ngày hạch toán nằm trong khoảng từ ngày bắt đầu đến ngày kết thúc.
    *   Tài khoản kế toán thuộc danh sách tài khoản được chọn hoặc có mã bắt đầu bằng mã của tài khoản được chọn.
    *   Số tiền Nợ hoặc Số tiền Có khác 0.
*   Dữ liệu được lọc dựa trên các tùy chọn cấu hình trong báo cáo (như khoảng ngày và danh sách tài khoản).
*   Các dòng không có số dư Nợ và Số dư Có đều bằng 0 đều bị loại bỏ khỏi báo cáo.
*   Hệ thống tự động bao gồm các tài khoản con khi người dùng chọn một tài khoản mẹ dựa trên mã tài khoản.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Bảng kê chứng từ theo tài khoản đối ứng hiển thị danh sách các bút toán phát sinh dựa trên các tài khoản được chọn. Hệ thống tự động lấy thêm các tài khoản con có mã bắt đầu bằng mã của tài khoản gốc để đưa vào báo cáo.

Báo cáo được chia thành các khối dữ liệu sau:
*   Khối chi tiết: Hiển thị các dòng phát sinh của từng tài khoản.
*   Khối tổng cộng: Hiển thị tổng số dư Nợ và Có của tất cả các tài khoản trong phạm vi lọc.

Thứ tự sắp xếp các dòng trong báo cáo được thực hiện theo Mã tài khoản tăng dần.

Dòng tổng cộng nằm ở cuối báo cáo, hiển thị tổng giá trị Nợ và Có của các bút toán có phát sinh (Nợ hoặc Có khác 0) trong khoảng thời gian và tài khoản đã chọn.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Ngày | Date | `date` | Ngày của bút toán. | Lấy từ trường date của bút toán. | Ngày của bút toán (date) | [Code] |
| Số | Number | `name` | Số của bút toán. | Lấy từ trường name của bút toán. | Số của bút toán (name) | [Code] |
| Tên khách hàng | Partner Name | `partner_name` | Tên của khách hàng. | Lấy từ trường partner_name của bút toán. | Tên khách hàng (partner_name) | [Code] |
| Diễn giải | Narration | `narration` | Nội dung diễn giải của bút toán. | Lấy từ trường narration của bút toán. | Diễn giải (narration) | [Code] |
| Tài khoản | Account | `account_code` | Cho biết mã tài khoản. | Lấy từ mã tài khoản (account.code). | Mã tài khoản (account.code) | [Code] |
| TK Đ.Ứng | Counterpart Account | `counterpart_account` | Cho biết tài khoản đối ứng. | Lấy từ tài khoản đối ứng (counterpart_account). | Tài khoản đối ứng (counterpart_account) | [Code] |
| PS Nợ | Debit | `debit` | Cho biết số tiền nợ. | Lấy từ số tiền nợ (debit). | Số tiền nợ (debit) | [Code] |
| PS có | Credit | `credit` | Cho biết số tiền có. | Lấy từ số tiền có (credit). | Số tiền có (credit) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Dòng tổng
Hệ thống tính toán dòng tổng dựa trên các bút toán có phát sinh trong khoảng thời gian được chọn và thuộc các tài khoản được chọn (bao gồm cả tài khoản con).
*   Công thức:
    *   Tổng Nợ = Tổng các giá trị Nợ của các bút toán thỏa mãn điều kiện lọc.
    *   Tổng Có = Tổng các giá trị Có của các bút toán thỏa mãn điều kiện lọc.
*   Điều kiện lọc:
    *   Tài khoản thuộc danh sách tài khoản được chọn hoặc là tài khoản con của các tài khoản này.
    *   Bút toán có giá trị Nợ khác 0 hoặc Có khác 0.
    *   Thời gian của bút toán nằm trong khoảng từ ngày bắt đầu đến ngày kết thúc.
*   Quy tắc tính toán:
    *   Hệ thống lấy dữ liệu từ các bút toán hiển thị trên báo cáo để cộng dồn.
    *   Dòng tổng hiển thị với nhãn TỔNG.
*   Quy tắc ngày:
    *   Sử dụng khoảng thời gian được chọn trong bộ lọc báo cáo.

Số dư đầu kỳ
Không có dòng tổng riêng.

Số dư cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Ngày | Số | Tên khách hàng | Diễn giải | Tài khoản | TK Đ.Ứng | PS Nợ | PS có |
|---|---|---|---|---|---|---|---|
| 01/01/2024 | SO001 | Khách hàng A | Thanh toán tiền hàng | 111 | 131 | 100 | - |
| 02/01/2024 | SO002 | Khách hàng B | Nhận tiền mặt | 111 | 131 | - | 200 |
| 03/01/2024 | SO003 | Khách hàng C | Thuế GTGT | 133 | 111 | 50 | - |

Phép tính kiểm tra:
100 + 0 = 100
0 + 200 = 200
50 + 0 = 50

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| [?] Chưa tìm thấy menu mở báo cáo | - |

## 12. Hỏi đáp
#### Cột PS Nợ lấy từ đâu?
Lấy từ số tiền nợ (debit). Nguồn: Số tiền nợ (debit). Xem mục 7.

#### Cột PS có lấy từ đâu?
Lấy từ số tiền có (credit). Nguồn: Số tiền có (credit). Xem mục 7.

#### Cột Ngày lấy từ đâu?
Lấy từ trường date của bút toán. Nguồn: Ngày của bút toán (date). Xem mục 7.

#### Cột Số lấy từ đâu?
Lấy từ trường name của bút toán. Nguồn: Số của bút toán (name). Xem mục 7.

#### Cột Tên khách hàng lấy từ đâu?
Lấy từ trường partner_name của bút toán. Nguồn: Tên khách hàng. Xem mục 7.

#### Vì sao dòng tổng của báo cáo không khớp với tổng số dư cuối kỳ?
Dòng tổng được tính dựa trên các bút toán phát sinh trong khoảng thời gian được chọn, không bao gồm số dư từ các kỳ trước.

#### Vì sao báo cáo thiếu dòng tổng cho số dư đầu kỳ?
Hệ thống không có dòng tổng riêng cho số dư đầu kỳ.

#### Vì sao báo cáo thiếu dòng tổng cho số dư cuối kỳ?
Hệ thống không có dòng tổng riêng cho số dư cuối kỳ.

#### Vì sao dòng tổng hiển thị giá trị khác với các bút toán đơn lẻ?
Dòng tổng được tính toán dựa trên các bút toán thỏa mãn điều kiện lọc về tài khoản, thời gian và giá trị khác 0.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
