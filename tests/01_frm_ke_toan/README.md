# tests/01_frm_ke_toan: 01. FRM - Kế toán tài chính

Test tự động của phân hệ **01. FRM - Kế toán tài chính**. Mỗi bộ test là một thư mục con `tests/01_frm_ke_toan/<flow>/` (có `__init__.py`, `test_<flow>.py`, `<model>.md`).

- Test case QC thật của phân hệ này: `knowledge/qc_testcases/01_frm_ke_toan/` (tra bằng `scripts/find_qc_cases.py <model>`).
- Trong file test đặt ở đây, `ROOT = Path(__file__).resolve().parents[3]` (sâu hơn `tests/<flow>/` một cấp).

## Các bộ test `account.move`

Mỗi bộ là thư mục `account_move_<tên>/`, scenario trong `account.move.md`.

Cả 17 bộ (71 case) đã có code và chạy thật trên `integration.cc1.vn` (database `integration_cc1_261207`,
`ODOO_TEST_COMPANY=1`) ngày 08/12/2026: **57 đạt, 8 đỏ, 6 bỏ qua**. Case đỏ là lỗi hoặc chỗ hệ thống chặn,
cố ý không nới assert; lý do ghi trong docstring và mục "Kết quả chạy thật" của `account.move.md`.

- `am_common.py`: helper dùng chung. `conftest.py`: fixture đăng nhập và master data (bộ `vendor_bill` giữ
  fixture riêng).
- `am_orders.py`: lập đơn bán, đơn mua. Công ty 1 và 7 bắt đơn mới đi qua duyệt nhiều cấp, nên các case cần
  đơn (LK-01 đến LK-03, DP-01) chạy ở **công ty 8**.
- Chạy cả bộ sẽ để lại chứng từ Đã hủy. Riêng **đơn mua không xóa được**: mỗi lần chạy `links` thêm 2 đơn.

| # | Lớp | `<tên>` | Số case | Kết quả (08/12) |
|---|---|---|---|---|
| 1 | Chứng từ | `vendor_bill` | 7 | 7 đạt |
| 2 | Chứng từ | `customer_invoice` | 7 | 7 đạt |
| 3 | Chứng từ | `customer_credit_note` | 4 | 3 đạt, 1 đỏ: phiếu điều chỉnh mất phân tích |
| 4 | Chứng từ | `vendor_credit_note` | 4 | 4 đạt |
| 5 | Chứng từ | `down_payment` | 5 | 1 đỏ: không lập được hóa đơn trả trước; 4 bỏ qua |
| 6 | Chứng từ | `receipt` | 3 | 3 đạt |
| 7 | Chứng từ | `journal_entry` | 5 | 4 đạt, 1 đỏ: QC 11477 |
| 8 | Tính năng | `payment_state` | 4 | 3 đạt, 1 đỏ: QC 13615 TC04 |
| 9 | Tính năng | `tax_rounding` | 5 | 4 đạt, 1 đỏ: QC 10803 |
| 10 | Tính năng | `analytic` | 4 | 4 đạt |
| 11 | Tính năng | `lock_date` | 3 | 2 đạt, 1 bỏ qua |
| 12 | Tính năng | `einvoice_legal_number` | 3 | 3 đạt |
| 13 | Tính năng | `currency_rate` | 4 | 4 đạt |
| 14 | Tính năng | `links` | 4 | 3 đạt, 1 đỏ: QC 8434 TC35 |
| 15 | Tính năng | `workflow_request` | 3 | 3 đạt |
| 16 | Tính năng | `inter_company` | 2 | 1 đạt, 1 bỏ qua |
| 17 | Tính năng | `send_print` | 4 | 2 đạt, 2 đỏ: in phiếu kế toán lỗi |

## Nhóm chức năng (theo QC)

| Nhóm | Task | Test case |
|---|---|---|
| Bút toán, Nhật ký & Cấu hình | 43 | 898 |
| Hóa đơn, Thuế & HĐĐT | 70 | 1738 |
| Thanh toán, Ngân hàng & Đối soát | 28 | 841 |
| Tài sản cố định & CCDC | 12 | 169 |
| Vay & Bảo lãnh (Loan) | 17 | 584 |
