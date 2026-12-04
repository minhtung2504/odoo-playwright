# Hồ sơ kỹ thuật: `re.loan.bank.advice.import.line`

Loại: transient  

## Số liệu

- Trường: 9 (Xboss 9, chuẩn bị sửa 0)
- Hàm: 0 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 9, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_loan_extend | Tùy chỉnh Xboss | extend | wizards/re_loan_bank_advice_import_wizard.py:649 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `note_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | - | xb_loan_extend:652 | - |
| Interest date | `interest_date` | Date | Tùy chỉnh Xboss | - | True | - | - | - | xb_loan_extend:654 | - |
| Principal | `amount_principal` | Monetary | Tùy chỉnh Xboss | - | - | - | - | - | xb_loan_extend:655 | - |
| Interest | `amount_interest` | Monetary | Tùy chỉnh Xboss | - | - | - | - | - | xb_loan_extend:656 | - |
| Bank account number | `bank_account_number` | Char | Tùy chỉnh Xboss | - | True | - | - | - | xb_loan_extend:657 | - |
| Internal note | `internal_note` | Char | Tùy chỉnh Xboss | - | True | - | - | - | xb_loan_extend:658 | - |
| Journal | `journal_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | account.journal | xb_loan_extend:659 | - |
| Bank account | `partner_bank_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | res.partner.bank | xb_loan_extend:660 | - |
| - | `status` | Selection | Tùy chỉnh Xboss | - | - | - | - | - | xb_loan_extend:661 | - |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Action mở màn hình

không có

## Menu

không có

## Báo cáo in

không có

## Cron

không có

## Hành động tự động

không có

## Server action

không có

## Mẫu email

không có

## Record rule

không có

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| field_not_on_view | Thấp | xb_loan_extend/wizards/re_loan_bank_advice_import_wizard.py:652 | Trường note_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_extend/wizards/re_loan_bank_advice_import_wizard.py:654 | Trường interest_date không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_extend/wizards/re_loan_bank_advice_import_wizard.py:655 | Trường amount_principal không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_extend/wizards/re_loan_bank_advice_import_wizard.py:656 | Trường amount_interest không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_extend/wizards/re_loan_bank_advice_import_wizard.py:657 | Trường bank_account_number không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_extend/wizards/re_loan_bank_advice_import_wizard.py:658 | Trường internal_note không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_extend/wizards/re_loan_bank_advice_import_wizard.py:659 | Trường journal_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_extend/wizards/re_loan_bank_advice_import_wizard.py:660 | Trường partner_bank_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_extend/wizards/re_loan_bank_advice_import_wizard.py:661 | Trường status không có trên view nào đã quét |

## Cần xác nhận kỹ thuật

- Module trong depends chưa có source (enterprise hoặc bên thứ ba), phần chuẩn của chúng mức [?]: re_loan, re_loan_account
