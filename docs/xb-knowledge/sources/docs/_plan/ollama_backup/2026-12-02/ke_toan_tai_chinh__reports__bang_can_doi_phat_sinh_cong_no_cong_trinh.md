---
title: Bảng cân đối phát sinh công nợ công trình
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_account_reports_custom:project_balance_report
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Bảng cân đối phát sinh công nợ công trình

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Bảng cân đối phát sinh công nợ công trình được sử dụng để theo dõi và đối chiếu số dư công nợ phát sinh của các công trình trong một khoảng thời gian nhất định. Bộ phận kế toán và quản lý dự án sử dụng báo cáo này để kiểm soát tình hình nợ phải thu và nợ phải trả. Dữ liệu báo cáo được tổng hợp từ các bút toán kế toán có liên quan đến các tài khoản và đối tác được chọn.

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
| Tài khoản phân tích | có |
| Tài khoản | có |

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ các bút toán kế toán (`account.move`) và các dòng nhật ký kế toán (`account.move.line`).
*   Hệ thống lọc các bút toán có trạng thái đã ghi sổ (`posted`) hoặc cả trạng thái nháp (`draft`) nếu chọn tùy chọn "Tất cả".
*   Dữ liệu được lọc theo khoảng ngày từ `date_from` đến `date_to`.
*   Hệ thống lọc theo tài khoản kế toán, bao gồm cả các tài khoản con có mã bắt đầu bằng mã của tài khoản được chọn.
*   Dữ liệu được lọc theo đối tác nếu có chọn đối tác cụ thể.
*   Dữ liệu được lọc theo các tài khoản phân tích thuộc kế hoạch phân tích dự án được cấu hình trong hệ thống.
*   Dòng dữ liệu thuộc về các công ty hiện tại của người dùng được loại bỏ nếu không thỏa mãn các điều kiện lọc về tài khoản, đối tác hoặc tài khoản phân tích.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Bảng cân đối phát sinh công nợ công trình hiển thị các dòng dữ liệu được phân loại theo tài khoản và đối tác. Hệ thống lấy dữ liệu từ các bút toán có trạng thái đã ghi sổ (hoặc nháp nếu chọn lọc tất cả), kết hợp với các phân bổ trên tài khoản phân tích.

Báo cáo được chia thành các nhóm dữ liệu dựa trên tài khoản và đối tác được chọn trong bộ lọc. Các dòng dữ liệu bao gồm:
*   Dòng phát sinh: Hiển thị chi tiết các bút toán phát sinh trong khoảng thời gian từ `Từ ngày` đến `Đến ngày`.
*   Dòng tổng: Hệ thống tự động tính toán và hiển thị tổng cộng cho từng nhóm đối tác hoặc tài khoản tùy theo cấu hình hiển thị.

Thứ tự sắp xếp của báo cáo được quy định như sau:
1.  Nhóm theo Tài khoản: Các dòng dữ liệu được nhóm theo mã tài khoản và tên tài khoản.
2.  Nhóm theo Đối tác: Trong mỗi tài khoản, các dòng dữ liệu được nhóm theo đối tác liên quan.
3.  Thứ tự thời gian: Các bút toán trong cùng một nhóm đối tác được sắp xếp theo ngày chứng từ.

Dòng tổng nằm ở cuối mỗi nhóm đối tác hoặc cuối mỗi tài khoản tùy thuộc vào cấu hình hiển thị của người dùng.

