# Kế hoạch automation test SCM end-to-end

Luồng: **BO → SO → PAKD → YCMH → PO → Hóa đơn đầu vào → Nhập kho → Xuất kho → Hóa đơn nháp đầu ra**

Trạng thái: **kế hoạch, chưa viết code, chưa chạy test.** Ngày lập: 04/12/2026.

## 1. Nguồn và cách đọc nhãn

Kiến thức nghiệp vụ: `docs/xb-knowledge/XBOSS_SCM_E2E_KNOWLEDGE.md` (gọi tắt là "file SCM"). Nhãn [AS-IS], [DOC], [VERIFY]... giữ nguyên nghĩa như trong file đó.

Kế hoạch này thêm ba loại bằng chứng mới. Không loại nào là kết quả chạy giao diện:

| Nhãn | Nghĩa | Lấy từ đâu |
|---|---|---|
| [CODE] | Mã nguồn XBOSS viết như vậy | `Downloads/xboss-odoo`, commit `3479b21b`, ngày 18/11/2026 |
| [META] | Môi trường test đang khai báo như vậy (view, field, menu, số bản ghi) | Đọc qua RPC, chỉ đọc, trên `integration.cc1.vn`, DB `integration_260803`, ngày 04/12/2026 |
| [ĐÃ CHẠY] | Test Playwright đã chạy đạt trên môi trường test | Kết quả trong `tests/<luồng>/results/` |

Một nút có trong view chưa có nghĩa là bấm được: quyền, công ty và dữ liệu vẫn có thể chặn. Vì vậy [CODE] và [META] chưa đủ để coi là business rule đã chốt.

## 2. Các điểm cần xác minh (V01–V16) sau khi đối chiếu

| ID | Câu hỏi | Đã biết thêm | Còn phải làm |
|---|---|---|---|
| V01 | BO nằm ở đâu, xác nhận thế nào, tạo SO ra sao | [META] Model `sale.blanket.order`; menu `Sales/Orders/Blanket Orders`; nút **Confirm** chỉ hiện khi `draft`; trạng thái `draft → open → done / expired`; có 41 BO. [META] Dòng SO có field `blanket_order_line`, đã có SO thật nối với BO. [CODE] Có wizard `create_sale_orders` trong module `sale_blanket_order` | Chạy thử trên UI: tạo SO bằng wizard hay chọn dòng BO trên SO |
| V02 | Confirm SO trước hay sau PAKD, YCMH | [META] Nút **Create Job Cost Sheet** chỉ ẩn khi SO đã có PAKD, không phụ thuộc trạng thái SO. **[NGƯỜI VẬN HÀNH, 08/12/2026]** Bình thường: SO (ở Draft/Quotation) → PAKD → YCMH → PO → **nhập kho → hóa đơn mua (vendor bill) → sau đó mới Confirm SO**. Tức Confirm SO là một trong các bước **cuối**, sau khi đã xong phần mua hàng, không phải ngay sau khi lập | Đã có câu trả lời thật, không cần hỏi lại. Vẫn nên chạy thử trên UI để xác nhận nút/trạng thái đúng như mô tả |
| V03 | Create PR khi PAKD ở Draft hay Approved | [CODE] View ghi `invisible="state != 'draft'"`, tức chỉ hiện ở Draft. [META] Phép quét view chưa tìm ra nút này theo tên, nên chưa khẳng định nó có trên môi trường test | Mở PAKD trên UI ở từng trạng thái, xem nút có hiện không |
| V04 | Ai được Confirm, Approve PAKD | [META] **Confirm** hiện ở `draft`, **Approve** hiện ở `confirm`; trạng thái `draft → confirm → approve → done / cancel` | Tìm nhóm quyền của hai nút |
| V05 | PO sinh từ YCMH hay nhập tay; YCMH duyệt theo cách nào | [META] PO có field `custom_requisition_id`; YCMH có `purchase_order_ids` và `job_cost_sheet`. **[ĐÃ CHỐT 08/12/2026, xem mục 9.9]** YCMH duyệt theo **WorkFollow**, workflow `[CC1-QT-CT-01] QT cung ứng vật tư thiết bị ERP* - Purchase Requisition` (id 42). Rẽ nhánh theo field `Business Type` ngay sau "Lập YCVT": nếu `!= Construction` (nhánh "Thương Mại", 330 bản ghi khớp) thì đi thẳng tới **CV Cung Ứng** rồi **Hoàn Thành Cung Ứng**, bỏ qua hết chuỗi duyệt xây lắp; nếu `= Construction` (nhánh "Xây Lắp", 1565 bản ghi khớp) thì đi qua CHT/GDDA → CV QLDA → TP QLDA → GDĐH Xây Lắp rồi mới tới CV Cung Ứng. Công ty 1 (Trading) đi theo nhánh Thương Mại — khớp đúng quan sát ở mục 9.7/9.8 (YCMH `EPR04416` nhảy thẳng "Lập YCVT → CV Cung Ứng") | Đã chốt bằng cấu hình thật, không cần hỏi thêm. Có thể chạy thử PO sinh từ YCMH trên UI để xác nhận nốt field `custom_requisition_id` |
| V06 | Hóa đơn đầu vào trước hay sau nhập kho | [CODE] PO có nút **Create Bill from Receipts**, lập hóa đơn từ phiếu nhập đã xong. [ĐÃ CHẠY] Với hàng lưu kho, nút "Create Bill" thường bị chặn (luồng mua cũ) | Hỏi người vận hành "nhập hóa đơn đầu vào để nhập kho" nghĩa là gì |
| V07 | Hóa đơn nào làm căn cứ giao dịch từng ngày | Chưa có | Người vận hành |
| V08 | YCMH "Received" do ai bấm | [META] Nút **Received** có trên form | Chạy thử |
| V09 | Nhập thiếu, nhập thừa, backorder | [ĐÃ CHẠY] Nhập thiếu sinh backorder (luồng mua cũ, nhận 60/100) | Nhập thừa, xuất thiếu |
| V10 | Hủy, sửa chứng từ giữa chuỗi | Chưa có | Test riêng, sau happy path |
| V11 | Create Invoice trên PAKD hay từ phiếu xuất | [META] SO có nút **"Tạo hóa đơn (Phiếu xuất)"** (`action_open_picking_invoice_wizard`), chỉ hiện khi SO ở `sale`. [CODE] Nút "Create Invoice" chuẩn báo lỗi bảo dùng "Create Invoice from Deliveries" (BR14) | Chạy thử; kiểm tra chống lập trùng |
| V12 | Giá vốn, bút toán | Chưa có | Ngoài phạm vi happy path |
| V13 | Quyền Kinh doanh, Cung ứng | Chưa có. Tài khoản test hiện có quyền rất rộng | Cần tài khoản riêng từng vai trò |
| V14 | Thu chi, hóa đơn điện tử | Ngoài phạm vi | – |
| V15 | Barem, Manufacturer với thép | [CODE] Module `cc1_sale_order_type_trading` kiểm tra trước khi tạo PAKD | Chọn hàng thép hay hàng thường cho test (xem mục 7) |
| V16 | Menu, nhãn tiếng Việt, selector | [ĐÃ CHẠY] Đã có selector cho RFQ, PO, phiếu nhập trên môi trường này. [META] Nhiều nhãn là tiếng Việt, nên chọn nút theo `name=` | Khám phá BO, PAKD, YCMH, phiếu xuất |

## 3. Tái sử dụng code trong repo

Repo không có Page Object riêng cho từng chứng từ. Repo dùng các hàm dùng chung và một khuôn file test (xem `CLAUDE.md`). Nên viết tiếp theo khuôn này, không dựng lại cấu trúc `pages/*.page.ts` mà file SCM gợi ý.

| Phần | Có sẵn | Dùng lại được không |
|---|---|---|
| Đăng nhập một lần cho cả chuỗi | Fixture `session_ui` trong `tests/mua_hang_rfq_den_thanh_toan/` | **Có.** Chuỗi 9 bước cần một phiên, không đăng nhập lại mỗi bước |
| Chuỗi test nối nhau, bước sau bỏ qua có lý do khi bước trước hỏng | Biến `FLOW` và hàm `need()` trong cùng file | **Có**, chép theo mẫu |
| Ghi giả định chưa chốt | Marker `@pytest.mark.assumption("Mx")` | **Có**, dùng cho mã V01–V16 |
| Mã tham chiếu riêng cho lần chạy | `run_ref` trong `tests/mua_hang_kho/`, ghi vào Vendor Reference | **Có** cho PO. SO, BO cần chọn field ghi mã (chưa xác minh) |
| Đọc và gọi Odoo | `rpc`, `_wait_state`, `open_record` (`testing/po_completion.py`); `OdooData` (`testing/support.py`) | **Có** |
| Bấm nút theo `name=`, xử lý hộp thoại | `_click_status_button`, `_accept_dialogs` | **Có** |
| Chọn nhà cung cấp, sản phẩm đúng tên | `pick_vendor`, `_pick_autocomplete` (đã sửa lỗi chọn sai dòng) | **Có** |
| Thêm dòng, phân bổ phân tích, ô bắt buộc | `_add_line`, `_fill_required_defaults` | **Có** cho PO. SO dùng `add_order_line` |
| Xác nhận PO, nhận hàng (kể cả nhận thiếu) | `receive_part`, `receive` | **Có** |
| Điền "Actual Movement Date" | `_backdate_receipt` | **Có**, dùng cả cho phiếu xuất (cần chạy thử) |
| Lập hóa đơn mua từ phiếu nhập | `_create_bill_from_receipts`, `bill` | **Có**, nhưng `bill` sẽ ghi sổ. Happy path chỉ cần bản nháp, nên phải tách bước |
| Báo giá bán, Create Job Cost Sheet | `tests/sale_order/test_bao_gia_vlxd_job_cost_sheet.py` | **Một phần.** File tự ghi là chưa kiểm chứng; phép kiểm tra PAKD còn lỏng (chấp nhận PAKD bất kỳ). Lấy làm tham khảo, viết lại phép kiểm tra |
| Tài liệu Word, ảnh từng bước | `GuideBook`, `GuideSpec` | **Có** |
| Dữ liệu có sẵn | `testing/master_data.py`: nhà cung cấp, sản phẩm mua | **Một phần.** Cần thêm khách hàng, sản phẩm bán được và mua được |
| BO, YCMH, phiếu xuất, hóa đơn bán | Chưa có | **Viết mới** |

