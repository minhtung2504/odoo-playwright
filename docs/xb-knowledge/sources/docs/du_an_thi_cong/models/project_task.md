---
title: Công việc
linh_vuc: Dự án & Thi công
loai: chung_tu
model: project.task
do_tin_cay: Code+View
cap_nhat: 2026-11-24
---
# Công việc

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-24 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Quản lý danh sách công việc qua menu Project Tasks All Tasks
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Tạo và quản lý nhiệm vụ, quản lý tiến độ và phân công, theo dõi thời gian và chi phí, giao tiếp và phản hồi, xử lý vấn đề và báo cáo, phê duyệt và kiểm soát, quản lý tài liệu, quản lý thiết bị và bảo trì, quản lý kho và vật tư, quản lý đơn hàng và hợp đồng, đánh giá và ghi chú
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Create, Create Subtasks, Create Repair Request, Create Maintenance Request, Create Purchase Order, Create Material Requisition, Create Subcontractor Job, Assign, Next Stage, To Do, Log Timesheet, Stop Timesheet Log, Fetch Job Cost Lines, Forward, Forward a new task, Request Information, Resend Email, Create Incident, Issues, Open Report, Approve, Reject, Submit, Cancel, Reset to Draft, Open, Open Report, Create Maintenance Equipment, Xem thiết bị bảo trì, Xem yêu cầu bảo trì, Stock Moves, Scraps, Waste Picking, Subcontractor Jobs, Subcontractor Purchases, Fetch Customer Contract Lines, Xem đánh giá, view_notes, Instructions, Create, Create Maintenance Request, Create Maintenance Equipment, Create Repair Request, Purchase Order, Create Subcontractor Job, Create Material Requisition, Create Quotation, Create a Google Drawings, Create Incident, Create Subtasks, Create / Edit Cost Sheet, Fetch Job Cost Lines, Fetch Customer Contract Lines, Approve, Submit, Complete, To Do, Assign, Request Information, Forward, Resend Email, Cancel, Reject, Reset to Draft, Change order, Next Stage, Stop Timesheet Log, Log Timesheet, Xem công việc, View Task, Xem thiết bị bảo trì, Xem yêu cầu bảo trì, Xem đơn bán hàng, Xem bảng thời gian của nhiệm vụ phụ, Xem các nhiệm vụ phụ thuộc, Xem các nhiệm vụ chu kỳ, Xem nhiệm vụ chính, Mở các nhiệm vụ con, Xem nhiệm vụ con, Mở đánh giá, Thực hiện hành động đánh giá, Hiển thị vấn đề, Xem tài liệu chuyển giao đơn hàng, Mở công văn, Open Report, Open, Confirm
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Công việc: Làm thế nào để dừng ghi nhận thời gian làm việc?
Cách hỏi khác: Dừng chấm công; Stop Timesheet
Nhấn nút Stop Timesheet Log để dừng ghi nhận thời gian. Hành động này thực hiện khi không dùng quản lý thời gian biểu hoặc không đang chấm công.
Xem mục Đảo hoặc điều chỉnh

#### Công việc: Làm thế nào để đưa công việc vào danh sách cần làm?
Cách hỏi khác: Đưa vào To Do; Danh sách việc cần làm
Nhấn nút To Do để đưa vào danh sách cần làm. Hành động này thực hiện khi trạng thái là todo.
Xem mục Xác nhận

#### Công việc: Làm thế nào để gửi lại email cho công việc?
Cách hỏi khác: Gửi lại email; Resend Email
Nhấn nút Resend Email để gửi lại email. Hệ thống sẽ hiển thị xác nhận: "Are you sure you want to resend the email?".
Xem mục Xác nhận

#### Công việc: Làm thế nào để hủy bỏ một công việc?
Cách hỏi khác: Hủy công việc; Cancel
Nhấn nút Cancel để hủy bỏ.
Xem mục Hủy

#### Công việc: Làm thế nào để đưa công việc về trạng thái bản thảo?
Cách hỏi khác: Reset Draft; Đưa về bản thảo
Nhấn nút Reset to Draft để đưa về bản thảo.
Xem mục Hủy

#### Công việc: Làm thế nào để lấy các dòng chi phí công việc?
Cách hỏi khác: Fetch Job Cost Lines
Nhấn nút Fetch Job Cost Lines để lấy dữ liệu chi phí công việc.
Xem mục Các bước chính của chức năng

#### Công việc: Làm thế nào để tạo yêu cầu bảo trì?
Cách hỏi khác: Create Maintenance Request
Nhấn nút Create Maintenance Request để tạo yêu cầu bảo trì.
Xem mục Hướng dẫn thao tác

#### Công việc: Làm thế nào để chuyển giai đoạn cho công việc?
Cách hỏi khác: Cách đổi giai đoạn công việc; Làm sao để chuyển bước công việc?
Người dùng nhấn nút Next Stage để chuyển giai đoạn hoặc sử dụng Wizard từ nút Next Stage. Khi sử dụng Wizard, hệ thống sẽ cập nhật trường Giai đoạn của Công việc với giá trị từ trường Giai đoạn mới và thực hiện các logic chuyển giai đoạn chuẩn của Odoo.
Xem mục Đảo hoặc điều chỉnh.

#### Công việc: Làm thế nào để lấy dữ liệu chi phí công việc?
Cách hỏi khác: Cách lấy chi phí công việc; Lấy dữ liệu chi phí công việc ở đâu?
Người dùng nhấn nút Fetch Job Cost Lines để lấy dữ liệu chi phí công việc.
Xem mục Các bước chính của chức năng.

#### Công việc: Làm thế nào để ghi nhận thời gian làm việc?
Cách hỏi khác: Cách log thời gian; Ghi nhận thời gian làm việc như thế nào?
Người dùng sử dụng nút Log Timesheet để ghi nhận thời gian làm việc và nút Stop Timesheet Log để dừng ghi nhận.
Xem mục Đảo hoặc điều chỉnh.

#### Công việc: Làm thế nào để tạo công việc thầu phụ?
Cách hỏi khác: Cách tạo Subcontractor Job; Tạo đơn hàng thầu phụ như thế nào?
Người dùng nhấn nút Create Subcontractor Job để tạo công việc thầu phụ khi là đơn hàng thầu phụ.
Xem mục Hướng dẫn thao tác.

#### Công việc: Làm thế nào để gửi lại email thông báo?
Cách hỏi khác: Cách gửi lại email; Gửi lại email như thế nào?
Người dùng nhấn nút Resend Email để gửi lại email. Hệ thống sẽ hiển thị xác nhận: "Are you sure you want to resend the email?".
Xem mục Xác nhận.

#### Công việc: Làm thế nào để hủy hoặc từ chối công việc?
Cách hỏi khác: Cách hủy bỏ công việc; Làm sao để từ chối công việc?
Người dùng nhấn nút Cancel để hủy bỏ hoặc nhấn nút Reject để từ chối. Công việc sẽ được chuyển về trạng thái hủy hoặc bản thảo tùy theo nút bấm.
Xem mục Hủy.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập menu Project → Tasks → All Tasks để quản lý danh sách công việc.

Danh mục cần khai báo trước:
- Giai đoạn
- Dự án
- Trạng thái giai đoạn cá nhân
- Giai đoạn cá nhân
- Khách hàng
- Công ty
- Ảnh bìa
- Nhiệm vụ chính
- Mốc thời gian
- Chu kỳ lặp
- Tài khoản phân tích
- Project Department
- Risk Line
- Original Task
- Được giao bởi
- Vấn đề dự án
- Phòng ban
- Team
- Maintenance Request
- Machine Repair Ticket
- Construction Project
- Task / Job Order
- Project Parent Task

Tham số cần bật: chưa xác định [?]

Cách cấp số chứng từ: Hệ thống tự động cấp số theo quy tắc tùy chỉnh với tiền tố SUBCONTRACTOR/JOB/ và độ dài 5 ký tự.

## Quy trình

Chứng từ Công việc không có trường trạng thái, các bước chính của chức năng bao gồm:

### Các bước chính của chức năng

1. Tạo và quản lý nhiệm vụ: Người dùng có thể tạo mới nhiệm vụ thông qua nút Create hoặc các nút hành động chuyên biệt như Create Subtasks, Create Repair Request, Create Maintenance Request, Create Purchase Order, Create Material Requisition, Create Subcontractor Job.
2. Quản lý tiến độ và phân công: Hệ thống hỗ trợ nút Assign để chỉ định người thực hiện, nút Next Stage để chuyển giai đoạn và nút To Do để quản lý danh sách việc cần làm.
3. Theo dõi thời gian và chi phí: Người dùng sử dụng nút Log Timesheet để ghi nhận thời gian làm việc, nút Stop Timesheet Log để dừng ghi nhận, và nút Fetch Job Cost Lines để lấy dữ liệu chi phí công việc.
4. Giao tiếp và phản hồi: Các nút Forward, Forward a new task, Request Information và Resend Email hỗ trợ trao đổi thông tin giữa các thành viên.
5. Xử lý vấn đề và báo cáo: Người dùng có thể tạo sự cố qua nút Create Incident, xem danh sách vấn đề qua nút Issues hoặc xem báo cáo qua nút Open Report.
6. Phê duyệt và kiểm soát: Hệ thống cung cấp các nút Approve, Reject, Submit, Cancel và Reset to Draft để quản lý quy trình phê duyệt.
7. Các chức năng bổ trợ:
    * Quản lý tài liệu: Nút Open, Open Report, Open và attachment_projecttree_view.
    * Quản lý thiết bị và bảo trì: Nút Create Maintenance Equipment, Xem thiết bị bảo trì, Xem yêu cầu bảo trì.
    * Quản lý kho và vật tư: Nút Stock Moves, Scraps, Waste Picking.
    * Quản lý đơn hàng và hợp đồng: Nút Subcontractor Jobs, Subcontractor Purchases, Fetch Customer Contract Lines.
    * Đánh giá và ghi chú: Nút Xem đánh giá, view_notes, Instructions.

> **Lưu ý:** Một số nút như Xem nhiệm vụ cha, Xem nhiệm vụ cha và Xem đơn hàng không hiển thị trên giao diện.

## Hướng dẫn thao tác

1. Nhấn nút Create để bắt đầu tạo mới.
2. Nhấn nút Create Maintenance Request để tạo yêu cầu bảo trì.
3. Nhấn nút Create Maintenance Equipment để tạo thiết bị bảo trì.
4. Nhấn nút Create Repair Request để tạo yêu cầu sửa chữa.
5. Nhấn nút Create Purchase Order để tạo đơn mua hàng (khi không phải là đơn hàng thầu phụ).
6. Nhấn nút Create Subcontractor Job để tạo công việc thầu phụ (khi là đơn hàng thầu phụ).
7. Nhấn nút Create Material Requisition để tạo yêu cầu vật tư.
8. Nhấn nút Create Quotation để tạo báo giá (khi loại khác với Diagnosys).
9. Nhấn nút Create a Google Drawings để tạo bản vẽ Google.
10. Nhấn nút Create Incident để tạo sự cố.
11. Nhấn nút Create Subtasks để tạo các nhiệm vụ con.
12. Nhấn nút Create / Edit Cost Sheet để tạo hoặc chỉnh sửa bảng chi phí.
13. Nhấn nút Fetch Job Cost Lines để lấy các dòng chi phí công việc.
14. Nhấn nút Fetch Customer Contract Lines để lấy các dòng hợp đồng khách hàng.
15. Nhấn nút Create để thực hiện hành động tạo mới theo điều kiện trên màn hình.

Kết quả: Hệ thống khởi tạo bản ghi mới dựa trên loại hành động được chọn.

### Xác nhận
1. Nhấn nút Approve để phê duyệt.
2. Nhấn nút Submit để gửi.
3. Nhấn nút Complete để hoàn thành (khi trạng thái là done).
4. Nhấn nút To Do để đưa vào danh sách cần làm (khi trạng thái là todo).
5. Nhấn nút Assign để chỉ định người thực hiện.
6. Nhấn nút Request Information để yêu cầu thông tin.
7. Nhấn nút Forward để chuyển tiếp.
8. Nhấn nút Resend Email để gửi lại email. Hệ thống sẽ hiển thị xác nhận: "Are you sure you want to resend the email?".

Kết quả: Trạng thái hoặc thông tin của công việc được cập nhật theo hành động xác nhận.

### Hủy
1. Nhấn nút Cancel để hủy bỏ.
2. Nhấn nút Reject để từ chối.
3. Nhấn nút Reset to Draft để đưa về bản thảo.

Kết quả: Công việc được chuyển về trạng thái hủy hoặc bản thảo tùy theo nút bấm.

