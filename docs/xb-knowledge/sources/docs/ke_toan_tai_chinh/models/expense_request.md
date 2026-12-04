---
title: Báo cáo chi phí
linh_vuc: Kế toán & Tài chính
loai: chung_tu
model: hr.expense.sheet
do_tin_cay: Code+View
cap_nhat: 2026-11-25
---
# Báo cáo chi phí

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-25 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Báo cáo chi phí cho phép người dùng lập và quản lý các khoản chi phí phát sinh.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Để Trình sang Đã Trình qua nút Submit to Manager, Đã Trình sang Đã phê duyệt qua nút Approve, Đã phê duyệt sang Đã vào sổ qua nút Post Journal Entries.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Submit to Manager, Approve, Post JournalEntries, Refuse, Reset to Draft, Cancel, Adjust Approved Amount, Allocate Payments, Reconcile, Remove, Register Payment, Register Advance Payment, Create Payment, Create Advance Journal Entries.
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): Expense Reports, Employee Expenses

## Hỏi đáp nhanh

#### Báo cáo chi phí: Làm thế nào để hủy báo cáo?
Cách hỏi khác: Hủy báo cáo; xóa báo cáo
Nhấn nút Cancel khi trạng thái báo cáo không thuộc Đã vào sổ hoặc Hoàn tất. Báo cáo bị hủy và không thể thực hiện các thao tác tiếp theo liên quan đến việc vào sổ.
Xem mục Hủy.

#### Báo cáo chi phí: Tại sao không thể thêm chi phí của nhân viên khác?
Cách hỏi khác: Lỗi thêm chi phí; không thêm được dòng chi phí
Hệ thống không cho phép vì một báo cáo chi phí chỉ được chứa các dòng từ cùng một công ty và không thể thêm chi phí của nhân viên khác.
Xem mục Thêm và xóa dữ liệu.

#### Báo cáo chi phí: Làm thế nào để báo cáo chuyển sang trạng thái Đã phê duyệt?
Cách hỏi khác: Phê duyệt báo cáo; chuyển sang Đã phê duyệt
Nhấn nút Approve khi trạng thái báo cáo khác Đã Trình và hệ thống cho phép phê duyệt.
Xem mục Xác nhận.

#### Báo cáo chi phí: Làm thế nào để báo cáo chuyển sang trạng thái Đã vào sổ?
Cách hỏi khác: Vào sổ báo cáo; Post Journal Entries
Nhấn nút Post Journal Entries khi trạng thái báo cáo khác Đã phê duyệt.
Xem mục Xác nhận.

#### Báo cáo chi phí: Làm thế nào để báo cáo chuyển sang trạng thái Bị từ chối?
Cách hỏi khác: Từ chối báo cáo; Refuse báo cáo
Nhấn nút Refuse khi trạng thái báo cáo không thuộc Đã Trình hoặc Đã phê duyệt.
Xem mục Các thao tác khác.

#### Báo cáo chi phí: Làm thế nào để đưa báo cáo trở lại trạng thái Để Trình?
Cách hỏi khác: Reset báo cáo; đưa về bản nháp
Nhấn nút Reset to Draft khi trạng thái báo cáo khác Đã vào sổ.
Xem mục Các thao tác khác.

#### Báo cáo chi phí: Làm thế nào để đăng ký thanh toán cho báo cáo?
Cách hỏi khác: Register Payment; thanh toán báo cáo
Nhấn nút Register Payment khi Thanh toán bởi là Công ty hoặc trạng thái thanh toán thuộc paid, in_payment và trạng thái không thuộc Đã vào sổ, Hoàn tất.
Xem mục Xác nhận.

#### Báo cáo chi phí: Làm thế nào để hủy báo cáo?
Cách hỏi khác: Hủy báo cáo; xóa báo cáo
Nhấn nút Cancel khi trạng thái báo cáo không thuộc Đã vào sổ hoặc Hoàn tất. Kết quả là báo cáo bị hủy và không thể thực hiện các thao tác tiếp theo liên quan đến việc vào sổ.
Xem mục Hủy.

#### Báo cáo chi phí: Làm thế nào để phê duyệt báo cáo?
Cách hỏi khác: Duyệt báo cáo; phê duyệt báo cáo
Nhấn nút Approve khi trạng thái báo cáo khác Đã Trình và hệ thống cho phép phê duyệt. Kết quả là hệ thống cập nhật trạng thái và ghi nhận các bút toán liên quan.
Xem mục Xác nhận.

#### Báo cáo chi phí: Làm thế nào để vào sổ báo cáo?
Cách hỏi khác: Vào sổ báo cáo; Post Journal Entries
Nhấn nút Post Journal Entries khi trạng thái báo cáo khác Đã phê duyệt. Kết quả là hệ thống cập nhật trạng thái và ghi nhận các bút toán liên quan.
Xem mục Xác nhận.

#### Báo cáo chi phí: Làm thế nào để thực hiện thanh toán báo cáo?
Cách hỏi khác: Thanh toán báo cáo; Register Payment
Nhấn nút Register Payment khi Thanh toán bởi là Công ty hoặc trạng thái thanh toán thuộc paid, in_payment (và trạng thái không thuộc Đã vào sổ, Hoàn tất). Kết quả là hệ thống cập nhật trạng thái và ghi nhận các bút toán liên quan.
Xem mục Xác nhận.

#### Báo cáo chi phí: Làm thế nào để thực hiện thanh toán tạm ứng?
Cách hỏi khác: Thanh toán tạm ứng; Create Advance Journal Entries
Nhấn nút Create Advance Journal Entries để mở cửa sổ Ghi nhận Thanh toán Tạm ứng. Người dùng cần chọn bản ghi trước khi thực hiện.
Xem mục Wizard.

#### Báo cáo chi phí: Các trường nào tự động lấy dữ liệu?
Cách hỏi khác: Trường tự điền; dữ liệu tự động
Trường Nhân viên tự tính từ Sổ nhật ký (có lưu). Trường Sổ nhật ký tự tính từ Công ty (có lưu). Trường Tiền tệ công ty lấy từ Công ty.
Xem mục Wizard.

#### Báo cáo chi phí: Làm thế nào để thực hiện thanh toán chênh lệch?
Cách hỏi khác: Thanh toán chênh lệch; xử lý chênh lệch
Nhấn nút Create Disbursement hoặc Add Disbursement khi đáp ứng điều kiện trên màn hình. Trường Thanh toán chênh lệch tự tính từ Tổng tiền.
Xem mục Các thao tác khác.

#### Báo cáo chi phí: Làm thế nào để xóa báo cáo?
Cách hỏi khác: Xóa báo cáo; xóa dữ liệu
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập vào menu Expense Reports để thực hiện các thiết lập liên quan đến báo cáo chi phí.

Các danh mục cần khai báo trước bao gồm:
*   Công ty
*   Nhân viên
*   Phòng ban
*   Quản lý
*   Tiền tệ
*   Tiền tệ công ty trên báo cáo
*   Sổ nhật ký
*   Phương thức thanh toán
*   Nhật ký
*   Đề nghị chuyến công tác
*   Nhật ký hóa đơn nhà cung cấp
*   Người chịu trách nhiệm
*   Đối tượng ghi nhận công nợ
*   Work Contact
*   Tự động điền
*   Tự động điền tạm ứng
*   Tự động điền dữ liệu từ đơn mua hàng
*   Gói thầu

Không có tham số cần bật.
Không có cách cấp số chứng từ.

## Quy trình

Để Trình -> Đã Trình -> Đã phê duyệt -> Đã vào sổ -> Hoàn tất / Bị từ chối

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Để Trình | Đã Trình | Submit to Manager | - | Trạng thái khác Để Trình |
| Đã Trình | Đã phê duyệt | Approve | - | không Có thể phê duyệt hoặc Trạng thái khác Đã Trình |
| Đã phê duyệt | Đã vào sổ | Post Journal Entries | account invoice | Trạng thái khác Đã phê duyệt |
| Đã vào sổ | Hoàn tất | - | - | chưa xác định [?] |
| Đã Trình | Bị từ chối | Refuse | Team Approver | Trạng thái không thuộc (Đã Trình, Đã phê duyệt) |
| Đã vào sổ | Để Trình | Reset to Draft | account readonly, account invoice | Trạng thái khác Đã vào sổ |
| Đã Trình | Bị từ chối | Cancel | Show Full Accounting Features | Trạng thái không thuộc (Đã vào sổ, Hoàn tất) |

## Hướng dẫn thao tác

1. Chọn menu Expense Reports hoặc Employee Expenses trong mục My Reports.
2. Nhấn nút tạo mới để bắt đầu lập báo cáo.
3. Điền các thông tin bắt buộc bao gồm: Tổng hợp Kê khai chi phí, Trạng thái, Công ty và Nhân viên.
4. Nhấn nút Submit to Manager khi báo cáo đã sẵn sàng để gửi cho quản lý.
Kết quả: Báo cáo chuyển sang trạng thái Để Trình.

### Đảo hoặc điều chỉnh
1. Nhấn nút Adjust Approved Amount khi đáp ứng điều kiện trên màn hình.
2. Nhấn nút Allocate Payments khi đáp ứng điều kiện trên màn hình.
3. Nhấn nút Reconcile khi đáp ứng điều kiện trên màn hình.
4. Nhấn nút Remove khi đáp ứng điều kiện trên màn hình.
Kết quả: Hệ thống cập nhật các thay đổi tương ứng dựa trên điều kiện hiển thị của từng nút.

### Hủy
1. Nhấn nút Cancel khi trạng thái báo cáo không thuộc Đã vào sổ hoặc Hoàn tất.
Kết quả: Báo cáo bị hủy và không thể thực hiện các thao tác tiếp theo liên quan đến việc vào sổ.

### Xác nhận
1. Nhấn nút Approve khi trạng thái báo cáo khác Đã Trình và hệ thống cho phép phê duyệt.
2. Nhấn nút Register Payment khi Thanh toán bởi là Công ty hoặc trạng thái thanh toán thuộc paid, in_payment (và trạng thái không thuộc Đã vào sổ, Hoàn tất).
3. Nhấn nút Register Advance Payment khi trạng thái khác Đã vào sổ hoặc Ẩn Thanh toán.
4. Nhấn nút Post Journal Entries khi trạng thái khác Đã phê duyệt.
Kết quả: Hệ thống cập nhật trạng thái và ghi nhận các bút toán liên quan.

