# Hồ sơ kỹ thuật: `db.backup.configure`

Mô tả: Automatic Database Backup  
Loại: model  
Thuộc tính: _description=Automatic Database Backup

## Số liệu

- Trường: 53 (Xboss 53, chuẩn bị sửa 0)
- Hàm: 22 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 9 (Xboss 9); báo cáo 0; cron 1; record rule 0
- Phát hiện: {'Cao': 1, 'Trung bình': 8, 'Thấp': 2, 'Thông tin': 1}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| auto_database_backup | Tùy chỉnh Xboss | define | models/db_backup_configure.py:53 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Name | `name` | Char | Tùy chỉnh Xboss | True | - | - | - | - | auto_database_backup:60 | - |
| Database Name | `db_name` | Char | Tùy chỉnh Xboss | True | - | - | - | - | auto_database_backup:61 | - |
| Master Password | `master_pwd` | Char | Tùy chỉnh Xboss | True | - | - | - | - | auto_database_backup:63 | - |
| Backup Format | `backup_format` | Selection | Tùy chỉnh Xboss | True | - | zip | - | `zip` = Zip; `dump` = Dump | auto_database_backup:65 | - |
| Backup Destination | `backup_destination` | Selection | Tùy chỉnh Xboss | - | - | - | - | `local` = Local Storage; `google_drive` = Google Drive; `ftp` = FTP; `sftp` = SFTP; `dropbox` = Dropbox; `onedrive` = Onedrive; `next_cloud` = Next Cloud; `amazon_s3` = Amazon S3 | auto_database_backup:70 | - |
| Backup Path | `backup_path` | Char | Tùy chỉnh Xboss | - | - | - | - | - | auto_database_backup:80 | - |
| SFTP Host | `sftp_host` | Char | Tùy chỉnh Xboss | - | - | - | - | - | auto_database_backup:82 | - |
| SFTP Port | `sftp_port` | Char | Tùy chỉnh Xboss | - | - | 22 | - | - | auto_database_backup:83 | - |
| SFTP User | `sftp_user` | Char | Tùy chỉnh Xboss | - | - | - | - | - | auto_database_backup:85 | - |
| SFTP Password | `sftp_password` | Char | Tùy chỉnh Xboss | - | - | - | - | - | auto_database_backup:87 | - |
| SFTP Path | `sftp_path` | Char | Tùy chỉnh Xboss | - | - | - | - | - | auto_database_backup:89 | - |
| FTP Host | `ftp_host` | Char | Tùy chỉnh Xboss | - | - | - | - | - | auto_database_backup:90 | - |
| FTP Port | `ftp_port` | Char | Tùy chỉnh Xboss | - | - | 21 | - | - | auto_database_backup:91 | - |
| FTP User | `ftp_user` | Char | Tùy chỉnh Xboss | - | - | - | - | - | auto_database_backup:93 | - |
| FTP Password | `ftp_password` | Char | Tùy chỉnh Xboss | - | - | - | - | - | auto_database_backup:95 | - |
| FTP Path | `ftp_path` | Char | Tùy chỉnh Xboss | - | - | - | - | - | auto_database_backup:97 | - |
| Dropbox Client ID | `dropbox_client_key` | Char | Tùy chỉnh Xboss | - | - | - | - | - | auto_database_backup:98 | - |
| Dropbox Client Secret | `dropbox_client_secret` | Char | Tùy chỉnh Xboss | - | - | - | - | - | auto_database_backup:100 | - |
| Dropbox Refresh Token | `dropbox_refresh_token` | Char | Tùy chỉnh Xboss | - | - | - | - | - | auto_database_backup:103 | - |
| Dropbox Token Generated | `is_dropbox_token_generated` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_dropbox_token_generated` | - | auto_database_backup:106 | - |
| Dropbox Folder | `dropbox_folder` | Char | Tùy chỉnh Xboss | - | - | - | - | - | auto_database_backup:110 | - |
| Active | `active` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | auto_database_backup:112 | - |
| Hide Active | `hide_active` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | auto_database_backup:114 | - |
| Remove Old Backups | `auto_remove` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | auto_database_backup:116 | - |
| Remove After | `days_to_remove` | Integer | Tùy chỉnh Xboss | - | - | - | - | - | auto_database_backup:118 | - |
| Drive Folder ID | `google_drive_folder_key` | Char | Tùy chỉnh Xboss | - | - | - | - | - | auto_database_backup:121 | - |
| Notify User | `notify_user` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | auto_database_backup:123 | - |
| User | `user_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.users | auto_database_backup:127 | - |
| Backup Filename | `backup_filename` | Char | Tùy chỉnh Xboss | - | - | - | - | - | auto_database_backup:129 | - |
| Exception | `generated_exception` | Char | Tùy chỉnh Xboss | - | - | - | - | - | auto_database_backup:131 | - |
| Onedrive Client ID | `onedrive_client_key` | Char | Tùy chỉnh Xboss | - | - | - | - | - | auto_database_backup:134 | - |
| Onedrive Client Secret | `onedrive_client_secret` | Char | Tùy chỉnh Xboss | - | - | - | - | - | auto_database_backup:136 | - |
| Onedrive Access Token | `onedrive_access_token` | Char | Tùy chỉnh Xboss | - | - | - | - | - | auto_database_backup:139 | - |
| Onedrive Refresh Token | `onedrive_refresh_token` | Char | Tùy chỉnh Xboss | - | - | - | - | - | auto_database_backup:142 | - |
| Onedrive Token Validity | `onedrive_token_validity` | Datetime | Tùy chỉnh Xboss | - | - | - | - | - | auto_database_backup:145 | - |
| Folder ID | `onedrive_folder_key` | Char | Tùy chỉnh Xboss | - | - | - | - | - | auto_database_backup:148 | - |
| onedrive Tokens Generated | `is_onedrive_token_generated` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_onedrive_token_generated` | - | auto_database_backup:150 | - |
| Google drive Refresh Token | `gdrive_refresh_token` | Char | Tùy chỉnh Xboss | - | - | - | - | - | auto_database_backup:154 | - |
| Google Drive Access Token | `gdrive_access_token` | Char | Tùy chỉnh Xboss | - | - | - | - | - | auto_database_backup:157 | - |
| Google drive Token Generated | `is_google_drive_token_generated` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_google_drive_token_generated` | - | auto_database_backup:160 | - |
| Google Drive Client ID | `gdrive_client_key` | Char | Tùy chỉnh Xboss | - | - | - | - | - | auto_database_backup:164 | - |
| Google Drive Client Secret | `gdrive_client_secret` | Char | Tùy chỉnh Xboss | - | - | - | - | - | auto_database_backup:167 | - |
| Google Drive Token Validity | `gdrive_token_validity` | Datetime | Tùy chỉnh Xboss | - | - | - | - | - | auto_database_backup:171 | - |
| Onedrive Redirect URI | `onedrive_redirect_uri` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_redirect_uri` | - | auto_database_backup:174 | - |
| Google Drive Redirect URI | `gdrive_redirect_uri` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_redirect_uri` | - | auto_database_backup:177 | - |
| Domain Name | `domain` | Char | Tùy chỉnh Xboss | - | - | - | - | - | auto_database_backup:180 | - |
| User Name | `next_cloud_user_name` | Char | Tùy chỉnh Xboss | - | - | - | - | - | auto_database_backup:182 | - |
| Password | `next_cloud_password` | Char | Tùy chỉnh Xboss | - | - | - | - | - | auto_database_backup:185 | - |
| Next Cloud Folder Id | `nextcloud_folder_key` | Char | Tùy chỉnh Xboss | - | - | - | - | - | auto_database_backup:188 | - |
| Amazon S3 Access Key | `aws_access_key` | Char | Tùy chỉnh Xboss | - | - | - | - | - | auto_database_backup:192 | - |
| Amazon S3 Secret Key | `aws_secret_access_key` | Char | Tùy chỉnh Xboss | - | - | - | - | - | auto_database_backup:195 | - |
| Bucket Name | `bucket_file_name` | Char | Tùy chỉnh Xboss | - | - | - | - | - | auto_database_backup:198 | - |
| File Name | `aws_folder_name` | Char | Tùy chỉnh Xboss | - | - | - | - | - | auto_database_backup:201 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `active` | field_default | - | auto_database_backup |
| `backup_format` | field_default | zip | auto_database_backup |
| `ftp_port` | field_default | 21 | auto_database_backup |
| `gdrive_redirect_uri` | compute | ['onedrive_redirect_uri', 'gdrive_redirect_uri'] | auto_database_backup |
| `hide_active` | onchange | ['backup_destination'] | auto_database_backup _onchange_back_up_local |
| `is_dropbox_token_generated` | compute | ['dropbox_refresh_token'] | auto_database_backup |
| `is_google_drive_token_generated` | compute | ['gdrive_access_token', 'gdrive_refresh_token'] | auto_database_backup |
| `is_onedrive_token_generated` | compute | ['onedrive_access_token', 'onedrive_refresh_token'] | auto_database_backup |
| `onedrive_redirect_uri` | compute | ['onedrive_redirect_uri', 'gdrive_redirect_uri'] | auto_database_backup |
| `sftp_port` | field_default | 22 | auto_database_backup |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_back_up_local` | backup_destination | hide_active | auto_database_backup/models/db_backup_configure.py:599 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `is_dropbox_token_generated` | `_compute_is_dropbox_token_generated` | Không | dropbox_refresh_token | auto_database_backup/models/db_backup_configure.py:329 |
| `is_onedrive_token_generated` | `_compute_is_onedrive_token_generated` | Không | onedrive_access_token, onedrive_refresh_token | auto_database_backup/models/db_backup_configure.py:322 |
| `is_google_drive_token_generated` | `_compute_is_google_drive_token_generated` | Không | gdrive_access_token, gdrive_refresh_token | auto_database_backup/models/db_backup_configure.py:335 |
| `onedrive_redirect_uri` | `_compute_redirect_uri` | Không | onedrive_redirect_uri, gdrive_redirect_uri | auto_database_backup/models/db_backup_configure.py:314 |
| `gdrive_redirect_uri` | `_compute_redirect_uri` | Không | onedrive_redirect_uri, gdrive_redirect_uri | auto_database_backup/models/db_backup_configure.py:314 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_backup_destination` | backup_destination | The boto3 python library is not installed, Amazon S3 features won't be fully available.; The dropbox python library is not installed, Dropbox features won't be fully available.; The nextcloud python library is not installed, Next Cloud features won't be fully available.; The paramiko python library is not installed, SFTP features won't be fully available. | auto_database_backup/models/db_backup_configure.py:206 |
| `_check_db_credentials` | db_name | Invalid Database Name!; Invalid Master Password! | auto_database_backup/models/db_backup_configure.py:552 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| - | `action_get_dropbox_auth_code` | object | - | - | - | auto_database_backup |
| - | `action_get_dropbox_auth_code` | object | - | - | - | auto_database_backup |
| - | `action_get_gdrive_auth_code` | object | - | - | - | auto_database_backup |
| - | `action_get_gdrive_auth_code` | object | - | - | - | auto_database_backup |
| - | `action_get_onedrive_auth_code` | object | - | - | - | auto_database_backup |
| - | `action_get_onedrive_auth_code` | object | - | - | - | auto_database_backup |
| Test Connection | `action_sftp_connection` | object | backup_destination not in ('ftp', 'sftp') | - | - | auto_database_backup |
| Test Connection | `action_nextcloud` | object | backup_destination != 'next_cloud' | - | - | auto_database_backup |
| Test Connection | `action_s3cloud` | object | backup_destination != 'amazon_s3' | - | - | auto_database_backup |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_check_backup_destination`
Decorator: `api.constrains('backup_destination')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | auto_database_backup | Tùy chỉnh Xboss | models/db_backup_configure.py:206 | Không | - | - | - | - | - | The boto3 python library is not installed, Amazon S3 features won't be fully available.; The dropbox python library is not installed, Dropbox features won't be fully available.; The nextcloud python l | - |

