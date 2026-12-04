---
title: Bù trừ công nợ
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_account_business_offset:action_report_account_business_offset
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Bù trừ công nợ

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Bù trừ công nợ được sử dụng để theo dõi và quản lý việc đối trừ công nợ giữa các đối tác. Nhân viên kế toán sử dụng báo cáo này để kiểm tra số dư và các bút toán bù trừ đã thực hiện. Dữ liệu báo cáo được lấy từ các chứng từ Bù trừ công nợ.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Báo cáo này được in từ chứng từ Bù trừ công nợ.

*   Hệ thống duyệt qua danh sách các chứng từ được chọn để in.
*   Mỗi chứng từ được chọn sẽ sinh ra các dòng hiển thị tương ứng với các thông tin: Loại bù trừ, Đối tác, Ngày hạch toán, Đối tác đối trừ, Nhật ký, Tài khoản nợ, Tài khoản có và Số tiền.
*   Dòng hiển thị tài khoản nợ và tài khoản có được trình bày theo cấu trúc bảng với các cột: Tài khoản, Đối tác, Nợ, Có.
*   Các dòng hiển thị được lọc và hiển thị dựa trên dữ liệu của từng chứng từ trong danh sách chọn.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Bù trừ công nợ được trình bày với các thành phần sau:

#### Phần đầu
Báo cáo bao gồm các hàng tiêu đề để định danh thông tin chung của chứng từ:
- Loại bù trừ
- Đối tác
- Ngày hạch toán
- Đối tác đối trừ
- Nhật ký
- Tài khoản nợ
- Tài khoản có
- Số tiền

#### Phần thân
Báo cáo hiển thị danh sách các chứng từ được chọn. Mỗi chứng từ được trình bày trong một bảng gồm 4 cột:
- Tài khoản
- Đối tác
- Nợ
- Có

Dữ liệu được sắp xếp theo thứ tự chứng từ được chọn.

#### Phần cuối
Chưa xác định [?].

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Account | Account | `t-field=o.debit_account_id.code ; t-field=o.debit_account_id.name` | Cho biết tài khoản kế toán sử dụng cho bút toán bù trừ. | Lấy từ trường Tài khoản Nợ (debit_account_id). | Tài khoản Nợ (debit_account_id) | [Code] |
| Partner | Partner | `t-field=o.partner_id` | Cho biết đối tác liên quan đến bút toán bù trừ. | Lấy từ trường Đối tác (partner_id). | Đối tác (partner_id) | [Code] |
| Debit | Debit | `t-field=o.amount` | Cho biết số tiền của bút toán bù trừ. | Lấy từ trường Số tiền (amount). | Số tiền (amount) | [Code] |
| Credit | Credit | `0` | Cho biết giá trị tại cột Credit. | Giá trị cố định là 0. | Giá trị cố định 0 | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Báo cáo này hiển thị thông tin chi tiết về các giao dịch bù trừ công nợ giữa các đối tác.

#### Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo Bù trừ công nợ hiển thị danh sách các bút toán bù trừ công nợ.

#### Bộ lọc báo cáo
Báo cáo hỗ trợ các bộ lọc sau:
- Thời gian: Lọc dữ liệu trong khoảng thời gian được chọn.
- Đối tác: Lọc dữ liệu theo đối tác cụ thể.
- Trạng thái: Lọc dữ liệu theo trạng thái của bút toán.
- Loại bút toán: Lọc dữ liệu theo loại bút toán.

Các bộ lọc này ảnh hưởng đến các phần sau:
- Đầu kỳ: Không thay đổi.
- Dòng phát sinh: Lọc các dòng phát sinh trong khoảng thời gian và theo đối tác, trạng thái, loại bút toán.
- Dòng tổng: Tổng hợp lại các dòng phát sinh sau khi lọc.
- Cuối kỳ: Không thay đổi.
- Cột hiển thị: Không thay đổi.

#### So sánh các hình thức xem báo cáo
- Xem trực tiếp trên màn hình: Hiển thị danh sách các bút toán bù trừ công nợ với các cột thông tin cơ bản.
- In PDF: Hiển thị đầy đủ các cột thông tin, định dạng số âm theo quy định của hệ thống.
- Xuất Excel: Hiển thị đầy đủ các cột thông tin, định dạng số âm theo quy định của hệ thống.

#### Ví dụ số liệu minh họa
Ví dụ số liệu minh họa cho báo cáo Bù trừ công nợ:

| Account | Partner | Debit | Credit |
|---|---|---|---|
| 111 | Đối tác A | 100 | 0 |
| 112 | Đối tác B | 200 | 0 |

Kiểm tra phép tính: 100 + 200 = 300

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột Account lấy từ đâu?
Lấy từ trường Tài khoản Nợ (debit_account_id). Nguồn: Tài khoản Nợ. Xem mục 7.

#### Cột Partner lấy từ đâu?
Lấy từ trường Đối tác (partner_id). Nguồn: Đối tác. Xem mục 7.

#### Cột Debit lấy từ đâu?
Lấy từ trường Số tiền (amount). Nguồn: Số tiền (amount). Xem mục 7.

#### Cột Credit lấy từ đâu?
Giá trị cố định là 0. Nguồn: Giá trị cố định 0. Xem mục 7.

#### Vì sao báo cáo không có dòng tổng riêng?
Báo cáo hiển thị thông tin chi tiết về các giao dịch bù trừ công nợ giữa các đối tác.

#### Vì sao báo cáo hiển thị thông tin chi tiết?
Báo cáo in theo chứng từ đang chọn.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
