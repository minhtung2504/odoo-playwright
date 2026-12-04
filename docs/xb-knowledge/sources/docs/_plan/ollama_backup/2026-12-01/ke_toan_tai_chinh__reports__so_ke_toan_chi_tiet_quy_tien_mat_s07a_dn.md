---
title: Sổ kế toán chi tiết quỹ tiền mặt (S07a-DN)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: S07a-DN
report_id: l10n_vn_xb_account_reports_tt200:s07adn_report
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Sổ kế toán chi tiết quỹ tiền mặt (S07a-DN)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo ngân hàng & tiền mặt → Sổ kế toán chi tiết quỹ tiền mặt (S07a-DN).
- Ai mở được: Hiển thị đầy đủ tính năng kế toán.
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Sổ kế toán chi tiết quỹ tiền mặt (S07a-DN) dùng để theo dõi biến động và số dư của các tài khoản tiền mặt trong một khoảng thời gian cụ thể. Kế toán sử dụng báo cáo này để kiểm tra tính chính xác của việc ghi chép sổ sách và đối chiếu số dư thực tế. Dữ liệu báo cáo được trích xuất từ các bút toán của các tài khoản có mã bắt đầu bằng 111.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo ngân hàng & tiền mặt → Sổ kế toán chi tiết quỹ tiền mặt (S07a-DN) | Hiển thị đầy đủ tính năng kế toán |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng màn hình báo cáo. Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc trên màn hình | Bật |
|---|---|
| Khoảng ngày | có |
| Sổ nhật ký | có |
| Mở rộng tất cả | không |
| So sánh kỳ | không |

## 5. Dữ liệu nào được đưa vào
*   Lấy dữ liệu từ các bút toán kế toán (`account.move.line`) thuộc các tài khoản tiền (mã tài khoản bắt đầu bằng 111).
*   Dữ liệu được lọc theo công ty hiện tại của người dùng.
*   Dữ liệu được lọc theo khoảng ngày chọn từ bộ lọc báo cáo.
*   Dữ liệu chỉ bao gồm các bút toán có trạng thái đã ghi sổ (`posted`).
*   Nếu người dùng chọn tài khoản, hệ thống chỉ lấy các tài khoản có mã bắt đầu bằng 111.
*   Nếu người dùng chọn sổ nhật ký, hệ thống lấy các tài khoản mặc định của sổ nhật ký đó bao gồm: tài khoản mặc định, tài khoản nợ thanh toán và tài khoản có của thanh toán.
*   Dữ liệu được lọc theo sổ nhật ký nếu người dùng chọn sổ nhật ký trong bộ lọc.
*   Dòng dữ liệu không thuộc tài khoản tiền (không bắt đầu bằng 111) sẽ bị loại bỏ nếu người dùng chọn tài khoản cụ thể.
*   Các bút toán chưa ghi sổ bị loại bỏ.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu bằng phần thông tin chung và các tiêu đề cột. Nội dung báo cáo được chia thành các khối dữ liệu dựa trên tài khoản và nhật ký tiền mặt.

Thứ tự sắp xếp các dòng dữ liệu dựa trên ngày tháng và mã tài khoản. Các dòng phát sinh được nhóm theo tài khoản kế toán.

Dòng tổng được hiển thị ở cuối mỗi nhóm tài khoản hoặc cuối báo cáo tùy thuộc vào cấu hình lọc.

> **Lưu ý:** Hệ thống chỉ cho phép chọn các tài khoản thuộc nhóm tiền (mã bắt đầu bằng 111) khi thực hiện lọc theo tài khoản.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Ngày ghi sổ | Ngày ghi sổ | `posting_date` | Ngày ghi sổ của bút toán. | Lấy từ trường Ngày ghi sổ (posting_date) của bút toán. | Ngày ghi sổ của bút toán (posting_date) | [Code] |
| Ngày chứng từ | Ngày chứng từ | `voucher_date` | Ngày chứng từ của bút toán. | Lấy từ trường Ngày chứng từ (voucher_date) của bút toán. | Ngày chứng từ của bút toán (voucher_date) | [Code] |
| Số hiệu - Thu | Số hiệu - Thu | `receipt_voucher` | Số hiệu của chứng từ thu. | Lấy từ trường Số hiệu - Thu (receipt_voucher) của bút toán. | Số hiệu của chứng từ thu (receipt_voucher) | [Code] |
| Số hiệu - Chi | Số hiệu - Chi | `payment_voucher` | Số hiệu của chứng từ chi. | Lấy từ trường Số hiệu - Chi (payment_voucher) của bút toán. | Số hiệu của chứng từ chi (payment_voucher) | [Code] |
| Diễn giải | Diễn giải | `description` | Nội dung diễn giải của bút toán. | Lấy từ trường Diễn giải (description) của bút toán. | Nội dung diễn giải của bút toán (description) | [?] |
| Tài khoản | Tài khoản | `account` | [?] | [?] | [?] | [?] |
| TK đối ứng | TK đối ứng | `corresponding_account` | [?] | [?] | [?] | [?] |
| Nợ | Nợ | `debit` | [?] | [?] | [?] | [?] |
| Có | Có | `credit` | [?] | [?] | [?] | [?] |
| Số tồn | Số tồn | `balance` | [?] | [?] | [?] | [?] |
| Ghi chú | Ghi chú | `notes` | Cột cho biết nội dung ghi chú của bút toán. | Lấy từ trường Ghi chú (notes) trên bút toán. | Nội dung Ghi chú (notes) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Số dư đầu kỳ
Số dư đầu kỳ được tính bằng tổng số tiền Nợ trừ đi tổng số tiền Có của các bút toán thuộc tài khoản được chọn, có ngày hạch toán trước ngày bắt đầu của khoảng thời gian lọc và ở trạng thái đã ghi sổ.
Công thức: `Số dư đầu kỳ = Tổng Nợ (trước ngày bắt đầu) - Tổng Có (trước ngày bắt đầu)`.
Hệ thống lấy ngày bắt đầu từ bộ lọc, trừ đi 1 ngày để xác định mốc thời gian tính số dư đầu kỳ.

