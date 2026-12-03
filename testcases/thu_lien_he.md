# Kiểm thử màn hình Liên hệ

<!-- Tester duyệt từng case: sửa nội dung nếu cần, rồi đổi 'trạng thái: nháp' thành
     'trạng thái: duyệt'. Generator chỉ viết code cho case đã duyệt. -->

- bộ test: thu_lien_he
- model: res.partner
- menu: contacts
- nghiệp vụ: Nghiệp vụ: Tạo mới và quản lý thông tin liên hệ công ty.
- ghi chú: Tài liệu nền: docs/master_data/models/res_partner.md; docs/_tech/master_data/res_partner.md (do_tin_cay Code+View, cap_nhat 2026-11-26). Bản tài liệu do máy sinh, có thể sai: đối chiếu màn hình thật.

## TC-01: Tạo mới liên hệ công ty có email

- trạng thái: nháp
- hàm: test_create_company_with_email
- mô tả: Người dùng tạo mới một liên hệ loại công ty với đầy đủ thông tin cơ bản bao gồm email.
- tiền điều kiện: Người dùng có quyền tạo mới liên hệ.
- loại: dương

### Dữ liệu

- name: Công ty ABC
- type: contact
- is_company: true
- email: contact@abc.com

### Các bước

1. Chọn menu Contacts | Truy cập vào menu Contacts
2. Nhấn nút Create | Nhấn nút Create để tạo mới
3. Nhập thông tin | Nhập tên công ty, email và chọn loại công ty
4. Lưu thay đổi | Nhấn nút Save

### Kết quả mong đợi

- Hệ thống lưu thành công liên hệ mới
- Trạng thái của liên hệ là Draft
- Các thông tin cơ bản được hiển thị đúng

## TC-02: Không cho lưu khi thiếu tên

- trạng thái: nháp
- hàm: test_create_contact_without_name
- mô tả: Hệ thống không cho phép lưu liên hệ nếu trường Tên bị bỏ trống.
- tiền điều kiện: Người dùng có quyền tạo mới liên hệ.
- loại: âm

### Dữ liệu

- name: 
- type: contact

### Các bước

1. Nhấn nút Create | Nhấn nút Create để tạo mới
2. Bỏ trống tên | Để trống trường Tên
3. Lưu thay đổi | Nhấn nút Save

### Kết quả mong đợi

- Hệ thống báo lỗi 'Contacts require a name'
- Liên hệ không được lưu

## TC-03: Lưu thay đổi Mã tham chiếu trùng lặp

- trạng thái: nháp
- hàm: test_create_duplicate_reference
- mô tả: Hệ thống báo lỗi khi lưu liên hệ có Mã tham chiếu đã tồn tại.
- tiền điều kiện: Đã có một liên hệ với Mã tham chiếu là 'REF001'.
- loại: âm

### Dữ liệu

- ref: REF001

### Các bước

1. Nhấn nút Create | Nhấn nút Create
2. Nhập Mã tham chiếu | Nhập 'REF001' vào trường Mã tham chiếu
3. Lưu thay đổi | Nhấn nút Save

### Kết quả mong đợi

- Hệ thống báo lỗi 'Internal Reference must be unique!'
- Liên hệ không được lưu

## TC-04: Lưu thay đổi Ngày cấp CCCD sau Ngày hết hạn

- trạng thái: nháp
- hàm: test_invalid_citizen_card_dates
- mô tả: Hệ thống báo lỗi khi Ngày cấp CCCD lớn hơn Ngày hết hạn.
- tiền điều kiện: Người dùng có quyền tạo mới liên hệ.
- loại: âm

### Dữ liệu

- citizen_issue_date: 2023-12-31
- citizen_expiry_date: 2023-01-01

### Các bước

1. Nhấn nút Create | Nhấn nút Create
2. Nhập ngày CCCD | Nhập Ngày cấp là 31/12/2023 và Ngày hết hạn là 01/01/2023
3. Lưu thay đổi | Nhấn nút Save

### Kết quả mong đợi

- Hệ thống báo lỗi 'Citizen Card's Issue Date must be before Citizen Card's Expiry Date!'
- Liên hệ không được lưu

## TC-05: Phê duyệt liên hệ

- trạng thái: nháp
- hàm: test_approve_contact
- mô tả: Người dùng thuộc nhóm contacts approval thực hiện phê duyệt liên hệ từ trạng thái Draft.
- tiền điều kiện: Có một liên hệ ở trạng thái Draft. Người dùng có quyền contacts approval.
- loại: dương

### Các bước

1. Mở liên hệ | Mở một liên hệ đang ở trạng thái Draft
2. Nhấn nút Approve | Nhấn nút Approve

### Kết quả mong đợi

- Trạng thái liên hệ chuyển sang Approved
- Hệ thống ghi nhận bút toán Nợ/Có (nếu có cấu hình)

## TC-06: Hủy bỏ liên hệ

- trạng thái: nháp
- hàm: test_cancel_contact
- mô tả: Người dùng thuộc nhóm contacts approval thực hiện hủy bỏ liên hệ đang chờ phê duyệt.
- tiền điều kiện: Có một liên hệ ở trạng thái Draft. Người dùng có quyền contacts approval.
- loại: dương

### Các bước

1. Mở liên hệ | Mở một liên hệ đang ở trạng thái Draft
2. Nhấn nút Cancel | Nhấn nút Cancel

### Kết quả mong đợi

- Trạng thái liên hệ chuyển sang Đã hủy
- Giá trị tại trường Người phê duyệt bị xóa
- Hệ thống ghi nhận bút toán Nợ/Có

## TC-07: Đặt lại trạng thái liên hệ

- trạng thái: nháp
- hàm: test_reset_contact_status
- mô tả: Người dùng thực hiện Reset liên hệ khi trạng thái không thuộc Approved hoặc Đã hủy.
- tiền điều kiện: Có một liên hệ ở trạng thái Approved. Người dùng có quyền contacts approval.
- loại: dương

### Các bước

1. Mở liên hệ | Mở liên hệ ở trạng thái Approved
2. Nhấn nút Reset | Nhấn nút Reset

### Kết quả mong đợi

- Trạng thái liên hệ chuyển về Draft

## TC-08: Lưu thay đổi Mã số thuế trùng lặp

- trạng thái: nháp
- hàm: test_duplicate_vat_id
- mô tả: Hệ thống báo lỗi khi lưu liên hệ có Mã số thuế đã tồn tại.
- tiền điều kiện: Đã có một liên hệ với Mã số thuế là 'VAT123'.
- loại: âm

### Dữ liệu

- vat: VAT123
- active: true

### Các bước

1. Nhấn nút Create | Nhấn nút Create
2. Nhập Mã số thuế | Nhập 'VAT123' vào trường Mã số thuế
3. Lưu thay đổi | Nhấn nút Save

### Kết quả mong đợi

- Hệ thống báo lỗi 'A partner with the same Vat ID already exists: VAT123. Please check again'
- Liên hệ không được lưu

<!-- Điểm model chưa chắc, tester cần xác nhận trên màn hình thật:
     - Xác nhận các nút Approve, Cancel, Reset có hiển thị đúng cho nhóm quyền contacts approval.
     - Xác nhận các thông báo lỗi (Error Messages) hiển thị đúng nội dung trong tài liệu.
     - Xác nhận quy trình ghi nhận bút toán Nợ/Có khi chuyển trạng thái.
-->
