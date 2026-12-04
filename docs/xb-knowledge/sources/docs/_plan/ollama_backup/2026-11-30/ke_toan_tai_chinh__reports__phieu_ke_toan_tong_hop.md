---
title: Phiếu kế toán tổng hợp
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: cc1_account_report:action_print_phieu_ke_toan_tong_hop
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Phiếu kế toán tổng hợp

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Phiếu kế toán tổng hợp được sử dụng để tổng hợp và trình bày các nghiệp vụ kế toán phát sinh trong một kỳ hoặc một sự kiện cụ thể. Nhân viên kế toán sử dụng báo cáo này để kiểm tra tính chính xác của các bút toán và đối chiếu số liệu. Dữ liệu của báo cáo được lấy từ các dòng phát sinh của chứng từ kế toán.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: Excel (.xlsx). Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu phieu_ke_toan_tong_hop_template.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Báo cáo này được trích xuất từ chứng từ loại Bút toán.

*   Hệ thống duyệt qua các dòng của bút toán để tạo thành các dòng trong báo cáo.
*   Mỗi dòng của bút toán được chọn ra một dòng tương ứng trong báo cáo.
*   Báo cáo không có bộ lọc.

### Bảng cột

| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
|---|---|---|---|---|---|
| ID | id | `id` | Mã định danh dòng | Lấy giá trị ID của dòng | ID của dòng (`line.id`) |
| DIỄN GIẢI | name | `name` | Nội dung diễn giải | Lấy giá trị diễn giải của dòng | Diễn giải của dòng (`line.name`) |
| MÃ KH | partner_ref | `partner_ref` | Mã khách hàng | Lấy giá trị mã khách hàng của dòng | Mã khách hàng (`line.partner_id.ref`) |
| TÊN KH | partner_name | `partner_name` | Tên khách hàng | Lấy giá trị tên khách hàng của dòng | Tên khách hàng (`line.partner_id.name`) |
| VỤ VIỆC | analytic.construction_plan | `analytic.construction_plan` | Kế hoạch xây dựng | Kết nối các mã kế hoạch xây dựng và kế hoạch bộ phận bằng dấu gạch ngang | Kế hoạch xây dựng (`analytic.construction_plan`) |
| TK | account_code | `account_code` | Mã tài khoản | Lấy mã tài khoản của dòng | Mã tài khoản (`line.account_id.code`) |
| PHÁT SINH NỢ | debit | `debit` | Số tiền phát sinh nợ | Lấy giá trị phát sinh nợ của dòng | Phát sinh nợ (`line.debit`) |
| PHÁT SINH CÓ | credit | `credit` | Số tiền phát sinh có | Lấy giá trị phát sinh có của dòng | Phát sinh có (`line.credit`) |

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bao gồm các hàng tiêu đề và các ô gộp thông tin chung. Các thông tin hiển thị bao gồm:
- Tên báo cáo: PHIẾU KẾ TOÁN TỔNG HỢP.
- Ngày, tháng, năm.
- Các thông tin định danh khác như KẾ TOÁN TRƯỞNG, NGƯỜI LẬP và các khu vực ký tên (Ký, họ tên).

#### Phần thân
Phần thân báo cáo hiển thị danh sách các dòng dữ liệu từ chứng từ. Các dòng được sắp xếp theo thứ tự: Nhóm dòng, Số phát sinh Nợ giảm dần, Số phát sinh Có giảm dần.

Báo cáo hiển thị 8 cột dữ liệu:
1. ID
2. DIỄN GIẢI
3. MÃ KH
4. TÊN KH
5. VỤ VIỆC
6. TK
7. PHÁT SINH NỢ
8. PHÁT SINH CÓ

Các dòng dữ liệu bao gồm các thông tin sau:
- ID: Mã định danh dòng.
- DIỄN GIẢI: Nội dung diễn giải của dòng.
- MÃ KH: Mã tham chiếu của đối tác.
- TÊN KH: Tên của đối tác.
- VỤ VIỆC: Danh sách các mã kế hoạch xây dựng hoặc kế hoạch bộ phận.
- TK: Mã tài khoản.
- PHÁT SINH NỢ: Số tiền phát sinh Nợ.
- PHÁT SING CÓ: Số tiền phát sinh Có.

#### Phần cuối
Báo cáo hiển thị dòng TỔNG CỘNG.
Số tiền tổng được tính bằng cách chuyển đổi tổng các dòng phát sinh Nợ thành chuỗi văn bản theo đơn vị tiền tệ của chứng từ.

