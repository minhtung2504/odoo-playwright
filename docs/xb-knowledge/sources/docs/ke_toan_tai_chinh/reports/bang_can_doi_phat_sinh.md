---
title: Bảng cân đối phát sinh
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: l10n_vn_cc1_account_reports:cc1_trial_balance_report
do_tin_cay: Code
cap_nhat: 2026-11-28
nguon: ollama
---
# Bảng cân đối phát sinh

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-28 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo kiểm toán → xb_account_reports.trial_balance_client_menu.
- Ai mở được: theo quyền xem mục cha.
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Bảng cân đối phát sinh được sử dụng để tổng hợp số dư và biến động của các tài khoản kế toán trong một khoảng thời gian nhất định. Kế toán sử dụng báo cáo này để kiểm tra tính chính xác của số dư cuối kỳ, đối chiếu giữa các kỳ kế toán và theo dõi sự biến động của các tài khoản. Dữ liệu báo cáo được lấy từ các bút toán và số dư của các tài khoản kế toán.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo kiểm toán → xb_account_reports.trial_balance_client_menu | Không gắn nhóm riêng, theo quyền xem mục cha |

## 3. Các cách xem và khác biệt
Báo cáo mở dưới dạng màn hình báo cáo. Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc trên màn hình | Bật |
|---|---|
| Phân cấp tài khoản | không |
| Tài khoản phân tích | có |
| Mở rộng tất cả | có |
| So sánh tăng trưởng | không |
| Sổ nhật ký | có |

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ các bút toán kế toán (`account.move.line`) thuộc các tài khoản kế toán (`account.account`) trong hệ thống.
*   Hệ thống lọc các dòng dữ liệu dựa trên các điều kiện: công ty, khoảng ngày (từ ngày bắt đầu đến ngày kết thúc), và các điều kiện lọc khác từ cấu hình báo cáo.
*   Dữ liệu được nhóm theo mã tài khoản (`account.code`) và ID tài khoản (`account_id`).
*   Các dòng dữ liệu có số dư bằng 0 ở cả hai cột Nợ và Có trong các giai đoạn tính toán sẽ bị loại bỏ (trừ khi có điều kiện đặc biệt).
*   Dữ liệu được tính toán dựa trên tỷ giá quy đổi từ bảng tiền tệ (`res.currency`) tại thời điểm báo cáo.
*   Các tài khoản không thuộc loại cho phép hiển thị số dư đầu kỳ (như tài khoản doanh thu, chi phí) sẽ không có số dư đầu kỳ.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Bảng cân đối phát sinh được cấu trúc theo các khối dữ liệu thời gian và loại số dư.

#### Cấu trúc các khối
Báo cáo chia thành 3 khối chính theo chiều dọc:
*   Số dư đầu kỳ (Initial Balance): Nằm ở đầu báo cáo.
*   Số liệu trong kỳ: Bao gồm các cột cho kỳ hiện tại và kỳ so sánh (nếu có).
*   Số dư cuối kỳ (End Balance): Nằm ở cuối báo cáo.

#### Thứ tự sắp xếp
Dữ liệu trong báo cáo được sắp xếp theo Mã tài khoản.

#### Vị trí dòng tổng
Dòng tổng được hiển thị tại mỗi nhóm tài khoản dựa trên việc nhóm dữ liệu theo ID tài khoản và Mã tài khoản.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Phát sinh nợ | Debit | `debit` | Số dư phát sinh nợ của tài khoản. | Tính tổng số dư của bút toán trong kỳ. Nếu tổng số dư lớn hơn 0 thì lấy làm phát sinh nợ, ngược lại bằng 0. | Số dư phát sinh nợ (account.move.line.balance) | [Code] |
| Phát sinh có | Credit | `credit` | Số dư phát sinh có của tài khoản. | Tính tổng số dư của bút toán trong kỳ. Nếu tổng số dư nhỏ hơn 0 thì lấy giá trị tuyệt đối làm phát sinh có, ngược lại bằng 0. | Số dư phát sinh có (account.move.line.balance) | [Code] |
| Tên tài khoản | Account Name | `account_name` | Tên của tài khoản kế toán. | Lấy từ thông tin tài khoản. | Tên tài khoản (account.account.name) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Số dư đầu kỳ được tính toán dựa trên ngày bắt đầu của kỳ báo cáo.
- Nếu báo cáo có so sánh với kỳ trước, hệ thống xác định ngày kết thúc của kỳ so sánh là ngày trước ngày bắt đầu của kỳ hiện tại. Ngày kết thúc này được dùng làm mốc để lấy số dư tích lũy từ đầu kỳ đến trước ngày đó.
- Nếu báo cáo không có so sánh hoặc kỳ so sánh lớn hơn kỳ hiện tại, hệ thống sử dụng ngày bắt đầu của kỳ hiện tại làm mốc để lấy số dư tích lũy đến trước ngày đó.
- Hệ thống lấy tổng số dư của các bút toán từ đầu kỳ đến trước ngày mốc đã xác định.
- Số dư được phân bổ vào cột Nợ hoặc Có dựa trên giá trị tổng:
    - Nếu tổng số dư lớn hơn 0, giá trị được đưa vào cột Nợ.
    - Nếu tổng số dư nhỏ hơn 0, giá trị được đưa vào cột Có.
- Đối với các tài khoản đặc biệt được cấu hình hiển thị cả hai bên (như khoản phải thu/phải trả), hệ thống hiển thị cả hai giá trị Nợ và Có dựa trên số dư thực tế.
- Đối với tài khoản lợi nhuận chưa phân phối, hệ thống tính toán số dư đầu kỳ dựa trên số dư của tài khoản đó tại thời điểm bắt đầu kỳ báo cáo.

