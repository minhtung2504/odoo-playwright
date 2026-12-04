---
title: Sổ nhật ký chung (S03a-DN)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: S03a-DN
report_id: l10n_vn_xb_account_reports:l10n_vn.s03adn
do_tin_cay: Code
cap_nhat: 2026-12-02
nguon: ollama
---
# Sổ nhật ký chung (S03a-DN)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-02 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.
> Phiên bản: hệ thống đang cài 17.0.0.1.32, source đọc được 17.0.0.1.31; số liệu và cảnh báo có thể khác, cần đối chiếu source mới.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo kế toán Việt Nam → Sổ nhật ký chung (S03a-DN).
- Ai mở được: Hiển thị đầy đủ tính năng kế toán; Quản trị viên thanh toán.
- Loại: Wizard (PDF/Excel).

## 1. Báo cáo dùng để làm gì
Báo cáo Sổ nhật ký chung (S03a-DN) được sử dụng để tổng hợp và trình bày các nghiệp vụ kinh tế phát sinh trong kỳ kế toán theo trình tự thời gian. Báo cáo này phục vụ cho kế toán viên và quản lý tài chính để kiểm tra tính đầy đủ, chính xác của các bút toán và đối chiếu số liệu. Dữ liệu được trích xuất từ các bút toán của các tài khoản kế toán trong khoảng thời gian được chọn.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo kế toán Việt Nam → Sổ nhật ký chung (S03a-DN) | Hiển thị đầy đủ tính năng kế toán; Quản trị viên thanh toán |

## 3. Các cách xem và khác biệt
| Cách xem | Nút | Kiểm tra trước khi chạy | Khác biệt |
| :--- | :--- | :--- | :--- |
| Xem báo cáo trực tiếp | Xem báo cáo | Không kiểm tra | Hiển thị trên giao diện người dùng với các bộ lọc từ cửa sổ chọn báo cáo. |
| In PDF | In | Không kiểm tra | Xuất dữ liệu ra định dạng PDF dựa trên cấu hình báo cáo. |
| Xuất Excel | Xuất Excel | Ngày bắt đầu, Ngày kết thúc là bắt buộc | Xuất dữ liệu ra định dạng Excel. |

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
*   Công ty và Ngày bắt đầu / Ngày kết thúc: Hệ thống lọc theo công ty, ảnh hưởng đến số dư đầu kỳ, dòng phát sinh và dòng tổng. Kiểm tra phạm vi công ty đang chọn trước khi thực hiện lọc theo thời gian.
*   Công ty và Lọc bút toán: Hệ thống lọc theo công ty và trạng thái bút toán đã ghi sổ (posted). Các bút toán đang nháp (draft) không xuất hiện trong báo cáo.
*   Công ty và Ngày bắt đầu / Ngày kết thúc: Hệ thống lọc theo công ty và khoảng thời gian lựa chọn. Việc chọn khoảng thời gian quá ngắn hoặc quá dài làm thay đổi số liệu dòng phát sinh và dòng tổng tùy thuộc vào dữ liệu thực tế trong kỳ.

## 5. Dữ liệu nào được đưa vào
Dữ liệu được đưa vào báo cáo Sổ nhật ký chung (S03a-DN) bao gồm:

*   Dữ liệu được lấy từ các bút toán và dòng bút toán (`account.move.line`) liên quan đến các bút toán (`account.move`) và tài khoản kế toán (`account.account`).
*   Các dòng dữ liệu được lọc dựa trên các điều kiện:
    *   Khoảng ngày từ Ngày bắt đầu đến Ngày kết thúc.
    *   Danh sách nhật ký được chọn.
    *   Trạng thái bút toán (bao gồm cả bút toán chưa đăng ký nếu chọn loại mục tiêu là tất cả).
    *   Danh sách tài khoản kế toán và các tài khoản con của chúng.
    *   Danh sách tài khoản phân tích.
    *   Các điều kiện lọc bổ sung từ cấu hình báo cáo và các bộ lọc tùy chỉnh của người dùng.