### Các thao tác khác
1. Nhấn nút Refuse khi trạng thái báo cáo không thuộc Đã Trình hoặc Đã phê duyệt.
2. Nhấn nút Reset to Draft khi trạng thái khác Đã vào sổ.
3. Nhấn nút Outstanding Bills để xem các dòng Chi phí.
4. Nhấn nút View Duplicate để xem bản sao.
5. Nhấn nút Export List Attachment Files để xuất danh sách tệp đính kèm.
6. Nhấn nút Download ZIP File để tải xuống tệp nén.
7. Nhấn nút Xem bút toán khi trạng thái không thuộc Đã vào sổ, Hoàn tất hoặc Số lượng bút toán là 0.
8. Nhấn nút action_open_expense_view khi Số lượng chi phí là 0.
9. Nhấn nút Xem tệp đính kèm theo điều kiện trên màn hình.
10. Nhấn nút Xem bút toán tùy chỉnh khi Số lượng bút toán là 0.
11. Nhấn nút Documents khi SL tài liệu đính kèm là 0.
12. Nhấn nút action_view_payments khi SL phiếu thanh toán là 0.
13. Nhấn nút update_analytic_distribution khi trạng thái khác Để Trình.
14. Nhấn nút action_open_sale_orders khi Số đơn bán hàng là 0.
15. Nhấn nút action_view_payslips khi Phiếu lương là 0.
16. Nhấn nút action_open_vendor_bills_required_documents khi Số lượng bút toán là 0 hoặc Loại khác vendor.
17. Nhấn nút action_open_purchase_order khi SL đơn hàng là 0.
18. Nhấn nút action_open_subcontractor_contract khi SL Hợp đồng nhà thầu phụ là 0.
19. Nhấn nút action_open_vendor_bills khi SL hóa đơn là 0.
20. Nhấn nút Xem hóa đơn khách hàng khi SL Hóa đơn khách hàng là 0.
21. Nhấn nút action_open_journal_items khi SL Định khoản là 0.
22. Nhấn nút action_open_misc_entries khi SL bút toán tổng hợp là 0.
23. Nhấn nút Create Payment khi đáp ứng điều kiện trên màn hình.
24. Nhấn nút action_open_employee_advance_reconcile khi không Đối soát tạm ứng nhân viên.
25. Nhấn nút action_view_project_analytics luôn hiện diện.
26. Nhấn nút Xem đơn hàng khung khi SL Hợp đồng là 0.
27. Nhấn nút action_view_loan_disbursements khi Loan Disbursement Count là 0.
28. Nhấn nút Create Disbursement khi đáp ứng điều kiện trên màn hình.
29. Nhấn nút Add Disbursement khi đáp ứng điều kiện trên màn hình.
30. Nhấn nút action_open_material_purchase_requisition khi SL Yêu cầu mua hàng là 0.
31. Nhấn nút action_open_job_cost_sheet khi SL Dự toán chi phí - PAKD là 0.
32. Nhấn nút action_open_job_cost_lines khi SL Mục chi phí là 0.
33. Nhấn nút Get Bills khi Loại khác reimbursement hoặc trạng thái khác Để Trình.
34. Nhấn nút unlink luôn hiện diện.
35. Nhấn nút one of those expenses khi đáp ứng điều kiện trên màn hình.
36. Nhấn nút one of those bills khi đáp ứng điều kiện trên màn hình.
37. Nhấn nút one of those payments khi đáp ứng điều kiện trên màn hình.

> **Lưu ý:** Các nút có điều kiện "theo điều kiện trên màn hình" hoặc "đáp ứng điều kiện trên màn hình" sẽ hiển thị dựa trên dữ liệu hiện tại của báo cáo.

## Kịch bản minh họa

Kịch bản này mô tả quy trình từ khi nhân viên lập báo cáo chi phí cho đến khi hệ thống ghi nhận vào sổ kế toán.

Các bước thực hiện:
1. Nhân viên tạo báo cáo chi phí với trạng thái Để Trình.
2. Nhân viên nhấn nút Submit to Manager để gửi báo cáo. Hệ thống kiểm tra các điều kiện sau:
   - Các dòng chi phí không được chứa đồng thời loại Thanh toán trong phiếu lương và Loại thông thường.
   - Tổng số tiền tạm ứng không được lớn hơn tổng số tiền mua hàng hoặc đơn hàng khung (nếu quy trình là Vendor và không cho phép vượt quá số tiền gốc).
   - Các liên kết tạm ứng phải hợp lệ và không bị hủy.
   - Các dòng chi phí thuộc loại quy trình thanh toán hoặc hoàn tiền phải có phân bổ phân tích.
   - Nếu có số tiền thuế, phải chọn loại thuế. Nếu không cho phép đơn giá bằng 0, phải nhập đơn giá khi có số tiền hoặc tổng tiền.
   - Tham chiếu hóa đơn phải là duy nhất trong năm tài chính hiện tại.
3. Hệ thống chuyển trạng thái báo cáo sang Đã Trình.
4. Người quản lý kiểm tra và nhấn nút Approve để phê duyệt.
5. Người quản lý hoặc kế toán nhấn nút Post Journal Entries. Hệ thống kiểm tra các điều kiện:
   - Báo cáo phải ở trạng thái Đã phê duyệt.
   - Phải chọn sổ nhật ký.
   - Tất cả các dòng chi tiêu có đánh dấu Có hóa đơn phải có Ngày kế toán.
6. Hệ thống thực hiện các xử lý sau:
   - Tạo bút toán kế toán cho báo cáo chi phí.
   - Nhóm các dòng chi tiêu có đánh dấu Có hóa đơn dựa trên các tiêu chí tương đồng.
   - Nếu sổ nhật ký thuộc loại Tổng hợp, hệ thống tạo bút toán khác.
   - Nếu báo cáo có cấu hình tự động vào sổ, hệ thống thực hiện vào sổ bút toán.
   - Đối với các dòng có tạm ứng, hệ thống thực hiện đối chiếu dựa trên thứ tự sắp xếp.
7. Trạng thái báo cáo chuyển thành Đã vào sổ.

Số liệu minh họa:
- Tổng số tiền mua hàng: 1.000.000 VNĐ.
- Tổng số tiền tạm ứng: 800.000 VNĐ.
- Số tiền thuế: 50.000 VNĐ.
- Đơn giá: 100.000 VNĐ.

Chứng từ và bút toán:
- Chứng từ sinh ra: Bút toán kế toán.
- Bút toán Nợ/Có: Ghi nhận theo cấu hình tại các trường tương ứng trên báo cáo chi phí.

### Kịch bản cập nhật phân bổ phân tích

Kịch bản này mô tả việc cập nhật thông tin phân bổ phân tích cho các dòng chi phí sau khi báo cáo đã được gửi.

Các bước thực hiện:
1. Báo cáo chi phí đang ở trạng thái Đã Trình.
2. Người dùng nhấn nút Cập nhật phân bổ phân tích trên báo cáo chi phí.
3. Hệ thống thực hiện các bước sau:
   - Kiểm tra trường phân bổ phân tích của báo cáo. Nếu không có giá trị, hệ thống bỏ qua.
   - Nếu báo cáo có các dòng chi phí, hệ thống gán giá trị phân bổ phân tích của báo cáo cho từng dòng chi phí.
   - Hệ thống tính toán lại phân bổ phân tích cho các dòng chi phí.
4. Hệ thống cập nhật giá trị phân bổ phân tích của các dòng chi phí.

Số liệu minh họa:
- Phân bổ phân tích của báo cáo: Trung tâm chi phí A, Dự án B.

