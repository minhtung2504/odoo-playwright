# Scenario kiểm thử: Hóa đơn liên công ty

- Thư mục: `tests/01_frm_ke_toan/account_move_inter_company/`
- QC: task (chưa tìm thấy task riêng)
- **Trạng thái: ĐÃ CÓ CODE, chạy thật ngày 08/12/2026 trên `integration.cc1.vn` (database `integration_cc1_261207`): 1 đạt, 1 bỏ qua.** `<xác minh>` trong bảng là điểm chưa chắc lúc viết nháp; kết quả thực tế ở mục cuối file.

Nguồn: [S] đã quan sát trên server (2026-12-03) · [F] đọc từ định nghĩa form (2026-12-03) · [QC n] test case QC · [TL] tài liệu XB-KNOWLEDGE, chưa kiểm chứng.

## Đã biết

- Bật ở cấu hình công ty: Inter-Company Invoice [TL `inter_company_settings.md`]
- Vào sổ ở công ty A thì tự sinh hóa đơn đối ứng ở công ty B [TL mục 7]

## Test case

| Mã | Hàm test | Tiêu đề | Các bước | Mong đợi |
|---|---|---|---|---|
| IC-01 | `test_posting_creates_counterpart_bill` | Sinh hóa đơn đối ứng | Vào sổ hóa đơn bán cho công ty trong tập đoàn | Công ty kia có hóa đơn mua cùng số tiền; trạng thái `<xác minh>` |
| IC-02 | `test_external_partner_creates_nothing` | Khách ngoài tập đoàn | Vào sổ hóa đơn thường | Không sinh chứng từ đối ứng |

## Rủi ro và cách dọn

**Hoãn.** Cần cấu hình liên công ty đã bật sẵn (không tự bật), và tạo chứng từ ở công ty khác.

## Kết quả chạy thật (08/12/2026)

- IC-01: bỏ qua, chưa bật hóa đơn liên công ty.
- IC-02: đạt.
