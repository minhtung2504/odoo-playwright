# Mở rộng: Tài khoản kế toán

**Lĩnh vực:** Tổng hợp mở rộng · **Dùng khi:** cần biết module nào thêm trường hoặc phần hiển thị vào tài khoản kế toán.
**Ai dùng:** Người quản trị cấu hình và người phụ trách nghiệp vụ liên quan.

## 1. Chứng từ này để làm gì
Đây là tài liệu gom các phần mở rộng vào tài khoản kế toán của hệ thống. Mỗi module dưới đây thêm trường hoặc hiển thị riêng cho mục này. Đây không phải chứng từ nghiệp vụ độc lập: để biết quy trình, xem tài liệu chính của phân hệ tương ứng.

## 2. Các phần mở rộng
Đã kiểm tra views và Python của 5 module mở rộng: không có nút bấm riêng nào thêm vào tài khoản kế toán. Phần dưới đây tổng hợp các trường được thêm, lấy từ khai báo `fields.*` trong mã.

| Mô tả | Trường thêm |
|---|---|
| Quản lý tài khoản linh hoạt (FRM). | Is Flexible Account, Replacement Analytic Plan, Default Payable/Receivable Account, show_delivery_date, Is Flexible Account, Account Name, Account Name |
| Hoạch đồ kế toán Việt Nam theo thông tư 200/2014/TT-BTC và 133/2016/TT-BTC | Code, Payment In/Out, No. of Origin, Recipient / Payer, Legal Name, Circular Code, currency_unit_label |
| Module cơ sở cho việc tùy biến Kế toán | account_type, Has balance at both debit and credit?, Apply For, Reversed Entries, Transfer Journal Entries, Transfer Journal Entries Count, reversed_move_line_ids, Reversal of và 61 trường khác |
| Hiển thị trên màn hình tổng quan kế toán. | Appears on Overview |
| Thêm tài khoản đối ứng vào form Thuế cho thuế GTGT | VAT Counterpart Account, VAT Counterpart Account |

## Tham chiếu kỹ thuật
- Model: `account.account`.
- Module mở rộng (tên kỹ thuật): `cc1_frm`, `l10n_vn_xb`, `xb_account_base`, `xb_account_overview`, `xb_vat_counterpart`.
- Nguồn: khai báo `fields.*` trong `models/*.py` của từng module.
