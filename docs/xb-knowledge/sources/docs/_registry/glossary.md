# Từ điển thuật ngữ nghiệp vụ

Dùng để viết tài liệu thống nhất. Cột "Nhãn trên giao diện" là chữ người dùng thấy; cột "Thuật ngữ nên dùng" là cách viết trong tài liệu. Mục "Tránh dùng" liệt kê cách viết kỹ thuật không nên đưa vào thân tài liệu.

## Tài chính – Vay & cho vay
| Nhãn trên giao diện | Thuật ngữ nên dùng | Giải thích ngắn | Tránh dùng |
|---|---|---|---|
| Loan Amount | Số tiền cho vay (gốc hợp đồng) | Tổng gốc của hợp đồng | loan_amount, amount |
| Disbursement | Giải ngân | Chuyển tiền cho bên vay theo từng đợt | disbursement line |
| Received | Đã giải ngân | Số tiền đã chuyển cho bên vay | received_amount |
| To-Receive | Còn phải giải ngân | Phần chưa chuyển | to_receive_amount |
| Refund (principal) | Thu hồi gốc (cho vay) / Trả gốc (vay vào) | Đối tác trả lại tiền gốc | refund line |
| Refunded | Đã thu hồi gốc / Đã trả gốc | Tổng gốc đã thu/trả | refunded_amount |
| Interest | Lãi | Tiền lãi theo kỳ | interest line |
| Interest Cycle | Chu kỳ lãi | Khoảng thời gian tính một kỳ lãi | interest_cycle |
| Period Start Day | Ngày bắt đầu kỳ lãi | Ngày trong chu kỳ kỳ lãi bắt đầu | interest_period_start_day |
| Due Day | Ngày đến hạn lãi | Số ngày lệch so với cuối kỳ | due_day |
| Contract End | Ngày kết thúc hợp đồng | Ngày hết hiệu lực | date_end |
| Loan Duration | Thời hạn vay (tháng) | Số tháng từ ngày xác nhận đến ngày kết thúc | loan_duration |
| Confirmed | Đã xác nhận | Hợp đồng có hiệu lực | confirmed |
| Done | Hoàn tất (tất toán) | Đã thu đủ gốc và lãi | done |
| Cancelled | Đã hủy | Hợp đồng không còn hiệu lực | cancelled |
| Set to draft | Về nháp | Đưa hợp đồng đã hủy về nháp để sửa | action_draft |
| Invoice Status | Tình trạng hóa đơn lãi | Lãi đã xuất hóa đơn đến đâu | invoice_state |
| Journal | Sổ nhật ký | Sổ dùng để ghi nhận chứng từ | journal_id |
| Loan Account | Tài khoản khoản vay | Tài khoản kế toán ghi nhận khoản vay/cho vay | account_id |
| Interest Product | Sản phẩm dịch vụ lãi | Dịch vụ dùng để xuất hóa đơn lãi | product_id |
| Fiscal Position | Vị trí tài khoản thuế | Điều chỉnh thuế và tài khoản theo đối tác | fiscal_position_id |
| Register disbursement | Đăng ký giải ngân | Mở trình thanh toán cho các đợt giải ngân | action_disbursement_register_wizard |

