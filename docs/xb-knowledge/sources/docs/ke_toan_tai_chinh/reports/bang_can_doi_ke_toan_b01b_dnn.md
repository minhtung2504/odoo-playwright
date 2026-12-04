---
title: Bảng cân đối kế toán (B01b-DNN)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: B01b-DNN
report_id: l10n_vn_xb_account_reports:balance_sheet_c133_b01b_report
do_tin_cay: Code
cap_nhat: 2026-11-28
nguon: ollama
---
# Bảng cân đối kế toán (B01b-DNN)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-28 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: Báo cáo tài chính (công thức).

## 1. Báo cáo dùng để làm gì
Báo cáo Bảng cân đối kế toán (B01b-DNN) dùng để tổng hợp tình hình tài sản và nguồn vốn của doanh nghiệp tại một thời điểm nhất định. Kế toán trưởng và ban lãnh đạo sử dụng báo cáo này để đánh giá sức khỏe tài chính và khả năng thanh toán của đơn vị. Số liệu báo cáo được tổng hợp từ các chứng từ kế toán và số dư các tài khoản trên hệ thống.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| [?] Chưa tìm thấy menu mở báo cáo | - |

## 3. Các cách xem và khác biệt
Báo cáo mở dưới dạng màn hình báo cáo. Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc trên màn hình | Bật |
|---|---|
| Khoảng ngày | không |
| Mở rộng tất cả | có |
| Sổ nhật ký | có |

## 5. Dữ liệu nào được đưa vào
Dữ liệu được đưa vào báo cáo bao gồm:
- Dữ liệu lấy từ các bút toán kế toán (`account.move`) thuộc các loại tài khoản thuộc nhóm Tài sản, Nợ phải thu, Vốn chủ sở hữu, Nợ phải trả và Các khoản phải trích.
- Hệ thống lọc các bút toán có trạng thái đã ghi sổ (`posted`) và thuộc công ty được chọn trong bộ lọc báo cáo.
- Dữ liệu được lọc theo khoảng thời gian từ ngày bắt đầu đến ngày kết thúc của báo cáo.
- Các dòng dữ liệu được nhóm theo loại tài khoản và cấp độ tài khoản để phản ánh đúng cấu trúc bảng cân đối kế toán.
- Các bút toán thuộc loại tài khoản không thuộc các nhóm trên hoặc có trạng thái khác với đã ghi sổ sẽ bị loại bỏ khỏi báo cáo.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu bằng phần tiêu đề và thông tin định danh báo cáo. Nội dung báo cáo được chia thành các nhóm dữ liệu chính bao gồm:
*   Tài sản: Nhóm các tài khoản thuộc loại tài sản.
*   Nợ phải trả: Nhóm các tài khoản thuộc loại nợ phải trả.
*   Vốn chủ sở hữu: Nhóm các tài khoản thuộc loại vốn chủ sở hữu.

Các dòng dữ liệu được sắp xếp theo thứ tự mã tài khoản và thứ tự hiển thị trong cấu hình báo cáo. Các dòng tổng được hiển thị ngay sau nhóm dữ liệu tương ứng để tổng hợp giá trị của nhóm đó.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Số dư | Balance | `balance` | [?] | Lấy từ trường Số dư (balance) của tài khoản. | Số dư của tài khoản (balance) | [Code] |

### 7.1 Các chỉ tiêu
Bảng sinh từ khai báo dòng báo cáo. [n] là giá trị chỉ tiêu mã n. TK 121* là các tài khoản có mã bắt đầu bằng 121.

