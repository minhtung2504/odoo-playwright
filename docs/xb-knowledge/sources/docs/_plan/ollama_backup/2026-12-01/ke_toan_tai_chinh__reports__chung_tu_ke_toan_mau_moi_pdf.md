---
title: Chứng từ kế toán_mẫu mới (PDF)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: cc1_frm:report_chung_tu_ke_toan_pdf
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Chứng từ kế toán_mẫu mới (PDF)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Chứng từ kế toán_mẫu mới (PDF) được sử dụng để in mẫu chứng từ kế toán chuẩn hóa theo quy định của đơn vị. Nhân viên kế toán sử dụng báo cáo này để xuất file PDF phục vụ việc lưu trữ và gửi cho các bên liên quan. Dữ liệu của báo cáo được lấy từ các dòng chi tiết của chứng từ kế toán.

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
*   Vòng lặp sinh dòng từ danh sách các dòng của chứng từ kế toán.
*   Dòng con được lọc theo điều kiện nếu có số tiền phát sinh nợ hoặc số tiền phát sinh có.
*   Dòng con được lọc theo điều kiện nếu có tổng số tiền phát sinh nợ hoặc tổng số tiền phát sinh có.

Bảng cột

| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
|---|---|---|---|---|---|
| STT | STT | `str(index + 1)` | Số thứ tự | Số thứ tự của dòng trong danh sách | Số thứ tự (`index`) |
| Diễn giải | Diễn giải | `line.name` | Nội dung diễn giải | Lấy từ trường Diễn giải của dòng | Diễn giải (`line.name`) |
| Tài khoản | Tài khoản | `line.account_id.code` | Mã tài khoản | Lấy từ trường Mã tài khoản của dòng | Mã tài khoản (`line.account_id.code`) |
| Phát sinh nợ | Phát sinh nợ | `line.debit` | Số tiền phát sinh nợ | Lấy từ trường Phát sinh nợ của dòng | Phát sinh nợ (`line.debit`) |
| Phát sinh có | Phát sinh có | `line.credit` | Số tiền phát sinh có | Lấy từ trường Phát sinh có của dòng | Phát sinh có (`line.credit`) |
| Cộng | Cộng | `sum(line.debit)` | Tổng phát sinh nợ | Tổng các dòng phát sinh nợ | Tổng phát sinh nợ (`sum(line.debit)`) |
| Cộng | Cộng | `sum(line.credit)` | Tổng phát sinh có | Tổng các dòng phát sinh có | Tổng phát sinh có (`sum(line.credit)`) |
| Người lập | Người lập | - | Người lập chứng từ | Chưa xác định [?] | - |
| Kế toán trưởng | Kế toán trưởng | - | Kế toán trưởng | Chưa xác định [?] | - |
| (Ký, họ tên) | (Ký, họ tên) | - | Chữ ký người lập | Chưa xác định [?] | - |
| (Ký, họ tên) | (Ký, họ tên) | - | Chữ ký kế toán trưởng | Chưa xác định [?] | - |

Cách xuất

*   In PDF: Hiển thị đầy đủ các cột và nội dung theo mẫu in đã định nghĩa.
*   Xuất Excel: Hiển thị các cột và nội dung tương tự như bản in PDF.
*   Xem trực tiếp trên màn hình: Hiển thị các cột và nội dung tương tự như bản in PDF.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị tiêu đề CHỨNG TỪ KẾ TOÁN và các hàng tiêu đề cột bao gồm: STT, Diễn giải, Tài khoản, Phát sinh nợ, Phát sinh có. Các ô gộp được sử dụng để hiển thị thông tin đơn vị, địa chỉ và thông tin chung của chứng từ.

#### Phần thân
Phần thân báo cáo hiển thị danh sách các dòng phát sinh dựa trên thứ tự chứng từ được chọn. Mỗi dòng bao gồm 5 cột:
1. STT
2. Diễn giải
3. Tài khoản
4. Phát sinh nợ
5. Phát sinh có

> **Lưu ý:** Hệ thống hiển thị danh sách các dòng phát sinh từ chứng từ. Nếu một dòng có nhiều bản ghi liên quan đến đối tác (partner_id) hoặc dòng hóa đơn (invoice_line_ids), hệ thống sẽ không hiển thị dữ liệu và có thể gây lỗi nếu có từ 2 bản ghi trở lên.

#### Phần cuối
Báo cáo hiển thị dòng Cộng để tổng hợp số liệu phát sinh nợ và phát sinh có của toàn bộ chứng từ. Các thông tin bổ sung bao gồm Người lập, Kế toán trưởng và các khu vực dành cho (Ký, họ tên).