## 4. Thiết kế test

**Phạm vi (quyết định người dùng, 08/12/2026): chỉ test nhánh Thương Mại (Trading), chưa cần để tâm nhánh Xây Lắp (Construction).** Xem mục 9.9 — nhánh Xây Lắp có 4 cấp duyệt riêng, để sau nếu có yêu cầu.

**Vị trí:** `tests/scm_e2e/test_scm_e2e.py`, cùng khuôn với file test mua hàng. Thêm `menus/blanket_orders.json` và `menus/requisitions.json` khi đã xác minh đường dẫn menu trên UI.

**Một file, nhiều test nối nhau.** Mỗi bước là một test, chạy theo thứ tự và chia sẻ `FLOW`. Lỗi ở bước nào thì báo cáo chỉ đúng bước đó; các bước sau bỏ qua kèm lý do.

| Bước | Test | Ai làm (AS-IS) | Kiểm tra (assert) |
|---|---|---|---|
| 0 | `test_00_moi_truong_va_du_lieu` | – | Đúng DB test; đủ module; khách hàng, nhà cung cấp, sản phẩm có thật và chọn được; tồn đầu của sản phẩm ở kho test |
| 1 | `test_01_tao_bo` | Kinh doanh | BO đúng khách, đúng dòng; trạng thái `open` sau Confirm |
| 2 | `test_02_tao_so_tu_bo` | Kinh doanh | SO có dòng nối đúng dòng BO (`blanket_order_line`); số lượng, đơn giá, tiền trước thuế |
| 3 | `test_03_tao_pakd` | Kinh doanh | Đúng 1 PAKD có `sale_order_id` = SO này; có dòng vật tư |
| 4 | `test_04_xac_nhan_pakd` | Người duyệt | Trạng thái theo thứ tự đã chốt ở V03, V04 |
| 5 | `test_05_tao_ycmh` | Kinh doanh | YCMH có `job_cost_sheet` = PAKD; đúng sản phẩm, số lượng; dòng loại purchase có nhà cung cấp |
| 6 | `test_06_duyet_ycmh` | Quản lý, người duyệt | Đi hết các bước duyệt theo cách đã chốt ở V05 |
| 7 | `test_07_tao_po_tu_ycmh` | Cung ứng | PO có `custom_requisition_id` = YCMH; đúng nhà cung cấp, số lượng; xác nhận xong ở `purchase` hoặc `done` |
| 8 | `test_08_nhap_kho` | Cung ứng | Đúng 1 phiếu nhập của PO; Done; số thực nhận đúng; tồn tăng đúng số đó |
| 9 | `test_09_hoa_don_dau_vao` | Cung ứng | Hóa đơn mua nháp: đúng nhà cung cấp, số lượng, đơn giá; nối với phiếu nhập. Thứ tự với bước 8 theo V06 |
| 10 | `test_10_xuat_kho` | Kinh doanh | Phiếu xuất của SO Done; số giao đúng; tồn giảm đúng; SO "đã giao" đúng số |
| 11 | `test_11_hoa_don_nhap_dau_ra` | Kinh doanh | Hóa đơn bán ở **Draft**; đúng khách, số đã giao, đơn giá; nối với phiếu xuất. **Không ghi sổ** |
| 12 | `test_12_doi_soat` | – | Tồn cuối = tồn đầu + nhập − xuất; ghi mã mọi chứng từ ra `results/ma_chung_tu.json` |

**Số liệu.** Ví dụ trong file SCM là 60 tấn thép, mua 14 triệu/tấn, bán 15 triệu/tấn. Test nên dùng số nhỏ hơn, ví dụ 2 đơn vị, và cùng tỷ lệ giá (mua 14.000 đ, bán 15.000 đ). Kết quả mong đợi tính tay: PO 28.000 đ; hóa đơn bán nháp 30.000 đ; tồn cuối bằng tồn đầu.

**⚠ Cập nhật thứ tự theo câu trả lời thật (V02, 08/12/2026):** bảng bước ở trên chưa có bước "Confirm SO" riêng — cần thêm. Theo người vận hành, SO ở trạng thái Quotation/Draft trong suốt các bước 3–9 (PAKD, YCMH, PO, nhập kho, hóa đơn mua); **Confirm SO chỉ làm sau khi hóa đơn mua (bước 9) xong, và phải trước khi xuất kho (bước 10)** vì xuất kho của SO cần SO đã Confirm. Khi viết code thật, cần chèn một bước `test_09b_confirm_so` (hoặc gộp vào đầu bước 10) giữa bước 9 và 10, assert SO chuyển từ Quotation sang trạng thái đã confirm đúng lúc này, không sớm hơn.

**Nguyên tắc khi viết.**
- Chọn nút theo `name=`, không theo nhãn (giao diện có nhãn tiếng Việt).
- Chờ trạng thái qua RPC, không chờ cố định.
- Mỗi kết quả mong đợi ghi nguồn: mục trong file SCM, hoặc [CODE]/[META].
- Bước nào chưa chốt V-xx thì gắn `assumption`. Nếu sai thì test phải đỏ hoặc bỏ qua có lý do, không im lặng đạt.

## 5. Thứ tự triển khai

| Giai đoạn | Việc | Ghi dữ liệu? | Xong khi |
|---|---|---|---|
| 1. Khám phá | Mở từng chứng từ trên UI (Claude in Chrome hoặc trình duyệt có người xem), chỉ xem và bấm Discard. Ghi menu, nút, ô bắt buộc cho BO, PAKD, YCMH, phiếu xuất, hóa đơn bán | Không | V01, V03, V11, V16 có ảnh và đường dẫn |
| 2. Chốt quy tắc | Người vận hành, BA trả lời V02, V05, V06, V07 | Không | Có câu trả lời bằng văn bản |
| 3. Viết bước 0–3 | BO, SO, PAKD | Có (BO, SO, PAKD) | Chạy đạt 3 lần liên tiếp |
| 4. Viết bước 4–7 | PAKD duyệt, YCMH, PO | Có | Như trên |
| 5. Viết bước 8–12 | Kho, hóa đơn, đối soát | Có | Như trên; báo PASS cả chuỗi |
| 6. Ngoại lệ | SCM-002 đến SCM-018 trong file SCM, mỗi case một test | Có | Theo từng case |
| 7. Phân quyền | SCM-022, SCM-023 với tài khoản từng vai trò | Có | Cần tài khoản (V13) |

## 6. Dọn dữ liệu

| Chứng từ | Dọn được? | Cách |
|---|---|---|
| Hóa đơn bán nháp, hóa đơn mua nháp | Có | Hủy (Cancel) |
| Phiếu xuất, phiếu nhập đã Done | Không xóa được | Làm phiếu trả hàng để tồn về như cũ (đã làm được cho phiếu nhập) |
| PO đã nhận hàng | Không hủy được | Để lại; nhận biết qua mã 8888 ở Vendor Reference |
| YCMH, PAKD, SO, BO | Chưa biết | Xác minh ở giai đoạn 1; ưu tiên Cancel; không xóa chứng từ đã Done |

Mỗi lần chạy đủ chuỗi sẽ để lại khoảng 6–8 chứng từ không xóa được. Chỉ chạy trên DB test.

## 7. Cần người dùng quyết định trước khi viết code

1. **Môi trường:** dùng tiếp `integration_260803`? Chuỗi này để lại nhiều chứng từ hơn luồng mua đơn giản.
2. **Hàng thép hay hàng thường:** thép đúng với nghiệp vụ AS-IS, nhưng cần Barem và Manufacturer (V15). Hàng thường dễ chạy hơn, nhưng không thử được luật riêng cho thép.
3. **Cách duyệt YCMH:** theo trạng thái chuẩn hay theo quy trình WorkFollow (V05).
4. **Tài khoản:** chạy happy path bằng một tài khoản trước, test phân quyền sau? File SCM cảnh báo không lấy kết quả của admin để kết luận về phân quyền.
5. **Thứ tự hóa đơn đầu vào và nhập kho (V06):** cần người vận hành trả lời trước bước 9.

## 8. Lệnh chạy (khi đã có code)

```powershell
$env:ODOO_DB='integration_260803'; $env:PYTHONIOENCODING='utf-8'
.\.venv\Scripts\python.exe scripts\check_test.py tests\scm_e2e\test_scm_e2e.py
.\.venv\Scripts\python.exe -m pytest -p no:playwright tests\scm_e2e --odoo-live -vs
```

## 9. Kết quả giai đoạn 1: khám phá giao diện (04/12/2026)

Cách làm: script Playwright đăng nhập bằng tài khoản test, mở bản ghi có sẵn trong **công ty 7 (CÔNG TY CỔ PHẦN THƯƠNG MẠI DỊCH VỤ CC1, giao diện ghi "TRADING")**, ghi lại nút đang hiện và ô bắt buộc, rồi bấm Discard. Script không gõ, không bấm nút nghiệp vụ, không lưu. Ảnh chụp có dữ liệu khách hàng thật nên không đưa vào repo. Đây là [UI]: nút *hiện* với tài khoản test, chưa bấm thử.

