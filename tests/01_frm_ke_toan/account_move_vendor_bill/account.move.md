# Scenario kiểm thử: Hóa đơn mua hàng (`account.move`, `move_type = in_invoice`)

- Tài liệu nguồn: `XB-KNOWLEDGE/docs/ke_toan_tai_chinh/models/nen_account_move.md` (không có frontmatter)
- Kiểm chứng trên: https://integration.cc1.vn/, database `integration_260803`, ngày 2026-12-03,
  công ty 1 (CC1, theo `ODOO_TEST_COMPANY`), sổ nhật ký "Hoá đơn mua hàng" (`BILL`)
- Dữ kiện máy dò: `tests/01_frm_ke_toan/account_move_vendor_bill/discovery.json` (dò ở công ty 8, công ty mặc định của tài khoản)
- File test: `tests/01_frm_ke_toan/account_move_vendor_bill/test_account_move_vendor_bill.py`
- **Trạng thái: Đã duyệt 2026-12-03, đã viết test (ruff, collect, check_header đạt). CHƯA chạy live.**

## 1. Kết quả kiểm chứng

Thử thật trên chứng từ `PWTEST-` do em tạo (id 429201, 429202), trừ các dòng ghi "đọc từ form".

| Hạng mục | Tài liệu nói | Thực tế trên Odoo | Dùng trong test |
|---|---|---|---|
| Menu | Hóa đơn → Nhà cung cấp → Hóa đơn mua hàng | **Kế toán** / Nhà cung cấp / Hoá đơn (action 799) | `menus/account_move.json` |
| Trạng thái | draft, posted, cancel | Khớp | `state_after_*` |
| Nút ở Nháp | Xác nhận, Hủy | Xác Nhận (`action_post`), Đề Nghị Thanh Toán, Hủy (`button_cancel`) | AM-01 |
| Nút ở Đã vào sổ | Thanh toán, Đảo, Điều chỉnh tăng, Đặt lại dự thảo | Đề Nghị Thanh Toán, Ghi Nhận Thanh Toán, Điều Chỉnh Tăng, Điều Chỉnh Giảm, Đặt Lại Thành Nháp. **Không có nút Hủy** | AM-01 |
| Nút ở Đã hủy | Về nháp | Chỉ còn Đặt Lại Thành Nháp | AM-01 |
| Ô bắt buộc khi lưu | không nêu | **Diễn giải công nợ** (`description`) | AM-02 |
| Ô bắt buộc khi dòng có thuế | không nêu | thêm **Ký hiệu hóa đơn** (`serial_no`), **Số hóa đơn** (`ref`), **Diễn giải hàng hóa/dịch vụ** (`tax_description`) | AM-02 |
| Số hóa đơn | số tham chiếu của đối tác | Lưu bị chặn nếu có chữ: **"Số hóa đơn phải là số."** | AM-03 |
| Thiếu Ngày hóa đơn | chặn vào sổ | **"Phải có ngày hóa đơn thanh toán/hoàn tiền để xác thực chứng từ này."** | AM-04 |
| Dòng dùng tài khoản cha | không nêu | **"Bạn không thể hạch toán bút toán vào tài khoản cha. Vui lòng kiểm tra lại tài khoản trước khi vào sổ."** | AM-05 |
| Phân bổ phân tích | không nêu | Bắt buộc đủ 3 nhóm Mã vụ việc, Departments, Cost Items: **"Một hoặc nhiều dòng yêu cầu phân phối phân tích 100%."** | AM-06, AM-01 |
| Ngày trước khóa sổ (31/12/2025) | không cho sửa/vào sổ trước ngày khóa | Nhập ngày hóa đơn 15/12/2025: **không chặn**, Ngày hạch toán tự thành 31/01/2026 (mới thử trên form, chưa lưu/vào sổ) | AM-07 |
| Số chứng từ | cấp khi vào sổ | Nháp là `/`; vào sổ được `102BILL26120001` | AM-01 |
| Về nháp sau khi vào sổ | **xóa số cũ** | **Giữ nguyên số** (cả khi hủy) | AM-01 |
| Khóa ô khi đã vào sổ | Tham chiếu, Ngân hàng người nhận vẫn sửa được | **Cả hai đều khóa**, cùng đối tác, nhật ký, ngày, dòng chi tiết | AM-01 |
| Xóa chứng từ | không nói | Nháp chưa từng vào sổ: xóa được. Đã có số: **"Bạn không được xóa bút toán khi đã phát sinh số !!!"** | cách dọn, mục 2 |
| Quy trình duyệt | không nói | Form có nhiều nút quy trình (đọc từ form), nhưng chứng từ test ở nhật ký `BILL` không gắn quy trình (`x_workflow_vstate` trống) | không test |
| Số tiền | trước thuế + thuế | 2 × 100.000 = 200.000; thuế 20.000; tổng 220.000; hạn trả = ngày hóa đơn + 30 ngày | AM-01 |

