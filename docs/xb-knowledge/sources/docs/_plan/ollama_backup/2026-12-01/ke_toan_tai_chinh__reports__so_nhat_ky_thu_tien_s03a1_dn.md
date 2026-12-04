---
title: Sổ Nhật ký thu tiền (S03a1-DN)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: S03a1-DN
report_id: l10n_vn_xb_account_reports_tt200:s03a1dn_report
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Sổ Nhật ký thu tiền (S03a1-DN)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo ngân hàng & tiền mặt → Sổ Nhật ký thu tiền (S03a1-DN).
- Ai mở được: Hiển thị đầy đủ tính năng kế toán.
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Sổ Nhật ký thu tiền (S03a1-DN) dùng để theo dõi và tổng hợp các nghiệp vụ thu tiền mặt hoặc tiền gửi ngân hàng trong một khoảng thời gian nhất định. Kế toán sử dụng báo cáo này để kiểm tra tính chính xác của các dòng bút toán phát sinh từ các chứng từ thu tiền. Dữ liệu báo cáo được trích xuất từ các bút toán của tài khoản tiền mặt và tiền gửi ngân hàng.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo ngân hàng & tiền mặt → Sổ Nhật ký thu tiền (S03a1-DN) | Hiển thị đầy đủ tính năng kế toán |

## 3. Các cách xem và khác biệt
Báo cáo mở dưới dạng màn hình báo cáo. Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc trên màn hình | Bật |
|---|---|
| Khoảng ngày | có |
| Sổ nhật ký | có |
| Mở rộng tất cả | không |
| So sánh kỳ | không |

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ các dòng bút toán thuộc các chứng từ có tài khoản thuộc loại Tiền mặt (asset_cash).
*   Hệ thống lọc các dòng bút toán có số tiền bên Nợ lớn hơn 0.
*   Dữ liệu được lọc theo công ty hiện tại của người dùng.
*   Dữ liệu được lọc trong khoảng ngày từ ngày bắt đầu đến ngày kết thúc được chọn trong bộ lọc báo cáo.
*   Các dòng bút toán không thuộc loại Tiền mặt hoặc có số tiền bên Nợ bằng 0 sẽ bị loại bỏ khỏi báo cáo.
*   Dữ liệu hiển thị bao gồm thông tin về ngày định khoản, số tiền Nợ, số tiền Có, diễn giải, tài khoản kế toán, mã sổ nhật ký, tên tài khoản và tên đối tác.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu bằng các thông tin định danh và bộ lọc thời gian. Nội dung báo cáo được chia thành các dòng chi tiết cho từng bút toán phát sinh, trong đó mỗi chứng từ có thể chứa nhiều dòng nhưng hệ thống sẽ hiển thị đầy đủ các dòng có bên Có (Credit) thuộc loại tài khoản tiền mặt.

