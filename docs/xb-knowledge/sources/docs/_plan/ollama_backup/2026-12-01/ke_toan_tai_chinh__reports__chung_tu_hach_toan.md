---
title: Chứng từ hạch toán
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: cc1_frm:report_chung_tu_hach_toan
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Chứng từ hạch toán

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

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
*   Mỗi chứng từ được chọn sẽ sinh ra các dòng dữ liệu từ danh sách các dòng của chứng từ đó, loại trừ các dòng thuộc loại Phần mục và Ghi chú.
*   Các dòng được lọc để chỉ hiển thị các dòng có thuộc tính hiển thị hợp lệ.

#### Bảng cột theo vòng lặp
| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | TÀI KHOẢN | `line.account_id.code` (Số của tài khoản (`account_id.code`)) |
| 2 | TÊN TÀI KHOẢN | `line.account_id.name` (Tên của tài khoản (`account_id.name`)) |
| 3 | DIỄN GIẢI | `line.name` (Diễn giải của dòng (`name`)) |
| 6 | MÃ VỤ VIỆC | `line._get_analytic_accounts_by_keys_plan` (Mã của các kế hoạch phân tích (`analytic.construction_plan`, `analytic.department_plan`)) |
| 8 | PS NỢ | `line.debit` (Số tiền Nợ (`debit`)) |
| 9 | PS CÓ | `line.credit` (Số tiền Có (`credit`)) |

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Phần đầu của báo cáo bao gồm các hàng tiêu đề và các ô gộp thông tin chung. Các thông tin hiển thị bao gồm:
- CHỨNG TỪ HẠCH TOAN
- Số chứng từ
- Ngày chứng từ
- Ngày hạch toán
- Mã khách hàng
- Tên khách hàng
- Nội dung
- Ngày ...... tháng ...... năm 20...…
- KẾ TOÁN TRƯỞNG
- NGƯỜI LẬP
- (Ký, họ tên)
- (Ký, họ tên)

#### Phần thân
Phần thân của báo cáo hiển thị các dòng chi tiết của chứng từ. Báo cáo hiển thị 9 cột dữ liệu bao gồm:
- TÀI KHOẢN
- TÊN TÀI KHOẢN
- DIỂN GIẢI
- MÃ VỤ VIỆC
- PS NỢ
- PS CÓ

Các dòng này được sắp xếp theo thứ tự nhóm, sau đó là số phát sinh Nợ giảm dần, và cuối cùng là số phát sinh Có giảm dần.

#### Phần cuối
Phần cuối của báo cáo hiển thị các thông tin tổng hợp và tham chiếu:
- TỔNG CỘNG
- Số tiền bằng chữ (lấy từ tổng số phát sinh Nợ)
- Số tham chiếu (Ref)

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| TÀI KHOẢN | - | `line.account_id.code or ''` | Cho biết mã tài khoản. | Lấy từ trường mã tài khoản (account_id.code). | Mã tài khoản (account_id.code) | [Code] |
| TÊN TÀI KHOẢN | - | `line.account_id.name or ''` | Cho biết tên tài khoản. | Lấy từ trường tên tài khoản (account_id.name). | Tên tài khoản (account_id.name) | [Code] |
| DIỂN GIẢI | - | `line.name or ''` | Cho biết nội dung diễn giải. | Lấy từ trường diễn giải (name). | Diễn giải (name) | [Code] |
| MÃ VỤ VIỆC | - | `' - '.join(filter(None, (line._get_analytic_accounts_by_keys_plan(['analytic.construction_plan']) or line._get_analytic_` | Cho biết mã việc. | Kết hợp các mã việc từ kế hoạch xây dựng (analytic.construction_plan) và kế hoạch bộ phận (analytic.department_plan). | Mã việc (line._get_analytic_accounts_by_keys_plan) | [Code] |
| PS NỢ | - | `line.debit or 0` | Số tiền của dòng hạch toán Nợ. | Lấy giá trị từ trường line.debit hoặc trả về 0. | Số tiền Nợ (line.debit) | [Code] |
| PS CÓ | - | `line.credit or 0` | Số tiền của dòng hạch toán Có. | Lấy giá trị từ trường line.credit hoặc trả về 0. | Số tiền Có (line.credit) | [Code] |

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
| MÃ VỤ VIỆC | TASK CODE | `analytic_accounts` | Mã các kế hoạch phân tích | Kết nối các mã từ kế hoạch xây dựng và kế hoạch bộ phận | Mã vụ việc (`analytic_accounts`) |
| PS NỢ | DEBIT | `debit` | Số tiền phát sinh bên Nợ | Lấy số tiền bên Nợ của dòng | PS Nợ (`debit`) |
| PS CÓ | CREDIT | `credit` | Số tiền phát sinh bên Có | Lấy số tiền bên Có của dòng | PS Có (`credit`) |