Số dư cuối kỳ
Số dư cuối kỳ được tính bằng cách cộng dồn số dư đầu kỳ với tổng số tiền Nợ phát sinh trong khoảng thời gian lọc và trừ đi tổng số tiền Có phát sinh trong khoảng thời gian lọc.
Công thức: `Số dư cuối kỳ = Số dư đầu kỳ + Tổng Nợ (trong khoảng thời gian) - Tổng Có (trong khoảng thời gian)`.

Dòng tổng
Không có dòng tổng riêng.

## 9. Ví dụ
| Ngày ghi sổ | Ngày chứng từ | Số hiệu - Thu | Số hiệu - Chi | Diễn giải | Tài khoản | TK đối ứng | Nợ | Có | Số tồn | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|
| 01/01/2024 | 01/01/2024 | 001 | - | Thu tiền mặt từ khách hàng | 111 | 131 | 1.000.000 | - | 1.000.000 | Đã thu |
| 02/01/2024 | 02/01/2024 | - | 002 | Chi tiền mặt trả nhà cung cấp | 111 | 331 | - | 500.000 | 500.000 | Đã chi |
| 03/01/2024 | 03/01/2024 | - | 003 | Chi tiền mặt mua văn phòng phẩm | 111 | 152 | - | 100.000 | 400.000 | Chi nội bộ |

Kiểm tra phép tính:
1.000.000 (Số tồn dòng 1) - 500.000 (Số phát sinh dòng 2) - 100.000 (Số phát sinh dòng 3) = 400.000 (Số tồn dòng 3)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo ngân hàng & tiền mặt → Sổ kế toán chi tiết quỹ tiền mặt (S07a-DN) | Hiển thị đầy đủ tính năng kế toán |

## 12. Hỏi đáp
#### Cột Ngày ghi sổ lấy từ đâu?
Lấy từ trường Ngày ghi sổ (posting_date) của bút toán. Nguồn: Ngày ghi sổ của bút toán. Xem mục 7.

#### Cột Ngày chứng từ lấy từ đâu?
Lấy từ trường Ngày chứng từ (voucher_date) của bút toán. Nguồn: Ngày chứng từ của bút toán. Xem mục 7.

#### Cột Số hiệu - Thu lấy từ đâu?
Lấy từ trường Số hiệu - Thu (receipt_voucher) của bút toán. Nguồn: Số hiệu của chứng từ thu. Xem mục 7.

#### Cột Số hiệu - Chi lấy từ đâu?
Lấy từ trường Số hiệu - Chi (payment_voucher) của bút toán. Nguồn: Số hiệu của chứng từ chi. Xem mục 7.

#### Cột Diễn giải lấy từ đâu?
Lấy từ trường Diễn giải (description) của bút toán. Nguồn: Nội dung diễn giải của bút toán (description). Xem mục 7.

#### Vì sao số dư đầu kỳ khác với số dư cuối kỳ?
Số dư đầu kỳ được tính từ các bút toán trước ngày bắt đầu của khoảng thời gian lọc. Số dư cuối kỳ là tổng cộng dồn từ số dư đầu kỳ cộng với các bút toán phát sinh trong khoảng thời gian lọc.

#### Vì sao báo cáo thiếu dòng tổng?
Hệ thống không có dòng tổng riêng cho báo cáo này.

#### Vì sao số dư đầu kỳ khác với số dư cuối kỳ khi chọn khoảng thời gian lọc?
Số dư đầu kỳ được tính dựa trên mốc thời gian trước ngày bắt đầu của khoảng thời gian lọc trừ đi 1 ngày. Số dư cuối kỳ được tính bằng cách cộng dồn số dư đầu kỳ với các bút toán phát sinh trong khoảng thời gian lọc.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