### Đảo hoặc điều chỉnh
1. Nhấn nút Change order để thay đổi đơn hàng.
2. Nhấn nút Next Stage để chuyển sang giai đoạn tiếp theo.
3. Nhấn nút Stop Timesheet Log để dừng ghi nhận thời gian (khi không dùng quản lý thời gian biểu hoặc không đang chấm công).
4. Nhấn nút Log Timesheet để ghi nhận thời gian (khi không dùng quản lý thời gian biểu hoặc đang chấm công).
5. Nhấn nút Xem công việc để xem công việc.
6. Nhấn nút View Task để xem nhiệm vụ.
7. Nhấn nút Xem thiết bị bảo trì để xem thiết bị bảo trì (khi số lượng thiết bị bảo trì là 0).
8. Nhấn nút Xem yêu cầu bảo trì để xem yêu cầu bảo trì (khi số lượng yêu cầu bảo trì là 0).
9. Nhấn nút Xem đơn bán hàng để xem đơn bán hàng (khi không phải là Đơn bán hàng).
10. Nhấn nút Xem đơn bán hàng để xem đơn bán hàng (khi không hiển thị đơn bán hàng).
11. Nhấn nút Xem bảng thời gian của nhiệm vụ phụ để xem bảng thời gian của nhiệm vụ phụ (khi giờ đã dùng cho nhiệm vụ phụ là 0.0).
12. Nhấn nút Xem các nhiệm vụ phụ thuộc để xem các nhiệm vụ phụ thuộc (khi số lượng nhiệm vụ phụ thuộc là 0).
13. Nhấn nút Xem các nhiệm vụ chu kỳ để xem các nhiệm vụ chu kỳ (khi không đang hoạt động hoặc không có chu kỳ lặp).
14. Nhấn nút Xem nhiệm vụ chính để xem nhiệm vụ chính (khi không hiển thị nhiệm vụ chính).
15. Nhấn nút Xem nhiệm vụ chính để xem nhiệm vụ chính (khi không hiển thị nút Nhiệm vụ chính).
16. Nhấn nút Mở các nhiệm vụ con để mở các nhiệm vụ con.
17. Nhấn nút Xem nhiệm vụ con để xem nhiệm vụ con.
18. Nhấn nút Mở đánh giá để mở đánh giá (khi có quyền project rating).
19. Nhấn nút Thực hiện hành động đánh giá để thực hiện hành động đánh giá (khi có quyền project rating).
20. Nhấn nút Hiển thị vấn đề để hiển thị vấn đề (khi cho phép tạo vấn đề là sai).
21. Nhấn nút Xem công việc để xem công việc.
22. Nhấn nút Xem tài liệu chuyển giao đơn hàng để xem tài liệu chuyển giao đơn hàng.
23. Nhấn nút Xem đơn bán hàng để xem đơn bán hàng.
24. Nhấn nút Mở công văn để mở công văn (khi Công văn là sai).
25. Nhấn nút Open Report để mở báo cáo (khi không phải là nhiệm vụ báo cáo).
26. Nhấn nút Open để mở tài liệu.
27. Nhấn nút Open để mở tài liệu.
28. Nhấn nút Xem yêu cầu bảo trì để xem yêu cầu bảo trì.
29. Nhấn nút Xem thiết bị bảo trì để xem thiết bị bảo trì.
30. Nhấn nút Xem đơn bán hàng để xem đơn bán hàng.
31. Nhấn nút Xem đơn bán hàng để xem đơn bán hàng.
32. Nhấn nút Mở công văn để mở công văn.
33. Nhấn nút Xem công việc để xem công việc.
34. Nhấn nút Xem bảng thời gian của nhiệm vụ phụ để xem bảng thời gian của nhiệm vụ phụ.
35. Nhấn nút Xem các nhiệm vụ phụ thuộc để xem các nhiệm vụ phụ thuộc.
36. Nhấn nút Xem các nhiệm vụ chu kỳ để xem các nhiệm vụ chu kỳ.
37. Nhấn nút Xem nhiệm vụ chính để xem nhiệm vụ chính.
38. Nhấn nút Xem nhiệm vụ chính để xem nhiệm vụ chính.
39. Nhấn nút Mở các nhiệm vụ con để mở các nhiệm vụ con.
40. Nhấn nút Xem nhiệm vụ con để xem nhiệm vụ con.
41. Nhấn nút Xem đơn bán hàng để xem đơn bán hàng.
42. Nhấn nút Xem đơn bán hàng để xem đơn bán hàng.
43. Nhấn nút Mở công văn để mở công văn.
44. Nhấn nút Xem công việc để xem công việc.
45. Nhấn nút Xem bảng thời gian của nhiệm vụ phụ để xem bảng thời gian của nhiệm vụ phụ.
46. Nhấn nút Xem các nhiệm vụ phụ thuộc để xem các nhiệm vụ phụ thuộc.
47. Nhấn nút Xem các nhiệm vụ chu kỳ để xem các nhiệm vụ chu kỳ.
48. Nhấn nút Xem nhiệm vụ chính để xem nhiệm vụ chính.
49. Nhấn nút Xem nhiệm vụ chính để xem nhiệm vụ chính.
50. Nhấn nút Mở các nhiệm vụ con để mở các nhiệm vụ con.
51. Nhấn nút Xem nhiệm vụ con để xem nhiệm vụ con.
52. Nhấn nút Xem đơn bán hàng để xem đơn bán hàng.
53. Nhấn nút Xem đơn bán hàng để xem đơn bán hàng.
54. Nhấn nút Mở công văn để mở công văn.
55. Nhấn nút Xem công việc để xem công việc.
56. Nhấn nút Xem bảng thời gian của nhiệm vụ phụ để xem bảng thời gian của nhiệm vụ phụ.
57. Nhấn nút Xem các nhiệm vụ phụ thuộc để xem các nhiệm vụ phụ thuộc.
58. Nhấn nút Xem các nhiệm vụ chu kỳ để xem các nhiệm vụ chu kỳ.
59. Nhấn nút Xem nhiệm vụ chính để xem nhiệm vụ chính.
60. Nhấn nút Xem nhiệm vụ chính để xem nhiệm vụ chính.
61. Nhấn nút Mở các nhiệm vụ con để mở các nhiệm vụ con.
62. Nhấn nút Xem nhiệm vụ con để xem nhiệm vụ con.
63. Nhấn nút Xem đơn bán hàng để xem đơn bán hàng.
64. Nhấn nút Xem đơn bán hàng để xem đơn bán hàng.
65. Nhấn nút Mở công văn để mở công văn.
66. Nhấn nút Xem công việc để xem công việc.
67. Nhấn nút Xem bảng thời gian của nhiệm vụ phụ để xem bảng thời gian của nhiệm vụ phụ.
68. Nhấn nút Xem các nhiệm vụ phụ thuộc để xem các nhiệm vụ phụ thuộc.
69. Nhấn nút Xem các nhiệm vụ chu kỳ để xem các nhiệm vụ chu kỳ.
70. Nhấn nút Xem nhiệm vụ chính để xem nhiệm vụ chính.
71. Nhấn nút Xem nhiệm vụ chính để xem nhiệm vụ chính.
72. Nhấn nút Mở các nhiệm vụ con để mở các nhiệm vụ con.
73. Nhấn nút Xem nhiệm vụ con để xem nhiệm vụ con.
74. Nhấn nút Xem đơn bán hàng để xem đơn bán hàng.
75. Nhấn nút Xem đơn bán hàng để xem đơn bán hàng.
76. Nhấn nút Mở công văn để mở công văn.
77. Nhấn nút Xem công việc để xem công việc.
78. Nhấn nút Xem bảng thời gian của nhiệm vụ phụ để xem bảng thời gian của nhiệm vụ phụ.
79. Nhấn nút Xem các nhiệm vụ phụ thuộc để xem các nhiệm vụ phụ thuộc.
80. Nhấn nút Xem các nhiệm vụ chu kỳ để xem các nhiệm vụ chu kỳ.
81. Nhấn nút Xem nhiệm vụ chính để xem nhiệm vụ chính.
82. Nhấn nút Xem nhiệm vụ chính để xem nhiệm vụ chính.
83. Nhấn nút Mở các nhiệm vụ con để mở các nhiệm vụ con.
84. Nhấn nút Xem nhiệm vụ con để xem nhiệm vụ con.
85. Nhấn nút Xem đơn bán hàng để xem đơn bán hàng.
86. Nhấn nút Xem đơn bán hàng để xem đơn bán hàng.
87. Nhấn nút Mở công văn để mở công văn.
88. Nhấn nút Xem công việc để xem công việc.
89. Nhấn nút Xem bảng thời gian của nhiệm vụ phụ để xem bảng thời gian của nhiệm vụ phụ.
90. Nhấn nút Xem các nhiệm vụ phụ thuộc để xem các nhiệm vụ phụ thuộc.
91. Nhấn nút Xem các nhiệm vụ chu kỳ để xem các nhiệm vụ chu kỳ.
92. Nhấn nút Xem nhiệm vụ chính để xem nhiệm vụ chính.
93. Nhấn nút Xem nhiệm vụ chính để xem nhiệm vụ chính.
94. Nhấn nút Mở các nhiệm vụ con để mở các nhiệm vụ con.
95. Nhấn nút Xem nhiệm vụ con để xem nhiệm vụ con.
96. Nhấn nút Xem đơn bán hàng để xem đơn bán hàng.
97. Nhấn nút Xem đơn bán hàng để xem đơn bán hàng.
98. Nhấn nút Mở công văn để mở công văn.
99. Nhấn nút Xem công việc để xem công việc.
100. Nhấn nút Xem bảng thời gian của nhiệm vụ phụ để xem bảng thời gian của nhiệm vụ phụ.
101. Nhấn nút Xem các nhiệm vụ phụ thuộc để xem các nhiệm vụ phụ thuộc.
102. Nhấn nút Xem các nhiệm vụ chu kỳ để xem các nhiệm vụ chu kỳ.

## Kịch bản minh họa

Kịch bản này mô tả quy trình tạo một công việc con từ một công việc cha hiện có.

Các bước thực hiện:
1. Người dùng nhấn nút Phiếu hành động công việc con trên công việc cha.
2. Hệ thống tự động lấy các thông tin từ công việc cha bao gồm:
    *   ID công việc cha
    *   ID dự án
    *   Tên công việc (thêm dấu hai chấm ở cuối)
    *   ID đối tác
3. Hệ thống cập nhật các giá trị mặc định cho công việc con:
    *   ID công việc cha
    *   ID dự án
    *   Tên công việc
    *   ID đối tác
    *   ID dự án mặc định cho bộ lọc tìm kiếm
4. Hệ thống thiết lập các thông tin bổ sung cho công việc con:
    *   ID công việc cha (dành cho quan hệ nhiều đối một)
    *   Loại dự án
    *   ID dự án chỉ đọc
5. Hệ thống lọc danh sách công việc con hiển thị theo ID công việc cha.
6. Hệ thống tạo mới công việc con.

Kết quả:
*   Hệ thống sinh ra Công việc mới ở trạng thái chưa xác định [?].
*   Bút toán Nợ/Có được ghi nhận theo trường cấu hình.

Số liệu minh họa:
*   Công việc cha có tên "Nghiên cứu thị trường", thuộc dự án "Chiến dịch 2024".
*   Khi nhấn nút, hệ thống tự động điền tên công việc con là "Nghiên cứu thị trường:".
*   ID dự án và ID đối tác được giữ nguyên từ công việc cha.

### Chuyển giai đoạn công việc

Kịch bản này mô tả cách người dùng chuyển công việc sang giai đoạn kế tiếp trong quy trình.

Các bước thực hiện:
1. Người dùng nhấn nút Next Stage trên công việc.
2. Hệ thống kiểm tra quyền của người dùng hiện tại so với người tạo công việc.
3. Hệ thống xác định giai đoạn kế tiếp dựa trên thứ tự trình tự của các loại giai đoạn thuộc dự án hiện tại.
4. Nếu giai đoạn kế tiếp có trạng thái là "hoàn thành" hoặc "hủy bỏ" và người dùng không có quyền, hệ thống trả về kết quả trống.
5. Hệ thống mở giao diện tạo giai đoạn mới với thông tin mặc định là giai đoạn kế tiếp đã xác định.
6. Nếu người dùng hiện tại nằm trong danh sách thành viên của công việc, hệ thống tự động lấy danh sách người dùng này vào danh sách người dùng mới của giai đoạn kế tiếp.

Kết quả:
*   Hệ thống mở giao diện tạo giai đoạn mới.
*   Trạng thái sau khi thực hiện chưa xác định [?].

