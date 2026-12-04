---
title: Phiếu Thu
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: cc1_frm:report_phieu_thu_pdf
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Phiếu Thu

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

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
Phần đầu của báo cáo bao gồm tiêu đề, các hàng tiêu đề cột và các ô gộp. Các thông tin hiển thị bao gồm tên đơn vị, địa chỉ, ngày lập phiếu, số phiếu và các thông tin định danh khác.

Phần thân của báo cáo hiển thị các dòng dữ liệu được nhóm theo tài khoản. Báo cáo hiển thị 2 cột cho mỗi nhóm:
- Nhóm Nợ: Hiển thị mã tài khoản và tổng số phát sinh bên Nợ.
- Nhóm Có: Hiển thị mã tài khoản và tổng số phát sinh bên Có.

Thứ tự các dòng trong báo cáo được sắp xếp theo thứ tự chứng từ được chọn.

Phần cuối của báo cáo bao gồm các thông tin về người lập phiếu, thủ quỹ, người nộp tiền và các chữ ký xác nhận của Tổng giám đốc, Kế toán trưởng.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| (cột 10) | - | `account.code or ''` | Mã tài khoản. | Lấy từ trường mã tài khoản (account.code). | Mã tài khoản (account.code) | [Code] |
| (cột 11) | - | `sum(lines.mapped('debit'))` | [?] | Tính tổng các dòng có giá trị Nợ lớn hơn 0. | Tổng số tiền Nợ (sum(lines.mapped('debit'))) | [Code] |
| (cột 10) | - | `account.code or ''` | [?] | Lấy từ trường mã tài khoản (account.code). | Mã tài khoản (account.code) | [Code] |
| (cột 11) | - | `sum(lines.mapped('credit'))` | Tổng số tiền nhận | Tính tổng của trường Số tiền nhận từ các dòng trong phiếu thanh toán. | Tổng số tiền nhận (cột 11) dựa trên tổng các dòng (lines.mapped('credit')) | [Code] |
| (cột 10) | - | `account.code or ''` | Mã tài khoản của dòng nghiệp vụ. | Lấy từ trường mã tài khoản (account.code). | Mã tài khoản (account.code) | [Code] |
| (cột 11) | - | `sum(lines.mapped('debit'))` | Tổng số tiền nợ của dòng nghiệp vụ. | Tính tổng (sum) các giá trị nợ (debit) của các dòng thuộc cùng một tài khoản. | Tổng số tiền nợ (sum(lines.mapped('debit'))) | [Code] |
| (cột 10) | - | `account.code or ''` | Mã tài khoản của dòng nghiệp vụ. | Lấy từ trường mã tài khoản (account.code). | Mã tài khoản (account.code) | [Code] |
| (cột 11) | - | `sum(lines.mapped('credit'))` | Tổng số tiền có của dòng nghiệp vụ. | Tính tổng (sum) các giá trị có (credit) của các dòng thuộc cùng một tài khoản. | Tổng số tiền có (sum(lines.mapped('credit'))) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo Phiếu Thu hiển thị danh sách các dòng nghiệp vụ phát sinh trong phiếu thanh toán. Hệ thống cho phép xem trực tiếp trên màn hình, xuất file PDF và xuất file Excel.

#### Các bộ lọc và ảnh hưởng
Hệ thống cung cấp các bộ lọc để giới hạn dữ liệu hiển thị:
- Khoảng thời gian: Lọc các dòng phát sinh trong khoảng thời gian chọn.
- Trạng thái: Lọc theo trạng thái của phiếu thanh toán.
- Loại tài khoản: Lọc theo loại tài khoản liên quan.
- Mã tài khoản: Lọc theo mã tài khoản cụ thể.

Các bộ lọc này ảnh hưởng đến:
- Đầu kỳ: Không ảnh hưởng.
- Dòng phát sinh: Chỉ hiển thị các dòng nằm trong điều kiện lọc.
- Dòng tổng: Chỉ hiển thị các dòng tổng thuộc các dòng phát sinh thỏa mãn điều kiện lọc.
- Cuối kỳ: Không ảnh hưởng.
- Cột hiển thị: Không thay đổi.

#### So sánh các hình thức xuất báo cáo
- Xem trực tiếp trên màn hình: Hiển thị đầy đủ các cột và dòng dữ liệu theo điều kiện lọc.
- In PDF: Hiển thị các cột và dòng dữ liệu tương tự màn hình, định dạng số âm và các ký hiệu tiền tệ theo cấu hình hệ thống.
- Xuất Excel: Hiển thị các cột và dòng dữ liệu tương tự màn hình, định dạng số âm và các ký hiệu tiền tệ theo cấu hình hệ thống.

#### Bảng cột


#### Ví dụ
Ví dụ số liệu minh họa cho báo cáo Phiếu Thu.

| (cột 10) | (cột 11) | (cột 10) | (cột 11) | (cột 10) | (cột 11) | (cột 10) | (cột 11) |
|---|---|---|---|---|---|---|---|
| 111 | 100 | 222 | 200 | 333 | 300 | 444 | 400 |

Kiểm tra phép tính:
100 + 200 = 300
400 = 400

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột (cột 10) lấy từ đâu?
Lấy từ trường mã tài khoản (account.code). Nguồn: Mã tài khoản. Xem mục 7.

#### Cột (cột 11) lấy từ đâu?
Tính tổng các dòng có giá trị Nợ lớn hơn 0. Nguồn: Tổng số tiền Nợ)). Xem mục 7.

#### Cột (cột 10) lấy từ đâu?
Lấy từ trường mã tài khoản (account.code). Nguồn: Mã tài khoản. Xem mục 7.

#### Cột (cột 11) lấy từ đâu?
Tính tổng của trường Số tiền nhận từ các dòng trong phiếu thanh toán. Nguồn: Tổng số tiền nhận (cột 11) dựa trên tổng các dòng). Xem mục 7.

#### Cột (cột 10) lấy từ đâu?
Lấy từ trường mã tài khoản (account.code). Nguồn: Mã tài khoản. Xem mục 7.

#### Vì sao báo cáo không có bộ lọc?
Báo cáo in theo chứng từ đang chọn.

#### Vì sao báo cáo không có dòng tổng riêng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