### `_check_db_credentials`
Decorator: `api.constrains('db_name')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | auto_database_backup | Tùy chỉnh Xboss | models/db_backup_configure.py:552 | Không | - | - | - | - | - | Invalid Database Name!; Invalid Master Password! | - |

### `_compute_is_dropbox_token_generated`
Decorator: `api.depends('dropbox_refresh_token')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | auto_database_backup | Tùy chỉnh Xboss | models/db_backup_configure.py:329 | Không | - | is_dropbox_token_generated | - | - | - | - | - |

### `_compute_is_google_drive_token_generated`
Decorator: `api.depends('gdrive_access_token', 'gdrive_refresh_token')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | auto_database_backup | Tùy chỉnh Xboss | models/db_backup_configure.py:335 | Không | - | is_google_drive_token_generated | - | - | - | - | - |

### `_compute_is_onedrive_token_generated`
Decorator: `api.depends('onedrive_access_token', 'onedrive_refresh_token')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | auto_database_backup | Tùy chỉnh Xboss | models/db_backup_configure.py:322 | Không | - | is_onedrive_token_generated | - | - | - | - | - |

### `_compute_redirect_uri`
Decorator: `api.depends('onedrive_redirect_uri', 'gdrive_redirect_uri')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | auto_database_backup | Tùy chỉnh Xboss | models/db_backup_configure.py:314 | Không | - | gdrive_redirect_uri, onedrive_redirect_uri | - | - | 1 | - | - |

### `_dump_db_manifest`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | auto_database_backup | Tùy chỉnh Xboss | models/db_backup_configure.py:1069 | Không | - | - | - | 1 | - | - | - |

### `_onchange_back_up_local`
Decorator: `api.onchange('backup_destination')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | auto_database_backup | Tùy chỉnh Xboss | models/db_backup_configure.py:599 | Không | - | hide_active | - | - | - | - | - |