Số liệu minh họa:
*   Công việc đang ở giai đoạn "Đang thực hiện".
*   Hệ thống xác định giai đoạn kế tiếp là "Đã hoàn thành".
*   Hệ thống tự động lấy danh sách thành viên hiện tại vào danh sách người dùng của giai đoạn "Đã hoàn thành".

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (275 trường); 7 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Đang hoạt động | Active | Xác định trạng thái hoạt động của tác vụ. | Chuẩn bị ghi đè |
| Tiêu đề | Title | Nhập tiêu đề của tác vụ. | Chuẩn Odoo |
| Mô tả | Description | Mô tả chi tiết nội dung công việc. | Chuẩn Odoo |
| Mức độ ưu tiên | Priority | Xác định mức độ ưu tiên của tác vụ. | Chuẩn Odoo |
| Trình tự | Sequence | Sắp xếp thứ tự hiển thị của tác vụ. | Chuẩn Odoo |
| Giai đoạn | Stage | Xác định giai đoạn hiện tại của tác vụ. | Chuẩn Odoo |
| Thẻ | Tags | Gán thẻ để phân loại tác vụ. | Chuẩn bị ghi đè |
| Trạng thái | State | Trạng thái hiện tại của tác vụ. | Chuẩn Odoo |
| Hạn xử lý | Ending Date | Xác định thời điểm kết thúc xử lý. | Chuẩn bị ghi đè |
| Ngày phân công | Assigning Date | Ghi lại ngày thực hiện phân công. | Chuẩn Odoo |
| Hạn chót | Deadline | Xác định thời hạn cuối cùng phải hoàn thành. | Chuẩn bị ghi đè |
| Cập nhật giai đoạn lần cuối | Last Stage Update | Ghi lại ngày cập nhật giai đoạn cuối cùng. | Chuẩn Odoo |
| Dự án | Project | Liên kết tác vụ với dự án cụ thể. | Chuẩn Odoo |
| Hiển thị trong dự án | Display In Project | Xác định việc hiển thị tác vụ trong dự án. | Chuẩn Odoo |
| Thuộc tính | Properties | Lưu trữ các thuộc tính bổ sung của tác vụ. | Chuẩn Odoo |
| Thời gian được phân bổ | Allocated Time | Xác định tổng thời gian được phân bổ. | Chuẩn Odoo |
| Thời gian đã phân bổ cho nhiệm vụ phụ | Sub-tasks Allocated Time | Tính tổng thời gian phân bổ cho các nhiệm vụ phụ. | Chuẩn Odoo |
| Người phụ trách | Responsible Person | Xác định những người chịu trách nhiệm chính. | Chuẩn bị ghi đè |
| Tên người dùng cổng thông tin | Portal User Names | Lưu tên người dùng trên cổng thông tin. | Chuẩn Odoo |
| Trạng thái giai đoạn cá nhân | Personal Stage State | Xác định trạng thái cá nhân của người dùng. | Chuẩn Odoo |
| Giai đoạn cá nhân | Personal Stage | Xác định loại giai đoạn cá nhân. | Chuẩn Odoo |
| Khách hàng | Customer | Liên kết với khách hàng thực hiện. | Chuẩn Odoo |
| Email cc | Email Cc | Lưu địa chỉ email nhận bản sao. | Chuẩn Odoo |
| Công ty | Company | Xác định công ty quản lý tác vụ. | Chuẩn Odoo |
| Mã màu | Color Index | Xác định màu sắc hiển thị cho tác vụ. | Chuẩn Odoo |
| Trạng thái đánh giá dự án | Project Rating Status | Xác định trạng thái đánh giá dự án. | Chuẩn Odoo |
| Tệp đính kèm chính | Main Attachments | Lưu trữ các tệp đính kèm chính. | Chuẩn Odoo |
| Ảnh bìa | Cover Image | Xác định ảnh bìa cho tác vụ. | Chuẩn Odoo |
| Nhiệm vụ chính | Parent Task | Liên kết với nhiệm vụ chính của tác vụ. | Chuẩn bị ghi đè |
| Nhiệm vụ phụ | Sub-tasks | Liên kết với các nhiệm vụ phụ của tác vụ. | Chuẩn Odoo |
| Số nhiệm vụ phụ | Sub-task Count | Tính tổng số lượng nhiệm vụ phụ. | Chuẩn Odoo |
| Số nhiệm vụ phụ đã đóng | Closed Sub-tasks Count | Tính tổng số nhiệm vụ phụ đã đóng. | Chuẩn Odoo |
| Giờ làm việc để phân công | Working Hours to Assign | Tính số giờ làm việc để phân công. | Chuẩn Odoo |
| Giờ làm việc để đóng | Working Hours to Close | Tính số giờ làm việc để đóng. | Chuẩn Odoo |
| Ngày làm việc để phân công | Working Days to Assign | Tính số ngày làm việc để phân công. | Chuẩn Odoo |
| Ngày làm việc để đóng | Working Days to Close | Tính số ngày làm việc để đóng. | Chuẩn Odoo |
| Mốc thời gian | Allow Milestones | Xác định việc cho phép thiết lập mốc thời gian. | Chuẩn Odoo |
| Mốc thời gian | Milestone | Liên kết với mốc thời gian cụ thể. | Chuẩn Odoo |
| Có mốc thời gian chậm trễ và chưa đạt được | Has Late And Unreached Milestone | Xác định việc có mốc thời gian chậm trễ. | Chuẩn Odoo |
| Phần phụ thuộc nhiệm vụ | Allow Task Dependencies | Xác định việc cho phép thiết lập phần phụ thuộc. | Chuẩn Odoo |
| Bị chặn bởi | Blocked By | Chọn các công việc bị chặn bởi công việc này. | Chuẩn Odoo |
| Nhiệm vụ phụ thuộc | Dependent Tasks | Số lượng công việc phụ thuộc. | Chuẩn Odoo |
| Hiển thị nút Nhiệm vụ chính | Display Parent Task Button | Hiển thị nút cho nhiệm vụ chính. | Chuẩn Odoo |
| Lặp lại | Recurrent | Đánh dấu nhiệm vụ có tính chất lặp lại. | Chuẩn Odoo |
| Nhiệm vụ lặp lại | Tasks in Recurrence | Số lần lặp lại của nhiệm vụ. | Chuẩn Odoo |
| Chu kỳ lặp | Recurrence Id | Chọn chu kỳ lặp cho nhiệm vụ. | Chuẩn Odoo |
| Lặp lại mỗi | Repeat Every | Số lượng đơn vị lặp lại. | Chuẩn Odoo |
| Đơn vị tính lặp lại | Repeat Unit | Chọn đơn vị tính cho việc lặp lại. | Chuẩn Odoo |
| Cho đến | Until | Chọn loại hình lặp lại. | Chuẩn Odoo |
| Ngày kết thúc | End Date | Chọn ngày kết thúc lặp lại. | Chuẩn Odoo |
| Tài khoản phân tích | Analytic Account Id | Liên kết tài khoản phân tích cho công việc. | Chuẩn bị ghi đè |
| Recurrent | Recurrent | Đánh dấu nhiệm vụ là nhiệm vụ lặp lại. | Tùy chỉnh Xboss |
| Start Date | Start Date | Chọn ngày bắt đầu lặp lại. | Tùy chỉnh Xboss |
| Repeat Every | Repeat Every | Số lượng đơn vị lặp lại. | Tùy chỉnh Xboss |
| Unit | Unit | Chọn đơn vị tính cho việc lặp lại. | Tùy chỉnh Xboss |
| Sun | Sun | Đánh dấu lặp lại vào Chủ nhật. | Tùy chỉnh Xboss |
| Mon | Mon | Đanh dấu lặp lại vào Thứ Hai. | Tùy chỉnh Xboss |
| Tue | Tue | Đánh dấu lặp lại vào Thứ Ba. | Tùy chỉnh Xboss |
| Wed | Wed | Đanh dấu lặp lại vào Thứ Tư. | Tùy chỉnh Xboss |
| Thu | Thu | Đánh dấu lặp lại vào Thứ Năm. | Tùy chỉnh Xboss |
| Fri | Fri | Đanh dấu lặp lại vào Thứ Sáu. | Tùy chỉnh Xboss |
| Sat | Sat | Đánh dấu lặp lại vào Thứ Bảy. | Tùy chỉnh Xboss |
| Until | Until | Chọn loại hình kết thúc lặp lại. | Tùy chỉnh Xboss |
| End Date | End Date | Chọn ngày kết thúc lặp lại. | Tùy chỉnh Xboss |
| Last Recurrence | Last Recurrence | Ngày lặp lại gần nhất. | Tùy chỉnh Xboss |
| Upcoming Dates | Upcoming Dates | Xem trước các ngày lặp lại sắp tới. | Tùy chỉnh Xboss |
| Active Analytic Account | Active Analytic Account | Đánh dấu tài khoản phân tích đang hoạt động. | Chuẩn Odoo |
| Dùng quản thời gian biểu | Allow timesheets | Cho phép ghi nhận thời gian biểu cho công việc. | Chuẩn Odoo |
| Giờ còn lại | Remaining Hours | Số giờ còn lại cần thực hiện. | Chuẩn Odoo |
| Giờ đã dùng | Hours Spent | Số giờ thực tế đã sử dụng. | Chuẩn Odoo |
| Tổng giờ | Total Hours | Tổng số giờ thực hiện cho công việc. | Chuẩn Odoo |
| Tiến độ | Progress | Tính phần trăm tiến độ hoàn thành. | Chuẩn Odoo |
| Overtime | Overtime | Số giờ làm thêm. | Chuẩn Odoo |
| Giờ đã dùng cho nhiệm vụ phụ | Hours Spent on Sub-Tasks | Số giờ thực tế của các nhiệm vụ phụ. | Chuẩn Odoo |
| Bảng chấm công | Timesheets | Danh sách các bảng chấm công. | Chuẩn Odoo |
| Đơn vị tính theo ngày | Encode Uom In Days | Đơn vị tính theo ngày. | Chuẩn Odoo |
| Giai đoạn | Project Phase | Chọn giai đoạn của dự án. | Tùy chỉnh Xboss |
| Project Department | Project Department | Chọn bộ phận thực hiện dự án. | Tùy chỉnh Xboss |
| Task | Task | Số lượng công việc rủi ro. | Tùy chỉnh Xboss |
| Task Risk Line | Task Risk Line | Danh sách các dòng công việc rủi ro. | Tùy chỉnh Xboss |
| Task Incident? | Task Incident? | Xác định công việc có phải là sự cố hay không. | Tùy chỉnh Xboss |
| Risk Line | Risk Line | Liên kết với dòng rủi ro. | Tùy chỉnh Xboss |
| Incident Photo | Incident Photo | Lưu trữ ảnh sự cố. | Tùy chỉnh Xboss |
| Original Task | Original Task | Liên kết với công việc gốc. | Tùy chỉnh Xboss |
| Được giao bởi | Assigned By | Xác định người giao việc. | Tùy chỉnh Xboss |
| Thành viên | Members | Danh sách thành viên tham gia. | Tùy chỉnh Xboss |
| User Ids Domain | User Ids Domain | - | Tùy chỉnh Xboss |
| Ngày hoàn thành thực tế | Actual Finished Date | Ghi lại ngày hoàn thành thực tế. | Tùy chỉnh Xboss |
| Code | Code | Mã định danh công việc. | Tùy chỉnh Xboss |
| Phối hợp thực hiện | Collaborator | Danh sách người phối hợp thực hiện. | Tùy chỉnh Xboss |
| Tính riêng tư | Privacy | Thiết lập quyền riêng tư. | Tùy chỉnh Xboss |
| Vấn đề dự án | Project Issue | Liên kết với vấn đề dự án. | Tùy chỉnh Xboss |
| Cho phép tạo vấn đề | Allow Issues | Cho phép tạo vấn đề. | Tùy chỉnh Xboss |
| Đếm số vấn đề | Count Issues | Số lượng vấn đề dự án. | Tùy chỉnh Xboss |
| Tiến độ Checklist | Checklist Progress | Tiến độ hoàn thành checklist. | Tùy chỉnh Xboss |
| Checklist | Checklists | Danh sách các checklist. | Tùy chỉnh Xboss |
| Các mục Checklist | Task Checklist Items | Các mục cần kiểm tra trong checklist. | Tùy chỉnh Xboss |
| Thời gian (ngày) | Duration (days) | Thời gian thực hiện dự kiến. | Tùy chỉnh Xboss |
| Đơn vị thời gian | Duration Unit | Đơn vị đo lường thời gian. | Tùy chỉnh Xboss |
| Xong % | Done % | Phần trăm hoàn thành công việc. | Tùy chỉnh Xboss |
| Mục lục phụ huynh | Parent Index | - | Tùy chỉnh Xboss |
| Nhân sự được giao | Assigned resources | Danh sách nhân sự được giao. | Tùy chỉnh Xboss |
| Nhiệm vụ được giao | Assignments | Các nguồn lực được phân công. | Tùy chỉnh Xboss |
| Đường cơ sở | Baselines | Các mốc thời gian cơ sở. | Tùy chỉnh Xboss |
| Phân đoạn | Segments | Các phân đoạn công việc. | Tùy chỉnh Xboss |
| Nỗ lực (giờ) | Effort (hours) | Tổng số giờ nỗ lực. | Tùy chỉnh Xboss |
| Budget (Billion) | Budget (Billion) | Ngân sách dự kiến. | Tùy chỉnh Xboss |
| Id lịch Gantt | Gantt Calendar Ids | Liên kết với lịch Gantt. | Tùy chỉnh Xboss |
| Liên kết | Linked | Liên kết với các nhiệm vụ khác. | Tùy chỉnh Xboss |
| Chế độ lập lịch | Scheduling Mode | Chế độ lập lịch công việc. | Tùy chỉnh Xboss |
| Loại ràng buộc | Constraint Type | Loại ràng buộc thời gian. | Tùy chỉnh Xboss |
| Ngày ràng buộc | Constraint Date | Ngày áp dụng ràng buộc. | Tùy chỉnh Xboss |
| Nỗ lực thúc đẩy | Effort Driven | Xác định nỗ lực thúc đẩy. | Tùy chỉnh Xboss |
| Lên lịch thủ công | Manually Scheduled | Xác định việc lập lịch thủ công. | Tùy chỉnh Xboss |
| Cuộn lên | Rollup | - | Tùy chỉnh Xboss |
| Giá trị WBS | WBS Value | Giá trị phân cấp công việc. | Tùy chỉnh Xboss |
| Gần như là Dateline | Is Nearly Dateline | Cảnh báo công việc gần đến hạn. | Tùy chỉnh Xboss |
| Đã qua ngày | Is Over Dateline | Cảnh báo công việc đã quá hạn. | Tùy chỉnh Xboss |
| Is Slipped Vs Baseline | Is Slipped Vs Baseline | Xác định việc trễ so với kế hoạch. | Tùy chỉnh Xboss |
| Loại KPI | KPI Type | - | Tùy chỉnh Xboss |
| Mô tả KPI | KPI Description | - | Tùy chỉnh Xboss |
| Mô tả kết quả | Result Description | - | Tùy chỉnh Xboss |
| Lặt Vặt | Miscellaneous | - | Tùy chỉnh Xboss |
| Người sở hữu | Owner | - | Tùy chỉnh Xboss |
| Người tham gia | Participant | - | Tùy chỉnh Xboss |
| Dự án đã đóng | Project Closed | - | Tùy chỉnh Xboss |
| Là dự án? | Is Project? | - | Tùy chỉnh Xboss |
| Ngày bắt đầu | Start date | - | Tùy chỉnh Xboss |
| Ngày dự kiến ​​bắt đầu định dạng | Planned Date Begin Formatted | - | Tùy chỉnh Xboss |
| Ngày kết thúc | End date | - | Tùy chỉnh Xboss |
| Phòng ban | Department | - | Tùy chỉnh Xboss |
| Nhân viên Được phân công | Assigned Employees | - | Tùy chỉnh Xboss |
| Nhân viên Liên quan | Associated Employees | Employees involving the task by logging timesheet. | Tùy chỉnh Xboss |
| Nhân viên Liên quan | Involving Employees | This field contains all the employees that are assigned to this task or have timesheet entries on this task. | Tùy chỉnh Xboss |
| Phòng ban Liên quan | Associated Departments | - | Tùy chỉnh Xboss |
| Chấm công dở dang | Timesheet Log In Progress | Technical field to indicate this task has a work in progress timesheet entry | Tùy chỉnh Xboss |
| Thời điểm bắt đầu | Start moment | - | Tùy chỉnh Xboss |
| Bạn có đang chấm công | Is login user doing | - | Tùy chỉnh Xboss |
| Team | Team | - | Tùy chỉnh Xboss |
| Maintenance Request | Maintenance Request | - | Tùy chỉnh Xboss |
| Machine Repair Ticket | Machine Repair Ticket | - | Tùy chỉnh Xboss |
| Type | Type | - | Tùy chỉnh Xboss |
| Repair Estimation Lines | Repair Estimation Lines | - | Tùy chỉnh Xboss |
| Construction Project | Construction Project | - | Tùy chỉnh Xboss |
| Task / Job Order | Task / Job Order | - | Tùy chỉnh Xboss |
| Is Job Order? | Is Job Order? | - | Tùy chỉnh Xboss |
| Job Cost Count | Job Cost Count | - | Tùy chỉnh Xboss |
| Job Cost Ids | Job Cost Ids | - | Tùy chỉnh Xboss |
| Stock Pickings | Stock Pickings | - | Tùy chỉnh Xboss |
| Move Ids | Move Ids | - | Tùy chỉnh Xboss |
| Material Plannings | Material Plannings | - | Tùy chỉnh Xboss |
| Consumed Materials | Consumed Materials | - | Tùy chỉnh Xboss |
| # of Stock Moves | # of Stock Moves | - | Tùy chỉnh Xboss |
| Project Parent Task | Project Parent Task | - | Tùy chỉnh Xboss |
| Child Tasks | Child Tasks | - | Tùy chỉnh Xboss |
| Notes Id | Notes Id | - | Tùy chỉnh Xboss |
| Notes | Notes | - | Tùy chỉnh Xboss |
| Job Number | Job Number | - | Tùy chỉnh Xboss |
| Trạng thái kết thúc | Finished Status | - | Tùy chỉnh Xboss |
| Là Đóng | Is Closed | - | Tùy chỉnh Xboss |
| Maintenance Request | Maintenance Request | Chọn yêu cầu bảo trì. | Tùy chỉnh Xboss |
| Maintenance Request Count | Maintenance Request Count | Số lượng yêu cầu bảo trì. | Tùy chỉnh Xboss |
| Maintenance Request Ids | Maintenance Request Ids | Danh sách yêu cầu bảo trì. | Tùy chỉnh Xboss |
| Waste Management | Waste Management | Danh sách quản lý chất thải. | Tùy chỉnh Xboss |
| Partner Name | Partner Name | Tên đối tác. | Tùy chỉnh Xboss |
| Color | Color | - | Tùy chỉnh Xboss |
| Boolean | Boolean | Trạng thái bổ sung. | Tùy chỉnh Xboss |
| Amount | Amount | Số tiền bổ sung. | Tùy chỉnh Xboss |
| Notes | Notes | Ghi chú bổ sung. | Tùy chỉnh Xboss |
| Number of documents attached | Number of documents attached | Số lượng tài liệu đính kèm. | Tùy chỉnh Xboss |
| Google Drawing Link | Google Drawing Link | Danh sách liên kết vẽ Google. | Tùy chỉnh Xboss |
| Contracting Drawing | Contracting Drawing | Danh sách bản vẽ hợp đồng. | Tùy chỉnh Xboss |
| Maintenance Equipment | Maintenance Equipment | Chọn thiết bị bảo trì. | Tùy chỉnh Xboss |
| Maintenance Equipments | Maintenance Equipments | Danh sách thiết bị bảo trì. | Tùy chỉnh Xboss |
| Maintenance Equipment Count | Maintenance Equipment Count | Số lượng thiết bị bảo trì. | Tùy chỉnh Xboss |
| Custom Maintenance Request | Custom Maintenance Request | Danh sách yêu cầu bảo trì tùy chỉnh. | Tùy chỉnh Xboss |
| Job Insp Ids | Job Insp Ids | Danh sách kiểm tra công việc. | Tùy chỉnh Xboss |
| Instructions | Instructions | Danh sách hướng dẫn. | Tùy chỉnh Xboss |
| Move Ids | Move Ids | Danh sách lệnh dịch chuyển kho. | Tùy chỉnh Xboss |
| Material Plan | Material Plan | Danh sách kế hoạch vật tư. | Tùy chỉnh Xboss |
| Subcontractor Joborder | Subcontractor Joborder | Chọn đơn hàng công việc nhà thầu phụ. | Tùy chỉnh Xboss |
| Nhà thầu phụ | Subcontractor | Chọn nhà thầu phụ. | Tùy chỉnh Xboss |
| Subcontractor Job order | Subcontractor Job order | Xác nhận đơn hàng công việc nhà thầu phụ. | Tùy chỉnh Xboss |
| Website Customer | Website Customer | Chọn khách hàng website. | Tùy chỉnh Xboss |
| Website Customer Name | Website Customer Name | Tên khách hàng website. | Tùy chỉnh Xboss |
| Website Customer Email | Website Customer Email | Email khách hàng website. | Tùy chỉnh Xboss |
| Website Customer Phone | Website Customer Phone | Số điện thoại khách hàng website. | Tùy chỉnh Xboss |
| Job Order Category | Job Order Category | Chọn loại đơn hàng công việc. | Tùy chỉnh Xboss |
| Meeting Count | Meeting Count | Số lượng cuộc họp. | Tùy chỉnh Xboss |
| Transmittal Documents | Transmittal Documents | Danh sách tài liệu chuyển giao. | Tùy chỉnh Xboss |
| Transmittal Document Count | Transmittal Document Count | Số lượng tài liệu chuyển giao. | Tùy chỉnh Xboss |
| Ngày bắt đầu | Starting Date | Ngày bắt đầu. | Tùy chỉnh Xboss |
| Là giai đoạn đóng | is_closed_stage | Xác nhận là giai đoạn đóng. | Tùy chỉnh Xboss |
| Báo cáo cho | Report To | Chọn người nhận báo cáo. | Tùy chỉnh Xboss |
| Tiến độ Danh sách kiểm tra | Progress Checklist | Nội dung tiến độ danh sách kiểm tra. | Tùy chỉnh Xboss |
| Loại tác vụ | Task Type | Chọn loại tác vụ. | Tùy chỉnh Xboss |
| Cho phép Cấu hình Người phụ trách Giai đoạn Tiếp theo | Allow Next Stage User | Danh sách người phụ trách giai đoạn tiếp theo. | Tùy chỉnh Xboss |
| Cho phép Cấu hình Người phụ trách Giai đoạn Tiếp theo | Allow Next Stage User | Cho phép cấu hình người phụ trách giai đoạn tiếp theo. | Tùy chỉnh Xboss |
| State Readonly | State Readonly | Xác nhận trạng thái chỉ đọc. | Tùy chỉnh Xboss |
| Ngày Hoàn thành Chỉ đọc | Readonly Done Date | Xác nhận ngày hoàn thành chỉ đọc. | Tùy chỉnh Xboss |
| Số lượng Tác vụ con Đã hoàn thành | Sub-task Done Count | Số lượng tác vụ con đã hoàn thành. | Tùy chỉnh Xboss |
| Vấn đề | Issues | Danh sách các vấn đề liên quan. | Tùy chỉnh Xboss |
| Vấn đề đã giải quyết | Done Issues | Số lượng vấn đề đã giải quyết. | Tùy chỉnh Xboss |
| Hiển thị vấn đề | Display issue | Nội dung hiển thị vấn đề. | Tùy chỉnh Xboss |
| Là Lỗi | Is Error | Đánh dấu tác vụ là lỗi. | Tùy chỉnh Xboss |
| Văn bản Lỗi | Text Error | Nội dung mô tả lỗi. | Tùy chỉnh Xboss |
| Tuyến cha | Parent Path | Đường dẫn phân cấp của tác vụ. | Tùy chỉnh Xboss |
| Mức độ | Level | Mức độ phân cấp của tác vụ. | Tùy chỉnh Xboss |
| Cảnh báo Hạn chót | Due Warning | Cảnh báo về hạn chót. | Tùy chỉnh Xboss |
| Quá hạn | Overdue | Đánh dấu tác vụ đã quá hạn. | Tùy chỉnh Xboss |
| Remaning Duration | Remaning Duration | Thời gian còn lại để thực hiện. | Tùy chỉnh Xboss |
| Các tệp đính kèm khác | Orther Attachments | Các tệp đính kèm khác. | Tùy chỉnh Xboss |
| Domain Partner As Internal User | Domain Partner As Internal User | - | Tùy chỉnh Xboss |
| Là dự án nội bộ? | Is Internal Project | Đánh dấu dự án nội bộ. | Tùy chỉnh Xboss |
| Mã WBS | WBS Number | Mã định danh cấu trúc phân chia công việc. | Tùy chỉnh Xboss |
| WBS Sort Key | WBS Sort Key | Khóa sắp xếp cho mã WBS. | Tùy chỉnh Xboss |
| Mail Template Id | Mail Template Id | Mẫu email gửi đi. | Tùy chỉnh Xboss |
| Đơn bán hàng | Sales Order | Đơn bán hàng liên kết với tác vụ. | Chuẩn Odoo |
| Hạng mục đơn bán hàng | Sales Order Item | Hạng mục đơn bán hàng để tính phí. | Chuẩn Odoo |
| Đơn bán hàng của dự án | Project's sale order | Đơn bán hàng của dự án. | Chuẩn Odoo |
| Có thể tính phí | Allow Billable | Cho phép tính phí cho tác vụ. | Chuẩn Odoo |
| Hiển thị đơn bán hàng | Display Sales Order | Hiển thị nút đơn bán hàng. | Chuẩn Odoo |
| Công văn | Documentary | Liên kết với công văn. | Tùy chỉnh Xboss |
| Công văn | Documentary Code | Mã số của công văn. | Tùy chỉnh Xboss |
| Thực hiện cần đính kèm chứng minh | Need Attachment When Processing | Yêu cầu đính kèm chứng minh. | Tùy chỉnh Xboss |
| Quản lý bằng Gantt | Is Manage With Gantt | Quản lý bằng biểu đồ Gantt. | Tùy chỉnh Xboss |
| Tác vụ tiếp sau | Successors | Danh sách các tác vụ tiếp sau. | Tùy chỉnh Xboss |
| Thời hạn(ngày) | Planned Duration (days) | Số ngày dự kiến thực hiện. | Tùy chỉnh Xboss |
| Cấu hình trường báo cáo | Report Fields Config | Cấu hình các trường trong báo cáo. | Tùy chỉnh Xboss |
| Là nhiệm vụ báo cáo | Is Report Task | Đánh dấu là nhiệm vụ báo cáo. | Tùy chỉnh Xboss |
| Là nhiệm vụ mẫu | Is Template Task | Đánh dấu là nhiệm vụ mẫu. | Tùy chỉnh Xboss |
| Nhiệm vụ | Duty | Liên kết với nhiệm vụ. | Tùy chỉnh Xboss |
| Subcontracting Job Cost Sheet | Subcontracting Job Cost Sheet | Bảng kê chi phí công việc. | Tùy chỉnh Xboss |
| Subcontracting Job Cost Sheet Lines | Subcontracting Job Cost Sheet Lines | Các dòng trong bảng kê chi phí. | Tùy chỉnh Xboss |
| Task Deliverables | Task Deliverables | Danh sách sản lượng bàn giao. | Tùy chỉnh Xboss |
| Định giá | Pricing Type | Phương thức định giá. | Chuẩn Odoo |
| Là sơ đồ dự án trống | Is Project map empty | Đánh dấu sơ đồ dự án trống. | Chuẩn Odoo |
| Có nhiều mục đơn bán hàng | Has Multi Sol | Xác định có nhiều mục đơn bán hàng. | Chuẩn Odoo |
| Giờ còn lại cho đơn bán hàng | Remaining Hours on SO | Số giờ còn lại cho đơn bán hàng. | Chuẩn Odoo |
| Giờ trống còn lại | Remaining Hours Available | - | Chuẩn Odoo |
| Mpp Id | Mpp Id | - | Tùy chỉnh Xboss |
| Price / Rate (Company Currency) | Price / Rate (Company Currency) | - | Tùy chỉnh Xboss |
| Product | Product | - | Tùy chỉnh Xboss |
| Construction Issue | Construction Issue | - | Tùy chỉnh Xboss |
| Số văn bản | Documentary Internal Code | - | Tùy chỉnh Xboss |
| Trích yếu | Documentary Name | - | Tùy chỉnh Xboss |
| Phòng ban | Department | - | Tùy chỉnh Xboss |
| Giao việc gốc | Assignment Parent | - | Tùy chỉnh Xboss |
| Bút phê / giao việc | Assignments | - | Tùy chỉnh Xboss |
| Project Team | Project Team | - | Tùy chỉnh Xboss |
| Site Engineer / Supervisor | Site Engineer / Supervisor | - | Tùy chỉnh Xboss |
| Store Officers | Store Officers | - | Tùy chỉnh Xboss |
| Security Guards | Security Guards | - | Tùy chỉnh Xboss |
| Team Members | Team Members | - | Tùy chỉnh Xboss |
| Price / Rate (Company Currency) | Price / Rate (Company Currency) | - | Tùy chỉnh Xboss |
| Product | Product | - | Tùy chỉnh Xboss |
| Request for Information | Request for Information | - | Tùy chỉnh Xboss |
| Select Subcontractor Hours Spent for Job Cost Line | Select Subcontractor Hours Spent for Job Cost Line | Select the source used to calculate work hours spent on the job cost line: either job orders or deliverable lines. | Tùy chỉnh Xboss |
| Capture Photos | Capture Photos | - | Tùy chỉnh Xboss |
| Số công việc nhà thầu | Subcontractor Job Number | - | Tùy chỉnh Xboss |
| Sales Contract | Sales Contract | - | Tùy chỉnh Xboss |
| Customer Contract Lines | Customer Contract Lines | - | Tùy chỉnh Xboss |
| Is Job Order | Is Job Order | - | Tùy chỉnh Xboss |
| Hợp đồng thầu phụ | Subcontractor Contract | - | Tùy chỉnh Xboss |
| Hợp đồng thầu phụ | Subcontractor Contract | - | Tùy chỉnh Xboss |
| Job Cost Sheet | Job Cost Sheet | - | Tùy chỉnh Xboss |
| Currency | Currency | - | Tùy chỉnh Xboss |
| Contract Value | Contract Value | - | Tùy chỉnh Xboss |
| Tax Amount | Tax Amount | - | Tùy chỉnh Xboss |
| Total Amount Including Tax | Total Amount Including Tax | - | Tùy chỉnh Xboss |
| Blanket Orders | Blanket Orders | - | Tùy chỉnh Xboss |
| Blanket Orders | Blanket Orders | - | Tùy chỉnh Xboss |
| Material Requisitions | Material Requisitions | - | Tùy chỉnh Xboss |
| Ngày mở kỳ kế hoạch vật tư | Material Plan Opening Date | - | Tùy chỉnh Xboss |
| Task Deliverable | Task Deliverable | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Đang hoạt động | Người dùng nhập | mặc định True; gán thêm khi lưu mới | - | Luôn sửa được |
| Tiêu đề | Người dùng nhập | gán thêm khi lưu mới; mặc định theo màn hình hoặc nút mở chứng từ | Luôn bắt buộc | Khóa khi theo điều kiện trên màn hình |
| Mô tả | Người dùng nhập | - | - | Luôn sửa được |
| Mức độ ưu tiên | Người dùng nhập | mặc định Thấp | - | Luôn sửa được |
| Trình tự | Người dùng nhập | mặc định 10 | - | Khóa khi luôn khóa trên một số màn hình |
| Giai đoạn | Tự tính | mặc định _get_default_stage_id; gán thêm khi lưu mới; tự tính từ Dự án (có lưu) | - | Khóa khi luôn khóa trên một số màn hình |
| Thẻ | Người dùng nhập | - | - | Luôn sửa được |
| Trạng thái | Tự tính | mặc định 01_in_progress; tự tính từ Giai đoạn (có lưu) | Luôn bắt buộc | Khóa khi luôn khóa trên một số màn hình hoặc State Readonly |
| Hạn xử lý | Người dùng nhập | - | Luôn bắt buộc trên màn hình | Luôn sửa được |
| Ngày phân công | Hệ thống điền | gán thêm khi lưu mới | - | Không sửa tay |
| Hạn chót | Tự tính | tự tính từ Hạn xử lý (có lưu) | - | Luôn sửa được |
| Cập nhật giai đoạn lần cuối | Hệ thống điền | gán thêm khi lưu mới | - | Không sửa tay |
| Dự án | Người dùng nhập | gán thêm khi lưu mới; mặc định theo màn hình hoặc nút mở chứng từ; điền khi đổi Công ty; điền khi đổi Loại tác vụ | Luôn bắt buộc trên màn hình | Khóa khi luôn khóa trên một số màn hình hoặc theo điều kiện trên màn hình |
| Hiển thị trong dự án | Hệ thống điền | mặc định True; gán thêm khi lưu mới | - | Không sửa tay |
| Thuộc tính | Người dùng nhập | - | - | Luôn sửa được |
| Thời gian được phân bổ | Người dùng nhập | - | - | Luôn sửa được |
| Thời gian đã phân bổ cho nhiệm vụ phụ | Tự tính | tự tính | - | Luôn sửa được |
| Người phụ trách | Người dùng nhập | mặc định _default_user_ids; tự điền lúc tạo mới; gán thêm khi lưu mới; mặc định theo màn hình hoặc nút mở chứng từ | Khi không Dự án | Luôn sửa được |
| Tên người dùng cổng thông tin | Tự tính | tự tính từ Người phụ trách | - | Luôn sửa được |
| Trạng thái giai đoạn cá nhân | Tự tính | tự tính từ Uid, Người phụ trách | - | Luôn sửa được |
| Giai đoạn cá nhân | Tự tính | mặc định tính lúc tạo mới [Code]; gán thêm khi lưu mới; tự tính từ Trạng thái giai đoạn cá nhân | - | Luôn sửa được |
| Khách hàng | Tự tính | tự điền lúc tạo mới; mặc định theo màn hình hoặc nút mở chứng từ; điền khi đổi Dự án; điền khi đổi Hạng mục đơn bán hàng; tự tính từ Dự án, Có thể tính phí (có lưu) | - | Khóa khi luôn khóa trên một số màn hình |
| Email cc | Người dùng nhập | - | - | Luôn sửa được |
| Công ty | Tự tính | mặc định _default_company_id; tự điền lúc tạo mới; gán thêm khi lưu mới; tự tính (có lưu) | - | Luôn sửa được |
| Mã màu | Người dùng nhập | - | - | Luôn sửa được |
| Trạng thái đánh giá dự án | Tự lấy | lấy từ Dự án | - | Luôn sửa được |
| Tệp đính kèm chính | Tự tính | tự tính | - | Luôn sửa được |
| Ảnh bìa | Người dùng nhập | - | - | Luôn sửa được |
| Nhiệm vụ chính | Hệ thống điền | mặc định theo màn hình hoặc nút mở chứng từ | - | Không sửa tay |
| Nhiệm vụ phụ | Người dùng nhập | - | - | Luôn sửa được |
| Số nhiệm vụ phụ | Tự tính | tự tính từ Nhiệm vụ phụ | - | Luôn sửa được |
| Số nhiệm vụ phụ đã đóng | Tự tính | tự tính từ Nhiệm vụ phụ | - | Luôn sửa được |
| Giờ làm việc để phân công | Tự tính | tự tính từ Được tạo vào, Hạn xử lý, Ngày phân công (có lưu) | - | Luôn sửa được |
| Giờ làm việc để đóng | Tự tính | tự tính từ Được tạo vào, Hạn xử lý, Ngày phân công (có lưu) | - | Luôn sửa được |
| Ngày làm việc để phân công | Tự tính | tự tính từ Được tạo vào, Hạn xử lý, Ngày phân công (có lưu) | - | Luôn sửa được |
| Ngày làm việc để đóng | Tự tính | tự tính từ Được tạo vào, Hạn xử lý, Ngày phân công (có lưu) | - | Luôn sửa được |
| Mốc thời gian | Tự lấy | lấy từ Dự án | - | Luôn sửa được |
| Mốc thời gian | Tự tính | mặc định theo màn hình hoặc nút mở chứng từ; tự tính từ Dự án (có lưu) | - | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Có mốc thời gian chậm trễ và chưa đạt được | Tự tính | tự tính | - | Luôn sửa được |
| Phần phụ thuộc nhiệm vụ | Tự lấy | lấy từ Dự án | - | Luôn sửa được |
| Bị chặn bởi | Người dùng nhập | - | - | Luôn sửa được |
| Nhiệm vụ phụ thuộc | Tự tính | tự tính từ Chặn | - | Luôn sửa được |
| Hiển thị nút Nhiệm vụ chính | Tự tính | tự tính | - | Luôn sửa được |
| Lặp lại | Người dùng nhập | - | - | Luôn sửa được |
| Nhiệm vụ lặp lại | Tự tính | tự tính từ Chu kỳ lặp | - | Luôn sửa được |
| Chu kỳ lặp | Người dùng nhập | gán thêm khi lưu mới | - | Luôn sửa được |
| Lặp lại mỗi | Tự tính | mặc định 1; tự tính từ Lặp lại | Khi Lặp lại | Luôn sửa được |
| Đơn vị tính lặp lại | Tự tính | mặc định Tuần; tự tính từ Lặp lại | Khi Lặp lại | Luôn sửa được |
| Cho đến | Tự tính | mặc định Mãi mãi; tự tính từ Lặp lại | Khi Lặp lại | Luôn sửa được |
| Ngày kết thúc | Tự tính | tự điền lúc tạo mới; tự tính từ Lặp lại | Khi Cho đến là Cho đến | Luôn sửa được |
| Tài khoản phân tích | Tự tính | tự điền lúc tạo mới; tự tính (có lưu) | - | Luôn sửa được |
| Recurrent | Người dùng nhập | mặc định False; gán thêm khi lưu mới; điền khi đổi Lặp lại | - | Luôn sửa được |
| Start Date | Người dùng nhập | mặc định fields.Date.context_today | - | Luôn sửa được |
| Repeat Every | Người dùng nhập | mặc định 1 | - | Luôn sửa được |
| Unit | Người dùng nhập | mặc định Weeks | Luôn bắt buộc | Luôn sửa được |
| Sun | Người dùng nhập | - | - | Luôn sửa được |
| Mon | Người dùng nhập | - | - | Luôn sửa được |
| Tue | Người dùng nhập | - | - | Luôn sửa được |
| Wed | Người dùng nhập | - | - | Luôn sửa được |
| Thu | Người dùng nhập | - | - | Luôn sửa được |
| Fri | Người dùng nhập | - | - | Luôn sửa được |
| Sat | Người dùng nhập | - | - | Luôn sửa được |
| Until | Người dùng nhập | mặc định Forever | - | Luôn sửa được |
| End Date | Người dùng nhập | - | - | Luôn sửa được |
| Last Recurrence | Hệ thống điền | - | - | Không sửa tay |
| Upcoming Dates | Tự tính | tự tính từ Recurrent, Repeat Every, Unit, Start Date | - | Luôn sửa được |
| Active Analytic Account | Tự tính | tự tính | - | Luôn sửa được |
| Dùng quản thời gian biểu | Tự tính | tự tính | - | Không sửa tay (tự tính hoặc tự lấy) |
| Giờ còn lại | Tự tính | tự tính từ Giờ đã dùng, Giờ đã dùng cho nhiệm vụ phụ, Thời gian được phân bổ (có lưu) | - | Không sửa tay (tự tính hoặc tự lấy) |
| Giờ đã dùng | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Tổng giờ | Tự tính | tự tính từ Giờ đã dùng, Giờ đã dùng cho nhiệm vụ phụ (có lưu) | - | Luôn sửa được |
| Tiến độ | Tự tính | tự tính từ Giờ đã dùng, Giờ đã dùng cho nhiệm vụ phụ, Thời gian được phân bổ (có lưu) | - | Luôn sửa được |
| Overtime | Tự tính | tự tính từ Giờ đã dùng, Giờ đã dùng cho nhiệm vụ phụ, Thời gian được phân bổ (có lưu) | - | Luôn sửa được |
| Giờ đã dùng cho nhiệm vụ phụ | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Bảng chấm công | Người dùng nhập | - | - | Luôn sửa được |
| Đơn vị tính theo ngày | Tự tính | mặc định tính lúc tạo mới [Code]; tự tính | - | Luôn sửa được |
| Giai đoạn | Người dùng nhập | - | - | Luôn sửa được |
| Project Department | Tự lấy | lấy từ Dự án | - | Luôn sửa được |
| Task | Tự tính | tự tính | - | Luôn sửa được |
| Task Risk Line | Người dùng nhập | - | - | Luôn sửa được |
| Task Incident? | Người dùng nhập | mặc định False; mặc định theo màn hình hoặc nút mở chứng từ | - | Luôn sửa được |
| Risk Line | Người dùng nhập | - | - | Luôn sửa được |
| Incident Photo | Người dùng nhập | - | - | Luôn sửa được |
| Original Task | Người dùng nhập | - | - | Luôn sửa được |
| Được giao bởi | Người dùng nhập | mặc định tính lúc tạo mới [Code]; tự điền lúc tạo mới | Luôn bắt buộc trên màn hình | Khóa khi luôn khóa trên một số màn hình |
| Thành viên | Tự tính | tự tính | - | Luôn sửa được |
| User Ids Domain | Tự tính | tự tính từ Uid, Thành viên | - | Luôn sửa được |
| Ngày hoàn thành thực tế | Người dùng nhập | điền khi đổi Ngày hoàn thành thực tế | - | Luôn sửa được |
| Code | Người dùng nhập | - | - | Luôn sửa được |
| Phối hợp thực hiện | Người dùng nhập | - | - | Luôn sửa được |
| Tính riêng tư | Tự lấy | lấy từ Dự án | - | Luôn sửa được |
| Vấn đề dự án | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Cho phép tạo vấn đề | Tự lấy | lấy từ Dự án | - | Luôn sửa được |
| Đếm số vấn đề | Tự tính | tự tính | - | Luôn sửa được |
| Tiến độ Checklist | Tự tính | tự tính từ Các mục Checklist (có lưu) | - | Luôn sửa được |
| Checklist | Người dùng nhập | - | - | Luôn sửa được |
| Các mục Checklist | Người dùng nhập | - | - | Luôn sửa được |
| Thời gian (ngày) | Người dùng nhập | mặc định -1 | - | Luôn sửa được |
| Đơn vị thời gian | Người dùng nhập | mặc định d | - | Luôn sửa được |
| Xong % | Người dùng nhập | mặc định 0 | - | Luôn sửa được |
| Mục lục phụ huynh | Người dùng nhập | mặc định 0 | - | Luôn sửa được |
| Nhân sự được giao | Người dùng nhập | - | - | Luôn sửa được |
| Nhiệm vụ được giao | Người dùng nhập | - | - | Luôn sửa được |
| Đường cơ sở | Người dùng nhập | - | - | Luôn sửa được |
| Phân đoạn | Người dùng nhập | - | - | Luôn sửa được |
| Nỗ lực (giờ) | Người dùng nhập | mặc định 0 | - | Luôn sửa được |
| Budget (Billion) | Người dùng nhập | mặc định 0.0 | - | Luôn sửa được |
| Id lịch Gantt | Tự tính | tự tính từ Dự án, Dự án (có lưu) | - | Luôn sửa được |
| Liên kết | Người dùng nhập | - | - | Luôn sửa được |
| Chế độ lập lịch | Người dùng nhập | - | - | Luôn sửa được |
| Loại ràng buộc | Người dùng nhập | - | - | Luôn sửa được |
| Ngày ràng buộc | Người dùng nhập | điền khi đổi Loại ràng buộc | - | Luôn sửa được |
| Nỗ lực thúc đẩy | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Lên lịch thủ công | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Cuộn lên | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Giá trị WBS | Người dùng nhập | - | - | Luôn sửa được |
| Gần như là Dateline | Tự tính | tự tính từ Xong %, Ngày kết thúc | - | Luôn sửa được |
| Đã qua ngày | Tự tính | tự tính từ Xong %, Ngày kết thúc | - | Luôn sửa được |
| Is Slipped Vs Baseline | Tự tính | tự tính từ Ngày kết thúc (có lưu) | - | Luôn sửa được |
| Loại KPI | Người dùng nhập | - | - | Luôn sửa được |
| Mô tả KPI | Người dùng nhập | - | - | Luôn sửa được |
| Mô tả kết quả | Người dùng nhập | - | - | Luôn sửa được |
| Lặt Vặt | Người dùng nhập | mặc định Not Started Yet; điền khi đổi Ngày hoàn thành thực tế, Ngày kết thúc | - | Luôn sửa được |
| Người sở hữu | Người dùng nhập | - | - | Luôn sửa được |
| Người tham gia | Người dùng nhập | - | - | Luôn sửa được |
| Dự án đã đóng | Hệ thống điền | - | - | Không sửa tay |
| Là dự án? | Hệ thống điền | mặc định False; mặc định theo màn hình hoặc nút mở chứng từ | - | Không sửa tay |
| Ngày bắt đầu | Người dùng nhập | - | - | Luôn sửa được |
| Ngày dự kiến ​​bắt đầu định dạng | Tự tính | tự tính từ Ngày bắt đầu | - | Luôn sửa được |
| Ngày kết thúc | Người dùng nhập | - | - | Luôn sửa được |
| Phòng ban | Tự lấy | lấy từ Dự án | - | Luôn sửa được |
| Nhân viên Được phân công | Tự tính | tự tính từ Công ty | - | Luôn sửa được |
| Nhân viên Liên quan | Tự tính | tự tính từ Bảng chấm công | - | Luôn sửa được |
| Nhân viên Liên quan | Tự tính | tự tính từ Nhân viên Liên quan, Nhân viên Được phân công | - | Luôn sửa được |
| Phòng ban Liên quan | Tự tính | tự tính từ Nhân viên Liên quan | - | Luôn sửa được |
| Chấm công dở dang | Tự tính | tự tính | - | Luôn sửa được |
| Thời điểm bắt đầu | Tự tính | tự tính từ All wip timesheet | - | Luôn sửa được |
| Bạn có đang chấm công | Tự tính | tự tính | - | Luôn sửa được |
| Team | Người dùng nhập | - | - | Luôn sửa được |
| Maintenance Request | Hệ thống điền | - | - | Không sửa tay |
| Machine Repair Ticket | Hệ thống điền | - | - | Không sửa tay |
| Type | Hệ thống điền | mặc định theo màn hình hoặc nút mở chứng từ | - | Không sửa tay |
| Repair Estimation Lines | Người dùng nhập | - | - | Luôn sửa được |
| Construction Project | Người dùng nhập | điền khi đổi Task / Job Order | Khi Là dự án? | Luôn sửa được |
| Task / Job Order | Người dùng nhập | - | Khi Là dự án? | Luôn sửa được |
| Is Job Order? | Người dùng nhập | mặc định theo màn hình hoặc nút mở chứng từ | - | Luôn sửa được |
| Job Cost Count | Tự tính | tự tính | - | Luôn sửa được |
| Job Cost Ids | Người dùng nhập | - | - | Luôn sửa được |
| Stock Pickings | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Move Ids | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Material Plannings | Người dùng nhập | - | - | Luôn sửa được |
| Consumed Materials | Người dùng nhập | - | - | Luôn sửa được |
| # of Stock Moves | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Project Parent Task | Hệ thống điền | - | - | Không sửa tay |
| Child Tasks | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Notes Id | Người dùng nhập | - | - | Luôn sửa được |
| Notes | Tự tính | tự tính | - | Luôn sửa được |
| Job Number | Người dùng nhập | gán thêm khi lưu mới | - | Khóa khi luôn khóa trên một số màn hình |
| Trạng thái kết thúc | Tự tính | tự tính từ Giai đoạn, Hạn chót, Ngày hoàn thành thực tế (có lưu) | - | Luôn sửa được |
| Là Đóng | Tự tính | tự tính từ Giai đoạn (có lưu) | - | Luôn sửa được |
| Maintenance Request | Người dùng nhập | - | - | Luôn sửa được |
| Maintenance Request Count | Tự tính | tự tính từ Custom Maintenance Request | - | Luôn sửa được |
| Maintenance Request Ids | Người dùng nhập | - | - | Luôn sửa được |
| Waste Management | Người dùng nhập | - | - | Luôn sửa được |
| Partner Name | Người dùng nhập | - | - | Luôn sửa được |
| Color | Người dùng nhập | - | - | Luôn sửa được |
| Boolean | Người dùng nhập | - | - | Luôn sửa được |
| Amount | Người dùng nhập | - | - | Luôn sửa được |
| Notes | Người dùng nhập | - | - | Luôn sửa được |
| Number of documents attached | Tự tính | tự tính | - | Luôn sửa được |
| Google Drawing Link | Người dùng nhập | - | - | Luôn sửa được |
| Contracting Drawing | Người dùng nhập | - | - | Luôn sửa được |
| Maintenance Equipment | Hệ thống điền | - | - | Không sửa tay |
| Maintenance Equipments | Hệ thống điền | - | - | Không sửa tay |
| Maintenance Equipment Count | Tự tính | tự tính từ Maintenance Equipments | - | Luôn sửa được |
| Custom Maintenance Request | Hệ thống điền | - | - | Không sửa tay |
| Job Insp Ids | Người dùng nhập | - | - | Luôn sửa được |
| Instructions | Người dùng nhập | - | - | Luôn sửa được |
| Move Ids | Hệ thống điền | - | - | Không sửa tay |
| Material Plan | Người dùng nhập | - | - | Luôn sửa được |
| Subcontractor Joborder | Người dùng nhập | - | - | Luôn sửa được |
| Nhà thầu phụ | Hệ thống điền | - | - | Không sửa tay |
| Subcontractor Job order | Hệ thống điền | mặc định False; mặc định theo màn hình hoặc nút mở chứng từ | - | Không sửa tay |
| Website Customer | Người dùng nhập | - | - | Luôn sửa được |
| Website Customer Name | Người dùng nhập | - | - | Luôn sửa được |
| Website Customer Email | Người dùng nhập | - | - | Luôn sửa được |
| Website Customer Phone | Người dùng nhập | - | - | Luôn sửa được |
| Job Order Category | Người dùng nhập | - | - | Luôn sửa được |
| Meeting Count | Tự tính | tự tính | - | Luôn sửa được |
| Transmittal Documents | Người dùng nhập | - | - | Luôn sửa được |
| Transmittal Document Count | Tự tính | tự tính từ Transmittal Documents | - | Luôn sửa được |
| Ngày bắt đầu | Người dùng nhập | - | - | Luôn sửa được |
| Là giai đoạn đóng | Tự lấy | lấy từ Giai đoạn | - | Luôn sửa được |
| Báo cáo cho | Người dùng nhập | - | - | Luôn sửa được |
| Tiến độ Danh sách kiểm tra | Tự tính | tự tính | - | Luôn sửa được |
| Loại tác vụ | Người dùng nhập | mặc định Tác vụ dự án; mặc định theo màn hình hoặc nút mở chứng từ; điền khi đổi Loại tác vụ | - | Khóa khi theo điều kiện trên màn hình |
| Cho phép Cấu hình Người phụ trách Giai đoạn Tiếp theo | Tự tính | tự tính từ Create uid, Người phụ trách, Được giao bởi (có lưu) | - | Luôn sửa được |
| Cho phép Cấu hình Người phụ trách Giai đoạn Tiếp theo | Tự tính | tự tính từ Uid, Cho phép Cấu hình Người phụ trách Giai đoạn Tiếp theo | - | Luôn sửa được |
| State Readonly | Tự tính | tự tính từ Uid, Người phụ trách, Dự án | - | Luôn sửa được |
| Ngày Hoàn thành Chỉ đọc | Tự tính | tự tính từ Create uid | - | Luôn sửa được |
| Số lượng Tác vụ con Đã hoàn thành | Tự tính | tự tính từ Nhiệm vụ phụ | - | Luôn sửa được |
| Vấn đề | Người dùng nhập | - | - | Luôn sửa được |
| Vấn đề đã giải quyết | Tự tính | tự tính | - | Không sửa tay (tự tính hoặc tự lấy) |
| Hiển thị vấn đề | Tự tính | tự tính từ Vấn đề đã giải quyết, Vấn đề đã giải quyết | - | Luôn sửa được |
| Là Lỗi | Tự tính | mặc định False; tự tính từ Người phụ trách, Team, Ngày bắt đầu, Hạn xử lý | - | Luôn sửa được |
| Văn bản Lỗi | Tự tính | tự tính từ Người phụ trách, Team, Ngày bắt đầu, Hạn xử lý | - | Luôn sửa được |
| Tuyến cha | Người dùng nhập | - | - | Luôn sửa được |
| Mức độ | Tự tính | tự tính từ Nhiệm vụ chính | - | Luôn sửa được |
| Cảnh báo Hạn chót | Tự tính | tự tính từ Hạn chót, Ngày hoàn thành thực tế | - | Luôn sửa được |
| Quá hạn | Người dùng nhập | - | - | Luôn sửa được |
| Remaning Duration | Tự tính | tự tính từ Hạn chót, Ngày hoàn thành thực tế | - | Luôn sửa được |
| Các tệp đính kèm khác | Tự tính | tự tính | - | Luôn sửa được |
| Domain Partner As Internal User | Tự tính | tự tính từ Là dự án nội bộ? (có lưu) | - | Luôn sửa được |
| Là dự án nội bộ? | Tự lấy | lấy từ Dự án | - | Luôn sửa được |
| Mã WBS | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| WBS Sort Key | Tự tính | tự tính từ Mã WBS (có lưu) | - | Không sửa tay (tự tính hoặc tự lấy) |
| Mail Template Id | Tự lấy | lấy từ Giai đoạn | - | Luôn sửa được |
| Đơn bán hàng | Tự tính | tự tính từ Hạng mục đơn bán hàng, Dự án, Có thể tính phí (có lưu) | - | Luôn sửa được |
| Hạng mục đơn bán hàng | Tự tính | tự tính từ Khách hàng, Có thể tính phí, Khách hàng, Có thể tính phí (có lưu) | - | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Đơn bán hàng của dự án | Tự lấy | lấy từ Dự án | - | Luôn sửa được |
| Có thể tính phí | Tự lấy | lấy từ Dự án | - | Luôn sửa được |
| Hiển thị đơn bán hàng | Tự tính | tự tính từ Đơn bán hàng | - | Luôn sửa được |
| Công văn | Người dùng nhập | - | - | Luôn sửa được |
| Công văn | Tự lấy | lấy từ Công văn | - | Luôn sửa được |
| Thực hiện cần đính kèm chứng minh | Tự lấy | lấy từ Công văn | - | Khóa khi luôn khóa trên một số màn hình |
| Quản lý bằng Gantt | Tự lấy | lấy từ Dự án | - | Luôn sửa được |
| Tác vụ tiếp sau | Người dùng nhập | - | - | Luôn sửa được |
| Thời hạn(ngày) | Tự tính | tự tính từ Ngày bắt đầu, Ngày kết thúc | - | Luôn sửa được |
| Cấu hình trường báo cáo | Người dùng nhập | mặc định _default_report_fields_config | - | Luôn sửa được |
| Là nhiệm vụ báo cáo | Người dùng nhập | mặc định False; gán thêm khi lưu mới | - | Luôn sửa được |
| Là nhiệm vụ mẫu | Người dùng nhập | mặc định False; gán thêm khi lưu mới; mặc định theo màn hình hoặc nút mở chứng từ | - | Luôn sửa được |
| Nhiệm vụ | Người dùng nhập | - | - | Luôn sửa được |
| Subcontracting Job Cost Sheet | Người dùng nhập | điền khi đổi Dự án | - | Luôn sửa được |
| Subcontracting Job Cost Sheet Lines | Người dùng nhập | điền khi đổi Dự án | - | Luôn sửa được |
| Task Deliverables | Người dùng nhập | - | - | Luôn sửa được |
| Định giá | Tự lấy | lấy từ Dự án | - | Luôn sửa được |
| Là sơ đồ dự án trống | Tự tính | tự tính | - | Luôn sửa được |
| Có nhiều mục đơn bán hàng | Tự tính | tự tính từ Bảng chấm công | - | Luôn sửa được |
| Giờ còn lại cho đơn bán hàng | Tự tính | tự tính từ Hạng mục đơn bán hàng, Bảng chấm công | - | Luôn sửa được |
| Giờ trống còn lại | Tự lấy | lấy từ Hạng mục đơn bán hàng | - | Luôn sửa được |
| Mpp Id | Người dùng nhập | - | - | Luôn sửa được |
| Price / Rate (Company Currency) | Người dùng nhập | mặc định 0.0 | - | Luôn sửa được |
| Product | Người dùng nhập | - | - | Luôn sửa được |
| Construction Issue | Hệ thống điền | - | - | Không sửa tay |
| Số văn bản | Tự lấy | lấy từ Công văn | - | Luôn sửa được |
| Trích yếu | Tự lấy | lấy từ Công văn | - | Luôn sửa được |
| Phòng ban | Tự tính | tự tính từ Người phụ trách (có lưu) | - | Luôn sửa được |
| Giao việc gốc | Người dùng nhập | - | - | Luôn sửa được |
| Bút phê / giao việc | Người dùng nhập | - | - | Luôn sửa được |
| Project Team | Người dùng nhập | - | - | Luôn sửa được |
| Site Engineer / Supervisor | Người dùng nhập | - | - | Luôn sửa được |
| Store Officers | Người dùng nhập | - | - | Luôn sửa được |
| Security Guards | Người dùng nhập | - | - | Luôn sửa được |
| Team Members | Người dùng nhập | - | - | Luôn sửa được |
| Price / Rate (Company Currency) | Người dùng nhập | mặc định 0.0; điền khi đổi Dự án | - | Luôn sửa được |
| Product | Người dùng nhập | điền khi đổi Dự án | - | Luôn sửa được |
| Request for Information | Hệ thống điền | - | - | Không sửa tay |
| Select Subcontractor Hours Spent for Job Cost Line | Người dùng nhập | mặc định Based on Job Orders | - | Luôn sửa được |
| Capture Photos | Người dùng nhập | - | - | Luôn sửa được |
| Số công việc nhà thầu | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Sales Contract | Người dùng nhập | - | - | Luôn sửa được |
| Customer Contract Lines | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Is Job Order | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Hợp đồng thầu phụ | Người dùng nhập | - | - | Luôn sửa được |
| Hợp đồng thầu phụ | Tự tính | tự tính từ Hợp đồng thầu phụ (có lưu) | - | Luôn sửa được |
| Job Cost Sheet | Người dùng nhập | - | - | Luôn sửa được |
| Currency | Tự lấy | lấy từ Công ty | - | Luôn sửa được |
| Contract Value | Người dùng nhập | - | - | Luôn sửa được |
| Tax Amount | Người dùng nhập | - | - | Luôn sửa được |
| Total Amount Including Tax | Tự tính | tự tính từ Contract Value, Tax Amount (có lưu) | - | Luôn sửa được |
| Blanket Orders | Người dùng nhập | - | - | Luôn sửa được |
| Blanket Orders | Tự tính | tự tính từ Blanket Orders | - | Luôn sửa được |
| Material Requisitions | Tự tính | tự tính từ Stock Pickings | - | Luôn sửa được |
| Ngày mở kỳ kế hoạch vật tư | Người dùng nhập | - | - | Luôn sửa được |
| Task Deliverable | Tự tính | tự tính | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Mức độ ưu tiên:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Thấp | M/Đ ưu tiên thấp |
| Cao | M/Đ ưu tiên cao |

