---
title: Bảng cân đối kế toán
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: l10n_vn_cc1_account_reports:balance_sheet_c200_report_cc1
do_tin_cay: Code
cap_nhat: 2026-12-02
nguon: ollama
---
# Bảng cân đối kế toán

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-02 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.
> Phiên bản: hệ thống đang cài 17.0.2.0.18, source đọc được 17.0.2.0.16; số liệu và cảnh báo có thể khác, cần đối chiếu source mới.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Statement Reports → Bảng cân đối kế toán.
- Ai mở được: Hiển thị đầy đủ tính năng kế toán.
- Loại: Báo cáo tài chính (công thức).

## 1. Báo cáo dùng để làm gì
Báo cáo Bảng cân đối kế toán được sử dụng để tổng hợp tình hình tài chính của doanh nghiệp tại một thời điểm nhất định, giúp người quản lý và kế toán theo dõi nguồn vốn và tài sản. Báo cáo này được sử dụng bởi bộ phận kế toán và ban lãnh đạo để đánh giá sức khỏe tài chính, lấy số liệu từ các bút toán và số dư trên các tài khoản kế toán.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Statement Reports → Bảng cân đối kế toán | Hiển thị đầy đủ tính năng kế toán |

## 3. Các cách xem và khác biệt
Báo cáo mở dưới dạng màn hình báo cáo. Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc trên màn hình | Bật |
|---|---|
| Khoảng ngày | không |
| Mở rộng tất cả | có |
| Sổ nhật ký | có |
| So sánh kỳ | có |

## 5. Dữ liệu nào được đưa vào
Dữ liệu được đưa vào báo cáo Bảng cân đối kế toán bao gồm:

*   Dữ liệu được lấy từ các bút toán kế toán (`account.move`) thuộc các loại tài khoản thuộc nhóm Tài sản, Nợ phải thu, Vốn chủ sở hữu, Nợ phải trả và Các khoản mục khác.
*   Hệ thống lọc các bút toán có trạng thái đã ghi sổ (`posted`) và thuộc công ty đang chọn.
*   Dữ liệu được lọc theo khoảng thời gian từ ngày bắt đầu đến ngày kết thúc của báo cáo.
*   Các dòng dữ liệu được nhóm theo loại tài khoản và cấp độ tài khoản để hiển thị trên báo cáo.
*   Các bút toán có trạng thái đang dự thảo (`draft`) hoặc thuộc các công ty khác không được đưa vào báo cáo.
*   Các loại tài khoản không thuộc các nhóm tài sản, nợ phải trả, vốn chủ sở hữu hoặc các khoản mục khác sẽ bị loại bỏ khỏi báo cáo.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Bảng cân đối kế toán hiển thị các chỉ tiêu tài chính tại một thời điểm nhất định. Báo cáo được chia thành các nhóm chỉ tiêu chính bao gồm Tài sản, Nợ phải trả và Vốn chủ sở hữu.

Thứ tự sắp xếp các dòng trong báo cáo tuân theo cấu trúc:
1. Tài sản: Bao gồm Tài sản ngắn hạn và Tài sản dài hạn.
2. Nợ phải trả: Bao gồm các khoản nợ ngắn hạn và dài hạn.
3. Vốn chủ sở hữu: Bao gồm vốn góp và các quỹ.

Các dòng tổng được hiển thị sau mỗi nhóm chỉ tiêu tương ứng để tổng hợp giá trị của nhóm đó.

> **Lưu ý:** Các chỉ tiêu được trình bày theo thứ tự từ trên xuống dưới dựa trên cấu trúc tài khoản và quy định kế toán hiện hành.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Mã số | Item code | `line_code` | Mã số của dòng báo cáo. | Lấy từ trường Mã số (line_code). | Mã số của dòng báo cáo (line_code) | [Code] |
| Thuyết minh | Statement | `statement` | Nội dung thuyết minh cho dòng báo cáo. | Lấy từ trường Thuyết minh (statement). | Thuyết minh của dòng báo cáo (statement) | [Code] |
| Số dư | Balance | `balance` | Số dư của dòng báo cáo. | Lấy từ trường Số dư (balance). | Số dư của dòng báo cáo (balance) | [Code] |

