# Sinh test Playwright bằng Ollama (ai_testgen)

Quy trình gồm hai giai đoạn, ngăn cách bởi bước duyệt của tester:

```
brief của tester ──draft──> testcases/<bo_test>.md (mọi case "nháp")
                                   │
                     tester đọc, sửa, đổi case muốn giữ sang "duyệt"
                                   │
testcases/<bo_test>.md ──build──> Ollama viết code ─> kiểm tra tĩnh ─> pytest --odoo-live
                                        ▲                                   │
                                        └──── traceback + code (tối đa N vòng) ┘
```

Model chỉ viết nháp. Không có lệnh nào tự chuyển case sang "duyệt": `build` chỉ sinh code cho case
có `trạng thái: duyệt`, case còn nháp được liệt kê trong báo cáo là "không sinh code".

## Bàn điều phối Ollama (trang web)

Thay vì gõ lệnh, có thể giao việc và duyệt trên trang web chạy trên máy:

```bash
python -m odoo_playwright.ai_testgen serve          # mở http://127.0.0.1:8790
```

| Màn hình | Dùng để |
|---|---|
| Tổng quan | Việc cần xem và việc vừa xong |
| Dashboard | Phễu viết test case (khai báo → duyệt → có script → đạt), kết quả từng bộ, số case đạt 7 ngày, vòng Ollama cần để đạt, lý do code bị chặn; lọc theo phân hệ và nguồn (Ollama / viết tay) |
| Giao việc | Ba loại việc: **Viết nháp test case** (brief → `testcases/<bộ>.md`), **Sinh script và chạy-sửa** (case đã duyệt → test chạy được), **Chạy lại bộ test** (`tests/<bộ>/`, không dùng Ollama). Chọn ưu tiên, model Ollama, số vòng, "chạy sau khi việc X xong" |
| Hàng đợi | Đang chạy / đang chờ / chờ duyệt / xong; đổi thứ tự, huỷ việc đang chờ; bấm thẻ xem từng bước và log |
| Chờ duyệt | Nháp: duyệt, để nháp hoặc bỏ từng case, sửa trực tiếp file khai báo, góp ý để Ollama viết lại, hoặc chốt và giao build. Build chưa đạt: chạy lại kèm góp ý (Ollama đọc ghi chú) hoặc đóng |
| Chạy test | Kết quả 7 ngày từng bộ, nút chạy lại |

Ollama làm **một việc một lúc** (ưu tiên Cao trước, rồi theo thứ tự). Việc, các bước và kết quả
từng case lưu ở `ai_runs/desk.sqlite`, tắt máy chủ mở lại vẫn còn; việc đang chạy lúc tắt được ghi
là lỗi. Trang chỉ nghe ở 127.0.0.1 và chỉ đọc ghi trong repo; tên ở ô "Tên bạn" chỉ để ghi ai giao
việc, không phải đăng nhập.

## Chuẩn bị (một lần)

1. Ollama đang chạy trên máy và đã có model. Xem danh sách:
   ```bash
   PYTHONPATH=src python -m odoo_playwright.ai_testgen models
   ```
   Mặc định dùng `gemma4:12b`. Đổi bằng `--model <tên>` hoặc biến `OLLAMA_MODEL`. Model nhỏ hơn
   (như `qwen:4b`) viết code kém, nên dùng loại 12B trở lên.
2. Môi trường test như các bộ test khác: `./scripts/setup.sh`, `.env` trỏ vào database **test**
   (không chạy trên production: test sẽ tạo và xoá bản ghi `PWTEST-...`).
3. Chạy các lệnh dưới đây ở thư mục gốc repo. Nếu `odoo_playwright` đã cài editable từ chính repo
   này thì bỏ `PYTHONPATH=src`.

## Kiến thức nền từ XB-KNOWLEDGE

Khi có `--odoo-model`, generator tự tìm tài liệu của model đó trong `XB-KNOWLEDGE/docs`:

- tài liệu nghiệp vụ `docs/<lĩnh vực>/models/<model>.md` (dòng `model: <model>` ở frontmatter):
  lấy các mục Quy trình, Hướng dẫn thao tác, Kịch bản minh họa, Quy tắc chặn, Cấu hình trước khi
  dùng, Sửa và xóa theo trạng thái, Nút bấm và chức năng, Giá trị tự động điền, Phân quyền,
  Trường lựa chọn;
