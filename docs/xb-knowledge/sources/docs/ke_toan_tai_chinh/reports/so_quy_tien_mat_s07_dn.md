---
title: Sổ quỹ tiền mặt (S07-DN)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: S07-DN
report_id: l10n_vn_xb_account_reports:l10n_vn.s07dn
do_tin_cay: Code
cap_nhat: 2026-12-02
nguon: ollama
---
# Sổ quỹ tiền mặt (S07-DN)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-02 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.
> Phiên bản: hệ thống đang cài 17.0.0.1.32, source đọc được 17.0.0.1.31; số liệu và cảnh báo có thể khác, cần đối chiếu source mới.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo kế toán Việt Nam → Sổ quỹ tiền mặt (S07-DN).
- Ai mở được: Hiển thị đầy đủ tính năng kế toán.
- Loại: Wizard (PDF/Excel).

## 1. Báo cáo dùng để làm gì
Báo cáo Sổ quỹ tiền mặt (S07-DN) được sử dụng để theo dõi biến động dòng tiền và số dư quỹ tiền mặt tại các thời điểm trong kỳ. Kế toán sử dụng báo cáo này để kiểm soát việc thu, chi và đảm bảo số dư trên sổ sách khớp với thực tế tại quỹ. Dữ liệu báo cáo được tổng hợp từ các bút toán của các dòng bút toán (`account.move.line`) thuộc các tài khoản kế toán liên quan.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo kế toán Việt Nam → Sổ quỹ tiền mặt (S07-DN) | Hiển thị đầy đủ tính năng kế toán |

## 3. Các cách xem và khác biệt
Báo cáo Sổ quỹ tiền mặt (S07-DN) được sử dụng để theo dõi biến động dòng tiền mặt trong kỳ báo cáo. Người dùng có thể xem báo cáo dưới dạng file PDF hoặc xuất ra file Excel.

Đường dẫn menu: Kế toán → Báo cáo → Báo cáo kế toán Việt Nam → Sổ quỹ tiền mặt (S07-DN)

### Cách xem và khác biệt

| Cách xem | Nút | Kiểm tra trước khi chạy | Khác biệt |
| - | Print | Không kiểm tra | - |
| - | Print Excel | Kiểm tra ngày từ và đến | - |

> **Lưu ý:** Hệ thống kiểm tra ngày từ và đến khi người dùng nhấn nút Print Excel.

### Cấu trúc báo cáo

Báo cáo hiển thị các dòng biến động quỹ dựa trên các tiêu chí lọc được chọn.

#### Các bộ lọc

Báo cáo hỗ trợ các bộ lọc sau:
- Ngày từ và Ngày đến: Lọc dữ liệu phát sinh trong khoảng thời gian được chọn.
- Số dư đầu kỳ: Hiển thị số dư tại thời điểm bắt đầu kỳ báo cáo.
- Dòng phát sinh: Hiển thị các nghiệp vụ phát sinh trong kỳ.
- Dòng tổng: Hiển thị tổng cộng các nghiệp vụ.
- Số dư cuối kỳ: Hiển thị số dư tại thời điểm kết thúc kỳ báo cáo.

#### Bảng cột

| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
| - | - | - | - | - | - |
| Ngày (Date) | Date | `date` | Ngày phát sinh nghiệp vụ | Lấy từ ngày của bút toán | Ngày của bút toán (`date`) |
| Diễn giải (Description) | Description | `description` | Nội dung diễn giải nghiệp vụ | Lấy từ diễn giải của bút toán | Diễn giải của bút toán (`description`) |
| Số tiền (Amount) | Amount | `amount` | Số tiền của nghiệp vụ | Lấy từ số tiền của bút toán | Số tiền của bút toán (`amount`) |
| Số dư (Balance) | Balance | `balance` | Số dư sau mỗi nghiệp vụ | Tính toán dựa trên số dư trước đó cộng/trừ với số tiền phát sinh | Chưa xác định [?] |

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc | Mặc định | Hệ thống lọc thế nào | Ảnh hưởng |
|---|---|---|---|
| Công ty (khóa, không sửa được trên form; ẩn theo điều kiện) | Công ty đang chọn | Lọc theo công ty | Ảnh hưởng đến số dư đầu kỳ, dòng phát sinh và dòng tổng. |
| Sổ nhật ký (ẩn theo điều kiện) | Sổ nhật ký | Lọc theo sổ nhật ký | Ảnh hưởng đến số dư đầu kỳ, dòng phát sinh và dòng tổng. |
| Từ ngày | 01/01 của năm khi hệ thống khởi động lần cuối | Lọc theo ngày bắt đầu | Ảnh hưởng đến số dư đầu kỳ, dòng phát sinh và dòng tổng. |
| Đến ngày | Hôm nay | Lọc theo ngày kết thúc | Ảnh hưởng đến số dư đầu kỳ, dòng phát sinh và dòng tổng. |
| Lọc bút toán | posted | Lọc theo trạng thái bút toán | Ảnh hưởng đến số dư đầu kỳ, dòng phát sinh và dòng tổng. |
| Tài khoản (ẩn theo điều kiện) | - | Lọc theo tài khoản | Ảnh hưởng đến số dư đầu kỳ, dòng phát sinh và dòng tổng. |
| Báo cáo theo | account | Lọc theo loại báo cáo | Ảnh hưởng đến số dư đầu kỳ, dòng phát sinh và dòng tổng. |
| Bao gồm thông tin bổ sung | - | Không lọc thêm | Chỉ đổi cột hiển thị |

### 4.1 Tổ hợp bộ lọc dễ nhầm
*   Từ ngày và Đến ngày với Lọc bút toán: Hệ thống lọc dữ liệu dựa trên trạng thái bút toán đã ghi sổ trong khoảng thời gian chọn. Nếu chọn khoảng thời gian quá ngắn hoặc trạng thái bút toán không khớp, số dư đầu kỳ, dòng phát sinh và dòng tổng sẽ không hiển thị dữ liệu. Cách tránh: Luôn kiểm tra trạng thái bút toán và đảm bảo khoảng thời gian bao phủ đủ các nghiệp vụ cần xem.
*   Từ ngày và Đến ngày với Sổ nhật ký: Hệ thống lọc dữ liệu theo sổ nhật ký trong khoảng thời gian chọn. Nếu chọn sổ nhật ký không chứa dữ liệu trong khoảng thời gian đó, số dư đầu kỳ, dòng phát sinh và dòng tổng sẽ không có dữ liệu. Cách tránh: Xác nhận sổ nhật ký đang sử dụng có chứa các bút toán trong khoảng thời gian cần xem trước khi lọc.
*   Từ ngày và Đến ngày với Công ty: Hệ thống lọc dữ liệu theo công ty trong khoảng thời gian chọn. Nếu công ty được chọn không có hoạt động trong khoảng thời gian đó, số dư đầu kỳ, dòng phát sinh và dòng tổng sẽ không có dữ liệu. Cách tránh: Kiểm tra dữ liệu của công ty trong khoảng thời gian chọn trước khi thực hiện lọc.

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ các bút toán kế toán (`account.move.line`).
*   Hệ thống lọc các dòng dựa trên điều kiện loại tài khoản, công ty và khoảng ngày được chọn trên giao diện báo cáo.
*   Dữ liệu được nhóm theo mã tài khoản (`account_id`) để tính toán tổng phát sinh.
*   Các dòng có tổng số tiền chuyển đổi (`ctp_amount`) bằng 0 sẽ bị loại bỏ khỏi báo cáo.
*   Hệ thống lấy dữ liệu từ các bút toán thuộc công ty hiện tại của người dùng.
*   Dữ liệu được lấy từ các bút toán có ngày hạch toán nằm trong khoảng thời gian được chọn.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Sổ quỹ tiền mặt (S07-DN) hiển thị thông tin chi tiết về biến động dòng tiền của quỹ tiền mặt trong một khoảng thời gian xác định.