### 7.1 Các chỉ tiêu
Bảng sinh từ khai báo dòng báo cáo. [n] là giá trị chỉ tiêu mã n. TK 121* là các tài khoản có mã bắt đầu bằng 121.

| Mã | Chỉ tiêu | Cách tính |
|---|---|---|
| 270 | TỔNG CỘNG TÀI SẢN (270 = 100 + 200) | [100] + [200] |
| 100 | A - CURRENT ASSETS (100 = 110 + 120 + 130 + 140 + 150) | [110] + [120] + [130] + [140] + [150] |
| 110 | I. Tiền và các khoản tương đương tiền (110 = 111 + 112) | [111] + [112] |
| 111 | 1. Tiền | tổng số dư các dòng thuộc loại TK tiền |
| 112 | 2. Các khoản tương đương tiền | tổng số dư các dòng thuộc TK 1281*, TK 1288* |
| 120 | II. Cash flows from investing activities (120 = 121 + 122 + 123) | [121] + [122] + [123] |
| 121 | 1. Trading securities | tổng số dư các dòng thuộc TK 121* |
| 122 | 2. Allowances for decline in value of trading securities | tổng số dư các dòng thuộc TK 2291* |
| 123 | 3. Held to maturity investments | tổng số dư các dòng thuộc TK 1281*, TK 1282*, TK 1288* |
| 130 | III. Các khoản phải thu ngắn hạn (130 = 131 + 132 + 133 + 134 + 135 + 136 + 137 + 139) | [131] + [132] + [133] + [134] + [135] + [136] + [137] + [139] |
| 131 | 1. Short-term trade receivables | chỉ lấy khi số dư dương các dòng thuộc TK 131* |
| 132 | 2. Short-term prepayments to suppliers | chỉ lấy khi số dư dương các dòng thuộc TK 331* |
| 133 | 3. Phải thu nội bộ ngắn hạn | tổng số dư các dòng thuộc TK 1362*, TK 1363*, TK 1368* |
| 134 | 4. Phải thu theo tiến độ kế hoạch hợp đồng xây dựng | chỉ lấy khi số dư dương các dòng thuộc TK 337* |
| 135 | 5. Phải thu về cho vay ngắn hạn | tổng số dư các dòng thuộc TK 1283* |
| 136 | 6. Phải thu ngắn hạn khác | chỉ lấy khi số dư dương các dòng thuộc TK 334*, TK 338*, TK 1385*, TK 1388*, TK 141*, TK 244* |
| 137 | 7. Dự phòng phải thu ngắn hạn khó đòi | chỉ lấy khi số dư âm các dòng thuộc TK 2293* |
| 139 | 8. Tài sản thiếu chờ xử lý | chỉ lấy khi số dư dương các dòng thuộc TK 1381 |
| 140 | IV. Hàng tồn kho (140 = 141 + 149) | [141] + [149] |
| 141 | 1. Nguồn kinh phí | [141a] + [141b] + [141c] |
| 141a | 1.a. Toàn bộ Hàng tồn kho | tổng số dư các dòng thuộc TK 15* |
| 141b | 1.b. Trừ Chi phí sản xuất, kinh doanh dở dang Dài hạn | [241] (đổi dấu tổng) |
| 141c | 1.c. Trừ Công cụ và Phụ tùng thay thế Dài hạn | [263] (đổi dấu tổng) |
| 149 | 2. Allowances for decline in value of inventories | tổng số dư các dòng thuộc TK 2294* |
| 150 | V. Tài sản ngắn hạn khác (150 = 151 + 152 + 153 + 154 + 155) | [151] + [152] + [153] + [154] + [155] |
| 151 | 1. Chi phí trả trước ngắn hạn | tổng số dư các dòng thuộc TK 242* |
| 152 | 2. Thuế GTGT được khấu trừ | tổng số dư các dòng thuộc TK 133* |
| 153 | 3. Thuế và các khoản phải thu Nhà nước | chỉ lấy khi số dư dương các dòng thuộc TK 333* |
| 154 | 4. Giao dịch mua bán lại trái phiếu chính phủ | chỉ lấy khi số dư dương các dòng thuộc TK 171* |
| 155 | 5. Tài sản ngắn hạn khác | tổng số dư các dòng thuộc TK 2288*, TK 111*-0*, TK 112*-0*, TK 113*-0*, TK 111*, TK 112*, TK 113*, loại TK tài sản ngắn hạn |
| 200 | B - TÀI SẢN DÀI HẠN (200 = 210 + 220 + 240 + 250 + 260) | [210] + [220] + [240] + [250] + [260] |
| 210 | III. Các khoản phải thu ngắn hạn (130 = 131 + 132 + 133 + 134 + 135 + 136 + 137 + 139) | [211] + [212] + [213] + [214] + [215] + [216] + [219] |
| 211 | 1. Long-term trade receivables | chỉ lấy khi số dư dương các dòng thuộc TK 131* |
| 212 | 2. Long-term prepayments to suppliers | chỉ lấy khi số dư dương các dòng thuộc TK 331* |
| 213 | 3. Working capital provided to sub-units | tổng số dư các dòng thuộc TK 1361* |
| 214 | 4. Phải thu nội bộ dài hạn | tổng số dư các dòng thuộc TK 1362*, TK 1363*, TK 1368* |
| 215 | 5. Phải thu về cho vay dài hạn | tổng số dư các dòng thuộc TK 1283* |
| 216 | 6. Phải thu dài hạn khác | [216a] + [216b] |
| 216a | 6a. Phải thu dài hạn khác (về tài sản) | chỉ lấy khi số dư dương các dòng thuộc TK 1385*, TK 1388*, TK 141*, TK 244* |
| 216b | 6b. Phải thu dài hạn khác (về nguồn vốn) | chỉ lấy khi số dư dương các dòng thuộc TK 334*, TK 338* |
| 219 | 7. Dự phòng phải thu dài hạn khó đòi | tổng số dư các dòng thuộc TK 2293* |
| 220 | II. Tài sản cố định (220 = 221 + 224 + 227 + 230) | [221] + [224] + [227] + [230] |
| 221 | 1. Tài sản cố định hữu hình (221 = 222 + 223) | [222] + [223] |
| 222 | - Historical costs | tổng số dư các dòng thuộc TK 211* |
| 223 | -  Khấu hao lũy kế | tổng số dư các dòng thuộc TK 2141* |
| 224 | 2. Tài sản cố định thuê tài chính (224 = 225 + 226) | [225] + [226] |
| 225 | - Historical costs | tổng số dư các dòng thuộc TK 212* |
| 226 | -  Khấu hao lũy kế | tổng số dư các dòng thuộc TK 2142* |
| 227 | 3. Tài sản cố định vô hình (227 = 228 + 229) | [228] + [229] |
| 228 | - Historical costs | tổng số dư các dòng thuộc TK 213* |
| 229 | -  Khấu hao lũy kế | tổng số dư các dòng thuộc TK 2143* |
| 230 | III. Investment properties (230 = 231 + 232) | [231] + [232] |
| 231 | - Historical costs | tổng số dư các dòng thuộc TK 217* |
| 232 | -  Khấu hao lũy kế | tổng số dư các dòng thuộc TK 2147* |
| 240 | IV. Tài sản dở dang dài hạn (240 = 241 + 242) | [241] + [242] |
| 241 | 1. Chi phí sản xuất, kinh doanh dở dang dài hạn | tổng số dư các dòng thuộc TK 154* |
| 242 | 2. Chi phí xây dựng cơ bản dở dang | tổng số dư các dòng thuộc TK 241* |
| 250 | V. Các khoản đầu tư tài chính dài hạn (250 = 251 + 252 + 253 + 254 + 255) | [251] + [252] + [253] + [254] + [255] |
| 251 | 1. Đầu tư vào công ty con | tổng số dư các dòng thuộc TK 221* |
| 252 | 2. Đầu tư vào công ty liên doanh, liên kết | tổng số dư các dòng thuộc TK 222* |
| 253 | 3. Đầu tư góp vốn vào đơn vị khác | tổng số dư các dòng thuộc TK 2281* |
| 254 | 4. Dự phòng đầu tư tài chính dài hạn | tổng số dư các dòng thuộc TK 2292* |
| 255 | 5. Đầu tư nắm giữ đến ngày đáo hạn | tổng số dư các dòng thuộc TK 1281*, TK 1282*, TK 1288* |
| 260 | VI. Tài sản dài hạn khác (260 = 261 + 262 + 263 + 268) | [261] + [262] + [263] + [268] |
| 261 | 1. Chi phí trả trước dài hạn | tổng số dư các dòng thuộc TK 242* |
| 262 | 2. Tài sản thuế thu nhập hoãn lại | tổng số dư các dòng thuộc TK 243* |
| 263 | 3. Thiết bị, vật tư, phụ tùng thay thế dài hạn | tổng số dư các dòng thuộc TK 1534* |
| 268 | 4. Tài sản dài hạn khác | tổng số dư các dòng thuộc TK 2288* |
| 440 | TỔNG CỘNG NGUỒN VỐN (440 = 300 + 400) | [300] + [400] |
| 300 | C - NỢ PHẢI TRẢ (300 = 310 + 330) | [310] + [330] |
| 310 | III. Các khoản phải thu ngắn hạn (130 = 131 + 132 + 133 + 134 + 135 + 136 + 137 + 139) | [311] + [312] + [313] + [314] + [315] + [316] + [317] + [318] + [319] + [320] + [321] + [322] + [323] + [324] |
| 311 | 1. Short-term trade payables | -sum_if_neg các dòng thuộc TK 331* |
| 312 | 2. Short-term prepayments from customers | -sum_if_neg các dòng thuộc TK 131* |
| 313 | 3. Taxes and other payables to government budget | -sum_if_neg các dòng thuộc TK 333* |
| 314 | 4. Payables to employees | -sum_if_neg các dòng thuộc TK 334* |
| 315 | 5. Chi phí phải trả ngắn hạn | đổi dấu tổng các dòng thuộc TK 335* |
| 316 | 6. Phải trả nội bộ ngắn hạn | đổi dấu tổng các dòng thuộc TK 3362*, TK 3363*, TK 3368* |
| 317 | 7. Phải trả theo tiến độ kế hoạch hợp đồng xây dựng | -sum_if_neg các dòng thuộc TK 337* |
| 318 | 8. Doanh thu chưa thực hiện ngắn hạn | -sum_if_neg các dòng thuộc TK 3387* |
| 319 | 9. Phải trả ngắn hạn khác | -sum_if_neg các dòng thuộc TK 138*, TK 338*, TK 344*, TK 141* (có điều kiện loại trừ) |
| 320 | 10. Vay và nợ thuê tài chính ngắn hạn | đổi dấu tổng các dòng thuộc TK 341*, TK 34311* |
| 321 | 11. Dự phòng phải trả ngắn hạn khác | đổi dấu tổng các dòng thuộc TK 352* |
| 322 | 12. Quỹ khen thưởng, phúc lợi | đổi dấu tổng các dòng thuộc TK 353* |
| 323 | 13. Quỹ bình ổn giá | đổi dấu tổng các dòng thuộc TK 357* |
| 324 | 14. Giao dịch mua bán lại trái phiếu chính phủ | -sum_if_neg các dòng thuộc TK 171* |
| 330 | III. Các khoản phải thu ngắn hạn (130 = 131 + 132 + 133 + 134 + 135 + 136 + 137 + 139) | [331] + [332] + [333] + [334] + [335] + [336] + [337] + [338] + [339] + [340] + [341] + [342] + [343] |
| 331 | 1. Long-term trade payables | -sum_if_neg các dòng thuộc TK 331* |
| 332 | 2. Long-term prepayments from customers | -sum_if_neg các dòng thuộc TK 131* |
| 333 | 3. Chi phí phải trả dài hạn | đổi dấu tổng các dòng thuộc TK 335* |
| 334 | 4. Phải trả nội bộ về vốn kinh doanh | đổi dấu tổng các dòng thuộc TK 3361* |
| 335 | 5. Phải trả nội bộ dài hạn | đổi dấu tổng các dòng thuộc TK 3362*, TK 3363*, TK 3368* |
| 336 | 6. Doanh thu chưa thực hiện dài hạn | -sum_if_neg các dòng thuộc TK 3387* |
| 337 | 7. Phải trả dài hạn khác | -sum_if_neg các dòng thuộc TK 338*, TK 344*, TK 141*, TK 138* (có điều kiện loại trừ) |
| 338 | 8. Vay và nợ thuê tài chính dài hạn | [338a] + [338b] |
| 338a | 8. Vay và nợ thuê tài chính dài hạn | -sum_if_neg các dòng thuộc TK 341*, TK 34311*, TK 34313* |
| 338b | 8. Vay và nợ thuê tài chính dài hạn | -sum_if_neg các dòng thuộc TK 34312* |
| 339 | 9. Trái phiếu chuyển đổi | đổi dấu tổng các dòng thuộc TK 3432* |
| 340 | 10. Cổ phiếu ưu đãi | đổi dấu tổng các dòng thuộc TK 41112* (có điều kiện loại trừ) |
| 341 | 11. Thuế thu nhập hoãn lại phải trả | đổi dấu tổng các dòng thuộc TK 347* |
| 342 | 12. Dự phòng phải trả dài hạn | đổi dấu tổng các dòng thuộc TK 352* |
| 343 | 13. Quỹ phát triển khoa học và công nghệ | đổi dấu tổng các dòng thuộc TK 356* |
| 400 | D - VỐN CHỦ SỞ HỮU (400 = 410 + 430) | [410] + [430] |
| 410 | I. Owner’s equity (410 = 411 + 412 + 413 + 414 + 415 + 416 + 417 + 418 + 419 + 420 + 421 + 422) | [411] + [412] + [413] + [414] + [415] + [416] + [417] + [418] + [419] + [420] + [421] + [422] |
| 411 | 1. Doanh thu bán hàng và cung cấp dịch vụ | đổi dấu tổng các dòng thuộc TK 4111* |
| 411a | - Cổ phiếu phổ thông có quyền biểu quyết | đổi dấu tổng các dòng thuộc TK 41111* |
| 411b | - Cổ phiếu ưu đãi | đổi dấu tổng các dòng thuộc TK 41112* |
| 412 | 2. Capital surplus | đổi dấu tổng các dòng thuộc TK 4112* |
| 413 | 3. Quyền chọn chuyển đổi trái phiếu | đổi dấu tổng các dòng thuộc TK 4113* |
| 414 | 4. Vốn khác của chủ sở hữu | đổi dấu tổng các dòng thuộc TK 4118* |
| 415 | 5. Cổ phiếu quỹ | đổi dấu tổng các dòng thuộc TK 419* |
| 416 | 6. Chênh lệch đánh giá lại tài sản | đổi dấu tổng các dòng thuộc TK 412* |
| 417 | 7. Chênh lệch tỷ giá hối đoái | đổi dấu tổng các dòng thuộc TK 413* |
| 418 | 8. Quỹ đầu tư phát triển | đổi dấu tổng các dòng thuộc TK 414* |
| 419 | 9. Quỹ hỗ trợ sắp xếp doanh nghiệp | đổi dấu tổng các dòng thuộc TK 417* |
| 420 | 10. Quỹ khác thuộc vốn chủ sở hữu | đổi dấu tổng các dòng thuộc TK 418* |
| 421 | 11. Lợi nhuận sau thuế chưa phân phối | [421a] + [421b] |
| 421a | - LNST chưa phân phối lũy kế đến cuối kỳ trước | đổi dấu tổng các dòng thuộc TK 4211* |
| 421b | - LNST chưa phân phối kỳ này | đổi dấu tổng các dòng thuộc loại TK lợi nhuận chưa phân phối (có điều kiện loại trừ); đổi dấu tổng các dòng thuộc TK 4212*; tổng số dư các dòng thuộc loại TK income_deduction; [421b] - [421b] + [421b] |
| 422 | 12. Nguồn vốn đầu tư XDCB | đổi dấu tổng các dòng thuộc TK 441* |
| 430 | II. Nguồn kinh phí và quỹ khác (430 = 431 + 432) | [431] + [432] |
| 431 | 1. Nguồn kinh phí | đổi dấu tổng các dòng thuộc TK 161*, TK 461* |
| 432 | 2. Nguồn kinh phí đã hình thành TSCĐ | đổi dấu tổng các dòng thuộc TK 466* |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Mức tin cậy: [Code]

