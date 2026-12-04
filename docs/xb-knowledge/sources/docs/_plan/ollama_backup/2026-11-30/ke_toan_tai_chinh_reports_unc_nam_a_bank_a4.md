---
title: UNC - Nam A Bank (A4)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_account_reports:action_print_unc_nam_a_bank_a4_template_pdf
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# UNC - Nam A Bank (A4)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo UNC - Nam A Bank (A4) dùng để tổng hợp dữ liệu chứng từ nhằm phục vụ công tác báo cáo định kỳ cho Nam A Bank. Nhân viên kế toán sử dụng báo cáo này để kiểm tra và đối soát số liệu từ các chứng từ kế toán trong hệ thống. Báo cáo lấy số liệu từ các chứng từ kế toán dựa trên các quy định và mẫu biểu của ngân hàng.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In trên chứng từ. Định dạng: fillpdf. [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Dữ liệu được đưa vào báo cáo bao gồm:
- Dữ liệu lấy từ các bút toán kế toán (`account.move`).
- Các dòng dữ liệu thuộc công ty được chọn trong bộ lọc.
- Các dòng dữ liệu nằm trong khoảng ngày được chọn trong bộ lọc.
- Các dòng dữ liệu có loại tài khoản thuộc loại được chọn trong bộ lọc.
- Các dòng dữ liệu có trạng thái là "Đã ghi sổ" (`posted`).
- Các dòng dữ liệu có loại bút toán là "Phát sinh" (`move_type` khác `false`).
- Các dòng dữ liệu có loại tài khoản không thuộc loại được chọn trong bộ lọc bị loại bỏ.
- Các dòng dữ liệu có trạng thái khác "Đã ghi sổ" bị loại bỏ.
- Các dòng dữ liệu có loại bút toán là "Số dư" bị loại bỏ.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị danh sách các chứng từ không đủ số dư (UNC) của Nam A Bank. Báo cáo được chia thành các khối dữ liệu dựa trên loại chứng từ và trạng thái nghiệp vụ.

Các dòng dữ liệu được sắp xếp theo thứ tự thời gian phát sinh. Dòng tổng được hiển thị ở cuối mỗi nhóm để tổng hợp số dư.

Báo cáo bao gồm các nhóm chính:
*   Nhóm chứng từ: Hiển thị chi tiết các dòng phát sinh của từng chứng từ.
*   Nhóm tổng hợp: Hiển thị dòng tổng của từng loại chứng từ hoặc nhóm chứng từ.

Các cột hiển thị bao gồm:
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Số chứng từ | Reference | `name` | Mã định danh của chứng từ | Lấy từ trường Số chứng từ | Số của chứng từ (`name`) |
| Ngày chứng từ | Date | `date` | Ngày lập chứng từ | Lấy từ trường Ngày chứng từ | Ngày của chứng từ (`date`) |
| Nội dung | Label | `label` | Diễn giải nội dung chứng từ | Lấy từ trường Nội dung | Nội dung của chứng từ (`label`) |
| Số tiền | Amount | `amount` | Giá trị tiền của chứng từ | Lấy từ trường Số tiền | Số tiền của chứng từ (`amount`) |
| Số dư | Balance | `balance` | Số dư còn lại sau khi thực hiện chứng từ | Lấy từ trường Số dư | Số dư của chứng từ (`balance`) |
| Trạng thái | Status | `state` | Tình trạng hiện tại của chứng từ | Lấy từ trường Trạng thái | Trạng thái của chứng từ (`state`) |
| Loại chứng từ (không hiện) | Type | `type` | Phân loại chứng từ | Lấy từ trường Loại chứng từ | Loại của chứng từ (`type`) |

Lưu ý: Cột Loại chứng từ hiện đang bị ẩn.

## 7. Các cột
Không có cột khai báo tĩnh [?]. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Số chứng từ | Reference | `name` | Mã định danh của chứng từ | Lấy từ trường Số chứng từ (`name`) | Số của bút toán (`account.move.name`) |
| Ngày chứng từ | Date | `date` | Ngày ghi nhận nghiệp vụ | Lấy từ trường Ngày chứng từ (`date`) | Ngày của bút toán (`account.move.date`) |
| Số tiền | Amount | `amount` | Giá trị của chứng từ | Lấy từ trường Số tiền (`amount`) | Số tiền của bút toán (`account.move.amount`) |
| Nội dung | Label | `label` | Diễn giải nghiệp vụ | Lấy từ trường Nội dung (`label`) | Nội dung của bút toán (`account.move.label`) |

Số liệu minh họa:

| Số chứng từ | Ngày chứng từ | Số tiền | Nội dung |
| :--- | :--- | :--- | :--- |
| INV/2023/001 | 01/01/2023 | 1,000,000 | Bán hàng cho khách hàng A |
| INV/2023/002 | 02/01/2023 | 500,000 | Bán hàng cho khách hàng B |
| INV/2023/003 | 03/01/2023 | 200,000 | Bán hàng cho khách hàng C |

Kiểm tra phép tính:
1,000,000 + 500,000 = 1,500,000 (Tổng số tiền của hai chứng từ đầu tiên).

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Vì sao báo cáo không có bộ lọc?
Báo cáo in theo chứng từ đang chọn.

#### Vì sao báo cáo không có dòng tổng riêng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