Chứng từ và bút toán:
- Chứng từ sinh ra: Không sinh chứng từ mới.
- Bút toán Nợ/Có: Ghi nhận theo cấu hình tại các trường tương ứng trên báo cáo chi phí.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (125 trường); 4 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tổng hợp Kê khai chi phí | Expense Report Summary | - | Chuẩn Odoo |
| Các dòng Chi phí | Expense Lines | - | Chuẩn Odoo |
| Số lượng chi phí | Number of Expenses | - | Chuẩn Odoo |
| Trạng thái | Status | - | Chuẩn Odoo |
| Công ty | Company | - | Chuẩn Odoo |
| Nhân viên | Employee | - | Chuẩn bị ghi đè |
| Phòng ban | Department | - | Chuẩn bị ghi đè |
| Quản lý | Manager | - | Chuẩn bị ghi đè |
| Danh mục | Categories | - | Chuẩn Odoo |
| Tổng | Total | - | Chuẩn bị ghi đè |
| Số tiền chưa thuế | Untaxed Amount | - | Chuẩn bị ghi đè |
| Thuế | Taxes | - | Chuẩn bị ghi đè |
| Số tiền còn lại | Amount Due | - | Chuẩn bị ghi đè |
| Tiền tệ | Currency | - | Chuẩn Odoo |
| Tiền tệ công ty trên báo cáo | Report Company Currency | - | Chuẩn bị ghi đè |
| Kiểm soát chi tiết theo các loại tiền khác nhau | Handle lines with different currencies | - | Chuẩn Odoo |
| Trạng thái thanh toán | Payment Status | - | Chuẩn bị ghi đè |
| Thanh toán bởi | Paid By | - | Chuẩn bị ghi đè |
| Sổ nhật ký | Journal | The journal used when the expense is paid by employee. | Chuẩn Odoo |
| Dòng phương thức thanh toán có thể chọn | Selectable Payment Method Line Ids | - | Chuẩn Odoo |
| Phương thức thanh toán | Payment Method | The payment method used when the expense is paid by the company. | Chuẩn Odoo |
| Ngày vào sổ | Accounting Date | - | Chuẩn bị ghi đè |
| Bút toán | Journal Entries | - | Chuẩn bị ghi đè |
| Số lượng bút toán | Number of Journal Entries | - | Chuẩn Odoo |
| Nhật ký | Journal | - | Chuẩn bị ghi đè |
| Có thể Reset | Can Reset | - | Chuẩn Odoo |
| Có thể phê duyệt | Can Approve | - | Chuẩn Odoo |
| Người dùng hiện tại có thể chỉnh sửa các dòng chi phí | Expense Lines Are Editable By Current User | - | Chuẩn Odoo |
| Đề nghị chuyến công tác | Business Trip Request | - | Tùy chỉnh Xboss |
| Phiếu thanh toán | Payments | - | Tùy chỉnh Xboss |
| SL phiếu thanh toán | Payments Count | - | Tùy chỉnh Xboss |
| Có hóa đơn | Has Invoice | - | Tùy chỉnh Xboss |
| Nhật ký hóa đơn nhà cung cấp | Vendor Bill Journal | The journal used when the expense sheet has invoice. | Tùy chỉnh Xboss |
| Ẩn Thanh toán | Invisible Payment | Technical field is used to show/hide button Payment | Tùy chỉnh Xboss |
| SL tài liệu đính kèm | Document Count | - | Tùy chỉnh Xboss |
| Mã | Code | - | Tùy chỉnh Xboss |
| Người chịu trách nhiệm | Responsible | - | Tùy chỉnh Xboss |
| Ghi chú | Note | - | Tùy chỉnh Xboss |
| Đang hoạt động | Active | - | Tùy chỉnh Xboss |
| Đối tượng ghi nhận công nợ | Partner Recognition | - | Tùy chỉnh Xboss |
| Work Contact | Work Contact | Liên hệ làm việc với đối tác. | Tùy chỉnh Xboss |
| Số đơn bán hàng | Sale Order Count | Số lượng đơn bán hàng liên quan. | Chuẩn Odoo |
| Đã bồi hoàn | Has Reimbursed | Xác định chi phí đã được bồi hoàn qua phiếu lương. | Tùy chỉnh Xboss |
| Phiếu lương | Payslips | Danh sách các phiếu lương liên quan. | Tùy chỉnh Xboss |
| Phiếu lương | Payslips Count | Số lượng phiếu lương liên quan. | Tùy chỉnh Xboss |
| Tổng số tiền được duyệt | Total Approved Amount | Tổng số tiền đã được phê duyệt. | Tùy chỉnh Xboss |
| Tự động điền | Auto-complete | Tự động điền dòng công nợ từ bút toán. | Tùy chỉnh Xboss |
| Dòng công nợ có sẵn | Available Outstanding Line Ids | Danh sách các dòng công nợ có sẵn. | Tùy chỉnh Xboss |
| Chi tiết tạm ứng | Advance Lines | Danh sách chi tiết tạm ứng. | Tùy chỉnh Xboss |
| Tự động điền tạm ứng | Auto-Complete Advance | Tự động điền thông tin tạm ứng nhân viên. | Tùy chỉnh Xboss |
| Chi tiết tạm ứng có sẵn | Available Advance Line Ids | Danh sách các dòng tạm ứng có sẵn. | Tùy chỉnh Xboss |
| Loại | Workflow Type | Chọn loại quy trình làm việc. | Tùy chỉnh Xboss |
| Số dư | Balance Amount | Số dư hiện tại của khoản mục. | Tùy chỉnh Xboss |
| Số dư (hiển thị) | Balance Amount (Displaying) | Số dư hiển thị trên giao diện. | Tùy chỉnh Xboss |
| Số dư (II - I) | Balance Amount (II - I) | Số dư tính toán từ các giá trị. | Tùy chỉnh Xboss |
| Số tiền công ty nhận lại từ nhân viên | Return Amount | Số tiền công ty nhận lại từ nhân viên. | Tùy chỉnh Xboss |
| Số tiền thanh toán thêm | Extra Payment Amount | Số tiền thanh toán bổ sung. | Tùy chỉnh Xboss |
| Số tiền chuyển sang kỳ sau | Transfer Amount | Số tiền chuyển sang kỳ sau. | Tùy chỉnh Xboss |
| Đối soát tạm ứng nhân viên | Employee Advance Reconcile | Danh sách đối soát tạm ứng nhân viên. | Tùy chỉnh Xboss |
| Tài liệu chính | Main Attachments | Các tài liệu đính kèm chính. | Tùy chỉnh Xboss |
| Tài liệu đính kèm bổ sung | Additional Attachments | Các tài liệu đính kèm bổ sung. | Tùy chỉnh Xboss |
| PHÂN BỔ NGUỒN VỐN | Allocated Payments | Danh sách phân bổ nguồn vốn. | Tùy chỉnh Xboss |
| Tự động điền | Auto-complete | Tự động điền thông tin từ đơn mua hàng. | Tùy chỉnh Xboss |
| Dòng mua có sẵn | Available Purchase Line Ids | Danh sách các dòng mua hàng có sẵn. | Tùy chỉnh Xboss |
| Có nhiều đối tác | Is Multi Partner | Xác định có nhiều đối tác liên quan. | Tùy chỉnh Xboss |
| Là chi phí trùng lặp | Is Duplicate Expense | Xác định chi phí có bị trùng lặp. | Tùy chỉnh Xboss |
| Dự án | Business Plan | Danh sách các dự án liên quan. | Tùy chỉnh Xboss |
| Thanh toán qua TK phải trả (331) | Settle via Payables (331) | Chọn thanh toán qua tài khoản phải trả. | Tùy chỉnh Xboss |
| SL đơn hàng | Purchase Count | Số lượng đơn hàng liên quan. | Tùy chỉnh Xboss |
| SL Hợp đồng nhà thầu phụ | Subcontractor Count | Số lượng hợp đồng nhà thầu phụ. | Tùy chỉnh Xboss |
| SL bút toán tổng hợp | Misc Entry Count | Số lượng bút toán tổng hợp. | Tùy chỉnh Xboss |
| SL hóa đơn | Vendor Bill Count | Số lượng hóa đơn nhà cung cấp. | Tùy chỉnh Xboss |
| SL Hóa đơn khách hàng | Customer Invoice Count | Số lượng hóa đơn khách hàng. | Tùy chỉnh Xboss |
| SL Định khoản | Journal Items Count | Số lượng định khoản liên quan. | Tùy chỉnh Xboss |
| Số lượng bút toán | Number of Journal Entries | Số lượng bút toán tham chiếu. | Tùy chỉnh Xboss |
| Phương thức đề nghị | Workflow Mode | Chọn phương thức đề nghị. | Tùy chỉnh Xboss |
| Tạm ứng lớn hơn số tiền đã chi | Is Advance Exceeding Paid Amount | Xác định tạm ứng lớn hơn số tiền đã chi. | Tùy chỉnh Xboss |
| Tự động điền tạm ứng | Auto-Complete Advance Union | Tự động điền thông tin tạm ứng. | Tùy chỉnh Xboss |
| Items Union | Items Union | Danh sách các mục liên quan. | Tùy chỉnh Xboss |
| Outstanding Items by Assigned Projects | Outstanding Items by Assigned Projects | Xác định các mục công nợ theo dự án. | Tùy chỉnh Xboss |
| Widget Công nợ Có/Nợ chưa đối soát | Outstanding Credits Debits Widget | Hiển thị danh sách công nợ chưa đối soát. | Tùy chỉnh Xboss |
| Có các khoản cấn trừ | Has Outstanding | Đánh dấu có các khoản cấn trừ. | Tùy chỉnh Xboss |
| Chi tiết thanh toán | Payments Widget | Hiển thị chi tiết các khoản thanh toán. | Tùy chỉnh Xboss |
| Tự động điền dữ liệu từ đơn mua hàng | Auto-Complete Requisition Purchase | Tự động điền dữ liệu từ đơn mua hàng. | Tùy chỉnh Xboss |
| PR PO Union | PR PO Union | Chọn các đơn mua hàng liên quan. | Tùy chỉnh Xboss |
| SL Hợp đồng | Blanket Count | Số lượng hợp đồng. | Tùy chỉnh Xboss |
| Đã tạo UNC chưa ? | Is Payment Order Created | Đánh dấu đã tạo lệnh thanh toán chưa. | Tùy chỉnh Xboss |
| Kế toán thanh toán | Payment Accountant Ids | Chọn các kế toán thanh toán. | Tùy chỉnh Xboss |
| Giải ngân | Disbursements | Hiển thị danh sách các khoản giải ngân. | Tùy chỉnh Xboss |
| Loan Disbursement Count | Loan Disbursement Count | Số lượng khoản giải ngân. | Tùy chỉnh Xboss |
| SL Yêu cầu mua hàng | Material Purchase Requisition Count | Số lượng yêu cầu mua hàng. | Tùy chỉnh Xboss |
| SL Dự toán chi phí - PAKD | Job Sheet Count | Pakd dự toán chi phí. | Tùy chỉnh Xboss |
| SL Mục chi phí | Job Cost Line Count | Số lượng mục chi phí. | Tùy chỉnh Xboss |
| Không nằm trong kế hoạch | Is Unplanned | Đánh dấu không nằm trong kế hoạch. | Tùy chỉnh Xboss |
| Phương án kinh doanh Miền | Job Cost Sheets Domain | Chọn phương án kinh doanh miền. | Tùy chỉnh Xboss |
| Mục chi phí miền | Job Cost Lines Domain | Chọn mục chi phí miền. | Tùy chỉnh Xboss |
| Tạm ứng đầu kì? | Initial Advance? | Đánh dấu có tạm ứng đầu kỳ. | Tùy chỉnh Xboss |
| Tham chiếu thanh toán | Payment Reference | Nhập thông tin tham chiếu thanh toán. | Tùy chỉnh Xboss |
| Lastest Payment Date | Lastest Payment Date | Ngày thanh toán gần nhất. | Tùy chỉnh Xboss |
| Số tiền đã chi | Paid Amount | Số tiền đã chi. | Tùy chỉnh Xboss |
| Cho phép thanh toán trực tiếp công nợ phải trả | Allow Direct Payable Payment | Cho phép thanh toán trực tiếp công nợ. | Tùy chỉnh Xboss |
| Là hỗ trợ tài chính | Is Financial Support | Đánh dấu là hỗ trợ tài chính. | Tùy chỉnh Xboss |
| Cho phép thanh toán giữ lại bảo hành | Allow Retention | Cho phép thanh toán giữ lại bảo hành. | Tùy chỉnh Xboss |
| Cho phép thu hồi hỗ trợ tài chính | Allow Recovery | Cho phép thu hồi hỗ trợ tài chính. | Tùy chỉnh Xboss |
| Số tiền giữ lại bảo hành | Retention Amount | Số tiền giữ lại bảo hành. | Tùy chỉnh Xboss |
| Số tiền thu hồi hỗ trợ tài chính | Recovery Amount | Số tiền thu hồi hỗ trợ tài chính. | Tùy chỉnh Xboss |
| HẠNG MỤC BÚT TOÁN | Account Summary | Xem trước nội dung bút toán. | Tùy chỉnh Xboss |
| Cho phép thay đổi đối tượng ghi nhận công nợ | Allow Payable Recognition | Cho phép thay đổi đối tượng ghi nhận công nợ. | Tùy chỉnh Xboss |
| Hiển thị đối tượng ghi nhận công nợ ở trạng thái nháp | Display Recognition in Draft | Hiển thị đối tượng ghi nhận công nợ ở bản nháp. | Tùy chỉnh Xboss |
| Miền đối tượng ghi nhận công nợ | Domain Partner Recognition | Chọn miền đối tượng ghi nhận công nợ. | Tùy chỉnh Xboss |
| Số tiền hoàn ứng | Reimbursement Amount | Số tiền hoàn ứng. | Tùy chỉnh Xboss |
| Tổng chi phí hoạt động | Total Operating Cost | Tổng chi phí hoạt động. | Tùy chỉnh Xboss |
| Tổng chi phí phụ trợ xây dựng | Total Construction Support Cost | Tổng chi phí phụ trợ xây dựng. | Tùy chỉnh Xboss |
| Tổng tiền đã thanh toán | Total Paid Amount | Tổng tiền đã thanh toán. | Tùy chỉnh Xboss |
| Tổng tiền còn lại | Total Remain Amount | Tổng tiền còn lại. | Tùy chỉnh Xboss |
| Chi phí phụ trợ | Construction Support Cost Lines | Hiển thị danh sách chi phí phụ trợ. | Tùy chỉnh Xboss |
| Tổng tiền tạm ứng | Total Advance Amount | Tổng tiền tạm ứng. | Tùy chỉnh Xboss |
| Hiển thị cảnh báo trùng số hóa đơn | Display Warning Duplicate Ref | Hiển thị cảnh báo trùng số hóa đơn. | Tùy chỉnh Xboss |
| Bị trùng số hóa đơn | Duplicated Ref Ids | Danh sách các hóa đơn bị trùng. | Tùy chỉnh Xboss |
| Bị trùng số hóa đơn với thanh toán | Duplicated Payment Ref Ids | Danh sách các hóa đơn trùng với thanh toán. | Tùy chỉnh Xboss |
| Bị trùng số hóa đơn với hóa đơn mua hàng | Duplicated Bill Ref Ids | Lưu danh sách hóa đơn mua hàng bị trùng số. | Tùy chỉnh Xboss |
| Bỏ qua trùng số hóa đơn | Force Pass Unique Ref | Cho phép bỏ qua lỗi trùng số hóa đơn. | Tùy chỉnh Xboss |
| Hạn thanh toán theo hợp đồng | Contract Due Date | Xác định ngày hạn thanh toán theo hợp đồng. | Tùy chỉnh Xboss |
| Gói thầu | Subcontractor Job | Chọn gói thầu cho công việc dự án. | Tùy chỉnh Xboss |
| Workflow Config Type | Workflow Config Type | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tổng hợp Kê khai chi phí | Người dùng nhập | - | Luôn bắt buộc | Khóa khi không Người dùng hiện tại có thể chỉnh sửa các dòng chi phí hoặc luôn khóa trên một số màn hình |
| Các dòng Chi phí | Người dùng nhập | điền khi đổi Tự động điền; điền khi đổi Tự động điền dữ liệu từ đơn mua hàng | Khi theo điều kiện trên màn hình | Khóa khi không Người dùng hiện tại có thể chỉnh sửa các dòng chi phí hoặc theo điều kiện trên màn hình |
| Số lượng chi phí | Tự tính | tự tính từ Các dòng Chi phí | - | Luôn sửa được |
| Trạng thái | Tự tính | mặc định Để Trình; tự tính từ Bút toán, Trạng thái thanh toán, Trạng thái phê duyệt, Số tiền còn lại (có lưu) | Luôn bắt buộc | Không sửa tay (tự tính hoặc tự lấy) |
| Công ty | Hệ thống điền | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Không sửa tay |
| Nhân viên | Người dùng nhập | mặc định _default_employee_id | Luôn bắt buộc | Khóa khi Trạng thái khác Để Trình |
| Phòng ban | Tự tính | mặc định theo màn hình hoặc nút mở chứng từ; tự tính từ Nhân viên (có lưu) | - | Khóa khi không Người dùng hiện tại có thể chỉnh sửa các dòng chi phí |
| Quản lý | Tự tính | tự tính từ Nhân viên (có lưu) | - | Không sửa tay (tự tính hoặc tự lấy) |
| Danh mục | Tự tính | tự tính từ Các dòng Chi phí | - | Luôn sửa được |
| Tổng | Tự tính | tự tính (có lưu) | - | Không sửa tay (tự tính hoặc tự lấy) |
| Số tiền chưa thuế | Tự tính | tự tính (có lưu) | - | Không sửa tay (tự tính hoặc tự lấy) |
| Thuế | Tự tính | tự tính (có lưu) | - | Không sửa tay (tự tính hoặc tự lấy) |
| Số tiền còn lại | Tự tính | tự tính từ Tổng số tiền được duyệt, Số tiền thanh toán thêm, Số tiền công ty nhận lại từ nhân viên, Tổng số tiền được duyệt (có lưu) | - | Không sửa tay (tự tính hoặc tự lấy) |
| Tiền tệ | Tự tính | tự tính từ Tiền tệ công ty trên báo cáo (có lưu) | - | Không sửa tay (tự tính hoặc tự lấy) |
| Tiền tệ công ty trên báo cáo | Tự tính | tự tính từ Công ty, Expense workflow id (có lưu) | - | Không sửa tay (tự tính hoặc tự lấy) |
| Kiểm soát chi tiết theo các loại tiền khác nhau | Tự tính | tự tính | - | Luôn sửa được |
| Trạng thái thanh toán | Tự tính | tự tính từ Tổng số tiền được duyệt, Số tiền thanh toán thêm, Số tiền công ty nhận lại từ nhân viên, Tổng số tiền được duyệt (có lưu) | - | Không sửa tay (tự tính hoặc tự lấy) |
| Thanh toán bởi | Tự tính | tự tính từ Expense workflow id (có lưu) | - | Không sửa tay (tự tính hoặc tự lấy) |
| Sổ nhật ký | Người dùng nhập | mặc định _default_journal_id; tự điền lúc tạo mới | - | Khóa khi không Người dùng hiện tại có thể chỉnh sửa các dòng chi phí |
| Dòng phương thức thanh toán có thể chọn | Tự tính | tự tính từ Công ty | - | Luôn sửa được |
| Phương thức thanh toán | Tự tính | tự tính từ Dòng phương thức thanh toán có thể chọn (có lưu) | Khi Thanh toán bởi là Công ty | Khóa khi không Người dùng hiện tại có thể chỉnh sửa các dòng chi phí |
| Ngày vào sổ | Người dùng nhập | - | - | Khóa khi không Người dùng hiện tại có thể chỉnh sửa các dòng chi phí hoặc theo điều kiện trên màn hình |
| Bút toán | Hệ thống điền | - | - | Không sửa tay |
| Số lượng bút toán | Tự tính | tự tính từ Bút toán | - | Luôn sửa được |
| Nhật ký | Tự tính | tự tính từ Sổ nhật ký, Phương thức thanh toán, Thanh toán bởi, Sổ nhật ký (có lưu) | Khi Loại không thuộc [payment_requisition, vendor] | Khóa khi không Người dùng hiện tại có thể chỉnh sửa các dòng chi phí hoặc Trạng thái khác Để Trình |
| Có thể Reset | Tự tính | tự tính từ Nhân viên | - | Luôn sửa được |
| Có thể phê duyệt | Tự tính | tự tính từ Uid, Nhân viên | - | Luôn sửa được |
| Người dùng hiện tại có thể chỉnh sửa các dòng chi phí | Tự tính | tự tính từ Uid, Nhân viên, Quản lý, Trạng thái | - | Luôn sửa được |
| Đề nghị chuyến công tác | Người dùng nhập | - | - | Luôn sửa được |
| Phiếu thanh toán | Người dùng nhập | - | - | Luôn sửa được |
| SL phiếu thanh toán | Tự tính | tự tính từ Phiếu thanh toán | - | Luôn sửa được |
| Có hóa đơn | Tự tính | điền khi đổi Expense workflow id, Cho phép thanh toán trực tiếp công nợ phải trả; tự tính từ Expense workflow id (có lưu) | - | Khóa khi không Người dùng hiện tại có thể chỉnh sửa các dòng chi phí |
| Nhật ký hóa đơn nhà cung cấp | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Ẩn Thanh toán | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| SL tài liệu đính kèm | Tự tính | tự tính | - | Luôn sửa được |
| Mã | Người dùng nhập | mặc định / | - | Khóa khi luôn khóa trên một số màn hình |
| Người chịu trách nhiệm | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Ghi chú | Người dùng nhập | - | - | Khóa khi Trạng thái khác Để Trình |
| Đang hoạt động | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Đối tượng ghi nhận công nợ | Tự tính | tự tính từ Thanh toán bởi, Work Contact (có lưu) | - | Khóa khi Trạng thái thuộc [Đã vào sổ, Hoàn tất, Bị từ chối] hoặc không Hiển thị đối tượng ghi nhận công nợ ở trạng thái nháp hoặc Trạng thái khác Để Trình hoặc không Hiển thị đối tượng ghi nhận công nợ ở trạng thái nháp |
| Work Contact | Tự lấy | lấy từ Nhân viên | - | Luôn sửa được |
| Số đơn bán hàng | Tự tính | tự tính | - | Luôn sửa được |
| Đã bồi hoàn | Tự tính | tự tính từ Trạng thái | - | Luôn sửa được |
| Phiếu lương | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Phiếu lương | Tự tính | tự tính từ Phiếu lương | - | Luôn sửa được |
| Tổng số tiền được duyệt | Tự tính | tự tính (có lưu) | - | Không sửa tay (tự tính hoặc tự lấy) |
| Tự động điền | Người dùng nhập | điền khi đổi Tự động điền | - | Luôn sửa được |
| Dòng công nợ có sẵn | Tự tính | tự tính từ Partner id, Công ty, Các dòng Chi phí, Partner id | - | Luôn sửa được |
| Chi tiết tạm ứng | Người dùng nhập | điền khi đổi Tự động điền tạm ứng | - | Khóa khi không Người dùng hiện tại có thể chỉnh sửa các dòng chi phí |
| Tự động điền tạm ứng | Người dùng nhập | điền khi đổi Tự động điền tạm ứng | - | Luôn sửa được |
| Chi tiết tạm ứng có sẵn | Tự tính | tự tính từ Nhân viên, Expense workflow id, Tiền tệ, Công ty | - | Luôn sửa được |
| Loại | Tự lấy | lấy từ chứng từ liên quan | - | Luôn sửa được |
| Số dư | Tự tính | tự tính từ Expense workflow id, Chi tiết tạm ứng, Tổng số tiền được duyệt (có lưu) | - | Luôn sửa được |
| Số dư (hiển thị) | Tự tính | tự tính từ Expense workflow id, Chi tiết tạm ứng, Tổng số tiền được duyệt (có lưu) | - | Luôn sửa được |
| Số dư (II - I) | Tự tính | tự tính từ Expense workflow id, Chi tiết tạm ứng, Tổng số tiền được duyệt (có lưu) | - | Luôn sửa được |
| Số tiền công ty nhận lại từ nhân viên | Người dùng nhập | - | - | Khóa khi Loại khác reimbursement hoặc Số dư < 0 hoặc Trạng thái khác Để Trình |
| Số tiền thanh toán thêm | Tự tính | tự tính từ Số dư, Expense workflow id, Số dư, Expense workflow id (có lưu) | - | Luôn sửa được |
| Số tiền chuyển sang kỳ sau | Tự tính | tự tính từ Số dư, Số tiền công ty nhận lại từ nhân viên, Expense workflow id (có lưu) | - | Luôn sửa được |
| Đối soát tạm ứng nhân viên | Người dùng nhập | - | - | Luôn sửa được |
| Tài liệu chính | Tự tính | tự tính | - | Luôn sửa được |
| Tài liệu đính kèm bổ sung | Tự tính | tự tính | - | Luôn sửa được |
| PHÂN BỔ NGUỒN VỐN | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Tự động điền | Người dùng nhập | điền khi đổi Tự động điền | - | Luôn sửa được |
| Dòng mua có sẵn | Tự tính | tự tính từ Partner id, Expense workflow id, Tiền tệ, Công ty | - | Luôn sửa được |
| Có nhiều đối tác | Tự tính | tự tính | - | Luôn sửa được |
| Là chi phí trùng lặp | Tự tính | tự tính | - | Luôn sửa được |
| Dự án | Tự tính | tự tính từ Expense workflow id (có lưu) | - | Khóa khi luôn khóa trên một số màn hình |
| Thanh toán qua TK phải trả (331) | Tự tính | tự tính từ Có hóa đơn, Có hóa đơn | - | Khóa khi Trạng thái thuộc [Đã vào sổ, Hoàn tất] |
| SL đơn hàng | Tự tính | tự tính | - | Luôn sửa được |
| SL Hợp đồng nhà thầu phụ | Tự tính | tự tính | - | Luôn sửa được |
| SL bút toán tổng hợp | Tự tính | tự tính | - | Luôn sửa được |
| SL hóa đơn | Tự tính | tự tính | - | Luôn sửa được |
| SL Hóa đơn khách hàng | Tự tính | tự tính | - | Luôn sửa được |
| SL Định khoản | Tự tính | tự tính | - | Luôn sửa được |
| Số lượng bút toán | Tự tính | tự tính | - | Luôn sửa được |
| Phương thức đề nghị | Tự lấy | lấy từ chứng từ liên quan | - | Luôn sửa được |
| Tạm ứng lớn hơn số tiền đã chi | Tự tính | tự tính từ Expense workflow id, Chi tiết tạm ứng, Tổng (có lưu) | - | Luôn sửa được |
| Tự động điền tạm ứng | Người dùng nhập | điền khi đổi Tự động điền tạm ứng | - | Luôn sửa được |
| Items Union | Tự tính | tự tính từ Nhân viên, Expense workflow id, Tiền tệ, Công ty | - | Luôn sửa được |
| Outstanding Items by Assigned Projects | Tự lấy | lấy từ chứng từ liên quan | - | Luôn sửa được |
| Widget Công nợ Có/Nợ chưa đối soát | Tự tính | tự tính | - | Luôn sửa được |
| Có các khoản cấn trừ | Tự tính | tự tính | - | Luôn sửa được |
| Chi tiết thanh toán | Tự tính | tự tính từ Tổng số tiền được duyệt, Tổng số tiền được duyệt | - | Luôn sửa được |
| Tự động điền dữ liệu từ đơn mua hàng | Người dùng nhập | điền khi đổi Tự động điền dữ liệu từ đơn mua hàng | - | Luôn sửa được |
| PR PO Union | Tự tính | tự tính từ Partner id, Expense workflow id, Tiền tệ, Công ty | - | Luôn sửa được |
| SL Hợp đồng | Tự tính | tự tính | - | Luôn sửa được |
| Đã tạo UNC chưa ? | Người dùng nhập | - | - | Luôn sửa được |
| Kế toán thanh toán | Tự lấy | lấy từ chứng từ liên quan | - | Luôn sửa được |
| Giải ngân | Người dùng nhập | - | - | Luôn sửa được |
| Loan Disbursement Count | Tự tính | tự tính từ Giải ngân | - | Luôn sửa được |
| SL Yêu cầu mua hàng | Tự tính | tự tính | - | Luôn sửa được |
| SL Dự toán chi phí - PAKD | Tự tính | tự tính | - | Luôn sửa được |
| SL Mục chi phí | Tự tính | tự tính | - | Luôn sửa được |
| Không nằm trong kế hoạch | Người dùng nhập | - | - | Khóa khi Trạng thái khác Để Trình |
| Phương án kinh doanh Miền | Tự tính | tự tính từ Chi tiết tạm ứng | - | Luôn sửa được |
| Mục chi phí miền | Tự tính | tự tính từ Chi tiết tạm ứng | - | Luôn sửa được |
| Tạm ứng đầu kì? | Người dùng nhập | mặc định False | - | Khóa khi Trạng thái khác Để Trình |
| Tham chiếu thanh toán | Tự tính | tự tính từ Phiếu thanh toán | - | Luôn sửa được |
| Lastest Payment Date | Tự tính | tự tính | - | Luôn sửa được |
| Số tiền đã chi | Tự tính | tự tính từ Tiền tệ, Công ty, Expense workflow id, Số dư | - | Luôn sửa được |
| Cho phép thanh toán trực tiếp công nợ phải trả | Tự lấy | lấy từ chứng từ liên quan | - | Luôn sửa được |
| Là hỗ trợ tài chính | Tự lấy | lấy từ chứng từ liên quan | - | Luôn sửa được |
| Cho phép thanh toán giữ lại bảo hành | Tự lấy | lấy từ chứng từ liên quan | - | Luôn sửa được |
| Cho phép thu hồi hỗ trợ tài chính | Tự lấy | lấy từ chứng từ liên quan | - | Luôn sửa được |
| Số tiền giữ lại bảo hành | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Số tiền thu hồi hỗ trợ tài chính | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| HẠNG MỤC BÚT TOÁN | Tự tính | tự tính | - | Luôn sửa được |
| Cho phép thay đổi đối tượng ghi nhận công nợ | Tự lấy | lấy từ chứng từ liên quan | - | Luôn sửa được |
| Hiển thị đối tượng ghi nhận công nợ ở trạng thái nháp | Tự lấy | lấy từ chứng từ liên quan | - | Luôn sửa được |
| Miền đối tượng ghi nhận công nợ | Tự lấy | lấy từ chứng từ liên quan | - | Luôn sửa được |
| Số tiền hoàn ứng | Người dùng nhập | - | - | Khóa khi Loại khác reimbursement hoặc Trạng thái khác Để Trình |
| Tổng chi phí hoạt động | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Tổng chi phí phụ trợ xây dựng | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Tổng tiền đã thanh toán | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Tổng tiền còn lại | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Chi phí phụ trợ | Người dùng nhập | điền khi đổi Tự động điền | - | Luôn sửa được |
| Tổng tiền tạm ứng | Tự tính | tự tính | - | Luôn sửa được |
| Hiển thị cảnh báo trùng số hóa đơn | Tự tính | tự tính | - | Luôn sửa được |
| Bị trùng số hóa đơn | Tự tính | tự tính | - | Luôn sửa được |
| Bị trùng số hóa đơn với thanh toán | Tự tính | tự tính | - | Luôn sửa được |
| Bị trùng số hóa đơn với hóa đơn mua hàng | Tự tính | tự tính | - | Luôn sửa được |
| Bỏ qua trùng số hóa đơn | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Hạn thanh toán theo hợp đồng | Người dùng nhập | - | - | Khóa khi Trạng thái khác Để Trình |
| Gói thầu | Người dùng nhập | - | - | Khóa khi Trạng thái khác Để Trình |
| Workflow Config Type | Tự lấy | lấy từ chứng từ liên quan | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Trạng thái:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Để Trình | Chứng từ đang trong quá trình soạn thảo. |
| Đã Trình | Chứng từ đã được gửi đến cấp quản lý. |
| Đã phê duyệt | - |
| Đã vào sổ | Chứng từ đã được ghi nhận vào sổ cái. |
| Hoàn tất | Chứng từ đã được thanh toán hoặc xử lý hoàn tất. |
| Bị từ chối | Chứng từ bị từ chối bởi cấp quản lý. |

