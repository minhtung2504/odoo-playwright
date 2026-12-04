---
title: Sổ cái (S03b-DN)
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: S03b-DN
report_id: l10n_vn_xb_account_reports:l10n_vn.s03bdn
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Sổ cái (S03b-DN)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo kế toán Việt Nam → Sổ cái (S03b-DN).
- Ai mở được: Hiển thị đầy đủ tính năng kế toán.
- Loại: Wizard (PDF/Excel).

## 1. Báo cáo dùng để làm gì
Báo cáo Sổ cái (S03b-DN) được sử dụng để tổng hợp và trình bày chi tiết các nghiệp vụ kế toán phát sinh theo tài khoản và kỳ kế toán. Nhân viên kế toán sử dụng báo cáo này để kiểm tra số dư, đối chiếu dữ liệu và phục vụ công tác lập báo cáo tài chính. Dữ liệu của báo cáo được trích xuất từ các bút toán và chứng từ kế toán trong hệ thống.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo kế toán Việt Nam → Sổ cái (S03b-DN) | Hiển thị đầy đủ tính năng kế toán |

## 3. Các cách xem và khác biệt
| Cách xem | Nút | Kiểm tra trước khi chạy | Khác biệt |
| :--- | :--- | :--- | :--- |
| In PDF | Print | Không kiểm tra | Hệ thống thực hiện kiểm tra các giá trị từ wizard và lấy dữ liệu từ báo cáo để hiển thị trên mẫu báo cáo PDF. |
| Xuất Excel | Export Excel | Ngày bắt đầu và Ngày kết thúc | Hệ thống kiểm tra Ngày bắt đầu và Ngày kết thúc. Nếu hợp lệ, hệ thống tạo đường dẫn tải xuống tệp Excel. |
| Xem báo cáo trực tiếp | View report | Ngày bắt đầu và Ngày kết thúc | Hệ thống kiểm tra Ngày bắt đầu và Ngày kết thúc. Sau đó hiển thị dữ liệu trên giao diện báo cáo trực tiếp của hệ thống. |

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc | Mặc định | Hệ thống lọc thế nào | Ảnh hưởng |
|---|---|---|---|
| Công ty (khóa, không sửa được trên form; ẩn theo điều kiện) | Công ty đang chọn | [?] | [?] |
| Sổ nhật ký (ẩn theo điều kiện) | [?] | [?] | [?] |
| Ngày bắt đầu | 01/01 của năm khi hệ thống khởi động lần cuối | [?] | [?] |
| Ngày kết thúc | Hôm nay | [?] | [?] |
| Lọc bút toán (khóa, không sửa được trên form) | posted | [?] | [?] |
| Báo cáo theo (ẩn theo điều kiện) | account | [?] | [?] |
| Tài khoản (ẩn theo điều kiện) | - | [?] | [?] |
| Tách dòng đối ứng | - | [?] | [?] |
| Bao gồm thông tin bổ sung | - | [?] | [?] |
| Tài khoản phân tích | - | [?] | [?] |
| Bao gồm thông tin đối tượng | Bật | [?] | [?] |

