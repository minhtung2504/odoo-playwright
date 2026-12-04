---
title: Bảng cân đối phát sinh công nợ 1 tài khoản
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: l10n_vn_cc1_account_reports:partner_ledger_by_account_report
do_tin_cay: Code
cap_nhat: 2026-11-28
nguon: ollama
---
# Bảng cân đối phát sinh công nợ 1 tài khoản

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-28 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Bảng cân đối phát sinh công nợ 1 tài khoản được sử dụng để theo dõi và đối chiếu số dư công nợ của từng đối tác trên một tài khoản kế toán cụ thể. Nhân viên kế toán sử dụng báo cáo này để kiểm tra biến động phát sinh trong kỳ và xác định số dư cuối kỳ của khách hàng hoặc nhà cung cấp. Số liệu trong báo cáo được tổng hợp từ các bút toán liên quan đến tài khoản được chọn và đối tác được lọc.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| [?] Chưa tìm thấy menu mở báo cáo | - |

## 3. Các cách xem và khác biệt
Báo cáo mở dưới dạng màn hình báo cáo. Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc trên màn hình | Bật |
|---|---|
| Mở rộng tất cả | có |
| So sánh kỳ | không |
| Đối tác | có |
| Tài khoản | có |
| Chỉ bút toán đã vào sổ / Bao gồm bút toán chưa vào sổ | có |
| Chỉ chưa đối soát | có |

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ các bút toán liên quan đến tài khoản được chọn trong báo cáo.
*   Hệ thống lọc các dòng dựa trên danh sách tài khoản (`account_ids`) và danh sách đối tác (`partner_ids`) được chọn trong bộ lọc.
*   Dữ liệu chỉ bao gồm các dòng có đối tác nếu cấu hình `cc1_layout` không được kích hoạt; nếu `cc1_layout` được kích hoạt, hệ thống sẽ bao gồm cả các dòng không có đối tác.
*   Báo cáo chỉ hiển thị các dòng có số dư hoặc phát sinh khác 0 tại thời điểm đầu kỳ, trong kỳ và cuối kỳ dựa trên loại tiền tệ của công ty.
*   Các dòng không có đối tác sẽ bị loại bỏ nếu không có cấu hình `cc1_layout` và không có dữ liệu phát sinh hoặc số dư.
*   Dữ liệu được nhóm và sắp xếp theo đối tác, ưu tiên hiển thị các đối tác có tên đầy đủ trước.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu bằng phần tiêu đề các cột. Các cột này được nhóm và hiển thị dựa trên cấu hình bố cục của hệ thống.

Báo cáo chia thành các dòng dữ liệu cho từng đối tác. Các dòng này bao gồm:
*   Số dư đầu kỳ: Hiển thị số dư nợ và số dư có của đối tác tại thời điểm bắt đầu.
*   Số phát sinh trong kỳ: Hiển thị số phát sinh nợ và số phát sinh có trong khoảng thời gian lọc.
*   Số dư cuối kỳ: Hiển thị số dư nợ và số dư có của đối tác tại thời điểm kết thúc.

Thứ tự sắp xếp của các dòng dữ liệu được thực hiện như sau:
1.  Nếu người dùng chọn lọc theo danh sách đối tác, hệ thống sắp xếp theo tên đầy đủ của đối tác.
2.  Nếu không chọn lọc đối tác cụ thể, hệ thống sắp xếp các đối tác có phát sinh hoặc có số dư, trong đó các đối tác không xác định được tên sẽ được ưu tiên hiển thị trước.

Dòng tổng nằm ở cuối báo cáo, tổng hợp dữ liệu từ các dòng đối tác.

