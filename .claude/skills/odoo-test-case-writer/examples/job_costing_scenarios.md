# Ví dụ: Job Costing (Dự toán chi phí - PAKD, `job.costing`)

Bản nháp làm từ `XB-KNOWLEDGE/docs/du_an_thi_cong/models/job_costing.md` (cap_nhat 2026-11-26),
**chưa kiểm chứng trên Chrome**. Mọi `<xác minh>` phải được thay bằng giá trị thật ở bước 2 trước
khi viết code. Khi làm thật, chép file này sang `tests/job_costing/scenarios.md` và hoàn thiện.

## 1. Đọc tài liệu: những gì lấy được

| Mục tài liệu | Nội dung chính | Dùng cho |
|---|---|---|
| Cấu hình trước khi dùng | Menu Jobs ‣ Job Costs ‣ Job Cost Sheets; số tự cấp `COST-SHEET/` + 5 chữ số; bắt buộc Tên, Khách hàng, Customer Invoice Billable Method | `menus/job_costing.json`, JC-02, JC-01 |
| Quy trình | Draft → Đã xác nhận → Approved → Hoàn tất; Cancel từ draft/confirm/approve; Reset to Draft từ Canceled | JC-01, JC-03 |
| Nhập liệu / Giá trị tự động điền | Mặc định: State Draft, Labour Qty Option Generic, Billable Method "Based On Actual Vendor Bill Qty", Loại hình dịch vụ Xây lắp, Mẫu bản in "PAKD Vật tư khác"; đổi Dự án → điền Khách hàng, Job Order; Done ghi Closed Date | JC-01, JC-05 |
| Nhập liệu (tự tính) | Total Cost = Total Material + Total Labour + Total Overhead | JC-06 |
| Sửa và xóa theo trạng thái | Name, Mô tả, Dự án, Khách hàng, Direct Materials/Labours/Overheads khóa khi khác Draft | JC-04 |
| Nút bấm | Create Revision, Create PR (quyền purchase requisition user), Update Quotation (chỉ Approved, có hỏi "Update Sale Price?") | JC-07, JC-08 |
| Quy tắc chặn | Create PR với vật tư không tick Can be Purchased → "Can't create a new Purchase Requisition with the material which has not marked as Can be Purchased" | JC-08 |
| Phân quyền | Administrator đủ quyền; user chỉ xem | JC-09 |
| Kịch bản minh họa | Tạo revision; hủy rồi đưa về nháp rồi đi hết luồng | JC-03, JC-07 |

## 2. Điểm phải xác minh trên Chrome (tài liệu mâu thuẫn hoặc thiếu)

| # | Tài liệu nói | Vì sao nghi ngờ | Cách xác minh |
|---|---|---|---|
| 1 | Mục Hướng dẫn: Create Invoice khi state **không phải** confirm/approve/done. Mục Nút bấm: nút **ẩn khi không thuộc** các state đó | Hai mục ngược nhau | Đoạn C: thuộc tính `invisible` của nút |
| 2 | Name khóa từ "Đã xác nhận" (mục Sửa và xóa) nhưng mục Nhập liệu nói khóa khi thuộc [Approved, Done, Canceled] | Lệch một state | Đoạn C: `readonly` của field `name`; mở form ở state confirm |
| 3 | Create Revision "hiện khi state Next Revision" | Next Revision là trường, không phải state | Đoạn C: `invisible` của nút |
| 4 | Create PR "ẩn khi State khác Draft" nhưng Hướng dẫn nói "trạng thái khác Dự thảo" | Ngược nhau | Đoạn C |
| 5 | "Hệ thống sinh bút toán Nợ/Có" khi Reset/Done | Dự toán thường không sinh bút toán | Không assert; hỏi BA |
| 6 | Giá trị kỹ thuật state: thấy `draft, confirm, approve` trong điều kiện Cancel; `done`, `cancel` chưa thấy | Thiếu | Đoạn B: `selection` của `state` |
| 7 | Tên kỹ thuật: Khách hàng, Billable Method, Direct Materials/Labours/Overheads, Closed Date, Number, Revision | Tài liệu chỉ có nhãn | Đoạn B |
| 8 | Ô bắt buộc trên dòng Direct Materials ("theo điều kiện trên màn hình") | Không rõ | Mở form mới, thêm dòng trống, bấm Lưu, đọc ô đỏ, Discard |

## 3. Danh sách test case đề xuất