Giá trị của Thanh toán bởi:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Nhân viên | - |
| Công ty | - |

## Giá trị tự động điền

Lúc tạo mới:
- Trạng thái: mặc định Để Trình; tự tính từ Bút toán, Trạng thái thanh toán, Trạng thái phê duyệt, Số tiền còn lại (có lưu)
- Công ty: mặc định tính lúc tạo mới [Code]
- Nhân viên: mặc định _default_employee_id
- Sổ nhật ký: mặc định _default_journal_id; tự điền lúc tạo mới
- Nhật ký hóa đơn nhà cung cấp: mặc định tính lúc tạo mới [Code]
- Mã: mặc định /
- Đang hoạt động: mặc định True
- Tạm ứng đầu kì?: mặc định False
- Bỏ qua trùng số hóa đơn: mặc định False
- Phòng ban: mặc định theo màn hình hoặc nút mở chứng từ; tự tính từ Nhân viên (có lưu)

Khi chọn hoặc đổi trường trên form:
- Khi đổi Tự động điền tạm ứng: hệ thống điền Chi tiết tạm ứng
- Khi đổi Tự động điền: hệ thống điền Chi phí phụ trợ, Các dòng Chi phí
- Khi đổi Tự động điền dữ liệu từ đơn mua hàng: hệ thống điền Các dòng Chi phí
- Khi đổi Expense workflow id, Cho phép thanh toán trực tiếp công nợ phải trả: hệ thống điền Có hóa đơn

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Trạng thái, Phòng ban, Có hóa đơn, Quản lý, Tổng, Số tiền chưa thuế, Thuế, Số tiền còn lại, Tiền tệ, Tiền tệ công ty trên báo cáo, Trạng thái thanh toán, Thanh toán bởi, Phương thức thanh toán, Tệp đính kèm chính, Nhật ký, Ẩn Thanh toán, Đối tượng ghi nhận công nợ, Phiếu lương, Tổng số tiền được duyệt, Số dư, Số dư (hiển thị), Số dư (II - I), Số tiền thanh toán thêm, Số tiền chuyển sang kỳ sau, Dự án, Tạm ứng lớn hơn số tiền đã chi, Số tiền giữ lại bảo hành, Số tiền thu hồi hỗ trợ tài chính, Tổng chi phí hoạt động, Tổng chi phí phụ trợ xây dựng, Tổng tiền đã thanh toán, Tổng tiền còn lại