### 9.1. Luồng thương mại chạy trong công ty 7, theo quy trình duyệt "[Trading]"

[META] Quy trình duyệt WorkFollow gắn theo công ty. Công ty 7 có quy trình riêng cho từng chứng từ:

| Chứng từ | Quy trình [Trading] | Các bước (nút chuyển → vai trò được bấm) |
|---|---|---|
| SO | WF 53 "Quy trình SO" | Mới → Lập YCBG → (Trình Duyệt, vai trò *CV kinh doanh*) → TP Kinh Doanh → (Duyệt, *TP Kinh Doanh*) → Đã Duyệt → (Hoàn Thành) → Hoàn thành |
| PAKD | WF 32 đang **tắt** | Dùng trạng thái chuẩn: Draft → Confirm → Approve |
| YCMH | WF 31 | Draft → (Confirm, *Phòng kinh doanh*) → Confirmed → (Create PO, *CV Cung Ứng* hoặc *XB*) → Transfered/PO → (Done, *XB*) → Complete |
| PO | WF 52 "Quy trình PO" | Tạo Yêu Cầu → (Trình duyệt, *CV cung ứng*) → Chờ TP Duyệt → (Duyệt, *TP cung ứng*) → Đã Duyệt → Hoàn Thành |
| Phiếu nhập, phiếu xuất | WF 65 | Sẵn sàng → (Hoàn thành, vai trò id 449) → Hoàn thành. [UI] Phiếu xuất đang Sẵn sàng chỉ hiện "Ghi nhận ngày thực tế" và "[Hỗ Trợ] Hoàn Thành"; **không thấy nút Validate chuẩn** |
| Hóa đơn mua | WF 57 | Ghi nhận hóa đơn nháp → (Trình duyệt) → CVKT → (Ghi sổ) → Đã ghi sổ |
| Hóa đơn bán | WF 54 | Ghi nhận hóa đơn nháp → (Trình duyệt) → CVKT → (Ghi sổ) → Đã ghi sổ. Điểm dừng AS-IS là "Ghi nhận hóa đơn nháp" |

Công ty 1 (công ty mặc định của tài khoản test, nơi đã chạy `tests/mua_hang_kho`) dùng quy trình khác: PAKD theo WF 40 (nút "Tạo YCMH" thay cho "Create PR"), PO và YCMH không bật WorkFollow. ~~**Test SCM phải chạy trong công ty 7.**~~ **Cập nhật 07/12/2026: đã đổi quyết định, xem mục 9.6 — test SCM chạy trong công ty 1.**

### 9.2. Cập nhật các điểm V

| ID | Kết quả mới |
|---|---|
| V01 | [UI] BO nháp: nút **Confirm** và **Create Job Costing**; ô bắt buộc `partner_id`, `number`, `validity_date`, `start_date`, `signed_date`. BO Open: nút **Create Sale Order** (wizard), To Draft, Cancel. [UI] Trên SO, cột "Blanket Order line" hiện số còn lại theo đơn vị của BO (ví dụ "BO041 (remaining: 500.0 Kg)"). ⚠ Nút "Create Job Costing" trên BO chưa có trong file SCM |
| V02 | [META] SO đi theo WF 53; chuỗi mẫu có SO ở "Đã Duyệt" khi PAKD đang Confirm. Thứ tự vẫn cần người vận hành chốt |
| V03 | [UI] Công ty 7: **Create PR** (`action_create_material_requisition`) hiện khi PAKD ở **Draft**, không hiện ở Confirm. Khớp [CODE]. Chuỗi mẫu cũng cho thấy YCMH được tạo khi PAKD chưa Approve |
| V04 | [UI] PAKD Draft: Confirm; PAKD Confirm: Approve, Create Invoice, Create Revision |
| V05 | [META] Luồng thương mại dùng WF 31 (Confirm → Create PO). PO có `custom_requisition_id` trỏ về YCMH (chuỗi mẫu 203EPR26090029 → 203PO26090058) |
| V06 | [META] Chuỗi mẫu: PO có 2 phiếu nhập Done và 1 hóa đơn mua đã ghi sổ; chưa biết cái nào làm trước |
| V11 | [UI] SO có nút **"Tạo Hóa Đơn (Phiếu Xuất)"** và nút "Create Invoice" (action 2155) |
| V13 | [META] **Tài khoản test không có vai trò WorkFollow nào** trong 15 vai trò của các quy trình trên. Vì vậy các nút duyệt không hiện với tài khoản này |
| V16 | [UI] Nút quy trình có `name="workflow_buttons_action"`, giống nhau cho mọi nút: phải chọn theo nhãn, kèm phạm vi form |

### 9.3. Chuỗi mẫu có thật trong công ty 7 (dùng để đối chiếu, không sửa)

SO `203SO26090083` → PAKD `203JCS26090028` (Confirm) → YCMH `203EPR26090029` (Transfered/PO) → PO `203PO26090058` (Đã Duyệt) → phiếu nhập `203/IN/26090100`, `203/IN/26090099` (Done) → hóa đơn mua `203BILL26090040` (đã ghi sổ); phiếu xuất `203/OUT/26090069`, `203/OUT/26090068` (Done); chưa có hóa đơn bán; không nối với BO. SO nối BO: `203SO26120003` (dòng nối BO041).

### 9.4. Chặn hiện tại

**BLOCKED** cho happy path: tài khoản test không bấm được các bước duyệt WorkFollow của công ty 7 (SO Trình Duyệt/Duyệt, YCMH Confirm/Create PO, PO Trình duyệt/Duyệt, phiếu kho Hoàn thành, hóa đơn Trình duyệt). Cần một trong hai: gán vai trò cho tài khoản test, hoặc cấp tài khoản test theo từng vai trò.

### 9.5. Đã gán vai trò WorkFollow cho tài khoản test (04/12/2026)

Theo lựa chọn của người dùng, tài khoản test (tài khoản `ODOO_USER` trong `.env`) đã được **thêm** vào 7 vai trò; không bỏ ai khỏi vai trò:

| id | Vai trò | Dùng cho | Số người trước → sau |
|---|---|---|---|
| 335 | CV kinh doanh | SO: Trình Duyệt, Hoàn Thành | 7 → 8 |
| 336 | TP Kinh Doanh | SO: Duyệt | 7 → 8 |
| 181 | Phòng kinh doanh | YCMH: Confirm | 7 → 8 |
| 182 | CV Cung Ứng | YCMH: Create PO | 7 → 8 |
| 332 | CV cung ứng | PO: Trình duyệt, Hoàn Thành | 9 → 10 |
| 333 | TP cung ứng | PO: Duyệt | 9 → 10 |
| 449 | (không tên) | Phiếu kho: Hoàn thành | 2 → 3 |

Gỡ lại: `workflow.role.write([335,336,181,182,332,333,449], {"user_ids": [(3, <uid tài khoản test>)]})`.
Hệ quả: tài khoản test sẽ nhận các hoạt động "Việc cần xử lý" mà WorkFollow giao cho các vai trò này trên chứng từ của người khác. Tài khoản này không còn dùng để kiểm tra phân quyền theo vai trò.

[UI] Sau khi gán, nút hiện với tài khoản test (chưa bấm):

| Chứng từ (công ty 7) | Trạng thái | Nút hiện |
|---|---|---|
| SO | Lập YCBG | **Trình Duyệt**, **Tạo PAKD**, Hủy |
| YCMH | Draft | **Xác Nhận**, Cancel |
| YCMH | Confirmed | Trả về, **Tạo PO**, Hủy |
| PO | Tạo Yêu Cầu | **Trình Duyệt**, Hủy |
| Phiếu nhập, phiếu xuất | Sẵn sàng | **Ghi nhận ngày thực tế**, [Hỗ Trợ] Hoàn Thành |

Lưu ý: nút chuyển bước có `name="workflow_button_action"`, nút phụ có `name="workflow_buttons_action"`; phải chọn theo nhãn. ⚠ SO có nút **"Tạo PAKD"** của quy trình, khác nút "Create Job Cost Sheet" trong file SCM: cần xác định nút nào là đúng. Phiếu kho vẫn chưa thấy nút "Hoàn thành" của vai trò 449 (chỉ có nút "[Hỗ Trợ]"); có thể nút chỉ hiện sau "Ghi nhận ngày thực tế": cần bấm thử ở giai đoạn 3.

### 9.6. Đổi quyết định: test SCM chạy trong công ty 1, không phải công ty 7 (07/12/2026)

[META] Theo xác nhận của người dùng ngày 2026-12-04 (lưu trong memory phiên làm việc, không phải trong repo): **test SCM chạy trong công ty 1 "Tổng công ty xây dựng CC1 - CTCP"** — công ty mặc định của tài khoản test, nơi `tests/mua_hang_kho` đã chạy. Quyết định này ghi đè kết luận ở mục 9.1 ("Test SCM phải chạy trong công ty 7"), vốn được đưa ra trước khi hỏi người dùng.

Dữ kiện công ty 1 đã quan sát được trong lần kiểm tra read-only 2026-12-04 (chưa chạy lại để xác minh thêm ở lần cập nhật này):

- PAKD theo WF 40 — nút **"Tạo YCMH"** thay cho nút "Create PR" dùng ở công ty 7.
- PO và YCMH **không** bật WorkFollow ở công ty 1 (khác công ty 7, nơi PO theo WF 52 và YCMH theo WF 31).
- Công ty 7 (TRADING) vẫn giữ các quy trình "[Trading]" riêng ở mục 9.1–9.5; **không dùng công ty 7** cho test SCM trừ khi người dùng yêu cầu lại.

