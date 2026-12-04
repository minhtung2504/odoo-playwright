---
title: Sổ tiền gửi ngân hàng (S08-DN)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: S08-DN
report_id: l10n_vn_xb_account_reports:l10n_vn.s08dn
do_tin_cay: Code
cap_nhat: 2026-12-02
nguon: ollama
---
# Sổ tiền gửi ngân hàng (S08-DN)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-02 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.
> Phiên bản: hệ thống đang cài 17.0.0.1.32, source đọc được 17.0.0.1.31; số liệu và cảnh báo có thể khác, cần đối chiếu source mới.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo kế toán Việt Nam → Sổ tiền gửi ngân hàng (S08-DN).
- Ai mở được: Hiển thị đầy đủ tính năng kế toán.
- Loại: Wizard (PDF/Excel).

## 1. Báo cáo dùng để làm gì
Báo cáo Sổ tiền gửi ngân hàng (S08-DN) được sử dụng để theo dõi và đối chiếu biến động số dư tiền gửi tại ngân hàng của doanh nghiệp. Kế toán sử dụng báo cáo này để kiểm tra các nghiệp vụ phát sinh trong một khoảng thời gian cụ thể dựa trên tài khoản hoặc sổ nhật ký. Dữ liệu báo cáo được trích xuất từ các bút toán và dòng bút toán liên quan đến tài khoản ngân hàng.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo kế toán Việt Nam → Sổ tiền gửi ngân hàng (S08-DN) | Hiển thị đầy đủ tính năng kế toán |

## 3. Các cách xem và khác biệt
| Cách xem | Nút | Kiểm tra trước khi chạy | Khác biệt |
| :--- | :--- | :--- | :--- |
| In PDF | Print | Không kiểm tra | Hệ thống thực hiện kiểm tra các giá trị từ wizard và lấy dữ liệu từ báo cáo để hiển thị trên mẫu báo cáo PDF. |
| Xuất Excel | Print Excel | Kiểm tra ngày từ đến và ngày đến | Hệ thống kiểm tra tính hợp lệ của ngày từ đến và ngày đến trước khi tạo đường dẫn tải xuống file Excel. |
| Xem báo cáo trực tiếp | View report | Kiểm tra ngày từ đến và ngày đến | Hệ thống kiểm tra ngày từ đến và ngày đến, đồng thời kiểm tra yêu cầu chọn tài khoản hoặc sổ tiền gửi tùy theo loại mục tiêu trước khi hiển thị trên giao diện. |

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc | Mặc định | Hệ thống lọc thế nào | Ảnh hưởng |
|---|---|---|---|
| Công ty (khóa, không sửa được trên form; ẩn theo điều kiện) | Công ty đang chọn | Lọc theo công ty | Ảnh hưởng đến số dư đầu kỳ, dòng phát sinh và dòng tổng. |
| Sổ nhật ký (ẩn theo điều kiện) | [?] | [?] | [?] |
| Từ ngày | 01/01 của năm khi hệ thống khởi động lần cuối | [?] | [?] |
| Đến ngày | Hôm nay | [?] | [?] |
| Lọc bút toán | posted | [?] | [?] |
| Tài khoản (ẩn theo điều kiện) | [?] | [?] | [?] |
| Báo cáo theo | account | [?] | [?] |
| Bao gồm thông tin bổ sung | - | [?] | [?] |
| Hiển thị tên NCC/KH và Mã vụ việc | Tắt | [?] | [?] |

### 4.1 Tổ hợp bộ lọc dễ nhầm
*   Lọc theo Công ty và Từ ngày/Đến ngày: Hệ thống lọc dữ liệu dựa trên Công ty đang chọn và khoảng thời gian từ ngày đến ngày. Tổ hợp này ảnh hưởng đến số dư đầu kỳ, các dòng phát sinh và dòng tổng trong báo cáo.
*   Lọc theo Tài khoản và Báo cáo theo: Khi chọn loại báo cáo là Tài khoản, hệ thống yêu cầu phải chọn ít nhất một tài khoản. Nếu không chọn, hệ thống sẽ báo lỗi và không hiển thị dữ liệu.
*   Lọc theo Sổ nhật ký và Báo cáo theo: Khi chọn loại báo cáo là Sổ nhật ký, hệ thống yêu cầu phải chọn ít nhất một sổ nhật ký. Nếu không chọn, hệ thống sẽ báo lỗi và không hiển thị dữ liệu.
*   Lọc Bao gồm thông tin bổ sung và Hiển thị tên NCC/KH và Mã vụ việc: Khi bật tùy chọn hiển thị tên NCC/KH và Mã vụ việc, hệ thống sẽ lấy tên đối tác và tham chiếu thanh toán từ các dòng loại bút toán. Lưu ý rằng hệ thống sẽ ghi đè tên gốc của dòng bằng tên đối tác để tránh trùng lặp tham chiếu.

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ các bút toán và dòng bút toán thuộc các tài khoản hoặc nhật ký được chọn trong cấu hình báo cáo.
*   Hệ thống lọc dữ liệu dựa trên khoảng ngày từ trường Ngày bắt đầu đến Ngày kết thúc.
*   Dòng dữ liệu được chọn dựa trên loại mục tiêu (Tài khoản hoặc Nhật ký) và danh sách các tài khoản hoặc nhật ký cụ thể được chọn trong báo cáo.
*   Các dòng dữ liệu không thuộc phạm vi tài khoản hoặc nhật ký được chọn sẽ bị loại bỏ khỏi báo cáo.
*   Dữ liệu được lọc theo các tùy chọn bổ sung bao gồm: Thông tin bổ sung và Hiển thị đối tác và tham chiếu.
*   Dữ liệu được lọc theo các đối tác và các bút toán liên quan đến thanh toán nếu tùy chọn Hiển thị đối tác và tham chiếu được kích hoạt.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Sổ tiền gửi ngân hàng (S08-DN) hiển thị các dòng dữ liệu dựa trên các tùy chọn lọc từ người dùng. Báo cáo được chia thành các nhóm dòng dựa trên loại dữ liệu phát sinh và các dòng tổng hợp.

