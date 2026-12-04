---
title: Bảng tổng hợp công nợ nhiều tài khoản
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_account_reports_custom:partner_debt_balance_report
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Bảng tổng hợp công nợ nhiều tài khoản

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo tài chính → Bảng tổng hợp công nợ nhiều tài khoản.
- Ai mở được: theo quyền xem mục cha.
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Bảng tổng hợp công nợ nhiều tài khoản được sử dụng để theo dõi và đối soát số dư nợ phải thu và nợ phải trả của các đối tác trên nhiều tài khoản kế toán khác nhau. Nhân viên kế toán sử dụng báo cáo này để quản lý tình hình công nợ hiện tại và kiểm soát các khoản phải thu/phải trả chưa thanh toán. Số liệu trong báo cáo được lấy từ các bút toán có trạng thái Đã ghi sổ thuộc loại tài khoản Phải thu hoặc Phải trả.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo tài chính → Bảng tổng hợp công nợ nhiều tài khoản | Không gắn nhóm riêng, theo quyền xem mục cha |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng bảng phân tích. Người dùng có thể xuất báo cáo ra định dạng PDF và Excel.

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
*   Dữ liệu được lấy từ các bút toán (Account Move Lines) thuộc các chứng từ đã được xác nhận (Posted).
*   Hệ thống lọc các bút toán thuộc các loại tài khoản là Phải trả cho nhà cung cấp (Liability Payable) và Phải thu khách hàng (Asset Receivable).
*   Dữ liệu được lọc theo công ty hiện tại, đối tác (Partner) và tài khoản (Account) nếu người dùng chọn trong bộ lọc.
*   Hệ thống chỉ lấy các bút toán có ngày định khoản trước ngày bắt đầu của khoảng thời gian chọn (Date From).
*   Dữ liệu được nhóm theo đối tác, tài khoản, mã tham chiếu đối tác, tên đối tác và mã tài khoản.
*   Các bút toán thuộc các loại tài khoản khác không thuộc nhóm Phải trả hoặc Phải thu sẽ bị loại bỏ khỏi báo cáo.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị thông tin tổng hợp công nợ dựa trên cặp tổ hợp giữa Đối tác và Tài khoản.

Báo cáo được chia thành các khối dữ liệu sau:
*   Số dư đầu kỳ: Hiển thị số dư của các tài khoản loại Phải trả người bán và Phải thu khách hàng tính đến trước ngày bắt đầu của khoảng thời gian lọc.
*   Số phát sinh: Hiển thị các bút toán phát sinh trong khoảng thời gian lọc.
*   Số dư cuối kỳ: Hiển thị số dư sau khi cộng dồn số phát sinh vào số dư đầu kỳ.

Thứ tự sắp xếp mặc định của báo cáo là theo Đối tác và Tài khoản.

Dòng tổng nằm ở cuối mỗi nhóm dữ liệu của Đối tác và Tài khoản.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Stt | STT | `stt` | Số thứ tự của dòng trong báo cáo. | Lấy từ danh sách dòng báo cáo. | Số thứ tự (stt) | [?] |
| Mã khách | Partner Code | `partner_ref` | [?] | [?] | [?] | [?] |
| Tên khách hàng | Partner Name | `partner_name` | [?] | [?] | [?] | [?] |
| Tài khoản | Account Code | `account_code` | [?] | [?] | [?] | [?] |
| Nợ đầu kỳ | Opening Debit | `open_debit` | [?] | [?] | [?] | [?] |
| Có đầu kỳ | Opening Credit | `open_credit` | Số dư Có đầu kỳ của đối tác trên từng tài khoản. | Tính bằng tổng (Số phát sinh Nợ - Số phát sinh Có) của các bút toán có ngày trước ngày bắt đầu. | Số Có của bút toán (account_move_line.credit) | [Code] |
| Phát sinh nợ | Period Debit | `period_debit` | Số phát sinh Nợ trong kỳ. | Tính bằng tổng (Số phát sinh Nợ) của các bút toán trong khoảng thời gian từ ngày bắt đầu đến ngày kết thúc. | Số Nợ của bút toán (account_move_line.debit) | [Code] |
| Phát sinh có | Period Credit | `period_credit` | Số phát sinh Có trong kỳ. | Tính bằng tổng (Số phát sinh Có) của các bút toán trong khoảng thời gian từ ngày bắt đầu đến ngày kết thúc. | Số Có của bút toán (account_move_line.credit) | [Code] |
| Nợ cuối kỳ | Closing Debit | `close_debit` | Số dư Nợ cuối kỳ. | Tính bằng tổng (Số phát sinh Nợ - Số phát sinh Có) của các bút toán có ngày sau ngày kết thúc. | Số Nợ của bút toán (account_move_line.debit) | [Code] |
| Có cuối kỳ | Closing Credit | `close_credit` | Số dư Có cuối kỳ. | Tính bằng tổng (Số phát sinh Nợ - Số phát sinh Có) của các bút toán có ngày sau ngày kết thúc. | Số Có của bút toán (account_move_line.credit) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Số dư đầu kỳ được tính toán dựa trên tổng các bút toán phát sinh trước ngày bắt đầu của khoảng thời gian lọc.