## 2. Master data và cách dọn

Không tạo dữ liệu nền. Test hỏi lại Odoo lúc chạy xem bản ghi còn dùng được không. Mẫu thật:
`data-export/samples/model_account_move_in_invoice_posted/` (50 hóa đơn mua đã vào sổ, công ty 1,
tải ngày 2026-12-03).

| Ô | Model | Nguồn |
|---|---|---|
| Nhà cung cấp | `res.partner` | `data-export/master/00_TEST_READY.xlsx`, sheet `vendors` (công ty, không phải cá nhân) |
| Sản phẩm | `product.product` | sheet `products_mua` (có thuế áp dụng ở công ty 1) |
| Sổ nhật ký | `account.journal` | sheet `journals`, mã `BILL` |
| Phân tích | `account.analytic.account` | sheet `analytic_1_Mã vụ việc`, `analytic_3_Departments`, `analytic_5_Cost Items` |
| Tài khoản | `account.account` | 156101 (không có trong bản xuất master; theo mẫu `model_account_move_*`) |
| Thuế | `account.tax` | theo sản phẩm, form tự điền |
| Mã nhận dạng | | `data.token` ghi vào `description` (không ghi vào `ref` vì ô này chỉ nhận số) |

Bản ghi cụ thể được chọn lúc chạy (in ra dòng "Dữ liệu: ..."). AM-02 và AM-05 không chọn sản phẩm.

**Cách dọn:**

- Chứng từ chưa từng vào sổ (AM-02 đến AM-07): xóa.
- AM-01 có vào sổ: đặt lại nháp rồi **Hủy**. **Mỗi lần chạy để lại 1 hóa đơn Đã hủy và dùng mất 1
  số** của nhật ký `BILL`. Vì vậy chỉ AM-01 được vào sổ.

**Còn lại trên integration sau đợt thử:** id 429201, `102BILL26120001`, Đã hủy, 220.000 VND,
`PWTEST-dbc6b9f778`.

## 3. Danh sách test case

| Mã | Hàm test | Tiêu đề | Loại | Ưu tiên | Mục tài liệu |
|---|---|---|---|---|---|
| AM-01 | `test_vendor_bill_post_and_cancel` | Lập, vào sổ, khóa ô, về nháp, hủy | Luồng chính | Cao | 3, 4, 6, 9 |
| AM-02 | `test_required_fields_block_save` | Thiếu ô bắt buộc thì không lưu được | Âm | Cao | 8 |
| AM-03 | `test_invoice_number_must_be_numeric` | Số hóa đơn có chữ bị chặn | Âm | TB | 5 |
| AM-04 | `test_post_without_invoice_date` | Vào sổ thiếu Ngày hóa đơn | Âm | Cao | 8 |
| AM-05 | `test_post_to_parent_account` | Vào sổ vào tài khoản cha | Âm | TB | (không có) |
| AM-06 | `test_post_without_analytic` | Vào sổ thiếu phân bổ phân tích | Âm | Cao | (không có) |
| AM-07 | `test_date_before_lock_date` | Ngày trước khóa sổ bị đẩy ngày hạch toán | Trạng thái | TB | 8 |

## 4. Chi tiết từng test case

Dữ liệu chung: 1 dòng không chọn sản phẩm, số lượng 2, đơn giá 100.000, giữ thuế mặc định.
Ngày hóa đơn = hôm nay.

### AM-01: Luồng chính (`test_vendor_bill_post_and_cancel`)

- Các bước:
  1. Lập hóa đơn: nhà cung cấp, ký hiệu, số hóa đơn (số ngẫu nhiên), hai ô diễn giải, ngày hóa đơn, 1 dòng tài khoản 156101 có phân bổ phân tích; Lưu
  2. Xác Nhận
  3. Đặt Lại Thành Nháp
  4. Thử Xóa
  5. Hủy