Hệ quả cho việc đã làm ở mục 9.5: tài khoản test đã được thêm vào 7 vai trò WorkFollow của công ty 7 (335, 336, 181, 182, 332, 333, 449) để phục vụ phương án công ty 7 — phương án này không còn dùng. **Quyết định 08/12/2026 (người dùng xác nhận): giữ nguyên, không gỡ** — vì công ty 1 cũng có WorkFollow thật (xem mục 9.8), tài khoản test có thể vẫn cần giữ các vai trò này để đối chiếu. Lệnh gỡ vẫn để sẵn ở mục 9.5 nếu sau này cần dùng lại.

Việc cần làm tiếp (chưa làm ở đây, vì nằm ngoài phạm vi "chỉ cập nhật tài liệu"):
- ~~Kiểm tra lại (read-only) các nút/workflow của công ty 1 trên môi trường hiện tại (`hotfix.cc1.vn`)~~ — **[ĐÃ LÀM MỘT PHẦN 08/12/2026]**, xem mục 9.7.
- Cập nhật các điểm V (mục 9.2) và chuỗi mẫu (mục 9.3) theo dữ liệu thật của công ty 1, hiện các mục này vẫn mô tả công ty 7. **Vẫn chưa làm** — mục 9.7 mới chỉ ghi nút quan sát được, chưa đối chiếu lại từng điểm V.

### 9.7. Kết quả giai đoạn 2: khám phá công ty 1 qua action/menu trực tiếp trên `hotfix.cc1.vn` (08/12/2026)

**Cách làm:** script Playwright đăng nhập một lần bằng tài khoản test (qua TOTP, mã do người dùng tự gõ), rồi vào thẳng từng menu bằng đúng `menu_id`/`action` đọc được từ HTML của sidebar (không đoán nhãn/menu), mở bản ghi đầu tiên trong mỗi danh sách, đọc nút đang hiện, **không bấm nút nghiệp vụ, không lưu**. Công ty đang active xác nhận là công ty 1 (logo "CC1" ở góc trên bên phải). Đây là [UI]: nút *hiện* với tài khoản test, chưa bấm thử.

| Chứng từ | Menu (xmlid / action) | Bản ghi mở | Nút/thông tin quan sát được |
|---|---|---|---|
| SO (Quotations) | `sale.menu_sale_quotations`, action 2157 | — | [KỸ THUẬT, đã thử lại 08/12/2026, vẫn chưa được] Danh sách mở đúng (2 dòng: `S03667` Sales Order, `S03666` Quotation). Click (kể cả double-click) vào dòng không mở được form: URL chỉ đổi thứ tự tham số, breadcrumb vẫn là "Quotations", không đọc được nút. Dừng thử tiếp bằng script, coi là giới hạn kỹ thuật đã biết |
| BO (Blanket Orders) | `sale_blanket_order.menu_blanket_order_config`, action 2924 | `BO010` | Nút: **Cancel**, **Create Sale Order**, **To Draft**; smart button Sale Orders (31), Lines (42). Không thấy Confirm ⇒ BO010 đang ở trạng thái Open, không phải Draft |
| PAKD (Job Cost Sheet) | `odoo_job_costing_management.menu_sub_job_costing`, action 2180 | — | [KỸ THUẬT, đã thử lại 08/12/2026, vẫn chưa được] Danh sách mở đúng (80/506 dòng). Cùng lỗi như SO: click/double-click vào dòng không mở được form (breadcrumb vẫn "Job Cost Sheets", nút rỗng). Dừng thử tiếp bằng script, coi là giới hạn kỹ thuật đã biết |
| YCMH (qua menu Job Costing) | `odoo_job_costing_management.menu_job_cost_mat_req`, action 2187 | `EPR04416` | Nút: **Hoàn Thành Cung Ứng**, **Hủy**, **Tạo PO**, **Tạo Xuất Kho**, **Tạo Đề Nghị Tạm Ứng**, Update Line; smart button Picking (0), Receipts (0), Job Cost Lines (1), PO (1) |
| YCMH (qua menu Purchase Requisitions) | `material_purchase_requisitions.menu_action_purchase_requisition`, action 2139 | `EPR04416` | **Cùng bản ghi `EPR04416`** như dòng trên — hai menu khác nhau dẫn tới cùng một model/record. Xác nhận `EPR04416` (thông báo WorkFollow đang chờ duyệt trong Inbox tài khoản test, xem mục 9.6 cũ / ghi chú SESSION_STATE) **thuộc công ty 1** |
| PO (Purchase Orders) | `purchase.menu_purchase_form_action`, action 1924 | — | Danh sách rỗng — hiện không có PO nào trong công ty 1 theo action này (có thể do domain mặc định lọc theo trạng thái) |
| Phiếu nhập kho | `stock.in_picking`, action 908 | `102/IN/260129829` | Nút chuẩn Odoo: **Mark As Todo**, **Validate**, Cancel, Print, Print Labels, Detailed Operations, Update Analytic |
| Phiếu xuất kho | `stock.out_picking`, action 909 | `102/OUT/26014732` | Nút chuẩn Odoo: **Check Availability**, **Validate**, Cancel, Print, Print Labels, Put in Pack, Sign, Detailed Operations, Update Analytic |
| Hóa đơn bán | `account.menu_action_move_out_invoice_type`, action 797 | "Draft Invoice (* 421155)" | Nút: **Trình Duyệt**, **Hủy Hóa Đơn**, Xem Hóa Đơn Điện Tử (Nháp), Update Analytic; smart button Job Cost Lines (0), Sale Orders (1) |
| Hóa đơn mua (Vendor Bill) | `xb_purchase.menu_action_purchase_move_in_invoice_type`, action 2435 | — | Danh sách rỗng — hiện không có hóa đơn mua nào trong công ty 1 theo action này |

**✅ Mâu thuẫn trên đã giải quyết (08/12/2026) — xem mục 9.8.** Kết luận: công ty 1 **có** bật WorkFollow trên YCMH (và có dấu hiệu tương tự trên hóa đơn bán). Mục 9.6 (2026-12-04, trên `integration.cc1.vn`) không còn đúng cho môi trường/account kiểm tra ở đây; có thể do khác môi trường hoặc nhận định trước đó chưa chính xác — không sửa lại mục 9.6, chỉ đánh dấu đã có kết luận mới hơn.

**Còn thiếu, chưa làm:**
- SO và PAKD: đã thử lại (double-click, đợi lâu hơn, reload khi danh sách rỗng) nhưng vẫn không mở được form bằng cách tự động hóa qua URL action trực tiếp — xem bảng trên. Người vận hành cần tự mở 1 bản ghi SO và 1 PAKD trên UI nếu cần biết nút của 2 chứng từ này.
- Chưa thử các trạng thái khác (Draft, Confirm, Approve...) của từng chứng từ — bảng trên chỉ là bản ghi có sẵn đầu tiên trong mỗi danh sách, trạng thái bất kỳ.
- Chưa đối chiếu lại mục 9.2 (các điểm V) theo dữ liệu công ty 1.

### 9.8. Xác nhận công ty 1 có bật WorkFollow trên YCMH và hóa đơn (08/12/2026)

**Cách làm:** cùng tài khoản test (chính người dùng, tự xác nhận vì đây là môi trường test), dùng bộ chuyển vai trò WorkFollow ở góc trên bên phải màn hình (nút hiện tên phòng/vai trò, cạnh tên công ty "CC1") — đây là widget `o_switch_profile_menu` của Odoo, mỗi lựa chọn ứng với một `data-profile-id`. Tài khoản có 5 vai trò khả dụng: `[Special] Quản trị viên` (938), `[XL] CV Cung Ứng` (3596), `[TM] CV Kinh Doanh` (3836), `[XL] Giám đốc CƯ` (4376), `[XL] TP CƯ & KDVT` (6212). Script Playwright đăng nhập 1 lần, lần lượt chuyển qua từng vai trò rồi mở lại `EPR04416` (YCMH) và danh sách hóa đơn bán, đọc nút — không bấm nút nghiệp vụ, không lưu.

**Bằng chứng quyết định:** mở `EPR04416` ở vai trò `[Special] Quản trị viên`, khung chat (chatter) của bản ghi ghi rõ:
> Lê Đức Minh Tùng (Xboss) — 17 hours ago
> • Lập YCVT → CV Cung Ứng **(WorkFollow Stage)**
> • Lập YCVT → CV Cung Ứng **(WorkFollow State)**

Cùng với đó, thanh trạng thái phía trên form hiển thị đúng chuỗi bước **"Lập YCVT ›  CV Cung Ứng"**, và panel "Planned Activities" có 2 hoạt động "Workflow approval notification" / "[EPR04416] workflow needs your approval! Trình Duyệt". Đây là tên trường/nhãn do chính hệ thống Odoo ghi ra (không phải suy đoán từ tên nút tiếng Việt như lần quan sát trước) — xác nhận chắc chắn record này đang chạy qua module WorkFollow.

Khi chuyển qua 4 vai trò còn lại, `EPR04416` vẫn hiện **cùng một bộ nút**: Hoàn Thành Cung Ứng, Hủy, Tạo PO, Tạo Xuất Kho, Tạo Đề Nghị Tạm Ứng, Update Line (tức các nút này không ẩn/hiện theo vai trò đang chọn — có thể vì tài khoản test có quyền cao ở mọi vai trò, hoặc các nút này không bị WorkFollow chặn theo stage mà hiện theo state của chứng từ).

