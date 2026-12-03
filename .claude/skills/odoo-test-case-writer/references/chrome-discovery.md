# Kiểm chứng trên Odoo bằng Claude in Chrome

Mục tiêu: thay mọi `<xác minh>` trong `scenarios.md` bằng giá trị thật, chỉ bằng thao tác đọc.

## Chuẩn bị

1. Nạp skill `anthropic-skills:chrome-browser`, rồi nạp các tool `mcp__claude-in-chrome__*` theo
   hướng dẫn của skill đó.
2. Xem các tab đang mở; mở tab mới tới URL Odoo (URL lấy từ `ODOO_URL` trong `.env` của
   `odoo-playwright` hoặc hỏi người dùng). Nếu trang đăng nhập hiện ra, nhờ người dùng tự đăng
   nhập; không gõ mật khẩu thay người dùng.
3. Hỏi người dùng đây là database test hay thật. Dù là database nào, ở bước này vẫn chỉ đọc.

## Checklist thu thập

| # | Cần biết | Cách lấy |
|---|---|---|
| 1 | Đường dẫn menu và tên app hiển thị | Mở menu theo tài liệu, đọc breadcrumb; hoặc RPC `ir.ui.menu` (đoạn A) |
| 2 | Tên kỹ thuật, kiểu, bắt buộc của từng trường | RPC `fields_get` (đoạn B) |
| 3 | Giá trị kỹ thuật của state và selection | Cùng đoạn B, khóa `selection` |
| 4 | Nút trên header, điều kiện hiện, nhóm quyền | RPC `get_views` dạng form (đoạn C) |
| 5 | Ô bắt buộc trên form (kể cả bắt buộc theo view) | Đoạn C (`required=`) + mở form mới, bấm Lưu khi trống, đọc ô tô đỏ, rồi Discard |
| 6 | Mặc định khi tạo mới | RPC `default_get` (đoạn D) |
| 7 | Dữ liệu master có sẵn để dùng (dự án, khách hàng, vật tư) | RPC `search_read` (đoạn E), hoặc không cần Chrome: `python -m odoo_playwright.testing.master_data` / `OdooRPC().search_read(...)` qua XML-RPC. Ghi điều kiện chọn (không chỉ tên) để viết hàm `find_*`; tên chính xác chỉ đưa vào `common.env` khi cần ghim |
| 8 | Một chứng từ mẫu ở từng state | `search_read` theo `state`; mở form để chụp/đọc nút thực tế hiện ra |
| 9 | Thông báo lỗi nguyên văn | Từ tài liệu mục Quy tắc chặn; xác minh nếu có bản ghi thử ở database test |
| 10 | Quyền của user hiện tại | RPC `check_access_rights` cho read/create/write/unlink |

Đọc màn hình (breadcrumb, nút hiện ra, nhãn ô) bằng tool đọc trang/văn bản của Chrome; dùng ảnh chụp
khi cần xem bố cục. Chạy các đoạn JavaScript dưới đây bằng tool chạy JavaScript trên tab Odoo; phiên
đăng nhập của trình duyệt được dùng lại nên không cần mật khẩu.

## Đoạn JavaScript (chỉ đọc)

Hàm gọi chung, dán trước mỗi đoạn:

```js
const rpc = (model, method, args = [], kwargs = {}) =>
  fetch(`/web/dataset/call_kw/${model}/${method}`, {
    method: "POST", headers: {"Content-Type": "application/json"},
    body: JSON.stringify({jsonrpc: "2.0", method: "call", params: {model, method, args, kwargs}}),
  }).then(r => r.json()).then(r => { if (r.error) throw new Error(r.error.data.message); return r.result; });
```

**A. Menu**

```js
await rpc("ir.ui.menu", "search_read", [[["name", "ilike", "Job Cost Sheets"]]], {fields: ["complete_name", "action"]});
```

**B. Trường** (thay `job.costing`)

```js
const f = await rpc("job.costing", "fields_get", [], {attributes: ["string", "type", "required", "readonly", "relation", "selection"]});
Object.entries(f).filter(([k]) => !k.startsWith("message_") && !k.startsWith("activity_"))
  .map(([k, v]) => [k, v.string, v.type, v.required ? "REQ" : "", v.relation || "", JSON.stringify(v.selection || "")].join(" | ")).join("\n");
```

**C. Nút và ô bắt buộc trên form**

```js
const v = await rpc("job.costing", "get_views", [[[false, "form"]]], {options: {}});
const doc = new DOMParser().parseFromString(v.views.form.arch, "text/xml");
const btn = [...doc.querySelectorAll("header button, div[name=button_box] button")].map(b =>
  [b.getAttribute("name"), b.getAttribute("string"), b.getAttribute("type"),
   "invisible=" + (b.getAttribute("invisible") || ""), "groups=" + (b.getAttribute("groups") || ""),
   "confirm=" + (b.getAttribute("confirm") || "")].join(" | "));
const req = [...doc.querySelectorAll("field[required]")].map(x => x.getAttribute("name") + " required=" + x.getAttribute("required"));
const ro = [...doc.querySelectorAll("field[readonly]")].map(x => x.getAttribute("name") + " readonly=" + x.getAttribute("readonly"));
[btn.join("\n"), req.join("\n"), ro.join("\n")].join("\n----\n");
```

**D. Giá trị mặc định**

```js
await rpc("job.costing", "default_get", [Object.keys(await rpc("job.costing", "fields_get", [], {attributes: ["type"]}))]);
```

**E. Dữ liệu có sẵn**

```js
await rpc("project.project", "search_read", [[]], {fields: ["name", "partner_id"], limit: 20});
await rpc("job.costing", "read_group", [[], ["state"], ["state"]], {});   // số chứng từ theo state
```

## Không được làm

- Không gọi `create`, `write`, `unlink`, `action_*`, `button_*` hay bất kỳ method ghi nào.
- Không bấm nút chuyển trạng thái, không bấm Lưu trên form có dữ liệu thật.
- Không chép mật khẩu, token, cookie vào file.

## Ghi kết quả

Đưa vào mục "Kết quả kiểm chứng" của `scenarios.md`:

```markdown
| Hạng mục | Tài liệu nói | Thực tế trên Odoo (ngày, database) | Dùng trong test |
|---|---|---|---|
| Menu | Jobs ‣ Job Costs ‣ Job Cost Sheets | ... | menus/job_costing.json |
| State | Draft, Đã xác nhận, Approved, ... | draft, confirm, approve, done, cancel | state_after_* |
| Nút Create Invoice | Hiện khi KHÔNG ở confirm/approve/done (mục Hướng dẫn) / hiện khi ở các state đó (mục Nút bấm) | invisible="..." | ... |
```
