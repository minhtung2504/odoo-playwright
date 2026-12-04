---
title: Bảng tổng hợp công nợ nhiều tài khoản
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_account_reports_custom:partner_debt_balance_report
do_tin_cay: Code
cap_nhat: 2026-12-02
nguon: ollama
---
# Bảng tổng hợp công nợ nhiều tài khoản

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-02 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo tài chính → Bảng tổng hợp công nợ nhiều tài khoản.
- Ai mở được: theo quyền xem mục cha.
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Bảng tổng hợp công nợ nhiều tài khoản được sử dụng để theo dõi và đối chiếu số dư nợ phải thu hoặc phải trả của từng đối tác trên nhiều tài khoản kế toán khác nhau. Nhân viên kế toán sử dụng báo cáo này để kiểm soát tình trạng công nợ hiện tại và đảm bảo tính chính xác của số liệu trên sổ cái. Dữ liệu báo cáo được tổng hợp từ các bút toán có trạng thái Đã ghi sổ thuộc loại tài khoản Phải thu hoặc Phải trả.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo tài chính → Bảng tổng hợp công nợ nhiều tài khoản | Không gắn nhóm riêng, theo quyền xem mục cha |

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
Dữ liệu được lấy từ các bút toán kế toán (`account_move_line`) và các tài khoản kế toán (`account_account`).

*   Hệ thống lọc các bút toán thuộc các công ty được chọn trong bộ lọc.
*   Chỉ lấy các bút toán có trạng thái Đã ghi sổ (`posted`).
*   Chỉ lấy các tài khoản thuộc loại Phải trả cho nhà cung cấp (`liability_payable`) và Phải thu khách hàng (`asset_receivable`).
*   Dữ liệu được lọc theo khoảng ngày trước ngày bắt đầu (`date_from`) để xác định số dư đầu kỳ.
*   Hệ thống lọc theo đối tác (`partner_ids`) và tài khoản (`account_ids`) nếu người dùng chọn trong bộ lọc.
*   Các dòng dữ liệu không thuộc loại tài khoản trên hoặc không có trạng thái Đã ghi sổ sẽ bị loại bỏ.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Bảng tổng hợp công nợ nhiều tài khoản hiển thị dữ liệu theo từng cặp (Đối tác, Tài khoản).

Báo cáo được chia thành các khối dữ liệu sau:
*   Số dư đầu kỳ: Hiển thị số dư của các tài khoản loại Phải trả người bán và Phải thu khách hàng tính đến trước ngày bắt đầu của khoảng thời gian lọc.
*   Số phát sinh: Hiển thị các bút toán phát sinh trong khoảng thời gian lọc.
*   Số dư cuối kỳ: Hiển thị số dư sau khi cộng dồn số phát sinh vào số dư đầu kỳ.

Thứ tự sắp xếp mặc định của báo cáo dựa trên:
1.  Đối tác: Sắp xếp theo tên đối tác.
2.  Tài khoản: Sắp xếp theo mã tài khoản.

Dòng tổng được hiển thị ở cuối mỗi nhóm đối tác và tài khoản để tổng hợp giá trị.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Stt | STT | `stt` | Số thứ tự của dòng trong báo cáo. | Lấy từ dữ liệu hệ thống. | Số thứ tự (stt) | [?] |
| Mã khách | Partner Code | `partner_ref` | [?] | [?] | [?] | [?] |
| Tên khách hàng | Partner Name | `partner_name` | [?] | [?] | [?] | [?] |
| Tài khoản | Account Code | `account_code` | [?] | [?] | [?] | [?] |
| Nợ đầu kỳ | Opening Debit | `open_debit` | Số dư nợ đầu kỳ của đối tác trên tài khoản. | Tính tổng nợ từ các bút toán có ngày trước ngày bắt đầu của kỳ báo cáo. Lấy từ trường debit của account_move_line. | Số dư nợ từ các bút toán (account_move_line.debit) | [Code] |
| Có đầu kỳ | Opening Credit | `open_credit` | Số dư có đầu kỳ của đối tác trên tài khoản. | Tính tổng có từ các bút toán có ngày trước ngày bắt đầu của kỳ báo cáo. Lấy từ trường credit của account_move_line. | Số dư có từ các bút toán (account_move_line.credit) | [Code] |
| Phát sinh nợ | Period Debit | `period_debit` | Số phát sinh nợ trong kỳ báo cáo. | Tính tổng nợ trong khoảng thời gian từ date_from đến date_to. Lấy từ trường debit của account_move_line. | Số phát sinh nợ từ các bút toán (account_move_line.debit) | [?] |
| Phát sinh có | Period Credit | `period_credit` | [?] | [?] | [?] | [?] |
| Nợ cuối kỳ | Closing Debit | `close_debit` | Số dư nợ cuối kỳ của đối tác trên từng tài khoản. | Lấy tổng nợ từ các bút toán có ngày trước ngày bắt đầu. | Số dư nợ (open_debit) | [?] |
| Có cuối kỳ | Closing Credit | `close_credit` | Số dư có cuối kỳ của đối tác trên từng tài khoản. | Lấy tổng có từ các bút toán có ngày trước ngày bắt đầu. | Số dư có (open_credit) | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Số dư đầu kỳ
Số dư đầu kỳ được tính dựa trên tổng các bút toán phát sinh trước ngày bắt đầu của khoảng thời gian lọc.
Công thức tính: `Tổng Nợ (Số dư đầu kỳ) - Tổng Có (Số dư đầu kỳ)`.
Hệ thống lấy dữ liệu từ các bút toán có trạng thái Đã ghi sổ, thuộc loại tài khoản Phải trả hoặc Phải thu, và có ngày lập trước ngày bắt trưng (`date_from`).
Số liệu được làm tròn theo độ chính xác của loại tiền tệ tương ứng.