## Kế toán – Phân bổ chi phí/doanh thu
| Nhãn trên giao diện | Thuật ngữ nên dùng | Giải thích ngắn | Tránh dùng |
|---|---|---|---|
| Spread Costs/Revenues | Bảng phân bổ chi phí và doanh thu | Chức năng ghi nhận một khoản qua nhiều kỳ | spread board, spread |
| Spread Board | Bảng phân bổ | Một kế hoạch phân bổ cụ thể | account_spread |
| Spread lines | Dòng phân bổ | Số tiền và ngày của từng kỳ | line_ids |
| Spread Template | Mẫu phân bổ | Thông số mặc định để tạo bảng | template |
| Allocation Cutoff Day | Ngày cắt phân bổ | Ngày trong tháng; bắt đầu từ ngày này thì chuyển sang tháng sau | allocation_cutoff_day |
| Estimated Amount | Số tiền ước tính | Tổng tiền cần phân bổ khi không có hóa đơn | estimated_amount |
| Recalculate unposted lines | Tính lại dòng chưa ghi sổ | Xóa và tính lại các dòng chưa ghi sổ | compute_spread_board |
| Recalculate entire spread | Tính lại toàn bộ (tên nút) | Tên nút hiện có; hành vi cần xác nhận | action_recalculate_spread |
| Undo spread | Hoàn tác phân bổ | Hủy bút toán đã ghi sổ và xóa dòng | action_undo_spread |
| Unlink Invoice Line | Gỡ liên kết dòng hóa đơn | Bỏ gắn bảng khỏi dòng hóa đơn nháp | action_unlink_invoice_line |
| Allow Spread Planning | Cho phép lập bảng phân bổ trước khi hóa đơn xác nhận | Cờ cấu hình công ty | allow_spread_planning |
| Auto-post lines | Tự động ghi sổ dòng phân bổ | Bút toán tạo ra được ghi sổ luôn | move_line_auto_post |
| Auto-archive spread | Tự lưu trữ bảng đã ghi sổ hết | Tác vụ nền lưu trữ bảng khi xong | auto_archive_spread |
| Calculate by days | Tính theo ngày | Chia tiền theo số ngày thực tế | days_calc |

## Kế toán – Chung
| Nhãn trên giao diện | Thuật ngữ nên dùng | Giải thích ngắn | Tránh dùng |
|---|---|---|---|
| Journal Entry | Bút toán | Chứng từ ghi sổ kế toán | move, account.move |
| Journal Items | Dòng bút toán | Các dòng ghi nợ/có trong bút toán | move line |
| Invoice | Hóa đơn | Chứng từ bán hàng/dịch vụ | invoice record |
| Payment | Thanh toán | Ghi nhận tiền thu/chi | payment record |
| Reconciliation | Đối chiếu | Ghép bút toán với thanh toán | reconcile |
| Analytic | Phân tích (theo dõi theo chiều phân tích) | Theo dõi chi phí/doanh thu theo dự án, bộ phận | analytic distribution |

## Dùng chung
| Nhãn trên giao diện | Thuật ngữ nên dùng | Ghi chú |
|---|---|---|
| Draft | Nháp | Chưa có hiệu lực |
| Company | Công ty (pháp nhân) | Đơn vị làm việc hiện tại |
| Responsible | Người phụ trách | Người theo dõi chứng từ |
| Tracking | Lịch sử thay đổi | Ghi lại ai đổi gì |

## Từ nên tránh trong thân tài liệu
`record`, `domain`, `compute`, `store`, `precompute`, `model`, `field`, `constraint`, `onchange`, `_name`, `_inherit`, `ORM`, `UserError`. Dùng nhãn nghiệp vụ thay thế; tên kỹ thuật chỉ đặt ở mục "Tham chiếu kỹ thuật".

## Nhân sự – Kỷ luật, khen thưởng, phúc lợi
| Nhãn trên giao diện | Thuật ngữ nên dùng | Giải thích ngắn | Tránh dùng |
|---|---|---|---|
| Violation Date | Ngày vi phạm | Thời điểm vi phạm được ghi nhận | date_request |
| Verdict | Phán quyết | Kết luận sau xét: Lỗi vi phạm hoặc Không vi phạm | verdict |
| Corrective Action | Hình thức kỷ luật | Hình thức áp dụng cho vi phạm, lấy từ danh mục | corrective_action_id |
| Violation Type | Loại vi phạm | Phân loại vi phạm, lấy từ danh mục | violation_type_id |
| Employee Statement | Xác nhận của nhân viên | Lời trình bày của nhân viên về vi phạm | employee_statement |
| Employee Appeal | Khiếu nại của nhân viên | Khiếu nại của nhân viên sau khi nhận kết quả | employee_appeal |
| Award Date | Ngày trao thưởng | Ngày trao khen thưởng | date_request |
| Honour Action | Hình thức khen thưởng | Hình thức khen thưởng, lấy từ danh mục | honour_action_id |
| Reward level | Cấp khen thưởng | Khen thưởng cấp công ty hoặc cấp bộ phận | reward_level |
| Welfare No | Số thẻ BHSK | Số thẻ bảo hiểm sức khỏe hoặc phúc lợi | welfare_no |
| Welfare Vendor | Đơn vị cung cấp | Công ty cung cấp bảo hiểm phúc lợi | welfare_vendor_id |
| Beneficiary | Người thụ hưởng | Người được hưởng quyền lợi bảo hiểm | beneficiary |
| Salary Adjustment | Trừ lương (kỷ luật) / Thêm lương (khen thưởng) | Có điều chỉnh lương theo hình thức hay không | salary_adjustment |

