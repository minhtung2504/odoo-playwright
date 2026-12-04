---
title: Bảng cân đối kế toán (B01a-DNN)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: B01a-DNN
report_id: l10n_vn_xb_account_reports:balance_sheet_c133_b01a_report
do_tin_cay: Code
cap_nhat: 2026-11-28
nguon: ollama
---
# Bảng cân đối kế toán (B01a-DNN)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-28 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: Báo cáo tài chính (công thức).

## 1. Báo cáo dùng để làm gì
Báo cáo Bảng cân đối kế toán (B01a-DNN) dùng để tổng hợp tình hình tài sản và nguồn vốn của doanh nghiệp tại một thời điểm nhất định. Kế toán viên và nhà quản trị sử dụng báo cáo này để theo dõi biến động tài chính và đảm bảo tính cân đối giữa tài sản và nguồn vốn. Số liệu trong báo cáo được tổng hợp từ các chứng từ kế toán và các loại tài khoản thuộc hệ thống tài khoản kế toán.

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
- Dữ liệu từ các bút toán kế toán (`account.move`) thuộc các loại tài khoản thuộc nhóm Tài sản, Nợ phải thu, Vốn chủ sở hữu, Nợ phải trả và Chi phí phải trả.
- Các bút toán có trạng thái đã xác nhận (`posted`) và thuộc công ty được chọn trong bộ lọc.
- Các bút toán nằm trong khoảng ngày được chọn trong bộ lọc.
- Dòng dữ liệu được chọn dựa trên loại tài khoản của bút toán.
- Các bút toán có trạng thái dự thảo (`draft`) hoặc không thuộc công ty được chọn bị loại bỏ.
- Các bút toán thuộc các loại tài khoản không nằm trong danh mục báo cáo Bảng cân đối kế toán bị loại bỏ.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu bằng phần tiêu đề và thông tin định danh báo cáo. Nội dung báo cáo được chia thành các nhóm dữ liệu theo cấu trúc tài chính chuẩn.

Các dòng dữ liệu được sắp xếp theo thứ tự:
1. Tài sản ngắn hạn
2. Tài sản dài hạn
3. Nợ phải trả
4. Vốn chủ sở hữu

Các dòng tổng được hiển thị sau mỗi nhóm để tổng hợp giá trị của nhóm đó.

Chưa xác định [?] cách thức phân nhóm cụ thể và thứ tự sắp xếp chi tiết của các dòng con trong từng nhóm.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Số dư | Balance | `balance` | [?] | Lấy từ trường Số dư (balance) của tài thoại khoản. | Số dư của tài khoản (balance) | [Code] |

### 7.1 Các chỉ tiêu
Bảng sinh từ khai báo dòng báo cáo. [n] là giá trị chỉ tiêu mã n. TK 121* là các tài khoản có mã bắt đầu bằng 121.

