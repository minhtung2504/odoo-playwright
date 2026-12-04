---
title: Sổ Nhật ký thu tiền (S03a1-DN)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: S03a1-DN
report_id: l10n_vn_xb_account_reports_tt200:s03a1dn_report
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Sổ Nhật ký thu tiền (S03a1-DN)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo ngân hàng & tiền mặt → Sổ Nhật ký thu tiền (S03a1-DN).
- Ai mở được: Hiển thị đầy đủ tính năng kế toán.
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Sổ Nhật ký thu tiền (S03a1-DN) được sử dụng để theo dõi và tổng hợp các nghiệp vụ thu tiền mặt hoặc tiền gửi ngân hàng phát sinh trong kỳ. Kế toán sử dụng báo cáo này để kiểm tra chi tiết các dòng bút toán phát sinh từ các chứng từ nghiệp vụ. Dữ liệu của báo cáo được lấy từ các bút toán thuộc tài khoản tiền mặt và tiền gửi ngân hàng.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo ngân hàng & tiền mặt → Sổ Nhật ký thu tiền (S03a1-DN) | Hiển thị đầy đủ tính năng kế toán |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng bảng phân tích. Người dùng có thể xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc trên màn hình | Bật |
|---|---|
| Khoảng ngày | có |
| Sổ nhật ký | có |
| Mở rộng tất cả | không |
| So sánh kỳ | không |

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ các dòng bút toán thuộc các chứng từ có chứa tài khoản thuộc loại Tiền mặt.
*   Hệ thống lọc các dòng bút toán có số tiền bên Nợ lớn hơn 0.
*   Dữ liệu được lọc theo Công ty hiện tại của người dùng.
*   Dữ liệu được lọc trong khoảng ngày từ ngày bắt đầu đến ngày kết thúc được chọn trong bộ lọc.
*   Dữ liệu được lọc theo loại tài khoản là Tiền mặt (asset_cash).
*   Dòng bút toán thuộc các chứng từ không có tài khoản thuộc loại Tiền mặt sẽ bị loại bỏ.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu bằng các thông tin về khoảng thời gian lọc và các tài khoản tiền mặt được chọn.

Báo cáo được chia thành các nhóm dòng dữ liệu dựa trên các bút toán phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc. Các dòng dữ liệu bao gồm:
*   Dòng phát sinh: Hiển thị chi tiết các bút toán có số dư bên Nợ lớn hơn 0 từ các tài khoản thuộc loại tiền mặt.
*   Dòng tổng: Chưa xác định [?].

Thứ tự sắp xếp của báo cáo được quy định theo Ngày hạch toán, sau đó là Số tham chiếu của chứng từ.

Dòng tổng nằm ở cuối báo cáo.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Ngày ghi số | Date Entry | `date` | Ngày ghi sổ cho dòng dữ liệu. | Lấy từ trường date của dòng bút toán. | Ngày ghi sổ của dòng bút toán (account.move.line.date) | [Code] |
| Ngày lập | Date Created | `move_date` | Ngày lập của chứng từ. | Lấy từ trường date của chứng từ (account.move.date). | Ngày lập của chứng từ (account.move.date) | [Code] |
| Số chứng từ | Doc Number | `move_name` | Số của chứng từ. | Lấy từ trường name của chứng từ (account.move.name). | Số của chứng từ (account.move.name) | [Code] |
| Diễn giải | Description | `description` | Nội dung diễn giải của dòng bút toán. | Lấy từ trường name của dòng bút toán (account.move.line.name). | Diễn giải của dòng bút toán (account.move.line.name) | [Code] |
| Tài khoản nợ | Debit Account | `debit_account` | Cho biết tài khoản nợ của bút toán. | Lấy từ trường tài khoản nợ (account_id) của dòng bút toán. | Mã tài khoản nợ (account_id) | [Code] |
| Ghi nợ 111, 112 | Debit 111,112 | `debit_111_112` | Cho biết số tiền ghi nợ vào tài khoản 111, 112. | Chưa xác định [?] | Chưa xác định [?] | [?] |
| Doanh thu | Revenue | `revenue` | Cho biết số tiền doanh thu. | Chưa xác định [?] | Chưa xác định [?] | [?] |
| Phải thu | Receivables | `receivable` | [?] | Chưa xác định [?] | Chưa xác định [?] | [?] |
| Thu nhập khác | Other Income | `other_income` | Số tiền thu nhập khác. | Lấy từ trường Thu nhập khác (other_income) trên bút toán. | Số tiền Thu nhập khác (other_income) | [Code] |
| Thuế | Tax | `tax` | Số tiền thuế. | Lấy từ trường Thuế (tax) trên bút toán. | Số tiền Thuế (tax) | [Code] |
| Ghi có khác | Other Credit | `other_credit` | Số tiền ghi có khác. | Lấy từ trường Ghi có khác (other_credit) trên trừ bút toán. | Số tiền Ghi có khác (other_credit) | [Code] |
| TK có khác | Credit Account | `credit_account` | Số tài khoản có khác. | Lấy từ trường TK có khác (credit_account) trên bút toán. | Số tài khoản TK có khác (credit_account) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo Sổ Nhật ký thu tiền (S03a1-DN) hiển thị danh sách các dòng bút toán phát sinh liên quan đến việc thu tiền. Người dùng có thể xem báo cáo này tại đường dẫn: Kế toán → Báo cáo → Báo cáo ngân hàng & tiền mặt → Sổ Nhật ký thu tiền (S03a1-DN).