| Mã | Hàm test | Tiêu đề | Loại | Ưu tiên |
|---|---|---|---|---|
| JC-01 | `test_create_confirm_approve_done_job_costing` | Lập, xác nhận, phê duyệt và hoàn tất dự toán | Luồng chính | Cao |
| JC-02 | `test_job_costing_requires_customer` | Bắt buộc chọn khách hàng | Âm | Cao |
| JC-03 | `test_cancel_and_reset_job_costing` | Hủy dự toán đã phê duyệt rồi đưa về nháp | Trạng thái | Cao |
| JC-04 | `test_job_costing_locked_after_confirm` | Khóa thông tin sau khi xác nhận | Trạng thái | Cao |
| JC-05 | `test_job_costing_defaults_from_project` | Giá trị mặc định và tự điền theo dự án | Mặc định | TB |
| JC-06 | `test_job_costing_total_cost` | Tổng chi phí bằng vật tư + nhân công + chi phí chung | Công thức | Cao |
| JC-07 | `test_create_revision_job_costing` | Tạo bản sửa đổi | Luồng phụ | TB |
| JC-08 | `test_create_pr_rejects_non_purchasable_material` | Chặn tạo PR với vật tư không được mua | Âm | TB |
| JC-09 | `test_readonly_user_cannot_create_job_costing` | Phân quyền chỉ đọc | Phân quyền | TB |

## 4. Chi tiết (mẫu cho 3 case đầu; các case còn lại viết cùng khuôn)

### JC-01 — Lập, xác nhận, phê duyệt và hoàn tất dự toán

- Nguồn: Quy trình; Hướng dẫn thao tác; Giá trị tự động điền
- Tiền điều kiện: có dự án test (`ODOO_TEST_PROJECT`), khách hàng PWTEST, 1 vật tư PWTEST
- Dữ liệu: vật tư 100 bao x 95.000 đ; nhân công 20 công x 450.000 đ; chi phí chung 1 x 2.000.000 đ
- Các bước:
  1. Mở Job Cost Sheets
  2. Tạo dự toán — nhập Name, Khách hàng, Billable Method
  3. Thêm chi phí vật tư, nhân công, chi phí chung
  4. Lưu dự toán
  5. Xác nhận dự toán — bấm Confirm
  6. Phê duyệt dự toán — bấm Approve
  7. Hoàn tất dự toán — bấm Done
- Kết quả mong đợi:
  - Sau lưu: Number bắt đầu `COST-SHEET/`, state `draft`
  - Tổng: 9.500.000 + 9.000.000 + 2.000.000 = 20.500.000 đ (khớp form và RPC)
  - Sau Confirm/Approve/Done: state `<xác minh: confirm/approve/done>`
  - Sau Done: Closed Date = ngày hôm nay
- Không assert: bút toán Nợ/Có (điểm 5)

### JC-02 — Bắt buộc chọn khách hàng

- Nguồn: Cấu hình trước khi dùng (ô bắt buộc)
- Các bước: Mở Job Cost Sheets → bấm New, nhập Name, để trống Khách hàng → Lưu
- Kết quả: Odoo không lưu; ô `<xác minh: partner_id>` tô đỏ; không có bản ghi mới

### JC-03 — Hủy dự toán đã phê duyệt rồi đưa về nháp

- Nguồn: Quy trình; Kịch bản minh họa "hủy dự toán và đưa về bản nháp"
- Các bước: tạo như JC-01 bước 1–4 → Confirm → Approve → Cancel → Reset to Draft
- Kết quả: state lần lượt `confirm`, `approve`, `<xác minh: cancel>`, `draft`; nút Reset to Draft chỉ hiện khi đã hủy

## 5. Khung khai báo cho tests/job_costing/test_job_costing.py

Chỉ là khung: thay `<xác minh>` sau bước 2, giữ nguyên thứ tự và banner theo `references/header-rules.md`.

