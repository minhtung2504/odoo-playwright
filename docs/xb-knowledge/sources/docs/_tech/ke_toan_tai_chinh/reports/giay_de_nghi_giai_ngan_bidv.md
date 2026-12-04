# Hồ sơ kỹ thuật: Giấy Đề Nghị Giải Ngân (BIDV)

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `52522b04e54a3e1f999c374c0e0f5d53`). Không chép code.

- report_id: `xb_account_loan_reports:re_loan_note_bidv_disbursement_action_report`; loại: In chứng từ; model/xmlid: `xb_account_loan_reports.re_loan_note_bidv_disbursement_action_report`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/giay_de_nghi_giai_ngan_bidv.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `xb_account_loan_reports` | có | có | pms-scm-frm/xb_account_loan_reports/reports/re_loan_note_report.xml record xb_account_loan_reports.re_loan_note_bidv_disbursement_action_report |

## 2. Điểm vào


## 5. Cờ rủi ro (script)

`version_mismatch`

## 6. File nguồn

- `pms-scm-frm/xb_account_loan_reports/reports/re_loan_note_report.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: xb_account_loan_reports:re_loan_note_bidv_disbursement_action_report

- Model: `re.loan.note`; report_type: `controller`; report_name: `re_loan_note_bidv_disbursement_xlsx`; output_file: `xlsx`
- print_report_name: `'De nghi giai ngan - %s' % (object.name or '')`
- Lớp action: xb_account_loan_reports (pms-scm-frm/xb_account_loan_reports/reports/re_loan_note_report.xml)
- File mẫu: `pms-scm-frm/xb_account_loan_reports/templates/re_loan_note_bidv_disbursement_template.ods`

## Bảng cột theo vòng lặp

Vòng lặp `d in data['data']['disbursement_lines']` (sheet BIDV, hàng thân 22)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | STT | `d['stt']` |
| 2 | Nội dung | `d['description']` |
| 3 | Số hiệu chứng từ kế toán | `d['number']` |
| 4 | Số tiền (VNĐ) | `d['amount_str']` |
| 5 | Tên đơn vị, số tài khoản ngân hàng, người thụ hưởng | `d['beneficiary_name']` |

## Mọi ô có biểu thức

| Vị trí | Biểu thức |
|---|---|
| BIDV/4/5 | `data['data']['hdtd_number']` |
| BIDV/7/2 | `data['data']['bank_name'] ; data['data']['branch_name']` |
| BIDV/8/2 | `data['data']['company_name']` |
| BIDV/9/2 | `data['data']['company_address']` |
| BIDV/11/2 | `data['data']['hdtd_number'] ; data['data']['hdtd_sign_date'] ; data['data']['company_name'] ; data['data']['bank_name']` |
| BIDV/14/3 | `data['data']['amount_str']` |
| BIDV/15/3 | `data['data']['amount_words']` |
| BIDV/16/2 | `data['data']['tenor_sentence']` |
| BIDV/17/2 | `data['data']['activation_date_str']` |
| BIDV/22/1 | `d['stt']` |
| BIDV/22/2 | `d['description']` |
| BIDV/22/3 | `d['number']` |
| BIDV/22/4 | `d['amount_str']` |
| BIDV/22/5 | `d['beneficiary_name']` |
| BIDV/23/5 | `d['account_line']` |
| BIDV/24/5 | `d['bank_line']` |
| BIDV/26/4 | `data['data']['total_amount_str']` |
| BIDV/30/3 | `data['data']['amount_str']` |
| BIDV/31/2 | `data['data']['interest_rate_str']` |
| BIDV/42/2 | `data['data']['hdtd_number'] ; data['data']['hdtd_sign_date'] ; data['data']['company_name']` |
| BIDV/55/2 | `data['data']['hdtd_number'] ; data['data']['hdtd_sign_date']` |
| BIDV/58/4 | `data['data']['company_name']` |

## Nhãn tĩnh

GIẤY ĐỀ NGHỊ GIẢI NGÂN KIÊM HỢP ĐỒNG TÍN DỤNG CỤ THỂ, Số đăng ký tại NH :……../…….., Người đại diện : ……………………………, Chức vụ: ……………………, Đề nghị Ngân hàng cho tôi/ chúng tôi vay số tiền là:, Số tiền vay:, VNĐ, Bằng chữ, Tài khoản tiền vay: Tài khoản VNĐ : ……………………………………, Để thanh toán theo nội dung dưới đây :, STT, Nội dung, Số hiệu chứng từ kế toán, Số tiền (VNĐ), Tên đơn vị, số tài khoản ngân hàng, người thụ hưởng, Cộng, VNĐ, Tài liệu liên quan : ……………………………………………………………, • Lãi suất trong hạn áp dụng (Theo đề nghị dưới đây):, Tín dụng thông thường:, + Số tiền vay:, VNĐ, Tín dụng phát sinh chi phí cố định :, + Số tiền vay:, ……………………………, VNĐ, '+ Lãi suất cho vay TDPS: .......%/năm, a) Lãi suất cho vay (Lscv) được cố định trong suốt kỳ hạn vay.Trường hợp khoản vay của chúng tôi theo giấy đề nghị này (toàn bộ hoặc một phần khoản vay) được Ngân hàng chấp thuận áp dụng Tín dụng phái sinh chi phí cố định, Chúng tôi chấp thuận đồng ý điều chỉnh lãi suất cho vay trong kỳ hạn vay thành Lãi suất cho vay TDPS theo thông báo bằng văn bản và thông báo này là một bộ phận không tách rời c, Trong đó:, • Lãi suất nợ quá hạn: bằng 150% lãi suất cơ bản cho vay trong hạn thông thường của khoản vay giải ngân cho khách hàng và lãi suất bổ sung điều chỉnh (nếu có) theo thông báo của BIDV, • Lãi suất chậm trả (áp dụng với số tiền lãi chậm trả): 10%/năm, • Phí trả nợ trước hạn: Theo quy định của ngân hàng., Tôi/Chúng tôi cam kết :, 1/ Ngay sau khi được Ngân hàng chấp thuận cho vay thì Giấy đề nghị giải ngân kiêm Hợp đồng tín dụng cụ thể này cùng với những nội dung chấp thuận của Ngân hàng trở thành nội dung của Hợp đồng tín dụng có giá trị ràng buộc quyền và nghĩa vụ của tôi/chúng tôi đối với Ngân hàng, đồng thời là căn cứ pháp lý để giải quyết các tranh chấp sau này (nếu có). Nếu nội dung chấp thuận của Ngân hàng tại phần d, 3/ Toàn bộ nghĩa vụ thanh toán (gốc, lãi, lãi phạt, phí và các chi phí phát sinh theo Hợp đồng và Hợp đồng tín dụng hạn mức) được bảo đảm bằng các biện pháp thế chấp/cầm cố/ký quỹ/bảo lãnh bằng tài sản của bên vay và/hoặc bên thứ ba/bên bảo đảm theo các Hợp đồng thế chấp/cầm cố/ký quỹ/bảo lãnh (Hợp đồng bảo đảm)., 4/Trong trường hợp được cấp tín dụng theo sản phẩm Giao dịch tín dụng phái sinh chi phí cố định, trong trường hợp thanh toán trước hạn, chúng tôi cam kết chịu thanh toán chi phí TTTH (nếu có) theo thông báo của ngân hàng, cụ thể như sau:, Phí TTTH = (CLLS1-CLLS2) * Số tiền TTTH * Số ngày còn lại của khoản vay/365, Trong đó:, Phí TTTH luôn lớn hơn hoặc bằng không., Đối với các hợp đồng TDPS CPCĐ có kỳ hạn còn lại đến 30 ngày, (CLLS1-CLLS2) tối đa là 1,5%/năm., CLLS1: Lãi suất bổ sung do Ngân hàng tại thời điểm giao dịch., CLLS2: Chênh lệch lãi suất VND-USD dựa trên lãi suất thị trường liên ngân hàng tại thời điểm TTTH áp dụng cho kỳ hạn còn lại của khoản vay (do Ngân hàng thông báo)., 5/Hoàn hồ sơ về hàng hóa, dịch vụ, bàn giao hồ sơ tối đa 30 ngày kể từ ngày ký biên bản bàn giao hàng hóa dịch vụ/ biên bản nghiệm thu công trình/ phiếu nhập kho 

## Điều kiện (if)

## custom_report()
- xb_account_loan_reports `pms-scm-frm/xb_account_loan_reports/models/re_loan_note.py:26` (re.loan.note) nhánh=không; khớp báo cáo này=False; khóa=['account_line', 'activation_date_str', 'amount_str', 'amount_words', 'bank_line', 'bank_name', 'beneficiary_name', 'branch_name', 'company_address', 'company_name', 'data', 'description', 'disbursement_lines', 'hdtd_number', 'hdtd_sign_date', 'interest_rate_str', 'number', 'stt', 'tenor_sentence', 'total_amount_str']
- xb_report `xboss/report/xb_report/models/get_data_export.py:135` (base) nhánh=không; khớp báo cáo này=False; khóa=['_object_', '_tools_', '_user_']
- xb_report_office `xboss/report/xb_report_office/models/base.py:14` (base) nhánh=không; khớp báo cáo này=False; khóa=['BLANK_IMAGE']
- Khóa `data[...]` mẫu dùng: ['data']; chưa thấy nơi đặt: []

## Kiểm tra trường
- Biến: {}
- Số chuỗi đã dò: 0
- Không thấy trường thiếu.