Báo cáo được chia thành các khối chính sau:
*   Thông tin chung: Hiển thị các thông tin định danh như Công ty, Loại tài khoản hoặc Nhật ký, và Khoảng thời gian báo cáo.
*   Số dư đầu kỳ: Hiển thị số dư của các tài khoản thuộc quỹ tiền mặt tại thời điểm bắt đầu của kỳ báo cáo.
*   Số phát sinh: Hiển thị chi tiết các dòng nghiệp vụ phát sinh trong kỳ, bao gồm các cột về số tiền, loại tiền và nội dung diễn giải.
*   Số dư cuối kỳ: Hiển thị tổng hợp số dư cuối cùng của các tài khoản.

Thứ tự sắp xếp của báo cáo được quy định như sau:
1.  Nhóm theo Tài khoản: Các dòng dữ liệu được nhóm theo mã tài khoản.
2.  Sắp xếp theo Ngày: Trong mỗi nhóm tài khoản, các dòng phát sinh được sắp xếp theo thứ tự thời gian tăng dần.

Dòng tổng được hiển thị ở cuối mỗi nhóm tài khoản để tổng hợp số dư và số phát sinh của tài khoản đó.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Posting Date | Posting Date | - | Ngày hạch toán của bút toán. | Lấy từ trường ngày của bút toán. | Ngày của bút toán (account.move.line.date) | [Code] |
| Voucher Date | Voucher Date | - | Ngày chứng từ. | Chưa xác định [?] | Chưa xác định [?] | [?] |
| Voucher No. | Voucher No. | - | Số chứng từ. | Lấy từ trường tên của bút toán. | Tên của bút toán (account.move.line.name) | [Code] |
| Description | Description | - | Diễn giải. | Lấy từ trường diễn giải của bút toán. | Diễn giải của bút toán (account.move.line.journal_entry_description) | [Code] |
| Counterpart Accounts | Counterpart Accounts | - | Cho biết tài khoản đối ứng. | Lấy từ trường ctp_countered_amt_currency của bút toán. | Tài khoản đối ứng (account.move.line.ctp_countered_amt_currency) | [?] |
| Amount | Amount | - | [?] | [?] | [?] | [?] |
| Extra Info | Extra Info | - | [?] | [?] | [?] | [?] |
| Note | Note | - | [?] | [?] | [?] | [?] |
| Receipt | Receipt | - | Số dư nợ của bút toán. | Tính bằng tổng (debit - credit) của các bút toán. | Số dư nợ của bút toán (account.move.line.debit) | [Code] |
| Payment | Payment | - | Số dư có của bút toán. | Tính bằng tổng (debit - credit) của các bút toán. | Số dư có của bút toán (account.move.line.credit) | [Code] |
| Balance | Balance | - | Số dư hiện tại của tài khoản. | Tính bằng tổng (debit - credit) của các bút toán. | Số dư hiện tại của tài khoản (account.move.line.debit - account.move.line.credit) | [Code] |
| Reference No. | Reference No. | - | Số tham chiếu của bút toán. | Lấy từ trường tên của bút toán. | Số tham chiếu của bút toán (account.move.line.name) | [Code] |
| Indirect Counterpart Accounts | Indirect Counterpart Accounts | - | Cho biết tài khoản đối ứng gián tiếp. | Lấy từ trường indirect_ctp_account_id. | Tài khoản đối ứng gián tiếp (indirect_ctp_account_id) | [?] |
| A | A | - | Cho biết giá trị A. | Chưa xác định [?]. | Chưa xác định [?] | [?] |
| B | B | - | Cho biết giá trị B. | Chưa xác định [?]. | Chưa xác định [?] | [?] |
| C | C | - | Số dư quỹ tiền mặt | Chưa xác định [?] | Số dư quỹ tiền mặt (C) | [?] |
| D | D | - | Số dư nợ | Tổng hợp từ trường debit của bút toán (account.move.line). | Số dư nợ (debit) | [Code] |
| E | E | - | Số dư có | Tổng hợp từ trường credit của bút toán (account.move.line). | Số dư có (credit) | [Code] |
| F | F | - | Số dư | Tính bằng cách lấy số dư nợ trừ đi số dư có. | Số dư (balance) | [?] |
| 1 | 1 | - | Số lượng | Chưa xác định [?] | Số lượng (nhan) | [?] |
| 2 | 2 | - | Số dư cuối kỳ của tài khoản. | Tính tổng (debit-credit) của các bút toán. | Số dư (account.move.line.debit - account.move.line.credit) | [Code] |
| 3 | 3 | - | Số dư cuối kỳ của tài khoản. | [?] | Số dư (account.move.line.debit - account.move.line.credit) | [Code] |
| G | G | - | Số dư đầu kỳ của tài khoản. | Tính tổng (debit-credit) của các bút toán. | Số dư (account.move.line.debit - account.move.line.credit) | [Code] |
| H | H | - | Số dư cuối kỳ của tài khoản. | Tính tổng (debit-credit) của các bút toán. | Số dư (account.move.line.debit - account.move.line.credit) | [Code] |
| I | I | - | Cột này cho biết thông tin định danh hoặc chỉ số của dòng dữ liệu. | Lấy từ trường ID của bút toán hoặc dòng bút toán. | Số của bút toán (account.move.line.id) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Số dư đầu kỳ
Số dư đầu kỳ được tính dựa trên dữ liệu của các bút toán phát sinh trong kỳ kế toán trước đó.
- Cách tính: Hệ thống lấy ngày bắt đầu của kỳ kế toán dựa trên ngày bắt đầu chọn trên báo cáo, sau đó xác định ngày kết thúc của kỳ trước đó (là ngày trước ngày bắt đầu kỳ kế toán). Hệ thống thực hiện truy vấn tổng hợp các bút toán thuộc các tài khoản trong báo cáo với điều kiện ngày nằm trong khoảng từ ngày bắt đầu kỳ trước đến ngày kết thúc kỳ trước.
- Quy tắc ngày: Ngày bắt đầu kỳ kế toán được xác định từ hàm tính toán ngày của công ty dựa trên ngày chọn trên báo cáo.
- Quy tắc làm tròn: Chưa xác định [?].

