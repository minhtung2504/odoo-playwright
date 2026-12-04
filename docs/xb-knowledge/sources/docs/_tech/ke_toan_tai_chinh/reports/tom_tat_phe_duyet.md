# Hồ sơ kỹ thuật: Tóm tắt phê duyệt

Sinh tự động bởi `xb_report.py` ngày 2026-11-30 từ `docs/_registry/reports.json` (md5 nguồn `3d4a048b2a2d85c0d2dddbb15b25a28c`). Không chép code.

- report_id: `xb_approval_document_report:action_report_xb_approval_summary`; loại: In chứng từ; model/xmlid: `xb_approval_document_report.action_report_xb_approval_summary`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/tom_tat_phe_duyet.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `xb_approval_document_report` | có | có | xboss/core/xb_approval_document_report/report/approval_request_report.xml record xb_approval_document_report.action_report_xb_approval_summary<br>xboss/core/xb_approval_document_report/report/approval_summary_report.py:6 ReportXbApprovalSummary |

## 2. Điểm vào


## 6. File nguồn

- `xboss/core/xb_approval_document_report/report/approval_request_report.xml`
- `xboss/core/xb_approval_document_report/report/approval_summary_report.py`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: xb_approval_document_report:action_report_xb_approval_summary

- Model: `xb.approval.request`; report_type: `qweb-html`; report_name: `xb_approval_document_report.report_xb_approval_summary`; output_file: `-`
- print_report_name: `'Approval Summary - %s' % (object.code)`
- Lớp action: xb_approval_document_report (xboss/core/xb_approval_document_report/report/approval_request_report.xml)

## QWeb
- Template: `xb_approval_document_report.report_xb_approval_summary`; t-call: ['web.html_container', 'xb_approval_document_report.external_layout_approval_request_default']
- Chuỗi kế thừa: xb_approval_document_report.report_xb_approval_summary (xboss/core/xb_approval_document_report/report/approval_request_report.xml)

Bảng trong `xb_approval_document_report.report_xb_approval_summary`: th = []
  - tr foreach=None: [['EXECUTIVE SUMMARY']]
  - tr foreach=None: [['t-esc=doc.code', 't-esc=doc.name', "t-esc=doc.request_user_id.display_name or '-'", "t-esc=doc.company_id.display_name or '-'", "t-esc=', '.join(doc.allow_company_ids.mapped('display_name'))", 't-esc=doc.primary_document_id.version_name or doc.primary_document_id.name', 't-esc=doc.document_attachment_id.name'], ['t-esc=doc._get_report_exec_summary_state_label()', 't-esc=doc.type_id.name', "t-esc=doc.document_ref or '-'", "t-esc=tag_item['name']"]]
  - tr foreach=None: [['Request Code'], ['t-esc=doc.code']]
  - tr foreach=None: [['Request Name'], ['t-esc=doc.name']]
  - tr foreach=None: [['Requester'], ["t-esc=doc.request_user_id.display_name or '-'"]]
  - tr foreach=None: [['Owner Company'], ["t-esc=doc.company_id.display_name or '-'"]]

Bảng trong `xb_approval_document_report.report_xb_approval_summary`: th = []
  - tr foreach=None: [['Request Code'], ['t-esc=doc.code']]
  - tr foreach=None: [['Request Name'], ['t-esc=doc.name']]
  - tr foreach=None: [['Requester'], ["t-esc=doc.request_user_id.display_name or '-'"]]
  - tr foreach=None: [['Owner Company'], ["t-esc=doc.company_id.display_name or '-'"]]
  - tr foreach=None: [['Shared Companies'], ["t-esc=', '.join(doc.allow_company_ids.mapped('display_name'))"]]
  - tr foreach=None: [['Signing Document'], ['t-esc=doc.primary_document_id.version_name or doc.primary_document_id.name', 't-esc=doc.document_attachment_id.name']]

Bảng trong `xb_approval_document_report.report_xb_approval_summary`: th = []
  - tr foreach=None: [['Current State'], ['t-esc=doc._get_report_exec_summary_state_label()']]
  - tr foreach=None: [['Workflow Type'], ['t-esc=doc.type_id.name']]
  - tr foreach=None: [['Document Code'], ["t-esc=doc.document_ref or '-'"]]
  - tr foreach=None: [['Tags'], ["t-esc=tag_item['name']"]]
  - tr foreach=None: [[''], ['']]

Bảng trong `xb_approval_document_report.report_xb_approval_summary`: th = []
  - tr foreach=None: [['SOURCE DOCUMENT PREVIEW']]