- hồ sơ kỹ thuật `docs/_tech/<lĩnh vực>/<model>.md`: tên trường kỹ thuật (bắt buộc, selection,
  quan hệ, trường Xboss), bảng Ràng buộc kèm thông báo lỗi thật, bảng Nút trên view.

Mỗi file 100–200 KB nên chỉ lấy các mục trên, cắt theo hạn mức (khoảng 25 KB cho bước nháp,
10 KB hồ sơ kỹ thuật cho bước sinh code). Bước nháp dùng để ra case luồng chính và case âm từ
"Quy tắc chặn"/"Ràng buộc"; bước sinh code dùng tên trường và thông báo lỗi thật. File nháp ghi
lại tài liệu đã dùng ở dòng `ghi chú`.

Tài liệu XB-KNOWLEDGE là bản máy sinh, có chỗ sai (ví dụ trạng thái không có trên model). Prompt
dặn model chỉ coi đó là gợi ý và đưa chỗ chưa chắc vào ghi chú cho tester; tester vẫn phải đối
chiếu màn hình thật khi duyệt.

Thư mục được tìm theo thứ tự: `--knowledge <đường dẫn>`, biến `XB_KNOWLEDGE_DIR`, thư mục
`XB-KNOWLEDGE` cạnh repo (hoặc 1–3 cấp trên), rồi `~/Documents/Code/XB-KNOWLEDGE`. Không thấy
thì generator chạy tiếp không có kiến thức nền và báo một dòng.

## Bước 1: Viết brief và cho Ollama viết nháp

Brief là file chữ tự do: yêu cầu, bảng test case có sẵn, hay vài gạch đầu dòng đều được.

```bash
PYTHONPATH=src python -m odoo_playwright.ai_testgen draft \
    --from testcases/vi_du_brief_lien_he.md --suite lien_he --odoo-model res.partner --menu contacts
```

Kết quả: `testcases/lien_he.md`, mỗi case đều `trạng thái: nháp`. Cuối file có các điểm model chưa
chắc (nhãn nút, tên trường...) để tester xác nhận trên màn hình thật. Lệnh không ghi đè file đã có
(tester có thể đang duyệt dở); thêm `--force` nếu thực sự muốn viết lại.

Tester cũng có thể bỏ qua bước này và tự viết file khai báo theo mẫu bên dưới.

## Bước 2: Tester duyệt

Mở `testcases/<bo_test>.md`, sửa tiêu đề, bước, dữ liệu, kết quả mong đợi cho đúng nghiệp vụ, rồi
đổi `- trạng thái: nháp` thành `- trạng thái: duyệt` ở những case chốt. Case đã duyệt bắt buộc có
ít nhất một bước và một kết quả mong đợi; thiếu thì `build` báo lỗi và dừng.

Giá trị trạng thái chấp nhận: `nháp` / `draft` / `chưa duyệt` và `duyệt` / `đã duyệt` / `chốt` /
`approved`. Đặt `- trạng thái: duyệt` ở đầu file (dưới tiêu đề `#`) để duyệt mọi case chưa ghi
trạng thái riêng.

## Bước 3: Sinh code, chạy và tự sửa

```bash
PYTHONPATH=src python -m odoo_playwright.ai_testgen build testcases/lien_he.md --max-attempts 5
```

Mỗi vòng:

1. Ollama nhận API của framework (đọc thẳng từ `src/`), danh sách menu, phần code của
   `tests/sale_order/test_sale_order.py` làm mẫu, và các case đã duyệt; trả về helper và hàm test.
2. Generator ghép phần đầu file cố định (docstring, launcher, khối **KHAI BÁO DỮ LIỆU TEST** với
   `CASE_DATA`, `CASES`, `FLOWS`, `GuideSpec`) với code của model, ghi ra `tests/<bo_test>/test_<bo_test>.py`
   và `tests/<bo_test>/scenarios.md`. Phần khai báo luôn khớp file của tester và luật trong
   `.claude/skills/odoo-test-case-writer/references/header-rules.md`.