Thứ tự sắp xếp của báo cáo được quy định như sau:
- Các dòng dữ liệu được sắp xếp theo thứ tự thời gian và loại nghiệp vụ.
- Các dòng tổng (Total) được đặt sau các dòng chi tiết tương ứng của chúng.

Các dòng tổng nằm ở cuối mỗi nhóm dữ liệu hoặc cuối báo cáo tùy thuộc vào cấu hình hiển thị của người dùng.

> **Lưu ý:** Báo cáo hỗ trợ hiển thị thêm thông tin đối tác và tham chiếu thanh toán dựa trên tùy chọn của người dùng. Nếu tùy chọn này được bật, hệ thống sẽ bổ sung các cột thông tin liên quan đến đối tác và mã tham chiếu vào báo cáo.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Ngày ghi sổ | Posting Date | `date` | Ngày thực hiện bút toán trên hệ thống. | Lấy từ trường Ngày ghi sổ (date). | Ngày ghi sổ (date) | [Code] |
| Số chứng từ | Voucher No. | `voucher_number` | Số định danh của chứng từ. | Lấy từ trường Số chứng từ (voucher_number). | Số chứng từ (voucher_number) | [Code] |
| Ngày, tháng chứng từ | Voucher Date | `date_1` | Ngày lập chứng từ. | Lấy từ trường Ngày, tháng chứng từ (date_1). | Ngày, tháng chứng từ (date_1) | [Code] |
| Tên NCC/KH | Partner Name | `partner_name` | Tên của đối tác liên quan đến chứng từ. | Lấy từ trường Tên NCC/KH (partner_name). | Tên NCC/KH (partner_name) | [Code+View] |
| Diễn giải | Description | `description` | Nội dung diễn giải của bút toán. | Lấy từ trường Diễn giải (description). | Diễn giải (description) | [Code] |
| Tài khoản đối ứng | Counterpart Accounts | `counterpart_account` | Tài khoản đối ứng của bút toán. | Lấy từ trường Tài khoản đối ứng (counterpart_account). | Tài khoản đối ứng (counterpart_account) | [Code] |
| Thu (Gửi vào) | Receipt Amount | `debit` | Số tiền thu vào. | Lấy từ trường Thu (Gửi vào) (debit). | Thu (Gửi vào) (debit) | [Code] |
| Chi (Rút ra) | Payment Amount | `credit` | Số tiền chi ra. | Lấy từ trường Chi (Rút ra) (credit). | Chi (Rút ra) (credit) | [Code] |
| Số dư | Balance | `balance` | Số dư của tài khoản. | Lấy từ trường balance. | Số dư (balance) | [?] |
| Số hiệu tham chiếu | Ref No. | `ref` | Số hiệu tham chiếu của bút toán. | Lấy từ trường ref. | Số hiệu tham chiếu (ref) | [?] |
| Tài khoản đ.ứng gián tiếp | Indirect CTP Account | `ctp_account_1` | Tài khoản định danh gián tiếp. | Lấy từ trường ctp_account_1. | Tài khoản đ.ứng gián tiếp (ctp_account_1) | [?] |
| Mã vụ việc | Payment Reference | `payment_ref` | Mã vụ việc của thanh toán. | Lấy từ trường payment_ref. | Mã vụ việc (payment_ref) | [?] |
| Note | Note | `note` | Ghi chú cho dòng báo cáo. | Lấy từ trường note của dòng báo cáo. | Ghi chú (note) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo Sổ tiền gửi ngân hàng (S08-DN) cung cấp thông tin chi tiết về biến động số dư và các nghiệp vụ phát sinh liên quan đến tiền gửi ngân hàng. Người dùng có thể xem báo cáo trực tiếp trên màn hình, xuất file PDF hoặc xuất file Excel.