## 9. Ví dụ
Báo cáo Chứng từ hạch toán hiển thị chi tiết các dòng hạch toán của chứng từ kế toán. Hệ thống lấy dữ liệu từ các dòng hạch toán, hiển thị mã tài khoản, tên tài khoản, nội dung diễn giải và mã việc liên quan.

#### Các bộ lọc
Hệ thống cung cấp các bộ lọc sau để giới hạn dữ liệu hiển thị:
*   Ngày bắt đầu và Ngày kết thúc: Lọc các chứng từ có ngày hạch toán trong khoảng thời gian được chọn.
*   Loại chứng từ: Lọc theo loại chứng từ cụ thể.
*   Đối tác: Lọc theo đối tác liên quan đến chứng từ.
*   Trạng từ: Lọc theo trạng thái của chứng từ.

Các bộ lọc này ảnh hưởng đến toàn bộ dữ liệu hiển thị trên báo cáo, bao gồm các dòng phát sinh, dòng tổng và các cột hiển thị.

#### Cách xem báo cáo
*   Xem trực tiếp trên màn hình: Hiển thị danh sách các dòng hạch toán với đầy đủ thông tin mã tài khoản, tên tài khoản và số tiền.
*   In PDF: Xuất báo cáo định dạng PDF để lưu trữ hoặc gửi đi. Các cột và định dạng số âm được giữ nguyên như trên màn hình.
*   Xuất Excel: Xuất dữ liệu ra file Excel. Các giá trị số được định dạng để phù hợp với việc tính toán trên bảng tính.

#### Bảng cột


#### Ví dụ
Ví dụ số liệu minh họa cho báo cáo:

| TÀI KHOẢN | TÊN TÀI KHOẢN | DIỂN GIẢI | MÃ VỤ VIỆC | PS NỢ | PS CÓ |
|---|---|---|---|---|---|
| 1111 | Tiền mặt | Thu tiền khách hàng | CV001 | 1000 | - |
| 1311 | Phải thu khách hàng | Thu tiền khách hàng | CV001 | - | 1000 |

Kiểm tra: 1000 + 0 = 1000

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
Kết hợp các mã việc từ kế hoạch xây dựng (analytic.construction_plan) và kế hoạch bộ phận (analytic.department_plan). Nguồn: Mã việc. Xem mục 7.

#### Cột PS NỢ lấy từ đâu?
Lấy giá trị từ trường line.debit hoặc trả về 0. Nguồn: Số tiền Nợ. Xem mục 7.

#### Vì sao báo cáo Chứng từ hạch toán không có dòng tổng?
Báo cáo này được sử dụng để in chứng từ hạch toán với định dạng PDF nên không có dòng tổng riêng.

#### Vì sao báo cáo Chứng từ hạch toán không có bộ lọc?
Báo cáo này in theo chứng từ đang chọn.

#### Vì sao báo cáo Chứng từ hạch toán không hiển thị số dư đầu kỳ và cuối kỳ?
Bấn báo cáo này không có dòng tổng riêng nên không hiển thị số dư đầu kỳ và cuối kỳ.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