3. **Kiểm tra tĩnh (chống pass giả)**, chặn trước khi chạy:
   - `try/except` nuốt lỗi (`except: pass`, `except Exception` không raise lại, try bọc assert),
     `contextlib.suppress`, `pytest.skip`/`xfail`, `assert True`;
   - hàm test không có `assert` / `expect(...)` / `pytest.raises` nào (kể cả qua helper nó gọi);
   - thiếu hàm của case đã duyệt, thêm hàm test không khai báo, thiếu fixture `async_odoo_ui`
     hoặc `guide`;
   - tiêu đề bước trong `FLOWS` không được gọi bằng `guide.step(...)`;
   - helper đang hỏng trên Odoo 17: `click_delete`, `close_modal`, `go_to_tab` (bỏ chặn bằng
     `--allow-helper <tên>` khi đã sửa);
   - `guide.step` phải dùng đúng tiêu đề bước và đúng chữ "cách làm" tester đã duyệt (đó là nội
     dung in ra file Word hướng dẫn), và mỗi test phải gọi `guide.shot` để chụp ảnh cho file Word;
   - thiếu `await` trước thao tác Playwright, đọc khóa `CASE_DATA` mà case không khai báo, nhập tên
     bản ghi không kèm `odoo_data.token` (bản ghi sẽ không được dọn), tự đoán nhãn menu thay vì
     dùng `open_app(ui)` có sẵn;
   - lỗi pyflakes (`ruff --select F`; import/biến không dùng chỉ là cảnh báo) và `check_header.py`
     của skill.
   Code bị chặn được gửi lại cho model kèm danh sách lỗi, không chạy Odoo.
4. Chạy `pytest --odoo-live` và đọc file JUnit. **Chỉ `passed` mới tính là đạt**: skipped, không thu
   thập được, bị bỏ chọn, hết giờ đều là chưa đạt.
5. Case chưa đạt: traceback và code được gửi lại cho model để sửa. Lặp đến khi mọi case đạt hoặc hết
   `--max-attempts` vòng.

Khi hết vòng mà vẫn chưa đạt, file test giữ bản của vòng có nhiều case đạt nhất, và báo cáo ghi rõ
case nào không qua. Lệnh trả mã thoát 0 khi mọi case đạt, 1 khi còn case chưa đạt, 2 khi khai báo
hoặc Ollama lỗi.

Tùy chọn khác: `--no-run` (chỉ sinh code và kiểm tra tĩnh, không cần Odoo), `--timeout <giây>` cho
mỗi lần chạy pytest, `--pytest-arg=-x`, `--python <đường dẫn>` (mặc định môi trường `ODOO_TEST_VENV`).

Kiểm tra lại một file đã sinh (sau khi sửa tay): `python -m odoo_playwright.ai_testgen check testcases/lien_he.md`.

## Thư mục và log

| Đường dẫn | Nội dung |
|---|---|
| `testcases/<bo_test>.md` | Khai báo test case, tester duyệt (commit vào git) |
| `tests/<bo_test>/test_<bo_test>.py` | File test sinh ra, có dòng `# Sinh tự động bởi odoo_playwright.ai_testgen` |
| `tests/<bo_test>/results/HuongDan_<bo_test>.docx` | File Word hướng dẫn nghiệp vụ: mỗi case một mục, mỗi bước là chữ "cách làm" đã duyệt kèm ảnh chụp (do `GuideBook` viết khi chạy) |
| `tests/<bo_test>/scenarios.md` | Scenario của các case đã duyệt, theo mẫu của skill |
| `tests/<bo_test>/conftest.py` | Khi test lỗi lúc generator chạy, lưu các trường, nút, hộp thoại đang hiện trên trang để model sửa selector theo màn hình thật (chạy pytest bình thường thì không làm gì) |
| `ai_runs/<bo_test>/<thời điểm>/report.md` | Báo cáo: case nào đạt, mỗi vòng ra sao |
| `ai_runs/<bo_test>/<thời điểm>/round_NN/` | `prompt.md`, `reply.md`, `code.py`, file test của vòng, `checks.json`, `pytest.log`, `junit.xml`, `result.json` |

