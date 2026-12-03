# Tạo liên hệ

<!-- Ví dụ khai báo test case cho generator (xem docs/ai-testgen.md).
     Chỉ case có 'trạng thái: duyệt' mới được sinh code. -->

- bộ test: ai_lien_he
- model: res.partner
- menu: contacts
- nghiệp vụ: Nhân viên kinh doanh tạo liên hệ công ty mới để lập báo giá.

## LH-01: Tạo liên hệ công ty

- trạng thái: duyệt
- hàm: test_create_company_contact
- mô tả: Tạo một liên hệ loại công ty có email và điện thoại, lưu lại rồi kiểm tra dữ liệu đã lưu.
- tiền điều kiện: Tài khoản test có quyền tạo liên hệ.
- loại: dương

### Dữ liệu

- name: Công ty TNHH Thử Nghiệm Tự Động
- is_company: true
- email: lienhe@example.invalid
- phone: "0281234567"

### Các bước

1. Mở ứng dụng Liên hệ | Từ màn hình chính chọn ứng dụng Contacts.
2. Tạo liên hệ công ty | Bấm New, chọn loại Company, nhập tên, email và điện thoại.
3. Lưu liên hệ | Bấm biểu tượng lưu cạnh tên liên hệ.

### Kết quả mong đợi

- Có đúng một res.partner mang tên đã nhập (kèm tiền tố PWTEST- của lần chạy), is_company = true.
- Email và điện thoại đã lưu đúng như khai báo.
- Form hiển thị đúng tên vừa lưu.

## LH-02: Bắt buộc nhập tên liên hệ

- trạng thái: duyệt
- hàm: test_contact_requires_name
- mô tả: Lưu liên hệ khi chưa nhập tên thì Odoo phải từ chối và tô đỏ ô tên.
- loại: âm

### Dữ liệu

- invalid_field: name

### Các bước

1. Mở ứng dụng Liên hệ | Từ màn hình chính chọn ứng dụng Contacts.
2. Lưu khi chưa nhập tên | Bấm New rồi bấm lưu ngay, không nhập gì.

### Kết quả mong đợi

- Odoo không lưu được (click_save báo lỗi) và ô name được đánh dấu không hợp lệ.
- Không có liên hệ mới nào được tạo.

## LH-03: Lưu trữ liên hệ

- trạng thái: nháp
- mô tả: Lưu trữ (archive) liên hệ vừa tạo, liên hệ biến mất khỏi danh sách mặc định.

### Các bước

1. Mở liên hệ | Mở liên hệ vừa tạo.
2. Lưu trữ liên hệ | Action > Archive.

### Kết quả mong đợi

- active = false.
