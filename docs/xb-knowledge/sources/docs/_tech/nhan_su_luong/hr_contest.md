# Hồ sơ kỹ thuật: `hr.contest`

Mô tả: Employee Contest  
Loại: model  
Kế thừa: `image.mixin`  
Thuộc tính: _description=Employee Contest, _check_company_auto=True

## Số liệu

- Trường: 41 (Xboss 41, chuẩn bị sửa 0)
- Hàm: 25 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 8 (Xboss 8); báo cáo 1; cron 0; record rule 5
- Phát hiện: {'Cao': 0, 'Trung bình': 3, 'Thấp': 9, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_hr_contest | Tùy chỉnh Xboss | define | models/contest.py:63 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Name | `name` | Char | Tùy chỉnh Xboss | True | - | - | - | - | xb_hr_contest:83 | - |
| Category | `category_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | hr.contest.category | xb_hr_contest:84 | - |
| Type | `contest_type` | Selection | Tùy chỉnh Xboss | - | - | - | related `category_id.contest_type` | - | xb_hr_contest:85 | - |
| Responsible | `contest_owner_id` | Many2one | Tùy chỉnh Xboss | - | - | lambda self: self.env.user | - | res.users | xb_hr_contest:86 | - |
| Short Description | `description` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_contest:87 | - |
| Intro | `intro` | Html | Tùy chỉnh Xboss | True | - | - | - | - | xb_hr_contest:88 | - |
| Start Date | `start_date` | Datetime | Tùy chỉnh Xboss | True | - | - | - | - | xb_hr_contest:89 | - |
| End Date | `end_date` | Datetime | Tùy chỉnh Xboss | True | - | - | - | - | xb_hr_contest:90 | - |
| Submission Start | `submission_start` | Datetime | Tùy chỉnh Xboss | True | - | - | - | - | xb_hr_contest:91 | - |
| Submission End | `submission_end` | Datetime | Tùy chỉnh Xboss | True | - | - | - | - | xb_hr_contest:92 | - |
| Is Review Open | `is_review_open` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_review_open` | - | xb_hr_contest:93 | - |
| Departments | `department_ids` | Many2many | Tùy chỉnh Xboss | - | False | - | compute `_compute_contest_category` (lưu) | hr.department | xb_hr_contest:94 | - |
| Email Template | `mail_template_id` | Many2one | Tùy chỉnh Xboss | - | False | - | compute `_compute_contest_category` (lưu) | mail.template | xb_hr_contest:95 | - |
| Status | `status` | Selection | Tùy chỉnh Xboss | - | - | new | - | `new` = New; `confirm` = Confirmed; `progress` = In Progress; `done` = Done; `cancel` = Cancel | xb_hr_contest:96 | - |
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | - | True | - | related `category_id.company_id` | res.company | xb_hr_contest:97 | - |
| Active | `active` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | xb_hr_contest:98 | - |
| User Status | `user_status` | Selection | Tùy chỉnh Xboss | - | - | - | compute `_compute_user_status` | `new` = New; `vote` = Waiting to vote; `voted` = Voted | xb_hr_contest:99 | - |
| Sequence Code | `sequence_code` | Char | Tùy chỉnh Xboss | True | - | - | - | - | xb_hr_contest:100 | - |
| Sequence | `sequence_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | ir.sequence | xb_hr_contest:101 | - |
| Timezone | `date_tz` | Selection | Tùy chỉnh Xboss | True | False | - | compute `_compute_date_tz` (lưu) | `_tz_get` | xb_hr_contest:102 | - |
| Reason | `reason` | Html | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_contest:105 | - |
| Maximum Entries | `maximum_entries` | Integer | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_contest:106 | - |
| Can Edit | `can_edit` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_can_edit` | - | xb_hr_contest:107 | - |
| Hide in Portal | `hide_in_portal` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_contest:108 | - |
| Minimum Photo | `minimum_photo` | Integer | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_contest:111 | - |
| Maximum Photo | `maximum_photo` | Integer | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_contest:112 | - |
| Maximum Photo Size | `maximum_photo_size` | Integer | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_contest:113 | - |
| Has Voting | `has_voting` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_contest:116 | - |
| Vote Method | `vote_method` | Selection | Tùy chỉnh Xboss | - | - | - | - | `_selection_vote_method` | xb_hr_contest:117 | - |
| Private Votes | `private_vote_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | res.users | xb_hr_contest:118 | - |
| Vote Type | `vote_type` | Selection | Tùy chỉnh Xboss | - | - | - | - | `_selection_vote_type` | xb_hr_contest:119 | - |
| Vote With Comments | `vote_with_comments` | Selection | Tùy chỉnh Xboss | - | - | - | - | `_selection_vote_with_comments` | xb_hr_contest:120 | - |
| Allow Entry Discussion | `allow_entry_discussion` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_contest:121 | - |
| Vote Start | `vote_start` | Datetime | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_contest:122 | - |
| Vote End | `vote_end` | Datetime | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_contest:123 | - |
| Can Vote | `can_vote` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_can_vote` | - | xb_hr_contest:124 | - |
| All Entries | `all_entry_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | hr.contest.entry | xb_hr_contest:127 | - |
| Number of Entries | `entry_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_entry_count` | - | xb_hr_contest:128 | - |
| Entries | `entry_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | hr.contest.entry | xb_hr_contest:129 | - |
| Winners | `winner_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | hr.contest.entry | xb_hr_contest:130 | - |
| Number of Winners | `winner_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_winner_count` | - | xb_hr_contest:131 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `active` | field_default | True | xb_hr_contest |
| `allow_entry_discussion` | onchange | ['category_id'] | xb_hr_contest _onchange_contest_category |
| `can_edit` | compute | - | xb_hr_contest |
| `can_vote` | compute | - | xb_hr_contest |
| `company_id` | related | category_id.company_id | - |
| `contest_owner_id` | field_default | lambda self: self.env.user | xb_hr_contest |
| `contest_type` | related | category_id.contest_type | - |
| `date_tz` | compute | ['category_id'] | xb_hr_contest |
| `department_ids` | onchange | ['category_id'] | xb_hr_contest _onchange_contest_category |
| `entry_count` | compute | ['all_entry_ids'] | xb_hr_contest |
| `has_voting` | onchange | ['category_id'] | xb_hr_contest _onchange_contest_category |
| `is_review_open` | compute | - | xb_hr_contest |
| `mail_template_id` | onchange | ['category_id'] | xb_hr_contest _onchange_contest_category |
| `maximum_entries` | onchange | ['category_id'] | xb_hr_contest _onchange_contest_category |
| `maximum_photo` | onchange | ['category_id'] | xb_hr_contest _onchange_contest_category |
| `maximum_photo_size` | onchange | ['category_id'] | xb_hr_contest _onchange_contest_category |
| `minimum_photo` | onchange | ['category_id'] | xb_hr_contest _onchange_contest_category |
| `private_vote_ids` | onchange | ['category_id'] | xb_hr_contest _onchange_contest_category |
| `sequence_id` | create_override | - | xb_hr_contest |
| `status` | field_default | new | xb_hr_contest |
| `user_status` | compute | ['uid', 'entry_ids', 'entry_ids.vote_ids', 'vote_start', 'vote_end'] | xb_hr_contest |
| `vote_method` | onchange | ['category_id'] | xb_hr_contest _onchange_contest_category |
| `vote_type` | onchange | ['category_id'] | xb_hr_contest _onchange_contest_category |
| `vote_with_comments` | onchange | ['category_id'] | xb_hr_contest _onchange_contest_category |
| `winner_count` | compute | ['winner_ids'] | xb_hr_contest |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_contest_category` | category_id | allow_entry_discussion, department_ids, has_voting, mail_template_id, maximum_entries, maximum_photo, maximum_photo_size, minimum_photo, private_vote_ids, vote_method, vote_type, vote_with_comments | xb_hr_contest/models/contest.py:152 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `is_review_open` | `_compute_is_review_open` | Không | - | xb_hr_contest/models/contest.py:179 |
| `user_status` | `_compute_user_status` | Không | uid, entry_ids, entry_ids.vote_ids, vote_start, vote_end | xb_hr_contest/models/contest.py:233 |
| `date_tz` | `_compute_date_tz` | Có | category_id | xb_hr_contest/models/contest.py:167 |
| `can_edit` | `_compute_can_edit` | Không | - | xb_hr_contest/models/contest.py:174 |
| `can_vote` | `_compute_can_vote` | Không | - | xb_hr_contest/models/contest.py:204 |
| `entry_count` | `_compute_entry_count` | Không | all_entry_ids | xb_hr_contest/models/contest.py:243 |
| `winner_count` | `_compute_winner_count` | Không | winner_ids | xb_hr_contest/models/contest.py:248 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_vote_dates` | vote_start, vote_end, has_voting, start_date, end_date, submission_start, submission_end | %s cannot be set before %s. | xb_hr_contest/models/contest.py:134 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Confirm | `action_confirm` | object | status != 'new' | - | - | xb_hr_contest |
| Start | `action_start` | object | status != 'confirm' | xb_hr_contest.group_hr_contest_user | - | xb_hr_contest |
| Done | `action_done` | object | status != 'progress' | xb_hr_contest.group_hr_contest_user | Are you sure you want to mark this contest as done? This action is irreversible. | xb_hr_contest |
| Cancel | `action_cancel` | object | status not in ('confirm', 'progress') | xb_hr_contest.group_hr_contest_user | - | xb_hr_contest |
| Cancel | `action_cancel` | object | status != 'done' | xb_hr_contest.group_hr_contest_manager | - | xb_hr_contest |
| Reset to New | `action_reset` | object | status != 'cancel' | xb_hr_contest.group_hr_contest_manager | - | xb_hr_contest |
| - | `action_view_entries` | object | - | xb_hr_contest.group_hr_contest_user | - | xb_hr_contest |
| - | `%(hr_contest_winner_entry_action)d` | action | status not in ('progress', 'done') | - | - | xb_hr_contest |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_can_view_results`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contest | Tùy chỉnh Xboss | models/contest.py:321 | Không | - | - | - | - | - | - | - |

### `_check_vote_dates`
Decorator: `api.constrains('vote_start', 'vote_end', 'has_voting', 'start_date', 'end_date', 'submission_start', 'submission_end')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contest | Tùy chỉnh Xboss | models/contest.py:134 | Không | - | - | - | - | - | %s cannot be set before %s. | - |

### `_compute_can_edit`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contest | Tùy chỉnh Xboss | models/contest.py:174 | Không | - | can_edit | - | - | - | - | - |

### `_compute_can_vote`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contest | Tùy chỉnh Xboss | models/contest.py:204 | Không | - | can_vote | - | - | - | - | gọi _search_can_vote |

### `_compute_date_tz`
Decorator: `api.depends('category_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contest | Tùy chỉnh Xboss | models/contest.py:167 | Không | - | date_tz | - | - | - | - | - |

### `_compute_entry_count`
Decorator: `api.depends('all_entry_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contest | Tùy chỉnh Xboss | models/contest.py:243 | Không | - | entry_count | - | - | - | - | - |

### `_compute_is_review_open`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contest | Tùy chỉnh Xboss | models/contest.py:179 | Không | - | is_review_open | - | - | - | - | gọi _search_is_review_open |

### `_compute_user_status`
Decorator: `api.depends_context('uid')`, `api.depends('entry_ids', 'entry_ids.vote_ids', 'vote_start', 'vote_end')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contest | Tùy chỉnh Xboss | models/contest.py:233 | Không | - | user_status | - | - | - | - | - |

### `_compute_winner_count`
Decorator: `api.depends('winner_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contest | Tùy chỉnh Xboss | models/contest.py:248 | Không | - | winner_count | - | - | - | - | - |

### `_get_cover_background`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contest | Tùy chỉnh Xboss | models/contest.py:314 | Không | - | - | - | - | - | - | - |

### `_is_open_for_registration`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contest | Tùy chỉnh Xboss | models/contest.py:317 | Không | - | - | - | - | - | - | - |

### `_onchange_contest_category`
Decorator: `api.onchange('category_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contest | Tùy chỉnh Xboss | models/contest.py:152 | Không | - | allow_entry_discussion, department_ids, has_voting, mail_template_id, maximum_entries, maximum_photo, maximum_photo_size, minimum_photo, private_vote_ids, vote_method, vote_type, vote_with_comments | - | - | - | - | - |

### `_search_can_vote`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contest | Tùy chỉnh Xboss | models/contest.py:208 | Không | - | - | - | - | - | - | - |

### `_search_is_review_open`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contest | Tùy chỉnh Xboss | models/contest.py:183 | Không | - | - | - | - | - | - | - |

### `_selection_vote_method`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contest | Tùy chỉnh Xboss | models/contest.py:71 | Không | - | - | - | - | - | - | - |

### `_selection_vote_type`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contest | Tùy chỉnh Xboss | models/contest.py:75 | Không | - | - | - | - | - | - | - |

### `_selection_vote_with_comments`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contest | Tùy chỉnh Xboss | models/contest.py:79 | Không | - | - | - | - | - | - | - |

### `action_cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contest | Tùy chỉnh Xboss | models/contest.py:298 | Không | - | status | - | - | - | - | gọi write |

### `action_confirm`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contest | Tùy chỉnh Xboss | models/contest.py:289 | Không | - | status | - | - | - | - | gọi write |

### `action_done`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contest | Tùy chỉnh Xboss | models/contest.py:295 | Không | - | status | - | - | - | - | gọi write |

### `action_reset`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contest | Tùy chỉnh Xboss | models/contest.py:302 | Không | - | status | - | - | - | - | gọi write |

### `action_start`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contest | Tùy chỉnh Xboss | models/contest.py:292 | Không | - | status | - | - | - | - | gọi write |

### `action_view_entries`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contest | Tùy chỉnh Xboss | models/contest.py:305 | Không | - | - | - | - | - | The contest is still open for submissions. You can view the entries after the submission deadline. | - |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contest | Tùy chỉnh Xboss | models/contest.py:253 | Có | 1/0 | sequence_id | tạo ?; tạo ir.sequence | - | 1 | - | - |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contest | Tùy chỉnh Xboss | models/contest.py:264 | Có | 3/0 | sequence_id | tạo ir.sequence | - | 3 | You cannot change the vote type after votes have been cast. | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| hr_contest_action | Contest | tree,form | - | - | xb_hr_contest |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_hr_contest | - | menu_contest_title | - | xb_hr_contest |

## Báo cáo in

| id | name | report_type | report_name | paperformat | module |
|---|---|---|---|---|---|
| contest_result_report | Print Contest Result | qweb-pdf | xb_hr_contest.contest_result | - | xb_hr_contest |

## Cron

không có

## Hành động tự động

không có

## Server action

không có

## Mẫu email

không có

## Record rule

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| hr_contest_public_rule | HR Contest public | [                 ('status', 'in', ('progress', 'done')),                 '\|',                 ('department_ids', 'in', user.employee_id.department_id.ids),                 ('department_ids', '=', Fa | ['base.group_user'] | {'write': 'False', 'create': 'False', 'unlink': 'False'} | xb_hr_contest |
| hr_contest_manager_read_rule | HR Contest: Owner read contest | [                 ('contest_owner_id', '=', user.id),                 ] | ['group_hr_contest_user'] | {'read': 'True', 'write': 'False', 'create': 'False', 'unlink': 'False'} | xb_hr_contest |
| hr_contest_manager_rule | HR Contest: Owner create/edit/unlink to Submit | [                 ('contest_owner_id', '=', user.id),                 ('status', '!=', 'done'),                 ] | ['group_hr_contest_user'] | {'read': 'False', 'write': 'True', 'create': 'True', 'unlink': 'True'} | xb_hr_contest |
| hr_contest_admin_rule | HR Contest: Admin manage all | [(1, '=', 1)] | ['group_hr_contest_manager'] | {'read': 'True', 'write': 'True', 'create': 'True', 'unlink': 'True'} | xb_hr_contest |
| hr_contest_comp_rule | HR Contest multi-company | [('company_id', 'in', company_ids)] | - | - | xb_hr_contest |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `base.group_user` | R--- | xb_hr_contest |
| `xb_hr_contest.group_hr_contest_user` | RWCD | xb_hr_contest |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `xb_hr_contest.group_hr_contest_user` | Contest Organizer | base.group_user |
| `xb_hr_contest.group_hr_contest_manager` | Administrator | group_hr_contest_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| sudo | Trung bình | xb_hr_contest/models/contest.py:253 create | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_contest/models/contest.py:264 write | Chạy quyền hệ thống (3 chỗ) |
| sensitive_button_no_group | Trung bình | xb_hr_contest/views/hr_contest_views.xml hr_contest_view_form | Nút Confirm (action_confirm) không giới hạn nhóm trên view |
| todo_debug | Thấp | xb_hr_contest/models/contest.py:298 action_cancel | Có TODO/FIXME hoặc lệnh print |
| field_not_on_view | Thấp | xb_hr_contest/models/contest.py:93 | Trường is_review_open không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_contest/models/contest.py:99 | Trường user_status không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_contest/models/contest.py:101 | Trường sequence_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_contest/models/contest.py:120 | Trường vote_with_comments không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_contest/models/contest.py:124 | Trường can_vote không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_contest/models/contest.py:127 | Trường all_entry_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_contest/models/contest.py:129 | Trường entry_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_contest/models/contest.py:130 | Trường winner_ids không có trên view nào đã quét |

## Trace luồng chức năng

Do Ollama viết từ code, chưa dev duyệt. Điểm không chứng minh được mang mức [?].

### action_view_entries

- Điểm vào: action_view_entries (hàm action_view_entries)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_hr_contest (models/contest.py:305), Tùy chỉnh Xboss, không gọi super
- Báo lỗi: The contest is still open for submissions. You can view the entries after the submission deadline.
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Start

- Điểm vào: Start (hàm action_start)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_hr_contest (models/contest.py:292), Tùy chỉnh Xboss, không gọi super
- Hàm phụ được gọi: write
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Reset to New

- Điểm vào: Reset to New (hàm action_reset)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_hr_contest (models/contest.py:302), Tùy chỉnh Xboss, không gọi super
- Hàm phụ được gọi: write
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Done

- Điểm vào: Done (hàm action_done)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_hr_contest (models/contest.py:295), Tùy chỉnh Xboss, không gọi super
- Hàm phụ được gọi: write
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Confirm

- Điểm vào: Confirm (hàm action_confirm)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_hr_contest (models/contest.py:289), Tùy chỉnh Xboss, không gọi super
- Hàm phụ được gọi: write
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Cancel

- Điểm vào: Cancel (hàm action_cancel)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_hr_contest (models/contest.py:298), Tùy chỉnh Xboss, không gọi super
- Hàm phụ được gọi: write
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Lưu thay đổi

- Điểm vào: Lưu thay đổi (hàm write)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_hr_contest (models/contest.py:264), Tùy chỉnh Xboss, gọi super
- Trường được gán: sequence_id
- Tạo bản ghi: ir.sequence
- Báo lỗi: You cannot change the vote type after votes have been cast.
- Chạy quyền hệ thống (sudo) ở: xb_hr_contest:264
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Tạo mới

- Điểm vào: Tạo mới (hàm create)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_hr_contest (models/contest.py:253), Tùy chỉnh Xboss, gọi super
- Tạo bản ghi: ir.sequence
- Chạy quyền hệ thống (sudo) ở: xb_hr_contest:253
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]