Số dư cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo này cung cấp thông tin chi tiết về số dư nợ và có của đối tác trên từng tài khoản kế toán trong một khoảng thời gian xác định.

#### Cách xem báo cáo
Truy cập theo đường dẫn: Kế toán → Báo cáo → Báo cáo tài chính → Bảng tổng hợp công nợ nhiều tài khoản.

#### Các bộ lọc và ảnh hưởng
Báo cáo hỗ trợ các bộ lọc sau:
*   Khoảng thời gian: Xác định phạm vi dữ liệu từ ngày bắt đầu đến ngày kết thúc. Ảnh hưởng đến các dòng phát sinh và số dư trong kỳ.
*   Đối tác: Lọc dữ liệu cho một hoặc nhiều khách hàng cụ thể. Ảnh hưởng đến các dòng hiển thị trong báo cáo.
*   Tài khoản: Lọc dữ liệu theo các tài khoản kế toán cụ thể. Ảnh hưởng đến các dòng hiển thị trong báo cáo.
*   Trạng thái: Lọc theo trạng thái của đối tác hoặc bút toán. Ảnh hưởng đến các dòng hiển thị trong báo cáo.

#### So sánh các hình thức xuất báo cáo
*   Xem trực tiếp trên màn hình: Hiển thị đầy đủ các cột dữ liệu và cho phép cuộn trang để xem chi tiết.
*   In PDF: Định dạng chuẩn để in ấn, giữ nguyên các cột quan trọng và các dòng tổng hợp.
*   Xuất Excel: Cho phép tính toán và xử lý dữ liệu thêm bằng các công cụ bảng tính. Các giá trị số âm được giữ nguyên định dạng của hệ thống.

#### Ví dụ số liệu minh họa
Ví dụ về cách tính toán số dư dựa trên dữ liệu giả định.

| Stt | Mã khách | Tên khách hàng | Tài khoản | Nợ đầu kỳ | Có đầu kỳ | Phát sinh nợ | Phát sinh có | Nợ cuối kỳ | Có cuối kỳ |
|---|---|---|---|---|---|---|---|---|---|
| 1 | KH001 | Công ty A | 13101 | 100 | 0 | 50 | 20 | 130 | 20 |
| 2 | KH001 | Công ty A | 13102 | 0 | 0 | 10 | 0 | 10 | 0 |
| 3 | KH002 | Công ty B | 13101 | 200 | 0 | 0 | 0 | 200 | 0 |

Phép tính kiểm tra:
100 (Nợ đầu kỳ) + 50 (Phát sinh nợ) - 20 (Phát sinh có) = 130 (Nợ cuối kỳ)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo tài chính → Bảng tổng hợp công nợ nhiều tài khoản | Không gắn nhóm riêng, theo quyền xem mục cha |

## 12. Hỏi đáp
#### Cột Nợ đầu kỳ lấy từ đâu?
Tính tổng nợ từ các bút toán có ngày trước ngày bắt đầu của kỳ báo cáo. Lấy từ trường debit của account_move_line. Nguồn: Số dư nợ từ các bút toán. Xem mục 7.

#### Cột Có đầu kỳ lấy từ đâu?
Tính tổng có từ các bút toán có ngày trước ngày bắt đầu của kỳ báo cáo. Lấy từ trường credit của account_move_line. Nguồn: Số dư có từ các bút toán. Xem mục 7.

#### Cột Phát sinh nợ lấy từ đâu?
Tính tổng nợ trong khoảng thời gian từ date_from đến date_to. Lấy từ trường debit của account_move_line. Nguồn: Số phát sinh nợ từ các bút toán. Xem mục 7.

#### Cột Nợ cuối kỳ lấy từ đâu?
Lấy tổng nợ từ các bút toán có ngày trước ngày bắt đầu. Nguồn: Số dư nợ. Xem mục 7.

#### Cột Có cuối kỳ lấy từ đâu?
Lấy tổng có từ các bút toán có ngày trước ngày bắt đầu. Nguồn: Số dư có. Xem mục 7.

#### Vì sao số dư đầu kỳ khác với số dư cuối kỳ?
Số dư đầu kỳ được tính dựa trên tổng các bút toán phát sinh trước ngày bắt đầu của khoảng thời gian lọc. Số dư cuối kỳ không có dòng tổng riêng.

#### Vì sao báo cáo thiếu dòng hoặc không hiển thị dữ liệu?
Hệ thống lọc dữ liệu dựa trên các bút toán có trạng thái Đã ghi sổ, thuộc loại tài khoản Phải trả hoặc Phải thu, và có ngày lập trước ngày bắt trưng. Kiểm tra bộ lọc Phân cấp tài khoản và So sánh kỳ vì cả hai đều không được bật.

#### Vì sao số dư đầu kỳ khác với số dư thực tế của tài khoản?
Số dư đầu kỳ được lọc dựa trên các bút toán có trạng thái Đã ghi sổ. Các bút toán chưa vào sổ sẽ không được tính vào số dư đầu kỳ.

#### 100% số dư đầu kỳ được lấy từ đâu?
Số dư đầu kỳ được lấy từ các bút toán có trạng thái Đã ghi sổ, thuộc loại tài khoản Phải thu hoặc Phải trả, có ngày lập trước ngày bắt trưng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
