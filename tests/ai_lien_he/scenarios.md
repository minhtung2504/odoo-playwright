# Scenario kiểm thử: Tạo liên hệ (res.partner)

- Khai báo nguồn: /Users/macmini/Documents/Code/odoo-playwright/testcases/ai_lien_he.md
- File test: tests/ai_lien_he/test_ai_lien_he.py
- Trạng thái: Đã duyệt bởi tester (chỉ các case có 'trạng thái: duyệt' trong khai báo)
- Sinh bởi: odoo_playwright.ai_testgen

## 3. Danh sách test case

| Mã | Hàm test | Tiêu đề | Loại |
|---|---|---|---|
| LH-01 | `test_create_company_contact` | Tạo liên hệ công ty | Luồng chính |
| LH-02 | `test_contact_requires_name` | Bắt buộc nhập tên liên hệ | Âm |

## 4. Chi tiết từng test case

### LH-01 — Tạo liên hệ công ty (`test_create_company_contact`)

- Kịch bản: Tạo một liên hệ loại công ty có email và điện thoại, lưu lại rồi kiểm tra dữ liệu đã lưu.
- Tiền điều kiện: Tài khoản test có quyền tạo liên hệ.
- Dữ liệu: name='Công ty TNHH Thử Nghiệm Tự Động', is_company=True, email='lienhe@example.invalid', phone='0281234567'
- Các bước (trùng tiêu đề trong FLOWS):
  1. Mở ứng dụng Liên hệ — Từ màn hình chính chọn ứng dụng Contacts.
  2. Tạo liên hệ công ty — Bấm New, chọn loại Company, nhập tên, email và điện thoại.
  3. Lưu liên hệ — Bấm biểu tượng lưu cạnh tên liên hệ.
- Kết quả mong đợi:
  - Có đúng một res.partner mang tên đã nhập (kèm tiền tố PWTEST- của lần chạy), is_company = true.
  - Email và điện thoại đã lưu đúng như khai báo.
  - Form hiển thị đúng tên vừa lưu.

### LH-02 — Bắt buộc nhập tên liên hệ (`test_contact_requires_name`)

- Kịch bản: Lưu liên hệ khi chưa nhập tên thì Odoo phải từ chối và tô đỏ ô tên.
- Tiền điều kiện: -
- Dữ liệu: invalid_field='name'
- Các bước (trùng tiêu đề trong FLOWS):
  1. Mở ứng dụng Liên hệ — Từ màn hình chính chọn ứng dụng Contacts.
  2. Lưu khi chưa nhập tên — Bấm New rồi bấm lưu ngay, không nhập gì.
- Kết quả mong đợi:
  - Odoo không lưu được (click_save báo lỗi) và ô name được đánh dấu không hợp lệ.
  - Không có liên hệ mới nào được tạo.

## Chưa duyệt (không sinh code)

- LH-03 — Lưu trữ liên hệ
