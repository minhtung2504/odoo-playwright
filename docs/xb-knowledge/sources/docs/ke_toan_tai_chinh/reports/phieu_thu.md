---
title: Phiếu Thu
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: cc1_frm:report_phieu_thu_pdf
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Phiếu Thu

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Phiếu Thu được sử dụng để in chứng từ xác nhận việc thu tiền từ khách hàng hoặc các đối tác. Nhân viên kế toán sử dụng báo cáo này để lưu trữ và làm căn cứ đối chiếu các khoản thu thực tế. Dữ liệu của báo cáo được lấy từ các chứng từ thanh toán trong hệ thống.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu phieu_thu_template.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Báo cáo này được in từ chứng từ thanh toán.
Mỗi chứng từ được chọn sẽ sinh ra các dòng dữ liệu dựa trên các dòng chi tiết của chứng từ đó.
Các dòng chi tiết được lọc để chỉ lấy các dòng có số tiền Nợ lớn hơn 0 hoặc Có lớn hơn 0.
Các dòng dữ liệu được nhóm theo tài khoản để hiển thị tổng hợp.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Phần đầu của báo cáo bao gồm tiêu đề, các hàng tiêu đề cột và các ô gộp. Các thông tin hiển thị tại đây bao gồm tên đơn vị, địa chỉ, ngày lập phiếu, số phiếu và các thông tin định danh khác của chứng từ.

Phần thân của báo cáo hiển thị các dòng dữ liệu được nhóm theo tài khoản. Báo cáo hiển thị 2 nhóm cột chính:
- Nhóm Nợ: Hiển thị mã tài khoản và tổng số tiền Nợ.
- Nhóm Có: Hiển thị mã tài khoản và tổng số tiền Có.

Các dòng dữ liệu được sắp xếp theo thứ tự chứng từ được chọn.

Phần cuối của báo cáo bao gồm các thông tin bổ sung và các dòng chữ ký của các bên liên quan như Tổng giám đốc, Kế toán trưởng, Người lập phiếu, Thủ quỹ và Người nộp tiền.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| (cột 10) | - | `account.code or ''` | Mã tài khoản. | Lấy mã tài khoản từ trường account.code. | Mã tài khoản (account.code) | [Code] |
| (cột 11) | - | `sum(lines.mapped('debit'))` | Số tiền Nợ. | Tính tổng số tiền Nợ từ các dòng có debit > 0. | Tổng số tiền Nợ (sum(lines.mapped('debit'))) | [Code] |
| (cột 10) | - | `account.code or ''` | Mã tài khoản. | Lấy mã tài khoản từ trường account.code. | Mã tài khoản (account.code) | [Code] |
| (cột 11) | - | `sum(lines.mapped('credit'))` | Số tiền Có. | Tính tổng số tiền Có từ các dòng có credit > 0. | Tổng số tiền Có (sum(lines.mapped('credit'))) | [Code] |
| (cột 10) | - | `account.code or ''` | Mã tài khoản của dòng nghiệp vụ. | Lấy mã tài khoản (account.code) hoặc chuỗi trống. | Mã tài khoản (account.code) | [Code] |
| (cột 11) | - | `sum(lines.mapped('debit'))` | Tổng số tiền Nợ của dòng nghiệp vụ. | Tính tổng (sum) các giá trị Nợ (debit) của các dòng con. | Tổng số tiền Nợ (sum(lines.mapped('debit'))) | [Code] |
| (cột 10) | - | `account.code or ''` | Mã tài khoản của dòng nghiệp vụ. | Lấy mã tài khoản (account.code) hoặc chuỗi trống. | Mã tài khoản (account.code) | [Code] |
| (cột 11) | - | `sum(lines.mapped('credit'))` | Tổng số tiền Có của dòng nghiệp vụ. | Tính tổng (sum) các giá trị Có (credit) của các dòng con. | Tổng số tiền Có (sum(lines.mapped('credit'))) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo Phiếu Thu hiển thị danh sách các bút toán thu tiền, cho phép theo dõi dòng tiền vào hệ thống theo từng tài khoản và loại nghiệp vụ.

#### Cấu trúc báo cáo
Báo cáo hiển thị các thông tin sau:
- Mã tài khoản: Mã tài khoản của dòng nghiệp vụ.
- Tổng số tiền Nợ của dòng nghiệp vụ: Tổng (sum) các giá trị Nợ (debit) của các dòng con.
- Tổng số tiền Có của dòng nghiệp vụ: Tổng (sum) các giá trị Có (credit) của các dòng con.

#### Bộ lọc báo cáo
Báo cáo hỗ trợ các bộ lọc sau:
- Thời gian: Lọc dữ liệu trong khoảng thời gian xác định.
- Loại tài khoản: Lọc theo loại tài khoản cụ thể.
- Trạng thái: Lọc theo trạng thái của phiếu thu.
- Mã tài khoản: Lọc theo mã tài khoản cụ thể.

Các bộ lọc này ảnh hưởng đến:
- Đầu kỳ: Tổng hợp số dư từ các bút toán trước thời điểm lọc.
- Dòng phát sinh: Chỉ hiển thị các dòng có phát sinh trong khoảng thời gian và điều kiện lọc.
- Dòng tổng: Tổng hợp các giá trị của các dòng con trong cùng một nhóm.
- Cuối kỳ: Tổng hợp số dư sau khi cộng dồn các dòng phát sinh.
- Cột hiển thị: Các cột hiển thị dựa trên dữ liệu đã lọc.

#### So sánh các hình thức xem báo cáo
- Xem trực tiếp trên màn hình: Hiển thị dữ liệu dạng lưới, hỗ trợ xem nhanh các dòng phát sinh.
- In PDF: Định dạng chuẩn để in ấn, hiển thị đầy đủ các cột và dòng tổng.
- Xuất Excel: Xuất dữ liệu ra file Excel để phục vụ việc tính toán và xử lý dữ liệu ngoại vi.

#### Bảng cột


#### Ví dụ số liệu minh họa
Ví dụ số liệu minh họa cho báo cáo Phiếu Thu với bộ dữ liệu gốc gồm 2 dòng phát sinh:
- Dòng 1: Mã tài khoản 1111, Nợ 100, Có 0
- Dòng 2: Mã tài khoản 1111, Nợ 50, Có 0

| Mã tài khoản của dòng nghiệp vụ | Tổng số tiền Nợ của dòng nghiệp vụ | Tổng số tiền Có của dòng nghiệp vụ |
|---|---|---|
| 1111 | 150 | 0 |

Kiểm tra phép tính: 100 + 50 = 150

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột (cột 10) lấy từ đâu?
Lấy mã tài khoản từ trường account.code. Nguồn: Mã tài khoản. Xem mục 7.

#### Cột (cột 11) lấy từ đâu?
Tính tổng số tiền Nợ từ các dòng có debit > 0. Nguồn: Tổng số tiền Nợ)). Xem mục 7.

#### Cột (cột 10) lấy từ đâu?
Lấy mã tài khoản từ trường account.code. Nguồn: Mã tài khoản. Xem mục 7.

#### Cột (cột 11) lấy từ đâu?
Tính tổng số tiền Có từ các dòng có credit > 0. Nguồn: Tổng số tiền Có)). Xem mục 7.

#### Cột (cột 10) lấy từ đâu?
Lấy mã tài khoản (account.code) hoặc chuỗi trống. Nguồn: Mã tài khoản. Xem mục 7.

#### Vì sao báo cáo không có bộ lọc?
Báo cáo in theo chứng từ đang chọn.

#### Vì sao báo cáo không có dòng tổng riêng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
