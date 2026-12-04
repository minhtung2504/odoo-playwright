# Hồ sơ kỹ thuật: `hr.reclassify.reason`

Mô tả: Reclassify Reason  
Loại: model  
Thuộc tính: _description=Reclassify Reason, _rec_name=name

## Số liệu

- Trường: 2 (Xboss 2, chuẩn bị sửa 0)
- Hàm: 0 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_hr_reclassify | Tùy chỉnh Xboss | define | models/hr_reclassify.py:19 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Name | `name` | Char | Tùy chỉnh Xboss | True | - | - | - | - | xb_hr_reclassify:24 | - |
| Reason | `reason` | Text | Tùy chỉnh Xboss | True | - | - | - | - | xb_hr_reclassify:25 | - |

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
| `group_reclassify_manager` | RWCD | xb_hr_reclassify |
| `group_reclassify_user` | RWC- | xb_hr_reclassify |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `xb_hr_reclassify.group_reclassify_user` | User | hr.group_hr_user |
| `xb_hr_reclassify.group_reclassify_manager` | Manager | group_reclassify_user |
