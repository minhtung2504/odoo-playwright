# Scenario kiểm thử: Phân bổ phân tích

- Thư mục: `tests/01_frm_ke_toan/account_move_analytic/`
- QC: task 9795, 10635, 10980, 13847
- **Trạng thái: ĐÃ CÓ CODE, chạy thật ngày 08/12/2026 trên `integration.cc1.vn` (database `integration_cc1_261207`): 4/4 đạt.** `<xác minh>` trong bảng là điểm chưa chắc lúc viết nháp; kết quả thực tế ở mục cuối file.

Nguồn: [S] đã quan sát trên server (2026-12-03) · [F] đọc từ định nghĩa form (2026-12-03) · [QC n] test case QC · [TL] tài liệu XB-KNOWLEDGE, chưa kiểm chứng.

## Đã biết

- Hóa đơn mua bắt buộc đủ Mã vụ việc, Departments, Cost Items: "Một hoặc nhiều dòng yêu cầu phân phối phân tích 100%." [S, AM-06]
- Nút cập nhật phân bổ xuống dòng (`update_analytic_distribution`) chỉ khi nháp [F]

## Test case

| Mã | Hàm test | Tiêu đề | Các bước | Mong đợi |
|---|---|---|---|---|
| AN-01 | `test_distribution_below_100_blocked` | Phân bổ 50% | Phân bổ thiếu, vào sổ | Bị chặn cùng thông báo; vẫn nháp |
| AN-02 | `test_header_distribution_updates_lines` | Cập nhật xuống dòng | Đặt phân bổ đầu chứng từ, bấm cập nhật | Mọi dòng mang đúng phân bổ đó [TL mục 6] |
| AN-03 | `test_journal_items_split_analytic_columns` | Tách cột phân tích | Vào sổ, mở Journal Items | Mỗi cột mang tài khoản đúng plan [QC 13847, 10635] |
| AN-04 | `test_entry_update_analytic_keeps_all` | Bút toán tổng hợp giữ đủ phân tích | Bút toán thủ công đủ phân bổ, bấm Update Analytic | Không bị lọc theo Analytic Mapping Enforce [QC 10980] |

## Rủi ro và cách dọn

Dùng giá trị ghim `ODOO_TEST_ANALYTIC_*`.

## Kết quả chạy thật (08/12/2026)

- AN-01 đến AN-04: đạt.