### `_schedule_auto_backup`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | auto_database_backup | Tùy chỉnh Xboss | models/db_backup_configure.py:609 | Không | - | backup_filename, generated_exception | - | - | - | Please check the credentials before activation; Please check connection; Please check connection | ref auto_database_backup.mail_template_data_db_backup_successful,auto_database_backup.mail_template_data_db_backup_failed; send_mail; gọi dump_data,generate_gdrive_refresh_token,generate_onedrive_refr |

### `action_get_dropbox_auth_code`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | auto_database_backup | Tùy chỉnh Xboss | models/db_backup_configure.py:341 | Không | - | - | - | - | - | - | mở dropbox.auth.code |

### `action_get_gdrive_auth_code`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | auto_database_backup | Tùy chỉnh Xboss | models/db_backup_configure.py:382 | Không | - | - | - | - | 2 | - | mở ir.actions.act_url |

### `action_get_onedrive_auth_code`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | auto_database_backup | Tùy chỉnh Xboss | models/db_backup_configure.py:352 | Không | - | - | - | - | 2 | - | mở ir.actions.act_url |

### `action_nextcloud`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | auto_database_backup | Tùy chỉnh Xboss | models/db_backup_configure.py:260 | Không | - | active, hide_active | - | - | - | - | mở ir.actions.client,ir.actions.client,ir.actions.client |