| Mã | Chỉ tiêu | Cách tính |
|---|---|---|
| b01b_300 | TỔNG CỘNG TÀI SẢN (300 = 100 + 200) | [b01b_100] + [b01b_200] |
| b01b_100 | A - TÀI SẢN NGẮN HẠN (100 = 110 + 120 + 130 + 140 + 150) | [b01b_110] + [b01b_120] + [b01b_130] + [b01b_140] + [b01b_150] |
| b01b_110 | I. Tiền và các khoản tương đương tiền | tổng số dư các dòng thuộc loại TK tiền |
| b01b_120 | II. Lưu chuyển tiền từ hoạt động đầu tư (120 = 121 + 122 + 123) | [b01b_121] + [b01b_122] + [b01b_123] |
| b01b_121 | 1. Chứng khoán kinh doanh | tổng số dư các dòng thuộc TK 121* |
| b01b_122 | 2. Dự phòng giảm giá chứng khoán kinh doanh | tổng số dư các dòng thuộc TK 2291* |
| b01b_123 | 3. Đầu tư nắm giữ đến ngày đáo hạn | tổng số dư các dòng thuộc TK 1281*, TK 1288* |
| b01b_130 | III. Các khoản phải thu ngắn hạn (130 = 131 + 132 + 133 + 134 + 135) | [b01b_131] + [b01b_132] + [b01b_133] + [b01b_134] + [b01b_135] |
| b01b_131 | 1. Phải thu ngắn hạn của khách hàng | chỉ lấy khi số dư dương các dòng thuộc TK 131* |
| b01b_132 | 2. Trả trước cho người bán ngắn hạn | chỉ lấy khi số dư dương các dòng thuộc TK 331* |
| b01b_133 | 3. Phải thu ngắn hạn khác | chỉ lấy khi số dư dương các dòng thuộc TK 334*, TK 338*, TK 1386*, TK 1388*, TK 141*, TK 1368* |
| b01b_134 | 4. Tài sản thiếu chờ xử lý | chỉ lấy khi số dư dương các dòng thuộc TK 1381 |
| b01b_135 | 5. Dự phòng phải thu ngắn hạn khó đòi | chỉ lấy khi số dư âm các dòng thuộc TK 2293* |
| b01b_140 | IV. Hàng tồn kho (140 = 141 + 142) | [b01b_141] + [b01b_142] |
| b01b_141 | 1. Hàng tồn kho | tổng số dư các dòng thuộc TK 15* |
| b01b_142 | 2. Dự phòng giảm giá hàng tồn kho | tổng số dư các dòng thuộc TK 2294* |
| b01b_150 | V. Tài sản ngắn hạn khác (150 = 151 + 152) | [b01b_151] + [b01b_152] |
| b01b_151 | 1. Thuế GTGT được khấu trừ | tổng số dư các dòng thuộc TK 133* |
| b01b_152 | 2. Tài sản ngắn hạn khác | chỉ lấy khi số dư dương các dòng thuộc TK 242*, TK 333*, TK 111*-0*, TK 112*-0*, TK 111*, TK 112*, loại TK tài sản ngắn hạn |
| b01b_200 | B - TÀI SẢN DÀI HẠN (200 = 210 + 220 + 230 + 240 + 250 + 260) | [b01b_210] + [b01b_220] + [b01b_230] + [b01b_240] + [b01b_250] + + [b01b_260] |
| b01b_210 | I. Các khoản phải thu dài hạn (210 = 211 + 212 + 213 + 214 + 215) | [b01b_211] + [b01b_212] + [b01b_213] + [b01b_214] + [b01b_215] |
| b01b_211 | 1. Phải thu dài hạn của khách hàng | chỉ lấy khi số dư dương các dòng thuộc TK 131* |
| b01b_212 | 2. Trả trước cho người bán dài hạn | chỉ lấy khi số dư dương các dòng thuộc TK 331* |
| b01b_213 | 3. Vốn kinh doanh ở đơn vị trực thuộc | tổng số dư các dòng thuộc TK 1361* |
| b01b_214 | 4. Phải thu dài hạn khác | chỉ lấy khi số dư dương các dòng thuộc TK 334*, TK 338*, TK 1386*, TK 1388*, TK 141*, TK 1368* |
| b01b_215 | 5. Dự phòng phải thu dài hạn khó đòi | tổng số dư các dòng thuộc TK 2293* |
| b01b_220 | II. Tài sản cố định (220 = 221 + 222) | [b01b_221] + [b01b_222] |
| b01b_221 | - Nguyên giá | tổng số dư các dòng thuộc TK 211* |
| b01b_222 | - Giá trị hao mòn lũy kế | tổng số dư các dòng thuộc TK 2141*, TK 2142*, TK 2143* |
| b01b_230 | III. Bất động sản đầu tư (230 = 231 + 232) | [b01b_231] + [b01b_232] |
| b01b_231 | - Nguyên giá | tổng số dư các dòng thuộc TK 217* |
| b01b_232 | - Giá trị hao mòn lũy kế | tổng số dư các dòng thuộc TK 2147* |
| b01b_240 | IV. Xây dựng cơ bản dở dang | tổng số dư các dòng thuộc TK 241* |
| b01b_250 | V. Các khoản đầu tư tài chính dài hạn (250 = 251 + 252 + 253) | [b01b_251] + [b01b_252] + [b01b_253] |
| b01b_251 | 1. Đầu tư góp vốn vào đơn vị khác | tổng số dư các dòng thuộc TK 228* |
| b01b_252 | 2. Dự phòng đầu tư tài chính dài hạn | tổng số dư các dòng thuộc TK 2292* |
| b01b_253 | 3. Đầu tư nắm giữ đến ngày đáo hạn | tổng số dư các dòng thuộc TK 1281*, TK 1288* |
| b01b_260 | VI. Tài sản dài hạn khác | chỉ lấy khi số dư dương các dòng thuộc TK 242*, TK 333*, TK 111*-0*, TK 112*-0*, TK 111*, TK 112*, loại TK tài sản ngắn hạn |
| b01b_600 | TỔNG CỘNG NGUỒN VỐN (600 = 400 + 500) | [b01b_400] + [b01b_500] |
| b01b_400 | C - NỢ PHẢI TRẢ (400 = 410 + 420) | [b01b_410] + [b01b_420] |
| b01b_410 | I. Nợ ngắn hạn (410 = 411 + 412 + 413 + 414 + 415 + 416 + 417 + 418) | [b01b_411] + [b01b_412] + [b01b_413] + [b01b_414] + [b01b_415] + [b01b_416] |
| b01b_411 | 1. Phải trả người bán ngắn hạn | -sum_if_neg các dòng thuộc TK 331* |
| b01b_412 | 2. Người mua trả tiền trước ngắn hạn | -sum_if_neg các dòng thuộc TK 131* |
| b01b_413 | 3. Thuế và các khoản phải nộp Nhà nước | -sum_if_neg các dòng thuộc TK 333* |
| b01b_414 | 4. Phải trả người lao động | -sum_if_neg các dòng thuộc TK 334* |
| b01b_415 | 5. Phải trả ngắn hạn khác | -sum_if_neg các dòng thuộc TK 335*, TK 3368*, TK 338*, TK 1388* |
| b01b_416 | 6. Vay và nợ thuê tài chính ngắn hạn | đổi dấu tổng các dòng thuộc TK 341* |
| b01b_417 | 7. Dự phòng phải trả ngắn hạn khác | đổi dấu tổng các dòng thuộc TK 352* |
| b01b_418 | 8. Quỹ khen thưởng, phúc lợi | đổi dấu tổng các dòng thuộc TK 353* |
| b01b_420 | II. Nợ dài hạn (420 = 421 + 422 + 423 + 424 + 425 + 426 + 427) | [b01b_421] + [b01b_422] + [b01b_423] + [b01b_424] + [b01b_425] + [b01b_426] + + [b01b_427] |
| b01b_421 | 1. Phải trả người bán dài hạn | -sum_if_neg các dòng thuộc TK 331* |
| b01b_422 | 2. Người mua trả tiền trước dài hạn | -sum_if_neg các dòng thuộc loại TK phải thu (có điều kiện loại trừ) |
| b01b_423 | 3. Phải trả nội bộ về vốn kinh doanh | đổi dấu tổng các dòng thuộc TK 3361* |
| b01b_424 | 4. Phải trả dài hạn khác | -sum_if_neg các dòng thuộc TK 335*, TK 3368*, TK 338*, TK 1388* |
| b01b_425 | 5. Các khoản vay dài hạn và nghĩa vụ thuê tài chính | -sum_if_neg các dòng thuộc TK 341* |
| b01b_426 | 6. Dự phòng phải trả dài hạn | đổi dấu tổng các dòng thuộc TK 352* |
| b01b_427 | 7. Quỹ phát triển khoa học và công nghệ | đổi dấu tổng các dòng thuộc TK 356* |
| b01b_500 | D - VỐN CHỦ SỞ HỮU (500 = 511 + 512 + 513 + 514 + 515 + 516 + 517) | [b01b_511] + [b01b_512] + [b01b_513] + [b01b_514] + [b01b_515] + [b01b_516] + [b01b_517] |
| b01b_511 | 1. Vốn góp của chủ sở hữu | đổi dấu tổng các dòng thuộc TK 4111* |
| b01b_512 | 2. Thặng dư vốn cổ phần | đổi dấu tổng các dòng thuộc TK 4112* |
| b01b_513 | 3. Vốn khác của chủ sở hữu | đổi dấu tổng các dòng thuộc TK 4118* |
| b01b_514 | 4. Cổ phiếu quỹ | đổi dấu tổng các dòng thuộc TK 419* |
| b01b_515 | 5. Chênh lệch tỷ giá hối đoái | đổi dấu tổng các dòng thuộc TK 413* |
| b01b_516 | 6. Quỹ khác thuộc vốn chủ sở hữu | đổi dấu tổng các dòng thuộc TK 418* |
| b01b_517 | 7. Lợi nhuận sau thuế chưa phân phối | đổi dấu tổng các dòng thuộc TK 421*, loại TK lợi nhuận chưa phân phối; đổi dấu tổng các dòng thuộc loại TK income_deduction; [b01b_517] - [b01b_517] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.
Không có số dư đầu kỳ.
Không có số dư cuối kỳ.

