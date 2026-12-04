---
title: Bảng cân đối kế toán
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_account_reports:balance_sheet_report
do_tin_cay: Code
cap_nhat: 2026-11-28
nguon: ollama
---
# Bảng cân đối kế toán

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-28 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Statement Reports → xb_account_reports.balance_sheet_client_menu.
- Ai mở được: theo quyền xem mục cha.
- Loại: Báo cáo tài chính (công thức).

## 1. Báo cáo dùng để làm gì
Báo cáo Bảng cân đối kế toán dùng để tổng hợp tình hình tài chính của doanh nghiệp tại một thời điểm cụ thể, giúp người quản lý và kế toán nắm bắt cấu trúc tài sản, nợ phải trả và vốn chủ sở hữu. Báo cáo này được sử dụng bởi bộ phận kế toán và ban lãnh đạo để đánh giá sức khỏe tài chính và tuân thủ các quy định về báo cáo tài chính định kỳ. Số liệu trong báo cáo được tổng hợp từ các chứng từ kế toán và các tài khoản thuộc hệ thống tài khoản kế toán của doanh nghiệp.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Statement Reports → xb_account_reports.balance_sheet_client_menu | Không gắn nhóm riêng, theo quyền xem mục cha |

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
- Dữ liệu lấy từ các bút toán kế toán (`account.move`) thuộc các loại tài khoản thuộc nhóm Tài sản, Nợ phải thu, Vốn chủ sở hữu, Nợ phải trả và Công cụ dụng cụ.
- Hệ thống lọc các bút toán có trạng thái đã ghi sổ (`posted`) và thuộc công ty được chọn trong bộ lọc báo cáo.
- Dữ liệu được lọc theo khoảng thời gian từ ngày bắt đầu đến ngày kết thúc của báo cáo.
- Các dòng dữ liệu thuộc loại tài khoản không thuộc các nhóm trên hoặc không có trạng thái đã ghi sổ sẽ bị loại bỏ khỏi báo cáo.
- Dữ liệu được nhóm theo loại tài khoản và các cấp độ phân loại tài khoản để hiển thị trên báo cáo.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Bảng cân đối kế toán hiển thị các chỉ tiêu tài chính tại một thời điểm nhất định. Báo cáo được chia thành các nhóm chính bao gồm Tài sản, Nợ phải trả và Vốn chủ sở hữu.

Thứ tự sắp xếp các dòng trong báo cáo tuân theo cấu trúc chuẩn của báo cáo tài chính:
- Tài sản: Bao gồm Tài sản ngắn hạn và Tài sản dài hạn.
- Nợ phải trả: Bao gồm Nợ ngắn hạn và Nợ dài hạn.
- Vốn chủ sở hữu: Bao gồm các khoản mục thuộc vốn góp và lợi nhuận chưa phân phối.

Các dòng tổng được hiển thị sau mỗi nhóm chỉ tiêu để tổng hợp giá trị của các dòng thành phần trực thuộc.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Số dư | Balance | `balance` | Số dư của tài khoản kế toán. | Lấy từ trường Số dư (balance) trên mẫu báo cáo. | Số dư (balance) của bút toán | [?] |

### 7.1 Các chỉ tiêu
Bảng sinh từ khai báo dòng báo cáo. [n] là giá trị chỉ tiêu mã n. TK 121* là các tài khoản có mã bắt đầu bằng 121.

| Mã | Chỉ tiêu | Cách tính |
|---|---|---|
| TA | TÀI SẢN | Dòng tiêu đề, không tính |
| CA | Tài sản Ngắn hạn | Dòng tiêu đề, không tính |
| BA | Tài khoản Ngân hàng và Tiền mặt | Dòng tiêu đề, không tính |
| REC | Phải thu | Dòng tiêu đề, không tính |
| CAS | Tài sản Ngắn hạn | Dòng tiêu đề, không tính |
| PRE | Trả trước | Dòng tiêu đề, không tính |
| FA | Cộng Tài sản Cố định | Dòng tiêu đề, không tính |
| PNCA | Cộng Tài sản Dài hạn | Dòng tiêu đề, không tính |
| L | NỢ | [CL] + [NL] |
| CL | Nợ Ngắn hạn | [CL1] + [CL2] |
| CL1 | Nợ Ngắn hạn | đổi dấu tổng các dòng thuộc loại TK phải trả |
| CL2 | Phải trả | đổi dấu tổng các dòng thuộc loại TK phải trả |
| NL | Cộng Nợ Dài hạn | đổi dấu tổng các dòng thuộc loại TK nợ dài hạn |
| EQ | NGUỒN VỐN | Dòng tiêu đề, không tính |
| EARNINGS | Lợi nhuận chưa phân phối | Dòng tiêu đề, không tính |
| YEAR_EARNINGS | Thu nhập chưa phân bổ năm nay | Dòng tiêu đề, không tính |
| YEAR_EARNINGS_PNL | Thu nhập năm nay | [NEP] (cross_report) |
| YEAR_EARNINGS_ALLOC | Thu nhập được phân bổ năm nay | đổi dấu tổng các dòng thuộc loại TK lợi nhuận chưa phân phối |
| YEAR_EARNINGS | Thu nhập chưa phân bổ năm trước | đổi dấu tổng các dòng thuộc [?] điều kiện lọc dòng bút toán (có điều kiện loại trừ) |
| EARNINGS | Thu nhập Giữ lại | Dòng tiêu đề, không tính |
| LE | NỢ + NGUỒN VỐN | [L] + [EQ] |
| OS | TÀI KHOẢN NGOÀI BẢNG | Dòng tiêu đề, không tính |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Đường dẫn: Kế toán → Báo cáo → Statement Reports → Bảng cân đối kế toán