Số dư cuối kỳ
Số dư cuối kỳ là tổng hợp số dư từ đầu kỳ cộng với các phát sinh trong kỳ.
- Cách tính: Hệ thống tính toán bằng cách lấy tổng các bút toán phát sinh trong khoảng thời gian từ ngày bắt đầu kỳ kế toán đến ngày hiện tại. Cụ thể, hệ thống thực hiện truy vấn tổng hợp các bút toán thuộc các tài khoản trong báo cáo với điều kiện ngày nằm trong khoảng từ ngày bắt đầu kỳ kế toán đến ngày hiện tại.
- Quy tắc ngày: Ngày kết thúc là ngày hiện tại.
- Quy tắc làm tròn: Chưa xác định [?].

Dòng tổng
Không có dòng tổng riêng.

## 9. Ví dụ
Số liệu minh họa. Điều kiện: Từ ngày 01/01/2023 đến ngày 31/12/2023. Tài khoản 111.

| Ngày | Số hiệu | Diễn giải | TK đối ứng | PS Nợ | PS Có | Số dư Nợ | Số dư Có |
|---|---|---|---|---|---|---|---|
| - | - | Số dư đầu kỳ | - | - | - | - | - |
| 01/01/2023 | PC001 | Thu tiền mặt từ khách hàng | 131 | 50.000.000 | - | 50.000.000 | - |
| 15/01/2023 | PC003 | Chi tiền mặt cho nhà cung cấp | 152 | - | 10.000.000 | 40.000.000 | - |
| 15/01/2023 | PC003 | - | - | - | 10.000.000 | 30.000.000 | - |
| - | - | Cộng số phát sinh | - | 50.000.000 | 20.000.000 | - | - |
| - | - | Số dư cuối kỳ | - | - | - | 30.000.000 | - |

Kiểm tra: - + 50.000.000 - 20.000.000 = 30.000.000.

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo kế toán Việt Nam → Sổ quỹ tiền mặt (S07-DN) | Hiển thị đầy đủ tính năng kế toán |