Hóa đơn bán: ở vai trò `[XL] CV Cung Ứng` và `[XL] Giám đốc CƯ`, danh sách "All Customer Invoices" (5876 bản ghi) có cột riêng tên **"WorkFlow"** với nhiều nhãn trạng thái khác nhau theo từng dòng (`Ghi Nhận ...`, `Đã Hủy`, `CV Kế Toán`, `Đã Ghi Sổ`...) — xác nhận hóa đơn bán ở công ty 1 cũng được theo dõi qua WorkFollow, dù bản ghi đầu tiên script mở thử (dòng có số hóa đơn trống, ngày 2029) không mở được form để đọc nút cụ thể. Ở vai trò `[TM] CV Kinh Doanh` và `[XL] TP CƯ & KDVT`, danh sách YCMH/hóa đơn hiện rỗng (có thể do domain lọc theo phòng/nhóm của vai trò đó).

### 9.9. Cấu hình thật của workflow YCMH — trả lời dứt điểm V05 (08/12/2026)

**Nguồn:** người dùng tự mở app **WorkFollow** (menu WorkFollow Roles/Wizard Server Action Patches/Workflow Data/Configuration), xem trực tiếp sơ đồ (diagram) và chi tiết từng transition của workflow `[CC1-QT-CT-01] QT cung ứng vật tư thiết bị ERP* - Purchase Requisition` (model `workflow.base`, id 42, URL `/web#active_id=42&model=workflow.base&view_type=diagram_plus&id=42&cids=1&menu_id=1056`).

**Sơ đồ đầy đủ (các node, theo đúng tên trong hệ thống):**

```
Mới ──Bắt Đầu──▶ Lập YCVT ──Trình Duyệt──▶ [Kiểm tra loại hình Doanh nghiệp]
                                                   │
                        ┌──────────────────────────┴───────────────────────────┐
                        │ "Thương Mại"                                          │ "Xây Lắp"
                        │ (Business Type != Construction, 330 bản ghi khớp)     │ (Business Type = Construction, 1565 bản ghi khớp)
                        ▼                                                       ▼
                  CV Cung Ứng ◀────────────────Duyệt──────────── GĐĐH Xây Lắp ◀─Duyệt─ TP QLDA ◀─Duyệt─ CV QLDA ◀─Duyệt─ CHT/GĐĐA
                        │
             ┌──────────┴──────────┐
     Hoàn Thành Cung Ứng       Hủy ──▶ Đã Hủy ──Trả Về Lập YCVT──▶ Lập YCVT (quay lại đầu)
```

Mỗi mũi tên "Duyệt"/"Trả Về" ở nhánh Xây Lắp là một cặp transition hai chiều riêng giữa các node CHT/GĐĐA ↔ CV QLDA ↔ TP QLDA ↔ GĐĐH Xây Lắp ↔ CV Cung Ứng — nhánh Xây Lắp có 4 cấp duyệt tuần tự, nhánh Thương Mại chỉ có 1 cấp (CV Cung Ứng).

**Chi tiết 2 transition rẽ nhánh (xem tab Actions, khung "CONDITION"):**

| Transition | From Node | To Node | Condition Domain | Workflow Roles | Số bản ghi khớp |
|---|---|---|---|---|---|
| "Thương Mại" | Kiểm tra loại hình Doanh nghiệp | CV Cung Ứng | `Business Type != Construction` | CV Cung Ứng | 330 |
| "Xây Lắp" | Kiểm tra loại hình Doanh nghiệp | CHT/GĐĐA | `Business Type = Construction` | GĐĐH/CHT | 1565 |

Cả hai đều: Is Reverse ✓, Need calc approve ✓, Keep Event ✓, Trans Type = Auto process, Skip Condition Check Roles ✓ — tức việc rẽ nhánh là **tự động theo field `Business Type`** của YCMH, không phải do người duyệt chọn tay.

**Kết luận dùng cho test:** công ty 1 hiện đang test là loại hình **Trading** (Thương Mại) — mọi YCMH tạo trong test sẽ tự động đi theo nhánh ngắn "Thương Mại": `Lập YCVT → (Trình Duyệt) → CV Cung Ứng → Hoàn Thành Cung Ứng`, chỉ cần 1 cấp duyệt (vai trò CV Cung Ứng), khớp đúng với `EPR04416` quan sát được ở mục 9.7/9.8. Thiết kế test (bước 6, `test_06_duyet_ycmh`) nên viết theo đúng 3 bước này cho kịch bản Trading; nhánh Xây Lắp (4 cấp duyệt) chỉ cần viết nếu sau này có yêu cầu test loại hình Construction.

**Kết luận dùng cho thiết kế test (mục 7, điểm 3):** công ty 1 có WorkFollow thật trên YCMH (và khả năng cao trên hóa đơn bán); thiết kế test nên viết theo kịch bản có bước duyệt WorkFollow cho 2 chứng từ này, không theo giả định "không có WorkFollow" của mục 9.6.

### 9.10. Chạy thật một chuỗi BO → SO → PAKD → YCMH trên hotfix.cc1.vn (08/12/2026)

**Nguồn:** thao tác thật (không chỉ đọc) qua Claude in Chrome (phiên đăng nhập có sẵn của người dùng trong Brave, công ty 1), tạo một chuỗi chứng từ thật dùng master data có sẵn (khách hàng `CÔNG TY CỔ PHẦN CC1 - HOLDINGS`, sản phẩm `[THEP000340] Thép thanh vằn D10 CB300-V`, dự án `CT Cao tốc Cần Thơ - Hậu Giang Gói thầu ITS 01`, sổ nhật ký `KDVT - Hóa đơn bán hàng`, loại đơn hàng `Hợp đồng mua bán vật liệu xây dựng`). Chứng từ tạo ra: **BO043** (id 138) → **S03668** (id 14551) → **COST-SHEET/02947** (id 7615) → **EPR04417** (id 9586). Ghi chú tên `number`/`name` của BO mang tiền tố `PWTEST-SCM-`.

**BO (`sale.blanket.order`):**
- Field thật (qua `fields_get`): `name`, `partner_id`, `line_ids` (dòng: `product_id`, `original_uom_qty`, `price_unit`, `product_uom`, `date_schedule`, `taxes_id`), `state`, `validity_date`, `start_date`, `signed_date`, `number`, `payment_term_id`, `project_id`, `currency_id`, `amount_untaxed/tax/total`, `note`.
- **Bắt buộc trên form** (có dấu `*` đỏ, không thấy trong `fields_get` attributes nhưng chặn Save khi trống): `Validity Date`, `Start Date`, `Signed Date`, `Number`.
- Nút: `action_confirm` ("Confirm") đưa Draft → **Open**. Sau khi Open, nút tiếp theo tên kỹ thuật lạ: **`button[name='2923']`** (nhãn "Create Sale Order") — tên là một số (id action), không phải method name chuẩn; cần kiểm tra lại nếu khác giữa các lần cài đặt/version. Các nút khác sau Confirm: `set_to_draft` ("To Draft"), `action_cancel` ("Cancel").
- "Create Sale Order" mở wizard xác nhận số lượng rồi nút "Create and View Order" tạo 1 `sale.order` mới, gắn `blanket_order_id`.

**SO (`sale.order`) sinh từ BO:**
- WorkFollow stage thật: **"Lập YCBG › TP KDVT › Đã Duyệt"**.
- **Bắt buộc trước khi thao tác tiếp** (dấu `*` đỏ): `Invoicing Journal` (chọn `KDVT - Hóa đơn bán hàng`), `Sale Order Type` (chọn `Hợp đồng mua bán vật liệu xây dựng`), `Customer Contract Project` (chọn `CT Cao tốc Cần Thơ - Hậu Giang Gói thầu ITS 01`).
- Nút thật tên **"Tạo PAKD"** (tiếng Việt, không phải "Create Job Cost Sheet" như `tests/sale_order/test_bao_gia_vlxd_job_cost_sheet.py` giả định — cùng một method `action_create_job_cost_sheet` nhiều khả năng, chỉ khác nhãn hiển thị theo ngôn ngữ, **nhưng chưa xác minh tên `name=` thật qua DOM**, cần `check_test.py`/thăm dò lại trước khi tin tưởng 100%). Mở wizard, bấm xong sinh 1 bản ghi `job.costing`.

**PAKD (`job.costing`):**
- Có field `Business Type` = **Trading** (khớp đúng phạm vi test đã chọn).
- WorkFollow stage thật: **"Lập PAKD › TP Kinh Doanh"**.
- Tab "Materials" tự động có sẵn 1 dòng kéo từ SO (product, planned qty, cost/unit).
- Nút thật: **"Tạo YCMH"** (orange, nổi bật), "Trình Duyệt", "Cập Nhật Cost/Unit", "[HỖ TRỢ] Hiệu Lực", "[HỖ TRỢ] Hủy".
- Bấm "Tạo YCMH" mở wizard **"Material Purchase Requisition"**: `Employee` (tự điền), `Operation Type` (bắt buộc — 2 lựa chọn `Existing Requisition` / `Create a new Requisition`; **chọn bằng chuột không ăn, phải mở dropdown rồi dùng phím mũi tên xuống + không click mới set được giá trị hiển thị** — ghi chú kỹ thuật quan trọng cho code test dùng Playwright), bảng "Job Cost Lines" (bấm "Add a line" rồi chọn dòng vật tư có sẵn). Bấm "Create Requisition" sinh 1 bản ghi `material.purchase.requisition`.