#### Số dư cuối kỳ
Số dư cuối kỳ được tính toán dựa trên các dữ liệu phát sinh trong kỳ báo cáo.
- Hệ thống tính toán số dư cuối kỳ bằng cách lấy số dư đầu kỳ cộng với số phát sinh Nợ và trừ đi số phát sinh Có trong kỳ.
- Nếu tài khoản không được cấu hình hiển thị số dư đầu kỳ, hệ thống vẫn tính toán số dư cuối kỳ dựa trên tổng phát sinh trong kỳ.
- Kết quả được phân bổ vào cột Nợ hoặc Có dựa trên giá trị cuối cùng:
    - Nếu kết quả lớn hơn 0, giá trị được đưa vào cột Nợ.
    - Nếu kết quả nhỏ hơn 0, giá trị được đưa vào cột Có.

#### Quy tắc tính toán và hiển thị
- Làm tròn: Hệ thống thực hiện làm tròn số dư dựa trên độ chính xác của loại tiền tệ tương ứng tại ngày báo cáo.
- Ngày: Hệ thống sử dụng ngày bắt đầu của kỳ báo cáo làm mốc để xác định dữ liệu tích lũy cho số dư đầu kỳ.
- Đơn vị tính: Số liệu được quy đổi theo tỷ giá tại ngày kết thúc của kỳ báo cáo trước khi tính toán tổng hợp.

> **Lưu ý:** Đối với các tài khoản không có số dư đầu kỳ, hệ thống vẫn thực hiện tính toán và hiển thị giá trị 0 tại các cột tương ứng.

## 9. Ví dụ
| Phát sinh nợ | Phát sinh có | Tên tài khoản |
|---|---|---|
| 100.00 | 0.00 | Tiền mặt |
| 0.00 | 200.00 | Phải thu khách hàng |
| 50.00 | 50.00 | Thuế GTGT |

Kiểm tra phép tính:
100.00 + 0.00 = 100.00 (Phát sinh nợ của tài khoản Tiền mặt)
0.00 + 200.00 = 200.00 (Phát sinh có của tài khoản Phải thu khách hàng)
50.00 + 50.00 = 100.00 (Tổng phát sinh của tài khoản Thuế GTGT)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo kiểm toán → xb_account_reports.trial_balance_client_menu | Không gắn nhóm riêng, theo quyền xem mục cha |

## 12. Hỏi đáp
#### Cột Phát sinh nợ lấy từ đâu?
Tính tổng số dư của bút toán trong kỳ. Nếu tổng số dư lớn hơn 0 thì lấy làm phát sinh nợ, ngược lại bằng 0. Nguồn: Số dư phát sinh nợ. Xem mục 7.

#### Cột Phát sinh có lấy từ đâu?
Tính tổng số dư của bút toán trong kỳ. Nếu tổng số dư nhỏ hơn 0 thì lấy giá trị tuyệt đối làm phát sinh có, ngược lại bằng 0. Nguồn: Số dư phát sinh có. Xem mục 7.

#### Cột Tên tài khoản lấy từ đâu?
Lấy từ thông tin tài khoản. Nguồn: Tên tài khoản. Xem mục 7.

#### Cần lưu ý gì khi dùng báo cáo này (HT-KT-237)?
Hệ thống lấy dữ liệu báo cáo bằng quyền quản trị (sudo) nên người dùng có thể xem được dữ liệu không thuộc quyền hạn của họ. Người dùng có thể truy cập dữ liệu trái phép. Xem mục 13.

#### Vì sao số dư đầu kỳ của tài khoản lợi nhuận chưa phân phối khác với số dư tại thời điểm bắt đầu kỳ báo cáo?
Hệ thống tính toán số dư đầu kỳ dựa trên số dư của tài khoản đó tại thời điểm bắt đầu kỳ báo cáo.

#### Vì sao số dư đầu kỳ được hiển thị ở cột Nợ hoặc Có?
Hệ thống phân bổ dựa trên giá trị tổng: nếu tổng số dư lớn hơn 0 thì đưa vào cột Nợ, nếu nhỏ hơn 0 thì đưa vào cột Có.

#### Vì sao báo cáo có sự khác biệt giữa số dư thực tế và cách hiển thị trên báo cáo?
Đối với các tài khoản đặc biệt được cấu hình hiển thị cả hai bên như khoản phải thu hoặc phải trả, hệ thống hiển thị cả hai giá trị Nợ và cố dựa trên số dư thực tế.

#### Vì sao hệ thống xác định ngày mốc để lấy số dư tích lũy?
Nếu báo cáo có so sánh với kỳ trước, hệ thống xác định ngày kết thúc của kỳ so sánh là ngày trước ngày bắt đầu của kỳ hiện tại. Nếu không có so sánh hoặc kỳ so sánh lớn hơn kỳ hiện tại, hệ thống sử dụng ngày bắt đầu của kỳ hiện tại làm mốc.

## 13. Đánh giá hiện trạng
| Mã | Phát hiện | Ảnh hưởng | Mức | Mức tin cậy |
|---|---|---|---|---|
| HT-KT-237 | Hệ thống lấy dữ liệu báo cáo bằng quyền quản trị (sudo) nên người dùng có thể xem được dữ liệu không thuộc quyền hạn của họ. | Người dùng có thể truy cập dữ liệu trái phép. | Cao | [Code] |

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