## Bổ sung (2026-11-07)
| Nhãn trên giao diện | Thuật ngữ nên dùng | Giải thích ngắn | Tránh dùng |
|---|---|---|---|
| Work Log | Phiếu công | Phiếu ghi nhận công làm việc, được gom thành đợt | work log |
| Work Log Batch | Đợt phiếu công | Nhóm các phiếu công được xử lý cùng lúc | batch |
| WBS Number, WBS Code | Mã WBS | Mã phân rã công việc của dự án, dùng để gắn chi phí và công việc vào đúng hạng mục | WBS |
| Bảng công | Bảng công | Bảng tổng hợp công của nhân viên, theo kỳ (xem nhãn trong bản dịch của module chấm công) | timesheet |
| Ứng viên | Ứng viên | Người nộp hồ sơ tuyển dụng, chưa là nhân viên | applicant |
| Đăng ký văn phòng phẩm | Đăng ký văn phòng phẩm | Đề nghị cấp văn phòng phẩm cho nhân viên hoặc bộ phận, có dòng đăng ký và cờ đã nhận | stationery request |
| Period Costing Product | Kỳ giá vốn sản phẩm | Kỳ tính giá vốn sản phẩm, có trạng thái Nháp, Đang chạy, Hoàn thành | period costing |
| Decision | Quyết định | Chứng từ gom quyết định khen thưởng hoặc kỷ luật cho nhiều nhân viên | decision |
| Submited | Đã nộp | Trạng thái quyết định sau khi gửi, chờ người đánh giá | Submitted |
| Confirmed | Đã xác nhận | Trạng thái quyết định sau khi người đánh giá xác nhận | Confirmed |

## Kế toán Việt Nam: thuật ngữ chuẩn (bổ sung 2026-11-07)
Cột "Nhãn trên giao diện" lấy từ bản dịch .po của module khi có. Trong tài liệu, Accounting Date luôn là "Ngày vào sổ" (quyết định 2026-11-07), dù .po của một số module còn ghi "Ngày hạch toán". Các nhãn .po khác không khớp với tài liệu được ghi ở mục "Quyết định thuật ngữ" cuối bảng.

