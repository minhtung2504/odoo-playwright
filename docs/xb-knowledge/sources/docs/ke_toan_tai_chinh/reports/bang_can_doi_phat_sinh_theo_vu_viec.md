---
title: Bảng cân đối phát sinh theo vụ việc
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_account_reports_custom:analytic_plan_balance_report
do_tin_cay: Code
cap_nhat: 2026-12-02
nguon: ollama
---
# Bảng cân đối phát sinh theo vụ việc

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-02 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo tài chính → Bảng cân đối phát sinh theo vụ việc.
- Ai mở được: theo quyền xem mục cha.
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Bảng cân đối phát sinh theo vụ việc được sử dụng để theo dõi và đối chiếu số dư, biến động phát sinh của các tài khoản kế toán dựa trên kế hoạch phân bổ chi phí (Analytic Plan). Báo cáo này phục vụ bộ phận Kế toán và Quản trị để kiểm soát việc phân bổ chi phí giữa các dự án hoặc các trung tâm chi phí khác nhau. Dữ liệu báo cáo được tổng hợp từ các bút toán đã ghi sổ trong hệ thống.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo tài chính → Bảng cân đối phát sinh theo vụ việc | Không gắn nhóm riêng, theo quyền xem mục cha |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng bảng phân tích. Người dùng có thể xuất báo cáo ra định dạng PDF và Excel.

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
*   Dữ liệu được lọc theo khoảng ngày từ `date_from` đến `date_to` (không bao gồm ngày kết thúc nếu là số dư đầu kỳ).
*   Dữ liệu được lọc theo tài khoản kế toán nếu người dùng chọn tài khoản trong bộ lọc.
*   Dữ liệu chỉ bao gồm các dòng có phân bổ cho tài khoản phân tích nằm trong kế hoạch dự án được cấu hình trong hệ thống.
*   Các dòng không có phân bổ hoặc phân bổ cho tài khoản phân tích không thuộc kế hoạch dự án sẽ bị loại bỏ.
*   Các dòng không có tỷ lệ phần trăm phân bổ hoặc tỷ lệ phần trăm bằng 0 sẽ bị loại bỏ.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Bảng cân đối phát sinh theo vụ việc hiển thị dữ liệu dựa trên kế hoạch phân bổ tài khoản phân tích.

#### Khối dữ liệu
Báo cáo được chia thành các khối dữ liệu sau:
*   Số dư đầu kỳ: Hiển thị tổng phát sinh từ các bút toán có ngày định khoản trước ngày bắt đầu của khoảng thời gian lọc.
*   Số phát sinh trong kỳ: Hiển thị các bút toán phát sinh trong khoảng thời gian từ ngày bắt đầu đến ngày kết thúc của khoảng thời gian lọc.
*   Số dư cuối kỳ: Hệ thống tự động tính toán bằng cách cộng dồn số dư đầu kỳ và số phát sinh trong kỳ.

#### Thứ tự sắp xếp
Dữ liệu trong báo cáo được sắp xếp theo thứ tự:
1.  Mã tài khoản phân tích
2.  Tên tài khoản phân tích