### 4.1 Tổ hợp bộ lọc dễ nhầm
*   Ngày bắt đầu và Ngày kết thúc: Hệ thống mặc định lấy từ ngày 01/01 của năm khi hệ thống khởi động lần cuối đến ngày hiện tại. Nếu người dùng muốn xem dữ liệu của một tháng cụ thể hoặc một khoảng thời gian ngắn hơn, phải chủ động thay đổi ngày bắt đầu và ngày kết thúc để tránh việc hệ thống gộp quá nhiều dữ liệu không cần thiết.
*   Lọc bút toán: Hệ thống mặc định chỉ lấy các bút toán đã ghi sổ (posted). Nếu cần xem các bút toán đang ở trạng thái nháp hoặc các bút toán chưa được xác nhận, người dùng cần kiểm tra lại trạng thái bút toán và điều chỉnh bộ lọc nếu có thể.
*   Bao gồm thông tin đối tượng: Bộ lọc này mặc định được bật. Nếu người dùng chỉ muốn xem tổng hợp số dư hoặc số phát sinh mà không cần chi tiết đối tượng, có thể tắt tùy chọn này để làm gọn báo cáo.

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ các dòng phát sinh trong hệ thống dựa trên các thông tin từ Wizard Sổ cái (S03b-DN).
*   Hệ thống lọc dữ liệu dựa trên khoảng ngày từ trường Ngày bắt đầu đến Ngày kết thúc, danh sách Tài khoản và danh sách Tài khoản phân tích được chọn từ Wizard.
*   Dữ liệu được lọc theo tùy chọn bao gồm thông tin đối tác và thông tin bổ sung từ các thiết lập trong Wizard.
*   Các dòng dữ liệu được lấy từ báo cáo dựa trên các điều kiện lọc được khởi tạo từ hành động mở báo cáo của Wizard.
*   Hệ thống loại bỏ cột đối tác nếu tùy chọn bao gồm thông tin đối tác không được chọn.
*   Hệ thống loại bỏ cột số tham chiếu và cột tài khoản đối tác gián tiếp nếu tùy chọn bao gồm thông tin bổ sung không được chọn.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Sổ cái (S03b-DN) hiển thị dữ liệu kế toán theo cấu trúc phân cấp từ tổng quát đến chi tiết. Báo cáo được chia thành các khối nội dung dựa trên các tiêu chí lọc từ Wizard, bao gồm thông tin tài khoản, tài khoản phân tích và các thông tin bổ sung tùy chọn.

Thứ tự sắp xếp của báo cáo được quy định như sau:
*   Nhóm thông tin định danh: Hiển thị các thông tin về đối tác và các thông tin bổ sung khác tùy thuộc vào cấu hình lựa chọn của người dùng.
*   Nhóm dữ liệu nghiệp vụ: Hiển thị các dòng phát sinh và số dư của tài khoản.
*   Dòng tổng: Các dòng tổng được đặt tại cuối mỗi nhóm dữ liệu hoặc cuối báo cáo để tổng hợp số liệu.

Các cột hiển thị trong báo cáo được điều chỉnh dựa trên các tùy chọn sau:
*   Thông tin đối tác: Chỉ hiển thị khi tùy chọn bao gồm thông tin đối tác được chọn.
*   Thông tin bổ sung: Bao gồm số tham chiếu và tài khoản đối ứng gián tiếp, chỉ hiển thị khi tùy chọn bao gồm thông tin bổ sung được chọn.

> **Lưu ý:** Các cột này sẽ bị ẩn nếu các tùy chọn tương ứng không được tích chọn trong Wizard.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Ngày, tháng ghi sổ | Date | `date` | Ngày, tháng ghi sổ | Lấy từ trường Ngày, tháng ghi sổ (date) | Ngày, tháng ghi sổ (date) | [Code] |
| Số chứng từ | Voucher No. | `voucher_number` | Số chứng từ | Lấy từ trường Số chứng từ (voucher_number) | Số chứng từ (voucher_number) | [Code] |
| Ngày, tháng chứng từ | Voucher Date | `voucher_date` | Ngày, tháng chứng từ | Lấy từ trường Ngày, tháng chứng từ (voucher_date) | Ngày, tháng chứng từ (voucher_date) | [Code] |
| Đối tác | Partner | `partner` | Đối tác | Lấy từ trường Đối tác (partner) | Đối tác (partner) | [Code] |
| Diễn giải | Description | `description` | Diễn giải | Lấy từ trường Diễn giải (description) | Diễn giải (description) | [Code] |
| Tài khoản đối ứng | Counterpart Accounts | `counterpart_account` | Cột cho biết tài khoản đối ứng của bút toán. | Lấy từ trường Tài khoản đối ứng (counterpart_account). | Tài khoản đối ứng (counterpart_account) | [Code] |
| Nợ | Debit | `debit` | Cột cho biết số tiền nợ. | Lấy từ trường Nợ (debit). | Số nợ (debit) | [Code] |
| Có | Credit | `credit` | Cột cho biết số tiền có. | Lấy từ trường Có (credit). | Số có (credit) | [Code] |
| Số hiệu tham chiếu | Ref No. | `ref_no` | Cột cho biết số hiệu tham chiếu. | Lấy từ trường Số hiệu tham chiếu (ref_no). | Số hiệu tham chiếu (ref_no) | [Code] |
| Tài khoản đ.ứng gián tiếp | Indirect CTP Account | `indirect_counterpart_account` | [?] | Lấy từ trường Tài khoản đối ứng gián tiếp (indirect_counterpart_account). | Tài khoản đối ứng gián tiếp (indirect_counterpart_account) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Ngày, tháng ghi sổ | Số chứng từ | Ngày, tháng chứng từ | Đối tác | Diễn giải | Tài khoản đối ứng | Nợ | Có | Số hiệu tham chiếu | Tài khoản đ.ứng gián tiếp |
|---|---|---|---|---|---|---|---|---|---|
| 01/01/2024 | SO001 | 01/01/2024 | Công ty A | Thanh toán tiền hàng | 111 | 10,000,000 | - | REF001 | - |
| 02/01/2024 | SO002 | 02/01/2024 | Công ty B | Nhận nộp tiền | - | - | 5,000,000 | REF002 | - |
| 03/01/2024 | SO003 | 03/01/2024 | Công ty A | Trả nợ cho nhà cung cấp | 331 | 2,000,000 | - | REF003 | - |