Khi bấm nút:
- Outstanding Bills: ghi Các dòng Chi phí

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Submit to Manager | ẩn khi Trạng thái khác Để Trình | - | Chuẩn bị ghi đè | có |
| Approve | ẩn khi không Có thể phê duyệt hoặc Trạng thái khác Đã Trình | - | Chuẩn Odoo | chưa lập |
| Post Journal Entries | ẩn khi Trạng thái khác Đã phê duyệt | account invoice | Chuẩn bị ghi đè | chưa lập |
| Register Payment | ẩn khi Thanh toán bởi là Công ty hoặc Trạng thái không thuộc (Đã vào sổ, Hoàn tất) hoặc Trạng thái thanh toán thuộc (paid, in_payment) | account invoice | Chuẩn bị ghi đè | có |
| Refuse | ẩn khi Trạng thái không thuộc (Đã Trình, Đã phê duyệt) | Team Approver | Chuẩn Odoo | chưa lập |
| Reset to Draft | ẩn khi không Có thể Reset hoặc Trạng thái không thuộc (Đã Trình, Bị từ chối, Đã phê duyệt) | - | Chuẩn Odoo | chưa lập |
| Reset to Draft | ẩn khi Trạng thái khác Đã vào sổ | account readonly, account invoice | Chuẩn Odoo | chưa lập |
| action_open_account_moves | ẩn khi Trạng thái không thuộc [Đã vào sổ, Hoàn tất] hoặc Số lượng bút toán là 0 | account invoice | Chuẩn Odoo | chưa lập |
| action_open_expense_view | ẩn khi Số lượng chi phí là 0 | - | Chuẩn Odoo | chưa lập |
| action_get_attachment_view | ẩn khi theo điều kiện trên màn hình | - | - | có |
| Cancel | ẩn khi Trạng thái không thuộc (Đã vào sổ, Hoàn tất) | Show Full Accounting Features | Tùy chỉnh Xboss | chưa lập |
| action_open_account_moves_custom | ẩn khi Số lượng bút toán là 0 | account invoice | Tùy chỉnh Xboss | chưa lập |
| Post Journal Entries | ẩn khi Trạng thái khác Đã phê duyệt | account invoice | Tùy chỉnh Xboss | có |
| Documents | ẩn khi SL tài liệu đính kèm là 0 | - | Tùy chỉnh Xboss | chưa lập |
| action_view_payments | ẩn khi SL phiếu thanh toán là 0 | account readonly, Show Full Accounting Features | Tùy chỉnh Xboss | chưa lập |
| update_analytic_distribution | ẩn khi Trạng thái khác Để Trình | analytic accounting | Tùy chỉnh Xboss | có |
| action_open_sale_orders | ẩn khi  Số đơn bán hàng là 0 | - | Chuẩn Odoo | chưa lập |
| Register Advance Payment | ẩn khi Trạng thái khác Đã vào sổ hoặc Ẩn Thanh toán | account invoice | Tùy chỉnh Xboss | có |
| action_view_payslips | ẩn khi Phiếu lương là 0 | hr payroll user | Tùy chỉnh Xboss | chưa lập |
| View Duplicate | luôn hiện | - | Tùy chỉnh Xboss | chưa lập |
| action_open_vendor_bills_required_documents | ẩn khi Số lượng bút toán là 0 hoặc Loại khác vendor | account invoice | Tùy chỉnh Xboss | có |
| action_open_purchase_order | ẩn khi SL đơn hàng là 0 | - | Tùy chỉnh Xboss | chưa lập |
| action_open_subcontractor_contract | ẩn khi SL Hợp đồng nhà thầu phụ là 0 | - | Tùy chỉnh Xboss | chưa lập |
| action_open_vendor_bills | ẩn khi SL hóa đơn là 0 | - | Tùy chỉnh Xboss | chưa lập |
| action_open_customer_invoices | ẩn khi SL Hóa đơn khách hàng là 0 | - | Tùy chỉnh Xboss | có |
| action_open_journal_items | ẩn khi SL Định khoản là 0 | Show Full Accounting Features | Tùy chỉnh Xboss | chưa lập |
| action_open_misc_entries | ẩn khi SL bút toán tổng hợp là 0 | - | Tùy chỉnh Xboss | có |
| unlink | luôn hiện | - | Tùy chỉnh Xboss | chưa lập |
| Adjust Approved Amount | ẩn khi theo điều kiện trên màn hình | approval adjust amount | - | có |
| Allocate Payments | ẩn khi theo điều kiện trên màn hình | approval allocation payments | - | có |
| Create Payment | ẩn khi theo điều kiện trên màn hình | account invoice, account readonly | - | có |
| Create Payment | ẩn khi theo điều kiện trên màn hình | - | - | có |
| Export List Attachment Files | luôn hiện | - | - | có |
| Download ZIP File | luôn hiện | - | - | có |
| action_open_employee_advance_reconcile | ẩn khi không Đối soát tạm ứng nhân viên | - | Tùy chỉnh Xboss | chưa lập |
| Outstanding Bills | luôn hiện | - | Tùy chỉnh Xboss | chưa lập |
| action_view_project_analytics | luôn hiện | - | Tùy chỉnh Xboss | chưa lập |
| Reconcile | ẩn khi theo điều kiện trên màn hình | - | - | có |
| Remove | ẩn khi theo điều kiện trên màn hình | - | - | có |
| Reconcile | ẩn khi theo điều kiện trên màn hình | - | Tùy chỉnh Xboss | chưa lập |
| action_open_blanket_order | ẩn khi SL Hợp đồng là 0 | - | Tùy chỉnh Xboss | chưa lập |
| action_view_loan_disbursements | ẩn khi Loan Disbursement Count là 0 | loan user | Tùy chỉnh Xboss | chưa lập |
| Create Disbursement | ẩn khi theo điều kiện trên màn hình | loan user | - | có |
| Add Disbursement | ẩn khi theo điều kiện trên màn hình | loan user | - | có |
| action_open_material_purchase_requisition | ẩn khi SL Yêu cầu mua hàng là 0 | - | Tùy chỉnh Xboss | chưa lập |
| action_open_job_cost_sheet | ẩn khi SL Dự toán chi phí - PAKD là 0 | - | Tùy chỉnh Xboss | chưa lập |
| action_open_job_cost_lines | ẩn khi SL Mục chi phí là 0 | - | Tùy chỉnh Xboss | chưa lập |
| one of those expenses | ẩn khi theo điều kiện trên màn hình | - | Tùy chỉnh Xboss | chưa lập |
| one of those bills | ẩn khi theo điều kiện trên màn hình | - | Tùy chỉnh Xboss | chưa lập |
| one of those payments | ẩn khi theo điều kiện trên màn hình | - | Tùy chỉnh Xboss | chưa lập |
| Get Bills | ẩn khi Loại khác reimbursement hoặc Trạng thái khác Để Trình | - | Tùy chỉnh Xboss | chưa lập |