## 9. Ví dụ
| Mã | Chỉ tiêu | Cách tính |
|---|---|---|
| b01b_300 | TỔNG CỘNG TÀI SẢN (300 = 100 + 200) | [b01b_100] + [b01b_200] |
| b01b_100 | A - TÀI SẢN NGẮN HẠN (100 = 110 + 120 + 130 + 140 + 150) | [b01b_110] + [b01b_120] + [b01b_130] + [b01b_140] + [b01b_150] |
| b01b_110 | I. Tiền và các khoản tương đương tiền | tổng số dư các dòng thuộc loại TK tiền |
| b01b_120 | II. Lưu chuyển tiền từ hoạt động đầu tư (120 = 121 + 122 + 123) | [b01b_121] + [b01b_122] + [b01b_123] |
| b01b_121 | 1. Chứng khoán kinh doanh | tổng số dư các dòng thuộc TK 121* |
| b01b_122 | 2. Dự phòng giảm giá chứng khoán kinh doanh | tổng số dư các dòng thuộc TK 2291* |
| b01b_123 | 3. Đầu tư nắm giữ đến ngày đáo hạn | tổng số dư các dòng thuộc TK 1281*, TK 1288* |
| b01b_130 | III. Các khoản phải thu ngắn hạn (130 = 131 + 132 + 133 + 134 + 135) | [b01b_131] + [b01b_132] + [b01b_133] + [b01b_134] + [b01b_135] |
| b01b_131 | 1. Phải thu ngắn hạn của khách hàng | chỉ lấy khi số dư dương các dòng thuộc TK 131* |
| b01b_132 | 2. Trả trước cho người bán ngắn hạn | chỉ lấy khi số dư dương các dòng thuộc TK 331* |
| b01b_133 | 3. Phải thu ngắn hạn khác | chỉ lấy khi số dư dương các dòng thuộc TK 334*, TK 338*, TK 1386*, TK 1388*, TK 141*, TK 1368* |
| b01b_134 | 4. Tài sản thiếu chờ xử lý | chỉ lấy khi số dư dương các dòng thuộc TK 1381 |
| b01b_135 | 5. Dự phòng phải thu ngắn hạn khó đòi | chỉ lấy khi số dư âm các dòng thuộc TK 2293* |
| b01b_140 | IV. Hàng tồn kho (140 = 141 + 142) | [b01b_141] + [b01b_142] |
| b01b_141 | 1. Hàng tồn kho | tổng số dư các dòng thuộc TK 15* |
| b01b_142 | 2. Dự phòng giảm giá hàng tồn kho | tổng số dư các dòng thuộc TK 2294* |
| b01b_150 | V. Tài sản ngắn hạn khác (150 = 151 + 152) | [b01b_151] + [b01b_152] |
| b01b_151 | 1. Thuế GTGT được khấu trừ | tổng số dư các dòng thuộc TK 133* |
| b01b_152 | 2. Tài sản ngắn hạn khác | chỉ lấy khi số dư dương các dòng thuộc TK 242*, TK 333*, TK 111*-0*, TK 112*-0*, TK 111*, TK 112*, loại TK tài sản ngắn hạn |
| b01b_200 | B - TÀI SẢN DÀI HẠN (200 = 210 + 220 + 230 + 240 + 250 + 260) | [b01b_210] + [b01b_220] + [b01b_230] + [b01b_240] + [b01b_250] + + [b01b_260] |
| b01b_210 | I. Các khoản phải thu dài hạn (210 = 211 + 212 + 213 + 214 + 215) | [b01b_211] + [b01b_212] + [b01b_213] + [b01b_214] + [b01b_215] |
| b01b_211 | 1. Phải thu dài hạn của khách hàng | chỉ lấy khi số dư dương các dòng thuộc TK 131* |
| b01b_212 | 2. Trả trước cho người bán dài hạn | chỉ lấy khi số dư dương các dòng thuộc TK 331* |
| b01b_213 | 3. Vốn kinh doanh ở đơn vị trực thuộc | tổng số dư các dòng thuộc TK 1361* |
| b01b_214 | 4. Phải thu dài hạn khác | chỉ lấy khi số dư dương các dòng thuộc TK 334*, TK 338*, TK 1386*, TK 1388*, TK 141*, TK 1368* |
| b01b_215 | 5. Dự phòng phải thu dài hạn khó đòi | chỉ lấy khi số dư âm các dòng thuộc TK 2293* |
| b01b_220 | II. Tài sản cố định (220 = 221 + 222) | [b01b_221] + [b01b_222] |
| b01b_221 | - Nguyên giá | tổng số dư các dòng thuộc TK 211* |
| b01b_222 | - Giá trị hao mòn lũy kế | tổng số dư các dòng thuộc TK 2141*, TK 2142*, TK 2143* |
| b01b_230 | III. Bất động sản đầu tư (230 = 231 + 232) | [b01b_231] + [b01b_232] |
| b01b_231 | - Nguyên giá | tổng số dư các dòng thuộc TK 217* |
| b01b_232 | - Giá trị hao mòn lũy kế | tổng số dư các dòng thuộc TK 2147* |
| b01b_240 | IV. Xây dựng cơ bản dở dang | tổng số dư các dòng thuộc TK 241* |
| b01b_250 | V. Các khoản đầu tư tài chính dài hạn (250 = 251 + 252 + 253) | [b01b_251] + [b01b_252] + [b01b_253] |
| b01b_251 | 1. Đầu tư góp vốn vào đơn vị khác | tổng số dư các dòng thuộc TK 228* |
| b01b_252 | 2. Dự phòng đầu tư tài chính dài hạn | tổng số dư các d... |

### Ví dụ

Bảng sau trình bày ví dụ số liệu minh họa cho các chỉ tiêu trong báo cáo.

| Chỉ tiêu | Số dư |
|---|---|
| 1. Hàng tồn kho (b01b_141) | 100.000.000 |
| 2. Dự phòng giảm giá hàng tồn kho (b01b_142) | -10.000.000 |
| IV. Hàng tồn kho (b01b_140) | 90.000.000 |

Kiểm tra phép tính:
100.000.000 + (-10.000.000) = 90.000.000

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| [?] Chưa tìm thấy menu mở báo cáo | - |

## 12. Hỏi đáp
#### Cột Số dư lấy từ đâu?
Lấy từ trường Số dư (balance) của tài khoản. Nguồn: Số dư của tài khoản (balance). Xem mục 7.

#### Vì sao báo cáo thiếu dòng tổng?
Báo cáo không có dòng tổng riêng và không có số dư đầu kỳ hoặc cuối kỳ.

#### Vì sao báo cáo thiếu số dư?
Hệ thống không hiển thị số dư đầu kỳ và số dư cuối kỳ trên báo cáo này.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
