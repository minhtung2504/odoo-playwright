---
title: Chứng từ kế toán_mẫu mới (PDF)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: cc1_frm:report_chung_tu_ke_toan_pdf
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Chứng từ kế toán_mẫu mới (PDF)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Chứng từ kế toán_mẫu mới (PDF) được sử dụng để in mẫu chứng từ kế toán chuẩn hóa cho các nghiệp vụ tài chính. Nhân viên kế toán sử dụng báo cáo này để trích xuất dữ liệu từ các bút toán đã ghi nhận trong hệ thống. Báo cáo lấy số liệu từ các dòng chi tiết của chứng từ kế toán.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu chung_tu_ke_toan_template.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
*   In từ chứng từ kế toán.
*   Vòng lặp sinh dòng từ các dòng chi tiết của chứng từ kế toán.
*   Dòng con được lọc theo điều kiện có giá trị nợ hoặc có giá trị có.
*   Dòng con được lọc theo điều kiện có giá trị tổng nợ hoặc có giá trị tổng có.

Bảng cột

| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
|---|---|---|---|---|---|
| STT | STT | `str(index + 1)` | Số thứ tự | Số thứ tự của dòng trong vòng lặp | Số thứ tự (`index`) |
| Diễn giải | Diễn giải | `line.name` | Nội dung diễn giải | Lấy từ trường tên của dòng | Tên của dòng (`line.name`) |
| Tài khoản | Tài khoản | `line.account_id.code` | Mã tài khoản | Lấy từ mã tài khoản của dòng | Mã tài khoản (`line.account_id.code`) |
| Phát sinh nợ | Phát sinh nợ | `line.debit` | Số tiền phát sinh nợ | Lấy từ trường nợ của dòng, định dạng theo ngôn ngữ nếu có giá trị | Số phát sinh nợ (`line.debit`) |
| Phát sinh có | Phát sinh có | `line.credit` | Số tiền phát sinh có | Lấy từ trường có của dòng, định dạng theo ngôn ngữ nếu có giá trị | Số phát sinh có (`line.credit`) |
| Cộng (không hiện) | Cộng | `sum(line.debit)` | Tổng cộng nợ | Tổng các giá trị nợ của các dòng chi tiết | Tổng nợ (`sum(line.debit)`) |
| Cộng (không hiện) | Cộng | `sum(line.credit)` | Tổng cộng có | Tổng các giá trị có của các dòng chi tiết | Tổng có (`sum(line.credit)`) |

So sánh các cách xuất

*   Xem trực tiếp trên màn hình: Hiển thị nội dung dựa trên các biểu thức tại các vị trí tương ứng trong mẫu.
*   In PDF: Hiển thị nội dung theo mẫu in đã định nghĩa, bao gồm các thông tin về đơn vị, địa chỉ, tên khách hàng và các dòng chi tiết của chứng từ.
*   Xuất Excel: Chưa xác định [?].

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị tiêu đề CHỨNG TỪ KẾ TOÁN và các hàng tiêu đề cột bao gồm: STT, Diễn giải, Tài khoản, Phát sinh nợ, Phát sinh có. Các ô gộp được sử dụng cho các thông tin như Người lập, Kế toán trưởng và các khu vực (Ký, họ tên).

#### Phần thân
Phần thân báo cáo hiển thị danh sách các dòng dữ liệu từ chứng từ. Các dòng được sắp xếp theo thứ tự chứng từ được chọn. Mỗi dòng bao gồm 5 cột:
1. STT
2. Diễn giải
3. Tài khoản
4. Phát sinh nợ
5. Phát sinh có

#### Phần cuối
Báo cáo hiển thị dòng Cộng để tổng hợp giá trị của các cột Phát sinh nợ và Phát sinh có.