- Kết quả mong đợi:
  - Sau Lưu: `draft`, `name = '/'`; trước thuế 200.000, thuế 20.000, tổng 220.000
  - Sau Xác Nhận: `posted`, `name` bắt đầu bằng `102BILL`, `payment_state = not_paid`, còn nợ 220.000; đối tác, nhật ký, số hóa đơn, ngày, dòng chi tiết readonly; có Ghi Nhận Thanh Toán, không có Hủy
  - Sau Đặt Lại Thành Nháp: `draft`, **giữ nguyên số**
  - Thử Xóa: hộp thoại "không được xóa bút toán khi đã phát sinh số", chứng từ vẫn còn
  - Sau Hủy: `cancel`, chỉ còn Đặt Lại Thành Nháp
- Không test: Ghi Nhận Thanh Toán, Đề Nghị Thanh Toán, Điều Chỉnh Tăng/Giảm (sinh thêm chứng từ khó dọn)

### AM-02: Ô bắt buộc (`test_required_fields_block_save`)

- Các bước: Lưu form trống; rồi thêm dòng có thuế và Diễn giải công nợ, Lưu lại
- Kết quả: lần 1 `description` bị đánh dấu lỗi; lần 2 `serial_no`, `ref`, `tax_description` bị đánh dấu lỗi; không có bản ghi nào mang mã test
- Lưu ý: lúc thử, `ref` đã điền sẵn nên mới thấy `serial_no` và `tax_description` đỏ; `ref` bắt buộc là đọc từ form

### AM-03: Số hóa đơn phải là số (`test_invoice_number_must_be_numeric`)

- Các bước: điền đủ ô, Số hóa đơn = `ABC123`, Lưu
- Kết quả: thông báo "Số hóa đơn phải là số."; không có bản ghi

### AM-04: Thiếu Ngày hóa đơn (`test_post_without_invoice_date`)

- Tiền điều kiện: nháp đã lưu, tài khoản 156101, để trống Ngày hóa đơn
- Kết quả: thông báo "Phải có ngày hóa đơn…", vẫn `draft`, `name = '/'`; xóa được

### AM-05: Tài khoản cha (`test_post_to_parent_account`)

- Tiền điều kiện: nháp đã lưu, giữ tài khoản mặc định 151
- Kết quả: thông báo "không thể hạch toán bút toán vào tài khoản cha", vẫn `draft`; xóa được

### AM-06: Thiếu phân tích (`test_post_without_analytic`)

- Tiền điều kiện: nháp đủ Ngày hóa đơn, tài khoản 156101, không phân bổ
- Kết quả: thông báo "yêu cầu phân phối phân tích 100%", vẫn `draft`; xóa được

### AM-07: Ngày trước khóa sổ (`test_date_before_lock_date`)

- Tiền điều kiện: công ty khóa sổ đến 31/12/2025 (test đọc `fiscalyear_lock_date` lúc chạy)
- Các bước: nhập Ngày hóa đơn trước ngày khóa
- Kết quả: Ngày hạch toán lớn hơn ngày khóa (quan sát: 15/12/2025 → 31/01/2026); không vào sổ

## 5. Điểm cần BA xác nhận hoặc sửa tài liệu

1. **Số chứng từ khi về nháp:** tài liệu (mục 6, 9, 12 câu 1) nói bị xóa/hủy số; thực tế giữ nguyên.
2. **Trường sửa được khi đã vào sổ:** tài liệu nói Tham chiếu, Ngân hàng người nhận còn sửa được; thực tế khóa.
3. **Nhật ký "Hoá đơn mua hàng" có tài khoản mặc định 151 là tài khoản cha:** dòng không chọn sản phẩm luôn bị chặn khi vào sổ. Cần BA xem có phải cấu hình sai.
4. **Ngày trước khóa sổ:** tài liệu nói chặn; thực tế tự đẩy ngày hạch toán. Cần xác nhận đây là hành vi mong muốn, và vì sao là 31/01/2026.
5. **Tài liệu thiếu:** ô bắt buộc của Xboss, quy tắc số hóa đơn phải là số, phân bổ phân tích bắt buộc, không xóa được chứng từ đã có số.
6. **Menu:** tài liệu ghi app "Hóa đơn", thực tế là "Kế toán"; phần tham chiếu kỹ thuật ghi "Odoo 20.0" trong khi hệ thống test là 17.

**Chưa xác minh, không đưa vào test:** phân quyền người chỉ đọc, trùng số hóa đơn cùng nhà cung cấp,
quy trình duyệt ở các nhật ký/công ty khác, thanh toán và điều chỉnh tăng/giảm.