#### Submit to Manager
- Kích hoạt: nút Submit to Manager trên Báo cáo chi phí
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái khác Để Trình.
- Các bước xử lý:
  1. Kiểm tra các dòng chi phí không được bao gồm cả loại Thanh toán trong phiếu lương và Loại thông thường. Nếu vi phạm, hệ thống báo "Expense Sheet cannot include both Reimbursed in Payslip and Normally"
  2. Kiểm tra tổng số tiền tạm ứng có lớn hơn tổng số tiền mua hàng hay không (áp dụng cho loại quy trình là Vendor và không cho phép vượt quá số tiền gốc). Nếu vi phạm, hệ thống báo "The total advance amount (%) cannot be greater than the purchase amount (%)."
  3. Kiểm tra tổng số tiền tạm ứng có lớn hơn tổng số tiền đơn hàng khung hay không (áp dụng cho loại quy trình là Vendor và không cho phép vượt quá số tiền gốc). Nếu vi phạm, hệ thống báo "The total advance amount (%) cannot be greater than the blanket order amount (%)."
  4. Kiểm tra các liên kết tạm ứng và kiểm tra các dòng tạm ứng đã bị hủy. Nếu có dòng tạm ứng bị hủy, hệ thống báo "The advance has been cancelled: %s"
  5. Kiểm tra các liên kết tạm ứng hợp lệ. Nếu không hợp lệ, hệ thống báo "Invalid advances due to missing links, please check again."
  6. Kiểm tra phân bổ phân tích cho các dòng chi phí thuộc loại quy trình thanh toán hoặc hoàn tiền.
  7. Kiểm tra số tiền thuế và đơn giá:
    - Nếu có số tiền thuế nhưng không chọn loại thuế, hệ thống báo "You entered a tax amount but did not select a tax. Please select a tax before continuing."
    - Nếu không cho phép đơn giá bằng 0 nhưng có số tiền hoặc tổng tiền mà không nhập đơn giá, hệ thống báo "You entered an amount but did not enter the unit price. Please enter the unit price before continuing."
  8. Kiểm tra tính duy nhất của tham chiếu hóa đơn trong năm tài chính hiện tại. Nếu trùng lặp, hệ thống báo "The Bill Reference must be unique within the current fiscal year. Please verify it before posting."
  9. Thực hiện các bước xử lý chuẩn của hệ thống.
  10. Thực hiện xử lý gửi (submit) báo cáo chi phí.
  11. Đối với các dòng chi phí cho phép thanh toán trực tiếp, hệ thống xóa các loại thuế hiện có.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: Trạng thái báo cáo chi phí chuyển sang Đã Trình; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Cập nhật phân bổ phân tích trên Báo cáo chi phí
- Ai được chạy: analytic accounting. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái khác Để Trình.
- Các bước xử lý:
  1. Hệ thống kiểm tra trường phân bổ phân tích của báo cáo.
  2. Nếu trường phân bổ phân tích của báo cáo không có giá trị, hệ thống bỏ qua.
  3. Nếu báo cáo có các dòng chi phí, hệ thống gán giá trị phân bổ phân tích của báo cáo cho từng dòng chi phí.
  4. Hệ thống thực hiện tính toán lại phân bổ phân tích cho các dòng chi phí.
- Dữ liệu tự lấy: phân bổ phân tích lấy từ báo cáo
- Kết quả: phân bổ phân tích của các dòng chi phí thay đổi; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Post Journal Entries
- Kích hoạt: nút Post Journal Entries trên Báo cáo chi phí
- Ai được chạy: account invoice. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái Đã phê duyệt. Thiếu thì hệ thống báo "You can only generate accounting entry for approved expense(s)."
- Các bước xử lý:
  1. Kiểm tra các báo cáo chi phí có trạng thái khác Đã phê duyệt và báo lỗi.
  2. Kiểm tra việc chọn sổ nhật ký và báo lỗi nếu chưa chọn.
  3. Kiểm tra các dòng chi tiêu có đánh dấu Có hóa đơn nhưng chưa nhập Ngày kế toán và báo lỗi "Some expenses have not had their 'Accounting Date' entered. Please enter 'Accounting Date' for all expenditures before post reporting!"
  4. Thực hiện tạo bút toán kế toán cho báo cáo chi phí.
  5. Đối với các báo cáo chi phí có đánh dấu Có hóa đơn, hệ thống nhóm các dòng chi tiêu dựa trên các tiêu chí tương đồng để xử lý.
  6. Nếu sổ nhật ký thuộc loại Tổng hợp, hệ thống tạo bút toán khác.
  7. Nếu báo cáo chi phí có cấu hình tự động vào sổ, hệ thống thực hiện vào sổ bút toán.
  8. Đối với các báo cáo chi phí có dòng tạm ứng, hệ thống thực hiện đối chiếu các dòng tạm ứng dựa trên thứ tự sắp xếp.
- Dữ liệu tự lấy: -
- Kết quả: Trạng thái báo cáo chuyển thành Đã vào sổ; sinh bút toán kế toán; bút toán Nợ/Có theo cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Register Payment
- Kích hoạt: nút Register Payment trên Báo cáo chi phí
- Ai được chạy: nhóm quyền account invoice. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Thanh toán bởi là Công ty hoặc Trạng thái không thuộc (Đã vào sổ, Hoàn tất) hoặc Trạng thái thanh toán thuộc (paid, in_payment)
- Các bước xử lý:
  1. Kiểm tra nếu báo cáo chi phí chưa ở trạng thái Đã phê duyệt, hệ thống tự động thực hiện phê duyệt báo cáo chi phí.
  2. Xác định các bút toán liên quan từ các dòng chi phí đã được phê duyệt hoặc từ các dòng chi phí có liên quan đến báo cáo thanh toán.
  3. Nếu có các bút toán này, hệ thống mở trình duyệt thanh toán cho các bút toán với số tiền mặc định là số tiền đã phê duyệt và tài khoản ngân hàng mặc định (nếu chỉ có duy nhất một tài khoản).
  4. Nếu không có bút toán nào, hệ thống thực hiện tạo bút toán cho báo cáo chi phí.
  5. Nếu báo cáo chi phí có các dòng ứng trước, hệ thống thực hiện đối chiếu ứng trước cho nhân viên.
  6. Nếu có yêu cầu thanh toán ứng trước trong ngữ cảnh, hệ thống lọc các dòng có loại tài khoản là nợ phải trả, số dư còn lại khác 0 và trạng thái bút toán là Đã vào sổ để thực hiện thanh toán.
- Dữ liệu tự lấy: số tiền mặc định lấy từ số tiền đã phê duyệt; tài khoản ngân hàng mặc định lấy từ tài khoản ngân hàng của bút toán (nếu chỉ có duy nhất một tài khoản)
- Kết quả: sinh chứng từ ở trạng thái Đã vào sổ; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Xem các chứng từ yêu cầu kèm theo trên Báo cáo chi phí
- Ai được chạy: account invoice. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Số lượng bút toán là 0 hoặc Loại khác vendor.
- Các bước xử lý:
  1. Hệ thống kiểm tra trường các chứng từ yêu cầu kèm theo.
  2. Hệ thống lọc các chứng từ có mô hình tham chiếu là loại chứng từ kế toán.
  3. Hệ thống lấy danh sách ID của các chứng từ này.
  4. Hệ thống mở cửa sổ hiển thị danh sách các chứng từ đã lọc.
- Dữ liệu tự lấy: các chứng từ yêu cầu kèm theo lấy từ trường các chứng từ yêu cầu kèm theo
- Kết quả: mở cửa sổ danh sách chứng từ; không sinh chứng từ mới; không có bút toán
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Mở bút toán tổng hợp trên Báo cáo chi phí
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: SL bút toán tổng hợp là 0
- Các bước xử lý:
  1. Hệ thống xác định danh sách bút toán từ các dòng chi phí và các dòng chi phí bổ sung.
  2. Hệ thống lọc các bút toán có loại là bút toán tổng hợp.
  3. Hệ thống lấy thêm các bút toán từ tài liệu yêu cầu xây dựng.
  4. Hệ thống loại bỏ các bút toán thuộc loại hóa đơn đầu vào, hoàn tiền đầu vào, hóa đơn đầu ra và hoàn tiền đầu ra.
  5. Hệ thống hiển thị cửa sổ danh sách các bút toán tổng hợp đã lọc.
- Dữ liệu tự lấy: không có
- Kết quả: hiển thị danh sách bút toán; không có chứng từ nào được sinh mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Xem hóa đơn khách hàng trên Báo cáo chi phí
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: SL Hóa đơn khách hàng là 0
- Các bước xử lý:
  1. Hệ thống lấy danh sách các bút toán từ các dòng chi phí và các dòng chi phí APR
  2. Hệ thống lọc ra các bút toán có loại là hóa đơn khách hàng (out_invoice) hoặc hoàn tiền khách hàng (out_refund)
  3. Hệ thống lấy thêm các bút toán từ các chứng từ IPC xây dựng dựa trên tham chiếu từ chứng từ yêu cầu
  4. Hệ thống gộp tất cả các hóa đơn khách hàng và hoàn tiền khách hàng tìm được
  5. Hệ thống mở cửa sổ hiển thị danh sách các hóa đơn khách hàng này
- Dữ liệu tự lấy: danh sách hóa đơn khách hàng lấy từ các dòng chi phí và chứng từ IPC liên quan
- Kết quả: mở cửa sổ danh sách hóa đơn khách hàng; chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Register Advance Payment
- Kích hoạt: nút Register Advance Payment trên Báo cáo chi phí / khi lưu
- Ai được chạy: account invoice. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái khác Đã vào sổ hoặc Ẩn Thanh toán.
- Các bước xử lý:
  1. Kiểm tra quyền phê duyệt và phân bổ phân tích.
  2. Kiểm tra các dòng chi phí trùng lặp. Nếu có trùng lặp, hệ thống hiển thị cửa sổ hành động cho các dòng trùng lặp.
  3. Thực hiện phê duyệt báo cáo chi phí.
  4. Kiểm tra quyền tạo bút toán và thực hiện tạo bút toán tùy chỉnh.
  5. Nếu có các dòng ứng trước, thực hiện đối soát ứng trước của nhân viên.
  6. Xác định các bút toán từ các dòng chi phí. Nếu có bút toán, mở cửa sổ đăng ký thanh toán ứng trước với số tiền mặc định là số tiền đã phê duyệt và ngân hàng mặc định là ngân hàng của đối tác.
  7. Nếu không có bút toán, thực hiện tạo bút toán tùy chỉnh.
  8. Nếu có yêu cầu tự động tạo thanh toán ứng trước, hệ thống lọc các dòng có trạng thái Đã đăng ký, loại tài khoản là nợ phải trả và còn số dư, sau đó tạo và thực hiện tạo bút toán thanh toán ứng trước.
