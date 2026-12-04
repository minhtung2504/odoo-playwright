---
title: Chứng từ hạch toán công nợ
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: cc1_frm:report_chung_tu_hach_toan_cn
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Chứng từ hạch toán công nợ

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Chứng từ hạch toán công nợ được sử dụng để tổng hợp và trình bày chi tiết các nghiệp vụ hạch toán liên quan đến công nợ. Nhân viên kế toán sử dụng báo cáo này để kiểm tra các dòng phát sinh, đối chiếu mã khách hàng và tài khoản kế toán. Dữ liệu của báo cáo được trích xuất từ các bút toán hạch toán trong hệ thống.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu chung_tu_hach_toan_cn_template.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Báo cáo được in từ chứng từ loại Bút toán.
Hệ thống duyệt qua danh sách các dòng của chứng từ để sinh ra các dòng hiển thị trên báo cáo.
Các dòng hiển thị được lọc để loại bỏ các dòng thuộc loại Phần mục và Ghi chú.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị tiêu đề CHỨNG TỪ HẠCH TOAN CÔNG NỢ. Các hàng tiêu đề bao gồm:
- Tên Khách Hàng
- Ngày ...... tháng ...... năm 20...…
- Các thông tin định danh khác tại các ô gộp và hàng đơn lẻ.

#### Phần thân
Phần thân báo cáo hiển thị các dòng dữ liệu từ danh sách dòng của chứng từ. Các dòng được sắp xếp theo thứ tự: nhóm dòng, số tiền Nợ giảm dần, số tiền Có giảm dần.
Báo cáo hiển thị 7 cột dữ liệu:
1. DIỂN GIẢI
2. (không hiện)
3. Mã KH
4. VỤ VIỆC
5. TK
6. PS NỢ
7. PS CÓ

#### Phần cuối
Báo cáo hiển thị dòng TỔNG CỘNG bao gồm:
- Tổng số tiền Nợ
- Tổng số tiền Có

Báo cáo hiển thị các thông tin ký duyệt bao gồm:
- KẾ TOÁN TRƯỞNG
- NGƯỜI LẬP
- (Ký, họ tên)
- (Ký, họ tên)

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| DIỂN GIẢI | - | `line.name or ''` | Nội dung của dòng hạch toán. | Lấy từ trường tên dòng hạch toán (line.name). | Nội dung dòng hạch toán (line.name) | [Code] |
| Mã KH | - | `line.partner_id.ref or ''` | Mã định danh của khách hàng. | Lấy từ trường mã khách hàng (line.partner_id.ref). | Mã khách hàng (line.partner_id.ref) | [Code] |
| VỤ VIỆC | - | `' - '.join(filter(None, (line._get_analytic_accounts_by_keys_plan(['analytic.construction_plan']) or line._get_analytic_` | Mập mã tài khoản phân tích. | Kết hợp các mã tài khoản từ kế hoạch phân tích xây dựng và kế hoạch phân tích bộ phận. Lấy giá trị không rỗng. | Mã tài khoản phân tích (line.account_id.code) | [Code] |
| TK | - | `line.account_id.code or ''` | Số tài khoản kế toán. | Lấy từ trường mã tài khoản (line.account_id.code). | Số tài khoản (line.account_id.code) | [Code] |
| PS NỢ | - | `line.debit or 0` | Số tiền ghi nhận trên bên Nợ của bút toán. | Lấy giá trị từ trường debit của dòng bút toán. | Số tiền Nợ (line.debit) | [Code] |
| PS CÓ | - | `line.credit or 0` | Số tiền ghi nhận trên bên Có của bút toán. | Lấy giá trị từ dòng credit của dòng bút toán. | Số tiền Có (line.credit) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Báo cáo in không có số dư đầu kỳ và cuối kỳ. Không có dòng tổng riêng.

## 9. Ví dụ
| DIỂN GIẢI | Mã KH | VỤ VIỆC | TK | PS NỢ | PS CÓ |
|---|---|---|---|---|---|
| Thu tiền khách hàng | KH01 | A01 | 1121 | 100 | - |
| Giảm trừ doanh thu | KH01 | A02 | 5111 | - | 100 |
| Thuế GTGT đầu ra | KH01 | A03 | 3331 | - | 10 |
| Tổng cộng | - | - | - | 100 | 110 |

Kiểm tra phép tính:
100 + 0 = 100
0 + 100 = 100
0 + 10 = 10
100 + 0 + 0 = 100 (Tổng PS NỢ)
0 + 100 + 10 = 110 (Tổng PS CÓ)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột DIỂN GIẢI lấy từ đâu?
Lấy từ trường tên dòng hạch toán (line.name). Nguồn: Nội dung dòng hạch toán. Xem mục 7.

#### Cột Mã KH lấy từ đâu?
Lấy từ trường mã khách hàng (line.partner_id.ref). Nguồn: Mã khách hàng. Xem mục 7.

#### Cột VỤ VIỆC lấy từ đâu?
Kết hợp các mã tài khoản từ kế hoạch phân tích xây dựng và kế hoạch phân tích bộ phận. Lấy giá trị không rỗng. Nguồn: Mã tài khoản phân tích. Xem mục 7.

#### Cột TK lấy từ đâu?
Lấy từ trường mã tài khoản (line.account_id.code). Nguồn: Số tài khoản. Xem mục 7.

#### Cột PS NỢ lấy từ đâu?
Lấy giá trị từ trường debit của dòng bút toán. Nguồn: Số tiền Nợ. Xem mục 7.

#### Vì sao báo cáo không có số dư đầu kỳ và cuối kỳ?
Báo cáo in theo chứng từ đang chọn và không bao gồm số dư đầu kỳ và cuối kỳ.

#### Vì sao báo cáo không có dòng tổng riêng?
Bập cáo in theo chứng từ đang chọn và không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
