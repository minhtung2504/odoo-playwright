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
Báo cáo Bù trừ công nợ được sử dụng để theo dõi và quản lý việc đối chiếu, bù trừ giữa các khoản nợ phải thu và phải trả với các đối tác. Nhân viên kế toán sử dụng báo cáo này để kiểm tra số dư sau khi thực hiện các bút toán bù trừ. Dữ liệu báo cáo được lấy từ các chứng từ bù trừ công nợ.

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

- Hệ thống duyệt qua danh sách các chứng từ được chọn và in cho mỗi chứng từ một bộ thông tin gồm: Loại bù trừ, Đối tác, Ngày hạch toán, Đối tác đối trừ, Nhật ký, Tài khoản nợ, Tài khoản có và Số tiền.
- Báo cáo hiển thị bảng chi tiết gồm các cột: Tài khoản, Đối tác, Nợ, Có.
- Dòng hiển thị tài khoản nợ và đối tác tương ứng được hiển thị khi chứng từ có tài khoản nợ.
- Dòng hiển thị tài khoản có và đối tác đối trừ tương ứng được hiển thị khi chứng từ có tài khoản có.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Bù trừ công nợ hiển thị thông tin chi tiết về các giao dịch bù trừ giữa các đối tác.

#### Phần đầu
Báo cáo bao gồm các hàng tiêu đề hiển thị thông tin chung của chứng từ:
- Loại bù trừ
- Đối tác
- Ngày hạch toán
- Đối tác đối trừ
- Nhật ký
- Tài khoản nợ
- Tài khoản có
- Số tiền bù trừ

#### Phần thân
Báo cáo hiển thị danh sách các dòng dữ liệu dựa trên danh sách chứng từ được chọn. Các dòng được sắp xếp theo thứ tự của chứng từ. Mỗi dòng hiển thị các thông tin sau:
- Tài khoản nợ (Mã tài khoản, Tên tài khoản)
- Đối tác
- Số tiền nợ
- Tài khoản có (Mã tài khoản, Tên tài khoản)
- Đối tác đối trừ
- Số tiền có

#### Phần cuối
Báo cáo không có dòng tổng.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Account | Account | `t-field=o.debit_account_id.code ; t-field=o.debit_account_id.name` | Cho biết tài khoản kế toán sử dụng cho bút toán bù trừ. | Lấy từ trường Tài khoản Nợ (debit_account_id). | Tài khoản Nợ (debit_account_id) | [Code] |
| Partner | Partner | `t-field=o.partner_id` | Cho biết đối tác liên quan đến bút toán bù trừ. | Lấy từ trường Đối tác (partner_id). | Đối tác (partner_id) | [Code] |
| Debit | Debit | `t-field=o.amount` | Cho biết số tiền của bút toán bù trừ. | Lấy từ trường Số tiền (amount). | Số tiền (amount) | [Code] |
| Credit | Credit | `0` | Cho biết giá trị tại cột Credit. | Giá trị tại cột này chưa xác định [?]. | Chưa xác định [?] | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Báo cáo này hiển thị thông tin chi tiết về các bút toán bù trừ công nợ giữa các đối tác.

#### Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo Bù trừ công nợ hiển thị danh sách các bút toán bù trừ công nợ.

#### Bộ lọc
*   Đầu kỳ: Lọc các bút toán có ngày lập trước hoặc bằng ngày chọn.
*   Dòng phát sinh: Lọc các bút toán có ngày lập trong khoảng thời gian chọn.
*   Dòng tổng: Tổng hợp các bút toán trong khoảng thời gian chọn.
*   Cuối kỳ: Lọc các bút toán có ngày lập sau ngày chọn.
*   Cột hiển thị: Hiển thị các cột thông tin chi tiết của bút toán bù trừ.

#### So sánh các hình thức xem
*   Xem trực tiếp trên màn hình: Hiển thị danh sách bút toán với các cột thông tin cơ bản.
*   In PDF: Hiển thị đầy đủ các cột thông tin, định dạng theo mẫu báo cáo chuẩn.
*   Xuất Excel: Hiển thị đầy đủ các cột thông tin, định dạng theo bảng tính.

#### Ví dụ
Ví dụ số liệu minh họa cho báo cáo Bù trừ công nợ.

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

#### Vì sao báo cáo không có dòng tổng riêng?
Báo cáo hiển thị thông tin chi tiết về các bút toán bù trừ công nợ giữa các đối tác.

#### Vì sao báo cáo hiển thị thông tin chi tiết về các bút toán lặp lại?
Báo cáo này hiển thị thông tin chi tiết về các bút toán bù trừ công nợ giữa các đối tác.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
