---
title: Tóm tắt phê duyệt
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_approval_document_report:action_report_xb_approval_summary
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Tóm tắt phê duyệt

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Tóm tắt phê duyệt được sử dụng để cung cấp cái nhìn tổng quan về trạng thái và lịch sử xử lý của các yêu cầu phê duyệt. Người quản lý và bộ phận kiểm soát nội bộ sử dụng báo cáo này để theo dõi tiến độ phê duyệt, xác định các bước đang dừng lại hoặc các nút thắt trong quy trình. Dữ liệu được trích xuất từ các chứng từ yêu cầu phê duyệt.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: [?]. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Báo cáo Tóm tắt phê duyệt được in từ mẫu chứng từ yêu cầu phê duyệt.

- Hệ thống duyệt qua danh sách các chứng từ yêu cầu phê duyệt được chọn để sinh dòng báo cáo.
- Các dòng nội dung trong phần Xem trước tài liệu nguồn được hiển thị dựa trên dữ liệu từ trường ghi chú và thông báo bỏ qua.
- Các dòng trong phần Quyết định phê duyệt được hiển thị nếu có nhãn trạng thái và các dòng con (trả về từ hàm lấy dòng quyết định) được hiển thị nếu có nội dung.
- Các dòng trong phần Nội dung hội thoại được lọc và hiển thị dựa trên các dòng phản hồi và dòng thay đổi người được giao.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bao gồm các hàng tiêu đề và thông tin tổng quát:
- EXECUTIVE SUMMARY: Nhóm tiêu đề cho phần tóm tắt điều hành.
- SOURCE DOCUMENT PREVIEW: Nhóm tiêu đề cho phần xem trước tài liệu nguồn.
- APPROVAL DECISIONS: Nhóm tiêu đề cho phần quyết định phê duyệt.
- FULL CONVERSATION TRANSCRIPT: Nhóm tiêu đề cho phần nội dung hội thoại đầy đủ.

Các hàng thông tin bao gồm:
- Mã yêu cầu, Tên yêu cầu, Người yêu cầu, Công ty chủ quản, Các công ty được chia sẻ, Tài liệu ký duyệt.
- Trạng thái hiện tại, Loại quy trình, Mã tài liệu, Thẻ (Tags).

#### Phần thân
Phần thân báo cáo hiển thị nội dung dựa trên các vòng lặp dữ liệu:
- Xem trước tài liệu nguồn: Hiển thị nội dung ghi chú, thông báo bỏ qua hoặc thông báo không có nội dung xem trước nếu dữ liệu trống.
- Quyết định phê duyệt: Hiển thị các dòng quyết định phê duyệt từ dữ liệu liên quan.
- Nội dung hội thoại: Hiển thị lịch sử hội thoại bao gồm các biểu tượng trạng thái (Người tạo, Lập kế hoạch, Bước, Xác nhận, Ký), ảnh đại diện người dùng, nội dung hội thoại, thời gian và các tệp đính kèm.

#### Phần cuối
Báo cáo không có dòng tổng.

