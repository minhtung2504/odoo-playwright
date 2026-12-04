---
title: Sổ nhật ký chung (S03a-DN)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: S03a-DN
report_id: l10n_vn_xb_account_reports:l10n_vn.s03adn
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Sổ nhật ký chung (S03a-DN)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo kế toán Việt Nam → Sổ nhật ký chung (S03a-DN).
- Ai mở được: Hiển thị đầy đủ tính năng kế toán; Quản trị viên thanh toán.
- Loại: Wizard (PDF/Excel).

## 1. Báo cáo dùng để làm gì
Báo cáo Sổ nhật ký chung (S03a-DN) được sử dụng để tổng hợp và trình bày các nghiệp vụ kinh tế phát sinh trong kỳ kế toán theo trình tự thời gian. Báo cáo này phục vụ cho kế toán viên và người quản lý tài chính để kiểm tra tính đầy đủ và chính xác của các bút toán. Dữ liệu được trích xuất từ các bút toán (Account Move Lines) thuộc các sổ nhật ký được chọn trong khoảng thời gian quy định.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo kế toán Việt Nam → Sổ nhật ký chung (S03a-DN) | Hiển thị đầy đủ tính năng kế toán; Quản trị viên thanh toán |

## 3. Các cách xem và khác biệt
| Cách xem | Nút | Kiểm tra trước khi chạy | Khác biệt |
| :--- | :--- | :--- | :--- |
| Xem báo cáo trực tiếp | Xem báo cáo | Không kiểm tra | Hệ thống mở giao diện báo cáo trên màn hình với các bộ lọc từ wizard. |
| In PDF | In | Không kiểm tra | Hệ thống tạo dữ liệu báo cáo và mở đường dẫn tải file PDF. |
| Xuất Excel | Xuất Excel | Ngày bắt đầu, Ngày kết thúc là bắt buộc | Hệ thống tạo dữ liệu báo cáo và mở đường dẫn tải file Excel. |

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc | Mặc định | Hệ thống lọc thế nào | Ảnh hưởng |
|---|---|---|---|
| Công ty (khóa, không sửa được trên form; ẩn theo điều kiện) | Công ty đang chọn | Lọc theo công ty | Ảnh hưởng đến số dư đầu kỳ, dòng phát sinh và dòng tổng. |
| Sổ nhật ký | Tắt | [?] | [?] |
| Ngày bắt đầu | [?] | [?] | [?] |
| Ngày kết thúc | Hôm nay | [?] | [?] |
| Lọc bút toán | posted | [?] | [?] |
| Tài khoản phân tích (ẩn theo điều kiện) | - | [?] | [?] |
| Xuất thông tin phân bổ phân tích? | - | [?] | [?] |
| Kế hoạch phân tích (ẩn theo điều kiện) | - | [?] | [?] |

### 4.1 Tổ hợp bộ lọc dễ nhầm
*   Lọc theo Công ty và Ngày bắt đầu/kết thúc: Hệ thống lọc dữ liệu dựa trên Công ty đang chọn, kết hợp với khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc. Nếu chọn sai Công ty hoặc khoảng thời gian không bao quát đủ dữ liệu, các dòng phát sinh và dòng tổng sẽ bị thiếu hoặc sai lệch. Cần kiểm tra kỹ Công ty và khoảng thời gian trước khi xuất báo cáo.
*   Lọc theo Sổ nhật ký và Bút toán: Hệ thống lọc các bút toán thuộc Sổ nhật ký được chọn và có trạng thái đã ghi sổ (posted). Nếu Sổ nhật ký chưa được chọn hoặc bút toán chưa được ghi sổ, dữ liệu sẽ không hiển thị trong báo cáo. Đảm bảo Sổ nhật ký và trạng thái bút toán đã đúng trước khi xem kết quả.
*   Lọc theo Tài khoản phân tích: Hệ thống lọc dựa trên các tài khoản phân tích được chọn trong danh sách. Nếu không chọn hoặc chọn thiếu tài khoản phân tích, các dòng liên quan đến tài khoản đó sẽ không xuất hiện. Kiểm tra danh sách tài khoản phân tích để đảm bảo đầy đủ dữ liệu cần thiết.

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ các bút toán kế toán (`account.move.line`) liên kết với các bút toán (`account.move`) và tài khoản kế toán (`account.account`).
*   Hệ thống lọc các dòng dựa trên các điều kiện từ bộ lọc của báo cáo bao gồm: khoảng ngày (Từ ngày, Đến ngày), các nhật ký kế toán (`journal_ids`), loại bút toán (`target_move`), công ty và các tài khoản phân tích.
*   Các dòng dữ liệu được lọc theo điều kiện `where_clause` từ cấu hình báo cáo và các tham số lọc bổ sung từ giao diện báo cáo.
*   Dữ liệu bao gồm các trường: mã tài khoản, tên tài khoản, số dư Nợ, số dư Có, ngày định khoản, tên bút toán, trạng thái bút toán, đối tác, loại tiền tệ và số tiền quy đổi.
*   Hệ thống thực hiện kết nối với bảng đối chiếu tài khoản (`account_move_line_ctp`) để lấy số dư đối ứng và tài khoản đối ứng.
*   Dữ liệu được lọc và sắp xếp theo thứ tự: ngày, mã bút toán, số dư Có, và ID của dòng.
*   Các dòng dữ liệu không thuộc phạm vi ngày chọn, không thuộc nhật ký kế toán được chọn hoặc không khớp với loại bút toán (nếu có chọn) sẽ bị loại bỏ.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Sổ nhật ký chung (S03a-DN) hiển thị danh sách các bút toán phát sinh trong kỳ dựa trên các tiêu chí lọc từ người dùng.