Giá trị của Đơn vị tính lặp lại:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Ngày | Đơn vị tính lặp lại theo ngày |
| Tuần | Đơn vị tính lặp lại theo tuần |
| Tháng | Đơn vị tính lặp lại theo tháng |
| Năm | Đơn vị tính lặp lại theo năm |

Giá trị của Cho đến:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Mãi mãi | - |
| Cho đến | - |

Giá trị của Unit:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Days | Đơn vị tính ngày |
| Weeks | Đơn vị tính tuần |
| Months | Đơn vị tính tháng |
| Years | Đơn vị tính năm |

Giá trị của Until:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Forever | Lặp lại mãi mãi |
| Until | Lặp lại cho đến khi có điều kiện |

Giá trị của Chế độ lập lịch:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Normal | Chế độ lập lịch thông thường |
| Fixed Duration | Chế độ lập lịch cố định thời gian |
| Fixed Effort | Chế độ lập lịch cố định công sức |
| Fixed Units | - |

Giá trị của Loại ràng buộc:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Phải bắt đầu vào | Ràng buộc bắt đầu vào một thời điểm |
| Phải hoàn thành vào | - |
| Bắt đầu không sớm hơn | Ràng buộc bắt đầu vào một thời điểm |
| Bắt đầu chậm nhất là | Ràng buộc bắt đầu chậm nhất là một thời điểm |
| Kết thúc không sớm hơn | Ràng buộc kết thúc không sớm hơn một thời điểm |
| Hoàn thành chậm nhất là | Ràng buộc hoàn thành chậm nhất là một thời điểm |
| As soon as possible | Ràng buộc bắt đầu càng sớm càng tốt |
| As late as possible | Ràng buộc bắt đầu càng muộn càng tốt |

