# Hồ sơ kỹ thuật: `knowledge.article`

Mô tả: Knowledge Article  
Loại: model  
Kế thừa: `mail.thread`, `mail.activity.mixin`, `html.field.history.mixin`, `website.published.mixin`, `website.searchable.mixin`  
Thuộc tính: _description=Knowledge Article, _order=favorite_count desc, write_date desc, id desc, _parent_store=True

## Số liệu

- Trường: 53 (Xboss 53, chuẩn bị sửa 0)
- Hàm: 110 (ghi đè hàm chuẩn 0, ghi đè không gọi super 1)
- Nút: 8 (Xboss 8); báo cáo 0; cron 0; record rule 7
- Phát hiện: {'Cao': 5, 'Trung bình': 28, 'Thấp': 16, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_knowledge | Tùy chỉnh Xboss | define | models/knowledge_article.py:26 |
| xb_knowledge | Tùy chỉnh Xboss | extend | populate/knowledge_article.py:10 |
| ai_knowledge | Tùy chỉnh Xboss | extend | models/knowledge_article.py:4 |
| xb_knowledge_multicompany | Tùy chỉnh Xboss | extend | models/knowledge_article.py:7 |
| xb_website_knowledge | Tùy chỉnh Xboss | extend | models/knowledge_article.py:8 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `active` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | xb_knowledge:39 | - |
| Title | `name` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_knowledge:40 | - |
| Body | `body` | Html | Tùy chỉnh Xboss | - | - | - | - | - | xb_knowledge:41 | - |
| Emoji | `icon` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_knowledge:42 | - |
| Article cover | `cover_image_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | knowledge.cover | xb_knowledge:43 | - |
| Cover url | `cover_image_url` | Char | Tùy chỉnh Xboss | - | - | - | related `cover_image_id.attachment_url` | - | xb_knowledge:44 | - |
| Cover vertical offset | `cover_image_position` | Float | Tùy chỉnh Xboss | - | - | - | - | - | xb_knowledge:45 | - |
| Locked | `is_locked` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_knowledge:46 | - |
| Full width | `full_width` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_knowledge:50 | - |
| Article URL | `article_url` | Char | Tùy chỉnh Xboss | - | True | - | compute `_compute_article_url` | - | xb_knowledge:54 | - |
| Internal Permission | `internal_permission` | Selection | Tùy chỉnh Xboss | False | - | - | - | `write` = Can edit; `read` = Can read; `none` = Restricted | xb_knowledge:56 | - |
| Inherited Permission | `inherited_permission` | Selection | Tùy chỉnh Xboss | - | - | - | compute `_compute_inherited_permission` (lưu) | `write` = Can edit; `read` = Can read; `none` = Restricted | xb_knowledge:61 | - |
| Inherited Permission Parent Article | `inherited_permission_parent_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `_compute_inherited_permission` (lưu) | knowledge.article | xb_knowledge:66 | - |
| Members Information | `article_member_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | knowledge.article.member | xb_knowledge:70 | - |
| Has Access | `user_has_access` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_user_has_access` | - | xb_knowledge:73 | - |
| Can the user join? | `user_has_access_parent_path` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_user_has_access_parent_path` | - | xb_knowledge:76 | - |
| Has Write Access | `user_has_write_access` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_user_has_write_access` | - | xb_knowledge:80 | - |
| Can Read | `user_can_read` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_user_can_read` | - | xb_knowledge:83 | - |
| Can Edit | `user_can_write` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_user_can_write` | - | xb_knowledge:84 | - |
| User permission | `user_permission` | Selection | Tùy chỉnh Xboss | - | - | - | compute `_compute_user_permission` | `write` = write; `read` = read; `none` = none | xb_knowledge:85 | - |
| Parent Article | `parent_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | knowledge.article | xb_knowledge:90 | - |
| - | `parent_path` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_knowledge:95 | - |
| Child Articles and Items | `child_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | knowledge.article | xb_knowledge:96 | - |
| Is the parent an Item? | `has_item_parent` | Boolean | Tùy chỉnh Xboss | - | - | - | related `parent_id.is_article_item` | - | xb_knowledge:99 | - |
| Has article item children? | `has_item_children` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_has_article_children` | - | xb_knowledge:100 | - |
| Has normal article children? | `has_article_children` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_has_article_children` | - | xb_knowledge:101 | - |
| Desyncronized with parents | `is_desynchronized` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_knowledge:102 | - |
| Sequence | `sequence` | Integer | Tùy chỉnh Xboss | - | - | 0 | - | - | xb_knowledge:105 | - |
| Menu Article | `root_article_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `_compute_root_article_id` (lưu) | knowledge.article | xb_knowledge:109 | - |
| Is Item? | `is_article_item` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_knowledge:114 | - |
| Item Stage | `stage_id` | Many2one | Tùy chỉnh Xboss | - | False | - | compute `_compute_stage_id` (lưu) | knowledge.article.stage | xb_knowledge:115 | - |
| Section | `category` | Selection | Tùy chỉnh Xboss | - | - | - | compute `_compute_category` (lưu) | `workspace` = Workspace; `private` = Private; `shared` = Shared | xb_knowledge:120 | - |
| Last Edited by | `last_edition_uid` | Many2one | Tùy chỉnh Xboss | - | True | - | - | res.users | xb_knowledge:126 | - |
| Last Edited on | `last_edition_date` | Datetime | Tùy chỉnh Xboss | - | True | - | - | - | xb_knowledge:128 | - |
| Is Favorited | `is_user_favorite` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_user_favorite` | - | xb_knowledge:131 | - |
| User Favorite Sequence | `user_favorite_sequence` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_user_favorite` | - | xb_knowledge:135 | - |
| Favorite Articles | `favorite_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | knowledge.article.favorite | xb_knowledge:136 | - |
| #Is Favorite | `favorite_count` | Integer | Tùy chỉnh Xboss | - | - | 0 | compute `_compute_favorite_count` (lưu) | - | xb_knowledge:140 | - |
| Can everyone see the Article? | `is_article_visible_by_everyone` | Boolean | Tùy chỉnh Xboss | - | False | - | compute `_compute_is_article_visible_by_everyone` (lưu) | - | xb_knowledge:144 | - |
| Can the user see the article? | `is_article_visible` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_article_visible` | - | xb_knowledge:148 | - |
| Trashed | `to_delete` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_knowledge:153 | - |
| Deletion Date | `deletion_date` | Date | Tùy chỉnh Xboss | - | - | - | compute `_compute_deletion_date` | - | xb_knowledge:158 | - |
| Article Item Properties | `article_properties_definition` | PropertiesDefinition | Tùy chỉnh Xboss | - | - | - | - | - | xb_knowledge:160 | - |
| Properties | `article_properties` | Properties | Tùy chỉnh Xboss | - | - | - | - | - | xb_knowledge:161 | - |
| Is Template | `is_template` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_knowledge:164 | - |
| Template Body | `template_body` | Text | Tùy chỉnh Xboss | - | - | - | - | - | xb_knowledge:165 | - |
| Template Category | `template_category_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `_compute_template_category_id` (lưu) | knowledge.article.template.category | xb_knowledge:166 | - |
| Template Category Sequence | `template_category_sequence` | Integer | Tùy chỉnh Xboss | - | - | - | related `template_category_id.sequence` | - | xb_knowledge:168 | - |
| Template Description | `template_description` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_knowledge:169 | - |
| Template Title | `template_name` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_knowledge:170 | - |
| Template Preview | `template_preview` | Html | Tùy chỉnh Xboss | - | - | - | compute `_compute_template_preview` | - | xb_knowledge:171 | - |
| Template Sequence | `template_sequence` | Integer | Tùy chỉnh Xboss | - | - | - | - | - | xb_knowledge:172 | - |
| Shared with Companies | `company_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_company_ids` (lưu) | res.company | xb_knowledge_multicompany:10 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `active` | field_default | True | xb_knowledge |
| `article_url` | compute | - | xb_knowledge |
| `body` | create_override | - | xb_knowledge |
| `category` | compute | ['root_article_id.internal_permission', 'root_article_id.article_member_ids.permission'] | xb_knowledge |
| `company_ids` | compute | ['parent_id.company_ids'] | xb_knowledge_multicompany |
| `cover_image_url` | related | cover_image_id.attachment_url | - |
| `deletion_date` | compute | ['to_delete', 'write_date'] | xb_knowledge |
| `favorite_count` | field_default | - | xb_knowledge |
| `favorite_count` | compute | ['favorite_ids'] | xb_knowledge |
| `has_article_children` | compute | ['child_ids', 'child_ids.is_article_item'] | xb_knowledge |
| `has_item_children` | compute | ['child_ids', 'child_ids.is_article_item'] | xb_knowledge |
| `has_item_parent` | related | parent_id.is_article_item | - |
| `inherited_permission` | compute | ['parent_id', 'parent_id.inherited_permission_parent_id', 'internal_permission'] | xb_knowledge |
| `inherited_permission_parent_id` | compute | ['parent_id', 'parent_id.inherited_permission_parent_id', 'internal_permission'] | xb_knowledge |
| `internal_permission` | create_override | - | xb_knowledge |
| `is_article_visible` | compute | ['is_article_visible_by_everyone', 'article_member_ids', 'root_article_id.article_member_ids', 'uid'] | xb_knowledge |
| `is_article_visible_by_everyone` | compute | ['root_article_id.is_article_visible_by_everyone'] | xb_knowledge |
| `is_template` | action_context | True | xb_knowledge knowledge_article_template_action |
| `is_user_favorite` | compute | ['uid', 'favorite_ids.user_id'] | xb_knowledge |
| `last_edition_date` | create_override | - | xb_knowledge |
| `last_edition_uid` | create_override | - | xb_knowledge |
| `parent_id` | create_override | - | xb_knowledge |
| `root_article_id` | compute | ['parent_id', 'parent_id.root_article_id'] | xb_knowledge |
| `sequence` | field_default | - | xb_knowledge |
| `sequence` | create_override | - | xb_knowledge |
| `stage_id` | compute | ['parent_id', 'is_article_item'] | xb_knowledge |
| `template_category_id` | compute | ['parent_id'] | xb_knowledge |
| `template_category_sequence` | related | template_category_id.sequence | - |
| `template_preview` | compute | ['template_body'] | xb_knowledge |
| `user_can_read` | compute | ['uid', 'user_has_access'] | xb_knowledge |
| `user_can_write` | compute | ['uid', 'user_has_write_access'] | xb_knowledge |
| `user_favorite_sequence` | compute | ['uid', 'favorite_ids.user_id'] | xb_knowledge |
| `user_has_access` | compute | ['uid', 'user_permission'] | xb_knowledge |
| `user_has_access_parent_path` | compute | ['uid', 'user_has_access', 'parent_id.user_has_access_parent_path'] | xb_knowledge |
| `user_has_write_access` | compute | ['uid', 'user_permission'] | xb_knowledge |
| `user_permission` | compute | ['uid', 'internal_permission', 'article_member_ids.partner_id', 'article_member_ids.permission'] | xb_knowledge |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `article_url` | `_compute_article_url` | Không | - | xb_knowledge/models/knowledge_article.py:258 |
| `inherited_permission` | `_compute_inherited_permission` | Có | parent_id, parent_id.inherited_permission_parent_id, internal_permission | xb_knowledge/models/knowledge_article.py:346 |
| `inherited_permission_parent_id` | `_compute_inherited_permission` | Có | parent_id, parent_id.inherited_permission_parent_id, internal_permission | xb_knowledge/models/knowledge_article.py:346 |
| `user_has_access` | `_compute_user_has_access` | Không | uid, user_permission | xb_knowledge/models/knowledge_article.py:422 |
| `user_has_access_parent_path` | `_compute_user_has_access_parent_path` | Không | uid, user_has_access, parent_id.user_has_access_parent_path | xb_knowledge/models/knowledge_article.py:472 |
| `user_has_write_access` | `_compute_user_has_write_access` | Không | uid, user_permission | xb_knowledge/models/knowledge_article.py:483 |
| `user_can_read` | `_compute_user_can_read` | Không | uid, user_has_access | xb_knowledge/models/knowledge_article.py:522 |
| `user_can_write` | `_compute_user_can_write` | Không | uid, user_has_write_access | xb_knowledge/models/knowledge_article.py:536 |
| `user_permission` | `_compute_user_permission` | Không | uid, internal_permission, article_member_ids.partner_id, article_member_ids.permission | xb_knowledge/models/knowledge_article.py:392 |
| `has_item_children` | `_compute_has_article_children` | Không | child_ids, child_ids.is_article_item | xb_knowledge/models/knowledge_article.py:266 |
| `has_article_children` | `_compute_has_article_children` | Không | child_ids, child_ids.is_article_item | xb_knowledge/models/knowledge_article.py:266 |
| `root_article_id` | `_compute_root_article_id` | Có | parent_id, parent_id.root_article_id | xb_knowledge/models/knowledge_article.py:276 |
| `stage_id` | `_compute_stage_id` | Có | parent_id, is_article_item | xb_knowledge/models/knowledge_article.py:302 |
| `category` | `_compute_category` | Có | root_article_id.internal_permission, root_article_id.article_member_ids.permission | xb_knowledge/models/knowledge_article.py:548 |
| `is_user_favorite` | `_compute_is_user_favorite` | Không | uid, favorite_ids.user_id | xb_knowledge/models/knowledge_article.py:580 |
| `user_favorite_sequence` | `_compute_is_user_favorite` | Không | uid, favorite_ids.user_id | xb_knowledge/models/knowledge_article.py:580 |
| `favorite_count` | `_compute_favorite_count` | Có | favorite_ids | xb_knowledge/models/knowledge_article.py:570 |
| `is_article_visible_by_everyone` | `_compute_is_article_visible_by_everyone` | Có | root_article_id.is_article_visible_by_everyone | xb_knowledge/models/knowledge_article.py:666 |
| `is_article_visible` | `_compute_is_article_visible` | Không | is_article_visible_by_everyone, article_member_ids, root_article_id.article_member_ids, uid | xb_knowledge/models/knowledge_article.py:616 |
| `deletion_date` | `_compute_deletion_date` | Không | to_delete, write_date | xb_knowledge/models/knowledge_article.py:673 |
| `template_category_id` | `_compute_template_category_id` | Có | parent_id | xb_knowledge/models/knowledge_article.py:323 |
| `template_preview` | `_compute_template_preview` | Không | template_body | xb_knowledge/models/knowledge_article.py:341 |
| `company_ids` | `_compute_company_ids` | Có | parent_id.company_ids | xb_knowledge_multicompany/models/knowledge_article.py:24 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_is_writable` | internal_permission, article_member_ids | The article '%s' needs at least one member with 'Write' access. | xb_knowledge/models/knowledge_article.py:210 |
| `_check_parent_id_recursion` | parent_id | Articles %s cannot be updated as this would create a recursive hierarchy. | xb_knowledge/models/knowledge_article.py:226 |
| `_check_template_hierarchy` | is_template, parent_id | "%(article_name)s" is a template and can not be a child of an article ("%(parent_article_name)s").; "%(article_name)s" is an article and can not be a child of a template ("%(parent_article_name)s")." | xb_knowledge/models/knowledge_article.py:235 |
| `_check_template_deletion` | - | You are not allowed to delete a template. | xb_knowledge/models/knowledge_article.py:950 |
| `_unlink_sources` | - | - | ai_knowledge/models/knowledge_article.py:8 |
| SQL `check_permission_on_root` | check(parent_id IS NOT NULL OR internal_permission IS NOT NULL) | Root articles must have internal permission. | xb_knowledge/models/knowledge_article.py:26 |
| SQL `check_permission_on_desync` | check(is_desynchronized IS NOT TRUE OR internal_permission IS NOT NULL) | Desynchronized articles must have internal permission. | xb_knowledge/models/knowledge_article.py:26 |
| SQL `check_desync_on_root` | check(parent_id IS NOT NULL OR is_desynchronized IS NOT TRUE) | Root articles cannot be desynchronized. | xb_knowledge/models/knowledge_article.py:26 |
| SQL `check_article_item_parent` | check(is_article_item IS NOT TRUE OR parent_id IS NOT NULL) | Article items must have a parent. | xb_knowledge/models/knowledge_article.py:26 |
| SQL `check_trash` | check(to_delete IS NOT TRUE or active IS NOT TRUE) | Trashed articles must be archived. | xb_knowledge/models/knowledge_article.py:26 |
| SQL `check_template_category_on_root` | check(is_template IS NOT TRUE OR parent_id IS NOT NULL OR template_category_id IS NOT NULL) | Root templates must have a category. | xb_knowledge/models/knowledge_article.py:26 |
| SQL `check_template_name_required` | check(is_template IS NOT TRUE OR template_name IS NOT NULL) | Templates should have a name. | xb_knowledge/models/knowledge_article.py:26 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Send to Trash | `action_send_to_trash` | object | - | - | - | xb_knowledge |
|   | `action_toggle_favorite` | object | not is_user_favorite | - | - | xb_knowledge |
|   | `action_toggle_favorite` | object | is_user_favorite | - | - | xb_knowledge |
| Restore | `action_unarchive` | object | - | - | - | xb_knowledge |
|   | `action_toggle_favorite` | object | not is_user_favorite | - | - | xb_knowledge |
|   | `action_toggle_favorite` | object | is_user_favorite | - | - | xb_knowledge |
|   | `action_toggle_favorite` | object | not is_user_favorite | - | - | xb_knowledge |
|   | `action_toggle_favorite` | object | is_user_favorite | - | - | xb_knowledge |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_get_read_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:1003 | Không | - | - | - | - | - | - | - |
| 2 | xb_website_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:17 | Có | 0/0 | - | - | - | - | - | - |

### `_read_group_stage_ids`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:996 | Không | - | - | - | - | - | - | - |
| 2 | xb_website_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:47 | Có | 0/1 | - | - | - | 4 | - | - |

### `_action_archive_articles`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:1264 | Không | - | - | - | - | - | - | gọi _detach_unwritable_descendants |

### `_add_members`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:1823 | Không | - | article_member_ids | - | - | 1 | - | gọi _add_members_command |

### `_add_members_command`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:1843 | Không | - | - | - | - | - | You have to be editor on %(article_name)s to add members.; Only internal users are allowed to alter memberships. | - |

### `_check_is_writable`
Decorator: `api.constrains('internal_permission', 'article_member_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:210 | Không | - | - | - | - | - | The article '%s' needs at least one member with 'Write' access. | - |

### `_check_parent_id_recursion`
Decorator: `api.constrains('parent_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:226 | Không | - | - | - | - | - | Articles %s cannot be updated as this would create a recursive hierarchy. | - |

### `_check_template_deletion`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:950 | Không | - | - | - | - | - | You are not allowed to delete a template. | - |

### `_check_template_hierarchy`
Decorator: `api.constrains('is_template', 'parent_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:235 | Không | - | - | - | - | - | "%(article_name)s" is a template and can not be a child of an article ("%(parent_article_name)s").; "%(article_name)s" is an article and can not be a child of a template ("%(parent_article_name)s")." | - |

### `_compute_article_url`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:258 | Không | - | article_url | - | - | - | - | - |

### `_compute_category`
Decorator: `api.depends('root_article_id.internal_permission', 'root_article_id.article_member_ids.permission')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:548 | Không | - | category | - | - | - | - | - |

### `_compute_company_ids`
Decorator: `api.depends('parent_id.company_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge_multicompany | Tùy chỉnh Xboss | models/knowledge_article.py:24 | Không | - | company_ids | - | - | - | - | - |

### `_compute_deletion_date`
Decorator: `api.depends('to_delete', 'write_date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:673 | Không | - | deletion_date | - | - | 1 | - | - |

### `_compute_display_name`
Decorator: `api.depends('icon')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:1060 | Không | - | - | - | - | - | - | gọi _get_no_icon_placeholder |

### `_compute_favorite_count`
Decorator: `api.depends('favorite_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:570 | Không | - | favorite_count | - | - | - | - | - |

### `_compute_has_article_children`
Decorator: `api.depends('child_ids', 'child_ids.is_article_item')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:266 | Không | - | has_article_children, has_item_children | - | - | - | - | - |

### `_compute_inherited_permission`
Decorator: `api.depends('parent_id', 'parent_id.inherited_permission_parent_id', 'internal_permission')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:346 | Không | - | inherited_permission, inherited_permission_parent_id | - | - | - | Articles %s cannot be updated as this would create a recursive hierarchy. | - |

### `_compute_is_article_visible`
Decorator: `api.depends('is_article_visible_by_everyone', 'article_member_ids', 'root_article_id.article_member_ids')`, `api.depends_context('uid')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:616 | Không | - | is_article_visible | - | - | - | - | - |

### `_compute_is_article_visible_by_everyone`
Decorator: `api.depends('root_article_id.is_article_visible_by_everyone')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:666 | Không | - | is_article_visible_by_everyone | - | - | - | - | - |

### `_compute_is_user_favorite`
Decorator: `api.depends_context('uid')`, `api.depends('favorite_ids.user_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:580 | Không | - | is_user_favorite, user_favorite_sequence | - | - | - | - | - |

### `_compute_root_article_id`
Decorator: `api.depends('parent_id', 'parent_id.root_article_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:276 | Không | - | root_article_id | - | - | - | Articles %s cannot be updated as this would create a recursive hierarchy. | - |

### `_compute_stage_id`
Decorator: `api.depends('parent_id', 'is_article_item')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:302 | Không | - | stage_id | - | - | - | - | - |

### `_compute_template_category_id`
Decorator: `api.depends('parent_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:323 | Không | - | - | - | - | - | - | gọi _propagate_template_category_id |

### `_compute_template_preview`
Decorator: `api.depends('template_body')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:341 | Không | - | template_preview | - | - | - | - | - |

### `_compute_user_can_read`
Decorator: `api.depends_context('uid')`, `api.depends('user_has_access')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:522 | Không | - | user_can_read | - | - | - | - | gọi _get_read_domain |

### `_compute_user_can_write`
Decorator: `api.depends_context('uid')`, `api.depends('user_has_write_access')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:536 | Không | - | user_can_write | - | - | - | - | - |

### `_compute_user_has_access`
Decorator: `api.depends_context('uid')`, `api.depends('user_permission')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:422 | Không | - | user_has_access | - | - | - | - | - |

### `_compute_user_has_access_parent_path`
Decorator: `api.depends_context('uid')`, `api.depends('user_has_access', 'parent_id.user_has_access_parent_path')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:472 | Không | - | user_has_access_parent_path | - | - | - | - | - |

### `_compute_user_has_write_access`
Decorator: `api.depends_context('uid')`, `api.depends('user_permission')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:483 | Không | - | user_has_write_access | - | - | - | - | - |

### `_compute_user_permission`
Decorator: `api.depends_context('uid')`, `api.depends('internal_permission', 'article_member_ids.partner_id', 'article_member_ids.permission')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:392 | Không | - | user_permission | - | - | - | - | gọi _get_internal_permission,_get_partner_member_permissions |

### `_compute_website_url`
Decorator: `api.depends('article_url')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_website_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:13 | Không | - | - | - | - | - | - | - |

### `_copy_access_from_parents_commands`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:1902 | Không | - | - | - | - | - | - | gọi _get_article_member_permissions |

### `_desync_access_from_parents_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:1874 | Không | - | - | - | - | - | - | gọi _copy_access_from_parents_commands |

### `_detach_unwritable_descendants`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:1936 | Không | - | article_member_ids, internal_permission, is_desynchronized, parent_id | - | - | 1 | - | - |

### `_extract_icon_from_name`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:2675 | Không | - | - | - | - | - | - | - |

### `_gc_trashed_articles`
Decorator: `api.autovacuum`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:1020 | Không | - | - | - | - | 1 | - | - |

### `_generate_internal_permission`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | populate/knowledge_article.py:185 | Không | - | - | - | - | - | - | - |

### `_get_ancestor_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:2689 | Không | - | - | - | - | - | - | - |

### `_get_article_member_permissions`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:2196 | Không | - | - | - | 1 | - | - | - |

### `_get_common_copied_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:1108 | Không | - | - | - | - | - | - | - |

### `_get_descendants`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:2751 | Không | - | - | - | - | - | - | - |

### `_get_first_accessible_article`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:2714 | Không | - | - | - | - | - | - | gọi _get_read_domain |

### `_get_internal_permission`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:2109 | Không | - | - | - | 1 | - | - | - |

### `_get_invite_url`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:2709 | Không | - | - | - | - | - | - | - |

### `_get_max_sequence_inside_parents`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:1449 | Không | - | - | - | - | 1 | - | - |

### `_get_no_icon_placeholder`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:1065 | Không | - | - | - | - | - | - | - |

### `_get_partner_member_permissions`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:2154 | Không | - | - | - | 1 | - | - | - |

### `_get_portal_write_fields_allowlist`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:1009 | Không | - | - | - | - | - | - | - |

### `_get_versioned_fields`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:34 | Không | - | - | - | - | - | - | - |

### `_has_write_member`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:2072 | Không | - | - | - | - | - | - | - |

### `_inverse_company_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge_multicompany | Tùy chỉnh Xboss | models/knowledge_article.py:28 | Không | - | - | - | - | - | - | - |

### `_inverse_template_category_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:326 | Không | - | - | - | - | - | - | gọi _propagate_template_category_id |

### `_mail_track`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:2355 | Có | 0/2 | - | - | - | - | - | - |

### `_move_and_make_private`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:1990 | Không | - | article_member_ids, internal_permission | - | - | 1 | You are not allowed to make '%(article_name)s' private.; You are not allowed to move '%(article_name)s' under '%(parent_name)s'. | gọi _detach_unwritable_descendants |

### `_name_search`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:1075 | Có | 0/5 | - | - | - | - | - | gọi _extract_icon_from_name,_get_no_icon_placeholder |

### `_notify_get_recipients_groups`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:2398 | Có | 0/4 | - | - | - | - | - | - |

### `_populate`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | populate/knowledge_article.py:28 | Có | 1/0 | - | tạo res.users | - | - | - | ref base.group_portal |

### `_populate_article_factories`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | populate/knowledge_article.py:51 | Không | - | - | - | - | - | - | gọi _generate_internal_permission,_prepare_children_articles,_prepare_favorites,_prepare_member_ids |

### `_populate_factories`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | populate/knowledge_article.py:41 | Không | - | - | - | - | - | - | gọi _populate_article_factories |

### `_prepare_children_articles`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | populate/knowledge_article.py:148 | Không | - | - | - | - | - | - | gọi _populate_article_factories |

### `_prepare_favorites`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | populate/knowledge_article.py:81 | Không | - | - | - | - | - | - | ref base.user_admin |

### `_prepare_member_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | populate/knowledge_article.py:199 | Không | - | - | - | - | - | - | ref base.user_admin |

### `_propagate_template_category_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:329 | Không | - | template_category_id | - | - | - | - | - |

### `_remove_member`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:1768 | Không | - | article_member_ids | - | - | 3 | Trying to remove wrong member.; Only internal users are allowed to remove memberships.; You have to be editor on %(article_name)s to remove or exclude member %(member_name)s. | gọi _desync_access_from_parents_values,action_archive |

### `_render_template`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:2617 | Không | - | - | - | - | - | - | ref xml_id |

### `_resequence`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:1397 | Có | 6/0 | sequence | - | - | - | - | - |

### `_search_get_detail`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_website_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:27 | Không | - | - | - | - | - | - | - |

### `_search_is_article_visible`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:642 | Không | - | - | - | - | - | Unsupported search operation | - |

### `_search_is_user_favorite`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:599 | Không | - | - | - | - | 2 | Unsupported search operation on favorite articles | - |

### `_search_user_has_access`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:431 | Không | - | - | - | - | - | Unsupported search operator | - |

### `_search_user_has_write_access`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:492 | Không | - | - | - | - | - | Unsupported search operator | - |

### `_send_invite_mail`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:2364 | Không | - | - | - | - | - | - | message_notify |

### `_send_trash_notifications`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:2420 | Không | - | - | - | - | 1 | - | message_notify |

### `_set_internal_permission`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:1670 | Không | - | internal_permission, is_desynchronized | - | - | 1 | You have to be editor on %(article_name)s to change its internal permission. | gọi _add_members,_desync_access_from_parents_values,write |

### `_set_member_permission`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:1711 | Không | - | article_member_ids | - | - | 2 | You have to be editor on %(article_name)s to modify members permissions.; Only internal users are allowed to alter memberships. | gọi _add_members,_desync_access_from_parents_values |

### `_unlink_sources`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | ai_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:8 | Không | - | - | - | - | - | - | - |

### `_update_article_references`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:1121 | Không | - | active_id, body, default_parent_id | - | - | - | - | - |

### `action_archive`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:1032 | Không | - | - | - | - | - | - | **ghi đè không super**; gọi _action_archive_articles |

### `action_article_archive`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:1254 | Không | - | - | - | - | - | - | gọi action_archive |

### `action_clone`
Decorator: `api.returns('self', lambda value: value.id)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:1181 | Không | - | article_properties, internal_permission, is_article_item, parent_id | tạo ? | - | - | - | gọi _get_common_copied_data,action_make_private_copy,create |

### `action_home_page`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:1206 | Không | - | - | - | - | - | The Article you are trying to access has been deleted | gọi _get_first_accessible_article |

### `action_join`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:1325 | Không | - | - | - | - | 2 | - | gọi action_home_page |

### `action_make_private_copy`
Decorator: `api.returns('self', lambda value: value.id)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:1155 | Không | - | article_member_ids, internal_permission, parent_id | tạo ? | - | - | - | gọi _get_common_copied_data,create |

### `action_send_to_trash`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:1258 | Không | - | - | - | - | - | - | gọi _action_archive_articles |

### `action_set_lock`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:1227 | Không | - | is_locked | - | - | - | - | - |

### `action_set_unlock`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:1230 | Không | - | is_locked | - | - | - | - | - |

### `action_toggle_favorite`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:1233 | Không | - | favorite_ids | - | - | 2 | You cannot add or remove this article to your favorites | - |

### `action_unarchive`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:1289 | Có | 2/4 | is_desynchronized, parent_id, to_delete | - | - | 2 | "%(article_item_name)s" is an Article Item from "%(article_name)s" and cannot be restored on its own. Contact the owner of "%(article_name)s" to have it restored instead. | - |

### `action_unarchive_article`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:1283 | Không | - | - | - | - | - | - | gọi action_unarchive |

### `apply_template`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:2492 | Không | - | article_properties, article_properties_definition, body, cover_image_id, full_width, icon, name | tạo knowledge.article.stage; tạo knowledge.article | - | 1 | - | ref xml_id |

### `article_create`
Decorator: `api.model`, `api.returns('knowledge.article', lambda article: article.id)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:1467 | Không | - | article_member_ids, article_properties, internal_permission, name | tạo ? | - | - | Cannot create an article under article %(parent_name)s which is a non-private parent | gọi create |

### `copy`
Decorator: `api.returns('self', lambda value: value.id)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:955 | Có | 2/0 | - | - | - | - | - | - |

### `copy_batch`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:973 | Không | - | - | tạo ? | - | - | - | gọi create |

### `copy_data`
Decorator: `api.returns(None, lambda value: value[0])`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:962 | Có | 1/0 | - | - | - | - | - | - |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:756 | Có | 10/4 | body, internal_permission, last_edition_date, last_edition_uid, parent_id, sequence | tạo ?; tạo ? | - | 1 | You are not allowed to create a new template.; Only internal users are allowed to create workspace root articles.; You cannot create an article under articles on which you cannot write | gọi _get_max_sequence_inside_parents |

### `create_article_from_template`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:2486 | Không | - | - | - | - | - | - | - |

### `create_default_item_stages`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:2656 | Không | - | - | tạo knowledge.article.stage | - | - | - | - |

### `get_backend_menu_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_website_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:23 | Không | - | - | - | - | - | - | ref knowledge.knowledge_menu_root |

### `get_empty_list_help`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:2756 | Có | 0/6 | - | - | - | 1 | - | - |

### `get_sidebar_articles`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:2800 | Không | - | - | - | - | 2 | - | gọi _get_ancestor_ids,get_visible_articles |

### `get_user_sorted_articles`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:1515 | Không | - | - | - | 1 | - | - | gọi _get_no_icon_placeholder |

### `get_valid_parent_options`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:2734 | Không | - | - | - | - | - | - | - |

### `get_visible_articles`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:2776 | Không | - | - | - | - | - | - | - |

### `invite_members`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:1646 | Không | - | article_member_ids | - | - | 2 | - | gọi _add_members,_add_members_command,_send_invite_mail |

### `move_to`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:1344 | Không | - | internal_permission, is_desynchronized, sequence | - | - | - | The destination placement of %(article_name)s is ambiguous, you should specify the category.; Cannot move %(article_name)s as a root of the 'shared' section since access rights can not be inferred wit | gọi _move_and_make_private,write |

### `name_create`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:1036 | Có | 1/2 | - | tạo ? | - | - | - | gọi _extract_icon_from_name,create |

### `restore_article_access`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:1609 | Không | - | article_member_ids, internal_permission, is_desynchronized | - | - | 1 | You have to be editor on %(article_name)s to restore it.; Only internal users are allowed to restore the original article access information. | - |

### `search_fetch`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:692 | Có | 0/13 | - | - | - | - | - | - |

### `set_is_article_visible_by_everyone`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:1756 | Không | - | is_article_visible_by_everyone | - | - | - | - | gọi _add_members,write |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/knowledge_article.py:893 | Có | 6/2 | last_edition_date, last_edition_uid, sequence | - | - | 1 | You are not allowed to update a template.; You are not allowed to update the type of a article or a template.; Only internal users are allowed to modify this information.; You cannot move an article u | gọi _get_max_sequence_inside_parents,_get_portal_write_fields_allowlist |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| knowledge_article_action_trashed | Trash | tree,form,kanban | [('is_template', '=', False)] | {'search_default_filter_trashed':1} | xb_knowledge |
| knowledge_article_action | Articles | tree,kanban,form | [('is_template', '=', False)] | {'search_default_filter_not_is_article_item': 1} | xb_knowledge |
| knowledge_article_action_form | Articles | form | [('is_template', '=', False)] | - | xb_knowledge |
| knowledge_article_action_form_show_resolved | Articles | form | - | {'show_resolved_threads': True} | xb_knowledge |
| knowledge_article_item_action | Article Items | tree,kanban,form | [('parent_id', '=', active_id), ('is_article_item', '=', True)] | - | xb_knowledge |
| knowledge_article_action_item_calendar | Article Items | calendar | [('parent_id', '=', active_id), ('is_article_item', '=', True)] | - | xb_knowledge |
| knowledge_article_item_action_stages | Article Items | kanban,tree,form | [('parent_id', '=', active_id), ('is_article_item', '=', True)] | - | xb_knowledge |
| knowledge_article_template_action | Article Templates | tree,form | [('is_template', '=', True)] | {             'search_default_filter_not_is_article_item': 1,             'default_is_template': True         } | xb_knowledge |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| knowledge_menu_article | Search | knowledge_menu_root | - | xb_knowledge |
| knowledge_article_menu_trashed | Trashed | knowledge_menu_configuration | base.group_system | xb_knowledge |
| knowledge_article_template_menu | Templates | knowledge_menu_technical | base.group_system | xb_knowledge |

## Báo cáo in

không có

## Cron

không có

## Hành động tự động

không có

## Server action

| id | name | state | binding | module |
|---|---|---|---|---|
| ir_actions_server_knowledge_home_page | Articles | code | - | xb_knowledge |

## Mẫu email

không có

## Record rule

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| rule_knowledge_article_system | Articles: System = CRUD on all articles | [(1, '=', 1)] | ['base.group_system'] | - | xb_knowledge |
| rule_knowledge_article_users_read | Articles: users/portal: read based on access | [('user_has_access', '=', True)] | ['base.group_user', 'base.group_portal'] | {'write': 'False', 'create': 'False', 'unlink': 'False'} | xb_knowledge |
| rule_knowledge_article_users_write | Articles: users/portal: write based on flag | [('user_has_write_access', '=', True)] | ['base.group_user', 'base.group_portal'] | {'read': 'False'} | xb_knowledge |
| rule_knowledge_article_multicompany | Knowledge Article: Users/Portal - filter by company (read) | ['\|', ('company_ids', 'in', company_ids),('company_ids', '=', False)] | - | - | xb_knowledge_multicompany |
| rule_knowledge_article_users_read | Articles: users/portal: published gives read access | [('website_published', '=', True)] | ['base.group_user', 'base.group_portal'] | {'write': 'False', 'create': 'False', 'unlink': 'False'} | xb_website_knowledge |
| rule_knowledge_article_public_users_read | Articles: public: published gives read access | [('website_published', '=', True)] | ['base.group_public'] | {'write': 'False', 'create': 'False', 'unlink': 'False'} | xb_website_knowledge |
| knowledge_article_rule_for_iso | ISO | [(1, '=', 1)] | ['xb_website_knowledge.group_iso'] | - | xb_website_knowledge |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `(mọi người)` | ---- | xb_knowledge |
| `base.group_portal` | RWC- | xb_knowledge |
| `base.group_user` | RWC- | xb_knowledge |
| `base.group_system` | RWCD | xb_knowledge |
| `base.group_public` | R--- | xb_website_knowledge |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_system` | Settings | group_erp_manager, group_sanitize_override |
| `base.group_user` | - | group_no_one |
| `base.group_portal` | Portal | - |
| `base.group_public` | Public | - |
| `base.base.group_portal` | - | - |
| `mail.base.group_system` | - | mail.group_mail_template_editor |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `website.base.group_system` | - | website.group_website_designer |
| `website.base.group_public` | - | website.website_page_controller_expose |
| `website.base.group_portal` | - | website.website_page_controller_expose |
| `xb_website_knowledge.group_iso` | ISO | - |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| override_without_super | Cao | xb_knowledge/models/knowledge_article.py:1032 action_archive | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| raw_sql | Cao | xb_knowledge/models/knowledge_article.py:1515 get_user_sorted_articles | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| raw_sql | Cao | xb_knowledge/models/knowledge_article.py:2109 _get_internal_permission | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| raw_sql | Cao | xb_knowledge/models/knowledge_article.py:2154 _get_partner_member_permissions | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| raw_sql | Cao | xb_knowledge/models/knowledge_article.py:2196 _get_article_member_permissions | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| sudo | Trung bình | xb_knowledge/models/knowledge_article.py:599 _search_is_user_favorite | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | xb_knowledge/models/knowledge_article.py:673 _compute_deletion_date | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_knowledge/models/knowledge_article.py:756 create | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_knowledge/models/knowledge_article.py:893 write | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_website_knowledge/models/knowledge_article.py:47 _read_group_stage_ids | Chạy quyền hệ thống (4 chỗ) |
| sudo | Trung bình | xb_knowledge/models/knowledge_article.py:1020 _gc_trashed_articles | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_knowledge/models/knowledge_article.py:1233 action_toggle_favorite | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | xb_knowledge/models/knowledge_article.py:1289 action_unarchive | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | xb_knowledge/models/knowledge_article.py:1325 action_join | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | xb_knowledge/models/knowledge_article.py:1449 _get_max_sequence_inside_parents | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_knowledge/models/knowledge_article.py:1609 restore_article_access | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_knowledge/models/knowledge_article.py:1646 invite_members | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | xb_knowledge/models/knowledge_article.py:1670 _set_internal_permission | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_knowledge/models/knowledge_article.py:1711 _set_member_permission | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | xb_knowledge/models/knowledge_article.py:1768 _remove_member | Chạy quyền hệ thống (3 chỗ) |
| sudo | Trung bình | xb_knowledge/models/knowledge_article.py:1823 _add_members | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_knowledge/models/knowledge_article.py:1936 _detach_unwritable_descendants | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_knowledge/models/knowledge_article.py:1990 _move_and_make_private | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_knowledge/models/knowledge_article.py:2420 _send_trash_notifications | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_knowledge/models/knowledge_article.py:2492 apply_template | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_knowledge/models/knowledge_article.py:2492 apply_template | Tham chiếu cứng: xml_id |
| env_ref | Trung bình | xb_knowledge/models/knowledge_article.py:2617 _render_template | Tham chiếu cứng: xml_id |
| sudo | Trung bình | xb_knowledge/models/knowledge_article.py:2756 get_empty_list_help | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_knowledge/models/knowledge_article.py:2800 get_sidebar_articles | Chạy quyền hệ thống (2 chỗ) |
| env_ref | Trung bình | xb_knowledge/populate/knowledge_article.py:28 _populate | Tham chiếu cứng: base.group_portal |
| env_ref | Trung bình | xb_knowledge/populate/knowledge_article.py:81 _prepare_favorites | Tham chiếu cứng: base.user_admin |
| env_ref | Trung bình | xb_knowledge/populate/knowledge_article.py:199 _prepare_member_ids | Tham chiếu cứng: base.user_admin |
| env_ref | Trung bình | xb_website_knowledge/models/knowledge_article.py:23 get_backend_menu_id | Tham chiếu cứng: knowledge.knowledge_menu_root |
| todo_debug | Thấp | xb_knowledge/populate/knowledge_article.py:51 _populate_article_factories | Có TODO/FIXME hoặc lệnh print |
| field_not_on_view | Thấp | xb_knowledge/models/knowledge_article.py:61 | Trường inherited_permission không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_knowledge/models/knowledge_article.py:66 | Trường inherited_permission_parent_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_knowledge/models/knowledge_article.py:70 | Trường article_member_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_knowledge/models/knowledge_article.py:73 | Trường user_has_access không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_knowledge/models/knowledge_article.py:83 | Trường user_can_read không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_knowledge/models/knowledge_article.py:95 | Trường parent_path không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_knowledge/models/knowledge_article.py:96 | Trường child_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_knowledge/models/knowledge_article.py:100 | Trường has_item_children không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_knowledge/models/knowledge_article.py:102 | Trường is_desynchronized không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_knowledge/models/knowledge_article.py:135 | Trường user_favorite_sequence không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_knowledge/models/knowledge_article.py:136 | Trường favorite_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_knowledge/models/knowledge_article.py:160 | Trường article_properties_definition không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_knowledge/models/knowledge_article.py:168 | Trường template_category_sequence không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_knowledge/models/knowledge_article.py:171 | Trường template_preview không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_knowledge/models/knowledge_article.py:172 | Trường template_sequence không có trên view nào đã quét |

## Trace luồng chức năng

Do Ollama viết từ code, chưa dev duyệt. Điểm không chứng minh được mang mức [?].

### Restore

- Điểm vào: Restore (hàm action_unarchive)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_knowledge (models/knowledge_article.py:1289), Tùy chỉnh Xboss, gọi super
- Báo lỗi: "%(article_item_name)s" is an Article Item from "%(article_name)s" and cannot be restored on its own. Contact the owner of "%(article_name)s" to have it restored instead.
- Chạy quyền hệ thống (sudo) ở: xb_knowledge:1289
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

###  

- Điểm vào:   (hàm action_toggle_favorite)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_knowledge (models/knowledge_article.py:1233), Tùy chỉnh Xboss, không gọi super
- Báo lỗi: You cannot add or remove this article to your favorites
- Chạy quyền hệ thống (sudo) ở: xb_knowledge:1233
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Send to Trash

- Điểm vào: Send to Trash (hàm action_send_to_trash)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_knowledge (models/knowledge_article.py:1258), Tùy chỉnh Xboss, không gọi super
- Hàm phụ được gọi: _action_archive_articles
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Lưu thay đổi

- Điểm vào: Lưu thay đổi (hàm write)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_knowledge (models/knowledge_article.py:893), Tùy chỉnh Xboss, gọi super
- Báo lỗi: You are not allowed to update a template.; You are not allowed to update the type of a article or a template.; Only internal users are allowed to modify this information.; You cannot move an article under %(parent_name)s as you cannot write on it
- Hàm phụ được gọi: _get_max_sequence_inside_parents; _get_portal_write_fields_allowlist
- Chạy quyền hệ thống (sudo) ở: xb_knowledge:893
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Tạo mới

- Điểm vào: Tạo mới (hàm create)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_knowledge (models/knowledge_article.py:756), Tùy chỉnh Xboss, gọi super
- Báo lỗi: You are not allowed to create a new template.; Only internal users are allowed to create workspace root articles.; You cannot create an article under articles on which you cannot write
- Hàm phụ được gọi: _get_max_sequence_inside_parents
- Chạy quyền hệ thống (sudo) ở: xb_knowledge:756
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]
