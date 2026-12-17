# Scenario kiểm thử: Hóa đơn bán hàng (`account.move`, `move_type = out_invoice`)

- Tài liệu nguồn: `knowledge/XB-KNOWLEDGE/docs/ke_toan_tai_chinh/models/nen_account_move.md`
- Dữ kiện form: `tests/01_frm_ke_toan/account_move_vendor_bill/discovery.json` (dò 2026-12-03, công ty 8, cùng model `account.move`)
- QC: task 10188, 10563, 11515, 13847, 13887
- File test: `tests/01_frm_ke_toan/account_move_customer_invoice/test_account_move_customer_invoice.py`
- **Trạng thái: ĐÃ CÓ CODE.** 7 case, chạy thật 08/12/2026 trên integration: **7/7 đạt**.

## 1. Đã biết và chưa biết

| Hạng mục | Nguồn nói | Mức tin cậy |
|---|---|---|
| Menu | `Accounting/Sales - AR/All Customer Invoices` | Đọc từ server 2026-12-03. Tên tiếng Việt: `<xác minh>` |
| Trạng thái | `draft`, `posted`, `cancel` | Đọc từ server |
| Ngày hóa đơn | Form bắt buộc khi nháp (`required` với `out_invoice`) | Đọc từ form. **Trái tài liệu** (nói bỏ trống thì tự điền hôm nay) |
| Ký hiệu HĐ, Số HĐ | QC 10188: không bắt buộc. Form: bắt buộc khi `is_required_ref`, ẩn khi có `account_einvoice_serial_id` | Điều kiện của `is_required_ref`: `<xác minh>` |
| Diễn giải công nợ | Form chỉ bắt buộc ở phía mua | Đọc từ form |
| Nút sau vào sổ | Ghi Nhận Thanh Toán, Điều Chỉnh Giảm (`action_reverse`), Điều Chỉnh Tăng (`action_debit_note`), Xem trước (`preview_invoice`), Gửi & In (`action_invoice_sent`) | Đọc từ form. Nhãn thực tế: `<xác minh>` |
| Nút Đề nghị thanh toán | Không có trên hóa đơn bán (chỉ `in_invoice`, `out_refund`, `in_receipt`) | Đọc từ form |
| Hóa đơn trả trước | Cờ `is_advance` (ẩn Điều khoản thanh toán) | Đọc từ form. Dùng cho bộ "trả trước" sau này |
| Sổ nhật ký bán ở công ty 1 | `<xác minh>` | File master hiện có là của công ty 8 |
| Phân bổ phân tích bắt buộc | `<xác minh>` (phía mua bắt buộc đủ 3 nhóm) | |
| Quyền ghi sổ | QC 13887: nhật ký có HĐĐT chỉ một số profile/user được ghi sổ | `<xác minh>` với tài khoản test |

## 2. Rủi ro phải xử lý trước khi chạy thật

- **Hóa đơn điện tử:** chỉ vào sổ trên nhật ký **không** cấu hình HĐĐT, để không đẩy dữ liệu sang
  S-Invoice (Viettel). Không tìm được nhật ký như vậy thì không chạy CI-01.
- **Không bấm** Gửi & In, Xem trước S-invoice, hay nút nào gửi ra ngoài.
- **Dữ liệu còn lại:** phía mua, chứng từ đã có số không xóa được, chỉ hủy được. Phía bán `<xác minh>`.
  Nếu giống, mỗi lần chạy CI-01 để lại 1 hóa đơn Đã hủy và mất 1 số.

## 3. Danh sách test case