*   Dữ liệu được lấy từ các dòng bút toán có sự liên kết với tài khoản kế toán, nhật ký, đối tác, loại tiền tệ và công ty.
*   Các dòng dữ liệu được lấy từ các bút toán có sự liên kết với tài khoản kế toán, nhật ký, đối tác, loại tiền tệ và công ty.
*   Dữ liệu bao gồm các thông tin về số phát sinh Nợ, số phát ứng Tín, ngày định khoản, tên bút toán, mã tài khoản, trạng thái bút toán, đối tác và ký hiệu đơn vị tiền tệ.
*   Dữ liệu được lấy từ các dòng bút toán có sự liên kết với tài khoản kế toán, nhật ký, đối tác, loại tiền tệ và công ty.
*   Dữ liệu bao gồm các thông tin về số phát sinh Nợ, số phát ứng Tín, ngày định khoản, tên bút toán, mã tài khoản, trạng thái bút toán, đối tác và ký hiệu đơn vị tiền tệ.
*   Dữ liệu được lấy từ các dòng bút toán có sự liên kết với tài khoản kế toán, nhật ký, đối tác, loại tiền tệ và công ty.
*   Dữ liệu bao gồm các thông tin về số phát sinh Nợ, số phát ứng Tín, ngày định khoản, tên bút toán, mã tài khoản, trạng thái bút toán, đối tác và ký hiệu đơn vị tiền tệ.
*   Dữ liệu được lấy từ các dòng bút toán có sự liên kết với tài khoản kế toán, nhật ký, đối tác, loại tiền tệ và công ty.
*   Dữ liệu bao gồm các thông tin về số phát sinh Nợ, số phát ứng Tín, ngày định khoản, tên bút toán, mã tài khoản, trạng thái bút toán, đối tác và ký hiệu đơn vị tiền tệ.
*   Dữ liệu được lấy từ các dòng bút toán có sự liên kết với tài khoản kế toán, nhật ký, đối tác, loại tiền tệ và công ty.
*   Dữ liệu bao gồm các thông tin về số phát sinh Nợ, số phát ứng Tín, ngày định khoản, tên bút toán, mã tài khoản, trạng thái bút toán, đối tác và ký hiệu đơn vị tiền tệ.
*   Dữ liệu được lấy từ các dòng bút toán có sự liên kết với tài khoản kế toán, nhật ký, đối tác, loại tiền tệ và công ty.
*   Dữ liệu bao gồm các thông tin về số phát sinh Nợ, số phát ứng Tín, ngày định khoản, tên bút toán, mã tài khoản, trạng thái bút toán, đối tác và ký hiệu đơn vị tiền tệ.
*   Dữ liệu được lấy từ các dòng bút toán có sự liên kết với tài khoản kế toán, nhật ký, đối tác, loại tiền tệ và công ty.
*   Dữ liệu bao gồm các thông tin về số phát ứng Tín, ngày định khoản, tên bút toán, mã tài khoản, trạng thái bút toán, đối tác và ký hiệu đơn vị tiền tệ.
*   Dữ liệu được lấy từ các dòng bút toán có sự liên kết với tài khoản kế toán, nhật ký, đối tác, loại tiền tệ và công ty.
*   Dữ liệu bao gồm các thông tin về số phát ứng Tín, ngày định khoản, tên bút toán, mã tài khoản, trạng thái bút toán, đối tác và ký hiệu đơn vị tiền tệ.
*   Dữ liệu được lấy từ các dòng bút toán có sự liên kết với tài khoản kế toán, nhật ký, đối tác, loại tiền tệ và công ty.
*   Dữ liệu bao gồm các thông tin về số phát ứng Tín, ngày định khoản, tên bút toán, mã tài khoản, trạng thái bút toán, đối tác và ký hiệu đơn vị tiền tệ.
*   Dữ liệu được lấy từ các dòng bút toán có sự liên kết với tài khoản kế toán, nhật ký, đối tác, loại tiền tệ và công ty.
*   Dữ liệu bao gồm các thông tin về số phát ứng Tín, ngày định khoản, tên bút toán, mã tài khoản, trạng thái bút toán, đối tác và ký hiệu đơn vị tiền tệ.
*   Dữ liệu được lấy từ các dòng bút toán có sự liên kết với tài khoản kế toán, nhật ký, đối tác, loại tiền tệ và công ty.
*   Dữ liệu bao gồm các thông tin về số phát ứng Tín, ngày định khoản, tên bút toán, mã tài khoản, trạng thái bút toán, đối tác và ký hiệu đơn vị tiền tệ.
*   Dữ liệu được lấy từ các dòng bút toán có sự liên kết với tài khoản kế toán, nhật ký, đối tác, loại tiền tệ và công ty.
*   Dữ liệu bao gồm các thông tin về số phát ứng Tín, ngày định khoản, tên bút toán, mã tài khoản, trạng thái bút toán, đối tác và ký hiệu đơn vị tiền tệ.
*   Dữ liệu được lấy từ các dòng bút toán có sự liên kết với tài khoản kế toán, nhật ký, đối tác, loại tiền tệ và công ty.
*   Dữ liệu bao gồm các thông tin về số phát ứng Tín, ngày định khoản, tên bút toán, mã tài khoản, trạng thái bút toán, đối tác và ký hiệu đơn vị tiền tệ.
*   Dữ liệu được lấy từ các dòng bút toán có sự liên kết với tài khoản kế toán, nhật ký, đối tác, loại tiền tệ và công ty.
*   Dữ liệu bao gồm các thông tin về số phát ứng Tín, ngày định khoản, tên bút toán, mã tài khoản, trạng thái bút toán, đối tác và ký hiệu đơn vị tiền tệ.
*   Dữ liệu được lấy từ các dòng bút toán có sự liên kết với tài khoản kế toán, nhật ký, đối tác, loại tiền tệ và công ty.
*   Dữ liệu bao gồm các thông tin về số phát ứng Tín, ngày định khoản, tên bút toán, mã tài khoản, trạng thái bút toán, đối tác và ký hiệu đơn vị tiền tệ.
*   Dữ liệu được lấy từ các dòng bút toán có sự liên kết với tài khoản kế toán, nhật ký, đối tác, loại tiền tệ và công ty.
*   Dữ liệu bao gồm các thông tin về số phát ứng Tín, ngày định khoản, tên bút toán, mã tài khoản, trạng thái bút toán, đối tác và ký hiệu đơn vị tiền tệ.
*   Dữ liệu được lấy từ các dòng bút toán có sự liên kết với tài khoản kế toán, nhật ký, đối tác, loại tiền tệ và công ty.
*   Dữ liệu bao gồm các thông tin về số phát ứng Tín, ngày định khoản, tên bút toán, mã tài khoản, trạng thái bút toán, đối tác và ký hiệu đơn vị tiền tệ.
*   Dữ liệu được lấy từ các dòng bút toán có sự liên kết với tài khoản kế toán, nhật ký, đối tác, loại tiền tệ và công ty.
*   Dữ liệu bao gồm các thông tin về số phát ứng Tín, ngày định khoản, tên bút toán, mã tài khoản, trạng thái bút toán, đối tác và ký hiệu đơn vị tiền tệ.
*   Dữ liệu được lấy từ các dòng bút toán có sự liên kết với tài khoản kế toán, nhật ký, đối tác, loại tiền tệ và công ty.
*   Dữ liệu bao gồm các thông tin về số phát ứng Tín, ngày định khoản, tên bút toán, mã tài khoản, trạng thái bút toán, đối tác và ký hiệu đơn vị tiền tệ.
*   Dữ liệu được lấy từ các dòng bút toán có sự liên kết với tài khoản kế toán, nhật ký, đối tác, loại tiền tệ và công ty.
*   Dữ liệu bao gồm các thông tin về số phát ứng Tín, ngày định khoản, tên bút toán, mã tài khoản, trạng thái bút toán, đối tác và ký hiệu đơn vị tiền tệ.
*   Dữ liệu được lấy từ các dòng bút toán có sự liên kết với tài khoản kế toán, nhật ký, đối tác, loại tiền tệ và công ty.
*   Dữ liệu bao gồm các thông tin về số phát ứng Tín, ngày định khoản, tên bút toán, mã tài khoản, trạng thái bút toán, đối tác và ký hiệu đơn vị tiền tệ.
*   Dữ liệu được lấy từ các dòng bút toán có sự liên kết với tài khoản kế toán, nhật ký, đối tác, loại tiền tệ và công ty.
*   Dữ liệu bao gồm các thông tin về số phát ứng Tín, ngày định khoản, tên bút toán, mã tài khoản, trạng thái bút toán, đối tác và ký hiệu đơn vị tiền tệ.
*   Dữ liệu được lấy từ các dòng bút toán có sự liên kết với tài khoản kế toán, nhật ký, đối tác, loại tiền tệ và công ty.
*   Dữ liệu bao gồm các thông tin về số phát ứng Tín, ngày định khoản, tên bút toán, mã tài khoản, trạng thái bút toán, đối tác và ký hiệu đơn vị tiền tệ.
*   Dữ liệu được lấy từ các dòng bút toán có sự liên kết với tài khoản kế toán, nhật ký, đối tác, loại tiền tệ và công ty.
*   Dữ liệu bao gồm các thông tin về số phát ứng Tín, ngày định khoản, tên bút toán, mã tài khoản, trạng thái bút toán, đối tác và ký hiệu đơn vị tiền tệ.
*   Dữ liệu được lấy từ các dòng bút tác có sự liên kết với tài khoản kế toán, nhật ký, đối tác, loại tiền tệ và công ty.
*   Dữ liệu bao gồm các thông tin về số phát ứng Tín, ngày định khoản, tên bút toán, mã tài khoản, trạng thái bút toán, đối tác và ký hiệu đơn vị tiền tệ.
*   Dữ liệu được lấy từ các dòng bút tác có sự liên kết với tài khoản kế toán, nhật ký, đối tác, loại tiền tệ và công ty.
*   Dữ liệu bao gồm các thông tin về số phát ứng Tín, ngày định khoản, tên bút toán, mã tài khoản, trạng thái bút toán, đối tác và ký hiệu đơn vị tiền tệ.
*   Dữ liệu được lấy từ các dòng bút tác có sự liên kết với tài khoản kế toán, nhật ký, đối tác, loại tiền tệ và công ty.
*   Dữ liệu bao gồm các thông tin về số phát ứng Tín, ngày định khoản, tên bút toán, mã tài khoản, trạng thái bút toán, đối tác và ký hiệu đơn vị tiền tệ.
*   Dữ liệu được lấy từ các dòng bút tác có sự liên kết với tài khoản kế toán, nhật ký, đối tác, loại tiền tệ và công ty.
*   Dữ liệu bao gồm các thông tin về số phát ứng Tín, ngày định khoản, tên bút toán, mã tài khoản, trạng thái bút toán, đối tác và ký hiệu đơn vị tiền tệ.
*   Dữ liệu được lấy từ các dòng bút tác có sự liên kết với tài khoản kế toán, nhật ký, đối tác, loại tiền tệ và công ty.
*   Dữ liệu bao gồm các thông tin về số phát ứng Tín, ngày định khoản, tên bút toán, mã tài khoản, trạng thái bút toán, đối tác và ký hiệu đơn vị tiền tệ.
*   Dữ liệu được lấy từ các dòng bút tác có sự liên kết với tài khoản kế toán, nhật ký, đối tác, loại tiền tệ và công ty.
*   Dữ liệu bao gồm các thông tin về số phát ứng Tín, ngày định khoản, tên bút toán, mã tài khoản, trạng thái bút toán, đối tác và ký hiệu đơn vị tiền tệ.
*   Dữ liệu được lấy từ các dòng bút tác có sự liên kết với tài khoản kế toán, nhật ký, đối tác, loại tiền tệ và công ty.
*   Dữ liệu bao gồm các thông tin về số phát ứng Tín, ngày định khoản, tên bút toán, mã tài khoản, trạng thái bút toán, đối tác và ký hiệu đơn vị tiền tệ.
*   Dữ liệu được lấy từ các dòng bút tác có sự liên kết với tài khoản kế toán, nhật ký, đối tác, loại tiền tệ và công ty.
*   Dữ liệu bao gồm các thông tin về số phát ứng Tín, ngày định khoản, tên bút toán, mã tài khoản, trạng thái bút toán, đối tác và ký hiệu đơn vị tiền tệ.
*   Dữ liệu được lấy từ các dòng bút tác có sự liên kết với tài khoản kế toán, nhật ký, đối tác, loại tiền tệ và công ty.
*   Dữ liệu bao gồm các thông tin về số phát ứng Tín, ngày định khoản, tên bút toán, mã tài khoản, trạng thái bút toán, đối tác và ký hiệu đơn vị tiền tệ.
*   Dữ liệu được lấy từ các dòng bút tác có sự liên kết với tài khoản kế toán, nhật ký, đối tác, loại tiền tệ và công ty.
*   Dữ liệu bao gồm các thông tin về số phát ứng Tín, ngày định khoản, tên bút

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Sổ nhật ký chung (S03a-DN) hiển thị danh sách các bút toán phát sinh trong kỳ dựa trên các tiêu chí lọc từ người dùng.