## 12. Hỏi đáp
#### Cột Posting Date lấy từ đâu?
Lấy từ trường ngày của bút toán. Nguồn: Ngày của bút toán. Xem mục 7.

#### Cột Voucher No. lấy từ đâu?
Lấy từ trường tên của bút toán. Nguồn: Tên của bút toán. Xem mục 7.

#### Cột Description lấy từ đâu?
Lấy từ trường diễn giải của bút toán. Nguồn: Diễn giải của bút toán. Xem mục 7.

#### Cột Counterpart Accounts lấy từ đâu?
Lấy từ trường ctp_countered_amt_currency của bút toán. Nguồn: Tài khoản đối ứng. Xem mục 7.

#### Cột Receipt lấy từ đâu?
Tính bằng tổng (debit - credit) của các bút toán. Nguồn: Số dư nợ của bút toán. Xem mục 7.

#### Bộ lọc Sổ nhật ký ảnh hưởng gì đến số liệu?
Ảnh hưởng đến số dư đầu kỳ, dòng phát sinh và dòng tổng. Mặc định: Sổ nhật ký. Xem mục 4.

#### Bộ lọc Từ ngày ảnh hưởng gì đến số liệu?
Ảnh hưởng đến số dư đầu kỳ, dòng phát sinh và dòng tổng. Mặc định: 01/01 của năm khi hệ thống khởi động lần cuối. Xem mục 4.

#### Bộ lọc Đến ngày ảnh hưởng gì đến số liệu?
Ảnh hưởng đến số dư đầu kỳ, dòng phát sinh và dòng tổng. Mặc định: Hôm nay. Xem mục 4.

#### Cần lưu ý gì khi dùng báo cáo này (HT-KT-256)?
Giá trị mặc định của ngày được tính một lần khi hệ thống khởi động lại, không phải khi mở màn hình. Đầu năm hoặc đầu tháng dễ chạy báo cáo với ngày của kỳ trước. Xem mục 13.

#### Cần lưu ý gì khi dùng báo cáo này (HT-KT-257)?
Chế độ lấy tất cả bút toán bỏ hẳn điều kiện trạng thái, nên lấy cả bút toán đã hủy. Số phát sinh và số dư bị cộng thừa bút toán đã hủy. Xem mục 13.

#### Vì sao báo cáo thiếu dòng phát sinh trong khoảng thời gian chọn?
Hệ thống lọc dữ liệu dựa trên trạng thái bút toán đã ghi sổ trong khoảng thời gian chọn. Nếu trạng thái bút toán không khớp hoặc khoảng thời gian quá ngắn, dữ liệu sẽ không hiển thị.

#### Vì sao số dư đầu kỳ không hiển thị dữ liệu?
Hệ thống lọc dữ liệu theo công ty và sổ nhật ký. Nếu công ty hoặc sổ nhật ký được chọn không có hoạt động trong khoảng thời gian chọn, các dòng sẽ không có dữ liệu.

#### Vì sao báo cáo thiếu dòng phát sinh khi chọn sổ nhật ký?
Hệ thống lọc dữ liệu theo sổ nhật ký trong khoảng thời gian chọn. Nếu sổ nhật ký được chọn không chứa dữ liệu trong khoảng thời gian đó, báo cáo sẽ không có dữ liệu.

## 13. Đánh giá hiện trạng
| Mã | Phát hiện | Ảnh hưởng | Mức | Mức tin cậy |
|---|---|---|---|---|
| HT-KT-256 | Giá trị mặc định của ngày được tính một lần khi hệ thống khởi động lại, không phải khi mở màn hình | Đầu năm hoặc đầu tháng dễ chạy báo cáo với ngày của kỳ trước | Trung bình | [Code] |
| HT-KT-257 | Chế độ lấy tất cả bút toán bỏ hẳn điều kiện trạng thái, nên lấy cả bút toán đã hủy | Số phát sinh và số dư bị cộng thừa bút toán đã hủy | Cao | [Code] |

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
