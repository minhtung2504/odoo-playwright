# Scenario kiểm thử: Bút toán (`entry`)

- Thư mục: `tests/01_frm_ke_toan/account_move_journal_entry/`
- QC: task 11477, 13309, 10844, 14999, 10980
- File test: `tests/01_frm_ke_toan/account_move_journal_entry/test_account_move_journal_entry.py`
- **Trạng thái: ĐÃ CÓ CODE.** 5 case, chạy thật 08/12/2026: **4/5 đạt**. JE-04 đỏ: form bút toán tổng hợp vẫn chưa có checkbox Ngoại tệ, đúng như QC 11477 TC04 ghi Chưa đạt. JE-03 đổi hướng: ô Số luôn chỉ đọc nên không gõ tay số trùng được, case kiểm tra chính điều đó.

Nguồn: [S] đã quan sát trên server (2026-12-03) · [F] đọc từ định nghĩa form (2026-12-03) · [QC n] test case QC · [TL] tài liệu XB-KNOWLEDGE, chưa kiểm chứng.

## Đã biết

- Menu `Accounting/Accounting Entries/Journals/Journal Entries` [S]
- Nút Vào sổ `action_post`, Hủy `button_cancel` khi nháp [F]; `auto_post` ở tab Other Info [F]
- Dòng có thuế thì bắt buộc `serial_no`, `ref` trên dòng [F]
- Không thấy nút Đảo bút toán trong form đã dò, trong khi tài liệu mục 4.5 nói có [F khác TL]
- **Bug đã biết:** QC 11477 TC02, TC03, TC04 "Chưa đạt" (đối tác trên bút toán tổng hợp, checkbox Ngoại tệ)

## Test case

| Mã | Hàm test | Tiêu đề | Các bước | Mong đợi |
|---|---|---|---|---|
| JE-01 | `test_entry_post_and_cancel` | Lập, vào sổ, về nháp, hủy | 2 dòng Nợ/Có bằng nhau | `posted` có số; về nháp; `cancel` |
| JE-02 | `test_unbalanced_entry_blocked` | Lệch Nợ Có | Nợ 100.000, Có 90.000, Lưu | Không lưu hoặc không vào sổ được [TL mục 1]; thông báo `<xác minh>` |
| JE-03 | `test_duplicate_number_blocked` | Trùng số chứng từ | Về nháp bút toán của mình, đổi số thành số bút toán `PWTEST-` khác, vào sổ | Bị chặn, thông báo tiếng Việt, không lộ lỗi kỹ thuật [QC 13309 TC03] |
| JE-04 | `test_manual_entry_foreign_currency_checkbox` | Checkbox Ngoại tệ | Mở bút toán tổng hợp mới | Hiện checkbox Ngoại tệ; chưa tick thì ẩn Đơn vị ngoại tệ và Tỷ giá [QC 11477 TC04-05]. TC04 từng chưa đạt: để đỏ nếu còn lỗi |
| JE-05 | `test_tax_line_requires_serial_and_number` | Dòng thuế bắt buộc Ký hiệu, Số HĐ | Chọn thuế trên dòng, Lưu | Hai ô trên dòng bị đánh dấu lỗi [F] |

## Rủi ro và cách dọn

Phần điền form viết riêng (lưới Nợ/Có), không dùng `fill_bill`. Chỉ vào sổ trên nhật ký tổng hợp dùng để thử.