Thứ tự sắp xếp mặc định của báo cáo dựa trên Ngày chứng từ và ID của chứng từ. Các dòng tổng không được xác định [?].

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Ngày ghi số | Date Entry | `date` | Ngày ghi số | Lấy từ trường Ngày của bút toán (account.move.line.date). | Ngày của bút toán (account.move.line.date) | [Code] |
| Ngày lập | Date Created | `move_date` | Ngày lập | Lấy từ trường Ngày của chứng từ (account.move.date). | Ngày của chứng từ (account.move.date) | [Code] |
| Số chứng từ | Doc Number | `move_name` | Số chứng từ | Lấy từ trường Tên của chứng từ (account.move.name). | Tên của chứng từ (account.move.name) | [Code] |
| Diễn giải | Description | `description` | Diễn giải | Lấy từ trường Diễn giải của bút toán (account.move.line.name). | Diễn giải của bút toán (account.move.line.name) | [Code] |
| Tài khoản nợ | Debit Account | `debit_account` | Tài khoản nợ | Lấy từ trường Mã của tài khoản (account.account.code). | Mã của tài khoản (account.account.code) | [Code] |
| Ghi nợ 111, 112 | Debit 111,112 | `debit_111_112` | Số tiền ghi nợ cho tài khoản 111 và 112. | Lấy giá trị từ trường Debit của dòng bút toán. | Số dư nợ của dòng bút toán (account.move.line.debit) | [Code] |
| Doanh thu | Revenue | `revenue` | Số tiền doanh thu. | Lấy giá trị từ trường Credit của dòng bút toán. | Số dư tín của dòng bút ký toán (account.move.line.credit) | [Code] |
| Phải thu | Receivables | `receivable` | Số tiền phải thu. | Lấy giá trị từ trường Credit của dòng bút toán. | Số dư tín của dòng bút ký bút toán (account.move.line.credit) | [Code] |
| Thu nhập khác | Other Income | `other_income` | Số tiền thu nhập khác. | Lấy giá trị từ trường Credit của dòng bút toán. | Số dư tín của dòng bút ký bút toán (account.move.line.credit) | [Code] |
| Thuế | Tax | `tax` | Số tiền thuế. | Lấy giá trị từ trường Credit của dòng bút toán. | Số dư tín của dòng bút ký bút toán (account.move.line.credit) | [Code] |
| Ghi có khác | Other Credit | `other_credit` | [?] | [?] | [?] | [?] |
| TK có khác | Credit Account | `credit_account` | [?] | [?] | [?] | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Ngày ghi số | Ngày lập | Số chứng từ | Diễn giải | Tài khoản nợ | Ghi nợ 111, 112 | Doanh thu | Phải thu | Thu nhập khác | Thuế | Ghi có khác | TK có khác |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 01/01/2024 | 01/01/2024 | SO001 | Thu tiền bán hàng | 111 | - | 100.000 | - | - | - | 100.000 | 511 |
| 01/01/2024 | 01/01/2024 | SO001 | Thu tiền bán hàng | 111 | - | - | 50.000 | - | - | 50.000 | 131 |
| 02/01/2024 | 02/01/2024 | SO002 | Thu tiền dịch vụ | 112 | - | - | - | 20.000 | - | 20.000 | 711 |
| 02/01/2024 | 02/01/2024 | SO002 | Thu tiền dịch vụ | 112 | - | - | - | - | 5.000 | 5.000 | 3331 |
| 03/01/2024 | 03/01/2024 | SO003 | Thu tiền lãi | 111 | - | - | - | 10.000 | - | 10.000 | 711 |

Kiểm tra phép tính:
100.000 (Doanh thu) + 50.000 (Phải thu) = 150.000 (Tổng số tiền thu được cho SO001)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo ngân hàng & tiền mặt → Sổ Nhật ký thu tiền (S03a1-DN) | Hiển thị đầy đủ tính năng kế toán |

## 12. Hỏi đáp
#### Cột Ghi nợ 111, 112 lấy từ đâu?
Lấy giá trị từ trường Debit của dòng bút toán. Nguồn: Số dư nợ của dòng bút toán. Xem mục 7.

#### Cột Doanh thu lấy từ đâu?
Lấy giá trị từ trường Credit của dòng bút toán. Nguồn: Số dư tín của dòng bút ký toán. Xem mục 7.

#### Cột Phải thu lấy từ đâu?
Lấy giá trị từ trường Credit của dòng bút toán. Nguồn: Số dư tín của dòng bút ký bút toán. Xem mục 7.

#### Cột Thu nhập khác lấy từ đâu?
Lấy giá trị từ trường Credit của dòng bút toán. Nguồn: Số dư tín của dòng bút ký bút toán. Xem mục 7.

#### Cột Thuế lấy từ đâu?
Lấy giá trị từ trường Credit của dòng bút toán. Nguồn: Số dư tín của dòng bút ký bút toán. Xem mục 7.

#### Vì sao báo cáo thiếu dòng?
Do bộ lọc Mở rộng tất cả và So sánh kỳ đều đang tắt.

#### Vì sao số liệu báo cáo không đầy đủ?
Do bộ lọc Mở rộng tất cả chưa được bật.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
