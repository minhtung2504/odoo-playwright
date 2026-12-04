# Phụ thuộc giữa các module vay/cho vay

Nguồn: khai báo `depends` trong manifest. Ghi chú: ở đây dùng tên kỹ thuật module vì đây là tài liệu tra cứu cho BA/dev, không phải thân tài liệu nghiệp vụ.

```
xb_account_base ──┐
xb_account ───────┴─► xb_loan_management (17.0.0.1.13)  ◄── đã tài liệu hóa
                          ├─► xb_loan_history (17.0.0.0.1)
                          ├─► xb_bu_loan_management (17.0.0.0.1) ◄── xb_bu_cc
                          ├─► xb_cc_loan_management (17.0.0.0.1) ◄── xb_bu_cc
                          ├─► l10n_vn_xb_loan_management (0.1) ◄── l10n_vn_xb
                          └─► l10n_vn_xb_account_reports_tt200 (0.1.4)
```

Các module phía dưới đều phụ thuộc `xb_loan_management`. Khi `xb_loan_management` đổi version, phải kiểm tra lại các module này.
