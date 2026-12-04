---
title: Bảng cân đối phát sinh công nợ công trình
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_account_reports_custom:project_balance_report
do_tin_cay: Code
cap_nhat: 2026-12-02
nguon: ollama
---
# Bảng cân đối phát sinh công nợ công trình

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-02 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Bảng cân đối phát sinh công nợ công trình được sử dụng để theo dõi và đối chiếu số dư công nợ phát sinh của các công trình trong một khoảng thời gian nhất định. Báo cáo này phục vụ bộ phận Kế toán và Quản lý dự án để kiểm soát dòng tiền và nghĩa vụ tài chính của từng dự án. Dữ liệu báo cáo được tổng hợp từ các bút toán kế toán có gắn mã tài khoản, đối tác và tài khoản phân tích liên quan đến dự án.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| [?] Chưa tìm thấy menu mở báo cáo | - |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng bảng phân tích. Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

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
*   Dữ liệu được lấy từ các bút toán kế toán (`account.move`) và các dòng bút toán (`account.move.line`).
*   Hệ thống lọc các bút toán có trạng thái là Đã ghi sổ (`posted`). Nếu chọn lọc tất cả bút toán, hệ thống sẽ bao gồm cả trạng thái Dự thảo (`draft`).
*   Dữ liệu được lọc theo khoảng ngày từ ngày bắt đầu đến ngày kết thúc trong cấu hình báo cáo.
*   Hệ thống lọc theo danh sách tài khoản kế toán; nếu chọn một tài khoản, các tài khoản con có mã bắt đầu bằng mã của tài khoản đó cũng được bao gồm.
*   Dữ liệu được lọc theo đối tác nếu có lựa chọn trong bộ lọc đối tác.
*   Dữ liệu được lọc theo tài khoản phân tích thuộc kế hoạch phân tích dự án được cấu hình trong hệ thống.
*   Dữ liệu được lọc theo danh sách tài khoản phân tích cụ thể nếu có lựa chọn trong bộ lọc tài khoản phân tích.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Bảng cân đối phát sinh công nợ công trình hiển thị các dòng dữ liệu dựa trên các bộ lọc về tài khoản, đối tác và tài khoản phân tích.

Báo cáo được chia thành các khối dữ liệu dựa trên các điều kiện lọc sau:
*   Tài khoản: Hệ thống lấy các tài khoản được chọn và các tài khoản con của chúng (dựa trên mã tài khoản) để đưa vào báo cáo.
*   Đối tác: Lọc dữ liệu dựa trên đối tác liên quan đến bút toán hoặc đối tác trên chứng từ.
*   Tài khoản phân tích: Lọc dữ liệu theo kế hoạch tài khoản phân tích được cấu hình trong hệ thống.

Các dòng dữ liệu được sắp xếp và nhóm theo:
*   Thời gian: Dữ liệu được lọc trong khoảng từ ngày bắt đầu đến ngày kết thúc.
*   Trạng thái bút toán: Mặc định hiển thị các bút toán đã ghi sổ (Posted). Nếu chọn "Tất cả", hệ thống bao gồm cả các bút toán nháp (Draft).
*   Đơn vị: Dữ liệu được lọc theo các công ty hiện tại.