**YCMH (`material.purchase.requisition`):**
- Có field `Business Type` = Trading (kế thừa từ PAKD/SO).
- WorkFollow stage thật: **"Lập YCVT › CV Cung Ứng"** — khớp đúng mục 9.9.
- **Bắt buộc trước khi Trình Duyệt** (dấu `*` đỏ): `Responsible` (chọn nhân viên), `Requisition Deadline` (ngày).
- Nút thật: **"Trình Duyệt"**, "[HỖ TRỢ] Chuyển CV Cung Ứng".
- **⚠ Phát hiện mới, chặn test tự động (chưa có cách vượt qua tự động)**: bấm "Trình Duyệt" (kể cả khi đã điền đủ Responsible + Requisition Deadline) bị Odoo từ chối với hộp thoại "Invalid Operation — KẾT QUẢ KIỂM TRA PR EPR04417: ❌ Chưa đính kèm file đề nghị / tờ trình. Anh/chị cần đính kèm file." Tức là **YCMH bắt buộc có file đính kèm (đề nghị/tờ trình) trong chatter trước khi trình duyệt** — một ràng buộc nghiệp vụ không có trong tài liệu trước đó. **Chưa thử đính kèm file thật** (cần `javascript_tool`/`file_upload` hoặc test tải lên 1 file PDF/ảnh giả qua chatter paperclip) — đánh dấu `@pytest.mark.assumption("V16")` trong code test và để người dùng xác nhận quy trình đính kèm file chuẩn (loại file, nội dung tối thiểu) trước khi hoàn thiện bước này.

**Chưa thăm dò được trong phiên này** (do bị chặn ở bước đính kèm file): nút/API thật của CV Cung Ứng duyệt → "Hoàn Thành Cung Ứng" → "Tạo PO" → PO → nhập kho → hóa đơn mua → Confirm SO (muộn) → xuất kho → hóa đơn bán nháp → đối soát. Các bước này viết trong code test theo tên đã biết từ mục 9.6/9.9 (ví dụ `Hoàn Thành Cung Ứng`, `Tạo PO`, `Tạo Xuất Kho`, `Tạo Đề Nghị Tạm Ứng` — tên nút quan sát được trong mục 9.8) và đánh dấu `@pytest.mark.assumption` cho từng bước chưa chạy thật.

### 9.11. Đọc read-only một YCMH/PO thật đã qua CV Cung Ứng — trả lời một phần V07, V08, V11 (08/12/2026)

**Nguồn:** không thao tác (chỉ `search_read`/`read` qua RPC và mở form để chụp màn hình) trên `EPR04416` (id 9583, công ty 1, Trading — cùng bản ghi đã thăm dò ở mục 9.7/9.8) và PO `P04938` (id 32821) sinh ra từ nó. Không bấm nút nào trên 2 bản ghi này vì chatter của `EPR04416` đang có 2 hoạt động "workflow needs your approval! Trình Duyệt" thật, hạn 2 ngày, giao cho `ĐOÀN DUY THỊNH` và `Lê Đức Minh Tùng (Xboss)` — tức đây là việc thật của người khác trong hệ thống test, không phải dữ liệu rảnh để tự do bấm.

**Xác nhận file đính kèm YCMH (trả lời thêm cho V16):** `EPR04416` có đúng 1 `ir.attachment`, tên file `1C26TDA_00000066_0301429113.pdf` (mimetype PDF). Theo đúng quy ước đặt tên số hóa đơn/ký hiệu đã thấy ở `BillData.serial` trong `po_completion.py` (ví dụ `1C26TTD`), nhiều khả năng đây là **file báo giá/hóa đơn của nhà cung cấp** đính kèm làm căn cứ xin mua, không phải một "tờ trình nội bộ" tự soạn. Cần hỏi người dùng: để qua được "Trình Duyệt" trong test tự động, có được phép đính kèm 1 file PDF giả (test tự sinh, không có nội dung thật) hay bắt buộc phải là file có nội dung hợp lệ?

**YCMH ở stage "CV Cung Ứng" (sau khi đã qua Trình Duyệt thật):**
- Nút thật trên thanh trạng thái: **"Hoàn Thành Cung Ứng"** (xanh dương), **"Hủy"**, **"Tạo Đề Nghị Tạm Ứng"** (cam), **"Tạo PO"** (cam), **"Tạo Xuất Kho"** (cam) — tất cả đều `name="workflow_buttons_action"`, chỉ phân biệt bằng nhãn.
- Smart button "PO" đang = 1 (đã dùng "Tạo PO" một lần, sinh ra `P04938`); "Receipts" = 0, "Picking" = 0 (PO còn draft nên chưa có nhập kho).
- **Kết luận quan trọng:** "Tạo PO" bấm được ngay khi đang ở stage CV Cung Ứng (không cần đợi "Hoàn Thành Cung Ứng" trước) — khác với cách đọc sơ đồ ở mục 9.9 (dễ hiểu nhầm "Hoàn Thành Cung Ứng" là bước bắt buộc trước khi có PO).

**PO sinh từ "Tạo PO" (`purchase.order`, trả lời V07):**
- **Phát hiện lớn, sửa lại giả định cũ:** PO sinh ra từ YCMH **cũng chạy qua WorkFollow riêng của chính nó**, KHÔNG phải cặp nút chuẩn Odoo `button_confirm`/`button_approve` như `tests/mua_hang_rfq_den_thanh_toan` giả định (`[Giả định M2]`/`[Giả định M3]` của file đó). Thanh trạng thái thật của `P04938`: **"Lập YCBG › Trưởng phòng › Đã Duyệt"** (khác tên vai trò so với SO — SO là "TP KDVT", PO là "Trưởng phòng" — nhưng cùng mô hình 3 bước). Nút thật ở stage "Lập YCBG": **"Trình Duyệt"** (`name=workflow_button_action`), **"Chuyển Về Duyệt"**, **"[HỖ TRỢ] Hủy"** (2 nút sau `name=workflow_buttons_action`).
- PO được "Tạo PO" tự động điền sẵn: `partner_id` (Vendor, lấy từ Vendors trên YCMH), `journal_id` (Billing Journal = "Hóa đơn mua hàng - KDVT"), `date_order` (Order Deadline), `picking_type_id` (Deliver To = "102: Nhập kho CCDC - Dự Án"), `business_type` = Trading, `custom_requisition_id` trỏ ngược về YCMH, dòng `order_line` lấy từ dòng vật tư YCMH (sản phẩm, số lượng, đơn giá, Analytic Distribution). Trạng thái Odoo chuẩn (`state`) vẫn `"draft"` cho đến khi PO's WorkFollow riêng đi hết "Đã Duyệt" (chưa quan sát được bước này chuyển `state` sang gì — cần thăm dò thêm, có thể vẫn cần `button_confirm` sau khi WorkFollow duyệt xong, hoặc WorkFollow tự gọi `button_confirm`).
- Field kỹ thuật xác nhận bằng `fields_get`: `journal_id` ("Billing Journal"), `date_order` ("Order Deadline"), `picking_type_id` ("Deliver To"), `custom_requisition_id` ("Requisitions", liên kết PO → YCMH), `business_type`.

**Còn lại CHƯA thăm dò được** (vì không muốn bấm vào việc thật của đồng nghiệp): kết quả Trình Duyệt PO đi về đâu khi được duyệt hết (state chuyển ra sao, nút nào xuất hiện tiếp — nhập kho tự sinh lúc nào), "Hoàn Thành Cung Ứng" làm gì khác với việc chỉ tạo PO, "Tạo Xuất Kho" và "Tạo Đề Nghị Tạm Ứng" dùng khi nào. Cần tạo một YCMH/PO của riêng bộ test (không phải bản ghi đang có người chờ duyệt) để thăm dò tiếp — tức là phải giải quyết xong việc đính kèm file ở `EPR04417` trước.

### 9.12. Đi hết EPR04417 thật: Trình Duyệt → CV Cung Ứng → Tạo PO → Duyệt PO → nhập kho → hóa đơn mua nháp (08/12/2026)

**Nguồn:** thao tác thật (không chỉ đọc) trên chính `EPR04417` (id 9586) — bản ghi của bộ test, không phải của đồng nghiệp. Người dùng tự đính kèm 1 file (`Hóa đơn số 2847.pdf`) vào chatter của `EPR04417` thay vì để Claude tự tạo file giả; ngay sau đó "Trình Duyệt" chạy được bình thường — **trả lời dứt điểm V16**: chỉ cần ir.attachment đếm được ≥ 1 trên bản ghi, Odoo không kiểm tra nội dung file.

**Kết quả từng bước, với id/tên thật để viết test:**

