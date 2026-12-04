---
title: Sổ kế toán chi tiết quỹ tiền mặt (S07a-DN)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: S07a-DN
report_id: l10n_vn_xb_account_reports_tt200:s07adn_report
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Sổ kế toán chi tiết quỹ tiền mặt (S07a-DN)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo ngân hàng & tiền mặt → Sổ kế toán chi tiết quỹ tiền mặt (S07a-DN).
- Ai mở được: Hiển thị đầy đủ tính năng kế toán.
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Sổ kế toán chi tiết quỹ tiền mặt (S07a-DN) được sử dụng để theo dõi biến động và số dư của các tài khoản tiền mặt trong một khoảng thời gian cụ thể. Kế toán sử dụng báo cáo này để kiểm soát dòng tiền và đối chiếu số dư thực tế với sổ sách. Dữ liệu báo cáo được trích xuất từ các bút toán của tài khoản kế toán.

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
*   Dữ liệu được lấy từ các bút toán của tài khoản kế toán thuộc loại tiền mặt (mã tài khoản bắt đầu bằng 111).
*   Hệ thống lọc tài khoản dựa trên các lựa chọn từ người dùng:
    *   Nếu chọn tài khoản cụ thể, hệ thống chỉ lấy các tài khoản có mã bắt đầu bằng 111.
    *   Nếu chọn sổ nhật ký, hệ thống lấy các tài khoản mặc định của sổ nhật ký đó và các tài khoản thanh toán nợ/có của công ty liên quan đến sổ nhật ký.
    *   Nếu không chọn gì, hệ thống mặc định lấy tất cả tài khoản có mã bắt đầu bằng 111.
*   Các dòng dữ liệu được lọc theo công ty hiện tại và thuộc phạm vi ngày chọn trên báo cáo.
*   Dòng dữ liệu phải ở trạng thái đã ghi sổ (posted).
*   Số dư đầu kỳ được tính toán dựa trên các bút toán có ngày trước ngày bắt đầu của khoảng thời gian chọn.
*   Các dòng không thuộc công ty hiện tại hoặc không thuộc các tài khoản được chọn sẽ bị loại bỏ khỏi báo cáo.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Sổ kế toán chi tiết quỹ tiền mặt (S07a-DN) hiển thị các dòng dữ liệu dựa trên các tài khoản tiền mặt (mã tài khoản bắt đầu bằng 111).

Báo cáo được chia thành các khối dữ liệu sau:
*   Số dư đầu kỳ: Hiển thị số dư của các tài khoản được chọn tính đến ngày trước ngày bắt đầu chọn trong bộ lọc.
*   Dòng phát sinh: Hiển thị các bút toán phát sinh trong khoảng thời gian được chọn.
*   Số dư cuối kỳ: Hiển thị số dư sau khi cộng dồn các dòng phát sinh vào số dư đầu kỳ.

Thứ tự sắp xếp mặc định của báo cáo là theo ngày tháng của các bút toán phát sinh.

Dòng tổng được hiển thị ở cuối mỗi nhóm tài khoản hoặc cuối báo cáo tùy thuộc vào cấu hình hiển thị của hệ thống [?].

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Ngày ghi sổ | Ngày ghi sổ | `posting_date` | Ngày hệ thống ghi nhận bút toán. | Lấy từ trường ngày ghi sổ (posting_date). | Ngày ghi sổ (posting_date) | [Code] |
| Ngày chứng từ | Ngày chứng từ | `voucher_date` | Ngày trên chứng từ kế toán. | Lấy từ trường ngày chứng từ (voucher_date). | Ngày chứng từ (voucher_date) | [Code] |
| Số hiệu - Thu | Số hiệu - Thu | `receipt_voucher` | Số hiệu của chứng từ thu tiền. | Lấy từ trường số hiệu thu (receipt_voucher). | Số hiệu - Thu (receipt_voucher) | [Code] |
| Số hiệu - Chi | Số hiệu - Chi | `payment_voucher` | Số hiệu - Chi của chứng từ chi tiền. | Lấy từ trường số hiệu chi (payment_voucher). | Số hiệu - Chi (payment_voucher) | [Code] |
| Diễn giải | Diễn giải | `description` | Nội dung của bút toán. | Lấy từ trường Diễn giải (description). | Nội dung của bút toán (description) | [Code] |
| Tài khoản | Tài khoản | `account` | Số tài khoản kế toán sử dụng. | Lấy từ trường Tài khoản (account). | Số tài khoản kế toán (account) | [Code] |
| TK đối ứng | TK đối ứng | `corresponding_account` | Số tài khoản đối ứng của bút toán | Lấy từ trường Tài khoản đối ứng trên báo cáo | Tài khoản đối ứng (corresponding_account) | [Code] |
| Nợ | Nợ | `debit` | Số tiền ghi nợ. | Lấy từ trường Nợ (debit). | Số tiền ghi nợ (debit) | [Code] |
| Có | Có | `credit` | Số dư bên Có của bút toán. | Lấy từ trường credit của bút toán. | Số Có của bút toán (account.move.line.credit) | [Code] |
| Số tồn | Số tồn | `balance` | Số dư tồn tại của tài khoản. | Tính bằng cách lấy tổng nợ trừ tổng Có của các bút toán trước ngày báo cáo. | Số dư tính toán từ account.move.line.debit và account.move.line.credit | [Code] |
| Ghi chú | Ghi chú | `notes` | Nội dung ghi chú của bút toán. | Lấy từ trường notes của bút toán. | Ghi chú của bút toán (account.move.line.notes) | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Số dư đầu kỳ
Số dư đầu kỳ của mỗi tài khoản được tính bằng tổng số tiền Nợ trừ đi tổng số tiền Có của các bút toán có trạng thái Đã ghi sổ (`posted`) tính đến ngày trước ngày bắt đầu chọn trong bộ lọc.
*   Công thức: `Số dư đầu kỳ = Tổng Nợ (đến ngày trước ngày bắt đầu) - Tổng Có (đến ngày trước ngày bắt đầu)`
*   Quy tắc ngày: Hệ thống lấy ngày bắt đầu từ bộ lọc, trừ đi 1 ngày để xác định mốc thời gian tính số dư đầu kỳ.
*   Quy tắc làm tròn: Chưa xác định [?].

