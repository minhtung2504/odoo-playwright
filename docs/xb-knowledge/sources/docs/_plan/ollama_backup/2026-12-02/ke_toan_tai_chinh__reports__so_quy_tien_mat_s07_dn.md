---
title: Sổ quỹ tiền mặt (S07-DN)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: S07-DN
report_id: l10n_vn_xb_account_reports:l10n_vn.s07dn
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Sổ quỹ tiền mặt (S07-DN)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo kế toán Việt Nam → Sổ quỹ tiền mặt (S07-DN).
- Ai mở được: Hiển thị đầy đủ tính năng kế toán.
- Loại: Wizard (PDF/Excel).

## 1. Báo cáo dùng để làm gì
Báo cáo Sổ quỹ tiền mặt (S07-DN) được sử dụng để theo dõi biến động dòng tiền và số dư quỹ tiền mặt tại các thời điểm trong kỳ. Kế toán viên sử dụng báo cáo này để kiểm soát việc thu, chi và đảm bảo số dư trên sổ sách khớp với thực tế tại quỹ. Dữ liệu báo cáo được tổng hợp từ các bút toán thuộc các tài khoản kế toán có liên quan đến quỹ tiền mặt.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo kế toán Việt Nam → Sổ quỹ tiền mặt (S07-DN) | Hiển thị đầy đủ tính năng kế toán |

## 3. Các cách xem và khác biệt
Báo cáo Sổ quỹ tiền mặt (S07-DN) cung cấp thông tin chi tiết về biến động dòng tiền trong quỹ tiền mặt. Người dùng có thể truy cập báo cáo qua đường dẫn: Kế toán → Báo cáo → Báo cáo kế toán Việt Nam → Sổ quỹ tiền mặt (S07-DN).

#### Cách xem và khác biệt

| Cách xem | Nút | Kiểm tra trước khi chạy | Khác biệt |
| - | Print | Không kiểm tra | - |
| - | Print Excel | Kiểm tra ngày từ và đến | - |

> **Lưu ý:** Hệ thống kiểm tra tính hợp lệ của khoảng thời gian chọn trước khi xuất file Excel.

Cách thức xuất báo cáo:
- In PDF: Hệ thống thực thi hành động báo cáo để tạo file PDF dựa trên mẫu báo cáo Sổ quỹ tiền mặt.
- Xuất Excel: Hệ thống kiểm tra ngày từ và đến, sau đó điều hướng trình duyệt đến đường dẫn tải xuống file Excel.
- Xem trực tiếp: Không hỗ trợ xem trực tiếp trên màn hình.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc | Mặc định | Hệ thống lọc thế nào | Ảnh hưởng |
|---|---|---|---|
| Công ty (khóa, không sửa được trên form; ẩn theo điều kiện) | Công ty đang chọn | Lọc theo công ty | Ảnh hưởng đến số dư đầu kỳ, dòng phát sinh và dòng tổng. |
| Sổ nhật ký (ẩn theo điều kiện) | Sổ nhật ký | Lọc theo sổ nhật ký | Ảnh hưởng đến số dư đầu kỳ, dòng phát sinh và dòng tổng. |
| Từ ngày | 01/01 của năm khi hệ thống khởi động lần cuối | Lọc theo ngày bắt đầu | Ảnh hưởng đến số dư đầu kỳ, dòng phát sinh và dòng tổng. |
| Đến ngày | Hôm nay | Lọc theo ngày kết thúc | Ảnh hưởng đến số dư đầu kỳ, dòng phát sinh và dòng tổng. |
| Lọc bút toán | posted | Không lọc thêm | Chỉ đổi cột hiển thị. |
| Tài khoản (ẩn theo điều kiện) | [?] | Lọc theo tài khoản | Ảnh hưởng đến số dư đầu kỳ, dòng phát sinh và dòng tổng. |
| Báo cáo theo | account | Lọc theo loại báo cáo | Ảnh hưởng đến số dư đầu kỳ, dòng phát sinh và dòng tổng. |
| Bao gồm thông tin bổ sung | - | Không lọc thêm | Chỉ đổi cột hiển thị. |

