---
title: Công việc
linh_vuc: Dự án & Thi công
loai: chung_tu
model: project.task
do_tin_cay: Code+View
cap_nhat: 2026-11-26
---
# Công việc

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-26 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Hệ thống quản lý danh sách công việc và các tác vụ liên quan.
- [Ai thao tác](#phân-quyền): Người dùng quản lý dự án và công việc.
- [Quy trình](#quy-trình): Người dùng tạo và quản lý nhiệm vụ, cập nhật tiến độ, ghi nhận thời gian và tương tác với các bên liên quan.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Create, Create Subtasks, Assign, To Do, Complete, View Task, Xem nhiệm vụ con, Log Timesheet, Stop Timesheet Log, Open Report, Instructions, Forward, Forward a new task, Request Information, Resend Email, Issues, Create Incident, Xem mục phụ thuộc, Stock Moves, Create Maintenance Request, Create Maintenance Equipment, Create Repair Request, Create Purchase Order, Create Subcontractor Job, Create Material Requisition, Create Quotation, Create a Google Drawings, Create Incident, Create Subtasks, Create / Edit Cost Sheet, Fetch Job Cost Lines, Fetch Customer Contract Lines, Approve, Submit, Complete, To Do, Next Stage, Cancel, Reject, Reset to Draft, Change order, Assign, Request Information, Forward, Forward a new task, Resend Email, Log Timesheet, Stop Timesheet Log, View Task, xem nhiệm vụ, xem thiết bị bảo trì, xem yêu cầu bảo trì, xem đơn bán hàng, xem nhiệm vụ chính, mở nhiệm vụ chính, mở các nhiệm vụ con, xem nhiệm vụ con, xem các nhiệm vụ phụ thuộc, xem bảng thời gian của nhiệm vụ phụ, xem các nhiệm vụ chu kỳ, xem số lượng yêu cầu bảo trì, xem các tài liệu chuyển giao đơn hàng, hiển thị vấn đề, mở công văn, mở đánh giá, xem đánh giá, xem ghi chú, xem nhiệm vụ con, xem sự kiện chi phí công việc, xem các đơn mua thầu phụ, xem các công việc thầu phụ, xem các dòng chi phí công việc, xem xuất dữ liệu, xem nhập dữ liệu, xem chi phí, xem bảng chi phí, xem phế phẩm, xem các gói, xem đính kèm cây dự án, xem hướng dẫn, xem kiểm tra, xem yêu cầu sửa chữa, xem báo giá, xem các chuyển động kho, xem tác vụ chuyển đổi chi phí công việc, xem thay đổi đơn hàng, xem yêu cầu bảo trì, xem đơn hàng, xem công việc thầu phụ, xem yêu cầu vật tư, xem báo giá, xem thiết bị bảo trì, xem yêu cầu bảo trì, xem yêu cầu sửa chữa, xem đơn hàng, xem công việc thầu phụ, xem yêu cầu vật tư, xem báo giá, xem thiết bị bảo trì, xem yêu cầu bảo trì, xem yêu cầu sửa chữa, xem đơn hàng, xem công việc thầu phụ, xem yêu cầu vật tư, xem báo giá, xem thiết bị bảo trì, xem yêu cầu bảo trì, xem yêu cầu sửa chữa, xem đơn hàng, xem công việc thầu phụ, xem yêu cầu vật tư, xem báo giá, xem thiết bị bảo trì, xem yêu cầu bảo trì, xem yêu cầu sửa chữa, xem đơn hàng, xem công việc thầu phụ, xem yêu cầu vật tư, xem báo giá, xem thiết bị bảo trì, xem yêu cầu bảo trì, xem yêu cầu sửa chữa, xem đơn hàng, xem công việc thầu phụ, xem yêu cầu vật tư, xem báo giá, xem thiết bị bảo trì, xem yêu cầu bảo trì, xem yêu cầu sửa chữa, xem đơn hàng, xem công việc thầu phụ, xem yêu cầu vật tư, xem báo giá, xem thiết bị bảo trì, xem yêu cầu bảo trì, xem yêu cầu sửa cả
- [Chặn chính](#quy-tắc-chặn): Hệ thống cập nhật trạng thái hoặc nội dung theo yêu cầu hủy/đảo.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): Project

## Hỏi đáp nhanh

#### Công việc: Làm thế nào để hoàn thành công việc khi đang ở trạng thái done?
Cách hỏi khác: Hoàn thành công việc; Complete
Nhấn nút Complete. Hệ thống sẽ cập nhật trạng thái tương ứng với hành động xác nhận. Xem mục Xác nhận và Phép duyệt.

#### Công việc: Làm thế nào để chuyển công việc về trạng thái cần làm?
Cách hỏi khác: Chuyển về todo; To Do
Nhấn nút To Do. Hệ thống sẽ cập nhật trạng thái tương ứng với hành động xác nhận. Xem mục Xác nhận và Phép duyệt.

#### Công việc: Làm thế nào để hủy bỏ một công việc?
Cách hỏi khác: Hủy công việc; Cancel
Nhấn nút Cancel. Hệ thống sẽ cập nhật trạng thái hoặc nội dung theo yêu cầu hủy/đảo. Xem mục Hủy và Đảo.

#### Công việc: Làm thế nào để chỉ định người thực hiện cho công việc?
Cách hỏi khác: Gán người thực hiện; Assign
Nhấn nút Assign để chỉ định người thực hiện. Xem mục Điều chỉnh và Cập nhật.

#### Công việc: Làm thế nào để ghi nhận thời gian làm việc?
Cách hỏi khác: Chấm công; Log Timesheet
Nhấn nút Log Timesheet để ghi nhận thời gian làm việc khi không dùng quản lý thời gian biểu hoặc đang chấm công. Xem mục Điều chỉnh và Cập nhật.

#### Công việc: Tại sao không thể tạo hai công việc phụ thuộc lẫn nhau?
Cách hỏi khác: Lỗi phụ thuộc vòng; Không cho phép phụ thuộc
Hệ thống không cho phép hai công việc phụ thuộc lẫn nhau để tránh phụ thuộc vòng. Xem mục Thêm và xóa dữ liệu.

#### Công việc: Làm thế nào để tạo mới một công việc thầu phụ?
Cách hỏi khác: Tạo Subcontractor Job; Create Subcontractor Job
Nhấn nút Create Subcontractor Job khi có đơn hàng thầu phụ. Hệ thống sẽ khởi tạo mới chứng từ dựa trên loại tác vụ được chọn. Xem mục Hướng dẫn thao tác.

#### Công việc: Các trường thông tin nào được tự động lấy từ chứng từ liên quan khi mở Wizard?
Cách hỏi khác: Trường nào tự điền khi dùng Next Stage?; Các trường mặc định khi chuyển giai đoạn là gì?
Trường Thành viên mặc định tự tính từ Nhiệm vụ, Trạng thái mới mặc định lấy từ chứng từ liên quan và Đính kèm báo cáo mặc định lấy từ chứng từ liên quan.
Xem mục Wizard.

#### Công việc: Khi chuyển giai đoạn bằng Wizard, hệ thống cập nhật những thông tin gì?
Cách hỏi khác: Các trường nào thay đổi khi dùng Next Stage?; Hệ thống tự động cập nhật gì khi chuyển giai đoạn?
Hệ thống cập nhật trường Giai đoạn của Công việc với giá trị từ Trạng thái mới. Nếu người dùng chọn người dùng mới và ID người dùng mới khác với ID người dùng hiện tại, hệ thống cập nhật thông tin người phụ trách. Hệ thống cập nhật ngày hoàn thành từ trường Ngày hoàn thành. Nếu có nội dung trong Bình luận, hệ thống tạo tin nhắn mới trong nhật ký hoạt động. Nếu có Tập tin, hệ thống cập nhật thông tin liên kết tập tin với Công việc. Nếu Giai đoạn mới là giai đoạn đóng và có trạng thái hoàn thành, hệ thống kiểm tra và tự động hoàn thành công việc cha nếu tất cả công việc con đã hoàn thành.
Xem mục Wizard.

#### Công việc: Các trường nào không cho phép sửa bằng tay?
Cách hỏi khác: Trường nào bị khóa không cho sửa?; Những thông tin nào là tự tính hoặc không cho sửa?
Các trường không cho sửa bằng tay bao gồm: Ngày phân công, Cập nhật giai đoạn lần cuối, Hiển thị trong dự án, Nhiệm vụ chính, Last Recurrence, Dùng quản thời gian biểu, Giờ còn lại, Dự án đã đóng, Là dự án?, Maintenance Request, Machine Repair Ticket, Type, Project Parent Task, Maintenance Equipment, Maintenance Equipments, Custom Maintenance Request, Move Ids, Nhà thầu phụ, Subcontractor Job order, Vấn đề đã giải quyết, WBS Sort Key, Construction Issue, Request for Information.
Xem mục Sửa và xóa theo trạng thái.

#### Công việc: Hệ thống kiểm tra điều kiện gì khi thêm hoặc xóa dữ liệu công việc?
Cách hỏi khác: Quy định về phụ thuộc vòng và khoảng cách lặp lại là gì?; Điều kiện kiểm tra khi thay đổi dữ liệu?
Hệ thống kiểm tra các điều kiện sau: Phụ thuộc vòng không cho phép hai công việc phụ thuộc lẫn nhau; Khoảng cách lặp lại phải từ 1 trở lên; Quyền riêng tư: Công việc không... (cắt bớt do giới hạn).
Xem mục Sửa và xóa theo trạng thái.

#### Công việc: Làm thế nào để lấy các dòng chi phí công việc?
Cách hỏi khác: Cách lấy dữ liệu chi phí công việc?; Nút lấy dòng chi phí là gì?
Người dùng nhấn nút Fetch Job Cost Lines để lấy các dòng chi phí công việc.
Xem mục Hướng dẫn thao tác.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập vào menu Project → Tasks → All Tasks để quản lý danh sách công việc.

Hệ thống yêu cầu khai báo các danh mục sau trước khi sử dụng:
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

Hệ thống tự động cấp số chứng từ theo quy tắc tùy chỉnh. Số chứng từ có tiền tố là SUBCONTRACTOR/JOB/ và độ dài phần số là 5 ký tự.

Không có thông tin về các tham số cần bật.

## Quy trình

Chứng từ Công việc không có trường trạng thái, các bước chính của chức năng bao gồm:

### Các bước chính của chức năng
1. Tạo và quản lý nhiệm vụ: Người dùng có thể tạo mới nhiệm vụ thông qua nút Create hoặc Create Subtasks. Các nhiệm vụ có thể được gán cho người thực hiện bằng nút Assign.
2. Quản lý tiến độ và nội dung: Hệ thống hỗ trợ các nút To Do và Complete để cập nhật trạng thái thực hiện. Người dùng có thể xem chi tiết qua nút View Task hoặc xem các nhiệm vụ con qua nút Xem nhiệm vụ con.
3. Ghi nhận thời gian và báo cáo: Người dùng sử dụng nút Log Timesheet để chấm công và Stop Timesheet Log để dừng chấm công. Các báo cáo và thông tin bổ sung có thể được xem qua nút Open Report và Instructions.
4. Tương tác và phản hồi: Hệ thống cung cấp các nút Forward, Forward a new task, Request Information và Resend Email để trao đổi thông tin. Các vấn đề phát sinh được quản lý qua nút Issues.
5. Các chức năng bổ trợ: Người dùng có thể tạo sự cố qua nút Create Incident, xem các mục phụ thuộc qua nút Xem mục phụ thuộc, hoặc xem các mục liên quan đến vật tư qua nút Stock Moves.

> **Lưu ý:** Một số nút như **Xem nhiệm vụ cha** và **Mở nhiệm vụ cha** không hiển thị trên giao diện.

## Hướng dẫn thao tác

1. Nhấn nút Create để bắt đầu tạo mới.
2. Nhấn nút Create Maintenance Request để tạo yêu cầu bảo trì.
3. Nhấn nút Create Maintenance Equipment để tạo thiết bị bảo trì.
4. Nhấn nút Create Repair Request để tạo yêu cầu sửa chữa.
5. Nhấn nút Create Purchase Order để tạo đơn mua hàng (khi không phải là đơn hàng thầu phụ).
6. Nhấn nút Create Subcontractor Job để tạo công việc thầu phụ (khi có đơn hàng thầu phụ).
7. Nhấn nút Create Material Requisition để tạo yêu cầu vật tư.
8. Nhấn nút Create Quotation để tạo báo giá (khi loại khác với Diagnosys).
9. Nhấn nút Create a Google Drawings để tạo bản vẽ Google.
10. Nhấn nút Create Incident để tạo sự cố.
11. Nhấn nút Create Subtasks để tạo các nhiệm vụ con.
12. Nhấn nút Create / Edit Cost Sheet để tạo hoặc chỉnh sửa bảng chi phí.
13. Nhấn nút Fetch Job Cost Lines để lấy các dòng chi phí công việc.
14. Nhấn nút Fetch Customer Contract Lines để lấy các dòng hợp đồng khách hàng.

Kết quả: Hệ thống khởi tạo mới chứng từ dựa trên loại tác vụ được chọn.

### Xác nhận và Phê duyệt

1. Nhấn nút Approve để phê duyệt.
2. Nhấn nút Submit để gửi.
3. Nhấn nút Complete để hoàn thành (khi trạng thái là done).
4. Nhấn nút To Do để chuyển về trạng thái cần làm (khi trạng thái là todo).
5. Nhấn nút Next Stage để chuyển sang giai đoạn tiếp theo.

Kết quả: Trạng thái của công việc được cập nhật tương ứng với hành động xác nhận.

### Hủy và Đảo

1. Nhấn nút Cancel để hủy bỏ.
2. Nhấn nút Reject để từ chối.
3. Nhấn nút Reset to Draft để đưa về bản nháp.
4. Nhấn nút Change order để thay đổi đơn hàng.

Kết quả: Hệ thống cập nhật trạng thái hoặc nội dung theo yêu cầu hủy/đảo.

### Điều chỉnh và Cập nhật

1. Nhấn nút Assign để chỉ định người thực hiện.
2. Nhấn nút Request Information để yêu cầu thông tin.
3. Nhấn nút Forward để chuyển tiếp.
4. Nhấn nút Forward a new task để chuyển tiếp một nhiệm vụ mới.
5. Nhấn nút Resend Email để gửi lại email.
6. Nhấn nút Log Timesheet để ghi nhận thời gian làm việc (khi không dùng quản lý thời gian biểu hoặc đang chấm công).
7. Nhấn nút Stop Timesheet Log để dừng ghi nhận thời gian làm việc (khi không dùng quản lý thời gian biểu hoặc không đang chấm công).
8. Nhấn nút View Task để xem chi tiết nhiệm vụ.
9. Nhấn nút xem nhiệm vụ.
10. Nhấn nút xem thiết bị bảo trì (khi số lượng thiết bị bảo trì là 0).
11. Nhấn nút xem yêu cầu bảo trì (khi số lượng yêu cầu bảo trì là 0).
12. Nhấn nút xem đơn bán hàng (khi không phải là Đơn bán hàng).
13. Nhấn nút xem đơn bán hàng (khi không hiển thị đơn bán hàng).
14. Nhấn nút xem nhiệm vụ chính (không hiển thị nút Nhiệm vụ chính).
15. Nhấn nút mở nhiệm vụ chính (không hiển thị Nhiệm vụ chính).
16. Nhấn nút mở các nhiệm vụ con.
17. Nhấn nút xem nhiệm vụ con.
18. Nhấn nút xem các nhiệm vụ phụ thuộc (khi nhiệm vụ phụ thuộc là 0).
19. Nhấn nút xem bảng thời gian của nhiệm vụ phụ (khi giờ đã dùng cho nhiệm vụ phụ là 0.0).
20. Nhấn nút xem các nhiệm vụ chu kỳ (khi không Đang hoạt động hoặc không Chu kỳ lặp).
21. Nhấn nút xem số lượng yêu cầu bảo trì.
22. Nhấn nút xem các tài liệu chuyển giao đơn hàng.
23. Nhấn nút hiển thị vấn đề (khi cho phép tạo vấn đề là sai).
24. Nhấn nút mở công văn (khi Công văn là sai).
25. Nhấn nút mở đánh giá (khi có quyền project rating).
26. Nhấn nút xem đánh giá (khi có quyền project rating).
27. Nhấn nút xem ghi chú.
28. Nhấn nút xem nhiệm vụ con.
29. Nhấn nút xem sự kiện chi phí công việc.
30. Nhấn nút xem các đơn mua thầu phụ (khi không có đơn hàng thầu phụ).
31. Nhấn nút xem các công việc thầu phụ (khi có đơn hàng thầu phụ).
32. Nhấn nút xem các dòng chi phí công việc (khi không phải là Đơn hàng và không phải là Đơn hàng thầu phụ).
33. Nhấn nút xem xuất dữ liệu (khi không phải là Đơn hàng và không phải là Đơn hàng thầu phụ).
34. Nhấn nút xem nhập dữ liệu (khi không phải là Đơn hàng và không phải là Đơn hàng thầu phụ).
35. Nhấn nút xem chi phí.
36. Nhấn nút xem bảng chi phí.
37. Nhấn nút xem phế phẩm.
38. Nhấn nút xem rác thải chọn lọc.
39. Nhấn nút xem các gói.
40. Nhấn nút xem đính kèm cây dự án.
41. Nhấn nút xem hướng dẫn.
42. Nhấn nút xem kiểm tra.
43. Nhấn nút xem yêu cầu sửa chữa.
44. Nhấn nút xem báo giá (khi loại khác Diagnosys).
45. Nhấn nút xem các chuyển động kho.
46. Nhấn nút xem tác vụ chuyển đổi chi phí công việc.
47. Nhấn nút xem thay đổi đơn hàng.
48. Nhấn nút xem yêu cầu bảo trì.
49. Nhấn nút xem đơn hàng (khi không có đơn hàng thầu phụ).
50. Nhấn nút xem công việc thầu phụ (khi có đơn hàng thầu phụ).
51. Nhấn nút xem yêu cầu vật tư.
52. Nhấn nút xem báo giá (khi loại khác Diagnosys).
53. Nhấn nút xem thiết bị bảo trì.
54. Nhấn nút xem yêu cầu bảo trì.
55. Nhấn nút xem yêu cầu sửa chữa.
56. Nhấn nút xem đơn hàng (khi không có đơn hàng thầu phụ).
57. Nhấn nút xem công việc thầu phụ (khi có đơn hàng thầu phụ).
58. Nhấn nút xem yêu cầu vật tư.
59. Nhấn nút xem báo giá (khi loại khác Diagnosys).
60. Nhấn nút xem thiết bị bảo trì.
61. Nhấn nút xem yêu cầu bảo trì.
62. Nhấn nút xem yêu cầu sửa chữa.
63. Nhấn nút xem đơn hàng (khi không có đơn hàng thầu phụ).
64. Nhấn nút xem công việc thầu phụ (khi có đơn hàng thầu phụ).
65. Nhấn nút xem yêu cầu vật tư.
66. Nhấn nút xem báo giá (khi loại khác Diagnosys).
67. Nhấn nút xem thiết bị bảo trì.
68. Nhấn nút xem yêu cầu bảo trì.
69. Nhấn nút xem yêu cầu sửa chữa.
70. Nhấn nút xem đơn hàng (khi không có đơn hàng thầu phụ).
71. Nhấn nút xem công việc thầu phụ (khi có đơn hàng thầu phụ).
72. Nhấn nút xem yêu cầu vật tư.
73. Nhấn nút xem báo giá (khi loại khác Diagnosys).
74. Nhấn nút xem thiết bị bảo trì.
75. Nhấn nút xem yêu cầu bảo trì.
76. Nhấn nút xem yêu cầu sửa chữa.
77. Nhấn nút xem đơn hàng (khi không có đơn hàng thầu phụ).
78. Nhấn nút xem công việc thầu phụ (khi có đơn hàng thầu phụ).
79. Nhấn nút xem yêu cầu vật tư.
80. Nhấn nút xem báo giá (khi loại khác Diagnosys).
81. Nhấn nút xem thiết bị bảo trì.
82. Nhấn nút xem yêu cầu bảo trì.
83. Nhấn nút xem yêu cầu sửa chữa.
84. Nhấn nút xem đơn hàng (khi không có đơn hàng thầu phụ).
85. Nhấn nút xem công việc thầu phụ (khi có đơn hàng thầu phụ).
86. Nhấn nút xem yêu cầu vật tư.
87. Nhấn nút xem báo giá (khi loại khác Diagnosys).
88. Nhấn nút xem thiết bị bảo trì.
89. Nhấn nút xem

## Kịch bản minh họa

Kịch bản này mô tả việc tạo mới một công việc dựa trên cấu hình mẫu và gán cho người thực hiện.

1. Người dùng chọn tạo mới công việc.
2. Hệ thống kiểm tra quyền truy cập và thiết lập các giá trị mặc định từ ngữ cảnh.
3. Hệ thống tự động cập nhật ngày giao và gán người dùng hiện tại vào danh sách nếu có thông tin người dùng được giao.
4. Hệ thống gán số công việc từ chuỗi số.
5. Hệ thống kiểm tra và gán quyền hạn cho các trường dữ liệu.
6. Hệ thống tạo mới công việc và thực hiện các xử lý sau:
   - Gán thuộc tính nhiệm vụ định kỳ nếu có cấu hình.
   - Gán tài nguyên cho các người dùng được giao.
   - Cập nhật liên kết nhiệm vụ với đơn hàng.
   - Gửi thông báo cho các đối tác được chỉ định.
   - Tạo số WBS.
7. Hệ thống sinh ra công việc mới ở trạng thái chưa xác định [?].
8. Hệ thống ghi nhận bút toán Nợ/Có theo trường cấu hình.

Số liệu minh họa:
- Ngày giao: 20/05/2024
- Số công việc: CW-001
- Người thực hiện: Nguyễn Văn A
- Số WBS: 1.1.2

### Tạo công việc con từ công việc cha

Kịch bản này mô tả việc tạo một công việc con thuộc về một công việc cha cụ thể.

1. Người dùng nhấn nút Phiếu công việc con trên công việc cha.
2. Hệ thống lấy thông tin từ ngữ cảnh hiện tại bao gồm:
   - ID công việc cha
   - ID dự án
   - Tên công việc (thêm dấu hai chấm ở cuối)
   - ID đối tác
3. Hệ thống thiết lập bộ lọc để hiển thị danh sách công việc con thuộc về công việc cha này.
4. Hệ thống thiết lập các giá trị mặc định cho công việc con mới:
   - Loại dự án lấy từ công việc cha
   - ID công việc cha được gán vào trường công việc cha của công việc con
   - ID dự án được đánh dấu là chỉ đọc
5. Hệ thống mở giao diện tạo công việc con với các thông tin đã thiết lập.
6. Hệ thống tự động lấy các thông tin sau:
   - Tên công việc lấy từ tên công việc hiện tại
   - ID dự án lấy từ ID dự án hiện tại
   - ID đối tác lấy từ ID đối tác hiện tại
7. Hệ thống sinh ra công việc con ở trạng thái chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (275 trường); 7 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Đang hoạt động | Active | Kích hoạt hoặc vô hiệu hóa bản ghi. | Chuẩn bị ghi đè |
| Tiêu đề | Title | Đặt tiêu đề cho bản ghi. | Chuẩn Odoo |
| Mô tả | Description | Mô tả chi tiết nội dung bản ghi. | Chuẩn Odoo |
| Mức độ ưu tiên | Priority | Xác định mức độ ưu tiên của bản ghi. | Chuẩn Odoo |
| Trình tự | Sequence | Sắp xếp thứ tự hiển thị của bản ghi. | Chuẩn Odoo |
| Giai đoạn | Stage | Chọn giai đoạn thực hiện của tác vụ. | Chuẩn Odoo |
| Thẻ | Tags | Gắn thẻ phân loại cho tác vụ. | Chuẩn bị ghi đè |
| Trạng thái | State | Trạng thái hiện tại của tác vụ. | Chuẩn Odoo |
| Hạn xử lý | Ending Date | Thời hạn hoàn thành công việc. | Chuẩn bị ghi đè |
| Ngày phân công | Assigning Date | Ngày thực hiện việc phân công. | Chuẩn Odoo |
| Hạn chót | Deadline | Thời hạn cuối cùng phải hoàn thành. | Chuẩn bị ghi đè |
| Cập nhật giai đoạn lần cuối | Last Stage Update | Ngày cập nhật giai đoạn cuối cùng. | Chuẩn Odoo |
| Dự án | Project | Liên kết với dự án cụ thể. | Chuẩn Odoo |
| Hiển thị trong dự án | Display In Project | Hiển thị bản ghi trong dự án. | Chuẩn Odoo |
| Thuộc tính | Properties | Các thuộc tính bổ sung của tác vụ. | Chuẩn Odoo |
| Thời gian được phân bổ | Allocated Time | Tổng thời gian được phân bổ cho tác vụ. | Chuẩn Odoo |
| Thời gian đã phân bổ cho nhiệm vụ phụ | Sub-tasks Allocated Time | Tổng thời gian phân bổ cho các nhiệm vụ phụ. | Chuẩn Odoo |
| Người phụ trách | Responsible Person | Danh sách người phụ trách tác vụ. | Chuẩn bị ghi đè |
| Tên người dùng cổng thông tin | Portal User Names | Tên người dùng trên cổng thông tin. | Chuẩn Odoo |
| Trạng thái giai đoạn cá nhân | Personal Stage State | Trạng thái giai đoạn cá nhân của người dùng. | Chuẩn Odoo |
| Giai đoạn cá nhân | Personal Stage | Loại giai đoạn cá nhân của người dùng. | Chuẩn Odoo |
| Khách hàng | Customer | Liên kết với khách hàng. | Chuẩn Odoo |
| Email cc | Email Cc | Địa chỉ email nhận bản sao. | Chuẩn Odoo |
| Công ty | Company | Liên kết với công ty quản lý. | Chuẩn Odoo |
| Mã màu | Color Index | Mã màu hiển thị cho tác vụ. | Chuẩn Odoo |
| Trạng thái đánh giá dự án | Project Rating Status | Trạng thái đánh giá của dự án. | Chuẩn Odoo |
| Tệp đính kèm chính | Main Attachments | Các tệp tin đính kèm chính. | Chuẩn Odoo |
| Ảnh bìa | Cover Image | Ảnh bìa hiển thị cho tác vụ. | Chuẩn Odoo |
| Nhiệm vụ chính | Parent Task | Liên kết với nhiệm vụ chính. | Chuẩn bị ghi đè |
| Nhiệm vụ phụ | Sub-tasks | Danh sách các nhiệm vụ phụ. | Chuẩn Odoo |
| Số nhiệm vụ phụ | Sub-task Count | Số lượng nhiệm vụ phụ hiện có. | Chuẩn Odoo |
| Số nhiệm vụ phụ đã đóng | Closed Sub-tasks Count | Số lượng nhiệm vụ phụ đã đóng. | Chuẩn Odoo |
| Giờ làm việc để phân công | Working Hours to Assign | Số giờ làm việc để phân công. | Chuẩn Odoo |
| Giờ làm việc để đóng | Working Hours to Close | Số giờ làm việc để đóng. | Chuẩn Odoo |
| Ngày làm việc để phân công | Working Days to Assign | Số ngày làm việc để phân công. | Chuẩn Odoo |
| Ngày làm việc để đóng | Working Days to Close | Số ngày làm việc để đóng. | Chuẩn Odoo |
| Mốc thời gian | Allow Milestones | Cho phép thiết lập các mốc thời gian. | Chuẩn Odoo |
| Mốc thời gian | Milestone | Liên kết với mốc thời gian cụ thể. | Chuẩn Odoo |
| Có mốc thời gian chậm trễ và chưa đạt được | Has Late And Unreached Milestone | Kiểm tra mốc thời gian chậm trễ. | Chuẩn Odoo |
| Phần phụ thuộc nhiệm vụ | Allow Task Dependencies | Cho phép thiết lập sự phụ thuộc giữa các nhiệm vụ. | Chuẩn Odoo |
| Bị chặn bởi | Blocked By | Chọn các công việc bị chặn bởi công việc này. | Chuẩn Odoo |
| Nhiệm vụ phụ thuộc | Dependent Tasks | Số lượng công việc phụ thuộc. | Chuẩn Odoo |
| Hiển thị nút Nhiệm vụ chính | Display Parent Task Button | Hiển thị nút cho nhiệm vụ chính. | Chuẩn Odoo |
| Lặp lại | Recurrent | Đánh dấu nhiệm vụ có tính chất lặp lại. | Chuẩn Odoo |
| Nhiệm vụ lặp lại | Tasks in Recurrence | Số lần lặp lại của nhiệm vụ. | Chuẩn Odoo |
| Chu kỳ lặp | Recurrence Id | Chọn chu kỳ lặp cho nhiệm vụ. | Chuẩn Odoo |
| Lặp lại mỗi | Repeat Every | Số lượng đơn vị lặp lại. | Chuẩn Odoo |
| Đơn vị tính lặp lại | Repeat Unit | Chọn đơn vị tính cho việc lặp lại. | Chuẩn Odoo |
| Cho đến | Until | Chọn loại hình lặp lại. | Chuẩn Odoo |
| Ngày kết thúc | End Date | Ngày kết thúc lặp lại. | Chuẩn Odoo |
| Tài khoản phân tích | Analytic Account Id | Liên kết tài khoản phân tích cho công việc. | Chuẩn bị ghi đè |
| Recurrent | Recurrent | Đánh dấu nhiệm vụ lặp lại. | Tùy chỉnh Xboss |
| Start Date | Start Date | Ngày bắt đầu lặp lại. | Tùy chỉnh Xboss |
| Repeat Every | Repeat Every | Số lượng đơn vị lặp lại. | Tùy chỉnh Xboss |
| Unit | Unit | Selection | Tùy chỉnh Xboss |
| Sun | Sun | - | Tùy chỉnh Xboss |
| Mon | Mon | - | Tùy chỉnh Xboss |
| Tue | Tue | - | Tùy chỉnh Xboss |
| Wed | Wed | - | Tùy chỉnh Xboss |
| Thu | Thu | - | Tùy chỉnh Xboss |
| Fri | Fri | - | Tùy chỉnh Xboss |
| Sat | Sat | - | Tùy chỉnh Xboss |
| Until | Until | Chọn loại hình kết thúc. | Tùy chỉnh Xboss |
| End Date | End Date | Ngày kết thúc lặp lại. | Tùy chỉnh Xboss |
| Last Recurrence | Last Recurrence | Ngày lặp lại gần nhất. | Tùy chỉnh Xboss |
| Upcoming Dates | Upcoming Dates | Xem trước các ngày lặp lại. | Tùy chỉnh Xboss |
| Active Analytic Account | Active Analytic Account | Kích hoạt tài khoản phân tích. | Chuẩn Odoo |
| Dùng quản thời gian biểu | Allow timesheets | Cho phép ghi nhận thời gian làm việc. | Chuẩn Odoo |
| Giờ còn lại | Remaining Hours | Số giờ còn lại chưa thực hiện. | Chuẩn Odoo |
| Giờ đã dùng | Hours Spent | Số giờ làm việc thực tế. | Chuẩn Odoo |
| Tổng giờ | Total Hours | Tổng số giờ làm việc. | Chuẩn Odoo |
| Tiến độ | Progress | Phần trăm tiến độ công việc. | Chuẩn Odoo |
| Overtime | Overtime | Số giờ làm việc quá giờ. | Chuẩn Odoo |
| Giờ đã dùng cho nhiệm vụ phụ | Hours Spent on Sub-Tasks | Số giờ làm việc cho nhiệm vụ phụ. | Chuẩn Odoo |
| Bảng chấm công | Timesheets | Danh sách bảng chấm công. | Chuẩn Odoo |
| Đơn vị tính theo ngày | Encode Uom In Days | Tính toán đơn vị theo ngày. | Chuẩn Odoo |
| Giai đoạn | Project Phase | Chọn giai đoạn của dự án. | Tùy chỉnh Xboss |
| Project Department | Project Department | Chọn bộ phận dự án. | Tùy chỉnh Xboss |
| Task | Task | Số lượng nhiệm vụ rủi ro. | Tùy chỉnh Xboss |
| Task Risk Line | Task Risk Line | Danh sách các dòng rủi ro. | Tùy chỉnh Xboss |
| Task Incident? | Task Incident? | - | Tùy chỉnh Xboss |
| Risk Line | Risk Line | - | Tùy chỉnh Xboss |
| Incident Photo | Incident Photo | - | Tùy chỉnh Xboss |
| Original Task | Original Task | - | Tùy chỉnh Xboss |
| Được giao bởi | Assigned By | - | Tùy chỉnh Xboss |
| Thành viên | Members | - | Tùy chỉnh Xboss |
| User Ids Domain | User Ids Domain | - | Tùy chỉnh Xboss |
| Ngày hoàn thành thực tế | Actual Finished Date | - | Tùy chỉnh Xboss |
| Code | Code | - | Tùy chỉnh Xboss |
| Phối hợp thực hiện | Collaborator | - | Tùy chỉnh Xboss |
| Tính riêng tư | Privacy | - | Tùy chỉnh Xboss |
| Vấn đề dự án | Project Issue | - | Tùy chỉnh Xboss |
| Cho phép tạo vấn đề | Allow Issues | - | Tùy chỉnh Xboss |
| Đếm số vấn đề | Count Issues | - | Tùy chỉnh Xboss |
| Tiến độ Checklist | Checklist Progress | - | Tùy chỉnh Xboss |
| Checklist | Checklists | - | Tùy chỉnh Xboss |
| Các mục Checklist | Task Checklist Items | - | Tùy chỉnh Xboss |
| Thời gian (ngày) | Duration (days) | - | Tùy chỉnh Xboss |
| Đơn vị thời gian | Duration Unit | - | Tùy chỉnh Xboss |
| Xong % | Done % | - | Tùy chỉnh Xboss |
| Mục lục phụ huynh | Parent Index | - | Tùy chỉnh Xboss |
| Nhân sự được giao | Assigned resources | - | Tùy chỉnh Xboss |
| Nhiệm vụ được giao | Assignments | - | Tùy chỉnh Xboss |
| Đường cơ sở | Baselines | - | Tùy chỉnh Xboss |
| Phân đoạn | Segments | - | Tùy chỉnh Xboss |
| Nỗ lực (giờ) | Effort (hours) | - | Tùy chỉnh Xboss |
| Budget (Billion) | Budget (Billion) | - | Tùy chỉnh Xboss |
| Id lịch Gantt | Gantt Calendar Ids | - | Tùy chỉnh Xboss |
| Liên kết | Linked | - | Tùy chỉnh Xboss |
| Chế độ lập lịch | Scheduling Mode | - | Tùy chỉnh Xboss |
| Loại ràng buộc | Constraint Type | - | Tùy chỉnh Xboss |
| Ngày ràng buộc | Constraint Date | - | Tùy chỉnh Xboss |
| Nỗ lực thúc đẩy | Effort Driven | - | Tùy chỉnh Xboss |
| Lên lịch thủ công | Manually Scheduled | - | Tùy chỉnh Xboss |
| Cuộn lên | Rollup | - | Tùy chỉnh Xboss |
| Giá trị WBS | WBS Value | - | Tùy chỉnh Xboss |
| Gần như là Dateline | Is Nearly Dateline | - | Tùy chỉnh Xboss |
| Đã qua ngày | Is Over Dateline | - | Tùy chỉnh Xboss |
| Is Slipped Vs Baseline | Is Slipped Vs Baseline | - | Tùy chỉnh Xboss |
| Loại KPI | KPI Type | - | Tùy chỉnh Xboss |
| Mô tả KPI | KPI Description | Mô tả các chỉ số KPI cần đạt được. | Tùy chỉnh Xboss |
| Mô tả kết quả | Result Description | Mô tả kết quả đạt được của KPI. | Tùy chỉnh Xboss |
| Lặt Vặt | Miscellaneous | Lưu trữ các thông tin bổ sung khác. | Tùy chỉnh Xboss |
| Người sở hữu | Owner | Xác định người chịu trách nhiệm chính. | Tùy chỉnh Xboss |
| Người tham gia | Participant | Xác định những người tham gia thực hiện. | Tùy chỉnh Xboss |
| Dự án đã đóng | Project Closed | Đánh dấu dự án đã hoàn thành và đóng. | Tùy chỉnh Xboss |
| Là dự án? | Is Project? | Xác định bản ghi là một dự án. | Tùy chỉnh Xboss |
| Ngày bắt đầu | Start date | Thời điểm bắt đầu dự kiến. | Tùy chỉnh Xboss |
| Ngày dự kiến ​​bắt đầu định dạng | Planned Date Begin Formatted | Ngày bắt đầu dự kiến dưới dạng văn bản. | Tùy chỉnh Xboss |
| Ngày kết thúc | End date | Thời điểm kết thúc dự kiến. | Tùy chỉnh Xboss |
| Phòng ban | Department | Chọn phòng ban quản lý. | Tùy chỉnh Xboss |
| Nhân viên Được phân công | Assigned Employees | Danh sách nhân viên được phân công. | Tùy chỉnh Xboss |
| Nhân viên Liên quan | Associated Employees | Danh sách nhân viên tham gia chấm công. | Tùy chỉnh Xboss |
| Nhân viên Liên quan | Involving Employees | Danh sách nhân viên liên quan đến công việc. | Tùy chỉnh Xboss |
| Phòng ban Liên quan | Associated Departments | Danh sách các phòng ban liên quan. | Tùy chỉnh Xboss |
| Chấm công dở dang | Timesheet Log In Progress | Đánh dấu bản ghi có dữ liệu chấm công dở dang. | Tùy chỉnh Xboss |
| Thời điểm bắt đầu | Start moment | Thời điểm bắt đầu thực hiện. | Tùy chỉnh Xboss |
| Bạn có đang chấm công | Is login user doing | Xác định người dùng hiện tại có đang chấm công. | Tùy chỉnh Xboss |
| Team | Team | Chọn nhóm làm việc. | Tùy chỉnh Xboss |
| Maintenance Request | Maintenance Request | Liên kết với yêu cầu bảo trì. | Tùy chỉnh Xboss |
| Machine Repair Ticket | Machine Repair Ticket | Liên kết với phiếu sửa chữa máy. | Tùy chỉnh Xboss |
| Type | Type | Chọn loại công việc. | Tùy chỉnh Xboss |
| Repair Estimation Lines | Repair Estimation Lines | Danh sách các dòng ước tính sửa chữa. | Tùy chỉnh Xboss |
| Construction Project | Construction Project | Liên kết với dự án xây dựng. | Tùy chỉnh Xboss |
| Task / Job Order | Task / Job Order | Liên kết với công việc hoặc đơn hàng. | Tùy chỉnh Xboss |
| Is Job Order? | Is Job Order? | Xác định bản ghi là một công việc. | Tùy chỉnh Xboss |
| Job Cost Count | Job Cost Count | Số lượng chi phí công việc. | Tùy chỉnh Xboss |
| Job Cost Ids | Job Cost Ids | Danh sách các chi phí công việc. | Tùy chỉnh Xboss |
| Stock Pickings | Stock Pickings | Danh sách các phiếu xuất nhập kho. | Tùy chỉnh Xboss |
| Move Ids | Move Ids | Danh sách các loại chuyển động kho. | Tùy chỉnh Xboss |
| Material Plannings | Material Plannings | Danh sách các kế hoạch vật tư. | Tùy chỉnh Xboss |
| Consumed Materials | Consumed Materials | Danh sách các vật tư đã tiêu thụ. | Tùy chỉnh Xboss |
| # of Stock Moves | # of Stock Moves | Số lượng chuyển động kho. | Tùy chỉnh Xboss |
| Project Parent Task | Project Parent Task | Liên kết với công việc cha. | Tùy chỉnh Xboss |
| Child Tasks | Child Tasks | Danh sách các công việc con. | Tùy chỉnh Xboss |
| Notes Id | Notes Id | Danh sách các ghi chú. | Tùy chỉnh Xboss |
| Notes | Notes | Số lượng ghi chú. | Tùy chỉnh Xboss |
| Job Number | Job Number | Số hiệu của công việc. | Tùy chỉnh Xboss |
| Trạng thái kết thúc | Finished Status | Chọn trạng thái hoàn thành. | Tùy chỉnh Xboss |
| Là Đóng | Is Closed | Đánh dấu bản ghi đã đóng. | Tùy chỉnh Xboss |
| Maintenance Request | Maintenance Request | Chọn yêu cầu bảo trì. | Tùy chỉnh Xboss |
| Maintenance Request Count | Maintenance Request Count | Số lượng yêu cầu bảo trì. | Tùy chỉnh Xboss |
| Maintenance Request Ids | Maintenance Request Ids | Danh sách yêu cầu bảo trì. | Tùy chỉnh Xboss |
| Waste Management | Waste Management | Danh sách quản lý chất thải. | Tùy chỉnh Xboss |
| Partner Name | Partner Name | Tên đối tác. | Tùy chỉnh Xboss |
| Color | Color | Màu sắc bổ sung. | Tùy chỉnh Xboss |
| Boolean | Boolean | Trạng thái bổ sung. | Tùy chỉnh Xboss |
| Amount | Amount | Số tiền bổ sung. | Tùy chỉnh Xboss |
| Notes | Notes | Ghi chú bổ sung. | Tùy chỉnh Xboss |
| Number of documents attached | Number of documents attached | Số lượng tài liệu đính kèm. | Tùy chỉnh Xboss |
| Google Drawing Link | Google Drawing Link | Danh sách liên kết vẽ Google. | Tùy chỉnh Xboss |
| Contracting Drawing | Contracting Drawing | Danh sách bản vẽ hợp đồng. | Tùy chỉnh Xboss |
| Maintenance Equipment | Maintenance Equipment | Chọn thiết bị bảo trì. | Tùy chỉnh Xboss |
| Maintenance Equipments | Maintenance Equipments | Danh sách thiết bị bảo trì. | Tùy chỉnh Xboss |
| Maintenance Equipment Count | Maintenance Equipment Count | Số lượng thiết bị bảo trì. | Tùy chỉnh Xboss |
| Custom Maintenance Request | Custom Maintenance Request | Danh sách yêu cầu bảo trì. | Tùy chỉnh Xboss |
| Job Insp Ids | Job Insp Ids | Danh sách kiểm tra công việc. | Tùy chỉnh Xboss |
| Instructions | Instructions | Danh sách hướng dẫn. | Tùy chỉnh Xboss |
| Move Ids | Move Ids | Danh sách các lệnh dịch chuyển kho. | Tùy chỉnh Xboss |
| Material Plan | Material Plan | Danh sách kế hoạch vật tư. | Tùy chỉnh Xboss |
| Subcontractor Joborder | Subcontractor Joborder | Chọn đơn vị thi công phụ. | Tùy chỉnh Xboss |
| Nhà thầu phụ | Subcontractor | Chọn nhà thầu phụ. | Tùy chỉnh Xboss |
| Subcontractor Job order | Subcontractor Job order | Xác nhận đơn vị thi công phụ. | Tùy chỉnh Xboss |
| Website Customer | Website Customer | Chọn khách hàng trên website. | Tùy chỉnh Xboss |
| Website Customer Name | Website Customer Name | Tên khách hàng trên website. | Tùy chỉnh Xboss |
| Website Customer Email | Website Customer Email | Email khách hàng trên website. | Tùy chỉnh Xboss |
| Website Customer Phone | Website Customer Phone | Số điện thoại khách hàng trên website. | Tùy chỉnh Xboss |
| Job Order Category | Job Order Category | Chọn loại đơn hàng. | Tùy chỉnh Xboss |
| Meeting Count | Meeting Count | Số lượng cuộc họp. | Tùy chỉnh Xboss |
| Transmittal Documents | Transmittal Documents | Danh sách tài liệu chuyển giao. | Tùy chỉnh Xboss |
| Transmittal Document Count | Transmittal Document Count | Số lượng tài liệu chuyển giao. | Tùy chỉnh Xboss |
| Ngày bắt đầu | Starting Date | Ngày bắt đầu. | Tùy chỉnh Xboss |
| Là giai đoạn đóng | is_closed_stage | Xác nhận giai đoạn đóng. | Tùy chỉnh Xboss |
| Báo cáo cho | Report To | Chọn người nhận báo cáo. | Tùy chỉnh Xboss |
| Tiến độ Danh sách kiểm tra | Progress Checklist | Nội dung tiến độ danh sách kiểm tra. | Tùy chỉnh Xboss |
| Loại tác vụ | Task Type | Chọn loại tác vụ. | Tùy chỉnh Xboss |
| Cho phép Cấu hình Người phụ trách Giai đoạn Tiếp theo | Allow Next Stage User | Chọn người phụ trách giai đoạn tiếp theo. | Tùy chỉnh Xboss |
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
| Quá hạn | Overdue | Đánh dấu tác vụ quá hạn. | Tùy chỉnh Xboss |
| Remaning Duration | Remaning Duration | Thời gian còn lại để thực hiện. | Tùy chỉnh Xboss |
| Các tệp đính kèm khác | Orther Attachments | Các tệp đính kèm khác. | Tùy chỉnh Xboss |
| Domain Partner As Internal User | Domain Partner As Internal User | - | Tùy chỉnh Xboss |
| Là dự án nội bộ? | Is Internal Project | Đánh dấu dự án nội bộ. | Tùy chỉnh Xboss |
| Mã WBS | WBS Number | Mã định danh cấu trúc phân chia công việc. | Tùy chỉnh Xboss |
| WBS Sort Key | WBS Sort Key | Khóa sắp xếp cho mã WBS. | Tùy chỉnh Xboss |
| Mail Template Id | Mail Template Id | Mẫu thư điện tử gửi đi. | Tùy chỉnh Xboss |
| Đơn bán hàng | Sales Order | Liên kết với đơn bán hàng. | Chuẩn Odoo |
| Hạng mục đơn bán hàng | Sales Order Item | Hạng mục đơn bán hàng để tính phí. | Chuẩn Odoo |
| Đơn bán hàng của dự án | Project's sale order | Đơn bán hàng của dự án. | Chuẩn Odoo |
| Có thể tính phí | Allow Billable | Cho phép tính phí cho tác vụ. | Chuẩn Odoo |
| Hiển thị đơn bán hàng | Display Sales Order | Hiển thị nút đơn bán hàng. | Chuẩn Odoo |
| Công văn | Documentary | Liên kết với văn bản công văn. | Tùy chỉnh Xboss |
| Công văn | Documentary Code | Mã số của văn bản công văn. | Tùy chỉnh Xboss |
| Thực hiện cần đính kèm chứng minh | Need Attachment When Processing | Yêu cầu đính kèm chứng minh. | Tùy chỉnh Xboss |
| Quản lý bằng Gantt | Is Manage With Gantt | Quản lý tác vụ bằng biểu đồ Gantt. | Tùy chỉnh Xboss |
| Tác vụ tiếp sau | Successors | Danh sách các tác vụ tiếp sau. | Tùy chỉnh Xboss |
| Thời hạn(ngày) | Planned Duration (days) | Số ngày dự kiến thực hiện. | Tùy chỉnh Xboss |
| Cấu hình trường báo cáo | Report Fields Config | Cấu hình các trường trong báo cáo. | Tùy chỉnh Xboss |
| Là nhiệm vụ báo cáo | Is Report Task | Đánh dấu là nhiệm vụ báo cáo. | Tùy chỉnh Xboss |
| Là nhiệm vụ mẫu | Is Template Task | Đánh dấu là nhiệm vụ mẫu. | Tùy chỉnh Xboss |
| Nhiệm vụ | Duty | - | Tùy chỉnh Xboss |
| Subcontracting Job Cost Sheet | Subcontracting Job Cost Sheet | - | Tùy chỉnh Xboss |
| Subcontracting Job Cost Sheet Lines | Subcontracting Job Cost Sheet Lines | - | Tùy chỉnh Xboss |
| Task Deliverables | Task Deliverables | Danh sách các sản phẩm bàn giao. | Tùy chỉnh Xboss |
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
| Thấp | Mức độ ưu tiên thấp |
| Cao | Mức độ ưu tiên cao |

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
| Mãi mãi | Lặp lại mãi mãi |
| Cho đến | Lặp lại cho đến khi có điều kiện |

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
| Fixed Units | Chế độ lập lịch cố định đơn vị |

Giá trị của Loại ràng buộc:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Phải bắt đầu vào | Ràng buộc bắt đầu vào thời điểm cụ thể |
| Phải hoàn thành vào | Rần buộc hoàn thành vào thời điểm cụ thể |
| Bắt đầu không sớm hơn | Ràng buộc bắt đầu không trước thời điểm cụ thể |
| Bắt đầu chậm nhất là | Ràng buộc bắt đầu muộn nhất là thời điểm cụ thể |
| Kết thúc không sớm hơn | Ràng buộc kết thúc không trước thời điểm cụ thể |
| Hoàn thành chậm nhất là | Ràng buộc hoàn thành muộn nhất là thời điểm cụ thể |
| As soon as possible | Ràng buộc bắt đầu/hoàn thành càng sớm càng tốt |
| As late as possible | Ràng buộc bắt đầu/hoàn thành càng muộn càng tốt |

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
| Completed | Đàn thành |
| Early | Hoàn thành sớm |
| On Time | Đúng hạn |
| Late | Quá hạn |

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
| Tác vụ khác | Tác vụ khác |
| Tác vụ dự án | Tác vụ dự án |

Giá trị của Cảnh báo Hạn chót:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Sắp đến hạn | Cảnh báo sắp đến hạn |
| Quá hạn | - |

Giá trị của Select Subcontractor Hours Spent for Job Cost Line:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Based on Job Orders | Tính toán dựa trên đơn hàng công việc |
| Based on Deliverable Lines | Tính toán dựa cả đơn hàng công việc và các dòng sản phẩm bàn giao |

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

- Kích hoạt: nút Phiếu công việc con trên Công việc
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống lấy thông tin từ ngữ cảnh hiện tại bao gồm:
     - ID công việc cha
     - ID dự án
     - Tên công việc (thêm dấu hai chấm ở cuối)
     - ID đối tác
  2. Hệ thống thiết lập bộ lọc để hiển thị danh sách công việc con thuộc về công việc cha này
  3. Hệ thống thiết lập các giá trị mặc định cho công việc con mới:
     - Loại dự án lấy từ công việc cha
     - ID công việc cha được gán vào trường công việc cha của công việc con
     - ID dự án được đánh dấu là chỉ đọc
  4. Hệ thống mở giao diện tạo công việc con với các thông tin đã thiết lập
- Dữ liệu tự lấy: tên công việc lấy từ tên công việc hiện tại; ID dự án lấy từ ID dự án hiện tại; ID đối tác lấy từ ID đối tác hiện tại
- Kết quả: sinh Công việc ở trạng thái chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Tạo mới
- Kích hoạt: ghi đè thao tác Tạo mới (tự động khi tạo mới)
- Ai được chạy: không có
- Điều kiện trước: không có
- Các bước xử lý:
  1. Hệ thống kiểm tra quyền truy cập và các giá trị mặc định từ ngữ cảnh.
  2. Nếu có thông tin người dùng được giao, hệ thống tự động cập nhật ngày giao và gán người dùng hiện tại vào danh sách nếu chưa có.
  3. Nếu có thông tin dự án, hệ thống thiết lập hiển thị trong dự án. Nếu có thông tin cấp trên, hệ thống cập nhật dự án theo cấp trên và tắt hiển thị trong dự án.
  4. Hệ thống kiểm tra và gán loại giai đoạn cá nhân nếu có cấu hình.
  5. Hệ thống gán số công việc từ chuỗi số.
  6. Hệ thống kiểm tra và gán quyền hạn cho các trường dữ liệu.
  7. Nếu có thông tin đơn hàng, hệ thống thiết lập liên kết với đơn hàng.
  8. Nếu có thông tin nhiệm vụ định kỳ, hệ thống thiết lập thuộc tính nhiệm vụ định kỳ.
  9. Nếu có thông tin nhiệm vụ mẫu, hệ thống thiết lập thuộc tính nhiệm vụ mẫu và ẩn nhiệm vụ.
  10. Hệ thống kiểm tra và gán dự án cho các nhiệm vụ thuộc tài liệu văn phòng.
  11. Hệ thống thực hiện gán trình tự thầu phụ.
  12. Hệ thống kiểm tra và gán thuộc tính nhiệm vụ báo cáo từ nhiệm vụ cấp trên.
  13. Hệ thống kiểm tra và gán thuộc tính nhiệm vụ định kỳ.
  14. Hệ thống tạo mới các nhiệm vụ và thực hiện các xử lý sau:
      - Gán thuộc tính nhiệm vụ định kỳ nếu có cấu hình.
      - Gán tài nguyên cho các người dùng được giao.
      - Cập nhật liên kết nhiệm vụ với đơn hàng.
      - Gửi thông báo cho các đối tác được chỉ định.
      - Tạo số WBS.
  15. Hệ thống kiểm tra và gán thuộc tính nhiệm vụ báo cáo từ nhiệm vụ cấp trên.
- Dữ liệu tự lấy: không có
- Kết quả: sinh Công việc ở trạng thái chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Next Stage
- Kích hoạt: nút Next Stage trên Công việc
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: nếu trạng thái của giai đoạn hiện tại là "hoàn thành" hoặc "hủy" và người dùng hiện tại không phải là người tạo công việc, hệ thống báo "You can't change next stage for task [Tên công việc]"
- Các bước xử lý:
  1. Hệ thống kiểm tra quyền của người dùng hiện tại so với người tạo công việc.
  2. Hệ thống xác định giai đoạn tiếp theo dựa trên thứ tự của các loại giai đoạn thuộc dự án hiện tại.
  3. Hệ thống kiểm tra trạng thái của giai đoạn tiếp theo. Nếu giai đoạn tiếp theo có trạng thái là "hoàn thành" hoặc "hủy" và người dùng không có quyền, hệ thống trả về giá trị trống.
  4. Hệ thống mở giao diện tạo giai đoạn mới với thông tin mặc định:
     - ID giai đoạn mới lấy từ kết quả xác định ở bước 2 và 3.
     - ID công việc lấy từ công việc hiện tại.
     - Danh sách người dùng mới lấy từ danh sách thành viên của công việc hiện tại.
- Dữ liệu tự lấy: ID giai đoạn mới lấy từ kết quả tìm kiếm loại giai đoạn có thứ tự kế tiếp trong cùng dự án; ID công việc lấy từ công việc hiện tại; Danh sách người dùng lấy từ danh sách thành viên của công việc hiện tại.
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
  3. Hệ thống lọc danh sách chuyển động kho bao gồm các ID thuộc danh sách thu thập ở bước 1 và bước 2.
  4. Hệ thống mở giao diện danh sách chuyển động kho với bộ lọc lọc theo danh sách ID đã thu thập.
- Dữ liệu tự lấy: danh sách chuyển động kho lấy từ các dòng chuyển động của công việc và đơn giao hàng liên quan đến yêu cầu của công việc
- Kết quả: mở giao diện danh sách chuyển động kho với bộ lọc lọc theo danh sách ID đã thu thập
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Ghi nhận chi phí công việc trên Công việc
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống xác định danh sách chi phí công việc liên quan từ các bản kế hoạch vật tư và chi phí công việc trực tiếp của công việc.
  2. Hệ thống mở giao diện quản lý chi phí công việc với bộ lọc lọc các bản ghi thuộc danh sách đã xác định.
  3. Hệ thống thiết lập các giá trị mặc định cho giao diện bao gồm: công việc hiện tại, dự án hiện tại, tài khoản phân tích và người dùng hiện tại.
- Dữ liệu tự lấy: các bản ghi chi phí công việc liên quan lấy từ bản kế hoạch vật tư và chi phí công việc trực tiếp
- Kết quả: mở giao diện quản lý chi phí công việc; chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Hiển thị vấn đề dự án trên Công việc
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Cho phép tạo vấn đề là sai
- Các bước xử lý:
  1. Hệ thống lấy thông tin hành động từ cấu hình định nghĩa sẵn.
  2. Hệ thống thiết lập ngữ cảnh tạo mới với các giá trị mặc định:
     - Dự án mặc định lấy từ Dự án của Công việc.
     - Công việc mặc định lấy từ ID của Công việc hiện tại.
  3. Hệ thống cập nhật thêm vào ngữ cảnh:
     - Người dùng mặc định lấy từ danh sách người dùng của Người tạo.
     - Tài khoản phân tích mặc định lấy từ Tài khoản phân tích của Công việc.
  4. Hệ thống lọc danh sách hiển thị để chỉ bao gồm các vấn đề có liên quan đến Công việc hiện tại.
- Dữ liệu tự lấy: Dự án mặc định lấy từ Dự án; Công việc mặc định lấy từ ID của Công việc; Người dùng mặc định lấy từ danh sách người dùng của Người tạo; Tài khoản phân tích mặc định lấy từ Tài khoản phân tích
- Kết quả: Hệ thống điều hướng người dùng đến giao diện tạo vấn đề mới với các thông tin mặc định đã thiết lập
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Create Quotation
- Kích hoạt: nút Create Quotation trên Công việc
- Ai được chạy: machine repair manager. Chạy với quyền hệ thống (bỏ qua phân quyền): có
- Điều kiện trước: Có dòng chi tiết báo giá. Thiếu thì hệ thống báo "Please add Estimation detail to create quotation!"
- Các bước xử lý:
  1. Kiểm tra sự tồn tại của các dòng chi tiết báo giá.
  2. Lấy thông tin khách hàng, người dùng, danh mục báo giá và công ty từ Công việc.
  3. Tạo đơn hàng mới với thông tin khách hàng và danh mục báo giá.
  4. Kiểm tra sản phẩm trên từng dòng chi tiết báo giá. Thiếu thì hệ thống báo "Product not defined on Estimation Repair Lines!"
  5. Xác định đơn giá sản phẩm dựa trên danh mục báo giá của khách hàng.
  6. Tạo các dòng sản phẩm trong đơn hàng với số lượng, đơn giá và ghi chú từ dòng chi tiết báo giá.
- Dữ liệu tự lấy: khách hàng lấy từ Khách hàng, người dùng lấy từ Người dùng của Khách hàng, danh mục báo giá lấy từ Danh mục báo giá của Khách hàng, công ty lấy từ Công ty của Công việc
- Kết quả: sinh đơn hàng ở trạng thái mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Stop Timesheet Log
- Kích hoạt: nút Stop Timesheet Log trên Công việc
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống xác định danh sách bản ghi thời gian làm việc đang thực hiện (WIP) của nhân viên dựa trên dự án và công việc hiện tại.
  2. Hệ thống kiểm tra ngày bắt đầu của bản ghi thời gian làm việc:
     - Nếu ngày bắt đầu trùng với ngày hiện tại, hệ thống cập nhật trường đơn vị số lượng bằng thời gian trôi qua tính đến thời điểm hiện tại.
     - Nếu ngày bắt đầu trước ngày hiện tại, hệ thống báo lỗi: "The start date and end date of the timesheet log must be on the same day for the timesheet recording to be stopped. You cannot stop the process now due to this reason.
Please input manually the missing timesheet (start / end) on each corresponding day in order to stop it."
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trường đơn vị số lượng được cập nhật; chưa xác định [?]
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
- Hệ thống cập nhật trường Giai đoạn của Công việc với giá trị từ Trạng thái mới.
- Nếu người dùng chọn người dùng mới và ID người dùng mới khác với ID người dùng hiện tại, hệ thống cập nhật thông tin người phụ trách [Code].
- Hệ thống cập nhật ngày hoàn thành từ trường Ngày hoàn thành [Code].
- Hệ thống kiểm tra điều kiện hủy dự án khi hoàn thành [Code].
- Nếu có nội dung trong Bình luận, hệ thống tạo tin nhắn mới trong nhật ký hoạt động [Code].
- Nếu có Tập tin, hệ thống cập nhật thông tin liên kết tập tin với Công việc [Code].
- Nếu Giai đoạn mới là giai đoạn đóng và có trạng thái hoàn thành, hệ thống kiểm tra và tự động hoàn thành công việc cha nếu tất cả công việc con đã hoàn thành [Code].

Hệ thống cho phép hủy thao tác.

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
| Loại tác vụ | Khóa khi theo điều kiện trên màn hình |
| Mã WBS | Khóa khi luôn khóa trên một số màn hình |
| Hạng mục đơn bán hàng | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Thực hiện cần đính kèm chứng minh | Khóa khi luôn khóa trên một số màn hình |
| Số công việc nhà thầu | Khóa khi luôn khóa trên một số màn hình |
| Customer Contract Lines | Khóa khi luôn khóa trên một số màn hình |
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

### Thêm và xóa dữ liệu

Hệ thống kiểm tra các điều kiện sau khi thực hiện thay đổi hoặc xóa:
*   Phụ thuộc vòng: Không cho phép hai công việc phụ thuộc lẫn nhau.
*   Khoảng cách lặp lại: Khoảng cách lặp lại phải từ 1 trở lên.
*   Quyền riêng tư: Công việc không thể để ở chế độ riêng tư nếu có các bản ghi chấm công (timesheets) liên kết với nó.
*   Ngày tháng: Ngày bắt đầu phải trước ngày hoàn nhất.
*   Chuyển đổi trạng thái: Cần di chuyển các công việc con hoặc các vấn đề sang trạng thái Review, Completed hoặc Cancel khi thay đổi trạng thái giai đoạn.
*   Liên kết đơn hàng: Không thể liên kết mục đơn hàng đến công việc nếu đó là chi phí được xuất hóa đơn lại (re-invoiced expense).

### Xóa chứng từ

Hệ thống không cho phép xóa các bản ghi có vấn đề (issues) liên kết. Người dùng cần xóa hoặc lưu trữ (archive) các vấn đề này trước khi thực hiện xóa.

> **Lưu ý:** Hệ thống tự động cập nhật các giá trị sau khi thực hiện ghi:
*   Nếu cập nhật `recurring_task`, trường **Lặp lại** sẽ được đặt là True.
*   Nếu trạng thái chuyển sang `1_done` mà không có giá trị `percent_done`, hệ thống tự động đặt `percent_done` là 100.
*   Nếu cập nhật **Ngày kết thúc** mà không có **Hạn chót**, hệ thống tự động cập nhật **Hạn chót** bằng giá trị của **Ngày kết thúc**.
*   Khi cập nhật **Công việc cha**, hệ thống tự động tạo mã WBS.
*   Khi cập nhật **Đơn hàng**, hệ thống tự động cập nhật liên kết công việc với đơn hàng.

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
- Tác vụ: Thông báo nhiệm vụ: Gửi thông báo về nhiệm vụ mới cho các đối tác trong danh sách người nhận tin nhắn đang hoạt động.
- Công việc - Thông báo cập nhật trạng thái: Gửi thông báo khi trạng thái công việc thay đổi cho các đối tác liên quan đến người phụ trách.
- Thông báo nhà thầu phụ: Gửi thông báo về công việc mới của nhà thầu phụ đến địa chỉ email của đối tác.
- Đơn hàng công việc: Gửi thông báo về đơn hàng công việc đến địa chỉ email của đối tác đơn hàng.
- Yêu cầu xác nhận dự án: Gửi thông báo nhận đơn hàng.
- Yêu cầu đánh giá tác vụ: Gửi thông báo khảo sát mức độ hài lòng.
- Cập nhật công việc: Gửi thông báo khi công việc có sự thay đổi.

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
*   Công ty: Lấy từ công ty trên công việc hoặc công ty hiện tại.
*   Dòng đơn bán hàng: Hệ thống tự động tạo các dòng đơn bán hàng dựa trên dữ liệu từ Chi tiết ước tính.

#### Lấy dòng hợp đồng
Khi thực hiện lấy dòng hợp đồng từ Công việc, hệ thống yêu cầu:
*   Hợp đồng khách hàng: Phải chọn Hợp đồng khách hàng trước trên công việc.

Hệ thống sẽ kiểm tra các dòng trong Hợp đồng khách hàng và tạo mới vào chứng từ khác nếu dòng đó chưa tồn tại trong danh sách dòng hợp đồng hiện tại (loại trừ các dòng ghi chú hoặc phân đoạn).

#### Tạo yêu cầu mua hàng (Blanket Order)
Khi thực hiện tạo yêu cầu mua hàng từ Công việc, hệ thống kiểm tra các điều kiện sau:
*   Dòng kế hoạch vật tư: Phải có dữ liệu trong phần kế hoạch vật tư.
*   Khả năng mua: Các sản phẩm trong kế hoạch vật tư phải được đánh dấu là Có thể mua.
*   Nhà cung cấp: Phải thiết lập Nhà cung cấp (Khách hàng) trước khi tạo.
*   Người đại diện mua hàng: Người được chỉ định trong trường Được chỉ định bởi phải được liên kết với một người dùng.
*   Cấu hình hệ thống: Phải cấu hình Loại yêu cầu mua hàng và Loại thao tác trong cài đặt mua hàng của công ty.

Hệ thống sẽ tạo mới một chứng từ khác (Yêu cầu mua hàng) dựa trên dữ liệu từ Kế hoạch vật tư.

#### Ghi nhận thời gian làm việc
Khi thực hiện ghi nhận thời gian làm việc trên Công việc, hệ thống kiểm tra:
*   Dự án: Dự án phải đang hoạt động.
*   Công việc: Công việc phải đang hoạt động.

Hệ thống sẽ tạo mới một Dòng phân tích với các thông tin:
*   Ngày: Ngày hiện tại.
*   Thời điểm bắt đầu: Thời điểm hiện tại.
*   Người dùng: Người đang thực hiện thao tác.
*   ID công việc: Liên kết với công việc hiện tại.
*   ID dự án: Liên kết với dự án của công việc.
*   Tên: Lấy từ tên công việc hoặc tên dự án.

#### Tạo tệp đính kèm
Hệ thống cho phép tạo tệp đính kèm liên kết với công việc.

#### Gửi tin nhắn
Hệ thống cho phép gửi tin nhắn liên kết với Liên hệ.

#### Chu kỳ lặp nhiệm vụ
Hệ thống cho phép tạo và cập nhật Chu kỳ lặp nhiệm vụ.

#### Giai đoạn của tác vụ
Hệ thống cho phép tạo Giai đoạn của tác vụ.

#### Kế hoạch vật tư
Hệ thống cho phép nhập Kế hoạch vật tư.

## Báo cáo liên quan

Mức tin cậy: [UI]

### Timesheets
Người dùng mở báo cáo từ danh sách Công việc.
Người dùng có quyền xem báo cáo này có thể xem được.
Tham số lọc: chưa xác định [?].
Nguồn dữ liệu: Công việc.
Điều kiện chọn dòng: chưa xác định [?].
Định dạng: PDF.
Khổ giấy: chưa xác định [?].
In nhiều bản ghi ra một tài liệu hay gộp: chưa xác định [?].
Ngôn ngữ in: chưa xác định [?].
Có lưu bản in thành tệp đính kèm không: chưa xác định [?].

### Notes
Người dùng mở báo cáo từ danh sách Công việc.
Người dùng có quyền xem báo cáo này có thể xem được.
Tham số lọc: chưa xác định [?].
Nguồn dữ liệu: Công việc.
Điều kiện chọn dòng: chưa xác định [?].
Định dạng: PDF.
Khổ giấy: chưa xác định [?].
In nhiều bản ghi ra một tài liệu hay gộp: chưa xác định [?].
Ngôn ngữ in: chưa xác định [?].
Có lưu bản in thành tệp đính kèm không: chưa xác định [?].

### Task Report
Người dùng mở báo cáo từ danh sách Công việc.
Người dùng có quyền xem báo cáo này có thể xem được.
Tham số lọc: chưa xác định [?].
Nguồn dữ liệu: Công việc.
Điều kiện chọn dòng: chưa xác định [?].
Định dạng: PDF.
Khổ giấy: chưa xác định [?].
In nhiều bản ghi ra một tài liệu hay gộp: chưa xác định [?].
Ngôn ngữ in: chưa xác định [?].
Có lưu bản in thành tệp đính kèm không: chưa xác định [?].

### Task Report
Người dùng mở báo cáo từ danh sách Công việc.
Người dùng có quyền xem báo cáo này có thể xem được.
Tham số lọc: chưa xác định [?].
Nguồn dữ liệu: Công việc.
Điều kiện chọn dòng: chưa xác định [?].
Định dạng: PDF.
Khổ giấy: chưa xác định [?].
In nhiều bản ghi ra một tài liệu hay gộp: chưa xác định [?].
Ngôn ngữ in: chưa xác định [?].
Có lưu bản in thành tệp đính kèm không: chưa xác định [?].

### Subcontracting Job Order
Người dùng mở báo cáo từ danh sách Công việc.
Người dùng có quyền xem báo cáo này có thể xem được.
Tham số lọc: chưa xác định [?].
Nguồn dữ liệu: Công việc.
Điều kiện chọn dòng: chưa xác định [?].
Định dạng: PDF.
Khổ giấy: chưa xác định [?].
In nhiều bản ghi ra một tài liệu hay gộp: chưa xác định [?].
Ngôn ngữ in: chưa xác định [?].
Có lưu bản in thành tệp đính kèm không: chưa xác định [?].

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

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu và quy tắc lọc bản ghi. Quyền truy cập mẫu xác định người dùng có thể thực hiện các thao tác Đọc, Ghi, Tạo, Xóa trên dữ liệu. Quy tắc lọc bản ghi quy định dữ liệu nào người dùng được phép nhìn thấy. Hệ thống gộp quyền từ các nhóm người dùng; nếu một người dùng thuộc nhiều nhóm, quyền sẽ được cộng gộp. Các quy tắc toàn cục phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong số các quy tắc.

Hệ thống hỗ trợ đa công ty với trường Công ty trên mẫu dữ liệu và quy tắc lọc theo Công ty. Các trường, nút và menu sẽ bị ẩn hoặc hiện dựa trên nhóm người dùng đang sở hữu. Hệ thống có các chức năng chạy quyền hệ thống để thực hiện các thao tác vượt phân quyền trong các trường hợp đặc biệt.

Vai trò và quyền hạn:
- Quản trị viên dự án: Có quyền Đọc, Ghi, Tạo, Xóa [Code].
- Người quản lý dự án: Có quyền Đọc, Ghi, Tạo, Xóa [Code].
- Người dùng dự án: Có quyền Đọc, Ghi, Tạo [Code].
- Người giám sát dự án: Có quyền Đọc [Code].
- Người dùng cổng thông tin: Chỉ có quyền Đọc [Code].

> **Lưu ý:** Quy tắc lọc bản ghi cho người dùng hệ thống hiện chưa xác định [?].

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
