---
title: Sổ Chi Tiết Tài Khoản (S38-DN) - CC1
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: S38-DN
report_id: l10n_vn_cc1_account_reports:s38dn_cc1_report
do_tin_cay: Code
cap_nhat: 2026-11-28
nguon: ollama
---
# Sổ Chi Tiết Tài Khoản (S38-DN) - CC1

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-28 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Sổ Chi Tiết Tài Khoản (S38-DN) - CC1 được sử dụng để theo dõi biến động chi tiết của từng tài khoản kế toán trong một khoảng thời gian nhất định. Nhân viên kế toán sử dụng báo cáo này để đối chiếu số dư và kiểm tra các nghiệp vụ phát sinh trên từng tài khoản cụ thể. Dữ liệu của báo cáo được trích xuất từ các bút toán và số dư của tài khoản kế toán.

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
*   Dữ liệu được lấy từ các tài khoản kế toán được chọn trong bộ lọc.
*   Hệ thống chỉ lấy các tài khoản có mã hoặc tên tài khoản không trống.
*   Dữ liệu được lọc theo khoảng ngày từ ngày bắt đầu đến ngày kết thúc.
*   Dòng dữ liệu chỉ được hiển thị nếu có sự tồn tại của tài khoản trong danh sách chọn.
*   Các tài khoản không có mã và không có tên đều bị loại bỏ khỏi báo cáo.
*   Dữ liệu được lấy dựa trên các dòng tùy biến cho loại báo cáo S38-DN.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu bằng tiêu đề hiển thị tên các tài khoản được chọn kèm theo kỳ báo cáo. Nội dung báo cáo được chia theo từng tài khoản. Hệ thống sắp xếp các dòng dữ liệu theo thứ tự của từng tài khoản riêng biệt. Các dòng tổng được hiển thị sau mỗi tài khoản.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Ngày | Voucher Date | `voucher_date` | Ngày của bút toán | Lấy từ trường Ngày (voucher_date) | Ngày của bút toán (voucher_date) | [Code] |
| Số | Voucher Number | `voucher_number` | Số của bút toán | Lấy từ trường Số (voucher_number) | Số của bút toán (voucher_number) | [Code] |
| Khách hàng | Customer | `partner_name` | Tên khách hàng | Lấy từ trường Khách hàng (partner_name) | Tên khách hàng (partner_name) | [Code] |
| Diễn giải | Description | `description` | Nội dung diễn giải | Lấy từ trường Diễn giải (description) | Nội dung diễn giải (description) | [Code] |
| TK đối ứng | Counterpart Account | `counterpart_account` | Tài khoản đối ứng | Lấy từ trường TK đối ứng (counterpart_account) | Tài khoản đối ứng (counterpart_account) | [Code] |
| Phát sinh nợ | Debit | `debit` | [?] | Lấy từ trường Phát sinh nợ (debit). | Số phát sinh nợ (debit) | [Code] |
| Phát sinh có | Credit | `credit` | [?] | Lấy từ trường Phát sinh có (credit). | Số phát sinh có (credit) | [Code] |
| Ghi chú | Note | `note` | [?] | Lấy từ trường Ghi chú (note). | Ghi chú (note) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Ngày | Số | Khách hàng | Diễn giải | TK đối ứng | Phát sinh nợ | Phát sinh có | Ghi chú |
|---|---|---|---|---|---|---|---|
| 01/01/2024 | VN001 | Công ty A | Thanh toán nợ | 112 | 100.000 | - | |
| 01/01/2024 | VN002 | Công ty B | Thu tiền hàng | 111 | - | 50.000 | |
| 02/01/2024 | VN003 | Công ty A | Nhận hàng | 156 | 200.000 | - | |

Kiểm tra phép tính:
100.000 (Phát sinh nợ) + 0 (Phát sinh có) = 100.000 (Tổng phát sinh)
0 (Phát sinh nợ) + 50.000 (Phát sinh có) = 50.000 (Tổng phát sinh)
200.000 (Phát sinh nợ) + 0 (Phát sinh có) = 200.000 (Tổng phát sinh)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| [?] Chưa tìm thấy menu mở báo cáo | - |

## 12. Hỏi đáp
#### Cột Phát sinh nợ lấy từ đâu?
Lấy từ trường Phát sinh nợ (debit). Nguồn: Số phát sinh nợ (debit). Xem mục 7.

#### Cột Phát sinh có lấy từ đâu?
Lấy từ trường Phát sinh có (credit). Nguồn: Số phát sinh có (credit). Xem mục 7.

#### Cột Ngày lấy từ đâu?
Lấy từ trường Ngày (voucher_date). Nguồn: Ngày của bút toán. Xem mục 7.

#### Cột Số lấy từ đâu?
Lấy từ trường Số (voucher_number). Nguồn: Số của bút toán. Xem mục 7.

#### Cột Khách hàng lấy từ đâu?
Lấy từ trường Khách hàng (partner_name). Nguồn: Tên khách hàng. Xem mục 7.

#### Vì sao báo cáo thiếu dòng khi chọn Đối tác?
Hệ thống lọc dữ liệu dựa trên bộ lọc Đối tác và Khoảng ngày. Dữ liệu hiển thị là kết quả lọc của tổ hợp bộ lọc này.

#### Vì sao báo cáo không hiển thị dòng tổng?
Báo cáo không có dòng tổng riêng.

#### Vì sao báo cáo thiếu dòng khi chọn Tài khoản?
Báo cáo không hiển thị dữ liệu dựa trên bộ lọc Tài khoản vì bộ lọc này không được bật.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
