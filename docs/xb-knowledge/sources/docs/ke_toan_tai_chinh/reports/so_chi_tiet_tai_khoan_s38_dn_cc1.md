---
title: Sổ Chi Tiết Tài Khoản (S38-DN) - CC1
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: S38-DN
report_id: l10n_vn_cc1_account_reports:s38dn_cc1_report
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Sổ Chi Tiết Tài Khoản (S38-DN) - CC1

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.
> Phiên bản: hệ thống đang cài 17.0.2.0.18, source đọc được 17.0.2.0.16; số liệu và cảnh báo có thể khác, cần đối chiếu source mới.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Sổ Chi Tiết Tài Khoản (S38-DN) - CC1 được sử dụng để theo dõi biến động chi tiết của từng tài khoản kế toán trong một khoảng thời gian nhất định. Bộ phận kế toán sử dụng báo cáo này để kiểm tra số dư và các nghiệp vụ phát sinh, phục vụ công tác đối chiếu và lập báo cáo tài chính. Dữ liệu của báo cáo được tổng hợp từ các bút toán và số dư của các tài khoản được chọn trong kỳ.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| [?] Chưa tìm thấy menu mở báo cáo | - |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng màn hình báo cáo. Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc trên màn hình | Bật |
|---|---|
| Khoảng ngày | có |
| Chỉ bút toán đã vào sổ / Bao gồm bút toán chưa vào sổ | không |
| So sánh kỳ | không |
| Đối tác | có |
| Tài khoản | không |
| Mở rộng tất cả | có |

## 5. Dữ liệu nào được đưa vào
* Dữ liệu được lấy từ các tài khoản kế toán được chọn trong bộ lọc.
* Hệ thống lọc các tài khoản dựa trên danh sách ID tài khoản được chọn trong bộ lọc.
* Dữ liệu chỉ được hiển thị nếu có đầy đủ thông tin ngày bắt đầu, ngày kết thúc và danh sách tài khoản được chọn.
* Các tài khoản không có mã hoặc tên đều bị loại bỏ khỏi danh sách hiển thị.
* Dữ liệu được tổng hợp cho từng tài khoản dựa trên các dòng phát sinh trong khoảng thời gian từ ngày bắt đầu đến ngày kết thúc.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bao gồm các thông tin về tài khoản kế toán được chọn trong bộ lọc. Nội dung báo cáo được chia thành các nhóm dựa trên tài khoản, với mỗi tài khoản là một nhóm riêng biệt.

Các dòng dữ liệu được sắp xếp theo thứ tự tài khoản. Dòng tổng của mỗi tài khoản nằm ở cuối nhóm của tài khoản đó.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Ngày | Voucher Date | `voucher_date` | Ngày lập bút toán. | Lấy từ trường Ngày (voucher_date). | Ngày của bút toán (voucher_date) | [Code] |
| Số | Voucher Number | `voucher_number` | Số của bút toán. | Lấy từ trường Số (voucher_number). | Số của bút toán (voucher_number) | [Code] |
| Khách hàng | Customer | `partner_name` | Tên khách hàng. | Lấy từ trường Khách hàng (partner_name). | Tên khách hàng (partner_name) | [Code] |
| Diễn giải | Description | `description` | Nội dung diễn giải của bút toán. | Lấy từ trường Diễn giải (description). | Nội dung diễn giải (description) | [Code] |
| TK đối ứng | Counterpart Account | `counterpart_account` | Số tài khoản đối ứng của bút toán. | Lấy từ trường đối ứng (counterpart_account). | Số tài khoản đối ứng (counterpart__account) | [Code] |
| Phát sinh nợ | Debit | `debit` | Số tiền phát sinh nợ của bút toán. | Lấy từ trường phát sinh nợ (debit). | Số phát sinh nợ (debit) | [Code] |
| Phát sinh có | Credit | `credit` | Số tiền phát sinh có của bút toán. | Lấy từ trường phát sinh có (credit). | Số phát sinh có (credit) | [Code] |
| Ghi chú | Note | `note` | [?] | Lấy từ trường ghi chú (note). | Ghi chú (note) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Ngày | Số | Khách hàng | Diễn giải | TK đối ứng | Phát sinh nợ | Phát sinh có | Ghi chú |
|---|---|---|---|---|---|---|---|
| 01/01/2024 | SN001 | Công ty A | Thanh toán nợ | 112 | 1000 | - | |
| 02/01/2024 | SN002 | Công ty B | Nhận hàng | 156 | - | 2000 | |
| 03/01/2024 | SN003 | Công ty A | Thuế GTGT | 133 | 500 | - | |

Kiểm tra phép tính:
1000 + 0 = 1000
0 + 2000 = 2000
500 + 0 = 500

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| [?] Chưa tìm thấy menu mở báo cáo | - |

## 12. Hỏi đáp
#### Cột Phát sinh nợ lấy từ đâu?
Lấy từ trường phát sinh nợ (debit). Nguồn: Số phát sinh nợ (debit). Xem mục 7.

#### Cột Phát sinh có lấy từ đâu?
Lấy từ trường phát sinh có (credit). Nguồn: Số phát sinh có (credit). Xem mục 7.

#### Cột Ngày lấy từ đâu?
Lấy từ trường Ngày (voucher_date). Nguồn: Ngày của bút toán. Xem mục 7.

#### Cột Số lấy từ đâu?
Lấy từ trường Số (voucher_number). Nguồn: Số của bút toán. Xem mục 7.

#### Cột Khách hàng lấy từ đâu?
Lấy từ trường Khách hàng (partner_name). Nguồn: Tên khách hàng. Xem mục 7.

#### Vì sao báo cáo thiếu dòng khi chọn Đối tác?
Hệ thống lọc dữ liệu dựa trên bộ lọc Đối tác và Khoảng ngày. Dữ liệu hiển thị phụ thuộc vào các bút toán có đối tác liên quan trong khoảng ngày được chọn.

#### Vì sao báo cáo không hiển thị các bút toán chưa vào sổ?
Bộ lọc Chỉ bút toán đã vào sổ / Bao gồm bút toán chưa vào sổ đang tắt. Hệ thống hiển thị dữ liệu dựa trên trạng thái bút toán mặc định.

#### Vì sao báo cáo không có dòng tổng?
Hệ thống không cấu hình dòng tổng riêng cho báo cáo này.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