> **Lưu ý:** Hệ thống hiển thị thông tin đối tác từ các dòng chi tiết của chứng từ. Nếu một dòng chi tiết có nhiều đối tác hoặc không có đối tác nào, trường thông tin đối tác sẽ để trống.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| STT | - | `str(index + 1)` | Số thứ tự của dòng dữ liệu. | Lấy giá trị index cộng 1. | Số thứ tự (str(index + 1)) | [Code] |
| Diễn giải | - | `line.name or ''` | Nội dung diễn giải của dòng dữ liệu. | Lấy giá trị từ trường Diễn giải (line.name). | Diễn giải (line.name) | [Code] |
| Tài khoản | - | `line.account_id.code or ''` | Mã tài khoản kế toán. | Lấy giá trị từ trường Mã tài khoản (line.account_id.code). | Tài khoản (line.account_id.code) | [Code] |
| Phát sinh nợ | - | `data['_tools_'].formatLang(line.debit or 0,0) if line.debit else ''` | Số tiền phát sinh nợ. | Lấy giá trị từ trường Phát sinh nợ (line.debit) nếu có giá trị, nếu không thì để trống. | Phát sinh nợ (line.debit) | [Code] |
| Phát sinh có | - | `data['_tools_'].formatLang(line.credit or 0, 0) if line.credit else ''` | Số tiền phát sinh có của từng dòng bút toán. | Lấy giá trị từ trường Phát sinh có (line.credit) nếu có giá trị, nếu không thì hiển thị rỗng. | Số phát sinh có của dòng bút toán (line.credit) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Báo cáo in không có dòng tổng riêng.

## 9. Ví dụ
Mức tin cậy: [Code]

### Chứng từ kế toán_mẫu mới (PDF)

Báo cáo này hiển thị danh sách các dòng bút toán trong chứng từ kế toán với các thông tin về diễn giải, tài khoản và số tiền phát sinh nợ, phát sinh có.

#### Cấu trúc báo cáo

Báo cáo hiển thị các cột sau:



#### So sánh các hình thức hiển thị

Báo cáo này có sự khác biệt giữa các hình thức hiển thị như sau:
- Xem trực tiếp trên màn hình: Hiển thị dữ liệu trực tiếp từ hệ thống.
- In PDF: Hiển thị định dạng chuẩn cho chứng từ kế toán.
- Xuất Excel: Hiển thị dữ liệu dạng bảng để phục vụ tính toán.

#### Ví dụ số liệu minh họa

Ví dụ số liệu minh họa cho báo cáo:

| STT | Diễn giải | Tài khoản | Phát sinh nợ | Phát sinh có |
|---|---|---|---|---|
| 1 | Thu tiền khách hàng | 1121 | 100.000 | - |
| 2 | Doanh thu bán hàng | 5111 | - | 100.000 |
| 3 | Thuế GTGT đầu ra | 3331 | - | 10.000 |

Kiểm tra phép tính: 100.000 (Phát sinh có dòng 2) = 100.000 (Phát sinh nợ dòng 1).

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột STT lấy từ đâu?
Lấy giá trị index cộng 1. Nguồn: Số thứ tự (str(index + 1)). Xem mục 7.

#### Cột Diễn giải lấy từ đâu?
Lấy giá trị từ trường Diễn giải (line.name). Nguồn: Diễn giải. Xem mục 7.

#### Cột Tài khoản lấy từ đâu?
Lấy giá trị từ trường Mã tài khoản (line.account_id.code). Nguồn: Tài khoản. Xem mục 7.

#### Cột Phát sinh nợ lấy từ đâu?
Lấy giá trị từ trường Phát sinh nợ (line.debit) nếu có giá trị, nếu không thì để trống. Nguồn: Phát sinh nợ. Xem mục 7.

#### Cột Phát sinh có lấy từ đâu?
Lấy giá trị từ trường Phát sinh có (line.credit) nếu có giá trị, nếu không thì hiển thị rỗng. Nguồn: Số phát sinh có của dòng bút toán. Xem mục 7.

#### Cần lưu ý gì khi dùng báo cáo này (HT-KT-268)?
Mẫu in đọc thẳng giá trị trên danh sách có thể gồm nhiều bản ghi (2 ô). Chứng từ có từ 2 bản ghi con trở lên (ví dụ nhiều nhân viên, nhiều dòng) thì in bị lỗi; không có bản ghi con thì ô để trống. Xem mục 13.

#### Vì sao báo cáo thiếu dòng tổng?
Báo cáo in không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
| Mã | Phát hiện | Ảnh hưởng | Mức | Mức tin cậy |
|---|---|---|---|---|
| HT-KT-268 | Mẫu in đọc thẳng giá trị trên danh sách có thể gồm nhiều bản ghi (2 ô) | Chứng từ có từ 2 bản ghi con trở lên (ví dụ nhiều nhân viên, nhiều dòng) thì in bị lỗi; không có bản ghi con thì ô để trống | Cao | [Code] |

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