Số dư cuối kỳ
Số dư cuối kỳ được tính dựa trên số dư đầu kỳ cộng với các dòng phát sinh trong khoảng thời gian lọc.
*   Công thức: `Số dư cuối kỳ = Số dư đầu kỳ + Tổng Nợ (trong khoảng thời gian lọc) - Tổng Có (trong khoảng thời gian lọc)`
*   Quy tắc ngày: Tính dựa trên khoảng thời gian bắt đầu và kết thúc được chọn trong bộ lọc.
*   Quy tắc làm tròn: Chưa xác định [?].

Dòng tổng
Không có dòng tổng riêng.

## 9. Ví dụ
Truy cập báo cáo tại: Kế toán → Báo cáo → Báo cáo ngân hàng & tiền mặt → Sổ kế toán chi tiết quỹ tiền mặt (S07a-DN).

Báo cáo này hiển thị chi tiết các bút toán phát sinh và số dư của quỹ tiền mặt theo ngày ghi sổ.

#### Bảng cột



#### Ví dụ

Ví dụ số liệu minh họa cho báo cáo.

| Ngày ghi sổ | Ngày chứng từ | Số hiệu - Thu | Số hiệu - Chi | Diễn giải | Tài khoản | TK đối ứng | Nợ | Có | Số tồn | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|
| 01/01/2024 | 01/01/2024 | VT001 | - | Thu tiền mặt | 1111 | 1112 | - | 1000 | 1000 | - |
| 02/01/2024 | 02/01/2024 | - | VT002 | Chi tiền mặt | 1112 | 1111 | 500 | - | 500 | - |

Phép tính kiểm tra:
- 0 + 1000 = 1000
- 500 + 0 = 500

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo ngân hàng & tiền mặt → Sổ kế toán chi tiết quỹ tiền mặt (S07a-DN) | Hiển thị đầy đủ tính năng kế toán |

## 12. Hỏi đáp
#### Cột Nợ lấy từ đâu?
Lấy từ trường Nợ (debit). Nguồn: Số tiền ghi nợ (debit). Xem mục 7.

#### Cột Có lấy từ đâu?
Lấy từ trường credit của bút toán. Nguồn: Số Có của bút toán. Xem mục 7.

#### Cột Số tồn lấy từ đâu?
Tính bằng cách lấy tổng nợ trừ tổng Có của các bút toán trước ngày báo cáo. Nguồn: Số dư tính toán từ account.move.line.debit và account.move.line.credit. Xem mục 7.

#### Cột Ngày ghi sổ lấy từ đâu?
Lấy từ trường ngày ghi sổ (posting_date). Nguồn: Ngày ghi sổ. Xem mục 7.

#### Cột Ngày chứng từ lấy từ đâu?
Lấy từ trường ngày chứng từ (voucher_date). Nguồn: Ngày chứng từ. Xem mục 7.

#### Vì sao số dư đầu kỳ của mỗi tài khoản khác với tổng số tiền Nợ trừ đi tổng số tiền Có của các bút toán có trạng thái Đã ghi sổ?
Số dư đầu kỳ được tính bằng tổng số tiền Nợ trừ đi tổng số tiền Có của các bút toán có trạng thái Đã ghi sổ tính đến ngày trước ngày bắt đầu chọn trong bộ lọc.

#### Vì sao báo cáo thiếu dòng tổng?
Hệ thống không có dòng tổng riêng.

#### Vì sao số dư cuối kỳ khác với tổng số dư đầu kỳ cộng với các dòng phát sinh trong khoảng thời gian lọc?
Số dư cuối kỳ được tính dựa trên số dư đầu kỳ cộng với các dòng phát sinh trong khoảng thời gian lọc.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