> **Lưu ý:** Các dòng dữ liệu được lấy từ danh sách dòng của chứng từ, loại trừ các dòng thuộc loại phần mục (line_section) và ghi chú (line_note).

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| id | - | `line.id or ''` | Số thứ tự của dòng bút toán. | Lấy giá trị từ trường line.id. | Số của dòng bút toán (line.id) | [Code] |
| DIỄN GIẢI / name | - | `line.name or ''` | Nội dung diễn giải của dòng bút toán. | Lấy giá trị từ trường line.name. | Diễn giải của dòng bút toán (line.name) | [Code] |
| MÃ KH / partner_ref | - | `line.partner_id.ref or ''` | Mã khách hàng tương ứng với dòng bút toán. | Lấy giá trị từ trường partner_ref của đối tác. | Mã khách hàng (line.partner_id.ref) | [Code] |
| TÊN KH / partner_name | - | `line.partner_id.name or ''` | Tên khách hàng tương ứng với dòng bút toán. | Lấy giá trị từ trường name của đối tác. | Tên khách hàng (line.partner_id.name) | [Code] |
| VỤ VIỆC / analytic.construction_plan | - | `' - '.join(filter(None, (line._get_analytic_accounts_by_keys_plan(['analytic.construction_plan']) or line._get_analytic_` | Cột cho biết các tài khoản phân tích cho công trình. | Lấy mã tài khoản phân tích từ kế hoạch xây dựng hoặc kế hoạch bộ phận. Kết nối các mã bằng dấu gạch ngang. | Các tài khoản phân tích cho công trình (analytic.construction_plan) | [Code] |
| TK / account_code | - | `line.account_id.code or ''` | Cột cho biết mã tài khoản. | Lấy mã tài khoản từ trường mã tài khoản (account_code). | Mã tài khoản (account_code) | [Code] |
| PHÁT SINH NỢ / debit | - | `line.debit or 0` | Cột cho biết số tiền phát sinh nợ. | Lấy số tiền từ trường phát sinh nợ (debit). | Số phát sinh nợ (debit) | [Code] |
| PHÁT SINH CÓ / credit | - | `line.credit or 0` | Cột cho biết số tiền phát sinh có. | Lấy số tiền từ trường phát sinh có (credit). | Số phát sinh có (credit) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Báo cáo này được sử dụng để in chứng từ kế toán tổng hợp.

#### Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

#### Bảng cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
|---|---|---|---|---|---|
| ID | id | `id` | Định danh dòng | Lấy ID của dòng | ID của dòng (`line.id`) |
| DIỄN GIẢI | name | `name` | Nội dung diễn giải | Lấy tên của dòng | Tên của dòng (`line.name`) |
| MÃ KH | partner_ref | `partner_ref` | Mã khách hàng | Lấy mã tham chiếu của đối tác | Mã tham chiếu của đối tác (`line.partner_id.ref`) |
| TÊN KH | partner_name | `partner_name` | Tên khách hàng | Lấy tên của đối tác | Tên của đối tác (`line.partner_id.name`) |
| VỤ VIỆC | analytic.construction_plan | `analytic.construction_plan` | Kế hoạch xây dựng | Kết hợp các mã kế hoạch xây dựng và kế hoạch bộ phận | Mã kế hoạch xây dựng (`line.account_id.code`) |
| TK | account_code | `account_code` | Mã tài khoản | Lấy mã tài khoản | Mã tài khoản (`line.account_id.code`) |
| PHÁT SINH NỢ | debit | `debit` | Số tiền phát sinh nợ | Lấy số tiền nợ | Số tiền nợ (`line.debit`) |
| PHÁT SINH CÓ | credit | `credit` | Số tiền phát sinh có | Lấy số tiền có | Số tiền có (`line.credit`) |

## 9. Ví dụ
| id | DIỄN GIẢI / name | MÃ KH / partner_ref | TÊN KH / partner_name | VỤ VIỆC / analytic.construction_plan | TK / account_code | PHÁT SINH NỢ / debit | PHÁT SINH CÓ / credit |
|---|---|---|---|---|---|---|---|
| 1 | Thu tiền khách hàng | KH001 | Công ty A | CP01 | 1111 | 100 | 0 |
| 2 | Doanh thu bán hàng | KH001 | Công ty A | CP01 | 5111 | 0 | 100 |
| 3 | Thuế GTGT đầu ra | KH001 | Công ty A | CP01 | 3331 | 0 | 10 |

Kiểm tra phép tính:
100 + 0 = 100

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột id lấy từ đâu?
Lấy giá trị từ trường line.id. Nguồn: Số của dòng bút toán. Xem mục 7.

#### Cột DIỄN GIẢI / name lấy từ đâu?
Lấy giá trị từ trường line.name. Nguồn: Diễn giải của dòng bút toán. Xem mục 7.

#### Cột MÃ KH / partner_ref lấy từ đâu?
Lấy giá trị từ trường partner_ref của đối tác. Nguồn: Mã khách hàng. Xem mục 7.

#### Cột TÊN KH / partner_name lấy từ đâu?
Lấy giá trị từ trường name của đối tác. Nguồn: Tên khách hàng. Xem mục 7.

#### Cột VỤ VIỆC / analytic.construction_plan lấy từ đâu?
Lấy mã tài khoản phân tích từ kế hoạch xây dựng hoặc kế hoạch bộ phận. Kết nối các mã bằng dấu gạch ngang. Nguồn: Các tài khoản phân tích cho công trình. Xem mục 7.

#### Vì sao báo cáo thiếu dòng?
Báo cáo in theo chứng từ đang chọn vì không có bộ lọc.

#### Vì sao báo cáo không có dòng tổng riêng?
Báo cáo này được sử dụng để in chứng từ kế toán tổng hợp và không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