- Dữ liệu tự lấy: số tiền lấy từ số tiền đã phê duyệt; ngân hàng lấy từ ngân hàng của đối tác
- Kết quả: sinh chứng từ ở trạng thái Đã Trình; bút toán Nợ/Có theo cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được
- Ví dụ (số liệu minh họa): Báo cáo chi phí có số tiền 15 -> Hệ thống thực hiện các bước phê duyệt, tạo bút toán và mở cửa sổ đăng ký thanh toán ứng trước.

Các nút dưới đây chưa lập phiếu (vượt giới hạn số phiếu của lần chạy): Approve, Cancel, Documents, Get Bills, Outstanding Bills, Post Journal Entries, Reconcile, Refuse, Reset to Draft, View Duplicate, action_open_account_moves, action_open_account_moves_custom, action_open_blanket_order, action_open_employee_advance_reconcile, action_open_expense_view, action_open_job_cost_lines, action_open_job_cost_sheet, action_open_journal_items, action_open_material_purchase_requisition, action_open_purchase_order, action_open_sale_orders, action_open_subcontractor_contract, action_open_vendor_bills, action_view_loan_disbursements, action_view_payments, action_view_payslips, action_view_project_analytics, one of those bills, one of those expenses, one of those payments, unlink.

## Công thức tính

không có

## Wizard

Cửa sổ Ghi nhận Thanh toán Tạm ứng được mở từ nút Create Advance Journal Entries. Người dùng cần chọn bản ghi trước khi thực hiện.

Các trường nhập và mặc định:
* Ngày thanh toán: Luôn bắt buộc, mặc định là ngày hiện tại.
* Nhân viên: Luôn bắt buộc, tự tính từ Sổ nhật ký (có lưu).
* Tổng tiền: Tự tính từ Số tiền phải trả (tiền tệ theo công ty), Số tiền phải trả (ngoại tệ), Tiền tệ gốc, Công ty (có lưu).
* Ghi nhớ: Tự tính từ Phát sinh kế toán (có lưu).
* Tiền tệ: Tự tính từ Sổ nhật ký (có luy).
* Sổ nhật ký: Luôn bắt buộc trên màn hình, tự tính từ Công ty (có lưu).
* Tiền tệ công ty: Lấy từ Công ty.
* Phát sinh kế toán: Tự điền lúc tạo mới.
* Kiểu thanh toán: Tự tính từ Phát sinh kế toán (có lưu).
* Công ty: Tự tính từ Phát sinh kế toán (có lưu).
* Khách hàng/Nhà cung cấp: Tự tính từ Phát sinh kế toán (có lưu).
* Số tiền phải trả (tiền tệ theo công ty): Tự tính từ Phát sinh kế toán (có luy).
* Số tiền phải trả (ngoại tệ): Tự tính từ Phát sinh kế toán (có luy).
* Tiền tệ gốc: Tự tính từ Phát sinh kế toán (có luy).
* Phải thu / phải trả: Tự tính từ Phát sinh kế toán (có luy).
* Thanh toán chênh lệch: Tự tính từ Tổng tiền.
* Xử lý thanh toán chênh lệch: Mặc định Để ở trạng thái mở.
* TK chênh lệch: Bắt buộc khi Xử lý thanh toán chênh lệch là Đánh dấu là thanh toán hết.
* Tiêu đề phát sinh: Bắt buộc khi Xử lý thanh toán chênh lệch là Đánh dấu là thanh toán hết, mặc định Write-Off.
* Kê khai chi phí: Chưa xác định [?].
* Is Multiple Vendors: Tự tính từ Kê khai chi phí.

Kết quả:
Nút Create Advance Journal Entries cập nhật trường Khách hàng/Nhà cung cấp và Tổng tiền.

Hệ thống cho phép hủy thao tác. Giới hạn số bản ghi khi xử lý hàng loạt chưa xác định [?].

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Tổng, Trạng thái | "The total payment request amount must be greater than zero. Please check again." | [?] |
| Lưu | "You cannot delete the expense '%s' which has been posted once entry '%s'!" | [?] |
| Lưu thay đổi Các dòng Chi phí | "Expense report must have at least one expense" | [?] |
| Lưu thay đổi Tổng số tiền được duyệt, Trạng thái | "The total approved amount must be greater than zero. Please check again." | [?] |
| Lưu thay đổi Expense workflow id, Chi tiết tạm ứng, Các dòng Chi phí | "The total paid amount cannot exceed the total advance amount." | [?] |
| Lưu thay đổi Mã | "The code '%s' already exists in the system. Please check again." | [?] |
| Lưu thay đổi Mã | "The code '%s' already exists in Advance. Please check again." | [?] |
| Lưu | "You cannot delete this document because a document number has already been generated. Please archive it instead of deleting." | [?] |
| Bấm nút Submit to Manager | "Expense Sheet cannot include both Reimbursed in Payslip and Normally" | [?] |
| Bấm nút Submit to Manager | "You entered a tax amount but did not select a tax. Please select a tax before continuing." | [?] |
| Bấm nút Submit to Manager | "You entered an amount but did not enter the unit price. Please enter the unit price before continuing." | [?] |
| Bấm nút Submit to Manager | "The Bill Reference must be unique within the current fiscal year. Please verify it before posting." | [?] |
| Bấm nút Outstanding Bills | "You must select a partner before you can use 'Get Outstanding Bills' ! Or you must select one buy one bill." | [?] |
| Bấm nút Outstanding Bills | "You must select a company before you can use 'Get Outstanding Bills' !" | [?] |
| Lưu thay đổi Các dòng Chi phí | "All expenses in an expense report must have the same "paid by" criteria." | [?] |
| Lưu thay đổi Các dòng Chi phí, Nhân viên | "You cannot add expenses of another employee." | [?] |
| Lưu thay đổi Các dòng Chi phí, Công ty | "An expense report must contain only lines from the same company." | [?] |
| Lưu | "You cannot delete a posted or paid expense." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "The journal must be set on posted expense" | [?] |

## Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Tổng hợp Kê khai chi phí | Đã Trình, Đã phê duyệt, Đã vào sổ, Hoàn tất, Bị từ chối | Khóa khi không Người dùng hiện tại có thể chỉnh sửa các dòng chi phí hoặc luôn khóa trên một số màn hình |
| Các dòng Chi phí | Đã Trình, Đã phê duyệt, Đã vào sổ, Hoàn tất, Bị từ chối | Khóa khi không Người dùng hiện tại có thể chỉnh sửa các dòng chi phí hoặc theo điều kiện trên màn hình |
| Trạng thái | - | Không sửa tay (tự tính hoặc tự lấy) |
| Công ty | - | Không sửa tay |
| Nhân viên | Đã Trình, Đã phê duyệt, Đã vào sổ, Hoàn tất, Bị từ chối | Khóa khi Trạng thái khác Để Trình |
| Phòng ban | Đã Trình, Đã phê duyệt, Đã vào sổ, Hoàn tất, Bị từ chối | Khóa khi không Người dùng hiện tại có thể chỉnh sửa các dòng chi phí |
| Quản lý | - | Không sửa tay (tự tính hoặc tự lấy) |
| Tổng | - | Không sửa tay (tự tính hoặc tự lấy) |
| Số tiền chưa thuế | - | Không sửa tay (tự tính hoặc tự lấy) |
| Thuế | - | Không sửa tay (tự tính hoặc tự lấy) |
| Số tiền còn lại | - | Không sửa tay (tự tính hoặc tự lấy) |
| Tiền tệ | - | Không sửa tay (tự tính hoặc tự lấy) |
| Tiền tệ công ty trên báo cáo | - | Không sửa tay (tự tính hoặc tự lấy) |
| Trạng thái thanh toán | - | Không sửa tay (tự tính hoặc tự lấy) |
| Thanh toán bởi | - | Không sửa tay (tự tính hoặc tự lấy) |
| Sổ nhật ký | Đã Trình, Đã phê duyệt, Đã vào sổ, Hoàn tất, Bị từ chối | Khóa khi không Người dùng hiện tại có thể chỉnh sửa các dòng chi phí |
| Phương thức thanh toán | Đã Trình, Đã phê duyệt, Đã vào sổ, Hoàn tất, Bị từ chối | Khóa khi không Người dùng hiện tại có thể chỉnh sửa các dòng chi phí |
| Ngày vào sổ | Đã Trình, Đã phê duyệt, Đã vào sổ, Hoàn tất, Bị từ chối | Khóa khi không Người dùng hiện tại có thể chỉnh sửa các dòng chi phí hoặc theo điều kiện trên màn hình |
| Bút toán | - | Không sửa tay |
| Nhật ký | Đã Trình, Đã phê duyệt, Đã vào sổ, Hoàn tất, Bị từ chối | Khóa khi không Người dùng hiện tại có thể chỉnh sửa các dòng chi phí hoặc Trạng thái khác Để Trình |
| Có hóa đơn | Đã Trình, Đã phê duyệt, Đã vào sổ, Hoàn tất, Bị từ chối | Khóa khi không Người dùng hiện tại có thể chỉnh sửa các dòng chi phí |
| Mã | - | Khóa khi luôn khóa trên một số màn hình |
| Người chịu trách nhiệm | - | Khóa khi luôn khóa trên một số màn hình |
| Ghi chú | Đã Trình, Đã phê duyệt, Đã vào sổ, Hoàn tất, Bị từ chối | Khóa khi Trạng thái khác Để Trình |
| Đối tượng ghi nhận công nợ | Đã Trình, Đã phê duyệt, Đã vào sổ, Hoàn tất, Bị từ chối | Khóa khi Trạng thái thuộc [Đã vào sổ, Hoàn tất, Bị từ chối] hoặc không Hiển thị đối tượng ghi nhận công nợ ở trạng thái nháp hoặc Trạng thái khác Để Trình hoặc không Hiển thị đối tượng ghi nhận công nợ ở trạng thái nháp |
| Tổng số tiền được duyệt | - | Không sửa tay (tự tính hoặc tự lấy) |
| Chi tiết tạm ứng | Đã Trình, Đã phê duyệt, Đã vào sổ, Hoàn tất, Bị từ chối | Khóa khi không Người dùng hiện tại có thể chỉnh sửa các dòng chi phí |
| Số tiền công ty nhận lại từ nhân viên | Đã Trình, Đã phê duyệt, Đã vào sổ, Hoàn tất, Bị từ chối | Khóa khi Loại khác reimbursement hoặc Số dư < 0 hoặc Trạng thái khác Để Trình |
| PHÂN BỔ NGUỒN VỐN | - | Khóa khi luôn khóa trên một số màn hình |
| Dự án | - | Khóa khi luôn khóa trên một số màn hình |
| Thanh toán qua TK phải trả (331) | Đã Trình, Đã phê duyệt, Đã vào sổ, Hoàn tất, Bị từ chối | Khóa khi Trạng thái thuộc [Đã vào sổ, Hoàn tất] |
| Không nằm trong kế hoạch | Đã Trình, Đã phê duyệt, Đã vào sổ, Hoàn tất, Bị từ chối | Khóa khi Trạng thái khác Để Trình |
| Tạm ứng đầu kì? | Đã Trình, Đã phê duyệt, Đã vào sổ, Hoàn tất, Bị từ chối | Khóa khi Trạng thái khác Để Trình |
| Số tiền hoàn ứng | Đã Trình, Đã phê duyệt, Đã vào sổ, Hoàn tất, Bị từ chối | Khóa khi Loại khác reimbursement hoặc Trạng thái khác Để Trình |
| Hạn thanh toán theo hợp đồng | Đã Trình, Đã phê duyệt, Đã vào sổ, Hoàn tất, Bị từ chối | Khóa khi Trạng thái khác Để Trình |
| Gói thầu | Đã Trình, Đã phê duyệt, Đã vào sổ, Hoàn tất, Bị từ chối | Khóa khi Trạng thái khác Để Trình |

