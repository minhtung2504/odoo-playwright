# PHẦN 4 – Tự đối soát

File này thuộc bản xuất dự án XB-KNOWLEDGE 1.0-beta sang Claude. Dùng tài liệu này để tra cứu phần 4 – tự đối soát; nội dung nguồn giữ nguyên mức độ tin cậy được tác giả công bố. [NGUỒN: chat hiện tại – yêu cầu xuất kiến thức]

Phiên bản v1, ngày 03/12/2026. Kiểm kê 1716 tài liệu Drive và 25 tài liệu đính kèm; lưu 1741 nguồn. [SUY LUẬN]


## Giới hạn của bản xuất và mâu thuẫn đã nhận diện

- KHÔNG TRUY CẬP ĐƯỢC toàn bộ lịch sử chat và toàn bộ Memory nguyên thủy. Kết quả truy xuất ngữ cảnh chỉ là phạm vi trả về, không chứng minh bao phủ mọi cuộc chat. [SUY LUẬN]
- Thư mục XB-KNOWLEDGE ban đầu trả về cấu trúc nội bộ Git; bản xuất nội dung kiến thức lấy từ thư mục docs được chỉ rõ trong Project Instructions. Git là hệ thống quản lý phiên bản mã nguồn; nội bộ Git không được coi là tài liệu nghiệp vụ. [NGUỒN: Project Instructions] [SUY LUẬN]
- ⚠ MÂU THUẪN giữa tên file và model trong frontmatter: hr_salary_structure.md khai báo hr.input.salary.period; leave_accrual_plan.md khai báo hr.leave.allocation; attendance_device.md khai báo user.attendance. Giữ nguyên cả tên file và model, không tự sửa. [NGUỒN: project_files/24-hr_salary_structure.md – frontmatter] [NGUỒN: project_files/08-leave_accrual_plan.md – frontmatter] [NGUỒN: project_files/10-attendance_device.md – frontmatter]
- ⚠ MÂU THUẪN phân loại: employee_resignation.md ghi lĩnh vực Kế toán & Tài chính dù mô tả hồ sơ nghỉ việc nhân viên. Chưa có quyết định sửa phân loại. [NGUỒN: project_files/25-employee_resignation.md – frontmatter]
- Các tài liệu sinh bởi Ollama xb-docs-slim:latest có cảnh báo chưa BA duyệt. Các phát hiện từ mã nguồn không tự động là lỗi đang xảy ra tại môi trường thật. [NGUỒN: project_files/01-hr_discipline.md – lưu ý]
- Tài liệu hr.expense.sheet đề cập nhánh 20.0 và nguồn tham chiếu origin/17.0; không được áp dụng mọi kết luận cho Odoo 17 khi chưa đối chiếu phiên bản cài đặt. [NGUỒN: docs/_registry/hr_expense_sheet_modules.md – toàn văn]
- Nguồn luật trong tài liệu chỉ được sao chép, không xác minh hiệu lực hiện tại của Thông tư 200, Thông tư 99 hoặc thuế suất. Bản xuất này không bổ sung tư vấn pháp lý hay tài chính mới. [SUY LUẬN]
- Sơ đồ quan hệ được sinh từ kiểu và model quan hệ khai báo; mức bắt buộc của từng đầu quan hệ và khả năng cascade chưa được kiểm chứng. [SUY LUẬN]
- Chưa có cuộc đối soát thủ công từng câu giữa 1.716 tài liệu. Không khẳng định danh sách mâu thuẫn ở đây đã đầy đủ; các câu hỏi và phát hiện gốc trong _plan, _tech và assessment được giữ nguyên. [SUY LUẬN]
- File nguồn giữ nguyên văn, kể cả viết tắt chưa được giải thích, lỗi dịch, câu “xem phần trước” và dấu rút gọn có sẵn. Đây là giới hạn có chủ đích để không thay đổi nguyên bản; các bản trích xuất không được hiểu là đã biên soạn lại từng tài liệu thành bản độc lập hoàn chỉnh. [SUY LUẬN]

## Nguồn chưa đưa vào hoặc chỉ một phần

Tất cả file thuộc kiểm kê docs và 25 file đính kèm đã có bản lưu trong ZIP. Nội dung Markdown từ Drive là văn bản connector trả về, chưa so byte với file gốc. [SUY LUẬN]

## Phần dựa trên suy luận hoặc kiến thức chung

Cách tổ chức bộ xuất, hướng dẫn tra cứu, quy trình xử lý tổng quát trong SKILL.md, phân loại theo tiêu đề, chuẩn hóa schema và sơ đồ là [SUY LUẬN]. Giải thích các thuật ngữ kỹ thuật phổ thông được gắn [KIẾN THỨC CHUNG]. Không bổ sung số liệu nghiệp vụ hay kết quả kiểm thử giả định. [SUY LUẬN]

## Kiểm thử gói xuất

Kiểm tra hash từng nguồn đã đóng gói, kiểm tra CRC của ZIP, đối chiếu số dòng mọi bảng CSV với chỉ mục. Đối soát này kiểm tra tính toàn vẹn gói xuất, không thay thế nghiệm thu nghiệp vụ. [SUY LUẬN]


## Đối soát cuối cùng

Đã lưu 1.741 nguồn: 1.716 file Drive và 25 file đính kèm. Tất cả 1.716 bản lưu có số byte khớp metadata Drive; SHA-256 xác nhận tính toàn vẹn trong gói, chưa phải checksum từ Drive. [SUY LUẬN]

Có 20.574 bảng Markdown, 19 sheet từ 5 file Excel, 168 tập hợp JSON được xuất; có 8.992 dòng cấu trúc field. JSON (JavaScript Object Notation) là định dạng dữ liệu có cấu trúc; SHA-256 là hàm băm để kiểm tra tính toàn vẹn. [KIẾN THỨC CHUNG] [SUY LUẬN]

⚠ 65 bảng nguồn có dòng không khớp số cột tiêu đề, gồm 218 dòng. Danh sách và vị trí đầy đủ nằm trong data/table-anomalies.json. CSV của các bảng này có thêm row_shape_status và raw_source_row; không được coi vị trí ô đã được hiệu chỉnh. Schema chuẩn hóa có extraction_status; quan hệ từ các dòng lỗi bị loại khỏi sơ đồ để không tạo liên kết sai. [SUY LUẬN]

Kiểm tra thành công: số dòng của mọi bảng Markdown khớp chỉ mục; số cột mỗi CSV nhất quán sau khi ghi rõ cột bổ sung; hash của từng file nguồn khớp manifest; kiểm tra toàn vẹn ZIP không có lỗi. [SUY LUẬN]
