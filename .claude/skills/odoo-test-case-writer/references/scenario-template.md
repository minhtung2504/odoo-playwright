# Mẫu tests/<flow>/scenarios.md

Chép khung dưới đây, thay `<...>`. File này là bản để người dùng duyệt trước khi viết code và là
nguồn để điền khối KHAI BÁO của file test.

```markdown
# Scenario kiểm thử: <Tên chứng từ> (<model>)

- Tài liệu nguồn: XB-KNOWLEDGE/docs/<...>/models/<model>.md (cap_nhat: <ngày>)
- Kiểm chứng trên: <URL không kèm mật khẩu>, database <tên>, ngày <yyyy-mm-dd>
- File test: tests/<flow>/test_<flow>.py
- Trạng thái: Nháp | Đã duyệt bởi <tên> ngày <...>

## 1. Kết quả kiểm chứng

| Hạng mục | Tài liệu nói | Thực tế trên Odoo | Dùng trong test |
|---|---|---|---|

## 2. Master data

| Hằng số | Model | Giá trị | Tự tạo (PWTEST-) hay có sẵn (common.env) |
|---|---|---|---|

## 3. Danh sách test case

| Mã | Hàm test | Tiêu đề | Loại | Ưu tiên | Mục tài liệu |
|---|---|---|---|---|---|
| <XX>-01 | test_... | ... | Luồng chính / Âm / Trạng thái / Phân quyền | Cao/TB/Thấp | Quy trình |

## 4. Chi tiết từng test case

### <XX>-01 — <Tiêu đề> (`test_...`)

- Nguồn: mục "<...>" của tài liệu
- Tiền điều kiện: <dữ liệu cần có, quyền của user>
- Dữ liệu: <khóa CASE_DATA và giá trị>
- Các bước (trùng tiêu đề trong FLOWS):
  1. <Tiêu đề bước> — <người dùng bấm gì>
- Kết quả mong đợi:
  - <state kỹ thuật, số tiền tính tay, ô bị khóa, thông báo lỗi>
- Chưa xác minh / không assert: <...>

## 5. Điểm cần BA xác nhận hoặc sửa tài liệu

- <mâu thuẫn hoặc [?] trong tài liệu, kèm hành vi thực tế>
```
