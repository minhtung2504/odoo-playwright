---
title: Chứng từ hạch toán
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: cc1_frm:report_chung_tu_hach_toan
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Chứng từ hạch toán

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Chứng từ hạch toán được sử dụng để tổng hợp và trình bày chi tiết các bút toán kế toán phát sinh trong một chứng từ cụ thể. Nhân viên kế toán sử dụng báo cáo này để kiểm tra tính chính xác của việc định khoản, đối chiếu số liệu giữa các tài khoản nợ và có. Số liệu trong báo cáo được lấy từ các dòng chi tiết của chứng từ hạch toán.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu chung_tu_hach_toan_template.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
*   In từ chứng từ loại Bút toán.
*   Mỗi chứng từ được chọn sẽ sinh ra các dòng từ danh sách dòng của chứng từ đó, loại bỏ các dòng thuộc loại `line_section` và `line_note`.
*   Các dòng được lọc theo thứ tự nhóm dòng, sau đó đến số dư Nợ giảm dần và Số dư Có tăng dần.
*   Mẫu in không có bộ lọc.

#### Bảng cột theo vòng lặp
| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | TÀI KHOẢN | `line.account_id.code` (Số của tài khoản (`account_id.code`)) |
| 2 | TÊN TÀI KHOẢN | `line.account_id.name` (Tên của tài khoản (`account_id.name`)) |
| 3 | DIỄN GIẢI | `line.name` (Diễn giải của dòng (`name`)) |
| 6 | MÃ VỤ VIỆC | `line._get_analytic_accounts_by_keys_plan` (Mã của các kế hoạch phân tích (`code`)) |
| 8 | PS NỢ | `line.debit` (Số phát sinh Nợ (`debit`)) |
| 9 | PS CÓ | `line.credit` (Số phát sinh Có (`credit`)) |

#### Mọi ô có biểu thức
| Vị trí | Biểu thức |
|---|---|
| Sheet1/1/1 | Tên công ty viết hoa |
| Sheet1/2/1 | Địa chỉ liên hệ của khách hàng |
| Sheet1/4/2 | Số thứ tự báo cáo thanh toán |
| Sheet1/4/5 | Ngày hóa đơn (định dạng ngày/tháng/năm) |
| Sheet1/4/8 | Ngày hạch toán (định dạng ngày/tháng/năm) |
| Sheet1/5/2 | Mã khách hàng |
| Sheet1/5/5 | Tên khách hàng |
| Sheet1/6/2 | Nội dung |
| Sheet1/10/1 | `line.account_id.code` (Số của tài khoản (`account_id.code`)) |
| Sheet1/10/2 | `line.account_id.name` (Tên của tài khoản (`account_id.name`)) |
| Sheet1/10/3 | `line.name` (Diễn giải của dòng (`name`)) |
| Sheet1/10/6 | `line._get_analytic_accounts_by_keys_plan` (Mã của các kế hoạch phân tích (`code`)) |
| Sheet1/10/8 | `line.debit` (Số phát sinh Nợ (`debit`)) |
| Sheet1/10/9 | `line.credit` (Số phát sinh Có (`credit`)) |
| Sheet1/12/8 | Tổng số phát sinh Nợ |
| Sheet1/12/9 | Tổng số phát sinh Có |
| Sheet1/14/1 | Số tiền tổng bằng chữ |
| Sheet1/16/1 | Mã tham chiếu |

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Phần đầu
Báo cáo hiển thị tên công ty, địa chỉ liên hệ, số chứng từ, ngày chứng từ, ngày hạch toán, mã khách hàng, tên khách hàng và nội dung. Các hàng tiêu đề bao gồm các nhóm cột:
- TÀI KHOẢN
- TÊN TÀI KHOẢN
- DIỂN GIẢI
- MÃ VỤ VIỆC
- PS NỢ
- PS CÓ

Phần thân
Báo cáo hiển thị các dòng dữ liệu từ danh sách dòng của chứng từ. Các dòng được sắp xếp theo nhóm, sau đó đến số dư Nợ giảm dần và số dư Có tăng dần.
Mỗi dòng hiển thị các thông tin:
- TÀI KHOẢN
- TÊN TÀI KHOẢN
- DIỂN GIẢI
- MÃ VỤ VIỆC
- PS NỢ
- PS CÓ