| Nhãn trên giao diện | Thuật ngữ nên dùng | Giải thích ngắn | Tránh dùng |
|---|---|---|---|
| VAT | Thuế GTGT | Thuế giá trị gia tăng. Nhãn kỹ thuật "Is VAT" và "One VAT Tax Only" giữ nguyên trong mục tham chiếu | Thuế VAT, số VAT |
| Customer Invoice | Hóa đơn bán ra (hóa đơn đầu ra) | Hóa đơn bán hàng hoặc dịch vụ cho khách | Hóa đơn bán (khi không ghi rõ chiều) |
| Vendor Bill | Hóa đơn nhà cung cấp (hóa đơn đầu vào) | Hóa đơn mua vào. .po ghi "Hóa đơn nhà cung cấp" hoặc "Hóa đơn NCC" | Hóa đơn mua (khi không ghi rõ chiều) |
| Customer Credit Note | Hoàn trả hóa đơn bán | Hóa đơn điều chỉnh giảm cho khách | Credit Note (trong câu văn) |
| Journal Item | Dòng bút toán | Từng dòng nợ hoặc có của một bút toán | Định khoản, Journal Items, move line |
| Accounting Date | Ngày vào sổ | Ngày bút toán được ghi vào kỳ kế toán | Ngày hạch toán, Accounting Date (trong câu văn) |
| Post | Ghi sổ | Đưa bút toán vào sổ, sau đó không sửa trực tiếp | Post, Đăng (khi nói về bút toán) |
| Reset to Draft | Về nháp | Đưa chứng từ về trạng thái nháp để sửa | Reset to Draft (trong câu văn) |
| Reconcile | Đối chiếu | Khớp dòng nợ với dòng có công nợ. Riêng sao kê ngân hàng dùng Đối soát | Reconcile |
| Counterpart | Đối ứng | Ghép dòng nợ với dòng có của cùng khoản. .po ghi "Liên kết đối ứng" | Counterparts (trong câu văn) |
| Business Offset | Bù trừ công nợ (cấn trừ) | Cấn trừ các khoản phải thu và phải trả giữa đối tác, không chuyển tiền | Offset |
| Balance sheet account | Tài khoản bảng cân đối kế toán | Tài khoản số dư, không vào kết quả kinh doanh của kỳ | Balance sheet |
| Revenue account | Tài khoản doanh thu | Tài khoản ghi nhận doanh thu | Revenue |
| Expense account | Tài khoản chi phí | Tài khoản ghi nhận chi phí | Expense (trong câu văn) |
| Prepaid expense | Chi phí trả trước | Khoản đã chi nhưng phân bổ cho nhiều kỳ | Prepaid |
| Spread | Phân bổ | Chia một khoản tiền cho nhiều kỳ theo bảng phân bổ | Spread (trong câu văn) |
| Analytic distribution | Phân bổ theo chiều phân tích | Gán chiều phân tích cho dòng bút toán. Không dùng từ "Phân bổ" đứng riêng cho việc này | Analytic distribution |
| Depreciation | Khấu hao | Trích khấu hao tài sản theo kỳ. .po ghi "Khấu hao" | Depreciation |
| Fixed asset | Tài sản cố định (TSCĐ) | Tài sản dài hạn, khấu hao nhiều kỳ | Fixed asset |
| Small tools | Công cụ, dụng cụ (CCDC) | Tài sản ngắn hạn hoặc phân bổ nhiều kỳ | CCCD (gõ nhầm; CCCD là căn cước công dân) |
| Sell (tài sản) | Thanh lý | Bán hoặc thanh lý tài sản cố định | Sell (trong câu văn) |
| Revaluation | Đánh giá lại tài sản | Điều chỉnh giá trị tài sản theo đánh giá | Revalution (lỗi chính tả trên nhãn nút) |
| Lock Date | Ngày khóa sổ | Ngày sau đó không được ghi sổ. Chưa có bản dịch trong .po | Lock Date |
| Inbound (thanh toán) | Thu | Loại phiếu thu tiền | Inbound |
| Outbound (thanh toán) | Chi | Loại phiếu chi tiền | Outbound |
| Cash | Tiền mặt | Quỹ tiền mặt của công ty | Cash |
| Advance (nhân viên) | Tạm ứng | Tiền giao cho nhân viên trước khi chi | Advance |
| Settle advance | Hoàn ứng, cấn tạm ứng | Cấn tạm ứng vào đề nghị thanh toán chi phí. Phần chênh được trả lại hoặc thanh toán thêm | Settle |
| Tax Tag | Mã thẻ thuế | Mã gắn trên dòng bút toán để lập tờ khai thuế | Tax Tag, chỉ tiêu thuế |
| E-Invoice Serial | Ký hiệu hóa đơn | Ký hiệu trên hóa đơn điện tử | E-Invoice Serial |
| E-Invoice Template | Mẫu số hóa đơn | Mẫu số của hóa đơn điện tử | E-Invoice Template |
| Loan Mngt. | Loan Mngt. (chưa có bản dịch) | Tên menu quản lý vay, giữ nguyên theo menu hiện tại | Quản lý khoản vay (không đồng nhất với menu) |
| Payment Order | Lệnh thanh toán | Lệnh chi, ví dụ ủy nhiệm chi ngân hàng | Payment Order (trong câu văn) |


