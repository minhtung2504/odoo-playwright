---
title: Bảng kê chứng từ theo tài khoản đối ứng
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_account_reports_custom:account_counterpart_statement_report
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Bảng kê chứng từ theo tài khoản đối ứng

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Bảng kê chứng từ theo tài khoản đối ứng được sử dụng để tổng hợp và chi tiết hóa các bút toán phát sinh dựa trên tài khoản đối ứng trong một khoảng thời gian nhất định. Nhân viên kế toán sử dụng báo cáo này để kiểm tra sự biến động của các tài khoản, đối chiếu số dư và rà soát các nghiệp vụ phát sinh liên quan đến các tài khoản con. Báo cáo lấy số liệu từ các dòng bút toán có phát sinh số dư Nợ hoặc Có trong giai đoạn được chọn.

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
| Tài khoản | có |

## 5. Dữ liệu nào được đưa vào
*   Lấy dữ liệu từ các dòng bút toán (`move.line.views`) có tài khoản kế toán nằm trong danh sách tài khoản được chọn hoặc các tài khoản con của chúng.
*   Điều kiện lọc dòng bao gồm:
    *   Ngày hạch toán nằm trong khoảng từ ngày bắt đầu đến ngày kết thúc.
    *   Tài khoản kế toán thuộc danh sách tài khoản được chọn hoặc có mã bắt đầu bằng mã của tài khoản được chọn.
    *   Số tiền Nợ hoặc Số tiền Có phải khác 0.
*   Dòng dữ liệu được chọn dựa trên các tùy chọn lọc từ giao diện báo cáo (như loại tài khoản, khoảng ngày, v.v.) thông qua hàm xây dựng miền truy vấn.
*   Dòng dữ liệu không thỏa mãn điều kiện về ngày, tài khoản hoặc có cả hai số dư Nợ và Có đều bằng 0 sẽ bị loại bỏ khỏi báo cáo.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu bằng danh sách các dòng dữ liệu chi tiết cho từng tài khoản. Hệ thống tự động lấy danh sách tài khoản gốc từ bộ lọc và bao gồm cả các tài khoản con có mã bắt đầu bằng mã của tài khoản gốc.

Báo cáo được nhóm và sắp xếp theo mã tài khoản. Các dòng dữ liệu được hiển thị theo thứ tự mã tài khoản tăng dần.

Dòng tổng nằm ở cuối báo cáo. Dòng này hiển thị tổng cộng số dư Nợ và Có của tất cả các bút toán phát sinh trong khoảng thời gian và với các tài khoản đã chọn.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Ngày | Date | `date` | Ngày của chứng từ. | Lấy từ trường ngày của bút toán. | Ngày của bút toán (date) | [Code] |
| Số | Number | `name` | Số của chứng từ. | Lấy từ trường số của bút toán. | Số của bút toán (name) | [Code] |
| Tên khách hàng | Partner Name | `partner_name` | Tên khách hàng. | Lấy từ trường tên khách hàng. | Tên khách hàng (partner_name) | [Code] |
| Diễn giải | Narration | `narration` | Diễn giải của chứng từ. | Lấy từ trường diễn giải của bút toán. | Diễn giải của bút toán (narration) | [Code] |
| Tài khoản | Account | `account_code` | Mã tài khoản. | Lấy từ trường mã tài khoản. | Mã tài khoản (account_code) | [Code] |
| TK Đ.Ứng | Counterpart Account | `counterpart_account` | Cho biết tài khoản đối ứng. | Lấy giá trị từ trường tài khoản đối ứng. | Tài khoản đối ứng (counterpart_account) | [Code] |
| PS Nợ | Debit | `debit` | Cho biết số tiền bên Nợ. | Tính tổng số tiền bên Nợ của các bút toán trong khoảng thời gian và tài khoản được chọn. | Số tiền bên Nợ (debit) | [Code] |
| PS có | Credit | `credit` | Cho biết số tiền bên Có. | Tính tổng số tiền bên Có của các bút toán trong khoảng thời gian và tài khoản được chọn. | Số tiền bên Có (credit) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Dòng tổng
Hệ thống tính toán dòng tổng dựa trên các bút toán phát sinh trong khoảng thời gian được chọn và thuộc các tài khoản được chọn (bao gồm cả tài khoản con).
*   Công thức:
    *   Tổng Nợ: Tổng cộng giá trị của cột Nợ từ tất cả các dòng phát sinh của các tài khoản trong phạm vi lọc.
    *   Tổng Có: Tổng cộng giá trị của cột Có từ tất cả các dòng phát sinh của các tài khoản trong phạm vi lọc.
*   Quy tắc ngày: Dữ liệu được lấy dựa trên khoảng thời gian từ `date_from` đến `date_to` trong cấu hình lọc.
*   Quy tắc làm tròn: Chưa xác định [?].

Số dư đầu kỳ
Không có dòng tổng riêng.

Số dư cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Ngày | Số | Tên khách hàng | Diễn giải | Tài khoản | TK Đ.Ứng | PS Nợ | PS có |
|---|---|---|---|---|---|---|---|
| 01/01/2024 | SO001 | Công ty A | Thanh toán tiền hàng | 111 | 131 | 10.000.000 | - |
| 02/01/2024 | SO002 | Công ty B | Nhận nộp tiền | 111 | 112 | - | 5.000.000 |
| 03/01/2024 | SO003 | Công ty A | Thuế GTGT | 133 | 111 | 2.000.000 | - |
| **Tổng cộng** | - | - | - | - | - | **12.000.000** | **5.000.000** |

Kiểm tra phép tính:
10.000.000 (PS Nợ SO001) + 2.000.000 (PS Nợ SO003) = 12.000.000 (Tổng PS Nợ)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| [?] Chưa tìm thấy menu mở báo cáo | - |

## 12. Hỏi đáp
#### Cột PS Nợ lấy từ đâu?
Tính tổng số tiền bên Nợ của các bút toán trong khoảng thời gian và tài khoản được chọn. Nguồn: Số tiền bên Nợ (debit). Xem mục 7.

#### Cột PS có lấy từ đâu?
Tính tổng số tiền bên Có của các bút toán trong khoảng thời gian và tài khoản được chọn. Nguồn: Số tiền bên Có (credit). Xem mục 7.

#### Cột Ngày lấy từ đâu?
Lấy từ trường ngày của bút toán. Nguồn: Ngày của bút toán (date). Xem mục 7.

#### Cột Số lấy từ đâu?
Lấy từ trường số của bút toán. Nguồn: Số của bút toán (name). Xem mục 7.

#### Cột Tên khách hàng lấy từ đâu?
Lấy từ trường tên khách hàng. Nguồn: Tên khách hàng. Xem mục 7.

#### Vì sao dòng tổng của báo cáo khác với tổng các dòng hiển thị?
Hệ thống tính toán dòng tổng dựa trên các bút toán phát sinh trong khoảng thời gian được chọn và thuộc các tài khoản được chọn (bao gồm cả tài khoản con).

#### Vì sao báo cáo thiếu dòng tổng?
Số dư đầu kỳ và số dư cuối kỳ không có dòng tổng riêng.

#### Vì sao báo cáo thiếu dữ liệu trong khoảng thời gian được chọn?
Dữ liệu được lấy dựa trên khoảng thời gian từ date_from đến date_to trong cấu hình lọc.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