### Bảng cân đối kế toán

Báo cáo Bảng cân đối kế toán hiển thị tình trạng tài chính của doanh nghiệp tại một thời điểm nhất định.

#### Dòng tổng, số dư đầu kỳ và cuối kỳ

Số dư đầu kỳ
Số dư đầu kỳ của mỗi dòng được tính bằng tổng các dòng phát sinh trong kỳ trước đó cộng với số dư đầu kỳ của kỳ trước.
*   Công thức: Số dư đầu kỳ = Số dư đầu kỳ kỳ trước + Tổng phát sinh kỳ trước.
*   Quy tắc ngày: Tính đến ngày trước ngày bắt đầu của kỳ báo cáo.
*   Quy tắc làm tròn: Chưa xác định [?].

Số dư cuối kỳ
Số dư cuối kỳ của mỗi dòng được tính bằng số dư đầu kỳ cộng với tổng phát sinh trong kỳ.
*   Công thức: Số dư cuối kỳ = Số dư đầu kỳ + Tổng phát sinh trong kỳ.
*   Quy tắc ngày: Tính đến ngày cuối cùng của kỳ báo cáo.
*   Quy tắc làm tròn: Chưa xác định [?].

Dòng tổng
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo Bảng cân đối kế toán thuộc loại Báo cáo tài chính (công thức), cung cấp thông tin về tình trạng tài sản và nguồn vốn của doanh nghiệp tại một thời điểm nhất định.

