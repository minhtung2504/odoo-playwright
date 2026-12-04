# Hướng dẫn tiếp nhận trên Claude

File này thuộc bản xuất dự án XB-KNOWLEDGE 1.0-beta sang Claude. Dùng tài liệu này để tra cứu hướng dẫn tiếp nhận trên claude; nội dung nguồn giữ nguyên mức độ tin cậy được tác giả công bố. [NGUỒN: chat hiện tại – yêu cầu xuất kiến thức]

1. Giải nén gói này; bắt đầu bằng SKILL.md, INVENTORY.md và AUDIT.md. Không giả định giao diện Claude sẽ tự giải nén hoặc tự đọc mọi file ZIP. [SUY LUẬN]
2. Nạp tài liệu thuộc phân hệ cần dùng từ sources/docs/ hoặc references/by-module/. Các bản tổng hợp rất dài; nếu vượt dung lượng nền tảng, chọn từng file nguồn thay vì cắt bỏ nội dung giữa file. [SUY LUẬN]
3. Khi cần dữ liệu, mở data/table-index.json hoặc data/workbook-index.json để tìm đúng CSV. Giữ nguyên sources/ để truy nguyên. [SUY LUẬN]
4. Đưa câu lệnh tiếp nhận: “Hãy đọc SKILL.md, INVENTORY.md và AUDIT.md trước. Chỉ khẳng định thông tin có nguồn; giữ trạng thái bản nháp; hỏi khi thiếu phân hệ hoặc kết quả mong đợi. Khi trả lời, ghi rõ file và mục nguồn; không suy ra tôi đã cung cấp toàn bộ lịch sử chat.” [SUY LUẬN]

Bộ xuất là kho tài liệu và dữ liệu, không phải bản sao nguyên trạng mọi khả năng hay toàn bộ bộ nhớ của ChatGPT. Những chat và dữ liệu ngoài nguồn được phép truy xuất chưa có trong gói. [SUY LUẬN]
