# Hồ sơ kỹ thuật: `merge.hr.job.wizard`

Mô tả: Merge Job Positions  
Loại: transient  
Kế thừa: `merge.object.wizard`  
Thuộc tính: _description=Merge Job Positions

## Số liệu

- Trường: 2 (Xboss 2, chuẩn bị sửa 0)
- Hàm: 0 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 1 (Xboss 1); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| deltatech_merge_hr_job | Tùy chỉnh Xboss | define | wizard/merge_hr_job.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Jobs | `object_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | _model_merge | deltatech_merge_hr_job:11 | - |
| Destination Job | `dst_object_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | _model_merge | deltatech_merge_hr_job:12 | - |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Merge Jobs | `action_merge` | object | state == 'finished' | - | - | deltatech_merge_hr_job |

## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_hr_job_merge | Merge | form | - | - | deltatech_merge_hr_job |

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
| `hr.group_hr_user` | RWCD | deltatech_merge_hr_job |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `hr.group_hr_user` | Officer: Manage all employees | base.group_user |