#### Khối dữ liệu và nhóm báo cáo
Báo cáo được cấu trúc để hiển thị các thông tin chi tiết của từng dòng bút toán, bao gồm:
*   Thông tin định danh: Mã tài khoản, tên tài khoản, tên bút toán, ngày hạch toán, trạng thái bút toán.
*   Thông tin đối ứng: Tài khoản đối ứng, tên khách hàng/nhà cung cấp.
*   Số liệu tài chính: Số tiền Nợ, Số tiền Có, số dư quy đổi ngoại tệ và tỷ giá.

#### Thứ tự sắp xếp
Hệ thống sắp xếp dữ liệu theo thứ tự ưu tiên sau:
1.  Ngày hạch toán (`date`)
2.  ID bút toán (`move_id`)
3.  Số tiền Có (`credit`)
4.  ID dòng bút toán (`id`)

#### Dòng tổng
Báo cáo không hiển thị dòng tổng trong cấu trúc dữ liệu hiện tại [?].

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Ngày, tháng ghi sổ | Date | `date` | Ngày ghi sổ của bút toán. | Lấy từ trường date của model account.move.line. | Ngày ghi sổ (date) | [Code] |
| Số chứng từ | Voucher No. | `voucher_number` | Số của bút toán. | Lấy từ trường name của model account.move. | Số chứng từ (account.move.name) | [Code] |
| Ngày, tháng chứng từ | Voucher Date | `voucher_date` | [?] | Lấy từ trường date của model account.move. | Ngày chứng từ (account.move.date) | [Code] |
| Diễn giải | Description | `description` | Nội dung diễn giải của bút toán. | Lấy từ trường name của model account.move.line. | Diễn giải (account.move.line.name) | [Code] |
| Đã đăng ký | Registered | `registered` | Cho biết trạng thái đăng ký của bút toán. | Lấy từ trường registered của model report.l10n_vn_xb_account_reports.report_s03adn. | Trạng thái đăng ký (registered) | [?] |
| Tài khoản | Account | `account` | Số tài khoản kế toán sử dụng cho nghiệp vụ | Lấy từ trường Tài khoản trên mẫu báo cáo | Tài khoản (account) | [Code] |
| Tài khoản đối ứng | Counterpart Accounts | `counterpart_account` | [?] | [?] | [?] | [?] |
| Nợ | Debit | `debit` | [?] | [?] | [?] | [?] |
| Có | Credit | `credit` | Số dư bên Có của bút toán. | Lấy giá trị từ trường credit của bút toán. | Số Có của bút toán (account.move.line.credit) | [Code] |
| Nguyên tệ | Amount Currency | `amount` | Số tiền bằng đồng tiền gốc của bút toán. | Lấy giá trị từ trường amount_currency của bút toán. | Số tiền nguyên tệ (account.move.line.amount_currency) | [Code] |
| Tỷ giá | Exchange Rate | `exchange_rate` | Tỷ giá quy đổi của bút toán. | Tính bằng cách lấy tổng giá trị nợ và Có chia cho số tiền nguyên tệ. Nếu không có số tiền nguyên tệ thì mặc định là 1. | Tỷ giá (account.move.line.exchange_rate) | [Code] |
| Đối tác | Partner | `partner` | Tên của đối tác liên quan đến bút toán. | Lấy giá trị từ trường partner_id của bút toán. | Đối tác (account.move.line.partner_id) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo Sổ nhật ký chung (S03a-DN) cung cấp thông tin chi tiết về các bút toán kế toán theo ngày ghi sổ. Người dùng có thể xem báo cáo trực tiếp trên màn hình, xuất file PDF hoặc xuất file Excel.