| Mã | Chỉ tiêu | Cách tính |
|---|---|---|
| b01a_200 | TỔNG CỘNG TÀI SẢN (200 = 110 + 120 + 130 + 140 + 150 + 160 + 170 + 180) | [b01a_110] + [b01a_120] + [b01a_130] + [b01a_140] + [b01a_150] + [b01a_160] + [b01a_170] + [b01a_180] |
| b01a_110 | I. Tiền và các khoản tương đương tiền | tổng số dư các dòng thuộc loại TK tiền |
| b01a_120 | II. Lưu chuyển tiền từ hoạt động đầu tư (120 = 121 + 122 + 123 + 124) | [b01a_121] + [b01a_122] + [b01a_123] + [b01a_124] |
| b01a_121 | 1. Chứng khoán kinh doanh | tổng số dư các dòng thuộc TK 121* |
| b01a_122 | 2. Đầu tư nắm giữ đến ngày đáo hạn | tổng số dư các dòng thuộc TK 1281*, TK 1288* |
| b01a_123 | 3. Đầu tư góp vốn vào đơn vị khác | tổng số dư các dòng thuộc TK 228* |
| b01a_124 | 4. Dự phòng tổn thất đầu tư tài chính (*) | tổng số dư các dòng thuộc TK 2291*, TK 2292* |
| b01a_130 | III. Các khoản phải thu (130 = 131 + 132 + 133 + 134 + 135 + 136) | [b01a_131] + [b01a_132] + [b01a_133] + [b01a_134] + [b01a_135] + [b01a_136] |
| b01a_131 | 1. Phải thu của khách hàng | chỉ lấy khi số dư dương các dòng thuộc TK 131* |
| b01a_132 | 2. Trả trước cho người bán | chỉ lấy khi số dư dương các dòng thuộc TK 331* |
| b01a_133 | 3. Vốn kinh doanh ở đơn vị trực thuộc | tổng số dư các dòng thuộc TK 1361* |
| b01a_134 | 4. Phải thu khác | chỉ lấy khi số dư dương các dòng thuộc TK 1368*, TK 1386*, TK 1388*, TK 334*, TK 338*, TK 141* |
| b01a_135 | 5. Tài sản thiếu chờ xử lý | chỉ lấy khi số dư dương các dòng thuộc TK 1381 |
| b01a_136 | 6. Dự phòng phải thu khó đòi | tổng số dư các dòng thuộc TK 2293* |
| b01a_140 | IV. Hàng tồn kho (140 = 141 + 142) | [b01a_141] + [b01a_142] |
| b01a_141 | 1. Hàng tồn kho | tổng số dư các dòng thuộc TK 15* |
| b01a_142 | 2. Dự phòng giảm giá hàng tồn kho | tổng số dư các dòng thuộc TK 2294* |
| b01a_150 | V. Tài sản cố định (150 = 151 + 152) | [b01a_151] + [b01a_152] |
| b01a_151 | - Nguyên giá | tổng số dư các dòng thuộc TK 211* |
| b01a_152 | - Giá trị hao mòn lũy kế | tổng số dư các dòng thuộc TK 214* (có điều kiện loại trừ) |
| b01a_160 | VI. Bất động sản đầu tư (160 = 161 + 162) | [b01a_161] + [b01a_162] |
| b01a_161 | - Nguyên giá | tổng số dư các dòng thuộc TK 217* |
| b01a_162 | - Giá trị hao mòn lũy kế | tổng số dư các dòng thuộc TK 2147* |
| b01a_170 | VII. Xây dựng cở bản dở dang | tổng số dư các dòng thuộc TK 241* |
| b01a_180 | VIII. Tài sản khác (180 = 181 + 182) | [b01a_181] + [b01a_182] |
| b01a_181 | 1. Thuế GTGT được khấu trừ | tổng số dư các dòng thuộc TK 133* |
| b01a_182 | 2. Tài sản khác | chỉ lấy khi số dư dương các dòng thuộc TK 242*, TK 333*, TK 111*-0*, TK 112*-0*, TK 111*, TK 112*, loại TK tài sản ngắn hạn |
| b01a_500 | TỔNG CỘNG NGUỒN VỐN (500 = 300 + 400) | [b01a_300] + [b01a_400] |
| b01a_300 | I. Nợ phải trả (300 = 311 + 312 + 313 + 314 + 315 + 316 + 317 + 318 + 319 + 320) | [b01a_311] + [b01a_312] + [b01a_313] + [b01a_314] + [b01a_315] + [b01a_316] + [b01a_317] + [b01a_318] + [b01a_319] + [b01a_320] |
| b01a_311 | 1. Phải trả người bán | -sum_if_neg các dòng thuộc TK 331* |
| b01a_312 | 2. Tài sản ngắn hạn khác | -sum_if_neg các dòng thuộc TK 131* |
| b01a_313 | 3. Thuế và các khoản phải nộp Nhà nước | -sum_if_neg các dòng thuộc TK 333* |
| b01a_314 | 4. Phải trả người lao động | -sum_if_neg các dòng thuộc TK 334* |
| b01a_315 | 5. Phải trả khác | -sum_if_neg các dòng thuộc TK 335*, TK 3368*, TK 338*, TK 1388*, TK 138, TK 141* |
| b01a_316 | 6. Vay và nợ thuê tài chính | đổi dấu tổng các dòng thuộc TK 341* |
| b01a_317 | 7. Phải trả nội bộ về vốn kinh doanh | đổi dấu tổng các dòng thuộc TK 3361* |
| b01a_318 | 8. Dự phòng phải trả | đổi dấu tổng các dòng thuộc TK 352* |
| b01a_319 | 9. Quỹ khen thưởng, phúc lợi | đổi dấu tổng các dòng thuộc TK 353* |
| b01a_320 | 10. Quỹ phát triển khoa học và công nghệ | đổi dấu tổng các dòng thuộc TK 356* |
| b01a_400 | II. VỐN CHỦ SỞ HỮU (400 = 411 + 412 + 413 + 414 + 415 + 416 + 417) | [b01a_411] + [b01a_412] + [b01a_413] + [b01a_414] + [b01a_415] + [b01a_416] + [b01a_417] |
| b01a_411 | 1. Vốn góp của chủ sở hữu | đổi dấu tổng các dòng thuộc TK 4111* |
| b01a_412 | 2. Thặng dư vốn cổ phần | đổi dấu tổng các dòng thuộc TK 4112* |
| b01a_413 | 3. Vốn khác của chủ sở hữu | đổi dấu tổng các dòng thuộc TK 4118* |
| b01a_414 | 4. Cổ phiếu quỹ | đổi dấu tổng các dòng thuộc TK 419* |
| b01a_415 | 5. Chênh lệch tỷ giá hối đoái | đổi dấu tổng các dòng thuộc TK 413* |
| b01a_416 | 6. Các quỹ thuộc vốn chủ sở hữu | đổi dấu tổng các dòng thuộc TK 418* |
| b01a_417 | 7. Lợi nhuận sau thuế chưa phân phối | đổi dấu tổng các dòng thuộc TK 421*, loại TK lợi nhuận chưa phân phối; đổi dấu tổng các dòng thuộc loại TK income_deduction; [b01a_417] - [b01a_417] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.
Không có số dư đầu kỳ.
Không có số dư cuối kỳ.

## 9. Ví dụ
| Mã | Chỉ tiêu | Số dư |
|---|---|---|
| b01a_121 | 1. Chứng khoán kinh doanh | 100,000,000 |
| b01a_122 | 2. Đầu tư nắm giữ đến ngày đáo hạn | 200,000,000 |
| b01a_123 | 3. Đầu tư góp vốn vào đơn vị khác | 50,000,000 |
| b01a_124 | 4. Dự phòng tổn thất đầu tư tài chính (*) | 0 |
| b01a_120 | II. Lưu chuyển tiền từ hoạt động đầu tư | 350,000,000 |

Kiểm tra phép tính:
100,000,000 + 200,000,000 + 50,000,000 = 350,000,000 (b01a_120)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| [?] Chưa tìm thấy menu mở báo cáo | - |

## 12. Hỏi đáp
#### Cột Số dư lấy từ đâu?
Lấy từ trường Số dư (balance) của tài thoại khoản. Nguồn: Số dư của tài khoản (balance). Xem mục 7.

#### Vì sao báo cáo thiếu dòng tổng?
Báo cáo không có dòng tổng riêng.

#### Vì sao báo cáo thiếu số dư đầu kỳ và cuối kỳ?
Bào cáo không có số dư đầu kỳ và số dư cuối kỳ.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
