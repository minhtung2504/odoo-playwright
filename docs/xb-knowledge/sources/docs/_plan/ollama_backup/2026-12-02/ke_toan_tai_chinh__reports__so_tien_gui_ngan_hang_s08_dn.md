---
title: Sổ tiền gửi ngân hàng (S08-DN)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: S08-DN
report_id: l10n_vn_xb_account_reports:l10n_vn.s08dn
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Sổ tiền gửi ngân hàng (S08-DN)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo kế toán Việt Nam → Sổ tiền gửi ngân hàng (S08-DN).
- Ai mở được: Hiển thị đầy đủ tính năng kế toán.
- Loại: Wizard (PDF/Excel).

## 1. Báo cáo dùng để làm gì
Báo cáo Sổ tiền gửi ngân hàng (S08-DN) được sử dụng để theo dõi và đối chiếu biến động số dư tiền gửi tại ngân hàng của doanh nghiệp. Kế toán sử dụng báo cáo này để kiểm tra các nghiệp vụ phát sinh liên quan đến tài khoản tiền gửi. Dữ liệu báo cáo được tổng hợp từ các bút toán và dòng định khoản của các tài khoản và nhật ký được chọn trong khoảng thời gian quy định.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo kế toán Việt Nam → Sổ tiền gửi ngân hàng (S08-DN) | Hiển thị đầy đủ tính năng kế toán |

## 3. Các cách xem và khác biệt
| Cách xem | Nút | Kiểm tra trước khi chạy | Khác biệt |
| :--- | :--- | :--- | :--- |
| In PDF | Print | Không kiểm tra | Hệ thống thực hiện lấy dữ liệu dựa trên các giá trị từ cửa sổ chọn báo cáo, sau đó xử lý các dòng tùy chỉnh và định dạng để hiển thị trên mẫu báo cáo PDF. |
| Xuất Excel | Print Excel | Kiểm tra ngày từ đến và ngày từ | Hệ thống kiểm tra tính hợp lệ của ngày từ và ngày đến trước khi tạo đường dẫn tải xuống file Excel. |
| Xem báo cáo trực tiếp | View report | Kiểm tra ngày từ đến và ngày từ | Hệ thống kiểm tra tính hợp lệ của ngày từ và ngày đến, đồng thời kiểm tra yêu cầu chọn ít nhất một tài khoản hoặc một sổ phụ tùy theo loại mục tiêu trước khi hiển thị trên giao diện. |

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc | Mặc định | Hệ thống lọc thế nào | Ảnh hưởng |
|---|---|---|---|
| Công ty (khóa, không sửa được trên form; ẩn theo điều kiện) | Công ty đang chọn | [?] | [?] |
| Sổ nhật ký (ẩn theo điều kiện) | [?] | [?] | [?] |
| Từ ngày | 01/01 của năm khi hệ thống khởi động lần cuối | [?] | [?] |
| Đến ngày | Hôm nay | [?] | [?] |
| Lọc bút toán | posted | [?] | [?] |
| Tài khoản (ẩn theo điều kiện) | [?] | [?] | [?] |
| Báo cáo theo | account | [?] | [?] |
| Bao gồm thông tin bổ sung | - | [?] | [?] |
| Hiển thị tên NCC/KH và Mã vụ việc | Tắt | [?] | [?] |