Đường dẫn menu: Kế toán → Báo cáo → Báo cáo kế toán Việt Nam → Sổ tiền gửi ngân hàng (S08-DN)

#### Các bước xem báo cáo
1. Truy cập menu Sổ tiền gửi ngân hàng (S08-DN).
2. Chọn các điều kiện lọc cần thiết.
3. Nhấn View report để xem trực tiếp trên màn hình.
4. Nhấn Print để xuất báo cáo định dạng PDF.
5. Nhấn Print Excel để xuất báo cáo định dạng Excel.

#### Các loại báo cáo
*   Xem trực tiếp trên màn hình: Hiển thị dữ liệu báo cáo trên giao diện web.
*   In PDF: Xuất báo cáo dưới dạng tệp PDF để lưu trữ hoặc in ấn.
*   Xuất Excel: Xuất báo cáo dưới dạng tệp Excel để phục vụ việc tính toán và xử lý dữ liệu.

#### Bảng cột


#### Ví dụ
Ví dụ số liệu minh họa cho báo cáo:

| Ngày ghi sổ | Số chứng từ | Ngày, tháng chứng từ | Tên NCC/KH | Diễn giải | Tài khoản đối ứng | Thu (Gửi vào) | Chi (Rút ra) | Số dư | Số hiệu tham chiếu | Tài khoản đ.ứng gián tiếp | Mã vụ việc | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 01/01/2024 | SD001 | 01/01/2024 | Công ty A | Nhận tiền gửi | 1121 | 100,000,000 | - | 100,000,000 | REF001 | - | - | - |
| 02/01/2024 | SD002 | 02/01/2024 | Công ty B | Thanh toán hóa đơn | 1121 | - | 50,000,000 | 50,000,000 | REF002 | - | - |
| 03/01/2024 | SD003 | 03/01/2024 | Công ty C | Thu tiền lãi | 1121 | 5,000,000 | - | 55,000,000 | REF003 | - | - |

Kiểm tra phép tính: 100,000,000 - 50,000,000 + 5,000,000 = 55,000,000

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo kế toán Việt Nam → Sổ tiền gửi ngân hàng (S08-DN) | Hiển thị đầy đủ tính năng kế toán |

## 12. Hỏi đáp
#### Cột Thu (Gửi vào) lấy từ đâu?
Lấy từ trường Thu (Gửi vào) (debit). Nguồn: Thu (Gửi vào) (debit). Xem mục 7.

#### Cột Chi (Rút ra) lấy từ đâu?
Lấy từ trường Chi (Rút ra) (credit). Nguồn: Chi (Rút ra) (credit). Xem mục 7.

#### Cột Số dư lấy từ đâu?
Lấy từ trường balance. Nguồn: Số dư (balance). Xem mục 7.

#### Cột Ngày ghi sổ lấy từ đâu?
Lấy từ trường Ngày ghi sổ (date). Nguồn: Ngày ghi sổ (date). Xem mục 7.

#### Cột Số chứng từ lấy từ đâu?
Lấy từ trường Số chứng từ (voucher_number). Nguồn: Số chứng từ. Xem mục 7.

#### Cần lưu ý gì khi dùng báo cáo này (HT-KT-258)?
Chế độ lấy tất cả bút toán bỏ hẳn điều kiện trạng thái, nên lấy cả bút toán đã hủy. Số phát sinh và số dư bị cộng thừa bút toán đã hủy. Xem mục 13.

#### Vì sao báo cáo thiếu dòng khi chọn loại báo cáo là Tài khoản?
Hệ thống yêu cầu chọn ít nhất một tài khoản. Nếu không chọn, hệ thống báo lỗi và không hiển thị dữ liệu.

#### Vì sao báo cáo thiếu dòng khi chọn loại báo cáo là Sổ nhật ký?
Hệ thống yêu cầu chọn ít nhất một sổ nhật ký. Nếu không chọn, hệ thống báo lỗi và không hiển thị dữ liệu.

#### Vì sao báo cáo hiển thị tên đối tác thay vì tên gốc của dòng?
Khi bật tùy chọn hiển thị tên NCC/KH và Mã vụ việc, hệ thống lấy tên đối tác và tham chiếu thanh toán từ các dòng loại bút toán và ghi đè tên gốc của dòng bằng tên đối tác.

## 13. Đánh giá hiện trạng
| Mã | Phát hiện | Ảnh hưởng | Mức | Mức tin cậy |
|---|---|---|---|---|
| HT-KT-258 | Chế độ lấy tất cả bút toán bỏ hẳn điều kiện trạng thái, nên lấy cả bút toán đã hủy | Số phát sinh và số dư bị cộng thừa bút toán đã hủy | Cao | [Code] |

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
