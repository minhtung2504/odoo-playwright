---
title: Sổ chi tiết công nợ của 1 khách hàng
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_account_reports_custom:customer_account_detail_ledger_report
do_tin_cay: Code
cap_nhat: 2026-12-02
nguon: ollama
---
# Sổ chi tiết công nợ của 1 khách hàng

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-02 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Sổ chi tiết công nợ của 1 khách hàng được sử dụng để theo dõi biến động công nợ của một khách hàng cụ thể trong một khoảng thời gian nhất định. Nhân viên kế toán sử dụng báo cáo này để đối soát các nghiệp vụ phát sinh và kiểm tra số dư công nợ. Dữ liệu báo cáo được lấy từ các bút toán trong chứng từ kế toán.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| [?] Chưa tìm thấy menu mở báo cáo | - |

## 3. Các cách xem và khác biệt
Báo cáo mở dưới dạng màn hình báo cáo. Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc trên màn hình | Bật |
|---|---|
| Phân cấp tài khoản | không |
| Khoảng ngày | có |
| Mở rộng tất cả | có |
| So sánh kỳ | không |
| Đối tác | có |
| Chỉ bút toán đã vào sổ / Bao gồm bút toán chưa vào sổ | không |
| Sổ nhật ký | không |
| Tài khoản phân tích | có |
| Tài khoản | có |

## 5. Dữ liệu nào được đưa vào
Dữ liệu được đưa vào báo cáo bao gồm:

*   Dữ liệu được trích xuất từ các bút toán kế toán (`account.move.line`) thuộc các công ty được chọn trong bộ lọc.
*   Hệ thống lấy dữ liệu từ các bút toán có ngày lập nằm trong khoảng thời gian được chọn, dựa trên cấu hình `strict_range`.
*   Các dòng dữ liệu được lọc theo các điều kiện từ bộ lọc báo cáo (như loại tài khoản, khoảng ngày, v.v.) và loại bỏ các dòng có loại hiển thị là `line_section` hoặc `line_note`.
*   Dữ liệu hiển thị bao gồm thông tin định danh bút toán, ngày lập, số chứng từ, diễn giải, mã tài khoản đối ứng (nếu có), số tiền Nợ, số tiền Có và phân bổ phân tích.
*   Báo cáo bao gồm số dư đầu kỳ được tính toán từ các bút toán trước thời điểm bắt đầu của khoảng thời gian lọc.
*   Dữ liệu được quy đổi sang đơn vị tiền tệ của công ty dựa trên tỷ giá tại ngày kết thúc của khoảng thời gian lọc.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Sổ chi tiết công nợ của 1 khách hàng hiển thị danh sách các dòng bút toán kế toán liên quan đến khách hàng được chọn.

Báo cáo được thiết kế dưới dạng danh sách phẳng (Flat list), mỗi dòng tương ứng với một bản ghi trong bảng bút toán kế toán. Báo cáo không sử dụng tính năng nhóm (grouping) hay nút mở rộng (expand).

Thứ tự sắp xếp
Dữ liệu được sắp xếp theo thứ tự:
1. Ngày chứng từ
2. Tên bút toán
3. ID của bút toán kế toán

Cấu trúc dòng
Báo cáo bao gồm các thành phần sau:
*   Số dư đầu kỳ: Hiển thị số dư tại thời điểm bắt đầu của khoảng thời gian lọc.
*   Dòng phát sinh: Danh sách các bút toán phát sinh trong khoảng thời gian lọc.
*   Số dư cuối kỳ: Hiển thị số dư tại thời điểm kết thúc của khoảng thời gian lọc.

> **Lưu ý:** Báo cáo này không hỗ trợ nút mở rộng vì dữ liệu được hiển thị trực tiếp trên danh sách phẳng.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Ngày | Date | `date` | Ngày của bút toán. | Lấy từ trường date của account.move.line. | Ngày của bút toán (account.move.line.date) | [Code] |
| Mã ct | Code | `code` | Mã tài khoản đối ứng. | Lấy từ trường counterpart_account của account.move.line thông qua phép JOIN với account.account. | Mã tài khoản đối ứng (account.move.line.account_id) | [Code] |
| Số ct | Name | `name` | Số của bút toán. | Lấy từ trường name của account.move. | Số của bút toán (account.move.name) | [Code] |
| Số xác thực | Serial No | `confirm_number` | Số xác thực của bút toán. | Lấy từ trường serial_no của account.move.line. | Số xác thực của bút toán (account.move.line.serial_no) | [Code] |
| Diễn giải | Description | `narration` | Nội dung của bút toán. | Lấy từ trường tên của bút toán. | Diễn giải (account.move.line.name) | [Code] |
| TK Đ.Ứng | Counterpart Account | `counterpart_account` | Tài khoản đối ứng. | Lấy từ trường counterpart_account khi move.is_manyxmany là False. | TK Đ.Ứng (account.move.line.counterpart_account) | [Code] |
| PS Nợ | Debit | `debit` | Số tiền bên Nợ. | Tính bằng cách lấy giá trị debit nhân với tỷ giá từ currency_table. | PS Nợ (account.move.line.debit) | [Code] |
| PS có | Credit | `credit` | Số tiền bên Có. | Tính bằng cách lấy giá trị credit nhân với tỷ giá từ currency_table. | PS có (account.move.line.credit) | [Code] |
| Vụ việc | Business Plan | `analytic_vv` | Cho biết vụ việc liên quan đến bút toán. | Lấy từ trường phân bổ phân tích (analytic_distribution). | Vụ việc (analytic_distribution) | [Code] |
| Mã tự do | Free code | `free_code` | Cho biết mã tự do của bút toán. | Lấy từ trường mã tự do (free_code). | Mã tự do (free_code) | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Số dư đầu kỳ được tính toán dựa trên các bút toán có ngày lập trước thời điểm lọc trong báo cáo. Hệ thống lấy tổng giá trị của các trường Nợ và Có từ các dòng dữ liệu thuộc loại bút toán kế toán, loại trừ các dòng thuộc loại ghi chú hoặc phân đoạn.

