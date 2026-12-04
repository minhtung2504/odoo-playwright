# Hồ sơ kỹ thuật: `sign.request.item.value`

Mô tả: Signature Item Value  
Loại: model  
Thuộc tính: _description=Signature Item Value, _rec_name=sign_request_id

## Số liệu

- Trường: 6 (Xboss 6, chuẩn bị sửa 0)
- Hàm: 0 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 6, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_sign | Tùy chỉnh Xboss | define | models/sign_request.py:1310 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Signature Request item | `sign_request_item_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | sign.request.item | xb_sign:1315 | - |
| Signature Item | `sign_item_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | sign.item | xb_sign:1317 | - |
| Signature Request | `sign_request_id` | Many2one | Tùy chỉnh Xboss | True | - | - | related `sign_request_item_id.sign_request_id` | - | xb_sign:1318 | - |
| - | `value` | Text | Tùy chỉnh Xboss | - | - | - | - | - | xb_sign:1320 | - |
| - | `frame_value` | Text | Tùy chỉnh Xboss | - | - | - | - | - | xb_sign:1321 | - |
| - | `frame_has_hash` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_sign:1322 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `sign_request_id` | related | sign_request_item_id.sign_request_id | - |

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
| `group_sign_user` | ---- | xb_sign |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `xb_sign.group_sign_user` | User: Own Templates | base.group_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| field_not_on_view | Thấp | xb_sign/models/sign_request.py:1315 | Trường sign_request_item_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sign/models/sign_request.py:1317 | Trường sign_item_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sign/models/sign_request.py:1318 | Trường sign_request_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sign/models/sign_request.py:1320 | Trường value không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sign/models/sign_request.py:1321 | Trường frame_value không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sign/models/sign_request.py:1322 | Trường frame_has_hash không có trên view nào đã quét |