Công thức tính:
Số dư đầu kỳ = Tổng (Số tiền Nợ) - Tổng (Số tiền Có)
Trong đó:
- Số tiền Nợ: Tổng các bút toán thuộc tài khoản có loại là Phải trả (liability_payable) hoặc Phải thu (asset_receivable) có ngày định khoản trước ngày bắt đầu (`date_from`).
- Số tiền Có: Tổng các bút toán thuộc tài khoản có loại là Phải trả (liability_payable) hoặc Phải thu (asset_receivable) có ngày định khoản trước ngày bắt đầu (`date_from`).

Quy tắc làm tròn:
Hệ thống sử dụng độ chính xác của loại tiền tệ (`currency_table.precision`) để làm tròn kết quả của từng bút toán trước khi cộng tổng.

Quy tắc ngày:
Dữ liệu được lọc theo điều kiện ngày định khoản của bút toán nhỏ hơn ngày bắt đầu (`aml.date < %(date_from)s`).

Không có dòng tổng riêng.

## 9. Ví dụ
| Stt | Mã khách | Tên khách hàng | Tài khoản | Nợ đầu kỳ | Có đầu kỳ | Phát sinh nợ | Phát sinh có | Nợ cuối kỳ | Có cuối kỳ |
|---|---|---|---|---|---|---|---|---|---|
| 1 | KH001 | Công ty A | 13101 | 0 | 0 | 100 | 20 | 80 | 0 |
| 2 | KH001 | Công ty A | 13102 | 0 | 0 | 50 | 10 | 40 | 0 |
| 3 | KH002 | Công ty B | 13101 | 0 | 0 | 200 | 100 | 100 | 0 |

Kiểm tra phép tính:
Nợ cuối kỳ (80) = Nợ đầu kỳ (0) + Phát sinh nợ (100) - Phát sinh có (20)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo tài chính → Bảng tổng hợp công nợ nhiều tài khoản | Không gắn nhóm riêng, theo quyền xem mục cha |

## 12. Hỏi đáp
#### Cột Có đầu kỳ lấy từ đâu?
Tính bằng tổng (Số phát sinh Nợ - Số phát sinh Có) của các bút toán có ngày trước ngày bắt đầu. Nguồn: Số Có của bút toán. Xem mục 7.

#### Cột Phát sinh nợ lấy từ đâu?
Tính bằng tổng (Số phát sinh Nợ) của các bút toán trong khoảng thời gian từ ngày bắt đầu đến ngày kết thúc. Nguồn: Số Nợ của bút toán. Xem mục 7.

#### Cột Phát sinh có lấy từ đâu?
Tính bằng tổng (Số phát sinh Có) của các bút toán trong khoảng thời gian từ ngày bắt đầu đến ngày kết thúc. Nguồn: Số Có của bút toán. Xem mục 7.

#### Cột Nợ cuối kỳ lấy từ đâu?
Tính bằng tổng (Số phát sinh Nợ - Số phát sinh Có) của các bút toán có ngày sau ngày kết thúc. Nguồn: Số Nợ của bút toán. Xem mục 7.

#### Cột Có cuối kỳ lấy từ đâu?
Tính bằng tổng (Số phát sinh Nợ - Số phát sinh Có) của các bút toán có ngày sau ngày kết thúc. Nguồn: Số Có của bút toán. Xem mục 7.

#### Vì sao số dư đầu kỳ của báo cáo khác với số dư trên sổ cái?
Số dư đầu kỳ được tính toán dựa trên tổng các bút toán thuộc tài khoản loại Phải thu hoặc Phải trả có ngày định khoản trước ngày bắt đầu của khoảng thời gian lọc.

#### Vì sao báo cáo thiếu dòng của các tài khoản có số dư?
Báo cáo lọc dữ liệu theo điều kiện ngày định khoản của bút toán nhỏ hơn ngày bắt đầu của khoảng thời gian lọc.

#### Vì sao số dư đầu kỳ của báo cáo không khớp với số dư hiện tại?
Báo cáo sử dụng độ chính xác của loại tiền tệ để làm tròn kết quả của từng bút toán trước các bước cộng tổng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
