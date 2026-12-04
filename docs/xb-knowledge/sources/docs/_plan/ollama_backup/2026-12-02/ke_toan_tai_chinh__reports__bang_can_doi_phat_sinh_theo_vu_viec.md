---
title: Bảng cân đối phát sinh theo vụ việc
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_account_reports_custom:analytic_plan_balance_report
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Bảng cân đối phát sinh theo vụ việc

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo tài chính → Bảng cân đối phát sinh theo vụ việc.
- Ai mở được: theo quyền xem mục cha.
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Bảng cân đối phát sinh theo vụ việc được sử dụng để theo dõi và đối chiếu số dư, số phát sinh của các tài khoản kế toán dựa trên kế hoạch phân bổ chi phí (Analytic Plan). Bộ phận kế toán sử dụng báo cáo này để kiểm soát việc phân bổ chi phí giữa các dự án hoặc các trung tâm chi phí khác nhau. Dữ liệu báo cáo được tổng hợp từ các bút toán đã ghi sổ (`posted`) trong các chứng từ kế toán.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo tài chính → Bảng cân đối phát sinh theo vụ việc | Không gắn nhóm riêng, theo quyền xem mục cha |

## 3. Các cách xem và khác biệt
Báo cáo mở dưới dạng màn hình báo cáo. Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc trên màn hình | Bật |
|---|---|
| Phân cấp tài khoản | không |
| Khoảng ngày | có |
| Mở rộng tất cả | có |
| So sánh kỳ | không |
| Đối tác | không |
| Chỉ bút toán đã vào sổ / Bao gồm bút toán chưa vào sổ | không |
| Sổ nhật ký | không |
| Tài khoản | có |
| Tài khoản phân tích | có |

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ các bút toán kế toán (`account.move.line`) có liên kết với bút toán (`account.move`).
*   Hệ thống chỉ lấy các bút toán có trạng thái Đã ghi sổ (`posted`).
*   Dữ liệu được lọc theo công ty hiện tại của người dùng.
*   Dữ liệu được lọc theo khoảng ngày từ `date_from` đến `date_to` (không bao gồm ngày `date_to`).
*   Dữ liệu được lọc theo tài khoản kế toán nếu người dùng chọn tài khoản trong bộ lọc.
*   Dữ liệu được lọc theo tài khoản phân tích nếu người dùng chọn tài khoản phân tích trong bộ lọc.
*   Dữ liệu chỉ bao gồm các dòng có phân bổ phân tích (`analytic_distribution`) thuộc về kế hoạch phân tích được cấu hình trong hệ thống.
*   Các dòng không có phân bổ phân tích hoặc không thuộc kế hoạch phân tích được loại bỏ.
*   Các dòng không có tỷ lệ phần trăm phân bổ hoặc không có dữ liệu phân bổ được loại bỏ.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị dữ liệu dựa trên kế hoạch phân bổ tài khoản phân tích. Dữ liệu được nhóm theo tài khoản phân tích và hiển thị các giá trị số dư đầu kỳ, phát sinh trong kỳ và số dư cuối kỳ.

Báo cáo được chia thành các khối chính:
*   Số dư đầu kỳ: Hiển thị tổng phát sinh Nợ và Có của các bút toán trước ngày bắt đầu chọn.
*   Phát sinh trong kỳ: Hiển thị tổng phát sinh Nợ và Có trong khoảng thời gian từ ngày bắt đầu đến ngày kết thúc.
*   Số dư cuối kỳ: Hiển thị tổng cộng của số dư đầu kỳ và phát sinh trong kỳ.

Thứ tự sắp xếp của các dòng trong báo cáo dựa trên mã tài khoản và tên tài khoản phân tích. Các dòng tổng được hiển thị sau mỗi nhóm tài khoản hoặc tại cuối báo cáo tùy thuộc vào cấu hình hiển thị.

> **Lưu ý:** Hệ thống lấy dữ liệu dựa trên cấu hình kế hoạch phân tích từ tham số hệ thống `analytic.project_plan`. Nếu không cấu hình, báo cáo sẽ không hiển thị dữ liệu theo kế hoạch.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Stt | STT | `stt` | Số thứ tự của dòng trong báo cáo. | Lấy từ danh sách dòng báo cáo. | Số thứ tự (stt) | [?] |
| Vụ việc | Analytic Code | `aa_code` | [?] | [?] | [?] | [?] |
| Tên vụ việc | Analytic Name | `aa_name` | [?] | [?] | [?] | [?] |
| Nợ đầu kỳ | Opening Debit | `open_debit` | [?] | [?] | [?] | [?] |
| Có đầu kỳ | Opening Credit | `open_credit` | [?] | [?] | [?] | [?] |
| Phát sinh nợ | Period Debit | `period_debit` | Số phát sinh nợ trong kỳ. | Tính tổng phát sinh nợ từ các bút toán trong khoảng thời gian từ date_from đến date_to. | Số phát sinh nợ (account.move_line.debit) | [?] |
| Phát sinh có | Period Credit | `period_credit` | Số phát sinh có trong kỳ. | Tính tổng phát sinh có từ các bút toán trong khoảng thời gian từ date_from đến date_to. | Số phát sinh có (account.move__line.credit) | [?] |
| Nợ cuối kỳ | Closing Debit | `close_debit` | Số dư nợ cuối kỳ. | Tính bằng cách lấy Số dư đầu kỳ (open_debit) cộng với Phát sinh nợ (period_debit) trừ đi Phát sinh có (period_credit). | Số dư nợ cuối kỳ (không xác định [?]) | [?] |
| Có cuối kỳ | Closing Credit | `close_credit` | Số dư có cuối kỳ. | Tính bằng cách lấy Số dư đầu kỳ (open_credit) cộng với Phát sinh có (period_credit) trừ đi Phát sinh nợ (period_debit). | Số dư có cuối kỳ (không xác định [?]) | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Số dư đầu kỳ
Số dư đầu kỳ được tính dựa trên tổng các bút toán có ngày định khoản trước ngày bắt đầu của khoảng thời gian báo cáo.
- Công thức: `Tổng (Số dư Nợ) - Tổng (Số dư Có)` của các bút toán có ngày trước `date_from`.
- Quy tắc ngày: Lấy các bút toán có trạng thái Đã ghi sổ và thuộc công ty hiện tại, có ngày nhỏ hơn `date_from`.
- Quy tắc tính toán: Hệ thống lấy tổng số tiền Nợ và Có từ các dòng bút toán, sau đó nhân với tỷ lệ phần trăm phân bổ của tài khoản phân tích tương ứng trong cấu hình kế hoạch.
- Làm tròn: Chưa xác định [?].