```python
# =====================================================================================
#                     KHAI BÁO DỮ LIỆU TEST  —  tester chỉ cần sửa ở phần này
# =====================================================================================
# Nghiệp vụ: phòng dự án lập dự toán chi phí (PAKD) cho công trình, trình duyệt và tất toán.
#
# --- 1. MASTER DATA --------------------------------------------------------------------
# Bộ test tự tạo các bản ghi dưới đây trước khi chạy và xoá lại sau khi chạy xong.
# Tên thực tế trên Odoo = "<PWTEST-xxxxxxxxxxxx> " + name; tiền tố giúp nhận biết dữ liệu
# test và không lẫn với dữ liệu thật.
# Dự án dùng bản ghi có sẵn, khai báo ở ODOO_TEST_PROJECT trong common.env.

# Khách hàng / chủ đầu tư (res.partner)
CUSTOMER = {"name": "Công ty CP Đầu tư Xây dựng An Phú", "customer_rank": 1}

# Vật tư (product.template): xi măng tính theo bao
MATERIAL = {"name": "Xi măng PCB40 (bao 50kg)", "default_code": "VT-XM40",
            "detailed_type": "product", "standard_price": Decimal("95000"),
            "purchase_ok": True}

# Nhân công (product.template): công thợ nề
LABOUR = {"name": "Nhân công thợ nề (công)", "default_code": "NC-NE",
          "detailed_type": "service", "standard_price": Decimal("450000")}

# Chi phí chung (product.template)
OVERHEAD = {"name": "Chi phí lán trại", "default_code": "CPC-LT",
            "detailed_type": "service", "standard_price": Decimal("2000000")}

# Dự toán (job.costing): giá trị nhập trên form
JOB_COST = {"name": "Dự toán thi công phần thô Block A",
            "<xác minh: billable_method>": "<xác minh>",   # Based On Actual Vendor Bill Qty
            }

# --- 2. DỮ LIỆU TỪNG TRƯỜNG HỢP ---------------------------------------------------------
# material_qty / labour_qty / overhead_qty : số lượng từng dòng chi phí
# state_after_save / _confirm / _approve / _done / _cancel : state kỹ thuật mong đợi
# number_prefix   : tiền tố số chứng từ
# expected_error  : đoạn thông báo lỗi mong đợi
# invalid_field   : ô bị tô đỏ khi thiếu
CASE_DATA = {
    # Dự toán phần thô: 100 x 95.000 = 9.500.000 đ; 20 x 450.000 = 9.000.000 đ;
    # 1 x 2.000.000 = 2.000.000 đ; tổng chi phí 20.500.000 đ.
    "test_create_confirm_approve_done_job_costing": {
        "material_qty": 100, "labour_qty": 20, "overhead_qty": 1,
        "number_prefix": "COST-SHEET/",
        "state_after_save": "draft", "state_after_confirm": "confirm",
        "state_after_approve": "approve", "state_after_done": "<xác minh>"},
    # Lưu dự toán khi chưa chọn khách hàng: Odoo báo lỗi và tô đỏ ô này.
    "test_job_costing_requires_customer": {
        "expected_error": "invalid", "invalid_field": "<xác minh: partner_id>"},
    # Dự toán đã phê duyệt bị hủy rồi đưa về nháp để sửa.
    "test_cancel_and_reset_job_costing": {
        "material_qty": 100, "labour_qty": 20, "overhead_qty": 1,
        "state_after_cancel": "<xác minh>", "state_after_reset": "draft"},
}

# --- 3. TIÊU ĐỀ, MÔ TẢ VÀ CÁC BƯỚC CỦA TỪNG TRƯỜNG HỢP (dùng cho tài liệu hướng dẫn) ----
CASES = {
    "test_create_confirm_approve_done_job_costing": (
        "Lập, xác nhận, phê duyệt và hoàn tất dự toán",
        "Lập dự toán có vật tư, nhân công, chi phí chung; tổng chi phí phải khớp ở mọi bước. "
        "Hoàn tất thì hệ thống ghi ngày đóng."),
    "test_job_costing_requires_customer": (
        "Bắt buộc chọn khách hàng",
        "Không lưu được dự toán khi chưa chọn khách hàng."),
    "test_cancel_and_reset_job_costing": (
        "Hủy và đưa về nháp",
        "Dự toán đã phê duyệt có thể hủy, rồi Reset to Draft để sửa lại."),
}

CREATE_STEPS = ["Mở Job Cost Sheets", "Tạo dự toán", "Thêm chi phí", "Lưu dự toán"]

FLOWS = {
    "test_create_confirm_approve_done_job_costing": [
        *CREATE_STEPS, "Xác nhận dự toán", "Phê duyệt dự toán", "Hoàn tất dự toán"],
    "test_job_costing_requires_customer": ["Lưu khi chưa chọn khách hàng"],
    "test_cancel_and_reset_job_costing": [
        *CREATE_STEPS, "Xác nhận dự toán", "Phê duyệt dự toán", "Hủy dự toán", "Đưa về nháp"],
}

# =====================================================================================
#                          HẾT PHẦN KHAI BÁO — bên dưới là code
# =====================================================================================
```