Bảng trong `xb_approval_document_report.report_xb_approval_summary`: th = []
  - tr foreach=None: [["t-esc=doc_preview.get('note')"]]

Bảng trong `xb_approval_document_report.report_xb_approval_summary`: th = []
  - tr foreach=None: [["t-esc=doc_preview.get('skip_message')"]]

Bảng trong `xb_approval_document_report.report_xb_approval_summary`: th = []
  - tr foreach=None: [['No source preview content was generated for this request.']]

Bảng trong `xb_approval_document_report.report_xb_approval_summary`: th = []
  - tr foreach=None: [['APPROVAL DECISIONS']]

Bảng trong `xb_approval_document_report.report_xb_approval_summary`: th = []
  - tr foreach=None: [['FULL CONVERSATION TRANSCRIPT']]

Bảng trong `xb_approval_document_report.report_xb_approval_summary`: th = []
  - tr foreach=None: [["t-esc=xb_rs['state_label']"], ["t-esc=xb_rs['code']"], ["t-esc=xb_rs['current_step']"], ["t-esc=xb_rs['current_user']"]]

Bảng trong `xb_approval_document_report.report_xb_approval_summary`: th = []
  - tr foreach=None: [["t-att-src=doc._get_report_timeline_icon_data_uri('creator')", "t-att-src=doc._get_report_timeline_icon_data_uri('planned')", "t-att-src=doc._get_report_timeline_icon_data_uri('step')", "t-att-src=doc._get_report_timeline_icon_data_uri('confirm')", "t-att-src=doc._get_report_timeline_icon_data_uri('sign')"], ["t-att-src=row['actor_avatar']", "t-esc=row.get('actor_initial', '?')"], ["t-esc=row['badge']", "t-esc=row['title']", "t-esc=row['status_label']", "t-esc=row['extra_status_label']", "t-esc=row['subtitle']", 't-esc=ret_line', 't-esc=ac_line', "t-esc=row['meta']", "t-esc=row['body']"], ["t-esc=row['right_time']"]]

Bảng trong `xb_approval_document_report.report_xb_approval_summary`: th = []
  - tr foreach=None: [["t-att-src=doc._get_report_timeline_icon_data_uri('comment')"], ['t-value=doc._get_report_user_avatar_data_uri(cc.user_id)', 't-value=doc._get_report_user_avatar_initial(cc.user_id)', 't-att-src=cav', 't-esc=cinit'], ['t-esc=cc.user_id.display_name', 't-esc=doc._get_report_comment_row_label(cc)', 't-esc=cc.author_company_id.display_name', "t-esc=doc._report_pdf_safe_text(cc.content or '-')", 't-esc=att.name'], ["t-esc=row['time_text']"]]

Vòng lặp: `doc in docs`; `tag_item in report_tag_items`; `img in doc_preview.get('images')`; `dec_row in doc._get_report_approval_decision_rows()`; `ret_line in dec_row['return_lines']`; `row in tl_rows`; `ret_line in row['return_to_requester_lines']`; `ac_line in row['assignee_change_lines']`; `att in cc.attachment_ids`