Dòng tổng được hiển thị tại các vị trí sau:
*   Tổng cộng cho mỗi tài khoản.
*   Tổng cộng cho mỗi đối tác.
*   Tổng cộng cho mỗi tài khoản phân tích.
*   Tổng cộng cuối cùng của báo cáo.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| STT | No. | `stt` | Số thứ tự của dòng dữ liệu. | Lấy từ số thứ tự của dòng trong báo cáo. | Số thứ tự (stt) | [?] |
| Mã | Partner Ref | `partner_ref` | [?] | [?] | [?] | [?] |
| Tên khách hàng | Partner Name | `partner_name` | [?] | [?] | [?] | [?] |
| Tài khoản | Account Code | `account_code` | [?] | [?] | [?] | [?] |
| Vụ việc | Analytic Code | `analytic_vv` | Mã định danh của vụ việc. | Lấy từ trường analytic_vv. | Mã vụ việc (analytic_vv) | [Code] |
| Tên vụ việc | Analytic Name | `analytic_name` | Tên của vụ việc. | Lấy từ trường analytic_name. | Tên vụ việc (analytic_name) | [Code] |
| Nợ đầu kỳ | Open Debit | `open_debit` | Số dư nợ đầu kỳ. | Lấy từ trường open_debit. | Số nợ đầu kỳ (open_debit) | [Code] |
| Có đầu kỳ | Open Credit | `open_credit` | Số dư có đầu kỳ. | Lấy từ trường open_credit. | Số có đầu kỳ (open_credit) | [Code] |
| Phát sinh nợ | Period Debit | `period_debit` | Số dư phát sinh nợ trong kỳ. | Tính tổng số tiền phát sinh nợ trong khoảng thời gian từ date_from đến date_to. | Số phát sinh nợ (period_debit) | [?] |
| Phát sinh có | Period Credit | `period_credit` | [?] | [?] | [?] | [?] |
| Nợ cuối kỳ | Close Debit | `close_debit` | [?] | [?] | [?] | [?] |
| Có cuối kỳ | Close Credit | `close_credit` | [?] | [?] | [?] | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| STT | Mã | Tên khách hàng | Tài khoản | Vụ việc | Tên vụ việc | Nợ đầu kỳ | Có đầu kỳ | Phát sinh nợ | Phát sinh có | Nợ cuối kỳ | Có cuối kỳ |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | REF01 | Khách hàng A | 131 | VV01 | Vụ việc 01 | 100 | 50 | 200 | 100 | 250 | 50 |
| 2 | REF02 | Khách hàng B | 131 | VV02 | Vụ việc 02 | 50 | 20 | 100 | 30 | 120 | 0 |
| 3 | REF03 | Khách hàng C | 131 | VV03 | Vụ việc 03 | 0 | 0 | 50 | 50 | 0 | 0 |

Kiểm tra phép tính:
100 (Nợ đầu kỳ) + 200 (Phát sinh nợ) - 50 (Có đầu kỳ) = 250 (Nợ cuối kỳ)
50 (Có đầu kỳ) + 100 (Phát sinh có) - 20 (Nợ đầu kỳ) = 130 (Có cuối kỳ) [?]

> **Lưu ý:** Các giá trị trong bảng trên là số liệu minh họa để mô tả cách hiển thị và tính toán của báo cáo. Các trường Mã, Tên khách hàng, Tài khoản, Phát sinh có, Nợ cuối kỳ và Có cuối kỳ chưa xác định [?].

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| [?] Chưa tìm thấy menu mở báo cáo | - |

## 12. Hỏi đáp
#### Cột Nợ đầu kỳ lấy từ đâu?
Lấy từ trường open_debit. Nguồn: Số nợ đầu kỳ. Xem mục 7.

#### Cột Có đầu kỳ lấy từ đâu?
Lấy từ trường open_credit. Nguồn: Số có đầu kỳ. Xem mục 7.

#### Cột Phát sinh nợ lấy từ đâu?
Tính tổng số tiền phát sinh nợ trong khoảng thời gian từ date_from đến date_to. Nguồn: Số phát sinh nợ. Xem mục 7.

#### Cột STT lấy từ đâu?
Lấy từ số thứ tự của dòng trong báo cáo. Nguồn: Số thứ tự (stt). Xem mục 7.

#### Cột Vụ việc lấy từ đâu?
Lấy từ trường analytic_vv. Nguồn: Mã vụ việc. Xem mục 7.

#### Cần lưu ý gì khi dùng báo cáo này (HT-KT-250)?
Lấy dữ liệu bỏ qua quyền (sudo). Người dùng có thể xem được dữ liệu của các công trình hoặc đơn vị khác không thuộc quyền quản lý của họ. Xem mục 13.

#### Vì sao báo cáo thiếu dòng?
Báo cáo không có dòng tổng riêng.

#### Vì sao báo cáo thiếu dòng?
Bập lọc Phân cấp tài khoản và So sánh kỳ không được bật.

#### Vì sao báo cáo lặp lại số liệu?
Bộ lọc Mở rộng tất cả được bật nên dữ liệu từ các tài khoản liên quan được bao gồm.

## 13. Đánh giá hiện trạng
| Mã | Phát hiện | Ảnh hưởng | Mức | Mức tin cậy |
|---|---|---|---|---|
| HT-KT-250 | Lấy dữ liệu bỏ qua quyền (sudo) | Người dùng có thể xem được dữ liệu của các công trình hoặc đơn vị khác không thuộc quyền quản lý của họ. | Cao | [Code] |

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
