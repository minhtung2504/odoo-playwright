# PMS: Điều chỉnh báo cáo sản lượng (IMPROVE 15056)

- **Nguồn:** `tests/Sprint 45-46_2026/[URGENT][IMPROVE - 15056] PMS_ Điều chỉnh báo cáo sản lượng.xlsx`, sheet `Test case`, 13 dòng case (TC01-TC12, trong đó TC03 xuất hiện 2 lần).
- **Dùng với:** skill `odoo-automation-test`. Mỗi mục `## TCxx` là đầu vào cho Bước 0 của skill.
- **Gợi ý tên bộ test:** `bo_test = pms_dieu_chinh_bao_cao_san_luong`. Nên chia 2-3 file theo nhóm (xem "Thứ tự đưa cho skill").
- **Môi trường:** Excel kiểm trên **hotfix.cc1.vn** ("Môi trường hotfix đã chạy cập nhật dữ liệu"). Automation chỉ chạy trên DB test trong `.env`. Mọi ID và số chứng từ trong Excel phải xác minh lại trên DB đó.
- Excel ghi cả 13 dòng "Đạt" (13-18/11/2026). Một số dòng có **kết quả thực tế khác mong đợi**, xem từng case.

## Phạm vi chung (CẦN THĂM DÒ)

| Mục | Ghi trong Excel | Gợi ý trong repo | Cần xác minh |
|---|---|---|---|
| Menu AB | Báo Cáo Sản Lượng AB (gắn Hợp đồng bán hàng) | `menus/xay_lap.json` → `progress_report` | Đúng đường dẫn |
| Menu BB' | Báo Cáo Sản Lượng BB' (gắn Hợp đồng nhà thầu phụ) | `menus/xay_lap.json` → `progress_report_bb` | Đúng đường dẫn |
| Model | — | `project.progress.report` (có thể chung model, phân biệt AB/BB' bằng domain) | `res_model` + `domain` của 2 action |
| Field dòng hạng mục | Mã WBS, Đơn giá, SL hoàn thành kỳ này, SL lũy kế kỳ trước, SL lũy kế đến hiện tại, SL còn lại, GT lũy kế kỳ trước, GT thực hiện đợt này, GT Lũy kế đến hiện tại, GT còn lại, Cấp tiêu đề | — | Tên kỹ thuật one2many và từng cột |
| Field header | Hợp đồng bán hàng / Hợp đồng nhà thầu phụ, Dự án, Ngày bắt đầu/kết thúc, Trạng thái (Đã xác nhận, Đã duyệt), Tổng giá trị Lũy kế đến hiện tại | — | Tên kỹ thuật + giá trị state kỹ thuật |
| Hợp đồng bán hàng | `sale.order` (link hotfix id=8649) | — | Model dòng hạng mục theo WBS trên hợp đồng |
| Hợp đồng nhà thầu phụ | — | — | Model (CẦN THĂM DÒ) |

**Tham chiếu dữ liệu ghi trong Excel (của hotfix, chưa chắc có trên DB test):**
- Hợp đồng bán hàng: `https://hotfix.cc1.vn/web?debug=1#id=8649&model=sale.order&view_type=form` (TC01)
- Báo cáo của hợp đồng `CUST/CONTRACT/01282`, 894 hạng mục (TC11)

## Bảng tổng hợp và loại

| Mã | Hàm test gợi ý | Loại | Tạo/sửa dữ liệu | Ghi chú |
|---|---|---|---|---|
| TC01 | `test_tc01_ab_don_gia_tu_hop_dong_ban` | B2 | Không | KQ thực tế khác mong đợi |
| TC02 | `test_tc02_bb_don_gia_tu_hop_dong_ntp` | B2 | Không | |
| TC03 | `test_tc03_ab_thanh_tien_bao_cao_cu` | B2 | Không | KQ thực tế đổi công thức → **cần BA chốt** |
| TC03b | `test_tc03b_bb_thanh_tien_bao_cao_cu` | B2 | Không | Dòng Excel bị lệch cột, đổi mã |
| TC04 | `test_tc04_ab_lap_bao_cao_moi` | B1 | **Tạo** báo cáo | Phải dọn |
| TC05 | `test_tc05_bb_lap_bao_cao_moi` | B1 | **Tạo** báo cáo | Phải dọn |
| TC06 | `test_tc06_bao_cao_giu_don_gia_cu` | B1 rủi ro | **Sửa đơn giá hợp đồng** + tạo báo cáo | Phải hoàn nguyên hợp đồng |
| TC07 | `test_tc07_ab_cot_du_an_truoc_hop_dong` | A | Không | |
| TC08 | `test_tc08_bb_cot_du_an_truoc_hop_dong` | A | Không | |
| TC09 | `test_tc09_ab_nhom_theo_du_an` | A | Không | KQ thực tế hẹp hơn mong đợi |
| TC10 | `test_tc10_bb_nhom_theo_du_an` | A | Không | KQ thực tế hẹp hơn mong đợi |
| TC11 | `test_tc11_ab_hieu_nang_khong_tinh_lai` | C | Không | Hiệu năng, bán tự động |
| TC12 | `test_tc12_bb_hieu_nang_khong_tinh_lai` | C | Không | Hiệu năng, bán tự động |

**Thứ tự đưa cho skill (đề xuất 3 file test):**
1. `pms_bcsl_giao_dien`: TC07, TC08, TC09, TC10 (A, chỉ đọc, dễ đạt nhất).
2. `pms_bcsl_thanh_tien`: TC01, TC02, TC03, TC03b (chỉ đọc, đối chiếu số bằng RPC). Làm **sau khi BA chốt công thức TC03**.
3. `pms_bcsl_lap_moi`: TC04, TC05, TC06 (tạo/sửa dữ liệu, chỉ DB test).
- TC11, TC12: chỉ tự động phần "Tổng giá trị Lũy kế không đổi giữa 2 lần mở" + ghi thời gian vào Word guide; ngưỡng giây do người dùng chọn.

---

## Yêu cầu 1: Fix lỗi không tính được các field thành tiền (do không lấy được đơn giá)

### TC01: AB, đơn giá lấy đúng từ Hợp đồng bán hàng

- **Tiền điều kiện:** có báo cáo **Đã xác nhận** gắn Hợp đồng bán hàng
- **Các bước:**
  1. Vào Báo Cáo Sản Lượng AB
  2. Mở 1 báo cáo trạng thái Đã xác nhận có Hợp đồng bán hàng
  3. Đối chiếu cột Đơn giá từng hạng mục với đơn giá hạng mục cùng Mã WBS trên Hợp đồng bán hàng
- **Kết quả mong đợi:**
  - [ ] Hạng mục chi tiết có Đơn giá, khớp đơn giá trên Hợp đồng bán hàng (theo Mã WBS)
  - [ ] Không còn hạng mục Đơn giá = 0 trong khi Hợp đồng bán hàng có đơn giá
  - [ ] Dòng tiêu đề (Cấp tiêu đề) không hiển thị đơn giá, thành tiền
- **Kết quả thực tế ghi trong Excel (khác mong đợi):**
  - "Không còn hạng mục Đơn giá = 0..." → *chạy lại data đơn giá theo hợp đồng*
  - Ý 3 được thay bằng: *"Các dòng có giá trị đơn giá 0.0xx → chạy dữ liệu trên Báo cáo sản lượng = 0 → Giữ nguyên logic hiện tại, hiển thị = 0"*
  - ⇒ **Ngoại lệ cần đưa vào assert:** hạng mục mà đơn giá hợp đồng là 0.0xx (< 0,1?) được phép hiển thị 0. Ngưỡng chính xác: **cần BA chốt**.
- **Gợi ý kiểm:** RPC đọc dòng báo cáo + dòng hợp đồng, ghép theo Mã WBS, so đơn giá (Decimal). UI: mở form, chụp ảnh tab hạng mục, assert 1-2 dòng mẫu khớp số trên màn hình. Dòng Cấp tiêu đề: assert ô đơn giá/thành tiền rỗng.

### TC02: BB', đơn giá lấy đúng từ Hợp đồng nhà thầu phụ

- **Tiền điều kiện:** có báo cáo **Đã duyệt** gắn Hợp đồng nhà thầu phụ
- **Các bước:**
  1. Vào Báo Cáo Sản Lượng BB'
  2. Mở 1 báo cáo trạng thái Đã duyệt có Hợp đồng nhà thầu phụ
  3. Đối chiếu cột Đơn giá từng hạng mục với đơn giá hạng mục cùng Mã WBS trên Hợp đồng nhà thầu phụ
- **Kết quả mong đợi:**
  - [ ] Hạng mục chi tiết có Đơn giá, khớp đơn giá trên Hợp đồng nhà thầu phụ
  - [ ] Không còn hạng mục Đơn giá = 0 trong khi Hợp đồng nhà thầu phụ có đơn giá
  - [ ] Dòng tiêu đề (Cấp tiêu đề) không hiển thị đơn giá, thành tiền
- **Gợi ý kiểm:** như TC01, đổi sang hợp đồng nhà thầu phụ. Cân nhắc áp dụng ngoại lệ 0.0xx giống TC01 (Excel không ghi cho BB').

### TC03: AB, thành tiền tính đúng trên báo cáo đã có (dữ liệu cũ)

- **Tiền điều kiện:** Hợp đồng bán hàng có từ 2 báo cáo trở lên
- **Các bước:**
  1. Mở báo cáo Đã xác nhận có SL hoàn thành kỳ này > 0
  2. Kiểm tra các cột SL, GT trên từng hạng mục
  3. Mở báo cáo lần trước của cùng Hợp đồng bán hàng, đối chiếu số lũy kế
  4. Quay lại danh sách, đối chiếu cột Tổng giá trị Lũy kế đến hiện tại
- **Kết quả mong đợi (bản trong cột "Kết quả mong đợi"):**
  - [ ] SL lũy kế đến hiện tại = SL lũy kế đến kỳ trước + SL hoàn thành kỳ này
  - [ ] GT lũy kế kỳ trước = SL lũy kế đến kỳ trước × Đơn giá
  - [ ] GT thực hiện đợt này = SL hoàn thành kỳ này × Đơn giá
  - [ ] GT Lũy kế đến hiện tại = SL lũy kế đến hiện tại × Đơn giá (= GT lũy kế kỳ trước + GT thực hiện đợt này)
  - [ ] GT còn lại = SL còn lại × Đơn giá
  - [ ] SL/GT lũy kế kỳ trước = SL/GT lũy kế đến hiện tại của báo cáo lần trước (theo Mã WBS)
  - [ ] Tổng giá trị Lũy kế đến hiện tại (danh sách) = tổng GT Lũy kế đến hiện tại các hạng mục
  - [ ] Không còn hạng mục có SL > 0, Đơn giá > 0 mà thành tiền = 0
- **Kết quả thực tế ghi trong Excel (KHÁC: đổi công thức):**
  - SL lũy kế đến hiện tại = SL lũy kế đến kỳ trước **(approved)** + SL hoàn thành kỳ này
  - GT lũy kế kỳ trước = **Tổng giá trị các phiếu đã duyệt (giống IPC)**, không còn là SL × Đơn giá
  - GT Lũy kế đến hiện tại = **GT lũy kế kỳ trước + GT kỳ này**, không còn là SL lũy kế × Đơn giá
  - Không nhắc tới "GT còn lại" và "không còn thành tiền = 0"
- ⚠️ **Cần BA chốt trước khi viết assert:** dùng công thức trong "Kết quả thực tế" (có vẻ là bản đã chấp nhận) hay bản "Mong đợi"? "Kỳ trước" tính từ báo cáo lần trước bất kỳ hay chỉ báo cáo đã duyệt?
- **Gợi ý kiểm:** chỉ đọc. RPC lấy 2 báo cáo liên tiếp của cùng hợp đồng, ghép dòng theo Mã WBS, tính lại bằng Decimal rồi so từng cột; so tổng header với tổng dòng; UI đối chiếu cột Tổng trên list.

### TC03b: BB', thành tiền tính đúng trên báo cáo đã có (dữ liệu cũ)

> Dòng này trong Excel cũng mang mã **TC03** và bị **lệch cột**: cột "Mô tả" trống, mô tả + các bước nằm ở cột "Điều kiện kiểm thử", "Kết quả thực tế" nằm ở cột "Kết quả kiểm thử Xboss". Đã đổi mã thành TC03b.

- **Tiền điều kiện (suy ra, Excel bỏ trống):** Hợp đồng nhà thầu phụ có từ 2 báo cáo trở lên
- **Các bước:**
  1. Mở báo cáo Đã duyệt có SL hoàn thành kỳ này > 0
  2. Kiểm tra các cột SL, GT trên từng hạng mục
  3. Mở báo cáo lần trước của cùng Hợp đồng nhà thầu phụ, đối chiếu số lũy kế
  4. Quay lại danh sách, đối chiếu cột Tổng giá trị Lũy kế đến hiện tại
- **Kết quả mong đợi / thực tế:** giống hệt TC03 (cả phần khác biệt công thức). Cùng câu hỏi cần BA chốt.

### TC04: AB, lập báo cáo mới, thành tiền tự tính

- **Nhóm (cột Chức năng):** Tạo phiếu Báo cáo sản lượng mới
- **Tiền điều kiện:** Hợp đồng bán hàng đã có hạng mục và đơn giá; user có quyền lập báo cáo
- **Các bước:**
  1. Vào Báo Cáo Sản Lượng AB > Mới
  2. Chọn Hợp đồng bán hàng, Ngày bắt đầu/kết thúc báo cáo
  3. Nhập SL hoàn thành kỳ này cho một số hạng mục, Lưu
  4. Sửa lại SL hoàn thành kỳ này, Lưu
- **Kết quả mong đợi:**
  - [ ] Đơn giá tự lấy từ Hợp đồng bán hàng
  - [ ] GT thực hiện đợt này, GT Lũy kế đến hiện tại, GT còn lại tự tính theo công thức ở TC03 (công thức đã chốt)
  - [ ] SL/GT lũy kế kỳ trước lấy từ báo cáo gần nhất của hợp đồng
  - [ ] Sửa SL: thành tiền và Tổng giá trị Lũy kế đến hiện tại cập nhật theo
- **Dữ liệu tạo ra & dọn:** 1 báo cáo sản lượng mới (tên theo sequence, không mang token). Cần fixture ghi ID trước test, sau test xóa bản ghi mới do user này tạo (hủy/đưa về nháp trước nếu model chặn xóa). Ghi `CASE_DATA` gồm hợp đồng (tên hiển thị chính xác), ngày, danh sách (Mã WBS, SL lần 1, SL lần 2).
- **Lưu ý:** chọn ngày báo cáo **sau** báo cáo gần nhất của hợp đồng để không làm lệch lũy kế của báo cáo thật; xác nhận báo cáo mới không bị tính vào "kỳ trước" của báo cáo đã có.

### TC05: BB', lập báo cáo mới, thành tiền tự tính

- **Nhóm:** Tạo phiếu Báo cáo sản lượng mới
- **Tiền điều kiện:** Hợp đồng nhà thầu phụ đã có hạng mục và đơn giá; user có quyền lập báo cáo
- **Các bước:**
  1. Vào Báo Cáo Sản Lượng BB' > Mới
  2. Chọn Hợp đồng nhà thầu phụ, Ngày bắt đầu/kết thúc báo cáo
  3. Nhập SL hoàn thành kỳ này cho một số hạng mục, Lưu
  4. Sửa lại SL hoàn thành kỳ này, Lưu
- **Kết quả mong đợi:**
  - [ ] Đơn giá tự lấy từ Hợp đồng nhà thầu phụ
  - [ ] GT thực hiện đợt này, GT Lũy kế đến hiện tại, GT còn lại tự tính theo công thức ở TC03
  - [ ] SL/GT lũy kế kỳ trước lấy từ báo cáo gần nhất của hợp đồng
  - [ ] Sửa SL: thành tiền và Tổng giá trị Lũy kế đến hiện tại cập nhật theo
- **Dữ liệu tạo ra & dọn:** như TC04.

### TC06: Báo cáo cũ giữ đơn giá cũ sau khi hợp đồng điều chỉnh đơn giá

- **Nhóm:** Kiểm tra báo cáo sản lượng cũ sau khi hợp đồng điều chỉnh đơn giá (BB'/AB)
- **Tiền điều kiện:** Hợp đồng nhà thầu phụ đã có hạng mục và đơn giá; user có quyền lập báo cáo
- **Các bước:**
  1. Tạo Báo cáo sản lượng theo đơn giá 1
  2. Vào hợp đồng, điều chỉnh đơn giá
  3. Kiểm tra lại đơn giá trên báo cáo sản lượng đã tạo
- **Kết quả mong đợi:**
  - [ ] Báo cáo sản lượng hiển thị đúng đơn giá cũ theo hợp đồng
  - [ ] Không tự compute lại đơn giá
- ⚠️ **Rủi ro:** bước 2 **sửa đơn giá trên hợp đồng thật**. Bắt buộc: chỉ DB test; ghi đơn giá gốc trước khi sửa; hoàn nguyên trong fixture teardown (chạy cả khi test lỗi); xóa báo cáo đã tạo. Nếu hợp đồng đã khóa sửa (đã xác nhận), CẦN THĂM DÒ cách điều chỉnh đơn giá hợp lệ (phụ lục/điều chỉnh?).
- **Gợi ý kiểm:** RPC đọc đơn giá dòng báo cáo trước và sau khi sửa hợp đồng, assert bằng nhau và bằng đơn giá 1; UI chụp form báo cáo sau điều chỉnh.

## Yêu cầu 2: Bổ sung field Dự án vào list view (trước số hợp đồng)

### TC07: AB, cột Dự án trên danh sách

- **Các bước:**
  1. Vào Báo Cáo Sản Lượng AB (dạng danh sách)
  2. Kiểm tra vị trí cột Dự án
  3. Mở Hợp đồng bán hàng của vài báo cáo, đối chiếu Dự án
- **Kết quả mong đợi:**
  - [ ] Có cột Dự án, nằm ngay trước cột Hợp đồng bán hàng
  - [ ] Dự án hiển thị đúng dự án của Hợp đồng bán hàng
  - [ ] Báo cáo chưa gắn hợp đồng: cột Dự án để trống, không lỗi
- **Gợi ý kiểm:** UI đọc thứ tự `th[data-name]` của list, assert index(Dự án) + 1 = index(Hợp đồng bán hàng). RPC so dự án của báo cáo với dự án của hợp đồng trên vài bản ghi. Tìm qua RPC một báo cáo không có hợp đồng; không có thì ghi rõ ý 3 không kiểm được trên DB này (không skip ngầm).
- Lưu ý: list đang nhóm mặc định (14874). Bỏ nhóm hoặc mở nhóm để thấy dòng dữ liệu.

### TC08: BB', cột Dự án trên danh sách

- **Các bước:**
  1. Vào Báo Cáo Sản Lượng BB' (dạng danh sách)
  2. Kiểm tra vị trí cột Dự án
  3. Mở Hợp đồng nhà thầu phụ của vài báo cáo, đối chiếu Dự án
- **Kết quả mong đợi:**
  - [ ] Có cột Dự án, nằm ngay trước cột Hợp đồng nhà thầu phụ
  - [ ] Dự án hiển thị đúng dự án của Hợp đồng nhà thầu phụ
  - [ ] Báo cáo chưa gắn hợp đồng: cột Dự án để trống, không lỗi
- **Gợi ý kiểm:** như TC07.

## Yêu cầu 3: Search view, bổ sung Nhóm theo Dự án (cùng Hợp đồng)

### TC09: AB, nhóm theo Dự án

- **Các bước:**
  1. Danh sách Báo Cáo Sản Lượng AB, mở bộ lọc > Nhóm theo > Dự án
  2. Thêm Nhóm theo > Hợp đồng bán hàng (Dự án > Hợp đồng bán hàng)
  3. Mở từng nhóm, đối chiếu số lượng
- **Kết quả mong đợi:**
  - [ ] Có tùy chọn Nhóm theo Dự án (cùng Hợp đồng bán hàng, Trạng thái)
  - [ ] Danh sách gom theo dự án, số trong ngoặc = số báo cáo của dự án
  - [ ] Nhóm 2 cấp: mỗi dự án chỉ chứa Hợp đồng bán hàng thuộc dự án đó; tổng nhóm con = nhóm cha
  - [ ] Báo cáo không có dự án nằm ở nhóm "Không"
- **Kết quả thực tế ghi trong Excel (hẹp hơn):** "Bổ sung Group by theo Dự án trên thanh tìm kiếm; KQ group by hiển thị theo từng dự án". Tester chưa xác nhận các ý số đếm, nhóm 2 cấp, nhóm "Không". Automation vẫn kiểm đủ 4 ý. Nếu đỏ ở ý 3-4 thì báo BA, không hạ assert.
- **Gợi ý kiểm:** bỏ nhóm mặc định trước (nhóm mặc định của 14874 đã có Dự án). Số đếm so với `read_group(['project'], lazy=False)`. Nhãn nhóm rỗng trên UI tiếng Việt: CẦN THĂM DÒ ("Không" hay "Không xác định").

### TC10: BB', nhóm theo Dự án

- **Các bước:**
  1. Danh sách Báo Cáo Sản Lượng BB', mở bộ lọc > Nhóm theo > Dự án
  2. Thêm Nhóm theo > Hợp đồng nhà thầu phụ (Dự án > Hợp đồng nhà thầu phụ)
  3. Mở từng nhóm, đối chiếu số lượng
- **Kết quả mong đợi:**
  - [ ] Có tùy chọn Nhóm theo Dự án (cùng Hợp đồng nhà thầu phụ, Trạng thái)
  - [ ] Danh sách gom theo dự án, số trong ngoặc = số báo cáo của dự án
  - [ ] Nhóm 2 cấp: mỗi dự án chỉ chứa Hợp đồng nhà thầu phụ thuộc dự án đó; tổng nhóm con = nhóm cha
  - [ ] Báo cáo không có dự án nằm ở nhóm "Không"
- **Kết quả thực tế:** như TC09.

## Yêu cầu 4: Cải tiến Performance (không compute lại số tiền khi vào menu)

### TC11: AB, tốc độ tải, không tính lại số tiền khi vào menu

- **Các bước:**
  1. Vào Báo Cáo Sản Lượng AB, ghi nhận thời gian tải danh sách
  2. Chuyển trang, Nhóm theo Dự án / Hợp đồng
  3. Mở báo cáo nhiều hạng mục (VD: báo cáo của CUST/CONTRACT/01282, 894 hạng mục), chuyển trang chi tiết
  4. Thoát ra, vào lại menu, so sánh Tổng giá trị Lũy kế đến hiện tại
- **Kết quả mong đợi:**
  - [ ] Danh sách và form tải nhanh, không treo/chờ lâu như trước khi sửa *(cần ngưỡng giây cụ thể)*
  - [ ] Tổng giá trị Lũy kế đến hiện tại hiển thị ngay, không đổi giữa các lần mở
  - [ ] Nhóm, chuyển trang phản hồi bình thường
- **Kết quả thực tế ghi trong Excel:** mở menu nhanh; bỏ group by theo hợp đồng thì load lâu hơn BB'; **tải danh sách 80 báo cáo AB: ~2,2 giây**.
- **Đề xuất:** loại C. Tự động: đo thời gian từ bấm menu đến list hiện (ghi vào Word guide), assert tổng lũy kế 2 lần mở bằng nhau và bằng giá trị đọc qua RPC (`read`, không gọi compute). Ngưỡng thời gian (vd ≤ 5 s): **người dùng chọn**. Kiểm "không compute lại" bằng cách so `write_date` của báo cáo trước/sau khi mở (CẦN THĂM DÒ có hợp lệ không).
- Báo cáo 894 hạng mục: tìm trên DB test bằng `search_read` theo số hợp đồng, không có thì chọn báo cáo AB có nhiều dòng nhất.

### TC12: BB', tốc độ tải, không tính lại số tiền khi vào menu

- **Các bước:**
  1. Vào Báo Cáo Sản Lượng BB', ghi nhận thời gian tải danh sách
  2. Chuyển trang, Nhóm theo Dự án / Hợp đồng
  3. Mở báo cáo nhiều hạng mục (chọn báo cáo có nhiều hạng mục), chuyển trang chi tiết
  4. Thoát ra, vào lại menu, so sánh Tổng giá trị Lũy kế đến hiện tại
- **Kết quả mong đợi:** như TC11.
- **Kết quả thực tế ghi trong Excel:** **tải danh sách 80 báo cáo BB': ~0,9 giây**.
- **Đề xuất:** như TC11.

---

## Câu hỏi cần BA/người dùng trả lời trước khi chạy skill

1. TC03/TC03b: dùng công thức ở cột "Kết quả thực tế" (GT lũy kế kỳ trước = tổng phiếu đã duyệt, giống IPC) hay cột "Mong đợi"? Còn kiểm "GT còn lại" không?
2. TC01: ngưỡng "đơn giá 0.0xx" được phép hiển thị 0 là bao nhiêu? Có áp dụng cho BB' (TC02) không?
3. TC06: được sửa đơn giá hợp đồng nào trên DB test? Hợp đồng đã xác nhận điều chỉnh đơn giá bằng cách nào?
4. TC11/TC12: ngưỡng thời gian chấp nhận (giây)?