Số dư cuối kỳ được tính bằng cách lấy Số dư đầu kỳ cộng với tổng các dòng phát sinh trong kỳ.

Các dòng phát sinh trong kỳ là các bút toán có ngày lập nằm trong khoảng thời gian lọc của báo cáo.

Quy tắc tính toán:
- Số dư đầu kỳ: Tổng (Nợ) - Tổng (Có) của các bút toán trước ngày bắt đầu lọc.
- Số dư cuối kỳ: Số dư đầu kỳ + Tổng (Nợ) - Tổng (Có) của các bút toán trong kỳ.
- Làm tròn: Giá trị được làm tròn theo độ chính xác của loại tiền tệ tương ứng tại ngày lọc.
- Ngày: Hệ thống sử dụng ngày của bút toán để xác định phạm vi dữ liệu.

> **Lưu ý:** Hệ thống không có dòng tổng riêng cho từng loại tài khoản trong báo cáo này vì báo cáo hiển thị dạng danh sách phẳng (Flat list).

## 9. Ví dụ
Sử dụng bộ dữ liệu mẫu dưới đây để kiểm tra cách hệ thống tính toán và hiển thị các dòng trong báo cáo Sổ chi tiết công nợ của 1 khách hàng.

Bộ dữ liệu gốc (số liệu minh họa):
- Bút toán 1: Ngày 01/01/2024, Mã ct: 101, Số ct: INV/001, Số xác thực: SN001, Diễn giải: Thanh toán tiền hàng, TK Đ.Ứng: 101, PS Nợ: 1000000, PS có: 0, Vụ việc: Dự án A, Mã tự do: FREE01.
- Bút toán 2: Ngày 02/01/2024, Mã ct: 102, Số ct: INV/002, Số xác thực: SN002, Diễn giải: Thuế GTGT, TK Đ.Ứng: 102, PS Nợ: 500000, PS có: 0, Vụ việc: Dự án A, Mã tự do: FREE02.

Bảng thay đổi kết quả theo bộ lọc:

| Ngày | Mã ct | Số ct | Số xác thực | Diễn giải | TK Đ.Ứng | PS Nợ | PS có | Vụ việc | Mã tự do |
|---|---|---|---|---|---|---|---|---|---|
| 01/01/2024 | 101 | INV/001 | SN001 | Thanh toán tiền hàng | 101 | 1000000 | 0 | Dự án A | FREE01 |
| 02/01/2024 | 102 | INV/002 | SN002 | Thuế GTGT | 102 | 500000 | 0 | Dự án A | FREE02 |
| **Tổng cộng** | - | - | - | - | - | 1500000 | 0 | - | - |

Kiểm tra phép tính:
1000000 + 500000 = 1500000

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| [?] Chưa tìm thấy menu mở báo cáo | - |

## 12. Hỏi đáp
#### Cột PS Nợ lấy từ đâu?
Tính bằng cách lấy giá trị debit nhân với tỷ giá từ currency_table. Nguồn: PS Nợ. Xem mục 7.

#### Cột PS có lấy từ đâu?
Tính bằng cách lấy giá trị credit nhân với tỷ giá từ currency_table. Nguồn: PS có. Xem mục 7.

#### Cột Ngày lấy từ đâu?
Lấy từ trường date của account.move.line. Nguồn: Ngày của bút toán. Xem mục 7.

#### Cột Mã ct lấy từ đâu?
Lấy từ trường counterpart_account của account.move.line thông qua phép JOIN với account.account. Nguồn: Mã tài khoản đối ứng. Xem mục 7.

#### Cột Số ct lấy từ đâu?
Lấy từ trường name của account.move. Nguồn: Số của bút toán. Xem mục 7.

#### Vì sao số dư cuối kỳ khác với tổng các dòng phát sinh trong kỳ?
Số dư cuối kỳ bao gồm Số dư đầu kỳ cộng với tổng các dòng phát sinh trong kỳ.

#### Vì sao báo cáo thiếu dòng dữ liệu của loại ghi chú hoặc phân đoạn?
Hệ thống loại trừ các dòng thuộc loại ghi chú hoặc phân đoạn khi tính toán Số dư đầu kỳ và Số dư cuối kỳ.

#### Vì sao báo cáo không hiển thị dòng tổng cho từng loại tài khoản?
Báo cáo hiển thị dạng danh sách phẳng nên không có dòng tổng riêng cho từng loại tài khoản.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
