---
title: Phiếu kế toán
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: l10n_vn_xb:act_report_account_move_journal_entry
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Phiếu kế toán

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Phiếu kế toán được sử dụng để theo dõi và quản lý các nghiệp vụ kế toán phát sinh trong kỳ. Nhân viên kế toán sử dụng báo cáo này để kiểm tra các bút toán từ chứng từ Phiếu kế toán. Báo cáo lấy số liệu từ các chứng từ thuộc loại Phiếu kế toán.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Báo cáo này được in từ các chứng từ thuộc loại Bút toán.

Hệ thống duyệt qua danh sách các chứng từ được chọn và cho mỗi chứng từ sẽ in ra các dòng dữ liệu tương ứng.

Mẫu in không chứa điều kiện ẩn/hiện hoặc lọc dòng con nào.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Mức tin cậy: [Code]

### Cấu trúc báo cáo và thứ tự sắp xếp

Báo cáo Phiếu kế toán được trình bày theo cấu trúc mẫu in của hệ thống.

#### Phần đầu
Phần đầu của báo cáo bao gồm tiêu đề và các hàng tiêu đề cột. Các hàng này xác định cấu trúc nhóm và các cột dữ liệu hiển thị cho toàn bộ báo cáo.

#### Phần thân
Phần thân báo cáo hiển thị danh sách các chứng từ được chọn. Các dòng dữ liệu được sắp xếp theo thứ tự của chứng từ được chọn.

#### Phần cuối
Báo cáo không có dòng tổng.

## 7. Các cột
Không có cột khai báo tĩnh [?]. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Mức tin cậy: [UI]

### Phiếu kế toán

Báo cáo này hiển thị thông tin chi tiết của các bút toán kế toán trong mẫu in.

#### Xem trực tiếp trên màn hình
Không có dữ kiện về việc xem trực tiếp trên màn hình.

#### In PDF
Báo cáo hiển thị danh sách các bút toán dựa trên dữ liệu được chọn.

Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

#### Xuất Excel
Không có dữ kiện về việc xuất Excel.

Bảng cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Số phiếu (`name`) | `name` | `name` | Số của bút toán | Lấy từ trường Số phiếu (`account.move.name`) | Số của bút toán (`account.move.name`) |
| Ngày chứng từ (`date`) | `date` | `date` | Ngày của bút toán | Lấy từ trường Ngày chứng từ (`account.move.date`) | Ngày của bút toán (`account.move.date`) |
| Diễn giải (`memo`) | `memo` | `memo` | Nội dung diễn giải | Lấy từ trường Diễn giải (`account.move.memo`) | Diễn giải (`account.move.memo`) |
| Tài khoản (`account_id`) | `account_id` | `account_id` | Tài khoản kế toán | Lấy từ trường Tài khoản (`account.move.account_id`) | Tài khoản (`account.move.account_id`) |
| Bên Nợ (`line_unbalance`) | `line_unbalance` | `line_unbalance` | Số tiền bên Nợ | Lấy từ trường Bên Nợ (`account.move.line_unbalance`) | Bên Nợ (`account.move.line_unbalance`) |
| Bên Có (`line_balance`) | `line_balance` | `line_balance` | Số tiền bên Có | Lấy từ trường Bên Có (`account.move.line_balance`) | Bên Có (`account.move.line_balance`) |

## 9. Ví dụ
Chưa lập ví dụ vì chưa trích được bảng cột [?]. Chạy report_template_extract.py --all-print rồi viết lại.

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Vì sao báo cáo thiếu dòng?
Báo cáo hiển thị danh sách các bút toán dựa trên dữ liệu được chọn khi không có bộ lọc nào được áp dụng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
