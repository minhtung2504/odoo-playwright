---
title: Chứng từ kế toán_mẫu mới (XLSX)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: cc1_frm:report_chung_tu_ke_toan_xlsx
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Chứng từ kế toán_mẫu mới (XLSX)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Chứng từ kế toán_mẫu mới (XLSX) được sử dụng để xuất dữ liệu chi tiết của các bút toán kế toán ra định dạng Excel. Nhân viên kế toán sử dụng báo cáo này để kiểm tra và đối chiếu các dòng định khoản phát sinh trên chứng từ. Báo cáo lấy dữ liệu từ các dòng chi tiết của chứng từ kế toán.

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
*   Dòng con được lọc theo điều kiện nếu có giá trị phát sinh nợ hoặc phát sinh có.

#### Bảng cột theo vòng lặp
| Cột | Tiêu đề | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
|---|---|---|---|---|---|
| 1 | STT | `str(index + 1)` | Số thứ tự | Lấy chỉ số vòng lặp cộng 1 | Số của dòng (`index`) |
| 2 | Diễn giải | `line.name` | Nội dung diễn giải | Lấy tên của dòng | Tên của dòng (`line.name`) |
| 3 | Tài khoản | `line.account_id.code` | Mã tài khoản | Lấy mã của tài khoản | Mã tài khoản (`line.account_id.code`) |
| 4 | Phát sinh nợ | `line.debit` | Số tiền phát sinh nợ | Lấy giá trị nợ nếu có | Số phát sinh nợ (`line.debit`) |
| 5 | Phát sinh có | `line.credit` | Số tiền phát sinh có | Lấy giá trị có nếu có | Số phát sinh có (`line.credit`) |

#### Các thông tin khác trên báo cáo
*   Tên báo cáo: [Tên chứng từ] Chứng từ kế toán.
*   Thông tin đơn vị: Tên đơn vị và địa chỉ liên hệ của đối tác.
*   Thông tin chứng từ: Tên chứng từ, ngày chứng từ, đối tác liên quan.
*   Tổng cộng: Tổng phát sinh nợ, tổng phát sinh có và tổng số tiền bằng chữ.
*   Thông tin người ký: Người lập, Kế toán trưởng và các vị trí ký tên.

#### So sánh các cách xuất
*   Xem trực tiếp trên màn hình: Không hỗ trợ xem trực tiếp trên màn hình cho loại báo cáo này.
*   In PDF: Không hỗ trợ in PDF cho loại báo cáo này.
*   Xuất Excel: Báo cáo được xuất dưới định dạng XLSX. Các giá trị số được định dạng theo quy chuẩn của hệ thống. Các dòng chỉ hiển thị khi có giá trị phát sinh nợ hoặc phát sinh có.

> **Lưu ý:** Hệ thống sẽ báo lỗi nếu một dòng trong chứng từ có nhiều đối tác liên quan hoặc các dòng hóa đơn có nhiều đối tác liên quan. Trong trường hợp này, giá trị sẽ được hiển thị là rỗng.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bao gồm các hàng tiêu đề và các ô gộp thông tin chung. Các thông tin hiển thị bao gồm:
- Tên công ty (viết hoa).
- Địa chỉ liên hệ của đối tác.
- Tên đối tác hoặc tên của dòng sản phẩm đầu tiên.
- Tên chứng từ.
- Địa chỉ liên hệ của đối tác (lặp lại) và ngày lập chứng từ.

#### Phần thân
Phần thân báo cáo hiển thị danh sách các dòng chi tiết của chứng từ.
- Số lượng cột: 5 cột.
- Các cột bao gồm: STT, Diễn giải, Tài khoản, Phát sinh nợ, Phát sinh có.
- Thứ tự dòng hiển thị theo thứ tự chứng từ được chọn.

#### Phần cuối
Báo cáo bao gồm các dòng tổng và thông tin ký duyệt:
- Dòng tổng: Hiển thị tổng cộng của cột Phát sinh nợ và Phát sinh có.
- Thông tin người lập và Kế toán trưởng kèm các ô ký tên.

