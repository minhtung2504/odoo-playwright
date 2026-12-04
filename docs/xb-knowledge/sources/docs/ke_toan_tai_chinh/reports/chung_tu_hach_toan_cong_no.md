---
title: Chứng từ hạch toán công nợ
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: cc1_frm:report_chung_tu_hach_toan_cn
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Chứng từ hạch toán công nợ

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Chứng từ hạch toán công nợ được sử dụng để tổng hợp và trình bày chi tiết các nghiệp vụ hạch toán liên quan đến công nợ. Nhân viên kế toán sử dụng báo cáo này để kiểm tra các dòng phát sinh, đối chiếu mã khách hàng và tài khoản kế toán. Dữ liệu báo cáo được trích xuất từ các bút toán của chứng từ hạch toán.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu chung_tu_hach_toan_cn_template.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Báo cáo này được in từ chứng từ loại Bút toán.
Hệ thống duyệt qua danh sách các dòng của chứng từ để sinh ra các dòng hiển thị trên báo cáo.
Các dòng hiển thị được lọc để loại bỏ các dòng thuộc loại Phần mục hoặc Ghi chú.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Phần đầu của báo cáo hiển thị tiêu đề CHỨNG TỪ HẠCH TOAN CÔNG NỢ, thông tin đơn vị (Tên công ty, Địa chỉ), ngày lập và các thông tin định danh khác. Các hàng tiêu đề bao gồm:
- Tên Khách Hàng:
- Ngày ...... tháng ...... năm 20...…
- Các nhóm tiêu đề gộp cho phần thân báo cáo gồm: DIỄN GIẢI, Mã KH, VỤ VIỆC, TK, PS NỢ, PS CÓ.

#### Phần thân
Phần thân báo cáo hiển thị danh sách các dòng chi tiết từ chứng từ. Các dòng được sắp xếp theo thứ tự: nhóm dòng (`line_group`), sau đó đến số phát sinh Nợ giảm dần (`debit desc`), và cuối cùng là số phát sinh Có.
Số lượng cột hiển thị trong phần thân là 6 cột.

#### Phần cuối
Phần cuối của báo cáo hiển thị dòng TỔNG CỘNG bao gồm tổng số phát sinh Nợ và tổng số phát sinh Có.
Báo cáo còn có các dòng thông tin bổ sung bao gồm:
- KẾ TOÁN TRƯỞNG
- NGƯỜI LẬP
- Các dòng chữ ký và họ tên tương ứng.

> **Lưu ý:** Các dòng chi tiết trong phần thân được lấy từ danh sách các dòng của chứng từ, loại bỏ các dòng thuộc loại phần mục hoặc ghi chú.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| DIỂN GIẢI | - | `line.name or ''` | Nội dung của dòng hạch toán. | Lấy từ trường tên dòng hạch toán (line.name). | Diễn giải của dòng hạch toán (line.name) | [Code] |
| Mã KH | - | `line.partner_id.ref or ''` | Mã định danh của khách hàng. | Lấy từ trường mã khách hàng (line.partner_id.ref). | Mã khách hàng (line.partner_id.ref) | [Code] |
| VỤ VIỆC | - | `' - '.join(filter(None, (line._get_analytic_accounts_by_keys_plan(['analytic.construction_plan']) or line._get_analytic_` | Mập mã các kế hoạch phân tích. | Kết hợp các mã từ kế hoạch xây dựng và kế hoạch bộ phận. Lọc bỏ giá trị rỗng và nối bằng dấu gạch ngang. | Mã các kế hoạch phân tích (line.account_id.code) | [Code] |
| TK | - | `line.account_id.code or ''` | Số tài khoản kế toán. | Lấy từ trường mã tài khoản (line.account_id.code). | Số tài khoản (line.account_id.code) | [Code] |
| PS NỢ | - | `line.debit or 0` | Số tiền trên tài khoản Nợ. | Lấy giá trị từ trường line.debit hoặc mặc định là 0. | Số tiền Nợ của dòng (line.debit) | [Code] |
| PS CÓ | - | `line.credit or 0` | Số tiền trên tài khoản Có. | Lấy giá trị từ trường line.credit hoặc mặc định là 0. | Số tiền Có của dòng (line.credit) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Báo cáo in không có số dư đầu kỳ và cuối kỳ.

Không có dòng tổng riêng.

## 9. Ví dụ
Hệ thống hiển thị danh sách các dòng hạch toán công nợ. Người dùng có thể xem các thông tin về diễn giải, mã khách hàng, mã kế hoạch phân tích, số tài khoản và số tiền Nợ/Có của từng dòng.

#### Xuất Excel
Báo cáo xuất ra file Excel bao gồm các cột: Diễn giải, Mã KH, Dự án, TK, PS Nợ, PS Có. Các giá trị số tiền được định dạng theo quy chuẩn kế toán.

#### In PDF
Báo cáo in PDF hiển thị đầy đủ các cột thông tin tương tự như bản Excel. Các dòng hạch toán được trình bày rõ ràng để phục vụ việc lưu trữ và đối chiếu.

#### Bảng cột


#### Ví dụ
Ví dụ số liệu minh họa cho báo cáo:

| DIỂN GIẢI | Mã KH | VỤ VIỆC | TK | PS NỢ | PS CÓ |
|---|---|---|---|---|---|
| Thanh toán đơn hàng 01 | KH001 | XDC-01 | 112 | 1000000 | - |
| Thuế GTGT đầu ra | KH001 | XDC-01 | 3331 | - | 50000 |
| Chi phí vận chuyển | KH001 | XDC-01 | 642 | - | 20000 |

Kiểm tra phép tính:
1000000 + 0 = 1000000

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột DIỂN GIẢI lấy từ đâu?
Lấy từ trường tên dòng hạch toán (line.name). Nguồn: Diễn giải của dòng hạch toán. Xem mục 7.

#### Cột Mã KH lấy từ đâu?
Lấy từ trường mã khách hàng (line.partner_id.ref). Nguồn: Mã khách hàng. Xem mục 7.

#### Cột VỤ VIỆC lấy từ đâu?
Kết hợp các mã từ kế hoạch xây dựng và kế hoạch bộ phận. Lọc bỏ giá trị rỗng và nối bằng dấu gạch ngang. Nguồn: Mã các kế hoạch phân tích. Xem mục 7.

#### Cột TK lấy từ đâu?
Lấy từ trường mã tài khoản (line.account_id.code). Nguồn: Số tài khoản. Xem mục 7.

#### Cột PS NỢ lấy từ đâu?
Lấy giá trị từ trường line.debit hoặc mặc định là 0. Nguồn: Số tiền Nợ của dòng. Xem mục 7.

#### Vì sao báo cáo không có số dư đầu kỳ và cuối kỳ?
Báo cáo in theo chứng từ đang chọn và không bao gồm số dư đầu kỳ và cuối kỳ.

#### Vì sao báo cáo không có dòng tổng riêng?
Báo cáo in theo chứng từ đang chọn và không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