#### Dòng tổng, số dư đầu kỳ và cuối kỳ

Số dư đầu kỳ
Số dư đầu kỳ của dòng được tính bằng tổng các dòng con thuộc dòng này tại thời điểm trước ngày bắt đầu của báo cáo.
Công thức: `Tổng các dòng con tại thời điểm trước ngày bắt đầu`.
Quy tắc làm tròn: Không có.
Quy tắc ngày: Tính tại thời điểm trước ngày bắt đầu của báo cáo.

Số dư cuối kỳ
Số dư cuối kỳ của dòng được tính bằng tổng các dòng con thuộc dòng này tại thời điểm kết thúc của báo cáo.
Công thức: `Tổng các dòng con tại thời điểm kết thúc`.
Quy tắc làm tròn: Không có.
Quy tắc ngày: Tính tại thời điểm kết thúc của báo cáo.

Dòng tổng
Không có dòng tổng riêng.

## 9. Ví dụ
Bảng sinh từ khai báo dòng báo cáo. [n] là giá trị chỉ tiêu mã n. TK 121* là các tài khoản có mã bắt đầu bằng 121.

| Mã | Chỉ tiêu | Cách tính |
|---|---|---|
| TA | TÀI SẢN | Dòng tiêu đề, không tính |
| CA | Tài sản Ngắn hạn | Dòng tiêu đề, không tính |
| BA | Tài khoản Ngân hàng và Tiền mặt | Dòng tiêu đề, không tính |
| REC | Phải thu | Dòng tiêu đề, không tính |
| CAS | Tài sản Ngắn hạn | Dòng tiêu đề, không tính |
| PRE | Trả trước | Dòng tiêu đề, không tính |
| FA | Cộng Tài sản Cố định | Dòng tiêu tiết, không tính |
| PNCA | Cộng Tài sản Dài hạn | Dòng tiêu đề, không tính |
| L | NỢ | [CL] + [NL] |
| CL | Nợ Ngắn hạn | [CL1] + [CL2] |
| CL1 | Nợ Ngắn hạn | đổi dấu tổng các dòng thuộc loại TK phải trả |
| CL2 | Phải trả | đổi dấu tổng các dòng thuộc loại TK phải trả |
| NL | Cộng Nợ Dài hạn | đổi dấu tổng các dòng thuộc loại TK nợ dài hạn |
| EQ | NGUỒN VỐN | Dòng tiêu đề, không tính |
| EARNINGS | Lợi nhuận chưa phân phối | Dòng tiêu đề, không tính |
| YEAR_EARNINGS | Thu nhập chưa phân bổ năm nay | Dòng tiêu đề, không tính |
| YEAR_EARNINGS_PNL | Thu nhập năm nay | [NEP] (cross_report) |
| YEAR_EARNINGS_ALLOC | Thu nhập được phân bổ năm nay | đổi dấu tổng các dòng thuộc loại TK lợi nhuận chưa phân phối |
| YEAR_EARNINGS | Thu nhập chưa phân bổ năm trước | đổi dấu tổng các dòng thuộc [?] điều kiện lọc dòng bút toán (có điều kiện loại trừ) |
| EARNINGS | Thu nhập Giữ lại | Dòng tiêu đề, không tính |
| LE | NỢ + NGUỒN VỐN | [L] + [EQ] |
| OS | TÀI KHOẢN NGOÀI BẢNG | Dòng tiêu đề, không tính |

### Ví dụ

Ví dụ số liệu minh họa cho các chỉ tiêu trong báo cáo.

| Chỉ tiêu | Số dư |
|---|---|
| Nợ Ngắn hạn (CL) | 100.000.000 |
| Cộng Nợ Dài hạn (NL) | 200.000.000 |
| **NỢ (L)** | **300.000.000** |

Kiểm tra phép tính:
100.000.000 (CL) + 200.000.000 (NL) = 300.000.000 (L)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Statement Reports → xb_account_reports.balance_sheet_client_menu | Không gắn nhóm riêng, theo quyền xem mục cha |

## 12. Hỏi đáp
#### Cột Số dư lấy từ đâu?
Lấy từ trường Số dư (balance) trên mẫu báo cáo. Nguồn: Số dư (balance) của bút toán. Xem mục 7.

#### Vì sao số dư đầu kỳ của dòng báo cáo khác với số dư tại thời điểm trước ngày bắt đầu?
Số dư đầu kỳ được tính bằng tổng các dòng con thuộc dòng này tại thời điểm trước ngày bắt đầu của báo cáo.

#### Vì sao số dư cuối kỳ của dòng báo cáo khác với số dư tại thời điểm kết thúc?
Số dư cuối kỳ được tính bằng tổng các dòng con thuộc lạch này tại thời điểm kết thúc của báo cáo.

#### Vì sao báo cáo thiếu dòng tổng?
Hệ thống không có dòng tổng riêng cho báo cáo Bảng cân đối kế toán.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