#### Ví dụ số liệu minh họa

Ví dụ số liệu minh họa cho báo cáo với các giá trị giả định:

| Ngày ghi số | Ngày lập | Số chứng từ | Diễn giải | Tài khoản nợ | Ghi nợ 111, 112 | Doanh thu | Phải thu | Thu nhập khác | Thuế | Ghi có khác | TK có khác |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 01/01/2024 | 01/01/2024 | SO001 | Thu tiền khách hàng | 111 | 1000 | 0 | 0 | 0 | 0 | 1000 | 131 |
| 02/01/2024 | 02/01/2024 | SO002 | Thu tiền hàng | 112 | 2000 | 0 | 0 | 0 | 0 | 2000 | 131 |
| 03/01/2024 | 03/01/2024 | SO003 | Thu nhập khác | 111 | 0 | 0 | 0 | 500 | 0 | 500 | 338 |

Kiểm tra phép tính:
1000 + 0 = 1000
2000 + 0 = 2000
0 + 0 = 0

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo ngân hàng & tiền mặt → Sổ Nhật ký thu tiền (S03a1-DN) | Hiển thị đầy đủ tính năng kế toán |

## 12. Hỏi đáp
#### Cột Thu nhập khác lấy từ đâu?
Lấy từ trường Thu nhập khác (other_income) trên bút toán. Nguồn: Số tiền Thu nhập khác. Xem mục 7.

#### Cột Thuế lấy từ đâu?
Lấy từ trường Thuế (tax) trên bút toán. Nguồn: Số tiền Thuế (tax). Xem mục 7.

#### Cột Ghi có khác lấy từ đâu?
Lấy từ trường Ghi có khác (other_credit) trên trừ bút toán. Nguồn: Số tiền Ghi có khác. Xem mục 7.

#### Cột Ngày ghi số lấy từ đâu?
Lấy từ trường date của dòng bút toán. Nguồn: Ngày ghi sổ của dòng bút toán. Xem mục 7.

#### Cột Ngày lập lấy từ đâu?
Lấy từ trường date của chứng từ (account.move.date). Nguồn: Ngày lập của chứng từ. Xem mục 7.

#### Vì sao báo cáo không có dòng tổng riêng?
Báo cáo không có dòng tổng riêng. Dòng tổng và số dư được hiển thị trong cấu hình báo cáo.

#### Vì sao báo cáo thiếu dòng khi chọn bộ lọc Khoảng ngày?
Báo cáo hiển thị dữ liệu dựa trên Khoảng ngày và Sổ nhật ký. Bộ lọc Mở rộng tất cả và So sánh kỳ không được bật.

#### Vì sao báo cáo hiển thị dữ liệu khác nhau khi thay đổi Sổ nhật ký?
Báo cáo hiển xuất dữ liệu dựa trên Sổ nhật ký và Khoảng ngày. Dữ liệu hiển thị phụ thuộc vào loại sổ nhật ký được chọn.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
