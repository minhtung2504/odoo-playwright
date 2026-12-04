# Hồ sơ kỹ thuật: `document.document`

Mô tả: Document  
Loại: model  
Kế thừa: `mail.thread`, `mail.activity.mixin`, `document.hash.qr.mixin`  
Thuộc tính: _description=Document

## Số liệu

- Trường: 82 (Xboss 82, chuẩn bị sửa 0)
- Hàm: 78 (ghi đè hàm chuẩn 0, ghi đè không gọi super 1)
- Nút: 7 (Xboss 7); báo cáo 1; cron 0; record rule 10
- Phát hiện: {'Cao': 1, 'Trung bình': 14, 'Thấp': 37, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_document_base | Tùy chỉnh Xboss | define | models/document_document.py:34 |
| xb_document_storage | Tùy chỉnh Xboss | extend | models/document_document.py:8 |
| xb_document_thumbnail | Tùy chỉnh Xboss | extend | models/document_document.py:13 |
| xb_document_type_url | Tùy chỉnh Xboss | extend | models/document_document.py:3 |
| xb_workflow | Tùy chỉnh Xboss | extend | models/document_document.py:5 |
| hotfix_xb_approval_27 | Tùy chỉnh Xboss | extend | models/document_document.py:5 |
| xb_office | Tùy chỉnh Xboss | extend | models/document_document.py:4 |
| cc1_document | Tùy chỉnh Xboss | extend | models/document_document.py:6 |
| hrr4_documentary | Tùy chỉnh Xboss | extend | models/document_document.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Attachment | `attachment_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | ir.attachment | xb_document_base:40 | - |
| - | `res_model` | Char | Tùy chỉnh Xboss | - | - | - | related `attachment_id.res_model` | - | xb_document_base:42 | - |
| - | `res_id` | Many2oneReference | Tùy chỉnh Xboss | - | - | - | related `attachment_id.res_id` | - | xb_document_base:43 | - |
| - | `mimetype` | Char | Tùy chỉnh Xboss | - | False | - | related `attachment_id.mimetype` | - | xb_document_base:45 | xb_document_type_url |
| - | `previewable_with_pdf` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_previewable_with_pdf` | - | xb_document_base:49 | - |
| - | `datas` | Binary | Tùy chỉnh Xboss | - | False | - | related `attachment_id.datas` | - | xb_document_base:50 | - |
| Checksum/SHA1 | `checksum` | Char | Tùy chỉnh Xboss | - | - | - | related `attachment_id.checksum` | - | xb_document_base:51 | - |
| Indexed Content | `index_content` | Text | Tùy chỉnh Xboss | - | - | - | related `attachment_id.index_content` | - | xb_document_base:52 | - |
| - | `name` | Char | Tùy chỉnh Xboss | True | False | - | related `attachment_id.name` | - | xb_document_base:55 | - |
| Description | `description` | Text | Tùy chỉnh Xboss | - | - | - | - | - | xb_document_base:56 | - |
| Type | `type` | Selection | Tùy chỉnh Xboss | - | - | - | compute `_compute_type` (lưu) | `url` = URL; `binary` = File; `group` = Group; `empty` = Request; `folder` = Folder | xb_document_base:57 | - |
| Workspace | `workspace_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | document.workspace | xb_document_base:63 | - |
| Tags | `tag_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | document.tag | xb_document_base:64 | - |
| Actions | `action_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_action_ids` | document.action | xb_document_base:65 | - |
| Owner | `owner_id` | Many2one | Tùy chỉnh Xboss | True | - | lambda self: self.env.user | - | res.users | xb_document_base:66 | - |
| URL | `url` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_document_base:67 | - |
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `workspace_id.company_id` | res.company | xb_document_base:68 | - |
| Favorited Users | `favorited_user_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | res.users | xb_document_base:69 | - |
| - | `is_favorited` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_favorited` | - | xb_document_base:70 | - |
| Active | `active` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | xb_document_base:71 | - |
| Youtube Video ID | `ytb_video_id` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_ytb_video_id` | - | xb_document_base:72 | - |
| Locked by | `lock_uid` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.users | xb_document_base:73 | - |
| Attachments | `attachment_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | ir.attachment | xb_document_base:75 | - |
| All Attachments (include trashed) | `all_attachment_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | ir.attachment | xb_document_base:76 | - |
| - | `source_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | document.source | xb_document_base:77 | - |
| Grouped Document | `grouping_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | document.document | xb_document_base:78 | - |
| Active logs | `document_log_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | document.log | xb_document_base:79 | - |
| - | `count_download` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_count_download` | - | xb_document_base:80 | - |
| All Sharing | `share_ids` | Many2many | Tùy chỉnh Xboss | - | True | - | - | document.share | xb_document_base:81 | - |
| Template | `is_template` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_document_base:82 | - |
| Code | `code` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_document_base:83 | - |
| - | `request_activity_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | mail.activity | xb_document_base:84 | - |
| Documents for version | `attachment_version_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | ir.attachment | xb_document_base:85 | - |
| Is illusion folder | `is_illusion_folder` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_document_base:87 | - |
| Illusion folder | `illusion_folder_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | document.workspace | xb_document_base:88 | - |
| Is illusion folder active | `is_illusion_active` | Boolean | Tùy chỉnh Xboss | - | True | - | related `illusion_folder_id.active` | - | xb_document_base:89 | - |
| Request Date Range | `request_date_range` | Integer | Tùy chỉnh Xboss | - | - | - | - | - | xb_document_base:90 | - |
| - | `document_count` | Integer | Tùy chỉnh Xboss | - | - | - | related `illusion_folder_id.document_count` | - | xb_document_base:91 | - |
| - | `count_file_size` | Float | Tùy chỉnh Xboss | - | - | - | related `illusion_folder_id.count_file_size` | - | xb_document_base:92 | - |
| - | `previous_workspace_before_trash_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | document.workspace | xb_document_base:93 | - |
| - | `file_size` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_file_size` | - | xb_document_base:95 | - |
| Readable Teams | `read_team_ids` | Many2many | Tùy chỉnh Xboss | - | - | lambda self: self._default_access_right('read_team_ids') | - | document.team | xb_document_base:102 | - |
| Teams Own Document Only | `specific_team_ids` | Many2many | Tùy chỉnh Xboss | - | - | lambda self: self._default_access_right('specific_team_ids') | - | document.team | xb_document_base:106 | - |
| All Readable Teams | `all_readable_team_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_all_readable_team_ids` (lưu) | document.team | xb_document_base:110 | - |
| Readable users | `read_user_ids` | Many2many | Tùy chỉnh Xboss | - | - | lambda self: self._default_read_user_ids() | - | res.users | xb_document_base:120 | - |
| Users Own Document Only | `specific_user_ids` | Many2many | Tùy chỉnh Xboss | - | - | lambda self: self._default_access_right('specific_user_ids') | - | res.users | xb_document_base:124 | - |
| All Readable Users | `all_readable_user_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_all_readable_user_ids` (lưu) | res.users | xb_document_base:128 | - |
| Readable Groups | `read_group_ids` | Many2many | Tùy chỉnh Xboss | - | - | lambda self: self._default_access_right('read_group_ids') | - | res.groups | xb_document_base:138 | - |
| Groups Own Document Only | `specific_group_ids` | Many2many | Tùy chỉnh Xboss | - | - | lambda self: self._default_access_right('specific_group_ids') | - | res.groups | xb_document_base:142 | - |
| All Readable Groups | `all_readable_group_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_all_readable_group_ids` (lưu) | res.groups | xb_document_base:146 | - |
| Can Edit | `user_can_write` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_user_can_write` | - | xb_document_base:151 | - |
| Can Read Data | `user_can_read_data` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_user_can_read_data` | - | xb_document_base:152 | - |
| Is Private | `is_private` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_private` (lưu) | - | xb_document_base:153 | - |
| Users Access | `document_user_access_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | document.user.access | xb_document_base:155 | - |
| Teams Access | `document_team_access_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | document.team.access | xb_document_base:156 | - |
| Properties | `document_properties` | Properties | Tùy chỉnh Xboss | - | - | - | - | - | xb_document_base:160 | - |
| Workspace Properties | `workspace_properties` | Properties | Tùy chỉnh Xboss | - | - | - | compute `_compute_workspace_properties` | - | xb_document_base:161 | - |
| Storage Type | `store_type` | Selection | Tùy chỉnh Xboss | - | - | - | compute `_compute_store_type` (lưu) | `DOCUMENT_STORE_TYPES` | xb_document_storage:11 | - |
| Storage Term (year) | `store_term` | Integer | Tùy chỉnh Xboss | - | - | 0 | - | - | xb_document_storage:12 | - |
| Storage status | `storage_status` | Selection | Tùy chỉnh Xboss | - | - | no | - | `no` = Not in storage; `in_storage` = In storage; `lend` = Lend | xb_document_storage:13 | - |
| Root storage location | `root_location_id` | Many2one | Tùy chỉnh Xboss | - | True | - | compute `_compute_location_id` (lưu) | document.location | xb_document_storage:18 | - |
| Storage Location | `location_id` | Many2one | Tùy chỉnh Xboss | - | True | - | compute `_compute_location_id` (lưu) | document.location | xb_document_storage:19 | - |
| Temp. Storage Location | `location_temp_id` | Many2one | Tùy chỉnh Xboss | - | False | - | - | document.location | xb_document_storage:20 | - |
| Location History | `location_history_ids` | One2many | Tùy chỉnh Xboss | - | True | - | - | document.location.history | xb_document_storage:22 | - |
| Storage Owner | `storage_owner_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | res.partner | xb_document_storage:23 | - |
| Holder | `holder_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | res.partner | xb_document_storage:24 | - |
| Transfer State | `state_transfer` | Selection | Tùy chỉnh Xboss | - | - | - | compute `_compute_state_transfer` (lưu) | `draft` = Draft; `transfer` = Transfer; `draft_lend` = Draft Lend; `lend` = Lend; `destroy` = Destroy | xb_document_storage:25 | - |
| - | `transfer_line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | document.transfer.line | xb_document_storage:32 | - |
| Expiry Date | `expiry_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_document_storage:33 | - |
| Thumbnail | `thumbnail` | Binary | Tùy chỉnh Xboss | - | - | - | - | - | xb_document_thumbnail:16 | - |
| Thumbnail Source Checksum | `thumbnail_checksum` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_document_thumbnail:21 | - |
| Thumbnail Status | `thumbnail_status` | Selection | Tùy chỉnh Xboss | - | - | - | - | `ok` = OK; `unsupported` = Unsupported; `failed` = Failed | xb_document_thumbnail:27 | - |
| Thumbnail Error | `thumbnail_error` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_document_thumbnail:37 | - |
| Requirement Documents | `requirement_document_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | workflow.requirement.document | xb_workflow:8 | hotfix_xb_approval_27 |
| - | `office_documentary_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | office.documentary | xb_office:7 | - |
| - | `document_type` | Many2one | Tùy chỉnh Xboss | - | - | - | - | office.documentary.type | xb_office:8 | - |
| - | `number_of_copy` | Integer | Tùy chỉnh Xboss | - | - | - | - | - | xb_office:9 | - |
| - | `summary` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_office:10 | - |
| - | `number_of_page` | Integer | Tùy chỉnh Xboss | - | - | - | - | - | xb_office:11 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `action_ids` | compute | ['workspace_id.action_ids'] | xb_document_base |
| `active` | field_default | True | xb_document_base |
| `active` | action_context | False | xb_document_base action_document_document_template_view |
| `all_readable_group_ids` | compute | ['write_group_ids', 'read_group_ids', 'specific_group_ids'] | xb_document_base |
| `all_readable_team_ids` | compute | ['write_team_ids', 'read_team_ids', 'specific_team_ids'] | xb_document_base |
| `all_readable_user_ids` | compute | ['write_user_ids', 'read_user_ids', 'specific_user_ids'] | xb_document_base |
| `attachment_id` | create_override | - | xb_document_base |
| `checksum` | related | attachment_id.checksum | - |
| `company_id` | related | workspace_id.company_id | - |
| `count_download` | compute | ['document_log_ids'] | xb_document_base |
| `count_file_size` | related | illusion_folder_id.count_file_size | - |
| `datas` | related | attachment_id.datas | - |
| `document_count` | related | illusion_folder_id.document_count | - |
| `file_size` | compute | ['attachment_id', 'attachment_id.store_fname'] | xb_document_base |
| `index_content` | related | attachment_id.index_content | - |
| `is_favorited` | compute | ['favorited_user_ids', 'uid'] | xb_document_base |
| `is_illusion_active` | related | illusion_folder_id.active | - |
| `is_private` | compute | ['workspace_id'] | xb_document_base |
| `is_template` | action_context | True | xb_document_base action_document_document_template_view |
| `location_id` | compute | ['location_history_ids', 'location_history_ids.date', 'location_history_ids.location_dst_id'] | xb_document_storage |
| `mimetype` | related | attachment_id.mimetype | - |
| `name` | related | attachment_id.name | - |
| `owner_id` | field_default | lambda self: self.env.user | xb_document_base |
| `previewable_with_pdf` | compute | ['mimetype'] | cc1_document |
| `read_group_ids` | field_default | lambda self: self._default_access_right('read_group_ids') | xb_document_base |
| `read_team_ids` | field_default | lambda self: self._default_access_right('read_team_ids') | xb_document_base |
| `read_user_ids` | field_default | lambda self: self._default_read_user_ids() | xb_document_base |
| `res_id` | related | attachment_id.res_id | - |
| `res_model` | related | attachment_id.res_model | - |
| `root_location_id` | compute | ['location_history_ids', 'location_history_ids.date', 'location_history_ids.location_dst_id'] | xb_document_storage |
| `specific_group_ids` | field_default | lambda self: self._default_access_right('specific_group_ids') | xb_document_base |
| `specific_team_ids` | field_default | lambda self: self._default_access_right('specific_team_ids') | xb_document_base |
| `specific_user_ids` | field_default | lambda self: self._default_access_right('specific_user_ids') | xb_document_base |
| `state_transfer` | compute | ['transfer_line_ids', 'transfer_line_ids.transfer_id', 'transfer_line_ids.transfer_id.type', 'transfer_line_ids.transfer_id.state'] | xb_document_storage |
| `storage_status` | field_default | no | xb_document_storage |
| `store_term` | field_default | - | xb_document_storage |
| `store_type` | compute | ['location_id', 'location_temp_id'] | xb_document_storage |
| `type` | compute | ['attachment_id.type', 'url', 'attachment_id.document_id', 'is_illusion_folder'] | xb_document_base |
| `user_can_read_data` | compute | ['uid', 'illusion_folder_id', 'attachment_id'] | xb_document_base |
| `user_can_write` | compute | ['uid', 'workspace_id', 'illusion_folder_id', 'is_illusion_folder'] | xb_document_base |
| `workspace_properties` | compute | ['illusion_folder_id.document_properties'] | xb_document_base |
| `write_group_ids` | field_default | lambda self: self._default_access_right('write_group_ids') | xb_document_base |
| `write_team_ids` | field_default | lambda self: self._default_access_right('write_team_ids') | xb_document_base |
| `write_user_ids` | field_default | lambda self: self._default_access_right('write_user_ids') | xb_document_base |
| `ytb_video_id` | compute | ['type', 'url'] | xb_document_base |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `previewable_with_pdf` | `_compute_previewable_with_pdf` | Không | mimetype | cc1_document/models/document_document.py:13 |
| `type` | `_compute_type` | Có | attachment_id.type, url, attachment_id.document_id, is_illusion_folder | xb_document_base/models/document_document.py:271 |
| `action_ids` | `_compute_action_ids` | Không | workspace_id.action_ids | xb_document_base/models/document_document.py:284 |
| `is_favorited` | `_compute_is_favorited` | Không | favorited_user_ids, uid | xb_document_base/models/document_document.py:345 |
| `ytb_video_id` | `_compute_ytb_video_id` | Không | type, url | xb_document_base/models/document_document.py:298 |
| `count_download` | `_compute_count_download` | Không | document_log_ids | xb_document_base/models/document_document.py:257 |
| `file_size` | `_compute_file_size` | Không | attachment_id, attachment_id.store_fname | xb_document_base/models/document_document.py:185 |
| `all_readable_team_ids` | `_compute_all_readable_team_ids` | Có | write_team_ids, read_team_ids, specific_team_ids | xb_document_base/models/document_document.py:170 |
| `all_readable_user_ids` | `_compute_all_readable_user_ids` | Có | write_user_ids, read_user_ids, specific_user_ids | xb_document_base/models/document_document.py:175 |
| `all_readable_group_ids` | `_compute_all_readable_group_ids` | Có | write_group_ids, read_group_ids, specific_group_ids | xb_document_base/models/document_document.py:180 |
| `user_can_write` | `_compute_user_can_write` | Không | uid, workspace_id, illusion_folder_id, is_illusion_folder | xb_document_base/models/document_document.py:200 |
| `user_can_read_data` | `_compute_user_can_read_data` | Không | uid, illusion_folder_id, attachment_id | xb_document_base/models/document_document.py:206 |
| `is_private` | `_compute_is_private` | Có | workspace_id | xb_document_base/models/document_document.py:213 |
| `workspace_properties` | `_compute_workspace_properties` | Không | illusion_folder_id.document_properties | xb_document_base/models/document_document.py:222 |
| `store_type` | `_compute_store_type` | Có | location_id, location_temp_id | xb_document_storage/models/document_document.py:75 |
| `root_location_id` | `_compute_location_id` | Có | location_history_ids, location_history_ids.date, location_history_ids.location_dst_id | xb_document_storage/models/document_document.py:69 |
| `location_id` | `_compute_location_id` | Có | location_history_ids, location_history_ids.date, location_history_ids.location_dst_id | xb_document_storage/models/document_document.py:69 |
| `state_transfer` | `_compute_state_transfer` | Có | transfer_line_ids, transfer_line_ids.transfer_id, transfer_line_ids.transfer_id.type, transfer_line_ids.transfer_id.state | xb_document_storage/models/document_document.py:40 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_unique_name` | name, workspace_id | - | hrr4_documentary/models/document_document.py:8 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| - | `open_resource_record` | object | not res_id and res_model in [False, 'document.document'] | - | - | xb_document_base |
| - | `action_unlink_record` | object | not res_id or res_model in [False, 'document.document'] | - | Do you really want to unlink this record? | xb_document_base |
| - | `open_resource_record` | object | not res_id or res_model in [False, 'document.document'] | - | - | xb_document_base |
| - | `action_put_to_private_document` | object | is_private | - | Are you sure? | xb_document_base |
| - | `action_put_to_normal_document` | object | not is_private | - | Are you sure? | xb_document_base |
| Regenerate Thumbnail | `action_regenerate_thumbnail` | object | not attachment_id | - | - | xb_document_thumbnail |
| - | `action_view_hash_qr_code` | object | - | - | - | cc1_document |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `unlink`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_base | Tùy chỉnh Xboss | models/document_document.py:447 | Có | 1/0 | - | - | - | - | - | - |
| 2 | xb_workflow | Tùy chỉnh Xboss | models/document_document.py:11 | Có | 1/0 | - | - | - | - | You cannot delete this file because it is required by a requirement document. | - |
| 3 | hotfix_xb_approval_27 | Tùy chỉnh Xboss | models/document_document.py:11 | Có | 1/0 | - | - | - | - | You cannot delete this file because it is required by a requirement document. | - |

### `_check_unique_name`
Decorator: `api.constrains('name', 'workspace_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_base | Tùy chỉnh Xboss | models/document_document.py:457 | Không | - | - | - | - | - | - | - |
| 2 | hrr4_documentary | Tùy chỉnh Xboss | models/document_document.py:8 | Không | - | - | - | - | - | - | - |

### `_compute_previewable_with_pdf`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_base | Tùy chỉnh Xboss | models/document_document.py:307 | Không | - | previewable_with_pdf | - | - | - | - | - |
| 2 | cc1_document | Tùy chỉnh Xboss | models/document_document.py:13 | Không | - | previewable_with_pdf | - | - | - | - | - |

### `_get_document_qr_code_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_base | Tùy chỉnh Xboss | models/document_document.py:230 | Không | - | - | - | - | 1 | - | - |
| 2 | xb_document_storage | Tùy chỉnh Xboss | models/document_document.py:142 | Có | 0/3 | location | - | - | 1 | - | - |

### `_get_qr_code_value`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_base | Tùy chỉnh Xboss | models/document_document.py:239 | Không | - | - | - | - | - | - | gọi _get_document_qr_code_data |
| 2 | cc1_document | Tùy chỉnh Xboss | models/document_document.py:59 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_base | Tùy chỉnh Xboss | models/document_document.py:312 | Có | 1/2 | attachment_id | tạo ?; tạo ir.attachment | - | 1 | - | gọi _prepare_attachment_vals |
| 2 | xb_document_thumbnail | Tùy chỉnh Xboss | models/document_document.py:40 | Có | 0/2 | - | tạo ? | - | - | - | - |

### `open_resource_record`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_base | Tùy chỉnh Xboss | models/document_document.py:562 | Không | - | - | - | - | - | - | mở self.res_model,ir.actions.act_url |
| 2 | xb_office | Tùy chỉnh Xboss | models/document_document.py:13 | Có | 0/2 | - | - | - | - | - | - |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_base | Tùy chỉnh Xboss | models/document_document.py:364 | Có | 6/5 | all_attachment_ids, attachment_id, res_id, res_model | tạo ir.attachment | - | - | - | message_post |
| 2 | xb_document_thumbnail | Tùy chỉnh Xboss | models/document_document.py:45 | Có | 0/2 | - | - | - | - | - | gọi _refresh_thumbnails |

### `_after_create_document_process`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_base | Tùy chỉnh Xboss | models/document_document.py:500 | Không | - | - | - | - | - | - | gọi _load_workspace_access |

### `_compute_action_ids`
Decorator: `api.depends('workspace_id.action_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_base | Tùy chỉnh Xboss | models/document_document.py:284 | Không | - | action_ids | - | - | - | - | - |

### `_compute_all_readable_group_ids`
Decorator: `api.depends('write_group_ids', 'read_group_ids', 'specific_group_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_base | Tùy chỉnh Xboss | models/document_document.py:180 | Không | - | all_readable_group_ids | - | - | - | - | - |

### `_compute_all_readable_team_ids`
Decorator: `api.depends('write_team_ids', 'read_team_ids', 'specific_team_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_base | Tùy chỉnh Xboss | models/document_document.py:170 | Không | - | all_readable_team_ids | - | - | - | - | - |

### `_compute_all_readable_user_ids`
Decorator: `api.depends('write_user_ids', 'read_user_ids', 'specific_user_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_base | Tùy chỉnh Xboss | models/document_document.py:175 | Không | - | all_readable_user_ids | - | - | - | - | - |

### `_compute_count_download`
Decorator: `api.depends('document_log_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_base | Tùy chỉnh Xboss | models/document_document.py:257 | Không | - | count_download | - | - | - | - | - |

### `_compute_display_name`
Decorator: `api.depends('illusion_folder_id', 'illusion_folder_id.name', 'illusion_folder_id.code')`, `api.depends_context('lang')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_base | Tùy chỉnh Xboss | models/document_document.py:263 | Không | - | - | - | - | - | - | - |

### `_compute_file_size`
Decorator: `api.depends('attachment_id', 'attachment_id.store_fname')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_base | Tùy chỉnh Xboss | models/document_document.py:185 | Không | - | file_size | - | - | - | - | - |

### `_compute_is_favorited`
Decorator: `api.depends('favorited_user_ids')`, `api.depends_context('uid')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_base | Tùy chỉnh Xboss | models/document_document.py:345 | Không | - | is_favorited | - | - | - | - | - |

### `_compute_is_private`
Decorator: `api.depends('workspace_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_base | Tùy chỉnh Xboss | models/document_document.py:213 | Không | - | is_private | - | - | - | - | - |

### `_compute_location_id`
Decorator: `api.depends('location_history_ids', 'location_history_ids.date', 'location_history_ids.location_dst_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_storage | Tùy chỉnh Xboss | models/document_document.py:69 | Không | - | location_id | - | - | - | - | gọi _get_last_history |

### `_compute_state_transfer`
Decorator: `api.depends('transfer_line_ids', 'transfer_line_ids.transfer_id', 'transfer_line_ids.transfer_id.type', 'transfer_line_ids.transfer_id.state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_storage | Tùy chỉnh Xboss | models/document_document.py:40 | Không | - | state_transfer | - | - | - | - | - |

### `_compute_store_type`
Decorator: `api.depends('location_id', 'location_temp_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_storage | Tùy chỉnh Xboss | models/document_document.py:75 | Không | - | store_type | - | - | - | - | - |

### `_compute_type`
Decorator: `api.depends('attachment_id.type', 'url', 'attachment_id.document_id', 'is_illusion_folder')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_base | Tùy chỉnh Xboss | models/document_document.py:271 | Không | - | type | - | - | - | - | - |

### `_compute_user_can_read_data`
Decorator: `api.depends_context('uid')`, `api.depends('illusion_folder_id', 'attachment_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_base | Tùy chỉnh Xboss | models/document_document.py:206 | Không | - | user_can_read_data | - | - | 1 | - | - |

### `_compute_user_can_write`
Decorator: `api.depends_context('uid')`, `api.depends('workspace_id', 'illusion_folder_id', 'is_illusion_folder')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_base | Tùy chỉnh Xboss | models/document_document.py:200 | Không | - | user_can_write | - | - | - | - | - |

### `_compute_workspace_properties`
Decorator: `api.depends('illusion_folder_id.document_properties')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_base | Tùy chỉnh Xboss | models/document_document.py:222 | Không | - | workspace_properties | - | - | - | - | - |

### `_compute_ytb_video_id`
Decorator: `api.depends('type', 'url')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_base | Tùy chỉnh Xboss | models/document_document.py:298 | Không | - | ytb_video_id | - | - | - | - | gọi _extract_youtube_video_id |

### `_default_access_right`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_base | Tùy chỉnh Xboss | models/document_document.py:641 | Không | - | - | - | - | - | - | - |

### `_default_read_user_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_base | Tùy chỉnh Xboss | models/document_document.py:637 | Không | - | - | - | - | - | - | - |

### `_ensure_set_physical_document`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_storage | Tùy chỉnh Xboss | models/document_document.py:91 | Không | - | - | - | - | - | Storage location is required to set physical storage !; You are not allowed to access to this storage location ! | - |

### `_extract_youtube_video_id`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_base | Tùy chỉnh Xboss | models/document_document.py:533 | Không | - | - | - | - | - | - | - |

### `_generate_thumbnail_one`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_thumbnail | Tùy chỉnh Xboss | models/document_document.py:76 | Không | - | thumbnail, thumbnail_checksum, thumbnail_error, thumbnail_status | - | - | 1 | - | gọi _thumb_from_image_bytes,_thumb_from_pdf_bytes,write |

### `_generate_thumbnails`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_thumbnail | Tùy chỉnh Xboss | models/document_document.py:72 | Không | - | - | - | - | - | - | - |

### `_get_convertible_pdf_quick_preview_link`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_document | Tùy chỉnh Xboss | models/document_document.py:54 | Không | - | - | - | - | - | - | - |

### `_get_data_sync_to_illusion_folder`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_base | Tùy chỉnh Xboss | models/document_document.py:439 | Không | - | - | - | - | - | - | - |

### `_get_document_quick_preview_link`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_document | Tùy chỉnh Xboss | models/document_document.py:17 | Không | - | - | - | - | - | - | gọi _get_convertible_pdf_quick_preview_link,_get_image_quick_preview_link,_get_pdf_quick_preview_link,_get_text_quick_preview_link,_is_convertible_pdf_previewable_file,_is_image_previewable_file |

### `_get_image_quick_preview_link`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_document | Tùy chỉnh Xboss | models/document_document.py:44 | Không | - | - | - | - | - | - | - |

### `_get_last_history`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_storage | Tùy chỉnh Xboss | models/document_document.py:84 | Không | - | - | - | - | - | - | - |

### `_get_last_transfer`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_storage | Tùy chỉnh Xboss | models/document_document.py:87 | Không | - | - | - | - | - | - | gọi _get_last_history |

### `_get_main_attachment_datas`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_base | Tùy chỉnh Xboss | models/document_document.py:681 | Không | - | - | - | - | - | - | - |

### `_get_pdf_quick_preview_link`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_document | Tùy chỉnh Xboss | models/document_document.py:50 | Không | - | - | - | - | - | - | - |

### `_get_share_readable_fields`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_base | Tùy chỉnh Xboss | models/document_document.py:634 | Không | - | - | - | - | - | - | - |

### `_get_text_quick_preview_link`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_document | Tùy chỉnh Xboss | models/document_document.py:47 | Không | - | - | - | - | - | - | - |

### `_inverse_is_favorited`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_base | Tùy chỉnh Xboss | models/document_document.py:350 | Không | - | favorited_user_ids | - | - | 1 | - | - |

### `_is_convertible_pdf_previewable_file`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_document | Tùy chỉnh Xboss | models/document_document.py:41 | Không | - | - | - | - | - | - | - |

### `_is_image_previewable_file`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_document | Tùy chỉnh Xboss | models/document_document.py:32 | Không | - | - | - | - | - | - | - |

### `_is_pdf_previewable_file`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_document | Tùy chỉnh Xboss | models/document_document.py:38 | Không | - | - | - | - | - | - | - |

### `_is_text_previewable_file`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_document | Tùy chỉnh Xboss | models/document_document.py:35 | Không | - | - | - | - | - | - | - |

### `_load_workspace_access`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_base | Tùy chỉnh Xboss | models/document_document.py:503 | Không | - | - | - | - | - | - | gọi write |

### `_mail_track`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_base | Tùy chỉnh Xboss | models/document_document.py:579 | Có | 0/2 | - | tạo ? | - | - | - | - |

### `_prepare_attachment_vals`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_base | Tùy chỉnh Xboss | models/document_document.py:474 | Không | - | - | - | - | - | - | - |

### `_prepare_document_code`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_base | Tùy chỉnh Xboss | models/document_document.py:654 | Không | - | - | - | - | - | - | - |

### `_prepare_init_location_history_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_document | Tùy chỉnh Xboss | models/document_document.py:64 | Không | - | - | - | - | - | - | - |

### `_prepare_upload_document_value`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_base | Tùy chỉnh Xboss | models/document_document.py:488 | Không | - | - | - | - | - | - | - |

### `_process_activities`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_base | Tùy chỉnh Xboss | models/document_document.py:648 | Không | - | - | - | - | - | - | - |

### `_put_to_storage_location`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_document | Tùy chỉnh Xboss | models/document_document.py:76 | Không | - | - | tạo document.location.history | - | - | - | gọi _prepare_init_location_history_data,_update_storage_info_from_history |

### `_refresh_thumbnails`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_thumbnail | Tùy chỉnh Xboss | models/document_document.py:52 | Không | - | - | - | - | - | - | - |

### `_remove_documents`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_base | Tùy chỉnh Xboss | models/document_document.py:726 | Không | - | active, is_illusion_active | - | - | 4 | - | _message_log |

### `_restore_documents`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_base | Tùy chỉnh Xboss | models/document_document.py:767 | Không | - | active, is_illusion_active | - | - | 2 | - | _message_log |

### `_search_panel_sanitized_parent_hierarchy`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_base | Tùy chỉnh Xboss | models/document_document.py:624 | Có | 1/0 | - | - | - | - | - | - |

### `_set_physical_document`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_storage | Tùy chỉnh Xboss | models/document_document.py:99 | Không | - | - | - | - | - | - | gọi write |

### `_sync_to_illusion_folder`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_base | Tùy chỉnh Xboss | models/document_document.py:434 | Không | - | - | - | - | 1 | - | gọi _get_data_sync_to_illusion_folder |

### `_thumb_from_image_bytes`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_thumbnail | Tùy chỉnh Xboss | models/document_document.py:134 | Không | - | - | - | - | - | - | - |

### `_thumb_from_pdf_bytes`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_thumbnail | Tùy chỉnh Xboss | models/document_document.py:148 | Không | - | - | - | - | - | - | gọi _thumb_from_image_bytes |

### `_tm_track_create_unlink`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_document | Tùy chỉnh Xboss | models/document_document.py:91 | Có | 1/0 | - | - | - | - | - | - |

### `_update_document_code`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_base | Tùy chỉnh Xboss | models/document_document.py:657 | Không | - | code | - | - | - | - | gọi _prepare_document_code,write |

### `_update_main_attachment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_base | Tùy chỉnh Xboss | models/document_document.py:662 | Không | - | db_datas, store_fname | - | - | - | - | - |

### `_update_storage_info_from_history`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_storage | Tùy chỉnh Xboss | models/document_document.py:121 | Không | - | - | - | - | - | - | gọi _get_last_history,write |

### `action_grant_access_permissions`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_base | Tùy chỉnh Xboss | models/document_document.py:829 | Không | - | - | - | - | - | - | ref xb_document_base.document_document_view_form_access_permission; mở document.document |

### `action_put_to_normal_document`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_base | Tùy chỉnh Xboss | models/document_document.py:849 | Không | - | is_private | - | - | - | - | mở ir.actions.client; gọi write |

### `action_put_to_private_document`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_base | Tùy chỉnh Xboss | models/document_document.py:841 | Không | - | is_private | - | - | - | - | mở ir.actions.client; gọi write |

### `action_regenerate_thumbnail`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_thumbnail | Tùy chỉnh Xboss | models/document_document.py:63 | Không | - | thumbnail_checksum, thumbnail_error, thumbnail_status | - | - | - | - | gọi _generate_thumbnails,write |

### `action_set_physical_document`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_storage | Tùy chỉnh Xboss | models/document_document.py:152 | Không | - | context, name, views | - | - | - | - | ref xb_document_storage.action_document_wizard_set_physical_storage |

### `action_unlink_record`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_base | Tùy chỉnh Xboss | models/document_document.py:559 | Không | - | - | - | - | - | - | - |

### `open_file`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_base | Tùy chỉnh Xboss | models/document_document.py:820 | Không | - | - | - | - | - | - | mở document.document |

### `search_panel_select_range`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_base | Tùy chỉnh Xboss | models/document_document.py:599 | Có | 3/2 | values | - | - | - | - | - |

### `toggle_favorited`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_base | Tùy chỉnh Xboss | models/document_document.py:360 | Không | - | favorited_user_ids | - | - | 1 | - | - |

### `toggle_lock`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_base | Tùy chỉnh Xboss | models/document_document.py:805 | Không | - | lock_uid | - | - | - | - | - |

### `update_schedule_activity`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_document_base | Tùy chỉnh Xboss | models/document_document.py:507 | Không | - | - | - | - | 1 | - | activity_schedule |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_document_document_template_view | Documents template | tree,kanban,form | [('active','=',False),('is_template','=',True)] | {'default_is_template': True, 'default_active': False} | xb_document_base |
| document_document_action | Documents | kanban,tree | [             '\|',             '&',             ('active', '=', True),             ('is_illusion_folder', '=', False),             '&',             '&',             ('active', '=', False),            | {} | xb_document_base |
| document_document_action_with_search_compact | Documents | kanban,tree | [             '\|',             '&',             ('active', '=', True),             ('is_illusion_folder', '=', False),             '&',             '&',             ('active', '=', False),            | {} | xb_document_base |
| document_document_add_link_action | Add a Link | form | - | {'form_view_ref': 'xb_document_base.document_document_add_link_view_form'} | xb_document_base |
| document_document_action_quick_view | Documents | tree,form | - | {'create': False} | cc1_document |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| document_document_template_menu | Documents Template | xb_document_base.document_master_data_menu_root | xb_document_base.document_group_manager | xb_document_base |
| document_document_menu | Documents | xb_document_base.document_menu_root | - | xb_document_base |

## Báo cáo in

| id | name | report_type | report_name | paperformat | module |
|---|---|---|---|---|---|
| action_report_document_document_qr_code | Document Report QR Code | qweb-html | xb_document_base.report_document_document_qr_code | - | xb_document_base |

## Cron

không có

## Hành động tự động

không có

## Server action

| id | name | state | binding | module |
|---|---|---|---|---|
| document_document_action_server_grant_access | Grant Access Permission | code | - | xb_document_base |
| ir_actions_server_show_document | Show Document | code | - | xb_document_base |

## Mẫu email

không có

## Record rule

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| document_document_rule_multi_company | Document: Multi-company | [('company_id', 'in', company_ids + [False])] | - | - | xb_document_base |
| document_document_rule_for_private_document | Document: Private | [             '\|',             ('is_private', '=', False),             '\|',             '\|',             ('owner_id', '=', user.id),             ('all_readable_team_ids.member_ids', 'in', [user.id] | - | {'read': 'True', 'write': 'False', 'create': 'False', 'unlink': 'False'} | xb_document_base |
| document_document_rule_internal_write | Document Document: internal user writable | ['\|', '\|', '\|',             ('owner_id', '=', user.id),             ('write_team_ids.member_ids', 'in', [user.id]),             ('write_user_ids', 'in', [user.id]),             ('write_group_ids',  | ['base.group_user'] | {'read': 'True', 'write': 'True', 'create': 'True', 'unlink': 'True'} | xb_document_base |
| document_document_rule_internal_read | Document Document: internal user readable | ['\|', '\|',             ('read_team_ids.member_ids', 'in', [user.id]),             ('read_user_ids', 'in', [user.id]),             ('read_group_ids', 'in', user.groups_id.ids)] | ['base.group_user'] | {'read': 'True', 'write': 'False', 'create': 'False', 'unlink': 'False'} | xb_document_base |
| document_document_rule_internal_specific | Document Document: internal user specific | ['\|', '\|', '\|',             ('owner_id', '=', user.id),             ('specific_team_ids.member_ids', 'in', [user.id]),             ('specific_user_ids', 'in', [user.id]),             ('specific_gro | ['base.group_user'] | {'read': 'True', 'write': 'True', 'create': 'True', 'unlink': 'True'} | xb_document_base |
| document_document_rule_user | Document Document: Document Officer | [(1, '=', 1)] | ['xb_document_base.document_group_user'] | {'read': 'True', 'write': 'True', 'create': 'True', 'unlink': 'True'} | xb_document_base |
| document_document_rule_document_view_all_user | Document Document: Group View Only(All) | [(1, '=', 1)] | ['xb_document_base.document_group_view_all_user'] | {'read': 'True', 'write': 'False', 'create': 'False', 'unlink': 'False'} | xb_document_base |
| document_document_rule_write_document_view_all_user | Document Document: Write For Group View Only(All) | ['\|', '\|',             ('workspace_id.write_team_ids.member_ids', 'in', [user.id]),             ('workspace_id.write_user_ids', 'in', [user.id]),             ('workspace_id.write_group_ids', 'in', u | ['xb_document_base.document_group_view_all_user'] | {'read': 'True', 'write': 'True', 'create': 'True', 'unlink': 'False'} | xb_document_base |
| documents_document_storage_user_rule | Documents.document: storage user rule | [                 '\|',                     ('location_id.control_group_ids', 'in', [g.id for g in user.groups_id]),                     ('location_id.user_id', '=', user.id)             ] | ['xb_document_storage.group_document_storage_user'] | {'read': 'True', 'write': 'True', 'create': 'True', 'unlink': 'False'} | xb_document_storage |
| documents_document_storage_manager_rule | Documents.document: storage manager rule | [(1,'=',1)] | ['xb_document_storage.group_document_storage_manager'] | - | xb_document_storage |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `base.group_user` | RWCD | xb_document_base |
| `document_group_manager` | RWCD | xb_document_base |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |
| `xb_document_base.document_group_user` | Officer | base.group_user |
| `xb_document_base.document_group_view_all_user` | View Only(All) | base.group_user |
| `xb_document_base.document_group_manager` | Administrator | document_group_user |
| `project.base.group_user` | - | group_project_milestone |
| `xb_document_storage.group_document_storage_user` | Storage User | xb_document_storage.group_document_storage_dest_location |
| `xb_document_storage.group_document_storage_manager` | Storage Manager | xb_document_storage.group_document_storage_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| override_without_super | Cao | cc1_document/models/document_document.py:59 _get_qr_code_value | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| sudo | Trung bình | xb_document_base/models/document_document.py:206 _compute_user_can_read_data | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_document_base/models/document_document.py:230 _get_document_qr_code_data | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_document_storage/models/document_document.py:142 _get_document_qr_code_data | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_document_base/models/document_document.py:312 create | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_document_base/models/document_document.py:350 _inverse_is_favorited | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_document_base/models/document_document.py:360 toggle_favorited | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_document_base/models/document_document.py:434 _sync_to_illusion_folder | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_document_base/models/document_document.py:507 update_schedule_activity | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_document_base/models/document_document.py:726 _remove_documents | Chạy quyền hệ thống (4 chỗ) |
| sudo | Trung bình | xb_document_base/models/document_document.py:767 _restore_documents | Chạy quyền hệ thống (2 chỗ) |
| env_ref | Trung bình | xb_document_base/models/document_document.py:829 action_grant_access_permissions | Tham chiếu cứng: xb_document_base.document_document_view_form_access_permission |
| env_ref | Trung bình | xb_document_storage/models/document_document.py:152 action_set_physical_document | Tham chiếu cứng: xb_document_storage.action_document_wizard_set_physical_storage |
| sudo | Trung bình | xb_document_thumbnail/models/document_document.py:76 _generate_thumbnail_one | Chạy quyền hệ thống (1 chỗ) |
| sensitive_button_no_group | Trung bình | xb_document_base/views/document_document_views.xml document_document_view_tree | Nút action_unlink_record (action_unlink_record) không giới hạn nhóm trên view |
| todo_debug | Thấp | xb_document_base/models/document_document.py:364 write | Có TODO/FIXME hoặc lệnh print |
| field_not_on_view | Thấp | xb_document_base/models/document_document.py:68 | Trường company_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_document_base/models/document_document.py:69 | Trường favorited_user_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_document_base/models/document_document.py:75 | Trường attachment_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_document_base/models/document_document.py:76 | Trường all_attachment_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_document_base/models/document_document.py:77 | Trường source_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_document_base/models/document_document.py:78 | Trường grouping_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_document_base/models/document_document.py:79 | Trường document_log_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_document_base/models/document_document.py:80 | Trường count_download không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_document_base/models/document_document.py:81 | Trường share_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_document_base/models/document_document.py:83 | Trường code không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_document_base/models/document_document.py:84 | Trường request_activity_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_document_base/models/document_document.py:85 | Trường attachment_version_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_document_base/models/document_document.py:90 | Trường request_date_range không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_document_base/models/document_document.py:91 | Trường document_count không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_document_base/models/document_document.py:92 | Trường count_file_size không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_document_base/models/document_document.py:93 | Trường previous_workspace_before_trash_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_document_base/models/document_document.py:95 | Trường file_size không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_document_base/models/document_document.py:106 | Trường specific_team_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_document_base/models/document_document.py:110 | Trường all_readable_team_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_document_base/models/document_document.py:124 | Trường specific_user_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_document_base/models/document_document.py:128 | Trường all_readable_user_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_document_base/models/document_document.py:142 | Trường specific_group_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_document_base/models/document_document.py:146 | Trường all_readable_group_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_document_base/models/document_document.py:155 | Trường document_user_access_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_document_base/models/document_document.py:156 | Trường document_team_access_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_document_storage/models/document_document.py:11 | Trường store_type không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_document_storage/models/document_document.py:12 | Trường store_term không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_document_storage/models/document_document.py:20 | Trường location_temp_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_document_storage/models/document_document.py:25 | Trường state_transfer không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_document_storage/models/document_document.py:32 | Trường transfer_line_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_workflow/models/document_document.py:8 | Trường requirement_document_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_office/models/document_document.py:7 | Trường office_documentary_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_office/models/document_document.py:8 | Trường document_type không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_office/models/document_document.py:9 | Trường number_of_copy không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_office/models/document_document.py:10 | Trường summary không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_office/models/document_document.py:11 | Trường number_of_page không có trên view nào đã quét |

## Trace luồng chức năng

Do Ollama viết từ code, chưa dev duyệt. Điểm không chứng minh được mang mức [?].

### open_resource_record

- Điểm vào: open_resource_record (hàm open_resource_record)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_document_base (models/document_document.py:562), Tùy chỉnh Xboss, không gọi super
  2. xb_office (models/document_document.py:13), Tùy chỉnh Xboss, gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### action_unlink_record

- Điểm vào: action_unlink_record (hàm action_unlink_record)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_document_base (models/document_document.py:559), Tùy chỉnh Xboss, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Regenerate Thumbnail

- Điểm vào: Regenerate Thumbnail (hàm action_regenerate_thumbnail)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_document_thumbnail (models/document_document.py:63), Tùy chỉnh Xboss, không gọi super
- Hàm phụ được gọi: _generate_thumbnails; write
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### action_put_to_private_document

- Điểm vào: action_put_to_private_document (hàm action_put_to_private_document)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_document_base (models/document_document.py:841), Tùy chỉnh Xboss, không gọi super
- Hàm phụ được gọi: write
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### action_put_to_normal_document

- Điểm vào: action_put_to_normal_document (hàm action_put_to_normal_document)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_document_base (models/document_document.py:849), Tùy chỉnh Xboss, không gọi super
- Hàm phụ được gọi: write
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Xóa

- Điểm vào: Xóa (hàm unlink)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_document_base (models/document_document.py:447), Tùy chỉnh Xboss, gọi super
  2. xb_workflow (models/document_document.py:11), Tùy chỉnh Xboss, gọi super
  3. hotfix_xb_approval_27 (models/document_document.py:11), Tùy chỉnh Xboss, gọi super
- Báo lỗi: You cannot delete this file because it is required by a requirement document.
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Tạo mới

- Điểm vào: Tạo mới (hàm create)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_document_base (models/document_document.py:312), Tùy chỉnh Xboss, gọi super
  2. xb_document_thumbnail (models/document_document.py:40), Tùy chỉnh Xboss, gọi super
- Tạo bản ghi: ir.attachment
- Hàm phụ được gọi: _prepare_attachment_vals
- Chạy quyền hệ thống (sudo) ở: xb_document_base:312
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Lưu thay đổi

- Điểm vào: Lưu thay đổi (hàm write)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_document_base (models/document_document.py:364), Tùy chỉnh Xboss, gọi super
  2. xb_document_thumbnail (models/document_document.py:45), Tùy chỉnh Xboss, gọi super
- Trường được gán: all_attachment_ids; attachment_id; res_id; res_model
- Tạo bản ghi: ir.attachment
- Tác động phụ: message_post
- Hàm phụ được gọi: _refresh_thumbnails
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]