Thứ tự dòng hiển thị theo thứ tự chứng từ được chọn.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| (trường) | - | `doc.code ; doc.name ; doc.request_user_id.display_name or '-' ; doc.company_id.display_name or '-' ; ', '.join(doc.allow` | Hiển thị thông tin cơ bản của yêu cầu phê duyệt. | Kết hợp mã, tên, người yêu cầu, công ty chủ quản và các công ty được phép. | Mã (doc.code), Tên (doc.name), Người yêu cầu (doc.request_user_id.display_name), Công ty chủ quản (doc.company_id.display_name), Công ty được phép (doc.allow_company_ids.mapped('display_name')) | [Code] |
| (trường) | - | `doc._get_report_exec_summary_state_label() ; doc.type_id.name ; doc.document_ref or '-' ; tag_item['name']` | [?] | [?] | [?] | [?] |
| Request Code | - | `doc.code` | [?] | [?] | [?] | [?] |
| Request Name | - | `doc.name` | [?] | [?] | [?] | [?] |
| Requester | - | `doc.request_user_id.display_name or '-'` | Người yêu cầu phê duyệt. | Lấy tên hiển thị của người yêu cầu. | Người yêu cầu (request_user_id) | [Code] |
| Owner Company | - | `doc.company_id.display_name or '-'` | Tên công ty chủ quản | Lấy giá trị từ trường Tên hiển thị của Công ty chủ quản. | Tên hiển thị của Công ty chủ quản (company_id) | [Code] |
| Shared Companies | - | `', '.join(doc.allow_company_ids.mapped('display_name'))` | [?] | [?] | [?] | [?] |
| Signing Document | - | `doc.primary_document_id.version_name or doc.primary_document_id.name ; doc.document_attachment_id.name` | Tên tài liệu chính hoặc tên tệp đính kèm | Lấy tên phiên bản của tài liệu chính hoặc tên tài liệu chính; nếu không có thì lấy tên tệp đính kèm. | Tên tài liệu chính hoặc tên tệp đính kèm (primary_document_id.version_name, document_attachment_id.name) | [Code] |
| Current State | - | `doc._get_report_exec_summary_state_label()` | Cho biết trạng thái hiện tại của yêu cầu. | Lấy từ hàm _get_report_exec_summary_state_label() | Trạng thái hiện tại (doc._get_report_exec_summary_state_label()) | [Code] |
| Workflow Type | - | `doc.type_id.name` | Cho biết loại quy trình làm việc. | Lấy từ trường name của type_id | Loại quy trình (doc.type_id.name) | [Code] |
| Document Code | - | `doc.document_ref or '-'` | Cho biết mã tài liệu. | Lấy từ trường document_ref nếu có, nếu không có hiển thị dấu gạch ngang | Mã tài liệu (doc.document_ref) | [Code] |
| Tags | - | `tag_item['name']` | Cho biết các thẻ gắn kèm. | Lấy từ trường name của tag_item | Thẻ (tag_item['name']) | [Code] |
| (trường) | - | `doc_preview.get('note')` | Cho biết ghi chú của tài liệu xem trước. | Lấy từ dữ liệu xem trước của tài liệu. | Ghi chú của tài liệu xem trước (doc_preview.get('note')) | [Code] |
| (trường) | - | `doc_preview.get('skip_message')` | Cho biết thông báo bỏ qua. | Lấy từ dữ liệu xem trước của tài liệu. | Thông báo bỏ qua (doc_preview.get('skip_message')) | [Code] |
| (trường) | - | `xb_rs['state_label']` | Cho biết nhãn trạng thái của yêu cầu phê duyệt. | Lấy từ biến xb_rs. | Nhãn trạng thái (xb_rs['state_label']) | [Code] |
| (trường) | - | `xb_rs['code']` | Cho biết mã của yêu cầu phê duyệt. | Lấy từ biến xb_rs. | Mã yêu cầu phê duyệt (xb_rs['code']) | [Code] |
| (trường) | - | `xb_rs['current_step']` | Cho biết bước hiện tại của quy trình. | Lấy từ biến xb_rs['current_step']. | Bước hiện tại (xb_rs['current_step']) | [Code] |
| (trường) | - | `xb_rs['current_user']` | Cho biết người dùng hiện tại. | Lấy từ biến xb_rs['current_user']. | Người dùng hiện tại (xb_rs['current_user']) | [Code] |
| (trường) | - | `row.get('actor_initial', '?')` | Cho biết chữ cái đầu của người thực hiện. | Lấy từ hàm row.get('actor_initial', '?'). | Chữ cái đầu của người thực hiện (actor_initial) | [Code] |
| (trường) | - | `row['badge'] ; row['title'] ; row['status_label'] ; row['extra_status_label'] ; row['subtitle'] ; ret_line ; ac_line ; r` | Cho biết thông tin chi tiết về trạng thái và nội dung dòng. | Kết hợp các trường badge, title, status_label, extra_status_label, subtitle, ret_line, ac_line và r. | Thông tin trạng thái và nội dung (badge, title, status_label, extra_status_label, subtitle, ret_line, ac_line, r) | [Code] |
| (trường) | - | `row['right_time']` | Thời gian của dòng dữ liệu. | Lấy từ trường right_time trong đối tượng row. | Thời gian (row['right_time']) | [Code] |
| (trường) | - | `cinit` | [?] | [?] | [?] | [?] |
| (trường) | - | `cc.user_id.display_name ; doc._get_report_comment_row_label(cc) ; cc.author_company_id.display_name ; doc._report_pdf_sa` | Hiển thị thông tin người phê duyệt, nội dung bình luận, công ty tác giả, và nội dung báo cáo PDF | Kết hợp chuỗi từ tên hiển thị của người phê duyệt, nhãn dòng bình luận của chứng từ, và tên hiển thị của công ty tác giả, kèm theo nội dung báo cáo PDF | Thông tin người phê duyệt (user_id.display_name), nhãn dòng bình luận (doc._get_report_comment_row_label(cc)), công ty tác giả (author_company_id.display_name), và nội dung báo cáo PDF (doc._report_pdf_sa) | [Code] |
| (trường) | - | `row['time_text']` | [?] | [?] | [?] | [?] |
| (trường) | - | `dec_row['step_name']` | Cho biết tên bước phê duyệt. | Lấy từ trường step_name trong danh sách quyết định phê duyệt. | Tên bước (dec_row['step_name']) | [Code] |
| (trường) | - | `dec_row['assignee'] or '-'` | Người được giao xử lý | Lấy giá trị từ trường Người được giao. Nếu trường này trống, hệ thống hiển thị dấu gạch ngang. | Người được giao (assignee) | [Code] |
| (trường) | - | `dec_row['status_label']` | [?] | [?] | [?] | [?] |
| (trường) | - | `dec_row['assignee_email']` | [?] | [?] | [?] | [?] |
| (trường) | - | `dec_row['assignee_company']` | Cho biết công ty của người được chỉ định. | Lấy từ trường assignee_company trong dữ liệu dòng quyết định. | Công ty của người được chỉ định (dec_row['assignee_company']) | [Code] |
| (trường) | - | `dec_row.get('opinion_label') or 'Opinion'` | Cho biết nhãn của ý kiến. | Lấy từ trường opinion_label trong dữ liệu dòng quyết định, nếu không có thì mặc định là Opinion. | Nhãn của ý kiến (dec_row.get('opinion_label') or 'Opinion') | [Code] |
| (trường) | - | `dec_row['opinion']` | Cho biết nội dung ý kiến. | Lấy từ trường opinion trong dữ liệu dòng quyết định. | Nội dung ý kiến (dec_row['opinion']) | [Code] |
| (trường) | - | `dec_row['decision_time']` | Cho biết thời gian quyết định. | Lấy từ trường decision_time trong dữ liệu dòng quyết định. | Thời gian quyết định (dec_row['decision_time']) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo Tóm tắt phê duyệt cung cấp cái nhìn tổng quan về trạng thái và thông tin cơ bản của các yêu cầu phê duyệt trong hệ thống.



