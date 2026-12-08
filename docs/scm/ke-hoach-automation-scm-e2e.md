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
