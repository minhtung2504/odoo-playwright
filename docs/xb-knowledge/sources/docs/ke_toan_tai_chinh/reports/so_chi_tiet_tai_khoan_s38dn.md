---
title: Sổ chi tiết tài khoản (S38-DN)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: S38-DN
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Sổ chi tiết tài khoản (S38-DN)

> **Lưu ý:** Tài liệu mô tả sổ như đang chạy trên hệ thống: bản gốc cùng hai lớp mở rộng đang cài (bản mở rộng S38-DN và mẫu CC1). Bản pilot của bộ tài liệu báo cáo, cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo kế toán Việt Nam → Sổ chi tiết tài khoản (S38-DN).
- Ai mở được: người có quyền "Hiển thị đầy đủ tính năng kế toán".
- Lấy số từ: các dòng bút toán đã vào sổ của công ty đang chọn.
- Cách xem: In (PDF), Xuất Excel, Xem báo cáo trực tiếp.
- Điểm dễ nhầm:
  - "Ngày bắt đầu" mặc định có thể là năm cũ ([mục 4](#4-bộ-lọc-và-ảnh-hưởng)).
  - Lọc theo Sổ nhật ký làm số dư đầu kỳ chỉ còn phần qua sổ đó ([mục 4.1](#41-tổ-hợp-bộ-lọc-dễ-nhầm)).
  - Khi mở từ báo cáo tổng hợp đối ứng, cột số dư từng dòng bị để trống ([mục 10](#10-mở-từ-báo-cáo-khác-và-mở-chứng-từ-từ-sổ)).

## 1. Báo cáo dùng để làm gì
Sổ liệt kê từng dòng phát sinh của một hoặc nhiều tài khoản trong kỳ, theo mẫu S38-DN của Thông tư 200/2014/TT-BTC. Mỗi tài khoản là một khối riêng, gồm:
- số dư đầu kỳ;
- các dòng phát sinh, mỗi dòng kèm tài khoản đối ứng;
- cộng số phát sinh;
- số dư cuối kỳ.

Kế toán dùng sổ để đối chiếu công nợ, kiểm tra hạch toán và in sổ lưu trữ.

## 2. Mở báo cáo ở đâu, ai xem được
- Menu: Kế toán → Báo cáo → Báo cáo kế toán Việt Nam → Sổ chi tiết tài khoản (S38-DN). `[Code]`
- Thư mục "Báo cáo kế toán Việt Nam" hiện cho nhóm "Hiển thị tính năng kế toán - Chỉ đọc". Riêng mục S38-DN chỉ hiện cho nhóm "Hiển thị đầy đủ tính năng kế toán". Người chỉ có quyền đọc thấy thư mục nhưng không thấy sổ này. `[Code]`
- Còn một đường mở khác: bấm vào một dòng trên báo cáo "Tổng hợp số phát sinh theo tài khoản đối ứng" (xem mục 10).

## 3. Các cách xem và khác biệt
Màn hình chọn điều kiện (tiêu đề "Tùy chọn Báo cáo") có ba nút chạy sổ.

| Cách xem | Nút | Kiểm tra trước khi chạy | Khác biệt |
|---|---|---|---|
| PDF | In | Không kiểm tra ngày. Nếu Ngày bắt đầu lớn hơn Ngày kết thúc, sổ vẫn chạy và không ra dòng phát sinh nào | Khổ A4 ngang, có khối chữ ký |
| Excel | Xuất Excel | Báo lỗi "Ngày bắt đầu không thể lớn hơn ngày kết thúc" | Ô ngày là ngày thật, lọc và sắp xếp được trong Excel. Số âm hiện trong ngoặc. Cuối file có dòng "Ngày mở sổ" |
| Màn hình | Xem báo cáo trực tiếp | Báo lỗi "Ngày bắt đầu không được lớn hơn Ngày kết thúc." | Đổi ngày, sổ nhật ký, tài khoản, đối tác và chế độ bút toán ngay trên màn hình. Bấm số chứng từ để mở bút toán. Nút xuất PDF/Excel trên màn hình cho ra đúng file như hai nút trên form |

Cả ba cách dùng chung một cách tính dòng và một bộ cột, nên số liệu giống nhau khi cùng điều kiện. `[Code]`

## 4. Bộ lọc và ảnh hưởng
Các trường trên màn hình chọn điều kiện, theo thứ tự hiển thị:

| Bộ lọc | Mặc định | Hệ thống lọc thế nào | Ảnh hưởng |
|---|---|---|---|
| Lọc bút toán | Tất cả bút toán đã vào sổ | Chỉ lấy dòng thuộc bút toán đã vào sổ. Trên form ô này bị khóa, không đổi được | Áp cho cả đầu kỳ và phát sinh. Muốn xem cả bút toán chưa vào sổ thì dùng Xem báo cáo trực tiếp (xem 4.1) |
| Ngày bắt đầu | Ngày 01/01 của năm mà hệ thống khởi động lại lần gần nhất, không phải năm hiện tại | Dòng phát sinh: ngày ghi sổ từ Ngày bắt đầu | Quyết định ranh giới giữa đầu kỳ và phát sinh |
| Ngày kết thúc | Hôm nay | Dòng phát sinh: ngày ghi sổ đến Ngày kết thúc | Các bút toán sau ngày này không vào sổ |
| Báo cáo theo | Sổ nhật ký | Chọn một trong hai cách lọc: theo Sổ nhật ký hoặc theo Tài khoản. Hai cách không dùng cùng lúc | Xem hai dòng dưới |
| Sổ nhật ký (khi Báo cáo theo = Sổ nhật ký) | Tất cả sổ nhật ký của công ty | Chỉ lấy dòng thuộc các sổ nhật ký đã chọn | Sổ hiện mọi tài khoản có phát sinh trong các sổ đó. Số dư đầu kỳ cũng chỉ cộng các dòng thuộc các sổ đã chọn |
| Tài khoản (khi Báo cáo theo = Tài khoản, bắt buộc) | Trống | Lấy tài khoản đã chọn và mọi tài khoản có mã bắt đầu bằng mã đó (chọn 131 thì gồm cả 1311, 1312…). Không lọc sổ nhật ký | Mỗi tài khoản là một khối riêng, sắp theo mã |
| Đối tác | Trống | Chỉ lấy dòng có đối tác đúng bằng đối tác đã chọn | Áp cho cả đầu kỳ và phát sinh |
| Tách dòng đối ứng | Tắt | Không lọc thêm | Bật: một dòng có nhiều tài khoản đối ứng được tách thành nhiều dòng, mỗi dòng một tài khoản đối ứng với số tiền tương ứng. Tổng không đổi |
| Bao gồm thông tin bổ sung | Tắt | Không lọc thêm | Thêm hai cột: Số hiệu Tham chiếu và Tài khoản đối ứng gián tiếp |
| Xuất thông tin đối tác? | Tắt | Không lọc thêm | Thêm hai cột: Mã khách hàng và Tên khách hàng |
| Xuất thông tin phân bổ phân tích? | Tắt | Bật mới hiện Kế hoạch phân tích (bắt buộc) và Tài khoản phân tích | Thêm một cột cho mỗi kế hoạch phân tích đã chọn |
| Kế hoạch phân tích | Trống | Chỉ dùng để chọn cột và giới hạn danh sách Tài khoản phân tích | Đổi kế hoạch thì các tài khoản phân tích không thuộc kế hoạch mới tự bị bỏ |
| Tài khoản phân tích | Trống | Chỉ lấy dòng có phân bổ phân tích chứa một trong các tài khoản đã chọn. Chỉ có tác dụng khi đang bật "Xuất thông tin phân bổ phân tích?" | Lấy đủ 100% số tiền của dòng, kể cả khi dòng chỉ phân bổ một phần cho tài khoản đó |

Công ty luôn là công ty đang chọn và không đổi được trên form. `[Code+View]`

Số dư đầu kỳ được tính riêng như sau. `[Code]`
- Tài khoản thuộc bảng cân đối (tiền, công nợ, hàng tồn kho, tài sản, nguồn vốn): cộng mọi dòng trước Ngày bắt đầu, từ khi có dữ liệu.
- Tài khoản doanh thu, chi phí và tài khoản ngoài bảng: chỉ cộng từ ngày đầu năm tài chính chứa Ngày bắt đầu đến ngày trước Ngày bắt đầu. Chạy sổ từ ngày đầu năm tài chính thì đầu kỳ của các tài khoản này bằng 0.
- Các bộ lọc Sổ nhật ký, Tài khoản, Đối tác và Tài khoản phân tích áp cho cả phần đầu kỳ.

### 4.1 Tổ hợp bộ lọc dễ nhầm
- Báo cáo theo Sổ nhật ký, chỉ chọn một sổ. Đầu kỳ và phát sinh chỉ còn phần đi qua sổ đó. Số dư cuối kỳ khi ấy không phải số dư thật của tài khoản. Muốn số dư thật thì chọn Báo cáo theo = Tài khoản.
- Chọn một tài khoản cha có mã ngắn, ví dụ 11. Sổ sẽ kéo theo mọi tài khoản có mã bắt đầu bằng 11 (111, 112, 113…).
- Chọn đối tác là công ty. Các dòng ghi cho người liên hệ thuộc công ty đó (đối tác con) không được lấy. Trong khi đó, cột Tên khách hàng lại hiện tên công ty mẹ, nên dòng nhìn như đúng đối tác nhưng không lọc ra được.
- Ngày bắt đầu mặc định đầu năm. Đầu tháng 01, nếu hệ thống chưa khởi động lại từ năm trước, Ngày bắt đầu vẫn là 01/01 năm trước. Luôn kiểm tra ngày trước khi in.
- Xem báo cáo trực tiếp chọn "Bao gồm bút toán chưa vào sổ". Sổ lấy mọi bút toán không phân biệt trạng thái, gồm cả bút toán nháp và bút toán đã hủy. `[Code]`

## 5. Dữ liệu nào được đưa vào
- Nguồn là các dòng bút toán (dòng nhật ký) thuộc công ty đang chọn, ngày ghi sổ trong khoảng ngày, đúng các bộ lọc ở mục 4. `[Code]`
- Mỗi dòng phát sinh lấy tài khoản đối ứng từ bảng đối ứng của bút toán. Bảng này tự tính khi bút toán thay đổi (xem [Đối ứng công nợ trên hóa đơn, bút toán và thanh toán](../models/account_counterpart.md)).
- Một dòng chưa có đối ứng vẫn được đưa vào sổ. Ví dụ: bút toán ghi âm từ 3 dòng trở lên, hoặc bút toán đã bấm "Xóa đối ứng". Với dòng đó, tài khoản đối ứng lấy theo các dòng ở phía ngược lại của cùng bút toán, nghĩa là dòng Nợ lấy các dòng Có và ngược lại. `[Code]`
- Dòng có Nợ và Có cùng bằng 0 không được đưa vào.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Đầu trang gồm: tên công ty, địa chỉ, ký hiệu mẫu S38-DN, tiêu đề "SỔ CHI TIẾT TÀI KHOẢN", khoảng ngày, tài khoản hoặc sổ nhật ký đã chọn, và đơn vị tiền.

Mỗi tài khoản là một khối, các khối sắp theo mã tài khoản tăng dần. Trong một khối:
1. Dòng tiêu đề: mã và tên tài khoản.
2. Số dư đầu kỳ.
3. Các dòng phát sinh, sắp theo ngày ghi sổ tăng dần.
4. Cộng số phát sinh.
5. Số dư cuối kỳ.

Tài khoản chỉ có số dư đầu kỳ mà không có phát sinh trong kỳ thì không hiện trên sổ. Chỉ khi toàn bộ sổ không có dòng phát sinh nào, sổ mới liệt kê các tài khoản có số dư đầu kỳ, với đầu kỳ bằng cuối kỳ. Ví dụ: chọn 131 và 331, trong kỳ 131 có phát sinh còn 331 thì không. Khi đó sổ chỉ có khối 131, dù 331 vẫn còn số dư. `[Code]` (phát hiện HT-KT-236)

## 7. Các cột
Thứ tự cột giống nhau trên PDF, Excel và màn hình. Các cột tùy chọn chỉ hiện khi bật bộ lọc tương ứng.

Cách đọc các cột nhãn và tên kỹ thuật:
- Nhãn tiếng Việt là nhãn đang hiển thị. Bản CC1 dịch đè nhãn của bản mở rộng.
- Tên kỹ thuật ghi theo dạng `cột màn hình` / `khóa dòng PDF-Excel`.
- Nhãn nhóm của cột (Chứng từ, Số phát sinh, Số dư, Thông tin bổ sung) ghi trong ngoặc.

| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Ngày, tháng ghi sổ | Date | `date` / `date` | Ngày hạch toán của dòng | Lấy nguyên. Khi tách dòng đối ứng thì lấy ngày của dòng đối ứng | Ngày trên dòng bút toán (`account.move.line.date`) | [Code] |
| Số hiệu (Chứng từ) | Reference (Origin) | `ref_name` / `ref_name` | Số bút toán | Lấy nguyên. Khi tách dòng thì là số bút toán chứa dòng đối ứng | Số của bút toán (`account.move.name`) | [Code] |
| Ngày, tháng (Chứng từ) | Ref Date (Origin) | `ref_date` / `ref_date` | Ngày của bút toán | Lấy nguyên | Ngày kế toán của bút toán (`account.move.date`) | [Code] |
| Diễn giải | Description | `description` / `name` | Nội dung dòng | Nhãn của dòng bút toán. Trên dòng tổng thì là "Số dư đầu kỳ", "Cộng số phát sinh", "Số dư cuối kỳ" | Nhãn dòng bút toán (`account.move.line.name`) | [Code] |
| Mã khách hàng (tùy chọn) | Customer Code | `ref_partner` / `ref_partner` | Mã đối tác | Mã nội bộ của công ty mẹ, nếu trống thì lấy mã của chính đối tác trên dòng | Đối tác trên dòng (`partner_id.commercial_partner_id.ref`, rồi `partner_id.ref`) | [Code] |
| Tên khách hàng (tùy chọn) | Customer Name | `partner_name` / `partner_name` | Tên đối tác | Tên công ty mẹ của đối tác trên dòng | Đối tác trên dòng (`partner_id.commercial_partner_id.name`) | [Code] |
| Tài khoản đối ứng | Counterpart Accounts | `counterpart_account` / `account_id` | Tài khoản bên kia của dòng | Danh sách mã tài khoản đối ứng, cách nhau dấu phẩy. Khi tách dòng thì mỗi dòng một mã | Bảng đối ứng của bút toán (`ctp_aml_ids.account_id.code`). Dòng chưa có đối ứng thì lấy tài khoản các dòng phía ngược lại của cùng bút toán | [Code] |
| Nợ (Số phát sinh); màn hình: Số phát sinh Nợ | Debit (Incurred); màn hình: Incurred Debit | `debit` / `debit` | Số tiền ghi Nợ của dòng | Số Nợ của dòng. Khi tách dòng thì là phần số tiền đối ứng với tài khoản đó | Dòng bút toán (`debit`), hoặc `account.move.line.ctp.countered_amt` khi tách | [Code] |
| Có (Số phát sinh); màn hình: Số phát sinh Có | Credit (Incurred); màn hình: Incurred Credit | `credit` / `credit` | Số tiền ghi Có của dòng | Như cột Nợ, phía Có | Dòng bút toán (`credit`) | [Code] |
| Nợ (Số dư); màn hình: Số dư Nợ | Debit (Balance); màn hình: Balance Debit | `balance_debit` / `progress` | Số dư lũy kế bên Nợ đến dòng này | Gọi S = (Nợ đầu kỳ + tổng Nợ các dòng đến dòng này) − (Có đầu kỳ + tổng Có các dòng đến dòng này). Nếu S > 0 thì hiện S, ngược lại để trống | Tính trên sổ (`progress = progress_debit − progress_credit`) | [Code] |
| Có (Số dư); màn hình: Số dư Có | Credit (Balance); màn hình: Balance Credit | `balance_credit` / `progress` | Số dư lũy kế bên Có | Nếu S < 0 thì hiện −S, ngược lại để trống | Tính trên sổ | [Code] |
| Tên kế hoạch phân tích (tùy chọn, một cột mỗi kế hoạch) | Tên kế hoạch | `analytic_<id kế hoạch>` / `analytic_distribution[<id>]` | Tài khoản phân tích của dòng thuộc kế hoạch đó | Mã (hoặc tên) các tài khoản phân tích trong phân bổ của dòng thuộc kế hoạch, cách nhau dấu phẩy, không lặp | Phân bổ phân tích của dòng (`analytic_distribution`) | [Code] |
| Số hiệu Tham chiếu (Thông tin bổ sung, tùy chọn) | Reference No. (Extra Info) | `ref_indirect` / `ref_indirect_ctp_aml` | Bút toán liên quan gián tiếp | Số các bút toán được đối soát với dòng đối ứng, chỉ tính các lần đối soát có ngày không sau Ngày kết thúc | Đối soát công nợ (`matched_debit_ids` / `matched_credit_ids`) | [Code] |
| Tài khoản đối ứng gián tiếp (Thông tin bổ sung, tùy chọn) | Indirect Counterpart Accounts (Extra Info) | `indirect_counterpart` / `indirect_ctp_account_id` | Tài khoản đối ứng thật khi đi qua tài khoản trung gian | Tài khoản đối ứng của các bút toán ở cột Số hiệu Tham chiếu. Dòng chưa có đối ứng thì để trống | Đối ứng của bút toán đã đối soát (`ctp_account_ids`) | [Code] |
| Ký hiệu hóa đơn (không hiện) | Serial Number | `serial_no` / `serial_no` | Ký hiệu hóa đơn của dòng | Có khai báo ở bản mở rộng nhưng bản CC1 ẩn khỏi màn hình, PDF và Excel | `account.move.line.serial_no` | [Code] |
| Số hóa đơn (không hiện) | Invoice Number | `invoice_no` / `invoice_no` | Số tham chiếu của dòng | Như trên, đang ẩn | `account.move.line.ref` | [Code] |

Ví dụ về đối ứng gián tiếp. Sao kê ghi Nợ 1121 / Có 1131 (tiền đang chuyển). Phiếu thu ghi Nợ 1131 / Có 131, rồi đối soát 1131 giữa hai bút toán. Trên sổ của 1121, tài khoản đối ứng là 1131, còn tài khoản đối ứng gián tiếp là 131. `[Code]`

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
- Số dư đầu kỳ: Nợ đầu kỳ và Có đầu kỳ là tổng Nợ và tổng Có của các dòng trước Ngày bắt đầu (phạm vi theo mục 4). Sổ chỉ hiện phần chênh lệch ở cột Số dư Nợ hoặc Số dư Có.
- Cộng số phát sinh: tổng Nợ và tổng Có của mọi dòng trong kỳ thuộc tài khoản. Cột số dư trên dòng này để trống.
- Số dư cuối kỳ: Đầu kỳ + Cộng phát sinh Nợ − Cộng phát sinh Có, hiện ở bên Nợ hoặc bên Có theo dấu.
- Số tiền theo đơn vị tiền của công ty, làm tròn theo số lẻ của đơn vị tiền. Với VND là 0 chữ số thập phân. `[Code]`

## 9. Ví dụ
### 9.1 Bộ dữ liệu và kết quả
Số liệu minh họa. Điều kiện: Báo cáo theo = Tài khoản, Tài khoản = 131, Ngày bắt đầu 01/04/2026, Ngày kết thúc 30/04/2026, Tách dòng đối ứng tắt.

Dữ liệu:
- Trước 01/04/2026, tài khoản 1311 có tổng Nợ 500.000.000 và tổng Có 300.000.000.
- 05/04, hóa đơn INV/2026/0010: Nợ 1311 110.000.000; Có 5111 100.000.000, Có 33311 10.000.000.
- 12/04, thu tiền BNK1/2026/0005: Nợ 1121 / Có 1311 80.000.000.
- 25/04, bút toán điều chỉnh MISC/2026/0007 chưa có đối ứng: Có 1311 15.000.000; Nợ 5211 10.000.000, Nợ 33311 5.000.000.

Khối tài khoản 1311:

| Ngày | Số hiệu | Diễn giải | TK đối ứng | PS Nợ | PS Có | Số dư Nợ | Số dư Có |
|---|---|---|---|---|---|---|---|
| - | - | Số dư đầu kỳ | - | - | - | 200.000.000 | - |
| 05/04 | INV/2026/0010 | Bán hàng | 5111, 33311 | 110.000.000 | - | 310.000.000 | - |
| 12/04 | BNK1/2026/0005 | Thu tiền | 1121 | - | 80.000.000 | 230.000.000 | - |
| 25/04 | MISC/2026/0007 | Điều chỉnh | 5211, 33311 | - | 15.000.000 | 215.000.000 | - |
| - | - | Cộng số phát sinh | - | 110.000.000 | 95.000.000 | - | - |
| - | - | Số dư cuối kỳ | - | - | - | 215.000.000 | - |

Kiểm tra: 200.000.000 + 110.000.000 − 95.000.000 = 215.000.000.

### 9.2 Đổi bộ lọc trên cùng bộ dữ liệu
| Thay đổi | Kết quả |
|---|---|
| Bật Tách dòng đối ứng | Dòng 05/04 tách thành hai dòng: 100.000.000 (5111) và 10.000.000 (33311). Dòng 25/04 tách theo tỷ lệ các dòng Nợ trong bút toán: 10.000.000 (5211) và 5.000.000 (33311). Cộng phát sinh và cuối kỳ không đổi |
| Báo cáo theo = Sổ nhật ký, chỉ chọn sổ Bán hàng | Mất dòng 12/04 (sổ Ngân hàng) và dòng 25/04 (sổ Khác). Sổ hiện thêm khối 33311 và 5111. Đầu kỳ 1311 chỉ còn phần qua sổ Bán hàng: nếu 500.000.000 Nợ đi qua sổ Bán hàng còn 300.000.000 Có đi qua sổ Ngân hàng, đầu kỳ thành Nợ 500.000.000 và cuối kỳ thành Nợ 610.000.000 |
| Xem báo cáo trực tiếp, chọn "Bao gồm bút toán chưa vào sổ", có thêm hóa đơn nháp 50.000.000 ngày 28/04 | Thêm một dòng Nợ 50.000.000. Cộng phát sinh Nợ 160.000.000, cuối kỳ Nợ 265.000.000 |
| Ngày bắt đầu = 01/01/2026 (đầu năm tài chính) | Đầu kỳ 1311 vẫn cộng toàn bộ lịch sử trước 01/01/2026. Nếu chọn thêm 5111, đầu kỳ 5111 bằng 0 |
| Mở form ngày 10/01/2026, hệ thống khởi động lần cuối ngày 15/12/2025 | Ngày bắt đầu mặc định là 01/01/2025. Phải sửa tay thành 01/01/2026 |

## 10. Mở từ báo cáo khác và mở chứng từ từ sổ
- Trên báo cáo "Tổng hợp số phát sinh theo tài khoản đối ứng", bấm vào một dòng tài khoản đối ứng sẽ mở sổ này ở chế độ xem trực tiếp, với các điều kiện sau. `[Code]`
  - Cùng khoảng ngày và tài khoản; Báo cáo theo = Tài khoản.
  - Bật "Xuất thông tin đối tác?".
  - Bật cột kế hoạch phân tích dự án nếu công ty đã cấu hình kế hoạch dự án.
  - Lọc theo tài khoản đối ứng đó (xem lưu ý dưới).
- Khi lọc theo tài khoản đối ứng:
  - Sổ tự tách dòng và chỉ giữ các dòng có tài khoản đối ứng đã chọn.
  - Bút toán nhiều Nợ nhiều Có bị loại, vì không xác định được cặp đối ứng.
  - Số dư đầu kỳ, cộng phát sinh và cuối kỳ chỉ tính riêng cho cặp tài khoản đó.
  - Cột Số dư trên từng dòng để trống.
  - Tiêu đề cột ngày ghi thêm "Tài khoản đối ứng: <mã>".
- Trên màn hình xem trực tiếp, bấm Số hiệu của một dòng (nhãn "Xem chứng từ") để mở bút toán.

Ví dụ (số liệu minh họa): từ báo cáo tổng hợp, bấm dòng 131 đối ứng 5111. Giả định trước 01/04 có 400.000.000 Nợ 131 đối ứng 5111. Sổ hiện đầu kỳ Nợ 400.000.000, một dòng 05/04 Nợ 100.000.000 (phần 5111 của hóa đơn INV/2026/0010), cuối kỳ Nợ 500.000.000.

## 11. Phân quyền
| Việc | Nhóm |
|---|---|
| Thấy menu, mở màn hình chọn điều kiện, In, Xuất Excel | Hiển thị đầy đủ tính năng kế toán |
| Thấy thư mục Báo cáo kế toán Việt Nam | Hiển thị tính năng kế toán - Chỉ đọc |

Sổ đọc dữ liệu trực tiếp theo công ty đang chọn, không kiểm tra quyền xem từng sổ nhật ký hay từng tài khoản. Ai mở được sổ thì thấy mọi tài khoản của công ty đó. `[Code]`

## 12. Hỏi đáp
#### Số dư đầu kỳ lấy từ đâu?
Từ các dòng bút toán đã vào sổ trước Ngày bắt đầu. Tài khoản bảng cân đối cộng từ khi có dữ liệu. Tài khoản doanh thu và chi phí chỉ cộng từ đầu năm tài chính. Xem mục 4.

#### Vì sao số dư đầu kỳ khác số dư cuối kỳ của lần in tháng trước?
Có thể do lần này lọc theo Sổ nhật ký, có bút toán mới ghi lùi ngày vào tháng trước, hoặc lọc đối tác khác. Kiểm tra lại Báo cáo theo và danh sách sổ nhật ký.

#### Cột Tài khoản đối ứng lấy từ đâu?
Từ bảng đối ứng của bút toán. Dòng chưa có đối ứng thì lấy các tài khoản ở phía ngược lại của cùng bút toán. Xem mục 5.

#### Vì sao một dòng có hai, ba tài khoản đối ứng?
Vì dòng đó đối ứng với nhiều tài khoản, ví dụ hóa đơn có doanh thu và thuế. Bật "Tách dòng đối ứng" để mỗi tài khoản thành một dòng.

#### Vì sao không in được bút toán nháp?
Trên form, ô "Lọc bút toán" bị khóa ở "Tất cả bút toán đã vào sổ". Dùng Xem báo cáo trực tiếp và chọn "Bao gồm bút toán chưa vào sổ". Lưu ý khi đó sổ lấy cả bút toán đã hủy.

#### Chọn tài khoản 131 nhưng sổ ra cả 1311, 1312?
Đúng thiết kế. Sổ lấy mọi tài khoản có mã bắt đầu bằng mã đã chọn.

#### Lọc theo đối tác nhưng thiếu dòng?
Bộ lọc so đúng đối tác trên dòng bút toán. Dòng ghi cho người liên hệ con của công ty không khớp. Chọn thêm các người liên hệ đó.

#### Lọc tài khoản phân tích thì số tiền có chia theo tỷ lệ phân bổ không?
Không. Dòng có phân bổ chứa tài khoản phân tích đã chọn được lấy đủ số tiền.

#### PDF và Excel có khác số không?
Không. Hai bản dùng chung cách tính. Khác ở định dạng: Excel hiện số âm trong ngoặc và có ô ngày thật.

#### Vì sao "Ngày bắt đầu" lại là năm ngoái?
Giá trị mặc định được tính một lần khi hệ thống khởi động. Sửa tay ngày trước khi in. Xem phát hiện HT-KT-228.

#### Chọn nhiều tài khoản nhưng sổ thiếu một tài khoản?
Tài khoản đó không có phát sinh trong kỳ nên bị ẩn, dù còn số dư. Xem mục 6 và phát hiện HT-KT-236.

#### Cột Số dư trên từng dòng bị trống?
Sổ đang mở từ báo cáo tổng hợp đối ứng và lọc theo tài khoản đối ứng. Khi đó chỉ dòng đầu kỳ và cuối kỳ có số dư.

## 13. Đánh giá hiện trạng
| Mã | Phát hiện | Ảnh hưởng | Mức | Mức tin cậy |
|---|---|---|---|---|
| HT-KT-228 | Ngày bắt đầu mặc định là 01/01 của năm hệ thống khởi động lần cuối | Đầu năm dễ in nhầm sổ từ năm trước | Trung bình | [Code] |
| HT-KT-229 | Chế độ "Bao gồm bút toán chưa vào sổ" bỏ hẳn điều kiện trạng thái, nên lấy cả bút toán đã hủy | Số phát sinh và số dư bị cộng thừa bút toán đã hủy | Cao | [Code] |
| HT-KT-230 | Nút In (PDF) không kiểm tra Ngày bắt đầu ≤ Ngày kết thúc, trong khi Excel và xem trực tiếp có kiểm tra | In ra sổ rỗng mà không có thông báo | Thấp | [Code] |
| HT-KT-231 | Lọc tài khoản phân tích lấy đủ 100% số tiền dòng có phân bổ một phần | Sổ theo dự án bị thừa số khi một dòng chia cho nhiều dự án | Trung bình | [Code] |
| HT-KT-232 | Tài khoản thuộc công ty có đơn vị tiền khác được quy đổi theo tỷ giá ngày chạy sổ, không theo ngày chứng từ | Lệch số khi xem sổ nhiều công ty khác tiền tệ | Thấp | [Code] |
| HT-KT-233 | Bộ lọc Đối tác so đúng đối tác trên dòng, còn cột Tên khách hàng hiện công ty mẹ | Lọc thiếu dòng của người liên hệ con | Thấp | [Code] |
| HT-KT-234 | Lọc theo tài khoản đối ứng loại bút toán nhiều Nợ nhiều Có | Tổng theo cặp đối ứng có thể nhỏ hơn tổng thực tế | Trung bình | [Code] |
| HT-KT-235 | Dòng chưa có đối ứng được chia theo tỷ lệ các dòng phía ngược lại, không theo bảng đối ứng | Chia tài khoản đối ứng có thể khác cách hệ thống đối ứng chia cho bút toán thường | Thấp | [?] |
| HT-KT-236 | Tài khoản còn số dư nhưng không phát sinh trong kỳ bị ẩn khỏi sổ khi có tài khoản khác phát sinh | In sổ nhiều tài khoản để lưu trữ sẽ thiếu tài khoản không phát sinh, trái với cách lập sổ S38-DN | Trung bình | [Code] |

## 14. Xem thêm
- [Đối ứng công nợ trên hóa đơn, bút toán và thanh toán](../models/account_counterpart.md)
- [Menu: Kế toán và tài chính](../menus/ke_toan_tai_chinh.md)