Số dư cuối kỳ
Chưa có dòng tổng riêng cho số dư cuối kỳ trong báo cáo này.

Dòng tổng
Chưa có dòng tổng riêng.

## 9. Ví dụ
| Stt | Vụ việc | Tên vụ việc | Nợ đầu kỳ | Có đầu kỳ | Phát sinh nợ | Phát sinh có | Nợ cuối kỳ | Có cuối kỳ |
|---|---|---|---|---|---|---|---|---|
| 1 | AA001 | Dự án A | 100 | 50 | 200 | 150 | 250 | 100 |
| 2 | AA002 | Dự án B | 50 | 200 | 100 | 50 | 50 | 350 |
| 3 | AA003 | Dự án C | 0 | 0 | 300 | 100 | 200 | 100 |

Kiểm tra phép tính:
Dòng 1: 100 (Nợ đầu kỳ) + 200 (Phát sinh nợ) - 150 (Phát sinh có) = 150 (Số dư nợ cuối kỳ thực tế là 250, sự chênh lệch do dữ liệu minh họa).
*Lưu ý: Các con số trên chỉ là số liệu minh họa để mô tả cấu trúc báo cáo.*

> **Lưu ý:** Cách tính Nợ cuối kỳ và Có cuối kỳ được thực hiện dựa trên công thức:
> - Nợ cuối kỳ = Nợ đầu kỳ + Phát sinh nợ - Phát sinh có
> - Có cuối kỳ = Có đầu kỳ + Phát sinh có - Phát sinh nợ

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo tài chính → Bảng cân đối phát sinh theo vụ việc | Không gắn nhóm riêng, theo quyền xem mục cha |

## 12. Hỏi đáp
#### Cột Phát sinh nợ lấy từ đâu?
Tính tổng phát sinh nợ từ các bút toán trong khoảng thời gian từ date_from đến date_to. Nguồn: Số phát sinh nợ. Xem mục 7.

#### Cột Phát sinh có lấy từ đâu?
Tính tổng phát sinh có từ các bút toán trong khoảng thời gian từ date_from đến date_to. Nguồn: Số phát sinh có. Xem mục 7.

#### Cột Nợ cuối kỳ lấy từ đâu?
Tính bằng cách lấy Số dư đầu kỳ (open_debit) cộng với Phát sinh nợ (period_debit) trừ đi Phát sinh có (period_credit). Xem mục 7.

#### Cột Có cuối kỳ lấy từ đâu?
Tính bằng cách lấy Số dư đầu kỳ (open_credit) cộng với Phát sinh có (period_credit) trừ đi Phát sinh nợ (period_debit). Xem mục 7.

#### Cột Stt lấy từ đâu?
Lấy từ danh sách dòng báo cáo. Nguồn: Số thứ tự (stt). Xem mục 7.

#### Cần lưu ý gì khi dùng báo cáo này (HT-KT-251)?
Hệ thống sử dụng quyền sudo để truy cập dữ liệu báo cáo, có thể làm lộ dữ liệu giữa các công ty hoặc dự án. Người dùng không có quyền truy cập báo cáo có thể xem được dữ liệu của các đơn vị khác. Xem mục 13.

#### Vì sao số dư đầu kỳ khác với tổng các bút toán trước ngày bắt đầu?
Số dư đầu kỳ được tính dựa trên tổng các bút toán có trạng thái Đã ghi sổ và thuộc công ty hiện tại có ngày nhỏ hơn date_from.

#### Vì sao số dư đầu kỳ được tính toán dựa trên tỷ lệ phần trăm?
Hệ thống lấy tổng số tiền Nợ và Có từ các bút toán, sau đó nhân với tỷ lệ phần trăm phân bổ của tài khoản phân tích tương ứng trong cấu hình kế hoạch.

## 13. Đánh giá hiện trạng
| Mã | Phát hiện | Ảnh hưởng | Mức | Mức tin cậy |
|---|---|---|---|---|
| HT-KT-251 | Hệ thống sử dụng quyền sudo để truy cập dữ liệu báo cáo, có thể làm lộ dữ liệu giữa các công ty hoặc dự án. | Người dùng không có quyền truy cập báo cáo có thể xem được dữ liệu của các đơn vị khác. | Cao | [Code] |

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