Truy cập báo cáo tại: Kế toán → Báo cáo → Statement Reports → Bảng cân đối kế toán.

#### 7.1 Các chỉ tiêu
Bảng được sinh từ khai báo dòng báo cáo. [n] là giá trị chỉ tiêu mã n. TK 121* là các tài khoản có mã bắt đầu bằng 121.

| Mã | Chỉ tiêu | Cách tính |
|---|---|---|
| 270 | TỔNG CỘNG TÀI SẢN (270 = 100 + 200) | [100] + [200] |
| 100 | A - CURRENT ASSETS (100 = 110 + 120 + 130 + 140 + 150) | [110] + [120] + [130] + [140] + [150] |
| 110 | I. Tiền và các khoản tương đương tiền (110 = 111 + 112) | [111] + [112] |
| 111 | 1. Tiền | tổng số dư các dòng thuộc loại TK tiền |
| 112 | 2. Các khoản tương đương tiền | tổng số dư các dòng thuộc TK 1281*, TK 1288* |
| 120 | II. Cash flows from investing activities (120 = 121 + 122 + 123) | [121] + [122] + [123] |
| 121 | 1. Trading securities | tổng số dư các dòng thuộc TK 121* |
| 122 | 2. Allowances for decline in value of trading securities | tổng số dư các dòng thuộc TK 2291* |
| 123 | 3. Held to maturity investments | tổng số dư các dòng thuộc TK 1281*, TK 1282*, TK 1288* |
| 130 | III. Các khoản phải thu ngắn hạn (130 = 131 + 132 + 133 + 134 + 135 + 136 + 137 + 139) | [131] + [132] + [133] + [134] + [135] + [136] + [137] + [139] |
| 131 | 1. Short-term trade receivables | chỉ lấy khi số dư dương các dòng thuộc TK 131* |
| 132 | 2. Short-term prepayments to suppliers | chỉ lấy khi số dư dương các dòng thuộc TK 331* |
| 133 | 3. Phải thu nội bộ ngắn hạn | tổng số dư các dòng thuộc TK 1362*, TK 1363*, TK 1368* |
| 134 | 4. Phải thu theo tiến độ kế hoạch hợp đồng xây dựng | chỉ lấy khi số dư dương các dòng thuộc TK 337* |
| 135 | 5. Phải thu về cho vay ngắn hạn | tổng số dư các dòng thuộc TK 1283* |
| 136 | 6. Phải thu ngắn hạn khác | chỉ lấy khi số dư dương các dòng thuộc TK 334*, TK 338*, TK 1385*, TK 1388*, TK 141*, TK 244* |
| 137 | 7. Dự phòng phải thu ngắn hạn khó đòi | chỉ lấy khi số dư âm các dòng thuộc TK 2293* |
| 139 | 8. Tài sản thiếu chờ xử lý | chỉ lấy khi số dư dương các dòng thuộc TK 1381 |
| 140 | IV. Hàng tồn kho (140 = 141 + 149) | [141] + [149] |
| 141 | 1. Nguồn kinh phí | [141a] + [141b] + [141c] |
| 141a | 1.a. Toàn bộ Hàng tồn kho | tổng số dư các dòng thuộc TK 15* |
| 141b | 1.b. Trừ Chi phí sản xuất, kinh doanh dở dang Dài hạn | [241] (đổi dấu tổng) |
| 141c | 1.c. Trừ Công cụ và Phụ tùng thay thế Dài hạn | [263] (đổi dấu tổng) |
| 149 | 2. Allowances for decline in value of inventories | tổng số dư các dòng thuộc TK 2294* |
| 150 | V. Tài sản ngắn hạn khác (150 = 151 + 152 + 153 + 154 + 155) | [151] + [152] + [153] + [154] + [155] |
| 151 | 1. Chi phí trả trước ngắn hạn | tổng số dư các dòng thuộc TK 242* |
| 152 | 2. Thuế GTGT được khấu trừ | tổng số dư các dòng thuộc TK 133* |
| 153 | 3. Thuế và các khoản phải thu Nhà nước | chỉ lấy khi số dư dương các dòng thuộc TK 333* |
| 154 | 4. Giao dịch mua bán lại trái phiếu chính phủ | chỉ lấy khi số dư dương các dòng thuộc TK 171* |
| 155 | 5. Tài sản ngắn hạn khác | tổng số dư các dòng thuộc TK 2288*, TK 111*-0*, TK 112*-0*, TK 113*-0*, TK 111*, TK 112*, TK 113*, loại TK tài sản ngắn hạn |
| 200 | B - TÀI SẢN DÀI HẠN (200 = 210 + 220 + 240 + 250 + 260) | [210] + [220] + [240] + [250] + [260] |
| 210 | III. Các khoản phải thu ngắn hạn (130 = 131 + 132 + 133 + 134 + 135 + 136 + 137 + 139) | [211] + [212] + [213] + [214] + [215] + [216] + [219] |
| 211 | 1. Long-term trade receivables | chỉ lấy khi số dư dương các dòng thuộc TK 131* |
| 212 | 2. Long-term prepayments to suppliers | chỉ lấy khi số dư dương các dòng thuộc TK 331 |