#### Dòng tổng
Dòng tổng nằm ở cuối mỗi nhóm dữ liệu của tài khoản phân tích.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Stt | STT | `stt` | Số thứ tự của dòng trong báo cáo. | Lấy từ danh sách dòng báo cáo. | Số thứ tự (stt) | [Code] |
| Vụ việc | Analytic Code | `aa_code` | Mã của vụ việc. | Lấy từ trường mã của tài khoản phân tích. | Mã vụ việc (aa_code) | [Code] |
| Tên vụ việc | Analytic Name | `aa_name` | Tên của vụ việc. | Lấy từ trường tên của tài khoản phân tích. | Tên vụ việc (aa_name) | [Code] |
| Nợ đầu kỳ | Opening Debit | `open_debit` | Số dư nợ đầu kỳ của vụ việc. | Tính bằng tổng các dòng bút toán có ngày trước ngày bắt đầu báo cáo, nhóm theo phân bổ phân tích. | Số nợ đầu kỳ (open_debit) | [Code] |
| Có đầu kỳ | Opening Credit | `open_credit` | Số dư Có của tài khoản phân tích trước ngày bắt đầu. | Tính tổng SUM(aml.credit) từ các bút toán đã ghi sổ và có ngày trước ngày bắt đầu. Kết quả nhân với tỷ lệ phân bổ của tài khoản phân tích mục tiêu. | Số dư Có của bút toán (open_credit) | [Code] |
| Phát sinh nợ | Period Debit | `period_debit` | Số phát sinh Nợ trong kỳ báo cáo. | Tính tổng SUM(aml.debit) trong khoảng thời gian từ ngày bắt đầu đến ngày kết thúc. | Số phát sinh Nợ của bút toán (period_debit) | [Code] |
| Phát sinh có | Period Credit | `period_credit` | Số phát sinh Có trong kỳ báo cáo. | Tính tổng SUM(aml.credit) trong khoảng thời gian từ ngày bắt đầu đến ngày kết thúc. | Số phát sinh Có của bút toán (period__credit) | [Code] |
| Nợ cuối kỳ | Closing Debit | `close_debit` | Số dư Nợ của tài khoản phân tích tại ngày kết thúc. | Tính tổng SUM(aml.debit) từ các bút toán có ngày trước ngày kết thúc. | Số dư Nợ của bút toán (close_debit) | [?] |
| Có cuối kỳ | Closing Credit | `close_credit` | Số dư cuối kỳ của tài khoản phân tích. | Tính bằng cách lấy tổng số dư Nợ và tổng số dư Có của các bút toán trong kỳ cộng với số dư đầu kỳ. | Số dư cuối kỳ (close_credit) | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Số dư đầu kỳ
Số dư đầu kỳ được tính dựa trên tổng các bút toán có ngày định khoản trước ngày bắt đầu của khoảng thời gian lọc.
Công thức tính:
- Số dư đầu kỳ (Nợ) = Tổng (Số tiền Nợ) của các bút toán có ngày < `date_from`
- Số dư đầu kỳ (Có) = Tổng (Số tiền Có) của các bút toán có ngày < `date_from`

Hệ thống lấy dữ liệu từ các bút toán đã được ghi nhận (`posted`) thuộc công ty hiện tại. Kết quả được nhóm theo phân bổ phân tích (`analytic_distribution`). Đối với mỗi phân bổ, hệ thống xác định tài khoản phân tích mục tiêu và tỷ lệ phần trăm tương ứng từ cấu hình. Số dư đầu kỳ của mỗi tài khoản phân tích được tính bằng cách nhân tổng số tiền của phân bổ đó với tỷ lệ phần trăm tương ứng.

Số dư cuối kỳ
Không có dòng tổng riêng.

Dòng tổng
Không có dòng tổng riêng.

Quy tắc làm tròn
Chưa xác định [?].

Quy tắc ngày
Hệ thống sử dụng ngày từ trường Ngày định khoản của bút toán. Khoảng thời gian lọc được xác định bởi ngày bắt đầu (`date_from`) và ngày kết thúc (`date_to`) từ cấu hình ngày của báo cáo.

## 9. Ví dụ
Báo cáo này hiển thị số dư và biến động của các tài khoản phân tích theo từng vụ việc trong một khoảng thời gian xác định.

Đường dẫn menu: Kế toán → Báo cáo → Báo cáo tài chính → Bảng cân đối phát sinh theo vụ việc

#### Bộ lọc báo cáo
Báo cáo hỗ trợ các bộ lọc sau:
*   Ngày bắt đầu: Xác định thời điểm bắt đầu của kỳ báo cáo.
*   Ngày kết thúc: Xác định thời điểm kết thúc của kỳ báo cáo.
*   Mã vụ việc: Lọc dữ liệu theo mã của tài khoản phân tích.
*   Tên vụ việc: Lọc dữ liệu theo tên của tài khoản phân tích.

Ảnh hưởng của bộ lọc:
*   Đầu kỳ: Dữ liệu được tính toán dựa trên các bút toán có ngày trước ngày bắt đầu.
*   Dòng phát sinh: Dữ liệu được lọc trong khoảng thời gian từ ngày bắt đầu đến ngày kết thúc.
*   Dòng tổng: Tổng hợp dữ liệu theo mã vụ việc và tên vụ việc.
*   Cuối kỳ: Dữ liệu được tính toán dựa trên các bút toán có ngày trước ngày kết thúc.
*   Cột hiển thị: Hiển thị đầy đủ các cột: Stt, Vụ việc, Tên vụ việc, Nợ đầu kỳ, Có đầu kỳ, Phát sinh nợ, Phát sinh có, Nợ cuối kỳ, Có cuối kỳ.