Ô in ra:
- `{'tag': 't', 't-value': 'doc'}`
- `{'tag': 't', 't-value': 'doc.company_id.sudo()'}`
- `{'tag': 't', 't-value': 'doc._serialize_tag_items_for_company()'}`
- `{'tag': 'span', 't-esc': 'doc.code'}`
- `{'tag': 'span', 't-esc': 'doc.name'}`
- `{'tag': 'span', 't-esc': "doc.request_user_id.display_name or '-'"}`
- `{'tag': 'span', 't-esc': "doc.company_id.display_name or '-'"}`
- `{'tag': 'span', 't-esc': "', '.join(doc.allow_company_ids.mapped('display_name'))"}`
- `{'tag': 'span', 't-esc': 'doc.primary_document_id.version_name or doc.primary_document_id.name', 'if': 'doc.primary_document_id'}`
- `{'tag': 'span', 't-esc': 'doc.document_attachment_id.name'}`
- `{'tag': 'span', 't-esc': 'doc._get_report_exec_summary_state_label()'}`
- `{'tag': 'span', 't-esc': 'doc.type_id.name'}`
- `{'tag': 'span', 't-esc': "doc.document_ref or '-'"}`
- `{'tag': 'span', 't-esc': "tag_item['name']"}`
- `{'tag': 't', 't-value': 'doc._xb_report_source_document_preview_payload()'}`
- `{'tag': 'img', 't-att-src': "img.get('src_pdf') or img.get('src')"}`
- `{'tag': 'td', 't-esc': "doc_preview.get('note')"}`
- `{'tag': 'td', 't-esc': "doc_preview.get('skip_message')"}`
- `{'tag': 'span', 't-esc': "dec_row['step_name']"}`
- `{'tag': 'span', 't-esc': "dec_row['assignee'] or '-'"}`
- `{'tag': 'span', 't-esc': "dec_row['status_label']", 'if': "dec_row.get('status_label')"}`
- `{'tag': 'span', 't-esc': "dec_row['assignee_email']"}`
- `{'tag': 'span', 't-esc': "dec_row['assignee_company']"}`
- `{'tag': 'span', 't-esc': 'ret_line'}`
- `{'tag': 'span', 't-esc': "dec_row.get('opinion_label') or 'Opinion'"}`
- `{'tag': 'span', 't-esc': "dec_row['opinion']"}`
- `{'tag': 'span', 't-esc': "dec_row['decision_time']"}`
- `{'tag': 't', 't-value': 'doc._get_report_transcript_status_banner()'}`
- `{'tag': 'strong', 't-esc': "xb_rs['state_label']"}`
- `{'tag': 'strong', 't-esc': "xb_rs['code']"}`
- `{'tag': 'span', 't-esc': "xb_rs['current_step']"}`
- `{'tag': 'span', 't-esc': "xb_rs['current_user']"}`
- `{'tag': 't', 't-value': 'doc._get_report_transcript_timeline()'}`
- `{'tag': 't', 't-value': "row['gutter']"}`
- `{'tag': 'img', 't-att-src': "doc._get_report_timeline_icon_data_uri('creator')"}`
- `{'tag': 'img', 't-att-src': "doc._get_report_timeline_icon_data_uri('planned')"}`
- `{'tag': 'img', 't-att-src': "doc._get_report_timeline_icon_data_uri('step')"}`
- `{'tag': 'img', 't-att-src': "doc._get_report_timeline_icon_data_uri('confirm')"}`
- `{'tag': 'img', 't-att-src': "doc._get_report_timeline_icon_data_uri('sign')"}`
- `{'tag': 'img', 't-att-src': "row['actor_avatar']", 'if': "row['actor_avatar']"}`
- `{'tag': 'span', 't-esc': "row.get('actor_initial', '?')"}`
- `{'tag': 'span', 't-esc': "row['badge']", 'if': "row['badge']"}`
- `{'tag': 'span', 't-esc': "row['title']"}`
- `{'tag': 'span', 't-esc': "row['status_label']", 'if': "row['status_label']"}`
- `{'tag': 'span', 't-esc': "row['extra_status_label']", 'if': "row.get('extra_status_label')"}`
- `{'tag': 'div', 't-esc': "row['subtitle']", 'if': "row['subtitle']"}`
- `{'tag': 'div', 't-esc': 'ret_line'}`
- `{'tag': 'div', 't-esc': 'ac_line'}`
- `{'tag': 'div', 't-esc': "row['meta']", 'if': "row['meta']"}`
- `{'tag': 'div', 't-esc': "row['body']", 'if': "row['body']"}`
- `{'tag': 'span', 't-esc': "row['right_time']", 'if': "row['right_time']"}`
- `{'tag': 't', 't-value': "row['comment']"}`
- `{'tag': 'img', 't-att-src': "doc._get_report_timeline_icon_data_uri('comment')"}`
- `{'tag': 't', 't-value': 'doc._get_report_user_avatar_data_uri(cc.user_id)'}`
- `{'tag': 't', 't-value': 'doc._get_report_user_avatar_initial(cc.user_id)'}`
- `{'tag': 'img', 't-att-src': 'cav', 'if': 'cav'}`
- `{'tag': 'span', 't-esc': 'cinit'}`
- `{'tag': 'span', 't-esc': 'cc.user_id.display_name'}`
- `{'tag': 'span', 't-esc': 'doc._get_report_comment_row_label(cc)'}`
- `{'tag': 'span', 't-esc': 'cc.author_company_id.display_name'}`
- `{'tag': 'p', 't-esc': "doc._report_pdf_safe_text(cc.content or '-')"}`
- `{'tag': 'span', 't-esc': 'att.name'}`
- `{'tag': 'span', 't-esc': "row['time_text']"}`

## Kiểm tra trường
- Biến: {}
- Số chuỗi đã dò: 27
- Không thấy trường thiếu.