### `action_s3cloud`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | auto_database_backup | Tùy chỉnh Xboss | models/db_backup_configure.py:217 | Không | - | active, hide_active | - | - | - | Bucket not found. Please check the bucket name and try again. | mở ir.actions.client,ir.actions.client |

### `action_sftp_connection`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | auto_database_backup | Tùy chỉnh Xboss | models/db_backup_configure.py:562 | Không | - | active, hide_active | - | - | - | SFTP Exception: %s; FTP Exception: %s | mở ir.actions.client |

### `dump_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | auto_database_backup | Tùy chỉnh Xboss | models/db_backup_configure.py:1022 | Không | - | - | - | - | - | Unauthorized database operation. Backups should only be available from the cron job. | ref auto_database_backup.ir_cron_auto_db_backup; gọi _dump_db_manifest |

### `generate_gdrive_refresh_token`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | auto_database_backup | Tùy chỉnh Xboss | models/db_backup_configure.py:472 | Không | - | gdrive_access_token, gdrive_token_validity | - | - | - | - | - |

### `generate_onedrive_refresh_token`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | auto_database_backup | Tùy chỉnh Xboss | models/db_backup_configure.py:410 | Không | - | onedrive_access_token, onedrive_refresh_token, onedrive_token_validity | - | - | 1 | - | - |

### `get_dropbox_auth_url`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | auto_database_backup | Tùy chỉnh Xboss | models/db_backup_configure.py:534 | Không | - | - | - | - | - | - | - |

### `get_gdrive_tokens`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | auto_database_backup | Tùy chỉnh Xboss | models/db_backup_configure.py:504 | Không | - | gdrive_access_token, gdrive_refresh_token, gdrive_token_validity | - | - | 1 | - | - |

### `get_onedrive_tokens`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | auto_database_backup | Tùy chỉnh Xboss | models/db_backup_configure.py:441 | Không | - | onedrive_access_token, onedrive_refresh_token, onedrive_token_validity | - | - | 1 | - | - |

### `set_dropbox_refresh_token`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | auto_database_backup | Tùy chỉnh Xboss | models/db_backup_configure.py:542 | Không | - | dropbox_refresh_token | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| db_backup_configure_action | Database Backup | tree,form | - | {'search_default_all': 1} | auto_database_backup |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| db_backup_configure_menu | Backup Configuration | db_backup_menu_root | - | auto_database_backup |