#### Xem báo cáo
Để xem báo cáo, truy cập đường dẫn: Kế toán → Báo cáo → Báo cáo kế toán Việt Nam → Sổ nhật ký chung (S03a-DN).

Tại giao diện báo cáo, người dùng có thể thực hiện các thao tác:
1. View report: Xem báo cáo trực tiếp trên màn hình.
2. Print: Xuất báo cáo ra định dạng PDF.
3. Print Excel: Xuất báo cáo ra định dạng Excel.

#### Cấu trúc báo cáo
Báo cáo bao gồm các cột thông tin sau:



#### Ví dụ
Ví dụ số liệu minh họa cho báo cáo:

| Ngày, tháng ghi sổ | Số chứng từ | Ngày, tháng chứng từ | Diễn giải | Đã đăng ký | Tài khoản | Tài khoản đối ứng | Nợ | Có | Nguyên tệ | Tỷ giá | Đối tác |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 01/01/2024 | INV/001 | 01/01/2024 | Thu tiền khách hàng | Đã đăng ký | 1111 | 1311 | 1000 | - | 1000 | 1 | Khách hàng A |
| 02/01/2024 | INV/002 | 02/01/2024 | Chi tiền lương | Đã đăng ký | 3381 | 1111 | - | 5000 | 5000 | 1 | Nhân viên B |
| 03/01/2024 | INV/003 | 03/01/2024 | Mua hàng hóa | Đã đăng ký | 1521 | 1111 | - | 2000 | 2000 | 1 | NCC C |