Giá trị của Loại KPI:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Deadline | Loại KPI dựa trên thời hạn |
| Quantity | Loại KPI dựa trên số lượng |
| Other | Loại KPI khác |

Giá trị của Lặt Vặt:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Not Started Yet | Chưa bắt đầu |
| In Progress | Đang thực hiện |
| Completed | - |
| Early | Hoàn thành sớm |
| On Time | Hoàn thành đúng hạn |
| Late | Hoần thành trễ |

Giá trị của Type:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Diagnosys | Loại tác vụ chẩn đoán |
| Work Order | Loại tác vụ đơn hàng công việc |

Giá trị của Job Order Category:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| New Request | Danh mục yêu cầu mới |
| Maintenance | Danh mục bảo trì |
| Repair | - |
| Technical | Danh mục kỹ thuật |
| Other | Danh mục khác |

Giá trị của Loại tác vụ:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Tác vụ khác | T tác vụ khác |
| Tác vụ dự án | Tác vụ dự án |

Giá trị của Cảnh báo Hạn chót:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Sắp đến hạn | Cảnh báo sắp đến hạn |
| Quá hạn | Cảnh báo đã quá hạn |

Giá trị của Select Subcontractor Hours Spent for Job Cost Line:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Based on Job Orders | - |
| Based on Deliverable Lines | - |