## Báo cáo in

không có

## Cron

| id | name | interval | active | code | module |
|---|---|---|---|---|---|
| ir_cron_auto_db_backup | Backup : Automatic Database Backup | 1 days | False | model._schedule_auto_backup() | auto_database_backup |

## Hành động tự động

không có

## Server action

không có

## Mẫu email

| id | name | subject | email_to | partner_to | module |
|---|---|---|---|---|---|
| mail_template_data_db_backup_successful | Database Backup: Notification Successful | Database Backup Successful: {{ object.db_name }} | {{ object.user_id.email_formatted }} | - | auto_database_backup |
| mail_template_data_db_backup_failed | Database Backup: Notification Failed | Database Backup Failed: {{ object.db_name }} | {{ object.user_id.email_formatted }} | - | auto_database_backup |

## Record rule

không có

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `base.group_erp_manager` | RWCD | auto_database_backup |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_erp_manager` | Access Rights | group_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| raw_sql | Cao | auto_database_backup/models/db_backup_configure.py:1069 _dump_db_manifest | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| sudo | Trung bình | auto_database_backup/models/db_backup_configure.py:314 _compute_redirect_uri | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | auto_database_backup/models/db_backup_configure.py:352 action_get_onedrive_auth_code | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | auto_database_backup/models/db_backup_configure.py:382 action_get_gdrive_auth_code | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | auto_database_backup/models/db_backup_configure.py:410 generate_onedrive_refresh_token | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | auto_database_backup/models/db_backup_configure.py:441 get_onedrive_tokens | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | auto_database_backup/models/db_backup_configure.py:504 get_gdrive_tokens | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | auto_database_backup/models/db_backup_configure.py:609 _schedule_auto_backup | Tham chiếu cứng: auto_database_backup.mail_template_data_db_backup_successful, auto_database_backup.mail_template_data_db_backup_failed |
| env_ref | Trung bình | auto_database_backup/models/db_backup_configure.py:1022 dump_data | Tham chiếu cứng: auto_database_backup.ir_cron_auto_db_backup |
| field_not_on_view | Thấp | auto_database_backup/models/db_backup_configure.py:129 | Trường backup_filename không có trên view nào đã quét |
| field_not_on_view | Thấp | auto_database_backup/models/db_backup_configure.py:131 | Trường generated_exception không có trên view nào đã quét |
| cron | Thông tin | auto_database_backup/data/ir_cron_data.xml | Cron Backup : Automatic Database Backup (1 days) |

## Trace luồng chức năng

Do Ollama viết từ code, chưa dev duyệt. Điểm không chứng minh được mang mức [?].

### Test Connection

- Điểm vào: Test Connection (hàm action_sftp_connection)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. auto_database_backup (models/db_backup_configure.py:562), Tùy chỉnh Xboss, không gọi super
- Trường được gán: active; hide_active
- Báo lỗi: SFTP Exception: %s; FTP Exception: %s
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Test Connection

- Điểm vào: Test Connection (hàm action_s3cloud)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. auto_database_backup (models/db_backup_configure.py:217), Tùy chỉnh Xboss, không gọi super
- Trường được gán: active; hide_active
- Báo lỗi: Bucket not found. Please check the bucket name and try again.
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Test Connection

- Điểm vào: Test Connection (hàm action_nextcloud)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. auto_database_backup (models/db_backup_configure.py:260), Tùy chỉnh Xboss, không gọi super
- Trường được gán: active; hide_active
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### action_get_onedrive_auth_code

- Điểm vào: action_get_onedrive_auth_code (hàm action_get_onedrive_auth_code)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. auto_database_backup (models/db_backup_configure.py:352), Tùy chỉnh Xboss, không gọi super
- Chạy quyền hệ thống (sudo) ở: auto_database_backup:352
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### action_get_gdrive_auth_code

- Điểm vào: action_get_gdrive_auth_code (hàm action_get_gdrive_auth_code)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. auto_database_backup (models/db_backup_configure.py:382), Tùy chỉnh Xboss, không gọi super
- Chạy quyền hệ thống (sudo) ở: auto_database_backup:382
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### action_get_dropbox_auth_code

- Điểm vào: action_get_dropbox_auth_code (hàm action_get_dropbox_auth_code)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. auto_database_backup (models/db_backup_configure.py:341), Tùy chỉnh Xboss, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]