> **Lưu ý:** Hệ thống chỉ hiển thị dữ liệu nếu người dùng chọn ít nhất một tài khoản trong bộ lọc. Nếu không chọn tài khoản nào, báo cáo sẽ không hiển thị dòng nào.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Tham chiếu đối tác | Partner ref | `partner_ref` | Hiển thị mã tham chiếu của đối tác. | Lấy từ trường tham chiếu của đối tác. | Mã tham chiếu của đối tác (res.partner.ref) | [Code] |
| Nợ đầu kỳ | Opening debit | `opening_debit` | Số dư nợ đầu kỳ của đối tác. | Lấy từ kết quả tính toán số dư đầu kỳ theo đối tác. | Số dư nợ đầu kỳ (opening_debit) | [Code] |
| Có đầu kỳ | Opening credit | `opening_credit` | Số dư có đầu kỳ của đối tác. | Lấy từ kết quả tính toán số dư có đầu kỳ theo đối tác. | Số dư có đầu kỳ (opening_credit) | [Code] |
| Nợ phát sinh | Period debit | `period_debit` | Số phát sinh nợ trong kỳ. | Lấy từ kết quả tính toán số phát sinh nợ trong kỳ. | Số phát sinh nợ trong kỳ (period_debit) | [Code] |
| Có phát sinh | Period credit | `period_credit` | Số phát sinh có trong kỳ. | Lấy từ kết quả tính toán số phát sinh có trong kỳ. | Số phát sinh có trong kỳ (period_credit) | [Code] |
| Nợ cuối kỳ | Closing debit | `closing_debit` | Số dư nợ cuối kỳ của đối tác. | Tính bằng cách lấy số dư thuần đầu kỳ cộng với số phát sinh nợ trong kỳ trừ đi số phát sinh Có trong kỳ. | Số dư nợ cuối kỳ (closing_debit) | [Code] |
| Có cuối kỳ | Closing credit | `closing_credit` | Số dư Có cuối kỳ của đối tác. | Tính bằng cách lấy số dư thuần đầu kỳ cộng với sử dụng số phát sinh Có trong kỳ trừ đi số phát sinh Nợ trong kỳ. | Số dư Có cuối kỳ (closing_credit) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Số dư đầu kỳ
Số dư đầu kỳ được tính bằng cách lấy Số dư Nợ đầu kỳ trừ đi Số dư Có đầu kỳ.
Công thức: `Số dư đầu kỳ = Số dư Nợ đầu kỳ - Số dư Có đầu kỳ`

Số dư cuối kỳ
Số dư cuối kỳ được tính bằng cách lấy Số dư đầu kỳ cộng với Số phát sinh Nợ trong kỳ trừ đi Số phát sinh Có trong kỳ.
Công thức: `Số dư cuối kỳ = Số dư đầu kỳ + Số phát sinh Nợ - Số phát sinh Có`

Quy tắc làm tròn
Hệ thống thực hiện làm tròn dựa trên cấu hình đơn vị tiền tệ của công ty.

Quy tắc ngày
Dữ liệu được lấy dựa trên ngày đến (`date_to`) trong bộ lọc báo cáo.

## 9. Ví dụ
| Tham chiếu đối tác | Nợ đầu kỳ | Có đầu kỳ | Nợ phát sinh | Có phát sinh | Nợ cuối kỳ | Có cuối kỳ |
|---|---|---|---|---|---|---|
| REF001 | 100.00 | 0.00 | 50.00 | 20.00 | 130.00 | -20.00 |
| REF002 | 0.00 | 200.00 | 10.00 | 50.00 | -140.00 | 160.00 |
| REF003 | 50.00 | 50.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Kiểm tra phép tính:
100.00 (Nợ đầu kỳ) + 50.00 (Nợ phát sinh) - 20.00 (Có phát sinh) = 130.00 (Nợ cuối kỳ)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| [?] Chưa tìm thấy menu mở báo cáo | - |

## 12. Hỏi đáp
#### Cột Nợ đầu kỳ lấy từ đâu?
Lấy từ kết quả tính toán số dư đầu kỳ theo đối tác. Nguồn: Số dư nợ đầu kỳ. Xem mục 7.

#### Cột Có đầu kỳ lấy từ đâu?
Lấy từ kết quả tính toán số dư có đầu kỳ theo đối tác. Nguồn: Số dư có đầu kỳ. Xem mục 7.

#### Cột Nợ phát sinh lấy từ đâu?
Lấy từ kết quả tính toán số phát sinh nợ trong kỳ. Nguồn: Số phát sinh nợ trong kỳ. Xem mục 7.

#### Cột Có phát sinh lấy từ đâu?
Lấy từ kết quả tính toán số phát sinh có trong kỳ. Nguồn: Số phát sinh có trong kỳ. Xem mục 7.

#### Cột Nợ cuối kỳ lấy từ đâu?
Tính bằng cách lấy số dư thuần đầu kỳ cộng với số phát sinh nợ trong kỳ trừ đi số phát sinh Có trong kỳ. Nguồn: Số dư nợ cuối kỳ. Xem mục 7.

#### Vì sao số dư cuối kỳ khác với số dư đầu kỳ?
Số dư cuối kỳ được tính bằng cách lấy Số dư đầu kỳ cộng với Số phát sinh Nợ trong kỳ trừ đi Số phát sinh Có trong kỳ.

#### Vì sao báo cáo thiếu dòng dữ liệu?
Người dùng cần kiểm tra bộ lọc Chỉ chưa đối soát hoặc bộ lọc Đối tác và Tài khoản.

#### Vì sao số dư đầu kỳ của báo cáo khác với số dư thực tế?
Số dư đầu kỳ được tính bằng cách lấy Số dư Nợ đầu kỳ trừ đi Số dư Có có cấu hình đơn vị tiền tệ của công ty.

#### Vì sao báo cáo thiếu dữ liệu của các bút toán chưa vào sổ?
Người dùng cần kiểm tra bộ lọc Bao gồm bút toán chưa vào sổ.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