#### Ví dụ
Ví dụ số liệu minh họa cho báo cáo:

| (trường) | Requester | Owner Company | Current State |
|---|---|---|---|
| REQ001 | Nguyễn Văn A | Công ty A | Đang chờ |
| REQ002 | Trần Thị B | Công ty B | Đã duyệt |
| REQ003 | Lê Văn C | Công ty A | Từ chối |

Kiểm tra: REQ001 + REQ002 = REQ003 (Số liệu minh họa)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột (trường) lấy từ đâu?
Kết hợp mã, tên, người yêu cầu, công ty chủ quản và các công ty được phép. Nguồn: Mã, Tên, Người yêu cầu, Công ty chủ quản, Công ty được phép). Xem mục 7.

#### Cột Requester lấy từ đâu?
Lấy tên hiển thị của người yêu cầu. Nguồn: Người yêu cầu. Xem mục 7.

#### Cột Owner Company lấy từ đâu?
Lấy giá trị từ trường Tên hiển thị của Công ty chủ quản. Nguồn: Tên hiển thị của Công ty chủ quản. Xem mục 7.

#### Cột Signing Document lấy từ đâu?
Lấy tên phiên bản của tài liệu chính hoặc tên tài liệu chính; nếu không có thì lấy tên tệp đính kèm. Nguồn: Tên tài liệu chính hoặc tên tệp đính kèm. Xem mục 7.

#### Cột Current State lấy từ đâu?
Lấy từ hàm _get_report_exec_summary_state_label(). Nguồn: Trạng thái hiện tại). Xem mục 7.

#### Vì sao báo cáo không có bộ lọc?
Báo cáo in theo chứng từ đang chọn.

#### Vì sao báo cáo không có dòng tổng riêng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