Phần cuối
Báo cáo hiển thị dòng tổng cộng gồm:
- TỔNG CỘNG
- Ngày ...... tháng ...... năm 20...…
- KẾ TOÁN TRƯỞNG
- NGƯỜI LẬP
- (Ký, họ tên)
- (Ký, họ tên)

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| TÀI KHOẢN | - | `line.account_id.code or ''` | Cho biết mã tài khoản. | Lấy từ trường mã tài khoản (account_id.code). | Mã tài khoản (account_id.code) | [Code] |
| TÊN TÀI KHOẢN | - | `line.account_id.name or ''` | Cho biết tên tài khoản. | Lấy từ trường tên tài khoản (account_id.name). | Tên tài khoản (account_id.name) | [Code] |
| DIỂN GIẢI | - | `line.name or ''` | Cho biết nội dung diễn giải. | Lấy từ trường diễn giải (name). | Diễn giải (name) | [Code] |
| MÃ VỤ VIỆC | - | `' - '.join(filter(None, (line._get_analytic_accounts_by_keys_plan(['analytic.construction_plan']) or line._get_analytic_` | Cho biết mã việc. | Lấy từ các kế hoạch phân tích (analytic.construction_plan và analytic.department_plan) và nối với dấu -. | Mã việc (line._get_analytic_accounts_by_keys_plan) | [Code] |
| PS NỢ | - | `line.debit or 0` | Số tiền trên cột Nợ của bút toán. | Lấy giá trị từ trường debit của dòng bút toán, nếu không có thì lấy giá trị 0. | Số tiền Nợ (line.debit) | [Code] |
| PS CÓ | - | `line.credit or 0` | Số tiền trên cột Có của bút toán. | [?] | Số tiền Có (line.credit) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Báo cáo này được sử dụng để in chứng từ hạch toán với định dạng PDF.

#### Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

#### Bảng cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
|---|---|---|---|---|---|
| TÀI KHOẢN | ACCOUNT | `account_id.code` | Mã tài khoản | Lấy mã tài khoản của dòng | Mã tài khoản (`account_id.code`) |
| TÊN TÀI KHOẢN | ACCOUNT NAME | `account_id.name` | Tên tài khoản | Lấy tên tài khoản của dòng | Tên tài khoản (`account_id.name`) |
| DIỄN GIẢI | DESCRIPTION | `name` | Nội dung diễn giải | Lấy nội dung diễn giải của dòng | Diễn giải (`name`) |
| MÃ VỤ VIỆC | TASK CODE | `analytic_accounts` | Mã công việc | Kết nối các mã từ kế hoạch xây dựng và kế hoạch bộ phận | Mã công việc (`analytic_accounts`) |
| PS NỢ | DEBIT | `debit` | Số tiền nợ | Lấy số tiền nợ của dòng | Số nợ (`debit`) |
| PS CÓ | CREDIT | `credit` | Số tiền có | Lấy số tiền có của dòng | Số có (`credit`) |

## 9. Ví dụ
Báo cáo Chứng từ hạch toán hiển thị chi tiết các dòng phát sinh của bút toán kế toán. Hệ thống lấy dữ liệu từ các dòng của bút toán, hiển thị mã tài khoản, tên tài khoản, nội dung diễn giải và mã việc. Các cột số tiền Nợ và Có được hiển thị dựa trên giá trị của từng dòng.

#### Bảng cột



#### Ví dụ số liệu minh họa

Ví dụ số liệu minh họa cho báo cáo với các dòng dữ liệu giả định:

| TÀI KHOẢN | TÊN TÀI KHOẢN | DIỄN GIẢI | MÃ VỤ VIỆC | PS NỢ | PS CÓ |
|---|---|---|---|---|---|
| 111 | Tiền mặt | Thu tiền khách hàng | CV01 | 100 | - |
| 131 | Phải thu khách hàng | Thu tiền khách hàng | CV01 | - | 100 |
| 112 | Tiền gửi ngân hàng | Chi trả lương | CV02 | - | 50 |
| 115 | Thuế GTGT | Chi trả lương | CV02 | 50 | - |

Kiểm tra phép tính:
100 + 0 = 100
0 + 100 = 100
0 + 50 = 50
50 + 0 = 50

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột TÀI KHOẢN lấy từ đâu?
Lấy từ trường mã tài khoản (account_id.code). Nguồn: Mã tài khoản. Xem mục 7.

#### Cột TÊN TÀI KHOẢN lấy từ đâu?
Lấy từ trường tên tài khoản (account_id.name). Nguồn: Tên tài khoản. Xem mục 7.

#### Cột DIỂN GIẢI lấy từ đâu?
Lấy từ trường diễn giải (name). Nguồn: Diễn giải (name). Xem mục 7.

#### Cột MÃ VỤ VIỆC lấy từ đâu?
Lấy từ các kế hoạch phân tích (analytic.construction_plan và analytic.department_plan) và nối với dấu -. Nguồn: Mã việc. Xem mục 7.

#### Cột PS NỢ lấy từ đâu?
Lấy giá trị từ trường debit của dòng bút toán, nếu không có thì lấy giá trị 0. Nguồn: Số tiền Nợ. Xem mục 7.

#### Vì sao báo cáo thiếu dòng tổng?
Báo cáo không có dòng tổng riêng.

#### Vì sao báo cáo không hiển thị số dư đầu kỳ và cuối kỳ?
Báo cáo không có dòng tổng riêng, bao gồm cả số dư đầu kỳ và cuối kỳ.

#### Vì sao báo cáo chỉ hiển thị chứng từ đang chọn?
Khi không có bộ lọc, báo cáo in theo chứng từ đang chọn.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