Kiểm tra phép tính:
10,000,000 (Nợ) + 0 (Có) = 10,000,000 (Tổng phát sinh)
0 (Nợ) + 5,000,000 (Có) = 5,000,000 (Tổng phát sinh)
2,000,000 (Nợ) + 0 (Có) = 2,000,000 (Tổng phát sinh)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo kế toán Việt Nam → Sổ cái (S03b-DN) | Hiển thị đầy đủ tính năng kế toán |

## 12. Hỏi đáp
#### Cột Nợ lấy từ đâu?
Lấy từ trường Nợ (debit). Nguồn: Số nợ (debit). Xem mục 7.

#### Cột Có lấy từ đâu?
Lấy từ trường Có (credit). Nguồn: Số có (credit). Xem mục 7.

#### Cột Ngày, tháng ghi sổ lấy từ đâu?
Lấy từ trường Ngày, tháng ghi sổ (date). Nguồn: Ngày, tháng ghi sổ (date). Xem mục 7.

#### Cột Số chứng từ lấy từ đâu?
Lấy từ trường Số chứng từ (voucher_number). Nguồn: Số chứng từ. Xem mục 7.

#### Cột Ngày, tháng chứng từ lấy từ đâu?
Lấy từ trường Ngày, tháng chứng từ (voucher_date). Nguồn: Ngày, tháng chứng từ. Xem mục 7.

#### Cần lưu ý gì khi dùng báo cáo này (HT-KT-254)?
Chế độ lấy tất cả bút toán bỏ hẳn điều kiện trạng thái, nên lấy cả bút toán đã hủy. Số phát sinh và số dư bị cộng thừa bút toán đã hủy. Xem mục 13.

#### Vì sao báo cáo hiển thị quá nhiều dữ liệu không cần thiết?
Hệ thống mặc định lấy dữ liệu từ ngày 01/01 của năm khi hệ thống khởi động lần cuối đến ngày hiện tại. Người dùng cần chủ động thay đổi Ngày bắt đầu và Ngày kết thúc để xem dữ liệu của một tháng cụ thể.

#### Vì sao báo cáo chỉ hiển thị các bút toán đã ghi sổ?
Bộ lọc Lọc bút toán mặc định là posted. Người dùng cần kiểm tra lại trạng thái bút toán và điều chỉnh bộ lọc nếu có thể.

#### Vì sao báo cáo hiển thị chi tiết đối tượng?
Bộ lọc Bao gồm thông tin đối tượng mặc định được bật. Người dùng có thể tắt tùy chọn này để làm gọn báo cáo.

## 13. Đánh giá hiện trạng
| Mã | Phát hiện | Ảnh hưởng | Mức | Mức tin cậy |
|---|---|---|---|---|
| HT-KT-254 | Chế độ lấy tất cả bút toán bỏ hẳn điều kiện trạng thái, nên lấy cả bút toán đã hủy | Số phát sinh và số dư bị cộng thừa bút toán đã hủy | Cao | [Code] |

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