`ai_runs/` nằm trong `.gitignore`. Generator không ghi đè file test viết tay: nếu
`tests/<bo_test>/test_<bo_test>.py` đã có mà không mang dòng đánh dấu trên thì lệnh dừng.

## Định dạng khai báo

### Markdown (khuyên dùng, không cần cài thêm)

Ví dụ đầy đủ: [`testcases/vi_du_lien_he.md`](../testcases/vi_du_lien_he.md).

```markdown
# Tạo liên hệ

- bộ test: lien_he              ← tên thư mục tests/lien_he/
- model: res.partner
- menu: contacts                ← khóa trong menus/*.json
- nghiệp vụ: Nhân viên kinh doanh tạo liên hệ công ty mới.

## LH-01: Tạo liên hệ công ty

- trạng thái: duyệt
- hàm: test_create_company_contact      ← tùy chọn, mặc định tạo từ tiêu đề
- mô tả: ...
- tiền điều kiện: ...
- loại: dương                           ← hoặc "âm" cho case bị chặn

### Dữ liệu

- name: Công ty TNHH Thử Nghiệm
- is_company: true
- phone: "0281234567"                   ← để trong ngoặc kép để giữ số 0 ở đầu

### Các bước

1. Mở ứng dụng Liên hệ | Từ màn hình chính chọn Contacts.
2. Tạo liên hệ công ty | Bấm New, chọn Company, nhập tên.

### Kết quả mong đợi

- Có đúng một res.partner mang tên đã nhập, is_company = true.
```

Mỗi bước là `Tiêu đề | cách làm`. Tiêu đề bước thành tiêu đề trong `FLOWS`, trên panel trình duyệt
và trong file Word hướng dẫn, nên viết ngắn, bắt đầu bằng động từ, không trùng trong cùng case.
Khóa dữ liệu nên là tên trường kỹ thuật thật (`name`, `partner_id`...), giá trị vào `CASE_DATA`.

### YAML (cần `pip install pyyaml`)

```yaml
bo_test: lien_he
tieu_de: Tạo liên hệ
model: res.partner
menu: contacts
cases:
  - ma: LH-01
    tieu_de: Tạo liên hệ công ty
    trang_thai: duyệt
    du_lieu: {name: Công ty TNHH Thử Nghiệm, is_company: true}
    cac_buoc:
      - Mở ứng dụng Liên hệ | Từ màn hình chính chọn Contacts.
      - {tieu_de: Lưu liên hệ, cach_lam: Bấm lưu}
    ket_qua_mong_doi:
      - Có đúng một res.partner mang tên đã nhập.
```

Khóa tiếng Anh (`suite`, `title`, `status`, `steps`, `expected`, `data`...) cũng được. JSON dùng
cùng cấu trúc.

### CSV (mở bằng Excel)

Một dòng cho mỗi bước; cột của case chỉ cần điền ở dòng đầu của case đó.

```csv
bo_test,model,menu,ma,tieu_de,trang_thai,buoc,cach_lam,ket_qua_mong_doi,du_lieu
ban_hang,sale.order,sales,BH-01,Tạo báo giá,duyệt,Mở Bán hàng,Chọn Sales,,qty=200;price=120000
,,,,,,Lưu báo giá,Bấm lưu,Báo giá ở trạng thái draft,
```

## Giới hạn cần biết

- Model 12B chạy local đôi khi đoán sai selector hoặc nhãn tiếng Việt. Vòng sửa dùng traceback thật
  nên thường tự hết, nhưng case phụ thuộc cấu hình riêng của database (trường bắt buộc của CC1,
  phân quyền) có thể cần tester ghi rõ trong "tiền điều kiện" hoặc "cách làm".
- Nếu model kết luận kết quả mong đợi không thể đạt, nó giữ assert và để chú thích
  `# CẦN TESTER XEM: ...` trong code: đó là tín hiệu xem lại khai báo, không phải sửa test cho xanh.
- Mỗi test đăng nhập lại (fixture `async_odoo_ui`). Bộ test viết tay dài nên dùng mẫu đăng nhập
  một lần trong `tests/mua_hang_rfq_den_thanh_toan/`.
