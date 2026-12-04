---
title: Phiếu Chi
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: cc1_frm:report_phieu_chi_pdf
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Phiếu Chi

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Phiếu Chi được sử dụng để in chứng từ thanh toán cho các khoản chi phí phát sinh của doanh nghiệp. Nhân viên kế toán hoặc người quản lý sử dụng báo cáo này để lưu trữ và làm căn cứ kiểm soát dòng tiền. Dữ liệu được lấy từ các chứng từ thanh toán trong hệ thống. Báo cáo tuân thủ mẫu số 02 – TT, Theo TT200/2014/TT.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu phieu_chi_template.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Báo cáo Phiếu Chi được trích xuất từ chứng từ thanh toán.
Mỗi chứng từ được chọn sẽ sinh ra các dòng dữ liệu dựa trên các dòng chi tiết của chứng từ đó.
Mẫu in không chứa điều kiện ẩn/hiện hoặc lọc dòng con nào.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Tiêu đề báo cáo bao gồm các thông tin:
- Tên công ty (viết hoa)
- Địa chỉ công ty
- Ngày lập báo cáo (định dạng Ngày ... tháng ... năm ...)
- Số báo cáo (lấy từ cấu hình thứ tự báo cáo của công ty)

Các hàng tiêu đề cột bao gồm:
- Số:
- Nợ:
- Có:
- Người nhận:
- Đơn vị:
- Địa chỉ:
- Lý do chi:
- Số tiền:
- Bằng chữ:
- Kèm theo:
- Ngày ... tháng ... năm ...

#### Phần thân
Phần thân báo cáo hiển thị các dòng chi tiết dựa trên các nhóm tài khoản. Hệ thống thực hiện nhóm các dòng có cùng tài khoản và hiển thị:
- Mã tài khoản
- Tổng số tiền Nợ (nếu có)
- Tổng số tiền Có (nếu có)

Các dòng này được sắp xếp theo thứ tự chứng từ được chọn.

#### Phần cuối
Phần cuối báo cáo bao gồm các thông tin:
- Người lập phiếu
- Thủ quỹ
- Người nộp tiền
- Đã nhận đủ số tiền (viết bằng chữ):
- Tổng giám đốc
- Kế toán trưởng

Các thông tin về người lập, thủ quỹ, người nộp tiền và các chữ ký được hiển thị tại phần cuối của báo cáo.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| (cột 10) | - | `account.code or ''` | [?] | [?] | [?] | [?] |
| (cột 11) | - | `sum(lines.mapped('debit'))` | [?] | [?] | [?] | [?] |
| (cột 10) | - | `account.code or ''` | [?] | [?] | [?] | [?] |
| (cột 11) | - | `sum(lines.mapped('credit'))` | Tổng số tiền ghi có trên các dòng chi tiết của phiếu chi | Tính tổng của trường Ghi có trên các dòng chi tiết | Tổng số tiền ghi có trên các dòng chi tiết (cột 11) | [Code] |
| (cột 10) | - | `account.code or ''` | [?] | [?] | [?] | [?] |
| (cột 11) | - | `sum(lines.mapped('debit'))` | Tổng số tiền ghi nợ trên các dòng chi tiết của phiếu chi | Tính tổng của trường Ghi nợ trên các dòng chi tiết của phiếu chi. | Tổng số tiền ghi nợ (lines.mapped('debit')) | [Code] |
| (cột 10) | - | `account.code or ''` | [?] | [?] | [?] | [?] |
| (cột 11) | - | `sum(lines.mapped('credit'))` | Tổng số tiền ghi có trên các dòng chi tiết của phiếu chi | Tính tổng của trường Ghi có trên các dòng chi tiết | Tổng số tiền ghi có trên các dòng chi tiết (cột 11) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| (cột 10) | (cột 11) |
|---|---|
| 101 | 100 |
| 102 | 200 |
| 103 | 300 |

Phép tính: 100 + 200 = 300

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột (cột 11) lấy từ đâu?
Tính tổng của trường Ghi có trên các dòng chi tiết. Nguồn: Tổng số tiền ghi có trên các dòng chi tiết (cột 11). Xem mục 7.

#### Cột (cột 11) lấy từ đâu?
Tính tổng của trường Ghi nợ trên các dòng chi tiết của phiếu chi. Nguồn: Tổng số tiền ghi nợ). Xem mục 7.

#### Cột (cột 11) lấy từ đâu?
Tính tổng của trường Ghi có trên các dòng chi tiết. Nguồn: Tổng số tiền ghi có trên các dòng chi tiết (cột 11). Xem mục 7.

#### Vì sao báo cáo không có bộ lọc?
Báo cáo in theo chứng từ đang chọn.

#### Vì sao báo cáo không có dòng tổng riêng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