#### Bảng cột


#### So sánh các cách xuất báo cáo
*   Xem trực tiếp trên màn hình: Hiển thị đầy đủ các cột và dữ liệu theo cấu hình hiện tại.
*   In PDF: Hiển thị đầy đủ các cột và dữ liệu. Định dạng số âm và các ký hiệu tiền tệ tuân theo cấu hình hệ thống.
*   Xuất Excel: Hiển thị đầy đủ các cột và dữ liệu. Các phép tính và định dạng số được giữ nguyên như trên màn hình.

#### Ví dụ số liệu minh họa
Ví dụ số liệu minh họa cho báo cáo với các thông số giả định.

| Stt | Vụ việc | Tên vụ việc | Nợ đầu kỳ | Có đầu kỳ | Phát sinh nợ | Phát sinh có | Nợ cuối kỳ | Có cuối kỳ |
|---|---|---|---|---|---|---|---|---|
| 1 | AA001 | Dự án A | 100 | 50 | 20 | 10 | 110 | 40 |
| 2 | AA002 | Dự án B | 200 | 100 | 30 | 50 | 180 | 150 |

Kiểm tra phép tính:
100 (Nợ đầu kỳ) + 20 (Phát sinh nợ) - 10 (Phát sinh có) = 110 (Nợ cuối kỳ)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo tài chính → Bảng cân đối phát sinh theo vụ việc | Không gắn nhóm riêng, theo quyền xem mục cha |

## 12. Hỏi đáp
#### Cột Nợ đầu kỳ lấy từ đâu?
Tính bằng tổng các dòng bút toán có ngày trước ngày bắt đầu báo cáo, nhóm theo phân bổ phân tích. Nguồn: Số nợ đầu kỳ. Xem mục 7.

#### Cột Có đầu kỳ lấy từ đâu?
Tính tổng SUM(aml.credit) từ các bút toán đã ghi sổ và có ngày trước ngày bắt đầu. Kết quả nhân với tỷ lệ phân bổ của tài khoản phân tích mục tiêu. Nguồn: Số dư Có của bút toán. Xem mục 7.

#### Cột Phát sinh nợ lấy từ đâu?
Tính tổng SUM(aml.debit) trong khoảng thời gian từ ngày bắt đầu đến ngày kết thúc. Nguồn: Số phát sinh Nợ của bút toán. Xem mục 7.

#### Cột Phát sinh có lấy từ đâu?
Tính tổng SUM(aml.credit) trong khoảng thời gian từ ngày bắt đầu đến ngày kết thúc. Nguồn: Số phát sinh Có của bút toán. Xem mục 7.

#### Cột Nợ cuối kỳ lấy từ đâu?
Tính tổng SUM(aml.debit) từ các bút toán có ngày trước ngày kết thúc. Nguồn: Số dư Nợ của bút toán. Xem mục 7.

#### Cần lưu ý gì khi dùng báo cáo này (HT-KT-251)?
Hệ thống sử dụng quyền sudo để truy cập dữ liệu kế toán khi lập báo cáo, có thể làm lộ dữ liệu giữa các công ty hoặc các dự án. Người dùng không có quyền truy cập vào các tài khoản kế toán hoặc kế hoạch phân tích của công ty khác vẫn có thể xem được dữ liệu. Xem mục 13.

#### Vì sao số dư đầu kỳ của từng tài khoản phân tích khác nhau?
Hệ thống tính toán dựa trên tổng số tiền của phân bổ phân tích và nhân với tỷ lệ phần hết tương ứng từ cấu hình.

#### Vì sao báo cáo thiếu dòng tổng?
Báo cáo này không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
| Mã | Phát hiện | Ảnh hưởng | Mức | Mức tin cậy |
|---|---|---|---|---|
| HT-KT-251 | Hệ thống sử dụng quyền sudo để truy cập dữ liệu kế toán khi lập báo cáo, có thể làm lộ dữ liệu giữa các công ty hoặc các dự án. | Người dùng không có quyền truy cập vào các tài khoản kế toán hoặc kế hoạch phân tích của công ty khác vẫn có thể xem được dữ liệu. | Cao | [Code] |

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