#### Ví dụ
Ví dụ số liệu minh họa cho các chỉ tiêu trong báo cáo.

| Mã | Chỉ tiêu | Số dư |
|---|---|---|
| 111 | 1. Tiền | 100 |
| 112 | 2. Các khoản tương đương tiền | 50 |
| 110 | I. Tiền và các khoản tương đương tiền | 150 |

Kiểm tra phép tính: 100 + 50 = 150

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Statement Reports → Bảng cân đối kế toán | Hiển thị đầy đủ tính năng kế toán |

## 12. Hỏi đáp
#### Cột Số dư lấy từ đâu?
Lấy từ trường Số dư (balance). Nguồn: Số dư của dòng báo cáo (balance). Xem mục 7.

#### Cột Mã số lấy từ đâu?
Lấy từ trường Mã số (line_code). Nguồn: Mã số của dòng báo cáo. Xem mục 7.

#### Cột Thuyết minh lấy từ đâu?
Lấy từ trường Thuyết minh (statement). Nguồn: Thuyết minh của dòng báo cáo (statement). Xem mục 7.

#### Vì sao số dư đầu kỳ của mỗi dòng khác với số dư cuối kỳ của kỳ trước?
Số dư đầu kỳ được tính bằng tổng phát sinh kỳ trước cộng với số dư đầu kỳ kỳ trước. Hệ thống tính đến ngày trước ngày bắt đầu của kỳ báo cáo.

#### Vì sao báo cáo thiếu dòng tổng?
Báo cáo Bảng cân đối kế toán không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