## Mua hàng và bán hàng: thuật ngữ chuẩn (bổ sung 2026-11-07)
Nhãn trên giao diện lấy từ bản dịch .po khi có. Nút và nhãn trên màn hình (ví dụ "Đối soát PO", "Create Picking and PO") giữ nguyên trong tài liệu để khớp với giao diện. Cách viết trong câu văn theo chuẩn mua bán Việt Nam.

| Nhãn trên giao diện | Thuật ngữ nên dùng | Giải thích ngắn | Tránh dùng |
|---|---|---|---|
| Purchase Order | Đơn mua hàng (viết tắt: đơn mua) | Đơn đặt mua hàng gửi nhà cung cấp | PO (trong câu văn) |
| Sales Order | Đơn bán hàng (viết tắt: đơn bán) | Đơn bán hàng cho khách | SO (trong câu văn) |
| Vendor | Nhà cung cấp | Bên bán hàng cho công ty | Vendor (trong câu văn) |
| Customer | Khách hàng | Bên mua hàng của công ty | Customer (trong câu văn) |
| Vendor Bill | Hóa đơn nhà cung cấp (hóa đơn đầu vào) | Hóa đơn mua vào, dùng để khấu trừ thuế GTGT đầu vào | Vendor Bill (trong câu văn) |
| Customer Invoice | Hóa đơn bán ra (hóa đơn đầu ra) | Hóa đơn bán hàng, kê khai thuế GTGT đầu ra | Customer Invoice (trong câu văn) |
| Credit Note | Hóa đơn điều chỉnh giảm | Hóa đơn giảm giá trị hóa đơn đã lập, hoặc hàng bị trả lại | Hóa đơn hoàn, Refund (trong câu văn) |
| Receipt (kho) | Phiếu nhập kho | Chứng từ nhập hàng vào kho | Phiếu nhận hàng |
| Delivery Order | Phiếu giao hàng (xuất kho bán) | Chứng từ xuất hàng giao cho khách | Delivery Order (trong câu văn) |
| Stock Picking | Phiếu kho | Chứng từ chung cho nhập, xuất, chuyển kho | Picking (trong câu văn) |
| Blanket Order | Đơn hàng khung | Cam kết số lượng và giá trong một thời hạn, lấy dần qua đơn lẻ. .po ghi "Hợp đồng khung" | Đơn khung, Blanket Order |
| Purchase Requisition | Yêu cầu mua hàng | Đề nghị mua hàng nội bộ trước khi lập đơn mua | Requisition (trong câu văn) |
| Discount | Chiết khấu | Giảm giá trên dòng hàng hoặc đơn hàng. Vài .po ghi "Giảm giá" | Discount (trong câu văn) |
| Sales Team | Đội ngũ bán hàng | Nhóm bán hàng phụ trách đơn | Nhóm bán |
| Lead | Tiềm năng | Khách hàng tiềm năng, chưa có nhu cầu xác định | Lead (trong câu văn) |
| Opportunity | Cơ hội | Nhu cầu đã xác định, đang theo đuổi | Opportunity (trong câu văn) |
| Quotation | Báo giá | Đề nghị giá gửi khách trước khi đặt hàng | Quotation (trong câu văn) |
| Matching 3 chứng từ | Đối chiếu ba chứng từ (đơn mua, phiếu nhập kho, hóa đơn) | Kiểm tra số lượng và giá khớp nhau trước khi thanh toán | 3-way matching |
| FIFO | Nhập trước xuất trước | Cách tính giá xuất kho theo thứ tự nhập | FIFO (trong câu văn) |
| Backorder | Giao còn thiếu | Phần chưa giao, giao ở lần sau | Backorder |
| Thuế đầu vào | Thuế GTGT đầu vào | Thuế GTGT ghi trên hóa đơn mua, được khấu trừ | Thuế VAT đầu vào |
| Thuế đầu ra | Thuế GTGT đầu ra | Thuế GTGT ghi trên hóa đơn bán | Thuế VAT đầu ra |

