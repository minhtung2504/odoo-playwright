---
title: Giấy Đề Nghị Giải Ngân (BIDV)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_account_loan_reports:re_loan_note_bidv_disbursement_action_report
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Giấy Đề Nghị Giải Ngân (BIDV)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.
> Phiên bản: hệ thống đang cài 17.0.1.0.11, source đọc được 17.0.1.0.1; số liệu và cảnh báo có thể khác, cần đối chiếu source mới.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Giấy Đề Nghị Giải Ngân (BIDV) được sử dụng để lập văn bản đề nghị giải ngân vốn vay từ ngân hàng. Nhân viên tín dụng hoặc kế toán sử dụng báo cáo này để tổng hợp các nội dung chi tiết về khoản vay, lãi suất và các cam kết của khách hàng. Dữ liệu được lấy từ các chứng từ liên quan đến đề nghị giải ngân và hợp đồng tín dụng cụ thể.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: Excel (.xlsx). Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu re_loan_note_bidv_disbursement_template.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Giấy Đề Nghị Giải Ngân (BIDV) được trích xuất từ mẫu in của loại chứng từ Giấy Đề Nghị Giải Ngân.

*   Hệ thống lấy dữ liệu từ mẫu Giấy Đề Nghị Giải Ngân để tạo ra các dòng nội dung trong báo cáo.
*   Mỗi chứng từ được chọn sẽ sinh ra các dòng tương ứng với danh sách `disbursement_lines`.
*   Các dòng con trong báo cáo được lọc dựa trên các khóa dữ liệu bao gồm: `account_line`, `activation_date_str`, `amount_str`, `amount_words`, `bank_line`, `bank_name`, `beneficiary_name`, `branch_name`, `company_address`, `company_name`, `data`, `description`, `disbursement_lines`, `hdtd_number`, `hdtd_sign_date`, `interest_rate_str`, `number`, `stt`, `tenor_sentence`, `total_amount_str`.
*   Báo cáo không có bộ lọc.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Phần đầu của báo cáo bao gồm tiêu đề GIẤY ĐỀ NGHỊ GIẢI NGÂN KIÊM HỢP ĐỒNG TÍN DỤNG CỤ THỂ, các hàng tiêu đề cột và các ô gộp chứa thông tin về số đăng ký tại NH, người đại diện, chức vụ, số tiền vay, và các điều khoản cam kết.

Phần thân của báo cáo hiển thị danh sách các dòng giải ngân dựa trên dữ liệu từ `disbursement_lines`. Báo cáo hiển thị 5 cột với các nhóm tiêu đề gộp bao gồm:
- STT
- Nội dung
- Số hiệu chứng từ kế toán
- Số tiền (VNĐ)
- Tên đơn vị, số tài khoản ngân hàng, người thụ hưởng

Thứ tự các dòng hiển thị dựa trên thứ tự chứng từ được chọn.

Phần cuối của báo cáo bao gồm các dòng tổng và thông tin bổ sung về lãi suất, phí trả nợ trước hạn và các cam kết của bên vay.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| STT | - | `d['stt']` | Số thứ tự của dòng dữ liệu. | Lấy từ trường stt. | Số thứ tự (stt) | [Code] |
| Nội dung | - | `d['description']` | Nội dung của dòng giải ngân. | Lấy từ trường description. | Nội dung (description) | [Code] |
| Số hiệu chứng từ kế toán | - | `d['number']` | Số hiệu của chứng từ kế toán. | Lấy từ trường number. | Số hiệu chứng từ kế toán (number) | [Code] |
| Số tiền (VNĐ) | - | `d['amount_str']` | Số tiền của dòng giải ngân. | Lấy từ trường amount_str. | Số tiền (VNĐ) (amount_str) | [Code] |
| Tên đơn vị, số tài khoản ngân hàng, người thụ hưởng | - | `d['beneficiary_name']` | [?] | [?] | [?] | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo Giấy Đề Nghị Giải Ngân (BIDV) hiển thị danh sách các dòng giải ngân dựa trên dữ liệu từ chứng từ kế toán.

#### Các bộ lọc
Hệ thống cho phép lọc dữ liệu dựa trên các tiêu chí sau:
- Đầu kỳ: [?]
- Dòng phát sinh: [?]
- Dòng tổng: [?]
- Cuối kỳ: [?]
- Cột hiển thị: [?]

#### Bảng dữ liệu
Báo cáo hiển thị các cột sau:



#### So sánh các hình thức xuất báo cáo
- Xem trực tiếp trên màn hình: Hiển thị danh sách các dòng giải ngân với đầy đủ các cột đã nêu.
- In PDF: Hiển thị các cột tương tự màn hình, định dạng số âm và các ký tự đặc biệt tuân theo quy chuẩn báo cáo của BIDV.
- Xuất Excel: Xuất dữ liệu từ các cột trên vào file Excel. Các giá trị số được giữ nguyên định dạng hiển thị trên màn hình.

#### Ví dụ số liệu minh họa
Bảng sau mô tả ví dụ số liệu minh họa cho báo cáo:

| STT | Nội dung | Số hiệu chứng từ kế toán | Số tiền (VNĐ) | Tên đơn vị, số tài khoản ngân hàng, người thụ hưởng |
|---|---|---|---|---|
| 1 | Thanh toán lãi vay | HD001 | 10,000,000 | [?] |
| 2 | Thanh toán gốc | HD002 | 50,000,000 | [?] |
| 3 | Tổng cộng | - | 60,000,000 | [?] |

Phép tính kiểm tra: 10,000,000 + 50,000,000 = 60,000,000

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột STT lấy từ đâu?
Lấy từ trường stt. Nguồn: Số thứ tự (stt). Xem mục 7.

#### Cột Nội dung lấy từ đâu?
Lấy từ trường description. Nguồn: Nội dung (description). Xem mục 7.

#### Cột Số hiệu chứng từ kế toán lấy từ đâu?
Lấy từ trường number. Nguồn: Số hiệu chứng từ kế toán (number). Xem mục 7.

#### Cột Số tiền (VNĐ) lấy từ đâu?
Lấy từ trường amount_str. Nguồn: Số tiền (VNĐ). Xem mục 7.

#### Vì sao báo cáo không có bộ lọc?
Báo cáo in theo chứng từ đang chọn.

#### Vì sao báo cáo không có dòng tổng riêng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