### Thêm và xóa dữ liệu

*   Thêm dòng chi phí: Hệ thống kiểm tra các điều kiện sau khi thêm:
    *   Tất cả các dòng chi phí trong một báo cáo chi phí phải có cùng tiêu chí "Thanh toán bởi".
    *   Không thể thêm chi phí của nhân viên khác.
    *   Một báo cáo chi phí phải chứa các dòng từ cùng một công ty.
    *   Tổng số tiền yêu cầu thanh toán phải lớn hơn 0.
    *   Báo cáo chi phí phải có ít nhất một dòng chi phí.
    *   Tổng số tiền được duyệt phải lớn hơn 0.
    *   Tổng số tiền thanh toán không được vượt quá tổng số tiền tạm ứng.
    *   Mã báo cáo chi phí không được trùng lặp trong hệ thống hoặc trong phần Tạm ứng.
*   Xóa báo cáo chi phí: Hệ thống cho phép xóa báo cáo chi phí ở trạng thái Để Trình. Khi xóa, hệ thống sẽ thực hiện xóa các dòng chi phí liên quan.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Mức tin cậy: [Code]

### Tự động chạy và thông báo

Không có cấu hình chạy tự động định kỳ (Cron) cho nghiệp vụ này.

Hệ thống không có hành động tự động hoặc gửi email tự động cho Báo cáo chi phí.

Các hành động hỗ trợ trên Báo cáo chi phí bao gồm:
*   Tải xuống tệp ZIP: Cho phép tải xuống tệp đính kèm.
*   Xuất danh sách tệp đính kèm: Cho phép xuất danh sách các tệp đính kèm với chế độ in.
*   Phê duyệt hỗ trợ thay đổi dữ liệu: Mở cửa sổ hỗ trợ thay đổi dữ liệu để phê duyệt.

Các trường thông tin được ghi nhận và theo dõi khi có thay đổi trên Báo cáo chi phí:
*   Tổng hợp Kê khai chi phí
*   Trạng thái
*   Nhân viên
*   Tổng
*   Trạng thái thanh toán
*   Thanh toán bởi
*   Đã tạo UNC chưa ?
*   Bỏ qua trùng số hóa đơn

## Liên kết phân hệ khác

Khi thực hiện các thao tác trên Báo cáo chi phí, hệ thống thực hiện các liên kết sau:

### Ghi nhận Thanh toán Tạm ứng
Khi thực hiện hành động Ghi nhận Thanh toán Tạm ứng, hệ thống kiểm tra trạng thái của báo cáo chi phí. Nếu báo cáo chi phí chưa ở trạng thái Phê duyệt, hệ thống sẽ thực hiện quy trình phê duyệt trước.

Nếu báo cáo chi phí có các dòng chi phí đã được liên kết với bút toán, hệ thống sẽ mở cửa sổ Ghi nhận Thanh toán Tạm ứng với các thông tin mặc định:
*   Số tiền: Lấy từ trường Số tiền phê duyệt.
*   Ngân hàng đối tác: Lấy từ trường Ngân hàng đối tác của bút toán (nếu chỉ có duy nhất một ngân hàng).

Nếu báo cáo chi phí có các bút toán liên quan và hệ thống nhận diện được yêu cầu tự động tạo thanh toán tạm ứng, hệ thống sẽ tạo mới cửa sổ Ghi nhận Thanh toán Tạm ứng với các thông tin mặc định:
*   Nhân viên: Lấy từ trường Nhân viên.
*   Báo cáo chi phí: Lấy từ ID của báo cáo chi phí hiện tại.
*   Danh sách bút toán: Lọc các dòng có trạng thái Đã ghi sổ, loại tài khoản là Phải trả, và có Số tiền còn lại khác 0.

Hệ thống sau đó sẽ thực thi hành động tạo bút toán cho thanh toán tạm ứng.

### Các liên kết khác
Hệ thống thực hiện các hành động sau dựa trên dữ kiện hiện có:
*   Bút toán hoặc hóa đơn: Tạo hoặc ghi dữ liệu vào bút toán/hóa đơn thông qua các hành động liên quan đến việc tạo bút toán, bút toán tùy chỉnh, bút toán thu hồi tiền giữ lại và bút toán chuyển khoản phải trả liên doanh.
*   Thanh toán: Ghi dữ liệu vào thanh toán thông qua hành động tạo bút toán.
*   Tạo bút toán tự động: Tạo bút toán tự động thông qua các hành động chuyển khoản phải trả.
*   Đối soát tạm ứng (HR): Thực hiện đối soát tạm ứng với bộ phận nhân sự.
*   Phân bổ thanh toán: Thực hiện phân bổ thanh toán cho các dòng liên quan.

> **Lưu ý:** Các hành động liên quan đến việc tạo bút toán hoặc thanh toán sẽ sử dụng các tài khoản được cấu hình tại các trường tương ứng trên báo cáo chi phí hoặc bút toán.

## Báo cáo liên quan

Mức tin cậy: [UI]

### Báo cáo chi phí

#### Báo cáo chi phí (Expenses Report)
* Vị trí mở: Danh sách báo cáo chi phí.
* Người xem: Chưa xác định [?].
* Tham số lọc: Chưa xác định [?].
* Nguồn dữ liệu và điều kiện chọn dòng: Dữ liệu từ báo cáo chi phí.
* Định dạng: PDF.
* Khổ giấy: Chưa xác định [?].
* In nhiều bản ghi: Chưa xác định [?].
* Ngôn ngữ in: Chưa xác định [?].
* Lưu bản in thành tệp đính kèm: Chưa xác định [?].

#### Báo cáo hình ảnh chi phí (Expense Report Image)
* Vị trí mở: Danh sách báo cáo chi phí.
* Người xem: Chưa xác định [?].
* Tham số lọc: Chưa xác định [?].
* Nguồn dữ liệu và điều kiện chọn dòng: Dữ liệu từ báo cáo chi phí.
* Định dạng: PDF.
* Khổ giấy: Chưa xác định [?].
* In nhiều bản ghi: Chưa xác định [?].
* Ngôn ngữ in: Chưa xác định [?].
* Lưu bản in thành tệp đính kèm: Chưa xác định [?].

#### BM.02TT - Báo cáo yêu cầu thanh toán (Payment Request Report)
* Vị trí mở: Danh sách báo cáo chi phí.
* Người xem: Chưa xác định [?].
* Tham số lọc: Chưa xác định [?].
* Nguồn dữ liệu và điều kiện chọn dòng: Dữ liệu từ báo cáo chi phí.
* Định dạng: PDF.
* Khổ giấy: Chưa xác định [?].
* In nhiều bản ghi: Chưa xác định [?].
* Ngôn ngữ in: Chưa xác định [?].
* Lưu bản in thành tệp đính kèm: Chưa xác định [?].

#### BM.03TT - Báo cáo yêu cầu tạm ứng (Payment Advance Request Report)
* Vị trí mở: Danh sách báo cáo chi phí.
* Người xem: Chưa xác định [?].
* Tham số lọc: Chưa xác định [?].
* Nguồn dữ liệu và điều kiện chọn dòng: Dữ liệu từ báo cáo chi phí.
* Định dạng: PDF.
* Khổ giấy: Chưa xác định [?].
* In nhiều bản ghi: Chưa xác định [?].
* Ngôn ngữ in: Chưa xác định [?].
* Lưu bản in thành tệp đính kèm: Chưa xác định [?].

#### BM.01TT - Báo cáo yêu cầu tạm ứng (Advance Request Report)
* Vị trí mở: Danh sách báo cáo chi phí.
* Người xem: Chưa xác định [?].
* Tham số lọc: Chưa xác định [?].
* Nguồn dữ liệu và điều kiện chọn dòng: Dữ liệu từ báo cáo chi phí.
* Định dạng: PDF.
* Khổ giấy: Chưa xác định [?].
* In nhiều bản ghi: Chưa xác định [?].
* Ngôn ngữ in: Chưa xác định [?].
* Lưu bản in thành tệp đính kèm: Chưa xác định [?].

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| user | có | có | có | có |
| Team Approver | có | có | có | có |
| Administrator | có | có | có | có |
| loan user | có | - | - | - |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Quyền truy cập mẫu dữ liệu được gộp qua các nhóm người dùng; trong đó quy tắc toàn cục phải thỏa mãn đồng thời, còn quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện. Bản ghi có trường công ty và áp dụng quy tắc lọc theo công ty để đảm bảo người dùng chỉ thấy dữ liệu của công ty đang chọn.

Quy tắc lọc bản ghi cụ thể cho từng nhóm:
- Người dùng cơ bản: Chỉ xem và chỉnh sửa bản ghi thuộc quyền quản lý của chính mình hoặc có liên quan đến đối tác của mình.
- Người phê duyệt nhóm: Xem bản ghi thuộc quyền quản lý của chính mình, bộ phận quản lý của chính mình, cấp trên của chính mình hoặc có quản lý chi phí là chính mình.
- Người dùng khoản vay: Chỉ có quyền xem các bản ghi có liên kết với khoản vay hoặc ghi chú khoản vay.

Hệ thống ẩn các nút và menu dựa trên nhóm người dùng. Các chức năng chạy quyền hệ thống cho phép thực hiện hành động vượt phân quyền trong các trường hợp đặc biệt như cập nhật hoạt động, tạo bản ghi chuyển đổi hoặc xử lý các nghiệp vụ duyệt và hoàn tác.

Vai trò người dùng cơ bản có quyền xem, tạo, chỉnh sửa và xóa bản ghi chi phí [Code].
Vai trò người phê duyệt nhóm có quyền xem, tạo, chỉnh sửa và xóa bản ghi chi phí [Code].
Vai trò quản lý chi phí có quyền xem, tạo, chỉnh sửa và xóa bản ghi chi phí [Code].
Vai trò người dùng khoản vay chỉ có quyền xem bản ghi chi phí [Code].

> **Lưu ý:** Các quyền hạn cụ thể của từng vai trò đối với các nút chức năng như Đăng bút toán, Đăng ký thanh toán hoặc Từ chối chưa xác định [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Các dòng Chi phí | Danh sách dòng con của chứng từ | Chi phí |
| Tệp đính kèm chi phí | Danh sách dòng con của chứng từ | Tài liệu đính kèm |
| Bút toán | Danh sách dòng con của chứng từ | Bút toán |
| Phiếu thanh toán | Danh sách dòng con của chứng từ | Thanh toán |
| Chi tiết tạm ứng | Danh sách dòng con của chứng từ | Chi tiết tạm ứng |
| Đối soát tạm ứng nhân viên | Danh sách dòng con của chứng từ | Đối soát tạm ứng (HR) |
| PHÂN BỔ NGUỒN VỐN | Danh sách dòng con của chứng từ | Phân bổ thanh toán |
| Giải ngân | Danh sách dòng con của chứng từ | - |
| Chi phí phụ trợ | Danh sách dòng con của chứng từ | Chi phí |

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/hr_expense_sheet.md](../../_tech/ke_toan_tai_chinh/hr_expense_sheet.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
