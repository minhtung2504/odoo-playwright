# Cấu trúc file Excel test case (template Xboss/CC1)

Đã khảo sát 19 file trong `tests/Sprint 45-46_2026/`. Cấu trúc giống nhau; khác nhau ở số case và cách viết cột D.

## Khối đầu sheet

| Ô | Nội dung |
|---|---|
| `D1` | Tên task, ví dụ `[HIGH][IMPROVE - 14874] PMS: Cập nhập menu Progress Report` (script bỏ phần `[...]` làm tiêu đề) |
| `D2:E9` | TỔNG QUAN: số chức năng, Đạt / Chưa đạt / Chưa kiểm / Ngoài phạm vi (chỉ là số liệu, không dùng) |
| `B10` | "Link Task" |

## Dòng header

Tìm dòng có ô `A` = `STT`; thường là dòng 11. Cột được nhận diện theo chữ:

| Tiêu đề cột | Trường trong khai báo | Ghi chú |
|---|---|---|
| STT | mã case (`id`) | `TC01`... Excel có thể lưu số `1.0`, script đọc thành `1` |
| Chức Năng | nhóm / tiêu đề | Có khi lặp lại cho mọi case cùng nhóm; script dùng làm tiêu đề khi không trùng |
| Bộ phận/ Người thực hiện | không dùng | Kế toán, Xây lắp... |
| Mô tả tình huống kiểm thử | `mô tả` và `các bước` | Xem "Cách đọc Mô tả" |
| Điều kiện kiểm thử | `tiền điều kiện` | Gạch đầu dòng ghép bằng `; ` |
| Kết quả mong đợi | `kết quả mong đợi` | Mỗi dòng `- ...` là một mục |
| Kết quả thực tế Integration / Kết quả kiểm thử Xboss / Kết quả CC1 / Kết quả | không đưa vào test | Trạng thái của lần kiểm thử thủ công trước đó |
| Ngày kiểm, Đính kèm | không dùng | |
| Ghi chú | ghi chú của suite | Link Odoo (`https://...`) lấy tối đa 3 cái làm gợi ý |

Cột `Kết quả thực tế` có khi copy lại nguyên văn kết quả mong đợi (14874). Không dùng nó làm kết quả thực tế.

## Dòng case và dòng nhóm

- Dòng case: cột `A` có mã (`TC01`, `TC02`...). Mã trùng trong file được đánh lại `TC03-2` kèm cảnh báo.
- Dòng nhóm: cột `A` trống, cột `B` có tên nhóm (ví dụ "Yêu Cầu 1: Bộ lọc mặc định..."). Nhóm được gắn vào
  mô tả của các case phía dưới.
- Dòng trống hoàn toàn hoặc không có mô tả và kết quả mong đợi: bỏ qua.

## Cách đọc cột Mô tả

1. Có dòng `Bước N: ...` (hoặc `Bước N. ...`): mỗi dòng là một bước. Tiêu đề bước là 70 ký tự đầu,
   phần đầy đủ là `cách làm`.
2. Không có: toàn bộ mô tả là một bước `Thực hiện: <mô tả>`. Tiêu đề và cách làm đều lấy từ mô tả.
3. Mô tả được giữ trong `mô tả` (có tiền tố `Nhóm: ...`) khi các bước đã được tách.

## Tiêu đề case

- Dùng cột Chức Năng nếu nó không lặp lại giữa các case.
- Nếu lặp lại (trường hợp phổ biến: cả nhóm dùng chung một chức năng), tiêu đề lấy từ câu đầu của mô tả
  hoặc bước đầu tiên, cắt 80 ký tự.
- Tên hàm test: `test_<mã case>_<tiêu đề không dấu>`, ví dụ `test_tc05_vao_menu_..._voi_nhom_mac_dinh`.
  Mã nằm trong tên hàm nên hai case không bao giờ trùng tên.

## Loại case

- `âm` (negative) khi dòng đầu của kết quả mong đợi bắt đầu bằng "Hệ thống báo lỗi", "Không cho phép",
  "Không thể", "Không được", "Không lưu", "Bị chặn", "Hiển thị lỗi". Chỉ là gợi ý; tester chỉnh lại khi duyệt.
- Còn lại là `dương`.

## Những gì script không làm được (Claude hoặc tester phải làm)

- Tên model kỹ thuật, tên menu và dữ liệu master: tra trên Odoo (xem SKILL.md, bước 3).
- Gộp các bước tự nhiên hơn: script giữ nguyên chữ trong Excel.
- Các case chỉ kiểm tra bằng mắt (bố cục, nội dung PDF, file Excel xuất ra) cần chuyển sang `nháp`.