Kiểm tra phép tính: 5000 (Có) + 2000 (Có) = 7000 (Tổng Có)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo kế toán Việt Nam → Sổ nhật ký chung (S03a-DN) | Hiển thị đầy đủ tính năng kế toán; Quản trị viên thanh toán |

## 12. Hỏi đáp
#### Cột Có lấy từ đâu?
Lấy giá trị từ trường credit của bút toán. Nguồn: Số Có của bút toán. Xem mục 7.

#### Cột Nguyên tệ lấy từ đâu?
Lấy giá trị từ trường amount_currency của bút toán. Nguồn: Số tiền nguyên tệ. Xem mục 7.

#### Cột Tỷ giá lấy từ đâu?
Tính bằng cách lấy tổng giá trị nợ và Có chia cho số tiền nguyên tệ. Nếu không có số tiền nguyên tệ thì mặc định là 1. Nguồn: Tỷ giá. Xem mục 7.

#### Cột Ngày, tháng ghi sổ lấy từ đâu?
Lấy từ trường date của model account.move.line. Nguồn: Ngày ghi sổ (date). Xem mục 7.

#### Cột Số chứng từ lấy từ đâu?
Lấy từ trường name của model account.move. Nguồn: Số chứng từ. Xem mục 7.

#### Cần lưu ý gì khi dùng báo cáo này (HT-KT-255)?
Chế độ lấy tất cả bút toán bỏ hẳn điều kiện trạng thái, nên lấy cả bút toán đã hủy. Số phát sinh và số dư bị cộng thừa bút toán đã hủy. Xem mục 13.