| Mã | Hàm test | Tiêu đề | Loại | Ưu tiên | Nguồn |
|---|---|---|---|---|---|
| CI-01 | `test_customer_invoice_post_and_cancel` | Lập, vào sổ, khóa ô, về nháp, hủy | Luồng chính | Cao | Tài liệu 3, 4, 6, 9 |
| CI-02 | `test_invoice_date_required_to_save` | Thiếu Ngày hóa đơn thì không lưu được | Âm | Cao | Form |
| CI-03 | `test_save_without_serial_and_number` | Lưu được khi trống Ký hiệu HĐ và Số HĐ | Dương | Cao | QC 10188 TC-01..03 |
| CI-04 | `test_post_without_customer` | Thiếu Khách hàng thì không vào sổ được | Âm | Cao | Tài liệu 8 |
| CI-05 | `test_post_negative_total` | Tổng âm thì không vào sổ được | Âm | TB | Tài liệu 8 |
| CI-06 | `test_post_without_analytic` | Thiếu phân bổ phân tích | Âm | TB | Đã kiểm 08/12: phía bán cũng bắt buộc |
| CI-07 | `test_post_to_parent_account` | Vào sổ vào tài khoản cha | Âm | TB | Đã kiểm 08/12: dòng không chọn sản phẩm giữ TK cha 5111 |

Để sang bộ khác theo kế hoạch chia: sửa tay tiền thuế (QC 10563, bộ thuế), thanh toán (bộ thanh toán),
khóa sổ (bộ khóa sổ), HĐĐT và quyền ghi sổ (QC 13887, bộ HĐĐT), smart button Đề nghị thanh toán
(QC 11515, bộ đề nghị thanh toán), mapping phân tích khi điều chỉnh (QC 13847, bộ điều chỉnh giảm).

## 4. Chi tiết

Dữ liệu chung: khách hàng từ sheet `customers`, sản phẩm từ sheet `products_ban` của
`data-export/master/00_TEST_READY.xlsx` (hỏi lại Odoo trước khi dùng); 1 dòng, số lượng 2, đơn giá
100.000, thuế theo sản phẩm. Mã `PWTEST-` ghi vào Diễn giải công nợ (`description`; `<xác minh>` ô này
có hiện trên form bán).

### CI-01: Luồng chính

- Các bước: lập và Lưu; Xác Nhận; Đặt Lại Thành Nháp; thử Xóa; Hủy.
- Mong đợi:
  - Sau Lưu: `draft`, chưa có số; trước thuế 200.000, tổng = trước thuế + thuế.
  - Sau Xác Nhận: `posted`, có số theo nhật ký, `payment_state = not_paid`, còn nợ = tổng; Khách hàng,
    Sổ nhật ký, Ngày hóa đơn, dòng chi tiết bị khóa; có Ghi Nhận Thanh Toán và Điều Chỉnh Giảm.
  - Về nháp, thử xóa, hủy: `<xác minh>` giữ số và thông báo chặn xóa như phía mua.

### CI-02: Thiếu Ngày hóa đơn

- Các bước: điền đủ, để trống Ngày hóa đơn, Lưu.
- Mong đợi: ô `invoice_date` bị đánh dấu lỗi, không có bản ghi mang mã test.

### CI-03: Trống Ký hiệu HĐ và Số HĐ

- Các bước: điền đủ trừ `serial_no` và `ref`, Lưu.
- Mong đợi: lưu được, `draft`; xóa được sau test.

### CI-04: Thiếu Khách hàng

- Các bước: điền đủ trừ Khách hàng, Lưu, Xác Nhận.
- Mong đợi: không vào sổ được, vẫn `draft`. Nguyên văn thông báo và việc có chặn ngay từ lúc Lưu hay
  không: `<xác minh>`.

### CI-05: Tổng âm

- Các bước: dòng có đơn giá âm, Lưu, Xác Nhận.
- Mong đợi: không vào sổ được, vẫn `draft`. Thông báo: `<xác minh>`.

### CI-06, CI-07

Theo mẫu AM-06, AM-05 của hóa đơn mua (`tests/01_frm_ke_toan/account_move_vendor_bill/account.move.md`), chỉ giữ nếu server cho
thấy quy tắc áp dụng cho phía bán.

## 5. Điểm cần BA xác nhận

1. Hóa đơn bán trống Ngày hóa đơn: chặn lúc lưu (form) hay tự điền hôm nay (tài liệu)?
2. Khi nào Ký hiệu HĐ và Số HĐ bắt buộc trên hóa đơn bán, so với yêu cầu gỡ bắt buộc ở task 10188?
3. Trên integration, sổ nhật ký bán nào được phép vào sổ thử mà không phát hành hóa đơn điện tử?