#### Khối báo cáo
Báo cáo được chia thành các nhóm dữ liệu dựa trên các trường thông tin của bút toán:
*   Thông tin định danh: Bao gồm ngày định khoản, số chứng từ, ngày chứng từ, tài khoản đối ứng, tên tài khoản, tên khách hàng/nhà cung cấp, loại tiền tệ và đơn vị tiền tệ của công ty.
*   Thông tin số liệu: Bao gồm số dư nợ, số dư có, số tiền quy đổi, tỷ giá và các thông tin liên quan đến tài khoản phân tích.

#### Thứ tự sắp xếp
Dữ liệu trong báo cáo được sắp xếp theo thứ tự mặc định sau:
1.  Ngày định khoản (`date`)
2.  Số chứng từ (`move_id`)
3.  Số dư có (`credit`)
4.  ID bút toán (`id`)

#### Dòng tổng
Dòng tổng nằm ở cuối báo cáo để tổng hợp dữ liệu của toàn bộ các bút toán trong kỳ. [?]

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Ngày, tháng ghi sổ | Date | `date` | [?] | [?] | [?] | [?] |
| Số chứng từ | Voucher No. | `voucher_number` | [?] | [?] | [?] | [?] |
| Ngày, tháng chứng từ | Voucher Date | `voucher_date` | [?] | [?] | [?] | [?] |
| Diễn giải | Description | `description` | [?] | [?] | [?] | [?] |
| Đã đăng ký | Registered | `registered` | [?] | [?] | [?] | [?] |
| Tài khoản | Account | `account` | Cột cho biết tài khoản kế toán sử dụng cho bút toán. | Lấy từ trường account_id của bút toán. | Số của tài khoản (account_id) | [Code] |
| Tài khoản đối ứng | Counterpart Accounts | `counterpart_account` | Cột cho biết tài khoản đối ứng của bút toán. | Lấy từ trường code của tài khoản đối ứng (acc2.code). | Số của tài khoản đối ứng (counterpart) | [Code] |
| Nợ | Debit | `debit` | Cột cho biết số tiền nợ của bút toán. | Tính bằng cách lấy giá trị từ trường countered_amt của bảng account_move_line_ctp nếu bút toán có số nợ lớn hơn 0, nếu không thì bằng 0. | Số của bút toán nợ (debit) | [Code] |
| Có | Credit | `credit` | Cột cho biết số tiền có của bút toán vào bút toán. | Tính bằng cách lấy giá trị từ trường countered_amt của bảng account_move_line_ctp nếu bút toán có số có lớn hơn 0, nếu không thì bằng 0. | Số của bút toán có (credit) | [Code] |
| Nguyên tệ | Amount Currency | `amount` | Cột cho biết số tiền nguyên tệ của bút toán. | Lấy từ trường amount_currency của bút toán. | Số của bút toán nguyên tệ (amount_currency) | [Code] |
| Tỷ giá | Exchange Rate | `exchange_rate` | Tỷ giá quy đổi của bút toán. | Lấy giá trị tuyệt đối của tổng số tiền Nợ và Có chia cho số tiền ngoại tệ. Nếu số tiền ngoại tệ bằng 0 thì lấy giá trị 1. | Tỷ giá (exchange_rate) | [Code] |
| Đối tác | Partner | `partner` | Tên đối tác liên quan đến bút toán. | Lấy từ trường tên của đối tác. | Đối tác (partner) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Ngày, tháng ghi sổ | Số chứng từ | Ngày, tháng chứng từ | Diễn giải | Đã đăng ký | Tài khoản | Tài khoản đối ứng | Nợ | Có | Nguyên tệ | Tỷ giá | Đối tác |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 01/01/2024 | VN001 | 01/01/2024 | Thanh toán tiền điện | Có | 112 | 111 | 1.000.000 | - | 1.000.000 | 1 | Công ty Điện lực |
| 02/01/2024 | VN002 | 02/01/2024 | Thu tiền khách hàng | Có | 111 | 131 | - | 5.000.000 | 5.000.000 | 1 | Khách hàng A |
| 03/01/2024 | VN003 | 03/01/2024 | Mua thiết bị văn phòng | Có | 153 | 112 | - | 2.000.000 | 2.000.000 | 1 | Cửa hàng B |
| 04/01/2024 | VN004 | 04/01/2024 | Trả lương nhân viên | Có | 334 | 112 | - | 10.000.000 | 10.000.000 | 1 | Nhân viên |
| 05/01/2024 | VN005 | 05/01/2024 | Thuế GTGT đầu vào | Có | 133 | 111 | - | 500.000 | 500.000 | 1 | Nhà cung cấp C |