## Giá trị tự động điền

Lúc tạo mới:
- Đang hoạt động: mặc định True; gán thêm khi lưu mới
- Mức độ ưu tiên: mặc định Thấp
- Trình tự: mặc định 10
- Giai đoạn: mặc định _get_default_stage_id; gán thêm khi lưu mới; tự tính từ Dự án (có lưu)
- Trạng thái: mặc định 01_in_progress; tự tính từ Giai đoạn (có lưu)
- Hiển thị trong dự án: mặc định True; gán thêm khi lưu mới
- Người phụ trách: mặc định _default_user_ids; tự điền lúc tạo mới; gán thêm khi lưu mới; mặc định theo màn hình hoặc nút mở chứng từ
- Giai đoạn cá nhân: mặc định tính lúc tạo mới [Code]; gán thêm khi lưu mới; tự tính từ Trạng thái giai đoạn cá nhân
- Công ty: mặc định _default_company_id; tự điền lúc tạo mới; gán thêm khi lưu mới; tự tính (có lưu)
- Lặp lại mỗi: mặc định 1; tự tính từ Lặp lại
- Đơn vị tính lặp lại: mặc định Tuần; tự tính từ Lặp lại
- Cho đến: mặc định Mãi mãi; tự tính từ Lặp lại
- Recurrent: mặc định False; gán thêm khi lưu mới; điền khi đổi Lặp lại
- Start Date: mặc định fields.Date.context_today
- Repeat Every: mặc định 1
- Unit: mặc định Weeks
- Until: mặc định Forever
- Đơn vị tính theo ngày: mặc định tính lúc tạo mới [Code]; tự tính
- Task Incident?: mặc định False; mặc định theo màn hình hoặc nút mở chứng từ
- Được giao bởi: mặc định tính lúc tạo mới [Code]; tự điền lúc tạo mới
- Thời gian (ngày): mặc định -1
- Đơn vị thời gian: mặc định d
- Xong %: mặc định 0
- Mục lục phụ huynh: mặc định 0
- Nỗ lực (giờ): mặc định 0
- Budget (Billion): mặc định 0.0
- Nỗ lực thúc đẩy: mặc định False
- Lên lịch thủ công: mặc định False
- Cuộn lên: mặc định False
- Lặt Vặt: mặc định Not Started Yet; điền khi đổi Ngày hoàn thành thực tế, Ngày kết thúc
- Là dự án?: mặc định False; mặc định theo màn hình hoặc nút mở chứng từ
- Subcontractor Job order: mặc định False; mặc định theo màn hình hoặc nút mở chứng từ
- Loại tác vụ: mặc định Tác vụ dự án; mặc định theo màn hình hoặc nút mở chứng từ; điền khi đổi Loại tác vụ
- Là Lỗi: mặc định False; tự tính từ Người phụ trách, Team, Ngày bắt đầu, Hạn xử lý
- Cấu hình trường báo cáo: mặc định _default_report_fields_config
- Là nhiệm vụ báo cáo: mặc định False; gán thêm khi lưu mới
- Là nhiệm vụ mẫu: mặc định False; gán thêm khi lưu mới; mặc định theo màn hình hoặc nút mở chứng từ
- Price / Rate (Company Currency): mặc định 0.0
- Price / Rate (Company Currency): mặc định 0.0; điền khi đổi Dự án
- Select Subcontractor Hours Spent for Job Cost Line: mặc định Based on Job Orders
- Is Job Order: mặc định False
- Tài khoản phân tích: tự điền lúc tạo mới; tự tính (có lưu)
- Khách hàng: tự điền lúc tạo mới; mặc định theo màn hình hoặc nút mở chứng từ; điền khi đổi Dự án; điền khi đổi Hạng mục đơn bán hàng; tự tính từ Dự án, Có thể tính phí (có lưu)
- Ngày kết thúc: tự điền lúc tạo mới; tự tính từ Lặp lại
- Tiêu đề: gán thêm khi lưu mới; mặc định theo màn hình hoặc nút mở chứng từ
- Dự án: gán thêm khi lưu mới; mặc định theo màn hình hoặc nút mở chứng từ; điền khi đổi Công ty; điền khi đổi Loại tác vụ
- Nhiệm vụ chính: mặc định theo màn hình hoặc nút mở chứng từ
- Mốc thời gian: mặc định theo màn hình hoặc nút mở chứng từ; tự tính từ Dự án (có lưu)
- Type: mặc định theo màn hình hoặc nút mở chứng từ
- Is Job Order?: mặc định theo màn hình hoặc nút mở chứng từ

Khi chọn hoặc đổi trường trên form:
- Khi đổi Lặp lại: hệ thống điền Recurrent
- Khi đổi Ngày hoàn thành thực tế, Ngày kết thúc: hệ thống điền Lặt Vặt
- Khi đổi Dự án: hệ thống điền Price / Rate (Company Currency), Khách hàng, Subcontracting Job Cost Sheet, Subcontracting Job Cost Sheet Lines, Product
- Khi đổi Hạng mục đơn bán hàng: hệ thống điền Khách hàng
- Khi đổi Công ty: hệ thống điền Dự án
- Khi đổi Loại tác vụ: hệ thống điền Dự án
- Khi đổi Loại ràng buộc: hệ thống điền Ngày ràng buộc
- Khi đổi Task / Job Order: hệ thống điền Construction Project

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Đang hoạt động (gán thêm khi lưu mới), Giai đoạn (gán thêm khi lưu mới), Giai đoạn, Trạng thái, Hiển thị trong dự án (gán thêm khi lưu mới), Người phụ trách (gán thêm khi lưu mới), Giai đoạn cá nhân (gán thêm khi lưu mới), Công ty (gán thêm khi lưu mới), Công ty, Recurrent (gán thêm khi lưu mới), Là nhiệm vụ báo cáo (gán thêm khi lưu mới), Là nhiệm vụ mẫu (gán thêm khi lưu mới), Tài khoản phân tích, Khách hàng, Ngày phân công (gán thêm khi lưu mới), Cập nhật giai đoạn lần cuối (gán thêm khi lưu mới), Tiêu đề (gán thêm khi lưu mới), Dự án (gán thêm khi lưu mới), Chu kỳ lặp (gán thêm khi lưu mới), Job Number (gán thêm khi lưu mới), Mốc thời gian, Hạn chót, Giờ làm việc để phân công, Giờ làm việc để đóng, Ngày làm việc để phân công, Ngày làm việc để đóng, Giờ còn lại, Giờ đã dùng, Tổng giờ, Tiến độ, Overtime, Giờ đã dùng cho nhiệm vụ phụ, Tiến độ Checklist, Id lịch Gantt, Is Slipped Vs Baseline, Move Ids, # of Stock Moves, Trạng thái kết thúc, Là Đóng, Cho phép Cấu hình Người phụ trách Giai đoạn Tiếp theo,  Domain Partner As Internal User, WBS Sort Key, Đơn bán hàng, Hạng mục đơn bán hàng, Phòng ban, Hợp đồng thầu phụ, Total Amount Including Tax

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| action_project_sharing_view_parent_task | ẩn khi không Hiển thị nút Nhiệm vụ chính | - | Chuẩn Odoo | chưa lập |
| action_project_sharing_open_subtasks | ẩn khi theo điều kiện trên màn hình | - | Chuẩn Odoo | chưa lập |
| View Task | ẩn khi theo điều kiện trên màn hình | - | Chuẩn Odoo | chưa lập |
| action_open_ratings | ẩn khi theo điều kiện trên màn hình | project rating | Chuẩn Odoo | chưa lập |
| action_open_parent_task | ẩn khi không Nhiệm vụ chính | - | Chuẩn Odoo | chưa lập |
| action_recurring_tasks | ẩn khi không Đang hoạt động hoặc không Chu kỳ lặp | project recurring tasks | Chuẩn Odoo | chưa lập |
| %(project_task_action_sub_task)d | ẩn khi theo điều kiện trên màn hình | - | - | có |
| action_dependent_tasks | ẩn khi Nhiệm vụ phụ thuộc là 0 | project task dependencies | Chuẩn Odoo | chưa lập |
| action_view_subtask_timesheet | ẩn khi Giờ đã dùng cho nhiệm vụ phụ là 0.0 | - | Chuẩn Odoo | chưa lập |
| Create Incident | luôn hiện | - | - | có |
| action_view_task | luôn hiện | - | Tùy chỉnh Xboss | chưa lập |
| action_show_project_issue | ẩn khi Cho phép tạo vấn đề là sai | - | Tùy chỉnh Xboss | có |
| Complete | ẩn khi Trạng thái là done | - | - | có |
| To Do | ẩn khi Trạng thái là todo | - | - | có |
| Log Timesheet | ẩn khi không Dùng quản thời gian biểu hoặc Bạn có đang chấm công | - | Tùy chỉnh Xboss | chưa lập |
| Stop Timesheet Log | ẩn khi không Dùng quản thời gian biểu hoặc không Bạn có đang chấm công | - | Tùy chỉnh Xboss | có |
| Next Stage | luôn hiện | - | Tùy chỉnh Xboss | có |
| Create Quotation | ẩn khi Type khác Diagnosys | machine repair manager | Tùy chỉnh Xboss | có |
| Quotation | ẩn khi Type khác Diagnosys | - | Tùy chỉnh Xboss | chưa lập |
| task_to_jobcost_action | luôn hiện | - | Tùy chỉnh Xboss | có |
| Stock Moves | luôn hiện | - | Tùy chỉnh Xboss | có |
| view_notes | luôn hiện | - | Tùy chỉnh Xboss | chưa lập |
| Create Subtasks | luôn hiện | Administrator | - | có |
| Change order | luôn hiện | - | Tùy chỉnh Xboss | chưa lập |
| Create Repair Request | luôn hiện | - | - | có |
| Repair Requests | luôn hiện | - | Tùy chỉnh Xboss | chưa lập |
| action_taskmaintenance_request_count | luôn hiện | - | Tùy chỉnh Xboss | chưa lập |
| Create | ẩn khi theo điều kiện trên màn hình | - | - | có |
| Scraps | luôn hiện | - | Tùy chỉnh Xboss | chưa lập |
| Waste Picking | luôn hiện | - | Tùy chỉnh Xboss | chưa lập |
| attachment_projecttree_view | luôn hiện | - | Tùy chỉnh Xboss | chưa lập |
| Packages | luôn hiện | - | Tùy chỉnh Xboss | chưa lập |
| Create a Google Drawings | luôn hiện | - | Tùy chỉnh Xboss | chưa lập |
| Open | luôn hiện | - | - | có |
| Open | luôn hiện | - | - | có |
| Create Maintenance Equipment | luôn hiện | - | - | có |
| Create Maintenance Request | luôn hiện | - | - | có |
| action_view_maintenance_equipment | ẩn khi Maintenance Equipment Count là 0 | - | Tùy chỉnh Xboss | chưa lập |
| action_view_maintenance_request | ẩn khi Maintenance Request Count là 0 | - | Tùy chỉnh Xboss | chưa lập |
| Inspection | luôn hiện | - | Tùy chỉnh Xboss | chưa lập |
| Instructions | luôn hiện | - | Tùy chỉnh Xboss | chưa lập |
| Create / Edit Cost Sheet | luôn hiện | - | - | có |
| Create Material Requisition | luôn hiện | - | - | có |
| Create Subcontractor Job | ẩn khi Subcontractor Job order | - | - | có |
| Create Purchase Order | ẩn khi không Subcontractor Job order | - | - | có |
| Subcontractor Jobs | ẩn khi Subcontractor Job order | - | Tùy chỉnh Xboss | chưa lập |
| Subcontractor Purchases | ẩn khi không Subcontractor Job order | - | Tùy chỉnh Xboss | chưa lập |
| Expenses | luôn hiện | - | Tùy chỉnh Xboss | chưa lập |
| Expense Sheets | luôn hiện | - | Tùy chỉnh Xboss | chưa lập |
| show_jobcost_event | luôn hiện | - | Tùy chỉnh Xboss | chưa lập |
| action_jobordertransmittal_documents | luôn hiện | - | Tùy chỉnh Xboss | chưa lập |
| Forward a new task | ẩn khi theo điều kiện trên màn hình | - | Tùy chỉnh Xboss | chưa lập |
| Resend Email | ẩn khi theo điều kiện trên màn hình | - | Tùy chỉnh Xboss | chưa lập |
| action_subtask | luôn hiện | - | Tùy chỉnh Xboss | có |
| %(project.rating_rating_action_task)d | ẩn khi theo điều kiện trên màn hình | project rating | - | có |
| Forward | ẩn khi theo điều kiện trên màn hình | - | Tùy chỉnh Xboss | chưa lập |
| action_project_sharing_view_so | ẩn khi không Hiển thị đơn bán hàng | - | Chuẩn Odoo | chưa lập |
| action_view_so | ẩn khi không Đơn bán hàng | sale salesman | Chuẩn Odoo | chưa lập |
| action_open_office_documentary | ẩn khi Công văn là sai | - | Tùy chỉnh Xboss | chưa lập |
| Open Report | ẩn khi không Là nhiệm vụ báo cáo | - | Tùy chỉnh Xboss | chưa lập |
| Submit | ẩn khi theo điều kiện trên màn hình | - | - | có |
| Cancel | ẩn khi theo điều kiện trên màn hình | - | - | có |
| Approve | ẩn khi theo điều kiện trên màn hình | - | - | có |
| Reject | ẩn khi theo điều kiện trên màn hình | - | - | có |
| Reset to Draft | ẩn khi theo điều kiện trên màn hình | - | - | có |
| Issues | luôn hiện | - | Tùy chỉnh Xboss | chưa lập |
| Assign | luôn hiện | - | Tùy chỉnh Xboss | chưa lập |
| Request Information | luôn hiện | - | Tùy chỉnh Xboss | chưa lập |
| Fetch Job Cost Lines | luôn hiện | - | - | có |
| Fetch Customer Contract Lines | luôn hiện | - | Tùy chỉnh Xboss | chưa lập |
| Fetch Job Cost Lines | ẩn khi không Is Job Order và không Subcontractor Job order | - | Tùy chỉnh Xboss | chưa lập |
| Export | ẩn khi không Is Job Order và không Subcontractor Job order | - | Tùy chỉnh Xboss | chưa lập |
| Import | ẩn khi không Is Job Order và không Subcontractor Job order | - | Tùy chỉnh Xboss | chưa lập |
| Create Purchase BO | ẩn khi không Is Job Order và không Subcontractor Job order | - | Tùy chỉnh Xboss | chưa lập |
| action_open_blanket_order | ẩn khi không Is Job Order và không Subcontractor Job order | - | Tùy chỉnh Xboss | chưa lập |
| action_open_material_requisition | ẩn khi không Is Job Order và không Subcontractor Job order | - | Tùy chỉnh Xboss | chưa lập |
| Create Material Requisition | luôn hiện | - | Tùy chỉnh Xboss | chưa lập |
| Create Contract | ẩn khi không Subcontractor Job order hoặc Hợp đồng thầu phụ | - | Tùy chỉnh Xboss | chưa lập |
| action_open_task_deliverable | luôn hiện | - | Tùy chỉnh Xboss | chưa lập |