> **Lưu ý:** Trong trường hợp một dòng chi tiết có nhiều bản ghi đối tác hoặc nhiều bản ghi dòng sản phẩm, hệ thống sẽ không hiển thị dữ liệu (rỗng) để tránh lỗi hiển thị đơn lẻ.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| STT | - | `str(index + 1)` | Số thứ tự của dòng dữ liệu. | Lấy giá trị từ chỉ số (index) cộng thêm 1. | Số thứ tự (str(index + 1)) | [Code] |
| Diễn giải | - | `line.name or ''` | Nội dung diễn giải cho từng dòng. | Lấy giá trị từ trường Diễn giải (line.name). Nếu rỗng thì để trống. | Diễn giải (line.name) | [Code] |
| Tài khoản | - | `line.account_id.code or ''` | Mã tài khoản kế toán. | Lấy giá trị từ mã tài khoản (line.account_id.code). Nếu rỗng thì để trống. | Tài khoản (line.account__id.code) | [Code] |
| Phát sinh nợ | - | `data['_tools_'].formatLang(line.debit or 0,0) if line.debit else ''` | Số tiền phát sinh nợ. | Lấy giá trị từ trường Phát sinh nợ (line.debit) nếu có giá trị. Nếu không có thì để trống. | Phát sinh nợ (line.debit) | [Code] |
| Phát sinh có | - | `data['_tools_'].formatLang(line.credit or 0, 0) if line.credit else ''` | Số tiền phát sinh có của từng dòng bút toán. | Lấy giá trị từ trường credit (line.credit) và định dạng theo ngôn ngữ nếu có giá trị. | Số phát sinh có của dòng bút toán (line.credit) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Mức tin cậy: [Code]

### Chứng từ kế toán_mẫu mới (XLSX)

Báo cáo này cho phép xuất dữ liệu chứng từ kế toán ra định dạng Excel với mẫu mới.

#### Bộ lọc báo cáo
*   Đầu kỳ: Chưa xác định [?]
*   Dòng phát sinh: Chưa xác định [?]
*   Dòng tổng: Chưa xác định [?]
*   Cuối kỳ: Chưa xác định [?]
*   Cột hiển thị: Chưa xác định [?]

#### Bảng cột


#### Ví dụ
Ví dụ số liệu minh họa cho báo cáo:

| STT | Diễn giải | Tài khoản | Phát sinh nợ | Phát sinh có |
|---|---|---|---|---|
| 1 | Thu tiền khách hàng | 1121 | 1000000 | - |
| 2 | Doanh thu bán hàng | 5111 | - | 1000000 |

Phép tính kiểm tra: 1000000 (Phát sinh nợ) = 1000000 (Phát sinh có)

#### So sánh cách xuất
*   Xem trực tiếp trên màn hình: Hiển thị các cột và dữ liệu theo cấu hình mặc định của hệ thống.
*   In PDF: Hiển thị dữ liệu theo định dạng trang giấy, các cột và hàng được căn chỉnh để phù hợp với khổ giấy.
*   Xuất Excel: Xuất dữ liệu ra file Excel với mẫu mới. Các giá trị số âm và định dạng tiền tệ được giữ nguyên theo cấu hình hệ thống.

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột STT lấy từ đâu?
Lấy giá trị từ chỉ số (index) cộng thêm 1. Nguồn: Số thứ tự (str(index + 1)). Xem mục 7.

#### Cột Diễn giải lấy từ đâu?
Lấy giá trị từ trường Diễn giải (line.name). Nếu rỗng thì để trống. Nguồn: Diễn giải. Xem mục 7.

#### Cột Tài khoản lấy từ đâu?
Lấy giá trị từ mã tài khoản (line.account_id.code). Nếu rỗng thì để trống. Nguồn: Tài khoản. Xem mục 7.

#### Cột Phát sinh nợ lấy từ đâu?
Lấy giá trị từ trường Phát sinh nợ (line.debit) nếu có giá trị. Nếu không có thì để trống. Nguồn: Phát sinh nợ. Xem mục 7.

#### Cột Phát sinh có lấy từ đâu?
Lấy giá trị từ trường credit (line.credit) và định dạng theo ngôn ngữ nếu có giá trị. Nguồn: Số phát sinh có của dòng bút toán. Xem mục 7.

#### Cần lưu ý gì khi dùng báo cáo này (HT-?)?
Mẫu in đọc thẳng giá trị trên danh sách có thể gồm nhiều bản ghi (2 ô). Chứng từ có từ 2 bản ghi con trở lên (ví dụ nhiều nhân viên, nhiều dòng) thì in bị lỗi; không có bản ghi con thì ô để trống. Xem mục 13.

#### Vì sao báo cáo không có dòng tổng riêng?
Báo cáo không có dòng tổng riêng. Dòng tổng và số dư được tính toán dựa trên các chứng từ đang chọn.

#### Vì sao báo cáo thiếu dòng tổng?
Báo cáo in theo chứng từ đang chọn và không có bộ lọc.

## 13. Đánh giá hiện trạng
| Mã | Phát hiện | Ảnh hưởng | Mức | Mức tin cậy |
|---|---|---|---|---|
| HT-? | Mẫu in đọc thẳng giá trị trên danh sách có thể gồm nhiều bản ghi (2 ô) | Chứng từ có từ 2 bản ghi con trở lên (ví dụ nhiều nhân viên, nhiều dòng) thì in bị lỗi; không có bản ghi con thì ô để trống | Cao | [Code] |

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