Kiểm tra phép tính:
1.000.000 (Nợ) + 0 (Có) = 1.000.000 (Nguyên tệ)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo kế toán Việt Nam → Sổ nhật ký chung (S03a-DN) | Hiển thị đầy đủ tính năng kế toán; Quản trị viên thanh toán |

## 12. Hỏi đáp
#### Cột Nợ lấy từ đâu?
Tính bằng cách lấy giá trị từ trường countered_amt của bảng account_move_line_ctp nếu bút toán có số nợ lớn hơn 0, nếu không thì bằng 0. Nguồn: Số của bút toán nợ (debit). Xem mục 7.

#### Cột Có lấy từ đâu?
Tính bằng cách lấy giá trị từ trường countered_amt của bảng account_move_line_ctp nếu bút toán có số có lớn hơn 0, nếu không thì bằng 0. Nguồn: Số của bút toán có (credit). Xem mục 7.

#### Cột Nguyên tệ lấy từ đâu?
Lấy từ trường amount_currency của bút toán. Nguồn: Số của bút toán nguyên tệ. Xem mục 7.

#### Cột Tỷ giá lấy từ đâu?
Lấy giá trị tuyệt đối của tổng số tiền Nợ và Có chia cho số tiền ngoại tệ. Nếu số tiền ngoại tệ bằng 0 thì lấy giá trị 1. Nguồn: Tỷ giá. Xem mục 7.

#### Cột Tài khoản lấy từ đâu?
Lấy từ trường account_id của bút toán. Nguồn: Số của tài khoản. Xem mục 7.

#### Cần lưu ý gì khi dùng báo cáo này (HT-KT-255)?
Chế độ lấy tất cả bút toán bỏ hẳn điều kiện trạng thái, nên lấy cả bút toán đã hủy. Số phát sinh và số dư bị cộng thừa bút toán đã hủy. Xem mục 13.

#### Vì sao báo cáo thiếu dòng khi chọn Công ty và Ngày bắt đầu/kết thúc?
Hệ thống lọc dữ liệu dựa trên Công ty đang chọn kết hợp với khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc. Nếu chọn sai Công ty hoặc trạng thái không bao quát đủ dữ liệu sẽ bị thiếu hoặc sai lệch.

#### Vì sao báo cáo thiếu dòng khi lọc theo Sổ nhật ký và Bút toán?
Hệ thống lọc các bút toán thuộc Sổ nhật ký được chọn và có trạng trạng thái đã ghi sổ (posted). Nếu S máy chưa được chọn hoặc bút toán chưa được ghi sổ, dữ liệu sẽ không hiển thị.

#### Vì sao báo cáo thiếu dòng khi lọc theo Tài khoản phân tích?
Hệ thống lọc dựa trên các tài khoản phân tích được chọn trong danh sách. Nếu không chọn hoặc chọn thiếu tài khoản phân tích, các dòng liên quan đến tài khoản đó sẽ không xuất hiện.

## 13. Đánh giá hiện trạng
| Mã | Phát hiện | Ảnh hưởng | Mức | Mức tin cậy |
|---|---|---|---|---|
| HT-KT-255 | Chế độ lấy tất cả bút toán bỏ hẳn điều kiện trạng thái, nên lấy cả bút toán đã hủy | Số phát sinh và số dư bị cộng thừa bút toán đã hủy | Cao | [Code] |

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