- Kích hoạt: nút Phiếu hành động công việc con trên Công việc
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống lấy thông tin từ ngữ cảnh hiện tại bao gồm:
     - ID công việc cha
     - ID dự án
     - Tên công việc (thêm dấu hai chấm ở cuối)
     - ID đối tác
  2. Hệ thống cập nhật các giá trị mặc định cho công việc con:
     - ID công việc cha
     - ID dự án
     - Tên công việc
     - ID đối tác
     - ID dự án mặc định cho bộ lọc tìm kiếm
  3. Hệ thống thiết lập các thông tin bổ sung cho công việc con:
     - ID công việc cha (dành cho quan hệ nhiều đối một)
     - Loại dự án
     - ID dự án chỉ đọc
  4. Hệ thống lọc danh sách công việc con hiển thị theo ID công việc cha
- Dữ liệu tự lấy: tên công việc lấy từ tên công việc hiện tại; ID dự án lấy từ ID dự án hiện tại; ID đối tác lấy từ ID đối tác hiện tại
- Kết quả: sinh Công việc ở trạng thái chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Tạo mới
- Kích hoạt: ghi đè thao tác Tạo mới (tự động khi tạo mới)
- Ai được chạy: không có
- Điều kiện trước: không có
- Các bước xử lý:
  1. Hệ thống kiểm tra quyền truy cập và các giá trị mặc định từ ngữ cảnh (context) [Code]
  2. Nếu có thông tin người dùng được giao, hệ thống tự động cập nhật ngày giao và đảm bảo người tạo cũng có trong danh sách người được giao nếu không có dự án hoặc cha [Code]
  3. Nếu có thông tin dự án, hệ thống thiết lập hiển thị trong dự án là đúng; nếu có thông tin cha, hệ thống cập nhật dự án theo cha và tắt hiển thị trong dự án [Code]
  4. Nếu có thông tin nhiệm vụ lặp lại, hệ thống thiết lập thuộc tính là nhiệm vụ lặp lại [Code]
  5. Nếu có thông tin nhiệm vụ mẫu, hệ thống thiết lập thuộc tính là nhiệm vụ mẫu và tắt trạng thái hoạt động [Code]
  6. Nếu có thông tin nhiệm vụ con trỏ, hệ thống gán dự án cho nhiệm vụ con trỏ và sau đó xóa bỏ dự án này [Code]
  7. Hệ thống lấy số thứ tự công việc và cập nhật vào thông tin [Code]
  8. Hệ thống gán số thứ tự cho nhà thầu phụ [Code]
  9. Hệ thống kiểm tra và cập nhật thuộc tính nhiệm vụ báo cáo từ nhiệm vụ cha [Code]
  10. Hệ thống kiểm tra và cập nhật thuộc tính nhiệm vụ lặp lại từ nhiệm vụ cha [Code]
  11. Hệ thống tạo mới công việc [Code]
  12. Hệ thống kiểm tra và cập nhật liên kết với đơn hàng nếu có [Code]
  13. Hệ thống cập nhật liên kết nhiệm vụ với đơn hàng [Code]
  14. Hệ thống gán tài nguyên cho các người dùng được giao trong công việc [Code]
  15. Hệ thống gửi thông báo cho các đối tác được chỉ định và tạo mã cấu trúc công việc [Code]
- Dữ liệu tự lấy: ngày giao lấy từ thời điểm hiện tại; số thứ tự công việc lấy từ chuỗi số thứ tự của hệ thống
- Kết quả: sinh Công việc ở trạng thái chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: gửi thông báo cho các đối tác được chỉ định; ghi chatter; cập nhật liên kết đơn hàng; gán tài nguyên cho người dùng
- Hoàn tác: không hoàn tác được

#### Next Stage
- Kích hoạt: nút Next Stage trên Công việc
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: nếu trạng thái của giai đoạn hiện tại là "hoàn thành" hoặc "hủy bỏ" và người dùng hiện tại không phải là người tạo công việc, hệ thống báo "You can't change next stage for task [Tên công việc]"
- Các bước xử lý:
  1. Hệ thống kiểm tra quyền của người dùng hiện tại so với người tạo công việc.
  2. Hệ thống xác định giai đoạn kế tiếp dựa trên thứ tự trình tự của các loại giai đoạn thuộc dự án hiện tại.
  3. Nếu giai đoạn kế tiếp có trạng thái là "hoàn thành" hoặc "hủy bỏ" và người dùng không có quyền, hệ thống trả về kết quả trống.
  4. Hệ thống mở giao diện tạo giai đoạn mới với thông tin mặc định là giai đoạn kế tiếp đã xác định.
  5. Nếu người dùng hiện tại nằm trong danh sách thành viên của công việc, hệ thống tự động lấy danh sách người dùng này vào danh sách người dùng mới của giai đoạn kế tiếp.
- Dữ liệu tự lấy: ID giai đoạn kế tiếp lấy từ danh sách loại giai đoạn của dự án; danh sách người dùng lấy từ danh sách thành viên của công việc
- Kết quả: mở giao diện tạo giai đoạn mới; chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Stock Moves
- Kích hoạt: nút Stock Moves trên Công việc
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống thu thập danh sách các chuyển động kho từ các dòng chuyển động của công việc.
  2. Hệ thống thu thập danh sách các chuyển động kho từ các dòng chuyển động của đơn giao hàng liên quan đến yêu cầu của công việc.
  3. Hệ thống lọc danh sách chuyển động kho bao gồm các ID từ bước 1 và bước 2.
  4. Hệ thống mở giao diện danh sách chuyển động kho với bộ lọc bao gồm các ID trong danh sách đã thu thập và ID của chuyển động kho hiện tại.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: mở giao diện danh sách chuyển động kho; chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Ghi nhận chi phí công việc trên Công việc
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống xác định danh sách chi phí công việc liên quan từ các bản kế hoạch vật tư và chi phí công việc trực tiếp của công việc.
  2. Hệ thống mở giao diện quản lý chi phí công việc với bộ lọc lọc các chi phí công việc thuộc danh sách đã xác định.
  3. Hệ thống thiết lập các giá trị mặc định cho giao diện bao gồm: công việc hiện tại, dự án hiện tại, tài khoản phân tích hiện tại và người dùng hiện tại.
- Dữ liệu tự lấy: các chi phí công việc liên quan lấy từ bản kế hoạch vật tư và chi phí công việc trực tiếp
- Kết quả: mở giao diện quản lý chi phí công việc; chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Hiển thị vấn đề dự án trên Công việc
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Cho phép tạo vấn đề là sai
- Các bước xử lý:
  1. Hệ thống lấy thông tin hành động từ cấu hình định nghĩa sẵn.
  2. Hệ thống thiết lập ngữ cảnh tạo mới cho vấn đề dự án.
  3. Hệ thống gán dự án mặc định từ dự án của công việc hiện tại.
  4. Hệ thống gán công việc mặc định từ công việc hiện tại.
  5. Hệ thống lọc danh sách vấn đề dựa trên công việc hiện tại.
  6. Hệ thống cập nhật người tạo mặc định từ người tạo công việc.
  7. Hệ thống cập nhật tài khoản phân tích mặc định từ tài khoản phân tích của công việc.
- Dữ liệu tự lấy: dự án mặc định lấy từ dự án của công việc; công việc mặc định lấy từ công việc hiện tại; người tạo mặc định lấy từ người tạo công việc; tài khoản phân tích mặc định lấy từ tài khoản phân tích của công việc
- Kết quả: hiển thị giao diện tạo vấn đề dự án; chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Create Quotation
- Kích hoạt: nút Create Quotation trên Công việc
- Ai được chạy: machine repair manager. Chạy với quyền hệ thống (bỏ qua phân quyền): có
- Điều kiện trước: có dòng chi tiết báo giá. Thiếu thì hệ thống báo "Please add Estimation detail to create quotation!"
- Các bước xử lý:
  1. Kiểm tra sự tồn tại của các dòng chi tiết báo giá.
  2. Lấy thông tin khách hàng, người dùng, danh mục giá và công ty từ Công việc.
  3. Tạo đơn hàng mới với thông tin khách hàng và danh mục giá tương ứng.
  4. Kiểm tra sản phẩm trên từng dòng chi tiết báo giá. Thiếu thì hệ thống báo "Product not defined on Estimation Repair Lines!"
  5. Xác định đơn giá sản phẩm dựa trên danh mục giá của đơn hàng mới.
  6. Tạo các dòng sản phẩm trong đơn hàng với số lượng, đơn giá và ghi chú từ dòng chi tiết báo giá.
- Dữ liệu tự lấy: khách hàng lấy từ Khách hàng, người dùng lấy từ Người dùng của Khách hàng, danh mục giá lấy từ Danh mục giá sản phẩm của Khách hàng, công ty lấy từ Công ty của Công việc
- Kết quả: sinh đơn hàng ở trạng thái Draft; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Stop Timesheet Log
- Kích hoạt: nút Stop Timesheet Log trên Công việc
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống xác định danh sách dòng nhật ký thời gian đang thực hiện (WIP) của nhân viên dựa trên dự án và công việc hiện tại.
  2. Hệ thống kiểm tra ngày bắt đầu của dòng nhật ký thời gian:
     - Nếu ngày bắt đầu trùng với ngày hiện tại, hệ thống cập nhật trường đơn vị số lượng bằng thời gian trôi qua tính đến thời điểm hiện tại.
     - Nếu ngày bắt đầu trước ngày hiện tại, hệ thống báo lỗi: "The start date and end date of the timesheet log must be on the same day for the timesheet recording to be stopped. You cannot stop the process now due to this reason.
Please input manually the missing timesheet (start / end) on each corresponding day in order to stop it."
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trường đơn vị số lượng đổi giá trị; chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Các nút dưới đây chưa lập phiếu (vượt giới hạn số phiếu của lần chạy): Assign, Change order, Create Contract, Create Material Requisition, Create Purchase BO, Create a Google Drawings, Expense Sheets, Expenses, Export, Fetch Customer Contract Lines, Fetch Job Cost Lines, Forward, Forward a new task, Import, Inspection, Instructions, Issues, Log Timesheet, Open Report, Packages, Quotation, Repair Requests, Request Information, Resend Email, Scraps, Subcontractor Jobs, Subcontractor Purchases, View Task, Waste Picking, action_dependent_tasks, action_jobordertransmittal_documents, action_open_blanket_order, action_open_material_requisition, action_open_office_documentary, action_open_parent_task, action_open_ratings, action_open_task_deliverable, action_project_sharing_open_subtasks, action_project_sharing_view_parent_task, action_project_sharing_view_so, action_recurring_tasks, action_taskmaintenance_request_count, action_view_maintenance_equipment, action_view_maintenance_request, action_view_so, action_view_subtask_timesheet, action_view_task, attachment_projecttree_view, show_jobcost_event, view_notes.

## Công thức tính

không có

## Wizard

Mở từ nút Next Stage. Người dùng cần chọn bản ghi Công việc trước khi mở.

Các trường nhập và mặc định:
- Nhiệm vụ: không bắt buộc, không có mặc định.
- Thành viên: không bắt buộc, mặc định tự tính từ Nhiệm vụ.
- Trạng thái mới: không bắt buộc, mặc định lấy từ chứng từ liên quan.
- Tập tin: không bắt buộc, không có mặc định.
- Bình luận: không bắt buộc, không có mặc định.
- Đính kèm báo cáo: không bắt buộc, mặc định lấy từ chứng từ liên quan.

Nút Confirm hiển thị theo điều kiện trên màn hình.

Kết quả:
- Hệ thống cập nhật trường Giai đoạn của Công việc với giá trị từ trường Giai đoạn mới.
- Hệ thống cập nhật trường Ngày hoàn thành với giá trị từ trường Ngày hoàn thành.
- Nếu có Bình luận, hệ thống tạo tin nhắn mới cho Công việc.
- Nếu có Tập tin, hệ thống cập nhật thông tin liên kết của Tập tin với Công việc.
- Nếu Giai đoạn mới là trạng thái đóng và là trạng thái Hoàn thành, hệ thống kiểm tra và tự động hoàn thành công việc cha nếu tất cả công việc con đã hoàn thành.
- Hệ thống thực hiện các logic chuyển giai đoạn chuẩn của Odoo.

Hệ thống cho phép hủy bỏ thao tác.

Giới hạn số bản ghi khi xử lý hàng loạt chưa xác định [?].

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Repeat Every | "The recurrence interval must be 1 or greater." | [?] |
| Lưu thay đổi Ngày hoàn thành thực tế, Ngày bắt đầu | "The start date must be anterior to the complete date." | [?] |
| Lưu thay đổi Giai đoạn | "Need to move sub-tasks to Review, Completed or Cancel status" | [?] |
| Lưu thay đổi Giai đoạn | "Need to move issues to Review, Completed or Cancel status" | [?] |
| Bấm nút Log Timesheet | "It is not allowed to log timesheet on task in an archived project. Please have the project unarchived first." | [?] |
| Bấm nút Log Timesheet | "It is not allowed to log timesheet on an archived task. Please have the task unarchived first." | [?] |
| Bấm nút Stop Timesheet Log | "The start date and end date of the timesheet log must be on the same day for the timesheet recording to be stopped. You cannot stop the process now due to this reason.  Please input manually the missing timesheet (start / end) on each corresponding day in order to stop it." | [?] |
| Bấm nút Next Stage | "You can't change next stage for task %s" | [?] |
| Bấm nút Create Quotation | "Please add Estimation detail to create quotation!" | [?] |
| Bấm nút Create Quotation | "Product not defined on Estimation Repair Lines!" | [?] |
| Bấm nút Resend Email | "No email template found" | [?] |
| Bấm nút Fetch Customer Contract Lines | "Please select a Customer Contract first on the job order." | [?] |
| Bấm nút Create Purchase BO | "There is no material planning line to put on a blanket order." | [?] |
| Bấm nút Create Purchase BO | "Can't create a new Blanket Order with the material which has not marked as Can be Purchased: - %s  Please select an alternative Material." | [?] |
| Bấm nút Create Purchase BO | "Please set the Customer before creating a blanket order." | [?] |
| Bấm nút Create Purchase BO | "Assigned By "%s" is not linked to any user, so it cannot be the purchase representative of the blanket order." | [?] |
| Bấm nút Create Purchase BO | "Please configure the Blanket Order Agreement Type in the Purchase settings." | [?] |
| Bấm nút Create Purchase BO | "Please configure the Blanket Order Operation Type in the Purchase settings." | [?] |
| Bấm nút Create Purchase BO | "Please set the Subcontractor before creating a blanket order." | [?] |
| Bấm nút Create Purchase BO | "Please set Assigned By before creating a blanket order: it becomes the purchase representative." | [?] |
| Bấm nút Create Material Requisition | "Can't create a new Purchase Requisition with the material which has not marked as Can be Purchased: - %s  Please select an alternative Material." | [?] |
| Bấm nút Create Contract | "Please select a subcontractor first." | [?] |
| Bấm nút action_open_task_deliverable | "No contract found for this task." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "The planned start date must be prior to the planned end date." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: `[Code]`

### Sửa và xóa theo trạng thái

Bảng dưới đây mô tả khả năng chỉnh sửa của các trường dữ liệu dựa trên trạng thái của Công việc.