### 4.1 Tổ hợp bộ lọc dễ nhầm
*   Lọc theo Công ty, Sổ nhật ký và Từ ngày/Đến ngày: Các bộ lọc này ảnh hưởng trực tiếp đến số dư đầu kỳ, dòng phát sinh và dòng tổng. Kiểm tra sự trùng lặp giữa các khoảng thời gian và các sổ nhật ký trước khi xem báo cáo.
*   Lọc theo Tài khoản và Báo cáo theo: Các bộ lọc này ảnh hưởng đến số dư đầu kỳ, dòng phát sinh và dòng tổng. Việc chọn loại báo cáo và tài khoản thay đổi phạm vi dữ liệu hiển thị trên báo cáo.
*   Lọc bút toán và Bao gồm thông tin bổ sung: Hai bộ lọc này không làm thay đổi dữ liệu tính toán của báo cáo mà chỉ thay đổi các cột hiển thị trên màn hình. Việc chọn các bộ lọc này không làm thay đổi số dư đầu kỳ, dòng phát sinh hay dòng tổng.

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ các bút toán (Account Move Lines) thuộc các tài khoản kế toán trong hệ thống.
*   Hệ thống lọc các dòng dựa trên điều kiện thuộc về công ty được chọn và nằm trong khoảng ngày từ Ngày bắt đầu đến hiện tại.
*   Dữ liệu được nhóm theo mã tài khoản (Account Code) để tính toán tổng phát sinh.
*   Các dòng có tổng số tiền chuyển đổi (`ctp_amount`) khác 0 được đưa vào báo cáo.
*   Dữ liệu được tính toán dựa trên loại tài khoản và loại báo cáo (Account hoặc Journal) được chọn trong cấu hình báo cáo.
*   Các dòng không thuộc công ty được chọn hoặc nằm ngoài khoảng ngày quy định sẽ bị loại bỏ.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Sổ quỹ tiền mặt (S07-DN) hiển thị thông tin về biến động dòng tiền của quỹ tiền mặt trong một khoảng thời gian xác định.

Báo cáo được chia thành các khối dữ liệu dựa trên tài khoản kế toán. Mỗi tài khoản sẽ hiển thị các dòng phát sinh chi tiết bao gồm:
*   Số tiền phát sinh (Nợ/Có)
*   Số tiền quy đổi ngoại tệ
*   Ngày hạch toán
*   Nội dung diễn giải

Thứ tự sắp xếp của các dòng phát sinh trong mỗi tài khoản được sắp xếp theo ngày hạch toán tăng dần.

Dòng tổng của mỗi tài khoản nằm ở cuối mỗi nhóm tài khoản. Báo cáo tổng hợp số dư cuối kỳ cho từng tài khoản dựa trên các dòng phát sinh trong khoảng thời gian được chọn.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Posting Date | Posting Date | - | Ngày hạch toán của bút toán. | Lấy từ trường ngày của bút toán. | Ngày của bút toán (account_move.line.date) | [Code] |
| Voucher Date | Voucher Date | - | Ngày chứng từ. | Lấy từ trường ngày của bút toán. | Ngày của bút toán (account_move.line.date) | [Code] |
| Voucher No. | Voucher No. | - | Số chứng từ. | Lấy từ trường tên của bút toán. | Tên của bút toán (account_move.line.name) | [Code] |
| Description | Description | - | Diễn giải. | Lấy từ trường diễn giải của bút toán. | Diễn giải của bút toán (account_move.line.name) | [Code] |
| Counterpart Accounts | Counterpart Accounts | - | Các tài khoản đối ứng. | Lấy từ trường tài khoản của bút toán. | Tài khoản của bút toán (account_move.line.account_id) | [Code] |
| Amount | Amount | - | Số tiền của bút toán. | Lấy từ trường ctp_amount. | Số tiền (ctp_amount) | [Code] |
| Extra Info | Extra Info | - | Thông tin bổ sung. | Lấy từ trường sum_name. | Thông tin bổ sung (sum_name) | [Code] |
| Note | Note | - | Ghi chú. | Lấy từ trường sum_name. | Ghi chú (sum_name) | [Code] |
| Receipt | Receipt | - | Số chứng từ. | Lấy từ trường name. | Số chứng từ (name) | [Code] |
| Payment | Payment | - | Số thanh toán. | Lấy từ trường name. | Số thanh toán (name) | [Code] |
| Balance | Balance | - | Số dư tài khoản | Tính tổng (debit - credit) của các bút toán. | Số dư (balance) | [Code] |
| Reference No. | Reference No. | - | Số tham chiếu | Lấy từ trường tên của bút toán. | Số tham chiếu (name) | [Code] |
| Indirect Counterpart Accounts | Indirect Counterpart Accounts | - | Tài khoản đối ứng gián tiếp | Chưa xác định [?] | Tài khoản đối ứng gián tiếp (indirect_ctp_account_id) | [?] |
| A | A | - | [?] | [?] | [?] | [?] |
| B | B | - | [?] | [?] | [?] | [?] |
| C | C | - | [?] | Lấy từ kết quả truy vấn số dư tại ngày trước ngày bắt đầu báo cáo | Số dư đầu kỳ (balance) | [Code] |
| D | D | - | [?] | Tính bằng tổng số dư đầu kỳ cộng với số phát sinh Nợ và trừ đi số phát sinh Tín | Số dư cuối kỳ (balance) | [Code] |
| E | E | - | [?] | Tính bằng tổng các bút toán có số tiền phát sinh Nợ | Số phát sinh Nợ (debit) | [Code] |
| F | F | - | [?] | Tính bằng tổng các bút toán có số tiền phát sinh Tín | Số phát sinh Tín (credit) | [Code] |
| 1 | 1 | - | [?] | Lấy từ ngày của bút toán | Ngày (date) | [Code] |
| 2 | 2 | - | [?] | Lấy từ kết quả truy vấn số dư tại ngày trước ngày bắt đầu báo cáo. | Số dư đầu kỳ (balance) | [Code] |
| 3 | 3 | - | [?] | Tính bằng tổng (Nợ - Có) của các bút toán trong kỳ. | Số dư cuối kỳ (balance) | [Code] |
| G | G | - | [?] | Tính bằng tổng (Nợ) của các bút toán trong kỳ. | Số phát sinh Nợ (debit) | [Code] |
| H | H | - | [?] | Tính bằng tổng (Có) của các bút toán trong kỳ. | Số phát sinh Có (credit) | [Code] |
| I | I | - | [?] | Tính bằng tổng (Số tiền) của các bút toán trong kỳ. | Số phát sinh (amount_currency) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Số dư đầu kỳ
Số dư đầu kỳ được tính dựa trên các bút toán phát sinh trước ngày bắt đầu của kỳ báo cáo.
- Cách tính: Hệ thống lấy ngày bắt đầu của kỳ báo cáo từ trường Ngày bắt đầu kỳ báo cáo (`opening_book_date`). Sau đó, hệ thống thực hiện truy vấn tổng hợp các bút toán có ngày định khoản trước ngày này (`initial_bal_results`).
- Quy tắc ngày: Ngày bắt đầu kỳ báo cáo được xác định dựa trên ngày bắt đầu của năm tài chính của công ty tại thời điểm chọn ngày báo cáo.
- Quy tắc làm tròn: Chưa xác định [?].