### 4.1 Tổ hợp bộ lọc dễ nhầm
*   Lọc theo Tài khoản và Báo cáo theo: Khi chọn Báo cáo theo là Tài khoản nhưng không chọn Tài khoản, hệ thống sẽ báo lỗi yêu cầu chọn ít nhất một tài khoản. Để tránh lỗi này, cần đảm bảo chọn ít nhất một tài khoản khi loại báo cáo là Tài khoản.
*   Lọc theo Ngày và Báo cáo theo: Khi chọn Báo cáo theo là Tài khoản và chọn Từ ngày đến Đến ngày, hệ thống sẽ lấy dữ liệu dựa trên các tài khoản được chọn trong khoảng thời gian đó. Lưu ý rằng mặc định Từ ngày là ngày 01/01 của năm khi hệ thống khởi động lần cuối và Đến ngày là hôm nay.
*   Lọc theo Hiển thị tên NCC/KH và Mã vụ việc: Khi bật Hiển thị tên NCC/KH và Mã vụ việc, hệ thống sẽ bổ sung thông tin tên đối tác và mã thanh toán từ các dòng bút toán. Nếu tắt, thông tin này sẽ không hiển thị trên báo cáo.

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ các bút toán và dòng bút toán thuộc các tài khoản hoặc nhật ký tiền gửi ngân hàng được chọn trong báo cáo.
*   Hệ thống lọc dữ liệu dựa trên loại đối tượng chọn (Tài khoản hoặc Nhật ký), danh sách tài khoản và danh sách nhật ký được chọn trong bộ lọc.
*   Dữ liệu được giới hạn trong khoảng thời gian từ ngày bắt đầu đến ngày kết thúc do người dùng thiết lập.
*   Các dòng dữ liệu thuộc về các tài khoản hoặc nhật ký không nằm trong danh sách lựa chọn sẽ bị loại bỏ khỏi báo cáo.
*   Hệ thống lấy dữ liệu từ các dòng bút toán có liên quan đến đối tác hoặc tham chiếu thanh toán nếu người dùng chọn hiển thị thông tin bổ sung.
*   Dữ liệu được lấy từ các dòng bút toán có mã định danh đối tác hoặc tham chiếu thanh toán để hiển thị tên đối tác và tham chiếu thanh toán.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Sổ tiền gửi ngân hàng (S08-DN) hiển thị các dòng dữ liệu dựa trên loại đối tượng chọn (Tài khoản hoặc Nhật ký). Báo cáo được chia thành các khối dữ liệu dựa trên các dòng phát sinh và các dòng tổng hợp.

Thứ tự sắp xếp của báo cáo được quy định như sau:
- Các dòng dữ liệu được sắp xếp theo thời gian và thứ tự phát sinh của bút toán.
- Các dòng tổng (Total) được hiển thị sau mỗi nhóm dữ liệu tương ứng.

Dòng tổng nằm ở cuối mỗi nhóm dữ liệu hoặc cuối báo cáo tùy thuộc vào cấu hình lọc và loại đối tượng được chọn.

> **Lưu ý:** Báo cáo hiển thị các cột bổ sung như Tên đối tác và Tham chiếu thanh toán nếu tùy chọn "Hiển thị đối tác và tham chiếu" được chọn. Các cột này sẽ được ẩn nếu tùy chọn này không được kích hoạt.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Ngày ghi sổ | Posting Date | `date` | Ngày ghi sổ | Lấy từ trường Ngày ghi sổ của bút toán. | Ngày ghi sổ (date) | [Code] |
| Số chứng từ | Voucher No. | `voucher_number` | Số chứng từ | Lấy từ trường Số chứng từ của bút toán. | Số chứng từ (voucher_number) | [Code] |
| Ngày, tháng chứng từ | Voucher Date | `date_1` | Ngày, tháng chứng từ | Lấy từ trường Ngày, tháng chứng từ của bút toán. | Ngày, tháng chứng từ (date_1) | [Code] |
| Tên NCC/KH | Partner Name | `partner_name` | Tên NCC/KH | Lấy từ trường tên đối tác của bút toán nếu có. Nếu không có thì để trống. | Tên NCC/KH (partner_name) | [Code] |
| Diễn giải | Description | `description` | Diễn giải | Lấy từ trường Diễn giải của bút toán. | Diễn giải (description) | [Code] |
| Tài khoản đối ứng | Counterpart Accounts | `counterpart_account` | Tài khoản đối ứng | Lấy từ trường tài khoản đối ứng trên bút toán | Tài khoản đối ứng (counterpart_account) | [Code] |
| Thu (Gửi vào) | Receipt Amount | `debit` | Thu (Gửi vào) | Lấy từ trường số tiền bên Nợ của bút toán | Thu (Gửi vào) (debit) | [Code] |
| Chi (Rút ra) | Payment Amount | `credit` | Chi (Rút ra) | Lấy từ thanh toán hoặc số tiền bên Có của bút toán | Chi (Rút ra) (credit) | [Code] |
| Số dư | Balance | `balance` | Số dư | Tính toán dựa trên số dư của tài khoản | Số dư (balance) | [Code] |
| Số hiệu tham chiếu | Ref No. | `ref` | [?] | Lấy từ trường tham chiếu của bút toán hoặc thanh toán | Số hiệu tham chiếu (ref) | [Code] |
| Tài khoản đ.ứng gián tiếp | Indirect CTP Account | `ctp_account_1` | Tài khoản định danh gián tiếp | Lấy từ dữ liệu báo cáo | Tài khoản định danh gián tiếp (ctp_account_1) | [?] |
| Mã vụ việc | Payment Reference | `payment_ref` | Mã vụ việc | Lấy từ tham chiếu của bút toán hoặc mã vụ việc của thanh toán | Mã vụ việc (payment_ref) | [Code] |
| Note | Note | `note` | Ghi chú | Lấy từ dữ liệu báo cáo | Ghi chú (note) | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Ngày ghi sổ | Số chứng từ | Ngày, tháng chứng từ | Tên NCC/KH | Diễn giải | Tài khoản đối ứng | Thu (Gửi vào) | Chi (Rút ra) | Số dư | Số hiệu tham chiếu | Tài khoản đ.ứng gián tiếp | Mã vụ việc | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 01/01/2024 | SD001 | 01/01/2024 | Công ty A | Nhận tiền gửi | 1121 | 100.000.000 | - | 100.000.000 | REF001 | - | VP001 | - |
| 02/01/2024 | SD002 | 02/01/2024 | Công ty B | Thanh toán NCC | 1121 | - | 50.000.000 | 50.000.000 | REF002 | - | VP002 | - |
| 03/01/2024 | SD003 | 03/01/2024 | Công ty C | Nhận tiền gửi | 1121 | 20.000.000 | - | 70.000.000 | REF003 | - | VP003 | - |