1. **Trình Duyệt YCMH** → chuyển `Lập YCVT → CV Cung Ứng` (giống hệt `EPR04416`). Log ghi `New → Approved (State)`.
2. **"Tạo PO"** bấm ngay ở stage CV Cung Ứng, mở wizard **"Request MPR Lines"** (model chưa tra tên kỹ thuật, nhưng cấu trúc: field `Vendors` bắt buộc — gõ tên rồi chọn từ dropdown gợi ý theo `product.supplierinfo` của sản phẩm (ví dụ `THEP000340` → NCC mặc định "CHI NHÁNH CÔNG TY TNHH MARUBENI–ITOCHU STEEL VIỆT NAM TẠI THÀNH PHỐ HỒ CHÍ MINH", lấy qua `product.product.seller_ids`/`product.supplierinfo`); bảng `MPR Lines` bấm "Add a line" → dialog "Add: MPR Lines" chọn đúng 1 dòng có sẵn (checkbox + "Select"); bấm **"Request"** → hiện hộp thoại "Confirmation" ("If you create purchase order, blanket order just apply to this purchase order has same vendor.") → bấm **"Ok"** → sinh 1 `purchase.order` mới (ở đây là **P04943**, id 32833), smart button "PO" trên YCMH tăng lên 1.
3. **PO mới sinh còn thiếu 1 ô bắt buộc**: `Billing Journal` (trống, phải tự chọn — ở đây chọn "Hóa đơn mua hàng - KDVT"; khác với `P04938` cũ đã có sẵn field này, có thể do khác NCC/khác cấu hình journal theo NCC). Các ô khác tự điền sẵn: Vendor, Order Deadline, Deliver To, Business Type=Trading, dòng vật tư (copy từ YCMH, Unit Price = 0 vì `product.supplierinfo` không có giá ở đây).
4. **"Trình Duyệt" trên PO** → mở wizard **"Assign Responsible"**: `Assign To` (bắt buộc, chọn 1 `res.users`), `Due Date` (mặc định hôm nay + 3 ngày), `Additional Note` → bấm **"Confirm"** → PO chuyển `Lập YCBG → Trưởng phòng`, nút đổi thành **"Duyệt"** / **"Trả Về"** / **"[HỖ TRỢ] Hủy"`.
5. **"Duyệt"** (không wizard, không hộp thoại) → PO chuyển thẳng `Trưởng phòng → Đã Duyệt` **và tự động khoá luôn** (`RFQ → Locked` trong log; `state` qua RPC đọc được là **`"done"`**, không dừng ở `"purchase"` như Odoo chuẩn — WorkFollow tự gọi hết `button_confirm` + khoá đơn khi duyệt xong cấp cuối). Tiêu đề form đổi từ "Request for Quotation" sang "Purchase Order". Sinh ngay 1 `stock.picking` (nhập kho), smart button "Receipt" = 1.
6. **Nút thật ở trạng thái PO "Đã Duyệt"**: **"Hoàn Thành"**, "Tạo Đề Nghị Tạm Ứng", **"Ghi Nhận Hóa Đơn (Dịch Vụ)"**, "[HỖ TRỢ] Trả về YCBG", "[HỖ TRỢ] Hủy", dropdown **"Nhập Hóa Đơn (OCR)"**, **"Ghi Nhận Hóa Đơn (Nhập Kho)"**.
7. **Nhập kho**: mở Receipt (`102/IN/260129841`, id 67396) — đây là `stock.picking` **chuẩn Odoo, không qua WorkFollow** (statusbar Draft/Ready/Done thường, nút `Validate`/`Print`/`Print Labels`/`Cancel`). Bấm **Validate** → `Ready → Done` ngay, không hộp thoại nào chặn (không cần xác nhận ngày khác như `po_completion.receive()` có xử lý cho trường hợp khác).
8. **Hóa đơn mua nháp**: quay lại PO, bấm **"Ghi Nhận Hóa Đơn (Nhập Kho)"** → wizard **"Create Invoices from Transfers"**: bắt buộc chọn **`Transfers`** (m2o/m2m trỏ đến phiếu nhập vừa Validate — bấm "Create Invoices" khi chưa chọn bị chặn bởi "Invalid Operation: Select at least one transfer or return."); chọn xong bấm **"Create Invoices"** → sinh 1 `account.move` (Draft Bill, ở đây id **579104**), state **`draft`**. Nút thật xác nhận qua DOM: **`action_post`** (nhãn "Confirm"), `button_cancel` (nhãn "Cancel") — **đây lại là luồng chuẩn Odoo, không phải WorkFollow** (khác hẳn SO/PAKD/YCMH/PO ở các bước trước). Theo đúng mô tả gốc của nhiệm vụ, bộ test **dừng ở đây, không bấm Confirm/action_post** — hóa đơn mua giữ nguyên trạng thái nháp.

**Kết luận quan trọng cho thiết kế test (trả lời V06/V07/V08):**
- PO và YCMH dùng WorkFollow riêng (tên nút theo nhãn hiển thị, không theo `name=` cố định — xem mục 9.11); nhưng **nhập kho (stock.picking) và hóa đơn mua (account.move) là luồng Odoo chuẩn**, dùng đúng các hàm có sẵn trong `testing/po_completion.py` (`receive`, `bill`, `_click_status_button`, `_wait_state`...) — không cần viết lại.
- `"Tạo PO"` chỉ xong một nửa: PO sinh ra thiếu `journal_id`, bộ test phải tự kiểm tra và điền nếu trống (không được giả định luôn có sẵn như `P04938`).
- Thứ tự thật đã chạy: Trình Duyệt YCMH → Tạo PO → (điền Billing Journal nếu thiếu) → Trình Duyệt PO (wizard Assign Responsible) → Duyệt PO (tự khoá, tự tạo receipt) → Validate receipt → Ghi Nhận Hóa Đơn (Nhập Kho) (wizard chọn Transfers) → dừng ở Draft Bill.

**Bản ghi thật để lại trong database (công ty 1, Trading) sau phiên này**, dùng làm tham chiếu khi viết test: BO **BO043** (id 138, Open) → SO **S03668** (id 14551, vẫn draft theo V02) → PAKD **COST-SHEET/02947** (id 7615) → YCMH **EPR04417** (id 9586, CV Cung Ứng) → PO **P04943** (id 32833, done) → Receipt **102/IN/260129841** (id 67396, Done) → Vendor Bill nháp id **579104**.

**Còn lại CHƯA thăm dò** (chuyển sang pha tiếp theo): Confirm SO muộn (V02), xuất kho (delivery), hóa đơn bán nháp (customer invoice, không ghi sổ), đối soát tồn kho.

### 9.13. SO không có nút Confirm trực tiếp; PAKD có 4 cấp duyệt, tài khoản test kẹt ở cấp 3 (08/12/2026)

**Nguồn:** thao tác thật trên `S03668` (id 14551) và `COST-SHEET/02947` (id 7615), vẫn là bản ghi của bộ test.

**SO `S03668` không tự Confirm được ngay** (trả lời một phần V02): dù PO/nhập kho/hóa đơn mua đã xong, statusbar của SO **chỉ có 2 nút**: `workflow_buttons_action` nhãn **"Tạo PAKD"** (hiện khi `x_workflow_vstate` ∈ {435, 437}) và **"Xem Trước"** (chỉ mở link portal xem báo giá, không liên quan phê duyệt — đã bấm thử, vô hại). **Không có `action_confirm` nào trong DOM**, kể cả ẩn. Nghĩa là: trước khi có một "Confirm Order" thật, SO phải tự đi hết WorkFollow riêng của nó (`Lập YCBG → TP KDVT → Đã Duyệt`, xem mục 9.10) — hiện SO vẫn đứng yên ở `Lập YCBG` dù đã tạo xong PAKD/YCMH/PO/nhập kho/hóa đơn mua từ nó. Rất có thể nút Trình Duyệt thật của SO chỉ xuất hiện sau khi PAKD của nó đã được duyệt xong tới cấp cuối (xem phát hiện bên dưới) — **chưa xác minh được quan hệ nhân quả này, chỉ quan sát được hiện tượng**.

**PAKD có 4 cấp duyệt thật, không phải 1 như mục 9.6 giả định**: `Lập PAKD → TP Kinh Doanh → Giám Đốc Cung Ứng & KDVT → Đã Hiệu Lực`. Đã bấm "Trình Duyệt" (wizard "Assign Responsible" giống PO) rồi "Duyệt" được 1 lần (`Lập PAKD → TP Kinh Doanh`, state `Draft → Confirmed`). Ở cấp "TP Kinh Doanh" bấm "Duyệt" lần nữa thì PAKD tự chuyển tiếp sang cấp **"Giám Đốc Cung Ứng & KDVT"** — nhưng **tài khoản test hiện tại không có vai trò này** (nút "Duyệt" biến mất, chỉ còn **"[HỖ TRỢ] Hiệu Lực"**, điều kiện ẩn đòi `x_wf_role_ids` chứa role 244 hoặc 274 mà tài khoản không có). Đây là **giới hạn phân quyền thật của tài khoản test**, không phải lỗi: cần tài khoản có vai trò "Giám Đốc Cung Ứng & KDVT" (hoặc dùng nút hỗ trợ dành cho IT/test, "[HỖ TRỢ] Hiệu Lực" — chưa thử vì không chắc tác dụng phụ của nút "HỖ TRỢ" này) để đi tiếp PAKD → "Đã Hiệu Lực", rồi mới biết SO có tự mở khoá "Trình Duyệt" hay không.

**Việc cần quyết định trước khi viết test cho bước Confirm SO**: dùng tài khoản nào để duyệt hết 4 cấp PAKD (hỏi người dùng có tài khoản/role nào có đủ quyền "Giám Đốc Cung Ứng & KDVT" trên môi trường test không), hay bộ test chấp nhận dừng ở "Đã hết quyền duyệt tiếp" và coi bước Confirm SO là ngoài phạm vi tự động hoá (ghi assumption, có `pytest.skip` lý do rõ).

### 9.14. Duyệt xong PAKD (đổi vai trò "[XL] Giám đốc CƯ") nhưng SO vẫn không mở khoá — nghi ngờ sai workflow áp dụng cho công ty 1 (08/12/2026)

**Nguồn:** người dùng tự đổi vai trò widget `o_switch_profile_menu` sang **"[XL] Giám đốc CƯ"** (xem mục 9.6/250). Với vai trò này, PAKD `COST-SHEET/02947` hiện nút **"Duyệt"** ở cấp "Giám Đốc Cung Ứng & KDVT" → bấm xong, PAKD đi hết 4 cấp, về **"Đã Hiệu Lực"**, state `Confirmed → Approved`.

**Nhưng mở lại SO `S03668` ngay sau đó: statusbar KHÔNG đổi** — vẫn chỉ "Tạo PAKD"/"Xem Trước", `x_workflow_vstate` vẫn `"435"` ("Lập YCBG"), `x_wf_role_ids` của bản ghi chỉ có `[268]`. Tức là **PAKD duyệt xong không tự mở khoá bước tiếp theo của SO** — trái với suy đoán ở mục 9.13.

**Phát hiện đáng ngờ khi mở định nghĩa workflow của SO** (`workflow.base`, tìm bằng `model_id.model = sale.order`, ra 4 bản ghi: id 23 "Sales Contracts (Hợp đồng AB)", id 44 "[CC1-QT-CU-01] Lập Đơn bán hàng", id 45 "[CC1-QT-KSCPHĐ-05]...", id 53 "[Trading] Quy trình SO"): mở form `workflow.base` id **53** ("[Trading] Quy trình SO", tưởng là đúng cái đang áp cho SO này) thì ô **Domain** hiện **"Company is in (Inaccessible/missing record ID: 7) → 0 record(s)"** — nghĩa là domain của định nghĩa này đang giới hạn theo **công ty 7**, không phải công ty 1 (nơi `S03668` thuộc về, `cids=1`). Not match → **"[Trading] Quy trình SO" (id 53) nhiều khả năng KHÔNG phải workflow thật đang áp dụng cho SO công ty 1**, dù tên gọi trùng khớp hoàn hảo với ngữ cảnh Trading đang test.

**Không đọc được 3 bản ghi `workflow.base` còn lại (id 23/44/45)** qua RPC khi đang ở `cids=1` — bị lỗi server (`ValueError`, có thể do chính các bản ghi đó thuộc công ty khác, không đọc được chéo công ty qua JSON-RPC thông thường). Cần người có quyền admin đa công ty mở trực tiếp 1 trong 3 bản ghi này (có thể phải chuyển `cids` sang công ty tương ứng) để tìm đúng workflow áp cho SO công ty 1, rồi mới xác định chính xác bước/role nào mở khoá `Lập YCBG → TP KDVT`.

**Kết luận tạm thời — việc cần người dùng xác nhận trước khi viết test cho bước Confirm SO**: Hiện chưa biết chắc workflow nào thật sự đang áp cho SO công ty 1, nên chưa biết cách hợp lệ để mở khoá bước tiếp theo (có thể cần một role/wizard khác hẳn PAKD, không liên quan gì đến việc PAKD đã duyệt xong). Đề xuất: người dùng tự mở app WorkFollow, lọc theo `Model = sale.order` và xem bản ghi nào có domain khớp công ty 1 (CÔNG TY CỔ PHẦN XÂY DỰNG SỐ 1, id 1), hoặc cho biết trực tiếp tên/role đúng để Trình Duyệt SO — tránh việc bộ test tự đoán rồi viết sai.

### 9.15. Giải pháp thật: đổi vai trò widget `o_switch_profile_menu` là đủ, không cần tra WorkFollow (08/12/2026)

**Nguồn:** người dùng chỉ dẫn trực tiếp: không cần mở app WorkFollow, chỉ cần đổi vai trò ở góc trên bên phải (widget đã ghi ở mục 9.6/9.11) sang đúng vai trò cần duyệt ở từng bước. Đây là cách làm chuẩn, đơn giản hơn hẳn việc tra domain workflow.

**Thứ tự vai trò đã dùng thành công cho toàn bộ chuỗi còn lại:**
1. **"[XL] Giám đốc CƯ"**: duyệt nốt PAKD từ cấp "Giám Đốc Cung Ứng & KDVT" → "Đã Hiệu Lực" (bấm "Duyệt", không có wizard).
2. **"[TM] CV Kinh Doanh"**: mở khoá nút **"Trình Duyệt"** trên SO (`S03668`) — SO lúc này mới hiện nút này, khác hẳn 2 vai trò dùng trước (khớp đúng tên "TP KDVT"/"Kinh Doanh" trong tên stage).

**SO cần điền đủ "Phân bổ phân tích" (Analytic Distribution) 100% cho cả 4 plan bắt buộc của `sale_order` (business_domain, xem mục 9.14) trước khi Trình Duyệt được** — nút "Update Analytic" ở header KHÔNG tự áp xuống dòng; phải click trực tiếp vào ô Analytic Distribution của dòng `sale.order.line` rồi điền từng plan:
   - Business Units: `[KD01] Kinh doanh: Vật tư xây dựng`
   - Business Plans: `[KK99] Hoạt động khác` (không có mã nào khớp đúng nghiệp vụ Trading trong danh sách — toàn mã dự án Xây lắp; dùng "Hoạt động khác" làm giá trị catch-all tạm, **cần người dùng xác nhận đây có phải lựa chọn đúng cho báo giá Trading hay không**)
   - Departments: `[100331310] PHÒNG CUNG ỨNG & KDVT`
   - Revenue Items: `[DT201] Doanh thu bán Thép`

**Sau khi điền đủ, Trình Duyệt → Duyệt (TP KDVT) → SO tự nhảy thẳng tới "Đã Duyệt", tự Lock, tự Confirm Order (Odoo `state` chuẩn), và tự sinh 1 Delivery (`stock.picking`, xuất kho)** — đúng mô hình giống PO ở mục 9.12 (WorkFollow tự gọi hành động Odoo chuẩn khi duyệt xong cấp cuối). Nút mới sau khi Confirm: **"Hoàn Thành"**, **"Tạo Hóa Đơn (Dịch Vụ)"**, **"Tạo PAKD"**, **"Tạo Hóa Đơn (Xuất Kho)"**.

**Xuất kho (`stock.picking` 102/OUT/26014733, id 67397) — luồng Odoo chuẩn, không WorkFollow, nhưng vướng 2 lớp kiểm tra khác với nhập kho:**
1. Validate thẳng bị chặn: *"You cannot validate a transfer if no quantities are reserved. To force the transfer, encode quantities."* → phải tự gõ tay cột **Quantity** = số lượng demand (không có nút ép buộc khác).
2. Validate lần 2 bị chặn bởi **cùng lỗi "100% analytic distribution"** nhưng domain khác: `stock.picking`/dòng di chuyển dùng **business_domain = "general"**, đòi đủ **5 plan** (Revenue Items, Cost Items, Business Units, Business Plans, Departments — nhiều hơn SO 1 plan, có thêm **Cost Items**). Dòng demand tự có sẵn Departments (kéo từ Project), còn lại phải tự điền; **Cost Items không có mã nào hợp lý cho Trading** (toàn mã `[XL0xx]` của Xây lắp) — tạm dùng `KDTC - Ký quỹ` chỉ để vượt qua validate, **cần người dùng xác nhận mã Cost Items đúng cho giao dịch Trading, hoặc liệu plan "Cost Items" có nên bắt buộc với xuất kho Trading hay không (có thể là một lỗi cấu hình `account.analytic.applicability` cho business_domain=general, áp luôn cho mọi loại hình)**.
3. Validate lần 3 bị chặn: **"You need to supply a Lot/Serial Number for product: [THEP000340]..."** vì sản phẩm này được theo dõi theo lô. Vào **"Detailed Operations"** (`stock.move.line`), ô **Lot/Serial Number** có sẵn gợi ý **đúng lô vừa nhập kho ở mục 9.12** (`P04943-260129841`, đặt tên theo PO đã nhập) — chọn lô này, Save, quay lại Validate.
4. **Validate lần 4 bị chặn bởi lỗi tồn kho âm**: *"You cannot validate this stock operation because the stock level of the product '[THEP000340]...' would become negative (-10.0) on the stock location '102/Tồn kho hàng hóa' and negative stock is not allowed for this product and/or location."* — **Phát hiện quan trọng**: phiếu **nhập kho** ở mục 9.12 nhập hàng vào địa điểm **"102/Tồn kho CCDC - CNTT"** (lấy từ `Deliver To` của PO, một kho công cụ/dụng cụ theo dự án), trong khi phiếu **xuất kho** của SO lại lấy hàng từ **"102/Tồn kho hàng hóa"** (kho hàng hoá chung) — **hai địa điểm tồn kho khác nhau, không liên thông**, nên dù đã nhập đủ 10 Kg, kho "hàng hóa" vẫn hiển thị 0 và xuất kho bị chặn. **Chưa giải quyết được bước này trong phiên này** — cần người dùng xác nhận: có cần một phiếu chuyển kho nội bộ (internal transfer) từ "CCDC - CNTT" sang "hàng hóa" trước khi xuất bán không, hay đây là lỗi cấu hình `Deliver To` mặc định của PO (lẽ ra phải trỏ thẳng vào "Tồn kho hàng hóa" cho hàng hoá Trading mua về để bán lại, không phải kho CCDC).

**Tổng kết các điểm còn treo, cần người dùng quyết định trước khi hoàn thiện test cho các bước Confirm SO/xuất kho:**
- Business Plans `[KK99] Hoạt động khác` và Cost Items `KDTC - Ký quỹ` có phải giá trị đúng cho nghiệp vụ Trading, hay cần tạo thêm mã phân tích riêng cho Trading?
- Địa điểm kho "CCDC - CNTT" (nhập từ PO) và "hàng hóa" (xuất bán) khác nhau — cần bước chuyển kho nào ở giữa, hay sửa `Deliver To` mặc định của PO?
- Có nên coi việc "Cost Items" bắt buộc 100% trên `stock.picking` (business_domain=general) là đúng, hay đây là lỗi cấu hình cần báo cho đội vận hành Odoo?