| Nhóm trường | Trạng thái |
| :--- | :--- |
| Tiêu đề | Khóa khi theo điều kiện trên màn hình |
| Trình tự | Khóa khi luôn khóa trên một số màn hình |
| Giai đoạn | Khóa khi luôn khóa trên một số màn hình |
| Trạng thái | Khóa khi luôn khóa trên một số màn hình hoặc State Readonly |
| Dự án | Khóa khi luôn khóa trên một số màn hình hoặc theo điều kiện trên màn hình |
| Khách hàng | Khóa khi luôn khóa trên một số màn hình |
| Mốc thời gian | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Được giao bởi | Khóa khi luôn khóa trên một số màn hình |
| Vấn đề dự án | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Stock Pickings | Khóa khi luôn khóa trên một số màn hình |
| Child Tasks | Khóa khi luôn khóa trên một số màn hình |
| Job Number | Khóa khi luôn khóa trên một số màn hình |
| Mã WBS | Khóa khi luôn khóa trên một số màn hình |
| Hạng mục đơn bán hàng | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Thực hiện cần đính kèm chứng minh | Khóa khi luôn khóa trên một số màn hình |
| Số công việc nhà thầu | Khóa khi luôn khóa trên một số màn hình |
| Customer Contract Lines | Khóa khi luôn khóa trên một số màn hình |
| Loại tác vụ | Khóa khi theo điều kiện trên màn hình |
| Ngày phân công | Không sửa tay |
| Cập nhật giai đoạn lần cuối | Không sửa tay |
| Hiển thị trong dự án | Không sửa tay |
| Nhiệm vụ chính | Không sửa tay |
| Last Recurrence | Không sửa tay |
| Dùng quản thời gian biểu | Không sửa tay (tự tính hoặc tự lấy) |
| Giờ còn lại | Không sửa tay (tự tính hoặc tự lấy) |
| Dự án đã đóng | Không sửa tay |
| Là dự án? | Không sửa tay |
| Maintenance Request | Không sửa tay |
| Machine Repair Ticket | Không sửa tay |
| Type | Không sửa tay |
| Project Parent Task | Không sửa tay |
| Maintenance Equipment | Không sửa tay |
| Maintenance Equipments | Không sửa tay |
| Custom Maintenance Request | Không sửa tay |
| Move Ids | Không sửa tay |
| Nhà thầu phụ | Không sửa tay |
| Subcontractor Job order | Không sửa tay |
| Vấn đề đã giải quyết | Không sửa tay (tự tính hoặc tự lấy) |
| WBS Sort Key | Không sửa tay (tự tính hoặc tự lấy) |
| Construction Issue | Không sửa tay |
| Request for Information | Không sửa tay |

Thêm và xóa dữ liệu

Hệ thống kiểm tra các điều kiện sau khi thực hiện thay đổi:
*   Phụ thuộc vòng: Không cho phép hai công việc phụ thuộc lẫn nhau.
*   ID cha: Kiểm tra tính hợp lệ của ID cha.
*   Khoảng cách lặp lại: Khoảng cách lặp lại phải từ 1 trở lên.
*   Quyền riêng tư: Công việc không thể để ở chế độ riêng tư nếu có các bản ghi chấm công (timesheets) liên kết với nó.
*   Ngày kết thúc: Ngày bắt đầu phải trước ngày hoàn thành.
*   Chuyển giai đoạn: Cần di chuyển các công việc con hoặc các vấn đề (issues) sang trạng thái Review, Completed hoặc Cancel khi thay đổi giai đoạn.
*   Loại đơn hàng: Không thể liên kết mục đơn hàng nếu nó là chi phí đã xuất hóa đơn lại (re-invoiced expense).

Xóa chứng từ

Hệ thống không cho phép xóa công việc nếu có các bản ghi vấn đề (issues) liên kết với công việc đó. Người dùng cần xóa hoặc lưu trữ (archive) các vấn đề này trước khi thực hiện xóa.

> **Lưu ý:** Một số trường dữ liệu được hệ thống tự động tính toán hoặc cập nhật dựa trên logic nghiệp vụ, người dùng không thể can thiệp trực tiếp.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Mức tin cậy: [Code]

### Tự động chạy và thông báo

#### Tự động tạo công việc
Hệ thống tự động tạo các công việc định kỳ theo cấu hình khi cài [?].
- Tần suất: 1 ngày.
- Trạng thái hoạt động: chưa xác định [?].

#### Hành động tự động
Hệ thống hỗ trợ các hành động sau trên chứng từ Công việc:
- Chuyển đổi thành Công việc/Công việc con: Cho phép chuyển đổi bản ghi hiện tại thành một công việc hoặc công việc con.

#### Thông báo qua Email
Hệ thống gửi thông báo qua Email cho các trường hợp sau:
- Tác vụ: Thông báo nhiệm vụ: Gửi thông báo cho các đối tác liên quan đến thông báo nhiệm vụ.
- Công việc - Thông báo cập nhật trạng thái: Gửi thông báo cho các đối tác liên quan khi công việc cập nhật trạng thái.
- Job Order - Gửi qua Email: Gửi thông báo cho đối tác dựa trên thông tin đơn hàng.
- Thông báo nhà thầu phụ - Gửi qua Email: Gửi thông báo cho nhà thầu phụ khi có công việc mới.
- Project: Request Acknowledgment: Gửi thông báo xác nhận nhận đơn hàng.
- Project: Task Rating Request: Gửi yêu cầu đánh giá mức độ hài lòng.
- Cập nhật Công việc: Gửi thông báo cho những người theo dõi khi công việc có cập nhật.

#### Theo dõi thay đổi
Hệ thống ghi lại lịch sử thay đổi cho các trường sau trên chứng từ Công việc:
- Đang hoạt động
- Tiêu đề
- Mức độ ưu tiên
- Giai đoạn
- Thẻ
- Trạng thái
- Hạn chót
- Dự án
- Thời gian được phân bổ
- Người phụ trách
- Khách hàng
- Nhiệm vụ chính
- Mốc thời gian
- Bị chặn bởi
- Tài khoản phân tích
- Được giao bởi
- Ngày hoàn thành thực tế
- Phối hợp thực hiện
- Xong %
- Budget (Billion)
- Giá trị WBS
- Loại KPI
- Mô tả KPI
- Mô tả kết quả

## Liên kết phân hệ khác

Mức tin cậy: [Code]

### Liên kết phân hệ khác

#### Tạo đơn bán
Khi thực hiện tạo báo giá từ Công việc, hệ thống sẽ kiểm tra các điều kiện sau:
*   Chi tiết ước tính: Phải có dữ liệu trong phần Chi tiết ước tính.
*   Sản phẩm: Các dòng trong Chi tiết ước tính phải được định nghĩa sản phẩm.

Hệ thống sẽ tạo mới một đơn bán với các thông tin:
*   ID công việc: Liên kết với công việc hiện tại.
*   Đối tác: Lấy từ thông tin đối tác trên công việc.
*   Danh mục giá: Lấy từ thuộc tính Danh mục giá của đối tác.
*   Công ty: Lấy từ công ty trên công việc hoặc công ty hiện tại của người dùng.

Các dòng trong đơn bán sẽ được tạo dựa trên dữ liệu từ Chi tiết ước tính.

#### Lấy dòng hợp đồng
Khi thực hiện lấy dòng hợp đồng, hệ thống yêu cầu:
*   Hợp đồng khách hàng: Phải chọn Hợp đồng khách hàng trước trên công việc.

Hệ thống sẽ kiểm tra các dòng trong Hợp đồng khách hàng đã chọn. Nếu dòng nào chưa tồn tại trong dòng hợp đồng và không phải là dòng phân đoạn hoặc dòng ghi chú, hệ thống sẽ tự động tạo mới dòng hợp đồng tương ứng.

#### Tạo yêu cầu mua hàng (Blanket Order)
Khi thực hiện tạo yêu cầu mua hàng, hệ thống kiểm tra các điều kiện sau:
*   Dòng kế hoạch vật tư: Phải có dữ liệu trong phần kế hoạch vật tư.
*   Cho phép mua: Tất cả sản phẩm trong kế hoạch vật tư phải được đánh dấu là Cho phép mua.
*   Nhà cung cấp: Phải thiết lập Nhà cung cấp (Khách hàng) trước khi tạo.
*   Người đại diện mua hàng: Người được chỉ định trong trường Được chỉ định bởi phải được liên kết với một người dùng để làm đại diện mua hàng.
*   Cấu hình hệ thống: Phải cấu hình Loại yêu cầu mua hàng và Loại thao tác trong cài đặt mua hàng của công ty.

Nếu thỏa mãn các điều kiện trên, hệ thống sẽ tạo mới một yêu cầu mua hàng dựa trên dữ liệu từ kế hoạch vật tư.

#### Ghi nhận thời gian
Khi thực hiện ghi nhận thời gian, hệ thống kiểm tra:
*   Dự án: Dự án phải đang hoạt động.
*   Công việc: Công việc phải đang hoạt động.

Hệ thống sẽ tạo mới một Dòng phân tích với các thông tin:
*   Ngày: Ngày hiện tại.
*   Thời điểm bắt đầu: Thời điểm hiện tại.
*   Người dùng: Người dùng hiện tại.
*   ID công việc: Liên kết với công việc hiện tại.
*   ID dự án: Liên kết với dự án của công việc.
*   Tên: Lấy từ tên công việc hoặc tên dự án.

#### Tạo tệp đính kèm
Hệ thống cho phép tạo tệp đính kèm liên kết với công việc.

#### Tạo chu kỳ lặp
Hệ thống cho phép tạo và cập nhật Chu kỳ lặp nhiệm vụ.

#### Liên kết liên hệ
Hệ thống cho phép tạo Liên hệ thông qua các thông báo trên công việc.

#### Kế hoạch vật tư
Hệ thống cho phép nhập Kế hoạch vật tư.

## Báo cáo liên quan

Mức tin cậy: [UI]

### Timesheets
* Vị trí mở: Nút in tại giao diện Công việc.
* Người xem: Chưa xác định [?].
* Tham số lọc: Chưa xác định [?].
* Nguồn dữ liệu và điều kiện chọn dòng: Chưa xác định [?].
* Định dạng: PDF.
* Khổ giấy: Chưa xác định [?].
* Gộp bản ghi: Chưa xác định [?].
* Ngôn ngữ in: Chưa xác định [?].
* Lưu bản in thành tệp đính kèm: Chưa xác định [?].

### Notes
* Vị trí mở: Nút in tại giao diện Công việc.
* Người xem: Chưa xác định [?].
* Tham số lọc: Chưa xác định [?].
* Nguồn dữ liệu và điều kiện chọn dòng: Chưa xác định [?].
* Định dạng: PDF.
* Khổ giấy: Chưa xác định [?].
* Gộp bản ghi: Chưa xác định [?].
* Ngôn ngữ in: Chưa xác định [?].
* Lưu bản in thành tệp đính kèm: Chưa xác định [?].

### Task Report
* Vị trí mở: Nút in tại giao diện Công việc.
* Người xem: Chưa xác định [?].
* Tham số lọc: Chưa xác định [?].
* Nguồn dữ liệu và điều kiện chọn dòng: Chưa xác định [?].
* Định dạng: PDF.
* Khổ giấy: Chưa xác định [?].
* Gộp bản ghi: Chưa xác định [?].
* Ngôn ngữ in: Chưa xác định [?].
* Lưu bản in thành tệp đính kèm: Chưa xác định [?].

### Task Report
* Vị trí mở: Nút in tại giao diện Công việc.
* Người xem: Chưa xác định [?].
* Tham số lọc: Chưa xác định [?].
* Nguồn dữ liệu và điều kiện chọn dòng: Chưa xác định [?].
* Định dạng: PDF.
* Khổ giấy: Chưa xác định [?].
* Gộp bản ghi: Chưa xác định [?].
* Ngôn ngữ in: Chưa xác định [?].
* Lưu bản in thành tệp đính kèm: Chưa xác định [?].

### Subcontracting Job Order
* Vị trí mở: Nút in tại giao diện Công việc.
* Người xem: Chưa xác định [?].
* Tham số lọc: Chưa xác định [?].
* Nguồn dữ liệu và điều kiện chọn dòng: Chưa xác định [?].
* Định dạng: PDF.
* Khổ giấy: Chưa xác định [?].
* Gộp bản ghi: Chưa xác định [?].
* Ngôn ngữ in: Chưa xác định [?].
* Lưu bản in thành tệp đính kèm: Chưa xác định [?].

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| User | có | có | có | có |
| user | có | - | - | - |
| Portal | có | - | - | - |
| User | có | có | có | - |
| user | có | có | có | - |
| User | có | có | - | - |
| Administrator | có | có | có | có |
| Supervisor | có | có | có | - |
| Administrator | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Quyền truy cập mẫu dữ liệu được gộp từ các nhóm người dùng; nếu một người dùng thuộc nhiều nhóm, quyền sẽ được gộp lại. Quy tắc lọc bản ghi toàn cục yêu cầu phải thỏa mãn đồng thời tất cả các điều kiện, trong khi quy tắc lọc theo nhóm chỉ cần thỏa mãn một trong các điều kiện.

Hệ thống hỗ trợ đa công ty với trường Công ty trên mẫu dữ liệu và quy tắc lọc theo công ty để đảm bảo người dùng chỉ thấy dữ liệu của công ty đang chọn. Các trường, nút và menu sẽ bị ẩn hoặc hiển thị tùy thuộc vào nhóm người dùng đang nắm giữ. Hệ thống có các chức năng chạy quyền hệ thống để thực hiện các tác vụ vượt phân quyền khi cần thiết.

Vai trò và quyền hạn:
- Quản trị viên dự án: Có quyền xem, tạo, chỉnh sửa và xóa bản ghi.
- Quản lý dự án: Có quyền xem, tạo, chỉnh sửa và xóa bản ghi.
- Người dùng dự án: Có quyền xem, tạo, chỉnh sửa và xóa bản ghi trong các tác vụ thuộc quyền sở hữu hoặc dự án của họ.
- Giám sát viên dự án: Chỉ có quyền xem các tác vụ được chỉ định báo cáo.
- Người dùng cổng thông tin: Có quyền xem và chỉnh sửa dựa trên các thiết lập chia sẻ dự án.
- Người dùng hệ thống: Có quyền xem và chỉnh sửa bản ghi.

> **Lưu ý:** Các quyền cụ thể của từng vai trò phụ thuộc vào sự kết hợp của nhiều quy tắc lọc khác nhau tùy vào loại dự án và trạng thái quyền riêng tư. [?]

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Tệp đính kèm chính | Danh sách dòng con của chứng từ | tệp đính kèm |
| Nhiệm vụ phụ | Danh sách dòng con của chứng từ | Công việc |
| Bảng chấm công | Danh sách dòng con của chứng từ | Dòng phân tích |
| Task Risk Line | Danh sách dòng con của chứng từ | - |
| Các mục Checklist | Danh sách dòng con của chứng từ | Mục Checklist |
| Nhiệm vụ được giao | Danh sách dòng con của chứng từ | Phân công người dùng nhiệm vụ dự án |
| Đường cơ sở | Danh sách dòng con của chứng từ | Phân công người dùng nhiệm vụ dự án |
| Phân đoạn | Danh sách dòng con của chứng từ | Phân đoạn nhiệm vụ dự án |
| Liên kết | Danh sách dòng con của chứng từ | Nhiệm vụ liên kết |
| Repair Estimation Lines | Danh sách dòng con của chứng từ | - |
| Job Cost Ids | Danh sách dòng con của chứng từ | - |
| Stock Pickings | Danh sách dòng con của chứng từ | - |
| Material Plannings | Danh sách dòng con của chứng từ | Kế hoạch vật tư |
| Consumed Materials | Danh sách dòng con của chứng từ | - |
| Child Tasks | Danh sách dòng con của chứng từ | Công việc |
| Notes Id | Danh sách dòng con của chứng từ | Công việc |
| Maintenance Request Ids | Danh sách dòng con của chứng từ | - |
| Waste Management | Danh sách dòng con của chứng từ | - |
| Google Drawing Link | Danh sách dòng con của chứng từ | - |
| Contracting Drawing | Danh sách dòng con của chứng từ | - |
| Maintenance Equipments | Danh sách dòng con của chứng từ | - |
| Custom Maintenance Request | Danh sách dòng con của chứng từ | - |
| Job Insp Ids | Danh sách dòng con của chứng từ | - |
| Instructions | Danh sách dòng con của chứng từ | - |
| Move Ids | Danh sách dòng con của chứng từ | dịch chuyển kho |
| Material Plan | Danh sách dòng con của chứng từ | - |
| Transmittal Documents | Danh sách dòng con của chứng từ | - |
| Vấn đề | Danh sách dòng con của chứng từ | Vấn đề dự án |
| Tác vụ tiếp sau | Danh sách dòng con của chứng từ | Nhiệm vụ liên kết |
| Task Deliverables | Danh sách dòng con của chứng từ | Báo cáo Sản Lượng |
| Bút phê / giao việc | Danh sách dòng con của chứng từ | Công việc |
| Customer Contract Lines | Danh sách dòng con của chứng từ | - |
| Hợp đồng thầu phụ | Danh sách dòng con của chứng từ | Đơn mua hàng |
| Blanket Orders | Danh sách dòng con của chứng từ | - |

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/du_an_thi_cong/project_task.md](../../_tech/du_an_thi_cong/project_task.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