> **Lưu ý:** Hệ thống sử dụng kế hoạch tài khoản phân tích (Analytic Plan) để lọc và nhóm dữ liệu theo dự án. Nếu chọn tài khoản, hệ thống sẽ tự động bao gồm cả các tài khoản con của tài khoản đó.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| STT | No. | `stt` | Số thứ tự của dòng trong báo cáo. | Lấy số thứ tự tăng dần. | Số thứ tự (stt) | [?] |
| Mã | Partner Ref | `partner_ref` | [?] | [?] | [?] | [?] |
| Tên khách hàng | Partner Name | `partner_name` | [?] | [?] | [?] | [?] |
| Tài khoản | Account Code | `account_code` | [?] | [?] | [?] | [?] |
| Vụ việc | Analytic Code | `analytic_vv` | [?] | [?] | [?] | [?] |
| Tên vụ việc | Analytic Name | `analytic_name` | Tên vụ việc | Lấy từ trường analytic_name | Tên vụ việc (analytic_name) | [Code] |
| Nợ đầu kỳ | Open Debit | `open_debit` | Nợ đầu kỳ | Lấy từ trường open_debit | Nợ đầu kỳ (open_debit) | [Code] |
| Có đầu kỳ | Open Credit | `open_credit` | Có đầu kỳ | Lấy từ trường open_credit | Có đầu kỳ (open_credit) | [Code] |
| Phát sinh nợ | Period Debit | `period_debit` | Phát sinh nợ | Lấy từ trường period_debit | Phát sinh nợ (period_debit) | [Code] |
| Phát sinh có | Period Credit | `period_credit` | Phát sinh có | Lấy từ trường period_credit | Phát sinh có (period_credit) | [Code] |
| Nợ cuối kỳ | Close Debit | `close_debit` | Số dư nợ cuối kỳ của công trình. | Tính tổng số dư nợ từ các bút toán trong khoảng thời gian từ date_from đến date_to. | Số dư nợ từ các bút toán (aml.account_id) | [?] |
| Có cuối kỳ | Close Credit | `close_credit` | [?] | [?] | [?] | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| STT | Mã | Tên khách hàng | Tài khoản | Vụ việc | Tên vụ việc | Nợ đầu kỳ | Có đầu kỳ | Phát sinh nợ | Phát sinh có | Nợ cuối kỳ | Có cuối kỳ |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | REF001 | Khách hàng A | 131 | VV001 | Dự án X | 100.000 | 0 | 50.000 | 0 | 150.000 | 0 |
| 2 | REF002 | Khách hàng B | 131 | VV002 | Dự án Y | 0 | 0 | 0 | 20.000 | 0 | 20.000 |
| 3 | REF003 | Khách hàng C | 131 | VV003 | Dự án Z | 0 | 0 | 10.000 | 10.000 | 0 | 0 |

Kiểm tra phép tính:
100.000 (Nợ đầu kỳ) + 50.000 (Phát sinh nợ) = 150.000 (Nợ cuối kỳ)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| [?] Chưa tìm thấy menu mở báo cáo | - |

## 12. Hỏi đáp
#### Cột Nợ đầu kỳ lấy từ đâu?
Lấy từ trường open_debit. Nguồn: Nợ đầu kỳ. Xem mục 7.

#### Cột Có đầu kỳ lấy từ đâu?
Lấy từ trường open_credit. Nguồn: Có đầu kỳ. Xem mục 7.

#### Cột Phát sinh nợ lấy từ đâu?
Lấy từ trường period_debit. Nguồn: Phát sinh nợ. Xem mục 7.

#### Cột Phát sinh có lấy từ đâu?
Lấy từ trường period_credit. Nguồn: Phát sinh có. Xem mục 7.

#### Cột Nợ cuối kỳ lấy từ đâu?
Tính tổng số dư nợ từ các bút toán trong khoảng thời gian từ date_from đến date_to. Nguồn: Số dư nợ từ các bút toán. Xem mục 7.

#### Cần lưu ý gì khi dùng báo cáo này (HT-KT-250)?
Lấy dữ liệu bỏ qua quyền (sudo). Người dùng có thể xem được dữ liệu của các công trình hoặc khách hàng không thuộc quyền quản lý của họ. Xem mục 13.

#### Vì sao báo cáo thiếu dòng?
Do bộ lọc Chỉ bút toán đã vào sổ hoặc Bao gồm bút toán chưa vào sổ chưa được bật.

#### Vì sao báo cáo thiếu dòng?
Do bộ lọc So sánh kỳ chưa được bật.

#### vi sao báo cáo thiếu dòng?
Phần mềm mềm báo cáo thiếu dòng do bộ lọc Tài khoản phân tích chưa được bật.

#### Vì sao báo cáo thiếu lỏng?
Phần mềm mềm báo cáo thiếu dòng do bộ lọc Tài khoản chưa được bật.

## 13. Đánh giá hiện trạng
| Mã | Phát hiện | Ảnh hưởng | Mức | Mức tin cậy |
|---|---|---|---|---|
| HT-KT-250 | Lấy dữ liệu bỏ qua quyền (sudo) | Người dùng có thể xem được dữ liệu của các công trình hoặc khách hàng không thuộc quyền quản lý của họ. | Cao | [Code] |

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
