---
title: Chứng từ kế toán_mẫu mới (XLSX)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: cc1_frm:report_chung_tu_ke_toan_xlsx
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Chứng từ kế toán_mẫu mới (XLSX)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Chứng từ kế toán_mẫu mới (XLSX) được sử dụng để trích xuất dữ liệu chi tiết của các bút toán kế toán ra định dạng Excel. Nhân viên kế toán sử dụng báo cáo này để phục vụ việc lưu trữ, đối chiếu và báo cáo định kỳ. Báo cáo lấy số liệu từ các dòng chi tiết của chứng từ kế toán.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: Excel (.xlsx). Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu chung_tu_ke_toan_template.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
*   In từ chứng từ kế toán.
*   Vòng lặp sinh dòng từ danh sách các dòng của chứng từ.
*   Dòng con được lọc theo điều kiện có giá trị phát sinh nợ hoặc phát sinh có.

Bảng cột theo vòng lặp

| Cột | Tiêu đề | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
|---|---|---|---|---|---|
| 1 | STT | `str(index + 1)` | Số thứ tự | Lấy chỉ số của dòng trong vòng lặp cộng thêm 1 | Số thứ tự của dòng (`index`) |
| 2 | Diễn giải | `line.name` | Nội dung diễn giải | Lấy tên của dòng | Tên dòng (`line.name`) |
| 3 | Tài khoản | `line.account_id.code` | Mã tài khoản | Lấy mã của tài khoản liên quan đến dòng | Mã tài khoản (`line.account_id.code`) |
| 4 | Phát sinh nợ | `line.debit` | Số tiền nợ | Lấy giá trị nợ nếu có | Số tiền nợ (`line.debit`) |
| 5 | Phát sinh có | `line.credit` | Số tiền có | Lấy giá trị có nếu có | Số tiền có (`line.credit`) |

Các thông tin khác trên báo cáo

*   Tên công ty: Hiển thị tên công ty viết hoa.
*   Địa chỉ: Hiển thị địa chỉ liên hệ của đối tác.
*   Thông tin đối tác: Hiển thị tên đối tác.
*   Số chứng từ: Hiển thị số chứng từ.
*   Ngày chứng từ: Hiển thị ngày lập chứng từ theo định dạng ngày/tháng/năm.
*   Tổng cộng:
    *   Cột Phát sinh nợ: Tổng các dòng phát sinh nợ.
    *   Cột Phát sinh có: Tổng các dòng phát sinh có.
*   Số tiền bằng chữ: Hiển thị tổng số tiền bằng chữ dựa trên loại tiền tệ của chứng từ.
*   Người lập: Hiển thị người lập.
*   Kế toán trưởng: Hiển thị kế toán trưởng.
*   Chữ ký: Các vị trí ký tên và họ tên.

> **Lưu ý:** Trường hợp đối tác có nhiều bản ghi trong danh sách dòng hoặc danh sách dòng hóa đơn, hệ thống sẽ không hiển thị thông tin nếu có từ 2 bản ghi trở lên và để trống nếu không có bản ghi nào.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Phần đầu của báo cáo bao gồm các hàng tiêu đề và các ô gộp thông tin cơ bản như tên công ty, địa chỉ liên hệ, tên đối tác, tên chứng từ và ngày chứng từ.

Phần thân của báo cáo hiển thị các dòng chi tiết từ danh sách dòng của chứng từ. Báo cáo hiển thị 5 cột dữ liệu cho mỗi dòng: STT, Diễn giải, Tài khoản, Phát sinh nợ và Phát sinh có. Thứ tự các dòng được sắp xếp theo thứ tự chứng từ được chọn.

Phần cuối của báo cáo bao gồm dòng tổng cộng cho các cột Phát sinh nợ và Phát sinh có, cùng với các thông tin về người lập, kế toán trưởng và phần ký tên.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| STT | - | `str(index + 1)` | Số thứ tự của dòng dữ liệu. | Lấy giá trị index cộng 1. | Số thứ tự (str(index + 1)) | [Code] |
| Diễn giải | - | `line.name or ''` | Nội dung diễn giải của dòng dữ liệu. | Lấy giá trị từ trường tên dòng. | Diễn giải (line.name or '') | [Code] |
| Tài khoản | - | `line.account_id.code or ''` | Mã tài khoản kế toán. | Lấy giá trị từ mã tài khoản. | Tài khoản (line.account_id.code or '') | [Code] |
| Phát sinh nợ | - | `data['_tools_'].formatLang(line.debit or 0,0) if line.debit else ''` | Số tiền phát sinh nợ. | Lấy giá trị từ trường phát sinh nợ nếu có. | Phát sinh nợ (data['_tools_'].formatLang(line.debit or 0,0) if line.debit else '') | [Code] |
| Phát sinh có | - | `data['_tools_'].formatLang(line.credit or 0, 0) if line.credit else ''` | Số tiền phát sinh có của từng dòng bút toán. | Lấy giá trị từ trường credit của dòng bút toán. Nếu có giá trị thì định dạng theo ngôn ngữ hệ thống. | Số phát sinh có của dòng bút toán (line.credit) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Chứng từ kế toán_mẫu mới (XLSX) là báo cáo dùng để in chứng từ kế toán dưới định dạng tệp Excel.

#### Bảng cột


#### Ví dụ
Ví dụ số liệu minh họa cho báo cáo.

| STT | Diễn giải | Tài khoản | Phát sinh nợ | Phát sinh có |
|---|---|---|---|---|
| 1 | Thu tiền khách hàng | 1121 | 10,000,000 | - |
| 2 | Doanh thu bán hàng | 5111 | - | 10,000,000 |
| 3 | Thuế GTGT đầu ra | 3331 | - | 500,000 |

Kiểm tra phép tính: 10,000,000 + 500,000 = 10,500,000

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
Lấy giá trị từ trường tên dòng. Nguồn: Diễn giải. Xem mục 7.

#### Cột Tài khoản lấy từ đâu?
Lấy giá trị từ mã tài khoản. Nguồn: Tài khoản. Xem mục 7.

#### Cột Phát sinh nợ lấy từ đâu?
Lấy giá trị từ trường phát sinh nợ nếu có. Nguồn: Phát sinh nợ if line.debit else ''). Xem mục 7.

#### Cột Phát sinh có lấy từ đâu?
Lấy giá trị từ trường credit của dòng bút toán. Nếu có giá trị thì định dạng theo ngôn ngữ hệ thống. Nguồn: Số phát sinh có của dòng bút toán. Xem mục 7.

#### Cần lưu ý gì khi dùng báo cáo này (HT-KT-269)?
Mẫu in đọc thẳng giá trị trên danh sách có thể gồm nhiều bản ghi (2 ô). Chứng từ có từ 2 bản ghi con trở lên (ví dụ nhiều nhân viên, nhiều dòng) thì in bị lỗi; không có bản ghi con thì ô để trống. Xem mục 13.

#### Vì sao báo cáo không có dòng tổng?
Báo cáo không có dòng tổng riêng.

#### Vì sao báo cáo thiếu dòng tổng?
Báo cáo in theo chứng từ đang chọn và không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
| Mã | Phát hiện | Ảnh hưởng | Mức | Mức tin cậy |
|---|---|---|---|---|
| HT-KT-269 | Mẫu in đọc thẳng giá trị trên danh sách có thể gồm nhiều bản ghi (2 ô) | Chứng từ có từ 2 bản ghi con trở lên (ví dụ nhiều nhân viên, nhiều dòng) thì in bị lỗi; không có bản ghi con thì ô để trống | Cao | [Code] |

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
