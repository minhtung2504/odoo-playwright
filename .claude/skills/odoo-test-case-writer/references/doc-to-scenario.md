# Đọc tài liệu hướng dẫn ra test case

Tài liệu trong `XB-KNOWLEDGE/docs/<lĩnh vực>/models/<model>.md` do skill `xb-module-docs` sinh,
có bộ mục cố định. Mỗi mục cho một loại test case. Đọc lần lượt theo bảng dưới.

| Mục tài liệu | Lấy ra gì | Loại test case | Ghi vào |
|---|---|---|---|
| Frontmatter `model`, `title` | Model kỹ thuật, tên chứng từ | — | Docstring, `GuideSpec.subject` |
| Cấu hình trước khi dùng | Menu, danh mục cần có, cách đánh số, ô bắt buộc | Mỗi ô bắt buộc: 1 case âm "lưu khi thiếu X" | Mục 1 MASTER DATA, `menus/<app>.json` |
| Quy trình (bảng Từ/Sang/Nút) | Các chuyển trạng thái | Luồng chính đi hết các bước; mỗi nhánh rẽ (Cancel, Reset) 1 case | `CASE_DATA[...]["state_after_*"]` |
| Hướng dẫn thao tác | Các bước người dùng bấm | — | Tiêu đề bước trong `FLOWS`, chữ hướng dẫn trong `guide.step` |
| Các trường › Nhập liệu | Ai nhập, mặc định, bắt buộc khi, sửa được khi | Giá trị mặc định; ô tự điền khi đổi trường khác (onchange) | Assert sau khi mở form mới |
| Trường lựa chọn | Nhãn các giá trị selection | Case cho từng giá trị làm thay đổi hành vi | Giá trị kỹ thuật trong master data/`CASE_DATA` |
| Giá trị tự động điền | Mặc định lúc tạo, khi đổi trường, khi lưu, khi bấm nút | Kiểm tra số chứng từ, ngày, trường được ghi khi bấm nút | Assert sau từng bước |
| Nút bấm và chức năng | Nút, điều kiện hiện, nhóm quyền | Nút hiện/ẩn đúng theo state; nút cần quyền | `FLOWS`, case phân quyền |
| Công thức tính | Công thức tổng tiền | Số tiền tính tay khớp form và RPC | Chú thích phép tính trong `CASE_DATA` |
| Wizard | Popup và trường của nó | Case đi qua wizard | Bước riêng trong `FLOWS` |
| Quy tắc chặn | Thông báo lỗi khi làm sai | Mỗi dòng 1 case âm | `expected_error` |
| Sửa và xóa theo trạng thái | Trường khóa theo state | Sau mỗi chuyển state, ô bị khóa thì readonly | Case "khóa sau khi xác nhận" |
| Phân quyền | Nhóm và quyền CRUD | Người dùng chỉ đọc không tạo được | Case `@pytest.mark.permissions` |
| Kịch bản minh họa | Chuỗi thao tác đầu–cuối | Case end-to-end | Luồng chính |
| Báo cáo liên quan | Mẫu in | In ra file không lỗi (tùy chọn) | Case báo cáo |
| Hỏi đáp nhanh | Câu hỏi hay gặp | Đối chiếu, thường trùng các mục trên | — |

## Cách lọc

1. **Ưu tiên** theo thứ tự: luồng chính → ô bắt buộc → quy tắc chặn → khóa theo trạng thái →
   phân quyền → nút phụ/báo cáo. Bộ test đầu tiên nên có 5–8 case.
2. **Bỏ qua** các nút chỉ mở danh sách liên quan (`action_view_*`, smart button) trừ khi người
   dùng yêu cầu.
3. **Không assert** những gì tài liệu đánh `[?]`, những nút "chưa lập phiếu", hoặc câu chung
   chung kiểu "Hệ thống sinh bút toán Nợ/Có theo trường cấu hình" khi chưa xác minh được trên Chrome.
4. **Mâu thuẫn trong tài liệu**: ghi cả hai câu vào cột "Tài liệu nói" của `scenarios.md`, lấy
   hành vi thực tế quan sát trên Chrome làm kết quả mong đợi, và báo lại để BA sửa tài liệu.

## Mẫu câu → test case

| Câu trong tài liệu | Test case |
|---|---|
| "Draft → Đã xác nhận bằng nút Confirm" | Bấm Confirm khi Draft; state = `<kỹ thuật>`; nút Confirm biến mất |
| "Các trường bắt buộc: Tên, Khách hàng" | Lưu form mới khi bỏ trống Khách hàng → ô `partner_id` có class `o_field_invalid` |
| "Done: ghi Closed Date" | Sau Done, `closed_date` = hôm nay (theo `ODOO_TIMEZONE`) |
| "Name khóa khi State thuộc [Approved, ...]" | Sau Approve, ô `name` có thuộc tính readonly |
| "Bấm Create PR → 'Can't create ...'" | Vật tư không tick Can be Purchased → bấm Create PR → dialog chứa đoạn thông báo |
| "user: chỉ xem" | Đăng nhập user chỉ đọc → không có nút New; RPC `create` lỗi `AccessError` |