#### So sánh các cách xuất
- In PDF: Hiển thị đầy đủ các cột và dòng tổng theo mẫu chuẩn.
- Xuất Excel: Hiển thị các cột tương tự nhưng định dạng bảng tính tùy biến theo file mẫu.
- Xem trực tiếp trên màn hình: Hiển thị dữ liệu từ mẫu in nhưng không có các thành phần định dạng riêng của file PDF/Excel.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| STT | - | `str(index + 1)` | Số thứ tự của dòng dữ liệu. | Lấy giá trị index cộng 1. | Số thứ tự (str(index + 1)) | [Code] |
| Diễn giải | - | `line.name or ''` | Nội dung diễn giải của dòng dữ liệu. | Lấy giá trị từ trường tên (line.name). | Diễn giải (line.name) | [Code] |
| Tài khoản | - | `line.account_id.code or ''` | Mã tài khoản kế toán. | Lấy giá trị từ trường mã tài khoản (line.account_id.code). | Tài khoản (line.account_id.code) | [Code] |
| Phát sinh nợ | - | `data['_tools_'].formatLang(line.debit or 0,0) if line.debit else ''` | Số tiền phát sinh nợ. | Lấy giá trị từ trường phát sinh nợ (line.debit) nếu có giá trị, nếu không có thì để trống. | Phát sinh nợ (line.debit) | [Code] |
| Phát sinh có | - | `data['_tools_'].formatLang(line.credit or 0, 0) if line.credit else ''` | Số tiền phát sinh tại cột Có của bút toán. | Lấy giá trị từ trường credit (line.credit) và định dạng theo ngôn ngữ nếu có giá trị. | Số phát sinh có của dòng (line.credit) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Báo cáo in không có dòng tổng riêng.

## 9. Ví dụ
Mức tin cậy: [Code]

### Chứng từ kế toán_mẫu mới (PDF)

Báo cáo này hiển thị chi tiết các dòng phát sinh của chứng từ kế toán trên mẫu PDF mới.

#### Các bộ lọc
*   Đầu kỳ: Chưa xác định [?]
*   Dòng phát sinh: Chưa xác định [?]
*   Dòng tổng: Chưa xác định [?]
*   Cuối kỳ: Chưa xác định [?]
*   Cột hiển thị: Chưa xác định [?]

#### Bảng cột


#### So sánh cách xuất
*   Xem trực tiếp trên màn hình: Chưa xác định [?]
*   In PDF: Hiển thị theo mẫu mới với các cột đã định nghĩa.
*   Xuất Excel: Chưa xác định [?]

#### Ví dụ
Ví dụ số liệu minh họa cho báo cáo:

| STT | Diễn giải | Tài khoản | Phát sinh nợ | Phát sinh có |
|---|---|---|---|---|
| 1 | Thuế GTGT đầu vào | 1331 | 100.000 | - |
| 2 | Thuế GTGT đầu ra | 3331 | - | 50.000 |
| 3 | Tổng cộng | - | 100.000 | 50.000 |

Kiểm tra phép tính: 100.000 + 50.000 = 150.000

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
Lấy giá trị từ trường tên (line.name). Nguồn: Diễn giải. Xem mục 7.

#### Cột Tài khoản lấy từ đâu?
Lấy giá trị từ trường mã tài khoản (line.account_id.code). Nguồn: Tài khoản. Xem mục 7.

#### Cột Phát sinh nợ lấy từ đâu?
Lấy giá trị từ trường phát sinh nợ (line.debit) nếu có giá trị, nếu không có thì để trống. Nguồn: Phát sinh nợ. Xem mục 7.

#### Cột Phát sinh có lấy từ đâu?
Lấy giá trị từ trường credit (line.credit) và định dạng theo ngôn ngữ nếu có giá trị. Nguồn: Số phát sinh có của dòng. Xem mục 7.

#### Cần lưu ý gì khi dùng báo cáo này (HT-?)?
Mẫu in đọc thẳng giá trị trên danh sách có thể gồm nhiều bản ghi (2 ô). Chứng từ có từ 2 bản ghi con trở lên (ví dụ nhiều nhân viên, nhiều dòng) thì in bị lỗi; không có bản ghi con thì ô để trống. Xem mục 13.

#### Vì sao báo cáo thiếu dòng tổng?
Báo cáo in không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
| Mã | Phát hiện | Ảnh hưởng | Mức | Mức tin cậy |
|---|---|---|---|---|
| HT-? | Mẫu in đọc thẳng giá trị trên danh sách có thể gồm nhiều bản ghi (2 ô) | Chứng từ có từ 2 bản ghi con trở lên (ví dụ nhiều nhân viên, nhiều dòng) thì in bị lỗi; không có bản ghi con thì ô để trống | Cao | [Code] |

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