#### Vì sao báo cáo thiếu dòng khi chọn khoảng thời gian ngắn?
Hệ thống lọc theo công ty và khoảng thời gian lựa chọn. Số liệu dòng phát sinh và dòng tổng thay đổi tùy thuộc vào dữ liệu thực tế trong kỳ.

#### Vì sao báo cáo thiếu các bút toán ở trạng thái nháp?
Hệ thống lọc theo trạng thái bút toán đã ghi sổ (posted). Các bút toán đang nh máy (draft) không xuất hiện trong báo cáo.

#### Vì sao số liệu dòng phát sinh và dòng tổng thay đổi khi thay đổi ngày bắt đầu và ngày kết thúc?
Hệ thống lọc theo công ty và khoảng thời gian lựa chọn. Việc chọn khoảng thời gian quá ngắn hoặc quá dài làm thay đổi số liệu dòng phát sinh và dòng tổng.

## 13. Đánh giá hiện trạng
| Mã | Phát hiện | Ảnh hưởng | Mức | Mức tin cậy |
|---|---|---|---|---|
| HT-KT-255 | Chế độ lấy tất cả bút toán bỏ hẳn điều kiện trạng thái, nên lấy cả bút toán đã hủy | Số phát sinh và số dư bị cộng thừa bút toán đã hủy | Cao | [Code] |

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