### Từ nên tránh trong văn xuôi kế toán
- "Thuế VAT", "số VAT": dùng "thuế GTGT". Giữ "VAT" khi là tên nhãn kỹ thuật.
- "Hoàn trả bán", "Hoàn trả mua", "Hóa đơn hoàn": dùng "hóa đơn điều chỉnh giảm" hoặc "hoàn trả hóa đơn bán".
- "Tài khoản bảng cân đối" không kèm "kế toán": viết đủ là "Tài khoản bảng cân đối kế toán".
- Đường dẫn menu phải lấy đúng từ `menus/ke_toan_tai_chinh.md`, không tự dịch.

### Quyết định thuật ngữ (2026-11-07)
1. Accounting Date viết là "Ngày vào sổ" trong tài liệu. Các .po của module còn ghi "Ngày hạch toán" là chưa đồng bộ, chưa sửa trong mã nguồn.
2. "CCDC" là cách viết đúng. Nhãn menu trong mã nguồn ghi "CCCD" là lỗi gõ, chưa sửa trong module. File [menus/ke_toan_tai_chinh.md](../ke_toan_tai_chinh/menus/ke_toan_tai_chinh.md) đã ghi chú việc này.
3. Journal Item viết là "Dòng bút toán". Các .po còn ghi "Định khoản" là chưa đồng bộ.
4. Tax Tag viết là "mã thẻ thuế".

## Xây dựng – Dự án thi công (bổ sung 2026-11-07)
| Nhãn trên giao diện | Thuật ngữ nên dùng | Giải thích ngắn | Tránh dùng |
|---|---|---|---|
| IPC (Interim Payment Certificate) | Phiếu giá IPC | Chứng từ ghi khối lượng thi công đã thực hiện trong kỳ, làm căn cứ thanh toán. .po module gốc ghi "Phiếu giá IPC" | Chứng nhận thanh toán thi công (chỉ dùng khi giải nghĩa lần đầu) |
| BOQ (Bill of Quantities) | Dòng khối lượng (BOQ) | Danh sách hạng mục công việc kèm số lượng, đơn giá trong hợp đồng/phiếu giá | BOQ (trong câu văn, trừ khi viết tắt đã quen) |
| Retention | Giữ lại bảo hành | Phần giá trị giữ lại chưa thanh toán, trả sau khi hết hạn bảo hành công trình | Retention (trong câu văn) |
| Deduction | Khoản khấu trừ | Số tiền trừ vào thanh toán, ví dụ khấu trừ tạm ứng, phạt vi phạm | Deduction (trong câu văn) |
| Advance Recovery | Thu hồi tạm ứng | Trừ dần phần đã tạm ứng trước đó vào các lần thanh toán sau | Advance Recovery (trong câu văn) |
| Executed Value | Giá trị thực hiện | Giá trị khối lượng đã thực hiện, tách trước/sau thuế GTGT, dùng để đối chiếu lũy kế theo hợp đồng | Executed Value (trong câu văn) |
| Interim Payment | Thanh toán tạm ứng (Tạm ứng) | Thanh toán trước theo % giá trị hợp đồng, chưa gắn khối lượng cụ thể | Interim Payment (trong câu văn) |
| Progress Payment | Thanh toán theo tiến độ | Thanh toán theo khối lượng thực hiện trong kỳ, loại phiếu giá thông thường | Progress Payment (trong câu văn) |
| Variation Payment | Thanh toán biến đổi khối lượng | Thanh toán phần phát sinh ngoài hợp đồng gốc | Variation (trong câu văn) |
| Subcontractor | Nhà thầu phụ | Đơn vị nhận thi công một phần công trình từ nhà thầu chính | Subcontractor (trong câu văn) |
| Contractor | Nhà thầu | Bên thi công, có thể là nhà thầu phụ tùy theo vai trò hợp đồng | Contractor (trong câu văn) |