Kiểm tra phép tính:
100.000.000 (Số dư SD001) - 50.000.000 (Chi SD002) + 20.000.000 (Thu SD003) = 70.000.000 (Số dư SD003)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo kế toán Việt Nam → Sổ tiền gửi ngân hàng (S08-DN) | Hiển thị đầy đủ tính năng kế toán |

## 12. Hỏi đáp
#### Cột Thu (Gửi vào) lấy từ đâu?
Lấy từ trường số tiền bên Nợ của bút toán. Nguồn: Thu (Gửi vào) (debit). Xem mục 7.

#### Cột Chi (Rút ra) lấy từ đâu?
Lấy từ thanh toán hoặc số tiền bên Có của bút toán. Nguồn: Chi (Rút ra) (credit). Xem mục 7.

#### Cột Số dư lấy từ đâu?
Tính toán dựa trên số dư của tài khoản. Nguồn: Số dư (balance). Xem mục 7.

#### Cột Ngày ghi sổ lấy từ đâu?
Lấy từ trường Ngày ghi sổ của bút toán. Nguồn: Ngày ghi sổ (date). Xem mục 7.

#### Cột Số chứng từ lấy từ đâu?
Lấy từ trường Số chứng từ của bút toán. Nguồn: Số chứng từ. Xem mục 7.

#### Cần lưu ý gì khi dùng báo cáo này (HT-KT-258)?
Chế độ lấy tất cả bút toán bỏ hẳn điều kiện trạng thái, nên lấy cả bút toán đã hủy. Số phát sinh và số dư bị cộng thừa bút toán đã hủy. Xem mục 13.

#### Vì sao báo cáo thiếu dòng khi chọn Báo cáo theo là Tài khoản nhưng không chọn Tài khoản?
Hệ thống báo lỗi yêu cầu chọn ít nhất một tài khoản.

#### Vì sao báo cáo thiếu dữ liệu khi chọn Báo cáo theo là Tài khoản và chọn Từ ngày đến Đến ngày?
Hệ thống lấy dữ liệu dựa trên các tài khoản được chọn trong khoảng thời gian từ ngày 01/01 của năm khi hệ thống khởi động lần cuối đến hôm nay.

#### Vì sao báo cáo không hiển thị tên đối tác và mã thanh toán?
Do tùy chọn Hiển thị tên NCC/KH và Mã vụ việc đang tắt.

## 13. Đánh giá hiện trạng
| Mã | Phát hiện | Ảnh hưởng | Mức | Mức tin cậy |
|---|---|---|---|---|
| HT-KT-258 | Chế độ lấy tất cả bút toán bỏ hẳn điều kiện trạng thái, nên lấy cả bút toán đã hủy | Số phát sinh và số dư bị cộng thừa bút toán đã hủy | Cao | [Code] |

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