Số dư cuối kỳ
Số dư cuối kỳ được tính dựa trên tổng các bút toán phát sinh trong khoảng thời gian từ ngày bắt đầu đến ngày hiện tại.
- Cách tính: Hệ thống thực hiện truy vấn các bút toán phát sinh trong khoảng thời gian từ ngày bắt đầu kỳ báo cáo đến ngày hiện tại (`today`). Kết quả được nhóm theo tài khoản và tổng hợp các giá trị Nợ, Có, Số dư và Số tiền quy đổi.
- Quy tắc ngày: Ngày kết thúc là ngày hiện tại (`today`).
- Quy tắc làm tròn: Chưa xác định [?].

Dòng tổng
Không có dòng tổng riêng.

## 9. Ví dụ
[?] Chưa sinh được ví dụ.

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo kế toán Việt Nam → Sổ quỹ tiền mặt (S07-DN) | Hiển thị đầy đủ tính năng kế toán |

## 12. Hỏi đáp
#### Cột Posting Date lấy từ đâu?
Lấy từ trường ngày của bút toán. Nguồn: Ngày của bút toán. Xem mục 7.

#### Cột Voucher Date lấy từ đâu?
Lấy từ trường ngày của bút toán. Nguồn: Ngày của bút toán. Xem mục 7.

#### Cột Voucher No. lấy từ đâu?
Lấy từ trường tên của bút toán. Nguồn: Tên của bút toán. Xem mục 7.

#### Cột Description lấy từ đâu?
Lấy từ trường diễn giải của bút toán. Nguồn: Diễn giải của bút toán. Xem mục 7.

#### Cột Counterpart Accounts lấy từ đâu?
Lấy từ trường tài khoản của bút toán. Nguồn: Tài khoản của bút toán. Xem mục 7.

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

#### Vì sao số dư cuối kỳ khác với số dư đầu kỳ?
Số dư đầu kỳ được tính từ các bút toán trước ngày bắt đầu của kỳ báo cáo, trong khi số dư cuối kỳ được tính từ các bút toán phát sinh từ ngày bắt đầu đến ngày hiện tại.

#### Vì sao báo cáo thiếu dòng tổng?
Báo cáo Sổ quỹ tiền mặt (S07-DN) không có dòng tổng riêng.

#### Vì sao số dư đầu kỳ khác với số dư cuối kỳ khi chọn lọc theo Tài khoản?
Việc chọn lọc theo Tài khoản và Báo cáo theo thay đổi phạm vi dữ liệu hiển thị trên báo cáo, bao gồm cả số dư đầu kỳ và số dư cuối kỳ.

## 13. Đánh giá hiện trạng
| Mã | Phát hiện | Ảnh hưởng | Mức | Mức tin cậy |
|---|---|---|---|---|
| HT-KT-256 | Giá trị mặc định của ngày được tính một lần khi hệ thống khởi động lại, không phải khi mở màn hình | Đầu năm hoặc đầu tháng dễ chạy báo cáo với ngày của kỳ trước | Trung bình | [Code] |
| HT-KT-257 | Chế độ lấy tất cả bút toán bỏ hẳn điều kiện trạng thái, nên lấy cả bút toán đã hủy | Số phát sinh và số dư bị cộng thừa bút toán đã hủy | Cao | [Code] |

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
